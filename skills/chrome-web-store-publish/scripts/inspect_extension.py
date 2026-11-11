#!/usr/bin/env python3
"""Collect the facts the Chrome Web Store dashboard asks about, and check the upload package.

Usage:
    python3 inspect_extension.py <extension-dir-or-zip> [--last-version 1.2.0] [--json]

Works on an unpacked extension folder or on the .zip you are about to upload. Python 3.8+,
standard library only.

What it reports:
  * manifest facts: name, summary, version, permissions, host patterns, content scripts, etc.
  * package problems: manifest not at the zip root, bad version, files the manifest points to
    that are missing, files that should not ship (.git, node_modules, .env, keys, tests...)
  * code signals: network hosts, remote-code patterns, chrome.* APIs used versus declared
    permissions, page-script patching (fetch/XHR wrapping), cookie and storage use
  * privacy policy placeholders (TODO, [NEED: ...]) in PRIVACY*/privacy* files

Exit code: 0 when there are no errors (warnings are allowed), 1 when there are errors,
2 when the input can't be read.
"""

import argparse
import json
import os
import re
import sys
import zipfile

NAME_MAX = 75
SUMMARY_MAX = 132
SHORT_NAME_MAX = 12

# Files and folders that shouldn't be in an upload. (pattern, why)
UNWANTED = [
    (r"(^|/)\.git(/|$)", "git metadata"),
    (r"(^|/)node_modules(/|$)", "node_modules (only ship it if bundled code really loads it)"),
    (r"(^|/)\.env(\.|$)", "environment file, may hold secrets"),
    (r"\.pem$", "private key; never upload the key, the store keeps its own"),
    (r"(^|/)\.DS_Store$", "macOS metadata"),
    (r"(^|/)Thumbs\.db$", "Windows metadata"),
    (r"(^|/)(test|tests|__tests__|spec)(/|$)", "tests"),
    (r"\.(test|spec)\.[jt]sx?$", "test file"),
    (r"(^|/)(demo|fixtures|mock|mocks)(/|$)", "demo or mock data"),
    (r"(^|/)(docs|screenshots|store-assets)(/|$)", "docs or store graphics"),
    (r"\.map$", "source map (fine if intended, but it exposes source)"),
    (r"(^|/)\.(vscode|idea|github)(/|$)", "editor or CI config"),
    (r"(^|/)(package-lock\.json|yarn\.lock|pnpm-lock\.yaml)$", "lockfile"),
    (r"^package\.json$", "npm package metadata"),
    (r"\.(zip|crx)$", "nested package"),
]

# chrome.<api> -> the permission that API needs. Only APIs that need a permission are listed.
API_PERMISSIONS = {
    "storage": "storage", "tabs": "tabs", "alarms": "alarms", "contextMenus": "contextMenus",
    "cookies": "cookies", "downloads": "downloads", "history": "history",
    "bookmarks": "bookmarks", "notifications": "notifications", "scripting": "scripting",
    "webRequest": "webRequest", "declarativeNetRequest": "declarativeNetRequest",
    "identity": "identity", "idle": "idle", "management": "management",
    "nativeMessaging": "nativeMessaging", "offscreen": "offscreen", "sidePanel": "sidePanel",
    "tabGroups": "tabGroups", "topSites": "topSites", "tts": "tts", "webNavigation": "webNavigation",
    "debugger": "debugger", "proxy": "proxy", "privacy": "privacy", "sessions": "sessions",
    "system": "system.*", "pageCapture": "pageCapture", "tabCapture": "tabCapture",
    "desktopCapture": "desktopCapture", "geolocation": "geolocation", "clipboardWrite": None,
    "action": None, "runtime": None, "i18n": None, "extension": None, "permissions": None,
}

# Permissions that make reviewers look harder, or that trigger an install-time warning.
SENSITIVE = {
    "<all_urls>", "*://*/*", "http://*/*", "https://*/*", "tabs", "history", "cookies",
    "webRequest", "debugger", "management", "nativeMessaging", "proxy", "privacy",
    "declarativeNetRequestWithHostAccess", "scripting", "downloads", "bookmarks",
    "clipboardRead", "geolocation", "tabCapture", "desktopCapture", "pageCapture",
}

REMOTE_CODE = [
    (r"\beval\s*\(", "eval()"),
    (r"\bnew\s+Function\s*\(", "new Function()"),
    (r"set(?:Timeout|Interval)\s*\(\s*['\"`]", "setTimeout/setInterval with a string"),
    (r"importScripts\s*\(\s*['\"`]https?:", "importScripts from a URL"),
    (r"<script[^>]+src\s*=\s*['\"]https?:", "<script src> from a URL"),
    (r"import\s*\(\s*['\"`]https?:", "dynamic import() from a URL"),
    (r"WebAssembly\.(instantiateStreaming|compileStreaming)\s*\(\s*fetch\s*\(\s*['\"`]https?:",
     "remote WebAssembly"),
]

NETWORK = [
    (r"\bfetch\s*\(", "fetch"), (r"\bXMLHttpRequest\b", "XMLHttpRequest"),
    (r"\bnew\s+WebSocket\s*\(", "WebSocket"), (r"\bsendBeacon\s*\(", "sendBeacon"),
    (r"\bnew\s+EventSource\s*\(", "EventSource"),
]

PAGE_PATCHING = [
    (r"window\.fetch\s*=|globalThis\.fetch\s*=|\bfetch\s*=\s*(async\s*)?(function|\()",
     "replaces fetch"),
    (r"XMLHttpRequest\.prototype\.(open|send|setRequestHeader)\s*=", "patches XMLHttpRequest"),
    (r"document\.cookie", "reads or writes document.cookie"),
    (r"addEventListener\s*\(\s*['\"](keydown|keyup|keypress|input)['\"]",
     "keystroke or input listener (fine for the extension's own UI; declare it if it reads "
     "what the user types into the site)"),
    (r"localStorage|sessionStorage|indexedDB", "uses page storage"),
]

URL_RE = re.compile(r"""['"`](wss?|https?)://([A-Za-z0-9.\-]+\.[A-Za-z]{2,})""")
PLACEHOLDER_RE = re.compile(r"\[NEED:[^\]]*\]|\bTODO\b|\bTBD\b|\bFIXME\b|lorem ipsum", re.I)
CODE_EXT = (".js", ".mjs", ".cjs", ".html", ".htm")
IGNORE_HOSTS = {"www.w3.org", "w3.org", "example.com", "www.example.com", "schema.org"}


class Source:
    """Read files the same way from a folder or a zip."""

    def __init__(self, path):
        self.path = path
        self.is_zip = zipfile.is_zipfile(path)
        if self.is_zip:
            self.zip = zipfile.ZipFile(path)
            self.files = [n for n in self.zip.namelist() if not n.endswith("/")]
        elif os.path.isdir(path):
            self.files = []
            for root, dirs, names in os.walk(path):
                dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
                for n in names:
                    rel = os.path.relpath(os.path.join(root, n), path).replace(os.sep, "/")
                    self.files.append(rel)
        else:
            raise FileNotFoundError(path)

    def read(self, name):
        if self.is_zip:
            return self.zip.read(name)
        with open(os.path.join(self.path, name), "rb") as f:
            return f.read()

    def text(self, name):
        return self.read(name).decode("utf-8", errors="replace")

    def size(self):
        if self.is_zip:
            return os.path.getsize(self.path)
        return sum(os.path.getsize(os.path.join(self.path, f)) for f in self.files)


def parse_version(v):
    """Chrome versions are 1 to 4 dot-separated integers, 0-65535, without leading zeros."""
    parts = str(v).split(".")
    if not 1 <= len(parts) <= 4:
        return None
    out = []
    for p in parts:
        if not p.isdigit() or (len(p) > 1 and p[0] == "0") or int(p) > 65535:
            return None
        out.append(int(p))
    return out + [0] * (4 - len(out))


def load_messages(src, manifest):
    """Resolve __MSG_name__ strings from the default locale, if there is one."""
    loc = manifest.get("default_locale")
    if not loc:
        return {}
    name = "_locales/%s/messages.json" % loc
    if name not in src.files:
        return {}
    try:
        data = json.loads(src.text(name))
        return {k.lower(): v.get("message", "") for k, v in data.items()}
    except (ValueError, AttributeError):
        return {}


def resolve(value, messages):
    m = re.fullmatch(r"__MSG_(\w+)__", str(value or ""))
    return messages.get(m.group(1).lower(), value) if m else value


def manifest_paths(manifest):
    """Every file path the manifest refers to."""
    paths = []
    def add(p):
        if isinstance(p, str) and p and "*" not in p and not p.startswith(("http:", "https:")):
            paths.append(p.lstrip("/"))
    for v in (manifest.get("icons") or {}).values():
        add(v)
    action = manifest.get("action") or manifest.get("browser_action") or {}
    add(action.get("default_popup"))
    icon = action.get("default_icon")
    if isinstance(icon, dict):
        for v in icon.values():
            add(v)
    else:
        add(icon)
    bg = manifest.get("background") or {}
    add(bg.get("service_worker"))
    for s in bg.get("scripts") or []:
        add(s)
    for cs in manifest.get("content_scripts") or []:
        for s in (cs.get("js") or []) + (cs.get("css") or []):
            add(s)
    add(manifest.get("options_page"))
    add((manifest.get("options_ui") or {}).get("page"))
    add((manifest.get("side_panel") or {}).get("default_path"))
    for v in (manifest.get("chrome_url_overrides") or {}).values():
        add(v)
    add(manifest.get("devtools_page"))
    for war in manifest.get("web_accessible_resources") or []:
        for r in (war.get("resources") or []) if isinstance(war, dict) else [war]:
            add(r)
    for rs in ((manifest.get("declarative_net_request") or {}).get("rule_resources") or []):
        add(rs.get("path"))
    return sorted(set(paths))


def inspect(path, last_version=None):
    src = Source(path)
    errors, warnings, notes = [], [], []
    facts = {"input": os.path.abspath(path), "kind": "zip" if src.is_zip else "folder",
             "file_count": len(src.files), "size_bytes": src.size()}

    # 1. Manifest location
    if "manifest.json" not in src.files:
        nested = [f for f in src.files if f.endswith("/manifest.json")]
        if nested:
            errors.append("manifest.json is inside a folder (%s). It must be at the zip root: "
                          "zip the folder's contents, not the folder." % nested[0])
        else:
            errors.append("No manifest.json found.")
        return facts, errors, warnings, notes

    try:
        manifest = json.loads(src.text("manifest.json"))
    except ValueError as e:
        errors.append("manifest.json isn't valid JSON: %s" % e)
        return facts, errors, warnings, notes

    messages = load_messages(src, manifest)
    name = resolve(manifest.get("name"), messages)
    summary = resolve(manifest.get("description"), messages)
    short_name = resolve(manifest.get("short_name"), messages)
    mv = manifest.get("manifest_version")
    facts.update({
        "manifest_version": mv, "name": name, "name_length": len(name or ""),
        "short_name": short_name, "summary": summary, "summary_length": len(summary or ""),
        "version": manifest.get("version"), "version_name": manifest.get("version_name"),
        "minimum_chrome_version": manifest.get("minimum_chrome_version"),
        "default_locale": manifest.get("default_locale"),
        "homepage_url": manifest.get("homepage_url"),
        "permissions": manifest.get("permissions") or [],
        "optional_permissions": manifest.get("optional_permissions") or [],
        "host_permissions": manifest.get("host_permissions") or [],
        "optional_host_permissions": manifest.get("optional_host_permissions") or [],
        "content_scripts": [{"matches": cs.get("matches"), "world": cs.get("world", "ISOLATED"),
                             "run_at": cs.get("run_at", "document_idle"),
                             "all_frames": cs.get("all_frames", False),
                             "js": cs.get("js"), "css": cs.get("css")}
                            for cs in manifest.get("content_scripts") or []],
        "background": manifest.get("background"),
        "web_accessible_resources": manifest.get("web_accessible_resources"),
        "externally_connectable": manifest.get("externally_connectable"),
        "content_security_policy": manifest.get("content_security_policy"),
        "icons": manifest.get("icons"),
    })

    # 2. Manifest rules
    if mv != 3:
        errors.append("manifest_version is %r. The store only accepts new Manifest V3 items." % mv)
    if not name:
        errors.append("manifest has no name.")
    elif len(name) > NAME_MAX:
        errors.append("name is %d characters; the store allows %d." % (len(name), NAME_MAX))
    if not summary:
        errors.append("manifest has no description; it becomes the store summary.")
    elif len(summary) > SUMMARY_MAX:
        errors.append("description is %d characters; the store summary allows %d."
                      % (len(summary), SUMMARY_MAX))
    if short_name and len(short_name) > SHORT_NAME_MAX:
        warnings.append("short_name is %d characters; Chrome recommends %d or fewer."
                        % (len(short_name), SHORT_NAME_MAX))
    if re.search(r"\b(chrome|google)\b", name or "", re.I):
        warnings.append("The name mentions Chrome or Google. Google's branding rules restrict "
                        "this (\"for Chrome\" is usually fine; \"Chrome X\" is not).")
    ver = parse_version(manifest.get("version"))
    if ver is None:
        errors.append("version %r isn't valid: use 1 to 4 dot-separated integers (0-65535, "
                      "no leading zeros), e.g. 1.0.0." % manifest.get("version"))
    if last_version:
        last = parse_version(last_version)
        if last is None:
            warnings.append("--last-version %r isn't a valid version." % last_version)
        elif ver is not None and ver <= last:
            errors.append("version %s isn't higher than the published %s. Bump it before "
                          "uploading." % (manifest.get("version"), last_version))
    icons = manifest.get("icons") or {}
    if "128" not in icons:
        warnings.append("manifest icons has no 128 entry; the store and install dialog use it.")
    if manifest.get("key"):
        warnings.append("manifest has a \"key\" field. Remove it before uploading; the store "
                        "assigns the item's key.")
    if manifest.get("update_url"):
        errors.append("manifest has update_url; store items are updated by the store. Remove it.")

    # 3. Files the manifest points to
    present = set(src.files)
    for p in manifest_paths(manifest):
        if p not in present:
            errors.append("manifest refers to %s, which isn't in the package." % p)

    # 4. Files that shouldn't ship. In a zip each one is listed; in a source folder they are
    # expected, so they are only counted, and left out of the code scan below.
    unwanted = {}
    for f in src.files:
        for pat, why in UNWANTED:
            if re.search(pat, f, re.I):
                unwanted.setdefault(why, []).append(f)
                break
    for why, fs in unwanted.items():
        secret = why.startswith(("private key", "environment"))
        if src.is_zip:
            for f in fs:
                (errors if secret else warnings).append("%s: %s" % (f, why))
        else:
            (warnings if secret else notes).append(
                "Folder has %d %s file(s), e.g. %s. Make sure the upload zip leaves them out."
                % (len(fs), why, fs[0]))
    skipped = {f for fs in unwanted.values() for f in fs}
    shipped = src.files if src.is_zip else [f for f in src.files if f not in skipped]
    if facts["size_bytes"] > 50 * 1024 * 1024:
        warnings.append("Package is over 50 MB; large uploads are slow to review.")

    # 5. Code signals
    hosts, network_use, remote, patching, apis, insecure = {}, {}, [], [], {}, set()
    for f in shipped:
        if not f.lower().endswith(CODE_EXT):
            continue
        try:
            text = src.text(f)
        except Exception:
            continue
        for scheme, host in URL_RE.findall(text):
            if host not in IGNORE_HOSTS:
                hosts.setdefault(host, set()).add(f)
                if scheme in ("http", "ws") and host not in ("localhost", "127.0.0.1"):
                    insecure.add("%s://%s (%s)" % (scheme, host, f))
        for pat, label in NETWORK:
            if re.search(pat, text):
                network_use.setdefault(label, set()).add(f)
        for pat, label in REMOTE_CODE:
            for m in re.finditer(pat, text):
                line = text.count("\n", 0, m.start()) + 1
                remote.append("%s:%d %s" % (f, line, label))
        for pat, label in PAGE_PATCHING:
            if re.search(pat, text):
                patching.append("%s: %s" % (f, label))
        for api in re.findall(r"\bchrome\.([A-Za-z]+)\b", text):
            apis.setdefault(api, set()).add(f)

    declared = set(facts["permissions"]) | set(facts["optional_permissions"])
    for api, files in sorted(apis.items()):
        perm = API_PERMISSIONS.get(api)
        if perm and perm not in declared and not (perm == "system.*" and
                                                  any(p.startswith("system.") for p in declared)):
            warnings.append("Code uses chrome.%s (%s) but %r isn't in permissions."
                            % (api, sorted(files)[0], perm))
    used_perms = {API_PERMISSIONS.get(a) for a in apis}
    for perm in facts["permissions"]:
        known = perm in API_PERMISSIONS.values()
        if known and perm not in used_perms and perm != "system.*":
            warnings.append("Permission %r is declared but no chrome.%s call was found. An unused "
                            "permission is a common rejection reason." % (perm, perm))
    for perm in list(declared) + facts["host_permissions"]:
        if perm in SENSITIVE:
            notes.append("%r is a sensitive permission: expect an in-depth review and justify it "
                         "precisely." % perm)
    for cs in facts["content_scripts"]:
        for m in cs["matches"] or []:
            if m in ("<all_urls>", "*://*/*", "http://*/*", "https://*/*"):
                notes.append("A content script matches %s, which counts as access to every site. "
                             "Narrow it if the extension only needs some sites." % m)
        if cs["world"] == "MAIN":
            notes.append("A content script runs in the page's MAIN world (%s). Explain in the "
                         "host permission justification what it does there."
                         % ", ".join(cs["js"] or []))
    for u in sorted(insecure):
        warnings.append("Unencrypted endpoint %s. Sending user data over HTTP is a Purple Copper "
                        "rejection; use HTTPS." % u)
    if remote:
        warnings.append("Possible remote or dynamic code (Manifest V3 forbids running remotely "
                        "hosted code; check each one): " + "; ".join(remote[:10]))

    facts["network_hosts"] = {h: sorted(fs) for h, fs in sorted(hosts.items())}
    facts["network_apis"] = {k: sorted(v) for k, v in sorted(network_use.items())}
    facts["page_patterns"] = patching
    facts["chrome_apis"] = {k: sorted(v) for k, v in sorted(apis.items())}

    # 6. Privacy policy placeholders (check the folder around a zip too)
    policy_files = [f for f in src.files if re.search(r"(^|/)privacy[^/]*\.(md|html?|txt)$", f, re.I)]
    facts["privacy_policy_files"] = policy_files
    for f in policy_files:
        for m in PLACEHOLDER_RE.finditer(src.text(f)):
            warnings.append("%s still has a placeholder: %s" % (f, m.group(0)))
    if not policy_files and not src.is_zip:
        notes.append("No PRIVACY file found in the folder. The store needs a public privacy "
                     "policy URL if the extension handles any user data.")

    return facts, errors, warnings, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("path", help="unpacked extension folder or upload .zip")
    ap.add_argument("--last-version", help="version currently live on the store")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = ap.parse_args()
    try:
        facts, errors, warnings, notes = inspect(args.path, args.last_version)
    except (FileNotFoundError, zipfile.BadZipFile) as e:
        print("Can't read %s: %s" % (args.path, e), file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({"facts": facts, "errors": errors, "warnings": warnings,
                          "notes": notes}, indent=2, default=list))
        return 1 if errors else 0

    f = facts
    print("Inspected %s (%s, %d files, %.0f KB)" % (f["input"], f["kind"], f["file_count"],
                                                   f["size_bytes"] / 1024))
    if "name" in f:
        print("\nMANIFEST")
        print("  name        %s (%d/%d)" % (f["name"], f["name_length"], NAME_MAX))
        print("  summary     %s (%d/%d)" % (f["summary"], f["summary_length"], SUMMARY_MAX))
        print("  version     %s   manifest_version %s   min Chrome %s" % (
            f["version"], f["manifest_version"], f["minimum_chrome_version"] or "-"))
        print("  permissions %s" % (", ".join(f["permissions"]) or "none"))
        if f["optional_permissions"]:
            print("  optional    %s" % ", ".join(f["optional_permissions"]))
        print("  hosts       %s" % (", ".join(f["host_permissions"]) or "none"))
        for cs in f["content_scripts"]:
            print("  content     %s  [%s, %s]  %s" % (", ".join(cs["matches"] or []), cs["world"],
                                                     cs["run_at"], ", ".join(cs["js"] or [])))
        if f["web_accessible_resources"]:
            print("  web_accessible_resources %s" % json.dumps(f["web_accessible_resources"]))
        if f["externally_connectable"]:
            print("  externally_connectable %s" % json.dumps(f["externally_connectable"]))
        print("\nCODE")
        print("  network APIs  %s" % (", ".join(f["network_apis"]) or "none found"))
        print("  hosts in code %s" % (", ".join(f["network_hosts"]) or "none found"))
        print("  chrome APIs   %s" % (", ".join(f["chrome_apis"]) or "none found"))
        for p in f["page_patterns"]:
            print("  page          %s" % p)
    for label, items in (("ERRORS", errors), ("WARNINGS", warnings), ("NOTES", notes)):
        if items:
            print("\n%s" % label)
            for i in items:
                print("  - %s" % i)
    print("\n%s: %d errors, %d warnings" % ("FAIL" if errors else "OK", len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
