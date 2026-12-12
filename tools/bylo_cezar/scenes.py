# ---------- «Цезарь и пираты» (Эгейское море, ок. 75 г. до н. э.) ----------
SEA = hexc('#3E8FB0'); SEA2 = hexc('#337A98'); SEAH = hexc('#7CC3DC')
SAND = hexc('#E3C68E'); SAND2 = hexc('#CFAE72'); ROCK = hexc('#9A8E80'); ROCK2 = hexc('#7E7368')
WOOD = hexc('#7A4A2A'); WOOD2 = hexc('#5A3420'); SILVER = hexc('#D8DEE4'); SILVER2 = hexc('#A9B3BC')
NIGHT1 = hexc('#1E2A4A'); NIGHT2 = hexc('#3A4A72')

CAESAR = dict(kind='robe', top=hexc('#F1ECE0'), shoes=hexc('#6B4226'), trim=hexc('#B23A3A'), hair=hexc('#2A2018'), brow=hexc('#2A2018'))
PIR1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), beardc=hexc('#2A1E16'))          # captain
PIR2 = dict(top=hexc('#2F6B4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), belt=hexc('#8E3B36'), skin=SKIN2, beardc=hexc('#1E1B1A'))
PIR3 = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hair=hexc('#7A4A2A'), beardc=hexc('#7A4A2A'))
PIR4 = dict(top=hexc('#4E6E8E'), pants=hexc('#8E3B36'), shoes=hexc('#2A1E16'), belt=hexc('#D9A93A'), skin=SKIN2)
SAILOR = dict(top=hexc('#B8A27A'), pants=hexc('#6B5A44'), shoes=hexc('#3A2A1F'), belt=hexc('#5A3420'))
SCARF = [hexc('#D9483B'), hexc('#F4BE3C'), hexc('#2F4A6B'), hexc('#4FA36B')]

def bubble(ctx, x, y, w, h, txt, size, t_in, t, tail=(-1, 1)):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 40); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -w/2, -h/2, w, h, 40); ctx.fill()
    tx, ty = tail
    ctx.move_to(tx*w*0.15 - 30, h/2 - 2); ctx.line_to(tx*w*0.3, h/2 + 70*ty); ctx.line_to(tx*w*0.15 + 30, h/2 - 2); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, INK)
    ctx.restore()

def head_c(x, y, s): return x, y - 680*s
def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def hand_pos(x, y, s, side, ang, flip=1):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

def bandana(ctx, x, y, s, col, flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col); ctx.new_path(); ctx.move_to(-136, -30); ctx.curve_to(-140, -175, 140, -175, 136, -30)
    ctx.curve_to(60, -60, -60, -60, -136, -30); ctx.close_path(); ctx.fill()
    ctx.move_to(-120, -60); ctx.line_to(-200, -10); ctx.line_to(-180, 30); ctx.line_to(-110, -40); ctx.close_path(); ctx.fill()   # knot tails
    setc(ctx, (1, 1, 1, 0.5))
    for (dx, dy) in ((-60, -110), (20, -125), (85, -95), (-15, -80)): circle(ctx, dx, dy, 10); ctx.fill()
    ctx.restore()

def eyepatch(ctx, x, y, s, flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, hexc('#141414')); ctx.set_line_width(8)
    ctx.move_to(-125, -40); ctx.line_to(125, -10); ctx.stroke()
    ellipse(ctx, 46, 10, 40, 42); ctx.fill()
    ctx.restore()

def sword(ctx, hx, hy, s, rot=-0.6):
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); rrect(ctx, -14, -10, 28, 70, 8); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, -45, -22, 90, 20, 8); ctx.fill()
    setc(ctx, hexc('#D0D6DC')); ctx.move_to(-14, -22); ctx.curve_to(-30, -150, 20, -260, 70, -300); ctx.curve_to(40, -220, 20, -120, 16, -22); ctx.close_path(); ctx.fill()
    ctx.restore()

def pirate(ctx, x, y, s, o, sc=0, flip=1, patch=False, sw=None, **kw):
    d = dict(flip=flip); d.update(kw)
    person(ctx, x, y, s, o, d)
    bandana(ctx, x, y, s, SCARF[sc % 4], flip=flip)
    if patch: eyepatch(ctx, x, y, s, flip=flip)
    if sw is not None:
        side, rot = sw
        ang = d.get('ra' if side == 1 else 'la', (15, -10))
        hx, hy = hand_pos(x, y, s, side, ang, flip)
        sword(ctx, hx, hy, s, rot)

def caesar(ctx, x, y, s, **kw):
    person(ctx, x, y, s, CAESAR, kw)

def sea_bg(ctx, t, top=hexc('#86BFE0'), bot=hexc('#F6E6C0'), hor=1000, sea=SEA, sea2=SEA2):
    sky(ctx, top, bot)
    setc(ctx, sea); ctx.rectangle(-800, hor, 2700, 1800); ctx.fill()
    setc(ctx, sea2)
    for r in range(10):
        for i in range(-6, 16):
            xx = i*170 + (r % 2)*85 + 30*math.sin(t*1.5 + i + r)
            ellipse(ctx, xx, hor + 40 + r*r*14 + r*30, 46 + r*6, 6 + r); ctx.fill()

def far_island(ctx, x, hor, w, h, col=hexc('#9DB08A')):
    setc(ctx, col); ctx.move_to(x - w/2, hor); ctx.curve_to(x - w/4, hor - h, x + w/4, hor - h*1.1, x + w/2, hor); ctx.close_path(); ctx.fill()

def sun(ctx, x, y, r, col=hexc('#FFE08A')):
    setc(ctx, col[:3] + (0.35,)); circle(ctx, x, y, r*1.4); ctx.fill()
    setc(ctx, col); circle(ctx, x, y, r); ctx.fill()

def cloud(ctx, x, y, s, a=0.9):
    setc(ctx, (1, 1, 1, a))
    for (dx, dy, r) in ((0, 0, 60), (60, -20, 70), (130, 0, 55), (60, 20, 60)):
        circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()

def galley(ctx, x, y, s, t, sail=hexc('#F1ECE0'), stripe=RED, hull=WOOD, flip=1, oars=True, eye=False, flag=None):
    """ancient ship: curved hull, oars, mast with square sail. (x,y) = waterline centre"""
    bob = 8*math.sin(t*2.2 + x*0.01)
    ctx.save(); ctx.translate(x, y + bob); ctx.scale(s*flip, s); ctx.rotate(0.02*math.sin(t*1.7 + x))
    setc(ctx, hexc('#6E4A2E')); ctx.rectangle(-12, -620, 24, 600); ctx.fill()     # mast
    ctx.rectangle(-230, -600, 460, 18); ctx.fill()                               # yard
    setc(ctx, sail); ctx.move_to(-220, -585); ctx.line_to(220, -585); ctx.curve_to(250, -400, 240, -280, 210, -200)
    ctx.line_to(-210, -200); ctx.curve_to(-240, -280, -250, -400, -220, -585); ctx.close_path(); ctx.fill()
    setc(ctx, stripe); ctx.rectangle(-60, -585, 120, 385); ctx.fill()
    if flag:
        setc(ctx, flag); ctx.move_to(0, -620); ctx.line_to(110 + 10*math.sin(t*6), -600); ctx.line_to(0, -570); ctx.close_path(); ctx.fill()
    if oars:
        setc(ctx, hexc('#5A3A22')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(7):
            sw = 25*math.sin(t*4 + i*0.2)
            ctx.move_to(-300 + i*100, -40); ctx.line_to(-340 + i*100 + sw, 110); ctx.stroke()
    setc(ctx, hull); ctx.new_path(); ctx.move_to(-480, -150); ctx.curve_to(-430, 0, -300, 40, 0, 40)
    ctx.curve_to(300, 40, 430, 0, 470, -120); ctx.line_to(540, -230); ctx.curve_to(520, -150, 470, -100, 430, -90)
    ctx.line_to(-430, -90); ctx.curve_to(-470, -100, -500, -170, -520, -220); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A2A16')); ctx.rectangle(-440, -100, 880, 22); ctx.fill()
    setc(ctx, GOLD)
    for i in range(9): circle(ctx, -360 + i*90, -40, 10); ctx.fill()
    if eye:
        setc(ctx, WHITE); ellipse(ctx, 400, -60, 34, 20); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, 410, -60, 10); ctx.fill()
    ctx.restore()

def island_bg(ctx, t, top=hexc('#86BFE0'), bot=hexc('#F6E6C0'), night=False):
    if night:
        sky(ctx, NIGHT1, NIGHT2)
        setc(ctx, (1, 1, 0.9, 0.9))
        for i in range(30):
            sx = (i*137) % 1400 - 160; sy = (i*251) % 800 + 50
            circle(ctx, sx, sy, 3 + (i % 3)*1.5 + 0.8*math.sin(t*3 + i)); ctx.fill()
        setc(ctx, hexc('#F3EBC8')); circle(ctx, 800, 330, 80); ctx.fill()
        setc(ctx, NIGHT1); circle(ctx, 835, 310, 72); ctx.fill()
        setc(ctx, hexc('#24395A')); ctx.rectangle(-800, 950, 2700, 300); ctx.fill()
        sand, sand2, rock = hexc('#6E6450'), hexc('#5E5644'), hexc('#4A4640')
    else:
        sky(ctx, top, bot)
        setc(ctx, SEA); ctx.rectangle(-800, 950, 2700, 300); ctx.fill()
        setc(ctx, SEA2)
        for i in range(-6, 16): ellipse(ctx, i*150 + 30*math.sin(t + i), 1000 + (i % 2)*40, 50, 7); ctx.fill()
        sand, sand2, rock = SAND, SAND2, ROCK
    setc(ctx, rock); ctx.move_to(-300, 1000); ctx.line_to(-120, 640); ctx.line_to(40, 760); ctx.line_to(150, 980); ctx.close_path(); ctx.fill()
    ctx.move_to(780, 1000); ctx.line_to(960, 700); ctx.line_to(1100, 820); ctx.line_to(1300, 1000); ctx.close_path(); ctx.fill()
    setc(ctx, sand); ctx.move_to(-800, 1080); ctx.curve_to(0, 1000, 600, 1010, 1900, 1080); ctx.line_to(1900, 2600); ctx.line_to(-800, 2600); ctx.close_path(); ctx.fill()
    setc(ctx, sand2)
    for i in range(-4, 14): ellipse(ctx, i*130 + 40, 1200 + (i % 3)*90, 40, 8); ctx.fill()

def tent(ctx, x, base, s, col=hexc('#B5654A'), col2=hexc('#9A5440')):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-220, 0); ctx.line_to(0, -300); ctx.line_to(220, 0); ctx.close_path(); ctx.fill()
    setc(ctx, col2); ctx.move_to(-60, 0); ctx.line_to(0, -200); ctx.line_to(60, 0); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD2); ctx.rectangle(-6, -340, 12, 50); ctx.fill()
    ctx.restore()

def fire(ctx, x, base, s, t):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, (1, 0.7, 0.3, 0.25)); circle(ctx, 0, -60, 170 + 10*math.sin(t*9)); ctx.fill()
    setc(ctx, WOOD2)
    for r in (-0.3, 0.3): ctx.save(); ctx.rotate(r); rrect(ctx, -90, -14, 180, 28, 12); ctx.fill(); ctx.restore()
    for k, (c, h) in enumerate(((hexc('#D9483B'), 170), (hexc('#F4BE3C'), 120), (hexc('#FFF0B0'), 60))):
        hh = h*(1 + 0.12*math.sin(t*11 + k)); w = h*0.45
        setc(ctx, c); ctx.move_to(-w, -10); ctx.curve_to(-w, -hh*0.5, -w*0.2, -hh*0.7, 0, -hh); ctx.curve_to(w*0.2, -hh*0.7, w, -hh*0.5, w, -10); ctx.close_path(); ctx.fill()
    ctx.restore()

def crate(ctx, x, base, w, h):
    setc(ctx, WOOD); ctx.rectangle(x - w/2, base - h, w, h); ctx.fill()
    setc(ctx, WOOD2); ctx.set_line_width(10)
    ctx.rectangle(x - w/2 + 5, base - h + 5, w - 10, h - 10); ctx.stroke()
    ctx.move_to(x - w/2 + 5, base - 5); ctx.line_to(x + w/2 - 5, base - h + 5); ctx.stroke()

def chest(ctx, x, base, s, open_=1.0, glint=0.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ellipse(ctx, 10, 6, 200, 26); ctx.fill()
    if open_ > 0:   # silver bars and coins
        setc(ctx, SILVER2)
        for i in range(5): rrect(ctx, -150 + i*60, -200 - (i % 2)*24, 56, 40, 6); ctx.fill()
        setc(ctx, SILVER)
        for i in range(4): rrect(ctx, -120 + i*60, -230 - (i % 2)*20, 56, 40, 6); ctx.fill()
        for (cx, cy) in ((-140, -230), (130, -235), (0, -262)): circle(ctx, cx, cy, 22); ctx.fill()
        if glint > 0:
            setc(ctx, (1, 1, 1, 0.9*glint))
            for (gx, gy) in ((-80, -270), (90, -280)):
                ctx.move_to(gx, gy - 36); ctx.line_to(gx + 9, gy - 9); ctx.line_to(gx + 36, gy); ctx.line_to(gx + 9, gy + 9)
                ctx.line_to(gx, gy + 36); ctx.line_to(gx - 9, gy + 9); ctx.line_to(gx - 36, gy); ctx.line_to(gx - 9, gy - 9); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD); rrect(ctx, -190, -190, 380, 190, 14); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-190, -150, 380, 18); ctx.fill(); ctx.rectangle(-120, -190, 24, 190); ctx.fill(); ctx.rectangle(96, -190, 24, 190); ctx.fill()
    rrect(ctx, -26, -130, 52, 50, 8); ctx.fill()
    ctx.save(); ctx.translate(0, -190); ctx.scale(1, -1 if open_ > 0.5 else 1)
    setc(ctx, WOOD2); ctx.move_to(-190, 0); ctx.curve_to(-190, -110, 190, -110, 190, 0); ctx.close_path(); ctx.fill()
    ctx.restore()
    ctx.restore()

def scroll(ctx, hx, hy, s, t):
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, hexc('#F1E3C0')); ctx.rectangle(-110, -150, 220, 300); ctx.fill()
    setc(ctx, hexc('#C9A86A')); rrect(ctx, -130, -175, 260, 40, 20); ctx.fill(); rrect(ctx, -130, 135, 260, 40, 20); ctx.fill()
    setc(ctx, hexc('#8A7A60'))
    for i in range(6): ctx.rectangle(-80, -110 + i*40, 160 - (i % 3)*30, 10); ctx.fill()
    ctx.restore()

def zzz(ctx, x, y, t):
    for k in range(3):
        ph = (t*0.7 + k/3) % 1.0
        ctext(ctx, x + ph*90 + k*10, y - ph*220, 'Z', 50 + 30*ph, (1, 1, 1, 1 - ph))

def rope_line(ctx, x0, x1, y):
    setc(ctx, hexc('#C9A86A')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y)
    n = 8
    for i in range(1, n + 1): ctx.line_to(x0 + (x1 - x0)*i/n, y + (14 if i % 2 else -6))
    ctx.stroke()

def laugh_pose(t, ph):
    a = math.sin(t*12 + ph)
    return dict(smile=0.9, look=(0, -0.3), brow=-0.2, la=(40 + 12*a, 80), ra=(40 - 12*a, 80))

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-5.45: a prisoner offended that his ransom is too small
    cam(ctx, lerp(1.02, 1.12, smooth(t/5.45)), 540, 1000, t, 1 + 6*bump(t, 3.55, 0.5))
    island_bg(ctx, t)
    tent(ctx, 160, 1150, 0.9)
    crate(ctx, 540, 1470, 240, 150)
    caesar(ctx, 540, 1322, 0.5, look=(0.6, -0.4), brow=0.7 if t > 1.9 else 0.1, mouth=0.05, smile=0,
           la=(60, 100), ra=(60, 100))
    pirate(ctx, 820, 1600, 0.52, PIR1, sc=0, flip=-1, patch=True, beard=40, look=(-1, -0.2), brow=0.3, mouth=mtalk(t, 2.4, 3.4),
           ra=(15, -10), la=(95, 10))
    if t > 0.9: scroll(ctx, *hand_pos(820, 1600, 0.52, -1, (95, 10), -1), 0.5, t)
    pirate(ctx, 170, 1640, 0.5, PIR2, sc=1, look=(1, -0.3), mouth=0.05, sw=(1, -0.5), ra=(40, 20))
    big_card(ctx, 540, 380, 'ПЛЕННИК ОБИДЕЛСЯ', 1.5, t, bg=WHITE, fg=INK, size=70, rot=-0.03)
    big_card(ctx, 540, 600, 'СЛИШКОМ МАЛО?!', 3.55, t, bg=RED, fg=WHITE, size=84, rot=0.03)

def s2(ctx, t):  # Aegean Sea, about 75 BC 5.45-9.15
    cam(ctx, lerp(1.0, 1.08, smooth((t - 5.45)/3.7)), 540, 1000, t, 1)
    sea_bg(ctx, t, hor=1050)
    sun(ctx, 830, 430, 90 + 8*math.sin(t*3))
    cloud(ctx, 100, 560, 1.0); cloud(ctx, 560, 700, 0.7)
    far_island(ctx, 150, 1050, 520, 160); far_island(ctx, 900, 1050, 420, 110, col=hexc('#8AA07A'))
    galley(ctx, 300 + (t - 5.45)*60, 1400, 0.75, t, sail=hexc('#F1ECE0'), stripe=hexc('#B23A3A'))
    tag_card(ctx, 70, 230, 660, 'ЭГЕЙСКОЕ МОРЕ', '≈ 75 г. до н. э.', hexc('#2F4A6B'), 5.6, t, col2=RED, icon='Э')

def s3(ctx, t):  # pirates seize the ship, demand 20 talents 9.15-14.0
    cam(ctx, lerp(1.0, 1.07, smooth((t - 9.15)/4.85)), 540, 1000, t, 1 + 6*bump(t, 9.3, 0.5) + 5*bump(t, 12.4, 0.4))
    sea_bg(ctx, t, top=hexc('#9CB8C8'), bot=hexc('#F0DDB8'), hor=950)
    far_island(ctx, 820, 950, 600, 180)
    k = smooth((t - 9.15)/1.4)
    galley(ctx, 760, 1350, 0.62, t, sail=hexc('#F1ECE0'), stripe=hexc('#B23A3A'), flip=-1, oars=False)
    for i, px in enumerate((690, 800)):   # frightened sailors on the merchant ship
        person(ctx, px, 1300, 0.22, SAILOR, dict(look=(-1, 0), brow=0.8, mouth=0.6, sweat=True, la=(150, 30), ra=(150, 30)))
    gx = lerp(-200, 280, k)
    galley(ctx, gx, 1450, 0.7, t, sail=hexc('#2A2A30'), stripe=hexc('#D9483B'), hull=hexc('#3A2A20'), eye=True, flag=hexc('#141414'))
    for i, (dx, o) in enumerate(((-180, PIR2), (-60, PIR3), (60, PIR4))):
        pirate(ctx, gx + dx, 1392, 0.24, o, sc=i + 1, look=(1, -0.2), mouth=0.5, brow=0.8, ra=(150, 20), sw=(1, -0.2))
    pirate(ctx, gx + 170, 1392, 0.26, PIR1, sc=0, patch=True, beard=40, look=(1, 0), mouth=mtalk(t, 10.7, 13.9), ra=(100, 0))
    big_card(ctx, 540, 380, 'ПИРАТЫ!', 9.3, t, bg=hexc('#2A2A30'), fg=WHITE, size=96, rot=-0.04)
    big_card(ctx, 540, 600, '20 ТАЛАНТОВ', 12.4, t, bg=YELLOW, fg=INK, size=84, rot=0.03)

def s4(ctx, t):  # he laughed: "Twenty?! Ask for fifty!" 14.0-18.2
    cam(ctx, lerp(1.0, 1.08, smooth((t - 14.0)/4.2)), 540, 1000, t, 1 + 8*bump(t, 17.45, 0.5))
    island_bg(ctx, t)
    tent(ctx, 900, 1120, 0.8, col=hexc('#4E6E8E'), col2=hexc('#3E5A78'))
    laughing = t < 15.1
    caesar(ctx, 330, 1620, 0.62, look=(1, -0.2), smile=0.9 if laughing else 0, brow=-0.2 if laughing else 0.6,
           mouth=0.05 if laughing else mtalk(t, 15.1, 18.1),
           la=(15, 10), ra=(150, 40) if t > 16.9 else (95, 60))
    pirate(ctx, 800, 1620, 0.58, PIR1, sc=0, flip=-1, patch=True, beard=40, look=(-1, -0.2),
           brow=0.9 if t > 15.1 else 0.2, mouth=0.6 if t > 16.9 else 0.1, sweat=t > 16.9, la=(15, 10), ra=(15, -10))
    bubble(ctx, 330, 560, 380, 150, '20?!', 80, 15.15, t, tail=(-0.3, 1))
    big_card(ctx, 540, 800, 'ПРОСИТЕ 50!', 17.45, t, bg=RED, fg=WHITE, size=90, rot=-0.04)

def s5(ctx, t):  # who was it? Julius Caesar, 25 years old 18.2-21.35
    cam(ctx, lerp(1.0, 1.1, smooth((t - 18.2)/3.1)), 540, 1000, t, 1 + 8*bump(t, 19.44, 0.5))
    rays(ctx, t, base=hexc('#8E3B36'), col=(0.96, 0.75, 0.24))
    if t < 19.44:
        person(ctx, 540, 1640, 0.85, dict(CAESAR, top=hexc('#2A1818'), trim=hexc('#2A1818'), skin=hexc('#2A1818'), hair=hexc('#2A1818'),
               shoes=hexc('#2A1818'), brow=hexc('#2A1818')), dict(look=(0, 0), mouth=0.0))
        big_card(ctx, 540, 500, '?', 18.35, t, bg=WHITE, fg=INK, size=130)
    else:
        caesar(ctx, 540, 1640, 0.85, look=(0, 0), smile=0.6, brow=0.2, la=(15, 10), ra=(15, -10))
        big_card(ctx, 540, 380, 'ЮЛИЙ ЦЕЗАРЬ', 19.44, t, bg=YELLOW, fg=INK, size=96, rot=-0.03)
        big_card(ctx, 540, 600, '25 ЛЕТ', 20.7, t, bg=WHITE, fg=RED, size=84, rot=0.03)

def s6(ctx, t):  # 38 days he acted like the boss 21.35-24.25
    cam(ctx, lerp(1.0, 1.07, smooth((t - 21.35)/2.9)), 540, 1000, t, 1)
    island_bg(ctx, t)
    tent(ctx, 160, 1120, 0.85)
    crate(ctx, 540, 1480, 300, 170)
    caesar(ctx, 540, 1312, 0.5, look=(0.5, 0), smile=0.6, brow=-0.1, la=(15, 10), ra=(110, 30) if t > 23.3 else (15, -10))
    # pirates serve him: one brings grapes, one fans him
    pirate(ctx, 200, 1640, 0.46, PIR3, sc=2, look=(1, -0.4), brow=0.5, mouth=0.05, ra=(90, 0))
    gx, gy = hand_pos(200, 1640, 0.46, 1, (90, 0))
    setc(ctx, hexc('#7A3E7A'))
    for (dx, dy) in ((0, 0), (22, 0), (-22, 0), (11, 20), (-11, 20), (0, 40)): circle(ctx, gx + 40 + dx, gy - 30 + dy, 14); ctx.fill()
    fan = math.sin(t*8)*0.35
    pirate(ctx, 880, 1640, 0.46, PIR4, sc=3, flip=-1, look=(-1, -0.4), mouth=0.05, ra=(160, 10))
    fx, fy = hand_pos(880, 1640, 0.46, 1, (160, 10), -1)
    ctx.save(); ctx.translate(fx, fy); ctx.rotate(-0.4 + fan)
    setc(ctx, hexc('#4FA36B')); ctx.move_to(0, 0); ctx.curve_to(-120, -60, -140, -200, -40, -230); ctx.curve_to(0, -150, 10, -60, 0, 0); ctx.fill()
    ctx.restore()
    big_card(ctx, 540, 380, '38 ДНЕЙ', 21.45, t, bg=WHITE, fg=INK, size=96, rot=-0.03)
    big_card(ctx, 540, 600, 'КАК ХОЗЯИН', 23.3, t, bg=YELLOW, fg=INK, size=84, rot=0.03)

def s6b(ctx, t):  # he lies down to sleep - everyone silent 24.25-25.9
    cam(ctx, lerp(1.0, 1.06, smooth((t - 24.25)/1.65)), 540, 1000, t, 0)
    island_bg(ctx, t, night=True)
    fire(ctx, 860, 1420, 0.6, t)
    setc(ctx, hexc('#8E3B36')); rrect(ctx, 330, 1300, 480, 60, 20); ctx.fill()   # mat
    lying(ctx, 760, 1310, 0.42, CAESAR, blink=True, mouth=0.05, sweat=False, smile=0)
    zzz(ctx, 470, 1060, t)
    for i, (px, o) in enumerate(((140, PIR2), (920, PIR3))):
        pirate(ctx, px, 1660, 0.42, o, sc=i + 1, flip=1 if i == 0 else -1, look=(1 if i == 0 else -1, 0.2), brow=0.7, mouth=0.0, la=(15, 10), ra=(15, -10))
    big_card(ctx, 540, 450, 'ТСС!', 25.05, t, bg=WHITE, fg=INK, size=110, rot=-0.04)

def s7(ctx, t):  # he read them poems; called critics illiterate savages 25.9-29.08
    cam(ctx, lerp(1.0, 1.07, smooth((t - 25.9)/3.2)), 540, 1000, t, 1 + 7*bump(t, 28.1, 0.4))
    island_bg(ctx, t, top=hexc('#E3B07A'), bot=hexc('#F6E0B0'))
    setc(ctx, ROCK2); ctx.move_to(320, 1340); ctx.curve_to(360, 1180, 720, 1180, 760, 1340); ctx.close_path(); ctx.fill()   # rock stage
    angry = t > 27.3
    caesar(ctx, 540, 1250, 0.5, look=(0, 0.6) if not angry else (0.6, 0.3), brow=0.8 if angry else -0.1,
           mouth=mtalk(t, 25.9, 29.0), la=(95, 40), ra=(150, 20) if angry else (95, 40))
    sx, sy = hand_pos(540, 1250, 0.5, -1, (95, 40))
    scroll(ctx, sx + 10, sy - 40, 0.45, t)
    note(ctx, 760, 820 - 20*math.sin(t*3), 0.6, col=WHITE)
    for i, (px, o) in enumerate(((150, PIR2), (360, PIR4), (730, PIR3), (930, PIR1))):
        bored = not angry
        pirate(ctx, px, 1680, 0.4, o, sc=i, flip=1 if px < 540 else -1, patch=(o is PIR1), beard=40 if o is PIR1 else None,
               look=(0, -0.6), lid=0.5 if bored else 0, brow=0 if bored else 0.9, mouth=0.05 if bored else 0.6, sweat=angry,
               la=(15, 10), ra=(15, -10))
    big_card(ctx, 540, 380, 'СТИХИ', 26.0, t, bg=WHITE, fg=INK, size=96, rot=-0.03)
    big_card(ctx, 540, 600, 'ДИКАРИ!', 28.1, t, bg=RED, fg=WHITE, size=96, rot=0.04)

def s8(ctx, t):  # promised with a smile to execute them all; pirates laughed 29.08-31.68
    cam(ctx, lerp(1.0, 1.08, smooth((t - 29.08)/2.6)), 540, 1000, t, 1 + 6*bump(t, 30.7, 0.5))
    island_bg(ctx, t)
    tent(ctx, 900, 1120, 0.8, col=hexc('#4E6E8E'), col2=hexc('#3E5A78'))
    caesar(ctx, 300, 1620, 0.56, look=(1, 0), smile=0.6 if t < 29.65 or t > 30.4 else 0, mouth=mtalk(t, 29.65, 30.4),
           brow=0.3, la=(15, 10), ra=(150, 10) if 29.6 < t < 30.6 else (15, -10))
    for i, (px, o) in enumerate(((720, PIR1), (930, PIR2))):
        lp = laugh_pose(t, i) if t > 30.65 else dict(look=(-1, 0), mouth=0.05, brow=0.2)
        bob = abs(math.sin(t*12 + i))*14 if t > 30.65 else 0
        pirate(ctx, px, 1620 - bob, 0.5, o, sc=i, flip=-1, patch=(i == 0), beard=40 if i == 0 else None, **lp)
    bubble(ctx, 330, 640, 560, 150, 'ВСЕХ КАЗНЮ!', 64, 29.7, t, tail=(-0.3, 1))
    big_card(ctx, 760, 380, 'ХА-ХА-ХА!', 30.7, t, bg=YELLOW, fg=INK, size=84, rot=0.05)

def s9(ctx, t):  # the ransom arrives 31.68-32.62
    cam(ctx, lerp(1.0, 1.05, smooth((t - 31.68)/0.94)), 540, 1000, t, 1)
    island_bg(ctx, t)
    for i, (px, o) in enumerate(((240, PIR2), (840, PIR3))):
        pirate(ctx, px, 1640, 0.46, o, sc=i + 1, flip=1 if i == 0 else -1, look=(1 if i == 0 else -1, 0.4), smile=0.7, la=(15, 10), ra=(15, -10))
    chest(ctx, 540, 1500, 0.9, open_=1, glint=0.5 + 0.5*math.sin(t*6))
    big_card(ctx, 540, 450, 'ВЫКУП', 31.75, t, bg=YELLOW, fg=INK, size=100, rot=-0.03)

def s10(ctx, t):  # Caesar gathers ships and sails back 32.62-34.52
    cam(ctx, lerp(1.0, 1.08, smooth((t - 32.62)/1.9)), 540, 1000, t, 2)
    sea_bg(ctx, t, top=hexc('#86BFE0'), bot=hexc('#F6E6C0'), hor=980)
    far_island(ctx, 900, 980, 500, 150)
    for i, (gx, gy, gs) in enumerate(((180, 1150, 0.38), (820, 1180, 0.36))):
        galley(ctx, gx + (t - 32.62)*70, gy, gs, t, sail=hexc('#F1ECE0'), stripe=hexc('#B23A3A'))
    x0 = 300 + (t - 32.62)*90
    galley(ctx, x0, 1500, 0.75, t, sail=hexc('#F1ECE0'), stripe=hexc('#B23A3A'))
    caesar(ctx, x0 + 230, 1430, 0.26, look=(1, -0.2), brow=0.7, smile=0.3, ra=(100, 0))
    big_card(ctx, 540, 400, 'КОРАБЛИ!', 33.3, t, bg=hexc('#2F4A6B'), fg=WHITE, size=96, rot=-0.03)

def s11(ctx, t):  # caught the pirates, took the silver back, kept his promise 34.52-37.42
    cam(ctx, lerp(1.0, 1.07, smooth((t - 34.52)/2.9)), 540, 1000, t, 1 + 10*bump(t, 36.43, 0.6))
    dark = t > 36.35
    island_bg(ctx, t, top=hexc('#C98A6A') if dark else hexc('#86BFE0'), bot=hexc('#E8C89A') if dark else hexc('#F6E6C0'))
    for i, (px, o) in enumerate(((520, PIR2), (660, PIR3), (800, PIR4), (940, PIR1))):
        pirate(ctx, px, 1600, 0.38, o, sc=i + 1, flip=-1, patch=(o is PIR1), beard=40 if o is PIR1 else None,
               look=(-1, 0.3), brow=0.9 if dark else 0.6, mouth=0.6 if dark else 0.1, sweat=True, la=(15, 10), ra=(15, -10))
    rope_line(ctx, 450, 1010, 1600 - 0.38*300)
    caesar(ctx, 250, 1620, 0.52, look=(1, 0), smile=0 if dark else 0.6, brow=0.7 if dark else 0.1, la=(15, 10),
           ra=(150, 20) if dark else (15, -10))
    if t > 35.25: chest(ctx, 250, 1760, 0.4, open_=1, glint=0.5 + 0.5*math.sin(t*6))
    big_card(ctx, 540, 380, 'СЕРЕБРО НАЗАД', 35.3, t, bg=YELLOW, fg=INK, size=76, rot=-0.03)
    big_card(ctx, 540, 600, 'СЛОВО СДЕРЖАЛ', 36.43, t, bg=RED, fg=WHITE, size=80, rot=0.03)

def s12(ctx, t):  # ending 37.42-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 37.42)/2.2)), 540, 1000, t, 1)
    sea_bg(ctx, t, top=hexc('#E39A6A'), bot=hexc('#F4D69A'), hor=1050, sea=hexc('#4E7E9A'), sea2=hexc('#426F8A'))
    sun(ctx, 760, 980, 120, col=hexc('#FFD27A'))
    x0 = 470 + (t - 37.42)*40
    galley(ctx, x0, 1430, 0.8, t, sail=hexc('#F1ECE0'), stripe=hexc('#B23A3A'))
    caesar(ctx, x0 + 230, 1355, 0.28, look=(-1, 0), smile=0.7, la=(15, 10), ra=(15, -10))
    big_card(ctx, 540, 420, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.5, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 5.45, s1), (5.45, 9.15, s2), (9.15, 14.0, s3), (14.0, 18.2, s4), (18.2, 21.35, s5), (21.35, 24.25, s6),
          (24.25, 25.9, s6b), (25.9, 29.08, s7), (29.08, 31.68, s8), (31.68, 32.62, s9), (32.62, 34.52, s10),
          (34.52, 37.42, s11), (37.42, DUR + 0.1, s12)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
