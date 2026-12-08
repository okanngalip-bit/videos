import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 52.0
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

def draw_basement(ctx, floor_y=1350, vent_open=False, vent_rattle=0.0, show_vent=True):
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
    for i, c in enumerate(['#2f4d78', '#3a5a88', '#2f4d78', '#3a5a88']):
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
            ellipse(ctx, ex - dirx*8 + k*0, ey + k*14, 7, 4); ctx.fill()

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

def caption_words(t):
    """returns list of (word, key, age) for current line chunk (max ~3 words)"""
    for L in TIMING:
        ws = L['words']
        end = L['start'] + L['dur'] + 0.25
        if ws[0]['t'] - 0.05 <= t <= end:
            shown = [w for w in ws if w['t'] <= t]
            if not shown: return []
            idx = len(shown) - 1
            # chunk into groups of 3
            g0 = (idx // 3) * 3
            return [(w['w'], w['key'], t - w['t']) for w in ws[g0:idx+1]]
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

# ---------------- scenes ----------------
FLOOR = 1350

def scene1(ctx, t):  # 0-5 wide establishing, camera drifts down to floor
    k = smooth((t - 0.8)/4.0)
    begin(ctx, zoom=lerp(1.25, 1.6, k), cx=lerp(540, 560, k), cy=lerp(1150, 1420, k), shake=3, t=t)
    draw_basement(ctx, FLOOR)
    fl = (330, 900)  # flare in vovan's raised hand approx
    # shadow of vovan only
    shadow_on_floor(ctx, 300, FLOOR + 230, 700, FLOOR + 60, 560, alpha=0.8, width=1.0)
    draw_person(ctx, 'girl', 1180, FLOOR + 60, 0.55, dict(look=(-0.5, 0), brow=0.8, lid=0.1))
    hands = draw_person(ctx, 'vovan', 300, FLOOR + 230, 0.9, dict(ra=(150, 10), la=(20, 10), look=(1, 0.3), brow=0.7))
    draw_person(ctx, 'copy', 760, FLOOR + 240, 0.9, dict(look=(-0.4, 0), la=(15, 5), ra=(15, -5), copy=0.0))
    hx, hy = hands[1]
    draw_flare(ctx, hx, hy - 30, 0.3, t)
    lx, ly = dev(ctx, hx, hy - 50)
    return [(lx, ly, 1.0 + 0.08*noise1(t*4), FLARE, 800, 140)], (0.04, 0.035, 0.05)

def scene2(ctx, t):  # vovan close whisper
    k = (t - 5.0)/4.2
    begin(ctx, zoom=lerp(2.25, 2.4, k), cx=lerp(330, 340, k), cy=930, shake=2.5, t=t)
    draw_basement(ctx, FLOOR)
    m = mouth_env('01_vovan', t)
    hands = draw_person(ctx, 'vovan', 300, FLOOR + 230, 0.9, dict(ra=(150, 10), la=(20, 10), look=(1, 0.1), brow=0.9, mouth=m, lid=0.15))
    hx, hy = hands[1]
    draw_flare(ctx, hx, hy - 30, 0.3, t)
    lx, ly = dev(ctx, hx, hy - 50)
    return [(lx, ly, 1.0 + 0.08*noise1(t*4), FLARE, 900, 260)], (0.03, 0.03, 0.045)

def scene3(ctx, t):  # copy close-up, smile
    k = (t - 9.2)/3.9
    begin(ctx, zoom=lerp(2.5, 2.9, smooth(k)), cx=760, cy=lerp(935, 920, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR)
    m = mouth_env('02_copy', t)
    sm = smooth((t - 11.2)/0.8)
    eyes = 1.0 if t > 11.7 else 0.0
    draw_person(ctx, 'copy', 760, FLOOR + 240, 0.9, dict(look=(-0.6, 0), mouth=m if sm < 0.1 else 0, smile=sm*0.9 if sm > 0.05 else 0,
                                                       copy=eyes, eyes_glow=eyes))
    lx, ly = dev(ctx, 330, 860)
    return [(lx, ly, 0.85 + 0.08*noise1(t*4), FLARE, 1500, 0)], (0.02, 0.02, 0.035)

def scene4(ctx, t):  # vovan backs away, girl whispers from dark
    k = (t - 13.1)/4.1
    begin(ctx, zoom=lerp(1.25, 1.45, smooth(k)), cx=lerp(620, 700, k), cy=1050, shake=2, t=t)
    draw_basement(ctx, FLOOR)
    vx = lerp(330, 210, smooth((t - 13.3)/2.2))
    m = mouth_env('03_girl', t)
    shadow_on_floor(ctx, vx, FLOOR + 230, vx + 400, FLOOR + 60, 560, alpha=0.8, width=1.0)
    draw_person(ctx, 'girl', 1130, FLOOR + 40, 0.62, dict(look=(-0.8, 0), brow=1.0, mouth=m, lid=0.05))
    hands = draw_person(ctx, 'vovan', vx, FLOOR + 230, 0.9, dict(ra=(150, 10), la=(30, 20), look=(1, 0), brow=1.0, sx=6*math.sin(t*9)))
    draw_person(ctx, 'copy', 760, FLOOR + 240, 0.9, dict(look=(-0.6, 0), smile=0.5, copy=1.0, eyes_glow=0.6))
    hx, hy = hands[1]
    draw_flare(ctx, hx, hy - 30, 0.3, t)
    lx, ly = dev(ctx, hx, hy - 50)
    glx, gly = dev(ctx, 1130, 1050)
    return [(lx, ly, 1.0 + 0.08*noise1(t*4), FLARE, 600, 160), (glx, gly, 0.12, (0.5, 0.55, 0.8), 260, 0)], (0.025, 0.025, 0.04)

def flare_power_s5(t):
    base = 1 - smooth((t - 18.2)/3.6)
    fl = 1.0
    if t > 18.6:
        fl = 0.55 + 0.45*abs(math.sin(t*23)) * (1 if (int(t*14) % 5) else 0.2)
    return max(0, base*fl)

def scene5(ctx, t):  # copy steps forward, flare dying
    k = (t - 17.2)/5.0
    p = flare_power_s5(t)
    begin(ctx, zoom=lerp(1.5, 1.85, smooth(k)), cx=lerp(560, 520, k), cy=1000, shake=2 + 4*smooth((t-20)/2), t=t)
    draw_basement(ctx, FLOOR)
    cx = lerp(760, 520, smooth((t - 17.6)/4.0))
    cs = lerp(0.9, 1.05, smooth((t - 17.6)/4.0))
    hands = draw_person(ctx, 'vovan', 210, FLOOR + 230, 0.9, dict(ra=(150, 10), la=(30, 20), look=(1, 0), brow=1.0, mouth=0.4))
    draw_person(ctx, 'copy', cx, FLOOR + 260, cs, dict(look=(-1, 0), smile=0.8, copy=1.0, eyes_glow=1.0,
                                                      la=(25 + 10*math.sin(t*3), 10), ra=(60, 30)))
    hx, hy = hands[1]
    draw_flare(ctx, hx, hy - 30, 0.3, t, power=p)
    lx, ly = dev(ctx, hx, hy - 50)
    return [(lx, ly, p*1.05, FLARE, 600, 150)], (0.018, 0.018, 0.03)

def scene6(ctx, t):  # darkness, vent knocks, real gosha voice
    k = (t - 22.2)/5.4
    begin(ctx, zoom=lerp(1.9, 2.3, smooth(k)), cx=770, cy=lerp(520, 420, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR, vent_rattle=max([0] + [clamp(1 - (t - kt)/0.35) for kt in (22.8, 23.3, 23.8)]))
    # fingers through slats
    f = smooth((t - 24.1)/0.6)
    if f > 0:
        for i in range(4):
            setc(ctx, mix(SKIN_PALE, (0, 0, 0, 1), 0.1)); rrect(ctx, 690 + i*48, 322, 30, 30 + 26*f, 13); ctx.fill()
    # copy eyes glowing in dark at the left bottom
    ex, ey = dev(ctx, 560, FLOOR - 400)
    vx, vy = dev(ctx, 770, 380)
    pulse = 0.08 + 0.05*math.sin(t*3)
    return [(vx, vy, pulse + 0.35*f, (0.55, 0.6, 0.9), 420, 0)], (0.015, 0.015, 0.025)

def scene7(ctx, t):  # vovan shouts, flare re-ignites, throw
    k = (t - 27.6)/3.4
    relight = smooth((t - 27.75)/0.25)
    throw = smooth((t - 30.0)/0.35)
    begin(ctx, zoom=lerp(2.0, 2.2, k), cx=lerp(330, 380, throw), cy=940, shake=5 + 10*relight*(1 - smooth((t-28.6)/0.8)) + 6*throw, t=t)
    draw_basement(ctx, FLOOR)
    m = mouth_env('05_vovan_shout', t)
    ra = (lerp(150, 200, smooth((t-29.6)/0.4)), 10) if throw < 0.01 else (lerp(200, 70, throw), lerp(10, -20, throw))
    hands = draw_person(ctx, 'vovan', 300, FLOOR + 230, 0.9, dict(ra=ra, la=(30, 20), look=(1, 0), brow=-0.8, mouth=max(m, 0.15)))
    hx, hy = hands[1]
    if throw < 0.6:
        draw_flare(ctx, hx, hy - 30, lerp(0.3, 1.4, throw), t, power=0.2 + 0.9*relight)
    lx, ly = dev(ctx, hx, hy - 50)
    return [(lx, ly, (0.25 + 0.95*relight)*(1 + 0.1*noise1(t*6)), FLARE, 800, 240)], (0.02, 0.02, 0.03)

def scene8(ctx, t):  # flare flies, hits copy, copy screeches & crawls onto ceiling
    k = (t - 31.0)/4.0
    hit = 31.55
    whip = smooth((t - 31.0)/0.35)
    begin(ctx, zoom=lerp(1.3, 1.45, k), cx=lerp(450, 640, whip) + lerp(0, 60, smooth((t-32)/2.5)), cy=lerp(1000, 850, smooth((t - 32.0)/2.5)),
          shake=3 + 22*clamp(1 - abs(t - hit)/0.5), t=t, rot=lerp(-0.05, 0, whip))
    draw_basement(ctx, FLOOR)
    # flare path
    if t < hit:
        u = smooth((t - 31.0)/(hit - 31.0))
        fx = lerp(250, 560, u); fy = lerp(900, 950, u) - 160*math.sin(u*math.pi)
        fang = t*14
    else:
        u = smooth((t - hit)/0.5)
        fx = lerp(560, 760, u); fy = lerp(950, FLOOR - 10, u)
        fang = lerp(hit*14, 1.57, u)
    # copy: recoil, then stretch up the wall & crawl along ceiling
    c = smooth((t - hit - 0.15)/0.6)
    climb = smooth((t - hit - 0.6)/1.6)
    if climb < 0.05:
        draw_person(ctx, 'copy', 620 + 40*c, FLOOR + 260, 1.0, dict(look=(-1, 0), smile=0.0, mouth=1.0 if t > hit else 0.2, copy=1.0, eyes_glow=1,
                                                                 la=(150 + 20*c, 40), ra=(150 + 20*c, 40), lean=0.15*c, tremble=t if t > hit else 0))
    else:
        # dark spidery silhouette moving up the wall then along ceiling
        px = lerp(700, 960, climb); py = lerp(1150, 280, smooth(climb*1.5))
        ctx.save(); ctx.translate(px, py)
        setc(ctx, hexc('#050404'))
        ellipse(ctx, 0, 0, 110, 70 + 30*(1-climb)); ctx.fill()
        for i in range(6):
            a = i/6*math.pi*2 + math.sin(t*12 + i)*0.4
            ctx.set_line_width(13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(0, 0); ex = math.cos(a)*280; ey = math.sin(a)*190
            ctx.line_to(ex*0.6, ey*0.6 - 40); ctx.line_to(ex, ey); ctx.stroke()
        for k2 in (-1, 1):
            setc(ctx, (1, 1, 1, 1)); circle(ctx, k2*30, -10, 12); ctx.fill()
        setc(ctx, (0.92, 0.9, 0.85, 1))
        ctx.move_to(-50, 22); ctx.curve_to(-20, 48, 20, 48, 50, 22); ctx.curve_to(20, 34, -20, 34, -50, 22); ctx.fill()
        ctx.restore()
    draw_flare(ctx, fx, fy, fang, t, power=1.0)
    lx, ly = dev(ctx, fx, fy)
    burst = clamp(1 - abs(t - hit)/0.25) * 1.2
    return [(lx, ly, 1.2 + burst, FLARE, 1100 + 300*burst, 160 + 200*burst)], (0.03, 0.03, 0.04)

def scene9(ctx, t):  # pull gosha out of vent, then gosha pale talking
    if t < 36.6:
        k = smooth((t - 35.0)/1.6)
        begin(ctx, zoom=1.7, cx=700, cy=lerp(560, 640, k), shake=4, t=t)
        draw_basement(ctx, FLOOR, vent_open=True)
        # gosha upper body sliding out of vent (rotated, head first)
        ctx.save(); ctx.translate(770, 300 + 200*k); ctx.rotate(lerp(2.9, 3.14, k))
        draw_person(ctx, 'gosha', 0, 0, 0.6, dict(legs=False, la=(170, 0), ra=(170, 0), pale=1, brow=1, lid=0.2, look=(0, 0.2)))
        ctx.restore()
        # vovan arms reaching up from bottom
        draw_person(ctx, 'vovan', 700, FLOOR + 650, 0.9, dict(la=(175, 0), ra=(170, 0), look=(0.2, -1), brow=0.8))
        # dropped burning flare on floor provides light from below
        lx, ly = dev(ctx, 760, FLOOR - 10)
        return [(lx, ly, 1.2, FLARE, 1400, 0)], (0.03, 0.03, 0.04)
    k = (t - 36.6)/4.7
    begin(ctx, zoom=lerp(1.9, 2.15, k), cx=640, cy=lerp(1010, 990, k), shake=2, t=t)
    draw_basement(ctx, FLOOR, vent_open=True)
    m = mouth_env('06_gosha', t)
    draw_person(ctx, 'vovan', 400, FLOOR + 330, 0.85, dict(look=(1, 0), brow=0.9, la=(20, 0), ra=(60, 40)))
    draw_person(ctx, 'gosha', 700, FLOOR + 310, 0.85, dict(look=(-0.8, 0.3), pale=0.85, brow=1.0, mouth=m, lid=0.2,
                                                         la=(40, 60), ra=(30, 70), tremble=t))
    draw_flare(ctx, 880, FLOOR + 230, 1.57, t)
    lx, ly = dev(ctx, 870, FLOOR + 230)
    return [(lx, ly, 1.0 + 0.08*noise1(t*4), FLARE, 700, 150)], (0.02, 0.02, 0.03)

def scene10(ctx, t):  # floor shadows. gosha's shadow lags then turns head
    k = (t - 41.3)/7.0
    begin(ctx, zoom=lerp(1.15, 1.45, smooth(k)), cx=lerp(500, 380, k), cy=lerp(1540, 1600, k), shake=1.5 + 6*clamp(1 - abs(t - 46.6)/0.4), t=t)
    draw_basement(ctx, FLOOR)
    lxw, lyw = 1150, FLOOR + 400
    draw_flare(ctx, lxw, lyw, 1.57, t)
    sway = math.sin(t*3.2)*40  # gosha body trembles/sways
    lag = math.sin((t - 0.7)*3.2)*40
    turn = smooth((t - 45.0)/1.4)
    # vovan shadow (top), gosha shadow (lower)
    shadow_on_floor(ctx, 660, FLOOR + 230, lxw, lyw, 640, alpha=0.8, width=1.0)
    shadow_on_floor(ctx, 780, FLOOR + 470, lxw, lyw, 640, alpha=0.75, width=1.0, head_off=lag*(1 - turn) - 70*turn,
                    eyes=smooth((t - 46.3)/0.4))
    # gosha's shadow neck bends: draw extra head blob toward vovan's shadow
    if turn > 0:
        setc(ctx, (0.03, 0.02, 0.03, 0.75*turn))
        dirx = -1
        L = 640
        hx = 780 + dirx*L*0.9 - 70*turn
        ellipse(ctx, hx + 10*turn, FLOOR + 470 - 34*turn, 34, 22); ctx.fill()
    # feet of the two at the edge
    for (fx, fy, who) in ((660, FLOOR + 230, 'vovan'), (780 + sway*0.1, FLOOR + 470, 'gosha')):
        ch = CHARS[who]
        for dx in (-50, 50):
            setc(ctx, ch['pants']); rrect(ctx, fx + dx - 34, fy - 260, 68, 240, 28); ctx.fill()
            setc(ctx, ch['shoes']); rrect(ctx, fx + dx - 42, fy - 40, 88, 40, 18); ctx.fill()
    lx, ly = dev(ctx, lxw, lyw)
    return [(lx, ly, 1.1 + 0.08*noise1(t*4), FLARE, 1300, 130)], (0.025, 0.025, 0.035)

SCENES = [  # (start, end, fn)
    (0.0, 5.0, scene1), (5.0, 9.2, scene2), (9.2, 13.1, scene3), (13.1, 17.2, scene4), (17.2, 22.2, scene5),
    (22.2, 27.6, scene6), (27.6, 31.0, scene7), (31.0, 35.0, scene8), (35.0, 41.3, scene9), (41.3, 48.3, scene10),
]
XF = 0.3  # crossfade

def render_scene(fn, t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    lights, amb = fn(ctx, t)
    surf.flush()
    img = to_array(surf)
    return light_pass(img, lights, amb)

def frame(t):
    if t >= 48.3:
        out = np.zeros((H, W, 3), np.float32)
    else:
        idx = [i for i, (a, b, f) in enumerate(SCENES) if a <= t < b][0]
        a, b, fn = SCENES[idx]
        out = render_scene(fn, t)
        # crossfade into next scene in last XF seconds
        if idx + 1 < len(SCENES) and t > b - XF and idx not in (5,):  # scene6->7 hard-ish (dark)
            a2, b2, fn2 = SCENES[idx + 1]
            u = smooth((t - (b - XF))/XF)
            out = out*(1 - u) + render_scene(fn2, a2 + 0.0001)*u
        if idx == 9:
            out *= 1 - smooth((t - 47.8)/0.5)
        if t < 0.6:
            out *= smooth(t/0.6)
    out = np.clip(out, 0, 1)
    # grain
    g = RNG.normal(0, 0.018, (H//2, W//2)).astype(np.float32)
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    out = np.clip(out + g[..., None], 0, 1)
    pil = Image.fromarray((out*255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    # title
    if 0.4 < t < 3.6:
        a = smooth((t - 0.4)/0.4) * (1 - smooth((t - 3.1)/0.5))
        col = (int(230*a), int(60*a), int(50*a))
        d.text((70, 150), "ТЕМНОТА", font=MONO_BIG, fill=col)
        d.text((70, 230), "СЕРИЯ 10 · «ТЕНЬ»", font=MONO, fill=(int(220*a),)*3)
    if t >= 48.3:
        txt = "ПРОДОЛЖЕНИЕ СЛЕДУЕТ…"
        n = int(clamp((t - 48.6)/1.2) * len(txt))
        s = txt[:n]
        tw = d.textlength(txt, font=MONO_BIG)
        flick = 0.85 + 0.15*math.sin(t*40) if t < 50 else 1
        d.text(((W - tw)/2, 920), s, font=MONO_BIG, fill=(int(210*flick), 40, 35))
        if t > 50.3:
            a = smooth((t - 50.3)/0.4)
            d.text(((W - d.textlength('ТЕМНОТА · 11', font=MONO))/2, 1020), 'ТЕМНОТА · 11', font=MONO, fill=(int(140*a),)*3)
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
        for ts in sys.argv[2:]:
            t = float(ts)
            Image.fromarray(frame(t)).save(f'./still_{t:05.1f}.jpg', quality=88)
    else:
        i0, i1 = int(sys.argv[2]), int(sys.argv[3])
        render_chunk(i0, i1, sys.argv[4])
