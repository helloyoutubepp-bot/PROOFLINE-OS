#!/usr/bin/env python3
"""
PROOFLINE OS — deterministic image fingerprint decoder (Layer A of visual memory).

Part of the visual memory system defined in
workflow/IMAGE_INTAKE_AND_VISUAL_MEMORY.md. The visual memory is a single
file: memory/visual/VISUAL_MEMORY.md.

This tool WRITES NOTHING. For every image passed to it, it computes and prints
the deterministic Layer A facts so the assistant can copy them into that
image's decode section in the memory file:

  - SHA-256 hash (dedupe + integrity anchor)
  - Container format, pixel dimensions, aspect ratio
    (stdlib magic-byte parsers: PNG, JPEG, GIF, WEBP)
  - Dominant color palette + Proofline signal-accent flags
    (optional; requires Pillow: `pip install Pillow`)

It also reads the memory file and reports whether each image's hash already
has a decode section (duplicate resolution).

Usage:
  python3 tools/decode_images.py IMAGE [IMAGE ...] [options]

Options:
  --memory PATH     Visual memory file to check for duplicates
                    (default: <repo>/memory/visual/VISUAL_MEMORY.md)
  --json            Print a single JSON object instead of human-readable text
  --no-palette      Skip color analysis even if Pillow is available

Exit codes:
  0  all inputs processed
  1  usage or internal error
  2  one or more input files could not be read
"""

import argparse
import hashlib
import json
import os
import re
import struct
import sys
from datetime import datetime, timezone

TOOL_VERSION = "decode_images.py@1.1"
SCHEMA = "proofline-decode-layer-a/v1"

COLOR_TYPES = {0: "grayscale", 2: "RGB", 3: "palette", 4: "grayscale+alpha", 6: "RGBA"}

IMG_HEADING_RE = re.compile(r"^##\s+(IMG-\d{8}-\d+)[^\n]*")
SHA256_RE = re.compile(r"\b([0-9a-f]{64})\b")


# --------------------------------------------------------------------------
# Deterministic layer: stdlib parsers
# --------------------------------------------------------------------------

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def sniff_format(data):
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    if data[:2] == b"\xff\xd8":
        return "jpeg"
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return "gif"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "webp"
    if data[:4] in (b"II*\x00", b"MM\x00*"):
        return "tiff"
    if data[:2] == b"BM":
        return "bmp"
    return "unknown"


def png_info(data):
    try:
        w, h = struct.unpack(">II", data[16:24])
        return {"format": "png", "width": w, "height": h,
                "bit_depth": data[24],
                "color_type": COLOR_TYPES.get(data[25], str(data[25]))}
    except Exception:
        return {"format": "png", "width": None, "height": None,
                "bit_depth": None, "color_type": None}


def jpeg_info(data):
    n = len(data)
    i = 2
    while i + 9 < n:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker == 0xFF:  # fill byte
            i += 1
            continue
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:  # standalone markers
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            try:
                precision = data[i + 4]
                h = struct.unpack(">H", data[i + 5:i + 7])[0]
                w = struct.unpack(">H", data[i + 7:i + 9])[0]
                return {"format": "jpeg", "width": w, "height": h,
                        "bit_depth": precision, "color_type": None}
            except Exception:
                break
        i += 2 + seg_len
    return {"format": "jpeg", "width": None, "height": None,
            "bit_depth": None, "color_type": None}


def gif_info(data):
    try:
        w, h = struct.unpack("<HH", data[6:10])
        return {"format": "gif", "width": w, "height": h,
                "bit_depth": None, "color_type": None}
    except Exception:
        return {"format": "gif", "width": None, "height": None,
                "bit_depth": None, "color_type": None}


def webp_info(data):
    result = {"format": "webp", "width": None, "height": None,
              "bit_depth": None, "color_type": None}
    try:
        fourcc = data[12:16]

        def payload(off):
            size = struct.unpack("<I", data[off + 4:off + 8])[0]
            return data[off + 8:off + 8 + size]

        if fourcc == b"VP8X":
            p = payload(12)
            result["width"] = 1 + (p[4] | (p[5] << 8) | (p[6] << 16))
            result["height"] = 1 + (p[7] | (p[8] << 8) | (p[9] << 16))
        elif fourcc == b"VP8 ":
            p = payload(12)
            result["width"] = (p[6] | (p[7] << 8)) & 0x3FFF
            result["height"] = (p[8] | (p[9] << 8)) & 0x3FFF
        elif fourcc == b"VP8L":
            p = payload(12)
            if p and p[0] == 0x2F:
                bits = int.from_bytes(p[1:5], "little")
                result["width"] = (bits & 0x3FFF) + 1
                result["height"] = ((bits >> 14) & 0x3FFF) + 1
    except Exception:
        pass
    return result


def container_info(path, fmt):
    parsers = {"png": png_info, "jpeg": jpeg_info, "gif": gif_info, "webp": webp_info}
    parser = parsers.get(fmt)
    if parser is None:
        return {"format": fmt, "width": None, "height": None,
                "bit_depth": None, "color_type": None}
    with open(path, "rb") as fh:
        head = fh.read(1 << 20)
    return parser(head)


# --------------------------------------------------------------------------
# Optional palette layer (Pillow)
# --------------------------------------------------------------------------

def hex_to_rgb(h):
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def is_hot_red(r, g, b):
    """Hot red signal (Channel Bible §10): critical evidence, contradictions,
    warnings, key dates."""
    return r >= 150 and g <= 80 and b <= 80 and r >= 2 * g and r >= 2 * b


def is_mustard(r, g, b):
    """Restrained mustard yellow secondary (Channel Bible §10): saturated warm
    yellow, from bright (#D4A017-family) down to muted ochre stamps. The
    b <= 0.55*g ratio is the discriminator: paper/sepia/tan tones all sit
    above b/g ~0.6, ochre and mustard ink below."""
    return r >= 120 and 85 <= g <= 210 and b <= 0.55 * g and r > g


def detect_signals(hex_colors):
    hot_red = mustard = False
    for h in hex_colors:
        try:
            r, g, b = hex_to_rgb(h)
        except Exception:
            continue
        if is_hot_red(r, g, b):
            hot_red = True
        if is_mustard(r, g, b):
            mustard = True
    return {"hot_red_present": hot_red, "mustard_yellow_present": mustard}


def signal_pixel_coverage(rgb):
    """Scan downsampled pixels so small accents (red string, stamp, mustard
    highlight) are detected even when they miss the top-8 quantized palette."""
    try:
        raw = rgb.tobytes()  # RGB mode: R,G,B triples
    except Exception:
        return None
    red_n = mustard_n = total = 0
    for i in range(0, len(raw) - 2, 3):
        total += 1
        r, g, b = raw[i], raw[i + 1], raw[i + 2]
        if is_hot_red(r, g, b):
            red_n += 1
        elif is_mustard(r, g, b):
            mustard_n += 1
    if not total:
        return None
    return {"hot_red_coverage_pct": round(100.0 * red_n / total, 2),
            "mustard_coverage_pct": round(100.0 * mustard_n / total, 2)}


def palette_info(path, max_colors=8):
    try:
        from PIL import Image
    except ImportError:
        return {"status": "unavailable",
                "reason": "Pillow not installed; run `pip install Pillow` for palette extraction"}
    try:
        with Image.open(path) as im:
            rgb = im.convert("RGB")
            rgb.thumbnail((96, 96))
            # Signal accents are often thin (string, stamp outlines) and vanish
            # at 96px; scan them on a larger 800px sample instead.
            sig_img = im.convert("RGB")
            sig_img.thumbnail((800, 800))
            q = rgb.quantize(colors=max_colors, method=Image.Quantize.MEDIANCUT)
            pal = q.getpalette()
            counts = sorted(q.getcolors() or [], reverse=True)
            total = max(rgb.width * rgb.height, 1)
            colors = []
            for cnt, idx in counts:
                r, g, b = pal[idx * 3: idx * 3 + 3]
                colors.append({"hex": f"#{r:02X}{g:02X}{b:02X}",
                               "coverage_pct": round(100.0 * cnt / total, 1)})
            palette_signals = detect_signals([c["hex"] for c in colors])
            coverage = signal_pixel_coverage(sig_img) or {}
            hot_red = palette_signals["hot_red_present"] or coverage.get("hot_red_coverage_pct", 0) >= 0.05
            mustard = palette_signals["mustard_yellow_present"] or coverage.get("mustard_coverage_pct", 0) >= 0.05
            return {"status": "ok",
                    "palette": colors,
                    "signals": {
                        "hot_red_present": hot_red,
                        "mustard_yellow_present": mustard,
                        "hot_red_coverage_pct": coverage.get("hot_red_coverage_pct"),
                        "mustard_coverage_pct": coverage.get("mustard_coverage_pct"),
                        "note": "heuristic match against Proofline signal palette (Channel Bible §10); "
                                "coverage is a pixel scan over an 800px downsample so thin accents survive",
                    }}
    except Exception as exc:  # unreadable/corrupt via Pillow
        return {"status": "error", "reason": str(exc)}


# --------------------------------------------------------------------------
# Duplicate resolution against the single memory file
# --------------------------------------------------------------------------

def load_memory_hashes(memory_path):
    """Map sha256 -> IMG ID by scanning decode sections in the memory file.
    Returns (mapping, file_found). Unreadable memory degrades to no mapping."""
    mapping = {}
    file_found = os.path.isfile(memory_path)
    if not file_found:
        return mapping, False
    current = None
    try:
        with open(memory_path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                m = IMG_HEADING_RE.match(line)
                if m:
                    current = m.group(1)
                    continue
                hm = SHA256_RE.search(line)
                if hm and current:
                    mapping.setdefault(hm.group(1), current)
    except OSError:
        return {}, file_found
    return mapping, file_found


# --------------------------------------------------------------------------
# Record assembly + CLI
# --------------------------------------------------------------------------

def default_repo_root():
    here = os.path.dirname(os.path.abspath(__file__))
    parent = os.path.dirname(here)  # .../PROOFLINE-OS when run from tools/
    if os.path.isdir(os.path.join(parent, "memory")):
        return parent
    return os.getcwd()


def build_record(path, digest):
    fmt = sniff_format(open(path, "rb").read(16))
    container = container_info(path, fmt)
    aspect = None
    if container.get("width") and container.get("height"):
        aspect = round(container["width"] / container["height"], 3)
    return {
        "schema": SCHEMA,
        "sha256": digest,
        "sha256_16": digest[:16],
        "file": {
            "name": os.path.basename(path),
            "path": os.path.abspath(path),
            "bytes": os.path.getsize(path),
        },
        "container": container,
        "aspect_ratio": aspect,
        "palette": palette_info(path),
        "decoded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tool": TOOL_VERSION,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Deterministic Layer A image decoder for the PROOFLINE visual memory system. "
                    "Prints facts for the decode section; writes nothing.")
    ap.add_argument("images", nargs="+", help="image file(s) to decode")
    ap.add_argument("--memory", default=None,
                    help="visual memory file to check for duplicates "
                         "(default: <repo>/memory/visual/VISUAL_MEMORY.md)")
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument("--no-palette", action="store_true")
    args = ap.parse_args(argv)

    repo_root = default_repo_root()
    memory_path = args.memory or os.path.join(repo_root, "memory", "visual", "VISUAL_MEMORY.md")
    mem_hashes, mem_found = load_memory_hashes(memory_path)
    if args.no_palette:
        pass  # palette_info is still called per record; honor flag below

    records, errors = [], []
    for path in args.images:
        if not os.path.isfile(path):
            errors.append({"file": path, "error": "not a readable file"})
            continue
        try:
            digest = sha256_file(path)
            rec = build_record(path, digest)
            if args.no_palette:
                rec["palette"] = {"status": "skipped (--no-palette)"}
            rec["in_memory"] = digest in mem_hashes
            rec["memory_record"] = mem_hashes.get(digest)
            rec["source_file_arg"] = path
            records.append(rec)
        except Exception as exc:
            errors.append({"file": path, "error": str(exc)})

    if args.as_json:
        print(json.dumps({"memory_file": memory_path,
                          "memory_file_found": mem_found,
                          "records": records, "errors": errors}, indent=2))
    else:
        if not mem_found:
            print(f"note: memory file not found at {memory_path}; "
                  f"duplicate check skipped (no known hashes)\n")
        for rec in records:
            c = rec["container"]
            dims = f"{c['width']}x{c['height']}" if c.get("width") else "unknown"
            print(f"── {rec['file']['name']}")
            print(f"   sha256      : {rec['sha256']}")
            print(f"   format      : {c['format']}  dims: {dims}  aspect: {rec['aspect_ratio']}  bytes: {rec['file']['bytes']}")
            pal = rec.get("palette") or {}
            if pal.get("status") == "ok":
                chips = ", ".join(f"{p['hex']}({p['coverage_pct']}%)" for p in pal["palette"])
                sig = pal["signals"]
                print(f"   palette     : {chips}")
                print(f"   signals     : hot_red={sig['hot_red_present']} ({sig.get('hot_red_coverage_pct')}% px), "
                      f"mustard={sig['mustard_yellow_present']} ({sig.get('mustard_coverage_pct')}% px)")
            else:
                print(f"   palette     : {pal.get('status', 'n/a')} — {pal.get('reason', '')}")
            if rec["in_memory"]:
                print(f"   memory      : ALREADY DECODED as {rec['memory_record']} — reuse that section, do not duplicate")
            else:
                print(f"   memory      : not in memory — append a new section (IMG ID from date + sequence)")
        for err in errors:
            print(f"!! ERROR {err['file']}: {err['error']}", file=sys.stderr)
        if records:
            dupes = sum(1 for r in records if r["in_memory"])
            print(f"\n{len(records)} image(s) processed, {dupes} already in memory, "
                  f"{len(errors)} error(s).")
            print("Next: copy these Layer A facts into a section appended to "
                  "memory/visual/VISUAL_MEMORY.md (templates/IMAGE_DECODE.md), "
                  "complete Layers B-G, and update the consolidated sections.")

    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main())