"""Тренды: «Почему хрустят пальцы». Фирменный плоский стиль канала."""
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


def WI(sub, n=0):
    st = lambda x: x.lower().strip('.,?!:«»—')
    idx = [i for i, w in enumerate(WORDS) if st(w['text']) == sub.lower()]
    return idx[n]
def PREV(sub, n=0, k=1):
    return WORDS[WI(sub, n) - k]['start']
# ===== scenes =====

_pop_card_orig = pop_card
def _fit(txt, size, maxw):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10); c = cairo.Context(surf)
    c.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    while size > 30:
        c.set_font_size(size)
        if c.text_extents(txt).x_advance <= maxw: break
        size -= 2
    return size
def pop_card(ctx, cx, cy, w, h, t_in, t, line1, col1, line2=None, col2=RED, size1=70, size2=60, bg=hexc('#FAF7F0')):
    size1 = _fit(line1, size1, w - 80)
    if line2: size2 = _fit(line2, size2, w - 80)
    return _pop_card_orig(ctx, cx, cy, w, h, t_in, t, line1, col1, line2, col2, size1, size2, bg)

DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'ХРУСЬ', 'ХРУСЬ.', 'ПАЛЬЦЕ?', 'КАПСУЛА', 'ЖИДКОСТЬЮ,', 'ГАЗ,', 'ГАЗИРОВКЕ.', 'РАСХОДЯТСЯ,', 'ДАВЛЕНИЕ',
        'ПУЗЫРЬ.', '2015-М', 'ТОМОГРАФЕ', 'СПОР,', 'ЩЁЛКАЕТ,', 'ДВАДЦАТЬ.', 'ВРЕДНО', 'УНГЕР', 'ШЕСТИДЕСЯТИ',
        'ЛЕВОЙ', 'ПРАВУЮ', 'АРТРИТА', 'НЕТ', 'ШНОБЕЛЕВСКУЮ', 'ПРЕМИЮ.', 'ХРУСТИШЬ', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
BONE = hexc('#F1E6CF'); BONE2 = hexc('#D9C9A8'); FLUID = hexc('#7FC4F0'); DOC = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))

def popin(t, t0): return back_out((t - t0)/0.3) if t >= t0 else 0.0

def burst(ctx, x, y, s, t_in, t, txt, col=YELLOW, dur=1.0, size=100):
    if t < t_in or t > t_in + dur: return
    k = back_out((t - t_in)/0.25); fade = 1 - smooth((t - t_in - dur + 0.2)/0.2)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(-0.1)
    n = 12
    for off, cc in (((12, 16), (0, 0, 0, 0.25*fade)), ((0, 0), col[:3] + (fade,))):
        setc(ctx, cc); ctx.new_path()
        for i in range(2*n):
            r = 220 if i % 2 == 0 else 150; a = i*math.pi/n
            ctx.line_to(off[0] + r*math.cos(a), off[1] + r*math.sin(a))
        ctx.close_path(); ctx.fill()
    sz = _fit(txt, size, 330)
    mtext(ctx, txt, 0, sz*0.36, sz, hexc('#222222')[:3] + (fade,))
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, col, w=22, a=1.0):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, col[:3] + (a,)); ctx.set_line_width(w)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x1 + math.cos(ang)*w, y1 + math.sin(ang)*w)
    ctx.line_to(x1 + math.cos(ang + 2.5)*w*2.2, y1 + math.sin(ang + 2.5)*w*2.2)
    ctx.line_to(x1 + math.cos(ang - 2.5)*w*2.2, y1 + math.sin(ang - 2.5)*w*2.2); ctx.close_path(); ctx.fill()

def bg_lab(ctx, top='#3B3350', bot='#2A2438'):
    sky(ctx, top, bot, -400, 2400)
    setc(ctx, (1, 1, 1, 0.04))
    for i in range(-4, 14):
        circle(ctx, 100 + (i % 4)*300, i*170, 60); ctx.fill()

def joint(ctx, cx, cy, s, gap, bubble=0.0, dots=0.0, t=0.0, fluid=1.0):
    """vertical finger joint: two bones, capsule, fluid, gas dots, bubble"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    g = gap/2
    # finger skin
    setc(ctx, SKIN); rrect(ctx, -230, -760 - g, 460, 1520 + gap, 200); ctx.fill()
    setc(ctx, hexc('#D99E78')); rrect(ctx, -230, -12, 460, 24, 12); ctx.fill()
    # capsule
    setc(ctx, (0.93, 0.55, 0.63, 0.55)); ellipse(ctx, 0, 0, 205, 150 + g*0.9); ctx.fill()
    # fluid
    setc(ctx, FLUID[:3] + (0.85*fluid,)); ellipse(ctx, 0, 0, 170, 95 + g*0.9); ctx.fill()
    # bones
    for sgn in (-1, 1):
        y0 = sgn*(g + 40)
        setc(ctx, BONE)
        ctx.save(); ctx.translate(0, y0)
        if sgn < 0:
            rrect(ctx, -90, -700, 180, 700, 60); ctx.fill()
            ellipse(ctx, 0, -20, 135, 70); ctx.fill()
            setc(ctx, BONE2); ellipse(ctx, 0, -10, 120, 30); ctx.fill()
            setc(ctx, BONE); ellipse(ctx, 0, -30, 125, 40); ctx.fill()
        else:
            rrect(ctx, -90, 0, 180, 700, 60); ctx.fill()
            ellipse(ctx, 0, 20, 135, 70); ctx.fill()
            setc(ctx, BONE2); ellipse(ctx, 0, 10, 120, 30); ctx.fill()
            setc(ctx, BONE); ellipse(ctx, 0, 30, 125, 40); ctx.fill()
        ctx.restore()
    # dissolved gas dots
    if dots > 0:
        rr = random.Random(5)
        for i in range(26):
            px = rr.uniform(-150, 150); py = rr.uniform(-1, 1)*(70 + g*0.8)
            if (px/165)**2 + (py/(90 + g*0.9))**2 > 1: continue
            pull = bubble
            px = lerp(px, 0, pull); py = lerp(py, 0, pull)
            px += math.sin(t*3 + i)*6; py += math.cos(t*2.5 + i*1.3)*6
            setc(ctx, (1, 1, 1, 0.9*dots*(1 - pull))); circle(ctx, px, py, rr.uniform(6, 12)); ctx.fill()
    if bubble > 0:
        r = 15 + min(70 + g*0.6, 200)*bubble
        setc(ctx, (1, 1, 1, 0.92)); circle(ctx, 0, 0, r); ctx.fill()
        setc(ctx, FLUID[:3] + (0.5,)); circle(ctx, r*0.3, r*0.25, r*0.55); ctx.fill()
        setc(ctx, (1, 1, 1, 1)); circle(ctx, -r*0.35, -r*0.35, r*0.18); ctx.fill()
    ctx.restore()

def label(ctx, x, y, txt, col, t_in, t, size=48, tx=None, ty=None):
    if t < t_in: return
    k = popin(t, t_in)
    sz = size
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(sz)
    w = ctx.text_extents(txt).x_advance + 60
    if tx is not None:
        setc(ctx, WHITE[:3] + (0.9,)); ctx.set_line_width(8); ctx.move_to(x, y); ctx.line_to(lerp(x, tx, k), lerp(y, ty, k)); ctx.stroke()
        setc(ctx, WHITE); circle(ctx, tx, ty, 12*k); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, WHITE); rrect(ctx, -w/2, -sz*0.9, w, sz*1.6, 26); ctx.fill()
    mtext(ctx, txt, 0, sz*0.36, sz, col)
    ctx.restore()

def hands_crack(ctx, x, y, s, t, crack):
    """two fists with interlocked fingers, pushed forward (seen from front)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sq = 1 - 0.06*crack
    ctx.scale(1, sq)
    setc(ctx, SKIN)
    rrect(ctx, -300, -110, 600, 220, 100); ctx.fill()
    setc(ctx, hexc('#D99E78')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(-3, 4):
        ctx.move_to(k*70, -90); ctx.line_to(k*70, 20); ctx.stroke()
    # knuckle highlights
    setc(ctx, hexc('#F0C4A2'))
    for k in range(-3, 4):
        circle(ctx, k*70 + 35, -70, 20); ctx.fill()
    ctx.restore()

def gauge(ctx, x, y, r, val, t):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 12, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    ctx.set_line_width(r*0.16)
    for a0, a1, c in ((0.75, 1.25, RED), (1.25, 1.75, YELLOW), (1.75, 2.25, GREEN)):
        setc(ctx, c); ctx.new_path(); ctx.arc(x, y, r*0.72, a0*math.pi, a1*math.pi); ctx.stroke()
    a = lerp(0.8, 2.2, val)*math.pi
    setc(ctx, hexc('#222222')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.65, y + math.sin(a)*r*0.65); ctx.stroke()
    circle(ctx, x, y, 16); ctx.fill()

def soda(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (1, 1, 1, 0.35)); ctx.move_to(-80, -160); ctx.line_to(80, -160); ctx.line_to(60, 160); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
    setc(ctx, ORANGE); ctx.move_to(-72, -110); ctx.line_to(72, -110); ctx.line_to(58, 150); ctx.line_to(-58, 150); ctx.close_path(); ctx.fill()
    rr = random.Random(2)
    for i in range(12):
        bx = rr.uniform(-45, 45); by = 140 - ((t*120 + rr.uniform(0, 250)) % 250)
        setc(ctx, (1, 1, 1, 0.85)); circle(ctx, bx, by, rr.uniform(5, 10)); ctx.fill()
    ctx.restore()

def mri(ctx, x, y, s, t, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -330, -300, 680, 640, 120); ctx.fill()
    setc(ctx, hexc('#E9E6DE')); rrect(ctx, -340, -320, 680, 640, 120); ctx.fill()
    setc(ctx, hexc('#5E7F9C')); rrect(ctx, -340, 180, 680, 40, 10); ctx.fill()
    setc(ctx, hexc('#2A2540')); circle(ctx, 0, -40, 190); ctx.fill()
    if glow > 0:
        g = cairo.RadialGradient(0, -40, 0, 0, -40, 190)
        g.add_color_stop_rgba(0, 0.5, 0.77, 0.94, 0.6*glow); g.add_color_stop_rgba(1, 0.5, 0.77, 0.94, 0)
        ctx.set_source(g); circle(ctx, 0, -40, 190); ctx.fill()
    setc(ctx, GREEN); circle(ctx, 250, -250, 16); ctx.fill()
    setc(ctx, YELLOW if int(t*3) % 2 else hexc('#8A7A40')); circle(ctx, 200, -250, 16); ctx.fill()
    ctx.restore()

def screen(ctx, x, y, w, h, t, cav):
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, x - w/2 + 10, y - h/2 + 14, w, h, 30); ctx.fill()
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, x - w/2, y - h/2, w, h, 30); ctx.fill()
    setc(ctx, hexc('#111418')); rrect(ctx, x - w/2 + 24, y - h/2 + 24, w - 48, h - 48, 18); ctx.fill()
    # grayscale bones
    setc(ctx, hexc('#9AA0A8'))
    rrect(ctx, x - 50, y - h/2 + 40, 100, h/2 - 70 - cav*20, 40); ctx.fill()
    rrect(ctx, x - 50, y + 30 + cav*20, 100, h/2 - 70, 40); ctx.fill()
    if cav > 0:
        setc(ctx, (1, 1, 1, cav)); ellipse(ctx, x, y, 34*cav + 6, 20*cav + 4); ctx.fill()
        g = cairo.RadialGradient(x, y, 0, x, y, 120); g.add_color_stop_rgba(0, 1, 1, 1, 0.4*cav); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.set_source(g); circle(ctx, x, y, 120); ctx.fill()
    if int(t*2) % 2: setc(ctx, RED); circle(ctx, x + w/2 - 60, y - h/2 + 60, 10); ctx.fill()

def clock(ctx, x, y, r, frac):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 12, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, YELLOW); ctx.move_to(x, y); ctx.arc(x, y, r*0.86, -math.pi/2, -math.pi/2 + 2*math.pi*frac); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#222222')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a = -math.pi/2 + 2*math.pi*frac
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.75, y + math.sin(a)*r*0.75); ctx.stroke()
    circle(ctx, x, y, 14); ctx.fill()

def check(ctx, x, y, s, k, col=GREEN):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, col); circle(ctx, 0, 0, 60); ctx.fill()
    setc(ctx, WHITE); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-26, 2); ctx.line_to(-6, 24); ctx.line_to(30, -22); ctx.stroke()
    ctx.restore()

def trophy(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    g = cairo.RadialGradient(0, -40, 0, 0, -40, 330); g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.5); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
    ctx.set_source(g); circle(ctx, 0, -40, 330); ctx.fill()
    setc(ctx, YELLOW); ctx.set_line_width(26)
    ctx.new_path(); ctx.arc(-120, -90, 60, 0.5*math.pi, 1.5*math.pi); ctx.stroke()
    ctx.new_path(); ctx.arc(120, -90, 60, -0.5*math.pi, 0.5*math.pi); ctx.stroke()
    ctx.new_path(); ctx.move_to(-130, -170); ctx.line_to(130, -170); ctx.curve_to(130, 0, 60, 40, 0, 40); ctx.curve_to(-60, 40, -130, 0, -130, -170); ctx.close_path(); ctx.fill()
    rrect(ctx, -25, 30, 50, 80, 10); ctx.fill()
    setc(ctx, hexc('#B5654A')); rrect(ctx, -110, 100, 220, 60, 16); ctx.fill()
    setc(ctx, hexc('#F7D774')); ellipse(ctx, -50, -110, 22, 45); ctx.fill()
    ctx.restore()

def hand_icon(ctx, x, y, s, col_skin=SKIN, mirror=False):
    """open palm, fingers up (front view)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if mirror else s, s)
    setc(ctx, col_skin)
    rrect(ctx, -110, -40, 220, 230, 80); ctx.fill()
    for i, (fx, fl) in enumerate(((-82, 150), (-28, 190), (28, 200), (82, 170))):
        rrect(ctx, fx - 24, -40 - fl, 48, fl + 40, 24); ctx.fill()
    ctx.save(); ctx.translate(-110, 60); ctx.rotate(-0.7); rrect(ctx, -24, -130, 48, 150, 24); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#D99E78')); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for fx, fl in ((-82, 150), (-28, 190), (28, 200), (82, 170)):
        for f in (0.33, 0.66):
            ctx.move_to(fx - 14, -40 - fl*f); ctx.line_to(fx + 14, -40 - fl*f); ctx.stroke()
    ctx.restore()

# --- S1: hook — cracking knuckles
def s1(ctx, t):
    t1 = SC[1]; tq = T('пальце?')
    cam(ctx, lerp(1.0, 1.08, smooth(t/t1)), 540, 1000, t, 2 + 16*max(0, 1 - abs(t - 0.15)/0.25))
    room(ctx)
    person(ctx, 540, 1900, 1.15, HERO, dict(legs=False, look=(0, 0.3), smile=0.5 if t < 2 else 0, mouth=0.6 if t >= 2 else 0,
                                            brow=0.0 if t < 2 else 0.7, la=(0, 130), ra=(0, 130)))
    hands_crack(ctx, 540, 1370, 0.85, t, max(0, 1 - abs(t - 0.15)/0.2))
    burst(ctx, 780, 620, 0.9, 0.08, t, 'ХРУСЬ!', dur=1.3)
    if t > tq:
        pop_card(ctx, 540, 260, 820, 150, tq, t, 'ЧТО ВНУТРИ?', RED, size1=72)

# --- S2: joint anatomy, gas like soda
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx)
    tg = T('газ,'); ts = T('газировке.')
    joint(ctx, 400, 860, 0.85, 20, dots=smooth((t - tg)/0.4), t=t)
    label(ctx, 820, 560, 'КОСТОЧКА', hexc('#333333'), T('косточками') , t, 44, tx=440, ty=600)
    label(ctx, 820, 1180, 'КАПСУЛА', hexc('#C96A80'), T('капсула'), t, 44, tx=560, ty=930)
    label(ctx, 820, 1000, 'ЖИДКОСТЬ', hexc('#2E7DB0'), T('жидкостью,'), t, 44, tx=490, ty=880)
    if t > tg:
        label(ctx, 300, 300, 'ГАЗ', hexc('#2F7A4A'), tg, t, 60)
    if t > ts:
        k = popin(t, ts)
        ctx.save(); ctx.translate(860, 360); ctx.scale(k, k); soda(ctx, 0, 0, 0.9, t); ctx.restore()

# --- S3: pull -> pressure drop -> bubble -> crack
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]
    tr = T('расходятся,'); td = T('давление'); tb = T('собирается'); tc = T('Хрусь.')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 2 + 18*max(0, 1 - abs(t - tc - 0.05)/0.25))
    bg_lab(ctx)
    gap = 20 + 90*smooth((t - tr)/0.8)
    bub = smooth((t - tb)/0.5)*0.6 + 0.4*smooth((t - tc)/0.12)
    joint(ctx, 420, 880, 0.78, gap, bubble=bub, dots=1.0, t=t)
    a = smooth((t - t0)/0.4)
    arrow(ctx, 130, 720, 130, 520, YELLOW, 20, a); arrow(ctx, 130, 1040, 130, 1240, YELLOW, 20, a)
    if t > td:
        k = popin(t, td)
        ctx.save(); ctx.translate(870, 640); ctx.scale(k, k)
        gauge(ctx, 0, 0, 150, 1 - smooth((t - td - 0.2)/0.8), t)
        ctx.restore()
        if t > td + 0.3: mtext(ctx, 'ДАВЛЕНИЕ ↓', 870, 870, 46, WHITE)
    burst(ctx, 820, 1160, 0.85, tc, t, 'ХРУСЬ!', dur=1.2)
    pop_card(ctx, 540, 200, 760, 140, t0 + 0.1, t, 'ТЯНЕШЬ ПАЛЕЦ', hexc('#B5654A'), size1=64)

# --- S4: MRI 2015, Canada
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]; tm = T('томографе'); th = T('хрустом')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#2F4A5A', '#1F3040')
    mri(ctx, 330, 1060, 0.75, t, glow=smooth((t - tm)/0.4))
    person(ctx, 820, 1700, 0.62, SCI, dict(look=(-0.6, 0.2), smile=0.4, la=(20, 25), ra=(110, 60)))
    screen(ctx, 540, 520, 520, 380, t, smooth((t - th)/0.3))
    if t > t0 + 0.1:
        pop_card(ctx, 540, 140, 640, 130, t0 + 0.1, t, '2015 · КАНАДА', RED, size1=62)
    if t > th:
        label(ctx, 300, 820, 'ПУЗЫРЬ!', hexc('#2E7DB0'), th, t, 46, tx=520, ty=560)

# --- S5: the debate
def s5(ctx, t):
    t0, t1 = SC[4], SC[5]; tq = T('щёлкает,')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx)
    k1 = popin(t, t0 + 0.1); k2 = popin(t, t0 + 0.4)
    # left: bubble appears
    if k1 <= 0: k1 = 1e-3
    ctx.save(); ctx.translate(270, 900); ctx.scale(k1, k1)
    setc(ctx, FLUID[:3] + (0.6,)); circle(ctx, 0, 0, 165); ctx.fill()
    r = 40 + 60*abs(math.sin(t*2.5))
    setc(ctx, (1, 1, 1, 0.95)); circle(ctx, 0, 0, r); ctx.fill()
    ctx.restore()
    if t >= t0 + 0.1: mtext(ctx, 'ПОЯВИЛСЯ?', 270, 1180, 50, WHITE)
    # right: bubble pops
    k2v = k2
    if k2 <= 0: k2 = 1e-3
    ctx.save(); ctx.translate(810, 900); ctx.scale(k2, k2)
    setc(ctx, FLUID[:3] + (0.6,)); circle(ctx, 0, 0, 165); ctx.fill()
    ph = (t*1.2) % 1
    setc(ctx, (1, 1, 1, 0.95))
    if ph < 0.6: circle(ctx, 0, 0, 95*(1 - ph/0.6*0.3)); ctx.fill()
    else:
        for i in range(8):
            a = i*math.pi/4; d = 60 + 200*(ph - 0.6)
            circle(ctx, math.cos(a)*d, math.sin(a)*d, 16); ctx.fill()
    ctx.restore()
    if k2v > 0: mtext(ctx, 'ЛОПНУЛ?', 810, 1180, 50, WHITE)
    if t >= t0 + 0.1:
        mtext(ctx, 'ИЛИ', 540, 920, 54, YELLOW)
    pop_card(ctx, 540, 380, 760, 150, t0 + 0.1, t, 'СПОР ИДЁТ', RED, size1=72)
    if t > tq:
        k = popin(t, tq)
        ctx.save(); ctx.translate(540, 640); ctx.scale(k, k); mtext(ctx, '???', 0, 0, 110, YELLOW); ctx.restore()

# --- S6: 20 minutes to re-crack
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]; tp = T('Поэтому'); t20 = T('двадцать.')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx)
    shrink = smooth((t - t0)/(t1 - t0 - 0.3))
    joint(ctx, 340, 900, 0.72, 40, bubble=1 - shrink, dots=0.0, t=t)
    rr = random.Random(9)
    for i in range(18):
        px = 340 + rr.uniform(-110, 110); py = 900 + rr.uniform(-60, 60)
        setc(ctx, (1, 1, 1, 0.9*shrink)); circle(ctx, px + math.sin(t*3 + i)*5, py, rr.uniform(4, 8)); ctx.fill()
    if t > tp:
        k = popin(t, tp)
        ctx.save(); ctx.translate(800, 760); ctx.scale(k, k); clock(ctx, 0, 0, 170, smooth((t - tp)/(t20 - tp + 0.3))*0.33); ctx.restore()
    if t > t20:
        pop_card(ctx, 800, 1040, 400, 170, t20, t, '20 МИН', RED, size1=96)
    pop_card(ctx, 540, 200, 820, 140, t0 + 0.1, t, 'ГАЗ РАСТВОРЯЕТСЯ', hexc('#2E7DB0'), size1=60)

# --- S7: Dr. Unger — left hand only for 60+ years
def s7(ctx, t):
    t0, t1 = SC[6], SC[7]; tu = T('Унгер'); t60 = T('шестидесяти'); tl = T('левой'); tr = T('Правую')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    room(ctx, '#4A3B3A', '#2E2626')
    # character's left hand is on viewer's right
    person(ctx, 540, 1880, 0.95, DOC, dict(legs=False, look=(0, 0), smile=0.5, brow=0.3, la=(120, 10), ra=(120, 10)))
    if t > tl:
        burst(ctx, 853, 860, 0.6, tl, t, 'ХРУСЬ!', dur=0.9)
        label(ctx, 853, 1100, 'ЛЕВАЯ', GREEN, tl, t, 46)
    if t > tr:
        label(ctx, 227, 1100, 'ПРАВАЯ', RED, tr, t, 46)
        k = popin(t, tr)
        ctx.save(); ctx.translate(227, 900); ctx.scale(k, k)
        setc(ctx, RED); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-50, -50); ctx.line_to(50, 50); ctx.move_to(50, -50); ctx.line_to(-50, 50); ctx.stroke()
        ctx.restore()
    if t > tu:
        pop_card(ctx, 540, 200, 760, 140, tu, t, 'ДОНАЛЬД УНГЕР', hexc('#B5654A'), size1=64)
    if t > t60:
        yrs = int(60*smooth((t - t60)/1.0))
        pop_card(ctx, 540, 400, 520, 150, t60, t, f'{yrs}+ ЛЕТ' if yrs >= 60 else f'{yrs} ЛЕТ', RED, size1=84)

# --- S8: no arthritis + Ig Nobel
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]; tn = T('нет'); tz = T('Шнобелевскую')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#3B4A3A', '#263026')
    if t < tz - 0.1:
        hand_icon(ctx, 300, 1000, 0.95, mirror=True); hand_icon(ctx, 780, 1000, 0.95)
        mtext(ctx, 'ПРАВАЯ', 300, 1290, 48, WHITE); mtext(ctx, 'ЛЕВАЯ', 780, 1290, 48, WHITE)
        check(ctx, 300, 700, 1.1, popin(t, tn)); check(ctx, 780, 700, 1.1, popin(t, tn + 0.15))
        pop_card(ctx, 540, 260, 820, 150, t0 + 0.1, t, 'АРТРИТА НЕТ', hexc('#2F7A4A'), size1=74)
    else:
        k = popin(t, tz - 0.1)
        ctx.save(); ctx.translate(540, 900); ctx.scale(k, k); trophy(ctx, 0, 0, 1.6, t); ctx.restore()
        pop_card(ctx, 540, 300, 860, 210, tz - 0.05, t, 'ШНОБЕЛЕВСКАЯ', RED, 'ПРЕМИЯ · 2009', hexc('#333333'), size1=66, size2=60)

# --- S9: question
def s9(ctx, t):
    t0 = SC[8]; tq = T('Пиши')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(DUR - t0))), 540, 960, t, 1)
    room(ctx)
    person(ctx, 540, 1900, 1.1, HERO, dict(legs=False, look=(0.3, -0.3), smile=0.7, la=(0, 130), ra=(0, 130)))
    hands_crack(ctx, 540, 1390, 0.8, t, 0)
    pop_card(ctx, 540, 240, 860, 210, t0 + 0.05, t, 'А ТЫ ХРУСТИШЬ', RED, 'ПАЛЬЦАМИ?', hexc('#333333'), size1=70, size2=70)
    if t > tq:
        k = popin(t, tq)
        ctx.save(); ctx.translate(840, 620); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -150, -90, 300, 160, 40); ctx.fill()
        ctx.move_to(-70, 60); ctx.line_to(-110, 130); ctx.line_to(-10, 60); ctx.close_path(); ctx.fill()
        for dx in (-70, 0, 70): setc(ctx, RED); circle(ctx, dx, -10, 18); ctx.fill()
        ctx.restore()

SC = [0.0, T('Между') - 0.1, T('Тянешь') - 0.1, PREV('2015-м') - 0.1, T('Хотя') - 0.1, T('Газу') - 0.1, T('А', 2) - 0.1,
      T('Итог:') - 0.1, T('А', 3) - 0.1]
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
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
            sc = 1 + 0.06*max(0, 1 - age/0.1)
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
