# «Лунная мистификация» (Нью-Йорк, The Sun, август 1835) — сцены. Все времена — время ролика (озвучка + VO_OFF 0.4)

def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def head_pos(x, y, s): return x, y - 680*s
def hand_pos(x, y, s, side, ang, flip=1):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

HERSCHEL = dict(top=hexc('#2B2F3E'), sleeve=hexc('#2B2F3E'), pants=hexc('#5B5A63'), shoes=hexc('#1E1B1A'), collar=hexc('#F4F1EA'), buttons=GOLD, hair=hexc('#3A2A20'), brow=hexc('#3A2A20'))
LOCKE = dict(top=hexc('#6B3A2E'), sleeve=hexc('#6B3A2E'), pants=hexc('#3E4A5E'), shoes=hexc('#1E1B1A'), collar=hexc('#F4F1EA'), belt=hexc('#3A2A1F'), hair=hexc('#1E1B1A'))
BOY = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hatc=hexc('#5A3420'))
NY1 = dict(top=hexc('#2F4A6B'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), collar=hexc('#F4F1EA'), hatc=hexc('#1E1B1A'))
NY2 = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#4C5E7A'), lady=True, hair=hexc('#7A4A2A'), shoes=hexc('#3A2A1F'))
NY3 = dict(top=hexc('#4F7A4F'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F4F1EA'), skin=SKIN2, hatc=hexc('#3A2A20'))
NY4 = dict(kind='dress', top=hexc('#D9A93A'), skirt=hexc('#2F6B4F'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#3A2A1F'), skin=SKIN2)
BAT = dict(top=hexc('#B86A3A'), sleeve=hexc('#B86A3A'), pants=hexc('#9A5530'), shoes=hexc('#6E3A1E'), hair=hexc('#7A3E1E'), brow=hexc('#5A2A12'), skin=hexc('#D99A6A'))

# ---------- headgear ----------
def tophat(ctx, x, y, s, col=hexc('#1E1B1A')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); rrect(ctx, -95, -300, 190, 210, 14); ctx.fill(); ellipse(ctx, 0, -95, 165, 26); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-95, -140, 190, 26); ctx.fill()
    ctx.restore()

def cap(ctx, x, y, s, col=hexc('#5A3420')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.new_path(); ctx.arc(0, -70, 130, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ellipse(ctx, 80, -72, 110, 22); ctx.fill()
    ctx.restore()

def sideburns(ctx, x, y, s, col=hexc('#3A2A20')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s); setc(ctx, col)
    for side in (-1, 1): rrect(ctx, side*118 - 14, -20, 28, 90, 12); ctx.fill()
    ctx.restore()

def herschel(ctx, x, y, s, pose):
    person(ctx, x, y, s, HERSCHEL, pose); sideburns(ctx, x, y, s)

# ---------- night sky / moon ----------
STARS = [((i*397) % 1500 - 200, (i*251) % 1100 - 200, 3 + (i % 4)*2) for i in range(70)]
def night(ctx, t, top=hexc('#1F2A55'), bot=hexc('#5A4A8A')):
    sky(ctx, top, bot)
    for i, (sx, sy, r) in enumerate(STARS):
        a = 0.55 + 0.45*math.sin(t*3 + i)
        setc(ctx, (1, 0.95, 0.8, a)); circle(ctx, sx, sy, r); ctx.fill()

def moon(ctx, x, y, r, face=False, t=0.0):
    setc(ctx, (1, 0.95, 0.75, 0.18)); circle(ctx, x, y, r*1.25); ctx.fill()
    setc(ctx, hexc('#F3E6B8')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#DCCB92'))
    for (cx, cy, cr) in ((-0.35, -0.3, 0.18), (0.3, -0.1, 0.12), (0.05, 0.4, 0.22), (-0.45, 0.25, 0.1), (0.45, 0.35, 0.09)):
        circle(ctx, x + cx*r, y + cy*r, cr*r); ctx.fill()

def moon_ground(ctx, y0=1150):
    setc(ctx, hexc('#B9B4C8')); ctx.move_to(-800, y0); ctx.curve_to(0, y0 - 60, 600, y0 + 40, 1900, y0 - 30); ctx.line_to(1900, 2500); ctx.line_to(-800, 2500); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#A39EB6'))
    for (cx, cy, rx) in ((150, y0 + 150, 120), (720, y0 + 90, 90), (950, y0 + 300, 140), (380, y0 + 420, 110)):
        ellipse(ctx, cx, cy, rx, rx*0.28); ctx.fill()
    setc(ctx, hexc('#8E89A6')); ctx.move_to(-800, y0 - 10); ctx.line_to(-300, y0 - 260); ctx.line_to(80, y0 - 40); ctx.line_to(300, y0 - 180); ctx.line_to(560, y0 - 30); ctx.close_path(); ctx.fill()

def earth(ctx, x, y, r):
    setc(ctx, hexc('#3F7FC0')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#5FA86A')); ellipse(ctx, x - r*0.3, y - r*0.2, r*0.35, r*0.25); ctx.fill(); ellipse(ctx, x + r*0.35, y + r*0.3, r*0.25, r*0.2); ctx.fill()

# ---------- props ----------
def newspaper(ctx, x, y, s, rot=0.0, big=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -190, -250, 400, 520, 10); ctx.fill()
    setc(ctx, hexc('#F4EEDD')); rrect(ctx, -200, -260, 400, 520, 10); ctx.fill()
    ctext(ctx, 0, -175, 'THE SUN', 74, INK)
    setc(ctx, INK); ctx.rectangle(-170, -150, 340, 6); ctx.fill()
    ctext(ctx, 0, -105, 'GREAT ASTRONOMICAL', 30, RED); ctext(ctx, 0, -70, 'DISCOVERIES', 30, RED)
    setc(ctx, hexc('#2F3A6B')); rrect(ctx, -160, -45, 320, 190, 8); ctx.fill()
    moon(ctx, 0, 50, 70)
    setc(ctx, hexc('#B7AE98'))
    for i in range(4): ctx.rectangle(-160, 170 + i*22, 320 if i < 3 else 200, 10); ctx.fill()
    ctx.restore()

def telescope(ctx, x, y, s, ang=-0.6, burn=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -380); ctx.line_to(-200, 0); ctx.move_to(0, -380); ctx.line_to(200, 0); ctx.move_to(0, -380); ctx.line_to(0, 0); ctx.stroke()
    ctx.translate(0, -400); ctx.rotate(ang)
    col = hexc('#C7A86A') if burn < .5 else hexc('#5A4A3A')
    setc(ctx, col); rrect(ctx, -320, -70, 820, 140, 30); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-180, -72, 40, 144); ctx.fill(); ctx.rectangle(240, -72, 40, 144); ctx.fill()
    setc(ctx, hexc('#B8DDF0')); ellipse(ctx, 500, 0, 30, 88); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, 470, -95, 60, 190, 20); ctx.fill(); setc(ctx, hexc('#B8DDF0')); ellipse(ctx, 520, 0, 22, 78); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); rrect(ctx, -380, -36, 80, 72, 16); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 0, 34); ctx.fill()
    ctx.restore()

def fire(ctx, x, y, s, t, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    for i, (dx, h, col) in enumerate(((-120, 260, RED), (0, 360, hexc('#E8722E')), (120, 240, RED), (-50, 220, YELLOW), (60, 200, YELLOW))):
        hh = h*(1 + 0.15*math.sin(t*14 + i*2))
        setc(ctx, col); ctx.move_to(dx - 90, 0); ctx.curve_to(dx - 100, -hh*0.5, dx - 20, -hh*0.6, dx, -hh); ctx.curve_to(dx + 20, -hh*0.6, dx + 100, -hh*0.5, dx + 90, 0); ctx.close_path(); ctx.fill()
    ctx.restore()

def smoke(ctx, x, y, t, t0):
    for i in range(5):
        ph = ((t - t0)*0.6 + i/5) % 1
        setc(ctx, (0.35, 0.33, 0.38, 0.5*(1 - ph))); circle(ctx, x + math.sin(i*2 + t)*60, y - ph*700, 70 + ph*120); ctx.fill()

def letter(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F4EEDD')); rrect(ctx, -90, -60, 180, 120, 8); ctx.fill()
    setc(ctx, hexc('#C9BB98')); ctx.set_line_width(5); ctx.move_to(-90, -60); ctx.line_to(0, 10); ctx.line_to(90, -60); ctx.stroke()
    setc(ctx, RED); circle(ctx, 0, 10, 16); ctx.fill()
    ctx.restore()

def quill(ctx, x, y, s, rot=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F4F1EA')); ctx.move_to(0, 0); ctx.curve_to(-40, -120, -10, -220, 30, -260); ctx.curve_to(30, -160, 20, -60, 0, 0); ctx.fill()
    setc(ctx, INK); ctx.set_line_width(4); ctx.move_to(0, 0); ctx.line_to(25, -240); ctx.stroke()
    ctx.restore()

def desk(ctx, y=1200, col=hexc('#6A4426')):
    setc(ctx, col); ctx.rectangle(80, y, 920, 40); ctx.fill(); ctx.rectangle(120, y + 40, 40, 260); ctx.fill(); ctx.rectangle(920, y + 40, 40, 260); ctx.fill()

def qmark(ctx, x, y, s, t): ctext(ctx, x, y + math.sin(t*5)*10, '?', 220*s, YELLOW)

# ---------- moon creatures ----------
def bison(ctx, x, y, s, t, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    c = hexc('#7A4A2A'); d = hexc('#4E2E1A')
    for i, lx in enumerate((-130, -80, 90, 140)):
        sw = math.sin(t*3 + i)*6
        setc(ctx, d); rrect(ctx, lx - 22 + sw, -170, 44, 170, 14); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -220, 200, 100); ctx.fill()
    setc(ctx, d); ellipse(ctx, 110, -250, 120, 120); ctx.fill()     # hump + mane
    ellipse(ctx, 210, -190, 70, 75); ctx.fill()                     # head
    setc(ctx, hexc('#EDE4CF')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(190, -250); ctx.curve_to(170, -300, 200, -320, 215, -300); ctx.stroke()
    ctx.move_to(240, -250); ctx.curve_to(260, -300, 290, -300, 280, -280); ctx.stroke()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 230, -205, 16); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, 234, -203, 6); ctx.fill()
    setc(ctx, d); ctx.move_to(-195, -240); ctx.curve_to(-240, -200, -235, -150, -225, -120); ctx.line_to(-212, -125); ctx.curve_to(-215, -170, -205, -210, -185, -225); ctx.fill()
    ctx.restore()

def unicorn(ctx, x, y, s, t, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    c = hexc('#9FB8E0'); d = hexc('#7E99C8')
    for i, lx in enumerate((-90, -55, 60, 95)):
        setc(ctx, d if i % 2 else c); rrect(ctx, lx - 14, -150, 28, 150, 10); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -175, 130, 60); ctx.fill()
    ctx.move_to(80, -200); ctx.line_to(140, -310); ctx.line_to(185, -290); ctx.line_to(130, -170); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(170, -315); ctx.rotate(0.35); rrect(ctx, -35, -32, 110, 62, 28); ctx.fill(); ctx.restore()
    setc(ctx, GOLD); ctx.move_to(158, -348); ctx.line_to(205, -460); ctx.line_to(184, -340); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F4F1EA')); ctx.move_to(-128, -185); ctx.curve_to(-170, -170, -170, -110, -150, -90); ctx.line_to(-135, -100); ctx.curve_to(-145, -140, -140, -165, -120, -170); ctx.fill()
    ctx.move_to(85, -215); ctx.line_to(140, -330); ctx.line_to(120, -335); ctx.line_to(70, -215); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 185, -320, 14); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, 189, -318, 6); ctx.fill()
    ctx.restore()

def beaver(ctx, x, y, s, t, k=1.0, ph=0.0):
    """biped, tail-less (as in the 1835 story), walking upright with a stick"""
    if k <= 0: return
    bob = abs(math.sin(t*7 + ph))*10
    ctx.save(); ctx.translate(x, y - bob); ctx.scale(s*k, s*k)
    c = hexc('#8A5A36'); d = hexc('#6A4226')
    for i, dx in enumerate((-40, 40)):
        sw = math.sin(t*7 + ph)*18*(1 if i else -1)
        setc(ctx, d); rrect(ctx, dx - 22 + sw*0.4, -120, 44, 110, 18); ctx.fill(); rrect(ctx, dx - 30 + sw, -26, 70, 30, 12); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -210, 105, 130); ctx.fill()
    setc(ctx, hexc('#C9A27A')); ellipse(ctx, 0, -190, 65, 90); ctx.fill()
    setc(ctx, c); circle(ctx, 0, -360, 85); ctx.fill(); circle(ctx, -65, -425, 22); ctx.fill(); circle(ctx, 65, -425, 22); ctx.fill()
    setc(ctx, hexc('#C9A27A')); ellipse(ctx, 0, -320, 45, 32); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ellipse(ctx, 0, -340, 16, 11); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -14, -312, 13, 26, 3); ctx.fill(); rrect(ctx, 1, -312, 13, 26, 3); ctx.fill()
    for ex in (-32, 32):
        setc(ctx, hexc('#FAF6EE')); circle(ctx, ex, -385, 17); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, ex + 4, -383, 7); ctx.fill()
    setc(ctx, d); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-95, -250); ctx.line_to(-120, -180); ctx.move_to(95, -250); ctx.line_to(130, -200); ctx.stroke()
    setc(ctx, hexc('#5A3420')); ctx.set_line_width(14); ctx.move_to(135, -330); ctx.line_to(130, 0); ctx.stroke()
    ctx.restore()

def wings(ctx, x, y, s, t, ph=0.0):
    hx, hy = x, y - 520*s
    f = math.sin(t*9 + ph)*0.35
    for side in (-1, 1):
        ctx.save(); ctx.translate(hx + side*90*s, hy); ctx.scale(side*s, s); ctx.rotate(-f)
        setc(ctx, hexc('#6E3A2A')); ctx.move_to(0, 0); ctx.line_to(140, -200); ctx.line_to(330, -170)
        ctx.curve_to(300, -90, 330, -20, 330, 30); ctx.curve_to(270, 0, 240, 10, 220, 60); ctx.curve_to(170, 20, 120, 40, 100, 90); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#4E2A1E')); ctx.set_line_width(10); ctx.move_to(0, 0); ctx.line_to(140, -200); ctx.line_to(330, -170)
        ctx.move_to(140, -200); ctx.line_to(220, 60); ctx.move_to(140, -200); ctx.line_to(100, 90); ctx.stroke()
        ctx.restore()

def batman(ctx, x, y, s, t, ph=0.0, fly=0.0, pose=None):
    yy = y - fly*(40 + 25*math.sin(t*4 + ph))
    wings(ctx, x, yy, s, t, ph)
    d = dict(look=(0, -.2), smile=.6, brow=.4, la=(40, 20), ra=(40, -20)); d.update(pose or {})
    person(ctx, x, yy, s, BAT, d)
    hx, hy = head_pos(x, yy, s)   # pointy ears
    setc(ctx, hexc('#7A3E1E'))
    for side in (-1, 1):
        ctx.move_to(hx + side*60*s, hy - 110*s); ctx.line_to(hx + side*120*s, hy - 230*s); ctx.line_to(hx + side*125*s, hy - 80*s); ctx.close_path(); ctx.fill()

def temple(ctx, x, base, s, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s*k)
    setc(ctx, hexc('#5A7FC0')); ctx.rectangle(-300, -40, 600, 40); ctx.fill(); ctx.rectangle(-270, -70, 540, 30); ctx.fill()
    setc(ctx, hexc('#8FB2E8'))
    for i in range(5): rrect(ctx, -240 + i*120 - 22, -380, 44, 310, 10); ctx.fill()
    setc(ctx, hexc('#5A7FC0')); ctx.rectangle(-290, -420, 580, 44); ctx.fill()
    setc(ctx, GOLD); ctx.move_to(-310, -420); ctx.line_to(0, -580); ctx.line_to(310, -420); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F4D87A')); circle(ctx, 0, -480, 36); ctx.fill()
    ctx.restore()

# ---------- New York 1835 ----------
def nyc(ctx, t):
    sky(ctx, hexc('#8FC0DA'), hexc('#F4E3C0'))
    cols = (hexc('#B5523E'), hexc('#C98A6A'), hexc('#9C4A3A'), hexc('#D9A27A'), hexc('#B86A50'))
    for i, (bx, h) in enumerate(((-120, 760), (180, 880), (470, 700), (720, 820), (990, 740))):
        setc(ctx, cols[i]); ctx.rectangle(bx, 1300 - h, 300, h); ctx.fill()
        setc(ctx, hexc('#4A2E20')); ctx.rectangle(bx - 10, 1300 - h - 30, 320, 34); ctx.fill()
        setc(ctx, hexc('#F2D27A'))
        for r in range(int(h/170)):
            for c in range(2): rrect(ctx, bx + 50 + c*130, 1300 - h + 70 + r*170, 70, 100, 6); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(470 + 90, 1110, 120, 190); ctx.fill()
    setc(ctx, hexc('#2F3A4A')); rrect(ctx, 230, 1000, 620, 90, 14); ctx.fill()
    ctext(ctx, 540, 1065, 'THE SUN', 60, YELLOW)
    cobbles(ctx, 1300)

def s1(ctx, t):  # newspaper found life on the moon
    cam(ctx, lerp(1.0, 1.08, smooth(t/2.8)), 540, 1000, t, 2)
    night(ctx, t)
    moon(ctx, 540, 980, 330)
    k = back_out((t - 1.38)/.4) if t > 1.38 else 0
    if k > 0: newspaper(ctx, 540, 1250, .85*k, rot=-.06)
    big_card(ctx, 540, 330, 'ЖИЗНЬ НА ЛУНЕ?', 2.34, t, bg=YELLOW, size=80, rot=-.03)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.0, 1.06, smooth((t - 2.8)/1.35)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#3A3A5A'))
    for i, (x, out) in enumerate(((200, NY1), (540, NY2), (880, NY3))):
        person(ctx, x, 1420, .62, out, dict(look=(.2*(1 - i), -.3), brow=.9, mouth=.7 if t < 3.4 else .2, la=(15, 10), ra=(15, -10), flip=1 if i < 2 else -1))
    for x in (200, 880): tophat(ctx, x, 1420, .62)
    big_card(ctx, 540, 380, 'НЕТ?', 2.92, t, bg=WHITE, size=120, rot=-.03)

def s3(ctx, t):  # New York, 1835
    cam(ctx, lerp(1.0, 1.07, smooth((t - 4.15)/2.45)), 540, 1000, t, 1)
    nyc(ctx, t)
    for i, (x0, out, fl) in enumerate(((120, NY1, 1), (930, NY4, -1), (400, NY3, 1))):
        x = x0 + fl*(t - 4.15)*40
        person(ctx, x, 1520 + i*30, .42, out, dict(look=(.7*fl, 0), la=(15, 10), ra=(15, -10), run=t*6 + i, flip=fl, smile=.3))
        if out.get('hatc'): tophat(ctx, x, 1520 + i*30, .42)
    big_card(ctx, 540, 330, 'НЬЮ-ЙОРК', 4.3, t, bg=WHITE, fg=hexc('#2F4A6B'), size=110, rot=-.03)
    if t > 4.75: big_card(ctx, 540, 530, '1835', 4.78, t, bg=YELLOW, size=110, rot=.03)

def s4(ctx, t):  # newsboy with The Sun
    cam(ctx, lerp(1.0, 1.08, smooth((t - 6.6)/2.0)), 540, 1000, t, 1)
    nyc(ctx, t)
    person(ctx, 360, 1480, .6, BOY, dict(look=(.6, -.3), brow=.8, mouth=mtalk(t, 6.6, 8.6, 16), la=(15, 10), ra=(150, 40)))
    cap(ctx, 360, 1480, .6)
    hx, hy = hand_pos(360, 1480, .6, 1, (150, 40))
    newspaper(ctx, hx + 190, hy + 40, .9, rot=.08)
    big_card(ctx, 540, 330, 'ГАЗЕТА «САН»', 6.72, t, bg=WHITE, size=86, rot=-.03)

def s5(ctx, t):  # Herschel and the giant telescope
    cam(ctx, lerp(1.0, 1.07, smooth((t - 8.6)/2.55)), 540, 1000, t, 1)
    night(ctx, t, top=hexc('#26346A'), bot=hexc('#7A6AA8'))
    moon(ctx, 880, 420, 150)
    setc(ctx, hexc('#4A5A3A')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    k = 0.75 + 0.25*smooth((t - 10.1)/.4)
    telescope(ctx, 620, 1300, .9*k, ang=-0.55)
    herschel(ctx, 250, 1480, .58, dict(look=(.8, -.6), brow=.7, mouth=.1, smile=.5, la=(15, 10), ra=(120, 30)))
    big_card(ctx, 540, 300, 'ДЖОН ГЕРШЕЛЬ', 8.72, t, bg=WHITE, size=86, rot=-.03)
    if t > 10.1: big_card(ctx, 540, 1690, 'ГИГАНТСКИЙ ТЕЛЕСКОП', 10.16, t, bg=YELLOW, size=58, rot=.02)

def s6(ctx, t):  # bison, unicorns, beavers on two legs
    cam(ctx, lerp(1.0, 1.06, smooth((t - 11.15)/4.6)), 540, 1000, t, 1)
    night(ctx, t, top=hexc('#2A2A5A'), bot=hexc('#7A6AA8'))
    earth(ctx, 860, 300, 90)
    moon_ground(ctx, 1150)
    if t < 12.3:
        qmark(ctx, 540, 900, 1.3, t)
    bison(ctx, 260, 1170, .85, t, back_out((t - 12.38)/.35) if t > 12.38 else 0)
    unicorn(ctx, 770, 1180, .95, t, back_out((t - 12.98)/.35) if t > 12.98 else 0)
    kb = back_out((t - 13.74)/.35) if t > 13.74 else 0
    for i, x0 in enumerate((240, 520, 800)):
        beaver(ctx, x0 + (t - 13.74)*30*(1 if t > 13.74 else 0), 1440 + (i % 2)*20, .55, t, kb, ph=i)
    big_card(ctx, 540, 300, 'ЧТО ОН УВИДЕЛ?', 11.3, t, bg=WHITE, size=78, rot=-.03)

def s7(ctx, t):  # bat-people building temples
    cam(ctx, lerp(1.0, 1.07, smooth((t - 15.75)/3.75)), 540, 1000, t, 2*bump(t, 16.62))
    night(ctx, t, top=hexc('#3A2A6A'), bot=hexc('#9A6AA0'))
    moon_ground(ctx, 1250)
    temple(ctx, 760, 1290, .75, smooth((t - 18.6)/.5) if t > 18.6 else 0)
    if t > 16.62:
        k = back_out((t - 16.62)/.4)
        ctx.save(); ctx.translate(300, 1420); ctx.scale(k, k); ctx.translate(-300, -1420)
        batman(ctx, 300, 1420, .5, t, 0, fly=1.0)
        ctx.restore()
        batman(ctx, 820, 820, .3, t, 1.5, fly=1.0, pose=dict(la=(150, 30), ra=(150, 30)))
        batman(ctx, 160, 760, .25, t, 3, fly=1.0)
    big_card(ctx, 540, 300, 'ЛЮДИ-МЫШИ', 16.62, t, bg=hexc('#6E3A2A'), fg=WHITE, size=100, rot=-.03)
    if t > 19.05: big_card(ctx, 540, 1700, 'ХРАМЫ!', 19.1, t, bg=YELLOW, size=80, rot=.03)

def s8(ctx, t):  # readers delighted, papers torn from hands
    cam(ctx, lerp(1.0, 1.08, smooth((t - 19.5)/2.35)), 540, 1000, t, 2*bump(t, 21.18))
    nyc(ctx, t)
    for i, (x, out) in enumerate(((150, NY1), (400, NY2), (680, NY3), (930, NY4))):
        jump = abs(math.sin(t*6 + i))*30
        pose = dict(look=(0, -.4), smile=.9, brow=.3, la=(150, 30), ra=(150, 30), flip=1 if i < 2 else -1)
        person(ctx, x, 1500 - jump, .45, out, pose)
        if out.get('hatc'): tophat(ctx, x, 1500 - jump, .45)
    for i in range(4):
        ph = ((t - 19.5)*0.9 + i/4) % 1
        newspaper(ctx, 150 + i*260, 900 - ph*500, .35, rot=math.sin(t*3 + i)*0.5)
    big_card(ctx, 540, 300, 'ВОСТОРГ!', 20.18, t, bg=YELLOW, size=110, rot=-.03)

def s9(ctx, t):  # can't check: the telescope "burned" from sunlight
    burn = t > 23.88
    cam(ctx, lerp(1.0, 1.08, smooth((t - 21.85)/3.75)), 540, 1000, t, 4*bump(t, 23.88) + 1)
    sky(ctx, hexc('#F0B060'), hexc('#F8E2B0'))
    setc(ctx, hexc('#FFE27A')); circle(ctx, 900, 330, 130); ctx.fill()
    setc(ctx, (1, 0.9, 0.4, 0.35))
    for i in range(3): ctx.move_to(900, 330); ctx.line_to(560 - i*40, 1000); ctx.line_to(640 - i*40, 1000); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A7A4A')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    telescope(ctx, 540, 1300, .75, ang=-0.55, burn=1.0 if burn else 0.0)
    if burn:
        smoke(ctx, 600, 900, t, 23.88)
        fire(ctx, 600, 1130, 1.0, t, smooth((t - 23.88)/.3))
    big_card(ctx, 540, 300, 'ПРОВЕРИТЬ НЕЛЬЗЯ', 22.46, t, bg=WHITE, size=72, rot=-.03)
    if burn: big_card(ctx, 540, 1710, 'СГОРЕЛ!', 23.9, t, bg=RED, fg=WHITE, size=80, rot=.03)

def s10(ctx, t):  # the real Herschel laughs, then is tired of questions
    tired = t > 28.2
    cam(ctx, lerp(1.0, 1.07, smooth((t - 25.6)/4.95)), 540, 1000, t, 1)
    setc(ctx, hexc('#D9C6A0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#CBB68E'))
    for i in range(-4, 12): ctx.rectangle(i*160, -400, 80, 1700); ctx.fill()
    setc(ctx, hexc('#2F3A6B')); rrect(ctx, 700, 420, 300, 380, 20); ctx.fill()
    moon(ctx, 850, 560, 70)
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 1350, 2700, 1100); ctx.fill()
    shake = math.sin(t*20)*3 if 26.9 < t < 27.9 else 0
    herschel(ctx, 400, 1480 + shake, .66, dict(look=(.2, -.2) if not tired else (.6, .4), smile=.9 if not tired else 0, mouth=.1, brow=.2 if not tired else 1,
                                             la=(15, 10) if not tired else (160, 40), ra=(30, 60) if not tired else (160, 40), sweat=tired, blink=(26.9 < t < 27.9)))
    desk(ctx, 1230)
    n = int(clamp((t - 28.2)/1.8)*10) if tired else 2
    for i in range(n):
        side = -1 if i % 2 == 0 else 1
        letter(ctx, 400 + side*(200 + (i//2 % 3)*110), 1190 - (i//6)*50, .7, rot=(i % 3 - 1)*0.2)
    if tired:
        for i in range(4):
            ph = ((t - 28.2)*1.2 + i/4) % 1
            letter(ctx, (110, 680, 840, 990)[i], 470 + ph*420, .6, rot=math.sin(t*4 + i)*0.6)
    big_card(ctx, 540, 300, 'НАСТОЯЩИЙ ГЕРШЕЛЬ', 25.78, t, bg=WHITE, size=66, rot=-.03)
    if t > 27.05 and not tired: big_card(ctx, 540, 480, 'ХА-ХА!', 27.08, t, bg=YELLOW, size=90, rot=.03)
    if tired: big_card(ctx, 540, 480, 'ВОПРОСЫ…', 29.04, t, bg=RED, fg=WHITE, size=86, rot=.03)

def s11(ctx, t):  # reporter Richard Locke admits: all made up
    cam(ctx, lerp(1.0, 1.07, smooth((t - 30.55)/4.0)), 540, 1000, t, 2*bump(t, 34.1))
    rays(ctx, t, base=hexc('#4A3A5A'))
    person(ctx, 540, 1460, .66, LOCKE, dict(look=(.3, -.1), smile=.9 if t > 33.8 else 0, mouth=mtalk(t, 33.0, 33.8), brow=.3, la=(15, 10), ra=(140, 50)))
    hx, hy = hand_pos(540, 1460, .66, 1, (140, 50))
    quill(ctx, hx, hy, .8, rot=.3)
    desk(ctx, 1240)
    newspaper(ctx, 300, 1130, .4, rot=-.15)
    big_card(ctx, 540, 300, 'РИЧАРД ЛОКК', 31.88, t, bg=WHITE, size=90, rot=-.03)
    if t > 34.05: big_card(ctx, 540, 500, 'ВСЁ ВЫДУМАЛ!', 34.1, t, bg=RED, fg=WHITE, size=84, rot=.03)

def s12(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 34.55)/2.5)), 540, 1000, t, 1)
    night(ctx, t)
    moon(ctx, 540, 1000, 380)
    batman(ctx, 540, 1250, .45, t, 0, fly=1.0, pose=dict(ra=(160, 30), smile=.9))
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 34.7, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 2.8), (s2, 4.15), (s3, 6.6), (s4, 8.6), (s5, 11.15), (s6, 15.75), (s7, 19.5), (s8, 21.85), (s9, 25.6),
      (s10, 30.55), (s11, 34.55), (s12, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
