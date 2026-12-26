"""Regression tests for the demo controls, compositing and a new narrative beat."""
from check_motion import inspect
from render import render
from create_project import build
from character_manager import load
from camera_engine import frame
from performance import *
from tempfile import TemporaryDirectory
import numpy as np
def test():
    original=read(ROOT/'examples/awakening_v2.json')
    portrait=read(ROOT/'examples/lamp.json')
    for d in (original,portrait):inspect(d)
    with TemporaryDirectory() as temp:
        folder=build(portrait,Path(temp)/'third')
        cast=load(folder)
        shot=portrait['shots'][0]
        im=frame(portrait,shot,1,1080,1920,cast).toarray()
        # Sky across the final stone ledge width must be continuous.
        jump=abs(im[20:160,48:52,:3].astype(float).mean()-im[20:160,52:56,:3].mean())
        assert jump<5, jump
        print('Portrait sky boundary delta',round(jump,3))
        portrait.update(title='A sound by the river',format='square',language='kn',fps=24,ambience=False)
        shot.update(shot_id='R2',duration=1,end=1,pose='oath',action='listen',environment='river',
                    sound='',narration='ಯಾರು?',cues=[],objective='A sound by the river makes the keeper look up',
                    performance_keys={'chin':[[0,13],[.34,15],[.76,-9]],'lift':.21,'wrist':19,'light':0,'gaze':[[0,-1],[.32,1]],'breath':[[0,1],[.6,4],[1,2]]},
                    camera={'movement':'still','angle':'medium','from':[1023,412,1.65]})
        del shot['lamp']
        write(folder/'story.json',portrait)
        render(folder,True)
        assert 'ಯಾರು?' in (folder/'preview/captions.srt').read_text(encoding='utf8')
        assert len(list((folder/'cache').glob('*.mp4')))==1
        print('PASS third scene, locked camera, fresh timeline and Kannada SRT')
if __name__=='__main__':test()
