"""Тренды: «Почему мороженое бьёт в лоб» (brain freeze). Фирменный плоский стиль канала."""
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

# ===== «Почему мороженое бьёт в лоб» — scenes =====
DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'МОРОЖЕНОЕ', 'ЛОБ', 'БОЛЬ.', 'РТУ!', 'НЁБУ.', 'СЖИМАЮТСЯ,', 'РАСШИРЯЮТСЯ.', 'НЕРВ', 'ЛИЦА', 'АДРЕС', 'ЛОБ.',
        'ПОВОРОТ:', 'НЕ', 'ЧУВСТВУЕТ.', 'ГАРВАРДЕ', 'ТРУБОЧКУ', 'АРТЕРИЯ', 'РАСШИРЯЛАСЬ.', 'СУЗИЛАСЬ', 'ПРОШЛА.',
        'ГРЕЕТ', 'СЕБЯ.', 'СПАСЕНИЕ:', 'ЯЗЫК', 'МОРОЗИТ?', 'ПИШИ!'}

BLUE = hexc('#5FA8D3'); BLUE_L = hexc('#9ED3F0'); ORANGE = hexc('#E8833A')
CAV = hexc('#5a1a1a'); TONGUE = hexc('#C8505A')
MUSC = hexc('#C9473F'); BLOOD = hexc('#7A1F24')

def bolt(ctx, x, y, s, col=RED, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, col)
    ctx.move_to(-10, -60); ctx.line_to(25, -60); ctx.line_to(5, -10); ctx.line_to(30, -10); ctx.line_to(-20, 65)
    ctx.line_to(-5, 10); ctx.line_to(-30, 10); ctx.close_path(); ctx.fill()
    ctx.restore()

def icecream(ctx, x, y, s, bite=0.0):
    """cone tip at bottom (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#D9A35E')); ctx.move_to(0, 0); ctx.line_to(-55, -150); ctx.line_to(55, -150); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B8823F')); ctx.set_line_width(6)
    for k in (-1, 0, 1):
        ctx.move_to(-45 + k*30, -150); ctx.line_to(-10 + k*30 + 30, -40); ctx.stroke()
    setc(ctx, PINKL); circle(ctx, 0, -195, 72); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, -5, -270, 56); ctx.fill()
    if bite > 0:
        setc(ctx, hexc('#3B3350')); circle(ctx, 50, -290, 30*bite); ctx.fill()
    setc(ctx, (1, 1, 1, 0.6)); circle(ctx, -25, -290, 14); ctx.fill()
    ctx.restore()

def snowflake(ctx, x, y, r, col=BLUE_L, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    setc(ctx, col); ctx.set_line_width(r*0.18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(6):
        a = k*math.pi/3; ctx.move_to(0, 0); ctx.line_to(math.cos(a)*r, math.sin(a)*r); ctx.stroke()
        bx, by = math.cos(a)*r*0.6, math.sin(a)*r*0.6
        for d in (-0.6, 0.6):
            ctx.move_to(bx, by); ctx.line_to(bx + math.cos(a + d)*r*0.3, by + math.sin(a + d)*r*0.3); ctx.stroke()
    ctx.restore()

def profile(ctx, cx, cy, s, t, tongue=0.0, cold=0.0, warm=0.0, nerve=None, nerve_on=0.0, pain=0.0, mood='calm', scoop=0.0):
    """side view head facing right, cut-away mouth, brain inside"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    setc(ctx, SKIN); rrect(ctx, -120, 250, 220, 330, 60); ctx.fill()
    setc(ctx, HERO['hair']); ellipse(ctx, -40, -70, 345, 320); ctx.fill()
    setc(ctx, SKIN); ellipse(ctx, 20, 30, 320, 335); ctx.fill()
    ctx.move_to(300, -80); ctx.curve_to(400, 20, 390, 50, 320, 60); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#D79C78')); ellipse(ctx, -120, 40, 48, 70); ctx.fill()
    # skull window with brain
    setc(ctx, hexc('#F3D6C2')); ellipse(ctx, -20, -130, 215, 150); ctx.fill()
    brain(ctx, -20, -140, 0.5, t, look=(0.6, 0.3), mood=mood)
    # eye
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 230, -40, 30, 36); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 244, -36, 9); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(205, -92 - pain*10); ctx.line_to(258, -86 + pain*6); ctx.stroke()
    # mouth cavity
    ctx.save(); ellipse(ctx, 200, 190, 150, 85); ctx.clip()
    setc(ctx, CAV); ctx.paint()
    setc(ctx, TONGUE); ellipse(ctx, 170, 250 - 95*tongue, 150, 55); ctx.fill()
    if scoop > 0:
        setc(ctx, PINKL); circle(ctx, 250, 175, 46*scoop); ctx.fill()
        setc(ctx, hexc('#FAF6EE')); circle(ctx, 235, 160, 22*scoop); ctx.fill()
    ctx.restore()
    # palate (upper edge)
    pc = tuple(lerp(a, b, cold) for a, b in zip(PINK2[:3], BLUE[:3]))
    pc = tuple(lerp(a, b, warm) for a, b in zip(pc, ORANGE[:3]))
    setc(ctx, pc); ctx.set_line_width(26)
    ctx.save(); ctx.translate(200, 190); ctx.scale(150, 85); ctx.new_path(); ctx.arc(0, 0, 1, math.pi*1.08, math.pi*1.92); ctx.restore(); ctx.stroke()
    if cold > 0:
        for k in range(3):
            ph = ((t*1.2 + k/3) % 1)
            setc(ctx, BLUE_L[:3] + ((1 - ph)*cold,)); ctx.set_line_width(8)
            ctx.save(); ctx.translate(200, 110); ctx.scale(1, 0.55); ctx.new_path(); ctx.arc(0, 0, 40 + 120*ph, math.pi*1.1, math.pi*1.9); ctx.restore(); ctx.stroke()
    if warm > 0:
        g = cairo.RadialGradient(200, 120, 0, 200, 120, 170)
        g.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.55*warm); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
        ctx.set_source(g); circle(ctx, 200, 120, 170); ctx.fill()
    # nerve palate -> brain
    if nerve_on > 0:
        P = [(150, 115), (80, 60), (-40, 40), (-40, -40)]
        setc(ctx, YELLOW[:3] + (nerve_on,)); ctx.set_line_width(14); ctx.move_to(*P[0]); ctx.curve_to(*P[1], *P[2], *P[3]); ctx.stroke()
        if nerve is not None and 0 <= nerve <= 1:
            u = nerve; v = 1 - u
            px = v**3*P[0][0] + 3*v*v*u*P[1][0] + 3*v*u*u*P[2][0] + u**3*P[3][0]
            py = v**3*P[0][1] + 3*v*v*u*P[1][1] + 3*v*u*u*P[2][1] + u**3*P[3][1]
            g = cairo.RadialGradient(px, py, 0, px, py, 60); g.add_color_stop_rgba(0, 1, 1, 0.8, 1); g.add_color_stop_rgba(1, 1, 0.9, 0.3, 0)
            ctx.set_source(g); circle(ctx, px, py, 60); ctx.fill()
    if pain > 0:
        for k, (bx, by, r) in enumerate(((250, -230, -0.3), (330, -170, 0.2), (170, -275, -0.6))):
            sc = pain*(0.9 + 0.15*math.sin(t*30 + k))
            bolt(ctx, bx, by, 0.9*sc, RED, r)
    ctx.restore()

def vessel(ctx, t, w, y=900, cold=0.0):
    """horizontal blood vessel, w = width factor"""
    hh = 120*w
    setc(ctx, MUSC); rrect(ctx, -200, y - hh - 34, 1480, 2*hh + 68, 40); ctx.fill()
    setc(ctx, BLOOD); ctx.rectangle(-200, y - hh, 1480, 2*hh); ctx.fill()
    ctx.save(); ctx.rectangle(-200, y - hh, 1480, 2*hh); ctx.clip()
    rnd = random.Random(5)
    for k in range(26):
        lane = rnd.uniform(-0.8, 0.8); sp = rnd.uniform(160, 260)
        x = (rnd.uniform(0, 1400) + t*sp) % 1400 - 150
        setc(ctx, hexc('#E0524A')); ellipse(ctx, x, y + lane*hh, 42, 26); ctx.fill()
        setc(ctx, hexc('#B83A35')); ellipse(ctx, x, y + lane*hh, 18, 9); ctx.fill()
    ctx.restore()
    if cold > 0:
        for k in range(7):
            snowflake(ctx, 90 + k*150, y - hh - 120 + 40*math.sin(t*2 + k), 34, BLUE_L[:3] + (cold,), t*0.8 + k)

def arrows_in(ctx, y, hh, a, inward=True):
    setc(ctx, YELLOW[:3] + (a,))
    for x in (260, 540, 820):
        for sgn in (-1, 1):
            yy = y + sgn*(hh + 120)
            d = -sgn if inward else sgn
            ctx.save(); ctx.translate(x, yy); ctx.scale(1, d)
            ctx.move_to(-30, -30); ctx.line_to(30, -30); ctx.line_to(30, 0); ctx.line_to(55, 0); ctx.line_to(0, 50); ctx.line_to(-55, 0); ctx.line_to(-30, 0)
            ctx.close_path(); ctx.fill(); ctx.restore()

def envelope(ctx, x, y, s, label='БОЛЬ'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -110, -70, 220, 140, 14); ctx.fill()
    setc(ctx, hexc('#D8D2C4')); ctx.set_line_width(8); ctx.move_to(-105, -62); ctx.line_to(0, 10); ctx.line_to(105, -62); ctx.stroke()
    mtext(ctx, label, 0, 55, 38, RED)
    ctx.restore()

def face_icon(ctx, x, y, s, t, pain=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, SKIN); circle(ctx, 0, 0, 120); ctx.fill()
    setc(ctx, HERO['hair']); ctx.new_path(); ctx.arc(0, -10, 124, math.pi*1.05, math.pi*1.95); ctx.close_path(); ctx.fill()
    for ex in (-42, 42):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, 20, 26, 30 - 20*pain); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex, 20, 8); ctx.fill()
    setc(ctx, CAV); ellipse(ctx, 0, 78, 22, 6 + 14*pain); ctx.fill()
    if pain > 0:
        for k, bx in enumerate((-50, 10, 65)):
            bolt(ctx, bx, -60 + 6*math.sin(t*30 + k), 0.6*pain, RED, -0.3 + 0.3*k)
    ctx.restore()

# --- S1: hook — ice cream, sudden forehead pain
def s1(ctx, t):
    t1 = SC[1]; tb = T('боль'); tl = T('лоб')
    cam(ctx, lerp(1.0, 1.15, smooth(t/t1)), 540, 1050, t, 1.5 + 10*smooth((t - tl)/0.3))
    room(ctx)
    pain = smooth((t - tl)/0.3)
    bite = smooth((t - 0.6)/0.4)
    person(ctx, 520, 1780, 1.05, HERO, dict(legs=False, la=(15, 10), ra=(150, 20), look=(0.3, -0.2),
                                           brow=pain, mouth=0.2 + 0.6*pain, smile=0 if pain > 0 else 0.6, blink=pain > 0.5))
    # hand (from person geometry): x+200s, y-769s
    icecream(ctx, 520 + 200*1.05, 1780 - 769*1.05 + 30, 0.75, bite)
    if pain > 0:
        for k, (bx, by, r) in enumerate(((440, 860, -0.4), (540, 820, 0.0), (640, 860, 0.4))):
            bolt(ctx, bx, by + 5*math.sin(t*30 + k), 0.9*pain, RED, r)
    pop_card(ctx, 540, 300, 760, 150, 0.15, t, 'МОРОЖЕНОЕ!', hexc('#C96A80'), size1=76) if t < tl else None
    if t >= tl:
        pop_card(ctx, 540, 320, 600, 160, tl, t, 'АЙ! ЛОБ!', RED, size1=90)

# --- S2: cold hits the palate
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]; tl = T('Ледяное'); tn = T('нёбу')
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#2E2A44', '#1E1B2E')
    cold = smooth((t - tl)/0.6)
    profile(ctx, 520, 880, 1.12, t, cold=cold, scoop=smooth((t - t0)/0.4), pain=0.0, mood='calm')
    pop_card(ctx, 540, 250, 800, 150, t0 + 0.05, t, 'ХОЛОД — ВО РТУ', hexc('#2F5AA8'), size1=62)
    if t > tn:
        k = back_out((t - tn)/0.35)
        ctx.save(); ctx.translate(800, 1290); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -142, -48, 300, 110, 36); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -150, -60, 300, 110, 36); ctx.fill()
        mtext(ctx, 'НЁБО', 0, 18, 64, hexc('#2F5AA8'))
        ctx.restore()
        setc(ctx, hexc('#FAF7F0')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(780, 1230); ctx.line_to(760, 1130); ctx.stroke()

# --- S3: vessels squeeze, then widen
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]; ts = T('сжимаются'); tr = T('расширяются')
    cam(ctx, 1.0, 540, 960, t, 1)
    sky(ctx, '#3B2232', '#221520')
    sq = smooth((t - ts)/0.5); ex = smooth((t - tr)/0.5)
    w = 1.0 - 0.55*sq + 0.95*ex
    vessel(ctx, t, w, 900, cold=1 - min(1, ex*3))
    if ts < t < tr: arrows_in(ctx, 900, 120*w, sq, inward=True)
    if t > tr: arrows_in(ctx, 900, 120*w, min(1, ex*1.5), inward=False)
    pop_card(ctx, 540, 250, 520, 150, t0 + 0.05, t, 'СОСУДЫ', RED, size1=86) if t < ts else None
    if ts <= t < tr: pop_card(ctx, 540, 250, 620, 150, ts, t, 'СЖАЛИСЬ…', hexc('#2F5AA8'), size1=86)
    if t >= tr: pop_card(ctx, 540, 250, 820, 150, tr, t, 'РАСШИРИЛИСЬ!', RED, size1=70)

# --- S4: facial nerve alarm, brain mixes up the address
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]; tp = T('путает'); tsh = T('шлёт'); tlo = T('лоб', 1)
    cam(ctx, 1.0, 540, 960, t, 1)
    sky(ctx, '#2E2A44', '#1E1B2E')
    # nerve from bottom-left to brain
    on = smooth((t - t0)/0.3)
    setc(ctx, YELLOW[:3] + (on,)); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-40, 1400); ctx.curve_to(200, 1300, 300, 1150, 470, 1010); ctx.stroke()
    u = ((t - t0)*1.2) % 1
    if t < tp:
        v = 1 - u
        px = v**3*-40 + 3*v*v*u*200 + 3*v*u*u*300 + u**3*470; py = v**3*1400 + 3*v*v*u*1300 + 3*v*u*u*1150 + u**3*1010
        g = cairo.RadialGradient(px, py, 0, px, py, 70); g.add_color_stop_rgba(0, 1, 1, 0.8, 1); g.add_color_stop_rgba(1, 1, 0.9, 0.3, 0)
        ctx.set_source(g); circle(ctx, px, py, 70); ctx.fill()
    mood = 'shock' if t < tp else 'calm'
    brain(ctx, 520, 820, 1.05, t, look=(-0.6, 0.6) if t < tp else (0.7, -0.5), mood=mood)
    if tp <= t:
        k = back_out((t - tp)/0.3)
        ctx.save(); ctx.translate(250, 560); ctx.scale(k, k); mtext(ctx, '?', 0, 40, 170, YELLOW); ctx.restore()
    fi = smooth((t - tsh + 0.4)/0.4)
    if fi > 0:
        face_icon(ctx, 860, 520, 0.9*fi, t, pain=smooth((t - tlo)/0.25))
    if t >= tsh:
        u = smooth((t - tsh)/(tlo - tsh + 0.05))
        gone = 1 - smooth((t - tlo)/0.2)
        if gone > 0: envelope(ctx, lerp(620, 860, u), lerp(760, 470, u), lerp(0.6, 0.8, u)*gone)
    if t < tp: pop_card(ctx, 540, 250, 640, 150, t0 + 0.05, t, 'НЕРВ ЛИЦА', hexc('#B5654A'), size1=80)
    else: pop_card(ctx, 420, 250, 620, 150, tp, t, 'НЕ ТОТ АДРЕС', RED, size1=66)

# --- S5: twist — the brain itself feels no pain
def s5(ctx, t):
    t0, t1 = SC[4], SC[5]; tc = T('сам')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#2C3A2E', '#18221A')
    g = cairo.RadialGradient(540, 860, 0, 540, 860, 520); g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.25); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
    ctx.set_source(g); ctx.rectangle(-200, -200, 1500, 2400); ctx.fill()
    brain(ctx, 540, 900, 1.15, t, look=(0, 0), mood='smug' if t > tc else 'calm')
    if t > tc:
        a = smooth((t - tc)/0.3)
        ctx.save(); ctx.translate(860, 600)
        bolt(ctx, 0, 0, 1.2*a, RED)
        setc(ctx, hexc('#FAF7F0')[:3] + (a,)); ctx.set_line_width(16); circle(ctx, 0, 0, 95); ctx.stroke()
        ctx.move_to(-67, -67); ctx.line_to(67, 67); ctx.stroke()
        ctx.restore()
    pop_card(ctx, 540, 250, 640, 150, t0 + 0.05, t, 'ПОВОРОТ!', RED, size1=92)
    if t > tc: pop_card(ctx, 540, 1250, 760, 170, tc + 0.2, t, 'МОЗГ', hexc('#222222'), 'НЕ ЧУВСТВУЕТ БОЛИ', RED, size1=56, size2=56)

# --- S6: Harvard straw experiment, artery widens then narrows
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]; tpi = T('пили'); ta = T('расширялась'); tz = T('Сузилась'); tpr = T('прошла')
    cam(ctx, 1.0, 540, 960, t, 1)
    room(ctx, wall='#2F3A4A', floor='#232B38')
    pain = smooth((t - ta)/0.4)*(1 - smooth((t - tz - 0.3)/0.4))
    happy = t > tpr - 0.2
    person(ctx, 210, 1600, 0.7, SCI, dict(legs=False, la=(15, 10), ra=(60, 80), look=(0.6, 0), smile=0.4))
    person(ctx, 640, 1700, 0.9, HERO, dict(legs=False, look=(0.5, 0.3), brow=pain, mouth=0.15 + 0.5*pain,
                                            smile=0.8 if happy else 0, blink=pain > 0.6))
    # table + glass with straw
    setc(ctx, hexc('#6B4F3A')); ctx.rectangle(-100, 1250, 1300, 40); ctx.fill()
    setc(ctx, hexc('#4E3A2B')); ctx.rectangle(-100, 1290, 1300, 400); ctx.fill()
    setc(ctx, (0.85, 0.93, 1, 0.55)); rrect(ctx, 790, 1080, 130, 170, 16); ctx.fill()
    setc(ctx, (0.55, 0.78, 0.95, 0.8)); rrect(ctx, 798, 1130, 114, 112, 12); ctx.fill()
    for k in range(3):
        setc(ctx, hexc('#FAFCFF')); rrect(ctx, 812 + k*30, 1140 + (k % 2)*30, 28, 28, 6); ctx.fill()
    my = 1700 - 610*0.9
    setc(ctx, RED); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(850, 1200); ctx.line_to(850, 1040); ctx.line_to(680, my + 4); ctx.stroke()
    if pain > 0:
        bolt(ctx, 600, 1700 - 830*0.9, 0.7*pain, RED, -0.3); bolt(ctx, 690, 1700 - 840*0.9, 0.7*pain, RED, 0.3)
    # inset: artery in the brain
    ins = smooth((t - tpi)/0.4)
    if ins > 0:
        cx, cy, r = 800, 560, 190*back_out((t - tpi)/0.4)
        setc(ctx, (0, 0, 0, 0.35)); circle(ctx, cx + 8, cy + 12, r + 14); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); circle(ctx, cx, cy, r + 14); ctx.fill()
        ctx.save(); circle(ctx, cx, cy, r); ctx.clip()
        setc(ctx, hexc('#F0C7AE')); ctx.paint()
        wide = smooth((t - ta)/0.5) * (1 - smooth((t - tz)/0.5))
        ctx.translate(cx - 540*0.45, cy - 900*0.45); ctx.scale(0.45, 0.45)
        vessel(ctx, t, 0.9 + 0.9*wide, 900)
        ctx.restore()
        mtext(ctx, 'АРТЕРИЯ МОЗГА', cx, cy + r + 70, 40, hexc('#FAF7F0'))
    pop_card(ctx, 330, 250, 520, 150, t0 + 0.05, t, 'ГАРВАРД', hexc('#8C2F39'), size1=80)
    if t > tpr:
        k = back_out((t - tpr)/0.35)
        ctx.save(); ctx.translate(330, 450); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -242, -63, 500, 130, 40); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -250, -75, 500, 130, 40); ctx.fill()
        mtext(ctx, 'БОЛЬ УШЛА', 0, 12, 64, GREEN)
        ctx.restore()

# --- S7: the brain warms itself
def s7(ctx, t):
    t0, t1 = SC[6], SC[7]; tg = T('греет')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#3A2A2A', '#1F1616')
    w = smooth((t - tg + 0.3)/0.6)
    g = cairo.RadialGradient(540, 860, 0, 540, 860, 600); g.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.15 + 0.4*w); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    ctx.set_source(g); ctx.rectangle(-200, -200, 1500, 2400); ctx.fill()
    for k in range(5):
        snowflake(ctx, 120 + k*210, 1250 - ((t*60 + k*90) % 300), 30, BLUE_L[:3] + (0.7*(1 - w),), t + k)
    brain(ctx, 540, 860, 1.1, t, look=(0, -0.3), mood='calm')
    # scarf
    setc(ctx, RED); rrect(ctx, 520, 1010, 260, 70, 30); ctx.fill()
    setc(ctx, YELLOW)
    for k in range(4): ctx.rectangle(545 + k*60, 1010, 22, 70); ctx.fill()
    setc(ctx, RED); rrect(ctx, 700, 1040, 60, 170, 24); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(700, 1150, 60, 22); ctx.fill()
    # steam
    setc(ctx, (1, 1, 1, 0.5*w)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k, x in enumerate((380, 540, 700)):
        ph = (t*0.8 + k*0.3) % 1
        y0 = 620 - ph*120
        ctx.move_to(x, y0); ctx.curve_to(x - 30, y0 - 40, x + 30, y0 - 80, x, y0 - 120); ctx.stroke()
    pop_card(ctx, 540, 250, 620, 150, t0 + 0.05, t, 'ПОХОЖЕ…', hexc('#B5654A'), size1=86)
    if t > tg: pop_card(ctx, 540, 1300, 680, 150, tg, t, 'МОЗГ ГРЕЕТСЯ', ORANGE, size1=76)

# --- S8: fix — press tongue to the palate
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]; tpr = T('прижми')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#2C3A2E', '#18221A')
    tg = smooth((t - tpr)/0.6)
    profile(ctx, 520, 880, 1.12, t, tongue=tg, cold=0.8*(1 - tg), warm=tg, mood='calm')
    pop_card(ctx, 540, 250, 620, 150, t0 + 0.05, t, 'СПАСЕНИЕ', GREEN, size1=86)
    if t > tpr + 0.3:
        pop_card(ctx, 540, 1310, 700, 150, tpr + 0.3, t, 'ЯЗЫК К НЁБУ', RED, size1=76)

# --- S9: outro
def s9(ctx, t):
    t0 = SC[8]; tc = T('Пиши')
    cam(ctx, 1.05, 540, 1000, t, 1)
    room(ctx)
    person(ctx, 520, 1780, 1.05, HERO, dict(legs=False, la=(15, 10), ra=(150, 20), look=(0, 0), smile=0.9))
    icecream(ctx, 520 + 200*1.05, 1780 - 769*1.05 + 30, 0.75, 1.0)
    pop_card(ctx, 540, 260, 640, 150, t0 + 0.05, t, 'А У ТЕБЯ?', RED, size1=90)
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 480); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -372, -88, 760, 160, 50); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -100, 760, 160, 50); ctx.fill()
        ctx.move_to(-220, 55); ctx.line_to(-170, 120); ctx.line_to(-140, 55); ctx.close_path(); ctx.fill()
        mtext(ctx, 'ПИШИ В КОММЕНТЫ', 0, 2, 58, hexc('#222222'))
        ctx.restore()

SC = [0.0, T('Но') - 0.1, T('Сосуды') - 0.1, T('Нерв') - 0.1, T('Поворот') - 0.1, PREV('Гарварде') - 0.1,
      T('Похоже') - 0.1, T('Спасение') - 0.1, PREV('тебя') - 0.1]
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
