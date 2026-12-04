import argparse
import importlib.util
import json
from pathlib import Path
import sys

from PIL import Image

companion = Path(__file__).resolve().parents[2] / "roblox-sari" / "scripts" / "sari_uv.py"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("sari_uv", companion)
uv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(uv)


def waist_seams(pants):
    """Measure transparent runs through both front-to-side corners."""
    alpha = pants.getchannel("A")
    torso = uv.UV["torso"]
    front_x, front_y, front_w, front_h = torso["front"]
    right_x, _, right_w, _ = torso["right"]
    left_x, _, _, _ = torso["left"]
    corners = {
        "viewer_left": (right_x + right_w - 1, front_x, -1, 1),
        "viewer_right": (left_x, front_x + front_w - 1, 1, -1),
    }
    result = {}
    for name, (side_x, chest_x, side_step, chest_step) in corners.items():
        longest = run = 0
        for y in range(front_y + front_h // 2, front_y + 7 * front_h // 8):
            transparent = all(
                alpha.getpixel((x + step * i, y)) < 32
                for x, step in ((side_x, side_step), (chest_x, chest_step))
                for i in range(3)
            )
            run = run + 1 if transparent else 0
            longest = max(longest, run)
        result[name] = longest
    return result


def audit(pants, shirt, opening):
    issues = []
    joins = waist_seams(pants)
    count = sum(run >= 4 for run in joins.values())
    if count < (2 if opening == "both" else 1):
        issues.append("The waist cut does not continue through the requested front-to-side joins.")
    if uv.outside_visible(pants, uv.mask(uv.body_rects() + uv.leg_rects(), bleed=1)):
        issues.append("Pants have visible pixels outside the native body and leg faces.")
    if uv.count_nonopaque(pants, uv.mask(uv.leg_rects())):
        issues.append("The skirt has missing or partially transparent leg or cap pixels.")
    for key in ("front", "right", "left", "back"):
        x, y, w, h = uv.UV["torso"][key]
        if uv.count_nonopaque(pants, uv.mask([(x, y+h-4, w, 4)])):
            issues.append(f"The bottom four rows of the {key} torso face contain a break.")
    if shirt is not None:
        cloth_faces = [
            box for limb in ("right_limb", "left_limb")
            for name, box in uv.UV[limb].items() if name != "down"
        ]
        if uv.outside_visible(shirt, uv.mask(cloth_faces, bleed=1)):
            issues.append("Shirt art outside the arm faces could cover the exposed waist.")
    return {
        "passed": not issues,
        "waist_opening_run_pixels": joins,
        "edges": uv.edge_diagnostics(pants),
        "issues": issues,
    }


def main():
    parser = argparse.ArgumentParser(description="Check a native Classic open-waist sari.")
    parser.add_argument("--pants", required=True)
    parser.add_argument("--shirt")
    parser.add_argument("--opening", choices=("either", "both"), default="either")
    args = parser.parse_args()
    try:
        pants = uv.load_native(args.pants)
        shirt = uv.load_native(args.shirt) if args.shirt else None
        report = audit(pants, shirt, args.opening)
    except (OSError, ValueError) as error:
        report = {"passed": False, "issues": [str(error)]}
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
