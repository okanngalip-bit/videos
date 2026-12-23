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

def whistle_hand(ctx, x, y, k=1.0, cord=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    if cord:
        setc(ctx, hexc('#e4e6ea')); ctx.set_line_width(6)
        ctx.move_to(22, 4); ctx.curve_to(60, 60, 30, 130, 44, 150); ctx.curve_to(60, 120, 50, 60, 22, 4); ctx.stroke()
    setc(ctx, hexc('#c3c7cd')); rrect(ctx, -44, -14, 62, 26, 8); ctx.fill(); circle(ctx, 12, 6, 22); ctx.fill()
    setc(ctx, hexc('#3a3d42')); rrect(ctx, -14, -14, 16, 9, 2); ctx.fill()
    ctx.restore()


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


# ================= episode 24 «Второй прожектор» =================
LAST = '11_palych'
T_RAISE = WT('02_vovan', 'СВИСТОК!', 1) - 0.4     # raises the whistle
T_LIPS = LEND('03_narr') - 0.6                     # whistle to his lips
T_WH = LEND('03_narr') + 0.05                      # the whistle blows
T_WH1 = T_WH + 1.5
T_PULL2 = LT('05_girl') - 0.3                      # the arm pulls harder
T_RUN = LT('06_gosha') + 0.1                       # Gosha runs to the left floodlight
RUN_D = 1.6
T_TURN = WT('07_narr', 'РАЗВЕРНУЛ')                # turns the lamp
TURN_D = 1.3
T_HIT = T_TURN + TURN_D - 0.15                     # the beam hits the doorway
T_BACK = T_HIT + 0.9                               # Vovan runs back into the room
BACK_D = 1.5
T_OFF = WT('10_narr', 'ПОГАС')                     # the second floodlight dies
T_PAL = LT('11_palych') - 1.2                      # Palych's eyes open in the dark behind them


def S(name, d=0.2):
    if name == '12_final': return LEND(LAST) + 0.15
    return LT(name) - d


def power(t):
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    p = 1.0 - 0.8*dip
    if T_WH < t < T_WH1: p -= 0.15*(1 if int(t*14) % 3 == 0 else 0)
    return p


def power_r(t):
    """the right floodlight: flickers and dies at T_OFF"""
    if t < T_OFF - 0.5: return power(t)
    if t < T_OFF + 0.4:
        k = (t - T_OFF + 0.5)/0.9
        return (1 - 0.6*k)*(0.15 if int(t*22) % 3 == 0 else 1.0)
    return 0.0


def turn_u(t): return smooth((t - T_TURN)/TURN_D)


VX0 = 40                 # Vovan at the threshold (end of ep 23)
GX0, GX1 = 540, 440       # Gosha: middle of the hall -> at the left floodlight
GIRLX = 1160
PX, PY, PSC = -150, FLOOR + 34, 0.88
LAMP_L = (290, 1790 - 510)
LAMP_R = (2260, 1790 - 510)
ANG_DOOR = math.atan2(930 - LAMP_L[1], -170 - LAMP_L[0])
BX, BY = 1850, FEET - 50  # where Palych's body stands in the dark behind them


def pull(t):
    """how far the arm has dragged Vovan toward the door (world x offset)"""
    a = 40*smooth(t/5.0) + 90*smooth((t - T_PULL2)/(T_TURN + 0.9 - T_PULL2))
    return a


def released(t): return smooth((t - T_HIT)/0.5)


def vovan_x(t):
    xd = VX0 - pull(min(t, T_HIT))
    return lerp(xd, 640, smooth((t - T_BACK)/BACK_D))


def vovan_state(t):
    x = vovan_x(t); y = FEET + 20
    held = 1 - released(t)
    p = dict(la=(22, 14), ra=(30, 40), look=(1, 0.1), brow=1.0, pale=0.15,
             mouth=max(mouth_env('02_vovan', t), mouth_env('08_vovan', t)))
    if t < T_HIT:
        p['tremble'] = t*0.07; p['sx'] = 6*math.sin(t*9); p['lean'] = 0.1 + 0.03*math.sin(t*5)
        p['la'] = (60 + 10*math.sin(t*4), 30)          # flails toward his friends
        if t > T_PULL2: p['la'] = (110, 10); p['look'] = (1, -0.1)
    if T_RAISE - 0.3 < t < T_LIPS:
        h = smooth((t - T_RAISE + 0.3)/0.5)
        p['ra'] = (lerp(30, 120, h), lerp(40, 40, h)); p['look'] = (1, -0.3)
    if T_LIPS <= t < T_WH1 + 0.6:
        l = smooth((t - T_LIPS)/0.4)*(1 - smooth((t - T_WH1)/0.6))
        a = ik(1, 46, -352)
        p['ra'] = (lerp(120, a[0], l), lerp(40, a[1], l)); p['mouth'] = 0.0
        p['look'] = (-1, 0.1)
    if t > T_WH1 and t < T_HIT:
        p['look'] = (-1, 0.05)                          # stares at the body: it didn't work
    if T_BACK < t < T_BACK + BACK_D:
        p['run'] = (t - T_BACK)*6.0; p['look'] = (1, 0); p['tremble'] = 0.0; p['sx'] = 0.0; p['lean'] = 0.08
    if t > T_BACK + BACK_D:
        p['look'] = (-1, 0); p['brow'] = 0.6; p['ra'] = (24, 30); p['la'] = (22, 14)
    if t > T_OFF - 0.2: p['brow'] = 1.0
    if t > S('11_palych'): p['look'] = (1, 0.05)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); c = cairo.Context(s)
    hx, hy = draw_person(c, 'vovan', x, y, KID_S, p)[1]
    return x, y, p, 1, (hx, hy), held


def gosha_state(t):
    u = smooth((t - T_RUN)/RUN_D)
    x, y = lerp(GX0, GX1, u), FEET + 10
    p = dict(la=(26, 30), ra=(24, 30), look=(-1, 0), brow=1.0, pale=0.3,
             mouth=mouth_env('06_gosha', t))
    flip = 1
    if 0 < u < 1:
        p['run'] = (t - T_RUN)*6.0; flip = -1; p['look'] = (1, 0)
    if t > T_RUN + RUN_D - 0.2:     # hands on the lamp head
        g = smooth((t - T_RUN - RUN_D + 0.2)/0.4)
        tw = turn_u(t)
        a = ik(-1, (LAMP_L[0] - 40 - x)/KID_S, (LAMP_L[1] - 10 + 30*tw - y)/KID_S + 270)
        b = ik(1, (LAMP_L[0] + 70 - 60*tw - x)/KID_S, (LAMP_L[1] + 20 - y)/KID_S + 270)
        p['la'] = (lerp(26, a[0], g), lerp(30, a[1], g)); p['ra'] = (lerp(24, b[0], g), lerp(30, b[1], g))
        p['look'] = (-1, -0.2)
    if t > T_HIT + 0.5: p['look'] = (-1, 0); p['brow'] = 0.8
    if t > T_OFF - 0.2: p['brow'] = 1.0
    if t > S('11_palych') + 0.3: p['look'] = (1, 0.05)
    return x, y, p, flip


def girl_pose(t):
    p = dict(la=(26, 60), ra=(34, 118), look=(-1, 0.1), brow=1.0, pale=0.4,
             mouth=max(mouth_env('05_girl', t), mouth_env('09_girl', t)))
    k = smooth((t - S('05_girl'))/0.3)*(1 - smooth((t - T_HIT - 0.5)/0.6))
    if k > 0: p['la'] = (lerp(26, 100, k), lerp(60, 10, k))           # reaches toward Vovan
    if t > S('11_palych') - 0.3:                                       # turns to the voice behind her
        p['look'] = (1, -0.1); p['la'] = (20, 30); p['ra'] = (lerp(34, 60, smooth((t - S('11_palych'))/0.4)), 100)
    return p


# ---------- props ----------
def draw_lamp_tripod(ctx, x, y, yaw, on):
    """left floodlight; yaw 0 = lens faces the camera, -1.25 = turned to the door"""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.15*math.cos(yaw))
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    fw = max(10, 82*math.cos(yaw)); fx = 100*math.sin(yaw)*0.85
    setc(ctx, hexc('#9b7a22')); rrect(ctx, fx - fw - 8, -62, 2*fw + 16, 124, 10); ctx.fill()   # rim
    ctx.restore()
    e = EMIT['ctx']
    if on > 0.02 and e is not None:
        e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(-0.15*math.cos(yaw))
        setc(e, (1, 0.98, 0.92, 0.95*on)); rrect(e, fx - fw, -54, 2*fw, 108, 8); e.fill(); e.restore()


def beam(ctx, t):
    """visible haze of the turned floodlight"""
    u = turn_u(t); e = EMIT['ctx']
    if u < 0.05 or e is None: return
    ang = lerp(-0.25, ANG_DOOR, u)
    x0, y0 = LAMP_L
    L = 900
    e.set_matrix(ctx.get_matrix()); e.save()
    g = cairo.LinearGradient(x0, y0, x0 + L*math.cos(ang), y0 + L*math.sin(ang))
    a = 0.22*u*power(t)
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, a); g.add_color_stop_rgba(1, 1, 0.97, 0.88, 0)
    e.set_source(g)
    e.move_to(x0, y0)
    for s in (-0.22, 0.22):
        e.line_to(x0 + L*math.cos(ang + s), y0 + L*math.sin(ang + s))
    e.close_path(); e.fill(); e.restore()


def corridor(ctx, t):
    """the corridor behind the door, seen once the beam hits it"""
    k = smooth((t - T_HIT)/0.4)
    if k < 0.01: return
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.clip()
    setc(ctx, mix(hexc('#040405'), hexc('#4a453d'), k)); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.fill()
    setc(ctx, mix(hexc('#040405'), hexc('#38342e'), k)); ctx.rectangle(-300, FLOOR - 620, 240, 500); ctx.fill()     # far end, darker
    setc(ctx, mix(hexc('#040405'), hexc('#6b5a45'), k))
    ctx.move_to(-430, FLOOR); ctx.line_to(-300, FLOOR - 120); ctx.line_to(-60, FLOOR - 120); ctx.line_to(50, FLOOR); ctx.close_path(); ctx.fill()
    setc(ctx, mix(hexc('#040405'), hexc('#5c564c'), k))
    ctx.move_to(-430, FLOOR - 860); ctx.line_to(-300, FLOOR - 620); ctx.line_to(-300, FLOOR - 120); ctx.line_to(-430, FLOOR); ctx.close_path(); ctx.fill()
    setc(ctx, mix(hexc('#040405'), hexc('#2a2622'), k)); ctx.rectangle(-250, FLOOR - 560, 130, 430); ctx.fill()         # a classroom door far away
    ctx.restore()


def floor_arm(ctx, t, tx, ty, g, grip=1.0):
    """long black arm from the doorway along the floor, gripping his shadow at his feet"""
    x0, y0 = 10, FLOOR + 20
    ex, ey = lerp(x0, tx, g), lerp(y0, ty, g)
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, (0.02, 0.018, 0.03, 0.97))
    w = 40 + 4*math.sin(t*11)
    ctx.set_line_width(w)
    ctx.move_to(x0 - 60, y0 - 30); ctx.curve_to(x0 + 10, y0 + 120*g, ex - 140*g, ey - 30*g, ex, ey); ctx.stroke()
    ctx.set_line_width(14)
    for f in (-0.9, -0.3, 0.3, 0.9):
        a = f*lerp(1.0, 0.55, grip)
        L = 70*g
        mx, my = ex + L*math.cos(a)*0.8, ey + L*math.sin(a)*0.8
        ctx.move_to(ex, ey); ctx.line_to(mx, my)
        ctx.line_to(mx + 30*g*math.cos(a + 1.3*grip), my + 30*g*math.sin(a + 1.3*grip)); ctx.stroke()
    ctx.restore()


def smoke(ctx, t, x, y):
    """the arm hisses in the light"""
    k = t - T_HIT
    if not (0 < k < 1.6): return
    for i in range(7):
        q = (k*1.4 + i/7) % 1.0
        setc(ctx, (0.75, 0.73, 0.7, 0.35*(1 - q)*(1 - smooth((k - 1.0)/0.6))))
        circle(ctx, x + 30*math.sin(i*2.1 + k*3) - 40*q, y - 160*q, 18 + 40*q); ctx.fill()


def body(ctx, t):
    hit = smooth((t - T_HIT)/0.25)
    gone = smooth((t - T_HIT - 0.3)/1.1)
    if gone > 0.99: return
    mo = mouth_env('04_palych', t)
    x = PX - 420*gone
    face = ik(1, 40, -430); face2 = ik(-1, -40, -430)
    hold = smooth((t - S('04_palych') - 0.4)/0.5)*(1 - hit)           # beckons: "come to me"
    ra = (lerp(lerp(10, 70, hold), face[0], hit), lerp(lerp(8, 30, hold), face[1], hit))
    la = (lerp(8, face2[0], hit), lerp(5, face2[1], hit))
    laugh = 4*math.sin(t*30)*mouth_env('04_palych', t)
    draw_person(ctx, 'palych', x, PY + laugh, PSC, dict(la=la, ra=ra, look=(0.6, 0.1), copy=1.0, lean=-0.15*hit,
                                                    eyes_glow=0.7, smile=1.0 - 0.6*hit, mouth=mo, brow=-0.4 + 1.2*hit,
                                                    pale=0.75, lid=0.9*hit))


def eyes_behind(ctx, t):
    hide = smooth((t - T_HIT)/0.3)
    if hide > 0.99: return
    pts = ((-385, 640, 1.0), (-22, 600, 1.1), (-372, 860, 0.9), (8, 820, 1.0), (-290, 545, 0.9), (-100, 535, 1.0), (-392, 1060, 1.0), (14, 1030, 0.9),
           (-400, 740, 0.8), (5, 700, 0.9), (-405, 960, 0.8), (-330, 470, 0.8), (-60, 455, 0.8), (-410, 1180, 0.9), (20, 1160, 0.8))
    for i, (ex, ey, sz) in enumerate(pts):
        bl = 0.1 if (int(t*3 + i*1.7) % 11 == 0) else 1.0
        for kk in (-1, 1): emit_ellipse(ctx, ex + kk*17*sz, ey, 11*sz, 11*sz*bl*(1 - hide), (1, 1, 0.94, 1))


def palych_dark(ctx, t):
    """Palych's body in the dark behind them: only the eyes and the grin are seen"""
    k = smooth((t - T_PAL)/0.8)
    if k < 0.01: return
    s = PSC
    mo = mouth_env('11_palych', t)
    lean = 0.08*smooth((t - S('12_final'))/2.0)
    ctx.save(); ctx.translate(BX, BY); ctx.rotate(-lean); ctx.translate(-BX, -BY)
    ctx.push_group()
    draw_person(ctx, 'palych', BX, BY, s, dict(la=(8, 5), ra=(10, 8), look=(-0.7, 0.1), copy=1.0, smile=1.0, mouth=mo,
                                               brow=-0.4, pale=0.75))
    g = ctx.pop_group()
    ctx.set_source(g); ctx.paint_with_alpha(k)
    ctx.restore()
    hx, hy = BX + math.sin(lean)*(-700*s), BY - 700*s
    bl = 0.1 if int(t*2.3) % 9 == 4 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*s - 4, hy + 5*s, 8, 8*bl, (1, 1, 0.95, k))
    e = EMIT['ctx']
    if e is not None:      # the grin
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.75*k))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s); e.close_path(); e.fill()


def whistle_waves(ctx, hx, hy, t):
    if not (T_WH < t < T_WH1 + 0.3): return
    e = EMIT['ctx']
    if e is None: return
    e.set_matrix(ctx.get_matrix()); e.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(5):
        k = ((t - T_WH)*2.2 + i/5) % 1.0
        a = (1 - k)*0.8*(1 - smooth((t - T_WH1)/0.3))
        r = 40 + 420*k
        e.set_line_width(10*(1 - k) + 3); setc(e, (1, 1, 0.95, a))
        e.new_sub_path(); e.arc(hx, hy, r, math.pi - 0.6, math.pi + 0.6); e.stroke()


def shadows(ctx, t, gx, gy, gp, ip, vx, vy, vp, held):
    u = turn_u(t); pr = power_r(t)
    off = lerp(130, -130, u)
    a = 0.6*lerp(1.0, pr, u)
    host_shadow(ctx, 'girl', ip, a, GIRLX, FEET + 40, GIRLX + off)
    gq = dict(gp); gq.pop('run', None)
    host_shadow(ctx, 'gosha', gq, a, gx, gy, gx + off)
    vq = dict(vp); vq['tremble'] = 0.0; vq['sx'] = 0.0; vq.pop('run', None)
    if held > 0.01:            # his own shadow, gripped and dragged toward the door
        host_shadow(ctx, 'vovan', vq, 0.75, vx, vy, vx + 60 - 40*smooth((t - T_PULL2)/2))
    else:
        host_shadow(ctx, 'vovan', vq, a, vx, vy, vx + off)


def clear_emit(ctx, fn):
    """erase the glow layer under a figure that stands in front of glowing eyes"""
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp, gflip = gosha_state(t)
    vx, vy, vp, vflip, vh, held = vovan_state(t)
    ip = girl_pose(t)
    shadows(ctx, t, gx, gy, gp, ip, vx, vy, vp, held)
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    corridor(ctx, t)
    eyes_behind(ctx, t)
    body(ctx, t)
    clear_emit(ctx, lambda e: body(e, t))
    ctx.restore()
    if held > 0.01:
        floor_arm(ctx, t, vx + 70, vy - 40, held)
    smoke(ctx, t, vx + 20, vy - 20)
    palych_dark(ctx, t)
    person_flip(ctx, 'gosha', gx, gy, KID_S, gflip, gp)
    draw_person(ctx, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    lips = T_LIPS < t < T_WH1 + 0.6
    if lips:
        front_arm(ctx, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
    if t < T_HIT + 0.2:
        whistle_hand(ctx, vh[0] + 4, vh[1] - 4, 0.8, cord=not lips)
    elif t < T_BACK + 0.2:        # drops the whistle when he is freed: it lies on the floor
        pass
    def _vov(e):
        draw_person(e, 'vovan', vx, vy, KID_S, vp)
        if lips: front_arm(e, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
    clear_emit(ctx, _vov)
    if t >= T_HIT + 0.2:
        whistle_floor(ctx, VX0 - pull(T_HIT) + 60, FEET + 30)
    whistle_waves(ctx, vh[0] - 20, vh[1] - 10, t)
    draw_lamp_tripod(ctx, *((LAMP_L[0], 1790)), lerp(0.35, -1.25, turn_u(t)), power(t))
    draw_tripod(ctx, LAMP_R[0], 1790, -1, power_r(t))
    beam(ctx, t)


def lights(ctx, t, door=0.0):
    pL, pR, u = power(t), power_r(t), turn_u(t)
    z = max(ctx.get_matrix().xx, 0.7)
    out = []
    lx, ly = dev(ctx, *LAMP_L)
    out.append((lx, ly, 0.27*pL*(1 - 0.6*u), LAMP, 1300*z, 110*z*(1 - u)))
    if u > 0.01:
        ang = lerp(-0.25, ANG_DOOR, u)
        out.append((lx, ly, 1.5*pL*u, LAMP, 1500*z, 0, ang, 0.33))
    rx, ry = dev(ctx, *LAMP_R)
    out.append((rx, ry, 0.27*pR, LAMP, 1300*z, 110*z*pR))
    fx, fy = dev(ctx, 950, 900)
    out.append((fx, fy, 0.10*pR, LAMP, 1500, 0))
    if door > 0:
        dx, dy = dev(ctx, -150, 1000)
        out.append((dx, dy, door*(1 - u), LAMP, 700, 0))
    if u > 0.01:          # light bouncing back from the lit doorway
        bx, by = dev(ctx, 100, 1150)
        out.append((bx, by, 0.28*u*pL, LAMP, 800*z, 0))
    k = 0.045 + 0.155*pR + 0.05*pL
    return out, (AMB[0] + k, AMB[1] + k*0.97, AMB[2] + k*0.93)


def WH_SHAKE(t): return 6*clamp(1 - abs(t - T_WH - 0.4)/0.7)
def HIT_SHAKE(t): return 7*clamp(1 - abs(t - T_HIT - 0.2)/0.5)


# ---------- scenes ----------
def scene1(ctx, t):   # where ep 23 stopped: the arm holds his shadow and drags him toward the door
    k = smooth(t/5.6)
    begin(ctx, zoom=lerp(1.25, 1.1, k), cx=lerp(120, 60, k), cy=lerp(1170, 1130, k), shake=1.2, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.3)


def scene2(ctx, t):   # "the whistle!"
    a = S('02_vovan'); k = smooth((t - a)/2.6)
    vx = vovan_x(t)
    begin(ctx, zoom=lerp(1.85, 2.05, k), cx=vx + 60, cy=FEET - 440, shake=1.2, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.2)


def scene3(ctx, t):   # he blows it as hard as he can ... and the body doesn't even flinch
    a = S('03_narr'); k = smooth((t - a)/4.0)
    vx = vovan_x(t)
    begin(ctx, zoom=lerp(1.5, 1.3, k), cx=lerp(vx + 40, vx - 60, k), cy=lerp(FEET - 420, 1050, k), shake=0.6 + WH_SHAKE(t), t=t)
    world(ctx, t)
    return lights(ctx, t, 0.3)


def scene4(ctx, t):   # "second time it doesn't work. I got used to it."
    a = S('04_palych'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.5, 1.7, k), cx=lerp(-120, -110, k), cy=lerp(900, 880, k), shake=0.6, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.35)


def scene5(ctx, t):   # the girl: it's dragging him! Gosha, the floodlight!
    a = S('05_girl'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.75, 1.9, k), cx=GIRLX - 30, cy=FEET - 330, shake=1.6, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene6(ctx, t):   # Gosha runs to the floodlight, Vovan is dragged to the door
    a = S('06_gosha'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.0, 1.08, k), cx=lerp(380, 320, k), cy=1170, shake=1.4, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.25)


def scene7(ctx, t):   # he turns the floodlight right at the door
    a = S('07_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.15, 1.0, k), cx=lerp(260, 180, k), cy=lerp(1180, 1150, k), shake=0.6 + HIT_SHAKE(t), t=t)
    world(ctx, t)
    return lights(ctx, t, 0.25)


def scene8(ctx, t):   # "let go! I can walk!"
    a = S('08_vovan'); k = smooth((t - a)/3.4)
    vx = vovan_x(t)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=lerp(500, vx + 40, k), cy=FEET - 430, shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene9(ctx, t):   # "...and where is Palych?" - the lit doorway is empty
    a = S('09_girl'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.35, 1.55, k), cx=lerp(-100, -170, k), cy=lerp(980, 940, k), shake=0.4, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene10(ctx, t):  # wide: the door is empty ... and the second floodlight dies behind them
    a = S('10_narr'); k = smooth((t - a)/4.8)
    begin(ctx, zoom=lerp(0.9, 0.82, k), cx=lerp(700, 1150, k), cy=lerp(1120, 1080, k), shake=0.5 + 4*clamp(1 - abs(t - T_OFF - 0.3)/0.4), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene11(ctx, t):  # "I'm here, kids."
    a = S('11_palych'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.0, 1.15, k), cx=lerp(1400, 1600, k), cy=lerp(1120, 1080, k), shake=0.8, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene12(ctx, t):  # close: the eyes and the grin in the dark
    a = S('12_final'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.5, 2.1, k), cx=BX, cy=lerp(1100, 1060, k), shake=1.0 + 5*clamp(1 - abs(t - a - 1.2)/0.4), t=t)
    world(ctx, t)
    return lights(ctx, t)


NAMES = ['01_narr', '02_vovan', '03_narr', '04_palych', '05_girl', '06_gosha', '07_narr', '08_vovan', '09_girl', '10_narr', '11_palych', '12_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = S('12_final') + 4.6
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 24, 'ВТОРОЙ ПРОЖЕКТОР'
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
