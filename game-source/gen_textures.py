# Drakeholt original block textures, generated procedurally (White Dragon, 2 Dec 2026). No third-party art.
import numpy as np
from PIL import Image
R = np.random.default_rng(20261202)
N = 16
def pal(base, var, shape=(N,N)):
    b = np.array(base, float)
    n = R.normal(0, 1, shape)[..., None] * np.array(var, float)
    return np.clip(b + n, 0, 255)
def save(a, name, alpha=None):
    a = np.clip(a,0,255).astype(np.uint8)
    if alpha is not None:
        a = np.dstack([a, alpha.astype(np.uint8)])
        Image.fromarray(a, 'RGBA').save(f'src/static/tex/{name}.png')
    else:
        Image.fromarray(a, 'RGB').save(f'src/static/tex/{name}.png')
    return a
def quant(a, step=10): return (a // step) * step
T = {}
# stone: cool slate grey with cracks
st = pal((128,132,140), (14,14,14))
for _ in range(5):
    x,y = R.integers(0,N,2); L = R.integers(2,5)
    for i in range(L):
        st[(y+i)%N, (x+i*R.integers(0,2))%N] = (92,96,104)
T['stone'] = save(quant(st), 'stone')
# dirt: warm peat
d = pal((122,88,62), (12,10,8))
for _ in range(14):
    x,y = R.integers(0,N,2); d[y,x] = (96,68,48) if R.random()<.6 else (146,110,80)
T['dirt'] = save(quant(d,8), 'dirt')
# grass top: moss green with flecks
g = pal((92,152,78), (10,14,8))
for _ in range(20):
    x,y = R.integers(0,N,2); g[y,x] = (118,178,92) if R.random()<.5 else (72,128,62)
T['grass_top'] = save(quant(g,8), 'grass_top')
# grass side: dirt with a ragged green fringe
gs = T['dirt'].astype(float).copy()
for x in range(N):
    h = 3 + R.integers(0,3)
    gs[:h, x] = g[:h, x]
    if R.random()<.4: gs[h, x] = g[h, x]
T['grass_side'] = save(gs, 'grass_side')
# sand: pale dune
s = pal((222,206,160), (8,8,8))
for _ in range(12):
    x,y = R.integers(0,N,2); s[y,x] = (200,184,138)
T['sand'] = save(quant(s,6), 'sand')
# log bark: vertical grain
lg = np.zeros((N,N,3))
for x in range(N):
    base = (104,78,54) if x%4 else (82,60,42)
    lg[:,x] = base
lg += R.normal(0,6,(N,N,1))
T['log'] = save(lg, 'log')
# log top: rings
yy,xx = np.mgrid[0:N,0:N]; r = np.hypot(xx-7.5, yy-7.5)
lt = np.where(((r//2)%2==0)[...,None], (178,140,96), (156,118,78)).astype(float)
lt[r>7] = (82,60,42)
lt += R.normal(0,4,(N,N,1))
T['log_top'] = save(lt, 'log_top')
# planks: four boards with seams
pl = pal((176,136,92), (6,6,6))
for y in (3,7,11,15): pl[y,:] = (126,94,62)
for (y0,x0) in ((0,5),(4,11),(8,3),(12,9)): pl[y0:y0+3, x0] = (140,104,70)
T['planks'] = save(quant(pl,6), 'planks')
# leaves: green with see-through gaps
lv = pal((70,140,70), (14,20,12))
alpha = np.where(R.random((N,N))<0.18, 0, 255)
T['leaves'] = save(lv, 'leaves', alpha)
# ore: stone with flecks
def ore(col, name, cnt=6):
    o = T['stone'].astype(float).copy()
    for _ in range(cnt):
        x,y = R.integers(1,N-2,2)
        o[y:y+2, x:x+2] = col; o[y,x] = np.minimum(np.array(col)+40,255)
    save(o, name)
ore((36,38,44), 'coal_ore'); ore((214,170,130), 'iron_ore')
# crystal (dragon glass): ice blue faceted block
cr = np.zeros((N,N,3))
for y in range(N):
    for x in range(N):
        f = ((x+y)//4 + (x-y+N)//4) % 3
        cr[y,x] = [(125,211,252),(96,180,230),(170,230,255)][f]
cr[0,:]=cr[-1,:]=cr[:,0]=cr[:,-1]=(60,130,190)
T['crystal'] = save(cr, 'crystal')
# chalk (white block): soft off-white brick
ch = pal((236,234,226), (4,4,4))
for y in (0,8): ch[y,:] = (206,204,196)
for x in (0,8): ch[1:8,x] = (206,204,196)
for x in (4,12): ch[9:16,x] = (206,204,196)
T['chalk'] = save(ch, 'chalk')
# glass: frame with clear centre
gl = np.full((N,N,3), (220,240,250), float); ga = np.full((N,N), 40)
gl[0,:]=gl[-1,:]=gl[:,0]=gl[:,-1]=(200,225,240); ga[0,:]=ga[-1,:]=ga[:,0]=ga[:,-1]=230
for i in range(3,7): gl[i,i+5]=(255,255,255); ga[i,i+5]=160
T['glass'] = save(gl, 'glass', ga)
# bedrock: near-black basalt
br = pal((52,54,60), (16,16,16))
T['bedrock'] = save(quant(br,12), 'bedrock')

# inventory icons: little isometric cubes (top, left, right faces)
def iso(top, side, name, size=48):
    top = Image.open(f'src/static/tex/{top}.png').convert('RGBA').resize((64,64), Image.NEAREST)
    side = Image.open(f'src/static/tex/{side}.png').convert('RGBA').resize((64,64), Image.NEAREST)
    W = 128; out = Image.new('RGBA', (W, W), (0,0,0,0))
    # top face: rhombus
    t = top.transform((W, W), Image.AFFINE, (0.5,1.0,-48, -0.5,1.0,16), Image.NEAREST)
    def face(img, coeffs, shade):
        f = img.transform((W,W), Image.AFFINE, coeffs, Image.NEAREST)
        a = np.array(f).astype(float); a[...,:3] *= shade; return Image.fromarray(a.clip(0,255).astype(np.uint8))
    # Build via polygons using perspective mapping for clarity
    import math
    def quad(img, dst, shade):
        # map img (64x64) corners to dst quad using PERSPECTIVE
        src = [(0,0),(64,0),(64,64),(0,64)]
        A=[];B=[]
        for (x,y),(X,Y) in zip(src,dst):
            A.append([X,Y,1,0,0,0,-x*X,-x*Y]); B.append(x)
            A.append([0,0,0,X,Y,1,-y*X,-y*Y]); B.append(y)
        c = np.linalg.solve(np.array(A,float), np.array(B,float))
        f = img.transform((W,W), Image.PERSPECTIVE, tuple(c), Image.NEAREST)
        a = np.array(f).astype(float); a[...,:3] *= shade
        mask = Image.new('L',(W,W),0)
        from PIL import ImageDraw
        ImageDraw.Draw(mask).polygon(dst, fill=255)
        a[...,3] = np.minimum(a[...,3], np.array(mask))
        return Image.fromarray(a.clip(0,255).astype(np.uint8))
    cx, top_y, mid_y, bot_y, hw = 64, 8, 38, 120, 56
    out.alpha_composite(quad(top, [(cx,top_y),(cx+hw,top_y+30),(cx,top_y+60),(cx-hw,top_y+30)], 1.0))
    out.alpha_composite(quad(side, [(cx-hw,top_y+30),(cx,top_y+60),(cx,bot_y),(cx-hw,bot_y-30)], 0.78))
    out.alpha_composite(quad(side, [(cx,top_y+60),(cx+hw,top_y+30),(cx+hw,bot_y-30),(cx,bot_y)], 0.62))
    out.resize((size,size), Image.LANCZOS).save(f'src/static/icon/{name}.png')
for n,(t,s) in {'grass':('grass_top','grass_side'),'stone':('stone','stone'),'tree':('log_top','log'),'wood':('planks','planks'),
               'diamond':('crystal','crystal'),'quartz':('chalk','chalk'),'glass':('glass','glass')}.items():
    iso(t,s,n)
print('ok')
