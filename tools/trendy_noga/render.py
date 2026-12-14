"""Тренды: «Почему затекает нога». Фирменный плоский стиль канала."""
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

# ---------- s1: hook — stands up, leg is "gone", then needles ----------
def s1(ctx, t):
    sh = 6 if T('тысяча') < t < T('что') else 0
    cam(ctx, 1.0 + 0.015*t, 540, 960, t, shake=sh)
    room(ctx)
    X, Y, s = 540, 1400, 1.1
    gone = smooth((t - T('нет') + 0.3)/0.4)
    ndl = t > T('тысяча') - 0.05
    wob = 0.05*math.sin(t*9) if t > T('встаёшь') else 0
    ctx.save(); ctx.translate(X, Y); ctx.rotate(wob); ctx.translate(-X, -Y)
    # legs drawn by hand: right leg normal, left leg fades out
    for dx, alpha in ((60, 1.0), (-60, 1.0 - 0.8*gone)):
        setc(ctx, PANTS[:3] + (alpha,)); rrect(ctx, X + dx*s - 37*s, Y - 270*s, 74*s, 260*s, 26*s); ctx.fill()
        setc(ctx, hexc('#151515')[:3] + (alpha,)); rrect(ctx, X + dx*s - 46*s, Y - 40*s, 100*s, 42*s, 18*s); ctx.fill()
    if gone > 0 and not ndl:
        ctx.set_dash([18, 14]); setc(ctx, WHITE[:3] + (0.8*gone,)); ctx.set_line_width(6)
        rrect(ctx, X - 60*s - 37*s, Y - 270*s, 74*s, 260*s, 26*s); ctx.stroke(); ctx.set_dash([])
        zzz(ctx, X - 160, Y - 200, t, gone)
    pose = dict(legs=False, la=(30, 20), ra=(30, 20), look=(-0.5, 0.8) if t > T('нет') - 0.3 else (0, 0),
                brow=0.8 if ndl else (0.4 if gone > 0.5 else 0), mouth=0.8 if ndl else (0.4 if gone > 0.5 else 0),
                sweat=ndl)
    person(ctx, X, Y, s, HERO, pose)
    ctx.restore()
    if ndl:
        rnd = random.Random(int(t*12))
        for i in range(16):
            x = X - 60*s + rnd.uniform(-70, 70); y = Y - rnd.uniform(0, 300)
            needle_star(ctx, x, y, rnd.uniform(22, 40), 0.95, [YELLOW, WHITE, ORANGE][i % 3], rnd.uniform(0, 1))
        burst(ctx, 540, 330, 0.95, T('тысяча'), t, 'АЙ-АЙ-АЙ', YELLOW, T('что') - T('тысяча'), size=80)
    if t > T('что'):
        burst(ctx, 540, 330, 0.8, T('что'), t, '?!', ORANGE, 2.0, size=150)

# ---------- leg diagram (scenes 2-4) ----------
NPATH = [(300, 180), (300, 520), (330, 760), (360, 1000), (380, 1180), (420, 1300), (620, 1320)]
def nerve_pt(u):
    segs = list(zip(NPATH[:-1], NPATH[1:])); L = [math.dist(a, b) for a, b in segs]; d = clamp(u)*sum(L)
    for (a, b), l in zip(segs, L):
        if d <= l: return (lerp(a[0], b[0], d/l), lerp(a[1], b[1], d/l))
        d -= l
    return NPATH[-1]
PRESS_Y = 700

def leg_diagram(ctx, t, press=0.0, nerve_a=1.0, blood=0.0, show_brain=True):
    bg_lab(ctx)
    # leg silhouette (skin), nerve and vessel inside
    leg_path(ctx, [(330, 380), (360, 760), (400, 1180)], 250, SKIN)
    foot(ctx, 400, 1260, 2.0)
    if show_brain: brain(ctx, 300, 150, 0.9, t)
    # vessel (thin red) and nerve (thick yellow); squeezed at PRESS_Y
    sq = press
    for path, col, w, off in ((None, VESSEL, 14, 40), (None, NERVE, 22, 0)):
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        a = nerve_a if col is NERVE else 1.0
        setc(ctx, col[:3] + (a,))
        ctx.new_path()
        for i in range(61):
            x, y = nerve_pt(i/60)
            if y < 320: continue
            x += off*(1 - smooth(abs(y - PRESS_Y)/140)*0) if off else 0
            k = math.exp(-((y - PRESS_Y)/60)**2)*sq
            ww = w*(1 - 0.75*k)
            ctx.set_line_width(ww)
            if i == 0 or y < 330: ctx.move_to(x, y)
            else: ctx.line_to(x, y)
            ctx.stroke(); ctx.move_to(x, y)
    # blood dots
    if blood > 0:
        for k in range(10):
            u = ((t*0.5 + k/10) % 1.0)
            if u*1.0 > blood: continue
            x, y = nerve_pt(0.2 + u*0.75)
            if y > 340: blob(ctx, x + 40, y, 9, hexc('#FF7A6B'))
    # press block
    if press > 0:
        pw = 170*press
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, 590 - pw*1.2 + 10, PRESS_Y - 70 + 12, 320, 140, 30); ctx.fill()
        setc(ctx, GREY); rrect(ctx, 590 - pw*1.2, PRESS_Y - 70, 320, 140, 30); ctx.fill()
        setc(ctx, hexc('#8E8A83')); rrect(ctx, 590 - pw*1.2 + 20, PRESS_Y - 50, 280, 30, 15); ctx.fill()
        for k in range(3):
            arrow(ctx, 980 - pw*0.4, PRESS_Y - 40 + k*40, 900 - pw*0.4, PRESS_Y - 40 + k*40, WHITE, 12, press)

def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 860, t)
    press = smooth((t - T('давление'))/0.4)
    leg_diagram(ctx, t, press=press, show_brain=False)
    # "not the leg": X over leg label, then nerve glows
    if T('спит') <= t:
        label(ctx, 760, 1180, 'НОГА', RED, T('спит'), t, 54)
        if t > T('нога') + 0.2: xmark(ctx, 940, 1180, 0.55, back_out((t - T('нога') - 0.2)/0.3))
    if t > T('спит', 1):
        glow = 0.5 + 0.5*math.sin(t*6)
        setc(ctx, YELLOW[:3] + (0.25*glow,)); ctx.set_line_width(70); ctx.new_path()
        for i in range(40):
            x, y = nerve_pt(0.1 + i/40*0.9)
            ctx.line_to(x, y)
        ctx.stroke()
        label(ctx, 760, 420, 'НЕРВ', hexc('#B08A1E'), T('спит', 1), t, 60, 330, 470)
        zzz(ctx, 150, 560, t, 1.0, 1.2)
    if t > T('сосуды') - 0.1:
        label(ctx, 760, 960, 'СОСУДЫ', VESSEL, T('сосуды') - 0.1, t, 54, 400, 900)

def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0, 540, 860, t)
    leg_diagram(ctx, t, press=1.0, show_brain=True)
    # signals travelling up, blinking with gaps
    broken = t > T('перебоями') - 0.1
    for k in range(6):
        u = 1 - ((t*0.6 + k/6) % 1.0)
        x, y = nerve_pt(0.08 + u*0.9)
        if broken and (y < PRESS_Y + 40): continue
        if broken and int(t*8 + k) % 3 == 0: continue
        blob(ctx, x, y, 18, WHITE); blob(ctx, x, y, 10, YELLOW)
    if broken:
        burst(ctx, 820, 520, 0.6, T('перебоями'), t, '...', ORANGE, 99, size=120)
    if t > T('мозг'):
        k = popin(t, T('мозг'))
        ctx.save(); ctx.translate(700, 230); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -200, -130, 400, 260, 60); ctx.fill()
        circle(ctx, -250, 60, 24); ctx.fill(); circle(ctx, -300, 90, 14); ctx.fill()
        fade = smooth((t - T('чувствовать'))/0.6)
        ctx.set_dash([16, 12]); setc(ctx, hexc('#8E8A83')); ctx.set_line_width(8)
        ctx.new_path(); rrect(ctx, -120, -30, 200, 70, 34); ctx.stroke(); ctx.set_dash([])
        setc(ctx, SKIN[:3] + (1 - fade,)); rrect(ctx, -120, -30, 200, 70, 34); ctx.fill()
        if fade > 0.3: mtext(ctx, '?', 140, 40, 110, RED)
        ctx.restore()

def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0, 540, 860, t, shake=4 if t > T('стреляет') else 0)
    press = 1 - smooth((t - t0)/0.4)
    blood = smooth((t - T('кровь'))/0.8)
    leg_diagram(ctx, t, press=press, blood=blood, show_brain=True)
    if t > T('кровь'): label(ctx, 820, 760, 'КРОВЬ', VESSEL, T('кровь'), t, 54)
    if t > T('перезагружается'):
        rnd = random.Random(int(t*14))
        for i in range(12):
            u = rnd.uniform(0.2, 1.0); x, y = nerve_pt(u)
            if y < 330: continue
            needle_star(ctx, x + rnd.uniform(-40, 40), y + rnd.uniform(-20, 20), rnd.uniform(18, 34), 1.0,
                        [YELLOW, WHITE, ORANGE][i % 3], rnd.uniform(0, 1))
    if t > T('мозг', 1):
        k = popin(t, T('мозг', 1))
        ctx.save(); ctx.translate(760, 250); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -200, -120, 400, 240, 60); ctx.fill()
        for i in range(9):
            ang = i*2*math.pi/9 + t*1.5
            needle_star(ctx, 60*math.cos(ang), 50*math.sin(ang), 30, 1.0, [YELLOW, ORANGE, RED][i % 3], t*3)
        mtext(ctx, 'ШУМ', 0, 20, 56, hexc('#222222'))
        ctx.restore()
    if t > T('иголки'):
        burst(ctx, 820, 1180, 0.7, T('иголки'), t, 'КОЛЕТ!', YELLOW, 2.0, size=80)

def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    room(ctx)
    for i in range(14):
        a = i*2*math.pi/14 + t*0.3
        setc(ctx, YELLOW[:3] + (0.07,)); ctx.move_to(540, 800); ctx.arc(540, 800, 900, a, a + 0.12); ctx.close_path(); ctx.fill()
    pop_card(ctx, 540, 720, 900, 300, T('врачи'), t, 'ПАРЕСТЕЗИЯ', hexc('#B08A1E'), '= ПОКАЛЫВАНИЕ', RED, 92, 60)
    if t > T('поворот') - 0.05:
        burst(ctx, 540, 1150, 1.0, T('поворот') - 0.05, t, 'ПОВОРОТ', ORANGE, 3.0, size=70)

# ---------- crossed legs, seated (side view) ----------
def crossed(ctx, t, dark=0.0, contact=0.0):
    room(ctx, '#33405A', '#262E40')
    # chair
    setc(ctx, hexc('#6B4F3A')); rrect(ctx, 80, 840, 420, 60, 20); ctx.fill(); rrect(ctx, 80, 380, 60, 520, 20); ctx.fill()
    rrect(ctx, 110, 900, 40, 500, 12); ctx.fill(); rrect(ctx, 430, 900, 40, 500, 12); ctx.fill()
    # body
    person_x = 260
    setc(ctx, HERO['top']); rrect(ctx, person_x - 110, 450, 220, 400, 70); ctx.fill()
    setc(ctx, SKIN); circle(ctx, person_x + 20, 340, 120); ctx.fill()
    setc(ctx, HAIR); ctx.new_path(); ctx.arc(person_x + 10, 320, 125, math.pi*0.95, math.pi*1.9); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, person_x + 85, 340, 26, 30); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, person_x + 95, 345, 8); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, person_x + 105, 405, 16, 6); ctx.fill()
    # bottom leg: thigh to knee (660, 900), shin down to (700, 1380)
    leg_path(ctx, [(300, 870), (660, 900), (690, 1360)], 120, PANTS)
    setc(ctx, hexc('#151515')); rrect(ctx, 640, 1340, 180, 60, 26); ctx.fill()
    # top leg: thigh over, knee at (720, 790), shin down-right to (880, 1180)
    leg_path(ctx, [(300, 780), (720, 790), (880, 1170)], 120, PANTS2)
    # dark overlay below contact on top leg
    if dark > 0:
        leg_path(ctx, [(745, 850), (880, 1170)], 124, (0.02, 0.02, 0.06, 0.75*dark))
    setc(ctx, hexc('#151515')); ctx.save(); ctx.translate(890, 1185); ctx.rotate(0.35); rrect(ctx, -50, -30, 180, 60, 26); ctx.fill(); ctx.restore()
    # arm resting on the thigh
    two_seg_arm(ctx, (300, 520), (360, 720), (500, 760), 1.0, HERO['top'])
    if contact > 0:
        pulse = 0.5 + 0.5*math.sin(t*10)
        setc(ctx, RED[:3] + (0.35*contact*pulse + 0.2*contact,)); circle(ctx, 705, 870, 70 + 10*pulse); ctx.fill()

def s6(ctx, t):
    t0 = SC[5]
    z = lerp(1.0, 1.05, smooth((t - t0)/4))
    cam(ctx, z, 540, 900, t)
    crossed(ctx, t, contact=smooth((t - T('колено') + 0.1)/0.3))
    if t > T('стопа') - 0.05:
        label(ctx, 860, 1340, 'СТОПА', BLUE, T('стопа') - 0.05, t, 50, 905, 1215)
        zzz(ctx, 900, 1080, t, 1.0, 0.9)
    if t > T('колено') - 0.05:
        label(ctx, 850, 640, 'ДАВЯТ ТУТ', RED, T('колено') - 0.05, t, 46, 730, 850)
    # magnifier: bone + nerve under skin
    if t > T('прямо') - 0.1:
        k = popin(t, T('прямо') - 0.1)
        setc(ctx, WHITE[:3] + (0.9*k,)); ctx.set_line_width(10); ctx.move_to(640, 480); ctx.line_to(lerp(640, 700, k), lerp(480, 860, k)); ctx.stroke()
        ctx.save(); ctx.translate(620, 290); ctx.scale(0.85*k, 0.85*k)
        setc(ctx, (0, 0, 0, 0.35)); circle(ctx, 10, 14, 230); ctx.fill()
        setc(ctx, SKIN); circle(ctx, 0, 0, 230); ctx.fill()
        setc(ctx, hexc('#E39A8A')); circle(ctx, 0, 0, 200); ctx.fill()
        bon = smooth((t - T('кости'))/0.3)
        setc(ctx, BONE[:3] + (bon,)); circle(ctx, -30, 30, 110); ctx.fill()
        setc(ctx, hexc('#D9C9A8')[:3] + (bon,)); circle(ctx, -30, 30, 70); ctx.fill()
        nv = smooth((t - T('нерв', 3))/0.3)
        setc(ctx, NERVE[:3] + (nv,)); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.arc(-30, 30, 160, -math.pi*0.55, math.pi*0.25); ctx.stroke()
        setc(ctx, hexc('#2F3A4F')); ctx.set_line_width(14); circle(ctx, 0, 0, 230); ctx.stroke()
        ctx.restore()
        if t > T('кости'): label(ctx, 300, 110, 'КОСТЬ', hexc('#8A6C55'), T('кости'), t, 46, 590, 310)
        if t > T('нерв', 3): label(ctx, 930, 150, 'НЕРВ', hexc('#B08A1E'), T('нерв', 3), t, 46, 690, 200)
        if t > T('кожей'): label(ctx, 900, 470, 'ПОД КОЖЕЙ', RED, T('кожей'), t, 42)

def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.08, 600, 980, t)
    dark = smooth((t - T('отключается'))/0.5)
    crossed(ctx, t, dark=dark, contact=1.0)
    arrow(ctx, 640, 1020, 690, 910, WHITE, 18, popin(t, T('колено', 1)) and 1.0)
    label(ctx, 520, 1130, 'КОЛЕНО', hexc('#2E4A6B'), T('колено', 1), t, 46)
    if dark > 0:
        for k in range(5):
            u = k/4; x = lerp(760, 880, u); y = lerp(880, 1170, u)
            xmark(ctx, x + 90, y, 0.25, back_out((t - T('отключается') - 0.08*k)/0.3) if t > T('отключается') + 0.08*k else 0)
        pop_card(ctx, 540, 1330, 760, 180, T('отключается'), t, 'ВСЁ НИЖЕ — OFF', RED, size1=66)

def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    room(ctx)
    later = t > T('если', 1) - 0.1
    if not later:
        # clock
        k = popin(t, t0)
        ctx.save(); ctx.translate(540, 700); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 10, 14, 250); ctx.fill()
        setc(ctx, WHITE); circle(ctx, 0, 0, 250); ctx.fill()
        setc(ctx, GREEN); ctx.move_to(0, 0); ctx.arc(0, 0, 220, -math.pi/2, -math.pi/2 + 2*math.pi*clamp((t - t0)/1.4)*0.2); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#2F3A4F')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        a = -math.pi/2 + t*4; ctx.move_to(0, 0); ctx.line_to(170*math.cos(a), 170*math.sin(a)); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(0, -110); ctx.stroke()
        ctx.restore()
        pop_card(ctx, 540, 1100, 700, 180, T('пару'), t, '≈ 2 МИНУТЫ', GREEN, size1=80)
    else:
        person(ctx, 330, 1400, 1.0, DOC, dict(la=(15, 10), ra=(150, 40), smile=0.5, look=(0.5, 0)))
        setc(ctx, hexc('#7A7A7A')); ctx.set_line_width(8); ctx.new_path(); ctx.arc(330, 1400 - 520, 70, 0.2, math.pi - 0.2); ctx.stroke()
        pop_card(ctx, 720, 520, 620, 260, T('если', 1) - 0.1, t, 'ДОЛГО КОЛЕТ?', RED,
                 '→ К ВРАЧУ' if t > T('показаться') - 0.1 else ' ', hexc('#2F6B4F'), 68, 64)

def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    room(ctx)
    for i in range(14):
        a = i*2*math.pi/14 + t*0.3
        setc(ctx, YELLOW[:3] + (0.07,)); ctx.move_to(540, 800); ctx.arc(540, 800, 900, a, a + 0.12); ctx.close_path(); ctx.fill()
    person(ctx, 540, 1420, 1.05, HERO, dict(la=(25, 30), ra=(150, 30), smile=0.7, look=(0, -0.3), bow=0.04*math.sin(t*3)))
    pop_card(ctx, 540, 330, 900, 250, t0 + 0.05, t, 'КАКАЯ НОГА', hexc('#2E4A6B'), 'ЗАСЫПАЕТ ЧАЩЕ?', RED, 76, 64)
    for j, (x, txt, col) in enumerate(((190, 'ЛЕВАЯ', BLUE), (890, 'ПРАВАЯ', ORANGE))):
        if t > T('пиши') - 0.1 + 0.15*j:
            label(ctx, x, 860, txt, col, T('пиши') - 0.1 + 0.15*j, t, 52)

SC = [0.0, T('спит') - 0.12, T('сигналы') - 0.12, T('встаёшь', 1) - 0.1, T('врачи') - 0.1, T('если') - 0.1,
      T('колено', 1) - 0.1, T('обычно') - 0.1, T('тебя') - 0.3]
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
