# ================= episode 19 «Третья тень» =================
T_SVISTOK = WT('01_narr', 'СВИСТОК.')
T_SVIST = WT('03_narr', 'СВИСТ,')
T_CLICK = WT('05_narr', 'ЩЕЛЧОК!')
T_TRI = WT('07_girl', 'ТРИ')
T_RUKE = WT('08_narr', 'РУКЕ')
T_PODN = WT('10_narr', 'ПОДНЯЛА')
T_POKAZ = WT('10_narr', 'ПОКАЗАЛА')

LIGHTER = (1.0, 0.62, 0.32)
GIRL_S, KID_S = 0.62, 0.72
AMB = (0.03, 0.03, 0.045)
LAMP = (1.0, 0.97, 0.9)


def S(name, d=0.2):
    if name == '12_final': return LEND('11_shadow') + 0.1
    return LT(name) - d


#CORRIDOR#

def whistle_real(ctx, px, py, L, sw, g=1.0, k=1.0):
    """self-lit silver whistle hanging on a cord from (px, py)"""
    e = EMIT['ctx']
    if e is None or g <= 0.01: return
    e.set_matrix(ctx.get_matrix())
    wx, wy = px + math.sin(sw)*L, py + math.cos(sw)*L
    e.set_line_width(4*k); setc(e, (0.85, 0.86, 0.9, 0.55*g))
    e.move_to(px - 12*k, py); e.line_to(wx, wy); e.line_to(px + 12*k, py); e.stroke()
    e.save(); e.translate(wx, wy); e.rotate(-sw); e.scale(k, k)
    setc(e, (0.8, 0.82, 0.86, 0.9*g)); rrect(e, -26, 0, 52, 30, 10); e.fill(); circle(e, -14, 32, 18); e.fill()
    setc(e, (1, 1, 1, 0.9*g)); rrect(e, -18, 5, 18, 6, 3); e.fill()
    e.restore()


# ---------- gym ----------
GTOP = -760          # ceiling line
BOX = (262, 1085)     # knife switch box on the wall (centre)
GX = dict(girl=600, vovan=850, gosha=1100)      # where the kids stand once the light is on
SHX = dict(girl=470, gosha=1130)                # their shadows on the wall
THIRD_X = 1720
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


def arm_third(t):
    return smooth((t - T_PODN)/(T_POKAZ + 0.4 - T_PODN))


def third_shadow(ctx, t, a=1.0, eyes=0.0, mouth=0.0):
    """Vovan's own lost shadow: stands apart, Palych's whistle dangling from its hand"""
    up = arm_third(t)
    pose = dict(la=(14, 6), ra=(lerp(52, 126, up), lerp(14, 48, up)), lean=0.02*math.sin(t*1.3))

    def ex(hands):
        hx, hy = hands[0] if False else hands[1]
        sw = 0.16*math.sin(t*2.3)
        L = lerp(150, 95, up)
        wx, wy = hx + math.sin(sw)*L, hy + math.cos(sw)*L
        setc(ctx, (0, 0, 0)); ctx.set_line_width(7)
        ctx.move_to(hx - 9, hy); ctx.line_to(wx, wy); ctx.line_to(hx + 9, hy); ctx.stroke()
        ctx.save(); ctx.translate(wx, wy); ctx.rotate(-sw); ctx.scale(1.35, 1.35)
        rrect(ctx, -30, 0, 62, 32, 8); ctx.fill(); circle(ctx, -14, 32, 22); ctx.fill()
        ctx.restore()
        if up > 0.6:   # pointing finger
            ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(hx, hy); ctx.line_to(hx - 4, hy - 62*smooth((up - 0.6)/0.4)); ctx.stroke()
    as_shadow(ctx, 'vovan', THIRD_X, FLOOR, SH_S, pose, 0.88*a, ex)
    if eyes > 0.01:
        hy = FLOOR + (-270 - 430)*SH_S
        for k in (-1, 1):
            emit_ellipse(ctx, THIRD_X + k*46*SH_S, hy + 5, 20, 13, (1, 1, 0.96, eyes))
        if mouth > 0.02:
            emit_ellipse(ctx, THIRD_X, hy + 74*SH_S, 32, 3 + 15*mouth, (1, 1, 0.96, 0.85*eyes))


def power(t):
    """floodlights: stutter on with the click, steady, then falter in the final"""
    u = t - (T_CLICK + 0.12)
    if u < 0: return 0.0
    if u < 0.5: return (0.35 if int(u*14) % 2 else 0.12) + 0.2*u
    p = smooth((u - 0.5)/0.35)*0.8 + 0.2
    f = t - (S('12_final') + 1.0)
    if f > 0:
        p *= 0.62 + 0.25*math.sin(t*31)*math.sin(t*11.3)
    return clamp(p)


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


def poses(t, who):
    m = mouth_env
    if who == 'girl':
        pt = smooth((t - LT('07_girl') - 0.3)/0.5)*(1 - smooth((t - S('12_final') - 0.2)/0.6))
        return dict(la=(25, 25), ra=(lerp(22, 112, pt), lerp(20, -4, pt)), look=(lerp(0, 1, pt), lerp(0, -0.6, pt)), brow=1.0, pale=0.15,
                    mouth=m('07_girl', t))
    if who == 'vovan':
        k = smooth((t - LT('09_vovan') + 0.3)/0.5)
        return dict(la=(18, 12), ra=(lerp(18, 40, k), lerp(12, 60, k)), look=(lerp(0, 1, smooth((t - T_TRI)/0.5)), -0.3), brow=1.0, pale=0.75,
                    mouth=m('09_vovan', t), tremble=t*0.03)
    rel = 1 - smooth((t - LT('07_girl'))/0.4)
    return dict(la=(20, 18), ra=(lerp(20, 60, rel), lerp(15, 60, rel)), look=(lerp(0.9, 0.2, rel), -0.3*(1 - rel)),
                brow=lerp(1.0, 0.1, rel), pale=0.1, mouth=m('06_gosha', t))


def lit_gym(ctx, t, eyes=0.0, mouth=0.0, sh=1.0, third=True, creature=0.0):
    draw_gym(ctx)
    draw_switch(ctx, 0.0)
    P = {w: poses(t, w) for w in GX}
    f = smooth((t - S('12_final') - 0.1)/0.7)
    if f > 0:   # they look up anyway
        for w in P:
            P[w]['look'] = (lerp(P[w]['look'][0], 0.25, f), lerp(P[w]['look'][1], -1.0, f))
    host_shadow(ctx, 'girl', P['girl'], sh)
    host_shadow(ctx, 'gosha', P['gosha'], sh)
    if third: third_shadow(ctx, t, 1.0, eyes, mouth)
    draw_person(ctx, 'girl', GX['girl'], FEET + 40, GIRL_S, P['girl'])
    draw_person(ctx, 'vovan', GX['vovan'], FEET + 10, KID_S, P['vovan'])
    draw_person(ctx, 'gosha', GX['gosha'], FEET + 20, KID_S, P['gosha'])
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, power(t))


# ---------- scenes ----------
def kids_at_door(ctx, t, look=(1, -0.3), gm=0.0):
    gx = 2650
    vx = gx - 240
    girl_x = vx + hand_off(KID_S, -1, (25, 5))[0] - hand_off(GIRL_S, 1, (25, 5))[0]
    draw_person(ctx, 'girl', girl_x, FEET + 40, GIRL_S, dict(la=(30, 20), ra=(25, 5), look=look, brow=1.0, pale=0.35, tremble=t*0.04))
    draw_person(ctx, 'vovan', vx, FEET + 10, KID_S, dict(la=(25, 5), ra=(40, 40), look=look, brow=1.0, pale=0.6))
    hands = draw_person(ctx, 'gosha', gx, FEET + 20, KID_S, dict(la=(30, 40), ra=(95, 30), look=look, brow=1.0, pale=0.5, mouth=gm))
    draw_lighter(ctx, hands[1][0], hands[1][1] - 20, t, 0.0)


def door_whistle(ctx, t, away=0.0):
    sw = 0.3*math.sin(t*2.4)*(1 - 0.5*away)
    whistle_real(ctx, GYM_X + lerp(190, 160, away), CFLOOR - lerp(860, 820, away), lerp(300, 190, away), sw, lerp(1, 0.4, away), lerp(1, 0.45, away))


def scene1(ctx, t):
    k = smooth((t - 3.2)/2.8)
    begin(ctx, zoom=lerp(0.95, 1.35, k) + 0.01*t, cx=lerp(2570, 2740, k), cy=lerp(960, 970, k), shake=1.0, t=t)
    draw_corridor(ctx)
    gym_doors(ctx, lerp(0.45, 1.0, smooth((t - 0.9)/2.2)), t=t)
    kids_at_door(ctx, t)
    door_whistle(ctx, t)
    lx, ly = dev(ctx, 2500, CFLOOR - 560)
    return [(lx, ly, 0.95, COLD, 900, 0)], AMB


def scene2(ctx, t):
    a = LT('02_gosha'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.85, 2.0, k), cx=2600, cy=FEET - 440, shake=1.0, t=t)
    draw_corridor(ctx)
    gym_doors(ctx, 1.0, t=t)
    kids_at_door(ctx, t, gm=mouth_env('02_gosha', t))
    lx, ly = dev(ctx, 2800, FEET - 700)
    return [(lx, ly, 1.05, COLD, 900, 0)], AMB


def scene3(ctx, t):
    a = LT('03_narr'); k = smooth((t - a)/4.6)
    aw = smooth((t - a - 0.9)/1.2)
    begin(ctx, zoom=lerp(1.5, 2.0, k), cx=GYM_X + lerp(40, 110, k), cy=CFLOOR - 480, shake=1.0 + 3*clamp(1 - abs(t - T_SVIST - 0.2)/0.4), t=t)
    draw_corridor(ctx)
    gym_doors(ctx, 1.0, t=t)
    door_whistle(ctx, t, aw)
    lx, ly = dev(ctx, GYM_X - 450, CFLOOR - 650)
    e = EMIT['ctx']
    if e is not None and t > T_SVIST - 0.05:
        e.set_matrix(ctx.get_matrix()); e.save(); e.rectangle(GYM_X + 2, CFLOOR - 858, 222, 858); e.clip(); e.set_line_width(5)
        q = clamp((t - T_SVIST)/1.6)
        for i in range(4):
            kk = clamp(q*1.5 - i*0.16)
            if 0 < kk < 1:
                setc(e, (0.9, 0.9, 1.0, 0.6*(1 - kk)))
                e.new_sub_path(); e.arc(GYM_X + 120, CFLOOR - 560, 20 + 340*kk, 0, 2*math.pi); e.stroke()
        e.restore()
    return [(lx, ly, 1.0, COLD, 900, 0)], AMB


def scene4(ctx, t):  # inside the dark gym by the door: the switch box with a red eye
    a = LT('04_vovan'); k = smooth((t - a)/3.5)
    p = smooth((t - WT('04_vovan', 'РУБИЛЬНИК') + 0.2)/0.35)
    begin(ctx, zoom=lerp(1.25, 1.35, k), cx=lerp(560, 520, k), cy=FEET - 560, shake=1.5, t=t)
    draw_gym(ctx)
    draw_switch(ctx, 1.0)
    draw_person(ctx, 'gosha', 840, FEET + 20, KID_S, dict(la=(25, 30), ra=(25, 20), look=(-1, -0.3), brow=1.0, pale=0.4))
    draw_person(ctx, 'vovan', 590, FEET + 40, KID_S, dict(la=(lerp(25, 112, p), lerp(30, 4, p)), ra=(30, 35), look=(lerp(0.8, -1, p), -0.4), brow=1.0, pale=0.6,
                                                         mouth=mouth_env('04_vovan', t)))
    lx, ly = dev(ctx, 480, 950)
    rx, ry = dev(ctx, BOX[0] - 44, BOX[1] - 84)
    return [(lx, ly, 0.95, COLD, 900, 0), (rx, ry, 0.35, (1, 0.25, 0.2), 200, 26)], AMB


def scene5(ctx, t):  # Gosha pulls the lever, the floodlights stutter on, camera pulls back
    a = S('05_narr')
    pull = smooth((t - (T_CLICK - 0.12))/0.2)
    reach = smooth((t - a - 0.2)/1.2)
    z = smooth((t - (T_CLICK + 0.5))/1.9)
    begin(ctx, zoom=lerp(1.45, 0.78, z), cx=lerp(440, 800, z), cy=lerp(980, 1060, z), shake=1.2 + 4*clamp(1 - abs(t - T_CLICK)/0.25), t=t)
    draw_gym(ctx)
    kx, ky = draw_switch(ctx, 1 - pull)
    # two-segment arm solved so the palm sits exactly on the knob
    gx, gy, s = 500, FLOOR + 190, KID_S
    tx, ty = (kx - gx)/s, (ky - gy)/s + 270
    tx, ty = lerp(-160, tx, reach), lerp(0, ty, reach)
    la = ik(-1, tx, ty)
    out = smooth((t - (T_CLICK + 0.9))/0.8)
    la = (lerp(la[0], 25, out), lerp(la[1], 20, out))
    on = power(t)
    gp = dict(la=la, ra=(25, 20), look=(lerp(-1, 0.6, out), -0.5), brow=1.0 - out, pale=0.3)
    host_shadow(ctx, 'gosha', gp, on, gx, gy, 440)
    host_shadow(ctx, 'girl', dict(la=(20, 20), ra=(20, 20)), on, 790, FEET + 40, 740)
    draw_person(ctx, 'vovan', 1010, FEET + 10, KID_S, dict(la=(20, 20), ra=(20, 20), look=(-0.6, -0.4), brow=0.8, pale=0.7))
    draw_person(ctx, 'girl', 790, FEET + 40, GIRL_S, dict(la=(20, 20), ra=(20, 20), look=(-1, -0.4), brow=0.8, pale=0.3))
    draw_person(ctx, 'gosha', gx, gy, s, gp)
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, on)
    lx, ly = dev(ctx, 480, 900)
    rx, ry = dev(ctx, BOX[0] - 44, BOX[1] - 84)
    ex = [(lx, ly, 0.95*(1 - on), COLD, 900, 0), (rx, ry, 0.35*(1 - pull), (1, 0.25, 0.2), 200, 26)]
    return gym_light(ctx, t, ex)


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


def scene6(ctx, t):  # bright gym, the three of them, relief
    a = LT('06_gosha'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.25, 1.35, k), cx=lerp(880, 900, k), cy=FEET - 400, shake=0.6, t=t)
    lit_gym(ctx, t)
    return gym_light(ctx, t)


def scene7(ctx, t):  # the girl points: three shadows
    a = S('07_girl'); k = smooth((t - (a + 0.7))/1.3)
    begin(ctx, zoom=lerp(1.3, 0.64, k), cx=lerp(720, 1110, k), cy=lerp(FEET - 400, 1060, k), shake=0.8, t=t)
    lit_gym(ctx, t)
    return gym_light(ctx, t)


def scene8(ctx, t):  # push in on the third one
    a = S('08_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.0, 1.3, k), cx=lerp(1560, 1790, k), cy=lerp(1020, 950, k), shake=0.8, t=t)
    lit_gym(ctx, t)
    return gym_light(ctx, t)


def scene9(ctx, t):  # Vovan recognises it
    a = LT('09_vovan'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.75, 1.9, k), cx=lerp(880, 890, k), cy=FEET - 460, shake=1.0, t=t)
    lit_gym(ctx, t)
    return gym_light(ctx, t)


def scene10(ctx, t):  # the arm goes up
    a = S('10_narr'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.0, 1.08, k), cx=THIRD_X - 20, cy=lerp(960, 760, k), shake=1.0, t=t)
    lit_gym(ctx, t, eyes=smooth((t - a - 0.3)/0.5))
    return gym_light(ctx, t)


def scene11(ctx, t):  # it whispers
    a = LT('11_shadow'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.5, 1.75, k), cx=THIRD_X + 10, cy=lerp(700, 690, k), shake=1.0, t=t)
    lit_gym(ctx, t, eyes=1.0, mouth=mouth_env('11_shadow', t))
    return gym_light(ctx, t)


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


def scene12(ctx, t):  # final: they look up; on the trusses, above the floodlights, it opens its eyes
    a = S('12_final')
    k = smooth((t - a - 0.5)/1.4)
    z2 = smooth((t - a - 1.9)/2.0)
    begin(ctx, zoom=lerp(lerp(1.25, 1.05, k), 1.5, z2), cx=lerp(870, CRX, k), cy=lerp(lerp(FEET - 420, CRY + 120, k), CRY + 215, z2), shake=1.0 + 6*clamp(1 - abs(t - a - 2.0)/0.4), t=t)
    lit_gym(ctx, t, eyes=1.0)
    draw_truss(ctx)
    draw_creature(ctx, t, a)
    L, amb = gym_light(ctx, t)
    lx, ly = dev(ctx, CRX, CRY + 420)
    L.append((lx, ly, 0.75*k*power(t), LAMP, 800, 0))
    return L, amb


NAMES = ['01_narr', '02_gosha', '03_narr', '04_vovan', '05_narr', '06_gosha', '07_girl', '08_narr', '09_vovan', '10_narr', '11_shadow']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11]
SCENES = []
for i, fn in enumerate(FNS):
    a = 0.0 if i == 0 else S(NAMES[i])
    b = S(NAMES[i + 1]) if i + 1 < len(NAMES) else S('12_final')
    SCENES.append((a, b, fn))
END = S('12_final') + 4.0
SCENES.append((S('12_final'), END, scene12))
DUR = END + 3.0
EP, EPNAME = 19, 'ТРЕТЬЯ ТЕНЬ'
