"""Тренды: «Почему нельзя пощекотать себя». Фирменный плоский стиль канала."""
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
    return 1 + c3*(t - 1)**3 + c1*(t - 1)**2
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
    if p['flat']:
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

DUR = 37.0
KEYS = {'ПОЩЕКОТАТЬ', 'МОЗГ.', 'МОЗГ', 'ЗАРАНЕЕ', 'ПРИГЛУШАЕТ', 'МОЗЖЕЧОК:', 'ПРЕДСКАЗЫВАЕТ', 'СЮРПРИЗ.', 'ЛОНДОНА', 'МАШИНЕ', 'ЩЕКОТКИ.',
        'СИНХРОННО,', 'НИЧЕГО.', 'ЗАДЕРЖКУ', 'ДОЛЮ', 'СЕКУНДЫ,', 'ЩЕКОТНО!', 'ЩЕКОТНО', 'ПРЕДСКАЗАТЬ.', 'ДАЛЬШЕ.'}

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

def hand_glob(x, y, s, h):  # person-local hand -> global (no bow)
    return x + h[0]*s, y + (h[1] - 260)*s

def feather(ctx, x, y, s, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, hexc('#F6F1E4')); ctx.move_to(0, 0); ctx.curve_to(-60, -60, -50, -220, 0, -300); ctx.curve_to(50, -220, 60, -60, 0, 0); ctx.fill()
    setc(ctx, hexc('#CFC6B0')); ctx.set_line_width(6); ctx.move_to(0, 30); ctx.line_to(0, -290); ctx.stroke()
    ctx.restore()

def laugh_marks(ctx, x, y, t, a=1.0):
    for i, (dx, dy) in enumerate(((-230, -60), (220, -100), (-200, 90), (240, 60))):
        k = back_out(clamp(a))
        ctx.save(); ctx.translate(x + dx + math.sin(t*14 + i)*8, y + dy); ctx.rotate(0.2*math.sin(t*10 + i)); ctx.scale(k, k)
        mtext(ctx, 'ХА', 0, 20, 64, YELLOW); ctx.restore()

def s1(ctx, t):  # 0-3.6: tries to tickle self -> nothing
    cam(ctx, lerp(1.0, 1.12, smooth(t/3.6)), 540, 1000, t, 2)
    room(ctx)
    wig = math.sin(t*22)*25 if t < 2.4 else 0
    person(ctx, 540, 1720, 1.05, HERO, dict(la=(150, 50), ra=(25, -125 + wig), look=(0.2, 0.6) if t < 1.7 else (0, 0),
                                            flat=t > 1.7, brow=-0.3 if t > 1.7 else 0.3, lid=0.5 if t > 1.7 else 0.0))
    if t < 1.6:  # wiggle lines next to fingers
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(3):
            ctx.move_to(660 + k*24, 1120 + math.sin(t*20 + k)*10); ctx.line_to(690 + k*24, 1100 + math.sin(t*20 + k)*10); ctx.stroke()
    pop_card(ctx, 540, 300, 720, 160, 1.85, t, 'НЕ ЩЕКОТНО', RED, size1=78)
    if t > 2.6:
        k = back_out((t - 2.6)/0.3)
        ctx.save(); ctx.translate(860, 620); ctx.scale(k, k); mtext(ctx, '?', 0, 55, 170, YELLOW); ctx.restore()

def s2(ctx, t):  # 3.6-11.1: brain knows in advance, turns sensation down
    k = (t - 3.6)/7.5
    cam(ctx, lerp(1.0, 1.06, smooth(k)), 540, 960, t, 1.5)
    sky(ctx, '#2B2440', '#4A3A5C')
    # head silhouette (big) with brain inside, left; arm on right
    setc(ctx, SKIN); circle(ctx, 400, 760, 360); ctx.fill()
    setc(ctx, hexc('#F0C4A2')); circle(ctx, 400, 760, 310); ctx.fill()
    look = (1, 0.5) if t > 5.2 else (0, 0)
    brain(ctx, 400, 760, 1.0, t, look=look, mood='smug' if t > 6.6 else 'calm')
    # hand on the right moving
    mv = smooth((t - 5.2)/0.8)
    hx, hy = lerp(980, 860, mv), lerp(1300, 1220, mv) + math.sin(t*3)*10
    setc(ctx, HERO['top']); ctx.set_line_width(90); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(1250, 1500); ctx.line_to(hx + 60, hy + 40); ctx.stroke()
    setc(ctx, SKIN); circle(ctx, hx, hy, 62); ctx.fill()
    for i in range(4):
        rrect(ctx, hx - 80 - i*4, hy - 50 + i*30, 60, 26, 13); ctx.fill()
    # prediction: dotted arrow from brain to hand target + target ring
    if t > 6.3:
        a = smooth((t - 6.3)/0.5)
        setc(ctx, (0.96, 0.75, 0.24, a)); ctx.set_line_width(12); ctx.set_dash([4, 26]); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(560, 900); ctx.curve_to(700, 1100, 760, 1150, 790 - 20, 1200); ctx.stroke(); ctx.set_dash([])
        r = 50 + 8*math.sin(t*6)
        ctx.set_line_width(10); circle(ctx, 760, 1220, r); ctx.stroke(); circle(ctx, 760, 1220, r*0.5); ctx.stroke()
        pop_card(ctx, 540, 250, 760, 150, 6.5, t, 'ЗНАЕТ ЗАРАНЕЕ', hexc('#222222'), size1=66)
    # volume slider drops on "приглушает"
    if t > 9.3:
        a = back_out((t - 9.3)/0.35); lvl = lerp(1.0, 0.18, smooth((t - 9.6)/0.8))
        ctx.save(); ctx.translate(540, 1300); ctx.scale(a, a)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -392, -92, 800, 200, 40); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -400, -100, 800, 200, 40); ctx.fill()
        mtext(ctx, 'ОЩУЩЕНИЕ', -60, -25, 46, hexc('#222222'))
        setc(ctx, hexc('#D8D2C6')); rrect(ctx, -340, 20, 680, 36, 18); ctx.fill()
        setc(ctx, RED if lvl < 0.5 else GREEN); rrect(ctx, -340, 20, 680*lvl, 36, 18); ctx.fill()
        setc(ctx, hexc('#222222')); circle(ctx, -340 + 680*lvl, 38, 30); ctx.fill()
        ctx.restore()

def s3(ctx, t):  # 11.1-15.25: cerebellum predicts
    k = (t - 11.1)/4.15
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 560, 900, t, 1.5)
    sky(ctx, '#2B2440', '#3E3358')
    cg = smooth((t - 11.9)/0.5)
    brain(ctx, 470, 860, 1.35, t, look=(0.6, 0.2), mood='smug', cereb=cg*(0.8 + 0.2*math.sin(t*6)))
    if t > 11.9:
        a = smooth((t - 11.9)/0.4)
        setc(ctx, (0.96, 0.75, 0.24, a)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(820, 1150); ctx.line_to(760, 1060); ctx.stroke()
        ctx.move_to(760, 1060); ctx.line_to(760, 1105); ctx.stroke(); ctx.move_to(760, 1060); ctx.line_to(800, 1080); ctx.stroke()
    pop_card(ctx, 640, 1300, 640, 150, 11.9, t, 'МОЗЖЕЧОК', hexc('#B5862A'), size1=74)
    # thought bubble with crystal-ball-like target
    if t > 12.8:
        a = back_out((t - 12.8)/0.35)
        ctx.save(); ctx.translate(780, 360); ctx.scale(a, a)
        setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 170); ctx.fill(); circle(ctx, -170, 190, 40); ctx.fill(); circle(ctx, -230, 270, 22); ctx.fill()
        setc(ctx, SKIN); circle(ctx, 0, 0, 70); ctx.fill()
        for i in range(4): rrect(ctx, -110 - i*3, -50 + i*28, 55, 24, 12); ctx.fill()
        setc(ctx, RED); ctx.set_line_width(9); circle(ctx, 0, 0, 105 + 6*math.sin(t*6)); ctx.stroke()
        ctx.restore()

def s4(ctx, t):  # 15.25-17.25: tickle = surprise (gift box pops)
    cam(ctx, lerp(1.0, 1.08, smooth((t - 15.25)/2.0)), 540, 960, t, 2)
    sky(ctx, '#4A2E5C', '#D9705A')
    op = smooth((t - 16.1)/0.3)
    bx, by = 540, 1150
    setc(ctx, (0, 0, 0, 0.25)); ellipse(ctx, bx, by + 260, 300, 40); ctx.fill()
    setc(ctx, GREEN); rrect(ctx, bx - 240, by - 20, 480, 280, 20); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(bx - 35, by - 20, 70, 280); ctx.fill()
    # spring + "!" popping out
    if op > 0:
        ht = 380*back_out((t - 16.1)/0.4)
        setc(ctx, hexc('#9CA3AD')); ctx.set_line_width(10)
        for i in range(8):
            yy = by - 20 - ht*i/8
            ctx.move_to(bx - 40, yy); ctx.line_to(bx + 40, yy - ht/16); ctx.stroke()
        setc(ctx, RED); circle(ctx, bx, by - 20 - ht - 90, 110); ctx.fill()
        mtext(ctx, '!', bx, by - 20 - ht - 50, 150, (1, 1, 1, 1))
    ctx.save(); ctx.translate(bx - 270, by - 20); ctx.rotate(-1.1*op); ctx.translate(-(bx - 270), -(by - 20))
    setc(ctx, hexc('#3F8A58')); rrect(ctx, bx - 270, by - 110, 540, 90, 20); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(bx - 35, by - 110, 70, 90); ctx.fill()
    ctx.restore()
    pop_card(ctx, 540, 300, 640, 150, 15.6, t, 'СЮРПРИЗ', RED, size1=80)

def lab_bg(ctx):
    setc(ctx, hexc('#DCD6C8')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#CBC4B4'))
    for i in range(-4, 10): ctx.rectangle(i*160, -400, 6, 1700); ctx.fill()
    # whiteboard
    setc(ctx, hexc('#F7F5EF')); rrect(ctx, 600, 180, 400, 260, 16); ctx.fill()
    setc(ctx, hexc('#5E7F9C')); ctx.set_line_width(8); ctx.move_to(640, 400); ctx.curve_to(720, 380, 760, 260, 960, 230); ctx.stroke()

def machine(ctx, t, delay, mode):
    """table + lever (left) + rod over palm (right). returns nothing. person behind table"""
    # person
    lev = math.sin(t*4.0)  # lever motion
    rodp = math.sin((t - delay)*4.0)
    hap = mode
    person(ctx, 540, 1520, 0.9, HERO, dict(la=(5, 0), ra=(5, 0), look=(0.6, 0.8) if hap == 'flat' else (0, -0.2),
                                           flat=hap == 'flat', smile=0.9 if hap == 'laugh' else 0.0, lid=0.4 if hap == 'flat' else 0.0,
                                           brow=-0.2 if hap == 'flat' else (0.8 if hap == 'laugh' else 0.0)))
    # table
    setc(ctx, hexc('#7A5A44')); rrect(ctx, -60, 1300, 1200, 70, 14); ctx.fill()
    setc(ctx, hexc('#5E4535')); ctx.rectangle(-60, 1370, 1200, 700); ctx.fill()
    # lever box (left) under left hand
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, 120, 1200, 220, 110, 18); ctx.fill()
    lx, ly = 230 + lev*70, 1090
    setc(ctx, hexc('#9CA3AD')); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(230, 1210); ctx.line_to(lx, ly); ctx.stroke()
    setc(ctx, RED); circle(ctx, lx, ly, 34); ctx.fill()
    # left hand drawn over knob
    setc(ctx, SKIN); circle(ctx, lx, ly - 10, 34); ctx.fill()
    setc(ctx, HERO['top']); ctx.set_line_width(54); ctx.move_to(445, 1060); ctx.line_to(lx + 25, ly - 5); ctx.stroke()
    setc(ctx, SKIN); circle(ctx, lx, ly - 10, 34); ctx.fill()
    # wire to robot arm
    setc(ctx, hexc('#222222')); ctx.set_line_width(8); ctx.move_to(340, 1260); ctx.curve_to(500, 1340, 650, 1320, 800, 1260); ctx.stroke()
    # palm (right): open hand lying on table
    px, py = 820, 1280
    setc(ctx, HERO['top']); ctx.set_line_width(54); ctx.move_to(635, 1060); ctx.line_to(px - 40, py - 20); ctx.stroke()
    setc(ctx, SKIN); ellipse(ctx, px, py - 10, 80, 40); ctx.fill()
    for i in range(4): rrect(ctx, px + 50, py - 42 + i*18, 70, 16, 8); ctx.fill()
    rrect(ctx, px - 30, py - 70, 26, 50, 13); ctx.fill()
    setc(ctx, hexc('#C98F6B')); ctx.set_line_width(4); ctx.move_to(px - 40, py - 5); ctx.curve_to(px, py - 20, px + 30, py - 10, px + 50, py - 20); ctx.stroke()
    # robot arm with feather tip
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, 930, 1150, 120, 160, 18); ctx.fill()
    ax, ay = 990, 1150
    tx, ty = px + rodp*60, py - 60
    setc(ctx, hexc('#9CA3AD')); ctx.set_line_width(20); ctx.move_to(ax, ay); ctx.line_to(ax - 20, 1000); ctx.line_to(tx + 40, ty - 90); ctx.stroke()
    feather(ctx, tx, ty, 0.5, -0.6 + rodp*0.2)

def s5(ctx, t):  # 17.25-23.75: London lab, tickle machine
    k = (t - 17.25)/6.5
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 1)
    lab_bg(ctx)
    machine(ctx, t, 0.0, 'neutral')
    pop_card(ctx, 330, 300, 480, 150, 17.5, t, 'ЛОНДОН', hexc('#2F5AA8'), size1=74)
    if t > 20.3:
        # labels
        pop_card(ctx, 230, 940, 300, 100, 20.6, t, 'РЫЧАГ', hexc('#222222'), size1=46)
        pop_card(ctx, 850, 940, 340, 100, 21.9, t, 'ПАЛОЧКА', hexc('#222222'), size1=46)

def timeline(ctx, t, delay_shown):
    ctx.save(); ctx.translate(540, 340)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -432, -142, 880, 300, 40); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -440, -150, 880, 300, 40); ctx.fill()
    mtext(ctx, 'РЫЧАГ', -330, -55, 36, hexc('#222222')); mtext(ctx, 'ПАЛОЧКА', -305, 75, 36, hexc('#222222'))
    setc(ctx, hexc('#D8D2C6')); rrect(ctx, -170, -80, 560, 20, 10); ctx.fill(); rrect(ctx, -170, 50, 560, 20, 10); ctx.fill()
    setc(ctx, hexc('#2F5AA8')); circle(ctx, 0, -70, 30); ctx.fill()
    d = 160*delay_shown
    setc(ctx, RED if delay_shown > 0 else hexc('#2F5AA8')); circle(ctx, d, 60, 30); ctx.fill()
    if delay_shown > 0.2:
        setc(ctx, RED); ctx.set_line_width(8); ctx.move_to(0, 10); ctx.line_to(d - 10, 10); ctx.stroke()
        ctx.move_to(d - 10, 10); ctx.line_to(d - 30, -2); ctx.stroke(); ctx.move_to(d - 10, 10); ctx.line_to(d - 30, 22); ctx.stroke()
    ctx.restore()

def s6(ctx, t):  # 23.75-26.25: synchronous -> nothing
    cam(ctx, lerp(1.0, 1.06, smooth((t - 23.75)/2.5)), 540, 1000, t, 1)
    lab_bg(ctx)
    machine(ctx, t, 0.0, 'flat')
    timeline(ctx, t, 0.0)
    pop_card(ctx, 540, 640, 620, 130, 25.2, t, 'ПОЧТИ НИЧЕГО', hexc('#6A6A6A'), size1=62)

def s7(ctx, t):  # 26.25-29.85: add delay -> ticklish
    cam(ctx, lerp(1.0, 1.1, smooth((t - 26.25)/3.6)), 540, 1000, t, 1 + 6*smooth((t - 28.75)/0.2))
    lab_bg(ctx)
    happy = t > 28.75
    machine(ctx, t, 0.35 if t > 27.4 else 0.0, 'laugh' if happy else 'neutral')
    timeline(ctx, t, smooth((t - 27.4)/0.6))
    pop_card(ctx, 540, 640, 760, 130, 27.6, t, '+ ДОЛЯ СЕКУНДЫ', RED, size1=62)
    if happy:
        laugh_marks(ctx, 540, 900, t, (t - 28.75)/0.3)

def s8(ctx, t):  # 29.85-32.05: brain didn't manage to predict
    cam(ctx, lerp(1.0, 1.1, smooth((t - 29.85)/2.2)), 540, 960, t, 3)
    sky(ctx, '#2B2440', '#4A3A5C')
    brain(ctx, 540, 960, 1.4, t, look=(math.sin(t*7), -0.3), mood='shock')
    for i, (dx, dy) in enumerate(((-330, -330), (330, -300), (0, -420))):
        if t > 30.2 + i*0.25:
            k = back_out((t - 30.2 - i*0.25)/0.3)
            ctx.save(); ctx.translate(540 + dx, 960 + dy + math.sin(t*5 + i)*10); ctx.scale(k, k); mtext(ctx, '?', 0, 50, 140, YELLOW); ctx.restore()
    pop_card(ctx, 540, 1350, 700, 130, 30.6, t, 'НЕ УСПЕЛ!', RED, size1=72)

def s9(ctx, t):  # 32.05-end: tickled by surprise -> laughs
    cam(ctx, lerp(1.0, 1.1, smooth((t - 32.05)/4.9)), 540, 1000, t, 2)
    room(ctx)
    sneak = smooth((t - 32.2)/0.8)
    hit = t > 33.2
    person(ctx, 480, 1720, 1.05, HERO, dict(la=(60 if hit else 15, 70 if hit else 10), ra=(60 if hit else 15, 70 if hit else 10),
                                            look=(1, 0.3) if not hit else (0, 0), smile=0.9 if hit else 0.0, brow=0.8 if hit else 0.0,
                                            blink=hit and (int(t*6) % 3 == 0)))
    fx = lerp(1250, 760, sneak) + (math.sin(t*20)*30 if hit else 0)
    feather(ctx, fx, 1150 + (math.sin(t*16)*20 if hit else 0), 0.7, -1.2)
    if hit: laugh_marks(ctx, 480, 760, t, (t - 33.2)/0.3)
    pop_card(ctx, 540, 260, 860, 210, 33.6, t, 'НЕОЖИДАННО', hexc('#222222'), '= ЩЕКОТНО', RED, size1=66, size2=70)

SCENES = [(0.0, 3.6, s1), (3.6, 11.1, s2), (11.1, 15.25, s3), (15.25, 17.25, s4), (17.25, 23.75, s5),
          (23.75, 26.25, s6), (26.25, 29.85, s7), (29.85, 32.05, s8), (32.05, DUR, s9)]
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
            sc = 1 + 0.12*max(0, 1 - age/0.1)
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
