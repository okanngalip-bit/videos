"""Тренды: «Почему свой голос на записи звучит чужим». Фирменный плоский стиль канала."""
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


# ===== «Почему свой голос на записи звучит чужим» — scenes =====
KEYS = {'ЗАПИСИ', 'ПРОВАЛИТЬСЯ', 'СПОКОЙНО.', 'ДВУМЯ', 'ВОЗДУХУ,', 'КОСТИ', 'КОСТИ,', 'ЧЕРЕПА.', 'НИЗКИЕ', 'БАРХАТНЫЕ',
        'ГЛУБЖЕ', 'МИКРОФОН', 'ВОЗДУХ.', 'ТОНЬШЕ', 'ЧУЖОЙ.', 'ПРОВЕРЬ.', 'ЗАТКНИ', 'ОТРЕЗАН,', 'ГУДИТ.', 'ПОВОРОТ.',
        '2013', '80', 'ТАЙКОМ', 'СОБСТВЕННЫЕ.', 'УЗНАЛИ', 'ВЫШЕ,', 'ЛЮБИШЬ,', 'ТВОЙ.', 'НРАВИТСЯ', 'КОММЕНТАРИИ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
SKIN2 = hexc('#D49C78')

def head_w(x, y, s):  # world centre of person's head (legs=False, bow=0)
    return x, y - 680*s

def wave(ctx, x0, x1, y, amp, period, col, lw=12, ph=0.0, a=1.0, env=True):
    if a <= 0: return
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    n = 120
    for i in range(n + 1):
        u = i/n; xx = lerp(x0, x1, u)
        e = math.sin(math.pi*u) if env else 1.0
        yy = y + amp*e*math.sin(2*math.pi*(xx - x0)/period - ph)
        ctx.line_to(xx, yy)
    ctx.stroke()

def rings(ctx, x, y, t, col, rmax=260, n=3, lw=10, speed=0.8, a=1.0):
    for k in range(n):
        u = ((t*speed + k/n) % 1.0)
        setc(ctx, col[:3] + (a*(1 - u),)); ctx.set_line_width(lw); ctx.new_path(); ctx.arc(x, y, 40 + u*rmax, 0, 2*math.pi); ctx.stroke()

def phone(ctx, x, y, s, t, thin=False, play=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, -90, -170, 180, 340, 30); ctx.fill()
    setc(ctx, hexc('#2E4A6B')); rrect(ctx, -75, -150, 150, 300, 18); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 80, 32); ctx.fill()
    setc(ctx, WHITE); circle(ctx, 0, 80, 12); ctx.fill()
    if play:
        wave(ctx, -60, 60, -40, 22 if not thin else 10, 30 if not thin else 12, YELLOW if not thin else BLUE, 7, t*12)
    ctx.restore()

def mic(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#55595F')); rrect(ctx, -14, 60, 28, 200, 10); ctx.fill()
    rrect(ctx, -80, 250, 160, 30, 14); ctx.fill()
    setc(ctx, hexc('#2A2D33')); ctx.set_line_width(16); ctx.new_path(); ctx.arc(0, -10, 100, 0.1*math.pi, 0.9*math.pi); ctx.stroke()
    setc(ctx, hexc('#9AA0A8')); rrect(ctx, -70, -190, 140, 230, 70); ctx.fill()
    setc(ctx, hexc('#7A8088')); ctx.set_line_width(6)
    for k in range(5):
        ctx.move_to(-60, -150 + k*38); ctx.line_to(60, -150 + k*38); ctx.stroke()
    ctx.restore()

def xmark(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, RED); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-60, -60); ctx.line_to(60, 60); ctx.move_to(60, -60); ctx.line_to(-60, 60); ctx.stroke()
    ctx.restore()

def star(ctx, x, y, r, col):
    setc(ctx, col); ctx.new_path()
    for i in range(10):
        rr = r if i % 2 == 0 else r*0.45; a = -math.pi/2 + i*math.pi/5
        ctx.line_to(x + rr*math.cos(a), y + rr*math.sin(a))
    ctx.close_path(); ctx.fill()

def stars(ctx, x, y, r, n, k=1.0):
    for i in range(5):
        star(ctx, x + (i - 2)*r*2.3, y, r*k, YELLOW if i < n else hexc('#5A5566'))

def heart(ctx, x, y, s, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col); ctx.new_path()
    ctx.move_to(0, 60); ctx.curve_to(-140, -30, -70, -130, 0, -60); ctx.curve_to(70, -130, 140, -30, 0, 60); ctx.close_path(); ctx.fill()
    ctx.restore()

def headphones(ctx, x, y, s):
    hx, hy = head_w(x, y, s)
    setc(ctx, hexc('#2B2B33')); ctx.set_line_width(26*s); ctx.new_path(); ctx.arc(hx, hy - 10*s, 150*s, math.pi*1.05, math.pi*1.95); ctx.stroke()
    for sd in (-1, 1):
        setc(ctx, hexc('#2B2B33')); rrect(ctx, hx + sd*140*s - 34*s, hy - 50*s, 68*s, 120*s, 30*s); ctx.fill()
        setc(ctx, YELLOW); rrect(ctx, hx + sd*140*s - 14*s, hy - 30*s, 28*s, 80*s, 12*s); ctx.fill()

def rec_card(ctx, x, y, s, t, col, k, mark=None):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -142, -82, 300, 180, 30); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -150, -90, 300, 180, 30); ctx.fill()
    setc(ctx, col); circle(ctx, -95, 0, 34); ctx.fill()
    setc(ctx, WHITE); ctx.move_to(-105, -18); ctx.line_to(-105, 18); ctx.line_to(-77, 0); ctx.close_path(); ctx.fill()
    wave(ctx, -45, 125, 0, 34, 34, col, 8, t*8)
    ctx.restore()

# --- S1: hook — hearing your recorded voice
def s1(ctx, t):
    t1 = SC[1]; ts = T('спокойно'); tp = T('провалиться')
    cam(ctx, lerp(1.0, 1.08, smooth(t/t1)), 540, 1000, t, 1.5)
    room(ctx)
    sink = 90*smooth((t - tp)/0.5)*(1 - smooth((t - ts)/0.5))
    cringe = t < ts
    hands = person(ctx, 540, 1900 + sink, 1.15, HERO, dict(legs=False, look=(0.5, 0.2), brow=1.0 if cringe else 0.0, sweat=cringe and t > 1.0,
                                                    mouth=0.5 if cringe else 0, smile=0 if cringe else 0.6, la=(10, 20), ra=(40, 120)))
    hx, hy = hands[1]; px, py = 540 + 1.15*hx, 1900 + sink + 1.15*(hy - 260)
    phone(ctx, px + 30, py - 120, 0.9, t)
    if cringe: rings(ctx, px + 30, py - 120, t, YELLOW, 200, 3, 8, 1.2, 0.8)
    pop_card(ctx, 540, 250, 820, 160, 0.25, t, 'ЭТО МОЙ ГОЛОС?!', RED, size1=72) if cringe else \
        pop_card(ctx, 540, 250, 820, 160, ts, t, 'ЭТО НОРМАЛЬНО', GREEN, size1=72)

# --- S2: two paths to the ear
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]; ta = T('воздуху'); tb = T('кости')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx)
    s = 1.5; hx, hy = head_w(540, 2000, s)
    person(ctx, 540, 2000, s, HERO, dict(legs=False, mouth=talking(t), look=(0.4, 0), la=(10, 15), ra=(10, 15)))
    mx, my = hx, hy + 105*s; ex, ey = hx + 140*s, hy + 10*s
    pop_card(ctx, 540, 230, 780, 150, T('двумя'), t, '2 ПУТИ К УХУ', hexc('#333333'), size1=70)
    if t > ta:  # air: out of the mouth, around, into the ear
        k = smooth((t - ta)/0.8)
        setc(ctx, BLUE); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_dash([2, 34], -t*120)
        ctx.new_path(); ctx.move_to(mx + 40, my + 20)
        ctx.curve_to(lerp(mx, 1000, k), my + 160*k, lerp(mx, 1010, k), lerp(my, ey - 200, k), lerp(mx + 40, ex + 40, k), lerp(my + 20, ey, k)); ctx.stroke()
        ctx.set_dash([])
        label(ctx, 860, 560, 'ВОЗДУХ', BLUE, ta, t, 56)
    if t > tb:  # bones: straight through the head
        k = smooth((t - tb)/0.5)
        g = cairo.RadialGradient(hx, hy + 40, 0, hx, hy + 40, 220*s); g.add_color_stop_rgba(0, 0.91, 0.51, 0.23, 0.35*k); g.add_color_stop_rgba(1, 0.91, 0.51, 0.23, 0)
        ctx.set_source(g); circle(ctx, hx, hy + 40, 220*s); ctx.fill()
        for j in range(4):
            u = ((t*1.5 + j/4) % 1.0)
            setc(ctx, ORANGE[:3] + (k*(1 - u*0.5),)); circle(ctx, lerp(mx + 20, ex - 20, u), lerp(my - 20, ey + 10, u) - 30*math.sin(math.pi*u), 16); ctx.fill()
        label(ctx, 220, 560, 'КОСТИ', ORANGE, tb, t, 56)

# --- S3: bones add low notes -> deeper voice in your head
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]; tl = T('низкие'); tg = T('глубже')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#3B2F3F', '#2A2230')
    # equalizer: low bars grow
    bx0 = 150; n = 10; kk = smooth((t - tl)/0.6)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, 100, 380, 880, 420, 40); ctx.fill()
    for i in range(n):
        base = 70 + 40*abs(noise1(t*3, i))
        boost = (1 - i/n)**1.5*260*kk
        hgt = base + boost
        setc(ctx, ORANGE if i < 4 else BLUE); rrect(ctx, bx0 + i*80, 760 - hgt, 56, hgt, 16); ctx.fill()
    mtext(ctx, 'НИЗКИЕ', 300, 850, 40, ORANGE); mtext(ctx, 'ВЫСОКИЕ', 780, 850, 40, BLUE)
    happy = t > tg
    person(ctx, 540, 2050, 1.05, HERO, dict(legs=False, smile=0.7 if happy else 0, mouth=talking(t), look=(0, -0.4), brow=-0.3 if happy else 0,
                                            la=(20, 30), ra=(20, 30)))
    if happy:
        hx, hy = head_w(540, 2050, 1.05)
        rings(ctx, hx, hy + 30, t, ORANGE, 220, 3, 10, 0.7, 0.7)
    pop_card(ctx, 540, 220, 860, 200, tg, t, 'В ГОЛОВЕ:', hexc('#333333'), 'ГЛУБЖЕ И СОЛИДНЕЕ', ORANGE, size1=58, size2=64)

# --- S4: the microphone hears only air
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]; to = T('только'); tp = T('поэтому'); tc = T('чужой')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    room(ctx, '#2F3A4F', '#232B3B')
    mic(ctx, 260, 820, 1.2)
    # blue waves go in, orange bounce off
    for j in range(3):
        u = ((t*0.7 + j/3) % 1.0)
        wave(ctx, lerp(900, 420, u), lerp(900, 420, u) + 140, 640 + j*0, 24, 45, BLUE, 10, t*10, 1 - 0.3*u)
    for j in range(2):
        u = ((t*0.7 + j/2) % 1.0)
        bx = 900 - 380*min(u, 0.5)*2 if u < 0.5 else 520 + 380*(u - 0.5)*2
        wave(ctx, bx, bx + 160, 900, 60, 110, ORANGE, 14, t*6, 0.9)
    xmark(ctx, 540, 900, 0.8, popin(t, t0 + 0.6))
    label(ctx, 760, 470, 'ТОЛЬКО ВОЗДУХ', BLUE, to, t, 50)
    if t > tp:
        k = popin(t, tp)
        ctx.save(); ctx.translate(540, 1240); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -400, -150, 800, 300, 40); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -410, -160, 800, 300, 40); ctx.fill()
        mtext(ctx, 'В ГОЛОВЕ', -200, -95, 40, ORANGE); mtext(ctx, 'НА ЗАПИСИ', 200, -95, 40, BLUE)
        wave(ctx, -370, -40, 20, 70, 120, ORANGE, 16, t*5, env=False)
        wave(ctx, 40, 370, 20, 26, 28, BLUE, 7, t*14, env=False)
        ctx.restore()
    pop_card(ctx, 540, 220, 820, 160, tc, t, 'ТОНЬШЕ И ЧУЖОЙ', RED, size1=70)

# --- S5: plug your ears
def s5(ctx, t):
    t0, t1 = SC[4], SC[5]; tz = T('заткни'); tv = T('отрезан'); tk = T('кости', 2); tg = T('гудит')
    shake = 6 if t > tg else 1
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, shake)
    room(ctx)
    plug = t > tz
    s = 1.3; x, y = 540, 2000
    pose = dict(legs=False, mouth=talking(t), look=(0, 0), brow=0.3)
    if plug: pose.update(la=(120, 105), ra=(120, 105), blink=t > tk)
    else: pose.update(la=(10, 15), ra=(10, 15))
    person(ctx, x, y, s, HERO, pose)
    hx, hy = head_w(x, y, s)
    if plug:
        for sd in (-1, 1):
            setc(ctx, SKIN2); circle(ctx, hx + sd*128*s, hy + 8*s, 30*s); ctx.fill()
            setc(ctx, SKIN); circle(ctx, hx + sd*136*s, hy + 2*s, 24*s); ctx.fill()
    # outside air waves blocked
    if t > tv:
        for sd in (-1, 1):
            wave(ctx, hx + sd*430 - 70, hx + sd*430 + 70, hy - 20, 30, 50, BLUE, 10, t*10)
            xmark(ctx, hx + sd*330, hy - 20, 0.5, popin(t, tv + 0.1))
    if t > tk:
        rings(ctx, hx, hy + 40, t, ORANGE, 200, 4, 12, 1.4, 0.9)
    pop_card(ctx, 540, 220, 760, 160, t0 + 0.05, t, 'ПРОВЕРЬ!', hexc('#333333'), size1=76)
    burst(ctx, 800, 560, 0.85, tg, t, 'ГУ-У-У', ORANGE, dur=1.2, size=80)

# --- S6: twist — 2013, USA, 80 people
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]; ty = T('2013'); tn = T('80'); to = T('оценить')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#2F2A45', '#211D33')
    burst(ctx, 540, 620, 1.1, t0 + 0.15, t, 'ПОВОРОТ!', RED, dur=1.2, size=70)
    pop_card(ctx, 540, 260, 640, 160, ty, t, '2013 · США', hexc('#333333'), size1=78)
    if t < tn + 0.3:
        k = 1 - smooth((t - tn)/0.3)
        ctx.save(); ctx.translate(540, 1950); ctx.scale(k, k); ctx.translate(-540, -1950)
        hands = person(ctx, 540, 1950, 1.05, SCI, dict(legs=False, look=(0, -0.3), smile=0.4, la=(10, 15), ra=(40, 120)))
        hx, hy = hands[1]; cx, cy = 540 + 1.05*hx, 1950 + 1.05*(hy - 260)
        setc(ctx, hexc('#8A6C55')); rrect(ctx, cx - 70, cy - 190, 140, 190, 14); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, cx - 55, cy - 170, 110, 155, 8); ctx.fill()
        for j in range(4): setc(ctx, GREY); rrect(ctx, cx - 40, cy - 150 + j*34, 80, 12, 6); ctx.fill()
        ctx.restore()
    if t > tn:
        cols = [hexc('#D9483B'), hexc('#4FA36B'), hexc('#5FA8D3'), hexc('#E8833A'), hexc('#B5654A')]
        for i in range(80):
            r, c = divmod(i, 10)
            k = popin(t, tn + i*0.008)
            if k <= 0: continue
            cx, cy = 135 + c*90, 560 + r*95
            ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
            setc(ctx, cols[(i*7) % 5]); rrect(ctx, -30, 10, 60, 40, 18); ctx.fill()
            setc(ctx, SKIN); circle(ctx, 0, -10, 24); ctx.fill()
            setc(ctx, HAIR); ctx.new_path(); ctx.arc(0, -14, 25, math.pi, 2*math.pi); ctx.fill()
            ctx.restore()
        label(ctx, 540, 1380, '80 ЧЕЛОВЕК', hexc('#333333'), tn + 0.2, t, 56)
    if t > to:
        stars(ctx, 540, 455, 36, 3, popin(t, to))

# --- S7: own voice hidden among the recordings, rated higher
def s7(ctx, t):
    t0, t1 = SC[6], SC[7]; tsb = T('собственные'); tb = T('большинство'); to = T('оценки'); tw = T('выше')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    room(ctx, '#3B3350', '#2A2438')
    shrug = tb < t < to
    person(ctx, 540, 2050, 1.0, HERO, dict(legs=False, look=(0, -0.6), brow=0.8 if shrug else 0, smile=0.6 if t > to else 0,
                                           mouth=0.3 if shrug else 0, la=(60, 60) if shrug else (10, 15), ra=(60, 60) if shrug else (10, 15)))
    headphones(ctx, 540, 2050, 1.0)
    xs = (200, 540, 880)
    for i, xx in enumerate(xs):
        mine = (i == 1)
        rec_card(ctx, xx, 640, 0.95, t, ORANGE if mine else BLUE, popin(t, t0 + 0.1 + i*0.15))
        if mine and t > tsb:  # secret tag
            label(ctx, xx, 470, 'ЭТО ТЫ', RED, tsb, t, 46)
        if t > to:
            stars(ctx, xx, 810, 24, 5 if mine else 3, popin(t, to + 0.1*i))
    if shrug:
        k = popin(t, tb)
        ctx.save(); ctx.translate(800, 1000); ctx.scale(k, k); mtext(ctx, '?', 0, 50, 150, YELLOW); ctx.restore()
    pop_card(ctx, 540, 220, 820, 160, tw, t, 'СЕБЕ — ВЫШЕ!', GREEN, size1=74)

# --- S8: you love your voice — you just don't know it's yours
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]; tz = T('знаешь')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    bg_lab(ctx, '#45303F', '#2E2030')
    hb = 1 + 0.06*math.sin(t*9)
    if popin(t, t0 + 0.05) > 0: heart(ctx, 540, 760, 2.6*hb*popin(t, t0 + 0.05))
    if t > t0 + 0.2: wave(ctx, 380, 700, 720, 40, 60, WHITE, 12, t*8)
    person(ctx, 540, 2080, 1.0, HERO, dict(legs=False, smile=0.8, look=(0, -0.5), la=(10, 15), ra=(10, 15)))
    pop_card(ctx, 540, 230, 900, 200, t0 + 0.1, t, 'ТЫ ЛЮБИШЬ', hexc('#333333'), 'СВОЙ ГОЛОС', RED, size1=66, size2=72)
    if t > tz: label(ctx, 540, 1080, 'ПРОСТО НЕ ЗНАЕШЬ ЭТОГО', hexc('#333333'), tz, t, 44)

# --- S9: question
def s9(ctx, t):
    t0 = SC[8]; tq = T('пиши')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(DUR - t0))), 540, 960, t, 1)
    room(ctx)
    hands = person(ctx, 540, 1900, 1.1, HERO, dict(legs=False, look=(0.3, -0.3), smile=0.7, la=(10, 20), ra=(40, 120)))
    hx, hy = hands[1]; phone(ctx, 540 + 1.1*hx + 30, 1900 + 1.1*(hy - 260) - 120, 0.85, t)
    pop_card(ctx, 540, 240, 900, 210, t0 + 0.05, t, 'А ТЕБЕ НРАВИТСЯ', RED, 'ТВОЙ ГОЛОС?', hexc('#333333'), size1=64, size2=70)
    if t > tq:
        k = popin(t, tq)
        ctx.save(); ctx.translate(300, 620); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -150, -90, 300, 160, 40); ctx.fill()
        ctx.move_to(70, 60); ctx.line_to(110, 130); ctx.line_to(10, 60); ctx.close_path(); ctx.fill()
        for dx in (-70, 0, 70): setc(ctx, RED); circle(ctx, dx, -10, 18); ctx.fill()
        ctx.restore()

SC = [0.0, T('когда') - 0.1, T('кости', 1) - 0.1, T('микрофон') - 0.15, T('проверь') - 0.1, PREV('теперь') - 0.1,
      T('тайком') - 0.1, T('так') - 0.1, PREV('тебе') - 0.1]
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
