"""An original moonlit riverside stage. 1600 x 900 world coordinates."""
from ink import G, Y, cos, pi, preset, random, sin


NIGHT = '100f2a'
COPPER = 'ae6348'



def pavilion(p, x, y, scale, t, far=False):
    wall = '263056' if far else '231c40'
    trim = '744256' if far else 'c07856'
    p.push(x, y, scale)
    p.box(-68, -106, 136, 106, wall)
    for i in [-42, 0, 42]:
        p.push(i, -5)
        p.p('M-14 0 L-14 -49 Q-19 -59 -9 -61 Q-11 -68 0 -79 Q11 -68 9 -61 Q19 -59 14 -49 L14 0Z',
            '732f46', trim, 2)
        p.box(-5, -37, 10, 37, 'ffb45a')
        p.glow(0, -20, 42, 'ff762e', .53+.06*sin(t*3+i+x))
        p.pop()
    p.p('M-65 -114 Q-69 -146 -31 -169 Q-5 -181 0 -198 Q6 -180 31 -169 Q69 -146 65 -114Z',
        wall, trim, 2)
    for sign in [-1, 1]:
        p.push(0, 0, sign, 0, 1)
        for i in (17, 40, 59):
            p.p(f'M0 -193 Q5 -172 {i-5} -148 L{i} -115',None,trim,1.4)
        p.pop()
    p.l(0,-224,0,-191,trim,3)
    for i in range(3):
        p.e(0,-198-i*9,7-i*1.8,4,G)
    for v, w in [(-115,71),(-109,86),(-101,76),(-10,78),(-3,85)]:
        p.box(-w,v,2*w,6,wall,trim,1.5)
    for j in range(-6,7):
        p.e(10*j,-92,1.8,2.7,G)
    p.pop()


def moon(p,x,y,t):
    p.glow(x,y,266,'efb282',.35)
    for r in [102,108,137]:
        p.e(x,y,r,r,None,'ffd691',1.1,.55)
    for i in range(54):
        p.push(x,y,1,i*360/54+t*.5)
        p.p('M-5 -109 Q0 -112 0 -126 Q3 -114 5 -109Z','ebac69',None,1,.68)
        p.e(0,-132,1.2,1.2,Y)
        p.pop()
    p.e(x,y,96,96,'ffecb2')
    p.e(x,y,92,92,None,'fffcdb',3)
    rng=random.Random(831)
    for _ in range(62):
        u=rng.uniform(0,2*pi)
        r=rng.uniform(12,78)
        p.e(x+cos(u)*r,y+sin(u)*r,rng.uniform(1,12),rng.uniform(2,9),'df976c',a=.073)


def lotus(p,x,y,s,t):
    p.push(x,y+sin(t*2+x)*2,s,sin(t+x)*4)
    p.e(0,2,52,7,'17414d','456b75')
    for j in [3,-3,2,-2,1,-1,0]:
        p.push(0,0,1,j*21)
        p.p('M0 0 Q-18 -12 0 -38 Q18 -12 0 0Z','ce5065' if j else 'ffac87','ffbc84',1.6)
        p.l(0,-3,0,-29,'ffdb93',1)
        p.pop()
    p.pop()


def stage(p, t, camera, zoom, settings):
    pal=preset('river_palette')
    rng=random.Random(182)
    def plane(depth):
        k=(1+(zoom-1)*depth)/zoom
        p.push(800*(1-k)+camera[0]*(1-depth),450*(1-k)+camera[1]*(1-depth),k)
    p.grad(-4000,-320,8000,1050,pal['sky'])
    plane(.1)
    for j in range(195):
        x=rng.randrange(-320,2030); y=rng.randrange(-300,470)
        p.e(x,y,1.25,1.25,Y,a=.48+.4*sin(t*1.5+j))
        if j%11==0:
            p.l(x-4,y,x+4,y,Y,.8,.6);p.l(x,y-5,x,y+5,Y,.8,.6)
    mx,my=settings.get('moon',[1130,233])
    moon(p,mx,my,t)
    p.pop()
    plane(.26)
    for j in range(12):
        p.push(-440+210*j+7*t,90+41*(j%7),.74+.26*(j%3))
        p.p('M-149 0 Q-115 -8 -73 -8 Q-61 -33 -33 -23 Q-12 -59 17 -23 Q37 -32 53 -11 L163 0Z',
            '683452','f6b28b',1.2,.36)
        p.p('M-51 -7 Q-35 -19 -14 -10 Q-4 -29 15 -17',None,'fdb48c',1,.56)
        p.pop()
    p.pop()
    for j,color in enumerate(pal['hills']):
        plane(.39+j*.11)
        ridge=[(i,434+j*54+48*sin(i*.008+j*3)+8*sin(i*.036)) for i in range(-600,2400,15)]
        p.poly(ridge+[(2400,990),(-600,990)],color)
        p.pop()
    plane(.76)
    for i in range(-4,17):
        x=130*i
        p.box(x-67,539,134,186,'2a2443')
        pavilion(p,x,556,rng.uniform(.31,.79),t,True)
    for x,k in [(-70,1.15),(158,.65),(315,1.21),(440,.63),(1020,.5),(1180,.86),(1360,1.45),(1537,.75),(1730,1.04)]:
        pavilion(p,x,586,k,t)
    p.box(-3000,579,6000,134,'211b39')
    for i in range(-35,115):
        p.e(18*i,581,2,3,Y)
    p.pop()
    p.grad(-3000,590,6000,485,pal['water'])
    p.box(-3000,1075,6000,1600,NIGHT)
    for j in range(340):
        x=rng.uniform(-400,2200)+sin(t+j)*11;y=rng.uniform(590,995)
        p.l(x,y,x+rng.uniform(4,62),y,'80d3d2',rng.uniform(.7,2),.25+.12*sin(j+t))
    # Reflect the projected moon, rather than painting the highlight at a fixed pixel.
    reflection=800+(mx-800)*(1+(zoom-1)*.1)/zoom+camera[0]*.9
    for x,span,color in [(reflection,174,'ffd48a'),(342,80,'ff9172'),(1330,87,'ff9172')]:
        for i in range(74):
            u=i/74;wave=sin(3*t+i*1.4)
            y=592+u*(325 if span>100 else 170)
            cx=x+span*(.1*wave+.3*rng.uniform(-1,1))
            w=span*(.15+.57*rng.random())*(1-u*.67)
            p.l(cx-w/2,y,cx+w/2,y,color,1.2+u*2.7,.68*(1-u)*(.83+.16*wave))
    for j in range(11):
        x=102+j*152+12*sin(t*.54+j)
        y=609+((j*53)%127)
        p.e(x,y,12,3,COPPER);p.e(x,y-6,2.4,6,Y)
        p.glow(x,y-5,33,'ffb951',.71)
        p.l(x-9,y+8,x+8,y+8,G,1.6)
    for j in range(11):
        x2=879+38*j;y=767+34*j
        p.box(-2400,y,2400+x2,38,'261f3d')
        p.l(-2400,y,x2,y,COPPER,3)
        p.l(-2400,y+6,x2,y+6,'744256',2)
        for i in range(0,50):
            p.e(x2-i*31-15,y+20,3,3,COPPER)
    p.box(-2400,1141,3697,800,NIGHT)


def foreground(p,t,cam,zoom,portrait=False):
    k=1+.34*(1-1/zoom)
    p.push(800*(1-k)-cam[0]*.36,450*(1-k)-cam[1]*.36,k)
    # Keep the taller sky clear along the portrait flight path.
    if not portrait:
        arch(p,t)
    for j in range(10):
        lotus(p,1025+j*87,842+52*sin(j*39),1+sin(j*2)*.44,t)
    p.pop()


def arch(p,t):
    for side in (-1,1):
        p.push(800+side*805,0,-side,0,1)
        p.p('M-850 -640 L990 -640 L990 -166 Q387 -62 275 52 Q165 54 163 143 Q40 151 59 326 L58 990 L-850 990Z',
            NIGHT,'9b5149',5)
        p.p('M30 283 Q28 138 142 125 Q145 31 265 27 Q415 -110 810 -156',None,'d18a5a',3)
        for y in [317,327,358,701,790]:
            p.box(-130,y,205,8,NIGHT,'924e41',2)
        for j in range(11):
            p.e(43,389+j*27,4,7,None,'c08049',1.3)
        for i in range(2):
            x=188+i*111;length=181-74*i
            p.push(x,-27,1,3*sin(t*1.8+side+i))
            p.l(0,0,0,length,G,1.8)
            for j in range(14):p.e(0,length-9*j,2.8,3.6,COPPER,G,1)
            p.e(0,length+36,4,9,G)
            p.push(0,length,.82)
            p.p('M-31 41 Q-21 33 -19 14 Q-16 0 0 0 Q16 0 19 14 Q21 33 31 41Z','773538',G,2.4)
            p.l(-28,36,28,36,G,3);p.jewel(0,19,8)
            p.pop();p.pop()
        p.pop()
