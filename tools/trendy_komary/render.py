"""Тренды: «Почему комары кусают именно тебя». Фирменный плоский стиль канала."""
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

# ================= «Почему комары кусают именно тебя» — scenes =================
KEYS = {'ТОЛЬКО', 'ТЕБЯ?', 'СЛУЧАЙНОСТЬ!', 'КРОВЬ,', 'ЯЙЦА,', 'ДЫХАНИЮ', 'ЗАПАХУ.', 'НЬЮ-ЙОРКЕ', 'ЧУЛКИ,', 'ВКУСНЕЕ.', 'ПОВОРОТ.', 'СТО', 'РАЗ',
        'СЛАДКОЙ', 'ЖИРНЫХ', 'КИСЛОТАХ', 'МАГНИТОМ', 'ГОДАМИ.', 'ИДЕАЛЬНЫЙ', 'ТВОИ.', 'КОГО', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
FR1 = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
FR2 = dict(top=hexc('#5FA8D3'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#C98A3A'))
MB = hexc('#6A5A78'); MB2 = hexc('#4A3E58'); NYL = hexc('#8A5A48'); NYL2 = hexc('#6B4234'); OIL = hexc('#F7CF52')

def mosq(ctx, x, y, s, t, flip=1, ph=0.0, lady=False, full=0.0, look=(-0.6, 0.2), happy=True, rot=0.0):
    """flat mosquito facing left (flip=-1: right)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); ctx.rotate(rot)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, MB2); ctx.set_line_width(8)
    for i, (x0, kx, ky, fx, fy) in enumerate(((-22, -62, 74, -78, 150), (2, 14, 88, -4, 168), (24, 84, 70, 96, 158))):
        sw = 5*math.sin(t*5 + i + ph); ctx.move_to(x0, 24); ctx.line_to(kx + sw, ky); ctx.line_to(fx + sw*2, fy); ctx.stroke()
    fl = math.sin(t*38 + ph)
    ctx.save(); ctx.translate(108, 44); ctx.rotate(0.36)        # abdomen
    ellipse(ctx, 0, 0, 100, 34 + 16*full); ctx.save(); ctx.clip()
    setc(ctx, MB); ctx.paint()
    if full > 0: setc(ctx, hexc('#C8382E')[:3] + (full,)); ctx.paint()
    setc(ctx, MB2[:3] + (0.75,))
    for k in range(-2, 4): ctx.rectangle(k*34 - 8, -60, 14, 120); ctx.fill()
    ctx.restore(); ctx.new_path(); ctx.restore()
    setc(ctx, MB2); ellipse(ctx, 4, -2, 50, 42); ctx.fill()
    for a0, al in ((-0.95, 0.5), (-0.6, 0.72)):                 # wings
        ctx.save(); ctx.translate(14, -30); ctx.rotate(a0 + 0.28*fl); setc(ctx, (0.88, 0.95, 1, al)); ellipse(ctx, 88, 0, 92, 27); ctx.fill(); ctx.restore()
    setc(ctx, MB2); ctx.set_line_width(11); ctx.move_to(-92, 6); ctx.line_to(-172, 54); ctx.stroke()
    ctx.set_line_width(6); ctx.move_to(-78, -38); ctx.curve_to(-92, -70, -112, -78, -134, -74); ctx.stroke(); ctx.move_to(-58, -42); ctx.curve_to(-62, -78, -80, -94, -100, -96); ctx.stroke()
    setc(ctx, MB); circle(ctx, -66, -8, 42); ctx.fill()
    for ex in (-86, -48):
        setc(ctx, WHITE); circle(ctx, ex, -16, 20); ctx.fill(); setc(ctx, DARK); circle(ctx, ex + look[0]*8, -16 + look[1]*8, 7); ctx.fill()
        if lady:
            setc(ctx, DARK); ctx.set_line_width(5)
            for q in (-0.5, 0, 0.5): ctx.move_to(ex + math.sin(q)*20, -16 - math.cos(q)*20); ctx.line_to(ex + math.sin(q)*32, -16 - math.cos(q)*32); ctx.stroke()
    if happy: setc(ctx, hexc('#5a1a1a')); ctx.move_to(-66, 10); ctx.curve_to(-60, 26, -44, 26, -38, 8); ctx.close_path(); ctx.fill()
    if lady:
        setc(ctx, RED)
        for sd in (-1, 1): ctx.move_to(-28, -52); ctx.line_to(-28 + sd*34, -74); ctx.line_to(-28 + sd*34, -32); ctx.close_path(); ctx.fill()
        circle(ctx, -28, -52, 10); ctx.fill()
    ctx.restore()

def swarm(ctx, pts, cx, s, t):
    """mosquitoes hovering around fixed points (no overlaps, faces stay visible)"""
    for i, (x, y) in enumerate(pts):
        mosq(ctx, x + 16*math.sin(t*2.6 + i*1.9), y + 14*math.sin(t*6 + i*2.3), s*(0.92 + 0.16*((i*37 % 10)/10)), t, 1 if x > cx else -1, i*1.3)

def bites(ctx, x, y, s, k=1.0):
    """red bumps on the face of person() with feet at (x, y)"""
    for dx, dy, r in ((-84, 42, 15), (78, 56, 17), (4, -34, 12), (-58, 82, 11), (98, 8, 12)):
        setc(ctx, hexc('#E0705A')); circle(ctx, x + dx*s, y + (-680 + dy)*s, r*s*k); ctx.fill()
        setc(ctx, RED); circle(ctx, x + dx*s, y + (-680 + dy)*s, r*0.45*s*k); ctx.fill()

def fire(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#6B4630'))
    for r in (-0.25, 0.25): ctx.save(); ctx.rotate(r); rrect(ctx, -110, -18, 220, 36, 16); ctx.fill(); ctx.restore()
    for col, k in (('#E8633A', 1.0), ('#F4A03C', 0.7), ('#FBE08A', 0.4)):
        h = 190*k*(1 + 0.08*math.sin(t*13 + k*5)); w = 80*k; sw = 14*math.sin(t*9 + k)
        setc(ctx, hexc(col)); ctx.move_to(0, -20 - h); ctx.curve_to(20 + sw, -20 - h*0.6, w + 10, -h*0.5, w, -20); ctx.curve_to(w*0.7, 14, -w*0.7, 14, -w, -20); ctx.curve_to(-w - 10, -h*0.5, -20 + sw, -20 - h*0.6, 0, -20 - h); ctx.fill()
    ctx.restore()

def tent(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#E8833A')); ctx.move_to(0, -330); ctx.line_to(270, 0); ctx.line_to(-270, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B85F26')); ctx.move_to(0, -330); ctx.line_to(90, 0); ctx.line_to(-90, 0); ctx.close_path(); ctx.fill(); ctx.restore()

def pines(ctx, y, cols=('#2F6B4F', '#3E8A58')):
    for i in range(-1, 9):
        x = i*150 + (i % 2)*30; h = 330 + (i*71 % 130); setc(ctx, hexc(cols[i % 2]))
        for k in range(3): ctx.move_to(x, y - h + k*80); ctx.line_to(x + 60 + k*26, y - h + 170 + k*90); ctx.line_to(x - 60 - k*26, y - h + 170 + k*90); ctx.close_path(); ctx.fill()

def stocking_arm(ctx, x, y, s, side, ang):
    """nylon over the forearm of person() drawn with the same arm angles"""
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = side*108 + math.sin(a1)*140, -520 + math.cos(a1)*140; hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    P = lambda u: (x + lerp(ex, hx, u)*s, y + lerp(ey, hy, u)*s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, SKIN); ctx.set_line_width(58*s); ctx.move_to(*P(0.1)); ctx.line_to(*P(1.0)); ctx.stroke(); circle(ctx, hx*s + x, hy*s + y, 32*s); ctx.fill()
    setc(ctx, NYL); ctx.set_line_width(70*s); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.move_to(*P(0.0)); ctx.line_to(*P(0.78)); ctx.stroke(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    nx, ny = math.cos(a2), -math.sin(a2); setc(ctx, NYL2); ctx.set_line_width(7*s)
    for k in range(5):
        px, py = P(0.2 + k*0.13); ctx.move_to(px - nx*30*s, py - ny*30*s); ctx.line_to(px + nx*30*s, py + ny*30*s); ctx.stroke()
    ctx.set_line_width(26*s); px, py = P(0.04); ctx.move_to(px - nx*32*s, py - ny*32*s); ctx.line_to(px + nx*32*s, py + ny*32*s); ctx.stroke()

def sock(ctx, x, y, s, col=NYL, col2=NYL2):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col); ctx.set_line_width(64); ctx.move_to(-10, -70); ctx.line_to(-10, 50); ctx.line_to(60, 62); ctx.stroke()
    setc(ctx, col2); rrect(ctx, -48, -112, 76, 36, 10); ctx.fill(); ctx.restore()

def heart(ctx, x, y, s, a=1.0):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, RED[:3] + (a,))
    ctx.move_to(0, 34); ctx.curve_to(-70, -10, -36, -56, 0, -22); ctx.curve_to(36, -56, 70, -10, 0, 34); ctx.fill(); ctx.restore()

def drop(ctx, x, y, r, col):
    setc(ctx, col); ctx.move_to(x, y - r*1.9); ctx.curve_to(x + r*0.35, y - r*1.1, x + r, y - r*0.6, x + r, y); ctx.new_path()
    ctx.move_to(x, y - r*1.9); ctx.curve_to(x + r*0.3, y - r*1.2, x + r, y - r*0.6, x + r, y); ctx.arc(x, y, r, 0, math.pi); ctx.curve_to(x - r, y - r*0.6, x - r*0.3, y - r*1.2, x, y - r*1.9); ctx.fill()
    setc(ctx, (1, 1, 1, 0.45)); ellipse(ctx, x - r*0.42, y - r*0.05, r*0.15, r*0.3); ctx.fill()

# s1: evening by the fire, only one is bitten
def s1(ctx, t):
    cam(ctx, 1.03 + 0.012*t, 540, 960, t)
    sky(ctx, '#2F4A78', '#F0A060', -400, 1500); pines(ctx, 1330, ('#23405A', '#2B4C63'))
    setc(ctx, hexc('#FBE9B0')); circle(ctx, 860, 430, 62); ctx.fill()
    setc(ctx, hexc('#35604A')); ctx.rectangle(-900, 1270, 2900, 1200); ctx.fill()
    person(ctx, 200, 1390, 0.80, FR1, dict(smile=0.8, look=(0.8, 0), la=(12, 8), ra=(18, -8)))
    person(ctx, 880, 1390, 0.80, FR2, dict(smile=0.8, look=(-0.8, 0), la=(18, -8), ra=(12, 8)))
    w = 14*math.sin(t*14)
    person(ctx, 540, 1405, 0.92, HERO, dict(flat=True, brow=0.9, look=(0.9*math.sin(t*6), -0.5), la=(140 + w, 30), ra=(140 - w, 30), sweat=True))
    bites(ctx, 540, 1405, 0.92)
    fire(ctx, 365, 1410, 0.55, t); fire(ctx, 715, 1410, 0.55, t + 3)
    swarm(ctx, ((300, 640), (430, 520), (585, 600), (770, 520), (800, 660), (470, 1010), (625, 1080)), 540, 0.42, t)
    if t < T('это') - 0.1: label(ctx, 540, 300, 'ПОЧЕМУ ТОЛЬКО Я?!', RED, 0.15, t, 72)
    else: label(ctx, 540, 300, 'НЕ СЛУЧАЙНОСТЬ!', RED, T('не') - 0.1, t, 72)

# s2: she needs blood for the eggs
def s2(ctx, t):
    t0 = SC[1]; u = t - t0; ty = T('чтобы') - 0.05
    cam(ctx, 1.0 + 0.02*u, 540, 900, t); bg_lab(ctx, '#3E7F86', '#23474F')
    kf = smooth((t - T('кровь') + 0.2)/0.5)
    mosq(ctx, 560, 800 + 14*math.sin(t*4), 2.25, t, 1, 0, lady=True, full=kf, look=(-0.4, 0.5))
    k = popin(t, T('кровь') - 0.1)
    if k > 0: drop(ctx, 170, 1090, 62*k, hexc('#D8352B'))
    if t > ty:                       # raft of eggs on water
        q = smooth((t - ty)/0.35); setc(ctx, hexc('#5FB8D8')); ctx.rectangle(-900, lerp(1900, 1310, q), 2900, 900); ctx.fill()
        setc(ctx, hexc('#8ED3EA')); rrect(ctx, 120, lerp(1940, 1390, q), 240, 14, 7); ctx.fill(); rrect(ctx, 760, lerp(1940, 1420, q), 200, 14, 7); ctx.fill()
        for i in range(9):
            kk = popin(t, T('отложить') - 0.1 + i*0.05)
            if kk > 0: setc(ctx, WHITE if i % 2 == 0 else hexc('#E6DCC4')); ellipse(ctx, 380 + i*41, 1300 - 10*(i % 2), 21*kk, 42*kk); ctx.fill()
    label(ctx, 540, 300, 'КРОВЬ НУЖНА САМКЕ', RED, T('нужна') - 0.1, t, 62) if t < T('отложить') - 0.15 else label(ctx, 540, 300, 'ДЛЯ ЯИЦ', NAVY, T('отложить') - 0.15, t, 72)

# s3: breath and smell
def s3(ctx, t):
    t0 = SC[2]; u = t - t0
    cam(ctx, 1.0 + 0.02*u, 540, 900, t); sky(ctx, '#4A3F78', '#C9788A', -400, 2100)
    setc(ctx, hexc('#3A3158')); ctx.rectangle(-900, 1340, 2900, 1100); ctx.fill()
    x, y, s = 300, 1400, 1.05; tb = T('дыханию') - 0.15; tz = T('запаху') - 0.15
    if t > tz:
        for k in range(3):
            for yy, xx in ((960, 470), (1130, 470)):
                a = ((t*0.9 + k/3) % 1); setc(ctx, OIL[:3] + (0.9*(1 - a),)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.new_path()
                for j in range(13): ctx.line_to(xx + a*330 + j*9, yy + 22*math.sin(j*0.7 + t*5))
                ctx.stroke()
    person(ctx, x, y, s, HERO, dict(look=(1, -0.2), brow=0.5, mouth=0.35 + 0.3*math.sin(t*8)**2))
    if t > tb:
        for k in range(5):
            a = ((t - tb)*0.8 + k/5) % 1.0
            if (t - tb)*0.8 + 0.2 < a: continue
            setc(ctx, (1, 1, 1, 0.75*(1 - a))); circle(ctx, 400 + a*360, 765 + 18*math.sin(k*2 + t*3) - a*40, 22 + 48*a); ctx.fill()
    mosq(ctx, 850 - 45*smooth(u/2), 800 + 24*math.sin(t*5), 1.2, t, 1, 0, lady=True, look=(-0.9, 0.1))
    label(ctx, 690, 560, 'ДЫХАНИЕ', NAVY, tb, t, 60); label(ctx, 730, 1270, 'ЗАПАХ', hexc('#B8860B'), tz, t, 60)
    label(ctx, 540, 300, 'КАК ОНА ИЩЕТ?', RED, t0 + 0.05, t, 66)

# s4: New York, nylon stockings on the arms
def s4(ctx, t):
    t0 = SC[3]; u = t - t0
    cam(ctx, 1.0 + 0.015*u, 540, 900, t); sky(ctx, '#7FB8DE', '#FBE3B8', -400, 1500)
    for i in range(-1, 9):
        h = 420 + (i*197 % 430); setc(ctx, hexc('#5E7F9C' if i % 2 else '#4C6A88')); ctx.rectangle(i*140 - 20, 1380 - h, 128, h); ctx.fill()
        setc(ctx, hexc('#F4D98A'))
        for r in range(int(h/90)):
            for c in (0, 1): ctx.rectangle(i*140 + 8 + c*46, 1400 - h + 20 + r*86, 26, 38); ctx.fill()
    setc(ctx, hexc('#8B97A3')); ctx.rectangle(-900, 1330, 2900, 1100); ctx.fill()
    x, y, s = 540, 1400, 1.10; ang = (72 + 3*math.sin(t*4), 88)
    person(ctx, x, y, s, FR1, dict(look=(0.9*math.sin(t*3), 0.2), brow=0.6, smile=0.5, la=ang, ra=ang))
    if t > T('носили') - 0.1:
        for sd in (-1, 1): stocking_arm(ctx, x, y, s, sd, ang)
    label(ctx, 540, 290, 'НЬЮ-ЙОРК, 2022', NAVY, t0 + 0.1, t, 62) if t < T('руках') - 0.1 else label(ctx, 540, 290, 'ЧУЛКИ НА РУКАХ', RED, T('руках') - 0.1, t, 66)

# s5: two-tube chamber
def s5(ctx, t):
    t0 = SC[4]; u = t - t0
    cam(ctx, 1.0 + 0.015*u, 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650')
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    def Y(w, col):
        ctx.push_group(); ctx.set_operator(cairo.OPERATOR_SOURCE); setc(ctx, col[:3] + (1,)); ctx.set_line_width(w)
        ctx.move_to(270, 560); ctx.line_to(540, 1060); ctx.line_to(810, 560); ctx.stroke(); ctx.move_to(540, 1010); ctx.line_to(540, 1420); ctx.stroke()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(col[3])
    Y(236, hexc('#CFE9F4')); Y(206, hexc('#8FC4DC'))
    for cx in (250, 830):
        setc(ctx, hexc('#CFE9F4')); rrect(ctx, cx - 165, 420, 330, 270, 34); ctx.fill(); setc(ctx, hexc('#F7FBFD')); rrect(ctx, cx - 148, 437, 296, 236, 24); ctx.fill()
    sock(ctx, 245, 560, 0.95, hexc('#7A8FA6'), hexc('#54687E')); sock(ctx, 825, 560, 0.95)
    for i in range(11):
        right = i != 4; v = min(u*0.62 + 0.38 - i*0.06, 0.97 - 0.052*(i - (i > 4))*right); ox = 46*(1 if i % 2 else -1)*right; oy = 0
        if v < 0.02: continue
        if v < 0.45: px, py = 540, lerp(1430, 1030, v/0.45)
        else: q = (v - 0.45)/0.55; px, py = lerp(540, 800 if right else 280, q), lerp(1030, 590, q)
        mosq(ctx, px + ox, py + oy + 8*math.sin(t*9 + i), 0.36, t, -1 if right else 1, i)
    if t > T('вкуснее') - 0.1:
        for i in range(3): heart(ctx, 720 + i*105, 395 - 12*math.sin(t*6 + i), 0.75*popin(t, T('вкуснее') - 0.1 + i*0.07))
    label(ctx, 540, 280, 'ЧЕЙ ЗАПАХ ВКУСНЕЕ?', RED, T('чей') - 0.1, t, 62) if t > T('чей') - 0.1 else label(ctx, 540, 280, 'КОМАРЫ ВЫБИРАЮТ', NAVY, t0 + 0.1, t, 62)

# s6: twist
def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300)
    burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

# s7: 100 times
def s7(ctx, t):
    t0 = SC[6]; u = t - t0
    cam(ctx, 1.0 + 0.012*u, 540, 900, t)
    setc(ctx, hexc('#E8A05A')); ctx.rectangle(-900, -400, 1440, 2900); ctx.fill(); setc(ctx, hexc('#5FA0B8')); ctx.rectangle(540, -400, 1500, 2900); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(534, -400, 12, 2900); ctx.fill()
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 270, 1400, 170, 26); ctx.fill(); ellipse(ctx, 810, 1400, 170, 26); ctx.fill()
    w = 12*math.sin(t*15)
    person(ctx, 270, 1400, 0.85, HERO, dict(flat=True, brow=0.9, look=(0.8*math.sin(t*7), -0.6), la=(20 + w, 10), ra=(20 - w, 10), sweat=True)); bites(ctx, 270, 1400, 0.85)
    person(ctx, 810, 1400, 0.85, FR2, dict(smile=0.9, look=(-0.9, 0.0)))
    ctx.save(); ctx.rectangle(-900, -400, 1434, 2900); ctx.clip(); n = int(clamp(4 + (t - t0)*8, 4, 10)); swarm(ctx, ((90, 640), (250, 600), (345, 1010), (185, 1090), (95, 820), (445, 790), (90, 480), (250, 450), (450, 960), (330, 1160)), 270, 0.35, t); ctx.restore()
    mosq(ctx, 930 + 10*math.sin(t*2), 640 + 20*math.sin(t*3), 0.36, t, 1, 0)
    if t > T('сто') - 0.12: burst(ctx, 540, 470, 1.25, T('сто') - 0.12, t, '×100', YELLOW, dur=9, size=120)

# s8: not sweet blood - fatty acids on the skin
def s8(ctx, t):
    t0 = SC[7]; u = t - t0; ts = T('а', 2) - 0.08
    cam(ctx, 1.0 + 0.012*u, 540, 900, t)
    if t < ts:
        bg_lab(ctx, '#7A3B52', '#3C1E30')
        drop(ctx, 540, 930, 210, hexc('#D8352B'))
        for ex in (-62, 62): setc(ctx, WHITE); circle(ctx, 540 + ex, 900, 42); ctx.fill(); setc(ctx, DARK); circle(ctx, 540 + ex, 905, 13); ctx.fill()
        for i, (x, y, r) in enumerate(((205, 1180, 0.2), (330, 1250, -0.15), (770, 1245, 0.12), (890, 1170, -0.25))):
            ctx.save(); ctx.translate(x, y); ctx.rotate(r); setc(ctx, hexc('#E3DCCB')); rrect(ctx, -52, -44, 104, 104, 14); ctx.fill(); setc(ctx, hexc('#FFFFFF')); rrect(ctx, -52, -56, 104, 96, 14); ctx.fill(); ctx.restore()
        k = popin(t, T('сладкой') - 0.05); xcross(ctx, 540, 890, 3.75, k, DARK); xcross(ctx, 540, 890, 3.5, k, YELLOW); label(ctx, 540, 300, 'СЛАДКАЯ КРОВЬ?', RED, T('дело') - 0.1, t, 66)
    else:
        sky(ctx, '#7FC0D8', '#D8EEF2', -400, 1100)
        setc(ctx, hexc('#F0C3A0')); ctx.rectangle(-900, 1080, 2900, 1400); ctx.fill(); setc(ctx, hexc('#E09E80')); ctx.rectangle(-900, 1290, 2900, 1200); ctx.fill()
        for i in range(5):                        # pores with oily drops
            px = 110 + i*215; setc(ctx, hexc('#B9705A')); ctx.move_to(px - 34, 1078); ctx.curve_to(px - 14, 1140, px - 22, 1200, px - 40, 1240); ctx.curve_to(px - 30, 1290, px + 30, 1290, px + 40, 1240); ctx.curve_to(px + 22, 1200, px + 14, 1140, px + 34, 1078); ctx.fill()
            setc(ctx, OIL); circle(ctx, px, 1238, 24); ctx.fill()
            k = popin(t, T('жирных') - 0.15 + i*0.06)
            if k > 0: setc(ctx, OIL); ellipse(ctx, px, 1068, 62*k, 34*k); ctx.fill(); setc(ctx, (1, 1, 1, 0.6)); ellipse(ctx, px - 22, 1054, 14*k, 7*k); ctx.fill()
            for j in range(2):
                a = (t*0.7 + j/2 + i*0.17) % 1; setc(ctx, OIL[:3] + (0.9*(1 - a)*k,)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
                for q in range(11): ctx.line_to(px + 14*math.sin(q*0.8 + t*5), 1010 - a*240 - q*8)
                ctx.stroke()
        mosq(ctx, 590, 640 + 18*math.sin(t*5), 1.25, t, 1, 0, lady=True, look=(-0.2, 0.9))
        for i in range(2): heart(ctx, 290 - i*80, 560 - i*70 + 10*math.sin(t*6 + i), 0.8*popin(t, T('кислотах') + i*0.1))
        label(ctx, 540, 300, 'ЖИРНЫЕ КИСЛОТЫ', hexc('#B8860B'), T('жирных') - 0.1, t, 66)

# s9: a magnet for years
def s9(ctx, t):
    t0 = SC[8]; u = t - t0; tm = T('комариным') - 0.1
    cam(ctx, 1.0 + 0.012*u, 540, 900, t); bg_lab(ctx, '#4F7FB5', '#2A4470')
    x, y, s = 540, 1400, 0.88
    person(ctx, x, y, s, HERO, dict(flat=True, brow=-0.6, look=(0, -0.9 if t > tm else 0.3), lid=0.3, la=(14, 8), ra=(14, 8))); bites(ctx, x, y, s)
    k = popin(t, tm)
    if k > 0:
        for i in range(10):
            sd = -1 if i % 2 else 1; ph = (t*0.75 + i*0.137) % 1; r = lerp(620, 235, ph); yy = 560 + (i//2)*110 + 12*math.sin(t*8 + i)
            mosq(ctx, 540 + sd*r, lerp(yy, 700, ph*0.5), 0.36, t, sd, i)
        ctx.save(); ctx.translate(540, 600); ctx.scale(k, k)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT); setc(ctx, RED); ctx.set_line_width(64); ctx.new_path(); ctx.move_to(-95, -110); ctx.line_to(-95, -40); ctx.arc_negative(0, -40, 95, math.pi, 0); ctx.line_to(95, -110); ctx.stroke()
        setc(ctx, hexc('#E8EAEE')); ctx.rectangle(-127, -150, 64, 52); ctx.fill(); ctx.rectangle(63, -150, 64, 52); ctx.fill(); ctx.restore()
    ty = T('остаёшься') - 0.1
    if t < ty: label(ctx, 540, 300, 'МАГНИТ ДЛЯ КОМАРОВ', RED, tm + 0.1, t, 62)
    else:
        n = min(3, 1 + int((t - ty)/0.3)); label(ctx, 540, 300, ('ГОД…', 'ДВА ГОДА…', 'ГОДАМИ!')[n - 1], RED, ty, t, 72)

# s10: the ideal hiking friend
def s10(ctx, t):
    t0 = SC[9]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    sky(ctx, '#5FB4E0', '#D8F0F4', -400, 1500); cloud(ctx, 40, 470, 0.8); cloud(ctx, 830, 520, 0.7); pines(ctx, 1200)
    setc(ctx, hexc('#6BB36A')); ctx.rectangle(-900, 1180, 2900, 1300); ctx.fill(); tent(ctx, 820, 1260, 1.05)
    person(ctx, 190, 1390, 0.80, FR1, dict(smile=0.9, look=(0.9, -0.1), la=(12, 8), ra=(150 + 6*math.sin(t*8), 8)))
    person(ctx, 890, 1390, 0.80, FR2, dict(smile=0.9, look=(-0.9, -0.1), ra=(12, 8), la=(150 + 6*math.sin(t*8 + 1), 8)))
    person(ctx, 540, 1405, 0.88, HERO, dict(flat=True, brow=-0.5, look=(0, 0), lid=0.4, la=(12, 6), ra=(12, 6))); bites(ctx, 540, 1405, 0.88)
    tv = T('все') - 0.1; swarm(ctx, ((390, 600), (560, 560), (700, 630), (470, 990), (620, 1060), (250, 530), (840, 530), (560, 430), (460, 1150), (385, 450), (720, 440))[:11 if t > tv else 6], 540, 0.38, t)
    label(ctx, 540, 290, 'ИДЕАЛЬНЫЙ ДРУГ', GREEN, T('идеальный') - 0.1, t, 66) if t < tv else label(ctx, 540, 290, 'ВСЕ КОМАРЫ ТВОИ', RED, tv, t, 66)

# s11: CTA
def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t); day_sky(ctx, t); hills(ctx); f = 5*math.sin(t*7)
    person(ctx, 205, 1400, 0.80, FR1, dict(look=(0.9, -0.5), brow=0.5, mouth=0.4, ra=(48 + f, 45), la=(12, 8)))
    person(ctx, 875, 1400, 0.80, HERO, dict(look=(-0.9, -0.5), smile=0.7, la=(48 - f, 45), ra=(12, 8)))
    mosq(ctx, 530 + 25*math.sin(t*1.6), 690 + 14*math.sin(t*5), 0.95, t, 1, 0, lady=True, look=(math.sin(t*3), 0.5))
    label(ctx, 540, 300, 'КОГО КУСАЮТ У ВАС?', RED, t0 + 0.05, t, 64); label(ctx, 540, 450, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 52)

SC = [0.0, T('комарихе') - 0.06, T('и') - 0.08, T('в') - 0.06, T('а', 1) - 0.08, T('и', 2) - 0.06, T('один') - 0.06, T('похоже') - 0.08,
      T('и', 3) - 0.06, T('зато') - 0.1, T('а', 3) - 0.1]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11))]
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
