"""Тренды: «Почему мы икаем». Фирменный плоский стиль канала."""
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

def brain(ctx, x, y, s, t, look=(0, 0), mood='calm', cereb=0.0):
    """cute brain character, side view, cerebellum bottom-right"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # stem
    setc(ctx, PINK2); rrect(ctx, 40, 120, 70, 160, 30); ctx.fill()
    # cerebellum (back-bottom), glows when cereb>0
    if cereb > 0:
        g = cairo.RadialGradient(150, 130, 0, 150, 130, 200)
        g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.7*cereb); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); circle(ctx, 150, 130, 200); ctx.fill()
    cc = tuple(lerp(a, b, cereb) for a, b in zip(PINK2, YELLOW))
    setc(ctx, cc); ellipse(ctx, 150, 125, 105, 70); ctx.fill()
    setc(ctx, tuple(c*0.82 for c in cc[:3]) + (1,)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(-2, 3):
        ctx.move_to(70, 125 + k*20); ctx.curve_to(120, 115 + k*22, 180, 115 + k*22, 235, 125 + k*20); ctx.stroke()
    # main lobes
    setc(ctx, PINK)
    for (bx, by, r) in ((-150, -10, 120), (-40, -90, 140), (90, -60, 135), (150, 20, 110), (-60, 50, 130), (60, 60, 120)):
        circle(ctx, bx, by, r); ctx.fill()
    # folds
    setc(ctx, PINK2); ctx.set_line_width(10)
    for path in (((-200, -40), (-150, -90), (-100, -40)), ((-60, -160), (-20, -110), (20, -170)), ((60, -120), (110, -90), (150, -130)),
                 ((180, -20), (140, 20), (200, 60)), ((-220, 60), (-170, 30), (-150, 90))):
        ctx.move_to(*path[0]); ctx.curve_to(path[1][0], path[1][1], path[1][0], path[1][1], path[2][0], path[2][1]); ctx.stroke()
    # face
    lx, ly = look
    for ex in (-70, 30):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, 0, 40, 46); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + lx*14, ly*14, 11); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if mood == 'calm':
        ctx.move_to(-55, 75); ctx.curve_to(-35, 100, -5, 100, 15, 75); ctx.close_path(); ctx.fill()
    elif mood == 'smug':
        ctx.set_line_width(9); ctx.move_to(-50, 80); ctx.curve_to(-30, 95, 0, 95, 20, 70); ctx.stroke()
    elif mood == 'shock':
        ellipse(ctx, -20, 85, 22, 30); ctx.fill()
        setc(ctx, hexc('#7FC4F0')); ctx.move_to(150, -120); ctx.curve_to(132, -80, 138, -58, 152, -58); ctx.curve_to(166, -58, 170, -80, 150, -120); ctx.fill()
    # brows
    setc(ctx, PINK2); ctx.set_line_width(12)
    b = 1.0 if mood == 'shock' else (-0.4 if mood == 'smug' else 0.0)
    for ex in (-70, 30):
        ctx.move_to(ex - 30, -62 - b*14); ctx.line_to(ex + 30, -62 - b*14 + (8 if mood == 'smug' else 0)); ctx.stroke()
    ctx.restore()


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
# ===== «Почему мы икаем» — scenes =====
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
KEYS = {'ИК!', 'ИКАЕМ?', 'ДИАФРАГМА.', 'ДЁРГАЕТ:', 'ЕДА', 'ЗАЛПОМ,', 'ГАЗИРОВКА,', 'СМЕХ.', 'ДИАФРАГМА', 'ВДОХ,',
        'СВЯЗКИ', 'ЗАХЛОПЫВАЮТСЯ.', 'ДВЕРЬ', 'ГЛУПОСТЬ?', 'ПОВОРОТ:', 'ПРЕДКОВ', 'ВОДЫ.', 'ГОЛОВАСТИК', 'ЖАБРЫ',
        'ЛЁГКИЕ.', 'МАЛЫШИ', 'РОЖДЕНИЯ,', 'МОЗГ', 'ДЫХАНИЯ.', 'РЕКОРД', 'ШЕСТЬДЕСЯТ', 'ВОСЕМЬ', 'ЛЕТ', 'ПОДРЯД!',
        'ИКОТУ?', 'КОММЕНТАРИЯХ!'}
BLUE = hexc('#5FA8D3'); BLUE_L = hexc('#9ED3F0'); ORANGE = hexc('#E8833A')
MUSC = hexc('#C9473F'); MUSC2 = hexc('#A8352F'); LUNG = hexc('#E88CA0'); LUNG2 = hexc('#C96A80')
WATER = hexc('#2E6F8E'); TAD = hexc('#5B4A3A'); TAD2 = hexc('#7A6450')

def hic_times():
    return [T('ик!', 0), T('ик!', 1)]

def burst(ctx, x, y, s, t_in, t, txt='ИК!', col=YELLOW, dur=0.9):
    """comic burst star with text"""
    if t < t_in or t > t_in + dur: return
    k = back_out((t - t_in)/0.25); fade = 1 - smooth((t - t_in - dur + 0.2)/0.2)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(-0.12)
    n = 12
    setc(ctx, (0, 0, 0, 0.25*fade)); ctx.new_path()
    for i in range(2*n):
        r = 190 if i % 2 == 0 else 130; a = i*math.pi/n
        ctx.line_to(10 + r*math.cos(a), 14 + r*math.sin(a))
    ctx.close_path(); ctx.fill()
    setc(ctx, col[:3] + (fade,)); ctx.new_path()
    for i in range(2*n):
        r = 190 if i % 2 == 0 else 130; a = i*math.pi/n
        ctx.line_to(r*math.cos(a), r*math.sin(a))
    ctx.close_path(); ctx.fill()
    mtext(ctx, txt, 0, 36, 110, hexc('#222222')[:3] + (fade,))
    ctx.restore()

def hop(t, t0, h=60):
    d = t - t0
    if 0 <= d < 0.35: return -h*math.sin(math.pi*d/0.35)
    return 0.0

def torso(ctx, cx, cy, s, t, dia=0.0, jerk=0.0, glow=0.0):
    """front cutaway: two lungs, dome diaphragm below. dia: -1..1 breathing; jerk: sudden pull down"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    # body silhouette
    setc(ctx, hexc('#3E4A63')); rrect(ctx, -330, -420, 660, 860, 200); ctx.fill()
    setc(ctx, hexc('#2E3850')); rrect(ctx, -280, -370, 560, 760, 170); ctx.fill()
    # windpipe
    setc(ctx, hexc('#D9A0A8')); rrect(ctx, -26, -470, 52, 260, 20); ctx.fill()
    drop = 40*dia + 90*jerk
    infl = 1 + 0.06*dia + 0.12*jerk
    for side in (-1, 1):
        ctx.save(); ctx.translate(side*130, -60 + drop*0.3); ctx.scale(infl, infl)
        setc(ctx, LUNG); ellipse(ctx, 0, 0, 120, 200); ctx.fill()
        setc(ctx, LUNG2); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-side*90, -170); ctx.curve_to(-side*40, -60, side*0, 0, side*40, 80); ctx.stroke()
        ctx.restore()
    # bronchi
    setc(ctx, hexc('#D9A0A8')); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -220); ctx.line_to(-90, -150 + drop*0.3); ctx.stroke(); ctx.move_to(0, -220); ctx.line_to(90, -150 + drop*0.3); ctx.stroke()
    # diaphragm dome
    if glow > 0:
        g = cairo.RadialGradient(0, 220 + drop, 0, 0, 220 + drop, 320)
        g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.6*glow); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); circle(ctx, 0, 220 + drop, 320); ctx.fill()
    y0 = 250 + drop; peak = 120 - 60*dia - 110*jerk
    setc(ctx, MUSC); ctx.new_path()
    ctx.move_to(-280, y0 + 40); ctx.curve_to(-200, y0 - peak, 200, y0 - peak, 280, y0 + 40)
    ctx.line_to(280, y0 + 90); ctx.curve_to(200, y0 - peak + 50, -200, y0 - peak + 50, -280, y0 + 90); ctx.close_path(); ctx.fill()
    setc(ctx, MUSC2); ctx.set_line_width(5)
    for k in range(-3, 4):
        ctx.move_to(k*70, y0 - peak*0.75 + 10 + abs(k)*8); ctx.line_to(k*76, y0 - peak*0.75 + 50 + abs(k)*10); ctx.stroke()
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, col, w=22, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0); L = w*2.2
    ctx.move_to(x1 + math.cos(ang)*L*0.6, y1 + math.sin(ang)*L*0.6)
    ctx.line_to(x1 + math.cos(ang + 2.4)*L, y1 + math.sin(ang + 2.4)*L)
    ctx.line_to(x1 + math.cos(ang - 2.4)*L, y1 + math.sin(ang - 2.4)*L); ctx.close_path(); ctx.fill()

# --- S1: hook — hiccup jolt
def s1(ctx, t):
    t1 = SC[1]; th = T('ик!', 0)
    cam(ctx, lerp(1.0, 1.08, smooth(t/t1)), 540, 1000, t, 2 + 14*max(0, 1 - abs(t - th - 0.05)/0.2))
    room(ctx)
    jump = hop(t, th, 70)
    person(ctx, 540, 1780 + jump, 1.15, HERO, dict(legs=False, la=(20, 30), ra=(20, 30), look=(0, -0.3) if t > 0.6 else (0, 0),
                                                    mouth=0.9 if th <= t < th + 0.3 else 0.2, brow=1.0 if t > th else 0, sweat=t > 0.6))
    burst(ctx, 800, 520, 1.0, th, t, dur=1.2)
    if t > 0.5:
        pop_card(ctx, 540, 270, 860, 150, 0.5, t, 'ПОЧЕМУ МЫ ИКАЕМ?', RED, size1=64)

# --- S2: the diaphragm, calm breathing
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]; td = T('диафрагма', 0)
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#2D2A40', '#1A1828')
    br = math.sin((t - t0)*2.4)
    torso(ctx, 540, 820, 1.0, t, dia=br, glow=smooth((t - td)/0.4))
    if t > td:
        pop_card(ctx, 540, 1300, 640, 150, td, t, 'ДИАФРАГМА', RED, size1=80)
        a = smooth((t - td)/0.4)
        arrow(ctx, 930, 1180, 830, 1100, YELLOW, 18, a)
    pop_card(ctx, 540, 230, 620, 140, t0 + 0.1, t, 'ПОД ЛЁГКИМИ', hexc('#B5654A'), size1=70)

def burger(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#D9963B')); ctx.new_path(); ctx.arc(0, -10, 90, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, GREEN); rrect(ctx, -100, -10, 200, 22, 10); ctx.fill()
    setc(ctx, hexc('#6B3A22')); rrect(ctx, -95, 12, 190, 34, 14); ctx.fill()
    setc(ctx, hexc('#D9963B')); rrect(ctx, -90, 46, 180, 34, 16); ctx.fill()
    setc(ctx, hexc('#FAF0D0'))
    for sx, sy in ((-40, -60), (0, -75), (40, -55), (-15, -40), (25, -35)):
        ellipse(ctx, sx, sy, 7, 4); ctx.fill()
    ctx.restore()

def soda(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, RED); ctx.move_to(-70, -110); ctx.line_to(70, -110); ctx.line_to(55, 110); ctx.line_to(-55, 110); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -64, -20, 128, 50, 6); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, -80, -135, 160, 30, 12); ctx.fill()
    setc(ctx, YELLOW); ctx.set_line_width(14); ctx.move_to(20, -130); ctx.line_to(45, -220); ctx.stroke()
    setc(ctx, (1, 1, 1, 0.8))
    for k in range(5):
        ph = (t*1.2 + k*0.21) % 1
        circle(ctx, -40 + k*20, -140 - ph*90, 8 + 3*(k % 2)); ctx.fill()
    ctx.restore()

def laugh(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, YELLOW); circle(ctx, 0, 0, 100); ctx.fill()
    setc(ctx, hexc('#3A2A1A')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ex in (-38, 38):
        ctx.new_path(); ctx.arc(ex, -15, 18, math.pi*1.1, math.pi*1.9); ctx.stroke()
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(-55, 20); ctx.curve_to(-35, 85, 35, 85, 55, 20); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7FC4F0')); circle(ctx, -78, 5, 12); ctx.fill(); circle(ctx, 78, 5, 12); ctx.fill()
    ctx.restore()

def popin(t, t0): return back_out((t - t0)/0.3) if t >= t0 else 0.0

# --- S3: triggers
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]
    cam(ctx, 1.0, 540, 960, t, 1)
    sky(ctx, '#3B3350', '#221E30')
    jit = 8*math.sin(t*40)*smooth((t - T('дёргает'))/0.2)
    torso(ctx, 540 + jit, 820, 0.62, t, dia=math.sin(t*3)*0.5, glow=0.5)
    for (fn, x, y, w) in ((lambda k: burger(ctx, 210, 1250, 0.95*k), 0, 0, 'еда'),
                          (lambda k: soda(ctx, 540, 1250, 0.85*k, t), 0, 0, 'газировка'),
                          (lambda k: laugh(ctx, 870, 1250, 0.95*k), 0, 0, 'смех')):
        k = popin(t, T(w))
        if k > 0: fn(k)
    pop_card(ctx, 540, 230, 760, 140, t0 + 0.1, t, 'ЧТО ЕЁ ДЁРГАЕТ?', RED, size1=66)

# --- S4: jerk, vocal cords snap shut, air hits the door — HIC
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]
    tv = T('вдох'); tz = T('захлопываются'); th = T('ик!', 1)
    cam(ctx, 1.0, 540, 960, t, 1 + 12*max(0, 1 - abs(t - th)/0.25))
    sky(ctx, '#2D2A40', '#1A1828')
    jerk = smooth((t - (t0 + 0.1))/0.25)*(1 - smooth((t - tv - 0.6)/0.5)*0.3)
    torso(ctx, 540, 1000, 0.7, t, jerk=jerk, glow=jerk)
    # throat window at top: windpipe with two cords
    setc(ctx, hexc('#4A3A55')); rrect(ctx, 290, 160, 500, 420, 60); ctx.fill()
    setc(ctx, hexc('#D9A0A8')); rrect(ctx, 470, 160, 140, 420, 30); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); rrect(ctx, 495, 160, 90, 420, 24); ctx.fill()
    close = smooth((t - tz)/0.12)
    gap = lerp(40, 0, close)
    setc(ctx, hexc('#F2EFE8'))
    ctx.move_to(495, 360); ctx.line_to(540 - gap, 380); ctx.line_to(495, 400); ctx.close_path(); ctx.fill()
    ctx.move_to(585, 360); ctx.line_to(540 + gap, 380); ctx.line_to(585, 400); ctx.close_path(); ctx.fill()
    # air rushing up
    if t > tv - 0.2:
        for k in range(3):
            ph = ((t - tv)*1.6 + k*0.33) % 1
            yy = lerp(860, 420, ph) if close < 1 else lerp(860, 420, min(ph, 1))
            if close >= 1: yy = max(yy, 420)
            arrow(ctx, 540, yy + 70, 540, yy, BLUE_L, 16, 0.85)
    if close > 0.5:
        pop_card(ctx, 540, 660, 420, 110, tz, t, 'ХЛОП!', RED, size1=70)
    burst(ctx, 820, 300, 0.8, th, t, dur=1.0)
    if t > tv - 0.1 and t < tz:
        pop_card(ctx, 540, 1350, 560, 140, tv - 0.1, t, 'РЕЗКИЙ ВДОХ', ORANGE, size1=70)
    if t >= tz:
        pop_card(ctx, 540, 1350, 760, 140, tz, t, 'СВЯЗКИ ЗАКРЫТЫ', RED, size1=64)

# --- S5: why such a silly thing
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.06, 540, 1000, t, 1)
    room(ctx)
    person(ctx, 540, 1780, 1.1, HERO, dict(legs=False, la=(20, 30), ra=(160, 30), look=(0.6, -0.5), brow=-0.5, mouth=0.3))
    k = popin(t, t0 + 0.15)
    if k > 0:
        ctx.save(); ctx.translate(820, 600); ctx.scale(k, k)
        mtext(ctx, '?', 0, 0, 260, YELLOW); ctx.restore()
    pop_card(ctx, 520, 270, 560, 150, t0 + 0.1, t, 'ЗАЧЕМ?', RED, size1=96)

def fish(ctx, x, y, s, t, col=hexc('#5FA8D3')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    wag = math.sin(t*6)*0.25
    setc(ctx, tuple(c*0.8 for c in col[:3]) + (1,))
    ctx.save(); ctx.translate(-150, 0); ctx.rotate(wag)
    ctx.move_to(0, 0); ctx.line_to(-110, -80); ctx.line_to(-110, 80); ctx.close_path(); ctx.fill(); ctx.restore()
    setc(ctx, col); ellipse(ctx, 0, 0, 170, 100); ctx.fill()
    setc(ctx, tuple(c*0.8 for c in col[:3]) + (1,)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        ctx.new_path(); ctx.arc(70 - k*22, 0, 60, math.pi*0.6, math.pi*1.4); ctx.stroke()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 110, -25, 26); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 116, -25, 9); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(7); ctx.move_to(140, 35); ctx.curve_to(150, 45, 160, 40, 165, 30); ctx.stroke()
    ctx.restore()

def underwater(ctx, t):
    sky(ctx, '#2E6F8E', '#123447')
    setc(ctx, (1, 1, 1, 0.06))
    for k in range(5):
        x = -100 + k*280 + 40*math.sin(t + k)
        ctx.move_to(x, -400); ctx.line_to(x + 120, -400); ctx.line_to(x + 300, 2400); ctx.line_to(x + 180, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1E4A3A'))
    for k in range(7):
        x = -60 + k*190; h = 260 + 80*(k % 3)
        ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x, 2000); ctx.curve_to(x + 40*math.sin(t*1.5 + k), 2000 - h*0.5, x - 40*math.sin(t*1.5 + k), 2000 - h*0.8, x + 20, 2000 - h); ctx.stroke()
    setc(ctx, hexc('#C9B48A')); ctx.rectangle(-900, 1900, 2900, 600); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5))
    for k in range(10):
        ph = (t*0.25 + k*0.137) % 1
        circle(ctx, 80 + (k*97) % 920, 1900 - ph*2000, 8 + (k % 3)*5); ctx.stroke() if False else ctx.fill()

# --- S6: twist — a hello from our water ancestors
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    underwater(ctx, t)
    fish(ctx, lerp(300, 620, smooth((t - t0)/(t1 - t0))), 860, 1.5, t)
    pop_card(ctx, 540, 250, 560, 150, t0 + 0.05, t, 'ПОВОРОТ', YELLOW, size1=90, bg=hexc('#222222'))
    tp = T('предков')
    if t > tp:
        pop_card(ctx, 540, 1300, 700, 150, tp, t, 'ПРИВЕТ ИЗ ВОДЫ', BLUE, size1=72)

def tadpole(ctx, x, y, s, t, pump=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # tail
    setc(ctx, TAD2); ctx.new_path(); ctx.move_to(-80, -50)
    for i in range(0, 21):
        u = i/20; xx = -80 - u*420; yy = math.sin(t*7 - u*5)*50*u - 50*(1 - u)
        ctx.line_to(xx, yy - 45*(1 - u))
    for i in range(20, -1, -1):
        u = i/20; xx = -80 - u*420; yy = math.sin(t*7 - u*5)*50*u + 50*(1 - u)
        ctx.line_to(xx, yy + 45*(1 - u))
    ctx.close_path(); ctx.fill()
    # body
    setc(ctx, TAD); ellipse(ctx, 40, 0, 190, 150*(1 + 0.06*pump)); ctx.fill()
    # gills (feathery tufts) on the side
    setc(ctx, hexc('#E88CA0'))
    for k in range(3):
        ellipse(ctx, -20 - k*10, 120 + k*18, 40, 18); ctx.fill()
    # eye + smile
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 120, -50, 36); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 128, -50, 12); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(170, 40); ctx.curve_to(185, 55, 205, 50, 212, 32); ctx.stroke()
    ctx.restore()

# --- S7: tadpole pumps water through gills, not into lungs
def s7(ctx, t):
    t0, t1 = SC[6], SC[7]; tg = T('гонит'); tl = T('лёгкие')
    cam(ctx, 1.0, 540, 960, t, 1)
    underwater(ctx, t)
    pump = abs(math.sin((t - t0)*4))
    tadpole(ctx, 600, 820, 1.25, t, pump)
    if t > tg:
        # water in through mouth, out through gills
        for k in range(3):
            ph = ((t - tg)*1.2 + k*0.33) % 1
            a = math.sin(ph*math.pi)
            arrow(ctx, lerp(1060, 900, ph), 860, lerp(1010, 850, ph), 860, BLUE_L, 14, a)
            arrow(ctx, lerp(560, 420, ph), lerp(990, 1080, ph), lerp(520, 380, ph), lerp(1010, 1100, ph), BLUE_L, 14, a)
    if t > tl - 0.3:
        k = popin(t, tl - 0.3)
        ctx.save(); ctx.translate(250, 560); ctx.scale(k, k)
        setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 110); ctx.fill()
        setc(ctx, LUNG); ellipse(ctx, -32, 0, 30, 55); ctx.fill(); ellipse(ctx, 32, 0, 30, 55); ctx.fill()
        setc(ctx, RED); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-70, -70); ctx.line_to(70, 70); ctx.stroke(); ctx.move_to(70, -70); ctx.line_to(-70, 70); ctx.stroke()
        ctx.restore()
    pop_card(ctx, 540, 250, 700, 150, t0 + 0.05, t, 'ГОЛОВАСТИК', GREEN, size1=84)
    tj = T('жабры')
    if t > tj:
        pop_card(ctx, 600, 1320, 680, 140, tj, t, 'ВОДА — В ЖАБРЫ', BLUE, size1=66)

def fetus(ctx, x, y, s, t, hic=0.0):
    ctx.save(); ctx.translate(x, y + hic*-14); ctx.scale(s, s)
    # curled body
    setc(ctx, SKIN); ellipse(ctx, 20, 60, 120, 95); ctx.fill()
    # head
    circle(ctx, -40, -70, 100); ctx.fill()
    # little arm and leg
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(40)
    ctx.move_to(-10, 20); ctx.curve_to(-50, 40, -80, 30, -90, 0); ctx.stroke()
    ctx.move_to(110, 100); ctx.curve_to(60, 150, 0, 150, -30, 130); ctx.stroke()
    # closed eyes, tiny smile
    setc(ctx, hexc('#3A2A1A')); ctx.set_line_width(8)
    for ex in (-80, -20):
        ctx.new_path(); ctx.arc(ex, -70, 16, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
    setc(ctx, hexc('#C96A6A')); circle(ctx, -100, -35, 14); ctx.fill(); circle(ctx, 5, -35, 14); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(7); ctx.new_path(); ctx.arc(-50, -25, 14, 0.2*math.pi, 0.8*math.pi); ctx.stroke()
    ctx.restore()

# --- S8: babies hiccup before birth
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#4A2E3A', '#2A1A24')
    # warm womb circle
    g = cairo.RadialGradient(540, 820, 0, 540, 820, 470)
    g.add_color_stop_rgb(0, *hexc('#E8A08A')[:3]); g.add_color_stop_rgb(1, *hexc('#B5654A')[:3])
    ctx.set_source(g); circle(ctx, 540, 820, 430); ctx.fill()
    setc(ctx, (1, 0.9, 0.8, 0.25)); circle(ctx, 540, 820, 470); ctx.set_line_width(30); ctx.stroke()
    hic = 0.0; per = 1.1; ph = ((t - t0 - 0.4) % per)
    if t > t0 + 0.4 and ph < 0.25: hic = math.sin(ph/0.25*math.pi)
    fetus(ctx, 560, 840, 1.45, t, hic)
    # tiny ик puffs
    for n in range(4):
        tn = t0 + 0.4 + n*per
        d = t - tn
        if 0 <= d < 0.8:
            a = 1 - d/0.8
            mtext(ctx, 'ик', 760 + 30*d, 560 - 140*d, 64, YELLOW[:3] + (a,))
    pop_card(ctx, 540, 250, 700, 150, t0 + 0.05, t, 'ДО РОЖДЕНИЯ', ORANGE, size1=80)

# --- S9: brain learns to feel the breathing muscle
def s9(ctx, t):
    t0, t1 = SC[8], SC[9]; tm = T('мышцу')
    cam(ctx, 1.0, 540, 960, t, 1)
    sky(ctx, '#2D2A40', '#1A1828')
    tc = T('чувствовать')
    on = smooth((t - tc)/0.4)
    brain(ctx, 540, 520, 0.95, t, look=(0, 1), mood='calm' if on < 0.5 else 'smug')
    # diaphragm strip below
    ctx.save(); ctx.translate(540, 1150); ctx.scale(1.2, 1.2)
    setc(ctx, MUSC); ctx.new_path(); ctx.move_to(-280, 40); ctx.curve_to(-200, -100, 200, -100, 280, 40)
    ctx.line_to(280, 90); ctx.curve_to(200, -50, -200, -50, -280, 90); ctx.close_path(); ctx.fill()
    ctx.restore()
    # signal dots travelling along wire
    setc(ctx, YELLOW[:3] + (0.35 + 0.65*on,)); ctx.set_line_width(10); ctx.set_dash([24, 18], -(t*120) % 42)
    ctx.move_to(540, 760); ctx.curve_to(640, 900, 440, 1000, 540, 1090); ctx.stroke(); ctx.set_dash([])
    if on > 0:
        for k in range(3):
            ph = ((t - tc)*1.0 + k*0.33) % 1
            u = ph
            x = (1-u)**3*540 + 3*(1-u)**2*u*640 + 3*(1-u)*u**2*440 + u**3*540
            y = (1-u)**3*760 + 3*(1-u)**2*u*900 + 3*(1-u)*u**2*1000 + u**3*1090
            setc(ctx, YELLOW[:3] + (on,)); circle(ctx, x, y, 18); ctx.fill()
    pop_card(ctx, 540, 230, 680, 140, t0 + 0.05, t, 'МОЗГ УЧИТСЯ', BLUE, size1=80)
    if t > tm:
        pop_card(ctx, 540, 1340, 700, 140, tm, t, 'МЫШЦА ДЫХАНИЯ', RED, size1=66)

OLD = dict(top=hexc('#4F6A8A'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#D8D8D8'), shirt=hexc('#F2EFE8'), tie=hexc('#7A3B2E'))

# --- S10: record — 68 years
def s10(ctx, t):
    t0, t1 = SC[9], SC[10]; tn = T('шестьдесят')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#3B3350', '#221E30')
    # flying calendar pages
    rng_ = random.Random(5)
    for k in range(9):
        sp = 0.3 + rng_.random()*0.4; ph = ((t - t0)*sp + rng_.random()) % 1
        x = rng_.random()*1080; y = lerp(-100, 1900, ph); r = (t*1.5 + k)*0.8
        ctx.save(); ctx.translate(x, y); ctx.rotate(r)
        setc(ctx, (0.98, 0.97, 0.94, 0.4)); rrect(ctx, -50, -60, 100, 120, 10); ctx.fill()
        setc(ctx, RED[:3] + (0.4,)); rrect(ctx, -50, -60, 100, 28, 8); ctx.fill()
        ctx.restore()
    per = 1.3; ph = (t - t0) % per
    jump = -40*math.sin(ph/0.3*math.pi) if ph < 0.3 else 0
    person(ctx, 540, 1880 + jump, 1.0, OLD, dict(legs=False, la=(20, 30), ra=(20, 30), look=(0, 0), mouth=0.8 if ph < 0.3 else 0.2, brow=0.6))
    for n in range(5):
        d = t - (t0 + n*per)
        if 0 <= d < 0.7:
            mtext(ctx, 'ИК!', 800 + 40*d, 860 - 160*d, 80, YELLOW[:3] + (1 - d/0.7,))
    pop_card(ctx, 540, 230, 560, 140, t0 + 0.05, t, 'РЕКОРД', YELLOW, size1=90, bg=hexc('#222222'))
    if t > tn:
        k = popin(t, tn)
        ctx.save(); ctx.translate(540, 520); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -292, -128, 600, 260, 50); ctx.fill()
        setc(ctx, RED); rrect(ctx, -300, -140, 600, 260, 50); ctx.fill()
        mtext(ctx, '68 ЛЕТ', 0, 50, 150, hexc('#FAF7F0'))
        ctx.restore()

def glass(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0.85, 0.93, 1.0, 0.5)); ctx.move_to(-60, -100); ctx.line_to(60, -100); ctx.line_to(48, 100); ctx.line_to(-48, 100); ctx.close_path(); ctx.fill()
    setc(ctx, BLUE[:3] + (0.9,)); ctx.move_to(-54, -40); ctx.line_to(54, -40); ctx.line_to(48, 100); ctx.line_to(-48, 100); ctx.close_path(); ctx.fill()
    ctx.restore()

# --- S11: outro
def s11(ctx, t):
    t0 = SC[10]; tc = T('Пиши')
    cam(ctx, 1.05, 540, 1000, t, 1)
    room(ctx)
    hands = person(ctx, 520, 1780, 1.05, HERO, dict(legs=False, la=(15, 10), ra=(150, 20), look=(0, 0), smile=0.9))
    glass(ctx, 520 + 200*1.05, 1780 - 769*1.05 + 10, 0.8)
    pop_card(ctx, 540, 260, 640, 150, t0 + 0.05, t, 'А КАК У ТЕБЯ?', RED, size1=78)
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 480); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -372, -88, 760, 160, 50); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -100, 760, 160, 50); ctx.fill()
        ctx.move_to(-220, 55); ctx.line_to(-170, 120); ctx.line_to(-140, 55); ctx.close_path(); ctx.fill()
        mtext(ctx, 'ПИШИ В КОММЕНТЫ', 0, 2, 58, hexc('#222222'))
        ctx.restore()

SC = [0.0, T('Под') - 0.1, T('но', 0) - 0.1, T('Диафрагма', 1) - 0.1, T('Но', 1) - 0.1, T('Поворот') - 0.1,
      T('Головастик') - 0.1, PREV('малыши', 0, 2) - 0.1, T('Учёные') - 0.1, PREV('рекорд') - 0.1, PREV('как') - 0.1]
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
