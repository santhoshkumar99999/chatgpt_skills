"""Refresh local editable boards, model poses and lossless audio without encoding."""
from pathlib import Path
import sys
home=Path(__file__).resolve().parent
sys.path.insert(0,str(home/'epic-mythology-animation/scripts'))
from storyboard import *
from audio_manager import mix
from animation_engine import warrior
from performance import pose
from ink import *
for name in ['Landscape','Lamp']:
    project=home/name;doc=read(project/'story.json');cast=load(project)
    board(project,doc,project);mix(project,doc,project)
    if name=='Landscape':
        im=sk.Surface(2160,1140);p=Pen(im.getCanvas());p.c.clear(col('f4cf92'))
        controls=[('decision',0),('decision',.65),('decision',.88),('salute',.15),('salute',.47),('salute',.71),('oath',.5),('lower',.84)]
        for i,(k,u) in enumerate(controls):
            p.push(270+i%4*540,239+i//4*570,.91)
            warrior(p,4*u,u,cast['keeper'],k,'calm',A=pose({'pose':k},u))
            p.pop()
        im.makeImageSnapshot().save(str(project/'characters/performance.png'),sk.kPNG)
