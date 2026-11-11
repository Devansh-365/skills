#!/usr/bin/env python3
"""Check Chrome Web Store graphics before uploading them.

Usage:
    python3 check_images.py <file-or-folder> [more ...] [--json]
    python3 check_images.py <file-or-folder> --fix <out-folder> [--background "#ffffff"]

Reads each PNG or JPEG's real pixel size and whether it has an alpha channel, then matches it to
a store slot by size:

  store icon          128x128     PNG; transparent padding is expected (96x96 artwork)
  screenshot          1280x800 or 640x400; 1 to 5; no transparency
  small promo tile    440x280     PNG or JPEG; no transparency
  marquee promo tile  1400x560    PNG or JPEG; no transparency

Any other size is reported as not matching a slot. With --fix, every screenshot or promo tile
that has alpha is flattened onto --background (white by default) and written to <out-folder> as
an RGB PNG; files that already pass are copied there unchanged, so the folder is a complete set.
A wrong size is never "fixed" by stretching: re-export it at the right size. Python 3.8+,
standard library only.
Exit code: 0 when everything fits a slot, 1 when something doesn't, 2 when nothing was read.
"""

import argparse
import json
import os
import shutil
import struct
import sys
import zlib

SLOTS = {
    (128, 128): "store icon",
    (1280, 800): "screenshot",
    (640, 400): "screenshot",
    (440, 280): "small promo tile",
    (1400, 560): "marquee promo tile",
}
IMAGE_EXT = (".png", ".jpg", ".jpeg")
# Square sizes that are toolbar or manifest icons, not store uploads. Reported, never failed.
TOOLBAR_ICON_SIZES = {16, 19, 24, 32, 38, 48, 64, 96}


def png_info(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height, depth, color = struct.unpack(">IIBB", data[16:26])
    # Color types 4 (grey+alpha) and 6 (RGBA) carry alpha. A tRNS chunk adds transparency to
    # types 0, 2 and 3.
    alpha = color in (4, 6)
    pos = 8
    while pos + 8 <= len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        if kind == b"tRNS":
            alpha = True
        if kind in (b"IDAT", b"IEND"):
            break
        pos += 12 + length
    names = {0: "greyscale", 2: "RGB", 3: "palette", 4: "greyscale+alpha", 6: "RGBA"}
    return {"format": "PNG", "width": width, "height": height, "alpha": alpha,
            "color": "%s, %d-bit" % (names.get(color, "type %d" % color), depth)}


def jpeg_info(data):
    if data[:2] != b"\xff\xd8":
        return None
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        marker = data[pos + 1]
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return {"format": "JPEG", "width": width, "height": height, "alpha": False,
                    "color": "%d components" % data[pos + 9]}
        pos += 2 + length
    return None


def check(path):
    with open(path, "rb") as f:
        data = f.read()
    info = png_info(data) or jpeg_info(data)
    result = {"file": path, "bytes": len(data)}
    if not info:
        result.update(ok=False, problems=["not a PNG or JPEG the store accepts"])
        return result
    result.update(info)
    slot = SLOTS.get((info["width"], info["height"]))
    result["slot"] = slot
    problems = []
    if not slot and info["width"] == info["height"] and info["width"] in TOOLBAR_ICON_SIZES:
        result["slot"] = "toolbar icon (not a store upload)"
    elif not slot:
        problems.append("%dx%d doesn't match any store slot" % (info["width"], info["height"]))
    elif slot == "store icon":
        if info["format"] != "PNG":
            problems.append("the store icon should be a PNG")
        elif not info["alpha"]:
            result["note"] = ("no transparency: the store will put it in a frame with 12px "
                              "rounded corners; transparent padding around 96x96 artwork is "
                              "the recommended layout")
    elif info["alpha"]:
        problems.append("has an alpha channel; flatten it onto an opaque background "
                        "(the dashboard rejects transparent %ss)" % slot)
    if slot == "screenshot" and (info["width"], info["height"]) == (640, 400):
        result["note"] = "640x400 is accepted; 1280x800 is preferred"
    result["ok"] = not problems
    result["problems"] = problems
    return result


def _paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    return a if pa <= pb and pa <= pc else (b if pb <= pc else c)


def decode_png(data):
    """Decode an 8-bit, non-interlaced PNG to (width, height, rows of RGBA bytes)."""
    width, height, depth, color, _, _, interlace = struct.unpack(">IIBBBBB", data[16:29])
    if depth != 8 or interlace:
        raise ValueError("only 8-bit, non-interlaced PNGs can be flattened here "
                         "(depth %d, interlace %d)" % (depth, interlace))
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color]
    idat, palette, trns, pos = b"", b"", b"", 8
    while pos + 8 <= len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        body = data[pos + 8:pos + 8 + length]
        if kind == b"IDAT":
            idat += body
        elif kind == b"PLTE":
            palette = body
        elif kind == b"tRNS":
            trns = body
        elif kind == b"IEND":
            break
        pos += 12 + length
    raw = zlib.decompress(idat)
    stride = width * channels
    rows, prev, i = [], bytearray(stride), 0
    for _ in range(height):
        f = raw[i]
        line = bytearray(raw[i + 1:i + 1 + stride])
        i += 1 + stride
        for x in range(stride):
            a = line[x - channels] if x >= channels else 0
            b = prev[x]
            c = prev[x - channels] if x >= channels else 0
            if f == 1:
                line[x] = (line[x] + a) & 255
            elif f == 2:
                line[x] = (line[x] + b) & 255
            elif f == 3:
                line[x] = (line[x] + ((a + b) >> 1)) & 255
            elif f == 4:
                line[x] = (line[x] + _paeth(a, b, c)) & 255
        prev = line
        rgba = bytearray()
        for x in range(width):
            px = line[x * channels:(x + 1) * channels]
            if color == 6:
                rgba += px
            elif color == 2:
                key = trns and struct.unpack(">HHH", trns[:6]) == tuple(px)
                rgba += px + bytes([0 if key else 255])
            elif color == 4:
                rgba += bytes([px[0]] * 3 + [px[1]])
            elif color == 0:
                key = trns and struct.unpack(">H", trns[:2])[0] == px[0]
                rgba += bytes([px[0]] * 3 + [0 if key else 255])
            else:
                k = px[0]
                rgba += palette[k * 3:k * 3 + 3] + bytes([trns[k] if k < len(trns) else 255])
        rows.append(rgba)
    return width, height, rows


def write_rgb_png(path, width, height, rows):
    def chunk(kind, body):
        return (struct.pack(">I", len(body)) + kind + body +
                struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF))
    raw = b"".join(b"\x00" + bytes(r) for r in rows)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" +
                chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)) +
                chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def flatten(src, dst, background):
    """Composite a PNG onto an opaque background colour and save it as RGB."""
    with open(src, "rb") as f:
        width, height, rows = decode_png(f.read())
    br, bg, bb = background
    out = []
    for r in rows:
        line = bytearray()
        for x in range(0, len(r), 4):
            a = r[x + 3]
            line += bytes(((r[x] * a + br * (255 - a)) // 255,
                           (r[x + 1] * a + bg * (255 - a)) // 255,
                           (r[x + 2] * a + bb * (255 - a)) // 255))
        out.append(line)
    write_rgb_png(dst, width, height, out)


def parse_colour(text):
    t = text.lstrip("#")
    if len(t) == 3:
        t = "".join(ch * 2 for ch in t)
    if len(t) != 6:
        raise argparse.ArgumentTypeError("use a hex colour such as #ffffff")
    return tuple(int(t[i:i + 2], 16) for i in (0, 2, 4))


def fix(results, out_dir, background):
    """Write a complete, fixed set to out_dir. Returns lines describing what was done."""
    os.makedirs(out_dir, exist_ok=True)
    done = []
    for r in results:
        name = os.path.basename(r["file"])
        dst = os.path.join(out_dir, name)
        if os.path.abspath(dst) == os.path.abspath(r["file"]):
            done.append("skipped %s: --fix folder must differ from the source" % name)
            continue
        alpha_only = r.get("problems") and all("alpha channel" in p for p in r["problems"])
        if alpha_only and r.get("format") == "PNG":
            try:
                flatten(r["file"], dst, background)
                done.append("flattened %s onto #%02x%02x%02x" % ((name,) + tuple(background)))
            except ValueError as e:
                done.append("couldn't flatten %s: %s" % (name, e))
        elif r.get("ok"):
            shutil.copy2(r["file"], dst)
            done.append("copied %s (already fine)" % name)
        else:
            done.append("not fixed %s: %s; re-export it" % (name, "; ".join(r.get("problems", []))))
    return done


def collect(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if not d.startswith(".")]
                files += [os.path.join(root, n) for n in sorted(names)
                          if n.lower().endswith(IMAGE_EXT)]
        else:
            files.append(p)
    return files


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("paths", nargs="+", help="image files or folders")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--fix", metavar="OUT_DIR",
                    help="write a fixed set here: flatten alpha, copy files that already pass")
    ap.add_argument("--background", type=parse_colour, default=(255, 255, 255),
                    help="colour to flatten alpha onto (default #ffffff)")
    args = ap.parse_args()
    files = collect(args.paths)
    results = []
    for f in files:
        try:
            results.append(check(f))
        except OSError as e:
            results.append({"file": f, "ok": False, "problems": [str(e)]})
    if not results:
        print("No PNG or JPEG files found.", file=sys.stderr)
        return 2

    shots = [r for r in results if r.get("slot") == "screenshot"]
    summary = []
    if not shots:
        summary.append("No screenshots found: the store needs at least one (1280x800 or 640x400).")
    elif len(shots) > 5:
        summary.append("%d screenshots found; the store takes at most 5." % len(shots))
    if not any(r.get("slot") == "store icon" for r in results):
        summary.append("No 128x128 store icon found (it can also come from the zip's icons).")

    fixed = []
    if args.fix:
        fixed = fix(results, args.fix, args.background)
        recheck = [check(os.path.join(args.fix, n)) for n in sorted(os.listdir(args.fix))
                   if n.lower().endswith(IMAGE_EXT)]

    if args.json:
        out = {"images": results, "set_notes": summary}
        if args.fix:
            out.update(fixed=fixed, fixed_images=recheck)
        print(json.dumps(out, indent=2))
    else:
        for r in results:
            dims = "%dx%d" % (r["width"], r["height"]) if "width" in r else "?"
            status = "ok  " if r["ok"] else "FAIL"
            alpha = "alpha" if r.get("alpha") else "opaque"
            print("%s %-40s %-10s %-5s %-7s %s" % (status, os.path.relpath(r["file"]), dims,
                                                   r.get("format", "?"), alpha,
                                                   r.get("slot") or "-"))
            for p in r.get("problems", []):
                print("       - %s" % p)
            if r.get("note"):
                print("       note: %s" % r["note"])
        for s in summary:
            print("set: %s" % s)
        bad = sum(1 for r in results if not r["ok"])
        print("\n%s: %d images, %d with problems" % ("FAIL" if bad else "OK", len(results), bad))
        if args.fix:
            print("\nFIX -> %s" % args.fix)
            for line in fixed:
                print("  %s" % line)
            still = [os.path.basename(r["file"]) for r in recheck if not r["ok"]]
            print("  %d images in the fixed set, %d still with problems%s" % (
                len(recheck), len(still), (": " + ", ".join(still)) if still else ""))
    if args.fix:
        return 1 if any(not r["ok"] for r in recheck) or len(recheck) < len(results) else 0
    return 1 if any(not r["ok"] for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
