import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 54.0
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
    for light in lights:
        lx, ly, inten, col, r, g = light[:6]
        if inten <= 0.001: continue
        d2 = ((XX - lx)**2 + (YY - ly)**2) / (r*r)
        f = inten / (1 + d2)
        if len(light) > 6:  # cone light (flashlight): direction angle, half width
            ang, hw = light[6], light[7]
            dist = np.sqrt((XX - lx)**2 + (YY - ly)**2) + 1
            cosd = ((XX - lx)*math.cos(ang) + (YY - ly)*math.sin(ang)) / dist
            cone = np.clip((cosd - math.cos(hw)) / (1 - math.cos(hw)) * 2.5, 0, 1)
            f = f * (0.05 + 0.95*cone)
            haze = cone * np.exp(-dist / (r*1.2)) * inten * 0.06
            glow += haze[..., None] * np.array(col, np.float32)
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


# ---------------- scenes (episode 13 «Без хозяев») ----------------
FLOOR = 1350
DOOR_X0, DOOR_X1, DOOR_TOP = 1110, 1420, FLOOR - 780
TORCH = (1.0, 0.93, 0.78)
COLD = (0.55, 0.62, 0.8)
EMIT = {'ctx': None}

def LT(name):
    return [L for L in TIMING if L['file'] == name][0]['start']

T_CLICK = LT('04_narr') + 0.25          # «Щелчок»
T_BLINK = LT('04_narr') + 2.35          # «исчезли»

def emit_ellipse(ctx, x, y, rx, ry, col):
    """self-lit shape (eyes in the dark): drawn after lighting."""
    e = EMIT['ctx']
    if e is None: return
    e.set_matrix(ctx.get_matrix())
    setc(e, col); ellipse(e, x, y, rx, ry); e.fill()

def draw_doorway(ctx, eyes=None, t=0.0):
    """basement door wide open (since ep 12): dark corridor behind, door panel swung toward camera."""
    x0, x1, top = DOOR_X0, DOOR_X1, DOOR_TOP
    setc(ctx, hexc('#2a2622')); ctx.rectangle(x0 - 30, top - 30, x1 - x0 + 60, FLOOR - top + 30); ctx.fill()
    # corridor behind: back wall + floor, so a beam shows it is empty
    setc(ctx, hexc('#2b2925')); ctx.rectangle(x0, top, x1 - x0, FLOOR - top); ctx.fill()
    setc(ctx, hexc('#24221f')); ctx.rectangle(x0 + 50, top + 110, x1 - x0 - 100, FLOOR - top - 200); ctx.fill()
    setc(ctx, hexc('#34312c'))
    ctx.move_to(x0, FLOOR); ctx.line_to(x0 + 50, FLOOR - 90); ctx.line_to(x1 - 50, FLOOR - 90); ctx.line_to(x1, FLOOR); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3b3d40')); rrect(ctx, x0 - 26, FLOOR - 470 - 26, 34, 52, 6); ctx.fill()  # bolt keeper
    # open door panel (hinged right, swung ~70°)
    w = (x1 - x0)*math.cos(1.25)
    setc(ctx, hexc('#4b5154')); ctx.rectangle(x1 - 4, top, 60, FLOOR - top); ctx.fill()
    setc(ctx, hexc('#33383a')); ctx.rectangle(x1 - 4, top, 14, FLOOR - top); ctx.fill()
    if eyes:
        for (ex, ey, a, sz) in eyes:
            if a <= 0.01: continue
            for k in (-1, 1):
                emit_ellipse(ctx, ex + k*16*sz, ey, 8*sz, 5*sz, (0.95, 0.93, 0.85, a))

def draw_torch(ctx, x, y, ang, on=1.0):
    """flashlight held at (x,y), pointing along ang (radians, screen space)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    setc(ctx, hexc('#2c2f33')); rrect(ctx, -70, -17, 110, 34, 10); ctx.fill()
    setc(ctx, hexc('#3d4247')); rrect(ctx, 30, -26, 44, 52, 8); ctx.fill()
    setc(ctx, hexc('#d8d3c4') if on > 0.5 else hexc('#55575b')); rrect(ctx, 70, -22, 8, 44, 3); ctx.fill()
    setc(ctx, hexc('#8a2a22')); rrect(ctx, -30, -21, 18, 8, 3); ctx.fill()
    ctx.restore()

def torch_tip(x, y, ang):
    return x + math.cos(ang)*80, y + math.sin(ang)*80

def torch_light(ctx, x, y, ang, on, hw=0.42, r=900, inten=1.7):
    tx, ty = torch_tip(x, y, ang)
    lx, ly = dev(ctx, tx, ty)
    return (lx, ly, inten*on, TORCH, r, 60*on, ang, hw)

def floor_shadow(ctx, fx, fy, ang, L=420, alpha=0.85, eyes=0.0, w=1.0, persp=0.3):
    """silhouette lying on the floor: feet at (fx,fy), body along floor-plane angle ang."""
    ctx.save()
    ctx.rectangle(-3000, FLOOR + 2, 9000, 4000); ctx.clip()
    ctx.translate(fx, fy); ctx.scale(1, persp); ctx.rotate(ang)
    setc(ctx, (0.03, 0.02, 0.03, alpha))
    for o in (-38, 38):
        rrect(ctx, 0, o*w - 24*w, L*0.46, 48*w, 24*w); ctx.fill()
    rrect(ctx, L*0.42, -95*w, L*0.38, 190*w, 30*w); ctx.fill()
    for o in (-118, 118):
        rrect(ctx, L*0.48, o*w - 22*w, L*0.30, 44*w, 22*w); ctx.fill()
    rrect(ctx, L*0.78, -22*w, L*0.06, 44*w, 10); ctx.fill()
    ellipse(ctx, L*0.9, 0, 70*w, 85*w); ctx.fill()
    m = ctx.get_matrix()
    ctx.restore()
    if eyes > 0.01:
        for k in (-1, 1):
            ex, ey = m.transform_point(L*0.93, k*24*w)
            # drawn on the scene surface (not self-lit) so characters standing in front hide them
            ctx.save(); ctx.identity_matrix(); setc(ctx, (1, 1, 0.97, eyes)); ellipse(ctx, ex, ey, 9, 6); ctx.fill(); ctx.restore()

def breath(ctx, x, y, t, t0, s=1.0):
    for i in range(3):
        k = (t - t0 - i*0.25)
        if 0 < k < 1.4:
            setc(ctx, (0.85, 0.85, 0.9, 0.22*(1 - k/1.4)))
            circle(ctx, x + 40*k*s + i*8, y - 30*k*s, (14 + 40*k)*s); ctx.fill()

def eye_field(t, t0, n, grow):
    rnd = random.Random(5)
    out = []
    for i in range(n):
        ex = DOOR_X0 + 50 + rnd.uniform(0, DOOR_X1 - DOOR_X0 - 100)
        ey = DOOR_TOP + 120 + rnd.uniform(0, 560)
        appear = t0 + i*0.28
        a = smooth((t - appear)/0.3)*(0.85 + 0.15*math.sin(t*3 + i))
        blink = 1 - clamp(1 - abs((t + i*0.37) % 3.1 - 1.5)/0.06)
        out.append((ex, ey, a*blink, (0.8 + 0.25*(i % 4)/3)*(1 + grow)))
    return out

# --- scene functions: return (lights, ambient)
def scene1(ctx, t):  # total dark: open door, eyes multiply, footsteps closer
    k = smooth(t/7.3)
    begin(ctx, zoom=lerp(1.35, 1.7, k), cx=1260, cy=FLOOR - 400, shake=1.2, t=t)
    draw_basement(ctx, FLOOR, mats=False)
    draw_doorway(ctx, eye_field(t, 2.6, 16, 0.5*k), t)
    return [(dev(ctx, 700, FLOOR - 300)[0], dev(ctx, 700, FLOOR - 300)[1], 0.12, COLD, 900, 0)], (0.012, 0.012, 0.018)

def scene2(ctx, t):  # girl whispers in the dark
    a = LT('02_girl'); k = (t - a)/3.0
    begin(ctx, zoom=lerp(2.2, 2.35, smooth(k)), cx=300, cy=lerp(1000, 990, k), shake=1.2, t=t)
    draw_basement(ctx, FLOOR)
    draw_person(ctx, 'girl', 300, FLOOR + 200, 0.62, dict(look=(0.9, -0.1), brow=1.0, mouth=mouth_env('02_girl', t)*0.7, la=(20, 30), ra=(20, 30)))
    lx, ly = dev(ctx, 800, FLOOR - 450)
    return [(lx, ly, 0.6, COLD, 700, 0)], (0.035, 0.035, 0.05)

GOSHA_X, VOV_X, GIRL_X = 900, 570, 270
def scene3(ctx, t):  # gosha digs in his backpack, pulls the flashlight, click
    a = LT('03_gosha')
    k = (t - a)/4.0
    begin(ctx, zoom=lerp(2.1, 2.25, smooth(k)), cx=lerp(880, 900, smooth(k)), cy=lerp(970, 960, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR)
    pull = smooth((t - (a + 1.9))/0.7)
    dig = 0 if pull > 0 else math.sin(t*9)*8
    ra = (lerp(150, 12, pull) + dig, lerp(80, 168, pull))
    on = smooth((t - T_CLICK)/0.05)
    hands = draw_person(ctx, 'gosha', 860, FLOOR + 220, 0.85, dict(la=(15, 5), ra=ra, look=(0.6 if pull > 0.5 else -0.3, 0.3), brow=1.0, mouth=mouth_env('03_gosha', t)*0.7, pale=0.5, lean=0.06*(1 - pull)))
    lights = []
    if pull > 0.05:
        hx, hy = hands[1]
        ang = -0.2
        draw_torch(ctx, hx, hy, ang, on)
        if on > 0:
            lights.append(torch_light(ctx, hx, hy, ang, on, 0.45, 900, 1.6))
            sx, sy = dev(ctx, *torch_tip(hx, hy, ang)); lights.append((sx, sy, 0.7*on, TORCH, 380, 0))
    lx, ly = dev(ctx, 400, FLOOR - 450)
    lights.append((lx, ly, 0.3, COLD, 700, 0))
    return lights, (0.03, 0.03, 0.045)

def scene4(ctx, t):  # beam sweeps to the door: eyes vanish, doorway is empty
    a = LT('04_narr'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.3, 1.4, k), cx=1200, cy=FLOOR - 400, shake=1.2, t=t)
    draw_basement(ctx, FLOOR, mats=False)
    sweep = smooth((t - (a + 0.7))/1.3)
    eyes = eye_field(t, -10, 16, 0.5)
    fade = []
    for i, (x, y, al, sz) in enumerate(eyes):
        gone = smooth((t - (T_BLINK - 0.25 + (i % 5)*0.06))/0.08)
        fade.append((x, y, al*(1 - gone), sz))
    draw_doorway(ctx, fade, t)
    src = (560, FLOOR - 330)
    ang = lerp(0.55, math.atan2((FLOOR - 420) - src[1], 1265 - src[0]), sweep)
    lx, ly = dev(ctx, *src)
    return [(lx, ly, 1.8, TORCH, 1100, 0, ang, 0.32)], (0.02, 0.02, 0.03)

def scene5(ctx, t):  # vovan: where did they go
    a = LT('05_vovan'); k = (t - a)/3.0
    begin(ctx, zoom=lerp(2.3, 2.5, smooth(k)), cx=600, cy=lerp(930, 915, k), shake=1.2, t=t)
    draw_basement(ctx, FLOOR)
    lookx = math.sin((t - a)*2.2)*0.8
    draw_person(ctx, 'vovan', 600, FLOOR + 220, 0.85, dict(la=(25, 70), ra=(25, 70), look=(lookx, 0.1), brow=1.0, mouth=mouth_env('05_vovan', t), lid=0.25, pale=0.85, tremble=t*0.02))
    my = FLOOR + 220 - (270 + 430 - 72)*0.85
    breath(ctx, 610, my, t, a + 0.3, 0.9); breath(ctx, 610, my, t, a + 1.9, 0.9)
    lx, ly = dev(ctx, 1000, FLOOR - 250)
    return [(lx, ly, 1.25, TORCH, 800, 0)], (0.02, 0.02, 0.03)

def scene6(ctx, t):  # girl: shine on the floor
    a = LT('06_girl'); k = (t - a)/1.6
    begin(ctx, zoom=lerp(2.2, 2.3, smooth(k)), cx=300, cy=990, shake=1.2, t=t)
    draw_basement(ctx, FLOOR)
    pt = smooth((t - a - 0.2)/0.4)
    draw_person(ctx, 'girl', 300, FLOOR + 200, 0.62, dict(look=(0.4, 1.0), brow=1.0, mouth=mouth_env('06_girl', t), la=(20, 30), ra=(lerp(20, 40, pt), lerp(30, 0, pt))))
    lx, ly = dev(ctx, 750, FLOOR - 200)
    return [(lx, ly, 1.2, TORCH, 800, 0)], (0.02, 0.02, 0.03)

# the ring of ownerless shadows around the light pool
FEET = FLOOR + 330
POOL = (600, FEET + 10)
RING_R = 560
RING = []
_r = random.Random(11)
for i in range(15):
    ang = -math.pi/2 + 2*math.pi*i/15 + _r.uniform(-0.1, 0.1)
    RING.append((ang, _r.uniform(380, 470), _r.uniform(0.9, 1.1)))
CRAWLER = 9   # this one crawls to Vovan
VOV_SH_ANG = math.pi - 0.35

def ring_pos(i):
    ang, L, w = RING[i]
    return POOL[0] + math.cos(ang)*RING_R, POOL[1] + math.sin(ang)*RING_R*0.3, ang, L, w

def wide_floor(ctx, t, ring_eyes=0.0, ring_show=1.0, crawl=0.0, vov_pale=0.85, poses=None):
    draw_basement(ctx, FLOOR, mats=False)
    draw_doorway(ctx)
    # light pool on the floor
    setc(ctx, (0.85, 0.8, 0.68, 0.16)); ellipse(ctx, POOL[0], POOL[1], RING_R*0.95, RING_R*0.29); ctx.fill()
    setc(ctx, (0.85, 0.8, 0.68, 0.12)); ellipse(ctx, POOL[0], POOL[1], RING_R*0.6, RING_R*0.18); ctx.fill()
    for i in range(len(RING)):
        x, y, ang, L, w = ring_pos(i)
        if i == CRAWLER and crawl > 0:
            u = smooth(crawl)
            tx, ty = VOV_X, FEET
            x, y = lerp(x, tx, u), lerp(y, ty, u)
            ang = lerp(ang, VOV_SH_ANG, u); L = lerp(L, 320, u)
            wob = math.sin(t*9)*5*(1 - u)
            floor_shadow(ctx, x, y + wob, ang, L, 0.85 - 0.25*u, ring_eyes*(1 - smooth((crawl - 0.8)/0.2)), w)
        else:
            floor_shadow(ctx, x, y, ang, L, 0.85*ring_show, ring_eyes*(0.6 + 0.4*((i*7) % 3)/2), w)
    # own shadows (the torch is in Gosha's left hand): Gosha and the girl have one, Vovan doesn't (until it comes back)
    floor_shadow(ctx, GOSHA_X, FEET, -0.35, 300, 0.6)
    floor_shadow(ctx, GIRL_X, FEET, math.pi - 0.2, 260, 0.6)
    p = poses or {}
    draw_person(ctx, 'girl', GIRL_X, FEET, 0.62, p.get('girl', dict(look=(0.3, 1), brow=1.0, la=(20, 30), ra=(20, 30))))
    draw_person(ctx, 'vovan', VOV_X, FEET, 0.72, p.get('vovan', dict(la=(25, 70), ra=(25, 70), look=(0, 1), brow=1.0, pale=vov_pale, lid=0.2)))
    gp = p.get('gosha', dict(la=(20, 40), ra=(15, -5), look=(-0.5, 1), brow=1.0, pale=0.5))
    hands = draw_person(ctx, 'gosha', GOSHA_X, FEET, 0.72, gp)
    hx, hy = hands[0]
    ang = math.atan2(POOL[1] - hy, POOL[0] - hx)
    draw_torch(ctx, hx, hy, ang, 1.0)
    lights = [torch_light(ctx, hx, hy, ang, 1.0, 0.95, 1000, 1.7)]
    bx, by = dev(ctx, POOL[0], POOL[1] - 60)
    lights.append((bx, by, 0.45, TORCH, 650, 0))
    return lights

def scene7(ctx, t):  # wide: the ring of shadows around the light
    a = LT('07_narr'); k = smooth((t - a)/6.2)
    begin(ctx, zoom=lerp(1.2, 0.98, k), cx=lerp(620, 600, k), cy=lerp(FLOOR - 50, FLOOR + 150, k), shake=1.0, t=t)
    eyes = smooth((t - (a + 5.5))/0.4)
    lights = wide_floor(ctx, t, ring_eyes=eyes*0.9)
    return lights, (0.02, 0.02, 0.03)

def scene8(ctx, t):  # gosha close, underlit by the torch: «они уже здесь»
    a = LT('08_gosha'); k = (t - a)/3.6
    begin(ctx, zoom=lerp(2.1, 2.35, smooth(k)), cx=870, cy=lerp(930, 915, k), shake=1.8, t=t)
    draw_basement(ctx, FLOOR)
    hands = draw_person(ctx, 'gosha', 870, FLOOR + 220, 0.85, dict(la=(30, 25), ra=(15, -5), look=(-0.7, 0.8), brow=1.0, mouth=mouth_env('08_gosha', t), pale=0.55))
    hx, hy = hands[0]
    ang = 2.2
    draw_torch(ctx, hx, hy, ang, 1.0)
    lights = [torch_light(ctx, hx, hy, ang, 1.0, 0.9, 900, 1.6)]
    lx, ly = dev(ctx, 700, FLOOR + 100)
    lights.append((lx, ly, 0.6, TORCH, 700, 0))
    return lights, (0.02, 0.02, 0.03)

def scene9(ctx, t):  # one shadow crawls to Vovan and lies down under his feet
    a = LT('09_narr')
    k = smooth((t - a)/5.8)
    crawl = clamp((t - (a + 0.8))/3.9)
    begin(ctx, zoom=lerp(1.25, 1.55, k), cx=lerp(560, 520, k), cy=lerp(FLOOR + 120, FLOOR + 160, k), shake=1.0, t=t)
    att = smooth((crawl - 0.85)/0.15)
    poses = dict(vovan=dict(la=(25, 70), ra=(25, 70), look=(-0.5 + 0.5*crawl, 1), brow=1.0, pale=lerp(0.85, 0.6, att), lid=0.2, tremble=t*0.02*(1 - att)),
                 gosha=dict(la=(20, 40), ra=(15, -5), look=(-1, 1), brow=1.0, pale=0.5),
                 girl=dict(look=(1, 1), brow=1.0, la=(20, 30), ra=(20, 30)))
    lights = wide_floor(ctx, t, ring_eyes=0.9, crawl=crawl, poses=poses)
    return lights, (0.02, 0.02, 0.03)

def scene10(ctx, t):  # vovan warms up, color comes back
    a = LT('10_vovan'); k = smooth((t - a)/3.1)
    begin(ctx, zoom=lerp(2.3, 2.5, k), cx=600, cy=lerp(930, 915, k), shake=0.8, t=t)
    draw_basement(ctx, FLOOR)
    draw_person(ctx, 'vovan', 600, FLOOR + 220, 0.85, dict(la=(25, 70), ra=(25, 70), look=(0, -0.2), brow=lerp(0.6, -0.1, k), mouth=mouth_env('10_vovan', t)*0.8, lid=lerp(0.3, 0.55, k), pale=lerp(0.6, 0.1, k)))
    lx, ly = dev(ctx, 1000, FLOOR - 250)
    return [(lx, ly, 1.25, TORCH, 800, 0)], (0.025, 0.022, 0.03)

def scene11(ctx, t):  # girl: look at your hand
    a = LT('11_girl'); k = (t - a)/3.1
    begin(ctx, zoom=lerp(2.2, 2.4, smooth(k)), cx=320, cy=lerp(1000, 985, k), shake=1.5, t=t)
    draw_basement(ctx, FLOOR)
    pt = smooth((t - a - 1.0)/0.5)
    draw_person(ctx, 'girl', 300, FLOOR + 200, 0.62, dict(look=(1, 0.2), brow=1.0, mouth=mouth_env('11_girl', t), la=(20, 30), ra=(lerp(20, 85, pt), lerp(30, 5, pt)), pale=0.3))
    lx, ly = dev(ctx, 800, FLOOR - 200)
    return [(lx, ly, 1.2, TORCH, 800, 0)], (0.02, 0.02, 0.03)

def wall_shadow(ctx, x, y, s, up=0.0, eyes=0.0, alpha=0.88):
    """Vovan-shaped silhouette on the wall; up 0..1 raises its right (screen-right) arm."""
    ctx.save()
    ctx.rectangle(-2000, -2000, 6000, FLOOR + 2000); ctx.clip()
    ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0.02, 0.015, 0.025, alpha))
    for dx in (-55, 55):
        rrect(ctx, dx - 38, -280, 76, 290, 30); ctx.fill()
    ctx.translate(0, -270)
    rrect(ctx, -125, -310, 250, 330, 70); ctx.fill()
    ellipse(ctx, 0, -300, 115, 40); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ik_arm(ctx, -112, -270, -150, 15, bend=1)
    tx, ty = lerp(150, 175, up), lerp(15, -560, up)
    ik_arm(ctx, 112, -270, tx, ty, bend=-1 if up < 0.5 else 1)
    rrect(ctx, -32, -340, 64, 60, 20); ctx.fill()
    hy = -430
    circle(ctx, 0, hy, 132); ctx.fill()
    circle(ctx, -128, hy + 10, 24); ctx.fill(); circle(ctx, 128, hy + 10, 24); ctx.fill()
    m = ctx.get_matrix()
    ctx.restore()
    if eyes > 0.01:
        e = EMIT['ctx']
        if e is not None:
            e.set_matrix(m)
            for ex in (-46, 46):
                setc(e, (0.95, 0.95, 0.92, eyes)); ellipse(e, ex, hy + 2, 15, 10); e.fill()

def ik_arm(ctx, sx, sy, tx, ty, L1=150, L2=140, bend=1):
    dx, dy = tx - sx, ty - sy
    d = clamp(math.hypot(dx, dy), 1, L1 + L2 - 1)
    a = math.atan2(dy, dx)
    b = math.acos(clamp((L1*L1 + d*d - L2*L2)/(2*L1*d), -1, 1))
    ex, ey = sx + L1*math.cos(a + bend*b), sy + L1*math.sin(a + bend*b)
    ux, uy = (tx - ex), (ty - ey); n = math.hypot(ux, uy) + 1e-6
    hx, hy = ex + ux/n*L2, ey + uy/n*L2
    ctx.set_line_width(64); ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
    circle(ctx, hx, hy, 34); ctx.fill()

def scene12(ctx, t):  # the wall: shadow raises its arm, then Vovan's arm follows
    a = LT('12_narr'); k = smooth((t - a)/4.6)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=640, cy=lerp(FLOOR - 420, FLOOR - 450, k), shake=1.0 + 3*clamp(1 - abs(t - (a + 2.6))/0.3), t=t)
    draw_basement(ctx, FLOOR, show_vent=False)
    sh_up = smooth((t - (a + 0.4))/0.9)
    v_up = smooth((t - (a + 2.5))/1.1)
    wall_shadow(ctx, 770, FLOOR + 10, 0.95, sh_up, eyes=0.85*smooth((t - (a + 1.2))/0.4))
    jerk = math.sin(t*40)*3*clamp(1 - abs(t - (a + 2.6))/0.4)
    draw_person(ctx, 'vovan', 520, FLOOR + 120, 0.72, dict(la=(25, 30), ra=(lerp(25, 172, v_up) + jerk, lerp(10, 5, v_up)), look=(0.9 if v_up > 0.3 else 0.6, -0.2 if v_up > 0.3 else 0), brow=1.0, pale=0.1, mouth=0.25 + 0.5*v_up))
    lx, ly = dev(ctx, 150, FLOOR + 250)
    return [(lx, ly, 1.7, TORCH, 1000, 0, -0.35, 0.75)], (0.02, 0.02, 0.03)

def scene13(ctx, t):  # vovan's hand reaches for gosha's torch: «это не я… бегите!»
    a = LT('13_vovan'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.9, 2.05, k), cx=lerp(720, 735, k), cy=lerp(1000, 990, k), shake=1.5 + 2*k, t=t)
    draw_basement(ctx, FLOOR)
    reach = smooth((t - (a + 0.6))/1.8)
    hands = draw_person(ctx, 'vovan', 590, FLOOR + 220, 0.85, dict(la=(25, 30), ra=(lerp(30, 92, reach), lerp(10, -8, reach)), look=(0.9, 0.1), brow=1.0, pale=0.15, mouth=mouth_env('13_vovan', t), tremble=t*0.03))
    # gosha's arm with the torch enters from the right
    gx, gy = 590 + 380*0.85, FLOOR + 220 - 560*0.85
    setc(ctx, CHARS['gosha']['jacket']); ctx.set_line_width(64*0.85); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(1500, gy + 60); ctx.line_to(gx + 60, gy + 15); ctx.stroke()
    setc(ctx, SKIN); circle(ctx, gx + 50, gy + 10, 30*0.85); ctx.fill()
    ang = 2.6
    fl = 1.0 if t < a + 2.7 else (0.55 + 0.45*(math.sin(t*53) > -0.2))
    draw_torch(ctx, gx + 50, gy + 10, ang, fl)
    lights = [torch_light(ctx, gx + 50, gy + 10, ang, fl, 0.7, 900, 1.5)]
    lx, ly = dev(ctx, 800, FLOOR + 100)
    lights.append((lx, ly, 0.5*fl, TORCH, 700, 0))
    return lights, (0.02, 0.02, 0.03)

def S(name, d=0.2): return LT(name) - d
SCENES = [  # (start, end, fn)
    (0.0, S('02_girl'), scene1), (S('02_girl'), S('03_gosha'), scene2), (S('03_gosha'), T_CLICK + 0.35, scene3),
    (T_CLICK + 0.35, S('05_vovan'), scene4), (S('05_vovan'), S('06_girl'), scene5), (S('06_girl'), S('07_narr'), scene6),
    (S('07_narr'), S('08_gosha'), scene7), (S('08_gosha'), S('09_narr'), scene8), (S('09_narr'), S('10_vovan'), scene9),
    (S('10_vovan'), S('11_girl'), scene10), (S('11_girl'), S('12_narr'), scene11), (S('12_narr'), S('13_vovan'), scene12),
]
END = LT('13_vovan') + 3.25
SCENES.append((S('13_vovan'), END, scene13))
XF = 0.3

def render_scene(fn, t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    esurf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    EMIT['ctx'] = cairo.Context(esurf)
    lights, amb = fn(ctx, t)
    EMIT['ctx'] = None
    surf.flush(); esurf.flush()
    img = to_array(surf)
    out = light_pass(img, lights, amb)
    e = np.ndarray((H, W, 4), np.uint8, esurf.get_data())
    ea = e[..., 3:4].astype(np.float32)/255.0
    erg = e[..., [2, 1, 0]].astype(np.float32)/255.0
    return out*(1 - ea) + erg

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
            out *= 1 - smooth((t - (END - 0.45))/0.45)
        if t < 0.6:
            out *= smooth(t/0.6)
    out = np.clip(out, 0, 1)
    g = RNG.normal(0, 0.018, (H//2, W//2)).astype(np.float32)
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    out = np.clip(out + g[..., None], 0, 1)
    pil = Image.fromarray((out*255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    if 0.4 < t < 4.4:
        a = smooth((t - 0.4)/0.4) * (1 - smooth((t - 3.9)/0.5))
        d.text((70, 150), "ТЕМНОТА", font=MONO_BIG, fill=(int(230*a), int(60*a), int(50*a)))
        d.text((70, 230), "СЕРИЯ 13 · «БЕЗ ХОЗЯЕВ»", font=MONO, fill=(int(220*a),)*3)
    if t >= END:
        txt = "ПРОДОЛЖЕНИЕ СЛЕДУЕТ…"
        n = int(clamp((t - END - 0.3)/1.2) * len(txt))
        tw = d.textlength(txt, font=MONO_BIG)
        flick = 0.85 + 0.15*math.sin(t*40) if t < END + 1.7 else 1
        d.text(((W - tw)/2, 920), txt[:n], font=MONO_BIG, fill=(int(210*flick), 40, 35))
        if t > END + 2.0:
            a = smooth((t - END - 2.0)/0.4)
            d.text(((W - d.textlength('ТЕМНОТА · 14', font=MONO))/2, 1020), 'ТЕМНОТА · 14', font=MONO, fill=(int(140*a),)*3)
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
    elif sys.argv[1] == 'info':
        for a, b, f in SCENES: print(f.__name__, round(a, 2), round(b, 2))
        print('END', END, 'DUR', DUR)
    else:
        i0, i1 = int(sys.argv[2]), int(sys.argv[3])
        render_chunk(i0, i1, sys.argv[4])
