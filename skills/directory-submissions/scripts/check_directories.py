#!/usr/bin/env python3
"""Check directories and listings without a browser. Standard library only.

Two modes:

  catalog   Is each directory still alive? Reads a CSV with name,url columns
            (references/directory-urls.csv) and reports one status per row:
            OK, MOVED (redirects to another domain), PARKED (domain for sale),
            CLOSED (the page says it shut down or paused), BLOCKED (403/429,
            bot protection: check by hand), DEAD (no DNS or no connection),
            ERROR (5xx or other failure).

  listings  Is each live listing's link to the product followed? Reads a CSV
            with name,listing_url columns (the tracker works) and the product
            domain, then reports the rel of every <a> that points at the product:
            FOLLOW, NOFOLLOW (nofollow, ugc or sponsored), NOT_FOUND (no link in
            the raw HTML; the page may render it with JavaScript, so open it in
            the browser before you trust this), NOT_LIVE (404, not approved yet
            or removed), or the fetch failure.

Usage:
  python3 check_directories.py catalog references/directory-urls.csv
  python3 check_directories.py listings tracker.csv --product example.com
  Add --json out.json to save the rows, --workers N to change concurrency.

A BLOCKED or ERROR row is not proof a directory is gone. Only DEAD and PARKED
are strong signals, and even those deserve one manual look before you delete
an entry.
"""
import argparse
import csv
import json
import re
import socket
import ssl
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import urlparse

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
TIMEOUT = 20
MAX_BYTES = 1_500_000

PARKED = re.compile(
    r"domain (?:name )?is for sale|buy this domain|this domain (?:may be|is) for sale|"
    r"hugedomains|afternic|sedoparking|dan\.com/buy|parkingcrew|domain parking",
    re.I)
CLOSED = re.compile(
    r"(?:we(?:'ve| have)|has|have) (?:shut down|closed down|sunset)|is shutting down|"
    r"no longer accepting (?:new )?submissions|submissions are (?:currently )?(?:paused|closed)|"
    r"paused (?:new )?submissions",
    re.I)


def root(host):
    host = (host or "").lower().split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    return host


def fetch(url):
    """Return (status, final_url, text, error)."""
    if not re.match(r"https?://", url):
        url = "https://" + url
    host = urlparse(url).hostname
    try:
        socket.getaddrinfo(host, 443)
    except socket.gaierror:
        return None, url, "", "DNS"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as r:
            raw = r.read(MAX_BYTES)
            charset = r.headers.get_content_charset() or "utf-8"
            return r.status, r.geturl(), raw.decode(charset, "replace"), None
    except urllib.error.HTTPError as e:
        body = ""
        try:
            body = e.read(200_000).decode("utf-8", "replace")
        except Exception:
            pass
        return e.code, e.geturl() or url, body, None
    except (urllib.error.URLError, ssl.SSLError, ConnectionError, socket.timeout, TimeoutError) as e:
        reason = getattr(e, "reason", e)
        return None, url, "", type(reason).__name__ + ": " + str(reason)[:80]
    except Exception as e:  # keep one bad row from stopping the run
        return None, url, "", type(e).__name__ + ": " + str(e)[:80]


def title_of(text):
    m = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip()[:70] if m else ""


def check_catalog_row(row):
    name, url = row.get("name", "").strip(), row.get("url", "").strip()
    if not url:
        return {"name": name, "url": "", "status": "NO_URL", "detail": "no address in the CSV"}
    code, final, text, err = fetch(url)
    out = {"name": name, "url": url, "http": code, "final_url": final, "title": title_of(text)}
    want, got = root(urlparse(url if "//" in url else "https://" + url).hostname), root(urlparse(final).hostname)
    if err == "DNS":
        out.update(status="DEAD", detail="domain does not resolve")
    elif err:
        out.update(status="DEAD" if "refused" in err.lower() else "ERROR", detail=err)
    elif PARKED.search(text[:200_000]):
        out.update(status="PARKED", detail="page looks like a domain sale or parking page")
    elif code in (401, 403, 429) or (code == 503 and re.search(r"cloudflare|captcha|challenge", text, re.I)):
        out.update(status="BLOCKED", detail=f"HTTP {code}, bot protection; check by hand")
    elif code and code >= 400:
        out.update(status="ERROR", detail=f"HTTP {code}")
    elif got and want and got != want and not got.endswith("." + want) and not want.endswith("." + got):
        out.update(status="MOVED", detail=f"redirects to {got}")
    else:
        m = CLOSED.search(text)
        if m:
            out.update(status="CLOSED", detail='page says "' + m.group(0) + '"')
        else:
            out.update(status="OK", detail="")
    return out


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            a = dict(attrs)
            if a.get("href"):
                self.links.append((a["href"], (a.get("rel") or "").lower()))


def check_listing_row(row, product):
    name = (row.get("name") or row.get("Directory") or "").strip()
    url = (row.get("listing_url") or row.get("Listing URL") or row.get("url") or "").strip()
    if not url.startswith("http"):
        return None
    code, final, text, err = fetch(url)
    out = {"name": name, "listing_url": url, "http": code}
    if code in (404, 410):
        out.update(status="NOT_LIVE", detail=f"HTTP {code}; not approved yet or removed")
        return out
    if err or not code or code >= 400:
        out.update(status="FETCH_FAILED", detail=err or f"HTTP {code}")
        return out
    p = LinkParser()
    try:
        p.feed(text)
    except Exception:
        pass
    hits = [(h, rel) for h, rel in p.links if product in root(urlparse(h).hostname or "")]
    if not hits:
        out.update(status="NOT_FOUND", detail="no link to the product in raw HTML; check in the browser")
    elif any(not re.search(r"nofollow|ugc|sponsored", rel) for _, rel in hits):
        out.update(status="FOLLOW", detail=f"{len(hits)} link(s); e.g. {hits[0][0][:60]}")
    else:
        out.update(status="NOFOLLOW", detail="rel=" + hits[0][1])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["catalog", "listings"])
    ap.add_argument("csv")
    ap.add_argument("--product", help="product domain for listings mode, e.g. example.com")
    ap.add_argument("--json", help="write the rows to this JSON file")
    ap.add_argument("--workers", type=int, default=12)
    args = ap.parse_args()

    with open(args.csv, newline="") as f:
        rows = list(csv.DictReader(f))

    if args.mode == "listings":
        if not args.product:
            sys.exit("listings mode needs --product example.com")
        product = root(args.product)
        with ThreadPoolExecutor(args.workers) as ex:
            results = [r for r in ex.map(lambda r: check_listing_row(r, product), rows) if r]
    else:
        with ThreadPoolExecutor(args.workers) as ex:
            results = list(ex.map(check_catalog_row, rows))

    order = ["DEAD", "PARKED", "CLOSED", "MOVED", "ERROR", "BLOCKED", "NO_URL", "NOFOLLOW",
             "NOT_FOUND", "NOT_LIVE", "FETCH_FAILED", "FOLLOW", "OK"]
    results.sort(key=lambda r: (order.index(r["status"]) if r["status"] in order else 99, r["name"].lower()))
    counts = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    print("| Name | Status | Detail |\n|---|---|---|")
    for r in results:
        print(f"| {r['name']} | {r['status']} | {r.get('detail', '')} |")
    print("\n" + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items(), key=lambda kv: order.index(kv[0]) if kv[0] in order else 99)))
    if args.json:
        with open(args.json, "w") as f:
            json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
