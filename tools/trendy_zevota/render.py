"""Тренды: «Почему зевота заразна». Фирменный плоский стиль канала."""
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

DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'ЗЕВНЁШЬ?', 'ЗЕВОТА', 'ЗАРАЗНА.', 'ШЕСТЬ', 'РАЗ.', 'ЗВУКА.', '«ЗЕВОТА».', 'ЗЕВОТА».', 'ЗЕРКАЛЬНЫЕ', 'НЕЙРОНЫ:', 'НЕЙРОНЫ',
        'ПОВТОРЯЕТ', 'ШИМПАНЗЕ', 'СОБАКИ', 'ПСИХОПАТА', 'РЕЖЕ.', 'ПОРЯДКЕ.', 'СЕКУНДЕ', 'СДАЛСЯ.', 'ЗЕВНУЛ'}

HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
P1 = dict(top=hexc('#3F5D3C'), pants=hexc('#2A2D35'), shoes=hexc('#151515'), zip=hexc('#2A3F28'))
P2 = dict(top=hexc('#B5654A'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
P3 = dict(top=hexc('#2F5AA8'), pants=hexc('#252C3B'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
P4 = dict(top=hexc('#E0A43A'), pants=hexc('#33303A'), shoes=hexc('#151515'))
COLD = dict(top=hexc('#1C1C22'), pants=hexc('#141418'), shoes=hexc('#0E0E0E'), shirt=hexc('#E9E6DE'), tie=hexc('#141418'), hair=hexc('#111111'))

def yawn_curve(t, t0, dur=1.6):
    """0 -> 1 -> 0 over a yawn"""
    if t < t0 or t > t0 + dur: return 0.0
    u = (t - t0)/dur
    return smooth(u/0.3) if u < 0.3 else (1.0 if u < 0.7 else 1 - smooth((u - 0.7)/0.3))

def yawn_pose(y, base=None):
    p = dict(base or {})
    if y > 0:
        p.update(yawn=y, la=(lerp(15, 165, y), lerp(10, 0, y)), ra=(lerp(15, 165, y), lerp(-10, 0, y)), brow=0.6*y)
    return p

def bus_bg(ctx):
    setc(ctx, hexc('#3A4560')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    # windows with passing night city
    for i in range(3):
        x = 60 + i*340
        setc(ctx, hexc('#2A3248')); rrect(ctx, x, 280, 300, 420, 30); ctx.fill()
        setc(ctx, hexc('#1B2440')); rrect(ctx, x + 16, 296, 268, 388, 20); ctx.fill()
    setc(ctx, hexc('#2C3550')); ctx.rectangle(-900, 1450, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#B9B2A3')); ctx.rectangle(-900, 220, 2900, 18); ctx.fill()
    for i in range(5):  # handles
        x = 120 + i*210
        setc(ctx, hexc('#B9B2A3')); ctx.rectangle(x - 4, 238, 8, 60); ctx.fill()
        ctx.set_line_width(10); ctx.new_path(); ctx.arc(x, 320, 26, 0, 2*math.pi); ctx.stroke()

def city_lights(ctx, t):
    for i in range(3):
        x = 76 + i*340
        ctx.save(); rrect(ctx, x, 296, 268, 388, 20); ctx.clip()
        for k in range(8):
            bx = x + ((k*97 - t*260) % 400) - 60
            setc(ctx, hexc('#F4BE3C', 0.55) if k % 3 else hexc('#D9483B', 0.5)); rrect(ctx, bx, 520 + (k % 3)*40, 40, 120 - (k % 4)*20, 6); ctx.fill()
        ctx.restore()

def chimp(ctx, x, y, s, yawn=0.0, look=(0, 0)):
    """original flat chimp, seated, feet at (x,y)"""
    FUR = hexc('#3B2A22'); FACE = hexc('#C9A07E')
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, FUR); ellipse(ctx, 0, -180, 170, 190); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(70)
    a = yawn
    for side in (-1, 1):  # arms (stretch up in yawn)
        ctx.move_to(side*130, -280); ctx.line_to(side*(200 + 40*a), lerp(-120, -560, a)); ctx.stroke()
        setc(ctx, FACE); circle(ctx, side*(200 + 40*a), lerp(-120, -560, a), 34); ctx.fill(); setc(ctx, FUR)
    hy = -440
    circle(ctx, -150, hy, 55); ctx.fill(); circle(ctx, 150, hy, 55); ctx.fill()
    setc(ctx, FACE); circle(ctx, -150, hy, 30); ctx.fill(); circle(ctx, 150, hy, 30); ctx.fill()
    setc(ctx, FUR); circle(ctx, 0, hy, 150); ctx.fill()
    setc(ctx, FACE); ellipse(ctx, -50, hy - 20, 62, 60); ctx.fill(); ellipse(ctx, 50, hy - 20, 62, 60); ctx.fill()
    ellipse(ctx, 0, hy + 60, 105, 75 + 30*a); ctx.fill()
    if a > 0.2:
        setc(ctx, hexc('#2A1A12')); ctx.set_line_width(9)
        for ex in (-50, 50): ctx.new_path(); ctx.arc(ex, hy - 28, 22, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, hy + 75, 30 + 25*a, 12 + 50*a); ctx.fill()
        setc(ctx, hexc('#F6F1E4'))
        for dx in (-30, 30): ctx.move_to(dx - 8, hy + 75 - 12 - 50*a + 4); ctx.line_to(dx + 8, hy + 75 - 12 - 50*a + 4); ctx.line_to(dx, hy + 75 - 12 - 50*a + 26); ctx.close_path(); ctx.fill()
    else:
        for ex in (-50, 50):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, hy - 25, 26, 30); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, ex + look[0]*9, hy - 25 + look[1]*9, 8); ctx.fill()
        setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(8); ctx.move_to(-35, hy + 85); ctx.curve_to(-10, hy + 98, 10, hy + 98, 35, hy + 85); ctx.stroke()
    setc(ctx, hexc('#8A6A50')); circle(ctx, -16, hy + 30, 7); ctx.fill(); circle(ctx, 16, hy + 30, 7); ctx.fill()
    ctx.restore()

def dog(ctx, x, y, s, yawn=0.0, tail=0.0):
    BODY = hexc('#C98A4B'); DARK = hexc('#8E5A2E'); LIGHT = hexc('#EFD9BB')
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # tail
    setc(ctx, BODY); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(120, -120); ctx.curve_to(190, -150, 200 + 30*math.sin(tail), -240, 170 + 40*math.sin(tail), -280); ctx.stroke()
    ellipse(ctx, 0, -150, 150, 140); ctx.fill()
    setc(ctx, LIGHT); ellipse(ctx, 0, -110, 80, 90); ctx.fill()
    setc(ctx, BODY)
    for dx in (-80, 80): rrect(ctx, dx - 30, -80, 60, 80, 24); ctx.fill()
    hy = -330
    circle(ctx, 0, hy, 130); ctx.fill()
    setc(ctx, DARK)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side*120, hy - 40); ctx.rotate(side*0.25); ellipse(ctx, 0, 70, 45, 100); ctx.fill(); ctx.restore()
    setc(ctx, LIGHT); ellipse(ctx, 0, hy + 55, 85, 60 + 35*yawn); ctx.fill()
    if yawn > 0.2:
        setc(ctx, hexc('#2A1A12')); ctx.set_line_width(9)
        for ex in (-50, 50): ctx.new_path(); ctx.arc(ex, hy - 30, 22, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, hy + 75, 28 + 20*yawn, 10 + 45*yawn); ctx.fill()
        setc(ctx, hexc('#E07A8A')); ellipse(ctx, 0, hy + 75 + 30*yawn, 18, 10 + 14*yawn); ctx.fill()
    else:
        for ex in (-50, 50):
            setc(ctx, hexc('#141414')); circle(ctx, ex, hy - 25, 16); ctx.fill()
            setc(ctx, (1, 1, 1, 0.9)); circle(ctx, ex + 5, hy - 31, 5); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ellipse(ctx, 0, hy + 25, 26, 18); ctx.fill()
    ctx.restore()

def tv(ctx, x, y, w, h, t, yawn):
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, x - w/2 - 24, y - h/2 - 24, w + 48, h + 48, 28); ctx.fill()
    ctx.save(); rrect(ctx, x - w/2, y - h/2, w, h, 16); ctx.clip()
    setc(ctx, hexc('#6FA6C8')); ctx.rectangle(x - w/2, y - h/2, w, h); ctx.fill()
    setc(ctx, hexc('#4FA36B')); ctx.rectangle(x - w/2, y + h*0.2, w, h); ctx.fill()
    chimp(ctx, x, y + h/2 + 20, 0.42, yawn)
    ctx.restore()
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, x - 20, y + h/2 + 24, 40, 60, 6); ctx.fill(); rrect(ctx, x - 120, y + h/2 + 80, 240, 22, 10); ctx.fill()
    setc(ctx, RED); circle(ctx, x + w/2 - 10, y + h/2 + 4, 8); ctx.fill()

def zzz(ctx, x, y, t, a=1.0):
    for i in range(3):
        ph = (t*0.8 + i/3) % 1
        ctx.save(); ctx.translate(x + ph*120 + i*10, y - ph*200)
        mtext(ctx, 'З', 0, 0, 50 + 20*i, (1, 1, 1, a*(1 - ph)))
        ctx.restore()

# ---------- scenes ----------
def s1(ctx, t):  # hook: bet you'll yawn -> hero yawns at camera
    cam(ctx, lerp(1.05, 1.3, smooth(t/max(0.1, C[1]))), 540, 900, t, 2)
    room(ctx)
    ty = T('Смотри') + 0.3
    y = yawn_curve(t, ty, 2.4)
    p = yawn_pose(y, dict(smile=0.5 if t < ty else 0.0, brow=-0.3, look=(0, 0.2)))
    person(ctx, 540, 1780, 1.1, HERO, p)
    pop_card(ctx, 540, 280, 600, 160, T('Спорим') + 0.1, t, 'СПОРИМ?', RED, size1=86)
    if t > ty + 0.6: zzz(ctx, 780, 620, t)

def s2(ctx, t):  # contagious: chain in a bus, x6
    t0 = C[1]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(C[2] - t0))), 540, 1000, t, 1)
    bus_bg(ctx); city_lights(ctx, t)
    outfits = [P1, P2, P3, P4]
    start = T('Увидел')
    for i, o in enumerate(outfits):
        x = 150 + i*260
        y = yawn_curve(t, start + i*0.9, 1.6)
        look = (1, 0) if i > 0 and t < start + i*0.9 else (0, 0)
        person(ctx, x, 1800, 0.72, o, yawn_pose(y, dict(look=look, lid=0.35)))
    pop_card(ctx, 540, 260, 760, 150, T('Зевота') , t, 'ЗЕВОТА ЗАРАЗНА', RED, size1=66)
    if t > T('шесть'):
        k = back_out((t - T('шесть'))/0.35)
        ctx.save(); ctx.translate(540, 900); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 12, 190); ctx.fill()
        setc(ctx, YELLOW); circle(ctx, 0, 0, 190); ctx.fill()
        mtext(ctx, '×6', 0, 70, 200, hexc('#1E1B1A'))
        ctx.restore()

def s3(ctx, t):  # sound / just the word / already pulling
    t0 = C[2]
    cam(ctx, lerp(1.0, 1.1, smooth((t - t0)/(C[3] - t0))), 540, 960, t, 1)
    sky(ctx, '#2B2440', '#4A3A5C')
    tw = T('прочитать')
    if t < CA:
        # speaker with yawn sound
        ctx.save(); ctx.translate(540, 900)
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -200, -90, 130, 180, 20); ctx.fill()
        ctx.move_to(-70, -90); ctx.line_to(80, -220); ctx.line_to(80, 220); ctx.line_to(-70, 90); ctx.close_path(); ctx.fill()
        setc(ctx, YELLOW); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(3):
            ph = (t*1.5 + i/3) % 1
            setc(ctx, (0.96, 0.75, 0.24, 1 - ph)); ctx.new_path(); ctx.arc(110, 0, 80 + ph*220, -0.6, 0.6); ctx.stroke()
        ctx.restore()
        pop_card(ctx, 540, 300, 640, 150, T('Хватит'), t, 'ДАЖЕ ЗВУК', RED, size1=74)
        if t > T('звука'):
            k = back_out((t - T('звука'))/0.3)
            ctx.save(); ctx.translate(540, 1260); ctx.scale(k, k); mtext(ctx, 'А-А-АУМ', 0, 0, 90, hexc('#FAF7F0')); ctx.restore()
    elif t < CB:
        # phone with the word
        ctx.save(); ctx.translate(540, 940); ctx.rotate(-0.05)
        setc(ctx, (0, 0, 0, 0.35)); rrect(ctx, -250, -420, 520, 860, 60); ctx.fill()
        setc(ctx, hexc('#1E1B1A')); rrect(ctx, -270, -440, 520, 860, 60); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -240, -400, 460, 780, 36); ctx.fill()
        setc(ctx, hexc('#D8D2C6'))
        for i in range(6): rrect(ctx, -200, -330 + i*60, 380 - (i % 3)*80, 22, 10); ctx.fill()
        k = back_out((t - tw)/0.35) if t > tw else 1e-3
        ctx.save(); ctx.translate(-10, 150); ctx.scale(k, k)
        mtext(ctx, 'ЗЕВОТА', 0, 0, 104, RED); ctx.restore()
        setc(ctx, hexc('#D8D2C6'))
        for i in range(2): rrect(ctx, -200, 230 + i*60, 300 - i*90, 22, 10); ctx.fill()
        ctx.restore()
        pop_card(ctx, 540, 270, 680, 150, tw + 0.1, t, 'ДАЖЕ СЛОВО', RED, size1=74)
    else:
        # close up: holding back a yawn
        cam(ctx, 1.55 + 0.1*smooth((t - T('тянет'))/1.2), 540, 1080, t, 2)
        room(ctx)
        y = 0.35 + 0.15*math.sin(t*3)
        person(ctx, 540, 1900, 1.0, HERO, dict(yawn=y, tear=True, brow=0.8, la=(15, 10), ra=(150, 40)))

def s4(ctx, t):  # mirror neurons
    t0 = C[3]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(C[4] - t0))), 540, 960, t, 1)
    sky(ctx, '#2B2440', '#4A3A5C')
    # person on the left yawns
    ty = T('мозг') - 0.2
    y1 = yawn_curve(t, t0 + 0.4, 2.0)
    person(ctx, 250, 1800, 0.75, P3, yawn_pose(y1, dict(look=(1, 0))))
    # brain on the right copies it
    y2 = yawn_curve(t, T('повторяет'), 1.6)
    mood = 'calm'
    brain(ctx, 760, 1040, 0.95, t, look=(-1, 0.1), mood=mood)
    if y2 > 0:  # brain yawns: big mouth over the calm one
        setc(ctx, PINK); ellipse(ctx, 760 - 19, 1040 + 85, 60, 40); ctx.fill()
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 760 - 19, 1040 + 85, 26 + 18*y2, 10 + 38*y2); ctx.fill()
    # mirror glow lines between them
    if t > ty:
        a = smooth((t - ty)/0.5)
        setc(ctx, (0.96, 0.75, 0.24, 0.8*a)); ctx.set_line_width(10); ctx.set_dash([24, 18], -t*120)
        ctx.move_to(360, 1050); ctx.curve_to(450, 950, 520, 950, 600, 1000); ctx.stroke(); ctx.set_dash([])
    pop_card(ctx, 540, 280, 900, 210, T('зеркальные') - 0.05, t, 'ЗЕРКАЛЬНЫЕ', hexc('#2F5AA8'), 'НЕЙРОНЫ', RED, size1=76, size2=76)

def s5(ctx, t):  # chimp watches TV
    t0 = C[4]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(C[5] - t0))), 540, 1000, t, 1)
    setc(ctx, hexc('#4A3A30')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#3A2C24')); ctx.rectangle(-900, 1350, 2900, 1200); ctx.fill()
    tw = T('Шимпанзе')
    tv(ctx, 540, 620, 560, 380, t, yawn_curve(t, tw + 0.3, 1.8))
    chimp(ctx, 540, 1700, 0.95, yawn_curve(t, tw + 1.6, 2.0), look=(0, -0.8))
    pop_card(ctx, 540, 240, 700, 140, t0 + 0.1, t, 'НЕ ТОЛЬКО ЛЮДИ', RED, size1=62)

def s6(ctx, t):  # dog after owner
    t0 = C[5]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(C[6] - t0))), 540, 1000, t, 1)
    room(ctx, wall='#3B4A3E', floor='#2A3530')
    td = T('хозяином') - 0.6
    y1 = yawn_curve(t, td - 0.3, 1.6)
    person(ctx, 340, 1800, 0.85, P2, yawn_pose(y1, dict(look=(1, 0.4))))
    dog(ctx, 790, 1720, 0.95, yawn_curve(t, td + 0.8, 1.6), tail=t*8)
    pop_card(ctx, 540, 260, 560, 140, T('собаки'), t, 'СОБАКИ ТОЖЕ', RED, size1=66)

def s7(ctx, t):  # psychopaths catch it less
    t0 = C[6]
    cam(ctx, lerp(1.0, 1.1, smooth((t - t0)/(C[7] - t0))), 540, 1000, t, 1)
    bus_bg(ctx); city_lights(ctx, t)
    for i, (o, x) in enumerate(((P1, 140), (P4, 940))):
        y = yawn_curve(t, t0 + 0.3 + i*0.4, 1.8) or yawn_curve(t, t0 + 2.4 + i*0.3, 1.8)
        person(ctx, x, 1800, 0.72, o, yawn_pose(y, dict(look=(1 if i == 0 else -1, 0))))
    # cold guy in the middle: never yawns, sunglasses
    person(ctx, 540, 1840, 0.85, COLD, dict(flat=True, brow=-0.6, look=(0, 0)))
    setc(ctx, hexc('#111111'))
    hy = 1840 - 0.85*(260 + 420) + 0.85*8
    rrect(ctx, 540 - 0.85*90, hy - 0.85*30, 0.85*80, 0.85*55, 14); ctx.fill()
    rrect(ctx, 540 + 0.85*10, hy - 0.85*30, 0.85*80, 0.85*55, 14); ctx.fill()
    ctx.rectangle(540 - 0.85*12, hy - 0.85*22, 0.85*24, 0.85*10); ctx.fill()
    pop_card(ctx, 540, 280, 840, 210, T('психопата') - 0.05, t, 'ЧЕРТЫ ПСИХОПАТА', hexc('#222222'), 'ЗАРАЖАЮТСЯ РЕЖЕ', RED, size1=62, size2=62)

def s8(ctx, t):  # you yawned -> all good; comment
    t0 = C[7]
    cam(ctx, lerp(1.0, 1.12, smooth((t - t0)/(DUR - t0))), 540, 1000, t, 1)
    room(ctx)
    y = yawn_curve(t, t0 + 0.1, 1.8)
    ok = T('поздравляю')
    person(ctx, 540, 1780, 1.05, HERO, yawn_pose(y, dict(smile=0.9 if t > ok else 0.0, ra=(140, 30) if t > ok and y == 0 else (15, -10))))
    if t > ok:  # confetti
        for i in range(40):
            rnd = random.Random(i)
            x = rnd.uniform(0, W); sp = rnd.uniform(300, 600); ph = rnd.uniform(0, 1)
            yy = -50 + ((t - ok)*sp + ph*300)
            if yy > H: continue
            setc(ctx, rnd.choice([YELLOW, RED, GREEN, hexc('#7FC4F0')]))
            ctx.save(); ctx.translate(x + math.sin(t*3 + i)*30, yy); ctx.rotate(t*4 + i); ctx.rectangle(-10, -5, 20, 10); ctx.fill(); ctx.restore()
    pop_card(ctx, 500, 300, 700, 150, ok, t, 'ВСЁ В ПОРЯДКЕ', GREEN, size1=70)
    if t > ok + 0.15:
        k = back_out((t - ok - 0.15)/0.35)
        ctx.save(); ctx.translate(900, 300); ctx.scale(k, k)
        setc(ctx, GREEN); circle(ctx, 0, 0, 70); ctx.fill()
        setc(ctx, (1, 1, 1, 1)); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(-32, 2); ctx.line_to(-8, 28); ctx.line_to(34, -24); ctx.stroke()
        ctx.restore()
    tc = T('Пиши')
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 560); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -372, -88, 760, 190, 50); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -100, 760, 190, 50); ctx.fill()
        ctx.move_to(-220, 85); ctx.line_to(-170, 150); ctx.line_to(-140, 85); ctx.close_path(); ctx.fill()
        mtext(ctx, 'НА КАКОЙ СЕКУНДЕ?', 0, 18, 58, hexc('#222222'))
        ctx.restore()

C = [0.0, T('Зевота') - 0.1, T('Хватит') - 0.1, T('Учёные') - 0.1, [w for w in WORDS if w['text'] == 'И'][-1]['start'] - 0.1,
     T('собаки') - 0.4, T('вот') - 0.15, T('Так') - 0.1]
CA = T('Или') - 0.1; CB = T('Уже') - 0.1
SCENES = [(C[0], C[1], s1), (C[1], C[2], s2), (C[2], CA, s3), (CA, CB, s3), (CB, C[3], s3), (C[3], C[4], s4), (C[4], C[5], s5),
          (C[5], C[6], s6), (C[6], C[7], s7), (C[7], DUR, s8)]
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
