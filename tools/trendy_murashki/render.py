"""Тренды: «Почему от лука мы плачем». Фирменный плоский стиль канала."""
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


# ===== «Зачем нам мурашки» — scenes =====
DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'ХОЛОДНО', 'МУРАШКАМИ.', 'ЗАЧЕМ?', 'МЫШЦА.', 'СИГНАЛ,', 'ВСТАЁТ,', 'БУГОРОК.', 'ТЕПЛО,', 'БОЛЬШЕ', 'СТРАШНЕЕ.',
        'КОШКУ,', 'ОСТАЛАСЬ.', 'СТРАХА,', 'ПЕСНИ.', 'ПОВОРОТ.', 'ГАРВАРДА', 'НЕРВ,', 'СТВОЛОВЫЕ', 'КЛЕТКИ', 'ШЕРСТЬ.',
        'ШУБУ.', 'МУРАШКИ?', 'КОММЕНТАРИЯХ!'}

def WI(sub, n=0):
    st = lambda x: x.lower().strip('.,?!:«»—')
    idx = [i for i, w in enumerate(WORDS) if st(w['text']) == sub.lower()]
    return idx[n]
def PREV(sub, n=0, k=1):
    return WORDS[WI(sub, n) - k]['start']

DERM = hexc('#F0C7AE'); EPI = hexc('#E8B48F'); FOLL = hexc('#C98670'); MUSC = hexc('#C9473F'); MUSC_D = hexc('#9E3530')
NERVE = hexc('#F4BE3C'); STEM = hexc('#6BBF7A'); BLUE_L = hexc('#9ED3F0'); BLUE = hexc('#5FA8D3')
FUR = hexc('#8A5A3C'); FUR_D = hexc('#6B4430'); GINGER = hexc('#D98A3E'); GINGER_D = hexc('#B56E2A'); TAN = hexc('#C9A27A')

def winter(ctx, t, ground=1360):
    sky(ctx, '#22304E', '#3A4A6A')
    setc(ctx, (1, 1, 1, 0.85)); circle(ctx, 860, 360, 60); ctx.fill()
    setc(ctx, hexc('#2A3858')); circle(ctx, 885, 345, 52); ctx.fill()
    setc(ctx, hexc('#C9D6E3')); ctx.rectangle(-900, ground, 2900, 1400); ctx.fill()
    setc(ctx, hexc('#E3ECF4')); ellipse(ctx, 300, ground + 10, 500, 40); ctx.fill(); ellipse(ctx, 900, ground + 20, 400, 35); ctx.fill()
    snowfall(ctx, t)

def snowfall(ctx, t, n=40, a=0.85):
    rng = random.Random(3)
    for i in range(n):
        x0 = rng.uniform(-50, 1130); sp = rng.uniform(60, 140); r = rng.uniform(4, 10); ph = rng.uniform(0, 3000)
        y = (ph + t*sp) % 2100 - 100
        setc(ctx, (1, 1, 1, a)); circle(ctx, x0 + math.sin(t*1.3 + i)*20, y, r); ctx.fill()

def goose_inset(ctx, x, y, r, amount, t, label=True):
    """round zoom bubble showing a patch of skin with goosebumps rising"""
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, x + 8, y + 12, r + 14); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); circle(ctx, x, y, r + 14); ctx.fill()
    ctx.save(); circle(ctx, x, y, r); ctx.clip()
    setc(ctx, EPI); ctx.rectangle(x - r, y - r, 2*r, 2*r); ctx.fill()
    rng = random.Random(7)
    for i in range(26):
        bx = x + rng.uniform(-r, r); by = y + rng.uniform(-r, r); br = rng.uniform(10, 16)
        # bump
        setc(ctx, (*hexc('#F3C9A6')[:3], amount)); circle(ctx, bx, by, br*(0.6 + 0.6*amount)); ctx.fill()
        setc(ctx, (*hexc('#C98A6A')[:3], 0.6*amount)); circle(ctx, bx + 3, by + 4, br*0.5*amount); ctx.fill()
        # tiny hair: lying when amount=0, upright when 1
        ang = lerp(1.2, 0.1, amount)
        setc(ctx, hexc('#5A3A2A')); ctx.set_line_width(3); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(bx, by); ctx.line_to(bx + math.sin(ang)*28, by - math.cos(ang)*28); ctx.stroke()
    ctx.restore()

def skin_section(ctx, t, contract=0.0, signal=None, stem=0.0, nerve_glow=0.0, show_brain=True, zoom_follicle=False):
    setc(ctx, hexc('#2B2440')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    SY = 720; PX = 540
    bump = contract
    def surf(x): return SY - bump*70*math.exp(-((x - PX)/150)**2)
    # dermis
    setc(ctx, DERM); ctx.new_path(); ctx.move_to(-100, surf(-100))
    for x in range(-100, 1201, 20): ctx.line_to(x, surf(x) + 70)
    ctx.line_to(1200, 1400); ctx.line_to(-100, 1400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F4E1A6')); ctx.rectangle(-100, 1300, 1300, 120); ctx.fill()
    for k in range(6):
        setc(ctx, hexc('#EBD28C')); circle(ctx, 80 + k*190, 1345, 40); ctx.fill()
    # epidermis
    setc(ctx, EPI); ctx.new_path(); ctx.move_to(-100, surf(-100))
    for x in range(-100, 1201, 20): ctx.line_to(x, surf(x))
    for x in range(1200, -101, -20): ctx.line_to(x, surf(x) + 70)
    ctx.close_path(); ctx.fill()
    a = lerp(0.62, 0.08, contract)
    px, py = PX, surf(PX) + 20
    dx, dy = -math.sin(a), math.cos(a)
    L = 470
    # nerve (drawn first so muscle sits on top)
    fx, fy = px + dx*L*0.55, py + dy*L*0.55
    ax, ay = 820, surf(820) + 110
    mx, my = lerp(fx, ax, 0.5), lerp(fy, ay, 0.5)
    nx0, ny0 = (170, 560) if show_brain else (-100, 1000)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, (*NERVE[:3], 0.55 + 0.45*nerve_glow)); ctx.set_line_width(12 + 6*nerve_glow)
    ctx.move_to(nx0, ny0); ctx.curve_to(nx0 + 60, 1000, 300, 1180, fx - 20, fy + 160); ctx.line_to(mx, my + 10); ctx.stroke()
    if nerve_glow > 0:
        g = cairo.RadialGradient(fx, fy + 120, 0, fx, fy + 120, 260); g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.35*nerve_glow); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); circle(ctx, fx, fy + 120, 260); ctx.fill()
    if signal is not None and 0 <= signal <= 1:
        # pulse travels along an approximate path
        pts = [(nx0, ny0), (nx0 + 50, 850), (300, 1150), (fx - 20, fy + 160), (mx, my + 10)]
        seg = signal*(len(pts) - 1); i = min(int(seg), len(pts) - 2); u = seg - i
        sx, sy = lerp(pts[i][0], pts[i+1][0], u), lerp(pts[i][1], pts[i+1][1], u)
        g = cairo.RadialGradient(sx, sy, 0, sx, sy, 70); g.add_color_stop_rgba(0, 1, 0.95, 0.6, 1); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
        ctx.set_source(g); circle(ctx, sx, sy, 70); ctx.fill()
    # follicle (pouch) + hair
    ctx.save(); ctx.translate(px, py); ctx.rotate(a)
    setc(ctx, FOLL); rrect(ctx, -40, -10, 80, L, 40); ctx.fill()
    setc(ctx, hexc('#B06E5A')); ellipse(ctx, 0, L - 20, 62, 55); ctx.fill()
    setc(ctx, hexc('#3A2418')); ctx.set_line_width(16)
    ctx.move_to(0, L - 40); ctx.line_to(0, -290); ctx.stroke()
    # stem cells on the follicle bulge
    for k, (sx, sy) in enumerate(((-56, L*0.42), (-56, L*0.6), (56, L*0.36), (56, L*0.74))):
        r = 22 + 8*stem
        if stem > 0:
            g = cairo.RadialGradient(sx, sy, 0, sx, sy, 60); g.add_color_stop_rgba(0, 0.42, 0.75, 0.48, 0.6*stem); g.add_color_stop_rgba(1, 0.42, 0.75, 0.48, 0)
            ctx.set_source(g); circle(ctx, sx, sy, 60); ctx.fill()
        setc(ctx, STEM if stem > 0 else hexc('#7FA886')); circle(ctx, sx, sy, r); ctx.fill()
        # sleepy -> awake eyes
        setc(ctx, hexc('#1E1B1A'))
        if stem < 0.5:
            ctx.set_line_width(3); ctx.move_to(sx - 9, sy - 2); ctx.line_to(sx - 3, sy - 2); ctx.stroke(); ctx.move_to(sx + 3, sy - 2); ctx.line_to(sx + 9, sy - 2); ctx.stroke()
        else:
            setc(ctx, hexc('#FAF6EE')); circle(ctx, sx - 6, sy - 3, 6); ctx.fill(); circle(ctx, sx + 6, sy - 3, 6); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, sx - 6, sy - 2, 3); ctx.fill(); circle(ctx, sx + 6, sy - 2, 3); ctx.fill()
    ctx.restore()
    # arrector pili muscle
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, MUSC_D); ctx.set_line_width(44 + 18*contract); ctx.move_to(fx, fy); ctx.line_to(ax, ay); ctx.stroke()
    setc(ctx, MUSC); ctx.set_line_width(30 + 14*contract); ctx.move_to(fx, fy); ctx.line_to(ax, ay); ctx.stroke()
    setc(ctx, hexc('#E07A6E')); ctx.set_line_width(4)
    for k in range(1, 5):
        u = k/5; cx_, cy_ = lerp(fx, ax, u), lerp(fy, ay, u)
        ctx.move_to(cx_ - 8, cy_ - 10); ctx.line_to(cx_ + 8, cy_ + 10); ctx.stroke()
    if show_brain:
        brain(ctx, 170, 470, 0.38, t, look=(1, 1), mood='calm')
    return (fx, fy), (ax, ay), (px, surf(PX))

def furry(ctx, x, y, s, t, fluff=0.0, col=FUR, dark=FUR_D, scared=False, eyes_look=(0, 0)):
    """round furry ancestor-critter, feet at (x,y). fluff 0..1 makes fur stand up"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    cy = -220
    R = 200
    n = 44
    setc(ctx, dark)
    for sd in (-1, 1):
        rrect(ctx, sd*90 - 35, -70, 70, 80, 30); ctx.fill()
    # fur spikes
    ctx.new_path()
    for i in range(n*2 + 1):
        an = i*math.pi/n
        rr = R + (14 + 70*fluff + 6*math.sin(t*20 + i)*fluff)*(1 if i % 2 == 0 else 0)
        px_, py_ = math.cos(an)*rr*1.05, cy + math.sin(an)*rr
        (ctx.move_to if i == 0 else ctx.line_to)(px_, py_)
    ctx.close_path(); setc(ctx, col); ctx.fill()
    setc(ctx, col); ellipse(ctx, 0, cy, R*1.05, R); ctx.fill()
    # ears
    for sd in (-1, 1):
        setc(ctx, col); circle(ctx, sd*130, cy - 170, 55); ctx.fill()
        setc(ctx, PINKL); circle(ctx, sd*130, cy - 170, 30); ctx.fill()
    setc(ctx, hexc('#D9B28C')); ellipse(ctx, 0, cy + 60, 110, 90); ctx.fill()
    lx, ly = eyes_look
    for ex in (-62, 62):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, cy - 40, 40, 46); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + lx*12, cy - 40 + ly*12, 12); ctx.fill()
    setc(ctx, hexc('#3A2418')); ellipse(ctx, 0, cy + 20, 22, 16); ctx.fill()
    if scared:
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, cy + 80, 22, 26); ctx.fill()
    else:
        setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(8); ctx.move_to(-30, cy + 70); ctx.curve_to(-10, cy + 90, 10, cy + 90, 30, cy + 70); ctx.stroke()
    ctx.restore()

def cat(ctx, x, y, s, t, puff=1.0):
    """ginger cat, front-ish, arched, fur on end, hissing. feet at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # tail, puffed, upright behind
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, GINGER_D); ctx.set_line_width(60 + 40*puff)
    ctx.move_to(-120, -150); ctx.curve_to(-240, -250, -230, -450, -180, -560); ctx.stroke()
    setc(ctx, GINGER); ctx.set_line_width(44 + 36*puff)
    ctx.move_to(-120, -150); ctx.curve_to(-240, -250, -230, -450, -180, -560); ctx.stroke()
    # arched spiky body
    ctx.new_path(); n = 30
    for i in range(n + 1):
        u = i/n; bx = lerp(-170, 170, u); by = -170 - math.sin(u*math.pi)*170
        sp = (40*puff + 4*math.sin(t*25 + i)) if i % 2 == 0 else 0
        (ctx.move_to if i == 0 else ctx.line_to)(bx, by - sp)
    ctx.line_to(170, -40); ctx.line_to(-170, -40); ctx.close_path(); setc(ctx, GINGER); ctx.fill()
    for bx in (-140, -60, 60, 140):
        setc(ctx, GINGER); rrect(ctx, bx - 26, -120, 52, 125, 24); ctx.fill()
        setc(ctx, hexc('#F2E2CC')); ellipse(ctx, bx, -4, 30, 14); ctx.fill()
    setc(ctx, GINGER_D); ctx.set_line_width(14)
    for bx in (-80, 0, 80):
        ctx.move_to(bx - 20, -320 + abs(bx)*0.4); ctx.line_to(bx + 10, -250 + abs(bx)*0.4); ctx.stroke()
    # head on the right
    hx, hy = 210, -330
    for sd in (-1, 1):
        setc(ctx, GINGER); ctx.move_to(hx + sd*95, hy - 40); ctx.line_to(hx + sd*120, hy - 170); ctx.line_to(hx + sd*30, hy - 100); ctx.close_path(); ctx.fill()
        setc(ctx, PINKL); ctx.move_to(hx + sd*90, hy - 60); ctx.line_to(hx + sd*108, hy - 140); ctx.line_to(hx + sd*45, hy - 95); ctx.close_path(); ctx.fill()
    setc(ctx, GINGER); circle(ctx, hx, hy, 125); ctx.fill()
    setc(ctx, hexc('#F2E2CC')); ellipse(ctx, hx, hy + 55, 70, 50); ctx.fill()
    for sd in (-1, 1):
        ex = hx + sd*48
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, hy - 15, 32, 34); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + 8, hy - 12, 9); ctx.fill()
        setc(ctx, GINGER_D); ctx.set_line_width(12); ctx.move_to(ex - sd*30, hy - 62); ctx.line_to(ex + sd*22, hy - 44); ctx.stroke()
    # hissing mouth with fangs
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 65, 42, 30 + 6*math.sin(t*12)); ctx.fill()
    setc(ctx, hexc('#FAF6EE'))
    for sd in (-1, 1):
        ctx.move_to(hx + sd*28, hy + 40); ctx.line_to(hx + sd*16, hy + 40); ctx.line_to(hx + sd*22, hy + 66); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3A2418')); ctx.set_line_width(4)
    for sd in (-1, 1):
        for k in (-1, 0, 1):
            ctx.move_to(hx + sd*70, hy + 45 + k*14); ctx.line_to(hx + sd*165, hy + 35 + k*28); ctx.stroke()
    ctx.restore()

def dog(ctx, x, y, s, t, scared=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#A8835C')); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(130, -120); ctx.curve_to(190, -110, 200, -60, 210, -40); ctx.stroke()  # tail tucked down
    setc(ctx, TAN); ellipse(ctx, 40, -150, 160, 110); ctx.fill()
    for bx in (-60, 0, 90, 140):
        rrect(ctx, bx - 22, -110, 44, 115, 20); ctx.fill()
    hx, hy = -110, -290
    setc(ctx, TAN); circle(ctx, hx, hy, 110); ctx.fill()
    setc(ctx, hexc('#8A6640'))
    for sd in (-1, 1):
        ellipse(ctx, hx + sd*100, hy + 20, 38, 85); ctx.fill()
    setc(ctx, hexc('#E6CDAE')); ellipse(ctx, hx - 20, hy + 50, 60, 45); ctx.fill()
    for sd in (-1, 1):
        ex = hx + sd*42
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, hy - 15, 30, 36); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + 10, hy - 15, 8); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ellipse(ctx, hx - 20, hy + 30, 20, 14); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(8); ctx.move_to(hx - 50, hy + 80); ctx.curve_to(hx - 30, hy + 65, hx - 10, hy + 65, hx + 10, hy + 80); ctx.stroke()
    setc(ctx, hexc('#7FC4F0')); ctx.move_to(hx + 95, hy - 90); ctx.curve_to(hx + 80, hy - 55, hx + 85, hy - 35, hx + 97, hy - 35); ctx.curve_to(hx + 109, hy - 35, hx + 113, hy - 55, hx + 95, hy - 90); ctx.fill()
    ctx.restore()

def mouse(ctx, x, y, s, t, fur=0.0):
    """grey mouse, feet at (x,y); fur 0..1 grows a thick fluffy coat"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    body = hexc('#8C8C99'); dark = hexc('#6E6E7A')
    setc(ctx, dark); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(130, -60); ctx.curve_to(230, -60, 240, -180, 300, -150); ctx.stroke()
    if fur > 0:
        setc(ctx, (*hexc('#B4B4C0')[:3], fur))
        for i in range(22):
            an = i*2*math.pi/22
            circle(ctx, math.cos(an)*(140 + 25*fur), -130 + math.sin(an)*(120 + 22*fur), 30 + 25*fur); ctx.fill()
    setc(ctx, body); ellipse(ctx, 0, -130, 150, 130); ctx.fill()
    for ex in (-90, 90):
        setc(ctx, body); circle(ctx, ex, -300, 65); ctx.fill()
        setc(ctx, PINKL); circle(ctx, ex, -300, 38); ctx.fill()
    setc(ctx, body); circle(ctx, 0, -230, 110); ctx.fill()
    if fur > 0:
        setc(ctx, (*hexc('#B4B4C0')[:3], fur))
        for k in range(7):
            circle(ctx, -90 + k*30, -335 + abs(k - 3)*8, 22*fur + 4); ctx.fill()
    for ex in (-40, 40):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -240, 26, 30); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex, -236, 8); ctx.fill()
    setc(ctx, PINK); circle(ctx, 0, -185, 18); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(6)
    if fur > 0.5:
        ctx.move_to(-22, -160); ctx.curve_to(-8, -145, 8, -145, 22, -160); ctx.stroke()
    else:
        ctx.move_to(-18, -152); ctx.line_to(18, -152); ctx.stroke()
    setc(ctx, dark); rrect(ctx, -90, -30, 60, 34, 16); ctx.fill(); rrect(ctx, 30, -30, 60, 34, 16); ctx.fill()
    ctx.restore()

def notes(ctx, x, y, t, a=1.0):
    for k in range(3):
        ph = (t*0.5 + k/3) % 1
        nx, ny = x + k*70 + math.sin(t*2 + k)*20, y - ph*260
        setc(ctx, (*YELLOW[:3], a*math.sin(ph*math.pi)))
        ellipse(ctx, nx, ny, 22, 17); ctx.fill()
        ctx.rectangle(nx + 16, ny - 80, 8, 80); ctx.fill()
        ctx.rectangle(nx + 16, ny - 80, 34, 10); ctx.fill()

def microscope(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2A2A2E')); rrect(ctx, -130, -40, 260, 40, 14); ctx.fill()
    setc(ctx, hexc('#C9CED6')); rrect(ctx, -30, -300, 60, 260, 20); ctx.fill()
    rrect(ctx, -100, -160, 160, 24, 8); ctx.fill()
    setc(ctx, hexc('#9AA1AC')); ctx.save(); ctx.translate(20, -320); ctx.rotate(0.4); rrect(ctx, -26, -170, 52, 190, 18); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#2A2A2E')); circle(ctx, 0, -110, 18); ctx.fill()
    ctx.restore()

def bench(ctx, y=1330):
    setc(ctx, hexc('#7A5236')); rrect(ctx, -100, y, 1280, 50, 10); ctx.fill()
    setc(ctx, hexc('#5E3F29')); ctx.rectangle(-100, y + 50, 1280, 900); ctx.fill()

def shiver(t, k=1.0): return math.sin(t*45)*6*k

COAT = hexc('#7A5236'); COAT_L = hexc('#9A6A46')
def fur_coat(ctx, x, yfeet, s, a, t):
    """fluffy imaginary coat behind and around the person's body (legs=False layout)"""
    if a <= 0: return
    ctx.save(); ctx.translate(x, yfeet); ctx.scale(s, s)
    cx, cy = 0, -420
    ctx.push_group()
    setc(ctx, COAT); ellipse(ctx, cx, cy, 200, 250); ctx.fill()
    for i in range(26):
        an = i*2*math.pi/26
        circle(ctx, cx + math.cos(an)*200, cy + math.sin(an)*250, 48 + 4*math.sin(t*5 + i)); ctx.fill()
    setc(ctx, COAT_L)
    for i in range(12):
        an = i*2*math.pi/12 + 0.2
        circle(ctx, cx + math.cos(an)*215, cy + math.sin(an)*265, 22); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

# --- S1: hook in the cold
def s1(ctx, t):
    t1 = SC[1]
    cam(ctx, lerp(1.0, 1.1, smooth(t/t1)), 540, 1000, t, 1.5)
    winter(ctx, t)
    person(ctx, 540 + shiver(t), 1700, 1.0, HERO, dict(legs=False, la=(-25, -100), ra=(-25, -100), look=(0, 0), brow=0.8, mouth=0.4, hat='ushanka'))
    tm = T('мурашками'); tz = T('зачем')
    goose_inset(ctx, 790, 760, 160, smooth((t - tm + 0.3)/0.6), t)
    pop_card(ctx, 540, 260, 620, 150, 0.15, t, 'БРРР!', hexc('#2F5AA8'), size1=96)
    if t > tz:
        pop_card(ctx, 540, 450, 560, 150, tz, t, 'ЗАЧЕМ?', RED, size1=100)

# --- S2: skin cross-section, muscle pulls hair upright
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    tmz = T('мышца'); tb = T('Мозг'); tc = T('сжимается'); tbu = T('бугорок')
    contract = smooth((t - tc)/0.7)
    sig = (t - tb)/(tc - tb) if tb <= t <= tc + 0.1 else None
    skin_section(ctx, t, contract=contract, signal=sig, nerve_glow=0.3 if t > tb else 0.0)
    if t < tmz:
        pop_card(ctx, 540, 250, 640, 150, t0 + 0.05, t, 'ПОД КОЖЕЙ', hexc('#B5654A'), size1=80)
    elif t < tb:
        pop_card(ctx, 540, 250, 640, 150, tmz, t, 'МЫШЦА', RED, size1=86)
        if t > tmz:
            setc(ctx, YELLOW); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(890, 1180); ctx.line_to(760, 1060); ctx.stroke()
            ctx.move_to(760, 1060); ctx.line_to(800, 1065); ctx.stroke(); ctx.move_to(760, 1060); ctx.line_to(765, 1100); ctx.stroke()
    elif t < tc:
        pop_card(ctx, 540, 250, 640, 150, tb, t, 'СИГНАЛ', hexc('#C08A10'), size1=86)
    elif t < tbu:
        pop_card(ctx, 540, 250, 700, 150, tc, t, 'ВОЛОСОК ВСТАЛ', hexc('#222222'), size1=66)
    else:
        pop_card(ctx, 540, 250, 640, 150, tbu, t, 'БУГОРОК', hexc('#B5654A'), size1=86)

# --- S3: furry ancestor fluffs up
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1)
    winter(ctx, t)
    td = T('дыбом'); tbig = T('больше')
    fl = smooth((t - td)/0.5)
    big = 1 + 0.25*smooth((t - tbig)/0.5)
    furry(ctx, 540, 1400, 1.15*big, t, fluff=fl, eyes_look=(0, 0))
    if t > T('тепло'):
        a = smooth((t - T('тепло'))/0.5)
        g = cairo.RadialGradient(540, 1150, 0, 540, 1150, 420); g.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.0); g.add_color_stop_rgba(0.7, 1, 0.6, 0.2, 0.18*a); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
        ctx.set_source(g); circle(ctx, 540, 1150, 420); ctx.fill()
    if t < td:
        pop_card(ctx, 540, 260, 640, 150, t0 + 0.1, t, 'ПРЕДКИ', hexc('#6B4430'), size1=86)
    elif t < tbig:
        pop_card(ctx, 540, 260, 700, 150, td, t, 'ШЕРСТЬ ДЫБОМ', hexc('#6B4430'), size1=70)
        if t > T('тепло'):
            pop_card(ctx, 540, 440, 500, 130, T('тепло'), t, 'ТЕПЛО', RED, size1=74)
    else:
        pop_card(ctx, 540, 260, 820, 220, tbig, t, 'БОЛЬШЕ', RED, 'И СТРАШНЕЕ', hexc('#222222'), size1=80, size2=72)

# --- S4: cat hisses at dog
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1.5)
    room(ctx)
    puff = smooth((t - T('шипит') + 0.2)/0.4)
    cat(ctx, 270, 1400, 0.95, t, puff=0.3 + 0.7*puff)
    dog(ctx, 910, 1400, 0.8, t)
    pop_card(ctx, 540, 260, 560, 150, T('кошку'), t, 'Ш-Ш-Ш!', RED, size1=96)

# --- S5: we lost the fur, reaction stayed; fear & song
def s5(ctx, t):
    t0, t1 = SC[4], SC[5]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1)
    tp = T('Поэтому')
    if t < tp:
        room(ctx, wall='#2E4A52', floor='#22383F')
        fade = 1 - smooth((t - t0 - 0.2)/0.6)
        if fade > 0:
            ctx.push_group(); furry(ctx, 540, 1640, 1.0, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(fade)
        if fade < 1:
            ctx.push_group()
            person(ctx, 540, 1700, 1.0, HERO, dict(legs=False, la=(15, 10), ra=(15, -10), look=(-0.5, 0), brow=0.3, mouth=0.2))
            ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - fade)
        pop_card(ctx, 540, 260, 700, 150, T('потеряли'), t, 'ШЕРСТИ НЕТ', hexc('#222222'), size1=74)
        if t > T('осталась'):
            pop_card(ctx, 540, 440, 760, 140, T('осталась'), t, 'РЕАКЦИЯ ЕСТЬ', RED, size1=66)
        return
    ts = T('страха'); tsong = T('песни')
    if t < tsong - 0.5:
        setc(ctx, hexc('#1C1828')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
        # spooky shadow on the wall
        a = smooth((t - tp)/0.4)
        setc(ctx, (0, 0, 0, 0.55*a))
        ctx.new_path(); ctx.move_to(780, 1300); ctx.curve_to(760, 700, 840, 560, 900, 560); ctx.curve_to(960, 560, 1040, 700, 1020, 1300)
        for k in range(5): ctx.line_to(1020 - k*48 - 24, 1260 if k % 2 == 0 else 1300)
        ctx.close_path(); ctx.fill()
        setc(ctx, (0.96, 0.75, 0.24, 0.8*a)); circle(ctx, 870, 700, 16); ctx.fill(); circle(ctx, 940, 700, 16); ctx.fill()
        person(ctx, 400 + shiver(t, 0.6), 1700, 1.0, HERO, dict(legs=False, la=(30, 130), ra=(30, 130), look=(1, 0), brow=1.0, mouth=0.9, sweat=True))
        goose_inset(ctx, 220, 640, 130, 1.0, t)
        pop_card(ctx, 540, 260, 560, 150, ts, t, 'СТРАХ', RED, size1=96)
    else:
        room(ctx)
        person(ctx, 540, 1700, 1.0, HERO, dict(legs=False, la=(160, 30), ra=(160, 30), look=(0, -0.5), smile=0.9, lid=0.6))
        # headphones
        hy = 1700 - 260 - 420
        setc(ctx, hexc('#2A2A2E')); ctx.set_line_width(26); ctx.new_path(); ctx.arc(540, hy, 150, math.pi*1.05, math.pi*1.95); ctx.stroke()
        rrect(ctx, 540 - 168, hy - 30, 46, 100, 20); ctx.fill(); rrect(ctx, 540 + 122, hy - 30, 46, 100, 20); ctx.fill()
        notes(ctx, 720, 760, t)
        goose_inset(ctx, 220, 640, 130, smooth((t - tsong)/0.5), t)
        pop_card(ctx, 540, 260, 560, 150, tsong - 0.5, t, 'ПЕСНЯ', GREEN, size1=96)

# --- S6a: twist, Harvard lab
def s6a(ctx, t):
    t0, t1 = SC[5], SC[6]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1)
    room(ctx, wall='#2E4A52', floor='#22383F')
    person(ctx, 330, 1560, 0.8, SCI, dict(ra=(150, 40), look=(1, -0.3), brow=0.5, smile=0.5 if t > T('нашли') else 0.0))
    bench(ctx, 1330)
    microscope(ctx, 700, 1330, 1.0)
    if t < T('Гарварда'):
        pop_card(ctx, 540, 260, 640, 170, t0 + 0.1, t, 'ПОВОРОТ!', RED, size1=100)
    else:
        pop_card(ctx, 540, 260, 700, 170, T('Гарварда'), t, 'ГАРВАРД', hexc('#8A1E2A'), size1=100)

# --- S6b: nerve wakes stem cells
def s6b(ctx, t):
    t0, t1 = SC[6], SC[7]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(t1 - t0))), 540, 950, t, 1)
    tb = T('будит'); tv = T('включает')
    contract = smooth((t - tv)/0.6)
    sig = ((t - t0)/(tv - t0)) if t < tv else None
    skin_section(ctx, t, contract=contract, signal=sig, stem=smooth((t - tb)/0.5), nerve_glow=smooth((t - t0)/0.5), show_brain=False)
    if t < tb:
        pop_card(ctx, 540, 250, 500, 150, t0 + 0.05, t, 'НЕРВ', hexc('#C08A10'), size1=96)
    else:
        pop_card(ctx, 540, 260, 840, 220, tb, t, 'СТВОЛОВЫЕ', GREEN, 'КЛЕТКИ ВОЛОС', hexc('#222222'), size1=78, size2=66)

# --- S7: mouse in long cold grows fur
def s7(ctx, t):
    t0, t1 = SC[7], SC[8]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1)
    winter(ctx, t)
    tf = T('отрастала')
    fur = smooth((t - tf)/1.0)
    mouse(ctx, 540 + shiver(t, 1 - fur), 1400, 1.4, t, fur=fur)
    pop_card(ctx, 540, 260, 560, 150, T('мышей'), t, 'МЫШИ', hexc('#5A5A66'), size1=96)
    if t > tf:
        pop_card(ctx, 540, 450, 740, 140, tf, t, 'НОВАЯ ШЕРСТЬ', GREEN, size1=70)

# --- S8: body tries to grow you a fur coat
def s8(ctx, t):
    t0, t1 = SC[8], SC[9]
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 1000, t, 1)
    winter(ctx, t)
    tsh = T('шубу')
    a = smooth((t - T('отрастить'))/0.8)
    fur_coat(ctx, 540, 1700, 1.0, 0.95*a, t)
    person(ctx, 540 + shiver(t, 1 - a), 1700, 1.0, HERO, dict(legs=False, la=(-25, -100) if t < tsh else (30, 120), ra=(-25, -100) if t < tsh else (30, 120), look=(0, 0), brow=0.4 - 0.6*a, smile=0.8 if t > tsh else 0.0, mouth=0.3, hat='ushanka'))
    goose_inset(ctx, 820, 720, 140, 1.0, t)
    if t > tsh:
        pop_card(ctx, 540, 260, 520, 150, tsh, t, 'ШУБА!', hexc('#7A5236'), size1=100)

# --- S9: outro
def s9(ctx, t):
    t0 = SC[9]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(DUR - t0))), 540, 1000, t, 1)
    room(ctx)
    person(ctx, 540, 1700, 1.0, HERO, dict(legs=False, la=(15, 10), ra=(150, 40), look=(0, 0), smile=0.9))
    goose_inset(ctx, 830, 760, 120, 0.6 + 0.4*abs(math.sin(t*2)), t)
    pop_card(ctx, 540, 260, 640, 150, t0 + 0.05, t, 'А У ТЕБЯ?', RED, size1=90)
    tc = T('Пиши')
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 480); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -372, -88, 760, 160, 50); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -100, 760, 160, 50); ctx.fill()
        ctx.move_to(-220, 55); ctx.line_to(-170, 120); ctx.line_to(-140, 55); ctx.close_path(); ctx.fill()
        mtext(ctx, 'ПИШИ В КОММЕНТЫ', 0, 2, 58, hexc('#222222'))
        ctx.restore()

SC = [0.0, T('Под') - 0.1, T('Нашим') - 0.1, T('Вспомни') - 0.1, T('шерсть', 1) - 0.1, PREV('теперь') - 0.1,
      T('нерв') - 0.1, PREV('мышей') - 0.1, T('Так') - 0.1, PREV('тебя', 0, 2) - 0.1]
SCENES = [(SC[0], SC[1], s1), (SC[1], SC[2], s2), (SC[2], SC[3], s3), (SC[3], SC[4], s4), (SC[4], T('Поэтому') - 0.05, s5),
          (T('Поэтому') - 0.05, T('песни') - 0.55, s5), (T('песни') - 0.55, SC[5], s5), (SC[5], SC[6], s6a), (SC[6], SC[7], s6b),
          (SC[7], SC[8], s7), (SC[8], SC[9], s8), (SC[9], DUR, s9)]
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
