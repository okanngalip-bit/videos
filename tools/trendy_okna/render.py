"""Тренды: «Почему окна в самолёте круглые». Фирменный плоский стиль канала."""
import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
VO_OFF = 0.4
DUR = 48.0
WORDS = [w for w in json.load(open('words.json'))['words'] if w['type'] == 'word' and w['text'] not in ('—', '-')]
for w in WORDS:
    w['start'] += VO_OFF; w['end'] += VO_OFF
KEYS = {'КРУГЛЫЕ,', 'КВАДРАТНЫЕ?', 'КВАДРАТНЫМИ.', 'БЕДОЙ.', 'КОМЕТ', 'КОМЕТА', 'РАЗВАЛИВАЮТСЯ', 'ЛОПАЕТСЯ.', 'ТРЕЩИНА', 'УГЛА', 'ОДНУ', 'ТОЧКУ,', 'УСТАЁТ', 'УГЛОВ', 'НЕТ', 'ДОРОГО.', 'ВОДОЙ'}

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

def win_path(ctx, cx, cy, w, h, shape):
    if shape == 'square': ctx.new_path(); ctx.rectangle(cx - w/2, cy - h/2, w, h)
    else: ctx.new_path(); rrect(ctx, cx - w/2, cy - h/2, w, h, min(w, h)*0.48)

def airliner(ctx, x, y, L, shape='square', body=hexc('#F2EFE8'), stripe=hexc('#2F5AA8'), split=0.0, tilt=0.0):
    """side view, nose to the right. (x,y)=fuselage top-left. Height ~ L*0.11"""
    Hh = L*0.11
    def part(a, b, nose=False, tail=False):
        ctx.new_path()
        ctx.move_to(x + a, y)
        if nose:
            ctx.line_to(x + b - Hh*1.2, y); ctx.curve_to(x + b - Hh*0.2, y, x + b, y + Hh*0.55, x + b, y + Hh*0.7)
            ctx.curve_to(x + b, y + Hh*0.9, x + b - Hh*0.4, y + Hh, x + b - Hh*1.2, y + Hh)
        else:
            ctx.line_to(x + b, y); ctx.line_to(x + b, y + Hh)
        if tail:
            ctx.line_to(x + Hh*1.4, y + Hh); ctx.curve_to(x + Hh*0.6, y + Hh*0.9, x, y + Hh*0.5, x - Hh*0.1, y + Hh*0.15)
            ctx.line_to(x, y)
        else:
            ctx.line_to(x + a, y + Hh)
        ctx.close_path()
    cut = L*0.45
    # wing (behind fuselage)
    setc(ctx, hexc('#9CA3AD')); ctx.move_to(x + L*0.36, y + Hh*0.7); ctx.line_to(x + L*0.58, y + Hh*0.7); ctx.line_to(x + L*0.44, y + Hh*1.9); ctx.line_to(x + L*0.34, y + Hh*1.9); ctx.close_path(); ctx.fill()
    for i, (a, b, nose, tail) in enumerate(((0, cut, False, True), (cut, L, True, False))):
        ctx.save()
        if split > 0:
            px, py = x + cut, y + Hh/2
            ctx.translate(px, py); ctx.rotate((-1 if i == 0 else 1)*split*0.35); ctx.translate(-px + (-1 if i == 0 else 1)*split*60, -py + split*40)
        # tail fin on rear part
        if i == 0:
            setc(ctx, body); ctx.move_to(x + Hh*0.2, y + 4); ctx.line_to(x - Hh*0.3, y - Hh*1.1); ctx.line_to(x + Hh*0.5, y - Hh*1.1); ctx.line_to(x + Hh*1.8, y + 4); ctx.close_path(); ctx.fill()
            setc(ctx, stripe); ctx.move_to(x - Hh*0.15, y - Hh*0.75); ctx.line_to(x - Hh*0.3, y - Hh*1.1); ctx.line_to(x + Hh*0.5, y - Hh*1.1); ctx.line_to(x + Hh*0.75, y - Hh*0.75); ctx.close_path(); ctx.fill()
        setc(ctx, body); part(a, b, nose, tail); ctx.fill()
        ctx.save(); part(a, b, nose, tail); ctx.clip()
        setc(ctx, stripe); ctx.rectangle(x - 50, y + Hh*0.62, L + 100, Hh*0.1); ctx.fill()
        setc(ctx, hexc('#CFCAC0')); ctx.rectangle(x - 50, y + Hh*0.78, L + 100, Hh*0.3); ctx.fill()
        ctx.restore()
        # windows
        ww = Hh*0.2
        for k in range(40):
            wx = x + Hh*1.8 + k*ww*1.9
            if wx > x + L - Hh*1.5: break
            if not (a + 10 < wx - x < b - 10): continue
            setc(ctx, hexc('#33414F')); win_path(ctx, wx, y + Hh*0.38, ww, ww*(1.1 if shape == 'square' else 1.35), shape); ctx.fill()
        if i == 1:  # cockpit
            setc(ctx, hexc('#33414F')); ctx.move_to(x + L - Hh*1.05, y + Hh*0.22); ctx.line_to(x + L - Hh*0.45, y + Hh*0.3); ctx.line_to(x + L - Hh*0.35, y + Hh*0.45); ctx.line_to(x + L - Hh*1.05, y + Hh*0.45); ctx.close_path(); ctx.fill()
        ctx.restore()

def cabin_wall(ctx, t, shape, cx=540, cy=760, w=440, h=None, skyc=('#5FA3D6', '#CFE6F5'), clouds=True, glow=None):
    h = h or (w*1.0 if shape == 'square' else w*1.35)
    setc(ctx, hexc('#D8D2C6')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#C9C2B4')); ctx.rectangle(-900, 1250, 2900, 1200); ctx.fill()
    # frame
    setc(ctx, hexc('#B9B2A3')); win_path(ctx, cx, cy, w + 90, h + 90, shape); ctx.fill()
    setc(ctx, hexc('#EDE8DE')); win_path(ctx, cx, cy, w + 40, h + 40, shape); ctx.fill()
    ctx.save(); win_path(ctx, cx, cy, w, h, shape); ctx.clip()
    sky(ctx, skyc[0], skyc[1], cy - h/2, cy + h/2)
    if clouds:
        for i in range(4):
            px = ((i*260 - t*120) % 1100) + cx - 600
            cloud(ctx, px, cy + h*0.15 + (i % 2)*60, 0.9)
    ctx.restore()
    if glow:
        setc(ctx, glow); ctx.set_line_width(18); win_path(ctx, cx, cy, w + 20, h + 20, shape); ctx.stroke()

def s1(ctx, t):  # 0-3.5 hook: passenger at round window, "?"
    cam(ctx, lerp(1.0, 1.1, smooth(t/3.5)), 540, 960, t, 2)
    cabin_wall(ctx, t, 'round', cx=640, cy=700, w=380)
    # seat back
    setc(ctx, hexc('#2F5AA8')); rrect(ctx, -60, 980, 520, 900, 80); ctx.fill()
    setc(ctx, hexc('#3B6BC0')); rrect(ctx, -40, 900, 480, 140, 60); ctx.fill()
    person(ctx, 300, 1900, 0.95, PASS, dict(look=(1, -0.3), la=(15, 10), ra=(150, 60), brow=0.6 if t > 1.6 else 0.0))
    if t > 1.0:
        k = back_out((t - 1.0)/0.35)
        ctx.save(); ctx.translate(300, 820 + math.sin(t*5)*12); ctx.scale(k, k)
        mtext(ctx, '?', 0, 55, 170, YELLOW); ctx.restore()
    # square window icon crossed at "квадратные"
    if t > 2.6:
        k = back_out((t - 2.6)/0.3)
        ctx.save(); ctx.translate(880, 1150); ctx.scale(k, k)
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -110, -110, 220, 220, 30); ctx.fill()
        setc(ctx, hexc('#33414F')); ctx.rectangle(-60, -60, 120, 120); ctx.fill()
        setc(ctx, RED); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-80, -80); ctx.line_to(80, 80); ctx.stroke(); ctx.move_to(80, -80); ctx.line_to(-80, 80); ctx.stroke()
        ctx.restore()

def s2(ctx, t):  # 3.5-7.7 square windows once; "бедой"
    k = (t - 3.5)/4.2
    dark = smooth((t - 6.6)/0.5)
    cam(ctx, lerp(1.0, 1.15, smooth(k)), 540, 900, t, 2 + 8*dark*(1 - smooth((t - 7.3)/0.3)))
    cabin_wall(ctx, t, 'square', cx=540, cy=760, w=520)
    pop_card(ctx, 540, 260, 620, 150, 3.7, t, 'КОГДА-ТО', hexc('#222222'))
    if dark > 0:
        setc(ctx, (0.35, 0.02, 0.02, 0.45*dark)); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
        setc(ctx, RED); circle(ctx, 540 + 260, 760 - 260, 40*back_out((t - 6.6)/0.3)); ctx.fill()
        mtext(ctx, '!', 540 + 260, 760 - 232, 70*min(1, back_out((t - 6.6)/0.3)), (1, 1, 1, 1))

def s3(ctx, t):  # 7.7-17.2 Comet 1952
    k = (t - 7.7)/9.5
    zin = smooth((t - 15.4)/0.8)
    cam(ctx, lerp(1.0, 1.08, smooth(k)) + 0.9*zin, lerp(540, 520, zin), lerp(980, 1050, zin), t, 1.5)
    sky(ctx, '#3E78B4', '#F2C79A')
    rnd = random.Random(4)
    for i in range(7):
        cloud(ctx, ((rnd.uniform(-300, 1300) - t*140) % 1800) - 400, rnd.uniform(200, 1700), rnd.uniform(0.6, 1.3), (1, 1, 1, 0.55))
    bob = math.sin(t*1.6)*10
    airliner(ctx, 20, 980 + bob, 1040, 'square')
    if t < 15.35: pop_card(ctx, 540, 330, 420, 170, 7.8, t, '1952', hexc('#222222'), size1=110)
    if t < 15.35: pop_card(ctx, 540, 660, 940, 220, 9.9, t, '«КОМЕТ»', RED, 'ПЕРВЫЙ РЕАКТИВНЫЙ ЛАЙНЕР', hexc('#222222'), size1=72, size2=52)
    if t > 15.4:  # highlight square windows
        a = smooth((t - 15.5)/0.3)
        Hh = 1040*0.11; ww = Hh*0.2
        setc(ctx, (0.96, 0.75, 0.24, a)); ctx.set_line_width(5)
        for kk in range(4, 9):
            wx = 20 + Hh*1.8 + kk*ww*1.9
            win_path(ctx, wx, 980 + bob + Hh*0.38, ww + 10, ww*1.1 + 10, 'square'); ctx.stroke()

def s4(ctx, t):  # 17.2-22.3 1954 breakups
    k = (t - 17.2)/5.1
    sp = smooth((t - 20.0)/1.2)
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 960, t, 2 + 10*smooth((t - 20.0)/0.2)*(1 - smooth((t - 21.0)/0.6)))
    sky(ctx, '#2A2F45', '#7A5A5E')
    rnd = random.Random(8)
    for i in range(6):
        cloud(ctx, ((rnd.uniform(-300, 1300) - t*160) % 1800) - 400, rnd.uniform(200, 1700), rnd.uniform(0.6, 1.3), (0.8, 0.8, 0.9, 0.25))
    airliner(ctx, 40, 1000 + sp*120, 1000, 'square', split=sp)
    if sp > 0:  # debris bits
        for i in range(10):
            r2 = random.Random(i)
            dx = r2.uniform(-1, 1)*300*sp; dy = r2.uniform(-0.4, 1)*300*sp + 200*sp*sp
            setc(ctx, hexc('#CFCAC0')); ctx.save(); ctx.translate(490 + dx, 1060 + dy); ctx.rotate(t*3 + i); ctx.rectangle(-10, -6, 20, 12); ctx.fill(); ctx.restore()
    pop_card(ctx, 540, 330, 420, 170, 17.3, t, '1954', hexc('#222222'), size1=110)
    pop_card(ctx, 540, 600, 820, 220, 18.5, t, '2 КАТАСТРОФЫ', RED, 'ЗА 3 МЕСЯЦА', hexc('#222222'), size1=72, size2=60)

def s5(ctx, t):  # 22.3-31.0 water tank test
    k = (t - 22.3)/8.7
    burst = smooth((t - 30.15)/0.15)
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 960, t, 2 + 14*burst*(1 - smooth((t - 30.8)/0.2)))
    setc(ctx, hexc('#4A4550')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()  # hangar
    setc(ctx, hexc('#3B3741'))
    for i in range(-3, 8): ctx.rectangle(i*220, -400, 18, 2800); ctx.fill()
    for i in range(-3, 8):
        setc(ctx, (1, 0.95, 0.8, 0.9)); rrect(ctx, i*220 + 40, -120, 140, 22, 10); ctx.fill()
    # tank
    setc(ctx, hexc('#6E6A72')); rrect(ctx, 20, 560, 1040, 700, 30); ctx.fill()
    lvl = 820 - 160*smooth((t - 22.6)/1.5)
    setc(ctx, hexc('#4D8FC0')); ctx.rectangle(40, max(lvl, 580), 1000, 1240 - max(lvl, 580)); ctx.fill()
    # fuselage inside (lowered)
    fy = lerp(380, 780, smooth((t - 22.5)/1.4))
    pump = 1 + 0.015*math.sin(t*9)*(t > 25.4)
    ctx.save(); ctx.translate(540, fy + 60); ctx.scale(pump, pump); ctx.translate(-540, -fy - 60)
    airliner(ctx, 120, fy, 860, 'square', split=0.0)
    ctx.restore()
    if t < 24.2:  # crane cables
        setc(ctx, hexc('#222222')); ctx.set_line_width(6)
        for cx in (360, 760): ctx.move_to(cx, -400); ctx.line_to(cx, fy); ctx.stroke()
    # water surface shine
    setc(ctx, (1, 1, 1, 0.18)); ctx.rectangle(40, max(lvl, 580), 1000, 14); ctx.fill()
    setc(ctx, (0.3, 0.56, 0.75, 0.35)); ctx.rectangle(40, max(lvl, 580), 1000, 1240 - max(lvl, 580)); ctx.fill()
    # gauge with pulsing needle
    gx, gy = 840, 330
    setc(ctx, hexc('#2A2A2E')); circle(ctx, gx, gy, 130); ctx.fill()
    setc(ctx, hexc('#F5F1E6')); circle(ctx, gx, gy, 112); ctx.fill()
    setc(ctx, RED); ctx.new_path(); ctx.arc(gx, gy, 95, math.radians(-20), math.radians(40)); ctx.set_line_width(14); ctx.stroke()
    ang = math.radians(-120 + 140*(0.5 + 0.5*math.sin((t - 25.4)*5)) if t > 25.4 else -120)
    if burst > 0: ang = math.radians(60)
    setc(ctx, hexc('#2A2A2E')); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(gx, gy); ctx.line_to(gx + math.cos(ang)*90, gy + math.sin(ang)*90); ctx.stroke()
    circle(ctx, gx, gy, 12); ctx.fill()
    # cycles counter
    cnt = 0 if t < 25.4 else int((t - 25.4)**2*90)
    setc(ctx, hexc('#1C1F24')); rrect(ctx, 60, 260, 420, 140, 20); ctx.fill()
    ctx.select_font_face('DejaVu Sans Mono', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(34)
    setc(ctx, hexc('#F2EFE8')); ctx.move_to(85, 310); ctx.show_text('ЦИКЛЫ')
    ctx.set_font_size(60); setc(ctx, YELLOW if burst < 0.5 else RED); ctx.move_to(85, 380); ctx.show_text('%05d' % min(cnt, 99999))
    # engineers at the bottom
    person(ctx, 140, 1440, 0.5, ENGINEER, dict(look=(0.6, -0.6), la=(15, 10), ra=(150, 50), brow=1.0 if burst > 0 else 0.2, mouth=0.8*burst, sweat=burst > 0))
    person(ctx, 940, 1440, 0.48, ENGINEER2, dict(look=(-0.6, -0.6), la=(150, 50), ra=(15, 10), brow=1.0 if burst > 0 else 0.0, mouth=0.8*burst))
    if burst > 0:  # burst splash
        ctx.save(); ctx.translate(560, fy + 40)
        for i in range(14):
            a = i/14*2*math.pi
            L = 40 + 200*burst
            setc(ctx, (1, 1, 1, 0.9*(1 - smooth((t - 30.4)/0.6)))); ctx.set_line_width(14)
            ctx.move_to(math.cos(a)*30, math.sin(a)*30); ctx.line_to(math.cos(a)*L, math.sin(a)*L); ctx.stroke()
        ctx.restore()
        pop_card(ctx, 540, 470, 520, 150, 30.2, t, 'ТРЕСК!', RED, size1=90, bg=hexc('#FAF7F0'))

def stress_lines(ctx, cx, cy, w, h, shape, t, n=9):
    """flow lines of load around the window: around corners they bunch, around round they spread evenly"""
    ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        off = (i - (n - 1)/2)*48
        ph = (t*1.5 + i*0.13) % 1
        col = (0.96, 0.75, 0.24, 0.85)
        setc(ctx, col)
        if abs(off) > w/2 + 10:
            ctx.move_to(cx + off, -400); ctx.line_to(cx + off, 2400); ctx.stroke(); continue
        side = 1 if off >= 0 else -1
        if shape == 'square':
            ex = cx + side*(w/2 + 6 + abs(off)*0.06)
            ctx.move_to(cx + off, -400); ctx.line_to(cx + off, cy - h/2 - 160 + abs(off)*0.3)
            ctx.curve_to(cx + off, cy - h/2 - 20, ex, cy - h/2 - 20, ex, cy - h/2 + 6)
            ctx.line_to(ex, cy + h/2 - 6); ctx.curve_to(ex, cy + h/2 + 20, cx + off, cy + h/2 + 20, cx + off, cy + h/2 + 160 - abs(off)*0.3)
            ctx.line_to(cx + off, 2400); ctx.stroke()
        else:
            rr = w/2 + 30 + abs(off)*0.9
            ctx.move_to(cx + off, -400); ctx.line_to(cx + off, cy - h/2 - 200)
            ctx.curve_to(cx + off, cy - h/2 - 60, cx + side*rr, cy - h/2, cx + side*rr, cy)
            ctx.curve_to(cx + side*rr, cy + h/2, cx + off, cy + h/2 + 60, cx + off, cy + h/2 + 200)
            ctx.line_to(cx + off, 2400); ctx.stroke()

def s6(ctx, t):  # 31.0-37.7 crack from corner, stress concentrates
    k = (t - 31.0)/6.7
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 900, t, 2)
    setc(ctx, hexc('#B7B9BE')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()  # metal skin
    setc(ctx, hexc('#A6A8AE'))
    for i in range(-5, 12):
        for j in range(-3, 20):
            circle(ctx, i*120 + 60, j*120 + 60, 6); ctx.fill()  # rivets
    cx, cy, w, h = 540, 860, 460, 460
    if t > 32.6:
        a = smooth((t - 32.6)/0.6)
        ctx.save(); ctx.push_group(); stress_lines(ctx, cx, cy, w, h, 'square', t); ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    setc(ctx, hexc('#8E9096')); win_path(ctx, cx, cy, w + 50, h + 50, 'square'); ctx.fill()
    setc(ctx, hexc('#33414F')); win_path(ctx, cx, cy, w, h, 'square'); ctx.fill()
    # hot spot at corner
    hx, hy = cx + w/2 + 25, cy - h/2 - 25
    if t > 33.0:
        pulse = 0.7 + 0.3*math.sin(t*10)
        g = cairo.RadialGradient(hx, hy, 0, hx, hy, 170*smooth((t - 33.0)/0.5))
        g.add_color_stop_rgba(0, 0.85, 0.28, 0.23, 0.95*pulse); g.add_color_stop_rgba(1, 0.85, 0.28, 0.23, 0)
        ctx.set_source(g); circle(ctx, hx, hy, 170); ctx.fill()
    # crack grows from corner
    grow = smooth((t - 31.0)/1.4)
    pts = [(0, 0), (40, -30), (70, -90), (120, -110), (150, -180), (210, -220), (240, -300)]
    n = 1 + int(grow*(len(pts) - 1))
    setc(ctx, hexc('#141414')); ctx.set_line_width(9); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(hx, hy)
    for (px, py) in pts[1:n]: ctx.line_to(hx + px*0.9, hy + py*0.9)
    ctx.stroke()
    pop_card(ctx, 540, 1250, 880, 150, 33.0, t, 'ВСЯ НАГРУЗКА — В УГОЛ', hexc('#222222'), size1=54)
    pop_card(ctx, 540, 260, 700, 150, 35.4, t, 'МЕТАЛЛ УСТАЁТ', RED, size1=66)

def s7(ctx, t):  # 37.7-42.0 round window: even spread
    k = (t - 37.7)/4.3
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 900, t, 1.5)
    setc(ctx, hexc('#B7B9BE')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#A6A8AE'))
    for i in range(-5, 12):
        for j in range(-3, 20):
            circle(ctx, i*120 + 60, j*120 + 60, 6); ctx.fill()
    cx, cy, w, h = 540, 860, 400, 540
    a = smooth((t - 39.5)/0.6)
    if a > 0:
        ctx.save(); ctx.push_group()
        stress_lines(ctx, cx, cy, w, h, 'round', t)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    setc(ctx, hexc('#8E9096')); win_path(ctx, cx, cy, w + 50, h + 50, 'round'); ctx.fill()
    setc(ctx, hexc('#5FA3D6')); win_path(ctx, cx, cy, w, h, 'round'); ctx.fill()
    ctx.save(); win_path(ctx, cx, cy, w, h, 'round'); ctx.clip(); cloud(ctx, cx - 140 - (t - 37.7)*30, cy + 120, 1.0); ctx.restore()
    if t > 38.4:
        g = back_out((t - 38.4)/0.35)
        ctx.save(); ctx.translate(cx + 250, cy - 300); ctx.scale(g, g)
        setc(ctx, GREEN); circle(ctx, 0, 0, 70); ctx.fill()
        setc(ctx, (1, 1, 1, 1)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(-30, 0); ctx.line_to(-8, 24); ctx.line_to(32, -22); ctx.stroke(); ctx.restore()
    pop_card(ctx, 540, 260, 640, 150, 38.4, t, 'УГЛОВ НЕТ', GREEN, size1=72)

def s8(ctx, t):  # 42.0-end: modern cabin, sunset
    k = (t - 42.0)/(DUR - 42.0)
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 900, t, 1)
    cabin_wall(ctx, t, 'round', cx=360, cy=720, w=300, skyc=('#E58A5C', '#F6D29A'))
    # second window
    setc(ctx, hexc('#B9B2A3')); win_path(ctx, 860, 720, 390, 495, 'round'); ctx.fill()
    setc(ctx, hexc('#EDE8DE')); win_path(ctx, 860, 720, 340, 445, 'round'); ctx.fill()
    ctx.save(); win_path(ctx, 860, 720, 300, 405, 'round'); ctx.clip(); sky(ctx, '#E58A5C', '#F6D29A', 517, 923)
    setc(ctx, hexc('#F4BE3C')); circle(ctx, 880, 800, 70); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#2F5AA8')); rrect(ctx, 380, 1020, 600, 900, 80); ctx.fill()
    setc(ctx, hexc('#3B6BC0')); rrect(ctx, 400, 940, 560, 140, 60); ctx.fill()
    person(ctx, 660, 1900, 0.95, PASS, dict(look=(-1, -0.4), la=(15, 10), ra=(15, 10), smile=0.5))
    pop_card(ctx, 540, 260, 820, 210, 43.7, t, 'УРОК', hexc('#222222'), 'ЦЕНОЙ ЖИЗНЕЙ', RED, size1=66, size2=66)

SCENES = [(0.0, 3.5, s1), (3.5, 7.7, s2), (7.7, 17.2, s3), (17.2, 22.3, s4), (22.3, 31.0, s5),
          (31.0, 37.7, s6), (37.7, 42.0, s7), (42.0, DUR, s8)]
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
