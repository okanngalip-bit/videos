# ---------- «Нос и лось Тихо Браге» : characters, props, scenes ----------
BLACK = hexc('#1E1E24')
TYCHO = dict(top=hexc('#2F3A55'), sleeve=hexc('#2F3A55'), pants=hexc('#2A2A33'), shoes=hexc('#1A1616'), belt=GOLD, buttons=GOLD,
             collar=hexc('#F1ECE0'), hair=hexc('#B8742E'), beardc=hexc('#B8742E'), brow=hexc('#8E5420'), hatc=hexc('#1A1A1F'))
TYCHO_OLD = dict(TYCHO, top=hexc('#5A2E3A'), sleeve=hexc('#5A2E3A'), hair=hexc('#9A6A3A'), beardc=hexc('#9A6A3A'))
COUSIN = dict(top=hexc('#6B3A2E'), sleeve=hexc('#6B3A2E'), pants=hexc('#3A3A44'), shoes=hexc('#1A1616'), belt=hexc('#2A1E16'), buttons=GOLD,
              collar=hexc('#F1ECE0'), hair=hexc('#2A1E16'), beardc=hexc('#2A1E16'), hatc=hexc('#2F6B4F'), feather=hexc('#F1ECE0'))
NOBLE = dict(top=hexc('#2F6B4F'), sleeve=hexc('#D9A93A'), pants=hexc('#3A2A44'), shoes=hexc('#1A1616'), belt=GOLD, buttons=GOLD,
             collar=hexc('#F1ECE0'), hair=hexc('#3A2A20'), beardc=hexc('#3A2A20'), hatc=hexc('#8E3B36'), feather=YELLOW)
GUEST1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), collar=hexc('#F1ECE0'), hatc=hexc('#2F4A6B'))
GUEST2 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#8E3B36'), apron=None, lady=True, hair=hexc('#2A1E16'), shoes=hexc('#3A2A1F'))
GUEST3 = dict(kind='dress', top=hexc('#C79A3E'), skirt=hexc('#4C5E7A'), apron=None, lady=True, hair=hexc('#A06A3A'), shoes=hexc('#2A2A2A'), skin=SKIN2)
STUD1 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), belt=hexc('#8E3B36'), collar=hexc('#F1ECE0'))
STUD2 = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), skin=SKIN2, collar=hexc('#F1ECE0'))
MOOSE = hexc('#6E4A30'); MOOSE2 = hexc('#583A24'); ANTLER = hexc('#E3D0A6'); METAL = hexc('#E0B84A')

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def hand_pos(x, y, s, ang, side=1, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130
    hy = -262 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

def hat(ctx, x, y, s, col, feather=None, flip=1):
    hx = x; hy = y - 680*s - 112*s
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col); ellipse(ctx, 10, 0, 175, 52); ctx.fill(); rrect(ctx, -118, -6, 236, 46, 20); ctx.fill()
    if feather:
        setc(ctx, feather); ctx.save(); ctx.translate(120, -20); ctx.rotate(0.6); ellipse(ctx, 0, -60, 22, 80); ctx.fill(); ctx.restore()
    ctx.restore()

def nose(ctx, x, y, s, kind='skin', t=0.0, flip=1):
    """nose on face of person(x, y, s). kind: skin | metal | stub"""
    nx = x; ny = y + (-260 - 420 + 28)*s
    ctx.save(); ctx.translate(nx, ny); ctx.scale(s*flip, s)
    if kind == 'skin':
        setc(ctx, hexc('#D99A74')); ellipse(ctx, 0, 0, 20, 26); ctx.fill()
    elif kind == 'stub':
        setc(ctx, hexc('#D99A74')); ellipse(ctx, 0, 10, 18, 14); ctx.fill()
        setc(ctx, hexc('#C9505A')); ellipse(ctx, 0, 2, 12, 5); ctx.fill()
    else:
        setc(ctx, METAL); ellipse(ctx, 0, 0, 22, 28); ctx.fill()
        setc(ctx, hexc('#FFF3C4')); ellipse(ctx, -7, -8, 6, 10); ctx.fill()
        sp = (math.sin(t*3) + 1)/2
        setc(ctx, (1, 1, 1, 0.9*sp)); ctx.move_to(30, -40); ctx.line_to(36, -26); ctx.line_to(50, -20); ctx.line_to(36, -14)
        ctx.line_to(30, 0); ctx.line_to(24, -14); ctx.line_to(10, -20); ctx.line_to(24, -26); ctx.close_path(); ctx.fill()
    ctx.restore()

def tycho(ctx, x, y, s, t, outfit=TYCHO, nk='skin', **kw):
    pose = dict(stache=True, look=(0.6, 0)); pose.update(kw)
    person(ctx, x, y, s, outfit, pose)
    nose(ctx, x, y, s, nk, t, pose.get('flip', 1))

def moose(ctx, x, y, s, t, flip=1, drunk=0.0, look=(0.6, 0), ghost=False, blink=False, walk=0.0, tilt=0.0):
    """moose standing with hooves at (x,y), facing right"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); ctx.rotate(tilt)
    c1 = MOOSE if not ghost else (1, 1, 1, 0.85); c2 = MOOSE2 if not ghost else (0.9, 0.9, 0.95, 0.85)
    ant = ANTLER if not ghost else (1, 1, 1, 0.85)
    if not ghost:
        setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 0, 4, 230, 26); ctx.fill()
    for i, lx in enumerate((-150, -100, 110, 160)):
        sw = math.sin(t*9 + i*1.7)*16*walk
        setc(ctx, c2 if i % 2 else c1); rrect(ctx, lx - 18 + sw, -300, 36, 300, 14); ctx.fill()
        setc(ctx, hexc('#2A1E16') if not ghost else c2); rrect(ctx, lx - 22 + sw, -24, 44, 26, 8); ctx.fill()
    setc(ctx, c1); ellipse(ctx, 0, -360, 220, 110); ctx.fill()
    setc(ctx, c2); ellipse(ctx, 120, -430, 110, 80); ctx.fill()   # shoulder hump
    setc(ctx, c2); ellipse(ctx, -225, -380, 18, 30); ctx.fill()   # tail
    # neck + head
    ctx.save(); ctx.translate(190, -420); ctx.rotate(0.25*drunk*math.sin(t*3) + 0.1*drunk)
    setc(ctx, c1); ctx.move_to(-40, 40); ctx.line_to(30, -180); ctx.line_to(110, -170); ctx.line_to(80, 60); ctx.close_path(); ctx.fill()
    ctx.translate(90, -200)
    # antlers (palmate)
    setc(ctx, ant)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side*20 - 10, -60); ctx.scale(side, 1)
        ctx.move_to(0, 0); ctx.curve_to(40, -20, 90, -20, 130, -50)
        for k in range(4):
            bx = 130 - k*30; ctx.line_to(bx + 10, -120 + k*8); ctx.line_to(bx - 8, -64 + k*4)
        ctx.curve_to(60, -50, 30, -30, 0, -20); ctx.close_path(); ctx.fill()
        ctx.restore()
    setc(ctx, c1); ellipse(ctx, 0, 0, 80, 70); ctx.fill()
    setc(ctx, c2); ctx.move_to(-10, -40); ctx.line_to(-80, -90); ctx.line_to(-50, -20); ctx.close_path(); ctx.fill()   # ear
    setc(ctx, c1); rrect(ctx, 20, -20, 150, 90, 44); ctx.fill()   # long muzzle
    setc(ctx, c2); ellipse(ctx, 150, 30, 26, 30); ctx.fill()
    setc(ctx, hexc('#2A1A14') if not ghost else c2); ellipse(ctx, 160, 22, 8, 12); ctx.fill()
    setc(ctx, c2); ctx.move_to(30, 60); ctx.curve_to(40, 130, 70, 140, 80, 60); ctx.close_path(); ctx.fill()   # dewlap
    for ex in (-10, 40):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -14, 22, 26 if not blink else 3); ctx.fill()
        if not blink:
            setc(ctx, hexc('#141414'))
            if drunk > 0.5:
                circle(ctx, ex + math.sin(t*5 + ex)*8, -14 + math.cos(t*5 + ex)*8, 7); ctx.fill()
            else:
                circle(ctx, ex + look[0]*8, -14 + look[1]*8, 7); ctx.fill()
    if drunk > 0 and not ghost:
        setc(ctx, (0.9, 0.35, 0.35, 0.5*drunk)); circle(ctx, 70, 20, 22); ctx.fill()
    ctx.restore()
    if ghost:
        setc(ctx, YELLOW); ctx.set_line_width(16); ellipse(ctx, 280, -760, 90, 20); ctx.stroke()
        setc(ctx, (1, 1, 1, 0.9))
        for side in (-1, 1):
            ctx.save(); ctx.translate(0, -440); ctx.rotate(side*0.5 + math.sin(t*8)*0.25*side)
            ellipse(ctx, -110, -40, 110, 44); ctx.fill(); ctx.restore()
    ctx.restore()

def mug(ctx, x, y, s, foam=True, tilt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    setc(ctx, hexc('#8A5A36')); ctx.set_line_width(18); circle(ctx, 70, -70, 40); ctx.stroke()
    setc(ctx, hexc('#E3A32E')); rrect(ctx, -60, -150, 120, 150, 14); ctx.fill()
    setc(ctx, hexc('#8A5A36')); ctx.rectangle(-60, -130, 120, 14); ctx.fill(); ctx.rectangle(-60, -30, 120, 14); ctx.fill()
    if foam:
        setc(ctx, hexc('#FBF6E8'))
        for dx in (-45, -10, 25, 50): circle(ctx, dx, -152, 26); ctx.fill()
    ctx.restore()

def sword(ctx, x, y, s, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, hexc('#D6DAE2')); ctx.move_to(0, -8); ctx.line_to(330, -4); ctx.line_to(350, 0); ctx.line_to(330, 4); ctx.line_to(0, 8); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-10, -40, 16, 80); ctx.fill(); ctx.set_line_width(8); ctx.new_path(); ctx.arc(-10, 0, 36, math.pi*0.5, math.pi*1.5); ctx.stroke()
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(-60, -9, 50, 18); ctx.fill()
    ctx.restore()

def jar(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ellipse(ctx, 0, 6, 90, 14); ctx.fill()
    setc(ctx, hexc('#A9CBD9')); rrect(ctx, -75, -170, 150, 170, 26); ctx.fill()
    setc(ctx, hexc('#EDE2C2')); rrect(ctx, -62, -120, 124, 110, 18); ctx.fill()
    setc(ctx, hexc('#8E3B36')); rrect(ctx, -82, -205, 164, 46, 12); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5)); rrect(ctx, -60, -160, 16, 120, 8); ctx.fill()
    ctext(ctx, 0, -50, 'КЛЕЙ', 34, INK)
    ctx.restore()

def stars(ctx, t, n=60, seed=3):
    r = np.random.default_rng(seed)
    pts = r.uniform((-200, -300), (1300, 1000), (n, 2)); ph = r.uniform(0, 6.28, n)
    for (sx, sy), p in zip(pts, ph):
        a = 0.5 + 0.5*math.sin(t*2 + p)
        setc(ctx, (1, 0.96, 0.8, 0.4 + 0.6*a)); circle(ctx, sx, sy, 4 + 3*a); ctx.fill()

def night_sky(ctx, t):
    sky(ctx, hexc('#1E2A4A'), hexc('#4A3F5E'))
    stars(ctx, t)

def bg_tavern(ctx):
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for i in range(-6, 16): ctx.rectangle(i*160, -400, 22, 1800); ctx.fill()
    ctx.rectangle(-800, 150, 2700, 40); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for wx in (40, 760): rrect(ctx, wx, 420, 200, 300, 90); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for wx in (40, 760): ctx.rectangle(wx + 94, 420, 12, 300); ctx.fill(); ctx.rectangle(wx, 560, 200, 12); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()

def table(ctx, y, x0=-200, x1=1300, col=hexc('#6A4428'), leg=260):
    setc(ctx, col); ctx.rectangle(x0, y, x1 - x0, 50); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(x0, y + 50, x1 - x0, 20); ctx.fill()
    for lx in (x0 + 80, x1 - 120): ctx.rectangle(lx, y + 70, 40, leg); ctx.fill()

def castle_hall(ctx):
    setc(ctx, hexc('#8E8270')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7E7262'))
    for r in range(30):
        for i in range(-6, 14):
            ctx.rectangle(i*180 + (r % 2)*90, -400 + r*80, 170, 70); ctx.fill()
    for bx, c in ((150, RED), (930, hexc('#2F4A6B'))):
        setc(ctx, c); ctx.move_to(bx - 90, 120); ctx.line_to(bx + 90, 120); ctx.line_to(bx + 90, 520); ctx.line_to(bx, 460); ctx.line_to(bx - 90, 520); ctx.close_path(); ctx.fill()
        setc(ctx, GOLD); circle(ctx, bx, 280, 44); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()

def stairs(ctx, x0, y0, n, sw, sh, col=hexc('#A89C88'), dark=hexc('#8A7E6A')):
    """staircase rising to the right: step i top-left at (x0 + i*sw, y0 - i*sh)"""
    for i in range(n):
        setc(ctx, col); ctx.rectangle(x0 + i*sw, y0 - (i + 1)*sh, 2000, sh); ctx.fill()
        setc(ctx, dark); ctx.rectangle(x0 + i*sw, y0 - (i + 1)*sh, 2000, 12); ctx.fill()

def quadrant(ctx, x, y, R, t):
    """Tycho's great mural quadrant: a quarter-circle brass arc on a wall"""
    setc(ctx, hexc('#C9B48A')); ctx.rectangle(x - 40, y - R - 60, 40, R + 120); ctx.fill()
    setc(ctx, METAL); ctx.set_line_width(26); ctx.new_path(); ctx.arc(x, y, R, -math.pi/2, 0); ctx.stroke()
    ctx.set_line_width(14); ctx.move_to(x, y); ctx.line_to(x, y - R); ctx.move_to(x, y); ctx.line_to(x + R, y); ctx.stroke()
    ctx.set_line_width(4)
    for k in range(19):
        a = -math.pi/2 + k*math.pi/36
        ctx.move_to(x + math.cos(a)*(R - 30), y + math.sin(a)*(R - 30)); ctx.line_to(x + math.cos(a)*(R + 14), y + math.sin(a)*(R + 14)); ctx.stroke()
    a = -math.pi/2 + 0.5 + 0.2*math.sin(t*0.8)
    setc(ctx, hexc('#4A2E20')); ctx.set_line_width(12); ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*R*1.05, y + math.sin(a)*R*1.05); ctx.stroke()

def formula(ctx, x, y, txt, size, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctext(ctx, 0, 0, txt, size, (1, 1, 1, a))
    ctx.restore()

def puff(ctx, x, y, k, r=60):
    if k <= 0 or k >= 1: return
    a = 1 - k
    setc(ctx, (0.95, 0.95, 0.92, 0.85*a))
    for (dx, dy, rr) in ((0, 0, 1), (50, -20, 0.8), (-40, -30, 0.7), (20, -60, 0.6)):
        circle(ctx, x + dx*(0.5 + k), y + dy*(0.5 + k), r*rr*(0.6 + k)); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-7.9: Tycho with metal nose + moose with beer
    k = t/7.9
    cam(ctx, lerp(1.02, 1.12, smooth(k)), 540, 1000, t, 1 + 6*bump(t, 2.6, 0.5) + 6*bump(t, 5.56, 0.5))
    rays(ctx, t, base=hexc('#3A3550'))
    nk = 'skin' if t < 2.6 else ('stub' if t < 3.4 else 'metal')
    tycho(ctx, 300, 1600, 0.66, t, nk=nk, look=(0.8, -0.2) if t < 4.3 else (0.8, 0.2), brow=0.8 if 2.6 < t < 3.6 else 0.0,
          mouth=0.6 if 2.6 < t < 3.4 else 0.05, sweat=2.6 < t < 3.6, la=(20, 10), ra=(20, -10))
    if 2.6 < t < 3.6:
        f = (t - 2.6)/1.0
        setc(ctx, hexc('#D99A74')); ellipse(ctx, 300 + 300*f, 1600 - 0.66*652 - 500*f + 700*f*f, 14, 18); ctx.fill()
    if t > 4.3:
        mx = lerp(1400, 820, smooth((t - 4.3)/0.9))
        moose(ctx, mx, 1600, 0.6, t, -1, drunk=1.0 if t > 5.56 else 0.0, walk=1.0 if t < 5.2 else 0.0, look=(-0.6, 0))
        if t > 5.56: mug(ctx, mx - 230, 1300, 0.7, tilt=-0.2)
    if t > 2.6: big_card(ctx, 330, 330, 'БЕЗ НОСА?!', 2.6, t, bg=RED, fg=WHITE, size=66, rot=-0.05)
    if t > 5.56: big_card(ctx, 720, 560, 'ЛОСЬ + ПИВО', 5.56, t, bg=YELLOW, fg=INK, size=64, rot=0.05)

def s2(ctx, t):  # Rostock 1566  7.9-11.6
    k = (t - 7.9)/3.7
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 980, t, 1)
    sky(ctx, hexc('#A9C3D6'), hexc('#F1E3C0'))
    # brick church + gabled houses (Hanseatic town)
    setc(ctx, hexc('#A0503E')); ctx.rectangle(420, 500, 240, 800); ctx.fill()
    ctx.move_to(420, 500); ctx.line_to(540, 220); ctx.line_to(660, 500); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2F6B5A')); ctx.move_to(470, 300); ctx.line_to(540, 60); ctx.line_to(610, 300); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7A3A2E'))
    for wy in (620, 860): rrect(ctx, 500, wy, 80, 160, 40); ctx.fill()
    for i, hx in enumerate((-300, 40, 680, 1000)):
        house(ctx, hx, 1300, 300, 480 + (i % 2)*90, HOUSE_COLS[(i + 1) % 5])
    cobbles(ctx, 1300)
    for i, (px, o) in enumerate(((180, STUD1), (880, STUD2))):
        person(ctx, px, 1640, 0.5, o, dict(look=(0.6 if i == 0 else -0.6, 0), la=(20, 10), ra=(20, -10), run=t*6, flip=1 if i == 0 else -1))
    if t > 8.02: tag_card(ctx, 120, 280, 840, 'ГЕРМАНИЯ', 'ГОРОД РОСТОК', hexc('#2F4A6B'), 8.02, t, col2=hexc('#2F4A6B'), icon='DE')
    if t > 9.44: big_card(ctx, 540, 1120, '1566', 9.44, t, bg=YELLOW, fg=INK, size=110)

def s3(ctx, t):  # Tycho quarrels with cousin at a party 11.6-14.7
    k = (t - 11.6)/3.1
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 1 + 6*bump(t, 13.52, 0.4))
    bg_tavern(ctx)
    angry = t > 13.52
    tycho(ctx, 280, 1640, 0.64, t, look=(1, 0), brow=-0.7 if angry else 0.0, mouth=mtalk(t, 13.52, 14.7), la=(20, 10),
          ra=(150, 30) if angry else (20, -10))
    hat(ctx, 280, 1640, 0.64, TYCHO['hatc'])
    person(ctx, 800, 1640, 0.64, COUSIN, dict(look=(-1, 0), stache=True, brow=-0.7 if angry else 0.0, mouth=mtalk(t, 13.9, 14.7, 12), la=(140, 30) if angry else (20, 10), flip=-1))
    hat(ctx, 800, 1640, 0.64, COUSIN['hatc'], COUSIN['feather'], -1)
    table(ctx, 1420)
    mug(ctx, 420, 1420, 0.45); mug(ctx, 660, 1420, 0.45)
    if t > 12.92: tag_card(ctx, 40, 240, 800, 'ДАТСКИЙ ДВОРЯНИН', 'ТИХО БРАГЕ', RED, 12.92, t, col2=RED, icon='DK')
    if t > 14.04: tag_card(ctx, 380, 470, 620, 'КУЗЕН', 'МАНДЕРУП', hexc('#6B3A2E'), 14.04, t, col2=hexc('#6B3A2E'), icon='К')

def s4(ctx, t):  # math argument 14.7-17.5
    k = (t - 14.7)/2.8
    cam(ctx, lerp(1.04, 1.12, smooth(k)), 540, 1000, t, 2)
    setc(ctx, hexc('#2E4A3E')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()   # chalkboard green
    fs = [('2+2=?', 160, 260, -0.1), ('a² + b² = c²', 640, 200, 0.06), ('π ≈ 3,14', 760, 520, -0.05), ('√2', 160, 600, 0.1), ('x + y', 520, 820, 0.0)]
    for i, (txt, fx, fy, rr) in enumerate(fs):
        d = 14.8 + i*0.35
        if t > d: formula(ctx, fx, fy, txt, 70, a=0.85*smooth((t - d)/0.3), rot=rr)
    tycho(ctx, 280, 1700, 0.6, t, look=(1, 0), brow=-0.8, mouth=mtalk(t, 14.8, 16.0), la=(20, 10), ra=(150, 30) if (t*2) % 2 < 1 else (110, 50))
    person(ctx, 810, 1700, 0.6, COUSIN, dict(look=(-1, 0), stache=True, brow=-0.8, mouth=mtalk(t, 15.6, 16.9, 12), la=(150, 30) if (t*2) % 2 >= 1 else (110, 50), flip=-1))
    if t > 16.3: big_card(ctx, 540, 1040, 'КТО УМНЕЕ?', 16.3, t, bg=YELLOW, fg=INK, size=80, rot=-0.04)

def s5(ctx, t):  # duel at night, piece of nose flies 17.5-21.3
    k = (t - 17.5)/3.8
    hit = 19.96
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2 + 16*bump(t, hit, 0.4))
    night_sky(ctx, t)
    setc(ctx, hexc('#3E4A3E')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#5A5E6A'))   # churchyard gravestones
    for gx in (-20, 980, 1080):
        rrect(ctx, gx, 1150, 110, 170, 50); ctx.fill()
    setc(ctx, hexc('#3A3550')); ctx.rectangle(400, 760, 260, 560); ctx.fill(); ctx.move_to(400, 760); ctx.line_to(530, 560); ctx.line_to(660, 760); ctx.close_path(); ctx.fill()
    cross(ctx, 530, 500, 0.9, hexc('#3A3550'))
    setc(ctx, hexc('#F2D27A')); rrect(ctx, 495, 860, 70, 130, 35); ctx.fill()
    setc(ctx, hexc('#F2D27A')); circle(ctx, 880, 260, 80); ctx.fill()
    ph = math.sin(t*10)
    lung = t < hit + 0.2
    tra = (70 + 20*ph, 10) if lung else (40, 40)
    nk = 'skin' if t < hit else 'stub'
    tycho(ctx, 300, 1700, 0.62, t, nk=nk, look=(1, 0), brow=-0.8 if t < hit else 0.9, mouth=0.6 if t > hit else 0.1, sweat=t > hit,
          la=(40, 60), ra=tra)
    hx, hy = hand_pos(300, 1700, 0.62, tra)
    sword(ctx, hx, hy, 0.62, -0.25 + 0.15*ph)
    cra = (75 - 20*ph, 15) if t < hit + 0.3 else (90, 5)
    person(ctx, 790, 1700, 0.62, COUSIN, dict(look=(-1, 0), stache=True, brow=-0.8, la=(40, 60), ra=cra, flip=-1))
    cx, cy = hand_pos(790, 1700, 0.62, cra, 1, -1)
    sword(ctx, cx, cy, 0.62, math.pi + 0.25 - 0.15*ph)
    if t > hit:
        f = (t - hit)/1.0
        if f < 1:
            setc(ctx, hexc('#D99A74')); ellipse(ctx, 300 - 200*f, 1700 - 0.62*652 - 600*f + 900*f*f, 14, 18); ctx.fill()
    if t > 18.1: big_card(ctx, 540, 330, 'ДУЭЛЬ!', 18.1, t, bg=RED, fg=WHITE, size=90, rot=0.05)
    if t > 20.26: big_card(ctx, 540, 600, 'ВЖИК!', 20.26, t, bg=YELLOW, fg=INK, size=80, rot=-0.08)

def s6(ctx, t):  # metal nose + glue jar 21.3-27.1
    k = (t - 21.3)/5.8
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 1050, t, 1 + 4*bump(t, 23.7, 0.4))
    rays(ctx, t, base=hexc('#2E3A4A'))
    nk = 'stub' if t < 23.7 else 'metal'
    sm = 0.5 if t > 23.9 else 0.0
    tycho(ctx, 540, 1720, 0.78, t, nk=nk, look=(0, -0.2) if t < 23.7 else (0.3, 0), brow=-0.3 if t < 22.2 else 0.4, smile=sm,
          mouth=mtalk(t, 21.2, 22.2) if t < 23.9 else 0.0, la=(20, 10), ra=(20, -10) if t < 25.0 else (60, 100))
    if 22.9 < t < 23.7:   # metal nose flies in
        f = smooth((t - 22.9)/0.8)
        ny = 1720 - 0.78*652
        nose(ctx, lerp(1100, 540, f), lerp(1720 - 900, 1720, f) - 0, 0.78*(1 + 0.6*(1 - f)), 'metal', t)
    if t > 23.7: big_card(ctx, 540, 300, 'МЕТАЛЛИЧЕСКИЙ НОС', 23.7, t, bg=YELLOW, fg=INK, size=58)
    if t > 25.72:
        kk = back_out((t - 25.72)/0.35)
        ctx.save(); ctx.translate(820, 1150); ctx.scale(kk, kk); jar(ctx, 0, 0, 1.0); ctx.restore()

def s7(ctx, t):  # great astronomer, tame moose 27.1-30.5
    k = (t - 27.1)/3.4
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 1)
    night_sky(ctx, t)
    setc(ctx, hexc('#C9B48A')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#B8A27A')); ctx.rectangle(-800, 1250, 2700, 30); ctx.fill()
    quadrant(ctx, 140, 1250, 640, t)
    tycho(ctx, 560, 1720, 0.6, t, outfit=TYCHO_OLD, nk='metal', look=(0.4, -1), la=(20, 10), ra=(140, 20), beard=20)
    if t > 28.08: tag_card(ctx, 160, 240, 760, 'ВЕЛИКИЙ', 'АСТРОНОМ', hexc('#2F4A6B'), 28.08, t, col2=hexc('#2F4A6B'), icon='A')
    if t > 29.4:
        mx = lerp(1500, 900, smooth((t - 29.4)/0.8))
        moose(ctx, mx, 1740, 0.5, t, -1, walk=1.0 if t < 30.2 else 0.0, look=(-0.6, 0))
    if t > 30.14: big_card(ctx, 760, 700, 'РУЧНОЙ ЛОСЬ', 30.14, t, bg=GREEN, fg=WHITE, size=56)

def s8(ctx, t):  # noble friend asks for the moose; castle feast 30.5-33.2
    k = (t - 30.5)/2.7
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 1)
    castle_hall(ctx)
    if t < 31.9:
        person(ctx, 300, 1640, 0.64, NOBLE, dict(look=(1, 0), stache=True, beard=20, mouth=mtalk(t, 31.0, 31.9), la=(20, 10), ra=(130, 40)))
        hat(ctx, 300, 1640, 0.64, NOBLE['hatc'], NOBLE['feather'])
        tycho(ctx, 800, 1640, 0.64, t, outfit=TYCHO_OLD, nk='metal', look=(-1, 0), beard=20, flip=-1, la=(20, 10))
        if t > 31.02: tag_card(ctx, 60, 240, 700, 'ЗНАТНЫЙ ДРУГ', 'ПРОСИТ ЛОСЯ', GREEN, 31.02, t, col2=hexc('#2F6B4F'), icon='?')
    else:
        for i, (px, o) in enumerate(((160, GUEST1), (420, GUEST2), (700, NOBLE), (960, GUEST3))):
            person(ctx, px, 1500, 0.5, o, dict(look=(0.3 if i < 2 else -0.3, 0), smile=0.5, la=(140, 30) if i % 2 else (20, 10), ra=(20, -10)))
        table(ctx, 1380)
        for mx in (180, 420, 660, 900): mug(ctx, mx, 1380, 0.4)
        big_card(ctx, 540, 380, 'ПРАЗДНИК!', 32.44, t, bg=RED, fg=WHITE, size=80, rot=0.04)

def s9(ctx, t):  # "and guess what happened?" 33.2-34.45
    cam(ctx, lerp(1.0, 1.1, smooth((t - 33.2)/1.25)), 540, 960, t, 2)
    rays(ctx, t, base=hexc('#3A2E4A'))
    moose(ctx, 540, 1500, 0.7, t, 1, look=(0, -0.3), blink=(33.9 < t < 34.0))
    big_card(ctx, 540, 380, 'ЧТО СЛУЧИЛОСЬ?', 33.36, t, bg=YELLOW, fg=INK, size=70)

def s10(ctx, t):  # drunk moose, stairs, fall 34.45-38.9
    cam(ctx, 1.0, 540, 960, t, 1 + 18*bump(t, 37.62, 0.6))
    castle_hall(ctx)
    X0, Y0, SW, SH = 420, 1320, 110, 100
    stairs(ctx, X0, Y0, 7, SW, SH)
    table(ctx, 1150, -300, 330, leg=100)
    mug(ctx, 160, 1150, 0.45)
    def top(x):
        i = int((x - X0)//SW)
        return Y0 if x < X0 else Y0 - (min(i, 6) + 1)*SH
    if t < 35.4:
        moose(ctx, 230, 1320, 0.4, t, 1, drunk=smooth((t - 34.5)/0.6), look=(0.5, 0.3))
        mug(ctx, 430, 1060, 0.5, tilt=-0.5)
    elif t < 37.2:
        f = smooth((t - 35.4)/1.8)
        mx = lerp(300, 930, f)
        moose(ctx, mx, top(mx + 40) + 6, 0.4, t, 1, drunk=1.0, walk=1.0, tilt=-0.3 + 0.12*math.sin(t*6))
    else:
        f = clamp((t - 37.2)/0.9)
        sx, sy = 930, top(970) + 6
        if f < 1:
            mx = lerp(sx, 600, f); my = lerp(sy, 1320, f) - 120*abs(math.sin(f*math.pi*3))
            moose(ctx, mx, my, 0.4, t, 1, drunk=1.0, tilt=-f*math.pi*3)
        else:
            moose(ctx, 560, 1120, 0.4, t, 1, tilt=math.pi, blink=True)
    if t > 34.82: big_card(ctx, 300, 330, 'НАПИЛСЯ', 34.82, t, bg=YELLOW, fg=INK, size=64, rot=-0.06)
    if t > 36.26: big_card(ctx, 780, 520, 'ЛЕСТНИЦА', 36.26, t, bg=INK, fg=WHITE, size=56, rot=0.05)
    if t > 37.62: big_card(ctx, 540, 760, 'БАБАХ!', 37.62, t, bg=RED, fg=WHITE, size=90, rot=-0.06)

def s11(ctx, t):  # ending 38.9-end
    k = (t - 38.9)/2.9
    cam(ctx, lerp(1.0, 1.06, smooth(k)), 540, 1000, t, 1)
    night_sky(ctx, t)
    setc(ctx, hexc('#3E4A3E')); ctx.rectangle(-800, 1400, 2700, 1100); ctx.fill()
    tycho(ctx, 300, 1760, 0.56, t, outfit=TYCHO_OLD, nk='metal', look=(0.5, -1), beard=20, brow=0.6, la=(20, 10), ra=(20, -10))
    rise = smooth((t - 38.9)/1.4)
    moose(ctx, 760, 1500 - 380*rise + math.sin(t*3)*14, 0.42, t, -1, ghost=True)
    big_card(ctx, 540, 330, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 38.96, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 7.9, s1), (7.9, 11.6, s2), (11.6, 14.7, s3), (14.7, 17.5, s4), (17.5, 21.3, s5), (21.3, 27.1, s6),
          (27.1, 30.5, s7), (30.5, 33.2, s8), (33.2, 34.45, s9), (34.45, 38.9, s10), (38.9, DUR + 0.1, s11)]
CUTS = [b for (a, b, f) in SCENES[:-1]] + [31.9]
