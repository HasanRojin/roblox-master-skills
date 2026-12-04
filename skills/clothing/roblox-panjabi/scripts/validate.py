"""Read-only format, mode-specific alpha and optional shoe preservation checks."""
from pathlib import Path
from PIL import Image, ImageChops
import argparse

ROOT = Path(__file__).resolve().parent.parent
FOOT_RECTS = [(18,475,282,484),(216,484,282,550),(307,475,571,484),(307,484,373,550)]

def check(path, mode, logo=True, same_shoes_as=None):
    path = Path(path)
    with Image.open(path) as im:
        assert im.format == 'PNG', 'Wearable must be PNG'
        assert im.size == (585,559) and im.mode == 'RGBA', 'Expected585x559RGBA'
        assert path.read_bytes()[24] == 8, 'Expected8-bit channels'
        mask = Image.open(ROOT/'assets'/f'{mode}-alpha.png').convert('L')
        assert ImageChops.difference(im.getchannel('A'), mask).getbbox() is None, 'Wrong garment alpha'
        for pt in [(10,10),(100,30),(580,20),(290,300),(580,540)]:
            assert im.getpixel(pt) == (255,255,255,255), f'Unused canvas not opaque white:{pt}'
        if logo:
            region = im.crop((40,180,120,215)); px = region.load()
            ink = sum(1 for y in range(region.height) for x in range(region.width)
                      if max(px[x,y][:3]) < 40 and px[x,y][3] == 255)
            assert ink > 100, 'Expected dark2.94 branding; use --no-logo for an explicit alternate branding request'
        if mode == 'pants':
            alpha = im.getchannel('A')
            for rect in FOOT_RECTS:
                assert alpha.crop(rect).getextrema() == (255,255), 'Feet/soles must be covered'
        if same_shoes_as is not None:
            assert mode == 'pants', '--same-shoes-as applies to Pants'
            with Image.open(same_shoes_as) as old:
                assert old.size == im.size and old.mode == 'RGBA', 'Comparison must be native RGBA'
                for rect in FOOT_RECTS:
                    assert im.crop(rect).tobytes() == old.crop(rect).tobytes(), 'Approved shoe pixels changed'
    return mode

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['shirt','pants'])
    parser.add_argument('png')
    parser.add_argument('--same-shoes-as')
    parser.add_argument('--no-logo', action='store_true')
    args = parser.parse_args()
    check(args.png, args.mode, not args.no_logo, args.same_shoes_as)
    print('PASS:native RGBA8, exact garment alpha, white unused samples, requested branding/foot checks.')
    print('Inspect seams, typography, cloth detail and design visually. No Studio testing implied.')
