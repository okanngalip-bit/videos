"""Тренды: «Почему ракушка шумит как море». Фирменный плоский стиль канала."""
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

# ================= «Почему ракушка шумит как море» — scenes =================
KEYS = {'МОРЕ?', 'НЕТ.', 'КРОВЬ', 'ПОБЕГАЙ', 'КОЛОТИТСЯ,', 'ТОЧНО', 'ТИХИЙ', 'ШУМ', 'ВЕТЕР,', 'ХОЛОДИЛЬНИК,', 'МАШИНЫ', 'СКАЧЕТ', 'ГРОМЧЕ,', 'ГАСНУТ.', 'ГУЛ,', 'ВОЛНЫ.', 'ПОВОРОТ.', 'МОЛЧИТ.', 'КУХНЕ!', 'КРУЖКУ.', 'ПРИБОЙ!', 'СОБСТВЕННУЮ', 'КОМНАТУ.', 'ЛАДОНЬ?', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#F4BE3C'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SH1 = hexc('#F3C9A0'); SH2 = hexc('#E29B6C'); SH3 = hexc('#C97A4E'); LIP = hexc('#F7A8A0'); HOLE = hexc('#8E3B45')
SEA1 = hexc('#2F8FC4'); SEA2 = hexc('#56B4DE'); FOAM = hexc('#F4FBFD')

def poly(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.stroke()

def shell(ctx, x, y, s, rot=0.0, flip=1, hole=True):
    """whelk: spire on top, pink opening; about 380 x 620 units around (x, y)"""
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*flip, s)
    for i in range(5, -1, -1):
        k = 0.76**i; setc(ctx, SH2 if i % 2 else SH1); ellipse(ctx, 0, -120 - 175*(1 - 0.72**i), 160*k, 78*k); ctx.fill()
    def body(): ctx.new_path(); ctx.move_to(-172, -110); ctx.curve_to(-235, 40, -120, 190, -20, 300); ctx.curve_to(0, 318, 40, 318, 50, 290); ctx.curve_to(110, 190, 225, 60, 172, -110); ctx.curve_to(110, -185, -110, -185, -172, -110); ctx.close_path()
    body(); setc(ctx, SH1); ctx.fill(); ctx.save(); body(); ctx.clip()
    for k in range(3): poly(ctx, _b((-240, -70 + k*95), (-120, 0 + k*95), (60, 10 + k*95), (240, -90 + k*95)), 30, SH2)
    ctx.restore()
    if not hole: ctx.restore(); return
    ctx.save(); ctx.translate(50, 70); ctx.rotate(0.22); setc(ctx, LIP); ellipse(ctx, 0, 0, 84, 178); ctx.fill(); setc(ctx, HOLE); ellipse(ctx, 6, -4, 52, 138); ctx.fill(); setc(ctx, hexc('#5E2433')); ellipse(ctx, 16, -10, 32, 104); ctx.fill(); ctx.restore()
    ctx.restore()

def _b(p0, p1, p2, p3, n=20): return [tuple((1-u)**3*p0[k] + 3*(1-u)**2*u*p1[k] + 3*(1-u)*u*u*p2[k] + u**3*p3[k] for k in (0, 1)) for u in [i/n for i in range(n + 1)]]

def mug(ctx, x, y, s, rot=0.0, flip=1, col=RED):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*flip, s); setc(ctx, hexc('#B8342A') if col is RED else col); ctx.set_line_width(34); ctx.new_path(); ctx.arc(120, 5, 62, -math.pi/2, math.pi/2); ctx.stroke()
    setc(ctx, col); rrect(ctx, -120, -130, 240, 270, 44); ctx.fill(); ctx.rectangle(-120, -130, 240, 80); ctx.fill(); ellipse(ctx, 0, -130, 120, 34); ctx.fill(); setc(ctx, hexc('#6E1D18')); ellipse(ctx, 0, -130, 100, 24); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -120, 10, 240, 34, 4); ctx.fill(); ctx.restore()

EAR = (115, 98)
def ear_at(x, y, s, side=1): return x + side*164*s, y - 690*s
def holder(ctx, x, y, s, what, t, side=1, **pose):
    """person holding a shell / mug at the ear"""
    p = dict(la=(14, 8), ra=EAR); p.update(pose)
    if side < 0: p['la'] = EAR; p['ra'] = pose.get('ra', (14, 8))
    person(ctx, x, y, s, HERO, p); hx, hy = ear_at(x, y, s, side)
    if what == 'shell': shell(ctx, hx + side*52*s, hy - 12*s, 0.52*s, side*0.35, -side)
    elif what == 'mug': mug(ctx, hx + side*62*s, hy - 5*s, 0.62*s, -side*math.pi/2, 1 if side > 0 else -1)
    setc(ctx, SKIN)
    if what: 
        for k in range(3): circle(ctx, hx + side*(40 + k*28)*s, hy + (62 - 6*k)*s, 25*s); ctx.fill()

def sndwaves(ctx, x, y, t, col=SEA2, r0=80, n=3, side=1, a=1.0, w=18, span=130):
    c = 0 if side > 0 else math.pi
    for k in range(n):
        u = (t*0.9 + k/n) % 1; setc(ctx, col[:3] + (a*math.sin(math.pi*min(1, u + 0.12)),)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(x, y, r0 + u*span, c - 0.6, c + 0.6); ctx.stroke()

def seaband(ctx, x0, x1, y, y1, t, amp=26, col=SEA1, sp=2.0, wl=210, ph=0.0, foam=True):
    pts = [(x, y + amp*math.sin(x*2*math.pi/wl + t*sp + ph)) for x in range(int(x0), int(x1) + 12, 12)]
    ctx.new_path(); ctx.move_to(x0, y1); [ctx.line_to(*p) for p in pts]; ctx.line_to(x1, y1); ctx.close_path(); setc(ctx, col); ctx.fill()
    if foam: poly(ctx, pts, 14, FOAM)

def seabubble(ctx, cx, cy, rx, ry, t):
    ctx.save(); ellipse(ctx, cx, cy, rx + 16, ry + 16); setc(ctx, WHITE); ctx.fill(); ellipse(ctx, cx, cy, rx, ry); ctx.clip(); setc(ctx, hexc('#FCE3B0')); ctx.paint(); sunc = (cx + rx*0.45, cy - ry*0.35); setc(ctx, hexc('#F49B4A')); circle(ctx, *sunc, 46); ctx.fill()
    seaband(ctx, cx - rx, cx + rx, cy + 5, cy + ry + 40, t, 20, SEA2); seaband(ctx, cx - rx, cx + rx, cy + 75, cy + ry + 40, t, 22, SEA1, -2.4, 240, 1); ctx.restore()

def home(ctx, a='#3F7F86', b='#2A5560', fl='#7E5236'):
    sky(ctx, a, b, -400, 1400); setc(ctx, (1, 1, 1, 0.05))
    for i in range(-3, 10): ctx.rectangle(i*170, -400, 60, 1800); ctx.fill()
    setc(ctx, hexc(fl)); ctx.rectangle(-900, 1330, 2900, 1200); ctx.fill(); setc(ctx, (1, 1, 1, 0.16)); ctx.rectangle(-900, 1312, 2900, 18); ctx.fill()

def fridge(ctx, x, y, s, t, shake=True):
    ctx.save(); ctx.translate(x + (3*math.sin(t*50) if shake else 0), y); ctx.scale(s, s); setc(ctx, hexc('#E4ECEF')); rrect(ctx, -120, -460, 240, 460, 34); ctx.fill(); setc(ctx, hexc('#B7C7CE')); ctx.rectangle(-120, -300, 240, 12); ctx.fill()
    setc(ctx, hexc('#7E929B')); rrect(ctx, -92, -400, 18, 76, 9); ctx.fill(); rrect(ctx, -92, -260, 18, 110, 9); ctx.fill(); setc(ctx, YELLOW); circle(ctx, 52, -380, 18); ctx.fill(); setc(ctx, RED); rrect(ctx, 22, -230, 52, 52, 8); ctx.fill(); ctx.restore()

def car(ctx, x, y, s, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col); rrect(ctx, -150, -100, 300, 76, 30); ctx.fill(); ctx.move_to(-95, -95); ctx.line_to(-62, -160); ctx.line_to(58, -160); ctx.line_to(102, -95); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#CFE8F2')); ctx.move_to(-72, -98); ctx.line_to(-50, -146); ctx.line_to(-6, -146); ctx.line_to(-6, -98); ctx.close_path(); ctx.fill(); ctx.move_to(10, -98); ctx.line_to(10, -146); ctx.line_to(50, -146); ctx.line_to(76, -98); ctx.close_path(); ctx.fill()
    for dx in (-85, 85): setc(ctx, DARK); circle(ctx, dx, -24, 34); ctx.fill(); setc(ctx, GREY); circle(ctx, dx, -24, 15); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 140, -70, 12); ctx.fill(); ctx.restore()

def heart(ctx, x, y, s):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, RED); ctx.move_to(0, 44); ctx.curve_to(-92, -14, -48, -74, 0, -28); ctx.curve_to(48, -74, 92, -14, 0, 44); ctx.fill(); setc(ctx, (1, 1, 1, 0.45)); ellipse(ctx, -27, -24, 10, 8); ctx.fill(); ctx.restore()

def s1(ctx, t):
    cam(ctx, 1.0 + 0.012*t, 540, 900, t); home(ctx); tm = T('море') - 0.15; k = popin(t, tm)
    if k > 0:
        ctx.save(); ctx.translate(540, 524); ctx.scale(k, k); ctx.translate(-540, -524); seabubble(ctx, 540, 524, 320, 138, t); ctx.restore()
    holder(ctx, 480, 1425, 0.88, 'shell', t, look=(0.9, -0.5 if k > 0 else 0), brow=0.9, smile=0.9); sndwaves(ctx, 735, 815, t, YELLOW, 70, 3, 1, 1, 16, 110)
    if t < tm: label(ctx, 540, 300, 'ПРИЛОЖИ К УХУ', NAVY, 0.3, t, 74)
    else: label(ctx, 540, 290, 'СЛЫШИШЬ МОРЕ?', RED, tm, t, 80)

def s2(ctx, t):
    t0 = SC[1]; tn = T('нет') - 0.12; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t); sky(ctx, '#E8A85A', '#B5523F', -400, 1900); w = 0.10*math.sin((t - t0)*13)*(1 - smooth((t - tn)/0.2))
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 540, 1400, 300, 46); ctx.fill(); shell(ctx, 520, 960, 1.22, 0.12 + w); label(ctx, 540, 300, 'МОРЯ ТАМ НЕТ!', RED, tn, t, 86)
    k = popin(t, tn)
    if k > 0:
        ctx.save(); ctx.translate(850, 600); ctx.scale(k, k); setc(ctx, WHITE); circle(ctx, 0, 0, 130); ctx.fill(); circle(ctx, 0, 0, 114); ctx.clip(); setc(ctx, hexc('#FCE3B0')); ctx.paint(); seaband(ctx, -130, 130, 5, 140, t, 14, SEA1, 2, 120); ctx.restore(); xcross(ctx, 850, 600, 1.7, k)

def s3(ctx, t):
    t0 = SC[2]; tk = T('кровь') - 0.15; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); bg_lab(ctx, '#7A3B52', '#3C1E30')
    holder(ctx, 450, 1860, 1.45, 'shell', t, look=(0.7, -0.6), brow=0.7, mouth=0.15)
    hx, hy = 450, 1860 - 680*1.45
    if t > tk:
        B = [_b((hx - 28, hy + 190), (hx - 60, hy + 120), (hx - 215, hy + 60), (hx - 95, hy - 110), 24) + _b((hx - 95, hy - 110), (hx - 20, hy - 165), (hx + 120, hy - 120), (hx + 178, hy + 10), 22)[1:]]
        for pts in B:
            n = max(2, int(len(pts)*smooth((t - tk)/0.4))); poly(ctx, pts[:n], 40, hexc('#B3372C')); poly(ctx, pts[:n], 27, hexc('#E98D86'))
            for i in range(9):
                u = ((t - tk)*0.8 + i/9) % 1
                if u*len(pts) < n: rx, ry = pt_at(pts, u); setc(ctx, hexc('#A3241C')); circle(ctx, rx, ry, 11); ctx.fill()
    label(ctx, 540, 300, 'МНОГИЕ ДУМАЮТ…', NAVY, t0 + 0.1, t, 68) if t < tk else label(ctx, 540, 300, 'ЭТО ШУМИТ КРОВЬ?', RED, tk, t, 72)

def runner(ctx, x, y, s, t, **pose):
    """side-run: swinging bent legs under the normal body"""
    ph = t*11; b = 22*abs(math.sin(ph)); Y = y - b*s
    for i, col in ((0, hexc('#243B57')), (1, HERO['pants'])):
        a = 0.75*math.sin(ph + i*math.pi); kx, ky = x + (math.sin(a)*125 + (i*60 - 30))*s, Y + (-262 + math.cos(a)*125)*s; a2 = a - 0.25 - 0.75*max(0, math.cos(ph + i*math.pi)); fx, fy = kx + math.sin(a2)*118*s, ky + math.cos(a2)*118*s
        poly(ctx, ((x + (i*60 - 30)*s, Y - 270*s), (kx, ky), (fx, fy)), 66*s, col); setc(ctx, HERO['shoes']); rrect(ctx, fx - 32*s, fy - 8*s, 100*s, 44*s, 20*s); ctx.fill()
    sw = 38*math.sin(ph); person(ctx, x, Y, s, HERO, dict(legs=False, la=(38 + sw, -75), ra=(38 + sw, 70), look=(0.9, 0), brow=0.6, **pose))

def s4(ctx, t):
    t0 = SC[3]; tr = T('побегай') - 0.12; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); day_sky(ctx, t); hills(ctx); off = ((t - t0)*700) % 520
    for i in range(-1, 4): x = i*520 - off + 260; setc(ctx, hexc('#7A5136')); rrect(ctx, x - 18, 1080, 36, 240, 10); ctx.fill(); setc(ctx, hexc('#2F7F56')); circle(ctx, x, 1010, 115); ctx.fill(); circle(ctx, x - 70, 1060, 75); ctx.fill(); circle(ctx, x + 70, 1060, 75); ctx.fill()
    setc(ctx, hexc('#C9785A')); ctx.rectangle(-900, 1310, 2900, 1300); ctx.fill(); setc(ctx, hexc('#E9D3B8'))
    for i in range(-1, 6): ctx.rectangle(i*260 - off*1.0 % 260, 1450, 130, 14); ctx.fill()
    runner(ctx, 470, 1420, 1.0, t, mouth=0.7, sweat=True); u = (t - t0)/(SC[4] - t0); k = popin(t, tr)
    if k > 0:
        ctx.save(); ctx.translate(860, 620); ctx.scale(k, k); setc(ctx, hexc('#2F3A4F')); rrect(ctx, -22, -175, 44, 50, 10); ctx.fill(); circle(ctx, 0, 0, 135); ctx.fill(); setc(ctx, WHITE); circle(ctx, 0, 0, 112); ctx.fill(); setc(ctx, YELLOW); ctx.move_to(0, 0); ctx.arc(0, 0, 100, -math.pi/2, -math.pi/2 + 2*math.pi*clamp((t - tr)/1.0)); ctx.close_path(); ctx.fill(); setc(ctx, DARK); circle(ctx, 0, 0, 12); ctx.fill(); ctx.restore()
    label(ctx, 540, 300, 'ПРОВЕРИТЬ ЛЕГКО!', NAVY, t0 + 0.1, t, 66) if t < tr else label(ctx, 540, 300, 'ПОБЕГАЙ МИНУТУ', RED, tr, t, 74)

def meter(ctx, x, y, w, name, v, col):
    setc(ctx, hexc('#1E2A3A')); rrect(ctx, x, y, w, 74, 37); ctx.fill(); setc(ctx, col); rrect(ctx, x + 9, y + 9, max(56, (w - 18)*v), 56, 28); ctx.fill(); mtext(ctx, name, x + w/2, y + 51, 40, WHITE)

def s5(ctx, t):
    t0 = SC[4]; ta = T('а') - 0.07; cam(ctx, 1.0 + 0.008*(t - t0), 540, 900, t); home(ctx, '#5FA8D3', '#3A6E9C', '#6B4630')
    b = 5*math.sin(t*9); holder(ctx, 540, 1425 + b, 0.86, 'shell', t, look=(0.6, 0.3), brow=1.0, mouth=0.8, sweat=True)
    z = 1.5 + 0.35*max(0, math.sin(t*16)); heart(ctx, 215, 1010, z)
    v = lerp(0.3, 0.95, smooth((t - t0)/0.9)) + 0.03*math.sin(t*16); meter(ctx, 130, 420, 820, 'КРОВЬ', min(0.98, v), RED); meter(ctx, 130, 520, 820, 'РАКУШКА', 0.42 + 0.012*math.sin(t*3), SEA1)
    sndwaves(ctx, 790, 835, t, YELLOW, 60, 3, 1, 1, 15, 90)
    label(ctx, 540, 290, 'СЕРДЦЕ КОЛОТИТСЯ!', RED, t0 + 0.1, t, 66) if t < ta else label(ctx, 540, 290, 'А ШУМ ТОТ ЖЕ!', NAVY, ta + 0.1, t, 78)

def tile(ctx, cx, cy, k, bg, fn):
    if k <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); setc(ctx, (0, 0, 0, 0.22)); rrect(ctx, -152, -142, 320, 310, 50); ctx.fill(); setc(ctx, WHITE); rrect(ctx, -160, -155, 320, 310, 50); ctx.fill(); rrect(ctx, -145, -140, 290, 280, 38); ctx.clip(); setc(ctx, hexc(bg)); ctx.paint(); fn(); ctx.restore()

def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.0 + 0.006*(t - t0), 540, 900, t); bg_lab(ctx, '#4A5F9A', '#2A2F5C'); shell(ctx, 540, 1130, 0.98, 0.1)
    def wind():
        setc(ctx, hexc('#7A5136')); a = 22*math.sin(t*5); poly(ctx, ((10, 140), (10, 60), (10 + a*0.5, 0)), 26, hexc('#7A5136')); setc(ctx, hexc('#2F7F56')); circle(ctx, 10 + a, -30, 66); ctx.fill(); circle(ctx, 60 + a, 10, 46); ctx.fill(); circle(ctx, -44 + a, 10, 46); ctx.fill()
        for i, y in enumerate((-90, -10, 70)): x = -260 + ((t*320 + i*170) % 420); poly(ctx, _b((x, y), (x + 40, y - 22), (x + 70, y + 22), (x + 110, y)), 11, WHITE)
    def fr(): fridge(ctx, 0, 125, 0.52, t)
    def cars():
        setc(ctx, hexc('#5A6270')); ctx.rectangle(-160, 60, 320, 100); ctx.fill(); x = -330 + ((t*260) % 660); car(ctx, x, 105, 0.72, RED); car(ctx, -x, 60, 0.5, YELLOW)
    P = ((200, 660, T('ветер') - 0.1, '#8CCBE8', wind), (540, 520, T('холодильник') - 0.1, '#E8A85A', fr), (880, 660, T('машины') - 0.1, '#A9D6C0', cars))
    for x, y, ti, bg, f in P:
        if t > ti:
            for k in range(3):
                u = ((t - ti)*0.8 + k/3) % 1; xx, yy = lerp(x, 585, u), lerp(y + 140, 1120, u); ang = math.atan2(1120 - y - 140, 585 - x); setc(ctx, YELLOW[:3] + (math.sin(math.pi*u),)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(xx - 60*math.cos(ang), yy - 60*math.sin(ang), 70, ang - 0.5, ang + 0.5); ctx.stroke()
    for x, y, ti, bg, f in P: tile(ctx, x, y, popin(t, ti), bg, f)
    label(ctx, 540, 290, 'ЛОВИТ ТИХИЙ ШУМ', RED, T('ловит') - 0.1, t, 70)

def s7(ctx, t):
    t0 = SC[6]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); bg_lab(ctx, '#B5654A', '#6E3548'); brain(ctx, 540, 900, 2.1, t)
    setc(ctx, hexc('#2F3A4F')); ctx.set_line_width(40); ctx.new_path(); ctx.arc(540, 880, 345, 1.08*math.pi, 1.92*math.pi); ctx.stroke()
    for sd in (-1, 1): setc(ctx, YELLOW); rrect(ctx, 540 + sd*335 - 48, 790, 96, 220, 44); ctx.fill()
    for i in range(4):
        sd = -1 if i % 2 else 1; u = ((t - t0)*0.9 + i*0.25) % 1; r = 455 + 30*math.sin(math.pi*u); note(ctx, 540 + sd*r*0.97, 640 + i*150 - 90*u, 0.8, WHITE, 0.9)
    label(ctx, 540, 300, 'МОЗГ ПРИВЫК К ШУМУ', NAVY, t0 + 0.1, t, 62)

def s8(ctx, t):
    """cutaway: curled tube with a sound ball bouncing between the walls"""
    t0 = SC[7]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); bg_lab(ctx, '#2F7F86', '#1E4A55')
    def c(u): a = -0.2*math.pi + u*2.9*math.pi; r = lerp(360, 60, u**0.8); return 540 + r*math.cos(a), 930 + r*math.sin(a), a
    N = 90; Q = [c(i/N) for i in range(N + 1)]; W_ = lambda u: lerp(150, 46, u)
    for extra, col in ((76, SH2), (40, SH1), (0, HOLE)):
        ctx.push_group()
        for i in range(N): poly(ctx, (Q[i][:2], Q[i + 1][:2]), W_(i/N) + extra*(1 - 0.45*i/N), col)
        ctx.pop_group_to_source(); ctx.paint()
    def pos(tt):
        u = 0.5 - 0.5*math.cos(tt*1.5); x, y, a = c(u*0.92 + 0.02); z = (2/math.pi)*math.asin(math.sin(tt*15)); d = z*(W_(u)/2 - 24); return x + d*math.cos(a), y + d*math.sin(a)
    for i in range(11, 0, -1): x, y = pos(t - t0 - i*0.022 + 0.3); setc(ctx, YELLOW[:3] + (0.5*(1 - i/12),)); circle(ctx, x, y, 24 - i*1.4); ctx.fill()
    x, y = pos(t - t0 + 0.3); setc(ctx, YELLOW); circle(ctx, x, y, 29); ctx.fill()
    for e in (-10, 10): setc(ctx, WHITE); circle(ctx, x + e, y - 4, 10); ctx.fill(); setc(ctx, DARK); circle(ctx, x + e, y - 4, 4); ctx.fill()
    label(ctx, 540, 290, 'РАКУШКА ВНУТРИ', NAVY, t0 + 0.1, t, 70) if t < T('скачет') - 0.1 else label(ctx, 540, 290, 'ЗВУК СКАЧЕТ!', RED, T('скачет') - 0.1, t, 80)

def s9(ctx, t):
    t0 = SC[8]; tg = T('громче') - 0.35; td = T('гаснут') - 0.3; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650'); setc(ctx, hexc('#1E1A38')); rrect(ctx, 90, 500, 900, 850, 60); ctx.fill()
    up = {1, 2, 4}
    for i in range(7):
        g = smooth((t - tg)/0.4); d = smooth((t - td)/0.4); v = 0.45 + 0.04*math.sin(t*9 + i*1.7)
        if i in up: v = lerp(v, 0.92 + 0.05*math.sin(t*10 + i), g); col = YELLOW if g > 0.1 else SEA2
        else: v = lerp(v, 0.10 + 0.015*math.sin(t*8 + i), d); col = tuple(lerp(SEA2[k], GREY[k]*0.6, d) for k in range(3)) + (1,)
        h = 760*v; x = 135 + i*120; setc(ctx, col); rrect(ctx, x, 1305 - h, 90, h, 30); ctx.fill()
        if h > 150:
            for e in (-17, 17): setc(ctx, WHITE); circle(ctx, x + 45 + e, 1305 - h + 55, 15); ctx.fill(); setc(ctx, DARK); circle(ctx, x + 45 + e, 1305 - h + 58, 6); ctx.fill()
    label(ctx, 540, 300, 'ОДНИ — ГРОМЧЕ', hexc('#B8860B'), t0 + 0.1, t, 74) if t < td else label(ctx, 540, 300, 'ДРУГИЕ ГАСНУТ', NAVY, td, t, 74)

def s10(ctx, t):
    t0 = SC[9]; tw = T('волны') - 0.5; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); sky(ctx, '#F3A35C', '#FCE3B0', -400, 1200); setc(ctx, hexc('#F4733C')); circle(ctx, 800, 640, 110); ctx.fill()
    seaband(ctx, -200, 1300, 880, 2400, t, 26, SEA2, 1.6, 320); bob = 16*math.sin(t*2.4); shell(ctx, 500, 930 + bob, 0.92, -0.35 + 0.08*math.sin(t*1.8))
    seaband(ctx, -200, 1300, 1060, 2400, t, 32, SEA1, -2.0, 380, 1); seaband(ctx, -200, 1300, 1260, 2400, t, 34, hexc('#24709E'), 2.3, 430, 2)
    label(ctx, 540, 300, 'РОВНЫЙ ГУЛ', NAVY, T('ровный') - 0.1, t, 80) if t < tw else label(ctx, 540, 300, 'КАК ВОЛНЫ!', RED, tw, t, 86)

def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300); burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

def s12(ctx, t):
    t0 = SC[11]; tm = T('молчит') - 0.15; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); setc(ctx, hexc('#3A4150')); ctx.paint()
    for j in range(-1, 12):
        for i in range(-1, 8):
            x, y = i*150, j*150 - 40; setc(ctx, hexc('#4E576A')); ctx.rectangle(x + 5, y + 5, 140, 140); ctx.fill(); setc(ctx, hexc('#68738A'))
            if (i + j) % 2: [(ctx.move_to(x + 5 + k*47, y + 5), ctx.line_to(x + 28 + k*47, y + 5), ctx.line_to(x + 28 + k*47, y + 145), ctx.line_to(x + 5 + k*47, y + 145), ctx.close_path(), ctx.fill()) for k in range(3)]
            else: [(ctx.rectangle(x + 5, y + 5 + k*47, 140, 23), ctx.fill()) for k in range(3)]
    setc(ctx, hexc('#2A303C')); ctx.rectangle(-900, 1360, 2900, 1200); ctx.fill()
    holder(ctx, 480, 1420, 0.97, 'shell', t, look=(0.9 if t > tm else -0.6*math.sin(t*2.5), 0), brow=0.8, flat=True)
    if t > tm: mute_icon(ctx, 880, 1030, 1.0, popin(t, tm))
    label(ctx, 540, 300, 'КОМНАТА БЕЗ ЗВУКОВ', NAVY, t0 + 0.1, t, 62) if t < tm else label(ctx, 540, 300, 'РАКУШКА МОЛЧИТ!', RED, tm, t, 72)

def kitchen(ctx):
    home(ctx, '#EBCB8B', '#D9A066', '#7E5236'); setc(ctx, hexc('#F7E6C4'))
    for j in range(4):
        for i in range(-2, 10): rrect(ctx, i*130 + (j % 2)*65, 720 + j*85, 120, 75, 8); ctx.fill()
    setc(ctx, hexc('#3E8A7E'))
    for i in range(3): rrect(ctx, 60 + i*330, 400, 300, 230, 18); ctx.fill()
    setc(ctx, YELLOW)
    for i in range(3): rrect(ctx, 195 + i*330, 585, 34, 16, 8); ctx.fill()

def s13(ctx, t):
    t0 = SC[12]; tk = T('кухне') - 0.2; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); kitchen(ctx); setc(ctx, hexc('#2F6B62')); ctx.rectangle(-200, 1230, 1500, 900); ctx.fill(); setc(ctx, hexc('#8A5A35')); rrect(ctx, -200, 1180, 1500, 60, 10); ctx.fill()
    k = 1 + 0.04*math.sin(t*9); u = smooth((t - t0)/0.4)
    ctx.save(); ctx.translate(520, 1185 - 155*1.35); ctx.scale(k, 2 - k); mug(ctx, 0, 0, 1.35)
    ctx.restore(); sy = 1185 - 290*1.35 + 30
    ctx.save(); ctx.rectangle(0, 0, 1080, sy + 2); ctx.clip()          # a little sea rising out of the mug
    for i, (dx, h, rr) in enumerate(((-78, 46, 62), (78, 58, 66), (0, 96, 84))):
        yy = sy + 60 - (h + 60)*u + 9*math.sin(t*5 + i*2); col = SEA2 if i < 2 else SEA1
        setc(ctx, col); circle(ctx, 520 + dx, yy, rr); ctx.fill(); ctx.rectangle(520 + dx - rr, yy, 2*rr, 300); ctx.fill()
        for q in range(7): an = math.pi*(1 + q/6); setc(ctx, FOAM); circle(ctx, 520 + dx + rr*math.cos(an), yy + rr*math.sin(an), 19 + 3*math.sin(t*6 + q)); ctx.fill()
    ctx.restore(); setc(ctx, SEA1); ellipse(ctx, 520, sy, 132, 30); ctx.fill()
    for i in range(6): v = (t*0.9 + i/6) % 1; sd = -1 if i % 2 else 1; setc(ctx, SEA2); circle(ctx, 520 + sd*(60 + 190*v), sy - 120 - 260*v*(1 - v)*2 + 190*v*v, 15*(1 - v) + 4); ctx.fill()
    mtext(ctx, 'ШШШ', 200, 900 + 10*math.sin(t*4), 70, SEA1); mtext(ctx, 'ШШШ', 880, 850 + 10*math.sin(t*4 + 1), 70, SEA1)
    label(ctx, 540, 290, 'МОРЕ ЕСТЬ НА КУХНЕ!', RED, T('есть') - 0.1, t, 64)

def s14(ctx, t):
    t0 = SC[13]; tp = T('прибой') - 0.35; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); kitchen(ctx)
    on = t > tp; holder(ctx, 460, 1415, 0.97, 'mug', t, look=(0.9, 0), brow=1.0 if on else 0.4, smile=1.0 if on else 0.0, mouth=0.1)
    if on:
        seaband(ctx, -200, 1300, lerp(1600, 1250, smooth((t - tp)/0.35)), 2400, t, 30, SEA1, 2.5, 330)
        sndwaves(ctx, 800, 740, t, SEA1, 60, 3, 1, 1, 18, 120)
    label(ctx, 540, 290, 'ПУСТАЯ КРУЖКА', NAVY, T('пустую') - 0.1, t, 76) if not on else label(ctx, 540, 290, 'ТОТ ЖЕ ПРИБОЙ!', RED, tp, t, 78)

def s15(ctx, t):
    t0 = SC[14]; tc = T('собственную') - 0.15; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); sky(ctx, '#4A3A78', '#8E5A86', -400, 2000)
    shell(ctx, 540, 955, 1.42, 0.0, 1, False); R = 270; cx, cy = 540, 950; setc(ctx, LIP); circle(ctx, cx, cy, R + 34); ctx.fill()
    ctx.save(); circle(ctx, cx, cy, R); ctx.clip(); q = smooth((t - tc)/0.25)
    setc(ctx, hexc('#FCE3B0')); ctx.paint(); seaband(ctx, 200, 900, 940, 1400, t, 22, SEA2); seaband(ctx, 200, 900, 1040, 1400, t, 24, SEA1, -2.2, 260)
    if q > 0:
        ctx.save(); ctx.translate(0, lerp(600, 0, q)); setc(ctx, hexc('#3F7F86')); ctx.rectangle(200, 600, 720, 560); ctx.fill(); setc(ctx, hexc('#7E5236')); ctx.rectangle(200, 1105, 720, 260); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, 590, 745, 190, 170, 14); ctx.fill(); setc(ctx, hexc('#8CCBE8')); ctx.rectangle(604, 759, 162, 142); ctx.fill(); setc(ctx, WHITE); ctx.rectangle(680, 750, 10, 160); ctx.fill()
        fridge(ctx, 420, 1125, 0.72, t); person(ctx, 640, 1180, 0.36, HERO, dict(smile=0.8, look=(0, -0.3), la=(130 + 10*math.sin(t*8), 20), ra=(20, 10))); ctx.restore()
    ctx.restore()
    label(ctx, 540, 290, 'НЕ МОРЕ…', NAVY, T('слушал') - 0.1, t, 84) if t < tc else label(ctx, 540, 290, '…А СВОЮ КОМНАТУ!', RED, tc, t, 72)

def s16(ctx, t):
    t0 = SC[15]; cam(ctx, 1.0 + 0.008*(t - t0), 540, 960, t); day_sky(ctx, t); hills(ctx); tk = T('кружка') - 0.1; tl = T('ладонь') - 0.1
    look = -0.9 if tk < t < tl else (0.9 if tl < t < tl + 0.8 else 0)
    person(ctx, 540, 1430, 1.0, HERO, dict(la=EAR, ra=EAR, look=(look, 0), brow=0.6, smile=0.8)); hx, hy = ear_at(540, 1430, 1.0, -1); mug(ctx, hx - 62, hy - 5, 0.62, math.pi/2, -1)
    setc(ctx, SKIN)
    for k in range(3): circle(ctx, hx - (40 + k*28), hy + 62 - 6*k, 25); ctx.fill()
    hx, hy = ear_at(540, 1430, 1.0, 1)          # cupped palm over the other ear
    rrect(ctx, hx - 34, hy - 72, 56, 120, 28); ctx.fill()
    for k in range(4): rrect(ctx, hx - 36 + k*4, hy - 92 + k*9, 26, 80, 13); ctx.fill()
    sndwaves(ctx, 260, 740, t, YELLOW, 70, 3, -1, 1, 16, 100); sndwaves(ctx, 730, 740, t, YELLOW, 50, 3, 1, 1, 16, 100)
    label(ctx, 250, 545, 'КРУЖКА', RED, tk, t, 58); label(ctx, 830, 545, 'ЛАДОНЬ', NAVY, tl, t, 58)
    label(ctx, 540, 290, 'ЧТО ШУМИТ ГРОМЧЕ?', RED, t0 + 0.05, t, 64); label(ctx, 540, 410, 'ПИШИ В КОММЕНТАХ', NAVY, T('напиши') - 0.1, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('так'), T('многие'), T('проверить'), T('сердце'), T('на'), T('ты'), T('внутри'), T('одни'), T('и'), T('а', 1), T('в', 1), T('зато'), T('приложи', 1), T('выходит'), T('что', 1))]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16))]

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
