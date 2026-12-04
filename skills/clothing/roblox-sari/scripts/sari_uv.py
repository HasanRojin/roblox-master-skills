#!/usr/bin/env python3
"""Assemble/audit native Roblox sari Shirt/Pants ownership. Requires Pillow."""
from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
UV = json.loads((ROOT / "references" / "uv-layout.json").read_text(encoding="utf-8"))
SIZE = (UV["canvas"]["width"], UV["canvas"]["height"])


def load_native(path: str | Path) -> Image.Image:
    path = Path(path)
    with path.open("rb") as stream:
        header = stream.read(26)
    with Image.open(path) as source:
        if source.format != "PNG" or source.size != SIZE or source.mode != "RGBA":
            raise ValueError(f"{path}: expected native 585x559 RGBA PNG; got "
                             f"{source.format}, {source.size}, {source.mode}")
        if len(header) < 26 or header[24:26] != bytes((8, 6)):
            raise ValueError(f"{path}: expected 8-bit true-colour RGBA PNG")
        return source.copy()


def body_rects():
    return list(UV["torso"].values())


def leg_rects():
    return list(UV["right_limb"].values()) + list(UV["left_limb"].values())


def sleeve_rects(length):
    height = UV["sleeves"][length]["side_height"]
    rects = []
    for key in ("right_limb", "left_limb"):
        limb = UV[key]
        rects.append(limb["up"])
        for face in ("front", "back", "left", "right"):
            x, y, width, _ = limb[face]
            rects.append([x, y, width, height])
    return rects


def mask(rects, bleed=0):
    output = Image.new("L", SIZE, 0)
    draw = ImageDraw.Draw(output)
    for x, y, width, height in rects:
        draw.rectangle((max(0, x-bleed), max(0, y-bleed),
                        min(SIZE[0]-1, x+width-1+bleed),
                        min(SIZE[1]-1, y+height-1+bleed)), fill=255)
    return output


def count_nonopaque(image, region):
    return sum(a != 255 and m != 0
               for a, m in zip(image.getchannel("A").tobytes(), region.tobytes()))


def outside_visible(image, allowed):
    return sum(a != 0 and m == 0
               for a, m in zip(image.getchannel("A").tobytes(), allowed.tobytes()))


def edge_diagnostics(pants):
    pixels = pants.load()
    groups = {"front_hip": [], "body_sides": []}
    for u in range(128):
        leg_x = 217 + u if u < 64 else 308 + u - 64
        groups["front_hip"].append((pixels[231+u, 201], pixels[leg_x, 355]))
    for first, second in UV["torso_side_joins"]:
        for y in range(74, 202):
            groups["body_sides"].append((pixels[first, y], pixels[second, y]))
    result = {}
    for label, pairs in groups.items():
        opaque = [(a, b) for a, b in pairs if a[3] >= 240 and b[3] >= 240]
        errors = [abs(a[c]-b[c]) for a, b in opaque for c in range(3)]
        result[label] = {
            "compared_pairs": len(opaque),
            "rgb_mean_absolute_error": round(sum(errors)/len(errors), 3) if errors else None,
            "rgb_max_error": max(errors) if errors else None,
        }
    return result


def audit_images(shirt, pants, length, waist):
    issues = []
    shirt_alpha = shirt.getchannel("A")
    torso_visible = sum(a != 0 for a in shirt_alpha.crop((0, 0, 585, 278)).tobytes())
    sleeve_missing = count_nonopaque(shirt, mask(sleeve_rects(length)))
    shirt_extra = outside_visible(shirt, mask(sleeve_rects(length), bleed=1))
    legs_missing = count_nonopaque(pants, mask(leg_rects()))
    pants_extra = outside_visible(pants, mask(body_rects()+leg_rects(), bleed=1))
    nx, ny, nw, nh = UV["neck_allowance"]
    allowed_holes = Image.new("L", SIZE, 0)
    draw = ImageDraw.Draw(allowed_holes)
    draw.rectangle((nx, ny, nx+nw-1, ny+nh-1), fill=255)
    if waist == "exposed":
        for name in ("right", "front", "left", "back"):
            x, y, w, h = UV["torso"][name]
            draw.rectangle((x, 140, x+w-1, 201), fill=255)
    required_body = mask(body_rects())
    required_body_pixels = [
        255 if needed and not hole else 0
        for needed, hole in zip(required_body.tobytes(), allowed_holes.tobytes())
    ]
    required_body.putdata(required_body_pixels)
    body_missing = count_nonopaque(pants, required_body)
    waist_rects = []
    for name in ("right", "front", "left", "back"):
        x, y, w, h = UV["torso"][name]
        waist_rects.append([x, 140, w, 62])
    waist_missing = count_nonopaque(pants, mask(waist_rects))
    neck_clear = sum(a < 32 for a in pants.getchannel("A").crop(
        (nx, ny, nx+nw, ny+nh)).tobytes())
    for count, message in (
        (torso_visible, "Shirt torso must be entirely transparent"),
        (sleeve_missing, "Missing/partial-alpha cloth in a required sleeve face"),
        (shirt_extra, "Shirt cloth exists outside sleeves (or below the intended cuff)"),
        (legs_missing, "Missing/partial-alpha cloth on a required sari leg or cap"),
        (pants_extra, "Pants artwork outside the native sari faces and 1px bleed"),
        (body_missing, "Missing body cloth outside the allowed neck/waist opening"),
    ):
        if count:
            issues.append(f"{message}: {count} pixels")
    if waist == "covered" and waist_missing:
        issues.append(f"Covered waist has {waist_missing} nonopaque pixels")
    if neck_clear < 8:
        issues.append("No real transparent neck opening detected")
    return {
        "size": list(SIZE), "mode": "RGBA", "sleeve_length": length, "waist": waist,
        "shirt_visible_torso_pixels": torso_visible,
        "shirt_missing_sleeve_pixels": sleeve_missing,
        "shirt_visible_outside_sleeves": shirt_extra,
        "pants_missing_leg_pixels": legs_missing,
        "pants_visible_outside_faces": pants_extra,
        "pants_missing_required_body_pixels": body_missing,
        "waist_nonopaque_pixels": waist_missing,
        "neck_clear_pixels": neck_clear,
        "edge_diagnostics": edge_diagnostics(pants),
        "issues": issues, "passed": not issues,
    }


def copy_faces(target, source, rects):
    for x, y, width, height in rects:
        box = (x, y, x+width, y+height)
        target.paste(source.crop(box), (x, y))


def add_bleed(image, rects):
    # Sample immutable face edges; do not change a neck cut or an interior pixel.
    source = image.copy()
    original, target = source.load(), image.load()
    protected = mask(rects).load()
    for left, top, width, height in rects:
        right, bottom = left+width-1, top+height-1
        for y in range(max(0, top-1), min(SIZE[1]-1, bottom+1)+1):
            for x in range(max(0, left-1), min(SIZE[0]-1, right+1)+1):
                if protected[x, y] or original[x, y][3]:
                    continue
                pixel = original[max(left, min(right, x)), max(top, min(bottom, y))]
                if pixel[3]:
                    target[x, y] = pixel


def separate(args):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", args.stem):
        raise ValueError("--stem must contain only letters, digits, hyphens or underscores")
    upper, lower = load_native(args.upper), load_native(args.lower)
    sleeves = load_native(args.sleeves) if args.sleeves else upper
    shirt, pants = Image.new("RGBA", SIZE), Image.new("RGBA", SIZE)
    copy_faces(pants, upper, body_rects())
    copy_faces(pants, lower, leg_rects())
    copy_faces(shirt, sleeves, sleeve_rects(args.sleeve_length))
    add_bleed(shirt, sleeve_rects(args.sleeve_length))
    add_bleed(pants, body_rects()+leg_rects())
    report = audit_images(shirt, pants, args.sleeve_length, args.waist)
    if not report["passed"]:
        print(json.dumps(report, indent=2))
        return 1
    directory = Path(args.out_dir)
    directory.mkdir(parents=True, exist_ok=True)
    shirt_path = directory / (args.stem+"-shirt.png")
    pants_path = directory / (args.stem+"-pants.png")
    if (shirt_path.exists() or pants_path.exists()) and not args.overwrite:
        raise ValueError("Output exists; choose a new stem/directory or explicitly use --overwrite")
    shirt.save(shirt_path)
    pants.save(pants_path)
    report["outputs"] = {"shirt": str(shirt_path.resolve()), "pants": str(pants_path.resolve())}
    print(json.dumps(report, indent=2))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    separate_parser = commands.add_parser("separate", help="Transfer native torso into sari Pants")
    separate_parser.add_argument("--upper", required=True)
    separate_parser.add_argument("--lower", required=True)
    separate_parser.add_argument("--sleeves")
    separate_parser.add_argument("--out-dir", required=True)
    separate_parser.add_argument("--stem", default="sari")
    separate_parser.add_argument("--overwrite", action="store_true")
    audit_parser = commands.add_parser("audit", help="Check final pair's UV/alpha invariants")
    audit_parser.add_argument("--shirt", required=True)
    audit_parser.add_argument("--pants", required=True)
    for command in (separate_parser, audit_parser):
        command.add_argument("--sleeve-length", choices=("short", "long"), default="short")
        command.add_argument("--waist", choices=("covered", "exposed"), default="covered")
    args = parser.parse_args()
    try:
        if args.command == "separate":
            return separate(args)
        report = audit_images(load_native(args.shirt), load_native(args.pants),
                              args.sleeve_length, args.waist)
        print(json.dumps(report, indent=2))
        return 0 if report["passed"] else 1
    except (OSError, ValueError) as error:
        print(json.dumps({"passed": False, "error": str(error)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

