import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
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
    'palych': dict(jacket=hexc('#27386a'), jacket2=hexc('#c8cbd0'), pants=hexc('#27386a'), hair=hexc('#8a8784'),
                   shoes=hexc('#d0d0d0'), hairstyle='short'),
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
            ph = p.get('run', None)
            if ph is None:
                setc(ctx, ch['pants']); rrect(ctx, dx-38 + p['sx']*(1 if dx > 0 else -1), -280, 76, 270, 30); ctx.fill()
                setc(ctx, ch['shoes']); rrect(ctx, dx-46 + p['sx']*(1 if dx > 0 else -1), -40, 98, 44, 20); ctx.fill()
            else:  # running stride: legs swing around the hip
                sw = math.sin(ph + (0 if dx < 0 else math.pi))*0.5
                lift = max(0, -math.sin(ph + (0 if dx < 0 else math.pi)))*40
                ctx.save(); ctx.translate(dx*0.6, -270); ctx.rotate(-sw)
                setc(ctx, ch['pants']); rrect(ctx, -38, -10, 76, 260 - lift, 30); ctx.fill()
                setc(ctx, ch['shoes']); rrect(ctx, -30, 214 - lift, 98, 44, 20); ctx.fill()
                ctx.restore()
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
    setc(ctx, C['wall']); ctx.rectangle(-600, -400, 3600, floor_y + 400); ctx.fill()
    # panels
    setc(ctx, C['wall2'])
    for i in range(-2, 14):
        ctx.rectangle(i*260 - 6, -400, 12, floor_y + 400); ctx.fill()
    setc(ctx, hexc('#4a5a52')); ctx.rectangle(-600, floor_y - 330, 3600, 330); ctx.fill()  # painted lower wall (school)
    setc(ctx, hexc('#3e4c45')); ctx.rectangle(-600, floor_y - 336, 3600, 12); ctx.fill()
    for (x, y, r, a) in STAINS:
        setc(ctx, (0, 0, 0, a)); ellipse(ctx, x - 200, y, r, r*0.7); ctx.fill()
    ctx.set_line_width(3); setc(ctx, (0, 0, 0, 0.25))
    for c in CRACKS:
        ctx.move_to(c[0][0]-200, c[0][1])
        for (x, y) in c[1:]: ctx.line_to(x-200, y)
        ctx.stroke()
    # pipes
    for (yy, r) in ((120, 30), (190, 20)):
        setc(ctx, C['pipe']); ctx.rectangle(-600, yy - r, 3600, 2*r); ctx.fill()
        setc(ctx, C['pipe_hi']); ctx.rectangle(-600, yy - r + 4, 3600, r*0.5); ctx.fill()
        for bx in range(-500, 3000, 300):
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
    setc(ctx, C['floor']); ctx.rectangle(-600, floor_y, 3600, 1400); ctx.fill()
    setc(ctx, C['floor2']); ctx.set_line_width(4)
    for i in range(-12, 14):
        ctx.move_to(540 + i*90, floor_y); ctx.line_to(540 + i*260, floor_y + 1200); ctx.stroke()
    for j in range(1, 8):
        yy = floor_y + (j**1.6)*24
        ctx.move_to(-600, yy); ctx.line_to(3000, yy); ctx.stroke()
    setc(ctx, (0, 0, 0, 0.35)); ctx.rectangle(-600, floor_y, 3600, 14); ctx.fill()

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



# ---------------- scenes (episode 16 «Домой») ----------------
FLOOR = 1350
DOOR_X0, DOOR_X1, DOOR_TOP = 1110, 1420, FLOOR - 780
TORCH = (1.0, 0.93, 0.78)
COLD = (0.55, 0.62, 0.8)
EMIT = {'ctx': None}

def LT(name):
    return [L for L in TIMING if L['file'] == name][0]['start']

def LEND(name):
    L = [L for L in TIMING if L['file'] == name][0]
    return L['start'] + L['dur']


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
    setc(ctx, hexc('#2b2925')); ctx.rectangle(x0, top, x1 - x0, FLOOR - top); ctx.fill()
    setc(ctx, hexc('#24221f')); ctx.rectangle(x0 + 50, top + 110, x1 - x0 - 100, FLOOR - top - 200); ctx.fill()
    setc(ctx, hexc('#34312c'))
    ctx.move_to(x0, FLOOR); ctx.line_to(x0 + 50, FLOOR - 90); ctx.line_to(x1 - 50, FLOOR - 90); ctx.line_to(x1, FLOOR); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3b3d40')); rrect(ctx, x0 - 26, FLOOR - 470 - 26, 34, 52, 6); ctx.fill()  # bolt keeper
    setc(ctx, hexc('#4b5154')); ctx.rectangle(x1 - 4, top, 60, FLOOR - top); ctx.fill()
    setc(ctx, hexc('#33383a')); ctx.rectangle(x1 - 4, top, 14, FLOOR - top); ctx.fill()
    if eyes:
        for (ex, ey, a, sz) in eyes:
            if a <= 0.01: continue
            for k in (-1, 1):
                emit_ellipse(ctx, ex + k*16*sz, ey, 8*sz, 5*sz, (0.95, 0.93, 0.85, a))

def draw_torch(ctx, x, y, ang, on=1.0):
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
            ctx.save(); ctx.identity_matrix(); setc(ctx, (1, 1, 0.97, eyes)); ellipse(ctx, ex, ey, 9, 6); ctx.fill(); ctx.restore()

def breath(ctx, x, y, t, t0, s=1.0):
    for i in range(3):
        k = (t - t0 - i*0.25)
        if 0 < k < 1.4:
            setc(ctx, (0.85, 0.85, 0.9, 0.22*(1 - k/1.4)))
            circle(ctx, x + 40*k*s + i*8, y - 30*k*s, (14 + 40*k)*s); ctx.fill()


def WT(name, word, n=0):
    L = [L for L in TIMING if L['file'] == name][0]
    return [w['t'] for w in L['words'] if w['w'] == word][n]



GOSHA_X, VOV_X, GIRL_X = 900, 570, 270
FEET = FLOOR + 330
POOL0 = (600, FEET + 10)
RING = []
_r = random.Random(11)
for i in range(15):
    ang = -math.pi/2 + 2*math.pi*i/15 + _r.uniform(-0.1, 0.1)
    RING.append((ang, _r.uniform(380, 470), _r.uniform(0.9, 1.1)))
GIRL_OWN_ANG = math.pi - 0.2
GIRL_NEW_ANG = 0.3
PS = 0.88             # Palych's body scale (kids are 0.62-0.72)
WALL_X = 330           # where the stray shadow stands up on the wall
WALL_H = 820          # its full height on the wall (an adult, taller than the kids)


def wall_shadow(ctx, x, rise, eyes=0.0, mouth=0.0, sway=0.0, t=0.0, whistle=1.0):
    """an adult silhouette standing up on the wall from the floor line. rise 0..1 grows it upward."""
    if rise <= 0.005: return
    ctx.save()
    ctx.rectangle(-3000, -3000, 9000, FLOOR + 3000); ctx.clip()
    ctx.translate(x, FLOOR)
    ctx.scale(1.0 + 0.05*math.sin(t*1.7), rise)
    s = WALL_H/1000
    ctx.scale(s, s)
    setc(ctx, (0.025, 0.02, 0.03, 0.9))
    # legs (tracksuit trousers)
    for dx in (-70, 70):
        rrect(ctx, dx - 50, -470, 100, 470, 36); ctx.fill()
    # torso: broad shoulders
    ctx.save(); ctx.translate(0, -430); ctx.rotate(sway)
    ctx.move_to(-120, 0); ctx.line_to(-190, -360); ctx.curve_to(-190, -410, -150, -420, -110, -420)
    ctx.line_to(110, -420); ctx.curve_to(150, -420, 190, -410, 190, -360); ctx.line_to(120, 0); ctx.close_path(); ctx.fill()
    # arms hanging
    for side in (-1, 1):
        rrect(ctx, side*195 - 40, -400, 80, 380, 38); ctx.fill()
        circle(ctx, side*200, -15, 46); ctx.fill()
    # neck + head
    rrect(ctx, -40, -470, 80, 70, 20); ctx.fill()
    circle(ctx, 0, -540, 115); ctx.fill()
    # whistle on a cord, swinging out past the chest line so it reads in silhouette
    if whistle > 0:
        sw = 0.95 + 0.08*math.sin(t*2.2)
        ax, ay = 0, -410
        wx, wy = ax + math.sin(sw)*330, ay + math.cos(sw)*330
        ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-35, ay); ctx.line_to(wx, wy); ctx.line_to(35, ay); ctx.stroke()
        ctx.save(); ctx.translate(wx, wy); ctx.rotate(sw - 0.2)
        ctx.scale(1.4, 1.4); rrect(ctx, -26, -14, 74, 40, 14); ctx.fill(); circle(ctx, -8, 20, 24); ctx.fill()
        ctx.restore()
    m = ctx.get_matrix()
    ctx.restore()
    ctx.restore()
    # glowing eyes + mouth slit (self-lit)
    if eyes > 0.01:
        for k in (-1, 1):
            ex, ey = m.transform_point(k*42, -555)
            e = EMIT['ctx']
            if e is not None:
                e.identity_matrix(); setc(e, (1, 1, 0.96, eyes))
                ellipse(e, ex, ey, 20*ctx.get_matrix().xx*s, 12*ctx.get_matrix().xx*s*max(0.15, rise)); e.fill()
        if mouth > 0.02:
            mx, my = m.transform_point(0, -480)
            e = EMIT['ctx']
            if e is not None:
                z = ctx.get_matrix().xx*s
                e.identity_matrix(); setc(e, (1, 1, 0.96, 0.85*eyes))
                ellipse(e, mx, my, 34*z, (3 + 16*mouth)*z); e.fill()


def palych_extras(ctx, x, y, s, smile=0.0):
    """whistle + moustache for the body in the doorway (drawn over draw_person)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -270)
    setc(ctx, hexc('#c9ccd0')); ctx.set_line_width(7)
    ctx.move_to(-40, -300); ctx.line_to(0, -150); ctx.line_to(40, -300); ctx.stroke()
    setc(ctx, hexc('#a9adb3')); rrect(ctx, -26, -160, 60, 34, 12); ctx.fill(); circle(ctx, -14, -128, 20); ctx.fill()
    setc(ctx, hexc('#d8dade')); rrect(ctx, 20, -156, 12, 26, 4); ctx.fill()
    # moustache
    hy = -430
    if smile < 0.5:
        setc(ctx, hexc('#4a4644')); rrect(ctx, -52, hy + 42, 104, 22, 10); ctx.fill()
    ctx.restore()


def palych(ctx, x, y, s, t, smile=0.0, mouth=0.0, beckon=0.0, look=(0, 0.2), lit=1.0, cover=0.0):
    beckon = beckon*(1 - cover)
    ra = (lerp(10, 120, beckon) + 18*math.sin(t*6)*beckon, lerp(5, 60, beckon))
    if cover > 0.01: ra = (lerp(10, 150, cover), lerp(5, 100, cover))
    draw_person(ctx, 'palych', x, y, s, dict(la=(8, 5), ra=ra, look=look, copy=1.0, eyes_glow=0.6, smile=smile,
                                             mouth=mouth, brow=-0.3, pale=0.75))
    palych_extras(ctx, x, y, s, smile)
    if cover > 0.01:  # right forearm up across the eyes (drawn over the head)
        ch = CHARS['palych']
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -270)
        sx, sy = 112, -270
        a1 = math.radians(lerp(10, 150, cover)); a2 = a1 + math.radians(lerp(5, 100, cover))
        ex, ey = sx + math.sin(a1)*150, sy + math.cos(a1)*150
        hx, hy = ex + math.sin(a2)*140, ey + math.cos(a2)*140
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        setc(ctx, ch['jacket']); ctx.set_line_width(64)
        ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        setc(ctx, mix(SKIN, SKIN_PALE, 0.75)); circle(ctx, hx, hy, 34); ctx.fill()
        ctx.restore()


def ring(ctx, rr, eyes=0.9):
    for i in range(len(RING)):
        ang, L, w = RING[i]
        x = POOL0[0] + math.cos(ang)*rr
        y = POOL0[1] + math.sin(ang)*rr*0.3
        floor_shadow(ctx, x, y, ang, L, 0.85, eyes*(0.6 + 0.4*((i*7) % 3)/2), w)



def hand_off(s, side, ang):
    a1 = math.radians(ang[0])*side
    a2 = a1 + math.radians(ang[1])*side
    hx = side*112 + math.sin(a1)*150 + math.sin(a2)*140
    hy = -270 + math.cos(a1)*150 + math.cos(a2)*140
    return hx*s, (-270 + hy)*s
def draw_lighter(ctx, x, y, t, lit):
    ctx.save(); ctx.translate(x, y)
    setc(ctx, hexc('#2f6fa8')); rrect(ctx, -14, -10, 28, 50, 6); ctx.fill()
    setc(ctx, hexc('#9aa0a6')); rrect(ctx, -14, -22, 28, 14, 3); ctx.fill()
    ctx.restore()
    if lit > 0.02:
        e = EMIT['ctx']
        if e is not None:
            e.set_matrix(ctx.get_matrix())
            fl = 1 + 0.12*math.sin(t*31) + 0.08*math.sin(t*17)
            setc(e, (1, 0.55, 0.2, 0.85*lit)); ellipse(e, x, y - 46*fl, 13*lit, 26*fl*lit); e.fill()
            setc(e, (1, 0.95, 0.75, 0.95*lit)); ellipse(e, x, y - 38*fl, 6*lit, 13*fl*lit); e.fill()


def flame_light(ctx, x, y, t, lit, r=650, inten=1.1):
    fx, fy = dev(ctx, x, y - 45)
    fl = 1 + 0.1*math.sin(t*23) + 0.06*math.sin(t*41)
    return (fx, fy, inten*lit*fl, LIGHTER, r, 50*lit)

GIRL_S, KID_S = 0.62, 0.72
AMB = (0.03, 0.03, 0.045)
LAMP = (1.0, 0.97, 0.9)
# ---------- gym ----------
GTOP = -760          # ceiling line
BOX = (262, 1085)     # knife switch box on the wall (centre)
GX = dict(girl=850, vovan=1085, gosha=1330)     # frozen under the creature
SHX = {}
THIRD_X = 1800
SH_S = 0.98
TRIPODS = ((290, 1790), (2260, 1790))


def draw_gym(ctx, on=1.0):
    # wall
    setc(ctx, hexc('#a89a80')); ctx.rectangle(-900, GTOP, 4400, FLOOR - GTOP); ctx.fill()
    setc(ctx, hexc('#6f8f88')); ctx.rectangle(-900, FLOOR - 420, 4400, 420); ctx.fill()
    setc(ctx, hexc('#55726c')); ctx.rectangle(-900, FLOOR - 426, 4400, 12); ctx.fill()
    for (x, y, r, a) in STAINS:
        setc(ctx, (0, 0, 0, a*0.6)); ellipse(ctx, x*1.7 - 400, y - 250, r, r*0.6); ctx.fill()
    # high barred windows, black outside
    for x in range(-560, 3000, 620):
        setc(ctx, hexc('#5a5348')); ctx.rectangle(x - 14, GTOP + 180, 388, 338); ctx.fill()
        setc(ctx, hexc('#07080a')); ctx.rectangle(x, GTOP + 194, 360, 310); ctx.fill()
        setc(ctx, hexc('#5a5348'))
        for i in range(1, 6): ctx.rectangle(x + i*60 - 4, GTOP + 194, 8, 310); ctx.fill()
        ctx.rectangle(x, GTOP + 340, 360, 8); ctx.fill()
    # ceiling
    setc(ctx, hexc('#3a3733')); ctx.rectangle(-900, GTOP - 1400, 4400, 1400); ctx.fill()
    setc(ctx, hexc('#24221f')); ctx.rectangle(-900, GTOP - 16, 4400, 26); ctx.fill()
    # basketball board, between the kids and the third shadow
    bx, by = 1420, 20
    setc(ctx, hexc('#4a4f55')); ctx.rectangle(bx - 10, by - 190, 20, 110); ctx.fill()
    setc(ctx, hexc('#dcd8cc')); rrect(ctx, bx - 190, by - 110, 380, 250, 10); ctx.fill()
    setc(ctx, hexc('#a8382c')); ctx.set_line_width(10); rrect(ctx, bx - 180, by - 100, 360, 230, 8); ctx.stroke()
    ctx.rectangle(bx - 60, by + 10, 120, 90); ctx.stroke()
    setc(ctx, hexc('#d2622a')); rrect(ctx, bx - 62, by + 108, 124, 14, 6); ctx.fill()
    setc(ctx, hexc('#e9e5da')); ctx.set_line_width(4)
    for i in range(7):
        ctx.move_to(bx - 56 + i*18.6, by + 122); ctx.line_to(bx - 34 + i*11.3, by + 215); ctx.stroke()
    for j in range(1, 4):
        w = lerp(56, 34, j/4); ctx.move_to(bx - w, by + 122 + j*24); ctx.line_to(bx + w, by + 122 + j*24); ctx.stroke()
    # wall bars far right
    setc(ctx, hexc('#7a5230'))
    for x in (2080, 2340, 2600): ctx.rectangle(x, FLOOR - 900, 22, 900); ctx.fill()
    for j in range(13): ctx.rectangle(2080, FLOOR - 880 + j*68, 540, 14); ctx.fill()
    # the door they came through (open, black)
    setc(ctx, hexc('#4b443b')); ctx.rectangle(-470, FLOOR - 900, 560, 900); ctx.fill()
    setc(ctx, hexc('#040405')); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.fill()
    # floor: planks + court lines
    setc(ctx, hexc('#a4713f')); ctx.rectangle(-900, FLOOR, 4400, 1500); ctx.fill()
    setc(ctx, hexc('#8c5d31')); ctx.set_line_width(3)
    for j in range(1, 12):
        yy = FLOOR + (j**1.5)*18
        ctx.move_to(-900, yy); ctx.line_to(3500, yy); ctx.stroke()
    setc(ctx, hexc('#e6e0d0')); ctx.set_line_width(14)
    ctx.move_to(-900, FLOOR + 70); ctx.line_to(3500, FLOOR + 70); ctx.stroke()
    setc(ctx, hexc('#35597e')); ctx.set_line_width(14)
    ctx.move_to(1120, FLOOR + 70); ctx.line_to(980, FLOOR + 900); ctx.stroke()
    ctx.move_to(1700, FLOOR + 70); ctx.line_to(1850, FLOOR + 900); ctx.stroke()
    setc(ctx, hexc('#4a3a2a')); ctx.rectangle(-900, FLOOR - 26, 4400, 28); ctx.fill()


def draw_switch(ctx, up):
    """knife switch; up 1 = off (lever raised), 0 = on (lever down). returns the lever knob position"""
    bx, by = BOX
    setc(ctx, hexc('#4c535b')); rrect(ctx, bx - 80, by - 120, 160, 240, 12); ctx.fill()
    setc(ctx, hexc('#6a737c')); rrect(ctx, bx - 66, by - 106, 132, 212, 8); ctx.fill()
    setc(ctx, hexc('#4c535b')); ctx.rectangle(bx - 10, by + 120, 20, FLOOR - by - 146); ctx.fill()
    setc(ctx, hexc('#e0b23a')); ctx.move_to(bx - 40, by + 92); ctx.line_to(bx, by + 34); ctx.line_to(bx + 40, by + 92); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1a1a1a')); ctx.move_to(bx + 6, by + 48); ctx.line_to(bx - 12, by + 72); ctx.line_to(bx, by + 72); ctx.line_to(bx - 6, by + 88)
    ctx.line_to(bx + 13, by + 64); ctx.line_to(bx + 1, by + 64); ctx.close_path(); ctx.fill()
    ky = lerp(by + 14, by - 96, up); kx = bx + 62
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(18); setc(ctx, hexc('#c9ccd0'))
    ctx.move_to(bx, by - 40); ctx.line_to(kx, ky); ctx.stroke()
    setc(ctx, hexc('#b3261e')); circle(ctx, kx, ky, 22); ctx.fill()
    emit_ellipse(ctx, bx - 44, by - 84, 8, 8, (0.95, 0.2, 0.15, 0.95) if up > 0.5 else (0.3, 0.95, 0.4, 0.95))
    return kx, ky


def draw_tripod(ctx, x, y, d, on):
    """battery floodlight on a tripod; d = +1 shines right"""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()   # battery
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.15*d)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if on > 0.02:
        if e is not None:
            e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(-0.15*d)
            setc(e, (1, 0.98, 0.92, 0.95*on)); rrect(e, -82, -54, 164, 108, 8); e.fill(); e.restore()
    else:
        ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.15*d)
        setc(ctx, hexc('#55585c')); rrect(ctx, -82, -54, 164, 108, 8); ctx.fill(); ctx.restore()


def as_shadow(ctx, who, x, y, s, pose, alpha=0.82, extra=None):
    """a person drawn as one flat black silhouette on the gym wall"""
    ctx.save()
    ctx.rectangle(-900, GTOP - 100, 4400, FLOOR - GTOP + 100); ctx.clip()
    ctx.push_group()
    hands = draw_person(ctx, who, x, y, s, pose)
    if extra: extra(hands)
    g = ctx.pop_group()
    setc(ctx, (0.035, 0.03, 0.05, alpha)); ctx.mask(g)
    ctx.restore()
    return hands


def floor_strip(ctx, x0, y0, x1, s0, s1, alpha=0.6):
    """the part of a cast shadow that lies on the floor, feet -> wall"""
    ctx.save(); ctx.rectangle(-900, FLOOR, 4400, 1500); ctx.clip()
    setc(ctx, (0.035, 0.03, 0.05, alpha))
    ctx.move_to(x0 - 95*s0, y0); ctx.line_to(x0 + 95*s0, y0); ctx.line_to(x1 + 93*s1, FLOOR); ctx.line_to(x1 - 93*s1, FLOOR); ctx.close_path(); ctx.fill()
    ctx.restore()

def host_shadow(ctx, who, pose, a=1.0, x=None, y=None, sx=None):
    if a <= 0.01: return
    s = GIRL_S if who == 'girl' else KID_S
    y = y or FEET + (40 if who == 'girl' else 20)
    x = x or GX[who]; sx = sx or SHX[who]
    k = SH_S*s/KID_S
    floor_strip(ctx, x, y - 4, sx, s, k, 0.6*a)
    p = dict(pose); p['tremble'] = 0.0
    as_shadow(ctx, who, sx, FLOOR, k, p, 0.8*a)

def whistle_floor(ctx, x, y):
    setc(ctx, hexc('#c9ccd0')); ctx.set_line_width(6)
    ctx.move_to(x + 30, y); ctx.curve_to(x + 120, y - 30, x + 150, y + 40, x + 60, y + 36); ctx.stroke()
    setc(ctx, hexc('#b6bac0')); rrect(ctx, x - 30, y - 16, 70, 30, 9); ctx.fill(); circle(ctx, x - 16, y + 6, 20); ctx.fill()


def gym_light(ctx, t, extra=()):
    on = power(t)
    out = []
    for (x, y), d in zip(TRIPODS, (1, -1)):
        lx, ly = dev(ctx, x, y - 510)
        z = ctx.get_matrix().xx
        out.append((lx, ly, 0.27*on, LAMP, 1300*max(z, 0.7), 110*z))
    lx, ly = dev(ctx, 950, 900)
    out.append((lx, ly, 0.10*on, LAMP, 1500, 0))
    k = lerp(0.0, 0.25, on)
    return out + list(extra), (AMB[0] + k, AMB[1] + k*0.97, AMB[2] + k*0.93)


def ik(side, tx, ty):
    """arm angles for draw_person that put the hand at torso-space (tx, ty)"""
    sx, sy = side*112, -270
    dx, dy = (tx - sx)*side, ty - sy
    d = clamp(math.hypot(dx, dy), 20, 288)
    base = math.atan2(dx, dy)
    c1 = clamp((150**2 + d*d - 140**2)/(2*150*d), -1, 1)
    c2 = clamp((150**2 + 140**2 - d*d)/(2*150*140), -1, 1)
    a1 = base - math.acos(c1)
    return math.degrees(a1), math.degrees(math.pi - math.acos(c2))


CRX, CRY = 1000, GTOP - 330

def draw_truss(ctx):
    setc(ctx, hexc('#6b6f75')); ctx.rectangle(-900, GTOP - 210, 4400, 30); ctx.fill(); ctx.rectangle(-900, GTOP - 440, 4400, 30); ctx.fill()
    ctx.set_line_width(16)
    for x in range(-900, 3500, 230):
        ctx.move_to(x, GTOP - 195); ctx.line_to(x + 115, GTOP - 425); ctx.line_to(x + 230, GTOP - 195); ctx.stroke()
def ceiling_light(ctx, t, L, k=1.0):
    lx, ly = dev(ctx, CRX, CRY + 420)
    L.append((lx, ly, 0.75*k*power(t), LAMP, 800, 0))

# ================= episode 21 «Восемь рук» =================
T_CLIMB = WT('03_narr', 'ПОПОЛЗЛА')
T_LIFT = WT('03_narr', 'ОТОРВАЛИСЬ') - 0.15
T_RUN = WT('05_narr', 'БРОСИЛСЯ') - 0.1
T_GRAB = WT('05_narr', 'ЛЕГЛА')
T_BLOW = WT('09_narr', 'СВИСТ!') + 0.45
T_OPEN = WT('09_narr', 'РАЗЖАЛИСЬ.') + 0.35
T_FALL = WT('09_narr', 'РУХНУЛ') - 0.42
T_LAND = T_FALL + 0.55
LAST = '12_palych'


def S(name, d=0.2):
    if name == '13_final': return LEND(LAST) + 0.1
    return LT(name) - d


def power(t):
    """floodlights: small dips; they sag when Gosha fights the lever and when the body walks in"""
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    p = 1.0 - 0.8*dip
    if t > S('06_gosha') and t < S('07_narr'): p -= 0.22*max(0, math.sin(t*23))*smooth((t - S('06_gosha'))/0.4)
    if t > S(LAST): p -= 0.3*smooth((t - S(LAST))/3) + (0.18 if int(t*9) % 5 == 0 else 0)
    return p


VSX0 = 900
RISE = 700


def rise_v(t): return smooth((t - T_LIFT)/2.6)
def rise_s(t): return 0.22*smooth((t - T_CLIMB)/1.3) + 0.78*rise_v(t)


def vovan_xy(t):
    r = rise_v(t)
    x, y = lerp(520, 700, r), lerp(FLOOR + 190, FLOOR + 190 - RISE, r) + 9*math.sin(t*2.3)*r
    return x, y


def spider(ctx, t, eyes=1.0, grin=0.0):
    """the eight-armed shadow on the wall, standing where Vovan's own shadow should be"""
    flee = clamp((t - T_OPEN)/0.75)
    if flee >= 1: return
    blast = clamp((t - T_BLOW)/0.15)*(1 - flee)
    X = VSX0 + 16*math.sin(t*61)*blast
    F = FLOOR - RISE*rise_s(t) - 2300*flee**2
    r = rise_v(t)
    vx, vy = vovan_xy(t)
    if flee <= 0.01:
        if rise_s(t) < 0.02:
            floor_strip(ctx, 520, FLOOR + 186, X, KID_S, SH_S, 0.6)
        else:      # the soles stay glued to the shadow: two black strands from his feet to its feet
            k = 1 - smooth(rise_s(t)/0.2)
            if k > 0.01: floor_strip(ctx, 520, FLOOR + 186, X, KID_S, SH_S, 0.6*k)
            setc(ctx, (0.035, 0.03, 0.05, 0.85*(1 - k))); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for dx in (-1, 1):
                ctx.set_line_width(40)
                ax, ay, bx, by = vx + dx*40, vy - 14, X + dx*54, F - 20
                ctx.move_to(ax, ay); ctx.curve_to(ax + 30, ay + 120, bx - 30, by + 130, bx, by); ctx.stroke()

    def more(_):
        setc(ctx, (0, 0, 0)); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            for i, (a1, a2) in enumerate(((158, -50), (118, -62), (80, -58))):
                if side == -1 and i == 2 and T_GRAB - 0.6 < t < T_OPEN: continue      # this one is on the lever
                w = math.sin(t*(2.2 + i*0.5) + i*1.7 + side)*(4 + 5*r) + 26*math.sin(t*37 + i*2 + side)*blast
                r1 = math.radians(a1 + w); r2 = r1 + math.radians(a2 + 60*blast)
                x0, y0 = X + side*80, F + (-530 + i*70)*SH_S
                ex, ey = x0 + side*math.sin(r1)*235, y0 + math.cos(r1)*235
                hx, hy = ex + side*math.sin(r2)*225, ey + math.cos(r2)*225
                ctx.set_line_width(38); ctx.move_to(x0, y0); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
                ctx.set_line_width(13)
                for f in (-0.5, 0, 0.5):
                    ctx.move_to(hx, hy); ctx.line_to(hx + side*math.sin(r2 + f)*58, hy + math.cos(r2 + f)*58); ctx.stroke()
        if T_GRAB - 0.6 < t < T_OPEN:      # the long arm that comes down the wall onto the lever
            q = smooth((t - T_GRAB + 0.6)/0.65)
            p0 = (X - 80, F - 390*SH_S); p1 = (430 + 10*math.sin(t*2), 640); p2 = (BOX[0] + 66, BOX[1] + 6)
            u1, u2 = clamp(q*2), clamp(q*2 - 1)
            m = (lerp(p0[0], p1[0], u1), lerp(p0[1], p1[1], u1))
            ctx.set_line_width(38); ctx.move_to(*p0); ctx.line_to(*m)
            if u2 > 0:
                h = (lerp(p1[0], p2[0], u2), lerp(p1[1], p2[1], u2)); ctx.line_to(*h)
            ctx.stroke()
            if u2 > 0.95:
                ctx.set_line_width(14)
                for j in (-1, 0, 1):
                    ctx.move_to(p2[0], p2[1] - 18); ctx.line_to(p2[0] - 30, p2[1] - 2 + j*20); ctx.line_to(p2[0] - 46, p2[1] + 22 + j*18); ctx.stroke()
    up = 60*r
    as_shadow(ctx, 'vovan', X, F, SH_S, dict(la=(14 + up, 8), ra=(14 + up, 8)), 0.88, more)
    ev = eyes*(1 - smooth((t - T_BLOW)/0.12)) if t > T_BLOW - 0.05 else eyes
    if ev > 0.01:
        hy = F - 700*SH_S
        for k in (-1, 1): emit_ellipse(ctx, X + k*46, hy + 4, 21, 21*ev, (1, 1, 0.96, 1))
        e = EMIT['ctx']
        if grin > 0.01 and e is not None:
            e.set_matrix(ctx.get_matrix()); w = 92*grin; y = hy + 58
            e.save()
            e.move_to(X - w, y - 22); e.curve_to(X - w*0.5, y + 14, X + w*0.5, y + 14, X + w, y - 22)
            e.curve_to(X + w*0.55, y + 52, X - w*0.55, y + 52, X - w, y - 22); e.close_path(); e.clip()
            setc(e, (0.95, 0.93, 0.84, 1)); e.rectangle(X - 100, y - 40, 200, 110); e.fill()
            setc(e, (0.02, 0.015, 0.02, 1)); e.set_line_width(5); n = 16
            for i in range(n + 1):
                x0 = X - w + 2*w*i/n; yy = y + 18*(1 - ((x0 - X)/w)**2)
                e.line_to(x0, yy + (13 if i % 2 else -9))
            e.stroke(); e.restore()


def front_arm(ctx, who, x, y, s, ang, pale=0.4):
    """redraw the right arm over the head (hand at the mouth)"""
    ch = CHARS[who]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -270)
    a1 = math.radians(ang[0]); a2 = a1 + math.radians(ang[1])
    ex, ey = 112 + math.sin(a1)*150, -270 + math.cos(a1)*150
    hx, hy = ex + math.sin(a2)*140, ey + math.cos(a2)*140
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, ch['jacket']); ctx.set_line_width(64); ctx.move_to(112, -270); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
    setc(ctx, mix(SKIN, SKIN_PALE, pale)); circle(ctx, hx, hy, 32); ctx.fill()
    ctx.restore()


def whistle_hand(ctx, x, y, k=1.0, cord=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    if cord:
        setc(ctx, hexc('#e4e6ea')); ctx.set_line_width(6)
        ctx.move_to(22, 4); ctx.curve_to(60, 60, 30, 130, 44, 150); ctx.curve_to(60, 120, 50, 60, 22, 4); ctx.stroke()
    setc(ctx, hexc('#c3c7cd')); rrect(ctx, -44, -14, 62, 26, 8); ctx.fill(); circle(ctx, 12, 6, 22); ctx.fill()
    setc(ctx, hexc('#3a3d42')); rrect(ctx, -14, -14, 16, 9, 2); ctx.fill()
    ctx.restore()


GOSHA_SW = (500, FLOOR + 210)      # at the switch
G0 = 1420                          # where he starts
GIRL0, GIRLW = 1180, 1480
KX, KY = BOX[0] + 62, BOX[1] + 14


def gosha_first(t):
    """(x, y, flip, pose) for Gosha until the whistle"""
    tr = clamp((t - T_RUN)/(T_GRAB - 0.15 - T_RUN))
    u = smooth(tr)
    x, y = lerp(G0, GOSHA_SW[0], u), lerp(FEET + 10, GOSHA_SW[1], u)
    if tr <= 0:
        return x, y, 1, dict(la=(26, 40), ra=(22, 18), look=(-1, -0.6), brow=1.0, pale=0.35)
    if tr < 1:
        ph = (t - T_RUN)*13
        return x, y, -1, dict(look=(0.8, -0.2), run=ph, la=(40*math.sin(ph), 60), ra=(-40*math.sin(ph), 60), brow=0.8, pale=0.35)
    reach = smooth((t - T_GRAB + 0.15)/0.3)
    tug = 7*math.sin(t*19)*smooth((t - S('06_gosha'))/0.3)*(1 if t < S('07_narr') else 0.4)
    tx, ty = (KX + 30 - x)/KID_S, (KY + 10 + tug - y)/KID_S + 270
    la = ik(-1, lerp(-160, tx, reach), lerp(0, ty, reach))
    ra = ik(1, lerp(160, 60, reach), lerp(0, -150, reach))
    return x, y, 1, dict(la=la, ra=ra, look=(-0.8, -0.5), brow=lerp(1.0, -0.4, reach), pale=0.35, lean=-0.05*reach, mouth=mouth_env('06_gosha', t))


def person_flip(ctx, who, x, y, s, flip, pose):
    ctx.save()
    if flip < 0: ctx.translate(2*x, 0); ctx.scale(-1, 1)
    h = draw_person(ctx, who, x, y, s, pose)
    ctx.restore()
    return h


def shadow_of(ctx, who, x, y, sx, pose, flip=1):
    if flip < 0:   # mirrored runner: mirror the cast shadow as well
        ctx.save(); ctx.translate(2*sx, 0); ctx.scale(-1, 1)
        k = SH_S; p = dict(pose); as_shadow(ctx, who, sx, FLOOR, k, p, 0.48); ctx.restore()
        floor_strip(ctx, x, y - 4, sx, KID_S, SH_S, 0.36)
    else:
        host_shadow(ctx, who, pose, 0.6, x, y, sx)


def tripods(ctx, t):
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, power(t))


def before(ctx, t, eyes=1.0, grin=1.0, girl=None, vov=None):
    """everything until the fall"""
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, fl, gp = gosha_first(t)
    blown = t > S('09_narr') - 0.35
    ix = GIRLW if blown else GIRL0
    ip = dict(la=(26, 60), ra=(26, 60), look=(-1, -0.6), brow=1.0, pale=0.4, mouth=mouth_env('04_girl', t))
    arm = None
    if blown:
        arm = ik(1, 78, -352); ip.update(ra=arm, la=(16, 30), mouth=0.15, look=(-1, -0.5))
    if girl: ip.update(girl)
    # cast shadows on the wall (Vovan has none of his own)
    shadow_of(ctx, 'girl', ix, FEET + 40, ix + 130, ip)
    shadow_of(ctx, 'gosha', gx, gy, gx + lerp(190, 110, clamp((G0 - gx)/900)), {k: v for k, v in gp.items()}, fl)
    spider(ctx, t, eyes, grin)
    if not blown: whistle_floor(ctx, 1640, FEET - 110)
    # Vovan
    if t < T_FALL:
        x, y = vovan_xy(t); r = rise_v(t)
        kick = math.sin(t*7)*r
        vp = dict(la=(lerp(16, 62, r) + 8*kick, lerp(10, 30, r)), ra=(lerp(16, 62, r) - 8*kick, lerp(10, 30, r)), look=(0.5*math.sin(t*1.7), -0.2 + 0.8*r),
                  brow=1.0, pale=0.75, tremble=t*0.05, mouth=max(mouth_env('02_vovan', t), mouth_env('08_vovan', t), 0.35*r))
        if r > 0.05: vp['run'] = t*7
        if vov: vp.update(vov)
        draw_person(ctx, 'vovan', x, y, KID_S, vp)
    else:
        x, y0 = vovan_xy(T_FALL); f = clamp((t - T_FALL)/0.55)**2
        yl = FLOOR + 250
        tip = smooth((t - T_FALL - 0.15)/0.5)
        ctx.save(); ctx.translate(x, lerp(y0, yl, f) - 92*tip); ctx.rotate(math.radians(86)*tip)
        draw_person(ctx, 'vovan', 0, 0, KID_S, dict(la=(lerp(62, 20, tip), 20), ra=(lerp(62, 48, tip), 20), look=(0, 0.4), brow=1.0, pale=0.75, mouth=0.4*(1 - tip)))
        ctx.restore()
        dk = (t - T_LAND)/0.8
        if 0 < dk < 1:
            for i in range(9):
                setc(ctx, (0.75, 0.7, 0.6, 0.35*(1 - dk))); circle(ctx, x + 40 + (i - 1)*75 + (i - 4)*50*dk, yl + 10 - 70*dk*((i % 3) + 1)/2, 26 + 40*dk); ctx.fill()
    girl_first = gy < FEET + 40
    if girl_first: person_flip(ctx, 'gosha', gx, gy, KID_S, fl, gp)
    draw_person(ctx, 'girl', ix, FEET + 40, GIRL_S, ip)
    if blown:
        front_arm(ctx, 'girl', ix, FEET + 40, GIRL_S, arm)
        mx, my = ix, FEET + 40 + (-270 - 430 + 74)*GIRL_S
        whistle_hand(ctx, mx + 22, my, 0.8)
        b = t - T_BLOW
        e = EMIT['ctx']
        if 0 < b < 1.3 and e is not None:
            e.set_matrix(ctx.get_matrix())
            for i in range(4):
                k = (b*1.6 - i*0.22)
                if 0 < k < 1:
                    setc(e, (1, 1, 0.95, 0.9*(1 - k))); e.set_line_width(18*(1 - k) + 3)
                    for a in (math.pi, ):
                        e.new_sub_path(); e.arc(mx - 10, my, 145 + 500*k, a - 0.45, a + 0.45); e.stroke()
    tripods(ctx, t)


AX = dict(vovan=690, gosha=915, girl=1160)


def after(ctx, t):
    """the shadow is gone; all three together, Vovan without any shadow again"""
    draw_gym(ctx); draw_switch(ctx, 0.0)
    a11 = smooth((t - S('11_girl') - 0.1)/0.4)
    gp = dict(la=ik(-1, (AX['vovan'] + 92 - AX['gosha'])/KID_S, -262), ra=(24, 30), look=(lerp(0.6, -1, a11), 0), brow=lerp(0.2, 1, a11), pale=0.3, mouth=mouth_env('10_gosha', t))
    ip = dict(la=(26, 60), ra=(34, 118), look=(-1, 0), brow=lerp(0.4, 1, a11), pale=0.4, mouth=mouth_env('11_girl', t))
    vp = dict(la=(22, 14), ra=(22, 70), look=(lerp(0.5, -1, a11), 0.1), brow=1.0, pale=0.85, lean=0.07, mouth=0.25 + 0.15*math.sin(t*5))
    shadow_of(ctx, 'girl', AX['girl'], FEET + 40, AX['girl'] + 140, ip)
    shadow_of(ctx, 'gosha', AX['gosha'], FEET + 10, AX['gosha'] + 130, dict(gp, la=(40, 20)))
    draw_person(ctx, 'vovan', AX['vovan'], FEET + 20, KID_S, vp)
    draw_person(ctx, 'gosha', AX['gosha'], FEET + 10, KID_S, gp)
    h = draw_person(ctx, 'girl', AX['girl'], FEET + 40, GIRL_S, ip)
    whistle_hand(ctx, h[1][0] + 4, h[1][1] - 20, 0.8)
    # ---- the open door and what comes out of it
    a = S(LAST); fin = S('13_final')
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    f13 = t - fin
    for (ex, ey, d, sz) in ((-385, 640, 0.9, 1.0), (-22, 600, 1.15, 1.1), (-372, 860, 1.4, 0.9), (8, 820, 1.6, 1.0), (-290, 545, 1.8, 0.9), (-100, 535, 2.0, 1.0), (-392, 1060, 2.15, 1.0), (14, 1030, 2.3, 0.9)):
        o = smooth((f13 - d)/0.15)
        if o > 0.01:
            for k in (-1, 1): emit_ellipse(ctx, ex + k*17*sz, ey, 11*sz, 11*sz*o, (1, 1, 0.94, 1))
    lit = smooth((t - a - 0.1)/1.5)
    if t > S('11_girl'):
        u = smooth((t - a)/2.2); s = lerp(0.76, 0.88, u); x = -190; y = lerp(FLOOR - 30, FLOOR + 34, u) - 7*abs(math.sin(t*5))*(1 - u)
        ctx.push_group()
        sm = smooth((t - WT(LAST, 'ПОТЕРЯЛ.') - 0.75)/0.6)
        draw_person(ctx, 'palych', x, y, s, dict(la=(8, 5), ra=(lerp(10, 16, u), 8), look=(0.4, 0.1), copy=1.0, eyes_glow=0.7, smile=sm, mouth=mouth_env(LAST, t), brow=-0.3, pale=0.75))
        if sm < 0.5:
            ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -270)
            setc(ctx, hexc('#4a4644')); rrect(ctx, -52, -388, 104, 22, 10); ctx.fill(); ctx.restore()
        ctx.set_operator(cairo.OPERATOR_ATOP); setc(ctx, hexc('#040405', 1 - lit)); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint()
        if lit < 0.6:
            o = smooth((t - WT('11_girl', 'КТО-ТО'))/0.4)*(1 - smooth((lit - 0.3)/0.3))
            for k in (-1, 1): emit_ellipse(ctx, x + k*48*s, y + (-270 - 425)*s, 8, 8*o + 0.1, (1, 1, 0.94, o))
    ctx.restore()
    tripods(ctx, t)


# ---------- scenes ----------
def scene1(ctx, t):   # exactly where episode 20 stopped
    k = smooth(t/5.5)
    begin(ctx, zoom=lerp(0.9, 1.2, k), cx=lerp(760, 785, k), cy=lerp(1010, 900, k), shake=1.0 + 5*clamp(1 - abs(t - WT('01_narr', 'ВОСЕМЬ'))/0.35), t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene2(ctx, t):   # he cannot move
    a = S('02_vovan'); k = smooth((t - a)/3)
    begin(ctx, zoom=lerp(1.5, 1.75, k), cx=lerp(590, 560, k), cy=lerp(1120, 1130, k), shake=1.5, t=t)
    before(ctx, t, vov=dict(look=(0.9, 0.1)))
    return gym_light(ctx, t)


def scene3(ctx, t):   # the shadow climbs and takes him with it
    a = S('03_narr'); k = smooth((t - T_CLIMB)/3.6)
    begin(ctx, zoom=lerp(0.95, 0.78, k), cx=lerp(740, 800, k), cy=lerp(1060, 985, k), shake=1.2, t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene4(ctx, t):   # the girl shouts
    a = S('04_girl'); k = smooth((t - WT('04_girl', 'ГОША,') + 0.2)/0.6)
    begin(ctx, zoom=lerp(1.75, 1.3, k), cx=lerp(1175, 1290, k), cy=lerp(FEET - 360, FEET - 400, k), shake=2.0, t=t)
    before(ctx, t, girl=dict(la=(lerp(112, 60, k), lerp(10, 50, k)), look=(lerp(-1, 1, k), lerp(-1, -0.2, k))))
    return gym_light(ctx, t)


def scene5(ctx, t):   # Gosha runs for the switch, the black hand gets there first
    gx = gosha_first(t)[0]; k = clamp((G0 - gx)/(G0 - GOSHA_SW[0]))
    z = smooth((t - T_GRAB + 0.5)/1.2)
    begin(ctx, zoom=lerp(1.1, 1.4, z), cx=lerp(1330, 470, k), cy=lerp(lerp(1150, 1080, k), 1010, z), shake=1.5 + 6*clamp(1 - abs(t - T_GRAB)/0.25), t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene6(ctx, t):   # tug of war
    a = S('06_gosha'); k = smooth((t - WT('06_gosha', 'ОНО') + 0.2)/1.4)
    begin(ctx, zoom=lerp(1.6, 1.0, k), cx=lerp(455, 620, k), cy=lerp(1080, 800, k), shake=3.0, t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene7(ctx, t):   # the whistle on the floor
    a = S('07_narr'); k = smooth((t - WT('07_narr', 'УВИДЕЛА') + 0.1)/1.0)
    begin(ctx, zoom=lerp(1.5, 2.3, k), cx=lerp(GIRL0 + 20, 1665, k), cy=lerp(FEET - 350, FEET - 90, k), shake=0.8, t=t)
    lk = smooth((t - a - 0.4)/0.4)
    before(ctx, t, girl=dict(look=(lerp(-1, 1, lk), lerp(-0.5, 0.5, lk)), mouth=0.2))
    return gym_light(ctx, t)


def scene8(ctx, t):   # under the ceiling
    a = S('08_vovan'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.15, 1.3, k), cx=lerp(790, 770, k), cy=lerp(330, 350, k), shake=2.5, t=t)
    before(ctx, t, vov=dict(look=(0.7, 0.9), brow=1.0))
    return gym_light(ctx, t)


def scene9(ctx, t):   # the blast
    k = smooth((t - T_OPEN + 0.45)/0.5); q = smooth((t - T_FALL + 0.1)/0.6)
    begin(ctx, zoom=lerp(1.6, 0.8, k) + 0.12*q, cx=lerp(GIRLW - 90, 985, k), cy=lerp(lerp(FEET - 360, 800, k), 1130, q),
          shake=1.0 + 5*clamp(1 - abs(t - T_BLOW)/0.3) + 14*clamp(1 - abs(t - T_LAND)/0.3), t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene10(ctx, t):
    a = S('10_gosha'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.28, 1.36, k), cx=905, cy=FEET - 400, shake=0.8, t=t)
    after(ctx, t)
    return gym_light(ctx, t)


DOOR_CAM = (-150, 960)


def door_light(ctx, t):
    lx, ly = dev(ctx, -150, 1000)
    return gym_light(ctx, t, [(lx, ly, 0.32, LAMP, 700, 0)])


def scene11(ctx, t):  # the girl hears it; the camera drifts to the black doorway
    k = smooth((t - WT('11_girl', 'КОРИДОРЕ') + 0.1)/1.0)
    begin(ctx, zoom=lerp(2.15, 1.1, k), cx=lerp(AX['girl'] + 75, DOOR_CAM[0], k), cy=lerp(FEET - 350, DOOR_CAM[1], k), shake=0.8, t=t)
    after(ctx, t)
    return door_light(ctx, t)


def scene12(ctx, t):  # the body walks out of the dark
    a = S(LAST); k = smooth((t - a)/4.4)
    begin(ctx, zoom=lerp(1.1, 1.55, k), cx=lerp(DOOR_CAM[0], -180, k), cy=lerp(DOOR_CAM[1], 900, k), shake=0.8, t=t)
    after(ctx, t)
    return door_light(ctx, t)


def scene13(ctx, t):  # he smiles, and the dark behind him opens its eyes
    a = S('13_final'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.55, 1.75, k), cx=lerp(-180, -190, k), cy=lerp(900, 870, k), shake=1.0 + 5*clamp(1 - abs(t - a - 0.9)/0.4), t=t)
    after(ctx, t)
    return door_light(ctx, t)


NAMES = ['01_narr', '02_vovan', '03_narr', '04_girl', '05_narr', '06_gosha', '07_narr', '08_vovan', '09_narr', '10_gosha', '11_girl', '12_palych', '13_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
END = S('13_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 21, 'ВОСЕМЬ РУК'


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
    if 0.3 < t < 2.7:
        a = smooth((t - 0.3)/0.3) * (1 - smooth((t - 2.2)/0.4))
        d.text((70, 150), "ТЕМНОТА", font=MONO_BIG, fill=(int(230*a), int(60*a), int(50*a)))
        d.text((70, 230), f"СЕРИЯ {EP} · «{EPNAME}»", font=MONO, fill=(int(220*a),)*3)
    if t >= END:
        txt = "ПРОДОЛЖЕНИЕ СЛЕДУЕТ…"
        n = int(clamp((t - END - 0.3)/1.2) * len(txt))
        tw = d.textlength(txt, font=MONO_BIG)
        flick = 0.85 + 0.15*math.sin(t*40) if t < END + 1.7 else 1
        d.text(((W - tw)/2, 920), txt[:n], font=MONO_BIG, fill=(int(210*flick), 40, 35))
        if t > END + 2.0:
            a = smooth((t - END - 2.0)/0.4)
            d.text(((W - d.textlength(f'ТЕМНОТА · {EP+1}', font=MONO))/2, 1020), f'ТЕМНОТА · {EP+1}', font=MONO, fill=(int(140*a),)*3)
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
