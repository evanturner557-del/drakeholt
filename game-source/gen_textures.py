# Drakeholt original block textures, generated procedurally (White Dragon, 6 Dec 2026).
# Dusk-heath palette and ceramic-tile look — not a 16px default-pack pastiche. No third-party art.
import numpy as np
from PIL import Image, ImageDraw

R = np.random.default_rng(20261206)
N = 32


def pal(base, var, shape=(N, N)):
    b = np.array(base, float)
    n = R.normal(0, 1, shape)[..., None] * np.array(var, float)
    return np.clip(b + n, 0, 255)


def bevel(a, light=22, dark=28, width=2):
    """Inner highlight / shadow so faces read as slightly rounded tiles, not flat MC pixels."""
    out = a.astype(float).copy()
    for i in range(width):
        out[i, i:N - i] = np.clip(out[i, i:N - i] + light * (1 - i / width), 0, 255)
        out[i:N - i, i] = np.clip(out[i:N - i, i] + light * 0.6 * (1 - i / width), 0, 255)
        out[N - 1 - i, i:N - i] = np.clip(out[N - 1 - i, i:N - i] - dark * (1 - i / width), 0, 255)
        out[i:N - i, N - 1 - i] = np.clip(out[i:N - i, N - 1 - i] - dark * 0.7 * (1 - i / width), 0, 255)
    return out


def save(a, name, alpha=None, do_bevel=True):
    arr = a.astype(float)
    if do_bevel:
        if alpha is None:
            arr = bevel(arr)
        else:
            rgb = bevel(arr)
            arr = rgb
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    if alpha is not None:
        arr = np.dstack([arr, alpha.astype(np.uint8)])
        Image.fromarray(arr, 'RGBA').save(f'src/static/tex/{name}.png')
    else:
        Image.fromarray(arr, 'RGB').save(f'src/static/tex/{name}.png')
    return arr


def quant(a, step=8):
    return (a // step) * step


T = {}

# turf: deep teal moss on every face — no dirt fringe
turf = pal((46, 110, 96), (10, 12, 10))
for _ in range(80):
    x, y = R.integers(0, N, 2)
    turf[y, x] = (62, 138, 112) if R.random() < 0.5 else (32, 86, 74)
# faint horizontal weave, not speckled grass
for y in range(0, N, 4):
    turf[y, :] = np.clip(turf[y, :] * 0.92, 0, 255)
T['turf'] = save(quant(turf, 6), 'turf')

# turf side: same moss, slightly darker, a thin lighter cap (not a dirt band)
side = T['turf'][..., :3].astype(float) * 0.88
cap = 3
side[:cap, :] = T['turf'][:cap, :, :3].astype(float)
T['turf_side'] = save(side, 'turf_side')

# soil: copper-russet peat (underside / fill), warm and even, not mottled MC dirt
soil = pal((122, 74, 48), (8, 7, 6))
for y in range(0, N, 5):
    soil[y, :] = np.clip(soil[y, :] * 0.9, 0, 255)
T['soil'] = save(quant(soil, 6), 'soil')

# stone: blue-grey schist with horizontal bedding
st = pal((110, 118, 130), (8, 8, 9))
for y in range(0, N, 3):
    st[y, :] = np.clip(st[y, :] * 0.82, 0, 255)
    if y + 1 < N:
        st[y + 1, :] = np.clip(st[y + 1, :] * 1.06, 0, 255)
T['stone'] = save(quant(st, 6), 'stone')

# sand: pale rose-silver dune, cooler than yellow MC sand
s = pal((210, 196, 178), (6, 6, 6))
for _ in range(20):
    x, y = R.integers(0, N, 2)
    s[y, x] = (190, 176, 160)
T['sand'] = save(quant(s, 5), 'sand')

# trunk: dark ironwood, shallow vertical grooves, no bark-strip look
lg = np.zeros((N, N, 3))
for x in range(N):
    base = (58, 48, 46) if (x // 3) % 2 == 0 else (44, 38, 36)
    lg[:, x] = base
lg += R.normal(0, 4, (N, N, 1))
T['trunk'] = save(lg, 'trunk')

# trunk end: rectangular end-grain, not concentric rings
yy, xx = np.mgrid[0:N, 0:N]
end = np.full((N, N, 3), (118, 96, 78), float)
end[2:-2, 2:-2] = (168, 140, 112)
for i in range(4, N - 4, 5):
    end[i, 3:-3] = (130, 108, 88)
    end[3:-3, i] = (130, 108, 88)
end[0:2, :] = end[-2:, :] = end[:, 0:2] = end[:, -2:] = (44, 38, 36)
end += R.normal(0, 3, (N, N, 1))
T['trunk_end'] = save(end, 'trunk_end')

# boards: herringbone timber, not four-row planks
pl = pal((176, 122, 70), (6, 5, 4))
for y in range(N):
    for x in range(N):
        band = ((x + y) // 8) % 2
        if band:
            pl[y, x] = np.clip(pl[y, x] * 0.85, 0, 255)
        if (x + y) % 8 == 0:
            pl[y, x] = (128, 86, 48)
T['boards'] = save(quant(pl, 5), 'boards')

# canopy: blue-teal foliage with larger see-through gaps
lv = pal((36, 102, 100), (12, 16, 12))
for _ in range(40):
    x, y = R.integers(0, N, 2)
    lv[y, x] = (64, 140, 128) if R.random() < 0.5 else (22, 78, 80)
alpha = np.where(R.random((N, N)) < 0.28, 0, 255)
# keep a connected frame so the cube does not vanish
alpha[0, :] = alpha[-1, :] = alpha[:, 0] = alpha[:, -1] = 255
T['canopy'] = save(lv, 'canopy', alpha)

# flint: schist with dark horizontal seams (not flecked coal ore)
fl = np.array(T['stone'][..., :3] if T['stone'].ndim == 3 else T['stone'], float)
for y in (6, 14, 22):
    fl[y:y + 2, 4:-4] = (36, 38, 44)
T['flint'] = save(fl, 'flint')

# copper: schist with warm linear streaks (not flecked iron ore)
cu = np.array(T['stone'][..., :3] if T['stone'].ndim == 3 else T['stone'], float)
for i in range(5):
    x0 = 4 + i * 5
    for t in range(N - 6):
        y, x = t + 2, min(N - 2, x0 + t // 8)
        cu[y, x] = (186, 112, 64)
        if x + 1 < N:
            cu[y, x + 1] = (210, 140, 80)
T['copper'] = save(cu, 'copper')

# dragon glass: hexagonal facets of teal ice
cr = np.zeros((N, N, 3))
for y in range(N):
    for x in range(N):
        hx, hy = x * 0.866, y + (x % 2) * 0.5
        f = int((hx / 5 + hy / 5)) % 3
        cr[y, x] = [(96, 196, 196), (56, 150, 160), (180, 236, 230)][f]
cr[0, :] = cr[-1, :] = cr[:, 0] = cr[:, -1] = (30, 90, 110)
T['crystal'] = save(cr, 'crystal')

# chalk: soft bone tiles with a wide grout grid
ch = pal((232, 224, 210), (4, 4, 4))
for y in (0, 15, 16, 31):
    ch[y, :] = (196, 188, 176)
for x in (0, 15, 16, 31):
    ch[:, x] = (196, 188, 176)
T['chalk'] = save(ch, 'chalk')

# glass: frosted pale pane, thin frame, not a thick MC window
gl = np.full((N, N, 3), (210, 230, 228), float)
ga = np.full((N, N), 48)
gl[0:2, :] = gl[-2:, :] = gl[:, 0:2] = gl[:, -2:] = (170, 200, 198)
ga[0:2, :] = ga[-2:, :] = ga[:, 0:2] = ga[:, -2:] = 200
for i in range(6, 12):
    gl[i, i + 8] = (255, 255, 255)
    ga[i, i + 8] = 140
T['glass'] = save(gl, 'glass', ga)

# foundation: dark basalt with a regular geometric grid, not noisy bedrock
br = pal((40, 42, 50), (6, 6, 6))
for i in range(0, N, 8):
    br[i, :] = (28, 30, 36)
    br[:, i] = (28, 30, 36)
T['foundation'] = save(quant(br, 8), 'foundation')

# inventory icons: axonometric cubes from the new faces
def iso(top, side, name, size=48):
    top_im = Image.open(f'src/static/tex/{top}.png').convert('RGBA').resize((64, 64), Image.NEAREST)
    side_im = Image.open(f'src/static/tex/{side}.png').convert('RGBA').resize((64, 64), Image.NEAREST)
    W = 128
    out = Image.new('RGBA', (W, W), (0, 0, 0, 0))

    def quad(img, dst, shade):
        src = [(0, 0), (64, 0), (64, 64), (0, 64)]
        A, B = [], []
        for (x, y), (X, Y) in zip(src, dst):
            A.append([X, Y, 1, 0, 0, 0, -x * X, -x * Y]); B.append(x)
            A.append([0, 0, 0, X, Y, 1, -y * X, -y * Y]); B.append(y)
        c = np.linalg.solve(np.array(A, float), np.array(B, float))
        f = img.transform((W, W), Image.PERSPECTIVE, tuple(c), Image.NEAREST)
        a = np.array(f).astype(float)
        a[..., :3] *= shade
        mask = Image.new('L', (W, W), 0)
        ImageDraw.Draw(mask).polygon(dst, fill=255)
        a[..., 3] = np.minimum(a[..., 3], np.array(mask))
        return Image.fromarray(a.clip(0, 255).astype(np.uint8))

    cx, top_y, bot_y, hw = 64, 8, 120, 56
    out.alpha_composite(quad(top_im, [(cx, top_y), (cx + hw, top_y + 30), (cx, top_y + 60), (cx - hw, top_y + 30)], 1.0))
    out.alpha_composite(quad(side_im, [(cx - hw, top_y + 30), (cx, top_y + 60), (cx, bot_y), (cx - hw, bot_y - 30)], 0.78))
    out.alpha_composite(quad(side_im, [(cx, top_y + 60), (cx + hw, top_y + 30), (cx + hw, bot_y - 30), (cx, bot_y)], 0.62))
    out.resize((size, size), Image.LANCZOS).save(f'src/static/icon/{name}.png')


for n, (t, s) in {
    'turf': ('turf', 'turf_side'),
    'stone': ('stone', 'stone'),
    'trunk': ('trunk_end', 'trunk'),
    'boards': ('boards', 'boards'),
    'crystal': ('crystal', 'crystal'),
    'chalk': ('chalk', 'chalk'),
    'glass': ('glass', 'glass'),
}.items():
    iso(t, s, n)

print('ok')
