"""Тренды: «Почему песня застревает в голове» (ушной червь). Фирменный плоский стиль канала."""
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
# ================= «Почему утром ты выше» — scenes =================
KEYS = {'УТРОМ', 'ВЫШЕ,', 'ВЕЧЕРОМ.', 'САНТИМЕТР!', 'ДИСКИ,', 'ПОДУШЕЧКИ,', 'ЖИДКОСТИ.', 'ДАВИТ', 'ВЫЖИМАЕТСЯ,', 'ПРОСЕДАЮТ,',
        'НИЖЕ.', 'ПЕРВЫЕ', 'ЧАСЫ', 'ЛЕЖИШЬ.', 'ГУБКА.', 'ВЫШЕ.', 'ПОВОРОТ.', 'КОСМОСЕ', 'ТРЁХ', 'ПРОЦЕНТОВ', 'ПЯТИ',
        'САНТИМЕТРОВ!', 'ЗЕМЛЕ', 'ОБРАТНО.', 'УТРА.', 'НИЖЕ?', 'КОММЕНТАРИЯХ.'}
HERO = dict(top=hexc('#5FA8D3'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
PJ = dict(top=hexc('#E8833A'), pants=hexc('#C96A3A'), shoes=hexc('#E8B48F'), hair=hexc('#2A1A12'))
ASTRO = dict(top=hexc('#F2EFE8'), pants=hexc('#DCD8CF'), shoes=hexc('#8A8F99'), hair=hexc('#2A1A12'), gloves=hexc('#F4F4F4'), zip=hexc('#D9483B'))
NAVY = hexc('#2E4A6B'); DISC = hexc('#7FC4F0'); DISC2 = hexc('#4F9AD0')
FLOOR_Y = 1380

def tall(ctx, x, y, k, fn):
    """draw fn() stretched vertically by k around the feet (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(1, k); ctx.translate(-x, -y); fn(); ctx.restore()

def ruler(ctx, x, y0, y1, w=90):
    setc(ctx, hexc('#F1E6CF')); rrect(ctx, x - w/2, y1, w, y0 - y1, 14); ctx.fill()
    setc(ctx, hexc('#8A6C55')); ctx.set_line_width(5)
    i = 0; yy = y0 - 20
    while yy > y1 + 10:
        L = 50 if i % 5 == 0 else 25
        ctx.move_to(x - w/2, yy); ctx.line_to(x - w/2 + L, yy); ctx.stroke(); yy -= 24; i += 1

def mark(ctx, x0, x1, y, col, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(10); ctx.set_dash([24, 14]); ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke(); ctx.set_dash([])

def sun(ctx, x, y, r, t):
    setc(ctx, YELLOW); circle(ctx, x, y, r); ctx.fill()
    ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10):
        a = i*math.pi/5 + t*0.6
        ctx.move_to(x + math.cos(a)*(r + 18), y + math.sin(a)*(r + 18)); ctx.line_to(x + math.cos(a)*(r + 48), y + math.sin(a)*(r + 48)); ctx.stroke()

def moon(ctx, x, y, r, bg):
    setc(ctx, hexc('#F1E6CF')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc(bg)); circle(ctx, x + r*0.45, y - r*0.2, r*0.85); ctx.fill()

def stars(ctx, t, n=60, seed=3, a=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, 2000); r = rnd.uniform(2, 6)
        setc(ctx, (1, 1, 1, a*(0.5 + 0.5*math.sin(t*3 + i)))); circle(ctx, x, y, r); ctx.fill()

def spine(ctx, cx, yb, n, vh, dh, w, squeeze=0.0, t=0.0, face=True):
    """vertical stack from bottom yb upward; squeeze 0..1 flattens discs. returns top y"""
    y = yb
    dhh = dh*(1 - 0.6*squeeze)
    for i in range(n):
        # vertebra
        setc(ctx, BONE2); rrect(ctx, cx - w/2 - 40, y - vh*0.62, w + 80, vh*0.3, 14); ctx.fill()
        setc(ctx, BONE); rrect(ctx, cx - w/2, y - vh, w, vh, 26); ctx.fill()
        y -= vh
        if i < n - 1:
            ww = w*(0.92 + 0.12*squeeze)
            setc(ctx, DISC2); rrect(ctx, cx - ww/2, y - dhh, ww, dhh, dhh/2); ctx.fill()
            setc(ctx, DISC); rrect(ctx, cx - ww/2 + 10, y - dhh + 6, ww - 20, dhh - 16, (dhh - 16)/2); ctx.fill()
            if face and dhh > 30:
                for ex in (-28, 28):
                    setc(ctx, WHITE); circle(ctx, cx + ex, y - dhh/2, 11); ctx.fill()
                    setc(ctx, hexc('#141414')); circle(ctx, cx + ex, y - dhh/2 + (2 if squeeze < 0.5 else 4), 5); ctx.fill()
            y -= dhh
    return y

def drop(ctx, x, y, s, a=1.0):
    setc(ctx, DISC[:3] + (a,)); ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -30); ctx.curve_to(18, -5, 22, 10, 0, 22); ctx.curve_to(-22, 10, -18, -5, 0, -30); ctx.fill(); ctx.restore()

def bed(ctx, x, y, w):
    setc(ctx, hexc('#6B4F3A')); rrect(ctx, x - w/2, y - 40, w, 120, 20); ctx.fill()
    rrect(ctx, x - w/2 - 10, y - 200, 50, 300, 20); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, x - w/2 + 50, y - 110, 200, 80, 34); ctx.fill()

def window(ctx, x, y, night, t):
    setc(ctx, hexc('#2A2540')); rrect(ctx, x - 160, y - 190, 320, 380, 30); ctx.fill()
    setc(ctx, hexc('#1E2A4A' if night else '#8FD0F0')); rrect(ctx, x - 140, y - 170, 280, 340, 20); ctx.fill()
    if night: moon(ctx, x + 40, y - 60, 50, '#1E2A4A')
    else: sun(ctx, x + 30, y - 50, 45, t)
    setc(ctx, hexc('#2A2540')); ctx.rectangle(x - 6, y - 170, 12, 340); ctx.fill(); ctx.rectangle(x - 140, y - 6, 280, 12); ctx.fill()

def astronaut(ctx, x, y, s, k, pose, t):
    def f():
        person(ctx, x, y, s, ASTRO, pose)
        hx, hy = head_c(x, y, s)
        setc(ctx, (0.75, 0.88, 1.0, 0.28)); circle(ctx, hx, hy, 165*s); ctx.fill()
        setc(ctx, (1, 1, 1, 0.9)); ctx.set_line_width(14*s); circle(ctx, hx, hy, 165*s); ctx.stroke()
        setc(ctx, (1, 1, 1, 0.7)); ctx.new_path(); ctx.arc(hx, hy, 130*s, 3.6, 4.3); ctx.stroke()
    tall(ctx, x, y, k, f)

# ---------- s1: hook — morning vs evening ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.01*t, 540, 960, t)
    setc(ctx, hexc('#F4D9A6')); ctx.rectangle(-900, -400, 1440, 2800); ctx.fill()
    setc(ctx, hexc('#2B2747')); ctx.rectangle(540, -400, 1500, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877')); ctx.rectangle(-900, FLOOR_Y, 1440, 900); ctx.fill()
    setc(ctx, hexc('#1E1B33')); ctx.rectangle(540, FLOOR_Y, 1500, 900); ctx.fill()
    sun(ctx, 120, 300, 55, t); moon(ctx, 960, 300, 55, '#2B2747')
    s = 0.68; kk = 1.0 + 0.08*smooth((t - T('сантиметр!') + 0.3)/0.5)
    ruler(ctx, 470, FLOOR_Y, 600); ruler(ctx, 1010, FLOOR_Y, 600)
    tall(ctx, 290, FLOOR_Y, kk, lambda: person(ctx, 290, FLOOR_Y, s, HERO, dict(smile=0.6, la=(20, 10), ra=(150, 30))))
    person(ctx, 780, FLOOR_Y, s, HERO, dict(lid=0.6, mouth=0.1, la=(10, 5), ra=(10, 5)))
    top_m = FLOOR_Y - 805*s*kk; top_e = FLOOR_Y - 805*s
    mark(ctx, 120, 520, top_m, RED); mark(ctx, 620, 1000, top_e, YELLOW)
    label(ctx, 290, 520, 'УТРО', RED, 0.15, t, 58)
    label(ctx, 780, 520, 'ВЕЧЕР', NAVY, T('вечером.') - 0.15, t, 58)
    pop_card(ctx, 540, 1200, 560, 150, T('сантиметр!') - 0.2, t, '≈ 1 СМ', RED, size1=82)

# ---------- s2: discs between vertebrae ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    # small silhouette with highlighted spine
    person(ctx, 250, FLOOR_Y, 0.72, HERO, dict(look=(1, 0), smile=0.3))
    hx, hy = head_c(250, FLOOR_Y, 0.72)
    setc(ctx, BONE); ctx.set_line_width(16); ctx.set_dash([14, 8]); ctx.move_to(250, hy + 120); ctx.line_to(250, FLOOR_Y - 230); ctx.stroke(); ctx.set_dash([])
    k = smooth((t - t0)/0.5)
    setc(ctx, WHITE[:3] + (0.8*k,)); ctx.set_line_width(6); ctx.move_to(275, hy + 300); ctx.line_to(560, 760); ctx.stroke()
    spine(ctx, 760, 1330, 5, 120, 70, 260, 0.0, t, face=t > T('мягкие') - 0.2)
    label(ctx, 760, 330, 'ПОЗВОНКИ', NAVY, T('позвонками') - 0.15, t, 56)
    if t > T('диски,') - 0.15:
        label(ctx, 760, 460, 'ДИСКИ', hexc('#2F7FB8'), T('диски,') - 0.15, t, 56)
        a = smooth((t - T('диски,'))/0.4)
        for yy in (1330 - 120 - 35, 1330 - 2*120 - 70 - 35):
            setc(ctx, YELLOW[:3] + (a,)); ctx.set_line_width(8); circle(ctx, 760, yy, 170); ctx.stroke()
    if t > T('жидкости.') - 0.2:
        for i in range(3):
            drop(ctx, 960 + 40*i, 640 - 20*math.sin(t*4 + i), 1.2, smooth((t - T('жидкости.') + 0.2)/0.3))

# ---------- s3: all day the weight presses ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    setc(ctx, hexc('#F4D9A6')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    sun(ctx, 900, 260, 60, t)
    ph = 0 if t < T('ходишь,') - 0.1 else (1 if t < T('сидишь,') - 0.1 else 2)
    s = 0.7
    if ph == 0:
        person(ctx, 540, FLOOR_Y, s, HERO, dict(smile=0.3))
        label(ctx, 540, 330, 'СТОИШЬ', NAVY, t0, t, 60)
    elif ph == 1:
        sw = math.sin(t*9)*25
        person(ctx, 540 + 40*math.sin(t*2), FLOOR_Y, s, HERO, dict(la=(sw, 10), ra=(-sw, 10), look=(1, 0), smile=0.3))
        label(ctx, 540, 330, 'ХОДИШЬ', NAVY, T('ходишь,') - 0.1, t, 60)
    else:
        sy = 1160
        setc(ctx, hexc('#8A5A35'))
        rrect(ctx, 380, sy - 520, 44, 520 + 10, 16); ctx.fill()          # chair back
        rrect(ctx, 380, sy, 330, 40, 14); ctx.fill()                     # seat
        ctx.rectangle(395, sy + 40, 26, FLOOR_Y - sy - 40); ctx.fill(); ctx.rectangle(668, sy + 40, 26, FLOOR_Y - sy - 40); ctx.fill()
        for dx in (0, 24):
            setc(ctx, HERO['pants']); rrect(ctx, 480 + dx, sy - 60, 230, 62, 28); ctx.fill()   # thigh
            rrect(ctx, 652 + dx, sy - 50, 58, FLOOR_Y - sy + 20, 26); ctx.fill()              # shin
            setc(ctx, HERO['shoes']); rrect(ctx, 650 + dx, FLOOR_Y - 38, 96, 40, 18); ctx.fill()
        person(ctx, 540, sy + 90, s, HERO, dict(legs=False, look=(0.6, 0), smile=0.2))
        label(ctx, 540, 330, 'СИДИШЬ', NAVY, T('сидишь,') - 0.1, t, 60)
    if t > T('вес') - 0.2:
        k = smooth((t - T('вес') + 0.2)/0.4)
        hx, hy = head_c(540, FLOOR_Y if ph < 2 else 1250, s)
        for dx in (-160, 0, 160):
            arrow(ctx, 540 + dx, hy - 330 + 30*math.sin(t*6 + dx), 540 + dx, hy - 190, RED, 26, k)
        if t > T('давит') - 0.15:
            pop_card(ctx, 540, 520, 520, 140, T('давит') - 0.15, t, 'ДАВИТ!', RED, size1=86)

# ---------- s4: fluid squeezed out — you get shorter ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    sq = smooth((t - T('выжимается,') + 0.3)/2.2)
    top = spine(ctx, 540, 1350, 5, 120, 80, 280, sq, t)
    # weight on top
    setc(ctx, hexc('#55505E')); rrect(ctx, 360, top - 190, 360, 180, 30); ctx.fill()
    mtext(ctx, 'ВЕС', 540, top - 75, 80, WHITE)
    # flying droplets
    if sq > 0.02:
        for i in range(8):
            ph = ((t*0.9 + i*0.37) % 1.0)
            side = -1 if i % 2 else 1
            yy = 1350 - 120 - 40 - (i % 4)*(120 + 80*(1 - 0.6*sq))
            drop(ctx, 540 + side*(170 + 260*ph), yy - 80*ph + 120*ph*ph, 1.0, (1 - ph)*min(1, sq*4))
    # height marker before/after
    full = 1350 - 5*120 - 4*80 - 190
    mark(ctx, 120, 330, full, YELLOW, 0.9)
    mark(ctx, 750, 960, top - 190, RED, 0.9)
    if t > T('ниже.') - 0.2:
        burst(ctx, 820, 420, 0.9, T('ниже.') - 0.2, t, 'НИЖЕ!', YELLOW, dur=4, size=100)

# ---------- s5: most of it in the first hours ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    cx, cy = 540, 820
    setc(ctx, WHITE); circle(ctx, cx, cy, 280); ctx.fill()
    setc(ctx, hexc('#E8833A', 0.35)); ctx.move_to(cx, cy)
    sweep = smooth((t - T('первые') + 0.2)/1.2)*math.pi*0.5
    ctx.arc(cx, cy, 260, -math.pi/2, -math.pi/2 + sweep); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2438'))
    for i in range(12):
        a = i*math.pi/6; ctx.set_line_width(12 if i % 3 == 0 else 6)
        ctx.move_to(cx + math.cos(a)*230, cy + math.sin(a)*230); ctx.line_to(cx + math.cos(a)*255, cy + math.sin(a)*255); ctx.stroke()
    ang = -math.pi/2 + sweep
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(22); ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(ang)*150, cy + math.sin(ang)*150); ctx.stroke()
    ctx.set_line_width(12); a2 = t*6; ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a2)*210, cy + math.sin(a2)*210); ctx.stroke()
    setc(ctx, RED); circle(ctx, cx, cy, 22); ctx.fill()
    label(ctx, 540, 330, 'БОЛЬШЕ ВСЕГО —', NAVY, t0, t, 56)
    pop_card(ctx, 540, 1250, 720, 160, T('первые') - 0.15, t, 'ПЕРВЫЕ ЧАСЫ', RED, size1=84)

# ---------- s6: night — discs refill, morning taller ----------
def s6(ctx, t):
    t0 = SC[5]
    morning = t > T('утром', 1) - 0.15
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    setc(ctx, hexc('#F4D9A6' if morning else '#2B2747')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877' if morning else '#1E1B33')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    window(ctx, 820, 330, not morning, t)
    if not morning:
        bed(ctx, 480, FLOOR_Y - 120, 760)
        ctx.save(); ctx.translate(200, FLOOR_Y - 180); ctx.rotate(-math.pi/2)
        person(ctx, 0, 820*0.62, 0.62, PJ, dict(blink=True, la=(10, 0), ra=(10, 0)))
        ctx.restore()
        setc(ctx, hexc('#5FA8D3')); rrect(ctx, 380, FLOOR_Y - 210, 520, 130, 40); ctx.fill()  # blanket over legs
        zzz(ctx, 300, 820, t, 1.0, 1.4)
        # mini spine refilling
        if t > T('давление') - 0.2:
            sw = smooth((t - T('диски', 2) + 0.2)/1.5)
            ctx.save(); ctx.translate(0, 0)
            spine(ctx, 540, 640, 3, 80, 30 + 50*sw, 200, 0.0, t, face=False)
            ctx.restore()
            if sw > 0:
                for i in range(4):
                    ph = ((t*0.8 + i*0.25) % 1.0)
                    drop(ctx, 540 + (-1 if i % 2 else 1)*(320 - 200*ph), 520 - 40*ph, 0.9, (1 - ph)*sw)
        if t > T('губка.') - 0.2:
            label(ctx, 540, 140, 'КАК ГУБКА', hexc('#2F7FB8'), T('губка.') - 0.2, t, 56)
    else:
        ruler(ctx, 760, FLOOR_Y, 600)
        kk = 1.0 + 0.08*smooth((t - T('опять') + 0.1)/0.4)
        tall(ctx, 470, FLOOR_Y, kk, lambda: person(ctx, 470, FLOOR_Y, 0.68, HERO, dict(smile=0.7, la=(160, 30), ra=(160, 30))))
        mark(ctx, 300, 820, FLOOR_Y - 805*0.68*kk, RED)
        label(ctx, 540, 330, 'УТРОМ ОПЯТЬ ВЫШЕ!', RED, T('утром', 1) - 0.15, t, 56)

# ---------- s7: twist + space ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    sky(ctx, '#0E1230', '#1E1A3A')
    stars(ctx, t, 70)
    # earth in the corner
    setc(ctx, hexc('#3F7FC4')); circle(ctx, 960, 1720, 420); ctx.fill()
    setc(ctx, hexc('#4FA36B')); ellipse(ctx, 860, 1480, 140, 70); ctx.fill(); ellipse(ctx, 1060, 1600, 90, 120); ctx.fill()
    if t < T('космосе') - 0.15:
        burst(ctx, 540, 820, 1.2, t0 - 0.05, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)
        return
    t1 = T('космосе') - 0.15
    k = 1.0 + 0.09*smooth((t - T('вытягиваются') + 0.1)/1.2)
    fy = FLOOR_Y - 60 + 30*math.sin(t*1.5)
    ctx.save(); ctx.translate(540, fy - 300); ctx.rotate(0.12*math.sin(t*0.9)); ctx.translate(-540, -(fy - 300))
    astronaut(ctx, 540, fy, 0.66, k, dict(la=(120, 30), ra=(120, 30), smile=0.6, look=(0, -0.4)), t)
    ctx.restore()
    if t < T('вытягиваются') - 0.2:
        label(ctx, 540, 300, 'НЕТ ГРАВИТАЦИИ', NAVY, t1, t, 54)
    else:
        top = fy - 805*0.66*k
        arrow(ctx, 900, fy - 380, 900, top - 20, YELLOW, 18, smooth((t - T('вытягиваются') + 0.2)/0.4))
        pop_card(ctx, 540, 300, 600, 220, T('трёх') - 0.15, t, '+3% РОСТА', RED,
                 'ДО +5 СМ' if t > T('пяти') - 0.15 else ' ', NAVY, size1=96, size2=70)

# ---------- s8: back on Earth ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    sky(ctx, '#8FD0F0', '#DDEFF5')
    cloud(ctx, 120, 300, 1.0); cloud(ctx, 760, 420, 0.8)
    setc(ctx, hexc('#4FA36B')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    k = 1.09 - 0.09*smooth((t - T('возвращает') + 0.1)/0.8)
    astronaut(ctx, 540, FLOOR_Y, 0.66, k, dict(la=(15, 10), ra=(15, -10), brow=0.6, mouth=0.4, look=(0, -0.6)), t)
    a = smooth((t - T('гравитация') + 0.2)/0.4)
    for dx in (-330, 330):
        arrow(ctx, 540 + dx, 520 + 30*math.sin(t*6), 540 + dx, 900, RED, 24, a)
    label(ctx, 540, 300, 'ЗЕМЛЯ ТЯНЕТ ВНИЗ', RED, t0, t, 54)

# ---------- s9: measure in the morning ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    setc(ctx, hexc('#F4D9A6')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#C9A877')); ctx.rectangle(-900, FLOOR_Y, 2900, 900); ctx.fill()
    window(ctx, 860, 380, False, t)
    ruler(ctx, 640, FLOOR_Y, 560)
    person(ctx, 400, FLOOR_Y, 0.7, HERO, dict(smile=0.8, ra=(160, 30), la=(20, 10), look=(0.6, -0.4)))
    mark(ctx, 260, 700, FLOOR_Y - 805*0.7, RED)
    pop_card(ctx, 540, 1180, 760, 150, T('меряйся') - 0.15, t, 'МЕРЯЙСЯ С УТРА', RED, size1=74)

# ---------- s10: CTA ----------
def s10(ctx, t):
    t0 = SC[9]
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    ruler(ctx, 540, 1350, 560)
    person(ctx, 300, 1350, 0.62, HERO, dict(look=(0.8, -0.3), brow=0.5, mouth=0.3))
    person(ctx, 780, 1350, 0.62, PJ, dict(look=(-0.8, -0.3), smile=0.5))
    label(ctx, 540, 300, 'А ТЫ ЗАМЕЧАЛ?', RED, t0 + 0.05, t, 64)
    for j, (txt, xx, yy) in enumerate((('ПИШИ', 300, 440), ('В КОММЕНТАХ', 700, 440))):
        if t > T('пиши') - 0.2 + 0.15*j:
            label(ctx, xx, yy, txt, NAVY, T('пиши') - 0.2 + 0.15*j, t, 46)

SC = [0.0, T('между') - 0.12, T('весь') - 0.12, T('жидкость') - 0.12, T('больше') - 0.12, T('ночью') - 0.3,
      T('теперь') - 0.2, T('но') - 0.12, T('так') - 0.12, T('замечал,') - 0.3]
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
