"""Тренды: «Почему после мяты вода ледяная». Фирменный плоский стиль канала."""
import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
VO_OFF = 0.4
_RAW = [w for w in json.load(open('words.json'))['words'] if w['type'] == 'word']
for _i, _w in enumerate(_RAW):
    if _w['text'] in ('—', '-') and _i > 0: _RAW[_i - 1]['brk'] = True
WORDS = [w for w in _RAW if w['text'] not in ('—', '-')]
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
    hands = (arm(-1, p['la']), arm(1, p['ra']) if not p.get('hide_r') else (0, 0))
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
    if p.get('puff', 0) > 0:
        pf = p['puff']; setc(ctx, hexc('#F08A80', 0.55 + 0.3*pf))
        for sd in (-1, 1): circle(ctx, sd*(78 + 18*pf), hy + 62, 26 + 30*pf); ctx.fill()
    if p.get('nose'):
        setc(ctx, hexc('#D99A74')); ellipse(ctx, 0, hy + 38, 16, 13); ctx.fill()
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

def pt_at(pts, u):
    i = int(clamp(u)*(len(pts) - 1)); return pts[i]

def blob(ctx, x, y, r, col):
    setc(ctx, col); circle(ctx, x, y, r); ctx.fill()

def bubble(ctx, x, y, r, a=1.0):
    setc(ctx, (1, 1, 1, 0.35*a)); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, (1, 1, 1, 0.8*a)); ctx.set_line_width(5); circle(ctx, x, y, r); ctx.stroke()
    setc(ctx, (1, 1, 1, 0.9*a)); circle(ctx, x - r*0.35, y - r*0.35, r*0.2); ctx.fill()

def germ(ctx, x, y, r, t, ph=0):
    setc(ctx, BAC); ctx.new_path()
    for i in range(24):
        a = i*2*math.pi/24; rr = r*(1 + 0.12*math.sin(a*5 + t*6 + ph))
        ctx.line_to(x + rr*math.cos(a), y + rr*math.sin(a))
    ctx.close_path(); ctx.fill()
    for ex in (-0.3, 0.3):
        setc(ctx, WHITE); circle(ctx, x + ex*r, y - 0.1*r, r*0.26); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, x + ex*r, y - 0.05*r, r*0.1); ctx.fill()

def broom(ctx, x, y, s, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, hexc('#8A5A35')); rrect(ctx, -10, -260, 20, 260, 8); ctx.fill()
    setc(ctx, hexc('#D9483B')); rrect(ctx, -40, -10, 80, 26, 8); ctx.fill()
    setc(ctx, YELLOW); ctx.move_to(-40, 14); ctx.line_to(40, 14); ctx.line_to(70, 120); ctx.line_to(-70, 120); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C99A2A')); ctx.set_line_width(5)
    for k in range(-3, 4):
        ctx.move_to(k*10, 20); ctx.line_to(k*18, 116); ctx.stroke()
    ctx.restore()

def vib(ctx, x, y, r, t, a=1.0):
    """rumble lines around a point"""
    setc(ctx, YELLOW[:3] + (a,)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        rr = r + k*28 + 6*math.sin(t*30 + k)
        for a0 in (math.pi*0.85, -math.pi*0.15):
            ctx.new_path(); ctx.arc(x, y, rr, a0 - 0.35, a0 + 0.35); ctx.stroke()
def xmark(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, RED); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-60, -60); ctx.line_to(60, 60); ctx.move_to(60, -60); ctx.line_to(-60, 60); ctx.stroke()
    ctx.restore()

# ===== «Почему нельзя мычать с зажатым носом» — scenes =====
KEYS = {'ПОМЫЧАТЬ.', 'ТИШИНА.', 'ПОЧЕМУ?', 'НОС.', 'СВЯЗКИ', 'ЗВУК.', 'НЕТ.', 'ДАВЛЕНИЕ', 'ЗАМИРАЮТ.', 'ГЛОХНЕТ.',
        'ПОВОРОТ.', 'ШВЕЦИИ', 'ПЯТНАДЦАТЬ', 'ОКСИДА', 'АЗОТА,', 'ПАЗУХАХ', 'МИКРОБАМИ,', 'ВЕНТИЛЯТОР.', 'ЗДОРОВЬЕ.', 'ЗАЖИМАЙ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
def note(ctx, x, y, s, col=YELLOW, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col[:3] + (a,)); ellipse(ctx, 0, 0, 26, 20); ctx.fill()
    ctx.rectangle(16, -110, 12, 110); ctx.fill()
    ctx.move_to(28, -110); ctx.curve_to(60, -90, 70, -60, 50, -30); ctx.curve_to(58, -60, 45, -78, 28, -80); ctx.close_path(); ctx.fill()
    ctx.restore()

def mute_icon(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 12, 120); ctx.fill()
    setc(ctx, WHITE); circle(ctx, 0, 0, 120); ctx.fill()
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, -70, -30, 40, 60, 8); ctx.fill()
    ctx.move_to(-40, -30); ctx.line_to(10, -70); ctx.line_to(10, 70); ctx.line_to(-40, 30); ctx.close_path(); ctx.fill()
    setc(ctx, RED); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(30, -35); ctx.line_to(90, 35); ctx.move_to(90, -35); ctx.line_to(30, 35); ctx.stroke()
    ctx.restore()

def waves(ctx, x, y, t, a=1.0, col=YELLOW, n=3, r0=40):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        rr = r0 + ((t*120 + k*45) % 135)
        ctx.new_path(); ctx.arc(x, y, rr, -0.5, 0.5); ctx.stroke()

def two_seg_arm(ctx, sh, el, hd, s, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col); ctx.set_line_width(60*s)
    ctx.move_to(*sh); ctx.line_to(*el); ctx.line_to(*hd); ctx.stroke()
    setc(ctx, SKIN); circle(ctx, hd[0], hd[1], 32*s); ctx.fill()

# ===== «Почему затекает нога» — scenes =====
KEYS = {'ОТСИДЕЛ', 'НЕТ.', 'ТЫСЯЧА', 'ИГОЛОК.', 'НЕРВ.', 'ДАВЛЕНИЕ', 'СОСУДЫ,', 'ПЕРЕБОЯМИ,', 'КРОВЬ', 'ПЕРЕЗАГРУЖАЕТСЯ',
        'ВРАЗНОБОЙ.', 'ИГОЛКИ.', 'ПАРЕСТЕЗИЕЙ.', 'ПОВОРОТ.', 'СТОПА,', 'КОЛЕНО.', 'КОСТИ,', 'КОЖЕЙ.', 'НИЖЕ.',
        'ПАРУ', 'МИНУТ.', 'ВРАЧУ.', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
NERVE = YELLOW; VESSEL = hexc('#D9483B'); BONE = hexc('#F1E6CF'); BRAIN = hexc('#F08AA0'); BRAIN2 = hexc('#C96A80')
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
DOC = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
PANTS = HERO['pants']; PANTS2 = hexc('#3D6189')

def needle_star(ctx, x, y, r, a=1.0, col=YELLOW, rot=0.0):
    setc(ctx, col[:3] + (a,)); ctx.new_path()
    for i in range(8):
        ang = rot + i*math.pi/4; rr = r if i % 2 == 0 else r*0.35
        ctx.line_to(x + rr*math.cos(ang), y + rr*math.sin(ang))
    ctx.close_path(); ctx.fill()

def zzz(ctx, x, y, t, a=1.0, s=1.0):
    for k in range(3):
        ph = (t*0.7 + k/3) % 1.0
        mtext(ctx, 'Z', x + k*35*s + 20*math.sin(t*2 + k), y - ph*160*s, int((40 + k*14)*s), WHITE[:3] + (a*(1 - ph),))

def leg_path(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col); ctx.set_line_width(w); ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def foot(ctx, x, y, s, col=SKIN, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    setc(ctx, col); rrect(ctx, -40, -30, 170, 70, 34); ctx.fill()
    for i in range(4): circle(ctx, 112 - i*8, -28 + i*2, 16 - i*2); ctx.fill()
    ctx.restore()

def brain(ctx, x, y, s, t, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, BRAIN[:3] + (a,))
    for dx, dy, r in ((-70, -10, 80), (0, -40, 90), (70, -10, 80), (-30, 40, 70), (40, 40, 70)):
        circle(ctx, dx, dy, r); ctx.fill()
    setc(ctx, BRAIN2[:3] + (a,)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -110); ctx.curve_to(-20, -40, 20, 20, 0, 100); ctx.stroke()
    for sd in (-1, 1):
        ctx.move_to(sd*40, -60); ctx.curve_to(sd*80, -40, sd*60, 0, sd*100, 10); ctx.stroke()
    for ex in (-35, 35):
        setc(ctx, WHITE[:3] + (a,)); ellipse(ctx, ex, 0, 22, 26); ctx.fill()
        setc(ctx, hexc('#141414')[:3] + (a,)); circle(ctx, ex, 4, 7); ctx.fill()
    ctx.restore()



# ================= «Почему песня застревает в голове» — scenes =================
KEYS = {'ВЫКЛЮЧАЕТСЯ?', 'УШНОЙ', 'ЧЕРВЬ.', 'НЕМЦЫ.', 'ДЕВЯНОСТА', 'ВОСЬМИ', 'ПРОЦЕНТОВ', 'КУСОЧЕК', 'ПЯТНАДЦАТЬ-ТРИДЦАТЬ,',
        'ПРИПЕВ,', 'КРУГУ.', 'ПОВОРОТ.', '2015', 'РЕДИНГА', 'ЖВАЧКУ.', 'РЕЖЕ.', 'ВНУТРЕННИМ', 'ГОЛОСОМ,', 'СБИВАЕТ.',
        'ХУЖЕ.', 'ЖУЙ.', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
GUM = hexc('#F28DB2'); GUM2 = hexc('#D96A95'); WORM = hexc('#9BCB5A'); WORM2 = hexc('#7AAE3E')
HERO = dict(top=hexc('#5FA8D3'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
HERO2 = dict(top=hexc('#E8833A'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
FLOOR_Y = 1380

def check(ctx, x, y, s, k, col=GREEN):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, col); circle(ctx, 0, 0, 80); ctx.fill()
    setc(ctx, WHITE); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-38, 2); ctx.line_to(-10, 32); ctx.line_to(40, -28); ctx.stroke()
    ctx.restore()

def xcross(ctx, x, y, s, k, col=RED):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, col); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-50, -50); ctx.line_to(50, 50); ctx.stroke(); ctx.move_to(50, -50); ctx.line_to(-50, 50); ctx.stroke()
    ctx.restore()


def head_c(x, y, s):  # head centre of person() with feet at (x,y)
    return x, y - 680*s

def worm(ctx, x, y, s, t, a=1.0, phones=True, happy=True):
    """cute green worm, head at the right end, wiggling"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    n = 7
    for i in range(n - 1, -1, -1):
        px = -i*38; py = 18*math.sin(t*7 - i*0.9)
        setc(ctx, (WORM if i % 2 == 0 else WORM2)[:3] + (a,)); circle(ctx, px, py, 34 + (6 if i == 0 else 0)); ctx.fill()
    hy = 18*math.sin(t*7)
    for ex in (-14, 16):
        setc(ctx, WHITE[:3] + (a,)); ellipse(ctx, ex, hy - 8, 13, 15); ctx.fill()
        setc(ctx, hexc('#141414')[:3] + (a,)); circle(ctx, ex + 3, hy - 6, 5); ctx.fill()
    setc(ctx, hexc('#3A5A1A')[:3] + (a,)); ctx.set_line_width(5); ctx.new_path()
    if happy: ctx.arc(2, hy + 12, 12, 0.15*math.pi, 0.85*math.pi)
    else: ctx.move_to(-8, hy + 18); ctx.line_to(12, hy + 18)
    ctx.stroke()
    if phones:
        setc(ctx, hexc('#2F3A4F')[:3] + (a,)); ctx.set_line_width(9); ctx.new_path(); ctx.arc(0, hy - 6, 44, math.pi*1.05, math.pi*1.95); ctx.stroke()
        setc(ctx, RED[:3] + (a,)); rrect(ctx, -52, hy - 20, 18, 34, 8); ctx.fill(); rrect(ctx, 34, hy - 20, 18, 34, 8); ctx.fill()
    ctx.restore()

def orbit_notes(ctx, cx, cy, r, t, n=5, a=1.0, speed=2.2, s=0.6):
    for i in range(n):
        ang = t*speed + i*2*math.pi/n
        col = (YELLOW, ORANGE, GUM, BLUE, GREEN)[i % 5]
        note(ctx, cx + math.cos(ang)*r, cy + math.sin(ang)*r*0.45, s, col, a)

def loop_arrow(ctx, cx, cy, r, t, col=YELLOW, w=16, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a0 = t*3
    ctx.new_path(); ctx.arc(cx, cy, r, a0, a0 + 1.6*math.pi); ctx.stroke()
    ae = a0 + 1.6*math.pi; tx, ty = cx + math.cos(ae)*r, cy + math.sin(ae)*r
    dx, dy = -math.sin(ae), math.cos(ae)
    ctx.move_to(tx + dx*w*1.6, ty + dy*w*1.6); ctx.line_to(tx + math.cos(ae)*w*1.6, ty + math.sin(ae)*w*1.6)
    ctx.line_to(tx - math.cos(ae)*w*1.6, ty - math.sin(ae)*w*1.6); ctx.close_path(); ctx.fill()

def gum_pack(ctx, x, y, s, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(-0.12)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -150 + 10, -80 + 14, 300, 160, 24); ctx.fill()
    setc(ctx, GUM); rrect(ctx, -150, -80, 300, 160, 24); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -150, -24, 300, 48, 4); ctx.fill()
    for i in range(3):
        setc(ctx, GUM2); rrect(ctx, -110 + i*80, -12, 60, 24, 10); ctx.fill()
    ctx.restore()

def chewing(t, t0, speed=11):
    return 0.25 + 0.55*abs(math.sin((t - t0)*speed)) if t >= t0 else 0.0

def head_person(ctx, x, y, s, outfit, t, pose=None):
    return person(ctx, x, y, s, outfit, pose)

def gum_bubble(ctx, x, y, r, a=1.0):
    if r <= 2: return
    setc(ctx, GUM[:3] + (a,)); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5*a)); circle(ctx, x - r*0.35, y - r*0.35, r*0.2); ctx.fill()

# ================= «Что за червячки плавают перед глазами» — scenes =================
KEYS = {'ЧЕРВЯЧКОВ', 'НАСТОЯЩИЕ.', 'ВНУТРИ', 'ГЕЛЕМ.', 'КОМОЧКИ.', 'ТЕНЬ.', 'УДИРАЕТ!', 'КАЧАЕТСЯ', 'ПОВОРОТ.', 'ГОЛУБОЕ', 'НЕБО,', 'СОЛНЦЕ.',
        'СВЕТЛЫЕ', 'ТОЧКИ?', 'БЕЛЫЕ', 'КРОВЯНЫЕ', 'КЛЕТКИ.', 'СОСУДАМ', 'ПОГЛОЩАЮТ,', 'ПРОПУСКАЮТ.', 'КРОВЬ!', 'МНОГО', 'ВСПЫШКИ,', 'СРОЧНО',
        'ВРАЧУ.', 'СВОИХ?', 'КОММЕНТАРИЯХ.'}
NAVY = hexc('#2E4A6B'); DARK = hexc('#141414')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
HERO2 = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
GELC = hexc('#BFE3EC'); GELD = hexc('#9CCFDD'); RETINA = hexc('#E8833A'); IRIS = hexc('#6B4630'); SCL = hexc('#FAF6EE')
RBC = hexc('#D9483B'); RBC2 = hexc('#B3372C'); INK = hexc('#3E4C60')

def floater(ctx, x, y, s, t, seed=0, a=0.55, face=False, look=(0, 0), scared=False, rot=0.0, n=9, col=INK):
    """translucent squiggle; drawn as one group so overlaps stay even"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group()
    pts = [(-i*34 + 34*(n - 1)/2, 34*math.sin(i*0.85 + t*(9 if scared else 2.2) + seed) + 10*math.sin(i*1.9 + seed*2)) for i in range(n)]
    def curve():
        ctx.move_to(*pts[0]); px, py = pts[0]
        for i in range(1, n - 1):
            qx, qy = pts[i]; mx, my = (qx + pts[i+1][0])/2, (qy + pts[i+1][1])/2
            ctx.curve_to(px + (qx - px)*2/3, py + (qy - py)*2/3, mx + (qx - mx)*2/3, my + (qy - my)*2/3, mx, my); px, py = mx, my
        ctx.line_to(*pts[-1]); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col); ctx.set_line_width(46); curve()
    ctx.set_operator(cairo.OPERATOR_SOURCE); setc(ctx, col[:3] + (0.35,)); ctx.set_line_width(26); curve()
    ctx.set_operator(cairo.OPERATOR_OVER)
    if face:
        setc(ctx, col); circle(ctx, pts[0][0], pts[0][1], 44); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if face:
        hx, hy = pts[0]
        for ex in (-17, 17):
            setc(ctx, WHITE); circle(ctx, hx + ex, hy - 6, 17); ctx.fill()
            setc(ctx, DARK); circle(ctx, hx + ex + look[0]*7, hy - 6 + look[1]*7, 6); ctx.fill()
        setc(ctx, hexc('#FFFFFF')); ctx.set_line_width(5); ctx.new_path()
        if scared: ellipse(ctx, hx, hy + 24, 8, 10); ctx.fill()
        else: ctx.arc(hx, hy + 14, 13, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
    ctx.restore()

def day_sky(ctx, t, clouds=True):
    sky(ctx, '#4E9FD6', '#BFE3F2', -400, 2100)
    if clouds:
        cloud(ctx, 40 + 5*math.sin(t*0.5), 500, 0.9, hexc('#DDF0F8')); cloud(ctx, 800 + 5*math.sin(t*0.4), 640, 0.85, hexc('#DDF0F8'))

def hills(ctx):
    setc(ctx, hexc('#4FA36B')); ellipse(ctx, 200, 1620, 800, 330); ctx.fill(); ctx.rectangle(-900, 1600, 2900, 900); ctx.fill()
    setc(ctx, hexc('#3E8A58')); ellipse(ctx, 950, 1850, 900, 500); ctx.fill()

def eye_cut(ctx, cx, cy, R, ang=0.0, lens=True):
    """side cut of an eye: cornea and lens on the left, retina on the right"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    setc(ctx, YELLOW); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(0.24*R)   # optic nerve
    ctx.move_to(0.9*R, 0.28*R); ctx.curve_to(1.1*R, 0.36*R, 1.2*R, 0.42*R, 1.32*R, 0.56*R); ctx.stroke()
    setc(ctx, hexc('#D6EFF5')); circle(ctx, -0.62*R, 0, 0.56*R); ctx.fill()
    setc(ctx, SCL); circle(ctx, 0, 0, R); ctx.fill()
    setc(ctx, hexc('#D6EFF5')); ctx.new_path(); ctx.arc(0, 0, 1.005*R, math.pi - 0.53, math.pi + 0.53); ctx.line_to(0, 0); ctx.close_path(); ctx.fill()
    setc(ctx, RETINA); circle(ctx, 0, 0, 0.91*R); ctx.save(); ctx.clip(); ctx.rectangle(-0.3*R, -R, 1.4*R, 2*R); ctx.fill(); ctx.restore()
    g = cairo.RadialGradient(-0.2*R, -0.3*R, 0, 0, 0, 0.84*R); g.add_color_stop_rgb(0, *hexc('#D9F1F5')[:3]); g.add_color_stop_rgb(1, *GELD[:3])
    ctx.set_source(g); circle(ctx, 0, 0, 0.84*R); ctx.fill()
    if lens:
        setc(ctx, hexc('#D6EFF5')); ctx.save(); circle(ctx, 0, 0, 0.84*R); ctx.clip(); ctx.rectangle(-R, -R, 0.36*R, 2*R); ctx.fill(); ctx.restore()
        setc(ctx, IRIS)
        rrect(ctx, -0.70*R, -0.56*R, 0.08*R, 0.36*R, 0.04*R); ctx.fill(); rrect(ctx, -0.70*R, 0.20*R, 0.08*R, 0.36*R, 0.04*R); ctx.fill()
        setc(ctx, hexc('#FFFFFF')); ellipse(ctx, -0.53*R, 0, 0.12*R, 0.32*R); ctx.fill()
        setc(ctx, hexc('#E4F4F8')); ellipse(ctx, -0.51*R, 0, 0.08*R, 0.26*R); ctx.fill()
    ctx.restore()

def big_eye(ctx, cx, cy, R, look=(0, 0), iris='#6FA84F', iris2='#4C8036'):
    """front view of an eyeball"""
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, cx + 10, cy + 22, R); ctx.fill()
    setc(ctx, SCL); circle(ctx, cx, cy, R); ctx.fill()
    ix, iy = cx + look[0]*R*0.3, cy + look[1]*R*0.3
    setc(ctx, hexc(iris2)); circle(ctx, ix, iy, 0.62*R); ctx.fill()
    setc(ctx, hexc(iris)); circle(ctx, ix, iy, 0.55*R); ctx.fill()
    setc(ctx, hexc(iris2)); ctx.set_line_width(0.02*R); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(28):
        a = i*2*math.pi/28; ctx.move_to(ix + math.cos(a)*0.36*R, iy + math.sin(a)*0.36*R); ctx.line_to(ix + math.cos(a)*0.50*R, iy + math.sin(a)*0.50*R); ctx.stroke()
    setc(ctx, DARK); circle(ctx, ix, iy, 0.30*R); ctx.fill()
    setc(ctx, (1, 1, 1, 0.9)); circle(ctx, ix - 0.2*R, iy - 0.24*R, 0.09*R); ctx.fill()

def wbc(ctx, x, y, r, t, mood='smile', look=(0.5, 0)):
    setc(ctx, (0, 0, 0, 0.15)); circle(ctx, x + 6, y + 10, r*1.05); ctx.fill()
    setc(ctx, hexc('#FFFFFF')); ctx.new_path()
    for i in range(144):
        a = i*2*math.pi/144; rr = r*(1 + 0.05*math.sin(a*8 + t*4)); ctx.line_to(x + rr*math.cos(a), y + rr*math.sin(a))
    ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#DDD3EC')); circle(ctx, x, y + r*0.05, r*0.8); ctx.fill()
    for sx in (-1, 1):
        setc(ctx, WHITE); circle(ctx, x + sx*r*0.32, y - r*0.1, r*0.25); ctx.fill()
        setc(ctx, DARK); circle(ctx, x + sx*r*0.32 + look[0]*r*0.1, y - r*0.1 + look[1]*r*0.1, r*0.08); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(x - r*0.25, y + r*0.25); ctx.curve_to(x - r*0.12, y + r*0.55, x + r*0.12, y + r*0.55, x + r*0.25, y + r*0.25); ctx.close_path(); ctx.fill()

def rbc(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    setc(ctx, RBC); ellipse(ctx, 0, 0, r, r*0.82); ctx.fill(); setc(ctx, RBC2); ellipse(ctx, 0, 0, r*0.52, r*0.4); ctx.fill(); ctx.restore()

def dots_sky(ctx, t, t0, n=16, region=(60, 250, 1020, 1380)):
    """fast bright dots on short winding paths, each lives < 1 s"""
    for i in range(n):
        life = 0.85; ph = (t - t0)/life + i*0.618; k = math.floor(ph); u = ph - k
        if t < t0 + i*0.03: continue
        rnd = random.Random(i*100 + k)
        x0 = rnd.uniform(region[0] + 120, region[2] - 120); y0 = rnd.uniform(region[1] + 100, region[3] - 100); a = rnd.uniform(0, 6.28); L = 260
        def P(v): return (x0 + math.cos(a)*L*(v - 0.5) - math.sin(a)*38*math.sin(v*9 + i), y0 + math.sin(a)*L*(v - 0.5) + math.cos(a)*38*math.sin(v*9 + i))
        al = math.sin(math.pi*u)
        for j in range(7):
            v = u - j*0.035
            if v < 0: break
            x, y = P(v); setc(ctx, (1, 1, 1, al*(0.95 if j == 0 else 0.45*(1 - j/7)))); circle(ctx, x, y, 17 - j*1.8); ctx.fill()

def bolt(ctx, x, y, s, a=1.0, flip=1):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); setc(ctx, YELLOW[:3] + (a,))
    for i, (px, py) in enumerate(((20, -110), (-45, 15), (-5, 15), (-25, 110), (50, -25), (8, -25))):
        (ctx.move_to if i == 0 else ctx.line_to)(px, py)
    ctx.close_path(); ctx.fill(); ctx.restore()

def sun(ctx, x, y, r, t):
    setc(ctx, YELLOW)
    for i in range(12):
        a = i*math.pi/6 + t*0.4; ctx.save(); ctx.translate(x, y); ctx.rotate(a); rrect(ctx, r*1.2, -r*0.09, r*0.4, r*0.18, r*0.09); ctx.fill(); ctx.restore()
    circle(ctx, x, y, r); ctx.fill()


# ================= «Почему после мяты вода ледяная» — scenes =================
def _st(x): return x.lower().replace('ё', 'е').strip('.,?!:«»—')
def T(sub, n=0):
    s = _st(sub)
    hits = [w for w in WORDS if _st(w['text']) == s] or [w for w in WORDS if s in _st(w['text'])]
    return hits[n]['start']
def WI(sub, n=0):
    s = _st(sub)
    idx = [i for i, w in enumerate(WORDS) if _st(w['text']) == s] or [i for i, w in enumerate(WORDS) if s in _st(w['text'])]
    return idx[n]
def PREV(sub, n=0, k=1):
    return WORDS[WI(sub, n) - k]['start']

KEYS = {'ЛЕДЯНАЯ!', 'ЛЕДЯНАЯ?', 'ЛЕДЯНОЙ.', 'ПОЧЕМУ?', 'ДАТЧИКИ', 'ХОЛОДА', 'МОРОЗ!', 'МЕНТОЛ', 'МЯТЫ', 'САМ,', 'ЗИМА.',
        'НА', 'ВЗВОДЕ', 'ПОВОРОТ.', 'ПЕРЕЦ', 'ЖАРА', 'ЖЖЁТ.', 'НОБЕЛЕВСКУЮ', 'ПРЕМИЮ.', 'КОММЕНТАХ!', 'ГРАДУСНИКЕ', 'НИЧЕГО'}
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI1 = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
SCI2 = dict(top=hexc('#F2EFE8'), pants=hexc('#2E3445'), shoes=hexc('#151515'), shirt=hexc('#B5654A'), tie=hexc('#2F6B4F'), hair=hexc('#2A1A12'))
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B')
ICE = hexc('#BFE3F2'); MINT = hexc('#5CC28E'); MINT2 = hexc('#3E9A6C'); TONGUE = hexc('#E07A88'); TONGUE2 = hexc('#C95E70')
MOUTH = hexc('#7A2E3E'); WATER = hexc('#7FC4F0'); NERVE_C = YELLOW; GOLD = hexc('#E8B23A'); GOLD2 = hexc('#C48F1E')

def bathroom(ctx, cold=0.0):
    sky(ctx, '#3E6E8C', '#2C4F66')
    setc(ctx, (1, 1, 1, 0.06))
    for r in range(14):
        for c in range(8):
            if (r + c) % 2 == 0: ctx.rectangle(c*140, r*140 - 40, 136, 136); ctx.fill()
    # mirror
    setc(ctx, hexc('#DDE9EE')); rrect(ctx, 290, 120, 500, 330, 40); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5)); ctx.move_to(340, 400); ctx.line_to(440, 160); ctx.line_to(480, 160); ctx.line_to(380, 400); ctx.close_path(); ctx.fill()
    # sink counter
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, -60, 1180, 1200, 90, 30); ctx.fill()
    setc(ctx, hexc('#D8D3C8')); ctx.rectangle(-60, 1250, 1200, 700); ctx.fill()
    if cold > 0:
        setc(ctx, ICE[:3] + (0.28*cold,)); ctx.rectangle(-100, -100, 1300, 2200); ctx.fill()

def icicles(ctx, k):
    if k <= 0: return
    setc(ctx, (0.92, 0.97, 1.0, 0.95))
    for i in range(12):
        x = i*95 + 10; L = (60 + 50*((i*37) % 3))*k
        ctx.move_to(x, -10); ctx.line_to(x + 60, -10); ctx.line_to(x + 30, -10 + L); ctx.close_path(); ctx.fill()

def glass(ctx, x, y, s, lvl=0.7, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (1, 1, 1, 0.35*a)); ctx.move_to(-70, -180); ctx.line_to(70, -180); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path(); ctx.fill()
    if lvl > 0:
        yy = -180*lvl
        setc(ctx, WATER[:3] + (0.85*a,)); ctx.move_to(-70*(-yy/180) - 55*(1 + yy/180), yy); ctx.line_to(70*(-yy/180) + 55*(1 + yy/180), yy); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, 0.8*a)); rrect(ctx, -50, -165, 14, 140, 7); ctx.fill()
    ctx.restore()

def toothbrush(ctx, x, y, s, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, BLUE); rrect(ctx, -12, -20, 24, 260, 12); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -16, -90, 32, 70, 8); ctx.fill()
    setc(ctx, MINT); circle(ctx, 0, -100, 20); ctx.fill()
    ctx.restore()

def snowflake(ctx, x, y, r, rot=0.0, a=1.0, col=None):
    if r <= 0.5: return
    col = col or (1, 1, 1)
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(max(3, r*0.16)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        ang = rot + i*math.pi/3; ca, sa = math.cos(ang), math.sin(ang)
        ctx.move_to(x, y); ctx.line_to(x + ca*r, y + sa*r); ctx.stroke()
        for f in (0.55,):
            bx, by = x + ca*r*f, y + sa*r*f
            for d in (-0.7, 0.7):
                ctx.move_to(bx, by); ctx.line_to(bx + math.cos(ang + d)*r*0.35, by + math.sin(ang + d)*r*0.35); ctx.stroke()

def snow(ctx, t, a=1.0, n=26, seed=1):
    for i in range(n):
        x = (i*173 + seed*61) % 1080; y = ((i*251 + t*(90 + (i % 5)*25)) % 1500) - 60
        snowflake(ctx, x + 20*math.sin(t*1.3 + i), y, 14 + (i % 3)*7, t*0.6 + i, 0.85*a)

def shiver(t, k): return k*6*math.sin(t*55)

def sensor(ctx, x, y, r, t, opn=0.0, col=None, mood='calm', glow=0.0, alert=0.0):
    """round receptor-cell with a gate on top; opn 0..1 opens the gate"""
    col = col or BLUE
    jx = alert*3*math.sin(t*40 + x)
    x += jx
    if glow > 0:
        setc(ctx, col[:3] + (0.35*glow,)); circle(ctx, x, y, r*1.45); ctx.fill()
    setc(ctx, (0, 0, 0, 0.22)); circle(ctx, x + 6, y + 10, r); ctx.fill()
    setc(ctx, col); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, (1, 1, 1, 0.25)); circle(ctx, x - r*0.35, y - r*0.4, r*0.18); ctx.fill()
    # gate: two doors on top
    g = opn*r*0.45
    setc(ctx, hexc('#2E4A6B'))
    rrect(ctx, x - r*0.5 - g, y - r*1.12, r*0.48, r*0.3, 8); ctx.fill()
    rrect(ctx, x + r*0.02 + g, y - r*1.12, r*0.48, r*0.3, 8); ctx.fill()
    # face
    big = 1.0 + 0.35*alert
    for sd in (-1, 1):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x + sd*r*0.32, y - r*0.02, r*0.2*big, r*0.23*big); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, x + sd*r*0.32, y + r*0.02, r*0.075); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if mood == 'shock':
        ellipse(ctx, x, y + r*0.45, r*0.13, r*0.17); ctx.fill()
    elif mood == 'smile':
        ctx.new_path(); ctx.arc(x, y + r*0.28, r*0.2, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(r*0.07); ctx.stroke()
    else:
        ellipse(ctx, x, y + r*0.42, r*0.1, r*0.04); ctx.fill()

def nerve(ctx, pts, t, pulse=0.0, col=None, w=18, a=1.0):
    col = col or NERVE_C
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col[:3] + (0.55*a,)); ctx.set_line_width(w); ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()
    if pulse > 0:
        n = len(pts) - 1
        for k in range(3):
            u = (t*1.6 + k/3) % 1.0; i = min(n - 1, int(u*n)); f = u*n - i
            px = lerp(pts[i][0], pts[i+1][0], f); py = lerp(pts[i][1], pts[i+1][1], f)
            setc(ctx, (1, 1, 1, 0.9*pulse)); circle(ctx, px, py, w*0.9); ctx.fill()
            setc(ctx, col[:3] + (pulse,)); circle(ctx, px, py, w*0.6); ctx.fill()

def mint_leaf(ctx, x, y, s, rot=0.0, face=True, t=0.0):
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ctx.move_to(8, -150 + 12); ctx.curve_to(120, -90 + 12, 110, 90 + 12, 8, 150 + 12); ctx.curve_to(-100, 90 + 12, -110, -90 + 12, 8, -150 + 12); ctx.fill()
    setc(ctx, MINT); ctx.move_to(0, -150); ctx.curve_to(115, -90, 105, 90, 0, 150); ctx.curve_to(-105, 90, -115, -90, 0, -150); ctx.fill()
    setc(ctx, MINT2); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -130); ctx.line_to(0, 190); ctx.stroke()
    for k in range(-2, 3):
        yy = k*48; ctx.move_to(0, yy); ctx.line_to(-55, yy - 35); ctx.move_to(0, yy); ctx.line_to(55, yy - 35); ctx.stroke()
    if face:
        for sd in (-1, 1):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, sd*34, -10, 20, 23); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, sd*34 + 4, -6, 8); ctx.fill()
        setc(ctx, hexc('#1F4D36')); ctx.new_path(); ctx.arc(0, 30, 22, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def menthol(ctx, x, y, r, t, a=1.0, ph=0.0):
    """menthol molecule as a small minty buddy"""
    if r <= 0.5: return
    wob = 1 + 0.05*math.sin(t*7 + ph)
    setc(ctx, MINT[:3] + (a,)); circle(ctx, x, y, r*wob); ctx.fill()
    setc(ctx, MINT2[:3] + (a,)); circle(ctx, x + r*0.9, y - r*0.5, r*0.42); ctx.fill(); circle(ctx, x - r*0.85, y + r*0.45, r*0.36); ctx.fill()
    for sd in (-1, 1):
        setc(ctx, (0.98, 0.96, 0.93, a)); circle(ctx, x + sd*r*0.3, y - r*0.1, r*0.2); ctx.fill()
        setc(ctx, (0.08, 0.08, 0.08, a)); circle(ctx, x + sd*r*0.3, y - r*0.07, r*0.08); ctx.fill()
    setc(ctx, (0.12, 0.3, 0.2, a)); ctx.new_path(); ctx.arc(x, y + r*0.22, r*0.22, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(r*0.08); ctx.stroke()

def chili(ctx, x, y, s, rot=0.0, t=0.0, face=True):
    if s <= 0.001: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ctx.move_to(-60 + 10, -120 + 12); ctx.curve_to(80 + 10, -130 + 12, 90 + 10, 60 + 12, 20 + 10, 190 + 12); ctx.curve_to(10 + 10, 60 + 12, -80 + 10, 20 + 12, -60 + 10, -120 + 12); ctx.fill()
    setc(ctx, RED); ctx.move_to(-60, -120); ctx.curve_to(80, -130, 90, 60, 20, 190); ctx.curve_to(10, 60, -80, 20, -60, -120); ctx.fill()
    setc(ctx, (1, 1, 1, 0.3)); ctx.move_to(-35, -95); ctx.curve_to(-10, -100, 0, -60, -20, -40); ctx.curve_to(-30, -60, -40, -80, -35, -95); ctx.fill()
    setc(ctx, GREEN); rrect(ctx, -40, -150, 70, 40, 16); ctx.fill(); rrect(ctx, -12, -200, 18, 60, 8); ctx.fill()
    if face:
        for sd in (-1, 1):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, sd*28 + 5, -40, 17, 20); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, sd*28 + 8, -36, 7); ctx.fill()
        setc(ctx, hexc('#141414')); ctx.set_line_width(7)
        for sd in (-1, 1): ctx.move_to(sd*28 + 5 - 16, -72 + (6 if sd < 0 else -6)*-1); ctx.line_to(sd*28 + 5 + 16, -72 + (6 if sd < 0 else -6)); ctx.stroke()
        setc(ctx, hexc('#5a1a1a')); ctx.new_path(); ctx.arc(5, -5, 20, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def thermo(ctx, x, y, s, lvl, label_txt=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -52 + 8, -420 + 12, 104, 480, 52); ctx.fill(); circle(ctx, 8, 70 + 12, 90); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -52, -420, 104, 480, 52); ctx.fill(); circle(ctx, 0, 70, 90); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 70, 62); ctx.fill()
    top = 40 - 400*lvl; rrect(ctx, -22, top, 44, 80 - top, 22); ctx.fill()
    setc(ctx, hexc('#8A8A8A')); ctx.set_line_width(6)
    for k in range(9): yy = -360 + k*42; ctx.move_to(30, yy); ctx.line_to(46 if k % 2 else 40, yy); ctx.stroke()
    ctx.restore()

def medal(ctx, x, y, s, t, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(0.06*math.sin(t*2))
    setc(ctx, RED); ctx.move_to(-90, -330); ctx.line_to(-20, -330); ctx.line_to(40, -90); ctx.line_to(-30, -90); ctx.close_path(); ctx.fill()
    setc(ctx, BLUE); ctx.move_to(90, -330); ctx.line_to(20, -330); ctx.line_to(-40, -90); ctx.line_to(30, -90); ctx.close_path(); ctx.fill()
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, 10, 14, 150); ctx.fill()
    setc(ctx, GOLD2); circle(ctx, 0, 0, 150); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 0, 122); ctx.fill()
    setc(ctx, (1, 1, 1, 0.35)); ctx.new_path(); ctx.arc(0, 0, 100, 3.6, 4.6); ctx.set_line_width(14); ctx.stroke()
    mtext(ctx, '2021', 0, 26, 74, hexc('#7A5410'))
    ctx.restore()

def mouth_bg(ctx, t):
    """inside-the-mouth view: dark mouth, top teeth, big tongue"""
    setc(ctx, MOUTH); ctx.rectangle(-200, -200, 1500, 2400); ctx.fill()
    setc(ctx, hexc('#5E2030')); ellipse(ctx, 540, 640, 380, 160); ctx.fill()
    setc(ctx, hexc('#C95E70')); rrect(ctx, -100, -200, 1300, 330, 80); ctx.fill()
    setc(ctx, WHITE)
    for i in range(8): rrect(ctx, 40 + i*128, 70, 112, 150, 34); ctx.fill()
    # tongue
    setc(ctx, TONGUE2); ellipse(ctx, 540, 1330, 720, 470); ctx.fill()
    setc(ctx, TONGUE); ellipse(ctx, 540, 1350, 690, 440); ctx.fill()
    setc(ctx, TONGUE2); ctx.set_line_width(12); ctx.move_to(540, 980); ctx.curve_to(530, 1120, 550, 1250, 540, 1400); ctx.stroke()
    setc(ctx, (1, 1, 1, 0.12))
    for i in range(18):
        circle(ctx, 160 + (i*131) % 780, 1000 + (i*97) % 320, 10); ctx.fill()

SENS_X = (230, 540, 850); SENS_Y = 1060

def s1(ctx, t):
    tl = T('ледяная') - 0.1; tk = T('крана') - 0.1
    cold = smooth((t - tl)/0.25)
    cam(ctx, 1.02 + 0.02*t, 540, 960, t, 6*cold*(1 - smooth((t - tl - 0.8)/0.6)))
    bathroom(ctx, cold)
    icicles(ctx, smooth((t - tl)/0.4))
    sx = shiver(t, cold)
    drink = smooth((t - T('глотнул') + 0.1)/0.35)
    person(ctx, 540 + sx, 1460, 0.95, HERO, dict(la=(15, 10), ra=((150, 153) if t < T('глотнул') - 0.1 else (150 - 20*drink, 60 + 40*drink)), brow=0.9*cold, mouth=0.5*cold if cold else 0.1,
                                               smile=0.5 if t < tl and t > T('почистил') + 0.6 else 0, look=(0, -0.3*cold)))
    hx, hy = head_c(540 + sx, 1460, 0.95)
    if t < T('глотнул') - 0.1:
        toothbrush(ctx, hx + 66, hy + 105 + 8*math.sin(t*16), 0.9, -1.27)
    else:
        glass(ctx, hx + 175, hy + 200 - 60*drink, 0.85, 0.75 - 0.3*drink)
    if cold > 0:
        for sd in (-1, 1): snowflake(ctx, hx + sd*230, hy - 90 + 10*math.sin(t*3), 38*popin(t, tl), t, 0.95)
    burst(ctx, 540, 360, 0.8, tl, t, 'БРРР!', ICE, 1.3, 110)
    if t > tk: label(ctx, 540, 360, 'ИЗ-ПОД КРАНА?!', NAVY, tk, t, 60)

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    mouth_bg(ctx, t)
    td = T('датчики') - 0.1
    for i, x in enumerate(SENS_X):
        k = popin(t, td + i*0.15)
        if k > 0:
            nerve(ctx, [(x, SENS_Y + 60), (x, 1300), (540, 1380)], t, 0, a=k)
        ctx.save(); ctx.translate(x, SENS_Y); ctx.scale(max(k, 0.001), max(k, 0.001)); ctx.translate(-x, -SENS_Y)
        if k > 0: sensor(ctx, x, SENS_Y, 95, t, mood='smile')
        ctx.restore()
    label(ctx, 540, 520, 'ДАТЧИКИ ХОЛОДА', NAVY, td, t, 64)
    if t > T('нервах') - 0.1: label(ctx, 540, 700, 'НА НЕРВАХ', hexc('#B07A10'), T('нервах') - 0.1, t, 54)

BRAIN_XY = (540, 400)
def sense_scene(ctx, t, t0, opn, pulse, mood, glow, snowk=0.0, minty=0.0, alert=0.0, brain_txt=None, brain_t=None, brain_col=None, scarf=0.0):
    mouth_bg(ctx, t)
    x = 540
    nerve(ctx, [(x, SENS_Y - 80), (x, 900), (700, 760), (BRAIN_XY[0], BRAIN_XY[1] + 120)], t, pulse)
    sensor(ctx, x, SENS_Y, 130, t, opn, BLUE, mood, glow, alert)
    brain(ctx, BRAIN_XY[0], BRAIN_XY[1], 1.05, t)
    if scarf > 0:
        bx, by = BRAIN_XY
        setc(ctx, RED); rrect(ctx, bx - 150*scarf, by + 95, 300*scarf, 50, 22); ctx.fill()
        rrect(ctx, bx + 60, by + 110, 50, 120*scarf, 18); ctx.fill()
        snow(ctx, t, scarf, 10, 3)
    if brain_txt and t > brain_t:
        pop_card(ctx, 830, 200, 360, 130, brain_t, t, brain_txt, brain_col or NAVY)

def s3(ctx, t):
    t0 = SC[2]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    to = T('открывается') - 0.1; tm = T('мороз') - 0.1
    opn = smooth((t - to)/0.4)
    sense_scene(ctx, t, t0, opn, smooth((t - to - 0.2)/0.3), 'shock' if opn > 0.5 else 'calm', opn,
                brain_txt='МОРОЗ!', brain_t=tm, brain_col=BLUE)
    # snowflake falls onto the sensor
    u = smooth((t - t0)/max(0.3, to - t0))
    snowflake(ctx, 540 + 160*(1 - u), 700 + 230*u, 60, t*1.5, 1 - 0.6*smooth((t - to)/0.5))
    label(ctx, 270, 760, 'ХОЛОД', BLUE, t0 + 0.1, t, 52)

def s4(ctx, t):
    t0 = SC[3]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    tm = T('ментол') - 0.1; ts = T('сам') - 0.1; tz = T('зима') - 0.1; tv = T('верит') - 0.1
    u = smooth((t - ts)/0.6)
    opn = smooth((t - ts - 0.4)/0.4)
    sense_scene(ctx, t, t0, opn, smooth((t - ts - 0.6)/0.3), 'shock' if opn > 0.5 else 'calm', opn,
                scarf=smooth((t - tz)/0.4), brain_txt='ЗИМА!', brain_t=tz, brain_col=BLUE)
    if t < ts + 0.6:
        mint_leaf(ctx, 230, 760, 0.75*popin(t, tm), -0.3 + 0.08*math.sin(t*3), True, t)
    menthol(ctx, lerp(260, 540, u), lerp(880, SENS_Y - 175, u), 50*popin(t, ts - 0.4), t)
    label(ctx, 260, 560, 'МЕНТОЛ', MINT2, tm, t, 56)
    if t > T('холода', 1) - 0.1:
        thermo(ctx, 900, 1030, 0.42, 0.55)
        xcross(ctx, 900, 760, 0.7, popin(t, T('холода', 1) - 0.1))

def s5(ctx, t):
    t0 = SC[4]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    mouth_bg(ctx, t)
    tv = T('взводе') - 0.1; tw = T('вода') - 0.1; tl = T('ледяной') - 0.1
    alert = smooth((t - tv)/0.3)
    wet = smooth((t - tw)/0.5)
    for i, x in enumerate(SENS_X):
        nerve(ctx, [(x, SENS_Y + 60), (x, 1300), (540, 1380)], t, 0)
        sensor(ctx, x, SENS_Y, 95, t, opn=wet, mood='shock' if t > tl else ('calm' if alert < 0.5 else 'smile'), glow=wet, alert=alert)
    # menthol crowd floating around
    for i in range(7):
        mx = 120 + i*140 + 30*math.sin(t*1.5 + i); my = 560 + (i % 3)*110 + 25*math.sin(t*2 + i*1.7)
        menthol(ctx, mx, my, 30*popin(t, t0 + 0.05*i), t, 1.0, i)
    # water wave
    if wet > 0:
        setc(ctx, WATER[:3] + (0.55*wet,)); ctx.new_path(); ctx.move_to(-100, 2000)
        for xx in range(-100, 1200, 40): ctx.line_to(xx, 960 - 80*wet + 18*math.sin(xx/80 + t*6))
        ctx.line_to(1200, 2000); ctx.close_path(); ctx.fill()
        for i in range(10): snowflake(ctx, 80 + i*105, 880 - 60*wet + 20*math.sin(t*3 + i), 22, t + i, 0.9*wet)
    label(ctx, 540, 300, 'ДАТЧИКИ НА ВЗВОДЕ', NAVY, tv, t, 56) if t < tw else None
    burst(ctx, 540, 330, 0.85, tl, t, 'ЛЕДЯНАЯ!', ICE, 2.0, 100)

def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.02 + 0.012*(t - t0), 540, 960, t)
    bathroom(ctx, 0)
    tg = T('градуснике') - 0.1; tn = T('ничего') - 0.1
    glass(ctx, 330, 1150, 1.6, 0.7)
    thermo(ctx, 760, 1000, 1.0, 0.5 + 0.015*math.sin(t*2))
    label(ctx, 540, 300, 'ВОДА ТАКАЯ ЖЕ', NAVY, tn, t, 62)
    check(ctx, 760, 560, 0.8, popin(t, tn + 0.3))

def s7(ctx, t):
    t0 = SC[6]; tp = T('перец') - 0.1; tj = T('жжёт') - 0.1; tz = T('жара') - 0.1
    cam(ctx, 1.02 + 0.015*(t - t0), 540, 960, t, 3*smooth((t - tj)/0.2))
    if t < tz - 0.05:
        bg_lab(ctx, '#3B3350', '#2A2438')
        pop_card(ctx, 540, 520, 560, 150, t0 + 0.05, t, 'ПОВОРОТ!', RED)
        chili(ctx, 540, 1030, 1.5*popin(t, tp), 0.2 + 0.1*math.sin(t*3), t)
    else:
        mouth_bg(ctx, t)
        x = 540
        nerve(ctx, [(x, SENS_Y - 80), (x, 900), (700, 760), (BRAIN_XY[0], BRAIN_XY[1] + 120)], t, smooth((t - tz - 0.5)/0.3), RED)
        opn = smooth((t - tz - 0.3)/0.4)
        sensor(ctx, x, SENS_Y, 130, t, opn, ORANGE, 'shock' if opn > 0.5 else 'calm', opn)
        brain(ctx, BRAIN_XY[0], BRAIN_XY[1], 1.05, t)
        chili(ctx, 230, 820, 0.7, -0.4, t)
        label(ctx, 270, 1240, 'ДАТЧИК ЖАРА', RED, tz, t, 50)
        if t > tj:
            for i in range(6):
                fx = 380 + i*60; fy = 260 - ((t*300 + i*70) % 200)
                setc(ctx, (ORANGE if i % 2 else YELLOW)[:3] + (0.9,)); circle(ctx, fx, fy, 26 - (i % 3)*5); ctx.fill()
        burst(ctx, 830, 230, 0.75, tj, t, 'ЖЖЁТ!', ORANGE, 1.4, 110)

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E4A6B', '#1E2E45')
    tn = T('нобелевскую') - 0.1
    person(ctx, 365, 1420, 0.8, SCI1, dict(la=(100, 30), smile=0.6))
    person(ctx, 715, 1420, 0.8, SCI2, dict(ra=(100, 30), smile=0.6))
    chili(ctx, 365 - 277, 1420 - 502 - 95, 0.45, -0.2, t, False)
    mint_leaf(ctx, 715 + 277, 1420 - 502 - 85, 0.42, 0.3, False, t)
    medal(ctx, 540, 640, 1.0, t, popin(t, tn))
    if t > tn: label(ctx, 540, 250, 'НОБЕЛЕВСКАЯ ПРЕМИЯ', hexc('#B07A10'), tn, t, 54)
    else: label(ctx, 540, 250, 'НАШЛИ ДАТЧИКИ', NAVY, t0 + 0.1, t, 56)

def s9(ctx, t):
    t0 = SC[8]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bathroom(ctx, 0.4)
    person(ctx, 540, 1460, 0.95, HERO, dict(smile=0.8, brow=0.2, ra=(150, 60)))
    hx, hy = head_c(540, 1460, 0.95)
    glass(ctx, hx + 175, hy + 200, 0.85, 0.6)
    mint_leaf(ctx, 220, 1000, 0.55, -0.4, True, t)
    snowflake(ctx, 880, 900, 46, t, 0.9)
    label(ctx, 540, 190, 'А У ТЕБЯ ЛЕДЯНАЯ?', NAVY, t0 + 0.05, t, 56); label(ctx, 540, 310, 'ПИШИ В КОММЕНТАХ', RED, T('пиши') - 0.1, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('почему'), T('стало'), PREV('ментол'), T('после'), PREV('градуснике', 0, 2), PREV('теперь'), PREV('учёные'), PREV('тебя', 0, 2))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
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
def _w(txt): return _md.textlength(txt.upper().replace('«', '').replace('»', '') + ' ', font=font(80))
GROUPS = []
cur = []; cw = 0
for w in WORDS:
    ww = _w(w['text'])
    if cur and (cw + ww > 970 or len(cur) == 3):
        GROUPS.append(cur); cur = []; cw = 0
    cur.append(w); cw += ww
    if w['text'].rstrip('»').endswith(('.', '?', '!', ',', ':')) or w.get('brk'):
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
    words = [w['text'].upper().replace('«', '').replace('»', '') for w in g]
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
