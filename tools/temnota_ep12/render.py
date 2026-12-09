import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 51.0
TIMING = json.load(open("./timing.json"))
RNG = np.random.default_rng(7)

# ---------------- helpers ----------------
def hexc(h, a=1.0):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4)) + (a,)

def lerp(a, b, t): return a + (b - a) * t
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(t): t = clamp(t); return t*t*(3-2*t)
def ease_out(t): t = clamp(t); return 1-(1-t)**3
def ease_in(t): t = clamp(t); return t**3
def mix(c1, c2, t): return tuple(lerp(a, b, t) for a, b in zip(c1, c2))

def setc(ctx, c):
    if len(c) == 3: ctx.set_source_rgb(*c)
    else: ctx.set_source_rgba(*c)

def rrect(ctx, x, y, w, h, r):
    r = min(r, w/2, h/2)
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0)
    ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi)
    ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

def circle(ctx, x, y, r):
    ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2*math.pi)

def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore()

def mouth_env(name, t):
    for L in TIMING:
        if L['file'] == name:
            i = int((t - L['start']) * FPS)
            if 0 <= i < len(L['env']):
                e = L['env'][i]
                return clamp((e - 0.08) * 1.6)
    return 0.0

def noise1(t, seed=0):
    return (math.sin(t*7.1+seed)*0.5 + math.sin(t*13.7+seed*2.3)*0.3 + math.sin(t*29.3+seed*0.7)*0.2)

# ---------------- palette ----------------
SKIN = hexc('#e0a57e')
SKIN_PALE = hexc('#b9b2a8')
C = dict(
    wall=hexc('#565049'), wall2=hexc('#4b463f'), floor=hexc('#5a544b'), floor2=hexc('#4a453e'),
    pipe=hexc('#2b2b2c'), pipe_hi=hexc('#3c3c3e'),
)

CHARS = {
    'vovan': dict(jacket=hexc('#5d6675'), jacket2=hexc('#4c5462'), pants=hexc('#2a2d33'), hair=hexc('#1c1a1a'),
                  shoes=hexc('#1a1a1a'), hairstyle='short'),
    'gosha': dict(jacket=hexc('#3f5d3c'), jacket2=hexc('#344d32'), pants=hexc('#3a3f4c'), hair=hexc('#b5602b'),
                  shoes=hexc('#2a201a'), hairstyle='messy', backpack=hexc('#7a4a2a')),
    'girl': dict(jacket=hexc('#6a4c7c'), jacket2=hexc('#583f68'), pants=hexc('#2f2f3a'), hair=hexc('#2d1f17'),
                 shoes=hexc('#1a1a1a'), hairstyle='pigtails'),
}

# ---------------- character ----------------
def draw_person(ctx, who, x, y, s, pose=None):
    """x,y = feet center. s scale. ~800*s tall"""
    p = dict(la=(200, 20), ra=(160, -20), look=(0, 0), mouth=0.0, brow=0.0, lid=0.0, pale=0.0,
             copy=0.0, smile=0.0, lean=0.0, legs=True, sx=0.0, tremble=0.0, mouth_shape='o', eyes_glow=0.0,
             hand_items=None)
    if pose: p.update(pose)
    ch = CHARS['gosha' if who == 'copy' else who]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if p['tremble']:
        ctx.translate(math.sin(p['tremble']*91)*4, math.cos(p['tremble']*77)*3)
    skin = mix(SKIN, SKIN_PALE, p['pale'])
    # legs
    if p['legs']:
        for dx in (-55, 55):
            setc(ctx, ch['pants']); rrect(ctx, dx-38 + p['sx']*(1 if dx > 0 else -1), -280, 76, 270, 30); ctx.fill()
            setc(ctx, ch['shoes']); rrect(ctx, dx-46 + p['sx']*(1 if dx > 0 else -1), -40, 98, 44, 20); ctx.fill()
    ctx.save()
    ctx.translate(0, -270)
    ctx.rotate(p['lean'])
    # backpack straps behind
    if 'backpack' in ch:
        setc(ctx, ch['backpack']); rrect(ctx, -140, -300, 280, 240, 50); ctx.fill()
    # torso
    setc(ctx, ch['jacket']); rrect(ctx, -125, -310, 250, 330, 70); ctx.fill()
    setc(ctx, ch['jacket2']); rrect(ctx, -10, -300, 20, 310, 8); ctx.fill()
    if 'backpack' in ch:
        setc(ctx, mix(ch['backpack'], (0, 0, 0, 1), 0.25))
        rrect(ctx, -95, -300, 26, 230, 10); ctx.fill(); rrect(ctx, 69, -300, 26, 230, 10); ctx.fill()
    if who == 'vovan':  # hood
        setc(ctx, ch['jacket2']); ellipse(ctx, 0, -300, 115, 40); ctx.fill()
    # arms: angles in degrees from straight down, (shoulder, elbow-relative)
    def arm(side, ang):
        sx = side * 112
        a1 = math.radians(ang[0]) * side
        a2 = a1 + math.radians(ang[1]) * side
        ex, ey = sx + math.sin(a1)*150, -270 + math.cos(a1)*150
        hx, hy = ex + math.sin(a2)*140, ey + math.cos(a2)*140
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        setc(ctx, ch['jacket']); ctx.set_line_width(64)
        ctx.move_to(sx, -270); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        setc(ctx, skin); circle(ctx, hx, hy, 32); ctx.fill()
        return hx, hy
    lh = arm(-1, p['la'])
    rh = arm(1, p['ra'])
    p['_hands'] = (lh, rh)
    # head
    hy = -430
    if p['tremble']:
        hy += math.sin(p['tremble']*133)*3
    setc(ctx, skin); rrect(ctx, -32, -340, 64, 60, 20); ctx.fill()
    circle(ctx, 0, hy, 128); ctx.fill()
    # ears
    circle(ctx, -128, hy+10, 24); ctx.fill(); circle(ctx, 128, hy+10, 24); ctx.fill()
    # hair
    setc(ctx, ch['hair'])
    hs = ch['hairstyle']
    if hs == 'short':
        ctx.new_path(); ctx.arc(0, hy, 134, math.pi*1.02, math.pi*1.98); ctx.close_path(); ctx.fill()
        rrect(ctx, -134, hy-60, 40, 70, 18); ctx.fill(); rrect(ctx, 94, hy-60, 40, 70, 18); ctx.fill()
    elif hs == 'messy':
        ctx.new_path(); ctx.arc(0, hy, 136, math.pi*1.0, math.pi*2.0); ctx.close_path(); ctx.fill()
        for i, (ax, ay, r) in enumerate([(-100, -95, 46), (-50, -125, 50), (10, -135, 52), (70, -118, 50), (115, -80, 42), (-125, -40, 34), (128, -35, 32)]):
            circle(ctx, ax, hy+ay, r); ctx.fill()
        ctx.move_to(-60, hy-60); ctx.line_to(-20, hy-15); ctx.line_to(10, hy-60); ctx.line_to(50, hy-20); ctx.line_to(90, hy-65); ctx.line_to(90, hy-90); ctx.line_to(-60, hy-90); ctx.close_path(); ctx.fill()
    elif hs == 'pigtails':
        ctx.new_path(); ctx.arc(0, hy, 134, math.pi*1.0, math.pi*2.0); ctx.close_path(); ctx.fill()
        circle(ctx, -150, hy+40, 48); ctx.fill(); circle(ctx, 150, hy+40, 48); ctx.fill()
        ctx.move_to(-134, hy); ctx.curve_to(-60, hy-30, 60, hy-30, 134, hy); ctx.line_to(134, hy-60); ctx.line_to(-134, hy-60); ctx.close_path(); ctx.fill()
    # eyes
    lx, ly = p['look']
    for ex in (-48, 48):
        ey = hy + 5
        if p['copy'] > 0.5:
            setc(ctx, hexc('#0b0b0d')); ellipse(ctx, ex, ey, 34, 38); ctx.fill()
            setc(ctx, (1, 1, 1, 0.9)); circle(ctx, ex + lx*6, ey + ly*6, 5 + 3*p['eyes_glow']); ctx.fill()
        else:
            setc(ctx, hexc('#f3efe6')); ellipse(ctx, ex, ey, 32, 36); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, ex + lx*14, ey + ly*14, 10); ctx.fill()
        if p['lid'] > 0:
            setc(ctx, skin)
            ctx.rectangle(ex-40, ey-44, 80, 80*p['lid']*0.55); ctx.fill()
    # brows
    setc(ctx, mix(ch['hair'], (0, 0, 0, 1), 0.3)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    b = p['brow']  # +1 fear (inner up), -1 angry
    for side in (-1, 1):
        ex = side*48
        ctx.move_to(ex - side*28, hy-58 - b*14); ctx.line_to(ex + side*28, hy-50 + b*6); ctx.stroke()
    # mouth
    my = hy + 72
    if p['smile'] > 0:
        w = 34 + 40*p['smile']
        setc(ctx, hexc('#3a0d0d'))
        ctx.move_to(-w, my-8); ctx.curve_to(-w*0.5, my+12+26*p['smile'], w*0.5, my+12+26*p['smile'], w, my-8)
        ctx.curve_to(w*0.5, my+4, -w*0.5, my+4, -w, my-8); ctx.fill()
        if p['smile'] > 0.6:
            setc(ctx, hexc('#e9e4d6'))
            for i in range(-3, 4):
                ctx.move_to(i*w/4.5 - 5, my+1); ctx.line_to(i*w/4.5 + 5, my+1); ctx.line_to(i*w/4.5, my+10); ctx.close_path(); ctx.fill()
    else:
        m = p['mouth']
        setc(ctx, hexc('#4a1414'))
        ellipse(ctx, 0, my, 22 + 8*m, 4 + 22*m); ctx.fill()
    ctx.restore()
    ctx.restore()
    # return world-space hands
    out = []
    for hx, hy2 in (lh, rh):
        X = hx * s
        Yr = hy2  # in rotated torso space (ignore lean for simplicity)
        out.append((x + X, y + (-270 + Yr) * s))
    return out

def draw_flare(ctx, x, y, ang, t, power=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    setc(ctx, hexc('#b3261e')); rrect(ctx, -14, -10, 28, 130, 8); ctx.fill()
    setc(ctx, hexc('#e8d9c2')); rrect(ctx, -14, 60, 28, 18, 4); ctx.fill()
    if power > 0.02:
        setc(ctx, (1, 0.95, 0.8, 1)); circle(ctx, 0, -14, 16*power + 4); ctx.fill()
        setc(ctx, (1, 0.45, 0.25, 0.55*power)); circle(ctx, 0, -18, 34*power); ctx.fill()
    ctx.restore()
    # sparks
    if power > 0.1:
        rnd = random.Random(int(t*30))
        for i in range(int(14*power)):
            a = rnd.uniform(-math.pi, 0); r = rnd.uniform(20, 120)*power
            sx = x + math.sin(ang)*14 + math.cos(a)*r
            sy = y - math.cos(ang)*14 + math.sin(a)*r + rnd.uniform(0, 30)
            setc(ctx, (1, rnd.uniform(0.6, 0.95), 0.4, rnd.uniform(0.5, 1))); circle(ctx, sx, sy, rnd.uniform(2, 5)); ctx.fill()
    # smoke wisps
    for i in range(5):
        k = (t*0.35 + i/5) % 1
        setc(ctx, (0.6, 0.55, 0.55, 0.12*(1-k)*power))
        circle(ctx, x + math.sin(t*1.3+i)*30*k + 10, y - 40 - k*380, 30 + 70*k); ctx.fill()

# ---------------- background ----------------
STAINS = [(RNG.uniform(0, 1500), RNG.uniform(0, 1250), RNG.uniform(40, 160), RNG.uniform(0.03, 0.08)) for _ in range(28)]
CRACKS = [[(RNG.uniform(0, 1500), RNG.uniform(200, 1200))] for _ in range(6)]
for c in CRACKS:
    for k in range(5):
        x, y = c[-1]; c.append((x + RNG.uniform(-40, 40), y + RNG.uniform(10, 50)))

def draw_basement(ctx, floor_y=1350, vent_open=False, vent_rattle=0.0, show_vent=True, mats=True):
    # wall (wide world, x from -300 to 1500)
    setc(ctx, C['wall']); ctx.rectangle(-600, -400, 2400, floor_y + 400); ctx.fill()
    # panels
    setc(ctx, C['wall2'])
    for i in range(-2, 8):
        ctx.rectangle(i*260 - 6, -400, 12, floor_y + 400); ctx.fill()
    setc(ctx, hexc('#4a5a52')); ctx.rectangle(-600, floor_y - 330, 2400, 330); ctx.fill()  # painted lower wall (school)
    setc(ctx, hexc('#3e4c45')); ctx.rectangle(-600, floor_y - 336, 2400, 12); ctx.fill()
    for (x, y, r, a) in STAINS:
        setc(ctx, (0, 0, 0, a)); ellipse(ctx, x - 200, y, r, r*0.7); ctx.fill()
    ctx.set_line_width(3); setc(ctx, (0, 0, 0, 0.25))
    for c in CRACKS:
        ctx.move_to(c[0][0]-200, c[0][1])
        for (x, y) in c[1:]: ctx.line_to(x-200, y)
        ctx.stroke()
    # pipes
    for (yy, r) in ((120, 30), (190, 20)):
        setc(ctx, C['pipe']); ctx.rectangle(-600, yy - r, 2400, 2*r); ctx.fill()
        setc(ctx, C['pipe_hi']); ctx.rectangle(-600, yy - r + 4, 2400, r*0.5); ctx.fill()
        for bx in range(-500, 1800, 300):
            setc(ctx, hexc('#1f1f20')); ctx.rectangle(bx, yy - r - 6, 26, 2*r + 12); ctx.fill()
    # vent
    if show_vent:
        vx, vy, vw, vh = 640, 300, 260, 160
        setc(ctx, hexc('#2c2c2e')); rrect(ctx, vx - 14, vy - 14, vw + 28, vh + 28, 10); ctx.fill()
        setc(ctx, hexc('#060606')); ctx.rectangle(vx, vy, vw, vh); ctx.fill()
        if not vent_open:
            ctx.save()
            ctx.translate(vx + vw/2, vy + vh/2)
            ctx.rotate(math.sin(vent_rattle*60)*0.02*min(1, vent_rattle*3))
            ctx.translate(-(vx + vw/2), -(vy + vh/2))
            setc(ctx, hexc('#55575b'))
            for i in range(7):
                ctx.rectangle(vx, vy + 8 + i*22, vw, 10); ctx.fill()
            setc(ctx, hexc('#6a6c70'))
            for (cx, cy) in ((vx+8, vy+8), (vx+vw-8, vy+8), (vx+8, vy+vh-8), (vx+vw-8, vy+vh-8)):
                circle(ctx, cx, cy, 6); ctx.fill()
            ctx.restore()
        else:
            # grille hanging by one corner
            ctx.save(); ctx.translate(vx, vy + vh); ctx.rotate(1.25)
            setc(ctx, hexc('#55575b'))
            for i in range(7):
                ctx.rectangle(0, 8 + i*22, vw, 10); ctx.fill()
            ctx.restore()
    # shelves with stuff (left)
    setc(ctx, hexc('#3a2e25'))
    for yy in (560, 760, 960):
        ctx.rectangle(-560, yy, 400, 18); ctx.fill()
    ctx.rectangle(-560, 520, 18, floor_y - 520); ctx.fill(); ctx.rectangle(-178, 520, 18, floor_y - 520); ctx.fill()
    jars = [(-520, 560, 50, 80, '#6b7b5a'), (-450, 560, 60, 60, '#8a6d48'), (-370, 560, 45, 90, '#5e6c7a'),
            (-500, 760, 90, 70, '#6f4f3a'), (-380, 760, 70, 110, '#4f5a48'), (-520, 960, 140, 90, '#5a4d40'), (-350, 960, 120, 60, '#7a6750')]
    for (x, y, w, h, c) in jars:
        setc(ctx, hexc(c)); rrect(ctx, x, y - h, w, h, 8); ctx.fill()
    # gym mats stack (right)
    for i, c in enumerate(['#2f4d78', '#3a5a88', '#2f4d78', '#3a5a88'] if mats else []):
        setc(ctx, hexc(c)); rrect(ctx, 1080, floor_y - 70*(i+1), 420, 66, 14); ctx.fill()
    # floor
    setc(ctx, C['floor']); ctx.rectangle(-600, floor_y, 2400, 1400); ctx.fill()
    setc(ctx, C['floor2']); ctx.set_line_width(4)
    for i in range(-12, 14):
        ctx.move_to(540 + i*90, floor_y); ctx.line_to(540 + i*260, floor_y + 1200); ctx.stroke()
    for j in range(1, 8):
        yy = floor_y + (j**1.6)*24
        ctx.move_to(-600, yy); ctx.line_to(1800, yy); ctx.stroke()
    setc(ctx, (0, 0, 0, 0.35)); ctx.rectangle(-600, floor_y, 2400, 14); ctx.fill()

def rrect_dir(ctx, d, a, b, y0, h):
    x0, x1 = sorted((d*a, d*b))
    rrect(ctx, x0, y0, x1 - x0, h, min(h/2, 30)); ctx.fill()

def shadow_on_floor(ctx, fx, fy, lx, ly, height, alpha=0.6, head_off=0.0, head_turn=0.0, eyes=0.0, width=1.0):
    """projected silhouette from feet (fx,fy) away from light at (lx,ly)."""
    dx = fx - lx
    dirx = 1 if dx >= 0 else -1
    L = height
    ctx.save()
    ctx.translate(fx, fy)
    ang = math.atan2(80, dirx*L)  # slight downward
    ctx.scale(1, 0.32)
    setc(ctx, (0.03, 0.02, 0.03, alpha))
    d = dirx
    w = width
    # legs
    for o in (-38, 38):
        rrect_dir(ctx, d, 0, L*0.46, o*w - 24*w, 48*w)
    # torso
    rrect_dir(ctx, d, L*0.42, L*0.80, -95*w, 190*w)
    # arms
    for o in (-118, 118):
        rrect_dir(ctx, d, L*0.48, L*0.78, o*w - 22*w, 44*w)
    # neck + head
    rrect_dir(ctx, d, L*0.78, L*0.84, -22*w, 44*w)
    hx = d*(L*0.9) + head_off
    ellipse(ctx, hx, 0, 70*w, 85*w); ctx.fill()
    ctx.restore()
    if eyes > 0:
        ex = fx + dirx*(L*0.9) + head_off
        ey = fy
        for k in (-1, 1):
            setc(ctx, (1, 1, 1, eyes))
            ellipse(ctx, ex - dirx*8 + k*0, ey + k*16, 12, 7); ctx.fill()

# ---------------- lighting ----------------
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.55*np.clip(((XX - W/2)/(W*0.75))**2 + ((YY - H/2)/(H*0.7))**2, 0, 1)).astype(np.float32)

def light_pass(img, lights, ambient=(0.05, 0.05, 0.07)):
    L = np.zeros((H, W, 3), np.float32)
    L[:] = ambient
    glow = np.zeros((H, W, 3), np.float32)
    for (lx, ly, inten, col, r, g) in lights:
        if inten <= 0.001: continue
        d2 = ((XX - lx)**2 + (YY - ly)**2) / (r*r)
        f = inten / (1 + d2)
        L += f[..., None] * np.array(col, np.float32)
        if g > 0:
            gg = np.exp(-((XX - lx)**2 + (YY - ly)**2) / (g*g)) * inten * 0.55
            glow += gg[..., None] * np.array(col, np.float32)
    out = img * L * 1.55 + glow
    out *= VIG[..., None]
    return out

def to_array(surf):
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    return buf[..., [2, 1, 0]].astype(np.float32) / 255.0

FLARE = (1.0, 0.42, 0.28)

# ---------------- captions ----------------
FONT = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf', 74)
try: FONT.set_variation_by_name('ExtraBold')
except Exception: pass
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 44)
MONO_BIG = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 62)

def _groups(ws):
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    gs, cur, wsum = [], [], 0
    for i, w in enumerate(ws):
        tw = d.textlength(w['w'] + ' ', font=FONT)
        if cur and (len(cur) >= 3 or wsum + tw > 900):
            gs.append(cur); cur, wsum = [], 0
        cur.append(i); wsum += tw
    if cur: gs.append(cur)
    return gs

GROUPS = {L['file']: _groups(L['words']) for L in TIMING}

def caption_words(t):
    """returns list of (word, key, age) for current chunk, chunks limited by width"""
    for L in TIMING:
        ws = L['words']
        end = L['start'] + L['dur'] + 0.25
        if ws[0]['t'] - 0.05 <= t <= end:
            shown = [w for w in ws if w['t'] <= t]
            if not shown: return []
            idx = len(shown) - 1
            g = [g for g in GROUPS[L['file']] if idx in g][0]
            return [(ws[i]['w'], ws[i]['key'], t - ws[i]['t']) for i in g if i <= idx]
    return []

def draw_captions(pil, t, y=1430):
    words = caption_words(t)
    if not words: return
    d = ImageDraw.Draw(pil)
    sizes = [d.textlength(w + ' ', font=FONT) for w, _, _ in words]
    total = sum(sizes)
    x = (W - total) / 2
    for (w, key, age), sz in zip(words, sizes):
        sc = 1 + 0.25*max(0, 1 - age/0.12)
        f = FONT if sc < 1.02 else ImageFont.truetype(FONT.path, int(74*sc))
        if f is not FONT:
            try: f.set_variation_by_name('ExtraBold')
            except Exception: pass
        col = (244, 190, 60) if key else (255, 255, 255)
        d.text((x, y - (sc-1)*40), w, font=f, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
        x += sz

# ---------------- camera ----------------
def begin(ctx, zoom=1.0, cx=540, cy=960, ox=0, oy=0, rot=0.0, shake=0.0, t=0.0):
    ctx.identity_matrix()
    ctx.translate(W/2, H/2)
    if shake:
        ctx.translate(noise1(t*3, 1)*shake, noise1(t*3, 5)*shake)
        rot += noise1(t*2, 9)*shake*0.0006
    ctx.rotate(rot)
    ctx.scale(zoom, zoom)
    ctx.translate(-cx + ox, -cy + oy)

def dev(ctx, x, y):
    return ctx.user_to_device(x, y)


# ---------------- scenes (episode 12 «Засов») ----------------
FLOOR = 1350
FL_W = (1150, FLOOR + 400)          # dead flare on the floor (from ep 11)
LIGHTER = (1.0, 0.7, 0.42)
DOOR_X0, DOOR_X1, DOOR_TOP = 1110, 1420, FLOOR - 780
BOLT_Y = FLOOR - 470

def draw_lighter(ctx, x, y, t, on=1.0):
    ctx.save(); ctx.translate(x, y)
    setc(ctx, hexc('#2f6fb3')); rrect(ctx, -13, -6, 26, 52, 6); ctx.fill()
    setc(ctx, hexc('#9aa0a6')); rrect(ctx, -13, -16, 26, 12, 3); ctx.fill()
    if on > 0.02:
        fl = 1 + 0.12*noise1(t*6, 3)
        ctx.translate(math.sin(t*9)*1.5, -18)
        setc(ctx, (1, 0.55, 0.2, 0.9*on))
        ctx.move_to(0, -44*fl*on); ctx.curve_to(16*on, -18, 12, 0, 0, 2); ctx.curve_to(-12, 0, -16*on, -18, 0, -44*fl*on); ctx.fill()
        setc(ctx, (1, 0.95, 0.7, on)); ellipse(ctx, 0, -10, 5*on, 12*on); ctx.fill()
    ctx.restore()

def lighter_light(ctx, wx, wy, t, on=1.0, r=650, g=70):
    lx, ly = dev(ctx, wx, wy)
    return (lx, ly, on*(1.25 + 0.1*noise1(t*5, 2)), LIGHTER, r, g)

def draw_door(ctx, open_u=0.0, bolt_u=0.0, eyes=None, t=0.0, bolt=True):
    x0, x1, top = DOOR_X0, DOOR_X1, DOOR_TOP
    setc(ctx, hexc('#2a2622')); ctx.rectangle(x0 - 30, top - 30, x1 - x0 + 60, FLOOR - top + 30); ctx.fill()
    setc(ctx, hexc('#030303')); ctx.rectangle(x0, top, x1 - x0, FLOOR - top); ctx.fill()
    if eyes:  # pairs of eyes in the dark doorway
        for (ex, ey, a, sz) in eyes:
            if a <= 0.01: continue
            for k in (-1, 1):
                setc(ctx, (0.95, 0.93, 0.85, a)); ellipse(ctx, ex + k*16*sz, ey, 8*sz, 5*sz); ctx.fill()
    # bolt keeper on the frame (left)
    setc(ctx, hexc('#3b3d40')); rrect(ctx, x0 - 26, BOLT_Y - 26, 34, 52, 6); ctx.fill()
    # door panel, hinged on the right, swings toward camera
    w = (x1 - x0)*math.cos(open_u*1.25)
    px0 = x1 - w
    ctx.save()
    ctx.rectangle(px0, top, w, FLOOR - top); ctx.clip()
    ctx.translate(x1, 0); ctx.scale(max(w, 1)/(x1 - x0), 1); ctx.translate(-x1, 0)
    setc(ctx, hexc('#4b5154')); ctx.rectangle(x0, top, x1 - x0, FLOOR - top); ctx.fill()
    setc(ctx, hexc('#42474a'))
    for yy in (top + 60, FLOOR - 330):
        rrect(ctx, x0 + 40, yy, x1 - x0 - 80, 270, 10); ctx.fill()
    setc(ctx, hexc('#5c6265'))
    for yy in (top + 20, FLOOR - 30):
        for xx in range(x0 + 25, x1, 52):
            circle(ctx, xx, yy, 6); ctx.fill()
    if bolt: draw_bolt(ctx, bolt_u)
    # handle
    setc(ctx, hexc('#2e3033')); rrect(ctx, x0 + 30, FLOOR - 400, 26, 90, 8); ctx.fill()
    ctx.restore()
    if open_u > 0:  # door edge seen in perspective
        setc(ctx, hexc('#33383a')); ctx.rectangle(px0 - 18*math.sin(open_u*1.25), top, 18*math.sin(open_u*1.25), FLOOR - top); ctx.fill()

def draw_bolt(ctx, bolt_u):
    x0 = DOOR_X0
    setc(ctx, hexc('#2e3033')); rrect(ctx, x0 + 50, BOLT_Y - 22, 90, 44, 6); ctx.fill()
    bx = x0 - 20 + 90*bolt_u
    setc(ctx, hexc('#7d8185')); rrect(ctx, bx, BOLT_Y - 11, 150, 22, 10); ctx.fill()
    setc(ctx, hexc('#8e9296')); circle(ctx, bx + 105, BOLT_Y - 26, 13); ctx.fill()
    ctx.set_line_width(12); ctx.move_to(bx + 105, BOLT_Y); ctx.line_to(bx + 105, BOLT_Y - 26); ctx.stroke()

def bolt_knob(bolt_u):
    return (DOOR_X0 - 20 + 90*bolt_u + 105, BOLT_Y - 26)

def ik_arm(ctx, sx, sy, tx, ty, L1=150, L2=140, bend=1):
    dx, dy = tx - sx, ty - sy
    d = clamp(math.hypot(dx, dy), 1, L1 + L2 - 1)
    a = math.atan2(dy, dx)
    b = math.acos(clamp((L1*L1 + d*d - L2*L2)/(2*L1*d), -1, 1))
    ex, ey = sx + L1*math.cos(a + bend*b), sy + L1*math.sin(a + bend*b)
    hx, hy = sx + (L1 + L2 if math.hypot(dx, dy) > L1 + L2 else 0)*0, 0
    ux, uy = (tx - ex), (ty - ey); n = math.hypot(ux, uy) + 1e-6
    hx, hy = ex + ux/n*L2, ey + uy/n*L2
    ctx.set_line_width(64); ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
    circle(ctx, hx, hy, 34); ctx.fill()

def vovan_shadow(ctx, x, y, s, rise=1.0, reach=None, alpha=0.88, eyes=0.0):
    """Vovan's silhouette standing up on the door. rise 0..1 = emerging from the floor line. reach=(wx,wy) world target for left hand."""
    col = (0.02, 0.015, 0.025, alpha)
    ctx.save()
    ctx.rectangle(-2000, -2000, 6000, y + 2000); ctx.clip()
    ctx.translate(x, y + (1 - rise)*900*s); ctx.scale(s, s)
    setc(ctx, col)
    for dx in (-55, 55):
        rrect(ctx, dx - 38, -280, 76, 290, 30); ctx.fill()
    ctx.translate(0, -270)
    rrect(ctx, -125, -310, 250, 330, 70); ctx.fill()
    ellipse(ctx, 0, -300, 115, 40); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # right arm hangs
    ik_arm(ctx, 112, -270, 150, 15, bend=-1)
    # left arm: reaches for a world target
    if reach:
        lt = ((reach[0] - x)/s, (reach[1] - (y + (1 - rise)*900*s))/s + 270)
        ik_arm(ctx, -112, -270, lt[0], lt[1], bend=-1)
    else:
        ik_arm(ctx, -112, -270, -150, 15, bend=1)
    rrect(ctx, -32, -340, 64, 60, 20); ctx.fill()
    hy = -430
    circle(ctx, 0, hy, 132); ctx.fill()
    circle(ctx, -128, hy + 10, 24); ctx.fill(); circle(ctx, 128, hy + 10, 24); ctx.fill()
    if eyes > 0:
        for ex in (-46, 46):
            setc(ctx, (0.95, 0.95, 0.92, eyes)); ellipse(ctx, ex, hy + 2, 15, 9 + 3*eyes); ctx.fill()
    ctx.restore()

def breath(ctx, x, y, t, t0, s=1.0):
    for i in range(3):
        k = (t - t0 - i*0.25)
        if 0 < k < 1.4:
            setc(ctx, (0.85, 0.85, 0.9, 0.22*(1 - k/1.4)))
            circle(ctx, x + 40*k*s + i*8, y - 30*k*s, (14 + 40*k)*s); ctx.fill()

# --- scene functions: return (lights, ambient)
def scene1(ctx, t):  # the flare dies; total dark
    k = smooth(t/5.6)
    begin(ctx, zoom=lerp(1.35, 1.6, k), cx=FL_W[0] - 120, cy=FL_W[1] - 60, shake=1.0, t=t)
    draw_basement(ctx, FLOOR)
    p = max(0.0, 0.45*(1 - smooth((t - 0.2)/2.2)))
    ember = 0.06 + 0.04*abs(math.sin(t*3.1))
    draw_flare(ctx, FL_W[0], FL_W[1], 1.57, t, power=p)
    lx, ly = dev(ctx, FL_W[0], FL_W[1] - 14)
    return [(lx, ly, p*1.2 + ember, FLARE, 700, 40)], (0.012, 0.012, 0.018)

def girl_pose(t, lit):
    up = smooth((t - 7.6)/0.6)
    return dict(look=(0.3, -0.2), brow=1.0, mouth=mouth_env('02_girl', t), ra=(lerp(15, 40, up), lerp(5, 120, up)), la=(20, 30), lid=0.0)

def scene2(ctx, t):  # girl in the dark: «подождите... у меня зажигалка» -> click, flame
    k = (t - 5.6)/4.4
    begin(ctx, zoom=lerp(2.2, 2.35, smooth(k)), cx=300, cy=lerp(1000, 990, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR)
    hands = draw_person(ctx, 'girl', 300, FLOOR + 200, 0.62, girl_pose(t, True))
    on = smooth((t - 8.55)/0.12)
    hx, hy = hands[1]
    if t > 7.6:
        draw_lighter(ctx, hx, hy - 10, t, on)
    lights = [lighter_light(ctx, hx, hy - 50, t, on, 520, 50)] if on > 0 else []
    if on < 1:  # spark of the click
        sp = clamp(1 - abs(t - 8.5)/0.06)
        if sp > 0:
            lx, ly = dev(ctx, hx, hy - 30); lights.append((lx, ly, 2.0*sp, (1, 0.85, 0.6), 200, 30))
    lights.append((dev(ctx, 900, 1500)[0], dev(ctx, 900, 1500)[1], 0.08, FLARE, 900, 0))
    return lights, (0.03, 0.03, 0.045)

def scene3(ctx, t):  # gosha: «Вован? Ты живой?»
    k = (t - 10.0)/3.8
    begin(ctx, zoom=lerp(2.1, 2.3, smooth(k)), cx=820, cy=lerp(930, 915, k), shake=2, t=t)
    draw_basement(ctx, FLOOR)
    draw_person(ctx, 'gosha', 820, FLOOR + 220, 0.85, dict(la=(15, 5), ra=(15, -5), look=(-0.8, 0.1), brow=1.0, mouth=mouth_env('03_gosha', t), pale=0.5))
    lx, ly = dev(ctx, 420, FLOOR - 420)
    return [(lx, ly, 1.25 + 0.1*noise1(t*5, 2), LIGHTER, 800, 0)], (0.02, 0.02, 0.03)

def scene4(ctx, t):  # vovan: cold, pale, breath vapour
    k = (t - 13.8)/4.8
    begin(ctx, zoom=lerp(2.3, 2.6, smooth(k)), cx=600, cy=lerp(930, 915, k), shake=1.2, t=t)
    draw_basement(ctx, FLOOR)
    tr = t if t > 14.3 else 0
    draw_person(ctx, 'vovan', 600, FLOOR + 220, 0.85, dict(la=(25, 70), ra=(25, 70), look=(0, 0.3), brow=0.8, mouth=mouth_env('04_vovan', t), lid=0.35, pale=0.85, tremble=tr*0.02))
    my = FLOOR + 220 - (270 + 430 - 72)*0.85
    for t0 in (14.5, 15.9, 17.2):
        breath(ctx, 610, my, t, t0, 0.9)
    lx, ly = dev(ctx, 260, FLOOR - 420)
    return [(lx, ly, 1.2 + 0.1*noise1(t*5, 2), LIGHTER, 800, 0)], (0.02, 0.02, 0.03)

GIRL_X, VOV_X, GOSHA_X = 300, 590, 870
def wide_people(ctx, t, lighter_on=1.0, vovan_pose=None, gosha_pose=None, girl_ra=(60, 30)):
    gp = dict(look=(1, 0.6), brow=1.0, mouth=mouth_env('05_girl', t), ra=girl_ra, la=(20, 30))
    hands = draw_person(ctx, 'girl', GIRL_X, FLOOR + 200, 0.62, gp)
    hx, hy = hands[1]
    draw_lighter(ctx, hx, hy - 10, t, lighter_on)
    draw_person(ctx, 'vovan', VOV_X, FLOOR + 185, 0.72, vovan_pose or dict(la=(25, 70), ra=(25, 70), look=(-0.6, 0.6), brow=0.8, pale=0.85, lid=0.3))
    draw_person(ctx, 'gosha', GOSHA_X, FLOOR + 175, 0.72, gosha_pose or dict(la=(15, 5), ra=(15, -5), look=(-1, 0.7), brow=1.0, pale=0.5))
    return hx, hy

def scene5(ctx, t):  # wide, tilt down to the feet: Gosha has a shadow, Vovan has none
    k = smooth((t - 18.6)/3.0)
    begin(ctx, zoom=lerp(1.05, 1.25, k), cx=lerp(600, 640, k), cy=lerp(1000, 1330, k), shake=1.2, t=t)
    draw_basement(ctx, FLOOR, mats=False)
    draw_door(ctx)
    # gosha's shadow on the floor (cast to the right, away from the lighter). Vovan: nothing.
    shadow_on_floor(ctx, GOSHA_X, FLOOR + 175, GIRL_X, FLOOR, 520, alpha=0.75)
    hx, hy = wide_people(ctx, t, girl_ra=(lerp(60, 35, k), lerp(30, -10, k)))
    return [lighter_light(ctx, hx, hy - 50, t, 1.0, 750, 60)], (0.02, 0.02, 0.03)

def scene6(ctx, t):  # the detached shadow slides along the floor to the door
    k = (t - 23.6)/6.0
    u = smooth((t - 23.9)/5.0)
    begin(ctx, zoom=lerp(1.05, 1.0, smooth(k)), cx=lerp(700, 860, smooth(k)), cy=lerp(1420, 1380, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR, mats=False)
    draw_door(ctx)
    shadow_on_floor(ctx, GOSHA_X, FLOOR + 175, GIRL_X, FLOOR, 520, alpha=0.75)
    # vovan's lost shadow: a free silhouette sliding toward the door's foot
    sx = lerp(VOV_X + 60, DOOR_X0 - 120, u)
    wob = math.sin(t*7)*6
    shadow_on_floor(ctx, sx, FLOOR + 300 + wob, sx - 400, FLOOR + 300, 440, alpha=0.85, eyes=0.6*smooth((t - 25.0)/0.5))
    hx, hy = wide_people(ctx, t, girl_ra=(35, -10),
                        vovan_pose=dict(la=(25, 70), ra=(25, 70), look=(1, 0.8), brow=1.0, pale=0.85, lid=0.1),
                        gosha_pose=dict(la=(15, 5), ra=(15, -5), look=(1, 0.8), brow=1.0, pale=0.5))
    return [lighter_light(ctx, hx, hy - 50, t, 1.0, 800, 60)], (0.02, 0.02, 0.03)

def scene7(ctx, t):  # gosha shouts and lunges
    k = (t - 29.6)/3.0
    lunge = smooth((t - 30.3)/0.4)
    begin(ctx, zoom=lerp(2.0, 2.2, smooth(k)), cx=lerp(860, 900, lunge), cy=930, shake=3 + 5*clamp(1 - abs(t - 30.4)/0.4), t=t)
    draw_basement(ctx, FLOOR, mats=False)
    draw_person(ctx, 'gosha', GOSHA_X + 40*lunge, FLOOR + 220, 0.85,
                dict(la=(15, 5), ra=(lerp(15, 95, lunge), lerp(-5, -5, lunge)), look=(1, 0.3), brow=-0.6, mouth=max(0.15, mouth_env('07_gosha', t)), pale=0.4, lean=0.12*lunge))
    lx, ly = dev(ctx, 420, FLOOR - 420)
    return [(lx, ly, 1.25 + 0.1*noise1(t*5, 2), LIGHTER, 900, 0)], (0.02, 0.02, 0.03)

SH_DX, SH_S2 = 1420, 0.9
def scene8(ctx, t):  # on the door: the shadow stands up, reaches the bolt, slides it
    k = smooth((t - 32.6)/6.8)
    begin(ctx, zoom=lerp(1.75, 2.0, k), cx=1300, cy=lerp(FLOOR - 380, FLOOR - 420, k), shake=1.5 + 4*clamp(1 - abs(t - 37.4)/0.3), t=t)
    draw_basement(ctx, FLOOR, mats=False)
    rise = smooth((t - 33.0)/2.0)
    reach_u = smooth((t - 35.2)/1.3)
    bolt_u = smooth((t - 37.15)/0.45)
    draw_door(ctx, 0.0, bolt_u, bolt=False)
    knob = bolt_knob(bolt_u)
    sh_shoulder = (SH_DX - 112*SH_S2, FLOOR - 540*SH_S2)
    rest = (SH_DX - 150*SH_S2, FLOOR - 255*SH_S2)
    tgt = (lerp(rest[0], knob[0], reach_u), lerp(rest[1], knob[1], reach_u))
    # dark pool on the floor where the shadow climbs up
    setc(ctx, (0.02, 0.015, 0.025, 0.85)); ellipse(ctx, SH_DX, FLOOR + 20, 170, 28); ctx.fill()
    vovan_shadow(ctx, SH_DX, FLOOR, SH_S2, rise=rise, reach=tgt, eyes=smooth((t - 36.0)/0.4)*0.9)
    draw_bolt(ctx, bolt_u)
    if reach_u > 0.98:  # shadow fingers wrapped over the knob
        setc(ctx, (0.02, 0.015, 0.025, 0.8)); circle(ctx, tgt[0], tgt[1], 30*SH_S2); ctx.fill()
    lx, ly = dev(ctx, 600, FLOOR - 300)
    return [(lx, ly, 1.1 + 0.1*noise1(t*5, 2), LIGHTER, 1000, 0)], (0.02, 0.02, 0.03)

EYES = [(DOOR_X0 + 60 + (i*97) % 230, DOOR_TOP + 120 + (i*173) % 600, 38.0 + 0.35*i, 0.8 + 0.25*((i*7) % 4)) for i in range(12)]
def scene9(ctx, t):  # door creaks open; eyes in the dark
    k = smooth((t - 39.4)/7.0)
    surge = smooth((t - 45.3)/0.4)
    begin(ctx, zoom=lerp(1.25, 1.55, k) + 0.5*surge, cx=1230, cy=FLOOR - 400, shake=1.5 + 6*clamp(1 - abs(t - 45.4)/0.4), t=t)
    draw_basement(ctx, FLOOR, mats=False)
    op = smooth((t - 39.6)/2.0)
    eyes = [(x, y, smooth((t - (41.4 + (a - 38.0)))/0.25)*(0.9 + 0.1*math.sin(t*3 + a)), sz*(1 + 0.4*surge)) for (x, y, a, sz) in EYES]
    draw_door(ctx, op, 1.0, eyes)
    on = 1 - smooth((t - 45.5)/0.25)
    lx, ly = dev(ctx, 650, FLOOR - 300)
    return [(lx, ly, on*(1.1 + 0.1*noise1(t*5, 2)), LIGHTER, 1000, 0)], (0.015*on + 0.004, 0.015*on + 0.004, 0.022*on + 0.006)

SCENES = [  # (start, end, fn)
    (0.0, 5.6, scene1), (5.6, 10.0, scene2), (10.0, 13.8, scene3), (13.8, 18.6, scene4), (18.6, 23.6, scene5),
    (23.6, 29.6, scene6), (29.6, 32.6, scene7), (32.6, 39.4, scene8), (39.4, 46.6, scene9),
]
XF = 0.3
END = 46.6

def render_scene(fn, t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    lights, amb = fn(ctx, t)
    surf.flush()
    img = to_array(surf)
    return light_pass(img, lights, amb)

def frame(t):
    if t >= END:
        out = np.zeros((H, W, 3), np.float32)
    else:
        idx = [i for i, (a, b, f) in enumerate(SCENES) if a <= t < b][0]
        a, b, fn = SCENES[idx]
        out = render_scene(fn, t)
        if idx + 1 < len(SCENES) and t > b - XF:
            a2, b2, fn2 = SCENES[idx + 1]
            u = smooth((t - (b - XF))/XF)
            out = out*(1 - u) + render_scene(fn2, a2 + 0.0001)*u
        if idx == len(SCENES) - 1:
            out *= 1 - smooth((t - (END - 0.5))/0.5)
        if t < 0.6:
            out *= smooth(t/0.6)
    out = np.clip(out, 0, 1)
    g = RNG.normal(0, 0.018, (H//2, W//2)).astype(np.float32)
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    out = np.clip(out + g[..., None], 0, 1)
    pil = Image.fromarray((out*255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    if 0.4 < t < 3.9:
        a = smooth((t - 0.4)/0.4) * (1 - smooth((t - 3.4)/0.5))
        d.text((70, 150), "ТЕМНОТА", font=MONO_BIG, fill=(int(230*a), int(60*a), int(50*a)))
        d.text((70, 230), "СЕРИЯ 12 · «ЗАСОВ»", font=MONO, fill=(int(220*a),)*3)
    if t >= END:
        txt = "ПРОДОЛЖЕНИЕ СЛЕДУЕТ…"
        n = int(clamp((t - END - 0.3)/1.2) * len(txt))
        tw = d.textlength(txt, font=MONO_BIG)
        flick = 0.85 + 0.15*math.sin(t*40) if t < END + 1.7 else 1
        d.text(((W - tw)/2, 920), txt[:n], font=MONO_BIG, fill=(int(210*flick), 40, 35))
        if t > END + 2.0:
            a = smooth((t - END - 2.0)/0.4)
            d.text(((W - d.textlength('ТЕМНОТА · 13', font=MONO))/2, 1020), 'ТЕМНОТА · 13', font=MONO, fill=(int(140*a),)*3)
    draw_captions(pil, t)
    return np.asarray(pil)

def render_chunk(i0, i1, path):
    tmp = path.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.rename(tmp, path)

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        os.makedirs('stills', exist_ok=True)
        for ts in sys.argv[2:]:
            t = float(ts)
            Image.fromarray(frame(t)).save(f'./stills/still_{t:05.1f}.jpg', quality=85)
    else:
        i0, i1 = int(sys.argv[2]), int(sys.argv[3])
        render_chunk(i0, i1, sys.argv[4])
