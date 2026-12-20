"""Тренды: «Почему удар локтем бьёт током». Фирменный плоский стиль канала."""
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

# ================= «Почему удар локтем бьёт током» — scenes =================
KEYS = {'ТОК?', 'КОСТЬ', 'НЕРВ.', 'МИЗИНЦА.', 'МЫШЦЫ,', 'ЖИР', 'КОСТИ.', 'ГОЛЫЙ.', 'УГОЛ', 'ЗАЖАТ', 'ТРЕВОГИ.', 'ПОВОРОТ.', 'МИЗИНЕЦ!', 'МОЗГ', 'ТАМ.',
        'МИНУТ.', 'НЕМЕЮТ', 'ВРАЧУ.', 'ЧАЩЕ?', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#E8833A'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
HERO2 = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#C98A3A'))
WOOD = hexc('#A9703F'); WOOD2 = hexc('#7E4F2A'); MUS = hexc('#C9493F'); MUS2 = hexc('#A93A33'); FAT = hexc('#F3D27A'); SK2 = hexc('#D99A74')
S0 = (190, 430); E0 = (400, 1130); H0 = (770, 735)
_dx, _dy = H0[0] - E0[0], H0[1] - E0[1]; _L = math.hypot(_dx, _dy); DX, DY = _dx/_L, _dy/_L; NX, NY = -DY, DX     # along forearm / towards the little finger

def _bez(p0, p1, p2, p3, n=24):
    return [tuple((1-u)**3*p0[k] + 3*(1-u)**2*u*p1[k] + 3*(1-u)*u*u*p2[k] + u**3*p3[k] for k in (0, 1)) for u in [i/n for i in range(n + 1)]]
PIN_B = (H0[0] + DX*95 + NX*80, H0[1] + DY*95 + NY*80); PIN_T = (PIN_B[0] + DX*105 + NX*28, PIN_B[1] + DY*105 + NY*28)
_w0 = (H0[0] + NX*46, H0[1] + NY*46)
NERVE_PTS = _bez((S0[0] - 120, -380), (S0[0] - 60, S0[1] + 60), (E0[0] - 130, E0[1] - 140), (E0[0] - 62, E0[1] + 30)) \
    + _bez((E0[0] - 62, E0[1] + 30), (E0[0] - 25, E0[1] + 105), (E0[0] + 45, E0[1] + 85), (E0[0] + 90, E0[1] + 8))[1:] \
    + _bez((E0[0] + 90, E0[1] + 8), (E0[0] + 180, E0[1] - 90), (_w0[0] - 70, _w0[1] + 75), _w0)[1:] + _bez(_w0, (_w0[0] + 30, _w0[1] - 25), (PIN_B[0] - 25, PIN_B[1] + 25), PIN_T)[1:]
ELB = 36/96                                   # parameter of the bare spot

def poly(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.stroke()

def bone(ctx, p, q, w, col=BONE):
    poly(ctx, (p, q), w, col); a = math.atan2(q[1] - p[1], q[0] - p[0])
    for (x, y) in (p, q):
        for sd in (-1, 1): setc(ctx, col); circle(ctx, x - math.sin(a)*sd*w*0.45, y + math.cos(a)*sd*w*0.45, w*0.62); ctx.fill()

def muscle(ctx, p, q, w, k):
    if k <= 0: return
    cx, cy = (p[0] + q[0])/2, (p[1] + q[1])/2; L = math.hypot(q[0] - p[0], q[1] - p[1])/2
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.atan2(q[1] - p[1], q[0] - p[0])); setc(ctx, MUS); ellipse(ctx, 0, 0, L*k, w*k); ctx.fill()
    setc(ctx, MUS2); ctx.set_line_width(6)
    for o in (-0.4, 0, 0.4): ctx.move_to(-L*0.65*k, o*w*k); ctx.curve_to(-L*0.2*k, o*w*1.4*k, L*0.2*k, o*w*1.4*k, L*0.65*k, o*w*k); ctx.stroke()
    ctx.restore()

def big_arm(ctx, t, nerve=1.0, bones=1.0, mus=0.0, fat=0.0, pulse=None, pinky=0.0):
    """bent arm: shoulder top left, elbow at the bottom, hand top right, little finger on the outer side"""
    top = (S0[0] - 110, -420)
    for (o, c) in ((14, (0, 0, 0, 0.18)), (0, SKIN)):
        poly(ctx, [(x + o, y + o) for x, y in (top, S0, E0)], 215, c); poly(ctx, [(x + o, y + o) for x, y in (E0, H0)], 180, c)
    if fat > 0:
        poly(ctx, (top, S0, (lerp(S0[0], E0[0], 0.8), lerp(S0[1], E0[1], 0.8))), 188*fat, FAT); poly(ctx, ((lerp(E0[0], H0[0], 0.25), lerp(E0[1], H0[1], 0.25)), (lerp(E0[0], H0[0], 0.8), lerp(E0[1], H0[1], 0.8))), 154*fat, FAT)
    wob = 7*math.sin(t*40)*pinky                        # hand
    for i, o in enumerate((-66, -22, 24)):
        b = (H0[0] + DX*95 + NX*o, H0[1] + DY*95 + NY*o); L = (150, 170, 152)[i]; poly(ctx, (b, (b[0] + DX*L + NX*o*0.25, b[1] + DY*L + NY*o*0.25)), 46, SKIN)
    poly(ctx, ((H0[0] - NX*60, H0[1] - NY*60), (H0[0] - NX*150 + DX*70, H0[1] - NY*150 + DY*70)), 52, SKIN)
    pt = (PIN_T[0] + NX*wob, PIN_T[1] + NY*wob); poly(ctx, (PIN_B, pt), 46, SKIN if pinky <= 0 else hexc('#F0806A'))
    poly(ctx, ((H0[0] - DX*10, H0[1] - DY*10), (H0[0] + DX*60, H0[1] + DY*60)), 190, SKIN)
    if bones > 0:
        ctx.push_group(); bone(ctx, (S0[0] - 5, S0[1] - 60), (E0[0] - 18, E0[1] - 62), 52); bone(ctx, (E0[0] + 30, E0[1] - 42), (H0[0] - DX*70, H0[1] - DY*70), 40, BONE2)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(bones)
    muscle(ctx, (S0[0] + 10, S0[1] - 40), (E0[0] + 25, E0[1] - 250), 62, mus); muscle(ctx, (E0[0] + 95, E0[1] - 120), (H0[0] - DX*70, H0[1] - DY*70), 46, mus)
    if nerve > 0:
        n = max(2, int(len(NERVE_PTS)*clamp(nerve))); poly(ctx, NERVE_PTS[:n], 30, hexc('#B8860B')); poly(ctx, NERVE_PTS[:n], 19, YELLOW)
    if pulse is not None and 0 <= pulse <= 1:
        x, y = pt_at(NERVE_PTS, pulse); needle_star(ctx, x, y, 78, 1, WHITE, t*6); needle_star(ctx, x, y, 50, 1, RED, -t*6)

def nervy(ctx, x, y, s, t, mood='calm', squash=1.0, towel=False):
    """the nerve as a character: a yellow cord with a face"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 190*squash; pts = [(26*squash*math.sin(i*0.55 + t*(16 if mood == 'pain' else 2.4)), -1200 + i*56) for i in range(40)]
    poly(ctx, pts, w + 22, hexc('#B8860B')); poly(ctx, pts, w, YELLOW)
    ctx.save(); ctx.scale(min(1, 0.45 + 0.6*squash), 1)
    for sd in (-1, 1):
        setc(ctx, WHITE); ellipse(ctx, sd*42, -110, 36, 42 if mood != 'pain' else 50); ctx.fill(); setc(ctx, DARK); circle(ctx, sd*42 + (6*math.sin(t*2) if mood == 'shy' else 0), -104, 11 if mood != 'pain' else 8); ctx.fill()
        setc(ctx, hexc('#6B4A08')); ctx.set_line_width(11); ctx.move_to(sd*20, -176 - (14 if mood != 'calm' else 0)); ctx.line_to(sd*68, -164 + (6 if mood != 'calm' else 0)); ctx.stroke()
        if mood == 'shy': setc(ctx, hexc('#E8705A', 0.75)); circle(ctx, sd*68, -46, 22); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if mood == 'pain': ellipse(ctx, 0, -10, 38, 46 + 8*math.sin(t*25)); ctx.fill()
    else: ctx.set_line_width(10); ctx.move_to(-22, -30); ctx.curve_to(-8, -40, 8, -20, 22, -30); ctx.stroke()
    ctx.restore()
    if towel:
        setc(ctx, hexc('#5FA8D3')); rrect(ctx, -160, 120, 320, 230, 26); ctx.fill(); setc(ctx, WHITE); ctx.rectangle(-160, 165, 320, 22); ctx.fill(); ctx.rectangle(-160, 290, 320, 22); ctx.fill()
    ctx.restore()

def skin_floor(ctx):
    setc(ctx, SK2); ctx.rectangle(-900, 1330, 2900, 900); ctx.fill(); setc(ctx, SKIN); ctx.rectangle(-900, 1364, 2900, 900); ctx.fill()

def table(ctx, x, y, w=900):
    setc(ctx, WOOD2); ctx.rectangle(x + 70, y + 40, 60, 420); ctx.fill(); setc(ctx, WOOD); rrect(ctx, x, y, w, 64, 12); ctx.fill(); setc(ctx, WOOD2); ctx.rectangle(x + 12, y + 46, w, 18); ctx.fill()

def home(ctx, a='#D9A066', b='#B87A48', fl='#6B4630'):
    sky(ctx, a, b, -400, 1400); setc(ctx, (1, 1, 1, 0.06))
    for i in range(-3, 10): ctx.rectangle(i*180, -400, 70, 1800); ctx.fill()
    setc(ctx, hexc(fl)); ctx.rectangle(-900, 1330, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#F7E3B8')); rrect(ctx, 720, 420, 280, 330, 18); ctx.fill(); setc(ctx, hexc('#7FC0DE')); rrect(ctx, 740, 440, 240, 290, 8); ctx.fill(); setc(ctx, hexc('#F7E3B8')); ctx.rectangle(853, 440, 14, 290); ctx.fill()

def sparks(ctx, x, y, t, r=110, n=5, s=0.45):
    for i in range(n):
        a = i*2*math.pi/n + t*1.3; rr = r*(0.85 + 0.25*math.sin(t*17 + i*2)); bolt(ctx, x + math.cos(a)*rr, y + math.sin(a)*rr, s)

def s1(ctx, t):
    sh = 10*(1 - smooth((t - 0.7)/0.5)) if t > 0.55 else 0
    cam(ctx, 1.04 + 0.012*t, 540, 940, t, shake=sh); home(ctx)
    q = smooth((t - 0.15)/0.35); hit = t > 0.5; x = lerp(330, 400, q); w = 5*math.sin(t*38) if hit else 0
    person(ctx, x, 1400, 1.0, HERO, dict(la=(12, 8), ra=(40 + w, 92 + w), look=(0.9, 0.5), brow=0.9 if hit else 0, flat=not hit, mouth=1.0 if hit else 0, sweat=hit))
    table(ctx, 612, 990)
    if hit:
        ex, ey = x + 108 + 90, 1400 - 520 + 107; [bolt(ctx, ex + dx, ey + dy, 0.5*(0.85 + 0.25*math.sin(t*20 + dx))) for dx, dy in ((-5, -135), (75, -215), (170, -90))]; u = (t*1.8) % 1; needle_star(ctx, lerp(ex, ex + 98, u), lerp(ey, ey - 88, u), 34, 1, WHITE, t*8)
    label(ctx, 540, 300, 'АЙ! КАК ТОКОМ!', RED, T('и') - 0.1, t, 74)

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650')
    ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.6 + 0.05*math.sin(t*6)); bone(ctx, (-270, 0), (270, 0), 110)
    for ex in (-48, 48): setc(ctx, WHITE); circle(ctx, ex, -8, 36); ctx.fill(); setc(ctx, DARK); circle(ctx, ex, -2, 11); ctx.fill()
    ctx.restore()
    k = popin(t, T('ни') - 0.05); xcross(ctx, 540, 890, 3.9, k, RED); label(ctx, 540, 300, 'КОСТЬ НИ ПРИ ЧЁМ', RED, t0 + 0.1, t, 68)

def s3(ctx, t):
    t0 = SC[2]; u = t - t0; tt = T('тянется') - 0.1
    z = lerp(1.35, 1.0, smooth((t - tt + 0.3)/0.6)); cam(ctx, z, lerp(440, 540, smooth((t - tt + 0.3)/0.6)), lerp(1060, 900, smooth((t - tt + 0.3)/0.6)), t); bg_lab(ctx, '#3E7F86', '#23474F')
    if t < tt:
        big_arm(ctx, t, nerve=0); k = popin(t, T('нерв') - 0.1)
        seg = NERVE_PTS[26:50]
        if t > T('кожей') - 0.2: poly(ctx, seg, 30, hexc('#B8860B')); poly(ctx, seg, 19, YELLOW)
        if k > 0: label(ctx, 620, 1290, 'НЕРВ', hexc('#B8860B'), T('нерв') - 0.1, t, 70)
    else:
        big_arm(ctx, t, nerve=smooth((t - tt)/(T('мизинца') + 0.2 - tt)), pinky=0.01 if t > T('мизинца') else 0)
        label(ctx, 480, 330, 'ОТ ШЕИ…', NAVY, T('шеи') - 0.1, t, 66); label(ctx, 700, 1290, '…ДО МИЗИНЦА', RED, T('мизинца') - 0.1, t, 66)

def s4(ctx, t):
    t0 = SC[3]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); bg_lab(ctx, '#4F7FB5', '#2A4470')
    km = smooth((t - T('мышцы') + 0.1)/0.25); kf = smooth((t - T('жир') + 0.1)/0.25); big_arm(ctx, t, bones=1.0 if t > T('кости') - 0.1 else 0.35, mus=km, fat=kf)
    for w, txt, x, y, c in (('мышцы', 'МЫШЦЫ', 640, 400, MUS), ('жир', 'ЖИР', 830, 1010, hexc('#B8860B')), ('кости', 'КОСТИ', 720, 1260, NAVY)): label(ctx, x, y, txt, c, T(w) - 0.1, t, 64)

def s5(ctx, t):
    t0 = SC[4]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); bg_lab(ctx, '#B5654A', '#6E3548')
    nervy(ctx, 540 + 12*math.sin(t*3), 900, 1.0, t, 'shy', towel=t > T('почти', 1) - 0.1); skin_floor(ctx)
    label(ctx, 540, 290, 'ПОЧТИ ГОЛЫЙ!', RED, T('почти', 1) - 0.1, t, 76)

def s6(ctx, t):
    t0 = SC[5]; th = T('угол') - 0.05; q = smooth((t - t0)/(th - t0)); tz = T('зажат') - 0.1; z = smooth((t - tz)/0.15)
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 900, t, shake=14*(1 - clamp((t - tz)/0.5)) if t > tz else 0); bg_lab(ctx, '#7A3B52', '#3C1E30')
    edge = lerp(lerp(120, 330, q), 440, z); bx = lerp(700, 640, z)
    nervy(ctx, (edge + bx)/2, 900, 1.0, t, 'pain' if t > tz else 'calm', squash=lerp(1.0, 0.8, z))
    setc(ctx, WOOD); rrect(ctx, edge - 1200, 640, 1200, 560, 46); ctx.fill(); setc(ctx, WOOD2)
    for i in range(4): rrect(ctx, edge - 1200, 720 + i*120, 1130 - (i % 2)*90, 14, 7); ctx.fill()
    setc(ctx, BONE2); circle(ctx, bx + 330, 920, 330); ctx.fill(); setc(ctx, BONE); circle(ctx, bx + 345, 910, 305); ctx.fill()
    mtext(ctx, 'СТОЛ', edge - 150, 945, 76, WHITE); mtext(ctx, 'КОСТЬ', bx + 225, 935, 76, hexc('#8A7448'))
    skin_floor(ctx)
    if t > tz: [bolt(ctx, (edge + bx)/2 + dx, 900 + dy, 0.7*(0.85 + 0.2*math.sin(t*20 + dy))) for dx, dy in ((-200, -330), (200, -350), (-190, 350), (170, 360))]; label(ctx, 540, 300, 'НЕРВ ЗАЖАТ!', RED, tz, t, 78)
    else: label(ctx, 540, 300, 'УДАР!', RED, th, t, 78)

def s7(ctx, t):
    t0 = SC[6]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t, shake=6); sky(ctx, '#8E2F36', '#3A1830', -400, 2100)
    a = 0.25 + 0.2*math.sin(t*14); setc(ctx, (1, 0.3, 0.25, a)); ctx.rectangle(-900, -400, 2900, 2900); ctx.fill()
    pts = [(540 + 26*math.sin(i*0.6), 1460 - i*28) for i in range(16)]; poly(ctx, pts, 34, hexc('#B8860B')); poly(ctx, pts, 22, YELLOW)
    brain(ctx, 540, 830, 2.1 + 0.05*math.sin(t*16), t)
    for k in range(2): u = ((t - t0)*1.7 + k/2) % 1; x, y = pt_at(pts, u); needle_star(ctx, x, y, 56, 1, WHITE, t*7)
    for sd in (-1, 1): vib(ctx, 540, 830, 330, t) if sd > 0 else None
    label(ctx, 540, 300, 'ТРЕВОГА!', RED, T('сигнал') - 0.1, t, 88)

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300); burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

def s9(ctx, t):
    t0 = SC[8]; tz = T('звенит') - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t, shake=8 if t < t0 + 0.4 else 0); bg_lab(ctx, '#5B4A86', '#2E2650')
    u = clamp((t - t0 - 0.35)/(tz - t0 - 0.35)); big_arm(ctx, t, pulse=lerp(ELB, 1, u) if u < 1 else None, pinky=1.0 if t > tz else 0)
    if t < tz: burst(ctx, 400, 1285, 0.85, t0 + 0.05, t, 'БАМ!', RED, dur=0.9, size=80)
    else:
        sparks(ctx, PIN_T[0] - 5, PIN_T[1], t, 120, 6, 0.42); label(ctx, 540, 290, 'А ЗВЕНИТ МИЗИНЕЦ!', RED, tz, t, 70)

def s10(ctx, t):
    t0 = SC[9]; tb = T('мозг', 1) - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    if t < tb:
        bg_lab(ctx, '#3E7F86', '#23474F'); big_arm(ctx, t, pinky=0.01, pulse=ELB + (1 - ELB)*(((t - t0)*0.9) % 1)); label(ctx, 540, 290, 'ЭТО НЕРВ МИЗИНЦА', NAVY, T('нерв', 2) - 0.1, t, 68)
    else:
        bg_lab(ctx, '#7A3B52', '#3C1E30'); brain(ctx, 330, 1140, 1.55, t)
        k = popin(t, tb + 0.15)
        if k > 0:
            for x, y, r in ((500, 930, 18), (555, 870, 28)): setc(ctx, WHITE); circle(ctx, x, y, r*k); ctx.fill()
            ctx.save(); ctx.translate(690, 640); ctx.scale(k, k); setc(ctx, WHITE); rrect(ctx, -270, -210, 540, 420, 90); ctx.fill()
            o = 6*math.sin(t*30)
            for i, h in enumerate((150, 170, 150)): poly(ctx, ((-120 + i*56, 60), (-125 + i*54, 60 - h)), 46, SKIN)
            poly(ctx, ((-165, 110), (-215, 40)), 46, SKIN); poly(ctx, ((-70, 100), (0, 100)), 170, SKIN); poly(ctx, ((55, 70), (88 + o, -40)), 46, hexc('#E0503F'))
            bolt(ctx, 160, -90, 0.6); bolt(ctx, 195, 10, 0.5, 1, -1); ctx.restore()
        label(ctx, 540, 300, 'БЕДА ТАМ!', RED, T('беда') - 0.1, t, 80)

def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); home(ctx, '#7FB8A0', '#4F8A78', '#3A5A50')
    person(ctx, 350, 1400, 1.0, HERO, dict(la=(12, 8), ra=(48, 112 + 4*math.sin(t*8)), look=(0.5, -0.2), smile=0.8))
    k = popin(t, T('пару') - 0.1)
    if k > 0:
        ctx.save(); ctx.translate(800, 960); ctx.scale(k, k); setc(ctx, NAVY); circle(ctx, 0, 0, 175); ctx.fill(); setc(ctx, WHITE); circle(ctx, 0, 0, 148); ctx.fill()
        setc(ctx, GREEN); ctx.move_to(0, 0); ctx.arc(0, 0, 130, -math.pi/2, -math.pi/2 + math.pi*smooth((t - T('пару'))/0.8)); ctx.close_path(); ctx.fill()
        a = -math.pi/2 + math.pi*smooth((t - T('пару'))/0.8); poly(ctx, ((0, 0), (115*math.cos(a), 115*math.sin(a))), 14, DARK); setc(ctx, DARK); circle(ctx, 0, 0, 16); ctx.fill(); ctx.restore()
    label(ctx, 540, 300, 'ПРОЙДЁТ САМО', GREEN, t0 + 0.2, t, 74)

def s12(ctx, t):
    t0 = SC[11]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); sky(ctx, '#BFDDE6', '#E6F0F0', -400, 1400); setc(ctx, hexc('#8FB4BE')); ctx.rectangle(-900, 1330, 2900, 1100); ctx.fill()
    tv = T('покажись') - 0.15
    person(ctx, 300, 1400, 0.95, HERO, dict(la=(12, 8), ra=(50, 80), look=(0.8, 0.4), brow=0.8, flat=True, sweat=True))
    hx, hy = 300 + 0.95*(108 + math.sin(math.radians(50))*140 + math.sin(math.radians(130))*130), 1400 + 0.95*(-520 + math.cos(math.radians(50))*140 + math.cos(math.radians(130))*130)
    if t < tv:
        for i in range(6): a = i*math.pi/3 + t; setc(ctx, hexc('#6A5A98')); circle(ctx, hx + math.cos(a)*62, hy + math.sin(a)*62, 9 + 4*math.sin(t*9 + i)); ctx.fill()
        label(ctx, 540, 300, 'НЕМЕЮТ ПОСТОЯННО?', RED, T('немеют') - 0.1, t, 64)
    else:
        q = back_out((t - tv)/0.4); person(ctx, lerp(1300, 800, q), 1400, 0.95, DOC, dict(la=(50, 80), ra=(12, 8), look=(-0.8, 0.3), smile=0.5))
        setc(ctx, RED); ctx.rectangle(505, 480, 70, 210); ctx.fill(); ctx.rectangle(435, 550, 210, 70); ctx.fill(); label(ctx, 540, 300, 'К ВРАЧУ!', RED, tv, t, 80)

def s13(ctx, t):
    t0 = SC[12]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t); day_sky(ctx, t); hills(ctx); f = 5*math.sin(t*7)
    person(ctx, 290, 1400, 0.95, HERO, dict(look=(0.8, -0.3), smile=0.7, la=(50 + f, 100), ra=(12, 8))); person(ctx, 790, 1400, 0.95, HERO2, dict(look=(-0.8, -0.3), mouth=0.4, brow=0.4, ra=(50 - f, 100), la=(12, 8)))
    label(ctx, 290, 600, 'ЛЕВЫМ?', NAVY, T('каким') - 0.05, t, 56); label(ctx, 790, 600, 'ПРАВЫМ?', hexc('#2F7A4B'), T('каким') + 0.15, t, 56)
    label(ctx, 540, 300, 'КАКИМ ЧАЩЕ?', RED, t0 + 0.05, t, 74); label(ctx, 540, 450, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 52)

SC = [0.0] + [w - 0.07 for w in (T('хотя'), T('у'), T('почти'), T('а'), T('бьёшься'), T('он', 2), T('и', 4), T('ударил'), T('потому'), T('обычно'), T('но'), T('а', 2))]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))]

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
