# ================= episode 20 «Не смотри вверх» =================
T_OFF = WT('07_narr', 'ЩЕЛЧОК.') + 0.1
T_JUMP = WT('07_narr', 'СПРЫГНУЛО')
T_ON = WT('09_narr', 'ПРОЖЕКТОРЫ')
T_HANDS = WT('12_girl', 'ВОСЬМИ')

GIRL_S, KID_S = 0.62, 0.72
AMB = (0.03, 0.03, 0.045)
LAMP = (1.0, 0.97, 0.9)


def S(name, d=0.2):
    if name == '13_final': return LEND('12_girl') + 0.1
    return LT(name) - d


# ---------- gym ----------
GTOP = -760          # ceiling line
BOX = (262, 1085)     # knife switch box on the wall (centre)
GX = dict(girl=850, vovan=1085, gosha=1330)     # frozen under the creature
SHX = dict(girl=720, gosha=1410)                # their shadows on the wall
GX2 = dict(girl=1180, gosha=1420)               # after the blackout
SHX2 = dict(girl=1300, gosha=1600)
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



def power(t):
    """floodlights: steady with small dips -> off at the click -> stutter back on"""
    if t < T_OFF:
        dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.72)
        return 1.0 - 0.9*dip
    u = t - T_ON
    if u < 0: return 0.0
    if u < 0.5: return (0.40 if int(u*14) % 2 else 0.14) + 0.2*u
    return smooth((u - 0.5)/0.35)*0.75 + 0.25


def third_shadow(ctx, t, a=1.0, eyes=0.0, mouth=0.0):
    """Vovan's own lost shadow with Palych's whistle dangling from its hand"""
    k = smooth((t - S('05_shadow'))/0.8)
    pose = dict(la=(lerp(14, 38, k), lerp(6, 60, k)), ra=(30, 14), lean=0.02*math.sin(t*1.3))

    def ex(hands):
        hx, hy = hands[1]
        sw = 0.16*math.sin(t*2.3); L = 130
        wx, wy = hx + math.sin(sw)*L, hy + math.cos(sw)*L
        setc(ctx, (0, 0, 0)); ctx.set_line_width(7)
        ctx.move_to(hx - 9, hy); ctx.line_to(wx, wy); ctx.line_to(hx + 9, hy); ctx.stroke()
        ctx.save(); ctx.translate(wx, wy); ctx.rotate(-sw); ctx.scale(1.35, 1.35)
        rrect(ctx, -30, 0, 62, 32, 8); ctx.fill(); circle(ctx, -14, 32, 22); ctx.fill()
        ctx.restore()
    as_shadow(ctx, 'vovan', THIRD_X, FLOOR, SH_S, pose, 0.88*a, ex)
    if eyes > 0.01:
        hy = FLOOR + (-270 - 430)*SH_S
        for k in (-1, 1):
            emit_ellipse(ctx, THIRD_X + k*46*SH_S, hy + 5, 20, 13, (1, 1, 0.96, eyes))
        if mouth > 0.02:
            emit_ellipse(ctx, THIRD_X, hy + 74*SH_S, 32, 3 + 15*mouth, (1, 1, 0.96, 0.85*eyes))


def grip(ctx, t, a):
    """the creature's long shadow-arms reach down the wall and hold the kids' shadows by the shoulders"""
    if a <= 0.01: return
    ctx.save(); ctx.rectangle(-900, GTOP, 4400, FLOOR - GTOP); ctx.clip()
    setc(ctx, (0.035, 0.03, 0.05, 0.86)); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.push_group(); setc(ctx, (0, 0, 0))
    for who, s0 in (('girl', GIRL_S), ('gosha', KID_S)):
        k = SH_S*s0/KID_S; x = SHX[who]; ys = FLOOR - 490*k       # shoulder line of the cast shadow
        for side in (-1, 1):
            hx, hy = x + side*150*k, ys
            top = (x + side*60, GTOP)
            elb = (x + side*(290 + 8*math.sin(t*2 + side)), lerp(GTOP, hy, 0.52))
            def part(p, q, u): return lerp(p[0], q[0], u), lerp(p[1], q[1], u)
            u1 = clamp(a*2); u2 = clamp(a*2 - 1)
            ctx.set_line_width(30); ctx.move_to(*top); ctx.line_to(*part(top, elb, u1))
            if u2 > 0: ctx.line_to(*part(elb, (hx, hy), u2))
            ctx.stroke()
            if u2 >= 1:
                ctx.set_line_width(13)
                for j in (-1, 0, 1):
                    ctx.move_to(hx, hy); ctx.line_to(hx - side*30, hy - 34 + j*38); ctx.line_to(hx - side*66, hy - 8 + j*38); ctx.stroke()
    g = ctx.pop_group(); setc(ctx, (0.035, 0.03, 0.05, 0.86)); ctx.mask(g); ctx.restore()


def whistle_floor(ctx, x, y):
    setc(ctx, hexc('#c9ccd0')); ctx.set_line_width(6)
    ctx.move_to(x + 30, y); ctx.curve_to(x + 120, y - 30, x + 150, y + 40, x + 60, y + 36); ctx.stroke()
    setc(ctx, hexc('#b6bac0')); rrect(ctx, x - 30, y - 16, 70, 30, 9); ctx.fill(); circle(ctx, x - 16, y + 6, 20); ctx.fill()


def lit_gym(ctx, t, eyes=0.0, mouth=0.0, vov=None, g=1.0):
    """first half: the girl and Gosha are frozen staring up, Vovan is free"""
    draw_gym(ctx)
    draw_switch(ctx, 0.0)
    sh = 1.0
    # frozen: no breathing, only a faint shiver
    P = dict(girl=dict(la=(16, 10), ra=(16, 10), look=(0.15, -1), brow=1.0, pale=0.35, tremble=t*0.05, mouth=mouth_env('02_girl', t)),
             gosha=dict(la=(14, 8), ra=(14, 8), look=(-0.25, -1), brow=1.0, pale=0.3, tremble=t*0.05, mouth=mouth_env('03_gosha', t)))
    for w in P:
        q = dict(P[w]); q['tremble'] = 0.0
        host_shadow(ctx, w, q, sh)
    grip(ctx, t, g)
    third_shadow(ctx, t, 1.0, eyes, mouth)
    draw_person(ctx, 'girl', GX['girl'], FEET + 40, GIRL_S, P['girl'])
    vp = dict(la=(18, 12), ra=(18, 12), look=(0, 0), brow=1.0, pale=0.75, mouth=mouth_env('06_vovan', t)); vx, vy, flip = GX['vovan'], FEET + 10, 1
    if vov: vx, vy, flip, e = vov; vp.update(e)
    draw_person(ctx, 'gosha', GX['gosha'], FEET + 20, KID_S, P['gosha'])
    ctx.save()
    if flip < 0: ctx.translate(2*vx, 0); ctx.scale(-1, 1)
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    ctx.restore()
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, power(t))


VSX = 900          # where Vovan's "new" shadow falls on the wall
VX, VY = 520, FLOOR + 190

def spider_shadow(ctx, t, u, eyes=0.0, grin=0.0, a=1.0):
    """looks like Vovan's shadow - until six more arms unfold from behind it (u 0..1)"""
    if a <= 0.01: return
    floor_strip(ctx, VX, VY - 4, VSX, KID_S, SH_S, 0.6*a)
    def more(_):
        if u <= 0.01: return
        setc(ctx, (0, 0, 0)); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            for i, (a1, a2) in enumerate(((158, -50), (118, -62), (80, -58))):
                q = smooth(clamp(u*1.5 - i*0.22))
                if q <= 0.01: continue
                w = math.sin(t*(2.2 + i*0.5) + i*1.7 + side)*4*q
                r1 = math.radians(lerp(20, a1, q) + w); r2 = r1 + math.radians(lerp(150, a2, q))
                x0, y0 = VSX + side*80, FLOOR + (-530 + i*70)*SH_S
                l1, l2 = lerp(60, 235, q), lerp(40, 225, q)
                ex, ey = x0 + side*math.sin(r1)*l1, y0 + math.cos(r1)*l1
                hx, hy = ex + side*math.sin(r2)*l2, ey + math.cos(r2)*l2
                ctx.set_line_width(38); ctx.move_to(x0, y0); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
                ctx.set_line_width(13)
                for f in (-0.5, 0, 0.5):
                    ctx.move_to(hx, hy); ctx.line_to(hx + side*math.sin(r2 + f)*58*q, hy + math.cos(r2 + f)*58*q); ctx.stroke()
    as_shadow(ctx, 'vovan', VSX, FLOOR, SH_S, dict(la=(14, 8), ra=(14, 8)), 0.88*a, more)
    if eyes > 0.01:
        hy = FLOOR - 700*SH_S
        for k in (-1, 1): emit_ellipse(ctx, VSX + k*46, hy + 4, 21, 21*eyes, (1, 1, 0.96, 1))
        e = EMIT['ctx']
        if grin > 0.01 and e is not None:
            e.set_matrix(ctx.get_matrix()); w = 92*grin; y = hy + 58
            e.save()
            e.move_to(VSX - w, y - 22); e.curve_to(VSX - w*0.5, y + 14, VSX + w*0.5, y + 14, VSX + w, y - 22)
            e.curve_to(VSX + w*0.55, y + 52, VSX - w*0.55, y + 52, VSX - w, y - 22); e.close_path(); e.clip()
            setc(e, (0.95, 0.93, 0.84, 1)); e.rectangle(VSX - 100, y - 40, 200, 110); e.fill()
            setc(e, (0.02, 0.015, 0.02, 1)); e.set_line_width(5); n = 16
            for i in range(n + 1):
                x0 = VSX - w + 2*w*i/n; yy = y + 18*(1 - ((x0 - VSX)/w)**2)
                e.line_to(x0, yy + (13 if i % 2 else -9))
            e.stroke(); e.restore()


def after_gym(ctx, t, u=0.0, eyes=0.0, grin=0.0, up=0.0):
    """second half: the kids are free, Vovan stands by the switch, no third shadow, whistle on the floor"""
    on = power(t)
    draw_gym(ctx)
    draw_switch(ctx, up)
    warn = smooth((t - S('10_gosha') - 0.2)/0.5)
    # Vovan: hand on the lever -> relaxes -> turns to look at the wall
    tx, ty = (BOX[0] + 62 - VX)/KID_S, (BOX[1] + lerp(14, -96, up) - VY)/KID_S + 270
    la = ik(-1, tx, ty); rel = smooth((t - S('10_gosha') + 0.6)/0.5)
    la = (lerp(la[0], 22, rel), lerp(la[1], 18, rel))
    seen = smooth((t - S('11_vovan') - 0.1)/0.4); hope = smooth((t - LT('11_vovan'))/0.4); dread = smooth((t - T_HANDS)/0.4)
    vlook = (lerp(lerp(-0.6, 1, warn), 1, seen), lerp(-0.2, lerp(0, -0.9, seen), warn))
    vp = dict(la=la, ra=(20, 16), look=vlook, brow=lerp(lerp(0.8, 0.3, hope), 1.0, dread), pale=lerp(0.75, 0.6, hope), mouth=mouth_env('11_vovan', t))
    if dread > 0.2: vp['tremble'] = t*0.05; vp['mouth'] = 0.5*dread
    pt = warn*(1 - smooth((t - S('12_girl'))/0.5))
    gp = dict(la=(lerp(20, 88, pt), lerp(16, 4, pt)), ra=(22, 18), look=(-1, lerp(-0.2, -0.4, warn)), brow=1.0, pale=0.35, mouth=mouth_env('10_gosha', t))
    ip = dict(la=(26, 60), ra=(26, 60), look=(-1, -0.4), brow=1.0, pale=0.4, mouth=max(mouth_env('08_girl', t), mouth_env('12_girl', t)))
    for w, p in (('girl', ip), ('gosha', dict(gp, la=(20, 16)))): host_shadow(ctx, w, p, on, GX2[w], None, SHX2[w])
    spider_shadow(ctx, t, u, eyes, grin, on)
    whistle_floor(ctx, 1640, FEET - 110)
    draw_person(ctx, 'vovan', VX, VY, KID_S, vp)
    draw_person(ctx, 'gosha', GX2['gosha'], FEET + 10, KID_S, gp)
    draw_person(ctx, 'girl', GX2['girl'], FEET + 40, GIRL_S, ip)
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, on)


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


def draw_creature(ctx, t, a0):
    """the thing on the ceiling: human-sized, hanging upside down by long jointed limbs"""
    br = math.sin(t*2.6)*6
    ctx.save(); ctx.translate(CRX, CRY + 40)
    setc(ctx, (0.015, 0.012, 0.02)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    tw = 8*math.sin(t*9)*clamp((t - a0 - 2.2)/0.5)
    for side in (-1, 1):
        for (ex, ey, hx, hy, w) in ((190, -150, 330, -85, 34), (260, -60, 440, 130, 36), (230, 60, 400, 135, 36), (150, 150, 285, 130, 32)):
            ctx.set_line_width(w)
            ctx.move_to(side*60, 10 + br); ctx.line_to(side*ex, ey + tw*side); ctx.line_to(side*hx, hy); ctx.stroke()
            ctx.set_line_width(12)
            for f in (-18, 0, 18):
                ctx.move_to(side*hx, hy); ctx.line_to(side*(hx + 22) + f, hy + 34); ctx.stroke()
    ellipse(ctx, 0, 0 + br, 125, 160); ctx.fill()
    ctx.set_line_width(56); ctx.move_to(0, 110 + br); ctx.line_to(0, 220 + br); ctx.stroke()
    circle(ctx, 0, 285 + br, 108); ctx.fill()
    ctx.restore()
    op = smooth((t - a0 - 1.9)/0.18)
    if op > 0.01:
        for k in (-1, 1):
            emit_ellipse(ctx, CRX + k*40, CRY + 312 + br, 15, 15*op, (1, 1, 0.96, 1))
        g = smooth((t - a0 - 2.5)/0.4)
        e = EMIT['ctx']
        if g > 0.01 and e is not None:   # the too-wide grin: a crescent of needle teeth
            e.set_matrix(ctx.get_matrix()); w = 88*g; y = CRY + 352 + br
            def cres():
                e.move_to(CRX - w, y - 22); e.curve_to(CRX - w*0.5, y + 14, CRX + w*0.5, y + 14, CRX + w, y - 22)
                e.curve_to(CRX + w*0.55, y + 52, CRX - w*0.55, y + 52, CRX - w, y - 22); e.close_path()
            e.save(); cres(); e.clip()
            setc(e, (0.95, 0.93, 0.84, 1)); e.rectangle(CRX - 100, y - 40, 200, 110); e.fill()
            setc(e, (0.02, 0.015, 0.02, 1)); e.set_line_width(5); n = 16
            for i in range(n + 1):
                x0 = CRX - w + 2*w*i/n; yy = y + 18*(1 - ((x0 - CRX)/w)**2)
                e.line_to(x0, yy + (13 if i % 2 else -9))
            e.stroke(); e.restore()


# ---------- scenes ----------
def ceiling_light(ctx, t, L, k=1.0):
    lx, ly = dev(ctx, CRX, CRY + 420)
    L.append((lx, ly, 0.75*k*power(t), LAMP, 800, 0))


def scene1(ctx, t):  # their faces, then up: it is looking back
    k = smooth((t - 2.35)/1.0); z2 = smooth((t - 3.3)/1.5)
    begin(ctx, zoom=lerp(lerp(1.15, 1.0, k), 1.55, z2), cx=lerp(1090, CRX, k), cy=lerp(lerp(FEET - 400, CRY + 130, k), CRY + 225, z2),
          shake=1.0 + 5*clamp(1 - abs(t - WT('01_narr', 'ПОСМОТРЕЛО'))/0.4), t=t)
    lit_gym(ctx, t, eyes=1.0, g=0.0, vov=(GX['vovan'], FEET + 10, 1, dict(look=(0, -1))))
    draw_truss(ctx); draw_creature(ctx, t, -10)
    L, amb = gym_light(ctx, t); ceiling_light(ctx, t, L, k)
    return L, amb


def scene2(ctx, t):  # the girl cannot look away
    a = S('02_girl'); k = smooth((t - a)/3)
    begin(ctx, zoom=lerp(1.75, 2.1, k), cx=GX['girl'] - 75, cy=lerp(FEET - 370, FEET - 350, k), shake=1.2, t=t)
    lit_gym(ctx, t, g=smooth((t - a - 0.6)/1.6))
    return gym_light(ctx, t)


def scene3(ctx, t):  # neither can Gosha
    a = S('03_gosha'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=GX['gosha'], cy=FEET - 440, shake=1.2, t=t)
    lit_gym(ctx, t)
    return gym_light(ctx, t)


def scene4(ctx, t):  # wide: black arms hold two shadows; only Vovan moves, and he has none
    a = S('04_narr'); k = smooth((t - a)/4.2)
    begin(ctx, zoom=lerp(0.74, 0.86, k), cx=1120, cy=lerp(900, 980, k), shake=0.8, t=t)
    w = math.sin((t - a)*5.5)
    tn = smooth((t - a - 1.9)/0.4)
    v = (GX['vovan'], FEET + 55, 1, dict(la=(lerp(40 + 10*w, 20, tn), lerp(75 + 18*w, 14, tn)), ra=(lerp(45 - 10*w, 20, tn), lerp(80 - 18*w, 14, tn)),
                                        look=(lerp(math.sin((t - a)*2.6), 0.2, tn), lerp(0, 1, tn)), lean=0.04*w*(1 - tn)))
    lit_gym(ctx, t, vov=v)
    return gym_light(ctx, t)


def scene5(ctx, t):  # his lost shadow whispers the way out
    a = LT('05_shadow'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.35, 1.7, k), cx=THIRD_X + 5, cy=lerp(820, 730, k), shake=1.0, t=t)
    lit_gym(ctx, t, eyes=smooth((t - a + 0.1)/0.4), mouth=mouth_env('05_shadow', t))
    return gym_light(ctx, t)


def scene6(ctx, t):  # Vovan decides and runs for the switch
    a = S('06_vovan'); T = WT('06_vovan', 'ДЕРЖИТЕСЬ!')
    r = clamp(t - T); k = smooth((t - a)/2.4)
    x = GX['vovan'] - 430*r*r
    begin(ctx, zoom=lerp(1.6, 1.75, k), cx=GX['vovan'] - 5 - 300*r*r, cy=FEET - 400, shake=1.2, t=t)
    e = dict(look=(lerp(1, -0.4, smooth((t - a - 1.2)/0.4)), -0.5), la=(28, 60), ra=(28, 60))
    if t > T - 0.1: e = dict(look=(0.8, 0), run=(t - T)*13, la=(40*math.sin((t - T)*13), 60), ra=(-40*math.sin((t - T)*13), 60))
    lit_gym(ctx, t, vov=(x, FEET + 60, -1 if t > T - 0.1 else 1, e))
    return gym_light(ctx, t)


def scene7(ctx, t):  # lever up, darkness; something drops from the ceiling
    a = S('07_narr', 0.85)
    flip = smooth((t - (T_OFF - 0.1))/0.18); reach = smooth((t - a)/0.6)
    z = smooth((t - T_OFF - 2.0)/1.2)
    begin(ctx, zoom=lerp(1.5, 0.8, z), cx=lerp(440, 900, z), cy=lerp(980, 800, z),
          shake=1.0 + 5*clamp(1 - abs(t - T_OFF)/0.25) + 14*clamp(1 - abs(t - T_JUMP - 0.45)/0.3), t=t)
    draw_gym(ctx)
    on = power(t)
    kx, ky = draw_switch(ctx, flip)
    for w in ('girl', 'gosha'): host_shadow(ctx, w, dict(la=(16, 10), ra=(16, 10)), on)
    if on > 0.1: grip(ctx, t, 1.0); third_shadow(ctx, t, 1.0)
    tx, ty = (kx - VX)/KID_S, (ky - VY)/KID_S + 270
    la = ik(-1, lerp(-160, tx, reach), lerp(0, ty, reach))
    fr = smooth((t - T_OFF - 0.4)/0.5)
    for w, y, s, lk in (('girl', FEET + 40, GIRL_S, 0.15), ('gosha', FEET + 20, KID_S, -0.25)):
        draw_person(ctx, w, GX[w], y, s, dict(la=(lerp(16, 30, fr), lerp(10, 50, fr)), ra=(lerp(16, 30, fr), lerp(10, 50, fr)),
                                             look=(lerp(lk, 0.6, fr), lerp(-1, 0.1, fr)), brow=1.0, pale=0.35))
    draw_person(ctx, 'vovan', VX, VY, KID_S, dict(la=la, ra=(25, 20), look=(lerp(-1, 1, fr), lerp(-0.5, -0.2, fr)), brow=1.0, pale=0.75))
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, on)
    # two white eyes fall from the ceiling to the floor, then go out
    f = (t - T_JUMP)/0.45
    ex = 1120
    if t > T_OFF + 2.3 and f < 1.9:
        y = lerp(180, FLOOR - 120, clamp(f)**2); vis = smooth((t - T_OFF - 2.3)/0.4)*(1 - smooth((f - 1.5)/0.35))
        for k in (-1, 1): emit_ellipse(ctx, ex + k*44, y, 25, 25*vis + 0.1, (1, 1, 0.96, vis))
    lx, ly = dev(ctx, lerp(560, 900, z), lerp(950, 1150, z))
    ck = smooth((t - T_OFF - 0.35)/0.7)
    return gym_light(ctx, t, [(lx, ly, 0.95*ck, COLD, 900, 0)])


def scene8(ctx, t):  # free again, in the dark
    a = S('08_girl'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=1290, cy=FEET - 400, shake=2.0, t=t)
    after_gym(ctx, t, up=1.0)
    lx, ly = dev(ctx, 1200, 1050)
    return gym_light(ctx, t, [(lx, ly, 1.05, COLD, 900, 0)])


def scene9(ctx, t):  # light comes back, the ceiling is empty
    a = S('09_narr'); k = smooth((t - WT('09_narr', 'НА') + 0.45)/0.9)
    begin(ctx, zoom=lerp(0.78, 1.0, k), cx=lerp(960, CRX, k), cy=lerp(1000, CRY + 150, k), shake=1.5, t=t)
    after_gym(ctx, t, up=1 - smooth((t - T_ON + 0.1)/0.15))
    draw_truss(ctx)
    lx, ly = dev(ctx, 900, 1100)
    L, amb = gym_light(ctx, t, [(lx, ly, 0.9*(1 - power(t)), COLD, 900, 0)]); ceiling_light(ctx, t, L, k)
    return L, amb


def scene10(ctx, t):  # Gosha sees it first
    a = S('10_gosha'); k = smooth((t - a - 1.5)/1.3)
    begin(ctx, zoom=lerp(1.6, 0.92, k), cx=lerp(1370, 940, k), cy=lerp(FEET - 430, FEET - 560, k), shake=1.0, t=t)
    after_gym(ctx, t)
    return gym_light(ctx, t)


def scene11(ctx, t):  # hope
    a = S('11_vovan'); k = smooth((t - a)/2.4)
    begin(ctx, zoom=lerp(1.25, 1.35, k), cx=lerp(690, 700, k), cy=lerp(1030, 1020, k), shake=0.8, t=t)
    after_gym(ctx, t)
    return gym_light(ctx, t)


def unfold(t): return smooth((t - T_HANDS)/1.3)


def scene12(ctx, t):  # the girl, then across to the wall where the arms unfold
    a = S('12_girl'); k = smooth((t - WT('12_girl', 'У') + 0.1)/0.9)
    begin(ctx, zoom=lerp(1.75, 0.98, k), cx=lerp(GX2['girl'] - 5, 800, k), cy=lerp(FEET - 360, 1000, k), shake=1.0, t=t)
    after_gym(ctx, t, u=unfold(t))
    return gym_light(ctx, t)


def scene13(ctx, t):  # final: the thing from the ceiling is wearing his shadow's place
    a = S('13_final'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(0.98, 1.2, k), cx=lerp(800, 850, k), cy=lerp(1000, 890, k), shake=1.0 + 6*clamp(1 - abs(t - a - 1.1)/0.4), t=t)
    after_gym(ctx, t, u=unfold(t), eyes=smooth((t - a - 1.0)/0.15), grin=smooth((t - a - 1.6)/0.4))
    return gym_light(ctx, t)


NAMES = ['01_narr', '02_girl', '03_gosha', '04_narr', '05_shadow', '06_vovan', '07_narr', '08_girl', '09_narr', '10_gosha', '11_vovan', '12_girl', '13_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
END = S('13_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i], 0.85 if NAMES[i] == '07_narr' else 0.2)
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 20, 'НЕ СМОТРИ ВВЕРХ'


