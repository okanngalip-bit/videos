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


# ---------------- scenes (episode 11 «Шёпот») ----------------
FLOOR = 1350
FL_W = (1150, FLOOR + 400)   # flare lying on the floor (world coords)

def flare_light(ctx, t, power=1.0, r=1300, g=130):
    lx, ly = dev(ctx, *FL_W)
    return (lx, ly, power*(1.05 + 0.08*noise1(t*4)), FLARE, r, g)

def sputter(t):
    """flare power at the very end: sputters and nearly dies"""
    if t < 46.4: return 1.0
    base = 1 - 0.75*smooth((t - 46.4)/1.6)
    return base*(0.6 + 0.4*abs(math.sin(t*21))*(1 if int(t*13) % 4 else 0.3))

def wall_shadow(ctx, x, y, s, ra=(15, -5), la=(15, 5), alpha=0.8, eyes=0.0, mouth=0.0, grin=0.0, tilt=0.0):
    """Gosha's silhouette cast on the wall. x,y = feet; s scale. No outline, pure dark flat shape."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = (0.025, 0.02, 0.03, alpha)
    setc(ctx, col)
    for dx in (-55, 55):
        rrect(ctx, dx-38, -280, 76, 280, 30); ctx.fill()
    ctx.translate(0, -270)
    setc(ctx, col); rrect(ctx, -140, -300, 280, 240, 50); ctx.fill()   # backpack bulk
    rrect(ctx, -125, -310, 250, 330, 70); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for side, ang in ((-1, la), (1, ra)):
        sx = side*112
        a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
        ex, ey = sx + math.sin(a1)*150, -270 + math.cos(a1)*150
        hx, hy = ex + math.sin(a2)*140, ey + math.cos(a2)*140
        ctx.set_line_width(64); ctx.move_to(sx, -270); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        circle(ctx, hx, hy, 34); ctx.fill()
    # neck + head (with Gosha's messy hair bumps)
    rrect(ctx, -32, -340, 64, 60, 20); ctx.fill()
    ctx.save(); ctx.translate(0, -340); ctx.rotate(tilt); ctx.translate(0, 340)
    hy = -430
    circle(ctx, 0, hy, 132); ctx.fill()
    circle(ctx, -128, hy+10, 24); ctx.fill(); circle(ctx, 128, hy+10, 24); ctx.fill()
    for (ax, ay, r) in [(-100, -95, 46), (-50, -125, 50), (10, -135, 52), (70, -118, 50), (115, -80, 42), (-125, -40, 34), (128, -35, 32)]:
        circle(ctx, ax, hy+ay, r); ctx.fill()
    if eyes > 0:
        for ex in (-46, 46):
            setc(ctx, (0.95, 0.95, 0.92, eyes)); ellipse(ctx, ex, hy + 2, 15, 9 + 3*eyes); ctx.fill()
    my = hy + 66
    if grin > 0:
        w = 30 + 55*grin
        setc(ctx, (0.92, 0.9, 0.85, min(1, grin*1.5)))
        open_ = 10 + 26*mouth
        ctx.move_to(-w, my - 14*grin); ctx.curve_to(-w*0.5, my + open_ + 10, w*0.5, my + open_ + 10, w, my - 14*grin)
        ctx.curve_to(w*0.5, my + 6, -w*0.5, my + 6, -w, my - 14*grin); ctx.fill()
        setc(ctx, (0.025, 0.02, 0.03, 1)); ctx.set_line_width(4)
        for i in range(-4, 5):
            ctx.move_to(i*w/5, my + 2); ctx.line_to(i*w/5, my + open_*0.9 + 4); ctx.stroke()
    elif mouth > 0.02:
        setc(ctx, (0.92, 0.9, 0.85, 0.9)); ellipse(ctx, 0, my, 20 + 10*mouth, 2 + 16*mouth); ctx.fill()
    ctx.restore()
    ctx.restore()

def floor_shadows(ctx, t, v_gap=0.0, v_turn=0.0, v_eyes=0.0, g_turn=0.0, g_eyes=0.0, power=1.0):
    lxw, lyw = FL_W
    draw_flare(ctx, lxw, lyw, 1.57, t, power=power)
    a = 0.8*min(1, 0.4 + 0.6*power)
    # Vovan's shadow (upper); may detach from his feet and slide away
    sh_x = 660 - v_gap
    shadow_on_floor(ctx, sh_x, FLOOR + 230, lxw + 0, lyw, 640, alpha=a, width=1.0, head_off=60*v_turn, eyes=v_eyes)
    if v_turn > 0:  # head turning back toward the boys
        setc(ctx, (0.03, 0.02, 0.03, a*v_turn))
        ellipse(ctx, sh_x - 640*0.9 + 60*v_turn + 12*v_turn, FLOOR + 230 - 30*v_turn, 34, 22); ctx.fill()
    # Gosha's shadow (lower)
    shadow_on_floor(ctx, 780, FLOOR + 470, lxw, lyw, 640, alpha=a*0.95, width=1.0, head_off=-70*g_turn, eyes=g_eyes)
    if g_turn > 0:
        setc(ctx, (0.03, 0.02, 0.03, a*g_turn))
        ellipse(ctx, 780 - 640*0.9 - 70*g_turn + 10*g_turn, FLOOR + 470 - 34*g_turn, 34, 22); ctx.fill()
    # feet of the two at the edge of the light
    for (fx, fy, who) in ((660, FLOOR + 230, 'vovan'), (780, FLOOR + 470, 'gosha')):
        ch = CHARS[who]
        for dx in (-50, 50):
            setc(ctx, ch['pants']); rrect(ctx, fx + dx - 34, fy - 260, 68, 240, 28); ctx.fill()
            setc(ctx, ch['shoes']); rrect(ctx, fx + dx - 42, fy - 40, 88, 40, 18); ctx.fill()

def scene1(ctx, t):  # recap: gosha's shadow looking at vovan's, then snaps back
    k = smooth(t/5.8)
    begin(ctx, zoom=lerp(1.3, 1.15, k), cx=lerp(360, 440, k), cy=lerp(1600, 1560, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR)
    snap = smooth((t - 4.2)/0.25)
    floor_shadows(ctx, t, g_turn=1 - snap, g_eyes=1 - snap)
    return [flare_light(ctx, t)], (0.025, 0.025, 0.035)

def scene2(ctx, t):  # vovan whispers, frozen
    k = (t - 5.8)/4.8
    begin(ctx, zoom=lerp(2.2, 2.45, smooth(k)), cx=lerp(400, 410, k), cy=930, shake=2.5, t=t)
    draw_basement(ctx, FLOOR)
    m = mouth_env('01_vovan', t)
    draw_person(ctx, 'vovan', 400, FLOOR + 230, 0.9, dict(la=(20, 10), ra=(20, -10), look=(0.7, 0.7), brow=0.9, mouth=m, lid=0.1, pale=0.3))
    lx, ly = dev(ctx, 1000, FLOOR + 300)
    return [(lx, ly, 1.35 + 0.08*noise1(t*4), FLARE, 1000, 0)], (0.03, 0.03, 0.045)

def gosha_arm(t, t0):
    """raised arm angle, waving; t0 = when it starts rising"""
    u = smooth((t - t0)/0.5)
    wave = math.sin(max(0, t - t0 - 0.5)*3.0)*22*u
    return (lerp(15, 150, u) + wave, lerp(-5, 25, u))

def scene3(ctx, t):  # gosha: "да брось... смотри" raises arm
    k = (t - 10.6)/4.2
    begin(ctx, zoom=lerp(2.0, 2.15, smooth(k)), cx=700, cy=lerp(920, 900, k), shake=2, t=t)
    draw_basement(ctx, FLOOR)
    m = mouth_env('02_gosha', t)
    draw_person(ctx, 'gosha', 700, FLOOR + 240, 0.9, dict(la=(15, 5), ra=gosha_arm(t, 13.6), look=(-0.6, 0.1), brow=0.5, mouth=m, pale=0.6))
    lx, ly = dev(ctx, 1050, FLOOR + 300)
    return [(lx, ly, 1.35 + 0.08*noise1(t*4), FLARE, 1000, 0)], (0.03, 0.03, 0.045)

SH_X, SH_S = 400, 1.22   # wall shadow placement

def scene4(ctx, t):  # wide: gosha waves, his shadow on the wall copies a second late; girl whispers
    k = (t - 14.8)/5.2
    begin(ctx, zoom=lerp(1.0, 1.08, smooth(k)), cx=560, cy=lerp(1000, 980, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR, show_vent=True)
    wall_shadow(ctx, SH_X, FLOOR, SH_S, ra=gosha_arm(t - 1.0, 13.6), alpha=0.78)
    draw_person(ctx, 'girl', 150, FLOOR + 200, 0.62, dict(look=(1, 0), brow=1.0, mouth=mouth_env('03_girl', t), la=(20, 30), ra=(20, 30)))
    draw_person(ctx, 'gosha', 760, FLOOR + 160, 0.8, dict(la=(15, 5), ra=gosha_arm(t, 13.6), look=(-0.8, 0), brow=0.6, pale=0.6))
    draw_flare(ctx, 1000, FLOOR + 420, 1.57, t)
    lx, ly = dev(ctx, 1000, FLOOR + 420)
    return [(lx, ly, 1.1 + 0.08*noise1(t*4), FLARE, 1300, 120)], (0.03, 0.03, 0.04)

def scene5(ctx, t):  # narrator: slow push to the shadow, arm frozen up, head tilts
    k = smooth((t - 20.0)/3.4)
    begin(ctx, zoom=lerp(1.1, 1.7, k), cx=lerp(560, SH_X + 40, k), cy=lerp(980, 700, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR)
    tilt = -0.18*smooth((t - 22.0)/0.9)
    wall_shadow(ctx, SH_X, FLOOR, SH_S, ra=gosha_arm(19.0, 13.6), alpha=0.8, tilt=tilt)
    draw_person(ctx, 'gosha', 760, FLOOR + 160, 0.8, dict(la=(15, 5), ra=(20, -5), look=(-1, -0.6), brow=1.0, pale=0.8))
    draw_flare(ctx, 1000, FLOOR + 420, 1.57, t)
    lx, ly = dev(ctx, 1000, FLOOR + 420)
    return [(lx, ly, 1.1 + 0.08*noise1(t*4), FLARE, 1300, 120)], (0.025, 0.025, 0.035)

HEAD_W = (SH_X, FLOOR - (430 + 270)*SH_S)   # wall-shadow head centre, world coords

def shadow_close(ctx, t, zoom, mouth, eyes, grin, tilt=-0.18):
    begin(ctx, zoom=zoom, cx=HEAD_W[0], cy=HEAD_W[1] + 120, shake=2, t=t)
    draw_basement(ctx, FLOOR)
    wall_shadow(ctx, SH_X, FLOOR, SH_S, ra=gosha_arm(19.0, 13.6), alpha=0.85, eyes=eyes, mouth=mouth, grin=grin, tilt=tilt)
    lx, ly = dev(ctx, 1000, FLOOR + 420)
    return [(lx, ly, 1.25 + 0.08*noise1(t*4), FLARE, 1500, 0)], (0.02, 0.02, 0.03)

def scene6(ctx, t):  # shadow whispers the password question
    k = smooth((t - 23.4)/4.4)
    eyes = smooth((t - 23.5)/0.3)
    return shadow_close(ctx, t, lerp(2.1, 2.5, k), mouth_env('05_shadow', t), eyes, 0.0)

def scene7(ctx, t):  # vovan answers automatically
    k = (t - 27.8)/2.6
    begin(ctx, zoom=lerp(2.4, 2.75, smooth(k)), cx=400, cy=lerp(910, 900, k), shake=1.0, t=t)
    draw_basement(ctx, FLOOR)
    m = mouth_env('06_vovan', t)
    draw_person(ctx, 'vovan', 400, FLOOR + 230, 0.9, dict(la=(10, 5), ra=(10, -5), look=(0, 0), brow=0.2, mouth=m, lid=0.25, pale=0.55))
    lx, ly = dev(ctx, 1000, FLOOR + 300)
    return [(lx, ly, 1.4 + 0.08*noise1(t*4), FLARE, 1000, 0)], (0.03, 0.03, 0.045)

def scene8(ctx, t):  # girl screams
    k = (t - 30.4)/2.2
    begin(ctx, zoom=lerp(2.3, 2.5, smooth(k)), cx=lerp(160, 175, k), cy=lerp(1110, 1100, k), shake=4 + 5*clamp(1 - abs(t - 30.8)/0.4), t=t)
    draw_basement(ctx, FLOOR)
    m = mouth_env('07_girl', t)
    reach = smooth((t - 30.6)/0.35)
    draw_person(ctx, 'girl', 150, FLOOR + 200, 0.62, dict(look=(1, 0), brow=1.0, mouth=max(m, 0.1), la=(20, 30), ra=(lerp(20, 95, reach), lerp(30, -10, reach))))
    lx, ly = dev(ctx, 1000, FLOOR + 420)
    return [(lx, ly, 1.1 + 0.08*noise1(t*4), FLARE, 1300, 0), (dev(ctx, 150, 1050)[0], dev(ctx, 150, 1050)[1], 0.15, (0.5, 0.55, 0.8), 300, 0)], (0.03, 0.03, 0.04)

def scene9(ctx, t):  # shadow grins: "спасибо, Вован..."
    k = smooth((t - 32.6)/5.8)
    g = smooth((t - 32.7)/0.6)
    return shadow_close(ctx, t, lerp(2.6, 1.9, k), mouth_env('08_shadow', t), 1.0, g)

def scene10(ctx, t):  # floor: vovan's shadow detaches from his feet, then turns head toward the boys
    k = (t - 38.4)/9.9
    begin(ctx, zoom=lerp(0.95, 1.02, smooth(k)), cx=lerp(330, 260, k), cy=lerp(1560, 1590, k),
          shake=1.5 + 6*clamp(1 - abs(t - 46.0)/0.4), t=t)
    draw_basement(ctx, FLOOR)
    gap = 230*smooth((t - 41.9)/3.0)
    turn = smooth((t - 44.6)/1.2)
    p = sputter(t)
    floor_shadows(ctx, t, v_gap=gap, v_turn=turn, v_eyes=smooth((t - 45.8)/0.3), g_eyes=0.6*smooth((t - 38.8)/1.0), power=p)
    return [flare_light(ctx, t, power=p)], (0.02, 0.02, 0.03)

SCENES = [  # (start, end, fn)
    (0.0, 5.8, scene1), (5.8, 10.6, scene2), (10.6, 14.8, scene3), (14.8, 20.0, scene4), (20.0, 23.4, scene5),
    (23.4, 27.8, scene6), (27.8, 30.4, scene7), (30.4, 32.6, scene8), (32.6, 38.4, scene9), (38.4, 48.3, scene10),
]
XF = 0.3  # crossfade
END = 48.3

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
        d.text((70, 230), "СЕРИЯ 11 · «ШЁПОТ»", font=MONO, fill=(int(220*a),)*3)
    if t >= END:
        txt = "ПРОДОЛЖЕНИЕ СЛЕДУЕТ…"
        n = int(clamp((t - END - 0.3)/1.2) * len(txt))
        tw = d.textlength(txt, font=MONO_BIG)
        flick = 0.85 + 0.15*math.sin(t*40) if t < END + 1.7 else 1
        d.text(((W - tw)/2, 920), txt[:n], font=MONO_BIG, fill=(int(210*flick), 40, 35))
        if t > END + 2.0:
            a = smooth((t - END - 2.0)/0.4)
            d.text(((W - d.textlength('ТЕМНОТА · 12', font=MONO))/2, 1020), 'ТЕМНОТА · 12', font=MONO, fill=(int(140*a),)*3)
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
