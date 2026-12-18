"""Тренды: «Почему дёргаешься, когда засыпаешь» (гипнический рывок). Фирменный плоский стиль канала."""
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

# ---------- s1: hook — the song won't stop ----------
# ================= «Почему дёргаешься, когда засыпаешь» — scenes =================
KEYS = {'ПАДАЕШЬ!', 'ДЁРНУЛСЯ', 'КРОВАТИ.', 'СЕМИ', 'ДЕСЯТИ.', 'ГИПНИЧЕСКИЙ', 'РЫВОК.', 'РАССЛАБЛЯЮТСЯ.', 'МОЗГ', 'ПАДАЕМ!', 'ТРЕВОГУ:',
        'ДЕРЖИСЬ!', 'ПОВОРОТ.', 'МИЛЛИОНЫ', 'ДЕРЕВЬЯХ.', 'ВЕТКИ.', 'ВЫЖИЛ.', 'ГИПОТЕЗА,', 'КОФЕ,', 'НЕРВНИЧАЕТ', 'ВЫСЫПАЕТСЯ.',
        'БЕЗОПАСНО.', 'КОММЕНТАРИЯХ.'}
PJ = dict(top=hexc('#E8833A'), pants=hexc('#C96A3A'), shoes=hexc('#E8B48F'), hair=hexc('#2A1A12'))
PJ2 = dict(top=hexc('#4FA36B'), pants=hexc('#3C7D52'), shoes=hexc('#E8B48F'), hair=hexc('#5A3A22'))
NAVY = hexc('#2E4A6B'); DARK = hexc('#141414')
FUR = hexc('#7A4E30'); FUR2 = hexc('#5F3B23'); FACE = hexc('#DDAE82')
BARK = hexc('#6B4630'); BARK2 = hexc('#553624'); LEAF = hexc('#3E7D4F'); LEAF2 = hexc('#4FA36B')

def moon(ctx, x, y, r, bg):
    # real crescent path (no masking circle, works on gradients)
    setc(ctx, hexc('#F1E6CF')); d = 0.55*r; rr = 0.88*r
    a = (r*r + d*d - rr*rr)/(2*d); th = math.acos(a/r); ph = math.atan2(math.sqrt(r*r - a*a), a - d)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4); ctx.new_path()
    ctx.arc(0, 0, r, th, 2*math.pi - th); ctx.arc_negative(d, 0, rr, 2*math.pi - ph, ph); ctx.close_path(); ctx.fill(); ctx.restore()

def stars(ctx, t, n=60, seed=3, ymax=2000):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, ymax); r = rnd.uniform(2, 6)
        setc(ctx, (1, 1, 1, 0.5 + 0.4*math.sin(t*3 + i))); circle(ctx, x, y, r); ctx.fill()

def bed_top(ctx, t, pose, outfit=PJ, dx=0.0, dy=0.0, blanket=0.0):
    """bed seen from above: head on the pillow, blanket over the body"""
    setc(ctx, hexc('#3A3158')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#453B68'))
    for i in range(-3, 9): ctx.rectangle(i*180, -400, 8, 2800); ctx.fill()
    setc(ctx, hexc('#57446F')); ellipse(ctx, 540, 1120, 520, 520); ctx.fill()          # rug
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, 232, 420, 640, 1030, 50); ctx.fill()
    setc(ctx, hexc('#8A5A35')); rrect(ctx, 210, 400, 660, 1030, 46); ctx.fill()
    setc(ctx, hexc('#6E4629')); rrect(ctx, 210, 400, 660, 90, 40); ctx.fill()
    setc(ctx, hexc('#E9E2D4')); rrect(ctx, 245, 480, 590, 920, 36); ctx.fill()
    setc(ctx, hexc('#CFC6B6')); rrect(ctx, 322, 528, 436, 250, 80); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, 322, 516, 436, 250, 80); ctx.fill()
    s = 0.86; hx, hy = 540 + dx, 660 + dy
    person(ctx, hx, hy + 680*s, s, outfit, pose)
    by = 905 + blanket
    setc(ctx, hexc('#3F7FB0')); rrect(ctx, 232, by, 616, 1420 - by, 44); ctx.fill()
    setc(ctx, hexc('#7FB8DE')); rrect(ctx, 232, by, 616, 90, 40); ctx.fill()
    setc(ctx, hexc('#5394C4'))
    for i, (px, py) in enumerate(((350, 130), (540, 190), (730, 130), (350, 300), (730, 300), (540, 390))):
        if by + py + 30 < 1410: circle(ctx, px, by + py, 26); ctx.fill()

def bolt(ctx, x, y, s, a=1.0, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); setc(ctx, YELLOW[:3] + (a,))
    for i, (px, py) in enumerate(((20, -110), (-45, 15), (-5, 15), (-25, 110), (50, -25), (8, -25))):
        (ctx.move_to if i == 0 else ctx.line_to)(px, py)
    ctx.close_path(); ctx.fill(); ctx.restore()

def heart(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, RED)
    ctx.move_to(0, 60); ctx.curve_to(-110, -20, -60, -90, 0, -35); ctx.curve_to(60, -90, 110, -20, 0, 60); ctx.fill(); ctx.restore()

def limb(ctx, pts, w, col):
    setc(ctx, col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def ape(ctx, x, y, s, hands, feet, look=(0, 0), closed=False, mouth=0.0, smile=0.0, rot=0.0, behind=False):
    """tree ancestor. origin = pelvis; hands/feet are local targets [(elbow, hand), ...]"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for (kn, ft), sx in zip(feet, (-45, 45)):
        limb(ctx, [(sx, -10), kn, ft], 58, FUR2); setc(ctx, FACE); ellipse(ctx, ft[0], ft[1], 40, 24); ctx.fill()
    setc(ctx, FUR); rrect(ctx, -100, -250, 200, 290, 90); ctx.fill()
    setc(ctx, FACE); ellipse(ctx, 0, -95, 62, 90); ctx.fill()
    hy = -340
    for sx in (-1, 1):
        setc(ctx, FUR2); circle(ctx, sx*122, hy + 5, 38); ctx.fill(); setc(ctx, FACE); circle(ctx, sx*122, hy + 5, 22); ctx.fill()
    setc(ctx, FUR); circle(ctx, 0, hy, 122); ctx.fill()
    setc(ctx, FACE); circle(ctx, -40, hy - 5, 52); ctx.fill(); circle(ctx, 40, hy - 5, 52); ctx.fill(); ellipse(ctx, 0, hy + 52, 78, 56); ctx.fill()
    for ex in (-40, 40):
        if closed:
            setc(ctx, HAIR); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(ex, hy - 14, 24, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
        else:
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, hy - 6, 32, 36); ctx.fill()
            setc(ctx, DARK); circle(ctx, ex + look[0]*12, hy - 6 + look[1]*12, 9); ctx.fill()
    setc(ctx, FUR2); circle(ctx, -10, hy + 36, 6); ctx.fill(); circle(ctx, 10, hy + 36, 6); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if smile > 0: ctx.move_to(-38, hy + 60); ctx.curve_to(-20, hy + 60 + 34*smile, 20, hy + 60 + 34*smile, 38, hy + 60); ctx.close_path(); ctx.fill()
    else: ellipse(ctx, 0, hy + 72, 18 + 8*mouth, 5 + 22*mouth); ctx.fill()
    for (el, hd), sx in zip(hands, (-88, 88)):
        limb(ctx, [(sx, -205), el, hd], 54, FUR); setc(ctx, FACE); circle(ctx, hd[0], hd[1], 30); ctx.fill()
    ctx.restore()

def leaves(ctx, x, y, s, t, seed=1):
    rnd = random.Random(seed)
    for i in range(11):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 150)
        setc(ctx, LEAF if i % 2 else LEAF2)
        circle(ctx, x + (math.cos(a)*r*1.5 + 5*math.sin(t*1.5 + i))*s, y + math.sin(a)*r*0.8*s, rnd.uniform(70, 110)*s); ctx.fill()

BR_Y = 1010
def jungle(ctx, t):
    sky(ctx, '#2A2350', '#B8613F', -400, 2100)
    stars(ctx, t, 40, 5, 700); moon(ctx, 430, 450, 62, '#39294F')
    setc(ctx, hexc('#4A3248'))
    for i in range(7): ellipse(ctx, -60 + i*200, 1560, 190, 170 + 50*(i % 3)); ctx.fill()
    setc(ctx, hexc('#2F2A33')); ctx.rectangle(-900, 1560, 2900, 900); ctx.fill()
    # trunk and branch
    setc(ctx, BARK); ctx.move_to(60, 2300); ctx.curve_to(150, 1500, 130, 700, 120, -400); ctx.line_to(330, -400); ctx.curve_to(310, 700, 320, 1500, 420, 2300); ctx.close_path(); ctx.fill()
    setc(ctx, BARK2)
    for yy in (300, 620, 1230, 1480): rrect(ctx, 190, yy, 22, 120, 11); ctx.fill()

def branch(ctx, t):
    setc(ctx, BARK); ctx.move_to(250, BR_Y - 10); ctx.curve_to(500, BR_Y - 5, 750, BR_Y + 10, 1000, BR_Y - 40)
    ctx.line_to(1000, BR_Y - 10); ctx.curve_to(750, BR_Y + 70, 500, BR_Y + 80, 250, BR_Y + 90); ctx.close_path(); ctx.fill()
    leaves(ctx, 1010, BR_Y - 40, 0.75, t, 2); leaves(ctx, 180, 130, 1.5, t, 4)

# ---------- s1: almost asleep ----------
def s1(ctx, t):
    cam(ctx, 1.08 + 0.03*t, 540, 860, t)
    bed_top(ctx, t, dict(blink=True, smile=0.25, la=(10, 0), ra=(10, 0)), dy=4*math.sin(t*2))
    zzz(ctx, 700, 560, t, 1.0, 1.3)

# ---------- s2: falling ----------
def s2(ctx, t):
    t0 = SC[1]; u = t - t0
    cam(ctx, 1.0 + 0.1*u, 540, 900, t, shake=10)
    sky(ctx, '#141A3C', '#4A3B8A', -400, 2400)
    rnd = random.Random(9)
    for i in range(34):
        x = rnd.uniform(-80, 1160); L = rnd.uniform(120, 320); sp = rnd.uniform(2200, 3400)
        y = 2300 - ((rnd.uniform(0, 2800) + sp*u) % 2800)
        setc(ctx, (1, 1, 1, 0.25)); rrect(ctx, x, y, 10, L, 5); ctx.fill()
    for i in range(3):
        y = 2500 - ((i*1000 + 2600*u) % 3000); cloud(ctx, (40, 760, 260)[i], y, 1.0, hexc('#5A4FA0'))
    ctx.save(); ctx.translate(540, 900); ctx.rotate(0.35*math.sin(u*5 + 0.6)); ctx.translate(-540, -900)
    f = 12*math.sin(t*30)
    person(ctx, 540, 1250, 0.95, PJ, dict(la=(140 + f, 25), ra=(140 - f, 25), mouth=1.0, brow=-1.0, look=(0, 0.7)))
    ctx.restore()

# ---------- s3: jolt, heart pounding, just in bed ----------
def s3(ctx, t):
    t0 = SC[2]; u = t - t0
    j = math.exp(-u*2.2)
    cam(ctx, 1.16 - 0.05*smooth(u/3), 540, 860, t, shake=40*j)
    calm = smooth((t - T('просто') + 0.2)/0.5)
    f = 25*j*math.sin(u*40)
    bed_top(ctx, t, dict(la=(lerp(105, 30, calm) + f, lerp(50, 5, calm)), ra=(lerp(105, 30, calm) - f, lerp(50, 5, calm)), mouth=lerp(0.9, 0.15, calm),
                         brow=-0.8, sweat=True, look=(0.8*math.sin(t*5)*calm, 0)), dy=-25*j, blanket=70*(1 - j)*(1 - calm) + 15)
    if t < T('сердце') - 0.1:
        a = 1 - smooth((u - 0.6)/0.4)
        bolt(ctx, 130, 640, 1.2, a); bolt(ctx, 950, 640, 1.2, a, -1)
    if t > T('сердце') - 0.1:
        k = popin(t, T('сердце') - 0.1); b = 1 + 0.2*abs(math.sin(t*9))
        heart(ctx, 900, 560, 1.15*k*b)
        for r in (0, 1):
            ph = (t*2.8 + r*0.5) % 1.0
            setc(ctx, RED[:3] + ((1 - ph)*0.6*k,)); ctx.set_line_width(8); circle(ctx, 900, 552, 90 + 70*ph); ctx.stroke()

# ---------- s4: 7 of 10 ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    cols = ['#E8833A', '#4FA36B', '#5FA8D3', '#D9483B', '#F4BE3C', '#B5654A', '#7AAE3E']; hairs = ['#2A1A12', '#5A3A22', '#1E1B1A']
    st = T('семи') - 0.7
    for i in range(10):
        x = 164 + (i % 5)*188; y = 980 + (i//5)*390; on = i < 7 and t > st + i*0.12
        if i < 7:
            u = t - (st + i*0.12); hop = 45*math.sin(math.pi*clamp(u/0.3)) if on else 0
            o = dict(top=hexc(cols[i]), pants=NAVY, shoes=DARK, hair=hexc(hairs[i % 3]))
            if on:
                setc(ctx, YELLOW[:3] + (0.22,)); circle(ctx, x, y - 170, 100); ctx.fill()
                person(ctx, x, y - hop, 0.4, o, dict(la=(150, 12), ra=(150, 12), mouth=0.8, brow=-0.6))
            else: person(ctx, x, y, 0.4, o, dict(look=(0, 0)))
        else:
            o = dict(top=hexc('#6A6478'), pants=hexc('#4A4558'), shoes=hexc('#2A2735'), hair=hexc('#3A3548'))
            person(ctx, x, y, 0.4, o, dict(look=(-0.8, 0)))
    pop_card(ctx, 540, 400, 620, 190, T('семи') - 0.15, t, 'ПОЧТИ 7 ИЗ 10', RED, size1=80)

# ---------- s5: the name ----------
def s5(ctx, t):
    t0 = SC[4]
    tw = T('рывок') - 0.1; j = math.exp(-max(0, t - tw)*3) if t > tw else 0
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t, shake=26*j)
    bg_lab(ctx, '#4A3358', '#2A2036')
    f = 30*j*math.sin(t*45)
    aw = t > tw
    person(ctx, 540, 1400 - 60*j, 0.88, PJ, dict(blink=not aw, la=((110 + f) if aw else 12, 35 if aw else 5), ra=((110 - f) if aw else 12, 35 if aw else 5),
                                                mouth=0.9 if aw else 0.0, brow=-0.8 if aw else 0))
    if aw:
        bolt(ctx, 150, 800, 1.2*popin(t, tw)); bolt(ctx, 930, 800, 1.2*popin(t, tw), 1.0, -1)
    else: zzz(ctx, 700, 760, t, 1.0, 1.2)
    pop_card(ctx, 540, 330, 820, 170, T('гипнический') - 0.12, t, 'ГИПНИЧЕСКИЙ', NAVY, size1=92)
    pop_card(ctx, 540, 530, 520, 170, tw, t, 'РЫВОК', RED, size1=100)

# ---------- s6: muscles relax ----------
def gauge(ctx, x, y, h, v, col):
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, x - 62, y - 2, 140, h + 14, 34); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, x - 70, y - 10, 140, h + 20, 34); ctx.fill()
    setc(ctx, hexc('#D8D2C6')); rrect(ctx, x - 54, y + 6, 108, h - 12, 24); ctx.fill()
    hh = max(40, (h - 12)*v); setc(ctx, col); rrect(ctx, x - 54, y + h - 6 - hh, 108, hh, 24); ctx.fill()

def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    sky(ctx, '#232A52', '#3B3566', -400, 2400); stars(ctx, t, 40, 3, 900); moon(ctx, 880, 300, 60, '#262C55')
    k = smooth((t - T('мышцы') + 0.1)/1.1)
    ctx.save(); ctx.translate(400, 1400); ctx.rotate(0.05*k*math.sin(t*1.5)); ctx.translate(-400, -1400)
    person(ctx, 400, 1400, 0.95, PJ, dict(la=(lerp(60, 4, k), lerp(60, 2, k)), ra=(lerp(60, 4, k), lerp(60, 2, k)), lid=0 if k > 0.75 else 1.0*k, blink=k > 0.75,
                                         bow=0.0, mouth=0.1))
    ctx.restore()
    gauge(ctx, 850, 620, 640, 1 - 0.88*k, GREEN if k < 0.5 else (YELLOW if k < 0.8 else RED))
    label(ctx, 850, 520, 'МЫШЦЫ', NAVY, T('мышцы') - 0.15, t, 50)
    if k > 0.8: zzz(ctx, 560, 700, t, 1.0, 1.2)

# ---------- s7/s8: the brain at the control desk ----------
def desk(ctx, t, alarm, press, mood):
    wall = ('#5A2230', '#34161F') if alarm and math.sin(t*14) > 0 else (('#4A2233', '#2A1620') if alarm else ('#2C3358', '#1C2038'))
    sky(ctx, wall[0], wall[1], -400, 2400)
    # monitor with the body
    setc(ctx, hexc('#15182A')); rrect(ctx, 250, 250, 580, 480, 40); ctx.fill()
    setc(ctx, hexc('#7A2A30' if alarm else '#27506B')); rrect(ctx, 280, 280, 520, 420, 24); ctx.fill()
    ctx.save(); rrect(ctx, 280, 280, 520, 420, 24); ctx.clip()
    fall = mood == 'fall'
    if fall:
        for i in range(9):
            yy = 720 - ((i*97 + t*900) % 520); setc(ctx, (1, 1, 1, 0.3)); rrect(ctx, 310 + i*56, yy, 8, 90, 4); ctx.fill()
        ctx.save(); ctx.translate(540, 490); ctx.rotate(0.35*math.sin(t*7)); ctx.translate(-540, -490)
        person(ctx, 540, 655, 0.44, PJ, dict(la=(140, 20), ra=(140, 20), mouth=1.0, brow=-1)); ctx.restore()
    else:
        person(ctx, 540, 690, 0.46, PJ, dict(blink=True, la=(4, 0), ra=(4, 0)))
        sy = 290 + (t*260 % 400); setc(ctx, (0.6, 0.95, 1, 0.5)); ctx.rectangle(280, sy, 520, 8); ctx.fill()
    ctx.restore()
    # brain operator
    by = 1010 + (8*math.sin(t*25) if alarm else 5*math.sin(t*2))
    hx = 800; hyy = 1190 + 22*press
    limb(ctx, [(650, by + 40), (760, by + 10 + 30*press), (hx, hyy - 20)], 30, BRAIN2)
    limb(ctx, [(430, by + 40), (340, by + 90), (300, 1225)], 30, BRAIN2)
    brain(ctx, 540, by, 1.15, t)
    if mood == 'sleepy':
        for ex in (-35, 35):
            setc(ctx, BRAIN2); ctx.rectangle(540 + (ex - 25)*1.15, by - 32, 58, 34); ctx.fill()
    if alarm:
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 540, by + 62, 24, 20); ctx.fill()
    # desk
    setc(ctx, hexc('#55506E')); rrect(ctx, 100, 1230, 880, 240, 40); ctx.fill()
    setc(ctx, hexc('#6C6788')); rrect(ctx, 100, 1230, 880, 60, 30); ctx.fill()
    for i in range(5):
        on = (int(t*6) + i) % 3 == 0; setc(ctx, (YELLOW if on else hexc('#3E3A54'))); circle(ctx, 190 + i*90, 1370, 26); ctx.fill()
    setc(ctx, hexc('#2A2735')); rrect(ctx, 700, 1205, 200, 50, 20); ctx.fill()
    setc(ctx, RED); rrect(ctx, 725, 1165 + 26*press, 150, 60 - 20*press, 24); ctx.fill()
    for (el, hd) in (((0, 0), (hx, hyy - 40)), ((0, 0), (300, 1225))):
        setc(ctx, BRAIN); circle(ctx, hd[0], hd[1], 28); ctx.fill()
    if alarm:
        for sx in (130, 950):
            setc(ctx, (1, 0.35, 0.3, 0.25 + 0.2*math.sin(t*14))); circle(ctx, sx, 330, 110); ctx.fill()
            setc(ctx, RED); ctx.new_path(); ctx.arc(sx, 350, 55, math.pi, 2*math.pi); ctx.close_path(); ctx.fill(); setc(ctx, hexc('#2A2735')); rrect(ctx, sx - 65, 348, 130, 26, 10); ctx.fill()

def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    tn = T('он') - 0.1
    desk(ctx, t, False, 0.0, 'sleepy' if t < tn else 'ok')
    label(ctx, 540, 190, 'МОЗГ ЕЩЁ НЕ СПИТ' if t < T('тело') - 0.15 else 'ТЕЛО ОБМЯКЛО', NAVY, t0 + 0.1 if t < T('тело') - 0.15 else T('тело') - 0.15, t, 56)

def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.02 + 0.015*(t - t0), 540, 900, t, shake=12)
    p = smooth((t - T('держись') + 0.12)/0.1)
    desk(ctx, t, True, p, 'fall')
    label(ctx, 540, 190, 'МЫ ПАДАЕМ!', RED, T('падаем') - 0.1, t, 64)
    burst(ctx, 800, 930, 0.95, T('держись') - 0.05, t, 'ДЕРЖИСЬ!', YELLOW, dur=4, size=80)

# ---------- s9: twist, millions of years ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    sky(ctx, '#3A2350', '#B8613F', -400, 2300)
    tr = T('возможно') - 0.15
    if t < tr:
        burst(ctx, 540, 820, 1.6, t0, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90); return
    cx, cy = 540, 860
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, cx + 10, cy + 16, 330); ctx.fill()
    setc(ctx, hexc('#8A5A35')); circle(ctx, cx, cy, 330); ctx.fill()
    setc(ctx, WHITE); circle(ctx, cx, cy, 285); ctx.fill()
    setc(ctx, hexc('#2A2438'))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(12):
        a = i*math.pi/6; ctx.set_line_width(14 if i % 3 == 0 else 7)
        ctx.move_to(cx + math.cos(a)*235, cy + math.sin(a)*235); ctx.line_to(cx + math.cos(a)*260, cy + math.sin(a)*260); ctx.stroke()
    a = -(t - tr)*9
    ctx.set_line_width(22); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a/6 - 1)*140, cy + math.sin(a/6 - 1)*140); ctx.stroke()
    ctx.set_line_width(13); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a)*205, cy + math.sin(a)*205); ctx.stroke()
    setc(ctx, RED); circle(ctx, cx, cy, 24); ctx.fill()
    # rewind arrows
    for sx in (-1, 0):
        setc(ctx, YELLOW); x = 540 + sx*90 + 10*math.sin(t*8) + 45
        ctx.move_to(x - 45, 400); ctx.line_to(x + 35, 345); ctx.line_to(x + 35, 455); ctx.close_path(); ctx.fill()
    pop_card(ctx, 540, 1290, 800, 170, T('миллионы') - 0.15, t, 'МИЛЛИОНЫ ЛЕТ', RED, size1=90)

# ---------- s10: ancestors sleep in trees, one falls ----------
def s10(ctx, t):
    t0 = SC[9]
    cam(ctx, 1.0 + 0.012*(t - t0), 560, 940, t)
    jungle(ctx, t)
    tf = T('полетел') - 0.1; tr = T('расслабился') - 0.1
    rel = smooth((t - tr)/1.2)
    if t < tf:
        branch(ctx, t)
        ape(ctx, 620, BR_Y - 40, 0.95, [((-150, -110), (-70, -20)), ((150, -110), (70, -20))], [((-90, 60), (-70, 170)), ((90, 60), (70, 170))],
            closed=True, mouth=0.1, rot=0.04*math.sin(t*1.6) + 0.38*rel)
        zzz(ctx, 760, 560, t, 1.0, 1.3)
        label(ctx, 540, 250, 'СПАЛИ НА ДЕРЕВЬЯХ', NAVY, T('спали') - 0.1, t, 54)
    else:
        u = t - tf
        branch(ctx, t)
        ape(ctx, 650 - 110*u, BR_Y - 60 + 120*u + 520*u*u, 0.9, [((-190, -260), (-230, -380)), ((190, -260), (230, -380))], [((-130, 60), (-190, 130)), ((130, 60), (190, 130))],
            look=(0, 0.8), mouth=1.0, rot=0.38 - 0.75*u)
        rnd = random.Random(4)
        for i in range(9):
            lx = 560 + rnd.uniform(-200, 320); ly = BR_Y - 40 + rnd.uniform(-60, 60) + u*rnd.uniform(90, 260)
            setc(ctx, LEAF2 if i % 2 else YELLOW); ctx.save(); ctx.translate(lx, ly); ctx.rotate(u*3 + i); ellipse(ctx, 0, 0, 26, 12); ctx.fill(); ctx.restore()

# ---------- s11: the one who jerked survived ----------
def s11(ctx, t):
    t0 = SC[10]; u = t - t0
    j = math.exp(-max(0, t - T('дёрнулся') + 0.1)*3) if t > T('дёрнулся') - 0.1 else 0
    cam(ctx, 1.0 + 0.012*u, 560, 1150, t, shake=22*j)
    jungle(ctx, t); branch(ctx, t)
    ok = t > T('выжил') - 0.15
    sw = 0.10*math.sin(u*3.2)
    bx, by = 620, BR_Y + 35
    ctx.save(); ctx.translate(bx, by); ctx.rotate(sw)
    ape(ctx, 0, 440, 0.82, [((-135, -380), (-105, -540)), ((135, -380), (105, -540))], [((-80, 80), (-60, 170)), ((80, 80), (60, 170))],
        look=(0, -0.6 if not ok else 0), mouth=0.8 if not ok else 0, smile=1.0 if ok else 0)
    ctx.restore()
    if not ok:
        bolt(ctx, 400, 1290, 1.0*popin(t, T('дёрнулся') - 0.1)); bolt(ctx, 900, 1290, 1.0*popin(t, T('дёрнулся') - 0.1), 1, -1)
    check(ctx, 900, 800, 1.2, popin(t, T('выжил') - 0.15))
    label(ctx, 560, 620, 'УСПЕЛ СХВАТИТЬСЯ', NAVY, T('вовремя') - 0.1, t, 54)

# ---------- s12: it is a hypothesis ----------
def s12(ctx, t):
    t0 = SC[11]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#35506B', '#22303F')
    person(ctx, 540, 1400, 0.95, SCI, dict(la=(50, 60), ra=(50, 60), look=(0.7*math.sin(t*2), -0.5), brow=0.6, flat=True))
    for i, (x, y, sz) in enumerate(((190, 700, 190), (880, 660, 230), (150, 1080, 130), (940, 1050, 140))):
        k = popin(t, T('точного') - 0.15 + 0.15*i)
        if k > 0: mtext(ctx, '?', x, y + 12*math.sin(t*3 + i), int(max(2, sz*k)), YELLOW)
    pop_card(ctx, 540, 400, 660, 170, T('гипотеза') - 0.12, t, 'ГИПОТЕЗА', RED, size1=96)

# ---------- s13: coffee, nerves, lack of sleep ----------
def row(ctx, y, t_in, t, txt, icon):
    if t < t_in: return
    k = popin(t, t_in)
    ctx.save(); ctx.translate(540, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -422, -118, 860, 260, 50); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -430, -130, 860, 260, 50); ctx.fill()
    ctx.save(); ctx.translate(-290, 0); icon(ctx, t); ctx.restore()
    sz = _fit(txt, 76, 500); mtext(ctx, txt, 125, sz*0.36, sz, hexc('#2A2438'))
    ctx.restore()
def ic_cup(ctx, t):
    setc(ctx, RED); ctx.set_line_width(20); ctx.new_path(); ctx.arc(62, 10, 34, -math.pi/2, math.pi/2); ctx.stroke()
    rrect(ctx, -70, -35, 135, 120, 30); ctx.fill(); setc(ctx, hexc('#4A2A1A')); ellipse(ctx, -2, -32, 58, 16); ctx.fill()
    setc(ctx, hexc('#B8B4AC')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-30, 25):
        ctx.move_to(dx, -58); ctx.curve_to(dx - 16, -75, dx + 16 + 6*math.sin(t*4), -88, dx, -106); ctx.stroke()
def ic_nerv(ctx, t):
    setc(ctx, SKIN); jx = 3*math.sin(t*40); circle(ctx, jx, 22, 82); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        ctx.move_to(jx + sd*48, -20); ctx.line_to(jx + sd*16, -8); ctx.stroke()
        setc(ctx, hexc('#FFFFFF')); circle(ctx, jx + sd*30, 16, 22); ctx.fill(); setc(ctx, DARK); circle(ctx, jx + sd*30, 18, 6); ctx.fill(); setc(ctx, HAIR)
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(jx - 34, 68)
    for i in range(1, 7): ctx.line_to(jx - 34 + i*11.5, 68 + (8 if i % 2 else -6))
    ctx.stroke()
    setc(ctx, RED); ctx.set_line_width(9); ctx.new_path()
    for i in range(60):
        a = i*0.55 + t*3; r = 14 + 14*math.sin(i*0.9); x = jx + math.cos(a)*r*2.0; y = -84 + math.sin(a)*r*0.9
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.stroke()
def ic_clock(ctx, t):
    setc(ctx, NAVY); circle(ctx, 0, 0, 98); ctx.fill(); setc(ctx, hexc('#F1E6CF')); circle(ctx, 0, 0, 80); ctx.fill()
    setc(ctx, DARK); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12)
    ctx.move_to(0, 0); ctx.line_to(42, 0); ctx.stroke(); ctx.set_line_width(8); ctx.move_to(0, 0); ctx.line_to(0, -62); ctx.stroke()
    setc(ctx, RED); circle(ctx, 0, 0, 10); ctx.fill()
def s13(ctx, t):
    t0 = SC[12]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#4A3358', '#2A2036')
    label(ctx, 540, 290, 'ДЁРГАЕТ ЧАЩЕ, ЕСЛИ…', NAVY, t0 + 0.15, t, 56)
    tc = T('пьёт') - 0.1; u = t - T('дёргаются'); j = math.exp(-u*3) if u > 0 else 0; f = 25*j*math.sin(u*45)
    k0 = 1 - smooth((t - tc + 0.12)/0.14)
    if k0 > 0.01:
        ctx.save(); ctx.translate(540, 900); ctx.scale(k0, k0); ctx.translate(-540, -900)
        up = u > 0
        person(ctx, 540, 1400 - 50*j, 0.95, PJ, dict(la=((105 + f) if up else 12, 35 if up else 5), ra=((105 - f) if up else 12, 35 if up else 5), mouth=0.9 if up else 0.1,
                                                  brow=-0.8 if up else 0, blink=not up))
        if up: bolt(ctx, 150, 800, 1.1); bolt(ctx, 930, 800, 1.1, 1, -1)
        ctx.restore()
    row(ctx, 540, T('пьёт') - 0.1, t, 'МНОГО КОФЕ', ic_cup)
    row(ctx, 850, T('нервничает') - 0.1, t, 'НЕРВЫ', ic_nerv)
    row(ctx, 1160, T('не', 2) - 0.1, t, 'НЕДОСЫП', ic_clock)

# ---------- s14: usually harmless ----------
def s14(ctx, t):
    cam(ctx, 1.06 + 0.012*(t - SC[13]), 540, 860, t)
    bed_top(ctx, t, dict(blink=True, smile=0.8, la=(10, 0), ra=(10, 0)), dy=4*math.sin(t*2))
    zzz(ctx, 700, 560, t, 1.0, 1.2)
    check(ctx, 840, 1010, 1.2, popin(t, T('безопасно') - 0.05))
    label(ctx, 540, 300, 'ОБЫЧНО БЕЗОПАСНО', GREEN, SC[13] + 0.1, t, 58)

# ---------- s15: CTA ----------
def s15(ctx, t):
    t0 = SC[14]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    sky(ctx, '#232A52', '#3B3566', -400, 2400); stars(ctx, t, 40, 3, 1200); moon(ctx, 540, 620, 60, '#282E58')
    f = 10*math.sin(t*6)
    person(ctx, 300, 1400, 0.82, PJ, dict(look=(0.7, 0), brow=0.5, mouth=0.4, ra=(120 + f, 30)))
    person(ctx, 780, 1400, 0.82, PJ2, dict(look=(-0.7, 0), smile=0.6, la=(120 - f, 30)))
    label(ctx, 540, 290, 'А ТЫ ПАДАЛ ВО СНЕ?', RED, t0 + 0.05, t, 64)
    if t > T('пиши') - 0.15: label(ctx, 540, 440, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.15, t, 52)

SC = [0.0, PREV('вдруг') - 0.05, T('дёрнулся') - 0.1, T('такое') - 0.12, T('этого') - 0.3, T('когда') - 0.12, PREV('мозг') - 0.12,
      T('значит') - 0.12, PREV('теперь') - 0.12, T('наши') - 0.12, T('кто') - 0.12, T('это') - 0.12, T('зато') - 0.12, T('обычно') - 0.12, PREV('ты', 2) - 0.15]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15))]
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
