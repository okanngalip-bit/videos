"""Тренды — тест: «Поезд ушёл на 20 секунд раньше». Фирменный плоский стиль канала."""
import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
VO_OFF = 0.4
DUR = 36.2
WORDS = [w for w in json.load(open('words.json'))['words'] if w['type'] == 'word' and w['text'] not in ('—', '-')]
for w in WORDS:
    w['start'] += VO_OFF; w['end'] += VO_OFF
KEYS = {'НАОБОРОТ?', 'ДВАДЦАТЬ', 'ДВАДЦАТЬ.', 'СЕКУНД.', 'ИЗВИНЕНИЯ', 'ЧАС?', 'ЯПОНИЯ.', 'ЧАСЫ', '2017', 'ТОКИО.'}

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

# ---------- props ----------
def train(ctx, x, y, w, doors_open=0.0, livery=hexc('#E7E2D8'), stripe=hexc('#C0392B'), windows=True, faces=None):
    setc(ctx, livery); rrect(ctx, x, y, w, 520, 40); ctx.fill()
    setc(ctx, stripe); ctx.rectangle(x, y + 380, w, 40); ctx.fill()
    setc(ctx, hexc('#9C978E')); ctx.rectangle(x, y + 500, w, 20); ctx.fill()
    if windows:
        for i in range(int(w // 300) + 1):
            wx = x + 60 + i*300
            if wx + 160 > x + w: break
            setc(ctx, hexc('#33414F')); rrect(ctx, wx, y + 80, 160, 170, 18); ctx.fill()
            setc(ctx, (1, 1, 1, 0.12)); ctx.move_to(wx+20, y+90); ctx.line_to(wx+70, y+90); ctx.line_to(wx+20, y+170); ctx.close_path(); ctx.fill()
    # door
    dx = x + w*0.5 - 110
    setc(ctx, hexc('#C9C3B8')); rrect(ctx, dx - 6, y + 70, 232, 440, 10); ctx.fill()
    gap = 110*doors_open
    setc(ctx, hexc('#1E242C')); ctx.rectangle(dx + 110 - gap, y + 76, 2*gap, 428); ctx.fill()
    setc(ctx, hexc('#DCD6CB'))
    ctx.rectangle(dx, y + 76, 110 - gap, 428); ctx.fill(); ctx.rectangle(dx + 110 + gap, y + 76, 110 - gap, 428); ctx.fill()
    setc(ctx, hexc('#33414F'))
    rrect(ctx, dx + 20 - gap, y + 110, 70, 150, 10); ctx.fill(); rrect(ctx, dx + 130 + gap, y + 110, 70, 150, 10); ctx.fill()

def wall_clock(ctx, x, y, r, sec_angle, label=None):
    setc(ctx, hexc('#2A2A2E')); circle(ctx, x, y, r + 14); ctx.fill()
    setc(ctx, hexc('#F5F1E6')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#2A2A2E'))
    for i in range(12):
        a = i/12*2*math.pi
        ctx.rectangle(x + math.sin(a)*(r - 22) - 3, y - math.cos(a)*(r - 22) - 8, 6, 16); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    # hour ~9:44
    for (ang, L, wdt, col) in ((math.radians(9*30 + 22), r*0.5, 12, hexc('#2A2A2E')), (math.radians(44*6), r*0.75, 9, hexc('#2A2A2E')), (sec_angle, r*0.85, 4, RED)):
        setc(ctx, col); ctx.set_line_width(wdt); ctx.move_to(x, y); ctx.line_to(x + math.sin(ang)*L, y - math.cos(ang)*L); ctx.stroke()
    setc(ctx, RED); circle(ctx, x, y, 10); ctx.fill()

def board(ctx, x, y, text_rows, font=None):
    setc(ctx, hexc('#1C1F24')); rrect(ctx, x, y, 520, 60 + 70*len(text_rows), 18); ctx.fill()
    ctx.select_font_face('DejaVu Sans Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(44)
    for i, (txt, col) in enumerate(text_rows):
        setc(ctx, col); ctx.move_to(x + 30, y + 80 + i*70); ctx.show_text(txt)

def tag_card(ctx, x, y, w, line1, line2, icon_col, t_in, t, col2=RED):
    k = back_out((t - t_in)/0.35)
    if t < t_in: return
    ctx.save(); ctx.translate(x + w/2, y + 90); ctx.scale(k, k); ctx.translate(-(x + w/2), -(y + 90))
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, x + 8, y + 12, w, 180, 34); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, x, y, w, 180, 34); ctx.fill()
    setc(ctx, icon_col); circle(ctx, x + 85, y + 90, 50); ctx.fill()
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(48); setc(ctx, hexc('#222222')); ctx.move_to(x + 160, y + 80); ctx.show_text(line1)
    ctx.set_font_size(52); setc(ctx, col2); ctx.move_to(x + 160, y + 145); ctx.show_text(line2)
    ctx.restore()

# ---------- backgrounds ----------
def bg_station(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1200); g.add_color_stop_rgb(0, *hexc('#3E3A44')[:3]); g.add_color_stop_rgb(1, *hexc('#5A4E48')[:3])
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 1700); ctx.fill()
    setc(ctx, hexc('#2E2B33')); ctx.rectangle(-800, -400, 2700, 220); ctx.fill()
    for i in range(-3, 10):  # ceiling lights
        setc(ctx, (1, 0.95, 0.8, 0.9)); rrect(ctx, i*240, -150, 140, 22, 10); ctx.fill()
    setc(ctx, hexc('#6E6459')); ctx.rectangle(-800, 1300, 2700, 900); ctx.fill()  # platform
    setc(ctx, YELLOW); ctx.rectangle(-800, 1300, 2700, 26); ctx.fill()  # tactile line
    setc(ctx, hexc('#5E554B'))
    for i in range(-8, 20):
        ctx.rectangle(i*120, 1330, 4, 900); ctx.fill()

def bg_office(ctx):
    setc(ctx, hexc('#4A3F3A')); ctx.rectangle(-800, -400, 2700, 2700); ctx.fill()
    setc(ctx, hexc('#3B5249')); ctx.rectangle(-800, 200, 2700, 700); ctx.fill()  # banner wall
    setc(ctx, hexc('#C9A64A')); ctx.rectangle(-800, 880, 2700, 16); ctx.fill()
    setc(ctx, hexc('#2C2523')); ctx.rectangle(-800, 1400, 2700, 900); ctx.fill()

def bg_busstop(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgb(0, *hexc('#3B4656')[:3]); g.add_color_stop_rgb(1, *hexc('#6C7480')[:3])
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 1800); ctx.fill()
    # panel blocks
    for i, (bx, bh) in enumerate(((-300, 700), (60, 900), (420, 620), (800, 820), (1180, 700))):
        setc(ctx, hexc('#4C5563')); ctx.rectangle(bx, 1300 - bh, 300, bh); ctx.fill()
        for r in range(int(bh // 110)):
            for c in range(3):
                lit = (i*7 + r*3 + c) % 5 == 0
                setc(ctx, hexc('#E9C46A') if lit else hexc('#38404B')); ctx.rectangle(bx + 30 + c*90, 1300 - bh + 40 + r*110, 50, 60); ctx.fill()
    setc(ctx, hexc('#E8EBEF')); ctx.rectangle(-800, 1300, 2700, 900); ctx.fill()  # snow
    setc(ctx, hexc('#CDD3DA')); ctx.rectangle(-800, 1500, 2700, 120); ctx.fill()  # road
    rnd = random.Random(3)
    for i in range(90):  # snowfall
        sx = (rnd.uniform(-300, 1400) + t*20*rnd.uniform(0.5, 1.5)) % 1700 - 300
        sy = (rnd.uniform(-300, 1900) + t*160*rnd.uniform(0.6, 1.4)) % 2200 - 300
        setc(ctx, (1, 1, 1, 0.85)); circle(ctx, sx, sy, rnd.uniform(4, 9)); ctx.fill()

# ---------- scenes ----------
def cam(ctx, zoom, cx, cy, t, shake=0.0, rot=0.0):
    ctx.identity_matrix(); ctx.translate(W/2 + noise1(t*4, 1)*shake, H/2 + noise1(t*4, 7)*shake)
    ctx.rotate(rot); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)

def s1(ctx, t):  # hook 0-5.3
    k = (t - 0)/5.3
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 980, t, 2)
    bg_station(ctx)
    train(ctx, -300, 780, 1700, doors_open=1.0)
    wall_clock(ctx, 820, 330, 120, math.radians(40*6 + t*6))
    m = talking(t)
    person(ctx, 420, 1560, 0.85, SALARY, dict(look=(0.3, -0.4), brow=0.8 if t > 3.2 else 0.2, la=(20, 10), ra=(150, 60), mouth=0.2))
    # question mark bob
    if t > 2.4:
        k2 = back_out((t - 2.4)/0.35)
        ctx.save(); ctx.translate(420, 1560 - 0.85*820 - 90 + math.sin(t*5)*14); ctx.scale(k2, k2)
        ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(160)
        setc(ctx, YELLOW); ctx.move_to(-45, 50); ctx.show_text('?'); ctx.restore()
    # reversed arrows at "наоборот"
    if t > 3.6:
        k3 = back_out((t - 3.6)/0.3)
        ctx.save(); ctx.translate(760, 1000); ctx.scale(k3, k3)
        setc(ctx, RED); rrect(ctx, -150, -60, 300, 120, 40); ctx.fill()
        setc(ctx, (1, 1, 1, 1)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.arc_negative(0, 0, 38, -0.3, math.pi + 0.6); ctx.stroke()
        ctx.move_to(-36, 30); ctx.line_to(-52, -4); ctx.line_to(-14, 4); ctx.close_path(); ctx.fill()
        ctx.restore()

def s2(ctx, t):  # 2017 Tokyo 5.3-10.9
    k = (t - 5.3)/5.6
    cam(ctx, lerp(1.08, 1.22, smooth(k)), lerp(520, 580, k), 900, t, 2)
    bg_station(ctx)
    train(ctx, -300, 780, 1700, doors_open=1.0)
    board(ctx, 480, 170, [('ПОЕЗД  5255', YELLOW), ('ОТПР.  9:44:40', hexc('#F2EFE8'))])
    wall_clock(ctx, 260, 330, 110, math.radians(30*6 + (t - 5.3)*6))
    for i, (px, sx) in enumerate(((150, 0.75), (870, 0.78))):
        person(ctx, px, 1540 + i*30, sx, SALARY if i == 0 else GIRL, dict(look=(0.5 if i == 0 else -0.5, 0), ra=(150, 60) if i == 0 else (20, -10)))
    # year card
    if t > 5.6:
        kk = back_out((t - 5.6)/0.35)
        ctx.save(); ctx.translate(540, 640); ctx.scale(kk, kk)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -262, -82, 540, 170, 40); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -270, -90, 540, 170, 40); ctx.fill()
        ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(70)
        setc(ctx, hexc('#222222')); ctx.move_to(-205, 25); ctx.show_text('2017')
        setc(ctx, RED); ctx.move_to(-10, 25); ctx.show_text('ТОКИО')
        ctx.restore()

def s3(ctx, t):  # driver closes doors 10.9-14.7
    k = (t - 10.9)/3.8
    cam(ctx, lerp(1.0, 1.06, smooth(k)), 560, 950, t, 2 + 4*clamp((t - 13.0)/0.3)*(1 - clamp((t - 13.6)/0.4)))
    # cab interior
    setc(ctx, hexc('#2E3442')); ctx.rectangle(-500, -400, 2100, 2800); ctx.fill()
    setc(ctx, hexc('#7FA6C4')); rrect(ctx, 80, 220, 920, 560, 40); ctx.fill()  # windshield
    setc(ctx, hexc('#9FBDD4')); ctx.move_to(80, 640); ctx.line_to(1000, 520); ctx.line_to(1000, 780); ctx.line_to(80, 780); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4C5363')); ctx.rectangle(500, 520, 60, 260); ctx.fill()
    # clock on the left wall, driver looks right (not at clock)
    sec = 20 + (t - 10.9)*1
    wall_clock(ctx, 190, 980, 105, math.radians(sec*6))
    ctx.select_font_face('DejaVu Sans Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
    setc(ctx, hexc('#1C1F24')); rrect(ctx, 60, 1120, 270, 80, 14); ctx.fill()
    setc(ctx, RED if t > 12.8 else hexc('#F2EFE8')); ctx.move_to(78, 1175); ctx.show_text('9:44:%02d' % int(min(59, 20 + max(0, t - 12.8))))
    whistle = t < 12.6
    press = smooth((t - 12.6)/0.3)
    # side panel with door button (hand reaches it)
    setc(ctx, hexc('#3B4150')); rrect(ctx, 930, 1400, 260, 260, 30); ctx.fill()
    bx, by = 1009, 1524
    setc(ctx, hexc('#222222')); circle(ctx, bx, by, 58); ctx.fill()
    setc(ctx, RED if press < 0.5 else hexc('#8E2A22')); circle(ctx, bx, by, 44); ctx.fill()
    person(ctx, 640, 1950, 1.05, DRIVER, dict(hat='cap', look=(1, -0.3), blink=whistle and (int(t*3) % 4 == 0),
                                         smile=0.6 if whistle else 0, mouth=0.0, la=(15, 10), ra=(lerp(15, 60, press), lerp(-10, 20, press))))
    setc(ctx, hexc('#3B4150')); rrect(ctx, 120, 1480, 800, 600, 40); ctx.fill()
    if whistle:  # music notes
        for i in range(3):
            ph = (t*1.2 + i/3) % 1
            setc(ctx, (1, 1, 1, 1 - ph)); ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(70)
            ctx.move_to(760 + ph*120 + i*20, 700 - ph*200); ctx.show_text('♪')
    if t > 13.0:  # door closed card
        kk = back_out((t - 13.0)/0.3)
        ctx.save(); ctx.translate(540, 300); ctx.scale(kk, kk)
        setc(ctx, RED); rrect(ctx, -330, -80, 660, 160, 40); ctx.fill()
        ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(66)
        setc(ctx, (1, 1, 1, 1)); ctx.move_to(-285, 24); ctx.show_text('ДВЕРИ ЗАКРЫТЫ')
        ctx.restore()

def s4(ctx, t):  # "Двадцать. Секунд." 14.7-16.3
    cam(ctx, lerp(1.0, 1.15, smooth((t - 14.7)/1.6)), 540, 960, t, 6)
    setc(ctx, hexc('#2A2230')); ctx.rectangle(-400, -400, 1900, 2800); ctx.fill()
    for i in range(18):  # burst rays
        a = i/18*2*math.pi + t*0.4
        setc(ctx, (0.96, 0.75, 0.24, 0.10 if i % 2 else 0.04))
        ctx.move_to(540, 960); ctx.line_to(540 + math.cos(a)*1600, 960 + math.sin(a)*1600); ctx.line_to(540 + math.cos(a + 0.17)*1600, 960 + math.sin(a + 0.17)*1600); ctx.close_path(); ctx.fill()
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    k1 = back_out((t - 14.8)/0.3)
    ctx.save(); ctx.translate(540, 880); ctx.scale(k1, k1); ctx.set_font_size(420)
    setc(ctx, (0, 0, 0, 0.35)); ctx.move_to(-232, 160); ctx.show_text('20')
    setc(ctx, YELLOW); ctx.move_to(-245, 145); ctx.show_text('20'); ctx.restore()
    k2 = back_out((t - 15.5)/0.3)
    if t > 15.5:
        ctx.save(); ctx.translate(540, 1160); ctx.scale(k2, k2); ctx.set_font_size(130)
        setc(ctx, (1, 1, 1, 1)); ctx.move_to(-265, 45); ctx.show_text('СЕКУНД'); ctx.restore()

def s5(ctx, t):  # nobody late 16.3-20.7
    k = (t - 16.3)/4.4
    cam(ctx, lerp(1.05, 1.15, smooth(k)), 540, 980, t, 2)
    setc(ctx, hexc('#4A4550')); ctx.rectangle(-500, -400, 2100, 2800); ctx.fill()  # carriage interior
    setc(ctx, hexc('#7FA6C4'))
    for wx in (40, 560):
        rrect(ctx, wx, 260, 480, 420, 30); ctx.fill()
    # moving scenery in windows
    ctx.save(); ctx.rectangle(40, 260, 1000, 420); ctx.clip()
    for i in range(8):
        px = ((i*260 - t*900) % 2100) - 300
        setc(ctx, hexc('#5E7F9C')); ctx.rectangle(px, 420, 160, 260); ctx.fill()
    ctx.restore()
    setc(ctx, hexc('#4A4550')); ctx.rectangle(520, 240, 40, 460); ctx.fill()
    setc(ctx, hexc('#7A3B3B')); rrect(ctx, -100, 1320, 1280, 180, 40); ctx.fill()  # seats
    setc(ctx, hexc('#C9C3B8')); ctx.rectangle(-100, 160, 1280, 14); ctx.fill()  # rail
    for i, (px, o) in enumerate(((210, SALARY), (540, GIRL), (870, SALARY))):
        sway = math.sin(t*3 + i)*6
        person(ctx, px + sway, 1700, 0.72, o, dict(look=(0, 0.6), la=(40, 80), ra=(40, 80), lid=0.3, smile=0.2))
        setc(ctx, hexc('#1E1E22')); rrect(ctx, px - 40 + sway, 1700 - 0.72*480, 80, 120, 12); ctx.fill()  # phones
    tag_card(ctx, 140, 300, 800, 'ОПОЗДАВШИХ', '0', GREEN, 16.5, t, col2=GREEN)
    tag_card(ctx, 140, 520, 800, 'ЖАЛОБ', '0', YELLOW, 17.45, t, col2=GREEN)
    tag_card(ctx, 140, 740, 800, 'СЛЕДУЮЩИЙ ПОЕЗД', 'ЧЕРЕЗ 4 МИН', hexc('#5E7F9C'), 18.6, t, col2=hexc('#2F6B4F'))

def s6(ctx, t):  # apology 20.7-26.5
    k = (t - 20.7)/5.8
    cam(ctx, lerp(1.0, 1.18, smooth(k)), 540, lerp(1000, 940, k), t, 2)
    bg_office(ctx)
    # banner text
    ctx.select_font_face('DejaVu Sans Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(56)
    setc(ctx, hexc('#E8E2D2')); ctx.move_to(150, 330); ctx.show_text('ПРЕСС-КОНФЕРЕНЦИЯ')
    # bow cycle: bows deeply at "Приносим" ~23.5
    bow = smooth((t - 23.3)/0.6)*(1 - smooth((t - 26.0)/0.4))
    person(ctx, 540, 1480, 1.0, BOSS, dict(fbow=bow, look=(0, 0.5 + bow*0.5), brow=0.6, la=(10, 0), ra=(10, 0),
                                         mouth=0, lid=min(1.0, 0.3 + 1.4*bow)))
    # podium in front
    setc(ctx, hexc('#6B4A33')); rrect(ctx, 300, 1180, 480, 420, 20); ctx.fill()
    setc(ctx, hexc('#C9A64A')); circle(ctx, 540, 1330, 60); ctx.fill()
    setc(ctx, hexc('#222222')); ctx.set_line_width(10); ctx.move_to(500, 1180); ctx.line_to(470, 1080); ctx.stroke()
    circle(ctx, 465, 1070, 20); ctx.fill()
    # camera flashes
    rnd = random.Random(int(t*6))
    for i in range(3):
        if rnd.random() < 0.35:
            fx, fy = rnd.uniform(-100, 1180), rnd.uniform(1500, 1900)
            g = cairo.RadialGradient(fx, fy, 0, fx, fy, 260); g.add_color_stop_rgba(0, 1, 1, 1, 0.9); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            ctx.set_source(g); circle(ctx, fx, fy, 260); ctx.fill()
    # reporters silhouettes
    for i, px in enumerate((-60, 260, 820, 1140)):
        setc(ctx, hexc('#1A1618')); circle(ctx, px, 1800, 110); ctx.fill(); rrect(ctx, px - 150, 1860, 300, 300, 80); ctx.fill()
    # statement card
    if t > 23.0:
        kk = back_out((t - 23.0)/0.4)
        ctx.save(); ctx.translate(540, 300); ctx.scale(kk, kk)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -412, -118, 840, 250, 36); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -420, -130, 840, 250, 36); ctx.fill()
        setc(ctx, RED); rrect(ctx, -420, -130, 840, 60, 36); ctx.fill(); ctx.rectangle(-420, -100, 840, 30); ctx.fill()
        ctx.select_font_face('DejaVu Sans Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(32)
        setc(ctx, (1, 1, 1, 1)); ctx.move_to(-380, -88); ctx.show_text('ОФИЦИАЛЬНОЕ ЗАЯВЛЕНИЕ')
        ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
        setc(ctx, hexc('#222222')); ctx.move_to(-380, 10); ctx.show_text('ПРИНОСИМ ГЛУБОЧАЙШИЕ')
        ctx.move_to(-380, 75); ctx.show_text('ИЗВИНЕНИЯ…')
        ctx.restore()

def s7(ctx, t):  # bus stop 26.5-31.8
    k = (t - 26.5)/5.3
    cam(ctx, lerp(1.0, 1.15, smooth(k)), 540, 1000, t, 2)
    bg_busstop(ctx, t)
    # shelter
    setc(ctx, hexc('#3A4A5A')); ctx.rectangle(120, 700, 20, 820); ctx.fill(); ctx.rectangle(940, 700, 20, 820); ctx.fill()
    setc(ctx, hexc('#4C6A86')); rrect(ctx, 80, 660, 920, 70, 14); ctx.fill()
    setc(ctx, (0.75, 0.85, 0.95, 0.25)); ctx.rectangle(140, 730, 800, 600); ctx.fill()
    setc(ctx, hexc('#F4F4F4')); rrect(ctx, 80, 640, 920, 30, 14); ctx.fill()  # snow on roof
    # sign
    setc(ctx, hexc('#2F6B4F')); rrect(ctx, 760, 760, 160, 160, 20); ctx.fill()
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(100); setc(ctx, (1, 1, 1, 1)); ctx.move_to(785, 880); ctx.show_text('A')
    shiver = math.sin(t*40)*3
    person(ctx, 450 + shiver, 1560, 0.85, VASYA, dict(hat='ushanka', look=(1, 0), flat=True, lid=0.35, la=(25, 70), ra=(25, 70)))
    # snow pile on hat grows
    setc(ctx, (1, 1, 1, 1)); ellipse(ctx, 450 + shiver, 1560 - 0.85*(260 + 420 + 150), 60 + 40*k, 18 + 10*k); ctx.fill()
    tag_card(ctx, 140, 160, 800, 'АВТОБУС', 'ОПОЗДАНИЕ 60 МИН', RED, 28.9, t)
    # bus arrives at 30.4
    if t > 30.2:
        bx = lerp(1500, 620, smooth((t - 30.2)/0.9))
        setc(ctx, hexc('#E3B53B')); rrect(ctx, bx, 1060, 1000, 460, 50); ctx.fill()
        setc(ctx, hexc('#33414F'))
        for i in range(3): rrect(ctx, bx + 60 + i*300, 1110, 220, 170, 16); ctx.fill()
        setc(ctx, hexc('#1C1C1C')); circle(ctx, bx + 200, 1520, 70); ctx.fill(); circle(ctx, bx + 800, 1520, 70); ctx.fill()

def s8(ctx, t):  # ending 31.8-36.2
    k = (t - 31.8)/4.4
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 960, t, 1)
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgb(0, *hexc('#F2B279')[:3]); g.add_color_stop_rgb(1, *hexc('#E8D3B0')[:3])
    ctx.set_source(g); ctx.rectangle(-400, -400, 1900, 2800); ctx.fill()
    setc(ctx, hexc('#D9483B')); circle(ctx, 540, 640, 200); ctx.fill()  # sun
    setc(ctx, hexc('#7C8AA0')); ctx.move_to(-100, 1150); ctx.line_to(540, 600); ctx.line_to(1180, 1150); ctx.close_path(); ctx.fill()  # mountain
    setc(ctx, hexc('#F4F4F4')); ctx.move_to(400, 720); ctx.line_to(540, 600); ctx.line_to(680, 720); ctx.line_to(610, 700); ctx.line_to(540, 740); ctx.line_to(470, 700); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5C6E53')); ctx.rectangle(-400, 1150, 1900, 1200); ctx.fill()
    setc(ctx, hexc('#4B4B4B')); ctx.rectangle(-400, 1330, 1900, 40); ctx.fill()
    # bullet train passes
    tx = lerp(1400, -1800, smooth((t - 32.0)/2.6))
    setc(ctx, hexc('#F5F2EA')); ctx.move_to(tx, 1330); ctx.curve_to(tx + 40, 1160, tx + 180, 1130, tx + 380, 1130); ctx.line_to(tx + 2400, 1130); ctx.line_to(tx + 2400, 1330); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2F5AA8')); ctx.rectangle(tx + 120, 1270, 2300, 26); ctx.fill()
    setc(ctx, hexc('#33414F'))
    for i in range(12): rrect(ctx, tx + 420 + i*170, 1170, 110, 60, 12); ctx.fill()
    for i in range(6):  # speed lines
        setc(ctx, (1, 1, 1, 0.5)); ctx.rectangle(tx + 2450 + i*60, 1150 + i*28, 200 + i*40, 8); ctx.fill()

SCENES = [(0.0, 5.3, s1), (5.3, 10.9, s2), (10.9, 14.7, s3), (14.7, 16.3, s4), (16.3, 20.7, s5),
          (20.7, 26.5, s6), (26.5, 31.8, s7), (31.8, 36.2, s8)]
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
