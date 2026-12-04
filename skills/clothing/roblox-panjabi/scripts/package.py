"""Validate explicit wearable PNGs and package with separately located previews."""
from pathlib import Path
from PIL import Image, ImageChops
import argparse, json, zipfile
from validate import check, ROOT

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--png', nargs='+', required=True)
    parser.add_argument('--preview', nargs='*', default=[])
    parser.add_argument('--readme')
    parser.add_argument('--out', required=True)
    parser.add_argument('--no-logo', action='store_true')
    args = parser.parse_args()
    output = Path(args.out)
    paths = [Path(x) for x in args.png]
    assert len({x.name for x in paths}) == len(paths), 'Wearable names must be unique'
    assert output.resolve() not in {x.resolve() for x in paths}, 'Output cannot overwrite a wearable'
    inventory = []
    for path in paths:
        with Image.open(path) as im:
            assert im.mode == 'RGBA', 'Wearable must have RGBA'
            modes = [mode for mode in ['shirt','pants'] if ImageChops.difference(
                im.getchannel('A'), Image.open(ROOT/'assets'/f'{mode}-alpha.png').convert('L')).getbbox() is None]
        assert len(modes) == 1, 'Wearable must match one approved garment mask'
        check(path, modes[0], not args.no_logo)
        inventory.append({'file':path.name,'platform':'Classic Shirt' if modes[0]=='shirt' else 'Classic Pants'})
    previews = [Path(x) for x in args.preview]
    assert len({x.name for x in previews}) == len(previews), 'Preview names must be unique'
    for path in previews:
        assert output.resolve() != path.resolve(), 'Output cannot overwrite a preview'
        with Image.open(path) as im: im.verify()
    if args.readme:
        assert output.resolve() != Path(args.readme).resolve(), 'Output cannot overwrite README'
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as z:
        for path in paths: z.write(path, path.name)
        for path in previews: z.write(path, 'previews/'+path.name)
        if args.readme: z.write(args.readme, 'README.txt')
        else: z.writestr('README.txt','Upload the listed native PNGs as the matching Roblox Classic clothing type. Previews are in previews/.\nNo Studio test is implied.\n')
        z.writestr('wearables.json', json.dumps(inventory, ensure_ascii=False, indent=2))
    with zipfile.ZipFile(output) as z: assert z.testzip() is None
    print(f'PASS:{len(paths)}wearables packaged at{output}')

if __name__ == '__main__': main()
