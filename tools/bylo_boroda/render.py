"""Было дело — «Налог на бороду» (1698–1705). Фирменный плоский стиль канала."""
import cairo, math, json, sys, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
VO_OFF = 0.4
DUR = 36.8
WORDS = [w for w in json.load(open('words.json'))['words'] if w['type'] == 'word' and w['text'] not in ('—', '-')]
for w in WORDS:
    w['start'] += VO_OFF; w['end'] += VO_OFF
KEYS = {'НАЛОГ', 'БОРОДУ', 'ПЁТР', 'ПЕРВЫЙ', 'НОЖНИЦЫ', 'БОРОДЫ', 'УКАЗ', 'ПЛАТИ', 'СТО', 'КОПЕЙКУ', 'ДЕНЬГИ', 'ВЗЯТЫ', 'ПОБРЕЮТ', 'ЕКАТЕРИНЕ', 'ВТОРОЙ', 'ДЕЛО'}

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
COPPER = hexc('#C7783E'); COPPER_D = hexc('#8E4F25'); GOLD = hexc('#D9A93A')

def font_face(ctx, size, mono=False):
    ctx.select_font_face('DejaVu Sans Mono' if mono else 'Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
def ctext(ctx, x, y, txt, size, col, mono=False):
    font_face(ctx, size, mono); ext = ctx.text_extents(txt)
    setc(ctx, col); ctx.move_to(x - ext.width/2 - ext.x_bearing, y); ctx.show_text(txt)

# ---------- character ----------
def person(ctx, x, y, s, outfit, pose=None):
    """feet at (x,y). round head, blocky dark hair, wide white eyes, no outlines"""
    p = dict(la=(15, 10), ra=(15, -10), look=(0, 0), mouth=0.0, brow=0.0, hat=None, lid=0.0,
             smile=0.0, sweat=False, blink=False, beard=None, stache=False, run=0.0, flip=1)
    if pose: p.update(pose)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*p['flip'], s)
    kind = outfit.get('kind', 'legs')
    if kind == 'legs':
        for i, dx in enumerate((-50, 50)):
            sw = math.sin(p['run'])*40*(1 if i else -1)
            setc(ctx, outfit['pants']); rrect(ctx, dx-34 + sw*0.3, -270, 68, 260, 26); ctx.fill()
            setc(ctx, outfit['shoes']); rrect(ctx, dx-42 + sw, -38, 92, 40, 18); ctx.fill()
    elif kind == 'robe':
        setc(ctx, outfit['shoes']); rrect(ctx, -110, -36, 92, 38, 16); ctx.fill(); rrect(ctx, 20, -36, 92, 38, 16); ctx.fill()
        setc(ctx, outfit['top']); ctx.move_to(-120, -280); ctx.line_to(120, -280); ctx.line_to(150, -20); ctx.line_to(-150, -20); ctx.close_path(); ctx.fill()
        setc(ctx, outfit.get('trim', GOLD)); ctx.rectangle(-12, -280, 24, 262); ctx.fill(); ctx.rectangle(-150, -46, 300, 26); ctx.fill()
    elif kind == 'dress':
        setc(ctx, outfit['top']); ctx.move_to(-110, -300); ctx.line_to(110, -300); ctx.curve_to(200, -150, 260, -40, 270, 0)
        ctx.line_to(-270, 0); ctx.curve_to(-260, -40, -200, -150, -110, -300); ctx.close_path(); ctx.fill()
        setc(ctx, outfit.get('trim', GOLD)); ctx.move_to(-30, -280); ctx.line_to(30, -280); ctx.line_to(90, 0); ctx.line_to(-90, 0); ctx.close_path(); ctx.fill()
    ctx.translate(0, -260)
    setc(ctx, outfit['top']); rrect(ctx, -120, -300, 240, 320, 60); ctx.fill()
    if outfit.get('belt'):
        setc(ctx, outfit['belt']); ctx.rectangle(-120, -40, 240, 26); ctx.fill()
    if outfit.get('buttons'):
        setc(ctx, outfit['buttons'])
        for by in range(-270, 0, 50): circle(ctx, 0, by, 9); ctx.fill()
    if outfit.get('sash'):
        setc(ctx, outfit['sash']); ctx.move_to(-110, -280); ctx.line_to(-70, -290); ctx.line_to(110, -20); ctx.line_to(70, -10); ctx.close_path(); ctx.fill()
    def arm(side, ang):
        sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
        ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
        hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        setc(ctx, outfit.get('sleeve', outfit['top'])); ctx.set_line_width(60)
        ctx.move_to(sx, -262); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        if outfit.get('cuff'):
            setc(ctx, outfit['cuff']); ctx.set_line_width(64); d = math.hypot(hx-ex, hy-ey)
            ctx.move_to(ex + (hx-ex)*0.7, ey + (hy-ey)*0.7); ctx.line_to(ex + (hx-ex)*0.82, ey + (hy-ey)*0.82); ctx.stroke()
        setc(ctx, SKIN); circle(ctx, hx, hy, 30); ctx.fill()
        return hx, hy
    hands = (arm(-1, p['la']), arm(1, p['ra']))
    hy = -420
    if outfit.get('lady'):  # long hair behind head
        setc(ctx, outfit['hair']); rrect(ctx, -150, hy-90, 300, 150, 70); ctx.fill()
    setc(ctx, SKIN)
    rrect(ctx, -30, -330, 60, 50, 16); ctx.fill()
    circle(ctx, 0, hy, 125); ctx.fill()
    circle(ctx, -125, hy+10, 22); ctx.fill(); circle(ctx, 125, hy+10, 22); ctx.fill()
    hc = outfit.get('hair', HAIR)
    setc(ctx, hc)
    if outfit.get('lady'):
        ctx.new_path(); ctx.arc(0, hy-30, 135, math.pi*1.02, math.pi*1.98); ctx.close_path(); ctx.fill()
        circle(ctx, 0, hy-170, 70); ctx.fill()  # tall powdered bun
    else:
        ctx.new_path(); ctx.move_to(-132, hy+5); ctx.line_to(-132, hy-70); ctx.curve_to(-120, hy-150, 120, hy-150, 132, hy-70)
        ctx.line_to(132, hy+5); ctx.line_to(105, hy+5); ctx.line_to(100, hy-50); ctx.line_to(-30, hy-62); ctx.line_to(-60, hy-30); ctx.line_to(-100, hy-50); ctx.line_to(-105, hy+5); ctx.close_path(); ctx.fill()
    # hats
    if p['hat'] == 'boyar':
        setc(ctx, hexc('#5A3D2B')); ctx.move_to(-115, hy-60); ctx.line_to(-140, hy-330); ctx.curve_to(-60, hy-360, 60, hy-360, 140, hy-330); ctx.line_to(115, hy-60); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#6E4C36'))
        for i in range(-2, 3): ctx.rectangle(i*50 - 6, hy-320, 12, 240); ctx.fill()
        setc(ctx, outfit.get('hatband', RED)); rrect(ctx, -140, hy-95, 280, 50, 20); ctx.fill()
    elif p['hat'] == 'fur':
        setc(ctx, hexc('#6B4F3A')); rrect(ctx, -140, hy-170, 280, 120, 50); ctx.fill()
        setc(ctx, outfit.get('hatband', hexc('#2F4A6B'))); ctx.new_path(); ctx.arc(0, hy-150, 90, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    elif p['hat'] == 'tricorne':
        setc(ctx, hexc('#1C1A1E')); ctx.new_path(); ctx.arc(0, hy-70, 120, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
        ctx.move_to(-190, hy-50); ctx.curve_to(-90, hy-110, 90, hy-110, 190, hy-50); ctx.line_to(150, hy-130); ctx.curve_to(60, hy-90, -60, hy-90, -150, hy-130); ctx.close_path(); ctx.fill()
        setc(ctx, GOLD); ctx.set_line_width(8); ctx.move_to(-180, hy-55); ctx.curve_to(-90, hy-112, 90, hy-112, 180, hy-55); ctx.stroke()
    elif p['hat'] == 'crown':
        setc(ctx, GOLD); ctx.move_to(-70, hy-230); ctx.line_to(-80, hy-300); ctx.line_to(-35, hy-265); ctx.line_to(0, hy-320)
        ctx.line_to(35, hy-265); ctx.line_to(80, hy-300); ctx.line_to(70, hy-230); ctx.close_path(); ctx.fill()
        setc(ctx, RED); circle(ctx, 0, hy-262, 14); ctx.fill()
    # eyes
    lx, ly = p['look']
    for ex in (-46, 46):
        ey = hy + 8
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, ey, 34, 38 if not p['blink'] else 4); ctx.fill()
        if not p['blink']:
            setc(ctx, hexc('#141414')); circle(ctx, ex + lx*12, ey + ly*12, 9); ctx.fill()
        if p['lid'] > 0:
            setc(ctx, SKIN); ctx.rectangle(ex-40, ey-46, 80, 84*p['lid']*0.5); ctx.fill()
    setc(ctx, outfit.get('brow', HAIR)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    b = p['brow']
    for side in (-1, 1):
        ex = side*46
        ctx.move_to(ex - side*26, hy-56 - b*12); ctx.line_to(ex + side*26, hy-48 + b*4); ctx.stroke()
    # beard (length L in px below chin), colour from outfit
    if p['beard'] is not None and p['beard'] > 0:
        L = p['beard']; bc = outfit.get('beardc', hexc('#5A3A26'))
        setc(ctx, bc); ctx.new_path()
        ctx.move_to(-124, hy+2); ctx.curve_to(-128, hy+120, -70, hy+110 + L*0.7, 0, hy+120 + L)
        ctx.curve_to(70, hy+110 + L*0.7, 128, hy+120, 124, hy+2)
        ctx.line_to(100, hy+30); ctx.curve_to(70, hy+64, 30, hy+52, 0, hy+56); ctx.curve_to(-30, hy+52, -70, hy+64, -100, hy+30); ctx.close_path(); ctx.fill()
        setc(ctx, (0, 0, 0, 0.12)); ctx.set_line_width(6)
        for i in (-1, 0, 1):
            ctx.move_to(i*40, hy+110); ctx.curve_to(i*44, hy+110 + L*0.4, i*30, hy+110 + L*0.7, i*14, hy+100 + L*0.95); ctx.stroke()
    if p['stache']:
        setc(ctx, HAIR)
        for side in (-1, 1):
            ctx.save(); ctx.translate(side*26, hy+50); ctx.rotate(side*0.25); ellipse(ctx, 0, 0, 30, 8); ctx.fill(); ctx.restore()
    my = hy + 74
    if outfit.get('lady'):
        setc(ctx, (0.9, 0.45, 0.45, 0.45)); circle(ctx, -78, hy+52, 22); ctx.fill(); circle(ctx, 78, hy+52, 22); ctx.fill()
    if p['smile'] > 0:
        setc(ctx, hexc('#B03A3A') if outfit.get('lady') else hexc('#5a1a1a')); ctx.move_to(-40, my-6); ctx.curve_to(-20, my+26*p['smile'], 20, my+26*p['smile'], 40, my-6); ctx.close_path(); ctx.fill()
    else:
        m = p['mouth']; setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, my, 20 + 8*m, 4 + 20*m); ctx.fill()
    if p['sweat']:
        setc(ctx, hexc('#7FC4F0')); ctx.move_to(110, hy-60); ctx.curve_to(95, hy-25, 100, hy-5, 112, hy-5); ctx.curve_to(124, hy-5, 128, hy-25, 110, hy-60); ctx.fill()
    ctx.restore()
    return hands

PETER = dict(top=hexc('#2F5A3A'), pants=hexc('#2A2D33'), shoes=hexc('#151515'), cuff=RED, buttons=GOLD, sash=None)
BOYAR1 = dict(kind='robe', top=hexc('#8E2F2A'), shoes=hexc('#3A2A1F'), trim=GOLD, beardc=hexc('#6A6058'), hair=hexc('#4A4038'), brow=hexc('#4A4038'))
BOYAR2 = dict(kind='robe', top=hexc('#3E5E7A'), shoes=hexc('#3A2A1F'), trim=hexc('#E6C46A'), beardc=hexc('#5A3A26'))
BOYAR3 = dict(kind='robe', top=hexc('#7A5A2E'), shoes=hexc('#3A2A1F'), trim=RED, beardc=hexc('#3A2A20'), hatband=GREEN)
MERCH = dict(kind='robe', top=hexc('#2F4A6B'), shoes=hexc('#1E1E1E'), trim=hexc('#C9A64A'), beardc=hexc('#7A4A2A'), belt=RED, hair=hexc('#5A3420'), brow=hexc('#5A3420'))
PEASANT = dict(top=hexc('#D8CCB0'), pants=hexc('#5B5A63'), shoes=hexc('#8A6A3A'), belt=RED, beardc=hexc('#A27A45'), hair=hexc('#A27A45'), brow=hexc('#7A5A30'))
SOLDIER = dict(top=hexc('#2E4E36'), pants=hexc('#B7AE96'), shoes=hexc('#151515'), cuff=RED, buttons=GOLD, belt=hexc('#E9E2CF'))
CATH = dict(kind='dress', top=hexc('#5C7FA8'), trim=hexc('#E9E2CF'), lady=True, hair=hexc('#D8D4CC'), brow=hexc('#8A8078'), sash=RED)

# ---------- props ----------
def scissors(ctx, x, y, s, open_a, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sgn in (-1, 1):
        ctx.save(); ctx.rotate(sgn*open_a)
        setc(ctx, hexc('#C9CDD3')); ctx.move_to(0, -12); ctx.line_to(260, -4*sgn); ctx.line_to(0, 14); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#8F959E')); ctx.move_to(0, 0); ctx.line_to(260, -4*sgn); ctx.line_to(0, 4); ctx.close_path(); ctx.fill()
        setc(ctx, RED if sgn > 0 else hexc('#2A2A2E')); ctx.set_line_width(18); circle(ctx, -70, 0, 34); ctx.stroke()
        ctx.move_to(-38, 0); ctx.line_to(0, 0); ctx.stroke()
        ctx.restore()
    setc(ctx, hexc('#555A60')); circle(ctx, 0, 0, 12); ctx.fill()
    ctx.restore()

def token(ctx, x, y, r, flip=1.0, side='face'):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(0.02, abs(flip)), 1)
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 10, 16, r); ctx.fill()
    setc(ctx, COPPER_D); circle(ctx, 0, 0, r); ctx.fill()
    setc(ctx, COPPER); circle(ctx, 0, 0, r*0.9); ctx.fill()
    setc(ctx, COPPER_D); ctx.set_line_width(r*0.03)
    for i in range(48):
        a = i/48*2*math.pi; circle(ctx, math.cos(a)*r*0.82, math.sin(a)*r*0.82, r*0.018); ctx.fill()
    if side == 'face':  # nose, moustache, beard (like the real 1705 token)
        setc(ctx, COPPER_D)
        ctx.move_to(-r*0.08, -r*0.55); ctx.curve_to(-r*0.2, -r*0.2, -r*0.2, -r*0.1, 0, -r*0.08); ctx.curve_to(r*0.2, -r*0.1, r*0.2, -r*0.2, r*0.08, -r*0.55); ctx.close_path(); ctx.fill()
        for sg in (-1, 1):
            ctx.save(); ctx.translate(sg*r*0.22, r*0.02); ctx.rotate(sg*0.3); ellipse(ctx, 0, 0, r*0.26, r*0.07); ctx.fill(); ctx.restore()
        ctx.move_to(-r*0.4, r*0.08); ctx.curve_to(-r*0.42, r*0.5, -r*0.15, r*0.65, 0, r*0.72); ctx.curve_to(r*0.15, r*0.65, r*0.42, r*0.5, r*0.4, r*0.08)
        ctx.curve_to(r*0.2, r*0.2, -r*0.2, r*0.2, -r*0.4, r*0.08); ctx.close_path(); ctx.fill()
    else:
        ctext(ctx, 0, -r*0.08, 'ДЕНЬГИ', r*0.28, COPPER_D)
        ctext(ctx, 0, r*0.28, 'ВЗЯТЫ', r*0.28, COPPER_D)
    ctx.restore()

def scroll(ctx, x, y, w, h, k, title='УКАЗ'):
    hh = h*k
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, x - w/2 + 10, y + 14, w, hh, 12); ctx.fill()
    setc(ctx, hexc('#EFE2C0')); rrect(ctx, x - w/2, y, w, hh, 12); ctx.fill()
    setc(ctx, hexc('#C9B48A')); rrect(ctx, x - w/2 - 20, y - 26, w + 40, 52, 26); ctx.fill(); rrect(ctx, x - w/2 - 20, y + hh - 26, w + 40, 52, 26); ctx.fill()
    if k > 0.4:
        ctx.save(); ctx.rectangle(x - w/2, y + 26, w, hh - 52); ctx.clip()
        ctext(ctx, x, y + 120, title, 84, hexc('#6B2A1E'))
        setc(ctx, hexc('#9C8A66'))
        for i in range(6): rrect(ctx, x - w/2 + 60, y + 170 + i*56, w - 120 - (i % 3)*60, 16, 8); ctx.fill()
        setc(ctx, RED); circle(ctx, x + w/2 - 110, y + h - 120, 50); ctx.fill()
        ctx.restore()

def tag_card(ctx, x, y, w, line1, line2, icon_col, t_in, t, col2=RED, icon=None):
    if t < t_in: return
    k = back_out((t - t_in)/0.35)
    ctx.save(); ctx.translate(x + w/2, y + 90); ctx.scale(k, k); ctx.translate(-(x + w/2), -(y + 90))
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, x + 8, y + 12, w, 180, 34); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, x, y, w, 180, 34); ctx.fill()
    setc(ctx, icon_col); circle(ctx, x + 85, y + 90, 50); ctx.fill()
    if icon: ctext(ctx, x + 85, y + 108, icon, 52, (1, 1, 1, 1))
    font_face(ctx, 46); setc(ctx, hexc('#222222')); ctx.move_to(x + 160, y + 78); ctx.show_text(line1)
    font_face(ctx, 54); setc(ctx, col2); ctx.move_to(x + 160, y + 146); ctx.show_text(line2)
    ctx.restore()

def big_card(ctx, cx, cy, txt, t_in, t, bg=(0.98, 0.97, 0.94, 1), fg=hexc('#222222'), size=90, w=None, rot=0.0):
    if t < t_in: return
    k = back_out((t - t_in)/0.35)
    font_face(ctx, size); ext = ctx.text_extents(txt); ww = w or ext.width + 120
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -ww/2 + 8, -size*0.95 + 12, ww, size*1.9, 36); ctx.fill()
    setc(ctx, bg); rrect(ctx, -ww/2, -size*0.95, ww, size*1.9, 36); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, fg)
    ctx.restore()

def onion(ctx, x, y, r, col):
    setc(ctx, col); ctx.move_to(x, y - r*2.2)
    ctx.curve_to(x + r*0.3, y - r*1.4, x + r*1.3, y - r*1.0, x + r, y); ctx.line_to(x - r, y)
    ctx.curve_to(x - r*1.3, y - r*1.0, x - r*0.3, y - r*1.4, x, y - r*2.2); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(x - 3, y - r*2.2 - 50, 6, 50); ctx.fill(); ctx.rectangle(x - 18, y - r*2.2 - 38, 36, 6); ctx.fill()

# ---------- backgrounds ----------
def bg_hall(ctx):
    setc(ctx, hexc('#6B3A2C')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7E4632'))
    for i in range(-3, 8):  # arches
        ax = i*360
        ctx.new_path(); ctx.move_to(ax + 40, 1300); ctx.line_to(ax + 40, 420); ctx.arc(ax + 180, 420, 140, math.pi, 2*math.pi); ctx.line_to(ax + 320, 1300); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9A64A'))
    for i in range(-3, 8):
        ax = i*360
        for r in range(3):
            for c in range(3):
                circle(ctx, ax + 110 + c*70, 560 + r*200, 14); ctx.fill()
    setc(ctx, hexc('#4A2A20')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8E2F2A')); ctx.rectangle(-800, 1360, 2700, 80); ctx.fill()  # carpet edge
    setc(ctx, hexc('#A8392F')); ctx.move_to(300, 1300); ctx.line_to(780, 1300); ctx.line_to(1100, 2400); ctx.line_to(-20, 2400); ctx.close_path(); ctx.fill()

def bg_road(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, *hexc('#8FB3C8')[:3]); g.add_color_stop_rgb(1, *hexc('#E8D7B0')[:3])
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 1800); ctx.fill()
    for i, (cx, cy) in enumerate(((150, 300), (760, 220), (1100, 420))):
        setc(ctx, (1, 1, 1, 0.85)); dx = (t*15 + i*80) % 300
        ellipse(ctx, cx + dx, cy, 140, 46); ctx.fill(); ellipse(ctx, cx + dx + 70, cy - 30, 90, 44); ctx.fill()
    setc(ctx, hexc('#6F8F5A')); ctx.move_to(-800, 1100); ctx.curve_to(0, 950, 600, 1050, 1900, 980); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9A57A')); ctx.move_to(380, 1060); ctx.line_to(700, 1060); ctx.line_to(1500, 2400); ctx.line_to(-500, 2400); ctx.close_path(); ctx.fill()

def bg_street(ctx, snow=False):
    setc(ctx, hexc('#9CB4C4')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    # wooden houses
    for i, hx in enumerate((-260, 140, 540, 940)):
        setc(ctx, hexc('#7A5232') if i % 2 else hexc('#8A5E3A')); ctx.rectangle(hx, 760, 340, 560); ctx.fill()
        setc(ctx, hexc('#5E3F28'))
        for r in range(9): ctx.rectangle(hx, 790 + r*60, 340, 8); ctx.fill()
        setc(ctx, hexc('#4F6B45') if i % 2 else hexc('#8E2F2A')); ctx.move_to(hx - 30, 780); ctx.line_to(hx + 170, 560); ctx.line_to(hx + 370, 780); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F2D27A')); rrect(ctx, hx + 110, 920, 120, 140, 10); ctx.fill()
        setc(ctx, hexc('#EFE2C0')); ctx.rectangle(hx + 96, 906, 148, 14); ctx.fill(); ctx.rectangle(hx + 96, 1060, 148, 14); ctx.fill()
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#A68A64'))
    for i in range(-6, 18): ctx.rectangle(i*130, 1300, 10, 1100); ctx.fill()

def bg_gate(ctx):
    setc(ctx, hexc('#A9C4D3')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 900, 2700, 420); ctx.fill()  # palisade wall
    setc(ctx, hexc('#6A4428'))
    for i in range(-14, 30):
        ctx.move_to(i*70, 900); ctx.line_to(i*70 + 35, 850); ctx.line_to(i*70 + 70, 900); ctx.close_path(); ctx.fill()
        ctx.rectangle(i*70 + 32, 900, 6, 420); ctx.fill()
    # tower with gate
    setc(ctx, hexc('#8A5E3A')); ctx.rectangle(240, 420, 600, 900); ctx.fill()
    setc(ctx, hexc('#4F6B45')); ctx.move_to(200, 440); ctx.line_to(540, 120); ctx.line_to(880, 440); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ctx.new_path(); ctx.move_to(360, 1320); ctx.line_to(360, 900); ctx.arc(540, 900, 180, math.pi, 2*math.pi); ctx.line_to(720, 1320); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F2D27A')); rrect(ctx, 490, 560, 100, 120, 10); ctx.fill()
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()

def bg_palace(ctx):
    setc(ctx, hexc('#D9CBB0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#C7B595'))
    for i in range(-3, 8): ctx.rectangle(i*300 + 40, 200, 70, 1100); ctx.fill()
    setc(ctx, hexc('#7FA6C4')); rrect(ctx, 330, 300, 420, 700, 200); ctx.fill()  # tall window
    setc(ctx, hexc('#C7B595')); ctx.rectangle(530, 300, 20, 700); ctx.fill(); ctx.rectangle(330, 640, 420, 20); ctx.fill()
    setc(ctx, hexc('#8E2F2A')); ctx.rectangle(220, 260, 90, 1040); ctx.fill(); ctx.rectangle(770, 260, 90, 1040); ctx.fill()  # curtains
    setc(ctx, hexc('#9C7A55')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A6A48'))
    for i in range(-6, 18):
        for r in range(6): ctx.rectangle(i*160 + (r % 2)*80, 1300 + r*120, 80, 120); ctx.fill()

def kremlin(ctx, sunset=True):
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, *hexc('#F2B279')[:3]); g.add_color_stop_rgb(1, *hexc('#E8D3B0')[:3])
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#E8913E')); circle(ctx, 540, 620, 170); ctx.fill()
    # cathedral domes behind wall
    setc(ctx, hexc('#EFE2C0')); ctx.rectangle(330, 640, 420, 400); ctx.fill()
    for (dx, r, c) in ((540, 90, GOLD), (390, 60, GREEN), (690, 60, GREEN)):
        setc(ctx, hexc('#EFE2C0')); ctx.rectangle(dx - r*0.8, 600, r*1.6, 100); ctx.fill()
        onion(ctx, dx, 610, r, c)
    # red wall with swallowtail merlons
    setc(ctx, hexc('#B03A2E')); ctx.rectangle(-800, 980, 2700, 340); ctx.fill()
    for i in range(-14, 30):
        mx = i*70
        ctx.move_to(mx, 980); ctx.line_to(mx, 930); ctx.line_to(mx + 20, 950); ctx.line_to(mx + 40, 930); ctx.line_to(mx + 40, 980); ctx.close_path(); ctx.fill()
    for tx in (60, 1020):
        setc(ctx, hexc('#B03A2E')); ctx.rectangle(tx - 70, 700, 140, 620); ctx.fill()
        setc(ctx, hexc('#4F6B45')); ctx.move_to(tx - 85, 710); ctx.line_to(tx, 470); ctx.line_to(tx + 85, 710); ctx.close_path(); ctx.fill()
        setc(ctx, GOLD); ctx.move_to(tx, 420); ctx.line_to(tx + 20, 450); ctx.line_to(tx, 480); ctx.line_to(tx - 20, 450); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7A8A5A')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()

# ---------- scenes ----------
def cam(ctx, zoom, cx, cy, t, shake=0.0, rot=0.0):
    ctx.identity_matrix(); ctx.translate(W/2 + noise1(t*4, 1)*shake, H/2 + noise1(t*4, 7)*shake)
    ctx.rotate(rot); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)
def bump(t, t0, d=0.35): return clamp((t - t0)/0.08)*(1 - clamp((t - t0 - 0.08)/d))

def s1(ctx, t):  # hook 0-4.5
    cam(ctx, lerp(1.0, 1.12, smooth(t/4.5)), 540, 1000, t, 2 + 6*bump(t, 2.65))
    bg_street(ctx)
    stroke = math.sin(t*4)*10
    person(ctx, 540, 1700, 1.0, MERCH, dict(hat='fur', beard=300, look=(0.2, -0.2), la=(20, 10), ra=(150 + stroke, 70), smile=0.4 if t < 2.6 else 0, mouth=0.4 if t >= 2.6 else 0, brow=0.8 if t >= 2.6 else 0))
    # price tag hanging from beard
    if t > 1.85:
        k = back_out((t - 1.85)/0.35)
        tx, ty = 540, 1700 - 680 + 330
        ctx.save(); ctx.translate(tx, ty); ctx.rotate(math.sin(t*3)*0.12); ctx.scale(k, k)
        setc(ctx, hexc('#2A2A2E')); ctx.set_line_width(5); ctx.move_to(0, 0); ctx.line_to(120, 60); ctx.stroke()
        setc(ctx, YELLOW); ctx.move_to(100, 40); ctx.line_to(300, 40); ctx.line_to(300, 160); ctx.line_to(100, 160); ctx.line_to(70, 100); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#2A2A2E')); circle(ctx, 96, 100, 9); ctx.fill()
        ctext(ctx, 205, 128, '₽?', 80, hexc('#2A2A2E'))
        ctx.restore()
    big_card(ctx, 540, 330, 'НАЛОГ НА БОРОДУ', 1.8, t, bg=RED, fg=(1, 1, 1, 1), size=76)
    if t > 3.09:
        k2 = back_out((t - 3.09)/0.3)
        ctx.save(); ctx.translate(250, 700 + math.sin(t*5)*12); ctx.scale(k2, k2)
        ctext(ctx, 0, 60, '?', 200, YELLOW); ctx.restore()

def s2(ctx, t):  # 1698, Peter returns from Europe 4.5-10.3
    k = (t - 4.5)/5.8
    cam(ctx, lerp(1.05, 1.18, smooth(k)), lerp(520, 560, k), 980, t, 2)
    bg_road(ctx, t)
    # signpost
    setc(ctx, hexc('#6A4428')); ctx.rectangle(850, 780, 26, 500); ctx.fill()
    setc(ctx, hexc('#8A5E3A')); ctx.move_to(700, 820); ctx.line_to(980, 820); ctx.line_to(1020, 870); ctx.line_to(980, 920); ctx.line_to(700, 920); ctx.close_path(); ctx.fill()
    ctext(ctx, 850, 888, 'МОСКВА', 50, hexc('#F5EBD0'))
    setc(ctx, hexc('#8A5E3A')); ctx.move_to(1000, 950); ctx.line_to(720, 950); ctx.line_to(680, 1000); ctx.line_to(720, 1050); ctx.line_to(1000, 1050); ctx.close_path(); ctx.fill()
    ctext(ctx, 855, 1018, 'ЕВРОПА', 50, hexc('#F5EBD0'))
    walk = smooth((t - 4.6)/4.5)
    px = lerp(200, 430, walk)
    person(ctx, px, 1640, 1.08, PETER, dict(hat='tricorne', stache=True, run=t*7 if t < 9.1 else 0, look=(0.6, -0.1), smile=0.6,
                                         la=(20, 10), ra=(35, -20)))
    # travel trunk in hand
    hx, hy0 = px + 240, 1640 - 301
    setc(ctx, hexc('#4A2A18')); ctx.set_line_width(12); ctx.new_path(); ctx.arc(hx, hy0 + 26, 30, math.pi, 2*math.pi); ctx.stroke()
    setc(ctx, hexc('#6A3E24')); rrect(ctx, hx - 80, hy0 + 26, 160, 115, 14); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(hx - 80, hy0 + 70, 160, 12); ctx.fill()
    person_hand = (hx, hy0)
    setc(ctx, SKIN); circle(ctx, hx, hy0, 1.08*30); ctx.fill()
    big_card(ctx, 540, 320, '1698', 4.6, t, size=120)
    tag_card(ctx, 140, 470, 800, 'ЦАРЬ', 'ПЁТР I', GREEN, 7.75, t, col2=hexc('#2F6B4F'), icon='П')

def s3(ctx, t):  # boyars bow 10.3-14.9
    k = (t - 10.3)/4.6
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 1000, t, 2)
    bg_hall(ctx)
    bow = smooth((t - 10.9)/0.5)*(1 - smooth((t - 12.6)/0.5))
    for i, (bx, o, sc) in enumerate(((260, BOYAR2, 0.78), (820, BOYAR3, 0.78), (540, BOYAR1, 0.9))):
        yy = 1600 + (0 if i < 2 else 60)
        ctx.save(); ctx.translate(bx, yy); ctx.rotate(0); ctx.translate(-bx, -yy)
        person(ctx, bx, yy + bow*40, sc, o, dict(hat='boyar', beard=lerp(260, 330, smooth((t - 12.3)/0.6)), look=(0, 0.4 + 0.4*bow), lid=0.5*bow,
                                              la=(30 + 40*bow, 60), ra=(30 + 40*bow, 60), smile=0.0, mouth=0.0))
        ctx.restore()
    big_card(ctx, 540, 330, 'ЧТО ДЕЛАЕТ ЦАРЬ?', 13.65, t, size=70)

def hand_pos(x, y, s, side, ang):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s, y + (hy - 260)*s

def s4(ctx, t):  # scissors 14.9-18.1
    k = (t - 14.9)/3.2
    snip = 17.45
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 980, t, 2 + 10*bump(t, snip, 0.4))
    bg_hall(ctx)
    cut = t >= snip
    # boyar right
    person(ctx, 760, 1660, 0.95, BOYAR1, dict(hat='boyar', beard=None if cut else 300, look=(-0.6, 0.6 if cut else 0), brow=1.0 if cut else 0.3,
                                           mouth=0.9 if cut else 0.2, sweat=True, la=(150, 60) if cut else (20, 10), ra=(20, 10)))
    # Peter left with giant scissors
    reach = smooth((t - 15.2)/1.0)
    ra = (lerp(30, 75, reach), lerp(40, 15, reach))
    person(ctx, 250, 1660, 1.05, PETER, dict(hat='tricorne', stache=True, look=(1, 0.2), smile=0.7, brow=-0.6,
                                           la=(15, 10), ra=ra))
    open_a = 0.35 if not cut else 0.02
    if t < snip: open_a = 0.25 + 0.15*abs(math.sin((t - 14.9)*6))
    hx, hy = hand_pos(250, 1660, 1.05, 1, ra)
    scissors(ctx, hx + 70*1.25, hy, 1.25, open_a, rot=-0.12)
    setc(ctx, SKIN); circle(ctx, hx, hy, 1.05*30); ctx.fill()
    if cut:  # falling beard piece
        ft = t - snip
        bx, by = 760, 1660 - 0.95*680 + 40 + 400*ft*ft + 120*ft
        ctx.save(); ctx.translate(bx, by); ctx.rotate(ft*1.5); ctx.scale(0.95, 0.95)
        setc(ctx, BOYAR1['beardc']); ctx.move_to(-110, 0); ctx.curve_to(-110, 150, -60, 300, 0, 420); ctx.curve_to(60, 300, 110, 150, 110, 0); ctx.close_path(); ctx.fill()
        ctx.restore()
        big_card(ctx, 540, 330, 'ЧИК!', snip, t, bg=YELLOW, size=120, rot=-0.08)

def s5(ctx, t):  # decree 18.1-21.4
    k = (t - 18.1)/3.3
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 960, t, 2)
    bg_palace(ctx)
    person(ctx, 820, 1700, 0.9, PETER, dict(hat='tricorne', stache=True, look=(-0.6, 0), brow=0.4, la=(140, 70), ra=(20, 10), mouth=0.2))
    scroll(ctx, 420, 520, 560, 720, smooth((t - 18.5)/0.6))
    if t > 20.69:
        big_card(ctx, 420, 1100, 'ПЛАТИ!', 20.69, t, bg=RED, fg=(1, 1, 1, 1), size=110, rot=-0.06)

def s6(ctx, t):  # merchant 100 rub 21.4-23.7
    k = (t - 21.4)/2.3
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2)
    bg_street(ctx)
    person(ctx, 540, 1700, 1.0, MERCH, dict(hat='fur', beard=320, look=(0.4, -0.2), smile=0.5, brow=0.3, la=(20, 10), ra=(60, 40)))
    # money bag in hand
    bx, by = 540 + 108 + 140*math.sin(math.radians(60)) + 30, 1700 - 260 - 260 + 220
    setc(ctx, hexc('#9C7448')); ellipse(ctx, bx + 40, by + 80, 90, 80); ctx.fill()
    setc(ctx, hexc('#7A5632')); rrect(ctx, bx + 10, by - 10, 60, 30, 10); ctx.fill()
    ctext(ctx, bx + 40, by + 108, '₽', 80, YELLOW)
    tag_card(ctx, 140, 260, 800, 'БОГАТЫЙ КУПЕЦ', '100 РУБЛЕЙ В ГОД', RED, 21.6, t, icon='₽')

def s7(ctx, t):  # peasant pays a kopeck at the gate 23.7-26.5
    k = (t - 23.7)/2.8
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2)
    bg_gate(ctx)
    person(ctx, 820, 1640, 0.85, SOLDIER, dict(hat='tricorne', look=(-1, 0), brow=0.6, la=(15, 10), ra=(70, 40) if t > 24.6 else (15, -10), mouth=0.1))
    person(ctx, 300, 1680, 0.9, PEASANT, dict(beard=200, look=(1, 0), brow=0.6, sweat=t > 25.0, la=(15, 10), ra=(70, 30), mouth=0.1))
    if t > 24.7:  # coin flies to guard
        ck = smooth((t - 24.7)/0.6)
        cx = lerp(300 + 0.9*250, 820 - 0.85*230, ck); cy = lerp(1680 - 0.9*480, 1640 - 0.85*500, ck) - math.sin(ck*math.pi)*160
        token(ctx, cx, cy, 34, flip=math.cos(t*14))
    tag_card(ctx, 140, 260, 800, 'КРЕСТЬЯНИН', '1 КОПЕЙКА', hexc('#A27A45'), 24.7, t, col2=hexc('#8E4F25'), icon='₽')
    if t > 25.4: tag_card(ctx, 140, 470, 800, 'ЗА КАЖДЫЙ', 'ВЪЕЗД В ГОРОД', GREEN, 25.4, t, col2=hexc('#2F6B4F'), icon='»')

def s8(ctx, t):  # token 26.5-30.3
    k = (t - 26.5)/3.8
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 960, t, 2)
    setc(ctx, hexc('#2E3A3A')); ctx.rectangle(-400, -400, 1900, 2800); ctx.fill()
    for i in range(18):
        a = i/18*2*math.pi + t*0.3
        setc(ctx, (0.96, 0.75, 0.24, 0.10 if i % 2 else 0.04))
        ctx.move_to(540, 900); ctx.line_to(540 + math.cos(a)*1700, 900 + math.sin(a)*1700); ctx.line_to(540 + math.cos(a + 0.17)*1700, 900 + math.sin(a + 0.17)*1700); ctx.close_path(); ctx.fill()
    appear = back_out((t - 26.7)/0.4)
    if t > 26.7:
        # flip to the text side right on «Деньги»
        fl = 1.0; side = 'face'
        if t > 28.7:
            ph = clamp((t - 28.7)/0.4)
            fl = math.cos(ph*math.pi); side = 'face' if ph < 0.5 else 'text'
        ctx.save(); ctx.translate(540, 900); ctx.scale(appear, appear); token(ctx, 0, 0, 300, flip=fl, side=side); ctx.restore()
    big_card(ctx, 540, 330, 'МЕДНЫЙ ЖЕТОН', 27.7, t, size=80)

def s9(ctx, t):  # forced shave in the street 30.3-32.45
    k = (t - 30.3)/2.15
    cam(ctx, lerp(1.05, 1.12, smooth(k)), 540, 1000, t, 4)
    bg_street(ctx)
    run = t*12
    person(ctx, lerp(700, 860, k), 1690 - abs(math.sin(run))*20, 0.9, MERCH, dict(hat='fur', beard=300, look=(-1, 0), brow=1.0, mouth=0.9, sweat=True, run=run,
                                                                             la=(60, 40), ra=(160, 30)))
    person(ctx, lerp(200, 380, k), 1690 - abs(math.sin(run + 1))*20, 0.9, SOLDIER, dict(hat='tricorne', look=(1, 0), brow=-0.6, smile=0.6, run=run + 1,
                                                                                  la=(15, 10), ra=(100, 0)))
    # razor in soldier's hand
    hx = lerp(200, 380, k) + 0.9*(108 + 140*math.sin(math.radians(100)) + 130*math.sin(math.radians(100)))
    hyy = 1690 - abs(math.sin(run + 1))*20 - 0.9*260 + 0.9*(-260 + 140*math.cos(math.radians(100)) + 130*math.cos(math.radians(100)))
    setc(ctx, hexc('#2A2A2E')); rrect(ctx, hx - 10, hyy - 18, 70, 30, 10); ctx.fill()
    setc(ctx, hexc('#D5D9DF')); ctx.move_to(hx + 50, hyy - 22); ctx.line_to(hx + 160, hyy - 30); ctx.line_to(hx + 160, hyy + 6); ctx.line_to(hx + 50, hyy + 10); ctx.close_path(); ctx.fill()
    big_card(ctx, 540, 330, 'НЕТ ЖЕТОНА?', 30.35, t, size=80)
    if t > 31.1: big_card(ctx, 540, 520, 'ПОБРЕЮТ!', 31.1, t, bg=RED, fg=(1, 1, 1, 1), size=90, rot=-0.05)

def s10(ctx, t):  # Catherine II 32.45-34.82
    k = (t - 32.45)/2.37
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 980, t, 2 + 8*bump(t, 34.0))
    bg_palace(ctx)
    person(ctx, 540, 1720, 1.0, CATH, dict(hat='crown', look=(0, 0.2), smile=0.5, la=(20, 10), ra=(100, 40)))
    tag_card(ctx, 140, 160, 800, 'ЕКАТЕРИНА II', '1772', hexc('#5C7FA8'), 33.95, t, col2=hexc('#2F4A6B'), icon='Е')
    if t > 34.0:
        kk = clamp((t - 34.0)/0.12); sc = lerp(2.2, 1.0, kk)
        ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.12); ctx.scale(sc, sc)
        setc(ctx, (0.85, 0.2, 0.18, kk)); ctx.set_line_width(14); rrect(ctx, -330, -90, 660, 180, 30); ctx.stroke()
        ctext(ctx, 0, 34, 'ОТМЕНЁН', 100, (0.85, 0.2, 0.18, kk)); ctx.restore()

def s11(ctx, t):  # ending 34.82-36.8
    k = (t - 34.82)/1.98
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 960, t, 1)
    kremlin(ctx)
    person(ctx, 330, 1700, 0.85, BOYAR1, dict(hat='boyar', beard=None, look=(1, 0), smile=0.6, la=(15, 10), ra=(15, -10)))
    person(ctx, 750, 1700, 0.85, MERCH, dict(hat='fur', beard=300, look=(-1, 0), smile=0.6, la=(15, 10), ra=(150, 60)))
    ctx.save(); ctx.translate(540, 900 + math.sin(t*3)*14); token(ctx, 0, 0, 120, flip=math.cos(t*3.2), side='face'); ctx.restore()

SCENES = [(0.0, 4.5, s1), (4.5, 10.3, s2), (10.3, 14.9, s3), (14.9, 18.1, s4), (18.1, 21.4, s5), (21.4, 23.7, s6),
          (23.7, 26.5, s7), (26.5, 30.3, s8), (30.3, 32.45, s9), (32.45, 34.82, s10), (34.82, 36.8, s11)]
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
            col = YELLOW if txt.strip('.,?!:;«»') in KEYS else (1, 1, 1, 1)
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
