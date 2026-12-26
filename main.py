import os, math, random, struct, zlib
W=H=1024
px=bytearray(W*H*3)
def C(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def put(x,y,c,a=1.0):
    x=int(x);y=int(y)
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3
        if a>=1: px[i:i+3]=bytes(c)
        else:
            for k in range(3): px[i+k]=int(px[i+k]*(1-a)+c[k]*a)
def rect(x,y,w,h,c,a=1.0):
    for yy in range(max(0,int(y)),min(H,int(y+h))):
        for xx in range(max(0,int(x)),min(W,int(x+w))): put(xx,yy,c,a)
def ellipse(cx,cy,rx,ry,c,a=1.0):
    for yy in range(max(0,int(cy-ry)),min(H,int(cy+ry+1))):
        t=(yy-cy)/ry
        if abs(t)>1: continue
        dx=rx*math.sqrt(1-t*t)
        for xx in range(max(0,int(cx-dx)),min(W,int(cx+dx+1))): put(xx,yy,c,a)
def rrect(x,y,w,h,r,c,a=1.0):
    rect(x+r,y,w-2*r,h,c,a); rect(x,y+r,w,h-2*r,c,a)
    for cx,cy in [(x+r,y+r),(x+w-r,y+r),(x+r,y+h-r),(x+w-r,y+h-r)]: ellipse(cx,cy,r,r,c,a)
def poly(pts,c,a=1.0):
    ys=[p[1] for p in pts]
    for yy in range(max(0,int(min(ys))),min(H,int(max(ys))+1)):
        nodes=[]
        for i in range(len(pts)):
            x1,y1=pts[i];x2,y2=pts[(i+1)%len(pts)]
            if (y1<=yy<y2) or (y2<=yy<y1): nodes.append(x1+(yy-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for i in range(0,len(nodes)-1,2):
            for xx in range(max(0,int(nodes[i])),min(W,int(nodes[i+1])+1)): put(xx,yy,c,a)
def line(x1,y1,x2,y2,w,c,a=1.0):
    n=max(2,int(math.hypot(x2-x1,y2-y1)*2))
    for i in range(n+1):
        t=i/n; ellipse(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,w/2,c,a)
def curve(pts,w,c,a=1.0):
    if len(pts)==3:
        (x1,y1),(x2,y2),(x3,y3)=pts
        for i in range(121):
            t=i/120; x=(1-t)**2*x1+2*(1-t)*t*x2+t*t*x3; y=(1-t)**2*y1+2*(1-t)*t*y2+t*t*y3
            ellipse(x,y,w/2,w/2,c,a)
    else:
        for i in range(len(pts)-1): line(*pts[i],*pts[i+1],w,c,a)
def save():
    raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,6))+chunk(b'IEND',b'')
    out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output'); os.makedirs(out,exist_ok=True)
    open(os.path.join(out,'entry.png'),'wb').write(png)
# ---- scene: hamster dragging a giant croissant ----
for y in range(H):
    t=y/H; rect(0,y,W,1,(int(250-38*t),int(232-62*t),int(196-72*t)))
for r in range(460,80,-36): ellipse(720,330,r,r*0.8,C('ffffff'),0.06)
# window with morning light
rrect(596,64,356,330,22,C('8ec9d8')); rrect(620,88,308,282,14,C('cdeef2'))
ellipse(852,150,44,44,C('ffd76a')); ellipse(852,150,64,64,C('ffd76a'),0.25)
for cx,cy in [(680,150),(760,210),(660,300)]:
    ellipse(cx,cy,58,24,C('ffffff'),0.9); ellipse(cx+40,cy-12,42,20,C('ffffff'),0.9)
poly([(620,370),(760,250),(860,370)],C('7fb069'),0.8); poly([(760,370),(880,270),(928,370)],C('5d9450'),0.8)
rect(762,88,12,282,C('7a4a22')); rect(620,222,308,12,C('7a4a22'))
rrect(596,64,356,330,22,C('000000'),0.0)
for x in (596,940): rect(x,64,12,330,C('7a4a22'))
rect(596,64,356,12,C('7a4a22')); rect(596,382,356,12,C('7a4a22'))
# cabinets + shelf left
rrect(48,84,430,190,16,C('3f7d6b'))
for x in (150,262,374): rect(x,96,8,166,C('2c5a4e'))
for x in (128,240,352,452): ellipse(x,262,10,10,C('f2b544'))
rect(48,300,430,14,C('7a4a22'))
for i,col in enumerate(['d94f30','f2b544','e8e0cc','b83a2e']):
    rrect(78+i*104,356,62,86,10,C(col)); rect(88+i*104,342,42,16,C('5a3a1c'))
    ellipse(109+i*104,392,16,22,C('ffffff'),0.35)
# hanging utensils / plant
line(120,470,120,540,6,C('5a3a1c')); ellipse(120,562,26,34,C('9aa2ac'))
line(196,470,196,528,6,C('5a3a1c')); rrect(176,528,40,58,10,C('d94f30'))
ellipse(452,512,36,28,C('b85c38'))
for a in range(7):
    ang=-2.4+a*0.38; curve([(452,500),(452+math.cos(ang)*34,500+math.sin(ang)*42),(452+math.cos(ang)*54,500+math.sin(ang)*66)],9,C('3f9d4e'))
# counter
rect(0,648,W,58,C('c98d54')); rect(0,648,W,12,C('eebd85'))
for x in range(0,W,146): rect(x,706,6,318,C('000000'),0.18)
rect(0,706,W,318,C('8a5a34'))
for y in range(756,1024,64): rect(0,y,W,5,C('000000'),0.16)
ellipse(560,706,470,40,C('000000'),0.20)
# checkered cloth under croissant path
for i in range(9):
    for j in range(2):
        if (i+j)%2==0: rect(430+i*64,664+j*20,64,20,C('d94f30'),0.55)
# giant croissant (right, crescent of overlapping segments)
ellipse(742,690,252,44,C('000000'),0.22)
segs=[(548,612,86,104,-0.5),(628,566,116,138,-0.25),(730,540,140,160,0.0),(836,566,116,138,0.25),(918,624,82,100,0.55)]
for cx,cy,rx,ry,tilt in segs:
    ellipse(cx,cy+12,rx,ry,C('9c5518'))
    ellipse(cx,cy,rx,ry,C('d98a2e'))
    ellipse(cx-rx*0.25,cy-ry*0.32,rx*0.58,ry*0.5,C('f2b544'),0.85)
    ellipse(cx-rx*0.34,cy-ry*0.48,rx*0.3,ry*0.22,C('ffe0a0'),0.8)
for cx,cy,rx,ry,tilt in segs:
    curve([(cx-rx*0.72,cy-ry*0.55),(cx,cy-ry*0.15),(cx+rx*0.72,cy-ry*0.55)],9,C('8a4a12'),0.55)
    curve([(cx-rx*0.78,cy+ry*0.28),(cx,cy+ry*0.62),(cx+rx*0.78,cy+ry*0.28)],8,C('8a4a12'),0.4)
rng=random.Random(7)
for i in range(240):
    cx,cy,rx,ry,_=rng.choice(segs); a=rng.uniform(0,6.28); d=rng.uniform(0,0.85)
    ellipse(cx+math.cos(a)*rx*d,cy+math.sin(a)*ry*d,rng.uniform(3,9),rng.uniform(2,5),C(rng.choice(['8a4a12','ffe0a0','b86a1e'])),0.5)
# flaky layers peeling at left tip
for i in range(6):
    poly([(500-i*6,590+i*22),(438-i*10,612+i*20),(492-i*4,636+i*18)],C('f2c063'))
# rope from croissant tip to hamster harness (taut, slight sag)
curve([(512,624),(392,596),(300,612)],13,C('7a4a22'))
curve([(512,624),(392,596),(300,612)],7,C('c98d54'))
for t in [i/14 for i in range(15)]:
    x=(1-t)**2*512+2*(1-t)*t*392+t*t*300; y=(1-t)**2*624+2*(1-t)*t*596+t*t*612
    line(x-7,y-7,x+7,y+7,4,C('7a4a22'),0.7)
# hamster (left, leaning back, straining)
ellipse(238,706,150,30,C('000000'),0.22)
# tail + back leg braced
curve([(330,660),(392,690),(372,724)],22,C('e8a0a8'))
curve([(292,676),(352,716),(398,706)],44,C('b87a3e'))
ellipse(404,706,34,18,C('8a5a2b'))
# body leaning left
ellipse(244,596,128,118,C('d99a55')); ellipse(214,566,96,88,C('eebd85'),0.8)
ellipse(196,636,74,62,C('fff3dc'))
# harness straps
curve([(300,612),(238,560),(176,600)],20,C('d94f30'))
curve([(300,612),(252,648),(196,676)],18,C('b83a2e'))
ellipse(300,612,17,17,C('f2b544')); ellipse(300,612,8,8,C('7a4a22'))
# front paws gripping rope / pulling
curve([(252,600),(322,584),(366,600)],36,C('d99a55'))
ellipse(372,602,24,20,C('fff3dc'))
curve([(238,644),(310,640),(348,622)],32,C('c98d54'))
ellipse(352,620,22,18,C('fff3dc'))
for dx in (-10,0,10): line(372+dx,590,372+dx,610,4,C('b87a3e'))
# braced front foot
curve([(176,684),(128,720),(82,714)],40,C('d99a55')); ellipse(76,714,34,18,C('8a5a2b'))
# head, cheeks puffed, determined
ellipse(196,452,112,100,C('e8aa5e')); ellipse(168,424,76,64,C('f2c98a'),0.85)
for ex,ey in [(112,368),(272,362)]:
    ellipse(ex,ey,40,42,C('d99a55')); ellipse(ex,ey+4,23,25,C('f2a8b0'))
ellipse(128,512,58,44,C('fff3dc')); ellipse(258,506,52,40,C('fff3dc'))
ellipse(190,522,30,20,C('f2a8b0'))
# squeezed-shut determined eyes + brows
curve([(104,452),(140,468),(176,450)],13,C('3a2114'))
curve([(220,446),(252,462),(284,444)],13,C('3a2114'))
line(100,408,178,428,15,C('7a4a22')); line(288,404,214,424,15,C('7a4a22'))
# gritted teeth
rrect(158,540,66,34,10,C('ffffff')); rect(158,554,66,5,C('3a2114'))
for x in (174,191,208): rect(x,540,4,34,C('c9b8a0'))
# whiskers + sweat drops flying
for dy in (-16,0,16):
    line(118,514+dy,34,500+dy*2,4,C('8a6a4a'),0.8); line(268,508+dy,344,492+dy*2,4,C('8a6a4a'),0.8)
for sx,sy in [(84,398),(330,392),(64,470),(356,470)]:
    poly([(sx,sy-26),(sx+15,sy+12),(sx-15,sy+12)],C('6ec6e8')); ellipse(sx,sy+10,15,13,C('6ec6e8'))
# motion / strain marks + skid lines
for i in range(5): line(60+i*8,742+i*16,210+i*22,742+i*16,6,C('5a3a1c'),0.35)
for a in (-1.15,1.15):
    line(196+math.sin(a)*158,470-math.cos(a)*120,196+math.sin(a)*184,470-math.cos(a)*142,8,C('d94f30'),0.75)
# crumbs trail
for i in range(130):
    x=rng.uniform(330,980); y=rng.uniform(660,760)
    ellipse(x,y,rng.uniform(3,11),rng.uniform(2,6),C(rng.choice(['d98a2e','f2c063','8a4a12','ffe0a0'])),0.9)
for i in range(40):
    x=rng.uniform(60,420); y=rng.uniform(720,800)
    ellipse(x,y,rng.uniform(3,8),rng.uniform(2,5),C('c98d54'),0.8)
# foreground plate + jam jar for scale humour
ellipse(150,920,150,46,C('e8e0cc')); ellipse(150,912,126,36,C('ffffff'))
rrect(852,828,104,132,16,C('b83a2e')); rect(866,806,76,26,C('f2b544'))
ellipse(884,884,20,34,C('ffffff'),0.35)
# grain / speckle texture
for i in range(82000):
    x=rng.uniform(0,1023); y=rng.uniform(0,1023)
    put(x,y,C(rng.choice(['ffffff','7a4a22','f2b544','3f7d6b'])),rng.uniform(0.05,0.16))
save()
