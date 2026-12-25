"""Тренды: «Почему в самолёте закладывает уши». Фирменный плоский стиль канала."""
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

KEYS = {'МОРОЗ', 'ТЕЧЁТ.', 'ЗАБОЛЕЛ.', 'ПЕЧКА', 'УВЛАЖНИТЕЛЕМ.', 'ТЁПЛЫЙ', 'ВЛАЖНЫЙ', 'ЛЕДЯНОЙ', 'СУХОЙ.', 'МГНОВЕНИЕ',
        'ГРЕЕТ', 'СМАЧИВАЕТ', 'ВЛАГИ,', 'КАПАЕТ', 'НАРУЖУ.', 'ВТОРОЙ', 'ФИЗИКА.', 'ПАР,', 'ХОЛОД', 'КАПЛЯМИ,',
        'СТЕКЛЕ.', 'ДЫХАНИЕ.', 'НОС', 'ЛЫЖНИКА.', 'ШАРФ', 'ТЁПЛЫМ.', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B'); GREY = hexc('#B8B4AC')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#A8352B'),
            gloves=hexc('#F4BE3C'))
WATER = hexc('#8FD0F5'); ICE = hexc('#CFEFFF'); SNOW = hexc('#EEF3F7'); LUNG = hexc('#F08AA0'); LUNG2 = hexc('#C96A80')
CAV = hexc('#B8505E'); CAV2 = hexc('#8E3442'); SCARF = hexc('#4FA36B'); SCARF2 = hexc('#3D8A57')

def flat_bg(ctx, top, bot):
    g = cairo.LinearGradient(0, -400, 0, 2400); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()

def snowfall(ctx, t, n=40, a=0.85, seed=0, x0=-100, x1=1180, y0=-100, y1=2000):
    rnd = random.Random(seed)
    for i in range(n):
        bx = rnd.uniform(x0, x1); sp = rnd.uniform(50, 110); r = rnd.uniform(5, 11)
        y = y0 + ((rnd.uniform(0, y1 - y0) + t*sp) % (y1 - y0))
        x = bx + 18*math.sin(t*1.2 + i)
        setc(ctx, (1, 1, 1, a)); circle(ctx, x, y, r); ctx.fill()

def street(ctx, t, ground=1500):
    """winter evening street: dusky sky, houses with lit windows, snow"""
    flat_bg(ctx, hexc('#2B2E55'), hexc('#5B4E7A'))
    setc(ctx, hexc('#F4E6B8')); circle(ctx, 860, 300, 70); ctx.fill()
    setc(ctx, hexc('#2B2E55')); circle(ctx, 890, 285, 62); ctx.fill()
    for hx, hw, hh, col in ((-60, 300, 520, '#3A3358'), (260, 260, 640, '#463C66'), (540, 320, 470, '#3A3358'), (880, 300, 600, '#463C66')):
        setc(ctx, hexc(col)); ctx.rectangle(hx, ground - hh, hw, hh); ctx.fill()
        setc(ctx, SNOW); rrect(ctx, hx - 10, ground - hh - 18, hw + 20, 34, 16); ctx.fill()
        for r in range(2):
            for c in range(2):
                setc(ctx, YELLOW if (r + c + hx) % 3 else hexc('#E8A23C')); rrect(ctx, hx + 50 + c*(hw - 150), ground - hh + 90 + r*170, 60, 90, 8); ctx.fill()
    setc(ctx, SNOW); ctx.rectangle(-900, ground, 2900, 1000); ctx.fill()
    setc(ctx, hexc('#D5DEE8')); ctx.rectangle(-900, ground, 2900, 18); ctx.fill()
    snowfall(ctx, t, 36, 0.9, 1)

def drip(ctx, x, y, s, t, t0, a=1.0, period=1.6):
    """a drop growing under the nostril and falling, repeating"""
    if t < t0: return
    ph = ((t - t0) % period)/period
    if ph < 0.6:
        r = lerp(4, 16, smooth(ph/0.6))*s
        droplet(ctx, x, y + r*1.2, r, a)
    else:
        k = (ph - 0.6)/0.4
        droplet(ctx, x, y + 16*s*1.2 + 260*s*k*k, 16*s, a*(1 - smooth((k - 0.8)/0.2)))
        droplet(ctx, x, y + 6*s, 5*s, a)

def droplet(ctx, x, y, r, a=1.0, col=WATER):
    if a <= 0 or r <= 0.5: return
    setc(ctx, col[:3] + (a,)); ctx.new_path()
    ctx.move_to(x, y - r*1.6); ctx.curve_to(x + r*0.9, y - r*0.4, x + r, y + r*0.9, x, y + r); ctx.curve_to(x - r, y + r*0.9, x - r*0.9, y - r*0.4, x, y - r*1.6); ctx.fill()
    setc(ctx, (1, 1, 1, 0.65*a)); ellipse(ctx, x - r*0.35, y, r*0.18, r*0.3); ctx.fill()

def nose_pt(x, y, s):
    hx, hy = head_c(x, y, s); return hx, hy + 50*s

def red_nose(ctx, x, y, s):
    nx, ny = nose_pt(x, y, s)
    setc(ctx, hexc('#E7837A')); ellipse(ctx, nx, ny - 10*s, 24*s, 20*s); ctx.fill()
    setc(ctx, hexc('#F3A49A', 0.8)); ellipse(ctx, nx - 7*s, ny - 16*s, 7*s, 5*s); ctx.fill()

def scarf(ctx, x, y, s, up=1.0):
    """scarf around the neck; up=1 pulls it over the mouth and nose"""
    hx, hy = head_c(x, y, s)
    top = lerp(hy + 110*s, hy + 30*s, up)
    setc(ctx, SCARF); rrect(ctx, hx - 135*s, top, 270*s, hy + 175*s - top, 40*s); ctx.fill()
    setc(ctx, SCARF2)
    for i in range(4): ctx.rectangle(hx - 135*s + (40 + i*60)*s, top + 6*s, 16*s, hy + 165*s - top); ctx.fill()
    setc(ctx, SCARF); rrect(ctx, hx + 50*s, hy + 140*s, 70*s, 230*s, 24*s); ctx.fill()
    setc(ctx, SCARF2); ctx.rectangle(hx + 50*s, hy + 330*s, 70*s, 14*s); ctx.fill()

def breath(ctx, x, y, s, t, a=0.8, dirx=1):
    """little steam puffs drifting from (x,y)"""
    for i in range(4):
        ph = (t*0.9 + i*0.25) % 1
        setc(ctx, (1, 1, 1, a*(1 - ph)*0.8))
        circle(ctx, x + dirx*(30 + ph*200)*s, y - ph*60*s + 10*math.sin(t*3 + i)*s, (18 + ph*40)*s); ctx.fill()

def thermo(ctx, x, y, s, val, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -34 + 8, -300 + 10, 68, 330, 34); ctx.fill(); circle(ctx, 8, 40, 62); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -34, -300, 68, 330, 34); ctx.fill(); circle(ctx, 0, 30, 62); ctx.fill()
    setc(ctx, col); circle(ctx, 0, 30, 44); ctx.fill(); rrect(ctx, -14, -280 + 260*(1 - val), 28, 290 - 260*(1 - val), 14); ctx.fill()
    ctx.restore()

def snowflake(ctx, x, y, r, col=ICE, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(r*0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        ang = i*math.pi/3; ca, sa = math.cos(ang), math.sin(ang)
        ctx.move_to(0, 0); ctx.line_to(ca*r, sa*r); ctx.stroke()
        for f in (0.55,):
            bx, by = ca*r*f, sa*r*f
            for d in (-1, 1):
                a2 = ang + d*0.7
                ctx.move_to(bx, by); ctx.line_to(bx + math.cos(a2)*r*0.3, by + math.sin(a2)*r*0.3); ctx.stroke()
    ctx.restore()


# ================= «Почему снег скрипит на морозе» — scenes =================
KEYS = {'МОРОЗ', 'СКРИПИТ?', 'ХРУСТИТ,', 'МИНУС', 'ДЕСЯТИ', 'ПИЩИТ,', 'ПЕНОПЛАСТ.', 'МИЛЛИОНЫ', 'КРИСТАЛЛОВ.', 'СЕКРЕТ:',
        'СКОЛЬЗКОЙ', 'ПЛЁНКОЙ.', 'ФАРАДЕЙ', 'СМАЗКА.', 'СКОЛЬЗЯТ', 'ХОЛОД', 'ЛОМАЮТСЯ,', 'МОСТИКИ', 'ЛОПАЮТСЯ.',
        'ЩЕЛЧКОВ', 'СКРИП.', 'ГРАДУСНИК:', 'КРЕПКИЙ.', 'КОММЕНТАРИЯХ.'}
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#3D8A57'),
            gloves=hexc('#D9483B'))
SCIF = dict(top=hexc('#3A3A48'), pants=hexc('#2C2C34'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=hexc('#2A2A2A'), hair=hexc('#8A847A'))
FILM = hexc('#7FD6FF'); CRY = hexc('#E6F4FB'); CRY2 = hexc('#B9DCEB'); CRACK = hexc('#2E4A6B')

def hexagon(ctx, x, y, r, rot=0.0):
    ctx.new_path()
    for i in range(6):
        a = rot + i*math.pi/3
        ctx.line_to(x + r*math.cos(a), y + r*math.sin(a))
    ctx.close_path()

def crystal(ctx, x, y, r, rot=0.0, film=0.0, a=1.0, face=False, scared=False, crack=0.0, t=0.0):
    """ice grain: hexagon with facet shading; film = glowing liquid-like layer; crack = break lines"""
    if film > 0:
        setc(ctx, FILM[:3] + (0.55*film*a,)); hexagon(ctx, x, y, r*1.16, rot); ctx.fill()
    setc(ctx, (0, 0, 0, 0.18*a)); hexagon(ctx, x + 6, y + 9, r, rot); ctx.fill()
    setc(ctx, CRY[:3] + (a,)); hexagon(ctx, x, y, r, rot); ctx.fill()
    setc(ctx, CRY2[:3] + (a,)); ctx.new_path(); ctx.move_to(x, y)
    for i in (0, 1):
        ang = rot + i*math.pi/3; ctx.line_to(x + r*math.cos(ang), y + r*math.sin(ang))
    ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, 0.8*a)); hexagon(ctx, x - r*0.12, y - r*0.12, r*0.38, rot); ctx.fill()
    if crack > 0:
        setc(ctx, CRACK[:3] + (a,)); ctx.set_line_width(max(3, r*0.07)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x - r*0.7, y - r*0.5); ctx.line_to(x - r*0.7 + r*0.6*crack, y - r*0.5 + r*0.3*crack)
        ctx.line_to(x - r*0.1 + r*0.2*crack, y + r*0.6*crack); ctx.stroke()
    if face:
        for ex in (-0.28, 0.28):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x + ex*r, y + r*0.1, r*0.17, r*0.2); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, x + ex*r, y + r*0.13, r*0.07); ctx.fill()
        setc(ctx, hexc('#5a1a1a'))
        if scared: ellipse(ctx, x, y + r*0.5, r*0.12, r*0.14); ctx.fill()
        else:
            ctx.move_to(x - r*0.2, y + r*0.42); ctx.curve_to(x - r*0.1, y + r*0.58, x + r*0.1, y + r*0.58, x + r*0.2, y + r*0.42); ctx.close_path(); ctx.fill()

def boot(ctx, x, y, s):
    """big winter boot seen from the side, sole bottom at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -200 + 10, -80 + 12, 420, 90, 30); ctx.fill()
    setc(ctx, hexc('#5A3A2A')); rrect(ctx, -120, -460, 220, 420, 50); ctx.fill()
    rrect(ctx, -200, -170, 400, 150, 70); ctx.fill()
    setc(ctx, hexc('#E9E1D6')); rrect(ctx, -140, -500, 260, 80, 36); ctx.fill()
    setc(ctx, hexc('#2A2020')); rrect(ctx, -205, -40, 410, 50, 22); ctx.fill()
    setc(ctx, hexc('#7A5640')); rrect(ctx, -90, -400, 30, 300, 14); ctx.fill()
    ctx.restore()

def foam(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25*a)); rrect(ctx, -150 + 10, -90 + 12, 300, 180, 20); ctx.fill()
    setc(ctx, (0.97, 0.97, 0.95, a)); rrect(ctx, -150, -90, 300, 180, 20); ctx.fill()
    setc(ctx, (0.85, 0.85, 0.82, a))
    for i in range(14):
        circle(ctx, -120 + (i % 5)*60 + (i // 5 % 2)*30, -55 + (i // 5)*55, 14); ctx.fill()
    ctx.restore()

def scale_therm(ctx, x, y, s, val, col, txt, t_in, t):
    k = popin(t, t_in)
    if k <= 0.01: return
    thermo(ctx, x, y, s*k, val, col)
    if k > 0.6: label(ctx, x, y + 170*s, txt, col, t_in + 0.1, t, 54)

def snowbank(ctx, y=1300):
    setc(ctx, hexc('#EEF3F7')); ctx.new_path(); ctx.move_to(-200, y)
    for i in range(9): ctx.curve_to(-200 + i*170 + 60, y - 60, -200 + i*170 + 110, y - 60, -200 + (i + 1)*170, y)
    ctx.line_to(1300, 2400); ctx.line_to(-200, 2400); ctx.close_path(); ctx.fill()

def footprints(ctx, xs, y):
    setc(ctx, hexc('#C9D6E3'))
    for i, x in enumerate(xs): ellipse(ctx, x, y + (i % 2)*24, 44, 16); ctx.fill()

def spark(ctx, x, y, r, a=1.0, col=YELLOW):
    if a <= 0: return
    setc(ctx, col[:3] + (a,)); ctx.new_path()
    for i in range(16):
        rr = r if i % 2 == 0 else r*0.4; ang = i*math.pi/8
        ctx.line_to(x + rr*math.cos(ang), y + rr*math.sin(ang))
    ctx.close_path(); ctx.fill()

def sound_waves(ctx, x, y, t, a=1.0, col=YELLOW, n=3, r0=60, side=1):
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ph = (t*1.5 + i/n) % 1
        setc(ctx, col[:3] + (a*(1 - ph),))
        ctx.new_path(); ctx.arc(x, y, r0 + ph*180, -0.6 + (0 if side > 0 else math.pi), 0.6 + (0 if side > 0 else math.pi)); ctx.stroke()

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: walking on frosty street, every step squeaks
    cam(ctx, 1.06 - 0.01*t, 540, 980, t)
    street(ctx, t)
    ph = t*2.4
    x = lerp(220, 620, smooth(t/2.8)); bob = 12*abs(math.sin(ph*math.pi))
    footprints(ctx, [x - 120 - i*90 for i in range(5)], 1590)
    pose = dict(la=(20 + 18*math.sin(ph*math.pi), 10), ra=(20 - 18*math.sin(ph*math.pi), 10), hat='ushanka',
                look=(0.5, 0.4), brow=0.6 if t > T('скрипит') else 0.1, mouth=0.4 if t > T('скрипит') else 0.0)
    person(ctx, x, 1580 - bob, 0.82, HERO, pose)
    hx, hy = head_c(x, 1580 - bob, 0.82)
    breath(ctx, hx + 90, hy + 70, 0.8, t, 0.7)
    for i, tb in enumerate((0.55, 1.35, 2.15)):
        burst(ctx, lerp(220, 620, smooth(tb/2.8)) + 230, 1330, 0.42, tb, t, 'СКРИП!', YELLOW, 0.7, 90)
    label(ctx, 540, 230, 'МОРОЗ −20°', CRACK, 0.3, t, 56)
    if t > T('снег') - 0.1: label(ctx, 540, 380, 'ПОЧЕМУ СНЕГ СКРИПИТ?', RED, T('снег') - 0.1, t, 50)

def s2(ctx, t):  # soft crunch vs squeak below -10
    t0 = SC[1]; tn = T('ниже'); tp = T('пенопласт')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E3C66'), hexc('#5B4E7A'))
    snowfall(ctx, t, 26, 0.6, 3)
    setc(ctx, (1, 1, 1, 0.12)); ctx.rectangle(535, 300, 10, 1080); ctx.fill()
    scale_therm(ctx, 280, 760, 1.0, 0.55, ORANGE, '−3°', t0 + 0.05, t)
    if t > T('хрустит') - 0.05: pop_card(ctx, 280, 1240, 400, 120, T('хрустит') - 0.05, t, 'ХРУСТ', ORANGE, size1=64)
    scale_therm(ctx, 800, 760, 1.0, 0.18, BLUE, '−15°', tn - 0.05, t)
    if t > T('пищит') - 0.05:
        pop_card(ctx, 800, 1240, 400, 120, T('пищит') - 0.05, t, 'ПИ-И-ИСК', BLUE, size1=60)
        sound_waves(ctx, 870, 560, t, 0.9, YELLOW, 3, 40)
    if t > tp - 0.1:
        k = popin(t, tp - 0.1)
        foam(ctx, 800, 330, 0.8*k)
    label(ctx, 280, 230, 'ЛЁГКИЙ МОРОЗ', ORANGE, t0 + 0.05, t, 46)

def s3(ctx, t):  # snow = millions of tiny crystals (magnifier)
    t0 = SC[2]; tm = T('миллионы')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#8FB8D8'), hexc('#5B6E9A'))
    snowbank(ctx, 1250)
    snowfall(ctx, t, 24, 0.8, 5)
    k = smooth((t - t0 - 0.1)/0.6)
    cx, cy, R = 540, 820, 380*k + 1
    if k > 0.02:
        ctx.save(); circle(ctx, cx, cy, R); ctx.clip()
        setc(ctx, hexc('#DDEFFA')); circle(ctx, cx, cy, R); ctx.fill()
        rnd = random.Random(3)
        n = int(clamp((t - tm + 0.2)/1.2)*40) + 6
        for i in range(n):
            px = cx + rnd.uniform(-1, 1)*R*0.9; py = cy + rnd.uniform(-1, 1)*R*0.9
            snowflake(ctx, px, py, rnd.uniform(26, 50), hexc('#6FA6CC'), rnd.uniform(0, 1) + 0.2*t)
        ctx.restore()
        setc(ctx, hexc('#3A3A48')); ctx.set_line_width(36); circle(ctx, cx, cy, R); ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(60)
        ctx.move_to(cx + R*0.72, cy + R*0.72); ctx.line_to(cx + R*0.72 + 220*k, cy + R*0.72 + 220*k); ctx.stroke()
    label(ctx, 540, 230, 'СНЕГ ПОД ЛУПОЙ', CRACK, t0 + 0.05, t, 54)
    if t > tm - 0.1: pop_card(ctx, 540, 380, 760, 130, tm - 0.1, t, 'МИЛЛИОНЫ КРИСТАЛЛОВ', CRACK, size1=56)

def s4(ctx, t):  # ice secret: slippery film on the surface
    t0 = SC[3]; tf = T('тончайшей')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E3C66'), hexc('#1E1A30'))
    k = popin(t, t0 + 0.05)
    film = smooth((t - tf)/0.8)
    pulse = 1 + 0.03*math.sin(t*4)*film
    crystal(ctx, 540, 860, 300*k*pulse, 0.0, film=film, face=k > 0.9, t=t)
    if film > 0.1:
        for i in range(10):
            ang = i*2*math.pi/10 + t*0.6
            spark(ctx, 540 + math.cos(ang)*400, 860 + math.sin(ang)*400, 20, 0.8*film, FILM)
    label(ctx, 540, 230, 'СЕКРЕТ ЛЬДА', CRACK, t0 + 0.05, t, 60)
    if t > T('скользкой') - 0.1:
        label(ctx, 540, 1290, 'СКОЛЬЗКАЯ ПЛЁНКА', BLUE, T('скользкой') - 0.1, t, 54, 760, 1080)

def s5(ctx, t):  # Faraday guessed it 150+ years ago
    t0 = SC[4]; tl = T('больше')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#4A3A3A'), hexc('#2A2020'))
    # desk + candle
    setc(ctx, hexc('#6B4F3A')); rrect(ctx, 80, 1160, 920, 60, 18); ctx.fill(); ctx.rectangle(130, 1220, 40, 300); ctx.fill(); ctx.rectangle(910, 1220, 40, 300); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, 780, 1020, 50, 140, 10); ctx.fill()
    fl = 1 + 0.12*math.sin(t*11)
    setc(ctx, YELLOW); ellipse(ctx, 805, 990, 18, 34*fl); ctx.fill()
    g = cairo.RadialGradient(805, 990, 0, 805, 990, 260); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
    ctx.set_source(g); circle(ctx, 805, 990, 260); ctx.fill()
    crystal(ctx, 640, 1100, 55, 0.3, film=0.8)
    person(ctx, 360, 1560, 0.78, SCIF, dict(la=(25, 10), ra=(110, 70), look=(0.6, -0.2), smile=0.5, brow=0.3))
    hx, hy = head_c(360, 1560, 0.78)
    # sideburns
    setc(ctx, SCIF['hair'])
    for sd in (-1, 1): rrect(ctx, hx + sd*92 - 14, hy - 10, 28, 90, 12); ctx.fill()
    # idea lightbulb
    kb = popin(t, t0 + 0.2)
    if kb > 0:
        ctx.save(); ctx.translate(hx + 40, hy - 250); ctx.scale(kb, kb)
        setc(ctx, YELLOW); circle(ctx, 0, 0, 70); ctx.fill(); setc(ctx, GREY); rrect(ctx, -30, 60, 60, 50, 10); ctx.fill()
        for i in range(8):
            ang = i*math.pi/4
            setc(ctx, YELLOW); ctx.set_line_width(10); ctx.move_to(math.cos(ang)*95, math.sin(ang)*95); ctx.line_to(math.cos(ang)*125, math.sin(ang)*125); ctx.stroke()
        ctx.restore()
    if t > T('майкл') - 0.1: pop_card(ctx, 640, 260, 720, 130, T('майкл') - 0.1, t, 'МАЙКЛ ФАРАДЕЙ', CRACK, size1=62)
    if t > tl - 0.1: pop_card(ctx, 760, 760, 420, 120, tl - 0.1, t, '1850-е', RED, size1=66)

def press_scene(ctx, t, t0, cold):
    """cut-away: boot presses on a layer of crystals"""
    flat_bg(ctx, hexc('#8FB8D8') if not cold else hexc('#5F7FA8'), hexc('#5B6E9A') if not cold else hexc('#2E3C66'))
    press = smooth((t - t0 - 0.3)/1.4)
    boot(ctx, 560, 560 + 215*press, 1.0)
    rnd = random.Random(8)
    grains = []
    for row in range(3):
        for c in range(5):
            gx = 140 + c*200 + (row % 2)*100; gy = 860 + row*170
            grains.append((gx, gy, rnd.uniform(0, 1)))
    return press, grains

def s6(ctx, t):  # weak frost: film = lubricant, crystals slide quietly
    t0 = SC[5]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    press, grains = press_scene(ctx, t, t0, False)
    for i, (gx, gy, r0) in enumerate(grains):
        dx = (1 if gx > 560 else -1)*70*press*(1.2 - abs(gx - 560)/800)
        crystal(ctx, gx + dx, gy + 20*press*(gy < 900), 78, r0, film=1.0, face=(i == 7), t=t)
    scale_therm(ctx, 150, 420, 0.55, 0.55, ORANGE, '−3°', t0 + 0.05, t)
    label(ctx, 600, 230, 'СЛАБЫЙ МОРОЗ', ORANGE, t0 + 0.05, t, 54)
    if t > T('смазка') - 0.1: pop_card(ctx, 760, 400, 420, 110, T('смазка') - 0.1, t, 'СМАЗКА', BLUE, size1=60)
    if t > T('тихо') - 0.1: pop_card(ctx, 540, 1350, 640, 120, T('тихо') - 0.1, t, 'ТИХО СКОЛЬЗЯТ', GREEN, size1=58)

def s7(ctx, t):  # strong cold: no film, crystals grind, bridges snap
    t0 = SC[6]; tl = T('ломаются'); tb = T('мостики'); tp = T('лопаются')
    sh = 6 if t > tl else 0
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t, shake=sh)
    press, grains = press_scene(ctx, t, t0, True)
    film = 1 - smooth((t - T('смазки'))/0.8)
    # ice bridges between neighbours
    if t > tb - 0.3:
        br = smooth((t - tb + 0.3)/0.4)
        setc(ctx, CRY2); ctx.set_line_width(22*br); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(len(grains) - 1):
            if i % 5 == 4: continue
            (ax, ay, _), (bx, by, _) = grains[i], grains[i + 1]
            snapped = t > tp + (i % 4)*0.12
            if not snapped:
                ctx.move_to(ax + 60, ay); ctx.line_to(bx - 60, by); ctx.stroke()
            else:
                ctx.move_to(ax + 60, ay); ctx.line_to(ax + 85, ay - 8); ctx.stroke()
                ctx.move_to(bx - 60, by); ctx.line_to(bx - 85, by + 8); ctx.stroke()
                spark(ctx, (ax + bx)/2, (ay + by)/2, 34, 1 - smooth((t - tp - (i % 4)*0.12)/0.5))
    crk = smooth((t - tl)/0.4)
    for i, (gx, gy, r0) in enumerate(grains):
        j = 6*math.sin(t*40 + i)*(t > T('трутся'))
        crystal(ctx, gx + j, gy, 78, r0, film=film, face=(i == 7), scared=True, crack=crk if i % 3 == 0 else 0.0, t=t)
    scale_therm(ctx, 150, 420, 0.55, 0.12, BLUE, '−20°', t0 + 0.05, t)
    label(ctx, 600, 230, 'СИЛЬНЫЙ ХОЛОД', BLUE, t0 + 0.05, t, 54)
    if t > T('смазки') + 0.2: pop_card(ctx, 760, 400, 460, 110, T('смазки') + 0.2, t, 'СМАЗКИ НЕТ', RED, size1=56)
    if t > tl: burst(ctx, 300, 1360, 0.45, tl, t, 'КРАК!', YELLOW, 0.8, 90)
    if t > tp: burst(ctx, 780, 1360, 0.45, tp, t, 'ЩЁЛК!', YELLOW, 0.9, 90)

def s8(ctx, t):  # many clicks merge into one loud squeak
    t0 = SC[7]; ts = T('скрип')
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    rnd = random.Random(12)
    merge = smooth((t - T('сливается') + 0.1)/(ts - T('сливается') + 0.1))
    n = int(clamp((t - t0)/1.0)*36)
    for i in range(36):
        sx, sy = rnd.uniform(100, 980), rnd.uniform(330, 1300); ph = rnd.uniform(0, 1)
        if i >= n: continue
        x = lerp(sx, 540, merge); y = lerp(sy, 820, merge)
        a = (0.5 + 0.5*abs(math.sin(t*6 + ph*6)))*(1 - smooth((t - ts)/0.2))
        spark(ctx, x, y, 26, a)
        if i % 6 == 0 and merge < 0.5: mtext(ctx, 'щёлк', x, y - 40, 34, WHITE[:3] + (a*(1 - 2*merge),))
    if t > ts - 0.05:
        burst(ctx, 540, 820, 1.25, ts - 0.05, t, 'СКРИП!', YELLOW, 5, 110)
        sound_waves(ctx, 540, 820, t, 0.9, YELLOW, 3, 300, 1); sound_waves(ctx, 540, 820, t, 0.9, YELLOW, 3, 300, -1)
    label(ctx, 540, 230, 'МНОЖЕСТВО ЩЕЛЧКОВ', CRACK, t0 + 0.05, t, 52)

def s9(ctx, t):  # snow is a thermometer
    t0 = SC[8]; tg = T('градусник'); tk = T('крепкий')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    person(ctx, 330, 1580, 0.82, HERO, dict(hat='ushanka', la=(25, 10), ra=(130, 50), smile=0.6, look=(0.6, -0.2)))
    hx, hy = head_c(330, 1580, 0.82); breath(ctx, hx + 90, hy + 70, 0.8, t, 0.6)
    k = popin(t, tg - 0.1)
    if k > 0.01:
        thermo(ctx, 790, 1030, 1.1*k, lerp(0.6, 0.12, smooth((t - T('громко'))/1.2)), BLUE)
        snowflake(ctx, 790, 1065, 40, WHITE, t)
    if k > 0.6:
        label(ctx, 790, 520, 'ХРУСТ: 0…−10°', ORANGE, tg, t, 42)
    if t > T('громко') - 0.05: label(ctx, 790, 620, 'СКРИП: НИЖЕ −10°', BLUE, T('громко') - 0.05, t, 42)
    label(ctx, 540, 230, 'СНЕГ = ГРАДУСНИК', CRACK, t0 + 0.05, t, 56)
    if t > tk - 0.1: pop_card(ctx, 540, 380, 720, 120, tk - 0.1, t, 'МОРОЗ КРЕПКИЙ!', RED, size1=60)

def s10(ctx, t):  # CTA
    t0 = SC[9]; tp = T('пиши')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    street(ctx, t)
    ph = (t - t0)*2.4; bob = 10*abs(math.sin(ph*math.pi))
    person(ctx, 540, 1580 - bob, 0.85, HERO, dict(hat='ushanka', la=(150, 40), ra=(25, 10), smile=0.8, look=(0, 0.2)))
    hx, hy = head_c(540, 1580 - bob, 0.85); breath(ctx, hx + 90, hy + 70, 0.8, t, 0.6)
    burst(ctx, 820, 1380, 0.4, t0 + 0.3, t, 'СКРИП!', YELLOW, 0.8, 90)
    label(ctx, 540, 230, 'А У ТЕБЯ СКРИПИТ?', CRACK, t0 + 0.05, t, 56)
    if t > tp - 0.1: label(ctx, 540, 380, 'ПИШИ В КОММЕНТАРИЯХ', RED, tp - 0.1, t, 50)

SC = [0.0] + [w - 0.07 for w in (PREV('лёгкий'), T('всё'), T('и'), T('догадался'), T('пока'), PREV('сильный', 1, 2),
                                  T('множество'), T('выходит'), PREV('тебя', 0, 2))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]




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
