"""Тренды: «Почему пальцы морщинятся в воде». Фирменный плоский стиль канала."""
import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
VO_OFF = 0.4
WORDS = [w for w in json.load(open('words.json'))['words'] if w['type'] == 'word' and w['text'] not in ('—', '-')]
for w in WORDS:
    w['start'] += VO_OFF; w['end'] += VO_OFF

# ---------- helpers ----------
def hexc(h, a=1.0):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4)) + (a,)
def lerp(a, b, t): return a + (b - a)*t
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(t): t = clamp(t); return t*t*(3 - 2*t)
def back_out(t):
    t = clamp(t); c1 = 1.70158; c3 = c1 + 1
    return max(1e-3, 1 + c3*(t - 1)**3 + c1*(t - 1)**2)
def setc(ctx, c): ctx.set_source_rgba(*c) if len(c) == 4 else ctx.set_source_rgb(*c)
def rrect(ctx, x, y, w, h, r):
    r = min(r, w/2, h/2); ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi); ctx.close_path()
def circle(ctx, x, y, r): ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2*math.pi)
def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore()
def noise1(t, s=0): return math.sin(t*1.7+s)*0.5 + math.sin(t*2.9+s*2.1)*0.3 + math.sin(t*5.3+s*0.7)*0.2
def talking(t):  # narrator speaking at t?
    for w in WORDS:
        if w['start'] <= t <= w['end']: return 0.5 + 0.5*abs(math.sin((t - w['start'])*18))
    return 0.0

YELLOW = hexc('#F4BE3C'); RED = hexc('#D9483B'); GREEN = hexc('#4FA36B')
SKIN = hexc('#E8B48F'); HAIR = hexc('#1E1B1A')

# ---------- character ----------
def person(ctx, x, y, s, outfit, pose=None):
    """feet at (x,y). round head, blocky dark hair, wide white eyes, no outlines"""
    p = dict(la=(15, 10), ra=(15, -10), look=(0, 0), mouth=0.0, brow=0.0, bow=0.0, hat=None, lid=0.0,
             smile=0.0, sweat=False, legs=True, blink=False, flat=False)
    if pose: p.update(pose)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if p['legs']:
        for dx in (-50, 50):
            setc(ctx, outfit['pants']); rrect(ctx, dx-34, -270, 68, 260, 26); ctx.fill()
            setc(ctx, outfit['shoes']); rrect(ctx, dx-42, -38, 92, 40, 18); ctx.fill()
    ctx.translate(0, -260); ctx.rotate(p['bow'])
    fb = p.get('fbow', 0.0)
    ctx.save(); ctx.scale(1, 1 - 0.3*fb)
    setc(ctx, outfit['top']); rrect(ctx, -120, -300, 240, 320, 60); ctx.fill()
    if outfit.get('shirt'):
        setc(ctx, outfit['shirt']); ctx.move_to(-40, -300); ctx.line_to(40, -300); ctx.line_to(0, -200); ctx.close_path(); ctx.fill()
        setc(ctx, outfit.get('tie', RED)); ctx.move_to(-12, -285); ctx.line_to(12, -285); ctx.line_to(18, -170); ctx.line_to(0, -150); ctx.line_to(-18, -170); ctx.close_path(); ctx.fill()
    if outfit.get('zip'):
        setc(ctx, outfit['zip']); rrect(ctx, -6, -290, 12, 300, 4); ctx.fill()
    def arm(side, ang):
        sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
        ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
        hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        setc(ctx, outfit['top']); ctx.set_line_width(60)
        ctx.move_to(sx, -262); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        setc(ctx, SKIN if not outfit.get('gloves') else outfit['gloves']); circle(ctx, hx, hy, 30); ctx.fill()
        return hx, hy
    hands = (arm(-1, p['la']), arm(1, p['ra']))
    ctx.restore()
    hy = -420 + 150*fb
    setc(ctx, SKIN)
    if fb < 0.3: rrect(ctx, -30, -330, 60, 50, 16); ctx.fill()
    circle(ctx, 0, hy, 125); ctx.fill()
    circle(ctx, -125, hy+10, 22); ctx.fill(); circle(ctx, 125, hy+10, 22); ctx.fill()
    # blocky hair
    setc(ctx, outfit.get('hair', HAIR))
    ctx.new_path(); ctx.move_to(-132, hy+5); ctx.line_to(-132, hy-70); ctx.curve_to(-120, hy-150, 120, hy-150, 132, hy-70)
    ctx.line_to(132, hy+5); ctx.line_to(105, hy+5); ctx.line_to(100, hy-50); ctx.line_to(-30, hy-62); ctx.line_to(-60, hy-30); ctx.line_to(-100, hy-50); ctx.line_to(-105, hy+5); ctx.close_path(); ctx.fill()
    # hat
    if p['hat'] == 'cap':
        setc(ctx, outfit.get('hatc', hexc('#2B3A55'))); ctx.new_path(); ctx.arc(0, hy-40, 132, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
        rrect(ctx, -150, hy-52, 300, 30, 12); ctx.fill()
        setc(ctx, YELLOW); circle(ctx, 0, hy-110, 18); ctx.fill()
    elif p['hat'] == 'ushanka':
        setc(ctx, hexc('#6B4F3A')); ctx.new_path(); ctx.arc(0, hy-30, 140, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
        rrect(ctx, -165, hy-50, 70, 150, 30); ctx.fill(); rrect(ctx, 95, hy-50, 70, 150, 30); ctx.fill()
        setc(ctx, hexc('#8A6C55')); rrect(ctx, -150, hy-70, 300, 50, 22); ctx.fill()
    # eyes
    lx, ly = p['look']
    for ex in (-46, 46):
        ey = hy + 8
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, ey, 34, 38 if not p['blink'] else 4); ctx.fill()
        if not p['blink']:
            setc(ctx, hexc('#141414')); circle(ctx, ex + lx*12, ey + ly*12, 9); ctx.fill()
        if p['lid'] > 0:
            setc(ctx, SKIN); ctx.rectangle(ex-40, ey-46, 80, 84*p['lid']*0.5); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    b = p['brow']
    for side in (-1, 1):
        ex = side*46
        ctx.move_to(ex - side*26, hy-56 - b*12); ctx.line_to(ex + side*26, hy-48 + b*4); ctx.stroke()
    my = hy + 70
    yw = p.get('yawn', 0.0)
    if yw > 0:
        # closed squinting eyes
        for ex in (-46, 46):
            setc(ctx, SKIN); ellipse(ctx, ex, hy + 8, 38, 42); ctx.fill()
            setc(ctx, HAIR); ctx.set_line_width(9); ctx.new_path(); ctx.arc(ex, hy + 2, 26, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, my + 14*yw, 26 + 16*yw, 10 + 48*yw); ctx.fill()
        setc(ctx, hexc('#C8505A')); ellipse(ctx, 0, my + 14*yw + 28*yw, 18 + 8*yw, 6 + 14*yw); ctx.fill()
        if p.get('tear'):
            setc(ctx, hexc('#7FC4F0')); circle(ctx, -82, hy + 30, 11); ctx.fill(); circle(ctx, 82, hy + 30, 11); ctx.fill()
    elif p['flat']:
        setc(ctx, hexc('#5a2020')); ctx.set_line_width(10); ctx.move_to(-28, my); ctx.line_to(28, my); ctx.stroke()
    elif p['smile'] > 0:
        setc(ctx, hexc('#5a1a1a')); ctx.move_to(-40, my-6); ctx.curve_to(-20, my+26*p['smile'], 20, my+26*p['smile'], 40, my-6); ctx.close_path(); ctx.fill()
    else:
        m = p['mouth']; setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, my, 20 + 8*m, 4 + 20*m); ctx.fill()
    if p['sweat']:
        setc(ctx, hexc('#7FC4F0')); ctx.move_to(110, hy-60); ctx.curve_to(95, hy-25, 100, hy-5, 112, hy-5); ctx.curve_to(124, hy-5, 128, hy-25, 110, hy-60); ctx.fill()
    ctx.restore()
    return hands

SALARY = dict(top=hexc('#2F3A4F'), pants=hexc('#252C3B'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=RED)
DRIVER = dict(top=hexc('#2B3A55'), pants=hexc('#22293A'), shoes=hexc('#151515'), shirt=hexc('#E9E6DE'), tie=YELLOW, gloves=hexc('#F4F4F4'))
BOSS = dict(top=hexc('#3A3A40'), pants=hexc('#2C2C30'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=hexc('#2F6B4F'), hair=hexc('#5A5A5A'))
GIRL = dict(top=hexc('#B5654A'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
VASYA = dict(top=hexc('#3F5D3C'), pants=hexc('#2A2D35'), shoes=hexc('#151515'), zip=hexc('#2A3F28'))

def cam(ctx, zoom, cx, cy, t, shake=0.0, rot=0.0):
    ctx.identity_matrix(); ctx.translate(W/2 + noise1(t*4, 1)*shake, H/2 + noise1(t*4, 7)*shake)
    ctx.rotate(rot); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)

ENGINEER = dict(top=hexc('#E9E6DE'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'))
ENGINEER2 = dict(top=hexc('#E9E6DE'), pants=hexc('#4A3F3A'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
PASS = dict(top=hexc('#B5654A'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))

def mtext(ctx, txt, x, y, size, col, center=True):
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    ext = ctx.text_extents(txt)
    if center: x = x - ext.x_advance/2
    setc(ctx, col); ctx.move_to(x, y); ctx.show_text(txt)

def pop_card(ctx, cx, cy, w, h, t_in, t, line1, col1, line2=None, col2=RED, size1=70, size2=60, bg=hexc('#FAF7F0')):
    if t < t_in: return
    k = back_out((t - t_in)/0.35)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -w/2 + 8, -h/2 + 12, w, h, 40); ctx.fill()
    setc(ctx, bg); rrect(ctx, -w/2, -h/2, w, h, 40); ctx.fill()
    if line2:
        mtext(ctx, line1, 0, -h/2 + 20 + size1, size1, col1)
        mtext(ctx, line2, 0, -h/2 + 40 + size1 + size2, size2, col2)
    else:
        mtext(ctx, line1, 0, size1*0.36, size1, col1)
    ctx.restore()

def sky(ctx, top, bot, y0=-400, y1=2400):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *hexc(top)[:3]); g.add_color_stop_rgb(1, *hexc(bot)[:3])
    ctx.set_source(g); ctx.rectangle(-900, y0, 2900, y1 - y0); ctx.fill()

def cloud(ctx, x, y, s, col=(1, 1, 1, 0.9)):
    setc(ctx, col)
    for dx, dy, r in ((0, 0, 70), (70, -30, 85), (150, 0, 70), (75, 20, 75)):
        circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()

PINK = hexc('#E88CA0'); PINK2 = hexc('#C96A80'); PINKL = hexc('#F4AFC0')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#6A6A6A'))

def room(ctx, wall='#3B3350', floor='#2A2438'):
    setc(ctx, hexc(wall)); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc(floor)); ctx.rectangle(-900, 1500, 2900, 1000); ctx.fill()
    # window with night sky + lamp glow
    setc(ctx, hexc('#2A2540')); rrect(ctx, 700, 260, 300, 380, 30); ctx.fill()
    setc(ctx, hexc('#1E2A4A')); rrect(ctx, 720, 280, 260, 340, 20); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 900, 360, 34); ctx.fill()
    setc(ctx, hexc('#1E2A4A')); circle(ctx, 915, 350, 30); ctx.fill()
    g = cairo.RadialGradient(160, 300, 0, 160, 300, 500); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.25); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#F4BE3C')); ctx.move_to(100, 230); ctx.line_to(220, 230); ctx.line_to(190, 160); ctx.line_to(130, 160); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ctx.rectangle(156, -400, 8, 560); ctx.fill()

def brain(ctx, x, y, s, t, look=(0, 0), mood='calm', cereb=0.0):
    """cute brain character, side view, cerebellum bottom-right"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # stem
    setc(ctx, PINK2); rrect(ctx, 40, 120, 70, 160, 30); ctx.fill()
    # cerebellum (back-bottom), glows when cereb>0
    if cereb > 0:
        g = cairo.RadialGradient(150, 130, 0, 150, 130, 200)
        g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.7*cereb); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); circle(ctx, 150, 130, 200); ctx.fill()
    cc = tuple(lerp(a, b, cereb) for a, b in zip(PINK2, YELLOW))
    setc(ctx, cc); ellipse(ctx, 150, 125, 105, 70); ctx.fill()
    setc(ctx, tuple(c*0.82 for c in cc[:3]) + (1,)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(-2, 3):
        ctx.move_to(70, 125 + k*20); ctx.curve_to(120, 115 + k*22, 180, 115 + k*22, 235, 125 + k*20); ctx.stroke()
    # main lobes
    setc(ctx, PINK)
    for (bx, by, r) in ((-150, -10, 120), (-40, -90, 140), (90, -60, 135), (150, 20, 110), (-60, 50, 130), (60, 60, 120)):
        circle(ctx, bx, by, r); ctx.fill()
    # folds
    setc(ctx, PINK2); ctx.set_line_width(10)
    for path in (((-200, -40), (-150, -90), (-100, -40)), ((-60, -160), (-20, -110), (20, -170)), ((60, -120), (110, -90), (150, -130)),
                 ((180, -20), (140, 20), (200, 60)), ((-220, 60), (-170, 30), (-150, 90))):
        ctx.move_to(*path[0]); ctx.curve_to(path[1][0], path[1][1], path[1][0], path[1][1], path[2][0], path[2][1]); ctx.stroke()
    # face
    lx, ly = look
    for ex in (-70, 30):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, 0, 40, 46); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + lx*14, ly*14, 11); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if mood == 'calm':
        ctx.move_to(-55, 75); ctx.curve_to(-35, 100, -5, 100, 15, 75); ctx.close_path(); ctx.fill()
    elif mood == 'smug':
        ctx.set_line_width(9); ctx.move_to(-50, 80); ctx.curve_to(-30, 95, 0, 95, 20, 70); ctx.stroke()
    elif mood == 'shock':
        ellipse(ctx, -20, 85, 22, 30); ctx.fill()
        setc(ctx, hexc('#7FC4F0')); ctx.move_to(150, -120); ctx.curve_to(132, -80, 138, -58, 152, -58); ctx.curve_to(166, -58, 170, -80, 150, -120); ctx.fill()
    # brows
    setc(ctx, PINK2); ctx.set_line_width(12)
    b = 1.0 if mood == 'shock' else (-0.4 if mood == 'smug' else 0.0)
    for ex in (-70, 30):
        ctx.move_to(ex - 30, -62 - b*14); ctx.line_to(ex + 30, -62 - b*14 + (8 if mood == 'smug' else 0)); ctx.stroke()
    ctx.restore()


# ---------- timing from the real transcript ----------
def T(sub, n=0):
    """start time of the n-th word containing sub (case-insensitive)"""
    st = lambda x: x.lower().strip('.,?!:«»—')
    hits = [w for w in WORDS if st(w['text']) == sub.lower()] or [w for w in WORDS if sub.lower() in w['text'].lower()]
    return hits[n]['start']
def TE(sub, n=0):
    hits = [w for w in WORDS if sub.lower() in w['text'].lower()]
    return hits[n]['end']


# ===== «Почему пальцы морщинятся в воде» — scenes =====
DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'ШИНАХ:', 'МОРЩИНЯТСЯ', 'НЕТ', 'ТРИДЦАТЫХ', 'НЕРВ', 'ГЛАДКИМИ', 'НЕРВНАЯ', 'СИСТЕМА', 'СОСУДЫ', 'СЖИМАЮТСЯ', 'СКЛАДКИ',
        'ЗАЧЕМ', 'ПРОТЕКТОР', 'ШИНАХ', 'КАНАВКАМ', 'ШАРИКИ', 'БЫСТРЕЕ', 'СПОРЯТ', 'ЗНАЛ', 'КОММЕНТАРИЯХ'}
SKIN_D = hexc('#C98E6C'); WRINK = hexc('#A8694F')
BLUE = hexc('#5FA8D3'); BLUE_L = hexc('#9ED3F0')

def hand(ctx, x, y, s, wr=0.0, rot=0.0, drops=False, t=0.0):
    """open palm facing viewer, fingers up; base of palm at (x,y). wr: wrinkle amount 0..1"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    sk = tuple(lerp(a, b, 0.25*wr) for a, b in zip(SKIN, hexc('#D9A0A0')))
    setc(ctx, SKIN); rrect(ctx, -70, -40, 140, 140, 40); ctx.fill()  # wrist
    setc(ctx, sk); rrect(ctx, -135, -270, 270, 260, 80); ctx.fill()  # palm
    fingers = [(-98, 205), (-33, 245), (33, 235), (98, 185)]
    for fx, fh in fingers:
        rrect(ctx, fx - 30, -240 - fh, 60, fh + 40, 30); ctx.fill()
    # thumb
    ctx.save(); ctx.translate(-120, -120); ctx.rotate(-0.75)
    rrect(ctx, -30, -170, 60, 190, 30); ctx.fill()
    tips = [(0, -140)]
    ctx.restore()
    # palm crease lines
    setc(ctx, (*SKIN_D[:3], 0.6)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-110, -170); ctx.curve_to(-40, -150, 40, -175, 110, -200); ctx.stroke()
    ctx.move_to(-100, -110); ctx.curve_to(-50, -100, 0, -120, 40, -150); ctx.stroke()
    if wr > 0:
        setc(ctx, (*WRINK[:3], wr)); ctx.set_line_width(7)
        for fx, fh in fingers:
            top = -240 - fh
            for k in range(4):
                yy = top + 28 + k*22
                ctx.move_to(fx - 20, yy)
                for j in range(4):
                    x0 = fx - 20 + j*10
                    ctx.curve_to(x0 + 3, yy - 7, x0 + 7, yy + 7, x0 + 10, yy)
                ctx.stroke()
        ctx.save(); ctx.translate(-120, -120); ctx.rotate(-0.75)
        for k in range(3):
            yy = -145 + k*22; ctx.move_to(-20, yy)
            for j in range(4):
                x0 = -20 + j*10; ctx.curve_to(x0 + 3, yy - 7, x0 + 7, yy + 7, x0 + 10, yy)
            ctx.stroke()
        ctx.restore()
    if drops:
        for i, (fx, fh) in enumerate(fingers):
            ph = (t*0.9 + i*0.27) % 1
            setc(ctx, (*BLUE_L[:3], 1 - ph))
            dy = -240 - fh + 40 + ph*420
            ctx.move_to(fx + 25, dy - 22); ctx.curve_to(fx + 13, dy, fx + 16, dy + 12, fx + 25, dy + 12)
            ctx.curve_to(fx + 34, dy + 12, fx + 37, dy, fx + 25, dy - 22); ctx.fill()
    ctx.restore()

def bathroom(ctx):
    setc(ctx, hexc('#2C5059')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#335C66'))
    for i in range(-6, 16):
        for j in range(-3, 22):
            if (i + j) % 2 == 0: ctx.rectangle(i*120, j*120, 120, 120); ctx.fill()
    g = cairo.RadialGradient(540, 200, 0, 540, 200, 900); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.22); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(g); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#22383F')); ctx.rectangle(-900, 1700, 2900, 900); ctx.fill()

def tub(ctx, t):
    setc(ctx, BLUE); rrect(ctx, 40, 1290, 1000, 90, 40); ctx.fill()
    setc(ctx, hexc('#FFFFFF', 0.85))
    for i in range(9):
        bx = 90 + i*110 + 10*math.sin(t*2 + i)
        circle(ctx, bx, 1300 + 8*math.sin(t*3 + i*1.3), 34 + (i % 3)*8); ctx.fill()
    setc(ctx, hexc('#EDEAE3')); rrect(ctx, 20, 1340, 1040, 380, 90); ctx.fill()
    setc(ctx, hexc('#D6D1C6')); rrect(ctx, 20, 1340, 1040, 40, 20); ctx.fill()
    setc(ctx, hexc('#B9B2A3')); rrect(ctx, 120, 1700, 60, 80, 20); ctx.fill(); rrect(ctx, 900, 1700, 60, 80, 20); ctx.fill()

def stamp_x(ctx, x, y, t, t0, size=220):
    if t < t0: return
    k = back_out((t - t0)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-0.08)
    setc(ctx, RED); ctx.set_line_width(46); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-size/2, -size/2); ctx.line_to(size/2, size/2); ctx.move_to(size/2, -size/2); ctx.line_to(-size/2, size/2); ctx.stroke()
    ctx.restore()

def s1(ctx, t):  # in the bath, looking at pruney hand
    t1 = SC[1]
    cam(ctx, lerp(1.0, 1.12, smooth(t/t1)), 540, 1000, t, 1.5)
    bathroom(ctx)
    tn = T('набухают')
    if t < tn - 0.1:
        person(ctx, 540, 1700, 1.0, HERO, dict(legs=False, ra=(165, 10), la=(20, 10), look=(0.7, -1), brow=0.6, mouth=0.4))
        tub(ctx, t)
        # pruney hand raised (draw over arm end)
        hand(ctx, 695, 955, 0.42, wr=1.0)
        pop_card(ctx, 540, 260, 820, 150, T('морщинятся'), t, 'ПАЛЬЦЫ-ИЗЮМ', hexc('#7A4A8C'), size1=78)
    else:
        cam(ctx, 1.0, 540, 960, t, 2)
        bathroom(ctx)
        hand(ctx, 540, 1420, 1.45, wr=1.0, drops=True, t=t)
        pop_card(ctx, 540, 260, 960, 150, tn, t, 'НАБУХАЮТ ОТ ВОДЫ?', BLUE, size1=62)
        stamp_x(ctx, 540, 260, t, T('нет'), 190)

def basin(ctx, x, y, w):
    setc(ctx, hexc('#8FA3AD')); rrect(ctx, x - w/2, y, w, 200, 60); ctx.fill()
    setc(ctx, BLUE); rrect(ctx, x - w/2 + 20, y - 10, w - 40, 60, 30); ctx.fill()

def s2(ctx, t):  # 1930s doctors: damaged nerve -> smooth fingers
    t0, t1 = SC[1], SC[2]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    setc(ctx, hexc('#3E3A33')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    # sepia "old photo" frame
    setc(ctx, hexc('#E7D8B8')); rrect(ctx, 60, 470, 960, 900, 30); ctx.fill()
    setc(ctx, hexc('#D2BF98')); rrect(ctx, 90, 500, 900, 840, 20); ctx.fill()
    tp = T('повреждён')
    hand(ctx, 300, 1180, 0.78, wr=1.0)
    hand(ctx, 780, 1180, 0.78, wr=0.0 if t > tp else 1.0)
    basin(ctx, 300, 1160, 380); basin(ctx, 780, 1160, 380)
    if t > tp:
        # nerve with a break on the right hand
        a = smooth((t - tp)/0.4)
        setc(ctx, (*YELLOW[:3], a)); ctx.set_line_width(12); ctx.set_dash([20, 14])
        ctx.move_to(780, 1170); ctx.line_to(780, 1010); ctx.stroke(); ctx.set_dash([])
        stamp_x(ctx, 780, 1040, t, tp + 0.2, 70)
    tg = T('гладкими')
    if t > T('нерв') + 0.4:
        pop_card(ctx, 760, 1300 + 120, 440, 90, T('нерв') + 0.4, t, 'НЕРВ ПОВРЕЖДЁН', RED, size1=36)
        pop_card(ctx, 300, 1300 + 120, 300, 90, T('нерв') + 0.4, t, 'ЗДОРОВ', GREEN, size1=40)
    if t > tg:
        pop_card(ctx, 780, 420, 380, 110, tg, t, 'ГЛАДКИЕ!', hexc('#2F5AA8'), size1=60)
    pop_card(ctx, 330, 300, 520, 140, T('тридцатых'), t, '1930-Е', hexc('#7A5A2A'), size1=84)

def s3(ctx, t):  # nervous system turns wrinkles on
    t0, t1 = SC[2], SC[3]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#2B2440', '#4A3A5C')
    brain(ctx, 540, 560, 0.75, t, look=(0, 1), mood='smug' if t > T('включает') else 'calm')
    hand(ctx, 540, 1450, 0.95, wr=smooth((t - T('включает') - 0.5)/0.8))
    # nerve line brain -> hand, with travelling pulse
    ctx.set_line_width(14); setc(ctx, hexc('#F4BE3C', 0.45)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    pts = [(560, 760), (700, 860), (400, 960), (560, 1060)]
    ctx.move_to(*pts[0]); ctx.curve_to(*pts[1], *pts[2], *pts[3]); ctx.stroke()
    if t > T('включает') - 0.2:
        for k in range(3):
            u = ((t*1.4) + k/3) % 1
            bx = (1-u)**3*pts[0][0] + 3*(1-u)**2*u*pts[1][0] + 3*(1-u)*u**2*pts[2][0] + u**3*pts[3][0]
            by = (1-u)**3*pts[0][1] + 3*(1-u)**2*u*pts[1][1] + 3*(1-u)*u**2*pts[2][1] + u**3*pts[3][1]
            setc(ctx, YELLOW); circle(ctx, bx, by, 18); ctx.fill()
    pop_card(ctx, 540, 190, 860, 140, T('нервная'), t, 'НЕРВНАЯ СИСТЕМА', hexc('#2F5AA8'), size1=64)

def s4(ctx, t):  # inside the fingertip: vessels shrink, skin folds
    t0, t1 = SC[3], SC[4]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    setc(ctx, hexc('#2B2440')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    sq = smooth((t - T('сжимаются'))/0.6)
    fold = smooth((t - T('стягиваются'))/0.7)
    # big fingertip cross-section
    cx, cy = 540, 980
    ctx.save()
    ctx.new_path()
    N = 60; R = 380
    for i in range(N + 1):
        a = math.pi + i/N*math.pi
        r = R - fold*22*(0.5 + 0.5*math.cos(i*0.9*math.pi))  # wavy top
        ctx.line_to(cx + math.cos(a)*r, cy + math.sin(a)*r)
    ctx.line_to(cx + R, cy + 520); ctx.line_to(cx - R, cy + 520); ctx.close_path()
    setc(ctx, SKIN); ctx.fill_preserve(); ctx.clip()
    setc(ctx, SKIN_D); ctx.rectangle(0, cy + 60, W, 600); ctx.fill()
    # vessels
    for i, (vx, vy) in enumerate(((-200, -40), (0, -150), (200, -40), (-100, 140), (110, 140))):
        rr = lerp(46, 18, sq)
        setc(ctx, hexc('#B3363A')); ellipse(ctx, cx + vx, cy + vy, rr*1.8, rr); ctx.fill()
    ctx.restore()
    if t > T('сжимаются'):
        for vx, vy in ((-200, -40), (200, -40)):
            for sd in (-1, 1):
                a = smooth((t - T('сжимаются'))/0.4)
                ctx.save(); ctx.translate(cx + vx + sd*140, cy + vy); ctx.scale(sd, 1)
                setc(ctx, (*YELLOW[:3], a)); ctx.move_to(0, -26); ctx.line_to(-40, 0); ctx.line_to(0, 26); ctx.close_path(); ctx.fill()
                ctx.restore()
    pop_card(ctx, 540, 260, 860, 210, T('сосуды'), t, 'СОСУДЫ', RED, 'СЖИМАЮТСЯ', hexc('#222222'), size1=72, size2=72)

def tire(ctx, x, y, r, ang):
    setc(ctx, hexc('#1E1E22')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#9A9AA3')); circle(ctx, x, y, r*0.5); ctx.fill()
    setc(ctx, hexc('#5A5A63')); circle(ctx, x, y, r*0.2); ctx.fill()
    setc(ctx, hexc('#3A3A44')); ctx.set_line_width(16)
    for i in range(18):
        a = ang + i*2*math.pi/18
        ctx.move_to(x + math.cos(a)*r*0.8, y + math.sin(a)*r*0.8); ctx.line_to(x + math.cos(a + 0.12)*r*0.99, y + math.sin(a + 0.12)*r*0.99); ctx.stroke()

def s5(ctx, t):  # why? like tyre tread
    t0, t1 = SC[4], SC[5]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#33405A', '#1E2638')
    tp = T('Похоже')
    if t < tp - 0.05:
        person(ctx, 540, 1800, 1.0, HERO, dict(la=(150, 60), ra=(15, -10), look=(0.5, -1), brow=0.7, mouth=0.3))
        pop_card(ctx, 540, 300, 500, 170, T('Зачем'), t, 'ЗАЧЕМ?', RED, size1=96)
        return
    # wet road
    setc(ctx, hexc('#2A2A30')); ctx.rectangle(-900, 1300, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#4A6A8A', 0.6)); ctx.rectangle(-900, 1300, 2900, 30); ctx.fill()
    tire(ctx, 300, 1050, 250, t*4)
    # spray from grooves
    if t > T('канавкам'):
        for i in range(14):
            ph = (t*1.6 + i/14) % 1
            setc(ctx, (*BLUE_L[:3], 1 - ph)); circle(ctx, 60 - ph*260 + (i % 3)*20, 1270 - ph*300 + (i % 4)*30, 12 - 6*ph); ctx.fill()
    # equals sign and wrinkled finger
    mtext(ctx, '=', 640, 1100, 160, hexc('#FAF7F0'))
    hand(ctx, 870, 1340, 0.85, wr=1.0)
    pop_card(ctx, 540, 260, 820, 150, T('протектор'), t, 'КАК ПРОТЕКТОР', YELLOW, size1=72, bg=hexc('#222228'))

def bowl(ctx, x, y):
    setc(ctx, hexc('#D9483B')); ctx.new_path(); ctx.arc(x, y, 150, 0, math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B23A30')); ellipse(ctx, x, y, 150, 30); ctx.fill()

MCOL = [hexc('#4FA36B'), hexc('#F4BE3C'), hexc('#7FC4F0'), hexc('#E88CA0'), hexc('#FAF7F0'), hexc('#9B7FD0')]
def s6(ctx, t):  # marble experiment
    t0, t1 = SC[5], SC[6]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    room(ctx, wall='#3B4A3E', floor='#2A3530')
    tf = T('морщинистыми')
    fast = t > tf
    person(ctx, 540, 1700, 0.95, SCI if not fast else HERO, dict(la=(120, -40), ra=(120, -40), look=(0, 1), brow=0.3, smile=0.6 if fast else 0.0))
    # table
    setc(ctx, hexc('#7A5236')); rrect(ctx, -100, 1250, 1280, 60, 10); ctx.fill()
    setc(ctx, hexc('#5E3F29')); ctx.rectangle(-100, 1310, 1280, 600); ctx.fill()
    bowl(ctx, 220, 1250); bowl(ctx, 860, 1250)
    period = 0.45 if fast else 0.9
    base = t0 if not fast else tf
    n = int((t - base)/period); u = ((t - base) % period)/period
    for k in range(6):
        if k < n % 7:
            setc(ctx, MCOL[k]); circle(ctx, 800 + (k % 3)*45, 1215 - (k//3)*30, 26); ctx.fill()
        elif k > n % 7:
            setc(ctx, MCOL[k]); circle(ctx, 160 + (k % 3)*45, 1215 - (k//3)*30, 26); ctx.fill()
    k = n % 7
    if k < 6:
        mx = lerp(220, 860, u); my = 1200 - math.sin(u*math.pi)*360
        setc(ctx, MCOL[k]); circle(ctx, mx, my, 26); ctx.fill()
    # stopwatch
    ctx.save(); ctx.translate(900, 560)
    setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 100); ctx.fill(); rrect(ctx, -20, -140, 40, 40, 8); ctx.fill()
    setc(ctx, RED if not fast else GREEN); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a = (t - base)*(2.5 if fast else 1.2)
    ctx.move_to(0, 0); ctx.line_to(math.sin(a)*72, -math.cos(a)*72); ctx.stroke()
    ctx.restore()
    pop_card(ctx, 420, 300, 720, 150, T('Англии'), t, 'ОПЫТ С ШАРИКАМИ', hexc('#2F5AA8'), size1=52)
    if t > T('быстрее'):
        pop_card(ctx, 540, 860, 600, 170, T('быстрее'), t, 'БЫСТРЕЕ!', GREEN, size1=100)

def s7(ctx, t):  # scientists argue
    t0, t1 = SC[6], SC[7]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1)
    room(ctx)
    person(ctx, 270, 1800, 0.78, SCI, dict(ra=(150, 40), look=(1, 0), brow=-0.5, mouth=0.6*talking(t)))
    person(ctx, 810, 1800, 0.78, ENGINEER, dict(la=(150, 40), look=(-1, 0), brow=-0.5, mouth=0.6*talking(t + 0.3)))
    for i, (bx, txt) in enumerate(((270, '?!'), (810, '!?'))):
        ts = t0 + 0.2 + i*0.3
        if t > ts:
            k = back_out((t - ts)/0.3)
            ctx.save(); ctx.translate(bx, 620); ctx.scale(k, k)
            setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 90); ctx.fill()
            mtext(ctx, txt, 0, 30, 90, RED); ctx.restore()
    pop_card(ctx, 540, 280, 760, 150, T('спорят'), t, 'УЧЁНЫЕ СПОРЯТ', hexc('#222222'), size1=66)
    if t > T('красивая'):
        pop_card(ctx, 540, 450, 560, 110, T('красивая'), t, 'НО КРАСИВО', GREEN, size1=56)

def s8(ctx, t):  # back in the bath: did you know?
    t0 = SC[7]
    cam(ctx, lerp(1.0, 1.1, smooth((t - t0)/(DUR - t0))), 540, 1000, t, 1)
    bathroom(ctx)
    person(ctx, 540, 1700, 1.0, HERO, dict(legs=False, ra=(165, 10), la=(20, 10), look=(0, 0), smile=0.9))
    tub(ctx, t)
    hand(ctx, 695, 955, 0.42, wr=1.0)
    pop_card(ctx, 540, 260, 620, 160, T('знал'), t, 'А ТЫ ЗНАЛ?', RED, size1=84)
    tc = T('Пиши')
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 500); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -372, -88, 760, 160, 50); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -100, 760, 160, 50); ctx.fill()
        ctx.move_to(-220, 55); ctx.line_to(-170, 120); ctx.line_to(-140, 55); ctx.close_path(); ctx.fill()
        mtext(ctx, 'ПИШИ В КОММЕНТЫ', 0, 2, 58, hexc('#222222'))
        ctx.restore()

SC = [0.0, T('Ещё') - 0.1, T('Значит') - 0.1, T('По') - 0.1, T('Зачем') - 0.1, T('Англии') - 0.15, T('Учёные') - 0.1,
      [w for w in WORDS if w['text'] == 'А'][-1]['start'] - 0.1]
SCENES = [(SC[0], T('набухают') - 0.1, s1), (T('набухают') - 0.1, SC[1], s1), (SC[1], SC[2], s2), (SC[2], SC[3], s3), (SC[3], SC[4], s4),
          (SC[4], T('Похоже') - 0.05, s5), (T('Похоже') - 0.05, SC[5], s5), (SC[5], SC[6], s6), (SC[6], SC[7], s7), (SC[7], DUR, s8)]
CUTS = [b for (a, b, f) in SCENES[:-1]]

# ---------- captions ----------
FONT_PATH = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
_fc = {}
def font(sz):
    sz = int(sz)
    if sz not in _fc:
        f = ImageFont.truetype(FONT_PATH, sz)
        try: f.set_variation_by_name('ExtraBold')
        except Exception: pass
        _fc[sz] = f
    return _fc[sz]

# group words into caption chunks: max 3 words, break after sentence punctuation
_md = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def _w(txt): return _md.textlength(txt.upper().strip('«»') + ' ', font=font(80))
GROUPS = []
cur = []; cw = 0
for w in WORDS:
    ww = _w(w['text'])
    if cur and (cw + ww > 970 or len(cur) == 3):
        GROUPS.append(cur); cur = []; cw = 0
    cur.append(w); cw += ww
    if w['text'].rstrip('»').endswith(('.', '?', '!', ',', ':')):
        GROUPS.append(cur); cur = []; cw = 0
if cur: GROUPS.append(cur)

def captions(pil, t):
    g = None
    for i, grp in enumerate(GROUPS):
        end = GROUPS[i+1][0]['start'] if i + 1 < len(GROUPS) else grp[-1]['end'] + 0.6
        end = min(end, grp[-1]['end'] + 0.6)
        if grp[0]['start'] - 0.02 <= t < end:
            g = grp; break
    if not g: return
    d = ImageDraw.Draw(pil)
    shown = [w for w in g if w['start'] - 0.02 <= t]
    words = [w['text'].upper().strip('«»') for w in g]
    base = 80
    while True:
        f = font(base)
        widths = [d.textlength(x + ' ', font=f) for x in words]
        if sum(widths) <= 960 or base <= 50: break
        base -= 4
    x = (W - sum(widths))/2; y = 1500
    for w, txt, wd in zip(g, words, widths):
        if w in shown:
            age = t - w['start']
            sc = 1 + 0.12*max(0, 1 - age/0.1)
            col = YELLOW if txt in KEYS or txt.strip('.,?!') in {k.strip('.,?!') for k in KEYS} else (1, 1, 1, 1)
            col = tuple(int(c*255) for c in col[:3])
            ff = font(base*sc)
            tw = d.textlength(txt, font=f); tws = d.textlength(txt, font=ff)
            d.text((x + (tw - tws)/2, y - (sc - 1)*base/2), txt, font=ff, fill=col, stroke_width=10, stroke_fill=(0, 0, 0))
        x += wd

# ---------- frame ----------
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.45*np.clip(((XX - W/2)/(W*0.8))**2 + ((YY - H/2)/(H*0.75))**2, 0, 1))[..., None].astype(np.float32)

def render_scene(fn, t, kick=0.0):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    fn(ctx, t)
    surf.flush()
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)/255
    return arr

def frame(t):
    idx = [i for i, (a, b, f) in enumerate(SCENES) if a <= t < b]
    idx = idx[0] if idx else len(SCENES) - 1
    a, b, fn = SCENES[idx]
    img = render_scene(fn, t)
    # zoom kick right after a cut
    since = t - a
    if idx > 0 and since < 0.25:
        z = 1 + 0.08*(1 - since/0.25)
        pil = Image.fromarray((np.clip(img, 0, 1)*255).astype(np.uint8))
        cw, ch = int(W/z), int(H/z)
        pil = pil.crop(((W - cw)//2, (H - ch)//2, (W - cw)//2 + cw, (H - ch)//2 + ch)).resize((W, H), Image.BILINEAR)
        img = np.asarray(pil).astype(np.float32)/255
    img = img*VIG
    # white flash at cuts
    for c in CUTS:
        d = t - c
        if -0.06 < d < 0.18:
            fl = (1 - abs(d)/0.18) if d > 0 else (1 + d/0.06)
            img = img*(1 - 0.85*fl) + 0.85*fl
    if t < 0.4: img *= smooth(t/0.4)
    if t > DUR - 0.5: img *= 1 - smooth((t - (DUR - 0.5))/0.5)
    pil = Image.fromarray((np.clip(img, 0, 1)*255).astype(np.uint8))
    captions(pil, t)
    return np.asarray(pil)

def render_chunk(i0, i1, path):
    tmp = path.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.rename(tmp, path)

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            Image.fromarray(frame(float(ts))).save(f'still_{float(ts):05.1f}.jpg', quality=88)
    else:
        render_chunk(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
