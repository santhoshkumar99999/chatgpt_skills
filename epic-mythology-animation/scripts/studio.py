"""Create, preview or finish a film without replacing the user's edited script."""
import argparse
import math
import re
from pathlib import Path
from ink import ROOT, preset, read
from create_project import build
from storyboard import board
from render import render


def keyframes(keys, width, label):
    last = -math.inf
    for k in keys:
        if (len(k) != width or not all(math.isfinite(v) for v in k)
                or k[0] <= last or (width > 2 and k[3] <= 0)):
            raise ValueError(f'Invalid key in {label} {k}')
        last = k[0]
    if len(keys) < 2:
        raise ValueError(f'{label} needs two or more keys')


def validate(doc):
    if doc['format'] not in preset('render_presets') or doc['fps'] not in (24,30,60):
        raise ValueError('Invalid format or frame rate')
    if not doc['shots']:
        raise ValueError('Empty timeline')
    tracks = doc.get('performances', {})
    for track, values in tracks.items():
        for field, keys in values.items():
            if isinstance(keys, list):
                keyframes(keys, 2, track+'.'+field)
    ids = set()
    t = 0
    for s in doc['shots']:
        name = s['shot_id']
        if not re.fullmatch(r'[\w-]+',name) or name.casefold() in ids:
            raise ValueError(f'Invalid or repeated shot ID {name}')
        ids.add(name.casefold())
        if (not math.isclose(s['start'], t, abs_tol=.0001)
                or not math.isclose(s['end']-t, s['duration'], abs_tol=.0001)
                or round(s['end']*doc['fps']) <= round(t*doc['fps'])):
            raise ValueError(f'Check timeline at {name}')
        t = s['end']
        for mode in ('path','portrait_path'):
            if mode in s['camera']:
                keys = s['camera'][mode]
                keyframes(keys,4,name+' '+mode)
                if keys[0][0] != 0 or keys[-1][0] != 1:
                    raise ValueError(f'Cover the whole shot in {name} {mode}')
        for actor in s['characters']:
            cfg = {**doc.get('blocking',{}).get(actor,{}), **s.get('blocking',{}).get(actor,{})}
            if 'track' in cfg and cfg['track'] not in tracks:
                raise ValueError(f'Unknown performance in {name}')
            if 'flight' in cfg:
                f = cfg['flight']
                keyframes(f['path'],5,name+' flight')
                if ('track' not in cfg or cfg.get('hand') != 'palm' or
                        not 0 <= f['release'] < doc['shots'][-1]['end'] or
                        f['path'][0][:3] != [0,0,0]):
                    raise ValueError(f'Check perch and release in {name}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project',type=Path)
    parser.add_argument('--story',type=Path)
    parser.add_argument('--format',choices=preset('render_presets'))
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--board-only',action='store_true')
    group.add_argument('--preview',action='store_true')
    args = parser.parse_args()
    project = args.project
    script = project/'story.json'
    if script.exists():
        if args.story or args.format:
            parser.error('Edit the existing story.json or choose a new project for --story or --format')
        doc = read(script)
        validate(doc)
    else:
        doc = read(args.story or ROOT/'examples/messenger.json')
        if args.format:
            doc['format'] = args.format
        validate(doc)
        build(doc,project)
    if args.board_only:
        board(project,doc,project)
        print(project/'storyboard.jpg')
    else:
        render(project,args.preview)
        print(project/('preview' if args.preview else 'final')/'film.mp4')


if __name__ == '__main__':
    main()
