"""Тренды: «Почему урчит живот». Фирменный плоский стиль канала."""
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



# ===== «Почему урчит живот» — scenes =====
KEYS = {'УРЧИТ', 'ТИШИНЕ,', 'ГОЛОДНЫЙ!', 'НЕТ.', 'ЖЕЛУДОК,', 'КИШЕЧНИК.', 'ВОЛНАМИ', 'ГАЗ.', 'НОЧЬЮ.', 'ГЛУШИТ',
        'ПУСТО,', 'БУЛЬКАЮТ,', 'БОЧКЕ.', 'ИНТЕРЕСНОЕ.', 'ДВА', 'ВОЛНА-УБОРЩИЦА.', 'КРОШКИ', 'БАКТЕРИИ.',
        'ДОМРАБОТНИЦА.', 'ПОЕСТЬ,', 'ПРЕКРАЩАЕТСЯ.', 'БОРБОРИГМЫ.', 'ВСЛУХ', 'ЖАЛУЕТСЯ.', 'УБИРАЕТСЯ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
GUT = hexc('#E88CA0'); GUT2 = hexc('#C96A80'); GUTL = hexc('#F4AFC0'); FOOD = hexc('#A0683C'); WATER = hexc('#7FC4F0')
BAC = hexc('#5DBB63')
TOGA = dict(top=hexc('#F2EFE8'), pants=hexc('#D9D2C2'), shoes=hexc('#8A6C55'), hair=hexc('#3A2A1E'))
MAN2 = dict(top=hexc('#3F5D3C'), pants=hexc('#2A2D35'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
WOM = dict(top=hexc('#5E7F9C'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))

def head_w(x, y, s): return x, y - 680*s

def meander(x0, x1, ys, n=700):
    """intestine path: horizontal rows joined by half-circles; returns list of (x,y)"""
    segs = []
    for i, yy in enumerate(ys):
        a, b = (x0, x1) if i % 2 == 0 else (x1, x0)
        segs.append(('l', a, yy, b, yy))
        if i + 1 < len(ys):
            r = (ys[i+1] - yy)/2; cx = b; cy = yy + r
            segs.append(('c', cx, cy, r, 1 if i % 2 == 0 else -1))
    lens = []
    for sg in segs:
        lens.append(abs(sg[3] - sg[1]) if sg[0] == 'l' else math.pi*sg[3])
    tot = sum(lens); pts = []
    for k in range(n + 1):
        d = tot*k/n
        for sg, L in zip(segs, lens):
            if d <= L + 1e-6:
                u = d/L if L else 0
                if sg[0] == 'l': pts.append((lerp(sg[1], sg[3], u), sg[2]))
                else:
                    ang = -math.pi/2 + u*math.pi
                    pts.append((sg[1] + sg[4]*sg[3]*math.cos(ang), sg[2] + sg[3]*math.sin(ang)))
                break
            d -= L
    return pts

def tube(ctx, pts, R, squeeze=None, glow=None):
    """squeeze(u)->0..1 narrowing; glow(u)->0..1 yellow highlight"""
    n = len(pts)
    for layer, col, rr in ((0, GUT2, 1.0), (1, GUT, 0.78), (2, GUTL, 0.4)):
        setc(ctx, col)
        for i, (x, y) in enumerate(pts):
            u = i/(n - 1)
            k = 1 - 0.45*(squeeze(u) if squeeze else 0)
            circle(ctx, x, y, R*rr*k); ctx.fill()
    if glow:
        for i, (x, y) in enumerate(pts):
            g = glow(i/(n - 1))
            if g > 0.02:
                setc(ctx, YELLOW[:3] + (0.8*g,)); circle(ctx, x, y, R*0.85); ctx.fill()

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

def library(ctx):
    sky(ctx, '#3B3350', '#2A2438')
    cols = ['#D9483B', '#F4BE3C', '#4FA36B', '#5FA8D3', '#E8833A', '#B5654A']
    for row in range(4):
        yy = 260 + row*230
        setc(ctx, hexc('#4A3A30')); ctx.rectangle(-100, yy + 180, 1300, 22); ctx.fill()
        x = -40; k = row*3
        while x < 1120:
            w = 40 + (k*37 % 30); h = 120 + (k*53 % 50)
            setc(ctx, hexc(cols[k % 6])[:3] + (0.55,)); rrect(ctx, x, yy + 180 - h, w, h, 6); ctx.fill()
            x += w + 8; k += 1
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-100, 1350, 1300, 700); ctx.fill()

def laurel(ctx, x, y, s):
    hx, hy = head_w(x, y, s)
    for sd in (-1, 1):
        for k in range(6):
            a = math.pi*(1.05 + 0.13*k) if sd < 0 else -math.pi*(0.05 + 0.13*k)
            lx = hx + math.cos(a)*135*s; ly = hy - 30*s + math.sin(a)*135*s
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(a + math.pi/2)
            setc(ctx, GREEN); ellipse(ctx, 0, 0, 14*s, 30*s); ctx.fill(); ctx.restore()

def column(ctx, x, y0, y1, w=150):
    setc(ctx, hexc('#E9E2D2')); ctx.rectangle(x - w/2, y0, w, y1 - y0); ctx.fill()
    setc(ctx, hexc('#CFC6B2'))
    for k in range(-2, 3):
        ctx.rectangle(x + k*28 - 5, y0 + 40, 10, y1 - y0 - 80); ctx.fill()
    setc(ctx, hexc('#F2ECDF')); rrect(ctx, x - w/2 - 25, y0 - 10, w + 50, 50, 10); ctx.fill(); rrect(ctx, x - w/2 - 25, y1 - 40, w + 50, 50, 10); ctx.fill()

def stomach_face(ctx, x, y, s, t, smile=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, GUT2); ctx.new_path()
    ctx.move_to(-60, -200); ctx.curve_to(-40, -260, 40, -260, 40, -190); ctx.curve_to(40, -120, 200, -150, 210, 0)
    ctx.curve_to(220, 160, 20, 220, -90, 150); ctx.curve_to(-200, 80, -150, -60, -90, -90); ctx.curve_to(-60, -110, -70, -160, -60, -200)
    ctx.close_path(); ctx.fill()
    ctx.translate(10, 5); ctx.scale(0.88, 0.88); setc(ctx, GUT); ctx.new_path()
    ctx.move_to(-60, -200); ctx.curve_to(-40, -260, 40, -260, 40, -190); ctx.curve_to(40, -120, 200, -150, 210, 0)
    ctx.curve_to(220, 160, 20, 220, -90, 150); ctx.curve_to(-200, 80, -150, -60, -90, -90); ctx.curve_to(-60, -110, -70, -160, -60, -200)
    ctx.close_path(); ctx.fill()
    ctx.restore()
    blink = (t % 3.0) < 0.12
    for ex in (-45, 45):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x + (ex + 20)*s, y - 10*s, 30*s, (34 if not blink else 4)*s); ctx.fill()
        if not blink: setc(ctx, hexc('#141414')); circle(ctx, x + (ex + 20)*s, y - 6*s, 9*s); ctx.fill()
    my = y + 60*s
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(x - 20*s, my); ctx.curve_to(x, my + 40*s*smile, x + 40*s, my + 40*s*smile, x + 60*s, my); ctx.close_path(); ctx.fill()

def xmark(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, RED); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-60, -60); ctx.line_to(60, 60); ctx.move_to(60, -60); ctx.line_to(-60, 60); ctx.stroke()
    ctx.restore()

def pause_icon(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 12, 110); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 0, 110); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -45, -55, 30, 110, 8); ctx.fill(); rrect(ctx, 15, -55, 30, 110, 8); ctx.fill()
    ctx.restore()

def clock(ctx, x, y, r, frac):
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, x + 8, y + 12, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, YELLOW[:3] + (0.6,)); ctx.move_to(x, y); ctx.arc(x, y, r*0.9, -math.pi/2, -math.pi/2 + 2*math.pi*frac); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#222222')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a = -math.pi/2 + 2*math.pi*frac*12
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.75, y + math.sin(a)*r*0.75); ctx.stroke()
    a = -math.pi/2 + 2*math.pi*frac
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.5, y + math.sin(a)*r*0.5); ctx.stroke()
    circle(ctx, x, y, 14); ctx.fill()

# ---------- s1: hook — library silence, belly rumbles ----------
def s1(ctx, t):
    z = 1.0 + 0.02*t
    cam(ctx, z, 540, 960, t, shake=6 if 0.5 < t < 1.6 else 0)
    library(ctx)
    turn = smooth((t - T('думают'))/0.3)
    for x, o, sd in ((150, WOM, 1), (930, MAN2, -1)):
        person(ctx, x, 1360, 0.62, o, dict(look=(sd*turn, 0), brow=turn*0.6, mouth=0.2*turn))
    shock = t > T('голодный')
    person(ctx, 540, 1380, 0.9, HERO, dict(la=(25, 30), ra=(25, 30), look=(0, -0.3) if not shock else (0, 0),
                                       sweat=t > 1.2, brow=-0.5 if t > 1.2 else 0, mouth=0.15, flat=t < 1.2))
    bx, by = 540, 1380 - 330*0.9
    if 0.5 < t < 3.6: vib(ctx, bx, by, 150, t, 1.0)
    burst(ctx, 540, 520, 1.0, 0.55, t, 'УРРР!', YELLOW, 1.6)
    burst(ctx, 540, 520, 1.0, T('голодный'), t, 'ГОЛОДНЫЙ?', ORANGE, 0.75 + T('нет') - T('голодный'), size=80)
    if t > T('нет'):
        xmark(ctx, 540, 520, 1.6, back_out((t - T('нет'))/0.25))

# ---------- s2: it's the intestine, not the stomach ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 900, t)
    bg_lab(ctx)
    person(ctx, 540, 1800, 1.8, dict(top=hexc('#3F5D73'), pants=hexc('#2A2D35'), shoes=hexc('#151515'), hair=hexc('#2A1A12')),
           dict(legs=False, la=(8, 0), ra=(8, 0), look=(0, 0.6), brow=0.3))
    # torso window
    setc(ctx, hexc('#2A2438')); rrect(ctx, 370, 760, 340, 500, 60); ctx.fill()
    # stomach
    ks = popin(t, T('желудок'))
    if ks > 0:
        ctx.save(); ctx.translate(470, 840); ctx.scale(0.5*ks, 0.5*ks)
        stomach_face(ctx, 0, 0, 1.0, t, smile=0.0); ctx.restore()
        if t > T('желудок') + 0.3: xmark(ctx, 470, 840, 0.7, back_out((t - T('желудок') - 0.3)/0.25))
    ki = smooth((t - T('кишечник'))/0.4)
    pts = meander(430, 650, [990, 1060, 1130, 1200], 400)
    tube(ctx, pts, 28, glow=(lambda u: ki*(0.5 + 0.5*math.sin(u*30 - t*8))) if ki > 0 else None)
    label(ctx, 200, 640, 'ЖЕЛУДОК', RED, T('желудок'), t, 46, tx=430, ty=820)
    label(ctx, 860, 1340, 'КИШЕЧНИК', GREEN, T('кишечник'), t, 46, tx=650, ty=1200)

# ---------- s3: peristalsis pushes food, water, gas — day and night ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#2F3B55', '#232A3E')
    pts = meander(170, 910, [520, 800, 1080, 1300], 700)
    wpos = ((t - t0)*0.16) % 1.0
    sq = lambda u: math.exp(-((u - wpos)/0.025)**2)
    tube(ctx, pts, 62, squeeze=sq)
    # contents riding ahead of the wave
    items = [(-0.02, FOOD, 'f'), (-0.05, WATER, 'w'), (-0.08, None, 'g'), (-0.11, FOOD, 'f'), (-0.14, WATER, 'w'), (-0.17, None, 'g')]
    shown = {'f': T('еду'), 'w': T('воду'), 'g': T('газ')}
    for off, col, kind in items:
        if t < shown[kind]: continue
        k = popin(t, shown[kind])
        x, y = pt_at(pts, (wpos + off) % 1.0)
        if kind == 'g': bubble(ctx, x, y, 26*k)
        else: blob(ctx, x, y, 28*k, col)
    # day / night badge
    if t > T('днём'):
        k = popin(t, T('днём'))
        ctx.save(); ctx.translate(540, 300); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -230, -80, 460, 160, 60); ctx.fill()
        setc(ctx, YELLOW); circle(ctx, -110, 0, 50); ctx.fill()
        for i in range(8):
            a = i*math.pi/4 + t; ctx.set_line_width(10); ctx.move_to(-110 + math.cos(a)*62, math.sin(a)*62); ctx.line_to(-110 + math.cos(a)*78, math.sin(a)*78); ctx.stroke()
        if t > T('ночью'):
            setc(ctx, hexc('#2E4A6B')); circle(ctx, 110, 0, 52); ctx.fill()
            setc(ctx, WHITE); circle(ctx, 128, -12, 46); ctx.fill()
        ctx.restore()
    if t < T('днём'):
        label(ctx, 540, 300, 'ПЕРИСТАЛЬТИКА', ORANGE, T('сжимаются'), t, 50)

# ---------- s4: food muffles, empty gurgles ----------
def s4(ctx, t):
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    for row, (yy, full) in enumerate(((560, True), (1080, False))):
        on = T('когда') if full else T('пусто')
        k = smooth((t - on + 0.1)/0.3)
        if k <= 0: continue
        pts = [(lerp(120, 960, i/200), yy + 30*math.sin(i/200*2*math.pi)) for i in range(201)]
        ctx.save(); ctx.translate(540, yy); ctx.scale(k, k); ctx.translate(-540, -yy)
        tube(ctx, pts, 120)
        if full:
            for i in range(9):
                x, y = pts[12 + i*21]
                blob(ctx, x + 10*math.sin(i), y + 20*math.cos(i*2), 52 + (i % 3)*10, FOOD)
        else:
            for i in range(7):
                u = (i/7 + (t*0.08)) % 1.0; x, y = pts[int(10 + u*180)]
                bubble(ctx, x, y + 40*math.sin(t*5 + i), 30 + (i % 3)*10)
        ctx.restore()
        if full and t > T('глушит'):
            # muted speaker
            kk = popin(t, T('глушит'))
            ctx.save(); ctx.translate(540, 330); ctx.scale(kk, kk)
            setc(ctx, WHITE); rrect(ctx, -60, -40, 50, 80, 10); ctx.fill()
            ctx.move_to(-20, -40); ctx.line_to(40, -90); ctx.line_to(40, 90); ctx.line_to(-20, 40); ctx.close_path(); ctx.fill()
            setc(ctx, RED); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(70, -50); ctx.line_to(150, 50); ctx.move_to(150, -50); ctx.line_to(70, 50); ctx.stroke()
            ctx.restore()
            label(ctx, 820, 330, 'ТИХО', GREEN, T('глушит'), t, 52)
    label(ctx, 270, 330, 'ЕДА', FOOD, T('еда') - 0.05, t, 52)
    label(ctx, 540, 850, 'ПУСТО', RED, T('пусто'), t, 52)
    burst(ctx, 300, 1300, 0.75, T('булькают'), t, 'БУЛЬ!', YELLOW, 0.9)
    burst(ctx, 790, 1290, 0.75, T('бочке'), t, 'БУЛЬ!', ORANGE, 0.9)

# ---------- s5: two hours later — the cleaning wave ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#2F3B55', '#232A3E')
    frac = clamp((t - T('часа'))/2.4)*(2/12)
    clock(ctx, 540, 400, 150, frac)
    if t > T('два'): label(ctx, 540, 640, '≈ 2 ЧАСА', ORANGE, T('два'), t, 54)
    pts = meander(170, 910, [800, 1000, 1200], 600)
    ws = T('мощная')
    wpos = clamp((t - ws)/3.2)*1.05 - 0.05
    on = t > ws
    tube(ctx, pts, 52, squeeze=(lambda u: math.exp(-((u - wpos)/0.03)**2)) if on else None,
         glow=(lambda u: math.exp(-((u - wpos)/0.05)**2)) if on else None)
    if t < T('интересное') + 1.2:
        burst(ctx, 540, 700, 0.8, T('самое') - 0.05, t, 'ФАКТ!', YELLOW, T('часа') - T('самое') + 0.05, size=90)
    for i in range(10):
        u = 0.08 + i*0.09
        if u < wpos - 0.02: continue
        x, y = pt_at(pts, u)
        if i % 3 == 0: germ(ctx, x, y, 20, t, i)
        else: blob(ctx, x + 6*math.sin(i), y, 12, FOOD)

# ---------- s6: sweeps crumbs and bacteria — "housekeeper" ----------
def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.05, 540, 950, t)
    bg_lab(ctx, '#2F3B55', '#232A3E')
    yy = 980
    pts = [(lerp(-60, 1140, i/300), yy) for i in range(301)]
    bx = lerp(80, 900, clamp((t - t0)/(SC[6] - t0 - 0.3)))
    wu = (bx + 60)/1200
    tube(ctx, pts, 150, squeeze=lambda u: math.exp(-((u - wu)/0.03)**2), glow=lambda u: 0.6*math.exp(-((u - wu)/0.04)**2))
    # debris pushed ahead of broom
    for i in range(9):
        x0 = 140 + i*95
        x = max(x0, bx + 90 + (i % 3)*30)
        y = yy + 50 - (i % 2)*70
        if x > 1060: continue
        if i % 3 == 1 and t > T('бактерии') - 0.1: germ(ctx, x, y, 34, t, i)
        else: blob(ctx, x, y + 20, 16, FOOD)
    broom(ctx, bx, yy + 10, 1.0, -0.5 + 0.25*math.sin(t*10))
    if t > T('прозвали'):
        pop_card(ctx, 540, 520, 820, 220, T('домработница') - 0.05, t, '«ДОМРАБОТНИЦА»', hexc('#222222'), 'ТАК ЕЁ ЗОВУТ УЧЁНЫЕ', ORANGE, 70, 44)
    else:
        label(ctx, 300, 560, 'КРОШКИ', FOOD, T('крошки'), t, 50)
        label(ctx, 780, 560, 'БАКТЕРИИ', BAC, T('бактерии'), t, 50)

# ---------- s7: eat something — the cleaning stops ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0, 540, 900, t)
    library(ctx)
    eat = smooth((t - T('поесть'))/0.35)
    hands = person(ctx, 380, 1380, 0.9, HERO, dict(la=(25, 30), ra=(lerp(25, 160, eat), lerp(30, 130, eat)), smile=0.7 if eat < 0.5 else 0,
                                                 mouth=0.5 if eat > 0.5 else 0, look=(0.4, 0)))
    hx, hy = hands[1]
    wx, wy = 380 + hx*0.9, 1380 + (-260 + hy)*0.9
    setc(ctx, hexc('#E9C27A')); rrect(ctx, wx - 55, wy - 30, 110, 60, 18); ctx.fill()
    setc(ctx, GREEN); rrect(ctx, wx - 58, wy - 6, 116, 14, 6); ctx.fill()
    setc(ctx, RED); rrect(ctx, wx - 52, wy + 6, 104, 10, 4); ctx.fill()
    # mini gut panel
    setc(ctx, (0, 0, 0, 0.35)); rrect(ctx, 650, 560, 360, 420, 40); ctx.fill()
    pts = meander(720, 940, [650, 760, 870], 300)
    stop = t > T('прекращается')
    wpos = 0.55 if stop else ((t - t0)*0.4) % 1.0
    tube(ctx, pts, 26, squeeze=lambda u: math.exp(-((u - wpos)/0.04)**2), glow=None if stop else (lambda u: math.exp(-((u - wpos)/0.06)**2)))
    pause_icon(ctx, 830, 760, 0.9, back_out((t - T('прекращается'))/0.3) if stop else 0)

# ---------- s8: ancient Greeks — "borborygmi" ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0, 540, 900, t)
    sky(ctx, '#5FA8D3', '#F4D9A0', -400, 2400)
    setc(ctx, hexc('#D9C9A8')); ctx.rectangle(-200, 1360, 1500, 800); ctx.fill()
    column(ctx, 120, 420, 1380); column(ctx, 960, 420, 1380)
    setc(ctx, hexc('#F2ECDF')); ctx.move_to(-60, 420); ctx.line_to(540, 180); ctx.line_to(1140, 420); ctx.close_path(); ctx.fill()
    talk = talking(t) if t < T('скажи') else 0
    person(ctx, 540, 1380, 0.85, TOGA, dict(la=(20, 20), ra=(150, 20) if t > T('борборигмы') else (25, 30),
                                       mouth=0.3 + 0.0*talk, smile=0.6 if t > T('похоже') else 0, look=(0, -0.2)))
    laurel(ctx, 540, 1380, 0.85)
    if t > T('борборигмы') - 0.05:
        pop_card(ctx, 540, 470, 860, 190, T('борборигмы') - 0.05, t, 'БОРБОРИГМЫ', ORANGE, size1=84)
    else:
        label(ctx, 540, 470, 'ДРЕВНЯЯ ГРЕЦИЯ', hexc('#2F3A4F'), T('древние'), t, 50)
    if t > T('скажи'):
        burst(ctx, 250, 800, 0.7, T('скажи'), t, 'БОР-БОР!', YELLOW, 3.0, size=70)

# ---------- s9: not complaining — just cleaning ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t)
    bg_lab(ctx, '#3B3350', '#2A2438')
    for i in range(14):
        a = i*2*math.pi/14 + t*0.3
        setc(ctx, YELLOW[:3] + (0.10,)); ctx.move_to(540, 900); ctx.arc(540, 900, 900, a, a + 0.12); ctx.close_path(); ctx.fill()
    bob = 10*math.sin(t*4)
    stomach_face(ctx, 520, 920 + bob, 1.3, t, smile=1.0)
    broom(ctx, 820, 1100 + bob, 1.0, 0.45 + 0.2*math.sin(t*8))
    if t > T('жалуется') - 0.05:
        pop_card(ctx, 540, 400, 840, 230, T('жалуется') - 0.05, t, 'НЕ ЖАЛОБА', RED, 'А УБОРКА!' if t > T('убирается') - 0.05 else ' ', GREEN, 74, 74)

SC = [0.0, T('урчит', 1) - 0.1, T('его') - 0.1, T('когда') - 0.1, PREV('теперь') - 0.05, T('она', 1) - 0.1,
      T('стоит') - 0.1, T('древние') - 0.1, T('так', 1) - 0.1]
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
