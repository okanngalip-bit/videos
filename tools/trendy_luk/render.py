"""Тренды: «Почему от лука мы плачем». Фирменный плоский стиль канала."""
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


# ===== «Почему от лука мы плачем» — scenes =====
DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'ЛУКА', 'ПЛАЧЕМ?', 'ХИМИЧЕСКОЕ', 'ОРУЖИЕ.', 'ЯЧЕЙКАМ,', 'НОЖ', 'ФЕРМЕНТ', 'ФЕРМЕНТ,', 'ГАЗ.', 'ГЛАЗ,', 'НЕРВЫ,', 'СЛЁЗЫ,',
        'ЗАЩИЩАЕТСЯ', 'ПОВОРОТ.', 'ЧЕСНОКЕ', 'ЧЕСНОК', 'ВТОРОЙ', 'СЛЕЗОТОЧИВЫЙ', 'ШНОБЕЛЕВСКУЮ', 'ОХЛАДИ', 'МЕНЬШЕ.', 'КОММЕНТАРИЯХ!'}

def WI(sub, n=0):
    st = lambda x: x.lower().strip('.,?!:«»—')
    idx = [i for i, w in enumerate(WORDS) if st(w['text']) == sub.lower()]
    return idx[n]
def PREV(sub, n=0):  # start of the word before `sub`
    return WORDS[WI(sub, n) - 1]['start']

ONION = hexc('#C98A3E'); ONION_D = hexc('#A86A2A'); ONION_L = hexc('#E3B06A'); ONION_IN = hexc('#F3E6C4')
GARLIC = hexc('#EEE7D8'); GARLIC_D = hexc('#CFC4AE')
GAS = hexc('#B9D86A'); BLUE = hexc('#5FA8D3'); BLUE_L = hexc('#9ED3F0')
STEEL = hexc('#C9CED6'); STEEL_D = hexc('#9AA1AC')

def kitchen(ctx):
    setc(ctx, hexc('#3B3350')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#433A5A'))
    for i in range(-6, 16):
        for j in range(-3, 12):
            if (i + j) % 2 == 0: ctx.rectangle(i*110, j*110, 110, 110); ctx.fill()
    g = cairo.RadialGradient(540, 150, 0, 540, 150, 900); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.25); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#F4BE3C')); ctx.move_to(470, 90); ctx.line_to(610, 90); ctx.line_to(575, 20); ctx.line_to(505, 20); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ctx.rectangle(536, -400, 8, 420); ctx.fill()

def counter(ctx, y=1250):
    setc(ctx, hexc('#7A5236')); rrect(ctx, -100, y, 1280, 60, 10); ctx.fill()
    setc(ctx, hexc('#5E3F29')); ctx.rectangle(-100, y + 60, 1280, 900); ctx.fill()

def board(ctx, x, y, w=520):
    setc(ctx, hexc('#D9A55E')); rrect(ctx, x - w/2, y - 30, w, 50, 20); ctx.fill()
    setc(ctx, hexc('#B98545')); rrect(ctx, x - w/2, y + 5, w, 15, 7); ctx.fill()

def onion(ctx, x, y, s, face=None, half=False, t=0.0):
    """whole onion: bulb centre at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if half:
        # cut half: rings visible, flat side towards viewer
        setc(ctx, ONION); ellipse(ctx, 0, 0, 150, 130); ctx.fill()
        for k, r in enumerate((128, 100, 74, 48, 24)):
            setc(ctx, ONION_IN if k % 2 == 0 else hexc('#E7D3A4')); ellipse(ctx, 0, 0, r*1.12, r); ctx.fill()
        ctx.restore(); return
    # roots
    setc(ctx, hexc('#E8D7B0')); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-24, -10, 4, 18, 30):
        ctx.move_to(dx*0.6, 140); ctx.curve_to(dx, 165, dx*1.4, 175, dx*1.5, 190); ctx.stroke()
    # bulb
    setc(ctx, ONION)
    ctx.new_path(); ctx.move_to(0, -230)
    ctx.curve_to(30, -150, 165, -110, 165, 10); ctx.curve_to(165, 110, 90, 150, 0, 150)
    ctx.curve_to(-90, 150, -165, 110, -165, 10); ctx.curve_to(-165, -110, -30, -150, 0, -230); ctx.close_path(); ctx.fill()
    setc(ctx, ONION_D); ctx.set_line_width(7)
    for dx in (-90, -40, 40, 90):
        ctx.move_to(dx*0.15, -200); ctx.curve_to(dx*1.2, -80, dx*1.2, 80, dx*0.5, 145); ctx.stroke()
    setc(ctx, ONION_L); ellipse(ctx, -80, -30, 22, 50); ctx.fill()
    if face:
        lx, ly = face.get('look', (0, 0))
        for ex in (-50, 50):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, 10, 30, 34); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, ex + lx*10, 10 + ly*10, 9); ctx.fill()
        setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(10)
        if face.get('mood') == 'angry':
            for sd in (-1, 1):
                ctx.move_to(sd*80, -40); ctx.line_to(sd*22, -24); ctx.stroke()
            ellipse(ctx, 0, 80, 26, 12); ctx.fill()
        elif face.get('mood') == 'sad':
            ctx.move_to(-28, 90); ctx.curve_to(-10, 70, 10, 70, 28, 90); ctx.stroke()
        else:
            ctx.move_to(-30, 70); ctx.curve_to(-12, 95, 12, 95, 30, 70); ctx.close_path(); ctx.fill()
    ctx.restore()

def garlic(ctx, x, y, s, face=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, GARLIC)
    for dx, r in ((-80, 95), (80, 95), (-30, 115), (30, 115)):
        ellipse(ctx, dx, 20, r*0.8, 130); ctx.fill()
    ctx.new_path(); ctx.move_to(-25, -100); ctx.curve_to(-10, -170, 10, -170, 25, -100); ctx.close_path(); ctx.fill()
    setc(ctx, GARLIC_D); ctx.set_line_width(6)
    for dx in (-55, 0, 55):
        ctx.move_to(dx*0.4, -95); ctx.curve_to(dx, -20, dx, 60, dx*0.6, 145); ctx.stroke()
    if face:
        for ex in (-45, 45):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, 20, 28, 32); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, ex + face.get('look', (0, 0))[0]*9, 20, 9); ctx.fill()
        setc(ctx, hexc('#5a1a1a')); ctx.move_to(-28, 75); ctx.curve_to(-10, 100, 10, 100, 28, 75); ctx.close_path(); ctx.fill()
    ctx.restore()

def knife(ctx, x, y, ang, s=1.0):
    """tip at (x,y); blade extends left-up along angle"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, STEEL); ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(-330, -50); ctx.line_to(-330, 20); ctx.curve_to(-200, 20, -80, 15, 0, 0); ctx.close_path(); ctx.fill()
    setc(ctx, STEEL_D); ctx.rectangle(-330, -50, 330, 12); ctx.new_path()
    setc(ctx, hexc('#2A2A2E')); rrect(ctx, -520, -45, 200, 60, 24); ctx.fill()
    setc(ctx, hexc('#8A8A90')); circle(ctx, -470, -15, 7); ctx.fill(); circle(ctx, -380, -15, 7); ctx.fill()
    ctx.restore()

def tear_drop(ctx, x, y, r, a=1.0):
    setc(ctx, (*BLUE_L[:3], a)); ctx.move_to(x, y - 2.2*r); ctx.curve_to(x - r*1.2, y - 0.2*r, x - r, y + r, x, y + r)
    ctx.curve_to(x + r, y + r, x + r*1.2, y - 0.2*r, x, y - 2.2*r); ctx.fill()

def crying(ctx, x, yhead, s, t, amount=1.0):
    """two streams of falling tears from eyes of a person at scale s with head centre yhead"""
    for sd in (-1, 1):
        for k in range(3):
            ph = (t*1.3 + k/3 + (0.15 if sd > 0 else 0)) % 1
            tear_drop(ctx, x + sd*(70 + ph*30)*s, yhead + (40 + ph*260)*s, 13*s, amount*(1 - ph))

def gas(ctx, x0, y0, x1, y1, t, n=10, a=1.0, spread=60):
    for i in range(n):
        ph = (t*0.6 + i/n) % 1
        px = lerp(x0, x1, ph) + math.sin(t*2 + i*1.7)*spread*ph
        py = lerp(y0, y1, ph) + math.cos(t*1.5 + i)*20
        setc(ctx, (*GAS[:3], a*0.55*math.sin(ph*math.pi))); circle(ctx, px, py, 30 + 50*ph); ctx.fill()

def stamp_x(ctx, x, y, t, t0, size=220):
    if t < t0: return
    k = back_out((t - t0)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-0.08)
    setc(ctx, RED); ctx.set_line_width(size*0.2); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-size/2, -size/2); ctx.line_to(size/2, size/2); ctx.move_to(size/2, -size/2); ctx.line_to(-size/2, size/2); ctx.stroke()
    ctx.restore()

def enzyme(ctx, x, y, r, t, col=GREEN, label=None):
    """pac-man-like enzyme blob that chomps"""
    m = 0.25 + 0.2*abs(math.sin(t*8))
    ctx.save(); ctx.translate(x, y)
    setc(ctx, col); ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, r, m, 2*math.pi - m); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, -r*0.1, -r*0.5, r*0.2); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, -r*0.05, -r*0.5, r*0.09); ctx.fill()
    ctx.restore()
    if label: mtext(ctx, label, x, y + r + 58, 46, hexc('#FAF7F0'))

# --- scene 1: hook, crying over onion
def s1(ctx, t):
    t1 = SC[1]
    cam(ctx, lerp(1.0, 1.1, smooth(t/t1)), 540, 1000, t, 1.5)
    kitchen(ctx); counter(ctx)
    chop = math.sin(t*9)
    person(ctx, 540, 1640, 1.0, HERO, dict(legs=False, ra=(45, 45 + 12*chop), la=(40, -40), look=(0, 0.6), brow=0.9, mouth=0.5))
    counter(ctx)
    board(ctx, 560, 1265)
    onion(ctx, 380, 1180, 0.42)
    onion(ctx, 620, 1235, 0.42, half=True)
    knife(ctx, 740, 1190 - 40*max(0, chop), -0.15, 0.6)
    crying(ctx, 540, 1640 - 680, 1.0, t)
    tc = T('соке'); tz = T('запахе'); th = T('химическое')
    if t < th:
        pop_card(ctx, 540, 250, 700, 160, 0.15, t, 'ПОЧЕМУ?', RED, size1=100)
        pop_card(ctx, 290, 470, 380, 110, tc, t, 'СОК', hexc('#2F5AA8'), size1=60)
        pop_card(ctx, 790, 470, 420, 110, tz, t, 'ЗАПАХ', hexc('#2F5AA8'), size1=60)
        stamp_x(ctx, 290, 470, t, tc + 0.25, 80); stamp_x(ctx, 790, 470, t, tz + 0.25, 80)
    else:
        pop_card(ctx, 540, 300, 880, 230, th, t, 'ХИМИЧЕСКОЕ', hexc('#222222'), 'ОРУЖИЕ', RED, size1=86, size2=86)

# --- scene 2: inside the onion, cells
CELLS = [(c, r) for r in range(5) for c in range(4)]
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    setc(ctx, hexc('#2B2440')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    tk = T('нож'); tmix = T('смешиваются'); tf = T('фермент')
    cut = smooth((t - tk)/0.5)
    mix = smooth((t - tmix)/0.8)
    x0, y0, cw, ch = 140, 560, 200, 170
    rng = random.Random(5)
    for (c, r) in CELLS:
        cx, cy = x0 + c*cw, y0 + r*ch
        broken = cut > 0 and abs((cy - 560) - (cx - 140)*0.85 - 30) < 160*cut + 1 and t > tk
        setc(ctx, hexc('#E7D3A4') if not broken else hexc('#D8BE88'))
        rrect(ctx, cx + 8, cy + 8, cw - 16, ch - 16, 30); ctx.fill()
        setc(ctx, ONION_IN); rrect(ctx, cx + 22, cy + 22, cw - 44, ch - 44, 22); ctx.fill()
        # contents: A (yellow) in even cells, B (green) in odd cells
        kind = (c + r) % 2
        for k in range(3):
            bx = cx + 55 + k*45; by = cy + ch/2 + (10 if k == 1 else -10)
            if broken:
                bx += math.sin(t*3 + k + c)*30*mix; by += math.cos(t*2.5 + k + r)*40*mix
            setc(ctx, YELLOW if kind == 0 else hexc('#6BBF7A')); circle(ctx, bx, by, 17); ctx.fill()
    if t > tk:
        # knife slash across the cells
        u = smooth((t - tk)/0.4)
        knife(ctx, lerp(-200, 1100, u), lerp(420, 1520, u), 0.69, 0.9)
        setc(ctx, (1, 1, 1, 0.8*(1 - smooth((t - tk - 0.4)/0.6)))); ctx.set_line_width(10)
        ctx.move_to(100, 500); ctx.line_to(lerp(100, 1000, u), lerp(500, 1270, u)); ctx.stroke()
    if t > tf:
        k = back_out((t - tf)/0.35)
        ctx.save(); ctx.translate(540, 1000); ctx.scale(k, k); ctx.translate(-540, -1000)
        enzyme(ctx, 540, 1000, 95, t, label=None)
        ctx.restore()
        for i in range(8):
            a = t*3 + i*math.pi/4
            setc(ctx, (*YELLOW[:3], 0.8)); circle(ctx, 540 + math.cos(a)*150, 1000 + math.sin(a)*150, 10); ctx.fill()
    if t < tk:
        pop_card(ctx, 540, 280, 640, 150, t0 + 0.15, t, 'ВСЁ ОТДЕЛЬНО', GREEN, size1=66)
    elif t < tf:
        pop_card(ctx, 540, 280, 760, 150, tk, t, 'НОЖ РВЁТ КЛЕТКИ', RED, size1=62)
    else:
        pop_card(ctx, 540, 280, 600, 150, tf, t, 'ФЕРМЕНТ', hexc('#2E7A45'), size1=80)

def big_eye(ctx, cx, cy, t, irrit=0.0, tears=0.0):
    setc(ctx, SKIN); ctx.rectangle(-900, cy - 700, 2900, 1400); ctx.fill()
    # brow
    setc(ctx, HAIR); ctx.set_line_width(46); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx - 300, cy - 290 + irrit*30); ctx.curve_to(cx - 100, cy - 380, cx + 100, cy - 370, cx + 300, cy - 300 - irrit*20); ctx.stroke()
    squint = 0.35*irrit
    ctx.save()
    ctx.new_path(); ctx.move_to(cx - 330, cy); ctx.curve_to(cx - 150, cy - 230*(1 - squint), cx + 150, cy - 230*(1 - squint), cx + 330, cy)
    ctx.curve_to(cx + 150, cy + 200*(1 - squint), cx - 150, cy + 200*(1 - squint), cx - 330, cy); ctx.close_path()
    red = irrit*0.35
    setc(ctx, (0.98, 0.96 - red, 0.93 - red, 1)); ctx.fill_preserve(); ctx.clip()
    setc(ctx, hexc('#6B4A2E')); circle(ctx, cx, cy, 130); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, cx, cy, 60); ctx.fill()
    setc(ctx, (1, 1, 1, 0.9)); circle(ctx, cx + 40, cy - 45, 22); ctx.fill()
    if irrit > 0:
        setc(ctx, (0.85, 0.2, 0.2, 0.5*irrit)); ctx.set_line_width(5)
        for k in range(6):
            sx = cx - 320 + (k % 3)*30; sy = cy - 40 + k*15
            ctx.move_to(sx, sy); ctx.curve_to(sx + 60, sy - 20, sx + 90, sy + 10, sx + 150, sy - 5); ctx.stroke()
    ctx.restore()
    if tears > 0:
        for k in range(4):
            ph = (t*1.1 + k/4) % 1
            tear_drop(ctx, cx - 260 + k*12, cy + 90 + ph*520, 26, tears*(1 - ph))
        setc(ctx, (*BLUE_L[:3], 0.7*tears)); ctx.set_line_width(14)
        ctx.move_to(cx - 330, cy); ctx.curve_to(cx - 150, cy + 200, cx + 150, cy + 200, cx + 330, cy); ctx.stroke()

# --- scene 3: gas flies to the eye, tears wash it away
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    tg = T('глаз'); tn = T('нервы'); ts = T('слёзы')
    if t < tg - 0.1:
        kitchen(ctx); counter(ctx, 1300)
        board(ctx, 540, 1315, 600)
        onion(ctx, 540, 1230, 0.6, half=True)
        gas(ctx, 540, 1150, 620, 200, t, 12, smooth((t - t0)/0.5))
        pop_card(ctx, 540, 280, 760, 150, T('летучий'), t, 'ЛЕТУЧИЙ ГАЗ', hexc('#4E7A1E'), size1=70)
        return
    setc(ctx, hexc('#2B2440')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    irrit = smooth((t - tn)/0.5); tears = smooth((t - ts)/0.5)
    big_eye(ctx, 540, 900, t, irrit, tears)
    a = 1 - 0.8*smooth((t - ts - 0.6)/1.0)
    gas(ctx, 540, 1500, 560, 850, t, 10, a, 120)
    if t > tn:
        setc(ctx, YELLOW); ctx.set_line_width(14); ctx.set_line_join(cairo.LINE_JOIN_MITER)
        for sd in (-1, 1):
            bx = 540 + sd*420
            ctx.move_to(bx, 560); ctx.line_to(bx + 30*sd, 620); ctx.line_to(bx - 10*sd, 660); ctx.line_to(bx + 30*sd, 730); ctx.stroke()
    if t < ts:
        pop_card(ctx, 540, 280, 700, 150, tn, t, 'НЕРВЫ: ЖЖЁТ!', RED, size1=70)
    else:
        pop_card(ctx, 540, 280, 760, 150, ts, t, 'СЛЁЗЫ СМЫВАЮТ', hexc('#2F5AA8'), size1=66)

def critter(ctx, x, y, s, t, scared=0.0):
    """generic round grey mouse-like animal, feet at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    body = hexc('#8C8C99'); dark = hexc('#6E6E7A')
    setc(ctx, dark); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(130, -60); ctx.curve_to(230, -60, 240, -180, 300, -150); ctx.stroke()
    setc(ctx, body); ellipse(ctx, 0, -130, 150, 130); ctx.fill()
    for ex in (-90, 90):
        setc(ctx, body); circle(ctx, ex, -300, 65); ctx.fill()
        setc(ctx, PINKL); circle(ctx, ex, -300, 38); ctx.fill()
    setc(ctx, body); circle(ctx, 0, -230, 110); ctx.fill()
    for ex in (-40, 40):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -240, 26 + 6*scared, 30 + 8*scared); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex - 6, -235, 8); ctx.fill()
    setc(ctx, PINK); circle(ctx, 0, -185, 18); ctx.fill()
    if scared > 0.5:
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, -150, 18, 22); ctx.fill()
    setc(ctx, dark); rrect(ctx, -90, -30, 60, 34, 16); ctx.fill(); rrect(ctx, 30, -30, 60, 34, 16); ctx.fill()
    ctx.restore()

# --- scene 4: onion defends itself
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#3A4A6A', '#2A3550')
    setc(ctx, hexc('#4A6B3A')); ctx.rectangle(-900, 1280, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#5C7F48')); ellipse(ctx, 540, 1290, 900, 60); ctx.fill()
    th = T('хочет')
    back = smooth((t - th - 0.4)/0.6)
    onion(ctx, 320, 1080, 0.85, face=dict(mood='angry' if t > T('защищается') else 'calm', look=(1, 0)))
    if t > T('защищается'):
        gas(ctx, 420, 1000, 900, 950, t, 10, 1.0, 80)
    critter(ctx, lerp(780, 900, back), 1300, 0.9, t, scared=back)
    if back > 0.3:
        crying(ctx, lerp(780, 900, back), 1300 - 0.9*240, 0.55, t, back)
    pop_card(ctx, 540, 280, 640, 160, T('защищается'), t, 'ЗАЩИТА!', GREEN, size1=96)

# --- scene 5: twist — garlic
def s5(ctx, t):
    t0, t1 = SC[4], SC[5]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#4A2E3A', '#2B2440')
    tc = T('чесноке'); tsl = T('слёз')
    pop_card(ctx, 540, 260, 640, 170, t0 + 0.1, t, 'ПОВОРОТ!', RED, size1=100)
    if t <= tc:
        onion(ctx, 540, 920, 1.1, face=dict(mood='angry', look=(0, 0)))
        crying(ctx, 540, 1060, 0.8, t, 0.0)
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 900); ctx.scale(k, k); ctx.translate(-540, -900)
        garlic(ctx, 540, 900, 1.3, face=dict(look=(0, 0)))
        ctx.restore()
        enzyme(ctx, 280, 1260, 70, t)
        enzyme(ctx, 800, 1260, 70, t + 0.3)
        mtext(ctx, '=', 540, 1300, 120, hexc('#FAF7F0'))
    if t > T('фермент', 1):
        pop_card(ctx, 540, 520, 720, 120, T('фермент', 1), t, 'ТОТ ЖЕ ФЕРМЕНТ', hexc('#2E7A45'), size1=58)
    if t > tsl:
        pop_card(ctx, 540, 700, 560, 120, tsl, t, 'СЛЁЗ НЕТ', hexc('#2F5AA8'), size1=66)

# --- scene 6: 2002, second enzyme, Ig Nobel
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1)
    room(ctx, wall='#2E4A52', floor='#22383F')
    tv = T('второй'); tz = T('Шнобелевскую')
    person(ctx, 270, 1820, 0.78, SCI, dict(ra=(150, 40), look=(1, 0), brow=0.3, smile=0.6 if t > tv else 0.0))
    person(ctx, 810, 1820, 0.78, ENGINEER, dict(la=(150, 40), look=(-1, 0), brow=0.3, smile=0.6 if t > tv else 0.0))
    if t > tv:
        k = back_out((t - tv)/0.35)
        ctx.save(); ctx.translate(540, 820); ctx.scale(k, k); ctx.translate(-540, -820)
        g = cairo.RadialGradient(540, 820, 0, 540, 820, 220); g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.6); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); circle(ctx, 540, 820, 220); ctx.fill()
        enzyme(ctx, 540, 820, 95, t, col=hexc('#9B7FD0'))
        ctx.restore()
        mtext(ctx, '№2', 540, 990, 70, YELLOW)
    if t > T('слезоточивый'):
        gas(ctx, 600, 820, 900, 500, t, 8, 0.9, 60)
    pop_card(ctx, 540, 270, 520, 160, t0 + 0.1, t, '2002', RED, size1=110)
    if t > tz:
        k = back_out((t - tz)/0.35)
        ctx.save(); ctx.translate(540, 560); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -322, -78, 660, 160, 40); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -330, -90, 660, 160, 40); ctx.fill()
        setc(ctx, YELLOW); circle(ctx, -230, -10, 52); ctx.fill()
        setc(ctx, hexc('#D89A1E')); circle(ctx, -230, -10, 34); ctx.fill()
        mtext(ctx, 'ШНОБЕЛЬ', 60, 14, 66, hexc('#222222'))
        ctx.restore()

def fridge(ctx, x, y, open_=1.0):
    setc(ctx, hexc('#E9EEF2')); rrect(ctx, x - 220, y - 700, 440, 700, 40); ctx.fill()
    setc(ctx, hexc('#BFD7E6')); rrect(ctx, x - 190, y - 670, 380, 640, 26); ctx.fill()
    setc(ctx, hexc('#FFFFFF', 0.7)); ctx.rectangle(x - 190, y - 450, 380, 12); ctx.fill(); ctx.rectangle(x - 190, y - 240, 380, 12); ctx.fill()

def snowflake(ctx, x, y, r, a=1.0):
    setc(ctx, (1, 1, 1, a)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        an = k*math.pi/3
        ctx.move_to(x - math.cos(an)*r, y - math.sin(an)*r); ctx.line_to(x + math.cos(an)*r, y + math.sin(an)*r); ctx.stroke()

# --- scene 7: tip — chill the onion
def s7(ctx, t):
    t0, t1 = SC[6], SC[7]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    kitchen(ctx); counter(ctx, 1330)
    tm = T('меньше')
    if t < T('газа'):
        fridge(ctx, 540, 1330)
        onion(ctx, 540, 1010, 0.6, face=dict(look=(0, 0)))
        for i in range(10):
            ph = (t*0.4 + i/10) % 1
            snowflake(ctx, 380 + (i*67) % 320, 680 + ph*600, 16, 0.8)
        pop_card(ctx, 540, 280, 640, 160, T('Совет'), t, 'СОВЕТ', YELLOW, size1=96, bg=hexc('#222228'))
    else:
        person(ctx, 540, 1720, 1.0, HERO, dict(legs=False, ra=(45, 45), la=(40, -40), look=(0, 0.6), smile=0.8))
        counter(ctx, 1330)
        board(ctx, 560, 1345)
        onion(ctx, 600, 1300, 0.42, half=True)
        snowflake(ctx, 780, 1200, 30, 0.9); snowflake(ctx, 420, 1230, 22, 0.9)
        gas(ctx, 600, 1260, 640, 1150, t, 4, 0.6 - 0.4*smooth((t - tm)/0.5), 20)
        pop_card(ctx, 540, 280, 720, 160, T('газа'), t, 'ГАЗА МЕНЬШЕ', GREEN, size1=76)

# --- scene 8: outro
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(DUR - t0))), 540, 1000, t, 1)
    kitchen(ctx); counter(ctx)
    person(ctx, 540, 1640, 1.0, HERO, dict(legs=False, ra=(45, 45), la=(40, -40), look=(0, 0), smile=0.9))
    counter(ctx)
    crying(ctx, 540, 1640 - 680, 1.0, t, 0.6)
    board(ctx, 560, 1265)
    onion(ctx, 400, 1180, 0.42, face=dict(look=(1, -0.5)))
    pop_card(ctx, 540, 260, 760, 160, T('плачешь'), t, 'А ТЫ ПЛАЧЕШЬ?', RED, size1=74)
    tc = T('Пиши')
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 480); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -372, -88, 760, 160, 50); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -100, 760, 160, 50); ctx.fill()
        ctx.move_to(-220, 55); ctx.line_to(-170, 120); ctx.line_to(-140, 55); ctx.close_path(); ctx.fill()
        mtext(ctx, 'ПИШИ В КОММЕНТЫ', 0, 2, 58, hexc('#222222'))
        ctx.restore()

SC = [0.0, T('Пока') - 0.1, T('За') - 0.1, T('Так') - 0.1, PREV('теперь') - 0.1, T('две') - 0.15, T('Совет') - 0.1, PREV('ты') - 0.1]
SCENES = [(SC[0], SC[1], s1), (SC[1], SC[2], s2), (SC[2], T('глаз') - 0.1, s3), (T('глаз') - 0.1, SC[3], s3), (SC[3], SC[4], s4),
          (SC[4], SC[5], s5), (SC[5], SC[6], s6), (SC[6], T('газа') - 0.05, s7), (T('газа') - 0.05, SC[7], s7), (SC[7], DUR, s8)]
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
