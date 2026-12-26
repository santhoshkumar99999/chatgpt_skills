"""Install the bundled skill into a new personal or isolated skills directory."""
from pathlib import Path
import argparse, os, shutil, subprocess, sys
def install():
    parser = argparse.ArgumentParser()
    parser.add_argument('--skills-dir', type=Path, default=Path(os.getenv('CODEX_HOME') or Path.home()/'.codex')/'skills')
    args = parser.parse_args()
    src = Path(__file__).resolve().parent/'epic-mythology-animation'
    dest = args.skills_dir.expanduser().resolve()/src.name
    if dest.exists():
        raise SystemExit(f'Already installed at {dest}. Back it up and choose a fresh destination.')
    if not all(shutil.which(tool) for tool in ('ffmpeg','ffprobe')):
        raise SystemExit('Install FFmpeg and ffprobe on PATH first.')
    subprocess.run([sys.executable,'-c','import numpy, skia, PIL'],check=True)
    if not (src/'SKILL.md').is_file() or src in dest.parents:
        raise SystemExit('Use the original unpacked folder and a separate destination.')
    shutil.copytree(src,dest,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    print('Installed',dest)
if __name__ == '__main__':
    install()
