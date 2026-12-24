"""Тренды: «Почему зимой бьёт током». Фирменный плоский стиль канала."""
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


# ================= «Почему зимой бьёт током» — scenes =================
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

KEYS = {'ТОКОМ', 'РУЧКИ?', 'КОВРУ,', 'ЗАРЯД.', 'ВЛАЖНЫЙ', 'УНОСИТ,', 'ЗИМОЙ', 'СУШИТ', 'ЩЁЛК!', 'ИСКРОЙ.', 'СТРАННОЕ:',
        'ТЫСЯЧИ', 'ВОЛЬТ,', 'ДВАДЦАТИ', 'ТЫСЯЧ.', 'РОЗЕТКЕ', 'ДВЕСТИ', 'ДВАДЦАТЬ,', 'МИЛЛИОННОЙ', 'КАПЛЯ.', 'ДВУХ', 'ТЫСЯЧ',
        'ВОЛЬТ', 'ЧУВСТВУЕМ.', 'ХИТРОСТЬ:', 'КЛЮЧОМ.', 'КЛЮЧ,', 'ПАЛЕЦ.', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B'); GREY = hexc('#B8B4AC')
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
DOOR = hexc('#8A5A3A'); DOOR2 = hexc('#6E4529'); METAL = hexc('#D8D4CC'); METAL2 = hexc('#A9A49A')
RUG = hexc('#B5463C'); RUG2 = hexc('#D9654F'); SPARK = hexc('#BFE8FF'); KEYC = hexc('#E8B23C')
PLUS = hexc('#F4BE3C'); WATER = hexc('#7FC4F0')

def flat_bg(ctx, top, bot):
    g = cairo.LinearGradient(0, -400, 0, 2400); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()

def home(ctx, wall='#3B3350', floor='#2A2438', window=True, snow_t=None):
    setc(ctx, hexc(wall)); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc(floor)); ctx.rectangle(-900, 1500, 2900, 1000); ctx.fill()
    setc(ctx, (0, 0, 0, 0.15)); ctx.rectangle(-900, 1490, 2900, 14); ctx.fill()
    if window:
        setc(ctx, hexc('#2A2540')); rrect(ctx, 60, 250, 320, 420, 30); ctx.fill()
        setc(ctx, hexc('#24345A')); rrect(ctx, 80, 270, 280, 380, 20); ctx.fill()
        setc(ctx, hexc('#2A2540')); ctx.rectangle(214, 270, 12, 380); ctx.fill()
        if snow_t is not None:
            ctx.save(); rrect(ctx, 80, 270, 280, 380, 20); ctx.clip()
            for i in range(22):
                x = 80 + (i*67) % 280 + 10*math.sin(snow_t*1.3 + i)
                y = 270 + ((i*53 + snow_t*70) % 380)
                setc(ctx, (1, 1, 1, 0.85)); circle(ctx, x, y, 6 + (i % 3)*2); ctx.fill()
            ctx.restore()

def rug(ctx, x, y, w, h):
    setc(ctx, RUG); rrect(ctx, x - w/2, y - h/2, w, h, 30); ctx.fill()
    setc(ctx, RUG2); ctx.set_line_width(10); rrect(ctx, x - w/2 + 30, y - h/2 + 20, w - 60, h - 40, 20); ctx.stroke()
    setc(ctx, YELLOW)
    for i in range(7): circle(ctx, x - w/2 + 80 + i*(w - 160)/6, y, 10); ctx.fill()

def door(ctx, x, y, s=1.0, glow=0.0):
    """door with round knob; (x,y) = bottom centre. knob at (x+s*150, y-s*820)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2A2030')); rrect(ctx, -240, -1300, 480, 1310, 18); ctx.fill()
    setc(ctx, DOOR); rrect(ctx, -215, -1280, 430, 1280, 12); ctx.fill()
    setc(ctx, DOOR2)
    rrect(ctx, -170, -1220, 340, 440, 16); ctx.fill(); rrect(ctx, -170, -700, 340, 600, 16); ctx.fill()
    knob(ctx, 150, -820, 1.0, glow)
    ctx.restore()

def knob(ctx, x, y, s=1.0, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 160); g.add_color_stop_rgba(0, SPARK[0], SPARK[1], SPARK[2], 0.7*glow); g.add_color_stop_rgba(1, SPARK[0], SPARK[1], SPARK[2], 0)
        ctx.set_source(g); circle(ctx, 0, 0, 160); ctx.fill()
    setc(ctx, METAL2); circle(ctx, 0, 0, 58); ctx.fill()
    setc(ctx, METAL); circle(ctx, -4, -4, 46); ctx.fill()
    setc(ctx, (1, 1, 1, 0.7)); ellipse(ctx, -18, -20, 14, 9); ctx.fill()
    ctx.restore()

def spark(ctx, x0, y0, x1, y1, k, t, w=10):
    """jagged electric spark from (x0,y0) to (x1,y1), k = intensity 0..1"""
    if k <= 0: return
    rnd = random.Random(int(t*30))
    n = 7; pts = []
    for i in range(n + 1):
        u = i/n; px = lerp(x0, x1, u); py = lerp(y0, y1, u)
        if 0 < i < n:
            nx, ny = -(y1 - y0), (x1 - x0); L = max(1, math.hypot(nx, ny))
            o = rnd.uniform(-1, 1)*0.18*math.hypot(x1 - x0, y1 - y0)
            px += nx/L*o; py += ny/L*o
        pts.append((px, py))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, col in ((w*4, SPARK[:3] + (0.35*k,)), (w*1.8, SPARK[:3] + (0.9*k,)), (w*0.7, (1, 1, 1, k))):
        setc(ctx, col); ctx.set_line_width(lw)
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke()
    g = cairo.RadialGradient(x1, y1, 0, x1, y1, 140); g.add_color_stop_rgba(0, 1, 1, 1, 0.8*k); g.add_color_stop_rgba(1, SPARK[0], SPARK[1], SPARK[2], 0)
    ctx.set_source(g); circle(ctx, x1, y1, 140); ctx.fill()

def charge(ctx, x, y, r, a=1.0, sign='+', col=PLUS):
    if a <= 0 or r <= 0: return
    setc(ctx, col[:3] + (a,)); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#2A2236')[:3] + (a,)); ctx.set_line_width(r*0.28); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - r*0.5, y); ctx.line_to(x + r*0.5, y); ctx.stroke()
    if sign == '+': ctx.move_to(x, y - r*0.5); ctx.line_to(x, y + r*0.5); ctx.stroke()

def body_charges(ctx, x, y, s, t, k, n=14):
    """charges sprinkled over a person() with feet at (x,y)"""
    rnd = random.Random(5)
    for i in range(n):
        if k*n <= i: break
        px = x + rnd.uniform(-150, 150)*s; py = y - rnd.uniform(70, 470)*s
        wob = 6*math.sin(t*5 + i)
        a = clamp(k*n - i)
        charge(ctx, px + wob, py, 26*s*1.3, a)

def zap_hair(ctx, x, y, s, k):
    """hair standing on end above head"""
    if k <= 0: return
    hx, hy = head_c(x, y, s)
    setc(ctx, HERO['hair']); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(26*s)
    for i in range(9):
        a = -math.pi/2 + (i - 4)*0.28
        r0 = 110*s; r1 = (110 + 90*k)*s
        ctx.move_to(hx + math.cos(a)*r0, hy - 20*s + math.sin(a)*r0); ctx.line_to(hx + math.cos(a)*r1, hy - 20*s + math.sin(a)*r1); ctx.stroke()

def droplet(ctx, x, y, r, a=1.0, col=WATER):
    if a <= 0 or r <= 0.5: return
    setc(ctx, col[:3] + (a,)); ctx.new_path()
    ctx.move_to(x, y - r*1.6); ctx.curve_to(x + r*0.9, y - r*0.4, x + r, y + r*0.9, x, y + r); ctx.curve_to(x - r, y + r*0.9, x - r*0.9, y - r*0.4, x, y - r*1.6); ctx.fill()
    setc(ctx, (1, 1, 1, 0.6*a)); ellipse(ctx, x - r*0.35, y, r*0.18, r*0.3); ctx.fill()

def radiator(ctx, x, y, s, t, hot=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for i in range(7):
        setc(ctx, hexc('#E9E6DE') if i % 2 == 0 else hexc('#D6D2C8')); rrect(ctx, -210 + i*60, -300, 56, 300, 24); ctx.fill()
    setc(ctx, hexc('#B8B4AC')); ctx.rectangle(-220, -60, 440, 16); ctx.fill(); ctx.rectangle(-220, -270, 440, 16); ctx.fill()
    if hot > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12)
        for i in range(4):
            ph = (t*0.8 + i*0.25) % 1.0
            setc(ctx, ORANGE[:3] + (hot*(1 - ph)*0.9,))
            bx = -150 + i*100; by = -330 - ph*220
            ctx.move_to(bx, by)
            for j in range(1, 5): ctx.line_to(bx + 18*math.sin(j*1.6 + t*4), by - j*26)
            ctx.stroke()
    ctx.restore()

def hygrometer(ctx, x, y, r, val, col):
    """dial showing humidity percentage"""
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 10, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    ctx.set_line_width(r*0.16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, hexc('#E2DDD2')); ctx.new_path(); ctx.arc(x, y, r*0.72, math.pi*0.8, math.pi*2.2); ctx.stroke()
    setc(ctx, col); ctx.new_path(); ctx.arc(x, y, r*0.72, math.pi*0.8, math.pi*(0.8 + 1.4*val/100)); ctx.stroke()
    droplet(ctx, x, y - r*0.18, r*0.2, 1.0, col)
    mtext(ctx, f'{int(round(val))}%', x, y + r*0.55, r*0.42, hexc('#2A2236'))

def socket(ctx, x, y, s):
    if s <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -150 + 10, -150 + 14, 300, 300, 50); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, -150, -150, 300, 300, 50); ctx.fill()
    setc(ctx, hexc('#DCD7CC')); circle(ctx, 0, 0, 110); ctx.fill()
    setc(ctx, hexc('#2A2236')); circle(ctx, -45, 0, 20); ctx.fill(); circle(ctx, 45, 0, 20); ctx.fill()
    ctx.restore()

def stopwatch(ctx, x, y, r, t, spin=0.0):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 12, r); ctx.fill()
    setc(ctx, hexc('#2A2236')); rrect(ctx, x - r*0.18, y - r*1.28, r*0.36, r*0.25, 10); ctx.fill()
    setc(ctx, RED); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r*0.84); ctx.fill()
    setc(ctx, hexc('#2A2236'))
    for i in range(12):
        a = i*math.pi/6; ctx.set_line_width(8)
        ctx.move_to(x + math.cos(a)*r*0.68, y + math.sin(a)*r*0.68); ctx.line_to(x + math.cos(a)*r*0.78, y + math.sin(a)*r*0.78); ctx.stroke()
    a = -math.pi/2 + spin
    ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.62, y + math.sin(a)*r*0.62); ctx.stroke()
    circle(ctx, x, y, 14); ctx.fill()

def key(ctx, x, y, s, ang=0.0):
    """key; tip at local (260, 0) * s"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, KEYC); circle(ctx, -60, 0, 70); ctx.fill()
    setc(ctx, hexc('#3B3350')); circle(ctx, -80, 0, 24); ctx.fill()
    setc(ctx, KEYC); rrect(ctx, -10, -18, 270, 36, 12); ctx.fill()
    ctx.rectangle(170, 10, 26, 40); ctx.fill(); ctx.rectangle(220, 10, 26, 30); ctx.fill()
    ctx.restore()

def hand(ctx, x, y, s, finger=True, sleeve=None):
    """hand reaching right; fingertip at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, sleeve or HERO['top']); rrect(ctx, -900, -80, 560, 160, 60); ctx.fill()
    setc(ctx, SKIN); rrect(ctx, -380, -85, 250, 170, 70); ctx.fill()
    if finger:
        rrect(ctx, -180, -60, 180, 50, 25); ctx.fill()
        setc(ctx, hexc('#D99A74')); rrect(ctx, -200, -5, 110, 44, 22); ctx.fill()
        rrect(ctx, -220, 35, 90, 40, 20); ctx.fill()
    else:
        for i, dy in enumerate((-55, -10, 35)):
            setc(ctx, SKIN if i == 0 else hexc('#D99A74')); rrect(ctx, -200, dy, 100, 42, 21); ctx.fill()
    ctx.restore()

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: zap at the door handle
    tz = 0.9
    sh = 14 if tz < t < tz + 0.5 else 0
    cam(ctx, 1.05 + 0.01*t, 540, 960, t, shake=sh)
    home(ctx, snow_t=t)
    door(ctx, 760, 1560, 1.0, glow=clamp(1 - (t - tz)/0.8) if t > tz else 0.0)
    jolt = t > tz
    reach = smooth(t/0.8)
    hx = 330; hy = 1560
    pose = dict(ra=(lerp(20, 82, reach), 0), la=(20, 10), look=(1, -0.2), mouth=0.9 if jolt else 0.1, brow=1.0 if jolt else 0.0)
    if jolt: pose.update(ra=(70, -40), look=(0.6, -0.5))
    person(ctx, hx, hy, 0.82, HERO, pose)
    zap_hair(ctx, hx, hy, 0.82, smooth((t - tz)/0.2) if jolt else 0)
    if tz - 0.05 < t < tz + 0.35:
        spark(ctx, hx + 378*0.82 + 10, hy - 520*0.82, 910, 740, 1.0, t, 9)
    burst(ctx, 880, 520, 0.9, tz, t, 'БАХ!', YELLOW, 1.4, 110)
    if t > T('током') - 0.1: label(ctx, 540, 230, 'ПОЧЕМУ БЬЁТ ТОКОМ?', NAVY, T('током') - 0.1, t, 54)

def s2(ctx, t):  # shuffling on carpet, charge builds up
    t0 = SC[1]; tz = T('заряд')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    home(ctx, snow_t=t)
    rug(ctx, 540, 1600, 960, 200)
    x = 540 + 90*math.sin((t - t0)*2.6)
    bob = 10*abs(math.sin((t - t0)*5.2))
    person(ctx, x, 1600 - bob, 0.85, HERO, dict(la=(25, 15), ra=(25, 15), look=(0, 0.2), smile=0.3))
    # rubbing sparks under shoes
    for i in range(3):
        ph = ((t - t0)*2 + i*0.33) % 1
        charge(ctx, x - 60 + i*60, 1590 - ph*160, 18, (1 - ph)*0.9, '-', BLUE)
    k = smooth((t - T('копится') + 0.1)/(tz - T('копится') + 0.4))
    body_charges(ctx, x, 1600 - bob, 0.85, t, k, 14)
    zap_hair(ctx, x, 1600 - bob, 0.85, k*0.6)
    label(ctx, 540, 230, 'ТРЕНИЕ О КОВЁР', NAVY, T('трутся') - 0.1, t, 52)
    if t > tz - 0.1: pop_card(ctx, 540, 400, 640, 140, tz - 0.1, t, 'ЗАРЯД КОПИТСЯ', ORANGE)

def s3(ctx, t):  # summer: humid air carries the charge away
    t0 = SC[2]; tu = T('уносит')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#8FCBE8'), hexc('#E9F4E0'))
    setc(ctx, hexc('#7FBF6A')); ctx.rectangle(-900, 1500, 2900, 1000); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 850, 330, 90); ctx.fill()
    person(ctx, 540, 1580, 0.85, HERO, dict(la=(25, 10), ra=(25, 10), smile=0.7, look=(0, -0.3)))
    hygrometer(ctx, 200, 520, 120, lerp(30, 70, smooth((t - t0)/1.2)), BLUE)
    rnd = random.Random(9)
    k_away = smooth((t - T('воздух') + 0.1)/1.6)
    for i in range(12):
        bx = 540 + rnd.uniform(-130, 130); by = 1580 - rnd.uniform(100, 460)*0.85
        dx = rnd.uniform(-1, 1); dy = rnd.uniform(-1, -0.3)
        px = bx + dx*520*k_away; py = by + dy*420*k_away
        a = 1 - smooth((k_away - 0.6)/0.4)
        charge(ctx, px, py, 26, a)
        droplet(ctx, px + 26, py - 30, 16*clamp(k_away*3), a)
    for i in range(10):
        x = (i*137 + (t - t0)*40) % 1200 - 60; y = 300 + (i*211) % 1000 + 15*math.sin(t*2 + i)
        droplet(ctx, x, y, 14, 0.55)
    label(ctx, 540, 230, 'ЛЕТОМ ВЛАЖНО', BLUE, t0 + 0.05, t, 56)
    if t > tu: pop_card(ctx, 700, 520, 520, 130, tu, t, 'ЗАРЯД УХОДИТ', GREEN)

def s4(ctx, t):  # winter: heating dries the air, charge stays
    t0 = SC[3]; ts = T('сушит'); td = T('деться')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    home(ctx, wall='#3B3350', snow_t=t)
    radiator(ctx, 260, 1480, 0.8, t, hot=smooth((t - T('отопление'))/0.4))
    hum = lerp(45, 7, smooth((t - ts)/1.4))
    hygrometer(ctx, 800, 470, 130, hum, RED if hum < 20 else BLUE)
    person(ctx, 680, 1580, 0.82, HERO, dict(la=(25, 10), ra=(25, 10), look=(-0.6, 0.1), brow=0.6 if t > td else 0.2, sweat=t > td))
    k = 0.6 + 0.4*smooth((t - T('заряду') + 0.1)/0.6)
    body_charges(ctx, 680, 1580, 0.82, t, k, 16)
    zap_hair(ctx, 680, 1580, 0.82, k)
    label(ctx, 540, 230, 'ЗИМОЙ СУХО', RED, t0 + 0.05, t, 58)
    if t > td - 0.2: pop_card(ctx, 540, 820, 640, 140, td - 0.2, t, 'ЗАРЯДУ НЕКУДА ДЕТЬСЯ', NAVY, size1=54)

def s5(ctx, t):  # close-up: finger to knob, ZAP
    t0 = SC[4]; tz = T('щёлк')
    sh = 18 if tz - 0.05 < t < tz + 0.45 else 0
    cam(ctx, 1.0 + 0.03*(t - t0), 540, 960, t, shake=sh)
    flat_bg(ctx, hexc('#4A3A30'), hexc('#2A2030'))
    # big door surface
    setc(ctx, DOOR); rrect(ctx, 560, -200, 900, 2400, 20); ctx.fill()
    setc(ctx, DOOR2); rrect(ctx, 640, 100, 700, 600, 20); ctx.fill(); rrect(ctx, 640, 1250, 700, 900, 20); ctx.fill()
    kx, ky = 760, 960
    setc(ctx, METAL2); rrect(ctx, kx - 70, ky - 200, 140, 400, 60); ctx.fill()
    knob(ctx, kx, ky, 2.0, glow=clamp(1 - (t - tz)/0.8) if t > tz else 0.25*smooth((t - t0)/1.5))
    k = smooth((t - t0)/(tz - t0 - 0.05))
    gap = lerp(520, 150, k) if t < tz else 150 + 160*smooth((t - tz)/0.25)
    fx = kx - 110 - gap
    hand(ctx, fx, ky - 10, 1.0)
    # charges crowding at fingertip
    for i in range(6):
        a = (1 - smooth((t - tz)/0.15)) if t > tz else k
        charge(ctx, fx - 60 - (i % 3)*70, ky - 70 + (i//3)*110, 22, a*0.95)
    if tz - 0.04 < t < tz + 0.4:
        spark(ctx, fx + 10, ky - 35, kx - 110, ky - 20, 1.0 - smooth((t - tz - 0.25)/0.15), t, 12)
    burst(ctx, 380, 560, 0.95, tz, t, 'ЩЁЛК!', YELLOW, 1.4, 110)
    if t > T('искрой') - 0.1: label(ctx, 540, 1250, 'ИСКРА', NAVY, T('искрой') - 0.1, t, 60)

def s6(ctx, t):  # thousands of volts
    t0 = SC[5]; tv = T('тысячи'); t20 = T('двадцати')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E2850'), hexc('#1E1A30'))
    for i in range(5):
        a = 0.25 + 0.2*math.sin(t*6 + i)
        spark(ctx, 100 + i*220, 500, 160 + i*220, 1300, a*smooth((t - tv)/0.3), t + i, 6)
    person(ctx, 540, 1640, 0.62, HERO, dict(la=(30, 10), ra=(30, 10), mouth=0.8, brow=1.0, look=(0, -0.6)))
    zap_hair(ctx, 540, 1640, 0.62, 1.0)
    label(ctx, 540, 230, 'САМОЕ СТРАННОЕ', NAVY, t0 + 0.05, t, 56)
    if t > tv:
        val = 3000 if t < t20 else int(round(lerp(3000, 20000, smooth((t - t20)/0.5))/1000)*1000)
        txt = f'{val:,}'.replace(',', ' ') + ' В'
        if t >= t20 + 0.5: txt = '20 000+ В'
        pop_card(ctx, 540, 560, 780, 220, tv, t, txt, RED, size1=120)
        if t < t20: mtext(ctx, 'ТЫСЯЧИ ВОЛЬТ', 540, 760, 52, WHITE)
        else: mtext(ctx, 'ИНОГДА БОЛЬШЕ 20 000', 540, 760, 52, YELLOW)

def s7(ctx, t):  # vs socket 220 V
    t0 = SC[6]; tn = T('двести')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    # bars
    hb = 1000*smooth((t - t0)/0.5); hs = 1000*220/20000*smooth((t - tn + 0.1)/0.4)
    setc(ctx, YELLOW); rrect(ctx, 200, 1250 - hb*0.9, 260, hb*0.9, 20); ctx.fill()
    setc(ctx, BLUE); rrect(ctx, 620, 1250 - max(hs, 0.1), 260, max(hs, 0.1), 10); ctx.fill()
    if hb > 100: bolt(ctx, 330, 1250 - hb*0.9 + 130, 0.9)
    mtext(ctx, 'ИСКРА', 330, 1330, 56, WHITE); mtext(ctx, '20 000 В', 330, 1250 - hb*0.9 - 40, 60, YELLOW)
    socket(ctx, 750, 1020, 0.7*popin(t, t0 + 0.1))
    mtext(ctx, 'РОЗЕТКА', 750, 1330, 56, WHITE)
    if t > tn: label(ctx, 750, 790, '220 В', BLUE, tn, t, 72)

def s8(ctx, t):  # very short, tiny energy
    t0 = SC[7]; tm = T('миллионной'); tk = T('капля')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E4A6B'), hexc('#1E2A40'))
    stopwatch(ctx, 540, 700, 230, t, spin=(t - t0)*0.4)
    if t > tm: pop_card(ctx, 540, 1060, 860, 200, tm, t, '< 0,000001 СЕК', RED, 'МЕНЬШЕ МИЛЛИОННОЙ', NAVY, size1=84, size2=48)
    if t > T('энергии') - 0.1:
        k = popin(t, T('энергии') - 0.1)
        droplet(ctx, 540, 1330, 60*k, 1.0, YELLOW)
        if t > tk: label(ctx, 540, 1210, 'ЭНЕРГИИ — КАПЛЯ', ORANGE, tk, t, 56)
    if t > tk + 0.3: check(ctx, 820, 1330, 0.8, smooth((t - tk - 0.3)/0.3))
    label(ctx, 540, 230, 'ПОЧЕМУ НЕ ОПАСНО?', NAVY, t0 + 0.05, t, 54)

def s9(ctx, t):  # we do not feel below 2000 V
    t0 = SC[8]; tc = T('чувствуем')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    home(ctx, snow_t=t)
    # meter
    setc(ctx, WHITE); rrect(ctx, 100, 380, 120, 1100, 60); ctx.fill()
    lvl = 0.5 + 0.35*math.sin((t - t0)*2.2)
    setc(ctx, GREEN); rrect(ctx, 115, 1465 - 1070*lvl*0.55, 90, 1070*lvl*0.55, 45); ctx.fill()
    ty = 1465 - 1070*0.55
    setc(ctx, RED); ctx.set_line_width(10); ctx.set_dash([24, 16]); ctx.move_to(60, ty); ctx.line_to(1020, ty); ctx.stroke(); ctx.set_dash([])
    label(ctx, 640, ty - 70, '2 000 В — ПОРОГ', RED, T('двух') - 0.1, t, 48)
    person(ctx, 640, 1600, 0.75, HERO, dict(la=(25, 10), ra=(25, 10), smile=0.6, look=(-0.4, 0)))
    rnd = random.Random(3)
    for i in range(7):
        ph = ((t - t0)*1.2 + i/7) % 1
        x = 640 + rnd.uniform(-260, 260); y = 1500 - ph*300
        spark(ctx, x, y, x + 20, y - 40, 0.5*(1 - ph), t + i, 3)
    if t > tc: pop_card(ctx, 640, 1000, 620, 140, tc, t, 'НЕ ЧУВСТВУЕМ', GREEN)
    label(ctx, 540, 230, 'СЛАБЫЕ РАЗРЯДЫ', NAVY, t0 + 0.05, t, 54)

def s10(ctx, t):  # trick: key first
    t0 = SC[9]; tk = T('ключом'); ti = T('искра', 1); tp = T('палец')
    sh = 12 if ti < t < ti + 0.4 else 0
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t, shake=sh)
    flat_bg(ctx, hexc('#4A3A30'), hexc('#2A2030'))
    setc(ctx, DOOR); rrect(ctx, 560, -200, 900, 2400, 20); ctx.fill()
    setc(ctx, DOOR2); rrect(ctx, 640, 100, 700, 600, 20); ctx.fill(); rrect(ctx, 640, 1250, 700, 900, 20); ctx.fill()
    kx, ky = 760, 960
    setc(ctx, METAL2); rrect(ctx, kx - 70, ky - 200, 140, 400, 60); ctx.fill()
    knob(ctx, kx, ky, 2.0, glow=clamp(1 - (t - ti)/0.8) if t > ti else 0.0)
    k = smooth((t - T('коснись'))/(ti - T('коснись')))
    gap = lerp(420, 30, k)
    kxt = kx - 110 - gap  # key tip x
    hand(ctx, kxt - 250, ky + 10, 1.0, finger=False)
    key(ctx, kxt - 260, ky - 10, 1.0)
    if ti - 0.04 < t < ti + 0.45:
        spark(ctx, kxt, ky - 10, kx - 110, ky - 10, 1.0 - smooth((t - ti - 0.3)/0.15), t, 11)
    label(ctx, 540, 230, 'ХИТРОСТЬ', GREEN, t0 + 0.05, t, 60)
    if t > tk: label(ctx, 300, 700, 'КЛЮЧ', ORANGE, tk, t, 56)
    if t > tp - 0.1:
        check(ctx, 300, 1180, 1.0, smooth((t - tp + 0.1)/0.3))
        mtext(ctx, 'ПАЛЕЦ ЦЕЛ', 300, 1330, 54, WHITE)

def s11(ctx, t):  # CTA
    t0 = SC[10]; tp = T('пиши')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    home(ctx, snow_t=t)
    door(ctx, 820, 1560, 0.9)
    person(ctx, 380, 1560, 0.85, HERO, dict(smile=0.8, look=(0.3, -0.2), la=(150, 40), ra=(25, 10)))
    zap_hair(ctx, 380, 1560, 0.85, 0.8)
    body_charges(ctx, 380, 1560, 0.85, t, 1.0, 6)
    label(ctx, 540, 230, 'ТЕБЯ ТОЖЕ БЬЁТ?', NAVY, t0 + 0.05, t, 58)
    if t > tp: label(ctx, 540, 370, 'ПИШИ В КОММЕНТАРИЯХ', RED, tp, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('ты'), T('летом'), PREV('зимой', 1), T('тянешься'), PREV('теперь'), PREV('розетке'),
                                  T('но'), PREV('заряды'), T('хитрость'), PREV('тебя', 1))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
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
