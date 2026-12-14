"""Тренды: «Почему забываешь, зачем пришёл» (эффект двери). Фирменный плоский стиль канала."""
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


# ================= «Почему забываешь, зачем пришёл» — scenes =================
KEYS = {'ЗАБЫЛ,', 'ДВЕРЬ.', 'ЭПИЗОДЫ,', 'ГРАНИЦА.', 'ПРОШЛОЙ', 'СЦЕНЕ.', '2011', 'РАДВАНСКИ', 'НОТР-ДАМ', 'ДВЕРЬ',
        'ЧАЩЕ,', 'ПОВОРОТ.', '2021', 'СРАБОТАЛА.', 'СЧИТАТЬ', 'ПЕРЕГРУЖЕНА.', 'ДЕСЯТИ', 'ПОРОГЕ?', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
BRAIN = hexc('#F08AA0'); BRAIN2 = hexc('#C96A80')
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
WOOD = hexc('#8A5A35'); WOOD2 = hexc('#6B4429')
FLOOR_Y = 1380
DOOR_X0, DOOR_X1, DOOR_TOP = 515, 565, 700

def key_icon(ctx, x, y, s, col=YELLOW, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.5)
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(16); circle(ctx, -40, 0, 28); ctx.stroke()
    rrect(ctx, -14, -9, 96, 18, 6); ctx.fill()
    rrect(ctx, 52, 6, 14, 26, 4); ctx.fill(); rrect(ctx, 72, 6, 12, 20, 4); ctx.fill()
    ctx.restore()

def thought(ctx, x, y, r, k, a=1.0, icon=True, tail=None):
    """thought bubble centred at (x,y); tail goes toward 'tail' point"""
    if k <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.25*a))
    for dx, dy, rr in ((-0.55, 0.05, 0.55), (0, -0.25, 0.65), (0.55, 0.05, 0.55), (0, 0.25, 0.6)):
        circle(ctx, dx*r + 8, dy*r + 12, rr*r); ctx.fill()
    setc(ctx, WHITE[:3] + (a,))
    for dx, dy, rr in ((-0.55, 0.05, 0.55), (0, -0.25, 0.65), (0.55, 0.05, 0.55), (0, 0.25, 0.6)):
        circle(ctx, dx*r, dy*r, rr*r); ctx.fill()
    if tail:
        tx, ty = (tail[0] - x)/k, (tail[1] - y)/k
        for i, f in enumerate((0.55, 0.78)):
            circle(ctx, tx*f, ty*f, r*(0.16 - 0.05*i)); ctx.fill()
    if icon: key_icon(ctx, 0, 0, r/110, YELLOW, a)
    ctx.restore()

def puff(ctx, x, y, t0, t, n=10, col=WHITE):
    d = t - t0
    if d < 0 or d > 0.6: return
    rnd = random.Random(7)
    for i in range(n):
        ang = i*2*math.pi/n + rnd.uniform(-0.2, 0.2); rr = 40 + 220*smooth(d/0.5)
        setc(ctx, col[:3] + (1 - d/0.6,)); circle(ctx, x + math.cos(ang)*rr, y + math.sin(ang)*rr, 26*(1 - d/0.6) + 4); ctx.fill()

def two_rooms(ctx, glow=0.0, dim_left=0.0):
    setc(ctx, hexc('#3B3350')); ctx.rectangle(-900, -400, DOOR_X0 + 900, 2800); ctx.fill()
    setc(ctx, hexc('#2F4A55')); ctx.rectangle(DOOR_X1, -400, 2000, 2800); ctx.fill()
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-900, FLOOR_Y, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#22303A')); ctx.rectangle(DOOR_X1, FLOOR_Y, 2000, 1200); ctx.fill()
    # left room: lamp + picture
    g = cairo.RadialGradient(170, 330, 0, 170, 330, 420); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.22); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.rectangle(-900, -400, DOOR_X0 + 900, 2800); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ctx.rectangle(166, -400, 8, 660); ctx.fill()
    setc(ctx, YELLOW); ctx.move_to(110, 330); ctx.line_to(230, 330); ctx.line_to(200, 260); ctx.line_to(140, 260); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2438')); rrect(ctx, 290, 520, 150, 120, 12); ctx.fill()
    setc(ctx, hexc('#B5654A')); rrect(ctx, 304, 534, 122, 92, 8); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 390, 560, 14); ctx.fill()
    # right room: window with moon + shelf
    setc(ctx, hexc('#22303A')); rrect(ctx, 740, 300, 260, 330, 26); ctx.fill()
    setc(ctx, hexc('#1E2A4A')); rrect(ctx, 758, 318, 224, 294, 18); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 920, 390, 30); ctx.fill()
    setc(ctx, hexc('#1E2A4A')); circle(ctx, 934, 380, 26); ctx.fill()
    setc(ctx, WOOD2); rrect(ctx, 760, 820, 240, 18, 6); ctx.fill()
    setc(ctx, GREEN); circle(ctx, 810, 785, 34); ctx.fill(); setc(ctx, hexc('#B5654A')); rrect(ctx, 790, 790, 40, 32, 6); ctx.fill()
    setc(ctx, BLUE); rrect(ctx, 880, 750, 30, 70, 6); ctx.fill(); setc(ctx, ORANGE); rrect(ctx, 918, 770, 30, 50, 6); ctx.fill()
    if dim_left > 0:
        setc(ctx, (0.05, 0.04, 0.08, 0.55*dim_left)); ctx.rectangle(-900, -400, DOOR_X0 + 900, 2800); ctx.fill()
    # dividing wall with the doorway
    setc(ctx, hexc('#1B1724')); ctx.rectangle(DOOR_X0 - 10, -400, DOOR_X1 - DOOR_X0 + 20, DOOR_TOP + 400); ctx.fill()
    setc(ctx, WOOD); ctx.rectangle(DOOR_X0 - 22, DOOR_TOP - 22, DOOR_X1 - DOOR_X0 + 44, 26); ctx.fill()
    if glow > 0:
        g = cairo.RadialGradient(540, 1040, 0, 540, 1040, 420)
        g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.45*glow); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); ctx.rectangle(0, 500, 1080, 1100); ctx.fill()
    # door leaf swung open into the right room
    setc(ctx, WOOD); ctx.move_to(DOOR_X1 + 4, DOOR_TOP + 4); ctx.line_to(DOOR_X1 + 120, DOOR_TOP + 50)
    ctx.line_to(DOOR_X1 + 120, FLOOR_Y - 30); ctx.line_to(DOOR_X1 + 4, FLOOR_Y); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD2); ctx.move_to(DOOR_X1 + 30, DOOR_TOP + 90); ctx.line_to(DOOR_X1 + 96, DOOR_TOP + 120)
    ctx.line_to(DOOR_X1 + 96, 960); ctx.line_to(DOOR_X1 + 30, 960); ctx.close_path(); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, DOOR_X1 + 100, 1060, 10); ctx.fill()

def walk_x(t, t0, t1, x0, x1): return lerp(x0, x1, smooth((t - t0)/(t1 - t0)))
def walking(t, t0, t1): return t0 < t < t1
def hero_at(ctx, x, t, s=0.72, moving=False, pose=None, outfit=HERO):
    bob = -abs(math.sin(t*9))*14 if moving else 0
    rot = 0.05*math.sin(t*9) if moving else 0
    ctx.save(); ctx.translate(x, FLOOR_Y + bob); ctx.rotate(rot)
    pp = dict(la=(20, 15), ra=(20, 15))
    if moving: pp.update(la=(20 + 25*math.sin(t*9), 10), ra=(20 - 25*math.sin(t*9), 10))
    if pose: pp.update(pose)
    person(ctx, 0, 0, s, outfit, pp)
    ctx.restore()
    return x, FLOOR_Y - 830*s + bob  # head top

def qmark(ctx, x, y, s, k, col=YELLOW):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k*s, k*s)
    mtext(ctx, '?', 4, 8, 200, (0, 0, 0, 0.3)); mtext(ctx, '?', 0, 0, 200, col)
    ctx.restore()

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

# ---------- s1: hook — walks into the room, the thought pops ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.012*t, 540, 960, t)
    two_rooms(ctx, glow=smooth((t - T('дверь') + 0.1)/0.3)*(0.6 + 0.4*math.sin(t*8)) if t > T('дверь') - 0.1 else 0)
    t0, t1 = 0.0, T('забыл') - 0.05
    x, top = hero_at(ctx, walk_x(t, t0, t1, 230, 800), t, moving=walking(t, t0, t1),
                     pose=dict(look=(-0.6, -0.4), brow=0.6, mouth=0.4) if t > T('забыл') else dict(smile=0.4, look=(1, 0)))
    if t < T('забыл'):
        thought(ctx, x, top - 150, 105, popin(t, 0.15), tail=(x, top + 10))
    puff(ctx, x, top - 150, T('забыл'), t)
    if t > T('зачем') - 0.1:
        qmark(ctx, x + 10, top - 60, 1.0, popin(t, T('зачем') - 0.1))
    if t > T('дверь') - 0.05:
        label(ctx, 540, 380, 'ВИНОВАТА ДВЕРЬ', RED, T('дверь') - 0.05, t, 64, 540, 680)

# ---------- s2: the brain cuts life into scenes ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    brain(ctx, 540, 640, 1.7, t)
    # scissors cut marks + film strip
    off = (t - t0)*160
    y0 = 1010; fh = 300; fw = 300
    setc(ctx, hexc('#1B1724')); ctx.rectangle(-100, y0 - 40, 1300, fh + 80); ctx.fill()
    setc(ctx, hexc('#3B3350'))
    for i in range(-2, 30):
        xx = i*60 - off % 60
        rrect(ctx, xx, y0 - 28, 30, 18, 4); ctx.fill(); rrect(ctx, xx, y0 + fh + 10, 30, 18, 4); ctx.fill()
    pal = [hexc('#B5654A'), hexc('#2F4A55'), hexc('#5E7F9C'), hexc('#4FA36B'), hexc('#8A5A35')]
    for i in range(-1, 6):
        fx = 80 + i*(fw + 50) - off % (fw + 50)
        k = int((off + 80 - fx)//(fw + 50)) if False else i + int(off//(fw + 50))
        setc(ctx, pal[k % len(pal)]); rrect(ctx, fx, y0, fw, fh, 14); ctx.fill()
        # tiny scene: a figure in each frame
        setc(ctx, SKIN); circle(ctx, fx + fw/2, y0 + 110, 40); ctx.fill()
        setc(ctx, hexc('#2A1A12')); ctx.new_path(); ctx.arc(fx + fw/2, y0 + 100, 42, math.pi, 2*math.pi); ctx.fill()
        setc(ctx, HERO['top']); rrect(ctx, fx + fw/2 - 50, y0 + 155, 100, 110, 30); ctx.fill()
        setc(ctx, WHITE); mtext(ctx, str(k % 9 + 1), fx + 40, y0 + 60, 46, WHITE)
        # cut line between frames
        if t > T('эпизоды') - 0.1:
            ctx.set_dash([16, 12]); setc(ctx, YELLOW); ctx.set_line_width(8)
            ctx.move_to(fx + fw + 25, y0 - 50); ctx.line_to(fx + fw + 25, y0 + fh + 50); ctx.stroke(); ctx.set_dash([])
    pop_card(ctx, 540, 250, 880, 190, T('эпизоды') - 0.15, t, 'ЖИЗНЬ = ЭПИЗОДЫ', hexc('#2E4A6B'), size1=78)

# ---------- s3: doorway = boundary between scenes ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx, glow=0.5 if t > T('граница') else 0, dim_left=smooth((t - T('закончилась'))/0.4))
    hero_at(ctx, 250, t, pose=dict(look=(1, 0), smile=0.3))
    if t > T('граница') - 0.1:
        k = smooth((t - T('граница') + 0.1)/0.35)
        ctx.set_dash([26, 16]); setc(ctx, YELLOW); ctx.set_line_width(12)
        ctx.move_to(540, 420); ctx.line_to(540, 420 + (FLOOR_Y - 420)*k); ctx.stroke(); ctx.set_dash([])
        label(ctx, 540, 330, 'ГРАНИЦА', RED, T('граница') - 0.1, t, 66)
    if t > T('старая') - 0.1:
        label(ctx, 260, 520, 'СЦЕНА 1', GREY if t > T('закончилась') else hexc('#2E4A6B'), T('старая') - 0.1, t, 50)
        if t > T('закончилась'):
            k = smooth((t - T('закончилась'))/0.25)
            setc(ctx, RED); ctx.set_line_width(10); ctx.move_to(150, 515); ctx.line_to(150 + 220*k, 515); ctx.stroke()
    if t > T('начинается') - 0.1:
        label(ctx, 820, 520, 'СЦЕНА 2', GREEN, T('начинается') - 0.1, t, 50)

# ---------- s4: walks through — the thought stays behind ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx)
    w0, w1 = T('нёс') - 0.2, T('остаётся') + 0.25
    moving = walking(t, w0, w1)
    look_back = t > T('остаётся') + 0.3
    x, top = hero_at(ctx, walk_x(t, w0, w1, 250, 820), t, moving=moving,
                     pose=dict(look=(-1, -0.3), brow=0.6, mouth=0.4) if look_back else dict(look=(1, 0), smile=0.3))
    bx, by = 260, 420
    tail = (x - 40, top + 10) if t < w0 + 0.2 else None
    thought(ctx, bx, by, 115, popin(t, t0), tail=tail)
    if look_back: qmark(ctx, x + 10, top - 60, 0.8, popin(t, T('остаётся') + 0.3))
    if t > T('прошлой') - 0.1:
        label(ctx, 260, 640, 'ОСТАЛАСЬ ТУТ', ORANGE, T('прошлой') - 0.1, t, 46)

# ---------- s5: 2011, Notre Dame ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E3A50', '#1F2636')
    # lab board
    ctx.save(); ctx.translate(0, -90)
    setc(ctx, hexc('#24303F')); rrect(ctx, 90, 560, 900, 420, 30); ctx.fill()
    setc(ctx, hexc('#3B4C63')); rrect(ctx, 110, 580, 860, 380, 22); ctx.fill()
    # door icon + brain icon on board
    setc(ctx, WOOD); rrect(ctx, 220, 640, 150, 260, 10); ctx.fill(); setc(ctx, YELLOW); circle(ctx, 345, 780, 10); ctx.fill()
    arrow(ctx, 410, 770, 600, 770, WHITE, 16, popin(t, T('психолог')))
    brain(ctx, 780, 770, 0.8, t, 1.0)
    ctx.restore()
    person(ctx, 540, 1310, 0.55, SCI, dict(la=(25, 15), ra=(140, 40), smile=0.4, look=(-0.6, -0.4)))
    pop_card(ctx, 540, 210, 560, 180, t0 + 0.05, t, '2011', RED, size1=116)
    if t > T('радвански') - 0.1:
        label(ctx, 540, 1395, 'ГАБРИЭЛЬ РАДВАНСКИ', hexc('#2E4A6B'), T('радвански') - 0.2, t, 46)
    if t > T('нотр-дам') - 0.1:
        label(ctx, 540, 375, 'УНИВЕРСИТЕТ НОТР-ДАМ, США', hexc('#2E4A6B'), T('нотр-дам') - 0.1, t, 40)

# ---------- s6: the experiment — with a door vs without ----------
def mini_lane(ctx, t, y_floor, door, t0, t1, forget_t=None, ok_t=None):
    top = y_floor - 400
    setc(ctx, hexc('#3B3350')); rrect(ctx, 40, top, 1000, 400, 24); ctx.fill()
    setc(ctx, hexc('#2A2438')); rrect(ctx, 40, y_floor - 30, 1000, 60, 12); ctx.fill()
    if door:
        setc(ctx, hexc('#2F4A55')); ctx.rectangle(560, top, 480, 370); ctx.fill()
        setc(ctx, hexc('#1B1724')); ctx.rectangle(530, top, 40, 150); ctx.fill()
        setc(ctx, WOOD); ctx.rectangle(520, top + 140, 60, 16); ctx.fill()
        setc(ctx, WOOD); ctx.move_to(572, top + 156); ctx.line_to(620, top + 176); ctx.line_to(620, y_floor - 40); ctx.line_to(572, y_floor - 30); ctx.close_path(); ctx.fill()
    for tx in (130, 950):
        setc(ctx, WOOD2); rrect(ctx, tx - 60, y_floor - 120, 120, 20, 6); ctx.fill()
        rrect(ctx, tx - 50, y_floor - 100, 14, 70, 4); ctx.fill(); rrect(ctx, tx + 36, y_floor - 100, 14, 70, 4); ctx.fill()
    setc(ctx, ORANGE); rrect(ctx, 950 - 30, y_floor - 175, 60, 55, 8); ctx.fill()
    x = walk_x(t, t0, t1, 240, 830)
    mv = walking(t, t0, t1)
    ctx.save(); ctx.translate(x, y_floor - 30 - (abs(math.sin(t*9))*8 if mv else 0))
    person(ctx, 0, 0, 0.36, HERO, dict(look=(1, 0), smile=0.3) if not (forget_t and t > forget_t) else dict(look=(0, -0.5), brow=0.6, mouth=0.4))
    ctx.restore()
    # carried object: a blue box held above head
    if not (forget_t and t > forget_t):
        setc(ctx, BLUE); rrect(ctx, x - 30, y_floor - 30 - 360, 60, 50, 8); ctx.fill()
    if forget_t and t > forget_t:
        qmark(ctx, x + 70, y_floor - 300, 0.55, popin(t, forget_t), RED)
    if ok_t and t > ok_t:
        check(ctx, x + 90, y_floor - 320, 0.7, popin(t, ok_t))

def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx, '#2E3A50', '#1F2636')
    pop_card(ctx, 540, 140, 900, 130, t0 + 0.05, t, 'ВИРТУАЛЬНЫЕ КОМНАТЫ', hexc('#2E4A6B'), size1=56)
    w0, w1 = T('предметы'), T('дверь', 1) + 0.6
    mini_lane(ctx, t, 790, True, w0, w1, forget_t=T('забывали'))
    mini_lane(ctx, t, 1340, False, w0, w1, ok_t=T('без'))
    label(ctx, 300, 300, 'С ДВЕРЬЮ', RED, t0 + 0.2, t, 44)
    label(ctx, 300, 850, 'БЕЗ ДВЕРИ', GREEN, t0 + 0.35, t, 44)
    if t > T('забывали') - 0.05:
        label(ctx, 800, 300, 'ЗАБЫВАЮТ ЧАЩЕ', RED, T('забывали') - 0.05, t, 40)

# ---------- s7: twist — 2021, the door did nothing ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t, shake=5 if T('поворот') < t < T('поворот') + 0.4 else 0)
    two_rooms(ctx)
    w0, w1 = T('повторили'), T('дверь', 2) + 0.3
    x, top = hero_at(ctx, walk_x(t, w0, w1, 250, 820), t, moving=walking(t, w0, w1),
                     pose=dict(look=(1, 0), smile=0.6 if t > T('сработала') else 0.3))
    thought(ctx, x, top - 150, 100, popin(t, T('2021')), tail=(x, top + 10))
    burst(ctx, 540, 330, 0.95, T('поворот') - 0.05, t, 'ПОВОРОТ!', YELLOW, T('2021') - T('поворот') + 0.1, size=74)
    if T('2021') - 0.05 < t < T('сработала') - 0.1:
        pop_card(ctx, 540, 300, 860, 240, T('2021') - 0.05, t, '2021', RED, 'ЛОНДОН + АВСТРАЛИЯ' if t > T('лондона') - 0.1 else ' ', hexc('#2E4A6B'), 110, 56)
    if t > T('сработала') - 0.1:
        pop_card(ctx, 540, 300, 860, 190, T('сработала') - 0.1, t, 'ДВЕРЬ НЕ СРАБОТАЛА', GREEN, size1=60)
        check(ctx, x + 170, top - 120, 0.8, popin(t, T('сработала')))

# ---------- s8: forgetting only with mental arithmetic ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx, glow=0.6 if T('дверь', 3) - 0.1 < t < T('стирает') + 0.4 else 0)
    w0, w1 = T('дверь', 3) - 0.6, T('стирает') + 0.1
    over = t > T('считать') - 0.1
    x, top = hero_at(ctx, walk_x(t, w0, w1, 290, 800), t, moving=walking(t, w0, w1),
                     pose=dict(look=(0, -0.6), brow=0.7, mouth=0.3, sweat=over) if over else dict(look=(1, 0), smile=0.3))
    if t < T('стирает'):
        thought(ctx, x, top - 300, 95, popin(t, t0), tail=(x, top - 140))
    puff(ctx, x, top - 300, T('стирает'), t)
    if over:
        k = popin(t, T('считать') - 0.1)
        nums = ['7+5', '×3', '19', '−4', '36', '+8']
        cx, cy = x, top - 95
        for i, s in enumerate(nums):
            a = t*1.6 + i*2*math.pi/len(nums)
            px, py = clamp(cx + math.cos(a)*230*k, 80, 1000), cy + math.sin(a)*55*k
            ctx.save(); ctx.translate(px, py); ctx.scale(k, k)
            setc(ctx, (0, 0, 0, 0.35)); rrect(ctx, -62, -34, 128, 70, 20); ctx.fill()
            setc(ctx, ORANGE if i % 2 else BLUE); rrect(ctx, -66, -40, 128, 70, 20); ctx.fill()
            mtext(ctx, s, -2, 14, 40, WHITE)
            ctx.restore()
    if T('только') - 0.1 < t < T('перегружена') - 0.1:
        pop_card(ctx, 540, 280, 880, 220, T('только') - 0.1, t, 'ЗАБЫВАЛИ, КОГДА', hexc('#2E4A6B'), 'СЧИТАЛИ В УМЕ', RED, 62, 62)
    if t > T('перегружена') - 0.1:
        pop_card(ctx, 540, 280, 880, 220, T('перегружена') - 0.1, t, 'ГОЛОВА', hexc('#2E4A6B'), 'ПЕРЕГРУЖЕНА', RED, 72, 72)

# ---------- s9: don't hold ten things at once ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx)
    x, top = hero_at(ctx, 540, t, s=0.72, pose=dict(look=(0, -0.6), smile=0.5))
    k10 = popin(t, T('десяти') - 0.1)
    if k10 > 0:
        rnd = random.Random(3)
        for i in range(10):
            a = -math.pi + (i + 0.5)*math.pi/10
            px, py = 540 + math.cos(a)*400, top - 40 + math.sin(a)*330
            ctx.save(); ctx.translate(px, py); ctx.scale(k10, k10)
            setc(ctx, GREY); circle(ctx, 0, 0, 46); ctx.fill()
            mtext(ctx, str(i + 1), 0, 15, 40, hexc('#2A2438'))
            ctx.restore()
            if t > T('сразу') - 0.1: xcross(ctx, px, py, 0.55, popin(t, T('сразу') - 0.1 + 0.03*i))
    if t > T('сразу') + 0.2:
        thought(ctx, 540, top - 120, 100, popin(t, T('сразу') + 0.2), tail=(540, top + 10))
    pop_card(ctx, 540, 230, 860, 170, T('идёшь') - 0.1, t, 'ИДЁШЬ ЗА ЧЕМ-ТО?', hexc('#2E4A6B'), size1=62)

# ---------- s10: outro ----------
def s10(ctx, t):
    t0 = SC[9]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    two_rooms(ctx, glow=0.4)
    for i in range(14):
        a = i*2*math.pi/14 + t*0.3
        setc(ctx, YELLOW[:3] + (0.06,)); ctx.move_to(540, 1000); ctx.arc(540, 1000, 900, a, a + 0.12); ctx.close_path(); ctx.fill()
    x, top = hero_at(ctx, 540, t, s=0.72, pose=dict(la=(25, 30), ra=(150, 30), look=(0, -0.6), brow=0.4, mouth=0.4))
    qmark(ctx, 540, top - 40, 0.7, popin(t, t0 + 0.1))
    pop_card(ctx, 540, 280, 900, 250, t0 + 0.05, t, 'ЧТО ТЫ ЗАБЫВАЛ', hexc('#2E4A6B'), 'НА ПОРОГЕ?', RED, 72, 72)
    for j, (xx, yy, txt, col) in enumerate(((200, 760, 'КЛЮЧИ', ORANGE), (860, 760, 'ТЕЛЕФОН', BLUE), (200, 1200, 'ОЧКИ', GREEN), (840, 1200, 'ЗАЧЕМ ШЁЛ', RED))):
        if t > T('пиши') - 0.2 + 0.15*j:
            label(ctx, xx, yy, txt, col, T('пиши') - 0.2 + 0.15*j, t, 42)

SC = [0.0, T('мозг') - 0.12, T('дверной') - 0.12, T('мысль') - 0.1, T('2011') - 0.25, T('студенты') - 0.1,
      T('теперь') - 0.15, T('люди') - 0.1, T('так') - 0.1, T('ты', 1) - 0.15]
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
