"""Было дело — «Танцевальная чума» (Страсбург, 1518). Фирменный плоский стиль канала."""
import cairo, math, json, sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
VO_OFF = 0.4
DUR = 40.5
FIX = {'ТРОФФЭА': 'ТРОФФЕА', 'ЧЕТЫРЕХСОТ': 'ЧЕТЫРЁХСОТ'}
WORDS = [w for w in json.load(open('words.json'))['words'] if w['type'] == 'word' and w['text'] not in ('—', '-')]
for w in WORDS:
    w['start'] += VO_OFF; w['end'] += VO_OFF
KEYS = {'ГОРОД', 'ПЛЯС', 'СТРАСБУРГ', '1518', 'ТРОФФЕА', 'ТАНЦЕВАТЬ', 'МУЗЫКИ', 'ТРИДЦАТЬ', 'ВРАЧИ', 'ГОРЯЧАЯ', 'КРОВЬ',
        'ТАНЦАМИ', 'СЦЕНУ', 'МУЗЫКАНТОВ', 'ЧЕТЫРЁХСОТ', 'ЗАПРЕТИЛИ', 'ВИТА', 'КРАСНЫЕ', 'БАШМАЧКИ', 'ДЕЛО'}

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

YELLOW = hexc('#F4BE3C'); RED = hexc('#D9483B'); GREEN = hexc('#4FA36B')
SKIN = hexc('#E8B48F'); SKIN2 = hexc('#C98E66'); HAIR = hexc('#1E1B1A'); GOLD = hexc('#D9A93A')
WHITE = (1, 1, 1, 1); INK = hexc('#222222')

def font_face(ctx, size):
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
def ctext(ctx, x, y, txt, size, col):
    font_face(ctx, size); ext = ctx.text_extents(txt)
    setc(ctx, col); ctx.new_path(); ctx.move_to(x - ext.width/2 - ext.x_bearing, y); ctx.text_path(txt); ctx.fill()

# ---------- character ----------
def person(ctx, x, y, s, outfit, pose=None):
    """feet at (x,y). round head, blocky dark hair, wide white eyes, no outlines"""
    p = dict(la=(15, 10), ra=(15, -10), look=(0, 0), mouth=0.0, brow=0.0, hat=None, lid=0.0,
             smile=0.0, sweat=False, blink=False, beard=None, stache=False, run=0.0, flip=1, skin=SKIN)
    if pose: p.update(pose)
    sk = outfit.get('skin', p['skin'])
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
        if outfit.get('shoes'):
            sw = math.sin(p['run'])*30
            setc(ctx, outfit['shoes']); rrect(ctx, -120 + sw, -30, 100, 40, 18); ctx.fill(); rrect(ctx, 20 - sw, -30, 100, 40, 18); ctx.fill()
        setc(ctx, outfit['skirt']); ctx.move_to(-110, -300); ctx.line_to(110, -300); ctx.curve_to(200, -150, 250, -60, 250, -12)
        ctx.line_to(-250, -12); ctx.curve_to(-250, -60, -200, -150, -110, -300); ctx.close_path(); ctx.fill()
        if outfit.get('apron'):
            setc(ctx, outfit['apron']); ctx.move_to(-70, -290); ctx.line_to(70, -290); ctx.line_to(110, -40); ctx.line_to(-110, -40); ctx.close_path(); ctx.fill()
    ctx.translate(0, -260)
    setc(ctx, outfit['top']); rrect(ctx, -120, -300, 240, 320, 60); ctx.fill()
    if outfit.get('belt'):
        setc(ctx, outfit['belt']); ctx.rectangle(-120, -40, 240, 26); ctx.fill()
    if outfit.get('lace'):
        setc(ctx, outfit['lace']); ctx.set_line_width(8)
        for i in range(4): ctx.move_to(-30, -250 + i*50); ctx.line_to(30, -230 + i*50); ctx.move_to(30, -250 + i*50); ctx.line_to(-30, -230 + i*50)
        ctx.stroke()
    if outfit.get('collar'):
        setc(ctx, outfit['collar']); ellipse(ctx, 0, -290, 110, 34); ctx.fill()
    if outfit.get('buttons'):
        setc(ctx, outfit['buttons'])
        for by in range(-270, 0, 50): circle(ctx, 0, by, 9); ctx.fill()
    def arm(side, ang):
        sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
        ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
        hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        setc(ctx, outfit.get('sleeve', outfit['top'])); ctx.set_line_width(60)
        ctx.move_to(sx, -262); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        setc(ctx, sk); circle(ctx, hx, hy, 30); ctx.fill()
        return hx, hy
    arm(-1, p['la']); arm(1, p['ra'])
    hy = -420
    if outfit.get('lady') and p['hat'] != 'coif':
        setc(ctx, outfit['hair']); rrect(ctx, -150, hy-90, 300, 150, 70); ctx.fill()
    setc(ctx, sk)
    rrect(ctx, -30, -330, 60, 50, 16); ctx.fill()
    circle(ctx, 0, hy, 125); ctx.fill()
    circle(ctx, -125, hy+10, 22); ctx.fill(); circle(ctx, 125, hy+10, 22); ctx.fill()
    hc = outfit.get('hair', HAIR)
    setc(ctx, hc)
    if outfit.get('lady'):
        ctx.new_path(); ctx.arc(0, hy-30, 135, math.pi*1.02, math.pi*1.98); ctx.close_path(); ctx.fill()
    else:
        ctx.new_path(); ctx.move_to(-132, hy+5); ctx.line_to(-132, hy-70); ctx.curve_to(-120, hy-150, 120, hy-150, 132, hy-70)
        ctx.line_to(132, hy+5); ctx.line_to(105, hy+5); ctx.line_to(100, hy-50); ctx.line_to(-30, hy-62); ctx.line_to(-60, hy-30); ctx.line_to(-100, hy-50); ctx.line_to(-105, hy+5); ctx.close_path(); ctx.fill()
    hat = p['hat']; hcol = outfit.get('hatc', hexc('#2A2A30'))
    if hat == 'coif':  # white linen bonnet framing the face
        setc(ctx, outfit.get('coifc', hexc('#F1ECE0')))
        ctx.new_path(); ctx.move_to(-150, hy+60); ctx.curve_to(-175, hy-120, -110, hy-185, 0, hy-185)
        ctx.curve_to(110, hy-185, 175, hy-120, 150, hy+60); ctx.line_to(118, hy+60); ctx.curve_to(128, hy-60, 90, hy-120, 0, hy-122)
        ctx.curve_to(-90, hy-120, -128, hy-60, -118, hy+60); ctx.close_path(); ctx.fill()
    elif hat == 'beret':  # flat Renaissance cap
        setc(ctx, hcol); ellipse(ctx, 10, hy-112, 175, 52); ctx.fill()
        rrect(ctx, -118, hy-118, 236, 46, 20); ctx.fill()
        if outfit.get('feather'):
            setc(ctx, outfit['feather']); ctx.save(); ctx.translate(120, hy-130); ctx.rotate(0.6); ellipse(ctx, 0, -60, 22, 80); ctx.fill(); ctx.restore()
    elif hat == 'doctor':  # tall round black scholar's cap
        setc(ctx, hcol); rrect(ctx, -120, hy-215, 240, 135, 40); ctx.fill()
        setc(ctx, hexc('#3B3B44')); rrect(ctx, -132, hy-102, 264, 34, 16); ctx.fill()
    elif hat == 'priest':
        setc(ctx, hcol); ellipse(ctx, 0, hy-110, 130, 50); ctx.fill()
    # eyes
    lx, ly = p['look']
    for ex in (-46, 46):
        ey = hy + 8
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, ey, 34, 38 if not p['blink'] else 4); ctx.fill()
        if not p['blink']:
            setc(ctx, hexc('#141414')); circle(ctx, ex + lx*12, ey + ly*12, 9); ctx.fill()
        if p['lid'] > 0:
            setc(ctx, sk); ctx.rectangle(ex-40, ey-46, 80, 84*p['lid']*0.5); ctx.fill()
    setc(ctx, outfit.get('brow', HAIR)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    b = p['brow']
    for side in (-1, 1):
        ex = side*46
        ctx.move_to(ex - side*26, hy-56 - b*12); ctx.line_to(ex + side*26, hy-48 + b*4); ctx.stroke()
    if p['beard']:
        L = p['beard']; setc(ctx, outfit.get('beardc', hexc('#5A3A26'))); ctx.new_path()
        ctx.move_to(-124, hy+2); ctx.curve_to(-128, hy+120, -70, hy+110 + L*0.7, 0, hy+120 + L)
        ctx.curve_to(70, hy+110 + L*0.7, 128, hy+120, 124, hy+2)
        ctx.line_to(100, hy+30); ctx.curve_to(70, hy+64, 30, hy+52, 0, hy+56); ctx.curve_to(-30, hy+52, -70, hy+64, -100, hy+30); ctx.close_path(); ctx.fill()
    if p['stache']:
        setc(ctx, outfit.get('beardc', HAIR))
        for side in (-1, 1):
            ctx.save(); ctx.translate(side*26, hy+50); ctx.rotate(side*0.25); ellipse(ctx, 0, 0, 30, 8); ctx.fill(); ctx.restore()
    my = hy + 74
    if outfit.get('lady'):
        setc(ctx, (0.9, 0.45, 0.45, 0.45)); circle(ctx, -78, hy+52, 22); ctx.fill(); circle(ctx, 78, hy+52, 22); ctx.fill()
    if p['smile'] > 0:
        setc(ctx, hexc('#5a1a1a')); ctx.move_to(-40, my-6); ctx.curve_to(-20, my+26*p['smile'], 20, my+26*p['smile'], 40, my-6); ctx.close_path(); ctx.fill()
    else:
        m = p['mouth']; setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, my, 20 + 8*m, 4 + 20*m); ctx.fill()
    if p['sweat']:
        setc(ctx, hexc('#7FC4F0')); ctx.move_to(110, hy-60); ctx.curve_to(95, hy-25, 100, hy-5, 112, hy-5); ctx.curve_to(124, hy-5, 128, hy-25, 110, hy-60); ctx.fill()
    ctx.restore()

def dance_pose(t, ph, **kw):
    a = math.sin(t*6.5 + ph); b = math.sin(t*5.1 + ph*1.7)
    d = dict(la=(125 + 45*a, 45 + 30*b), ra=(125 - 45*a, 45 - 30*b), run=t*7 + ph, look=(0.5*math.sin(t*2 + ph), -0.2),
             mouth=0.5 + 0.3*a, brow=0.6)
    d.update(kw); return d

def dancer(ctx, x, y, s, outfit, t, ph, **kw):
    bob = abs(math.sin(t*6.5 + ph))*28*s; tilt = math.sin(t*3.2 + ph)*0.09
    ctx.save(); ctx.translate(x, y - bob); ctx.rotate(tilt)
    person(ctx, 0, 0, s, outfit, dance_pose(t, ph, **kw)); ctx.restore()

def lying(ctx, x, y, s, outfit, **kw):
    ctx.save(); ctx.translate(x, y - 125*s); ctx.rotate(-math.pi/2)
    d = dict(blink=True, mouth=0.5, sweat=True, la=(10, 5), ra=(10, 5)); d.update(kw)
    person(ctx, 0, 0, s, outfit, d); ctx.restore()

TROF = dict(kind='dress', top=hexc('#B2563E'), skirt=hexc('#6E8B5A'), apron=hexc('#E9E2CF'), lady=True, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), shoes=hexc('#3A2A1F'), lace=hexc('#E9E2CF'))
TROF_R = dict(TROF, shoes=hexc('#D3322B'))
LADY2 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#8E3B36'), apron=None, lady=True, hair=hexc('#2A1E16'), shoes=hexc('#3A2A1F'), coifc=hexc('#E6D9B8'))
LADY3 = dict(kind='dress', top=hexc('#C79A3E'), skirt=hexc('#4C5E7A'), apron=hexc('#EDE4CF'), lady=True, hair=hexc('#A06A3A'), shoes=hexc('#2A2A2A'), skin=SKIN2)
MAN1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hatc=hexc('#2F4A6B'))
MAN2 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), belt=hexc('#8E3B36'), hatc=hexc('#5A3420'), hair=hexc('#7A4A2A'), beardc=hexc('#7A4A2A'))
MAN3 = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hatc=hexc('#8E3B36'), skin=SKIN2)
DOC = dict(kind='robe', top=hexc('#26262C'), shoes=hexc('#151515'), trim=hexc('#8E3B36'), collar=hexc('#F1ECE0'), hatc=hexc('#1A1A1F'), beardc=hexc('#9A9088'), hair=hexc('#9A9088'), brow=hexc('#6A6058'))
DOC2 = dict(DOC, trim=GOLD, beardc=hexc('#3A2A20'), hair=hexc('#3A2A20'), brow=hexc('#3A2A20'))
MUS = dict(top=hexc('#D9A93A'), sleeve=hexc('#8E3B36'), pants=hexc('#8E3B36'), shoes=hexc('#2A1E16'), hatc=hexc('#2F6B4F'), feather=hexc('#F1ECE0'))
MUS2 = dict(top=hexc('#2F6B4F'), sleeve=hexc('#E9E2CF'), pants=hexc('#D9A93A'), shoes=hexc('#2A1E16'), hatc=hexc('#8E3B36'), feather=YELLOW, skin=SKIN2)
PRIEST = dict(kind='robe', top=hexc('#3A3550'), shoes=hexc('#151515'), trim=hexc('#E9E2CF'), hatc=hexc('#2A2638'), hair=hexc('#8A8078'), brow=hexc('#6A6058'))
CROWD = [MAN1, LADY2, MAN2, LADY3, MAN3, TROF]

# ---------- props ----------
def drum(ctx, x, y, s, hit=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#8E3B36')); rrect(ctx, -90, -60, 180, 120, 20); ctx.fill()
    setc(ctx, hexc('#E9E2CF')); ellipse(ctx, 0, -60, 90, 22); ctx.fill()
    ctx.save(); rrect(ctx, -90, -60, 180, 120, 20); ctx.clip()
    setc(ctx, GOLD); ctx.set_line_width(6)
    for i in range(-2, 3): ctx.move_to(i*40 - 20, -40); ctx.line_to(i*40 + 20, 60); ctx.stroke()
    ctx.restore()
    setc(ctx, hexc('#5A3420')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-30, -70 - 40*hit); ctx.line_to(-90, -170 - 30*hit); ctx.stroke()
    ctx.restore()

def lute(ctx, x, y, s, rot=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); rrect(ctx, -16, -260, 32, 200, 8); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); ctx.save(); ctx.translate(0, -265); ctx.rotate(-0.5); rrect(ctx, -18, -50, 36, 60, 6); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#C7783E')); ellipse(ctx, 0, 0, 95, 115); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); circle(ctx, 0, -20, 26); ctx.fill()
    setc(ctx, hexc('#F1ECE0', 0.8)); ctx.set_line_width(2)
    for i in (-6, -2, 2, 6): ctx.move_to(i, -260); ctx.line_to(i, 60); ctx.stroke()
    ctx.restore()

def flute(ctx, x, y, s, rot=0.4):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#C7A86A')); rrect(ctx, -12, -160, 24, 260, 10); ctx.fill()
    ctx.move_to(-12, 90); ctx.line_to(12, 90); ctx.line_to(30, 140); ctx.line_to(-30, 140); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5A3420'))
    for i in range(5): circle(ctx, 0, -100 + i*36, 6); ctx.fill()
    ctx.restore()

def note(ctx, x, y, s, col=INK):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col)
    ellipse(ctx, -30, 60, 30, 22); ctx.fill(); ellipse(ctx, 50, 40, 30, 22); ctx.fill()
    ctx.rectangle(-4, -60, 10, 122); ctx.fill(); ctx.rectangle(76, -80, 10, 122); ctx.fill()
    ctx.move_to(-4, -60); ctx.line_to(86, -80); ctx.line_to(86, -50); ctx.line_to(-4, -30); ctx.close_path(); ctx.fill()
    ctx.restore()

def shoe(ctx, x, y, s, col=hexc('#D3322B'), flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    setc(ctx, (0, 0, 0, 0.25)); ellipse(ctx, 10, 20, 150, 22); ctx.fill()
    setc(ctx, col); ctx.move_to(-140, 10); ctx.curve_to(-150, -60, -90, -80, -60, -70)
    ctx.curve_to(-20, -40, 40, -40, 90, -40); ctx.curve_to(150, -40, 160, 10, 140, 14); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E1F1A')); ellipse(ctx, -70, -60, 50, 14); ctx.fill()
    setc(ctx, hexc('#3A1410')); ctx.rectangle(-140, 6, 290, 12); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 30, -40, 12); ctx.fill()
    ctx.restore()

def cross(ctx, x, y, s, col=GOLD):
    setc(ctx, col); ctx.rectangle(x - 8*s, y - 50*s, 16*s, 100*s); ctx.fill(); ctx.rectangle(x - 32*s, y - 26*s, 64*s, 14*s); ctx.fill()

def tag_card(ctx, x, y, w, line1, line2, icon_col, t_in, t, col2=RED, icon=None):
    if t < t_in: return
    k = back_out((t - t_in)/0.35)
    ctx.save(); ctx.translate(x + w/2, y + 90); ctx.scale(k, k); ctx.translate(-(x + w/2), -(y + 90))
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, x + 8, y + 12, w, 180, 34); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, x, y, w, 180, 34); ctx.fill()
    setc(ctx, icon_col); circle(ctx, x + 85, y + 90, 50); ctx.fill()
    if icon: ctext(ctx, x + 85, y + 108, icon, 52, WHITE)
    font_face(ctx, 46); setc(ctx, INK); ctx.move_to(x + 160, y + 78); ctx.show_text(line1)
    font_face(ctx, 54); setc(ctx, col2); ctx.move_to(x + 160, y + 146); ctx.show_text(line2)
    ctx.restore()

def big_card(ctx, cx, cy, txt, t_in, t, bg=(0.98, 0.97, 0.94, 1), fg=INK, size=90, w=None, rot=0.0):
    if t < t_in: return
    k = back_out((t - t_in)/0.35)
    font_face(ctx, size); ext = ctx.text_extents(txt); ww = w or ext.width + 120
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -ww/2 + 8, -size*0.95 + 12, ww, size*1.9, 36); ctx.fill()
    setc(ctx, bg); rrect(ctx, -ww/2, -size*0.95, ww, size*1.9, 36); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, fg)
    ctx.restore()

# ---------- backgrounds ----------
def sky(ctx, top, bot):
    g = cairo.LinearGradient(0, -400, 0, 1300); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()

def cathedral(ctx, x, base, s, col=hexc('#C98A7A'), dark=hexc('#9E6458')):
    """Strasbourg cathedral west front: one spire on the north (left) tower"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.rectangle(-200, -700, 400, 700); ctx.fill()           # facade
    ctx.rectangle(-200, -980, 160, 300); ctx.fill()                            # north tower
    ctx.move_to(-200, -980); ctx.line_to(-120, -1500); ctx.line_to(-40, -980); ctx.close_path(); ctx.fill()  # spire
    setc(ctx, dark); circle(ctx, 0, -480, 90); ctx.fill()                      # rose window
    setc(ctx, col); circle(ctx, 0, -480, 40); ctx.fill()
    setc(ctx, dark)
    for dx in (-130, 0, 130):
        ctx.new_path(); ctx.move_to(dx - 45, 0); ctx.line_to(dx - 45, -170); ctx.arc(dx, -170, 45, math.pi, 2*math.pi); ctx.line_to(dx + 45, 0); ctx.close_path(); ctx.fill()
    for i in range(4): ctx.rectangle(-170 + i*30, -940, 12, 220); ctx.fill()
    for dx in (-150, 110):
        ctx.rectangle(dx, -680, 40, 120); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-124, -1560, 8, 70); ctx.fill()
    ctx.restore()

HOUSE_COLS = [hexc('#E9D9B0'), hexc('#D9A27A'), hexc('#E8C46A'), hexc('#B8C9A6'), hexc('#E3B6A8')]
def house(ctx, x, base, w, h, col, roof=hexc('#8E3B36'), beam=hexc('#4A2E20'), win=hexc('#F2D27A'), door=False):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, roof); ctx.move_to(x - 30, base - h + 6); ctx.line_to(x + w/2, base - h - w*0.75); ctx.line_to(x + w + 30, base - h + 6); ctx.close_path(); ctx.fill()
    setc(ctx, beam)
    for fy in (base - h, base - h*0.5, base - 14):
        ctx.rectangle(x, fy, w, 14); ctx.fill()
    for fx in (x, x + w/2 - 7, x + w - 14):
        ctx.rectangle(fx, base - h, 14, h); ctx.fill()
    ctx.set_line_width(12)
    for (x0, x1) in ((x, x + w/2), (x + w/2, x + w)):
        ctx.move_to(x0, base - h*0.5); ctx.line_to(x1, base - h); ctx.stroke()
        ctx.move_to(x1, base - h*0.5); ctx.line_to(x0, base - h); ctx.stroke()
    setc(ctx, win)
    for fx in (x + w*0.12, x + w*0.62):
        rrect(ctx, fx, base - h*0.42, w*0.26, h*0.2, 8); ctx.fill()
    if door:
        setc(ctx, hexc('#5A3420')); ctx.new_path(); ctx.move_to(x + w*0.38, base); ctx.line_to(x + w*0.38, base - h*0.3)
        ctx.arc(x + w/2, base - h*0.3, w*0.12, math.pi, 2*math.pi); ctx.line_to(x + w*0.62, base); ctx.close_path(); ctx.fill()

def cobbles(ctx, y0, col=hexc('#B79A72'), dark=hexc('#A68A64')):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, dark)
    for r in range(12):
        for i in range(-8, 22):
            rrect(ctx, i*110 + (r % 2)*55, y0 + 20 + r*70, 90, 50, 18); ctx.fill()

def bg_town(ctx, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0'), cath=True):
    sky(ctx, top, bot)
    if cath: cathedral(ctx, 540, 1100, 0.75)
    for i, hx in enumerate((-300, 40, 640, 980)):
        house(ctx, hx, 1300, 360, 520 + (i % 2)*80, HOUSE_COLS[i % 5])
    cobbles(ctx, 1300)

def bg_street(ctx, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0')):
    sky(ctx, top, bot)
    house(ctx, -260, 1300, 420, 760, HOUSE_COLS[1])
    house(ctx, 200, 1300, 460, 820, HOUSE_COLS[0], door=True)
    house(ctx, 700, 1300, 440, 740, HOUSE_COLS[3])
    cobbles(ctx, 1300)

def bg_hall(ctx):
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for i in range(-6, 16): ctx.rectangle(i*160, -400, 22, 1800); ctx.fill()
    ctx.rectangle(-800, 150, 2700, 40); ctx.fill()
    for i, (bx, c) in enumerate(((120, RED), (430, GREEN), (740, hexc('#2F4A6B')), (1050, RED))):  # guild banners
        setc(ctx, c); ctx.move_to(bx - 80, 190); ctx.line_to(bx + 80, 190); ctx.line_to(bx + 80, 520); ctx.line_to(bx, 470); ctx.line_to(bx - 80, 520); ctx.close_path(); ctx.fill()
        setc(ctx, GOLD); circle(ctx, bx, 320, 40); ctx.fill()
        setc(ctx, c); ctx.rectangle(bx - 12, 290, 24, 60); ctx.fill(); ctx.rectangle(bx - 30, 308, 60, 22); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for wx in (-20, 280, 590, 900):
        rrect(ctx, wx + 50, 600, 110, 220, 50); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()

def stage(ctx, k):
    if k <= 0: return
    ctx.save(); ctx.translate(540, 1080); ctx.scale(1, k); ctx.translate(-540, -1080)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-100, 1000, 1280, 80); ctx.fill()
    setc(ctx, hexc('#6E4428')); ctx.rectangle(-100, 1080, 1280, 220); ctx.fill()
    setc(ctx, hexc('#5A3420'))
    for i in range(10): ctx.rectangle(-60 + i*140, 1080, 16, 220); ctx.fill()
    setc(ctx, RED)
    for i in range(14):
        ctx.move_to(-100 + i*100, 1080); ctx.line_to(-50 + i*100, 1140); ctx.line_to(i*100, 1080); ctx.close_path(); ctx.fill()
    ctx.restore()

def horse(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    c = hexc('#8A5A36'); d = hexc('#5E3A22')
    for i, lx in enumerate((-150, -110, 110, 150)):
        sw = math.sin(t*8 + i*1.6)*18
        setc(ctx, d if i % 2 else c); rrect(ctx, lx - 18 + sw*0.4, -230, 36, 230, 14); ctx.fill()
        setc(ctx, hexc('#2A1E16')); rrect(ctx, lx - 22 + sw, -24, 44, 26, 8); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -280, 200, 95); ctx.fill()
    ctx.move_to(130, -320); ctx.line_to(220, -480); ctx.line_to(280, -450); ctx.line_to(200, -260); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(255, -480); ctx.rotate(0.45); rrect(ctx, -40, -40, 160, 75, 34); ctx.fill(); ctx.restore()
    setc(ctx, d); ctx.move_to(220, -520); ctx.line_to(240, -560); ctx.line_to(250, -510); ctx.close_path(); ctx.fill()
    ctx.move_to(130, -330); ctx.line_to(200, -470); ctx.line_to(225, -460); ctx.line_to(160, -320); ctx.close_path(); ctx.fill()  # mane
    ctx.move_to(-195, -300); ctx.curve_to(-260, -280, -270, -180, -240, -140 + math.sin(t*4)*10); ctx.line_to(-215, -150); ctx.curve_to(-230, -220, -220, -270, -190, -270); ctx.close_path(); ctx.fill()  # tail
    setc(ctx, hexc('#141414')); circle(ctx, 268, -478, 9); ctx.fill()
    ctx.restore()

def wheel(ctx, x, y, r, ang):
    setc(ctx, hexc('#4A2E20')); ctx.set_line_width(16); circle(ctx, x, y, r); ctx.stroke()
    ctx.set_line_width(10)
    for i in range(6):
        a = ang + i*math.pi/3; ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r, y + math.sin(a)*r); ctx.stroke()
    circle(ctx, x, y, 18); ctx.fill()

def chapel_hill(ctx, top=hexc('#9CC3D6'), bot=hexc('#F0DDB8')):
    sky(ctx, top, bot)
    setc(ctx, hexc('#8FA86A')); ctx.move_to(-800, 1000); ctx.curve_to(0, 900, 500, 500, 1000, 540); ctx.curve_to(1300, 560, 1600, 700, 1900, 800); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    # grotto + chapel of St Vitus on the hill
    setc(ctx, hexc('#7A7468')); ctx.move_to(620, 620); ctx.curve_to(660, 480, 880, 470, 940, 600); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2420')); ctx.new_path(); ctx.arc(780, 600, 70, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#E9DFC8')); ctx.rectangle(900, 420, 200, 190); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.move_to(880, 430); ctx.line_to(1000, 320); ctx.line_to(1120, 430); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.new_path(); ctx.move_to(970, 610); ctx.line_to(970, 520); ctx.arc(1000, 520, 30, math.pi, 2*math.pi); ctx.line_to(1030, 610); ctx.close_path(); ctx.fill()
    cross(ctx, 1000, 280, 0.8)
    setc(ctx, hexc('#C9A57A')); ctx.move_to(-800, 1500); ctx.curve_to(0, 1380, 500, 900, 920, 620); ctx.line_to(960, 630); ctx.curve_to(600, 1000, 300, 1500, 300, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6F8F5A'))
    for (tx, ty, r) in ((120, 880, 70), (300, 840, 60), (1150, 700, 80), (40, 950, 50)):
        ctx.rectangle(tx - 10, ty, 20, 80); ctx.fill(); circle(ctx, tx, ty - 20, r); ctx.fill()

def rays(ctx, t, base=hexc('#2E3A3A'), col=(0.96, 0.75, 0.24)):
    setc(ctx, base); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    for i in range(18):
        a = i/18*2*math.pi + t*0.3
        setc(ctx, col + (0.10 if i % 2 else 0.04,))
        ctx.move_to(540, 900); ctx.line_to(540 + math.cos(a)*1900, 900 + math.sin(a)*1900); ctx.line_to(540 + math.cos(a + 0.17)*1900, 900 + math.sin(a + 0.17)*1900); ctx.close_path(); ctx.fill()

# ---------- scenes ----------
def cam(ctx, zoom, cx, cy, t, shake=0.0, rot=0.0):
    ctx.identity_matrix(); ctx.translate(W/2 + noise1(t*4, 1)*shake, H/2 + noise1(t*4, 7)*shake)
    ctx.rotate(rot); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy)
def bump(t, t0, d=0.35): return clamp((t - t0)/0.08)*(1 - clamp((t - t0 - 0.08)/d))

def s1(ctx, t):  # hook: whole town dancing 0-6.0
    cam(ctx, lerp(1.0, 1.12, smooth(t/6.0)), 540, 1000, t, 2 + 6*bump(t, 4.36))
    bg_town(ctx)
    for i, (x, y, s, o) in enumerate(((180, 1640, 0.62, MAN2), (900, 1640, 0.62, LADY3), (540, 1720, 0.78, TROF))):
        dancer(ctx, x, y, s, o, t, i*1.9, hat='coif' if o.get('lady') else 'beret', smile=0.0)
    big_card(ctx, 540, 330, 'ЦЕЛЫЙ ГОРОД В ПЛЯС', 2.2, t, bg=RED, fg=WHITE, size=70)
    if t > 4.36:
        k2 = back_out((t - 4.36)/0.3)
        ctx.save(); ctx.translate(540, 560 + math.sin(t*5)*12); ctx.scale(k2, k2); ctext(ctx, 0, 70, '?', 200, YELLOW); ctx.restore()

def s2(ctx, t):  # Strasbourg 1518 6.0-9.2
    k = (t - 6.0)/3.2
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, lerp(1000, 950, k), t, 2)
    bg_town(ctx, top=hexc('#7FB5D4'))
    # people walking normally (nobody dances yet)
    for i, (o, x0, dirn) in enumerate(((MAN1, 120, 1), (LADY2, 980, -1), (MAN3, 300, 1))):
        x = x0 + dirn*(t - 6.0)*60
        person(ctx, x, 1700 if i != 2 else 1640, 0.5 if i == 2 else 0.6, o, dict(run=t*6 + i, hat='coif' if o.get('lady') else 'beret', look=(dirn, 0), flip=dirn))
    big_card(ctx, 540, 260, 'СТРАСБУРГ', 6.1, t, size=86)
    big_card(ctx, 540, 470, '1518', 7.08, t, bg=YELLOW, size=100)

def s3(ctx, t):  # Frau Troffea steps out and starts dancing 9.2-12.7
    k = (t - 9.2)/3.5
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 1020, t, 2 + 5*bump(t, 11.84))
    bg_street(ctx)
    start = 11.84
    if t < start:
        walk = smooth((t - 9.3)/1.4)
        person(ctx, lerp(430, 540, walk), 1700, 0.92, TROF, dict(hat='coif', run=t*6 if t < 10.7 else 0, look=(0.3, 0), smile=0.4))
    else:
        dancer(ctx, 540, 1700, 0.92, TROF, t, 0, hat='coif', brow=0.8, mouth=0.6)
    # neighbours peek out of the windows
    if t > 12.0:
        kk = smooth((t - 12.0)/0.3)
        for (wx, wy, ww, wh, o, lk) in ((0.4, 989.6, 109.2, 152, MAN2, 1), (752.8, 1001.2, 114.4, 148, LADY2, -1)):
            ctx.save(); rrect(ctx, wx, wy, ww, wh, 8); ctx.clip()
            setc(ctx, hexc('#3A2A1F')); ctx.rectangle(wx, wy, ww, wh); ctx.fill()
            person(ctx, wx + ww/2, wy + wh/2 + 30 + 680*0.3 + (1 - kk)*140, 0.3, o, dict(hat='coif' if o.get('lady') else None, look=(lk, 0.3), mouth=0.8, brow=1.0))
            ctx.restore()
    tag_card(ctx, 140, 230, 800, 'ГОРОЖАНКА', 'ФРАУ ТРОФФЕА', hexc('#B2563E'), 9.96, t, icon='Ф')

def s4(ctx, t):  # no music, all day, next day again 12.7-15.8
    # day -> night -> day
    ph = clamp((t - 13.6)/1.0)  # 0..1 sunset to night
    rise = clamp((t - 14.6)/0.7)
    night = math.sin(ph*math.pi/2)*(1 - rise)
    top = tuple(lerp(a, b, night) for a, b in zip(hexc('#8FC0DA'), hexc('#1E2A4A')))
    bot = tuple(lerp(a, b, night) for a, b in zip(hexc('#F1E3C0'), hexc('#4A3F5E')))
    cam(ctx, lerp(1.0, 1.08, smooth((t - 12.7)/3.1)), 540, 1000, t, 2)
    sky(ctx, top, bot)
    # sun arcs down, moon, sun again
    sa = lerp(-0.3, 1.25, ph) if rise == 0 else lerp(-0.4, 0.15, rise)
    sx = 540 + math.sin(sa*math.pi/2)*-420 if rise == 0 else 540 - 420 + rise*200
    sy = 260 + (1 - math.cos(sa*math.pi/2))*700 if rise == 0 else lerp(900, 330, rise)
    setc(ctx, hexc('#F7C84A')); circle(ctx, sx + 600, sy, 90); ctx.fill()
    if night > 0.2:
        setc(ctx, (0.95, 0.93, 0.85, clamp((night - 0.2)*2))); circle(ctx, 260, 330, 70); ctx.fill()
        setc(ctx, top); circle(ctx, 290, 310, 60); ctx.fill()
    house(ctx, -260, 1300, 420, 760, HOUSE_COLS[1]); house(ctx, 200, 1300, 460, 820, HOUSE_COLS[0], door=True); house(ctx, 700, 1300, 440, 740, HOUSE_COLS[3])
    cobbles(ctx, 1300)
    if night > 0: setc(ctx, (0.1, 0.12, 0.25, 0.45*night)); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    dancer(ctx, 540, 1700, 0.92, TROF, t, 0, hat='coif', sweat=t > 14.0, brow=0.9)
    if t < 13.6:
        if t > 12.84:
            kk = back_out((t - 12.84)/0.3)
            ctx.save(); ctx.translate(540, 360); ctx.scale(kk, kk)
            setc(ctx, (0.98, 0.97, 0.94, 1)); circle(ctx, 0, 0, 170); ctx.fill()
            note(ctx, -25, 0, 1.3)
            setc(ctx, RED); ctx.set_line_width(26); circle(ctx, 0, 0, 150); ctx.stroke(); ctx.move_to(-105, -105); ctx.line_to(105, 105); ctx.stroke()
            ctx.restore()
    elif t < 14.6:
        big_card(ctx, 540, 330, 'ВЕСЬ ДЕНЬ', 13.76, t, size=90)
    else:
        big_card(ctx, 540, 330, 'И СНОВА!', 15.24, t, bg=YELLOW, size=100, rot=-0.05)

def s5(ctx, t):  # a week later: 30 people 15.8-18.5
    k = (t - 15.8)/2.7
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2)
    bg_town(ctx)
    slots = [(160, 1560, 0.5), (920, 1560, 0.5), (360, 1580, 0.52), (720, 1580, 0.52), (60, 1640, 0.58), (1020, 1640, 0.58),
             (260, 1700, 0.62), (820, 1700, 0.62), (540, 1740, 0.7)]
    order = [8, 6, 7, 2, 3, 0, 1, 4, 5]
    for n, si in enumerate(order):
        tin = 16.0 + n*0.17
        if t < tin: continue
        x, y, s = slots[si]; o = TROF if si == 8 else CROWD[si % 5]
        kk = back_out((t - tin)/0.3)
        ctx.save(); ctx.translate(x, y); ctx.scale(kk, kk); ctx.translate(-x, -y)
        dancer(ctx, x, y, s, o, t, si*1.3, hat='coif' if o.get('lady') else 'beret')
        ctx.restore()
    big_card(ctx, 540, 260, 'ЧЕРЕЗ НЕДЕЛЮ', 16.22, t, size=76)
    big_card(ctx, 540, 470, '30 ЧЕЛОВЕК', 17.46, t, bg=RED, fg=WHITE, size=90, rot=-0.04)

def s6(ctx, t):  # doctors: hot blood -> cure by dancing 18.5-22.9
    k = (t - 18.5)/4.4
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2 + 6*bump(t, 22.36))
    setc(ctx, hexc('#D9CBB0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7A5232'))  # bookshelf
    ctx.rectangle(80, 500, 920, 760); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for r in range(4): ctx.rectangle(80, 520 + r*190, 920, 18); ctx.fill()
    bc = [RED, GREEN, hexc('#2F4A6B'), GOLD, hexc('#8E3B36'), hexc('#E9E2CF')]
    for r in range(4):
        x = 110
        for i in range(14):
            w = 36 + (i*7 + r*5) % 22; hh = 120 + (i*13 + r*7) % 40
            setc(ctx, bc[(i + r*2) % 6]); ctx.rectangle(x, 520 + r*190 + 190 - hh, w, hh - 4); ctx.fill(); x += w + 8
            if x > 960: break
    setc(ctx, hexc('#9C7A55')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    hop = t > 22.36
    talk = 0.5 + 0.5*abs(math.sin(t*14)) if 19.7 < t < 22.4 else 0.1
    if hop:
        dancer(ctx, 300, 1700, 0.88, DOC, t, 0.5, hat='doctor', beard=120, smile=0.6)
    else:
        person(ctx, 300, 1700, 0.88, DOC, dict(hat='doctor', beard=120, look=(1, 0), la=(15, 10), ra=(150, 60) if t > 20.2 else (60, 70), mouth=talk, brow=-0.4))
    person(ctx, 790, 1700, 0.85, DOC2, dict(hat='doctor', stache=True, look=(-1, 0), la=(60, 60), ra=(20, 10), brow=0.6 if hop else 0.2,
                                          mouth=0.9 if hop else 0.1))
    # open book in doc2's hands
    setc(ctx, hexc('#F5EEDC')); ctx.move_to(560, 1210); ctx.line_to(660, 1190); ctx.line_to(660, 1290); ctx.line_to(560, 1310); ctx.close_path(); ctx.fill()
    ctx.move_to(660, 1190); ctx.line_to(760, 1210); ctx.line_to(760, 1310); ctx.line_to(660, 1290); ctx.close_path(); ctx.fill()
    tag_card(ctx, 140, 160, 800, 'УЧЁНЫЕ', 'ВРАЧИ', hexc('#26262C'), 19.46, t, icon='В', col2=hexc('#26262C'))
    if t > 20.28 and not hop:
        big_card(ctx, 540, 480, 'ГОРЯЧАЯ КРОВЬ', 20.28, t, bg=RED, fg=WHITE, size=76)
    if hop:
        big_card(ctx, 540, 480, 'ЛЕЧИТСЯ ТАНЦАМИ!', 22.36, t, bg=YELLOW, size=72, rot=-0.05)

def s7(ctx, t):  # guild halls, stage, musicians 22.9-27.4
    k = (t - 22.9)/4.5
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2)
    bg_hall(ctx)
    st = smooth((t - 25.36)/0.4)
    stage(ctx, st)
    if t > 26.36:  # musicians on stage
        for i, (mx, o) in enumerate(((240, MUS), (540, MUS2), (840, MUS))):
            kk = back_out((t - 26.36 - i*0.1)/0.3)
            if kk <= 0: continue
            ctx.save(); ctx.translate(mx, 1000); ctx.scale(kk, kk); ctx.translate(-mx, -1000)
            bob = abs(math.sin(t*8 + i))*8
            if i == 0:
                person(ctx, mx, 1000 - bob, 0.55, o, dict(hat='beret', look=(1, 0.3), la=(60, 60), ra=(70, 50), smile=0.5))
                drum(ctx, mx + 15, 1000 - 0.55*330, 0.7, hit=abs(math.sin(t*8)))
            elif i == 1:
                person(ctx, mx, 1000 - bob, 0.55, o, dict(hat='beret', look=(0, 0.3), la=(80, 70), ra=(40, 80), smile=0.5))
                lute(ctx, mx, 1000 - 0.55*400, 0.7)
            else:
                person(ctx, mx, 1000 - bob, 0.55, o, dict(hat='beret', look=(-0.5, 0), la=(100, 80), ra=(100, 80), mouth=0.2, flip=-1))
                flute(ctx, mx - 10, 1000 - 0.55*640, 0.7, rot=0.5)
            ctx.restore()
        for i in range(3):
            note(ctx, 200 + i*340 + math.sin(t*3 + i)*30, 640 - ((t*120 + i*90) % 260), 0.5, col=YELLOW)
    for i, (x, o) in enumerate(((180, MAN1), (540, LADY3), (900, MAN2))):
        dancer(ctx, x, 1720, 0.66, o, t, i*2.1, hat='coif' if o.get('lady') else 'beret')
    tag_card(ctx, 140, 120, 800, 'ПОД ПЛЯСКИ', 'ЗАЛЫ ГИЛЬДИЙ', hexc('#7A5232'), 24.52, t, icon='Г', col2=hexc('#8E3B36'))

def s8(ctx, t):  # ~400 dancers, people collapse 27.4-31.1
    k = (t - 27.4)/3.7
    cam(ctx, lerp(1.08, 0.98, smooth(k)), 540, 1000, t, 2 + 8*bump(t, 29.9))
    bg_town(ctx, top=hexc('#E8A66A'), bot=hexc('#F1DDB0'))
    fall = t > 29.9
    rows = [(1380, 0.36, 9), (1470, 0.42, 8), (1570, 0.5, 7), (1690, 0.6, 6)]
    fallen = {(3, 1), (3, 4)}
    for r, (y, s, n) in enumerate(rows):
        for i in range(n):
            x = (i + 0.5)*1080/n + (r % 2)*30 - 15
            o = CROWD[(i + r*2) % 6]
            if fall and (r, i) in fallen:
                continue
            else:
                dancer(ctx, x, y, s, o, t, i*1.1 + r*0.7, hat='coif' if o.get('lady') else 'beret', sweat=fall)
    if fall:
        lying(ctx, 450, 1800, 0.55, MAN1); lying(ctx, 990, 1820, 0.55, MAN3)
    big_card(ctx, 540, 330, 'ОКОЛО 400', 28.46, t, bg=RED, fg=WHITE, size=110, rot=-0.04)
    if fall: big_card(ctx, 540, 560, 'БЕЗ СИЛ', 29.9, t, size=80)

def s9(ctx, t):  # music banned 31.1-32.5
    cam(ctx, lerp(1.0, 1.06, smooth((t - 31.1)/1.4)), 540, 960, t, 2 + 10*bump(t, 31.76))
    rays(ctx, t, base=hexc('#3A2E2A'))
    drum(ctx, 320, 1000, 1.6)
    lute(ctx, 720, 1050, 1.3, rot=0.35)
    if t > 31.76:
        kk = clamp((t - 31.76)/0.12); sc = lerp(2.2, 1.0, kk)
        ctx.save(); ctx.translate(540, 900); ctx.scale(sc, sc)
        setc(ctx, (0.85, 0.2, 0.18, kk)); ctx.set_line_width(16); rrect(ctx, -440, -100, 880, 200, 30); ctx.stroke()
        ctext(ctx, 0, 34, 'ЗАПРЕЩЕНО', 92, (0.85, 0.2, 0.18, kk)); ctx.restore()
    big_card(ctx, 540, 330, 'МУЗЫКУ — НЕЛЬЗЯ', 31.46, t, size=70)

def s10(ctx, t):  # wagon to the shrine of St Vitus 32.5-34.95
    k = (t - 32.5)/2.45
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 2)
    chapel_hill(ctx)
    cx = lerp(80, 330, k); cy = 1640
    horse(ctx, cx + 470, cy, 0.9, t)
    setc(ctx, hexc('#4A2E20')); ctx.set_line_width(12); ctx.move_to(cx + 200, cy - 250); ctx.line_to(cx + 400, cy - 290); ctx.stroke()
    for i, (dx, o) in enumerate(((-120, TROF), (0, MAN1), (120, LADY3))):
        dancer(ctx, cx + dx, cy - 140, 0.42, o, t, i*2, hat='coif' if o.get('lady') else 'beret', sweat=True)
    setc(ctx, hexc('#8A5E3A')); ctx.rectangle(cx - 230, cy - 300, 460, 170); ctx.fill()
    setc(ctx, hexc('#6A4428'))
    for i in range(4): ctx.rectangle(cx - 230, cy - 290 + i*42, 460, 10); ctx.fill()
    wheel(ctx, cx - 140, cy - 100, 100, -t*4); wheel(ctx, cx + 140, cy - 100, 100, -t*4)
    tag_card(ctx, 140, 160, 800, 'СВЯТЫНЯ', 'СВЯТОГО ВИТА', GOLD, 33.72, t, icon='+', col2=hexc('#8E4F25'))

def s11(ctx, t):  # red shoes, dance fades 34.95-37.9
    k = (t - 34.95)/2.95
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2)
    setc(ctx, hexc('#3E3546')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#4E4458'))
    ctx.new_path(); ctx.move_to(240, 1300); ctx.line_to(240, 520); ctx.arc(540, 520, 300, math.pi, 2*math.pi); ctx.line_to(840, 1300); ctx.close_path(); ctx.fill()
    for cx in (130, 950):  # candles
        setc(ctx, hexc('#EFE2C0')); ctx.rectangle(cx - 20, 900, 40, 220); ctx.fill()
        setc(ctx, (1, 0.8, 0.3, 0.3)); circle(ctx, cx, 870, 70 + math.sin(t*9 + cx)*5); ctx.fill()
        setc(ctx, YELLOW); ellipse(ctx, cx, 875, 14, 26 + math.sin(t*11 + cx)*3); ctx.fill()
    cross(ctx, 540, 640, 2.2)
    setc(ctx, hexc('#6E5A48')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    calm = smooth((t - 36.98)/0.8)
    red = t > 35.7
    o = TROF_R if red else TROF
    if calm < 1:
        ctx.save(); ctx.translate(0, 0)
        amp = 1 - calm
        bob = abs(math.sin(t*6.5))*28*0.8*amp
        ctx.translate(380, 1700 - bob); ctx.rotate(math.sin(t*3.2)*0.09*amp)
        pose = dance_pose(t, 0, hat='coif', sweat=True)
        pose['la'] = (lerp(15, pose['la'][0], amp), lerp(10, pose['la'][1], amp)); pose['ra'] = (lerp(15, pose['ra'][0], amp), lerp(-10, pose['ra'][1], amp))
        pose['run'] = pose['run']*amp
        if calm > 0.5: pose.update(smile=0.6, brow=0.0, sweat=False)
        person(ctx, 0, 0, 0.8, o, pose); ctx.restore()
    else:
        person(ctx, 380, 1700, 0.8, o, dict(hat='coif', smile=0.6, look=(0.5, 0)))
    person(ctx, 800, 1700, 0.8, PRIEST, dict(hat='priest', look=(-1, 0.3), la=(15, 10), ra=(70, 60), smile=0.3))
    cross(ctx, 800 + 0.8*(108 + 140*math.sin(math.radians(70)) + 130*math.sin(math.radians(130))), 1700 - 0.8*260 + 0.8*(-260 + 140*math.cos(math.radians(70)) + 130*math.cos(math.radians(130))) - 30, 0.7)
    if red:
        kk = back_out((t - 35.7)/0.35)
        ctx.save(); ctx.translate(540, 380); ctx.scale(kk, kk)
        setc(ctx, (0.98, 0.97, 0.94, 1)); rrect(ctx, -330, -150, 660, 300, 40); ctx.fill()
        shoe(ctx, -130, 40, 0.9); shoe(ctx, 140, 40, 0.9)
        ctx.restore()
    if t > 36.98:
        kk = back_out((t - 36.98)/0.35)
        ctx.save(); ctx.translate(540, 680); ctx.scale(kk, kk)
        setc(ctx, GREEN); rrect(ctx, -300, -80, 600, 160, 40); ctx.fill()
        ctext(ctx, -40, 34, 'ПЛЯСКА', 72, WHITE)
        setc(ctx, WHITE); ctx.move_to(190, -50); ctx.line_to(190, 20); ctx.line_to(150, 20); ctx.line_to(215, 70); ctx.line_to(280, 20); ctx.line_to(240, 20); ctx.line_to(240, -50); ctx.close_path(); ctx.fill()
        ctx.restore()

def s12(ctx, t):  # ending 37.9-40.5
    k = (t - 37.9)/2.6
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 980, t, 1)
    bg_town(ctx, top=hexc('#F2B279'), bot=hexc('#F1DDB0'))
    setc(ctx, hexc('#E8913E', 0.8)); circle(ctx, 900, 500, 120); ctx.fill()
    person(ctx, 540, 1720, 0.95, TROF_R, dict(hat='coif', smile=0.7, look=(0, 0), la=(30, 20), ra=(30, -20)))
    person(ctx, 180, 1660, 0.6, MAN2, dict(hat='beret', smile=0.5, look=(1, 0), beard=60))
    person(ctx, 900, 1660, 0.6, LADY2, dict(hat='coif', smile=0.5, look=(-1, 0)))

SCENES = [(0.0, 6.0, s1), (6.0, 9.2, s2), (9.2, 12.7, s3), (12.7, 15.8, s4), (15.8, 18.5, s5), (18.5, 22.9, s6),
          (22.9, 27.4, s7), (27.4, 31.1, s8), (31.1, 32.5, s9), (32.5, 34.95, s10), (34.95, 37.9, s11), (37.9, DUR + 0.1, s12)]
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
def disp(w):
    s = w['text'].upper().strip('«»')
    core = s.rstrip('.,?!:;'); tail = s[len(core):]
    return FIX.get(core, core) + tail

_md = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def _w(txt): return _md.textlength(txt, font=font(80)) + 34
GROUPS = []; cur = []; cw = 0
for w in WORDS:
    ww = _w(disp(w))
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
    words = [disp(w) for w in g]
    base = 80
    while True:
        f = font(base); widths = [d.textlength(x, font=f) + base*0.42 for x in words]
        if sum(widths) <= 960 or base <= 50: break
        base -= 4
    x = (W - sum(widths))/2; y = 1500
    for w, txt, wd in zip(g, words, widths):
        if w['start'] - 0.02 <= t:
            age = t - w['start']; sc = 1 + 0.12*max(0, 1 - age/0.1)
            col = YELLOW if txt.strip('.,?!:;') in KEYS else WHITE
            col = tuple(int(c*255) for c in col[:3]); ff = font(base*sc)
            tw = d.textlength(txt, font=f); tws = d.textlength(txt, font=ff)
            d.text((x + (tw - tws)/2, y - (sc - 1)*base/2), txt, font=ff, fill=col, stroke_width=10, stroke_fill=(0, 0, 0))
        x += wd

# ---------- frame ----------
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.45*np.clip(((XX - W/2)/(W*0.8))**2 + ((YY - H/2)/(H*0.75))**2, 0, 1))[..., None].astype(np.float32)

def render_scene(fn, t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    fn(ctx, t); surf.flush()
    return np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)/255

def frame(t):
    idx = [i for i, (a, b, f) in enumerate(SCENES) if a <= t < b]
    idx = idx[0] if idx else len(SCENES) - 1
    a, b, fn = SCENES[idx]
    img = render_scene(fn, t)
    since = t - a
    if idx > 0 and since < 0.25:
        z = 1 + 0.08*(1 - since/0.25)
        pil = Image.fromarray((np.clip(img, 0, 1)*255).astype(np.uint8))
        cw, ch = int(W/z), int(H/z)
        pil = pil.crop(((W - cw)//2, (H - ch)//2, (W - cw)//2 + cw, (H - ch)//2 + ch)).resize((W, H), Image.BILINEAR)
        img = np.asarray(pil).astype(np.float32)/255
    img = img*VIG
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
