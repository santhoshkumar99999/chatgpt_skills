"""Check contact, reach, continuous takeoff and frame composition in both cuts."""
from copy import deepcopy
from math import dist, radians, cos, sin
from camera_engine import camera
from flight import curve, position, performance
from ink import ROOT, read, preset
from performance import anchors, solve
from studio import validate


def test():
    d = read(ROOT/'examples/messenger.json')
    validate(d)
    for change in ({'shot_id':'B1'}, {'start':1}, {'camera':{'path':[[0,0,0,1],[0,1,1,2]]}}):
        bad = deepcopy(d)
        bad['shots'][1].update(change)
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(change)
    cfg = d['blocking']['keeper']
    release = cfg['flight']['release']
    assert dist(position(d,cfg,release-.0001),position(d,cfg,release+.0001)) < .1
    keys = [[0,1],[.3,3],[1,9]]
    assert curve(keys,.3) == [3]
    assert abs(sum(curve(keys,t)[0] for t in [.2999,.3001])-6) < 1e-5
    for aspect in ('landscape','vertical'):
        w,h = preset('render_presets')[aspect]
        margins = []
        for s in d['shots']:
            for i in range(round(s['duration']*d['fps'])):
                local = i/d['fps']
                t = s['start'] + local
                a = performance(d,cfg,t)
                x,y,ex,ey,px,py = solve(a)
                assert abs(dist((x,y),(ex,ey))-72) < 1e-6
                assert abs(dist((px,py),(ex,ey))-69) < 1e-6
                bx,by,size,tilt = position(d,cfg,t)
                if t <= release:
                    ax,ay = anchors(a)['palm']
                    ang = radians(a['wrist'])
                    assert dist((bx,by),(ax+12*cos(ang)+6*sin(ang),ay+12*sin(ang)-6*cos(ang))) < .001
                cx,cy,z,_ = camera(s,local/s['duration'],w,h)
                points = [(bx+36*size,by),(bx-67*size,by),(bx,by-75*size),
                          (bx,by+45*size),anchors(a)['eye']]
                for x,y in points:
                    u = .5+(cfg['x']+x-cx)*z/w
                    v = .5+(cfg['y']-330+y-cy)*z/h
                    margins.append((min(u,v,1-u,1-v),t))
        print(aspect,'tightest margin and time',min(margins))
        assert min(margins)[0] > .01
    print('Passed contact, shot continuity, framing and invalid project checks')


if __name__ == '__main__':
    test()
