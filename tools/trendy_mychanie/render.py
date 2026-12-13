"""Тренды: «Почему нельзя мычать с зажатым носом». Фирменный плоский стиль канала."""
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
BAC = hexc('#5DBB63'); CAV = hexc('#5a1a1a'); AIR = hexc('#BFE6FF'); NOC = hexc('#7FC4F0')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#C9B27A'))
PALS = [dict(top=hexc(c), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc(h)) for c, h in
        (('#5E7F9C', '#2A1A12'), ('#4FA36B', '#C9B27A'), ('#E8833A', '#5A3A22'), ('#B5654A', '#1E1B1A'), ('#7A5C9C', '#C9B27A'),
         ('#D9483B', '#5A3A22'), ('#3F5D73', '#1E1B1A'), ('#C99A2A', '#2A1A12'), ('#4FA36B', '#5A3A22'), ('#5E7F9C', '#C9B27A'))]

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

# ---------- s1: hook — pinch nose, try to hum ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.02*t, 540, 960, t)
    room(ctx)
    hum = t > T('помычать')
    puff = smooth((t - T('помычать') - 0.2)/0.6)
    s = 1.15; X, Y = 540, 1450
    person(ctx, X, Y, s, HERO, dict(hide_r=True, nose=True, puff=puff, flat=True, la=(15, 10),
                                  brow=0.6 if t > T('выходит') else 0, look=(0, 0) if t < T('почему') else (0, -0.6),
                                  sweat=t > T('тишина')))
    k = 1.0
    hy = Y - 680*s
    sh = (X + 108*s, Y + (-260 - 262)*s)
    el = (lerp(700, 880, k), lerp(1010, 820, k)); hd = (lerp(720, 572, k), lerp(1170, hy + 40*s, k))
    two_seg_arm(ctx, sh, el, hd, s, HERO['top'])
    if k > 0.9:
        setc(ctx, hexc('#D99A74')); ellipse(ctx, hd[0] - 18, hd[1] - 4, 10, 22); ctx.fill()
    if hum and t < T('тишина'):
        burst(ctx, 540, 300, 0.9, T('помычать'), t, 'МММ?', YELLOW, T('тишина') - T('помычать'), size=90)
    if t > T('тишина'):
        mute_icon(ctx, 540, 300, 1.0, back_out((t - T('тишина'))/0.3))
    if t > T('почему'):
        burst(ctx, 850, 380, 0.6, T('почему'), t, '?', ORANGE, 2.0, size=150)

# ---------- head cross-section (profile) ----------
PATH_NOSE = [(490, 1340), (490, 730), (880, 730), (1080, 730)]
PATH_MOUTH = [(490, 1340), (490, 935), (760, 935)]
def along(path, u):
    segs = list(zip(path[:-1], path[1:])); L = [math.dist(a, b) for a, b in segs]; d = u*sum(L)
    for (a, b), l in zip(segs, L):
        if d <= l: return (lerp(a[0], b[0], d/l), lerp(a[1], b[1], d/l))
        d -= l
    return path[-1]

def profile(ctx, t, pinched=0.0, puff=0.0, cords=1.0, flow=1.0, t0=0.0):
    # shoulders
    setc(ctx, HERO['top']); rrect(ctx, 160, 1300, 700, 600, 140); ctx.fill()
    setc(ctx, SKIN); ctx.rectangle(380, 1000, 210, 360); ctx.fill()
    circle(ctx, 480, 760, 360); ctx.fill()
    ctx.move_to(800, 600); ctx.line_to(935, 790); ctx.line_to(815, 815); ctx.close_path(); ctx.fill()
    # cheek bulge
    if puff > 0:
        setc(ctx, SKIN); circle(ctx, 700, 940, 120 + 70*puff); ctx.fill()
        setc(ctx, hexc('#F08A80', 0.5*puff)); circle(ctx, 720, 930, 60 + 30*puff); ctx.fill()
    # hair
    ctx.save(); circle(ctx, 480, 760, 362); ctx.clip()
    setc(ctx, HAIR); ctx.rectangle(0, 300, 1000, 230); ctx.fill(); ctx.rectangle(0, 300, 260, 560); ctx.fill()
    ctx.restore()
    setc(ctx, hexc('#D99A74')); circle(ctx, 360, 780, 50); ctx.fill()
    # eye + brow
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 700, 610, 34, 40); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 718, 612, 10); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(670, 548); ctx.line_to(735, 540); ctx.stroke()
    # cavities
    setc(ctx, CAV)
    rrect(ctx, 455, 700, 70, 660, 30); ctx.fill()                 # throat
    rrect(ctx, 455, 702, 430, 58, 29); ctx.fill()                 # nasal passage
    mh = 64 + 90*puff
    rrect(ctx, 455, 935 - mh/2, 335 + 40*puff, mh, 32); ctx.fill()  # mouth
    # closed lips
    setc(ctx, hexc('#C8505A')); rrect(ctx, 790 + 40*puff, 905, 34, 60, 14); ctx.fill()
    # vocal cords
    gap = 12 + 9*math.sin(t*60)*cords
    setc(ctx, hexc('#F4AFC0'))
    rrect(ctx, 458, 1150 - 9, 32 - gap/2, 18, 8); ctx.fill(); rrect(ctx, 522 - 32 + gap/2, 1150 - 9, 32 - gap/2, 18, 8); ctx.fill()
    # air particles
    for i in range(26):
        u = ((t - t0)*0.35*flow + i/26) % 1.0
        if pinched > 0.5:
            pth = PATH_MOUTH
            x, y = along(pth, min(u, 0.999))
            if u > 0.7:  # settle inside the mouth
                x = lerp(520, 760 + 30*puff, (i*0.37) % 1.0); y = 935 + (mh/2 - 16)*math.sin(i*2.3)
        else:
            x, y = along(PATH_NOSE, u)
        setc(ctx, AIR); circle(ctx, x, y, 11); ctx.fill()

def pinch_hand(ctx, k):
    if k <= 0: return
    ox = lerp(300, 0, k)
    setc(ctx, HERO['top']); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(80)
    ctx.move_to(1200 + ox, 1100); ctx.line_to(1010 + ox, 780); ctx.stroke()
    setc(ctx, SKIN); circle(ctx, 950 + ox, 745, 62); ctx.fill()
    setc(ctx, hexc('#D99A74')); ellipse(ctx, 905 + ox, 730, 30, 14); ctx.fill(); ellipse(ctx, 905 + ox, 768, 30, 14); ctx.fill()

# ---------- s2: humming = air out through the nose, cords vibrate ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx)
    profile(ctx, t, cords=1.0 if t > T('дрожать') else 0.2, t0=t0)
    if t > T('через'):
        arrow(ctx, 960, 680, 1050, 680, YELLOW, 18)
    if t > T('звук'):
        waves(ctx, 940, 730, t, 1.0, YELLOW)
    label(ctx, 780, 1110, 'РОТ ЗАКРЫТ', RED, T('закрыт'), t, 44, tx=805, ty=940)
    label(ctx, 760, 420, 'ВОЗДУХ — ЧЕРЕЗ НОС', hexc('#2F3A4F'), T('нос', 1), t, 42, tx=880, ty=720)
    label(ctx, 220, 1240, 'СВЯЗКИ', ORANGE, T('связки'), t, 44, tx=470, ty=1150)

# ---------- s3: pinched — nowhere to go, cheeks puff, silence ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#2F3B55', '#232A3E')
    puff = smooth((t - T('щёки'))/0.8)
    stop = t > T('замирают')
    profile(ctx, t, pinched=1.0, puff=puff, cords=0.0 if stop else 1.0, flow=0.0 if stop else 1.0, t0=t0)
    pinch_hand(ctx, smooth((t - t0)/0.35))
    if T('выхода') < t < T('воздух'):
        xmark(ctx, 980, 560, 0.8, back_out((t - T('выхода'))/0.25))
    # pressure gauge
    if t > T('давление'):
        k = popin(t, T('давление'))
        ctx.save(); ctx.translate(250, 330); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 12, 130); ctx.fill()
        setc(ctx, WHITE); circle(ctx, 0, 0, 130); ctx.fill()
        for i, c in enumerate((GREEN, YELLOW, RED)):
            setc(ctx, c); ctx.set_line_width(22); ctx.new_path(); ctx.arc(0, 0, 95, math.pi*(1 + i/3), math.pi*(1 + (i + 1)/3)); ctx.stroke()
        a = math.pi*(1.1 + 0.8*smooth((t - T('давление'))/0.8))
        setc(ctx, hexc('#222222')); ctx.set_line_width(12); ctx.move_to(0, 0); ctx.line_to(math.cos(a)*85, math.sin(a)*85); ctx.stroke()
        circle(ctx, 0, 0, 16); ctx.fill()
        ctx.restore()
        label(ctx, 250, 520, 'ДАВЛЕНИЕ', ORANGE, T('давление'), t, 40)
    if t > T('звук', 1):
        mute_icon(ctx, 820, 330, 0.9, back_out((t - T('звук', 1))/0.3))
    elif t > T('связки', 1):
        label(ctx, 220, 1240, 'СВЯЗКИ СТОП', RED, T('связки', 1), t, 42, tx=470, ty=1150)

# ---------- s4: twist — Sweden, 2002, ten people humming into a device ----------
def s4(ctx, t):
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx)
    if t < T('две') + 0.2:
        burst(ctx, 540, 700, 1.0, SC[3], t, 'ПОВОРОТ!', YELLOW, 3.0, size=80)
        return
    k = popin(t, T('две'))
    ctx.save(); ctx.translate(540, 300); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -172, -102, 360, 230, 16); ctx.fill()
    setc(ctx, hexc('#2E6DB4')); rrect(ctx, -180, -115, 360, 230, 16); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(-90, -115, 45, 230); ctx.fill(); ctx.rectangle(-180, -22, 360, 45); ctx.fill()
    ctx.restore()
    label(ctx, 540, 520, '2002' if t < T('швеции') else 'ШВЕЦИЯ, 2002', hexc('#2F3A4F'), T('две'), t, 50)
    # device
    if t > T('прибор'):
        kd = popin(t, T('прибор'))
        ctx.save(); ctx.translate(900, 1000); ctx.scale(kd, kd)
        setc(ctx, hexc('#E9E6DE')); rrect(ctx, -120, -170, 240, 340, 30); ctx.fill()
        setc(ctx, hexc('#1E2A4A')); rrect(ctx, -90, -140, 180, 130, 16); ctx.fill()
        setc(ctx, GREEN); ctx.set_line_width(8); ctx.move_to(-80, -60)
        for i in range(17): ctx.line_to(-80 + i*10, -60 - 40*abs(math.sin(i*0.9 + t*6)))
        ctx.stroke()
        setc(ctx, RED); circle(ctx, -50, 60, 24); ctx.fill(); setc(ctx, YELLOW); circle(ctx, 20, 60, 24); ctx.fill()
        ctx.restore()
    for i in range(10):
        ti = T('десять') + i*0.06
        if t < ti: continue
        r, c = divmod(i, 5)
        x = 110 + c*140; y = 1020 + r*330
        kk = popin(t, ti)
        hum = t > T('мычали')
        person(ctx, x, y, 0.27*kk, PALS[i], dict(blink=hum, smile=0.0, flat=hum, look=(1, 0)))
        if hum:
            note(ctx, x + 50, y - 270 - 20*math.sin(t*4 + i), 0.45, YELLOW, 0.9)
    if t > T('десять'):
        label(ctx, 380, 1450 - 60, '10 ЧЕЛОВЕК', ORANGE, T('десять'), t, 40)

# ---------- s5: 15x more nitric oxide ----------
def s5(ctx, t):
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#2F3B55', '#232A3E')
    pop_card(ctx, 540, 300, 820, 200, SC[4] + 0.15, t, 'ОКСИД АЗОТА', hexc('#222222'), 'NO', BLUE, 70, 56)
    base = 1250
    for x, h, col, txt, ton in ((330, 55, GREY, 'ВЫДОХ', T('обычном')), (750, 640, YELLOW, 'МЫЧАНИЕ', T('мычании'))):
        k = smooth((t - ton)/0.6)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, x - 110 + 8, base - h*k + 10, 220, h*k + 2, 20); ctx.fill()
        setc(ctx, col); rrect(ctx, x - 110, base - h*k, 220, h*k + 2, 20); ctx.fill()
        if t > ton: mtext(ctx, txt, x, base + 75, 50, WHITE)
    setc(ctx, WHITE); ctx.rectangle(150, base, 780, 8); ctx.fill()
    if t > T('пятнадцать'):
        burst(ctx, 330, 820, 0.75, T('пятнадцать'), t, '×15', RED, 10, size=110)

# ---------- s6: sinuses store NO; humming fans it out ----------
def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx)
    s = 2.2; X, Y = 540, 2000
    hum = t > T('мычание')
    person(ctx, X, Y, s, HERO, dict(nose=True, legs=False, flat=True, blink=hum, la=(5, 0), ra=(5, 0)))
    hy = Y - 680*s
    sin = [(X - 62*s, hy + 68*s, 24*s, 14*s), (X + 62*s, hy + 68*s, 24*s, 14*s)]
    ks = smooth((t - T('пазухах') + 0.1)/0.4)
    if ks > 0:
        for (x, y, rx, ry) in sin:
            setc(ctx, YELLOW[:3] + (0.9*ks,)); ellipse(ctx, x, y, rx*ks, ry*ks); ctx.fill()
            for j in range(3):
                setc(ctx, WHITE[:3] + (ks,)); circle(ctx, x + 22*math.cos(t*2 + j*2.1), y + 12*math.sin(t*2 + j*2.1), 8); ctx.fill()
        if t > T('пазухах'):
            setc(ctx, WHITE[:3] + (0.9,)); ctx.set_line_width(8)
            for (x, y, rx, ry) in sin:
                sd = -1 if x < 540 else 1
                ctx.move_to(540 + sd*120, 900); ctx.line_to(x + sd*10, y + ry + 12); ctx.stroke()
        label(ctx, 540, 920, 'ПАЗУХИ НОСА', ORANGE, T('пазухах'), t, 46)
    # germs come in, get zapped by NO
    if t > T('бороться') - 0.4:
        for i, (gx, gy) in enumerate(((150, 1150), (930, 1150), (120, 980), (960, 960))):
            u = smooth((t - T('бороться') + 0.4)/1.0)
            x = lerp(gx + (-200 if gx < 540 else 200), gx, u)
            dead = t > T('микробами') + 0.15*i
            if not dead: germ(ctx, x, gy, 52, t, i)
            else:
                k = 1 - smooth((t - T('микробами') - 0.15*i)/0.3)
                if k > 0: germ(ctx, x, gy, 52*k, t, i)
                setc(ctx, NOC); [circle(ctx, x + 50*math.cos(a), gy + 50*math.sin(a), 8) or ctx.fill() for a in (0, 2.1, 4.2)]
    # humming: NO streams from sinuses out of the nose
    if hum:
        for i in range(18):
            src = sin[i % 2]
            u = ((t - T('мычание'))*0.9 + i/18) % 1.0
            x = lerp(src[0], X, u); y = lerp(src[1], hy + 38*s, u) + (u > 0.8)*(u - 0.8)*500
            setc(ctx, NOC); circle(ctx, x, y, 10); ctx.fill()
        for j in range(3):
            note(ctx, 860 + 30*j, 360 - ((t*90 + j*80) % 240), 0.7, YELLOW, 0.9)
    if t > T('вентилятор') - 0.1:
        kf = popin(t, T('вентилятор') - 0.1)
        ctx.save(); ctx.translate(200, 360); ctx.scale(kf, kf)
        setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 12, 115); ctx.fill()
        setc(ctx, WHITE); circle(ctx, 0, 0, 115); ctx.fill()
        ctx.rotate(t*12); setc(ctx, BLUE)
        for b in range(3):
            ctx.rotate(2*math.pi/3); ellipse(ctx, 0, -50, 28, 50); ctx.fill()
        setc(ctx, hexc('#2F3A4F')); circle(ctx, 0, 0, 18); ctx.fill()
        ctx.restore()

# ---------- s7: hum away — just don't pinch ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    room(ctx)
    for i in range(14):
        a = i*2*math.pi/14 + t*0.3
        setc(ctx, YELLOW[:3] + (0.08,)); ctx.move_to(540, 800); ctx.arc(540, 800, 900, a, a + 0.12); ctx.close_path(); ctx.fill()
    sway = 0.06*math.sin(t*3)
    person(ctx, 540, 1450, 1.15, HERO, dict(nose=True, blink=True, smile=0.8, bow=sway, la=(25, 30), ra=(25, 30)))
    for j in range(4):
        ph = (t*0.6 + j*0.25) % 1.0
        note(ctx, [190, 300, 770, 880][j] + 30*math.sin(t*2 + j), 760 - ph*300, 0.8, [YELLOW, GREEN, ORANGE, BLUE][j], 1 - ph)
    if t > T('мычи') - 0.05:
        pop_card(ctx, 540, 330, 880, 230, T('мычи') - 0.05, t, 'МЫЧИ НА ЗДОРОВЬЕ', GREEN,
                 'ТОЛЬКО НОС НЕ ЗАЖИМАЙ' if t > T('только') - 0.05 else ' ', RED, 66, 52)

SC = [0.0, T('когда') - 0.1, T('зажал') - 0.1, T('а') - 0.05, T('оказалось') - 0.05, T('этот') - 0.1, T('так') - 0.1]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7))]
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
