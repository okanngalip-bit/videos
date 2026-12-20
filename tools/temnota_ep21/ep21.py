# ================= episode 21 «Восемь рук» =================
T_CLIMB = WT('03_narr', 'ПОПОЛЗЛА')
T_LIFT = WT('03_narr', 'ОТОРВАЛИСЬ') - 0.15
T_RUN = WT('05_narr', 'БРОСИЛСЯ') - 0.1
T_GRAB = WT('05_narr', 'ЛЕГЛА')
T_BLOW = WT('09_narr', 'СВИСТ!') + 0.45
T_OPEN = WT('09_narr', 'РАЗЖАЛИСЬ.') + 0.35
T_FALL = WT('09_narr', 'РУХНУЛ') - 0.42
T_LAND = T_FALL + 0.55
LAST = '12_palych'


def S(name, d=0.2):
    if name == '13_final': return LEND(LAST) + 0.1
    return LT(name) - d


def power(t):
    """floodlights: small dips; they sag when Gosha fights the lever and when the body walks in"""
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    p = 1.0 - 0.8*dip
    if t > S('06_gosha') and t < S('07_narr'): p -= 0.22*max(0, math.sin(t*23))*smooth((t - S('06_gosha'))/0.4)
    if t > S(LAST): p -= 0.3*smooth((t - S(LAST))/3) + (0.18 if int(t*9) % 5 == 0 else 0)
    return p


VSX0 = 900
RISE = 700


def rise_v(t): return smooth((t - T_LIFT)/2.6)
def rise_s(t): return 0.22*smooth((t - T_CLIMB)/1.3) + 0.78*rise_v(t)


def vovan_xy(t):
    r = rise_v(t)
    x, y = lerp(520, 700, r), lerp(FLOOR + 190, FLOOR + 190 - RISE, r) + 9*math.sin(t*2.3)*r
    return x, y


def spider(ctx, t, eyes=1.0, grin=0.0):
    """the eight-armed shadow on the wall, standing where Vovan's own shadow should be"""
    flee = clamp((t - T_OPEN)/0.75)
    if flee >= 1: return
    blast = clamp((t - T_BLOW)/0.15)*(1 - flee)
    X = VSX0 + 16*math.sin(t*61)*blast
    F = FLOOR - RISE*rise_s(t) - 2300*flee**2
    r = rise_v(t)
    vx, vy = vovan_xy(t)
    if flee <= 0.01:
        if rise_s(t) < 0.02:
            floor_strip(ctx, 520, FLOOR + 186, X, KID_S, SH_S, 0.6)
        else:      # the soles stay glued to the shadow: two black strands from his feet to its feet
            k = 1 - smooth(rise_s(t)/0.2)
            if k > 0.01: floor_strip(ctx, 520, FLOOR + 186, X, KID_S, SH_S, 0.6*k)
            setc(ctx, (0.035, 0.03, 0.05, 0.85*(1 - k))); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for dx in (-1, 1):
                ctx.set_line_width(40)
                ax, ay, bx, by = vx + dx*40, vy - 14, X + dx*54, F - 20
                ctx.move_to(ax, ay); ctx.curve_to(ax + 30, ay + 120, bx - 30, by + 130, bx, by); ctx.stroke()

    def more(_):
        setc(ctx, (0, 0, 0)); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            for i, (a1, a2) in enumerate(((158, -50), (118, -62), (80, -58))):
                if side == -1 and i == 2 and T_GRAB - 0.6 < t < T_OPEN: continue      # this one is on the lever
                w = math.sin(t*(2.2 + i*0.5) + i*1.7 + side)*(4 + 5*r) + 26*math.sin(t*37 + i*2 + side)*blast
                r1 = math.radians(a1 + w); r2 = r1 + math.radians(a2 + 60*blast)
                x0, y0 = X + side*80, F + (-530 + i*70)*SH_S
                ex, ey = x0 + side*math.sin(r1)*235, y0 + math.cos(r1)*235
                hx, hy = ex + side*math.sin(r2)*225, ey + math.cos(r2)*225
                ctx.set_line_width(38); ctx.move_to(x0, y0); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
                ctx.set_line_width(13)
                for f in (-0.5, 0, 0.5):
                    ctx.move_to(hx, hy); ctx.line_to(hx + side*math.sin(r2 + f)*58, hy + math.cos(r2 + f)*58); ctx.stroke()
        if T_GRAB - 0.6 < t < T_OPEN:      # the long arm that comes down the wall onto the lever
            q = smooth((t - T_GRAB + 0.6)/0.65)
            p0 = (X - 80, F - 390*SH_S); p1 = (430 + 10*math.sin(t*2), 640); p2 = (BOX[0] + 66, BOX[1] + 6)
            u1, u2 = clamp(q*2), clamp(q*2 - 1)
            m = (lerp(p0[0], p1[0], u1), lerp(p0[1], p1[1], u1))
            ctx.set_line_width(38); ctx.move_to(*p0); ctx.line_to(*m)
            if u2 > 0:
                h = (lerp(p1[0], p2[0], u2), lerp(p1[1], p2[1], u2)); ctx.line_to(*h)
            ctx.stroke()
            if u2 > 0.95:
                ctx.set_line_width(14)
                for j in (-1, 0, 1):
                    ctx.move_to(p2[0], p2[1] - 18); ctx.line_to(p2[0] - 30, p2[1] - 2 + j*20); ctx.line_to(p2[0] - 46, p2[1] + 22 + j*18); ctx.stroke()
    up = 60*r
    as_shadow(ctx, 'vovan', X, F, SH_S, dict(la=(14 + up, 8), ra=(14 + up, 8)), 0.88, more)
    ev = eyes*(1 - smooth((t - T_BLOW)/0.12)) if t > T_BLOW - 0.05 else eyes
    if ev > 0.01:
        hy = F - 700*SH_S
        for k in (-1, 1): emit_ellipse(ctx, X + k*46, hy + 4, 21, 21*ev, (1, 1, 0.96, 1))
        e = EMIT['ctx']
        if grin > 0.01 and e is not None:
            e.set_matrix(ctx.get_matrix()); w = 92*grin; y = hy + 58
            e.save()
            e.move_to(X - w, y - 22); e.curve_to(X - w*0.5, y + 14, X + w*0.5, y + 14, X + w, y - 22)
            e.curve_to(X + w*0.55, y + 52, X - w*0.55, y + 52, X - w, y - 22); e.close_path(); e.clip()
            setc(e, (0.95, 0.93, 0.84, 1)); e.rectangle(X - 100, y - 40, 200, 110); e.fill()
            setc(e, (0.02, 0.015, 0.02, 1)); e.set_line_width(5); n = 16
            for i in range(n + 1):
                x0 = X - w + 2*w*i/n; yy = y + 18*(1 - ((x0 - X)/w)**2)
                e.line_to(x0, yy + (13 if i % 2 else -9))
            e.stroke(); e.restore()


def front_arm(ctx, who, x, y, s, ang, pale=0.4):
    """redraw the right arm over the head (hand at the mouth)"""
    ch = CHARS[who]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -270)
    a1 = math.radians(ang[0]); a2 = a1 + math.radians(ang[1])
    ex, ey = 112 + math.sin(a1)*150, -270 + math.cos(a1)*150
    hx, hy = ex + math.sin(a2)*140, ey + math.cos(a2)*140
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, ch['jacket']); ctx.set_line_width(64); ctx.move_to(112, -270); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
    setc(ctx, mix(SKIN, SKIN_PALE, pale)); circle(ctx, hx, hy, 32); ctx.fill()
    ctx.restore()


def whistle_hand(ctx, x, y, k=1.0, cord=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    if cord:
        setc(ctx, hexc('#e4e6ea')); ctx.set_line_width(6)
        ctx.move_to(22, 4); ctx.curve_to(60, 60, 30, 130, 44, 150); ctx.curve_to(60, 120, 50, 60, 22, 4); ctx.stroke()
    setc(ctx, hexc('#c3c7cd')); rrect(ctx, -44, -14, 62, 26, 8); ctx.fill(); circle(ctx, 12, 6, 22); ctx.fill()
    setc(ctx, hexc('#3a3d42')); rrect(ctx, -14, -14, 16, 9, 2); ctx.fill()
    ctx.restore()


GOSHA_SW = (500, FLOOR + 210)      # at the switch
G0 = 1420                          # where he starts
GIRL0, GIRLW = 1180, 1480
KX, KY = BOX[0] + 62, BOX[1] + 14


def gosha_first(t):
    """(x, y, flip, pose) for Gosha until the whistle"""
    tr = clamp((t - T_RUN)/(T_GRAB - 0.15 - T_RUN))
    u = smooth(tr)
    x, y = lerp(G0, GOSHA_SW[0], u), lerp(FEET + 10, GOSHA_SW[1], u)
    if tr <= 0:
        return x, y, 1, dict(la=(26, 40), ra=(22, 18), look=(-1, -0.6), brow=1.0, pale=0.35)
    if tr < 1:
        ph = (t - T_RUN)*13
        return x, y, -1, dict(look=(0.8, -0.2), run=ph, la=(40*math.sin(ph), 60), ra=(-40*math.sin(ph), 60), brow=0.8, pale=0.35)
    reach = smooth((t - T_GRAB + 0.15)/0.3)
    tug = 7*math.sin(t*19)*smooth((t - S('06_gosha'))/0.3)*(1 if t < S('07_narr') else 0.4)
    tx, ty = (KX + 30 - x)/KID_S, (KY + 10 + tug - y)/KID_S + 270
    la = ik(-1, lerp(-160, tx, reach), lerp(0, ty, reach))
    ra = ik(1, lerp(160, 60, reach), lerp(0, -150, reach))
    return x, y, 1, dict(la=la, ra=ra, look=(-0.8, -0.5), brow=lerp(1.0, -0.4, reach), pale=0.35, lean=-0.05*reach, mouth=mouth_env('06_gosha', t))


def person_flip(ctx, who, x, y, s, flip, pose):
    ctx.save()
    if flip < 0: ctx.translate(2*x, 0); ctx.scale(-1, 1)
    h = draw_person(ctx, who, x, y, s, pose)
    ctx.restore()
    return h


def shadow_of(ctx, who, x, y, sx, pose, flip=1):
    if flip < 0:   # mirrored runner: mirror the cast shadow as well
        ctx.save(); ctx.translate(2*sx, 0); ctx.scale(-1, 1)
        k = SH_S; p = dict(pose); as_shadow(ctx, who, sx, FLOOR, k, p, 0.48); ctx.restore()
        floor_strip(ctx, x, y - 4, sx, KID_S, SH_S, 0.36)
    else:
        host_shadow(ctx, who, pose, 0.6, x, y, sx)


def tripods(ctx, t):
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, power(t))


def before(ctx, t, eyes=1.0, grin=1.0, girl=None, vov=None):
    """everything until the fall"""
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, fl, gp = gosha_first(t)
    blown = t > S('09_narr') - 0.35
    ix = GIRLW if blown else GIRL0
    ip = dict(la=(26, 60), ra=(26, 60), look=(-1, -0.6), brow=1.0, pale=0.4, mouth=mouth_env('04_girl', t))
    arm = None
    if blown:
        arm = ik(1, 78, -352); ip.update(ra=arm, la=(16, 30), mouth=0.15, look=(-1, -0.5))
    if girl: ip.update(girl)
    # cast shadows on the wall (Vovan has none of his own)
    shadow_of(ctx, 'girl', ix, FEET + 40, ix + 130, ip)
    shadow_of(ctx, 'gosha', gx, gy, gx + lerp(190, 110, clamp((G0 - gx)/900)), {k: v for k, v in gp.items()}, fl)
    spider(ctx, t, eyes, grin)
    if not blown: whistle_floor(ctx, 1640, FEET - 110)
    # Vovan
    if t < T_FALL:
        x, y = vovan_xy(t); r = rise_v(t)
        kick = math.sin(t*7)*r
        vp = dict(la=(lerp(16, 62, r) + 8*kick, lerp(10, 30, r)), ra=(lerp(16, 62, r) - 8*kick, lerp(10, 30, r)), look=(0.5*math.sin(t*1.7), -0.2 + 0.8*r),
                  brow=1.0, pale=0.75, tremble=t*0.05, mouth=max(mouth_env('02_vovan', t), mouth_env('08_vovan', t), 0.35*r))
        if r > 0.05: vp['run'] = t*7
        if vov: vp.update(vov)
        draw_person(ctx, 'vovan', x, y, KID_S, vp)
    else:
        x, y0 = vovan_xy(T_FALL); f = clamp((t - T_FALL)/0.55)**2
        yl = FLOOR + 250
        tip = smooth((t - T_FALL - 0.15)/0.5)
        ctx.save(); ctx.translate(x, lerp(y0, yl, f) - 92*tip); ctx.rotate(math.radians(86)*tip)
        draw_person(ctx, 'vovan', 0, 0, KID_S, dict(la=(lerp(62, 20, tip), 20), ra=(lerp(62, 48, tip), 20), look=(0, 0.4), brow=1.0, pale=0.75, mouth=0.4*(1 - tip)))
        ctx.restore()
        dk = (t - T_LAND)/0.8
        if 0 < dk < 1:
            for i in range(9):
                setc(ctx, (0.75, 0.7, 0.6, 0.35*(1 - dk))); circle(ctx, x + 40 + (i - 1)*75 + (i - 4)*50*dk, yl + 10 - 70*dk*((i % 3) + 1)/2, 26 + 40*dk); ctx.fill()
    girl_first = gy < FEET + 40
    if girl_first: person_flip(ctx, 'gosha', gx, gy, KID_S, fl, gp)
    draw_person(ctx, 'girl', ix, FEET + 40, GIRL_S, ip)
    if blown:
        front_arm(ctx, 'girl', ix, FEET + 40, GIRL_S, arm)
        mx, my = ix, FEET + 40 + (-270 - 430 + 74)*GIRL_S
        whistle_hand(ctx, mx + 22, my, 0.8)
        b = t - T_BLOW
        e = EMIT['ctx']
        if 0 < b < 1.3 and e is not None:
            e.set_matrix(ctx.get_matrix())
            for i in range(4):
                k = (b*1.6 - i*0.22)
                if 0 < k < 1:
                    setc(e, (1, 1, 0.95, 0.9*(1 - k))); e.set_line_width(18*(1 - k) + 3)
                    for a in (math.pi, ):
                        e.new_sub_path(); e.arc(mx - 10, my, 145 + 500*k, a - 0.45, a + 0.45); e.stroke()
    tripods(ctx, t)


AX = dict(vovan=690, gosha=915, girl=1160)


def after(ctx, t):
    """the shadow is gone; all three together, Vovan without any shadow again"""
    draw_gym(ctx); draw_switch(ctx, 0.0)
    a11 = smooth((t - S('11_girl') - 0.1)/0.4)
    gp = dict(la=ik(-1, (AX['vovan'] + 92 - AX['gosha'])/KID_S, -262), ra=(24, 30), look=(lerp(0.6, -1, a11), 0), brow=lerp(0.2, 1, a11), pale=0.3, mouth=mouth_env('10_gosha', t))
    ip = dict(la=(26, 60), ra=(34, 118), look=(-1, 0), brow=lerp(0.4, 1, a11), pale=0.4, mouth=mouth_env('11_girl', t))
    vp = dict(la=(22, 14), ra=(22, 70), look=(lerp(0.5, -1, a11), 0.1), brow=1.0, pale=0.85, lean=0.07, mouth=0.25 + 0.15*math.sin(t*5))
    shadow_of(ctx, 'girl', AX['girl'], FEET + 40, AX['girl'] + 140, ip)
    shadow_of(ctx, 'gosha', AX['gosha'], FEET + 10, AX['gosha'] + 130, dict(gp, la=(40, 20)))
    draw_person(ctx, 'vovan', AX['vovan'], FEET + 20, KID_S, vp)
    draw_person(ctx, 'gosha', AX['gosha'], FEET + 10, KID_S, gp)
    h = draw_person(ctx, 'girl', AX['girl'], FEET + 40, GIRL_S, ip)
    whistle_hand(ctx, h[1][0] + 4, h[1][1] - 20, 0.8)
    # ---- the open door and what comes out of it
    a = S(LAST); fin = S('13_final')
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    f13 = t - fin
    for (ex, ey, d, sz) in ((-385, 640, 0.9, 1.0), (-22, 600, 1.15, 1.1), (-372, 860, 1.4, 0.9), (8, 820, 1.6, 1.0), (-290, 545, 1.8, 0.9), (-100, 535, 2.0, 1.0), (-392, 1060, 2.15, 1.0), (14, 1030, 2.3, 0.9)):
        o = smooth((f13 - d)/0.15)
        if o > 0.01:
            for k in (-1, 1): emit_ellipse(ctx, ex + k*17*sz, ey, 11*sz, 11*sz*o, (1, 1, 0.94, 1))
    lit = smooth((t - a - 0.1)/1.5)
    if t > S('11_girl'):
        u = smooth((t - a)/2.2); s = lerp(0.76, 0.88, u); x = -190; y = lerp(FLOOR - 30, FLOOR + 34, u) - 7*abs(math.sin(t*5))*(1 - u)
        ctx.push_group()
        sm = smooth((t - WT(LAST, 'ПОТЕРЯЛ.') - 0.75)/0.6)
        draw_person(ctx, 'palych', x, y, s, dict(la=(8, 5), ra=(lerp(10, 16, u), 8), look=(0.4, 0.1), copy=1.0, eyes_glow=0.7, smile=sm, mouth=mouth_env(LAST, t), brow=-0.3, pale=0.75))
        if sm < 0.5:
            ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -270)
            setc(ctx, hexc('#4a4644')); rrect(ctx, -52, -388, 104, 22, 10); ctx.fill(); ctx.restore()
        ctx.set_operator(cairo.OPERATOR_ATOP); setc(ctx, hexc('#040405', 1 - lit)); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        g = ctx.pop_group(); ctx.set_source(g); ctx.paint()
        if lit < 0.6:
            o = smooth((t - WT('11_girl', 'КТО-ТО'))/0.4)*(1 - smooth((lit - 0.3)/0.3))
            for k in (-1, 1): emit_ellipse(ctx, x + k*48*s, y + (-270 - 425)*s, 8, 8*o + 0.1, (1, 1, 0.94, o))
    ctx.restore()
    tripods(ctx, t)


# ---------- scenes ----------
def scene1(ctx, t):   # exactly where episode 20 stopped
    k = smooth(t/5.5)
    begin(ctx, zoom=lerp(0.9, 1.2, k), cx=lerp(760, 785, k), cy=lerp(1010, 900, k), shake=1.0 + 5*clamp(1 - abs(t - WT('01_narr', 'ВОСЕМЬ'))/0.35), t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene2(ctx, t):   # he cannot move
    a = S('02_vovan'); k = smooth((t - a)/3)
    begin(ctx, zoom=lerp(1.5, 1.75, k), cx=lerp(590, 560, k), cy=lerp(1120, 1130, k), shake=1.5, t=t)
    before(ctx, t, vov=dict(look=(0.9, 0.1)))
    return gym_light(ctx, t)


def scene3(ctx, t):   # the shadow climbs and takes him with it
    a = S('03_narr'); k = smooth((t - T_CLIMB)/3.6)
    begin(ctx, zoom=lerp(0.95, 0.78, k), cx=lerp(740, 800, k), cy=lerp(1060, 985, k), shake=1.2, t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene4(ctx, t):   # the girl shouts
    a = S('04_girl'); k = smooth((t - WT('04_girl', 'ГОША,') + 0.2)/0.6)
    begin(ctx, zoom=lerp(1.75, 1.3, k), cx=lerp(1175, 1290, k), cy=lerp(FEET - 360, FEET - 400, k), shake=2.0, t=t)
    before(ctx, t, girl=dict(la=(lerp(112, 60, k), lerp(10, 50, k)), look=(lerp(-1, 1, k), lerp(-1, -0.2, k))))
    return gym_light(ctx, t)


def scene5(ctx, t):   # Gosha runs for the switch, the black hand gets there first
    gx = gosha_first(t)[0]; k = clamp((G0 - gx)/(G0 - GOSHA_SW[0]))
    z = smooth((t - T_GRAB + 0.5)/1.2)
    begin(ctx, zoom=lerp(1.1, 1.4, z), cx=lerp(1330, 470, k), cy=lerp(lerp(1150, 1080, k), 1010, z), shake=1.5 + 6*clamp(1 - abs(t - T_GRAB)/0.25), t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene6(ctx, t):   # tug of war
    a = S('06_gosha'); k = smooth((t - WT('06_gosha', 'ОНО') + 0.2)/1.4)
    begin(ctx, zoom=lerp(1.6, 1.0, k), cx=lerp(455, 620, k), cy=lerp(1080, 800, k), shake=3.0, t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene7(ctx, t):   # the whistle on the floor
    a = S('07_narr'); k = smooth((t - WT('07_narr', 'УВИДЕЛА') + 0.1)/1.0)
    begin(ctx, zoom=lerp(1.5, 2.3, k), cx=lerp(GIRL0 + 20, 1665, k), cy=lerp(FEET - 350, FEET - 90, k), shake=0.8, t=t)
    lk = smooth((t - a - 0.4)/0.4)
    before(ctx, t, girl=dict(look=(lerp(-1, 1, lk), lerp(-0.5, 0.5, lk)), mouth=0.2))
    return gym_light(ctx, t)


def scene8(ctx, t):   # under the ceiling
    a = S('08_vovan'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.15, 1.3, k), cx=lerp(790, 770, k), cy=lerp(330, 350, k), shake=2.5, t=t)
    before(ctx, t, vov=dict(look=(0.7, 0.9), brow=1.0))
    return gym_light(ctx, t)


def scene9(ctx, t):   # the blast
    k = smooth((t - T_OPEN + 0.45)/0.5); q = smooth((t - T_FALL + 0.1)/0.6)
    begin(ctx, zoom=lerp(1.6, 0.8, k) + 0.12*q, cx=lerp(GIRLW - 90, 985, k), cy=lerp(lerp(FEET - 360, 800, k), 1130, q),
          shake=1.0 + 5*clamp(1 - abs(t - T_BLOW)/0.3) + 14*clamp(1 - abs(t - T_LAND)/0.3), t=t)
    before(ctx, t)
    return gym_light(ctx, t)


def scene10(ctx, t):
    a = S('10_gosha'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.28, 1.36, k), cx=905, cy=FEET - 400, shake=0.8, t=t)
    after(ctx, t)
    return gym_light(ctx, t)


DOOR_CAM = (-150, 960)


def door_light(ctx, t):
    lx, ly = dev(ctx, -150, 1000)
    return gym_light(ctx, t, [(lx, ly, 0.32, LAMP, 700, 0)])


def scene11(ctx, t):  # the girl hears it; the camera drifts to the black doorway
    k = smooth((t - WT('11_girl', 'КОРИДОРЕ') + 0.1)/1.0)
    begin(ctx, zoom=lerp(2.15, 1.1, k), cx=lerp(AX['girl'] + 75, DOOR_CAM[0], k), cy=lerp(FEET - 350, DOOR_CAM[1], k), shake=0.8, t=t)
    after(ctx, t)
    return door_light(ctx, t)


def scene12(ctx, t):  # the body walks out of the dark
    a = S(LAST); k = smooth((t - a)/4.4)
    begin(ctx, zoom=lerp(1.1, 1.55, k), cx=lerp(DOOR_CAM[0], -180, k), cy=lerp(DOOR_CAM[1], 900, k), shake=0.8, t=t)
    after(ctx, t)
    return door_light(ctx, t)


def scene13(ctx, t):  # he smiles, and the dark behind him opens its eyes
    a = S('13_final'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.55, 1.75, k), cx=lerp(-180, -190, k), cy=lerp(900, 870, k), shake=1.0 + 5*clamp(1 - abs(t - a - 0.9)/0.4), t=t)
    after(ctx, t)
    return door_light(ctx, t)


NAMES = ['01_narr', '02_vovan', '03_narr', '04_girl', '05_narr', '06_gosha', '07_narr', '08_vovan', '09_narr', '10_gosha', '11_girl', '12_palych', '13_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
END = S('13_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 21, 'ВОСЕМЬ РУК'


