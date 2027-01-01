"""Continuous keyed movement and a bird with a wrist-relative perch."""
from math import cos, pi, radians, sin
from performance import anchors, pose, smooth
from ink import D, G, I, Y


def curve(keys, t):
    """Time-aware cubic interpolation with monotone tangents and eased ends."""
    if t <= keys[0][0]:
        return keys[0][1:]
    if t >= keys[-1][0]:
        return keys[-1][1:]
    i = next(j for j in range(len(keys)-1) if t <= keys[j+1][0])
    span = keys[i+1][0] - keys[i][0]
    u = (t - keys[i][0]) / span

    def slope(j, k):
        return (keys[j+1][k]-keys[j][k]) / (keys[j+1][0]-keys[j][0])

    def tangent(j, k):
        if j == 0 or j == len(keys)-1:
            return 0
        a, b = slope(j-1, k), slope(j, k)
        return 2*a*b/(a+b) if a*b > 0 else 0

    return [keys[i][k] + smooth(u)*(keys[i+1][k]-keys[i][k])
            + span*u*(1-u)*((1-u)*tangent(i,k)-u*tangent(i+1,k))
            for k in range(1, len(keys[i]))]


def performance(doc, cfg, t):
    keys = doc['performances'][cfg['track']]
    return pose({'performance_keys': keys}, t/doc['shots'][-1]['end'])


def position(doc, cfg, t):
    flight = cfg['flight']
    elapsed = t - flight['release']
    a = performance(doc, cfg, min(t, flight['release']))
    x, y = anchors(a)['palm']
    angle = radians(a['wrist'])
    dx, dy, scale, tilt = curve(flight['path'], elapsed)
    return (x+12*cos(angle)+6*sin(angle)+dx, y+12*sin(angle)-6*cos(angle)+dy,
            scale, tilt)


def hand(p, skin, metal, a):
    spread = a.get('spread', 1)
    for j in range(3):
        p.push(9, j*2, 1, -41*(1-spread)-19+j*9)
        p.p('M-3 -4 Q8 -3 21 -7 Q25 -5 21 -2 Q12 4 -2 5Z',skin,I,1.3)
        p.pop()
    p.p('M-9 -8 Q-1 -12 5 -8 Q12 -6 21 -5 L17 5 Q8 12 -8 9Z',skin,I,1.6)
    p.p('M-5 -2 Q-2 -9 1 -15 Q5 -18 6 -13 L5 -7 Q11 -6 13 -2',skin,I,1.5)
    p.l(4,4,10,2,D,1)
    p.l(-9,-7,-8,8,metal,3)
    p.jewel(-8,1,4)
    p.glow(11,-7,31,'ffb02e',a['light']*.6)


def wing(p, flap, open_wing, far):
    p.push(-2,-14,.7 if far else 1, 15 if far else -5)
    for j in range(7):
        angle = (18+j*3)*(1-open_wing) + open_wing*(flap*(85-9*j)+j*3-8)
        p.push(0,0,.96-j*.055,angle, .68+.32*open_wing)
        p.p('M1 2 Q-19 10 -49 -10 Q-20 -5 -9 -7Z',
            'cf5523' if far else ['fff1a4','ffb027','ed7023'][j%3],'9d3c27',1.1)
        p.p('M-7 -1 Q-21 0 -41 -8',None,Y,1.1)
        p.pop()
    p.pop()


def bird(p, doc, cfg, t):
    elapsed = t-cfg['flight']['release']
    x,y,k,angle = position(doc,cfg,t)
    opened = smooth((elapsed+.34)/.36)
    beat = cos(2*pi*3*elapsed)
    if elapsed > 0:
        for i in range(42):
            age = (i*.137+t*1.3) % 1
            if age > elapsed:
                continue
            xx,yy,size,_ = position(doc,cfg,t-age)
            xx -= (23+age*21)*size
            yy += age*(37+24*sin(32*i))-13*size
            p.glow(xx,yy,10*size,G,(1-age)*.7)
            p.e(xx,yy,1.6*size,2*size,Y,a=1-age)
    p.push(x,y,k,angle)
    p.glow(0,-15,87,'ffa721',.65+.14*sin(t*7))
    for j in range(3):
        p.push(-10,-12,1-j*.13, -12+9*j+8*sin(5*t+j))
        p.p('M1 -5 Q-20 -5 -50 9 Q-27 6 -7 3Z','ec6423','ffcc43',1)
        p.e(-39,5,3,1.3,Y)
        p.pop()
    wing(p, beat, opened, True)
    for x in (-4,4):
        p.l(x,-10,x-3*opened,0,D,2)
        p.l(x-3*opened,0,x+4-3*opened,0,G,1.5)
    p.p('M-24 -16 Q-3 -17 7 -28 Q20 -31 20 -21 Q20 -3 4 -4 Q-13 -4 -24 -16Z',
        'ffc331',D,1.5)
    p.p('M-9 -9 Q12 -9 18 -21 Q17 -1 -4 -6Z',Y,None)
    p.p('M12 -26 Q-1 -38 -8 -34 Q-1 -27 9 -25Z','ec5a21',G,1)
    p.poly([(19,-24),(30,-21),(19,-18)],'f57126',D,1)
    p.e(13,-23,4,4,Y)
    p.e(14,-23,2.6,2.6,I)
    p.e(15,-24,.9,.9,'ffffff')
    wing(p,beat,opened,False)
    p.pop()
