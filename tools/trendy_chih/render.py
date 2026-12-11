"""Тренды: «Почему от солнца чихают». Фирменный плоский стиль канала."""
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
# ===== «Почему от солнца чихают» — scenes =====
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
KEYS = {'СОЛНЦЕ', 'ЧИХНУЛ?', 'АЛЛЕРГИЯ.', 'ЧЕТВЁРТЫЙ', 'АРИСТОТЕЛЬ', 'НОС.', 'БЭКОН', 'ЗАКРЫТЫМИ', 'ГЛАЗАМИ',
        'ЧИХНУЛ.', 'ГЛАЗА.', 'ПРОВОДА.', 'СВЕТ', 'СИГНАЛ,', 'НЕРВ,', 'НОС,', 'МОЗГ', 'ЧИХАЙ!', 'СМЕШНОЕ.',
        'АЧУ.', 'БУКВЫ', 'НАСЛЕДСТВУ.', 'ПЯТЬДЕСЯТ', 'ПЯТЬДЕСЯТ.', 'СОЛНЦЕ?', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
TOGA = dict(top=hexc('#EDE6D6'), pants=hexc('#D9CFBA'), shoes=hexc('#7A5A3A'), hair=hexc('#9A968E'))
BACON = dict(top=hexc('#2B2733'), pants=hexc('#221F28'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
MOM = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
KID = dict(top=hexc('#F4BE3C'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
GUY2 = dict(top=hexc('#5E7F9C'), pants=hexc('#2E3445'), shoes=hexc('#151515'))
GUY3 = dict(top=hexc('#8A5A8C'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))

def popin(t, t0): return back_out((t - t0)/0.3) if t >= t0 else 0.0
def head_c(x, y, s): return x, y - 680*s

def closed_eyes(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    for ex in (-46, 46):
        setc(ctx, SKIN); ellipse(ctx, hx + ex*s, hy + 8*s, 39*s, 43*s); ctx.fill()
        setc(ctx, HAIR); ctx.set_line_width(9*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.arc(hx + ex*s, hy + 2*s, 26*s, 0.15*math.pi, 0.85*math.pi); ctx.stroke()

def sneeze_face(ctx, x, y, s, k=1.0):
    """closed eyes + wide mouth + spray (k 0..1)"""
    closed_eyes(ctx, x, y, s)
    hx, hy = head_c(x, y, s)
    setc(ctx, SKIN); ellipse(ctx, hx, hy + 72*s, 40*s, 26*s); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 78*s, (24 + 14*k)*s, (8 + 30*k)*s); ctx.fill()
    if k > 0.3:
        rr = random.Random(3)
        for i in range(14):
            a = rr.uniform(-0.9, 0.9) + math.pi/2*0; d = (80 + rr.uniform(0, 260))*k
            ang = rr.uniform(-1.0, 1.0)
            px = hx + math.sin(ang)*d*s; py = hy + 90*s + math.cos(ang)*d*0.5*s + 20*s
            setc(ctx, (0.75, 0.88, 0.97, 0.75*k)); circle(ctx, px, py, rr.uniform(5, 13)*s); ctx.fill()

def beard(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    setc(ctx, GREY)
    ctx.new_path(); ctx.move_to(hx - 118*s, hy + 20*s)
    ctx.curve_to(hx - 120*s, hy + 190*s, hx + 120*s, hy + 190*s, hx + 118*s, hy + 20*s)
    ctx.curve_to(hx + 70*s, hy + 60*s, hx - 70*s, hy + 60*s, hx - 118*s, hy + 20*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9A968E')); ellipse(ctx, hx - 32*s, hy + 62*s, 40*s, 14*s); ctx.fill(); ellipse(ctx, hx + 32*s, hy + 62*s, 40*s, 14*s); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 88*s, 16*s, 6*s); ctx.fill()

def ruff(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    cy = hy + 132*s
    setc(ctx, WHITE)
    for k in range(-5, 6):
        circle(ctx, hx + k*22*s, cy + abs(k)*2*s, 22*s); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ctx.new_path(); ctx.arc(hx, hy - 60*s, 135*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, hx - 100*s, hy - 260*s, 200*s, 200*s, 20*s); ctx.fill()
    rrect(ctx, hx - 175*s, hy - 80*s, 350*s, 34*s, 14*s); ctx.fill()

def sun(ctx, x, y, r, t, glow=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r*3.2)
    g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.55*glow); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
    ctx.set_source(g); circle(ctx, x, y, r*3.2); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(t*0.4)
    setc(ctx, hexc('#F7D774'))
    for i in range(12):
        ctx.save(); ctx.rotate(i*math.pi/6); rrect(ctx, r*1.18, -10, r*0.45, 20, 10); ctx.fill(); ctx.restore()
    ctx.restore()
    setc(ctx, YELLOW); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#F7D774')); circle(ctx, x - r*0.25, y - r*0.25, r*0.55); ctx.fill()

def sunny(ctx, t):
    sky(ctx, '#F2B65A', '#E07B45', 0, 1500)
    setc(ctx, hexc('#6B4A3A')); ctx.rectangle(-900, 1350, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#5A3D30')); ctx.rectangle(-900, 1350, 2900, 30); ctx.fill()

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

def heat(ctx, x, y, t, a=1.0):
    setc(ctx, (1, 0.55, 0.3, 0.8*a)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        ctx.new_path()
        for i in range(20):
            yy = y - i*6; xx = x + k*40 + math.sin(i*0.6 - t*8)*10
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        ctx.stroke()

# --- S1: step into the sun -> sneeze
def s1(ctx, t):
    t1 = SC[1]; tc = T('чихнул?')
    cam(ctx, lerp(1.0, 1.08, smooth(t/t1)), 540, 1000, t, 2 + 16*max(0, 1 - abs(t - tc - 0.1)/0.25))
    sunny(ctx, t)
    sun(ctx, 830, 330, 110, t)
    # door on the left
    setc(ctx, hexc('#8A5A3A')); rrect(ctx, -60, 520, 300, 860, 20); ctx.fill()
    setc(ctx, hexc('#3A2A20')); rrect(ctx, -30, 560, 240, 820, 12); ctx.fill()
    x = lerp(150, 480, smooth((t - 0.1)/0.9))
    bow = -0.12 if tc - 0.35 <= t < tc else (0.18 if tc <= t < tc + 0.5 else 0)
    person(ctx, x, 1760, 1.05, HERO, dict(legs=False, look=(0.6, -0.6), lid=0.6 if t > 0.7 else 0,
                                          la=(20, 25), ra=(20, 25), brow=0.6 if t > 0.7 else 0))
    if bow == 0 and t > 0.7 and t < tc - 0.35:
        pass
    if tc <= t < tc + 0.7:
        sneeze_face(ctx, x, 1760, 1.05, smooth((t - tc)/0.15))
    burst(ctx, 760, 760, 0.95, tc, t, 'АПЧХИ!', dur=1.1)
    ta = T('аллергия.')
    if t > ta:
        pop_card(ctx, 540, 200, 760, 150, ta, t, 'ЭТО НЕ АЛЛЕРГИЯ', RED, size1=66)

# --- S2: 1 in 4 people
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]; tk = T('четвёртый')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 540, 260, 90, t)
    outs = [GUY2, MOM, HERO, GUY3]
    for i, o in enumerate(outs):
        x = 150 + i*260
        k = popin(t, t0 + 0.08*i)
        if k <= 0: continue
        sneezy = (i == 2)
        ctx.save(); ctx.translate(x, 1420); ctx.scale(1, k); ctx.translate(-x, -1420)
        if sneezy and t > tk:
            g = cairo.RadialGradient(x, 1050, 0, x, 1050, 260); g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.55); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
            ctx.set_source(g); circle(ctx, x, 1050, 260); ctx.fill()
        person(ctx, x, 1420, 0.5, o, dict(look=(0, -0.5), smile=0.6 if not sneezy else 0))
        if sneezy and t > tk:
            sneeze_face(ctx, x, 1420, 0.5, 1.0)
        ctx.restore()
    if t > tk:
        pop_card(ctx, 540, 560, 560, 200, tk, t, '1 ИЗ 4', RED, size1=120)

# --- S3: Aristotle thinks the sun warms the nose
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]; tn = T('нос.')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#F2C46A', '#D9874A', 0, 1500)
    setc(ctx, hexc('#C9A77A')); ctx.rectangle(-900, 1350, 2900, 1200); ctx.fill()
    # columns
    for cx in (80, 1000):
        setc(ctx, hexc('#EDE3CF')); rrect(ctx, cx - 60, 500, 120, 860, 10); ctx.fill()
        setc(ctx, hexc('#D6C9AE'))
        for k in (-30, 0, 30): ctx.rectangle(cx + k - 6, 520, 12, 820); ctx.fill()
        setc(ctx, hexc('#EDE3CF')); rrect(ctx, cx - 90, 470, 180, 50, 8); ctx.fill(); rrect(ctx, cx - 90, 1330, 180, 40, 8); ctx.fill()
    sun(ctx, 860, 300, 90, t)
    person(ctx, 470, 1800, 1.0, TOGA, dict(legs=False, look=(0.6, -0.7), la=(20, 30), ra=(150, 130)))
    # toga sash
    setc(ctx, hexc('#D9CFBA')); ctx.new_path(); ctx.move_to(470 - 120, 1800 - 260 - 300 + 40); ctx.line_to(470 - 60, 1800 - 260 - 300)
    ctx.line_to(470 + 120, 1800 - 260 + 20); ctx.line_to(470 + 40, 1800 - 260 + 20); ctx.close_path(); ctx.fill()
    beard(ctx, 470, 1800, 1.0)
    pop_card(ctx, 540, 200, 640, 140, t0 + 0.1, t, 'АРИСТОТЕЛЬ', hexc('#B5654A'), size1=76)
    tb = T('решил,')
    if t > tb:
        k = popin(t, tb)
        ctx.save(); ctx.translate(790, 760); ctx.scale(k, k)
        setc(ctx, WHITE)
        for dx, dy, r in ((-40, 50, 120), (60, 30, 130), (10, -50, 120), (-90, -20, 90), (120, -40, 90)): circle(ctx, dx, dy, r); ctx.fill()
        circle(ctx, -170, 230, 28); ctx.fill(); circle(ctx, -215, 290, 16); ctx.fill()
        # nose + heat
        setc(ctx, SKIN); ellipse(ctx, 10, 40, 60, 75); ctx.fill()
        setc(ctx, hexc('#C98C6A')); ellipse(ctx, -14, 90, 12, 9); ctx.fill(); ellipse(ctx, 34, 90, 12, 9); ctx.fill()
        heat(ctx, 10, -30, t, smooth((t - tn + 0.6)/0.3))
        ctx.restore()
    if t > tn:
        pop_card(ctx, 540, 1250, 620, 130, tn, t, 'ГРЕЕТ НОС?', RED, size1=70)

# --- S4: Bacon walks into sun with eyes closed — no sneeze
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]; tw = T('вышел', 1); tz = T('закрытыми'); tn = T('чихнул.')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 860, 320, 95, t)
    x = lerp(250, 520, smooth((t - tw)/1.2))
    person(ctx, x, 1780, 1.0, BACON, dict(legs=False, look=(0.5, -0.3), la=(20, 25), ra=(20, 25), smile=0.5 if t > tn else 0))
    ruff(ctx, x, 1780, 1.0)
    if t > tz - 0.2:
        closed_eyes(ctx, x, 1780, 1.0)
    pop_card(ctx, 540, 200, 720, 190, t0 + 0.1, t, 'ФРЭНСИС БЭКОН', hexc('#B5654A'), '1600-е', hexc('#555555'), size1=66, size2=52)
    if t > tn:
        pop_card(ctx, 790, 760, 470, 150, tn, t, 'НЕ ЧИХНУЛ!', hexc('#2F7A4A'), size1=66)

# --- S5: it's the eyes
def eye_big(ctx, x, y, s, t, look=(0, 0), pupil=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, SKIN); ellipse(ctx, 0, 0, 330, 210); ctx.fill()
    setc(ctx, WHITE); ellipse(ctx, 0, 0, 280, 170); ctx.fill()
    setc(ctx, hexc('#6B8F5A')); circle(ctx, look[0]*60, look[1]*40, 120); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, look[0]*60, look[1]*40, 60*pupil); ctx.fill()
    setc(ctx, (1, 1, 1, 0.9)); circle(ctx, look[0]*60 + 35, look[1]*40 - 40, 24); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, 130, 330, 1.18*math.pi, 1.82*math.pi); ctx.stroke()
    ctx.restore()

def s5(ctx, t):
    t0, t1 = SC[4], SC[5]; tg = T('глаза.')
    cam(ctx, lerp(1.0, 1.1, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#3B3350', '#221E30')
    for i in range(10):
        a = i*math.pi/5 + t*0.6
        setc(ctx, (0.96, 0.75, 0.24, 0.25)); ctx.new_path(); ctx.move_to(540, 880)
        ctx.arc(540, 880, 1200, a, a + 0.25); ctx.close_path(); ctx.fill()
    eye_big(ctx, 540, 880, 1.1, t, pupil=lerp(1.0, 0.45, smooth((t - t0)/0.5)))
    if t > tg - 0.1:
        pop_card(ctx, 540, 260, 820, 160, tg - 0.1, t, 'ВИНОВАТЫ ГЛАЗА!', RED, size1=74)

# --- S6: tangled wires
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]; tp = T('провода.')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#2D2A40', '#1A1828')
    for col, ph in ((YELLOW, 0.0), (BLUE, 2.0)):
        setc(ctx, col); ctx.set_line_width(36); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path()
        for i in range(80):
            u = i/79; xx = lerp(-60, 1140, u)
            yy = 880 + math.sin(u*9 + ph)*170*math.sin(u*math.pi) + (60 if ph else -60)*(1 - math.sin(u*math.pi))
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        ctx.stroke()
    # sparks where they cross
    if t > tp - 0.3:
        for k, (sx, sy) in enumerate(((330, 870), (540, 880), (760, 890))):
            ph = (t*3 + k*0.3) % 1
            setc(ctx, (1, 1, 0.8, 1 - ph)); ctx.set_line_width(8)
            for j in range(6):
                a = j*math.pi/3 + k
                ctx.move_to(sx + math.cos(a)*30, sy + math.sin(a)*30); ctx.line_to(sx + math.cos(a)*(50 + 60*ph), sy + math.sin(a)*(50 + 60*ph)); ctx.stroke()
    pop_card(ctx, 540, 300, 700, 140, t0 + 0.1, t, 'ПРОВОДА ПЕРЕПУТАЛИСЬ', hexc('#B5654A'), size1=60)

# --- S7: head cutaway, eye signal hops onto the nose nerve
EYE_P = [(760, 760), (650, 730), (560, 700), (450, 640)]
NOSE_P = [(850, 960), (720, 900), (600, 800), (470, 680)]
def along(pts, u):
    u = clamp(u); n = len(pts) - 1; f = u*n; i = min(int(f), n - 1); r = f - i
    return lerp(pts[i][0], pts[i+1][0], r), lerp(pts[i][1], pts[i+1][1], r)
def polyline(ctx, pts, col, w):
    setc(ctx, col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def s7(ctx, t):
    t0, t1 = SC[6], SC[7]
    ts = T('шлёт'); tn = T('соседний'); tm = T('мозг'); tc = T('чихай!')
    cam(ctx, lerp(1.0, 1.04, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1 + 16*max(0, 1 - abs(t - tc - 0.1)/0.25))
    sky(ctx, '#3B3350', '#221E30')
    sun(ctx, 1020, 300, 70, t, 0.8)
    # light beam to the eye
    tl = T('свет')
    if t > tl - 0.3:
        a = smooth((t - tl + 0.3)/0.3)
        setc(ctx, (1, 0.9, 0.5, 0.35*a)); ctx.move_to(1000, 300); ctx.line_to(790, 730); ctx.line_to(790, 800); ctx.line_to(1040, 330); ctx.close_path(); ctx.fill()
    # head profile facing right
    setc(ctx, SKIN); circle(ctx, 500, 720, 380); ctx.fill()
    rrect(ctx, 330, 980, 300, 420, 80); ctx.fill()
    ctx.new_path(); ctx.move_to(840, 800); ctx.curve_to(930, 900, 960, 960, 900, 1000); ctx.line_to(820, 1010); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C98C6A')); ellipse(ctx, 870, 990, 18, 10); ctx.fill()
    setc(ctx, HAIR); ctx.new_path(); ctx.arc(500, 720, 385, math.pi*1.02, math.pi*1.75); ctx.line_to(500, 560); ctx.close_path(); ctx.fill()
    setc(ctx, SKIN); circle(ctx, 300, 760, 50); ctx.fill()
    # brain
    mood = 'shock' if t > tm else 'calm'
    brain(ctx, 420, 620, 0.62, t, look=(0.5, 0), mood=mood, cereb=0)
    # eye
    setc(ctx, WHITE); circle(ctx, 770, 760, 48); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 795, 760, 20 if t < tl else 12); ctx.fill()
    # nerves
    polyline(ctx, EYE_P, YELLOW, 18)
    polyline(ctx, NOSE_P, BLUE, 18)
    # signal pulse
    def dot(p, col):
        g = cairo.RadialGradient(p[0], p[1], 0, p[0], p[1], 60); g.add_color_stop_rgba(0, 1, 1, 1, 0.9); g.add_color_stop_rgba(1, *col[:3], 0)
        ctx.set_source(g); circle(ctx, p[0], p[1], 60); ctx.fill()
        setc(ctx, (1, 1, 1, 1)); circle(ctx, p[0], p[1], 16); ctx.fill()
    if ts <= t < tn:
        dot(along(EYE_P, (t - ts)/(tn - ts)*0.4), YELLOW)
    elif tn <= t < tm + 0.3:
        u = (t - tn)/(tm + 0.3 - tn)
        if u < 0.15:
            a = along(EYE_P, 0.4); b = along(NOSE_P, 0.55); dot((lerp(a[0], b[0], u/0.15), lerp(a[1], b[1], u/0.15)), BLUE)
        else:
            dot(along(NOSE_P, lerp(0.55, 1.0, (u - 0.15)/0.85)), BLUE)
    tl2 = T('нос,')
    if t > tn:
        pop_card(ctx, 300, 1180, 380, 110, tn, t, 'НЕРВ НОСА', BLUE, size1=54)
    pop_card(ctx, 760, 1180, 360, 110, t0 + 0.4, t, 'НЕРВ ГЛАЗА', hexc('#C9962A'), size1=50)
    burst(ctx, 760, 330, 0.9, tc, t, 'ЧИХАЙ!', col=RED, dur=1.0)

# --- S8: "achoo" in English
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]; ta = T('По-английски'); tz = T('ачу.', 0)
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1 + 10*max(0, 1 - abs(t - tz - 0.1)/0.25))
    sunny(ctx, t); sun(ctx, 860, 330, 90, t)
    pop_card(ctx, 540, 220, 740, 150, t0 + 0.05, t, 'САМОЕ СМЕШНОЕ', RED, size1=70)
    if t > ta - 0.1:
        person(ctx, 420, 1800, 1.0, GUY2, dict(legs=False, look=(0.5, -0.5), la=(20, 25), ra=(20, 25), lid=0.5))
        if t > tz:
            sneeze_face(ctx, 420, 1800, 1.0, smooth((t - tz)/0.15))
        if t > ta:
            pop_card(ctx, 760, 640, 520, 130, ta, t, 'ПО-АНГЛИЙСКИ', hexc('#555555'), size1=56)
        burst(ctx, 780, 880, 0.95, tz, t, 'ACHOO!', dur=2.0)

# --- S9: the long name -> ACHOO
LINES = [('A', 'UTOSOMAL DOMINANT'), ('C', 'OMPELLING'), ('H', 'ELIO-'), ('O', 'PHTHALMIC'), ('O', 'UTBURST')]
def s9(ctx, t):
    t0, t1 = SC[8], SC[9]; tn = T('название'); tb = T('буквы'); ta = T('ачу.', 1)
    cam(ctx, 1.0, 540, 960, t, 0)
    sky(ctx, '#3B3350', '#221E30')
    setc(ctx, WHITE); rrect(ctx, 70, 330, 940, 900, 40); ctx.fill()
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    fl = smooth((t - ta + 0.5)/0.5)   # letters fly into a word
    for i, (L, rest) in enumerate(LINES):
        ti = tn - 0.6 + i*0.18
        if t < ti: continue
        k = popin(t, ti)
        y = 470 + i*160
        hl = smooth((t - tb - i*0.12)/0.2)
        # rest of word fades when letters fly
        size = 80
        ctx.set_font_size(size); lw = ctx.text_extents(L).x_advance
        rs = _fit(rest, 64, 760)
        ctx.save(); ctx.translate(130, y); ctx.scale(k, k)
        mtext(ctx, rest, lw + 4, 0, rs, hexc('#333333')[:3] + (1 - fl,), center=False)
        ctx.restore()
        # first letter
        lx0, ly0 = 130, y
        lx1, ly1 = 540 - 2.5*140 + i*140 + 20, 900
        lx = lerp(lx0, lx1, fl); ly = lerp(ly0, ly1, fl)
        sc = lerp(1.0 + 0.25*hl, 2.0, fl)
        col = tuple(lerp(a, b, hl) for a, b in zip(hexc('#333333'), RED))
        ctx.save(); ctx.translate(lx, ly); ctx.scale(k*sc, k*sc)
        mtext(ctx, L, 0, 0, size, col, center=False)
        ctx.restore()
    if t > ta + 0.1:
        mtext(ctx, '= АПЧХИ!', 540, 1120, 80, hexc('#2F7A4A')[:3] + (smooth((t - ta - 0.1)/0.3),))
    pop_card(ctx, 540, 200, 760, 140, t0 + 0.05, t, 'НАУЧНОЕ НАЗВАНИЕ', hexc('#B5654A'), size1=64)

# --- S10: inherited 50/50
def s10(ctx, t):
    t0, t1 = SC[9], SC[10]; tm = T('мама'); tp = T('пятьдесят', 0); tc = T('чихают')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 540, 280, 85, t)
    person(ctx, 330, 1700, 0.85, MOM, dict(look=(0.5, -0.5), smile=0.4, la=(20, 25), ra=(40, 40)))
    if tc <= t < tc + 0.8: sneeze_face(ctx, 330, 1700, 0.85, smooth((t - tc)/0.15))
    person(ctx, 720, 1700, 0.55, KID, dict(look=(-0.5, -0.6), smile=0.6))
    pop_card(ctx, 540, 560, 700, 140, t0 + 0.1, t, 'ПО НАСЛЕДСТВУ', hexc('#B5654A'), size1=66)
    if t > tp:
        pop_card(ctx, 760, 820, 400, 180, tp, t, '50/50', RED, size1=120)

# --- S11: question + sunglasses
def s11(ctx, t):
    t0 = SC[10]; tq = T('пиши')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(DUR - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 860, 300, 95, t)
    person(ctx, 540, 1780, 1.0, HERO, dict(legs=False, look=(0.3, -0.3), smile=0.7, la=(20, 25), ra=(150, 140)))
    pop_card(ctx, 540, 220, 820, 210, t0 + 0.05, t, 'А ТЫ ЧИХАЕШЬ', RED, 'НА СОЛНЦЕ?', hexc('#333333'), size1=70, size2=70)
    if t > tq:
        k = popin(t, tq)
        ctx.save(); ctx.translate(800, 760); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -170, -100, 340, 180, 40); ctx.fill()
        ctx.move_to(-80, 70); ctx.line_to(-120, 140); ctx.line_to(-20, 70); ctx.close_path(); ctx.fill()
        for dx in (-80, 0, 80): setc(ctx, RED); circle(ctx, dx, -10, 20); ctx.fill()
        ctx.restore()

SC = [0.0, T('Так') - 0.1, T('Ещё') - 0.1, T('Почти') - 0.1, T('Значит,') - 0.1, T('Учёные', 0) - 0.1, T('Глаз') - 0.1,
      T('А', 1) - 0.1, T('И', 4) - 0.1, T('И', 5) - 0.1, PREV('ты') - 0.1]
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
