GIRL_S, KID_S = 0.62, 0.72
AMB = (0.03, 0.03, 0.045)
LAMP = (1.0, 0.97, 0.9)
# ---------- gym ----------
GTOP = -760          # ceiling line
BOX = (262, 1085)     # knife switch box on the wall (centre)
GX = dict(girl=850, vovan=1085, gosha=1330)     # frozen under the creature
SHX = {}
THIRD_X = 1800
SH_S = 0.98
TRIPODS = ((290, 1790), (2260, 1790))


def draw_gym(ctx, on=1.0):
    # wall
    setc(ctx, hexc('#a89a80')); ctx.rectangle(-900, GTOP, 4400, FLOOR - GTOP); ctx.fill()
    setc(ctx, hexc('#6f8f88')); ctx.rectangle(-900, FLOOR - 420, 4400, 420); ctx.fill()
    setc(ctx, hexc('#55726c')); ctx.rectangle(-900, FLOOR - 426, 4400, 12); ctx.fill()
    for (x, y, r, a) in STAINS:
        setc(ctx, (0, 0, 0, a*0.6)); ellipse(ctx, x*1.7 - 400, y - 250, r, r*0.6); ctx.fill()
    # high barred windows, black outside
    for x in range(-560, 3000, 620):
        setc(ctx, hexc('#5a5348')); ctx.rectangle(x - 14, GTOP + 180, 388, 338); ctx.fill()
        setc(ctx, hexc('#07080a')); ctx.rectangle(x, GTOP + 194, 360, 310); ctx.fill()
        setc(ctx, hexc('#5a5348'))
        for i in range(1, 6): ctx.rectangle(x + i*60 - 4, GTOP + 194, 8, 310); ctx.fill()
        ctx.rectangle(x, GTOP + 340, 360, 8); ctx.fill()
    # ceiling
    setc(ctx, hexc('#3a3733')); ctx.rectangle(-900, GTOP - 1400, 4400, 1400); ctx.fill()
    setc(ctx, hexc('#24221f')); ctx.rectangle(-900, GTOP - 16, 4400, 26); ctx.fill()
    # basketball board, between the kids and the third shadow
    bx, by = 1420, 20
    setc(ctx, hexc('#4a4f55')); ctx.rectangle(bx - 10, by - 190, 20, 110); ctx.fill()
    setc(ctx, hexc('#dcd8cc')); rrect(ctx, bx - 190, by - 110, 380, 250, 10); ctx.fill()
    setc(ctx, hexc('#a8382c')); ctx.set_line_width(10); rrect(ctx, bx - 180, by - 100, 360, 230, 8); ctx.stroke()
    ctx.rectangle(bx - 60, by + 10, 120, 90); ctx.stroke()
    setc(ctx, hexc('#d2622a')); rrect(ctx, bx - 62, by + 108, 124, 14, 6); ctx.fill()
    setc(ctx, hexc('#e9e5da')); ctx.set_line_width(4)
    for i in range(7):
        ctx.move_to(bx - 56 + i*18.6, by + 122); ctx.line_to(bx - 34 + i*11.3, by + 215); ctx.stroke()
    for j in range(1, 4):
        w = lerp(56, 34, j/4); ctx.move_to(bx - w, by + 122 + j*24); ctx.line_to(bx + w, by + 122 + j*24); ctx.stroke()
    # wall bars far right
    setc(ctx, hexc('#7a5230'))
    for x in (2080, 2340, 2600): ctx.rectangle(x, FLOOR - 900, 22, 900); ctx.fill()
    for j in range(13): ctx.rectangle(2080, FLOOR - 880 + j*68, 540, 14); ctx.fill()
    # the door they came through (open, black)
    setc(ctx, hexc('#4b443b')); ctx.rectangle(-470, FLOOR - 900, 560, 900); ctx.fill()
    setc(ctx, hexc('#040405')); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.fill()
    # floor: planks + court lines
    setc(ctx, hexc('#a4713f')); ctx.rectangle(-900, FLOOR, 4400, 1500); ctx.fill()
    setc(ctx, hexc('#8c5d31')); ctx.set_line_width(3)
    for j in range(1, 12):
        yy = FLOOR + (j**1.5)*18
        ctx.move_to(-900, yy); ctx.line_to(3500, yy); ctx.stroke()
    setc(ctx, hexc('#e6e0d0')); ctx.set_line_width(14)
    ctx.move_to(-900, FLOOR + 70); ctx.line_to(3500, FLOOR + 70); ctx.stroke()
    setc(ctx, hexc('#35597e')); ctx.set_line_width(14)
    ctx.move_to(1120, FLOOR + 70); ctx.line_to(980, FLOOR + 900); ctx.stroke()
    ctx.move_to(1700, FLOOR + 70); ctx.line_to(1850, FLOOR + 900); ctx.stroke()
    setc(ctx, hexc('#4a3a2a')); ctx.rectangle(-900, FLOOR - 26, 4400, 28); ctx.fill()


def draw_switch(ctx, up):
    """knife switch; up 1 = off (lever raised), 0 = on (lever down). returns the lever knob position"""
    bx, by = BOX
    setc(ctx, hexc('#4c535b')); rrect(ctx, bx - 80, by - 120, 160, 240, 12); ctx.fill()
    setc(ctx, hexc('#6a737c')); rrect(ctx, bx - 66, by - 106, 132, 212, 8); ctx.fill()
    setc(ctx, hexc('#4c535b')); ctx.rectangle(bx - 10, by + 120, 20, FLOOR - by - 146); ctx.fill()
    setc(ctx, hexc('#e0b23a')); ctx.move_to(bx - 40, by + 92); ctx.line_to(bx, by + 34); ctx.line_to(bx + 40, by + 92); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1a1a1a')); ctx.move_to(bx + 6, by + 48); ctx.line_to(bx - 12, by + 72); ctx.line_to(bx, by + 72); ctx.line_to(bx - 6, by + 88)
    ctx.line_to(bx + 13, by + 64); ctx.line_to(bx + 1, by + 64); ctx.close_path(); ctx.fill()
    ky = lerp(by + 14, by - 96, up); kx = bx + 62
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(18); setc(ctx, hexc('#c9ccd0'))
    ctx.move_to(bx, by - 40); ctx.line_to(kx, ky); ctx.stroke()
    setc(ctx, hexc('#b3261e')); circle(ctx, kx, ky, 22); ctx.fill()
    emit_ellipse(ctx, bx - 44, by - 84, 8, 8, (0.95, 0.2, 0.15, 0.95) if up > 0.5 else (0.3, 0.95, 0.4, 0.95))
    return kx, ky


def draw_tripod(ctx, x, y, d, on):
    """battery floodlight on a tripod; d = +1 shines right"""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()   # battery
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.15*d)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if on > 0.02:
        if e is not None:
            e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(-0.15*d)
            setc(e, (1, 0.98, 0.92, 0.95*on)); rrect(e, -82, -54, 164, 108, 8); e.fill(); e.restore()
    else:
        ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.15*d)
        setc(ctx, hexc('#55585c')); rrect(ctx, -82, -54, 164, 108, 8); ctx.fill(); ctx.restore()


def as_shadow(ctx, who, x, y, s, pose, alpha=0.82, extra=None):
    """a person drawn as one flat black silhouette on the gym wall"""
    ctx.save()
    ctx.rectangle(-900, GTOP - 100, 4400, FLOOR - GTOP + 100); ctx.clip()
    ctx.push_group()
    hands = draw_person(ctx, who, x, y, s, pose)
    if extra: extra(hands)
    g = ctx.pop_group()
    setc(ctx, (0.035, 0.03, 0.05, alpha)); ctx.mask(g)
    ctx.restore()
    return hands


def floor_strip(ctx, x0, y0, x1, s0, s1, alpha=0.6):
    """the part of a cast shadow that lies on the floor, feet -> wall"""
    ctx.save(); ctx.rectangle(-900, FLOOR, 4400, 1500); ctx.clip()
    setc(ctx, (0.035, 0.03, 0.05, alpha))
    ctx.move_to(x0 - 95*s0, y0); ctx.line_to(x0 + 95*s0, y0); ctx.line_to(x1 + 93*s1, FLOOR); ctx.line_to(x1 - 93*s1, FLOOR); ctx.close_path(); ctx.fill()
    ctx.restore()

def host_shadow(ctx, who, pose, a=1.0, x=None, y=None, sx=None):
    if a <= 0.01: return
    s = GIRL_S if who == 'girl' else KID_S
    y = y or FEET + (40 if who == 'girl' else 20)
    x = x or GX[who]; sx = sx or SHX[who]
    k = SH_S*s/KID_S
    floor_strip(ctx, x, y - 4, sx, s, k, 0.6*a)
    p = dict(pose); p['tremble'] = 0.0
    as_shadow(ctx, who, sx, FLOOR, k, p, 0.8*a)

def whistle_floor(ctx, x, y):
    setc(ctx, hexc('#c9ccd0')); ctx.set_line_width(6)
    ctx.move_to(x + 30, y); ctx.curve_to(x + 120, y - 30, x + 150, y + 40, x + 60, y + 36); ctx.stroke()
    setc(ctx, hexc('#b6bac0')); rrect(ctx, x - 30, y - 16, 70, 30, 9); ctx.fill(); circle(ctx, x - 16, y + 6, 20); ctx.fill()


def gym_light(ctx, t, extra=()):
    on = power(t)
    out = []
    for (x, y), d in zip(TRIPODS, (1, -1)):
        lx, ly = dev(ctx, x, y - 510)
        z = ctx.get_matrix().xx
        out.append((lx, ly, 0.27*on, LAMP, 1300*max(z, 0.7), 110*z))
    lx, ly = dev(ctx, 950, 900)
    out.append((lx, ly, 0.10*on, LAMP, 1500, 0))
    k = lerp(0.0, 0.25, on)
    return out + list(extra), (AMB[0] + k, AMB[1] + k*0.97, AMB[2] + k*0.93)


def ik(side, tx, ty):
    """arm angles for draw_person that put the hand at torso-space (tx, ty)"""
    sx, sy = side*112, -270
    dx, dy = (tx - sx)*side, ty - sy
    d = clamp(math.hypot(dx, dy), 20, 288)
    base = math.atan2(dx, dy)
    c1 = clamp((150**2 + d*d - 140**2)/(2*150*d), -1, 1)
    c2 = clamp((150**2 + 140**2 - d*d)/(2*150*140), -1, 1)
    a1 = base - math.acos(c1)
    return math.degrees(a1), math.degrees(math.pi - math.acos(c2))


CRX, CRY = 1000, GTOP - 330

def draw_truss(ctx):
    setc(ctx, hexc('#6b6f75')); ctx.rectangle(-900, GTOP - 210, 4400, 30); ctx.fill(); ctx.rectangle(-900, GTOP - 440, 4400, 30); ctx.fill()
    ctx.set_line_width(16)
    for x in range(-900, 3500, 230):
        ctx.move_to(x, GTOP - 195); ctx.line_to(x + 115, GTOP - 425); ctx.line_to(x + 230, GTOP - 195); ctx.stroke()
def ceiling_light(ctx, t, L, k=1.0):
    lx, ly = dev(ctx, CRX, CRY + 420)
    L.append((lx, ly, 0.75*k*power(t), LAMP, 800, 0))

