# ================= episode 27 «Одно деление» =================
LAST = '12_narr'
T_TURN = WT('05_narr', 'РЫВКОМ') - 0.1          # Vovan wrenches the lamp round to the right
TURN_D = 0.9
T_BURST = WT('05_narr', 'ВЫРВАЛСЯ')             # light bursts from under the hand
T_HISS = WT('07_narr', 'ЗАШИПЕЛА') - 0.1         # the hand hisses and crawls away
T_YEL = WT('07_narr', 'ЖЁЛТЫМ') - 0.3            # the beam goes yellow and dim
T_EYES_R = LT('11_palych') - 0.6                 # eyes in the dark on the right
T_BODY = WT('12_narr', 'КРАЮ') - 0.2             # the body steps out to the edge of the beam
BODY_D = 2.6
PSC = 0.88


def S(name, d=0.2):
    if name == '13_final': return LEND(LAST) + 0.15
    return LT(name) - d


def turn(t): return smooth((t - T_TURN)/TURN_D)
def burst(t): return smooth((t - T_BURST + 0.1)/0.25)
def yel(t): return smooth((t - T_YEL)/1.6)


def power(t):
    """lamp output: covered (only a slit) -> burst -> yellow and dim, flickering at the end"""
    p = lerp(0.0, 1.0, burst(t))
    p += 0.35*math.exp(-((t - T_BURST - 0.15)/0.2)**2)      # flash
    p *= lerp(1.0, 0.55, yel(t))
    if t > T_YEL + 1.6:
        dip = max(0.0, math.sin(t*1.7)*math.sin(t*13.0) - 0.6)
        p *= 1 - 0.9*dip
    if t > S('13_final') + 1.2:
        p *= 0.55 + 0.45*abs(math.sin(t*23))*(1 if int(t*5) % 3 else 0.2)
    return p


def slit(t):
    """the thin glow leaking between the black fingers before the burst"""
    return 1 - burst(t)


def lamp_col(t): return mix(LAMP, (1.0, 0.78, 0.42), yel(t))


def battery(t):
    """bars left on the battery box (4 -> 1 after the burst)"""
    return 4 - 3*smooth((t - T_YEL - 0.2)/1.4)


GX, GIRLX = 660, 1180
LAMP_L = (290, 1790 - 510)
EYE0 = (435, 1518)
ANG_DOWN = math.atan2(EYE0[1] + 40 - LAMP_L[1], EYE0[0] - LAMP_L[0])
ANG_R = -0.03
YAW_DOWN, YAW_R = 0.9, 1.2
BEHIND = (175, 1150)
VX, VY = 420, FEET - 40
BX0, BX1, BY = 1990, 1720, FEET - 50


def ang(t): return lerp(ANG_DOWN, ANG_R, turn(t))
def yaw(t): return lerp(YAW_DOWN, YAW_R, turn(t))
def tl(t): return 1 - turn(t)


def gosha_state(t):
    x, y = GX, FEET + 10
    p = dict(la=(24, 20), ra=(28, 30), look=(-1, -0.3), brow=1.0, pale=0.3,
             mouth=max(mouth_env('02_gosha', t), mouth_env('09_gosha', t)))
    if t < S('04_girl'): p['look'] = (-1, -0.4)
    if T_TURN < t < T_TURN + 0.8: p['sx'] = 4*math.sin(t*20)            # flinches at the burst
    if t > T_BURST: p['look'] = (1, 0.0)
    if t > T_HISS: p['look'] = (-1, -0.4)
    if t > S('08_girl'): p['look'] = (-0.7, 0.7)                          # looks down at the battery
    if t > S('10_vovan'): p['look'] = (-1, -0.1)
    if t > T_EYES_R: p['look'] = (1, 0.0); p['tremble'] = t*0.07
    return x, y, p


def vovan_pose(t):
    x, y = VX, VY
    hy = LAMP_L[1] + 30*tl(t)
    a = ik(-1, (LAMP_L[0] - 60 - x)/KID_S, (hy - 30 - y)/KID_S + 270)
    b = ik(1, (LAMP_L[0] + 40 - x)/KID_S, (hy + 10 - y)/KID_S + 270)
    p = dict(la=a, ra=b, look=(-0.4, -0.4), brow=1.0, pale=0.0,
             mouth=max(mouth_env('06_vovan', t), mouth_env('10_vovan', t)))
    if T_TURN - 0.2 < t < T_TURN + TURN_D: p['sx'] = 6*math.sin(t*18)    # strains
    if t > T_BURST: p['look'] = (1, 0.0)
    if t > T_HISS: p['look'] = (-1, -0.4)
    if t > S('08_girl'): p['look'] = (-0.4, 0.8)
    if t > S('10_vovan'): p['look'] = (1, -0.1)
    if t > T_EYES_R: p['look'] = (1, 0.0); p['tremble'] = t*0.07
    return x, y, p


def girl_pose(t):
    p = dict(la=(150, 20), ra=(150, 20), look=(-1, -0.3), brow=1.0, pale=0.4,
             mouth=max(mouth_env('04_girl', t), mouth_env('08_girl', t)))
    k = smooth((t - S('04_girl'))/0.35)
    if k > 0:   # hands down, points at the lamp
        p['la'] = (lerp(150, 105, k), lerp(20, 15, k)); p['ra'] = (lerp(150, 34, k), lerp(20, 60, k)); p['look'] = (-1, 0.1)
    k2 = smooth((t - T_BURST)/0.4)
    if k2 > 0:
        p['la'] = (lerp(105, 40, k2), lerp(15, 70, k2)); p['look'] = (-1, -0.1)
    if t > S('08_girl'): p['la'] = (30, 60); p['look'] = (-1, 0.0)
    if t > T_EYES_R:
        p['look'] = (1, 0.0); p['tremble'] = t*0.07
        kk = smooth((t - T_BODY)/0.5)
        p['la'] = (lerp(30, 60, kk), lerp(60, 120, kk)); p['ra'] = (lerp(34, 60, kk), lerp(60, 120, kk))   # pulls her hands to her chest
    return p


# ---------- props ----------
def draw_lamp_tripod(ctx, x, y, yw, on, tlt, t):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    setc(ctx, hexc('#14301f')); rrect(ctx, x - 46, y - 52, 92, 30, 5); ctx.fill()        # battery gauge window
    rot = -0.15*math.cos(yw) + 0.55*tlt
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(rot)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    fw = max(10, 82*math.cos(yw)); fx = 100*math.sin(yw)*0.85
    setc(ctx, hexc('#9b7a22')); rrect(ctx, fx - fw - 8, -62, 2*fw + 16, 124, 10); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if e is not None:
        glass = max(on, 0.75*slit(t))
        if glass > 0.02:
            e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(rot)
            c = lamp_col(t)
            setc(e, (c[0], c[1], c[2], 0.95*min(1, glass))); rrect(e, fx - fw, -54, 2*fw, 108, 8); e.fill(); e.restore()
        # battery bars (self-lit)
        e.set_matrix(ctx.get_matrix())
        n = battery(t)
        for i in range(4):
            a = clamp(n - i)
            if a < 0.02: continue
            col = (0.35, 0.95, 0.45)
            if n < 1.5 and i == 0:
                col = (1.0, 0.25, 0.2); a *= 0.35 + 0.65*(1 if int(t*3) % 2 else 0)
            setc(e, (col[0], col[1], col[2], 0.9*a)); rrect(e, x - 42 + i*22, y - 48, 18, 22, 3); e.fill()
    return rot, fx


def beam(ctx, t):
    e = EMIT['ctx']
    if e is None: return
    p = power(t)
    if p < 0.02: return
    a0 = ang(t); x0, y0 = LAMP_L; L = lerp(700, lerp(1700, 1450, yel(t)), turn(t))
    c = lamp_col(t)
    e.set_matrix(ctx.get_matrix()); e.save()
    g = cairo.LinearGradient(x0, y0, x0 + L*math.cos(a0), y0 + L*math.sin(a0))
    g.add_color_stop_rgba(0, c[0], c[1], c[2], 0.2*min(1.2, p)); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    e.set_source(g)
    e.move_to(x0, y0)
    for s in (-0.2, 0.2):
        e.line_to(x0 + L*math.cos(a0 + s), y0 + L*math.sin(a0 + s))
    e.close_path(); e.fill(); e.restore()


# ---------- the creature ----------
def lamp_shadow(ctx, t):
    k = 1 - smooth((t - T_HISS - 0.6)/1.0)
    if k < 0.01: return
    bx, by = BEHIND
    g = cairo.RadialGradient(bx, by, 10, bx, by, 230)
    g.add_color_stop_rgba(0, 0, 0, 0.01, 0.85*k); g.add_color_stop_rgba(1, 0, 0, 0.01, 0)
    ctx.set_source(g); ellipse(ctx, bx, by, 230, 200); ctx.fill()


def black_arm(ctx, t, rot):
    """the hand lies on the glass; the burst throws it off; it hisses and crawls back into the dark"""
    off = smooth((t - T_BURST + 0.15)/0.35)            # thrown off the glass
    gone = smooth((t - T_HISS)/1.4)                    # crawls away behind the lamp
    if gone > 0.99: return
    e = EMIT['ctx']
    if e is None: return
    cx, cy = LAMP_L[0] + 60, LAMP_L[1] + 10
    ox, oy = LAMP_L[0] - 70, LAMP_L[1] - 170           # where it recoils to
    hx = lerp(lerp(cx, ox, off), BEHIND[0] - 30, gone); hy = lerp(lerp(cy, oy, off), BEHIND[1] + 10, gone)
    alpha = 0.97*(1 - gone)
    e.save(); e.set_matrix(ctx.get_matrix())
    e.set_line_cap(cairo.LINE_CAP_ROUND); e.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(e, (0.02, 0.015, 0.03, alpha))
    e.set_line_width(30)
    mx, my = lerp(BEHIND[0], hx, 0.5) - 40, min(BEHIND[1], hy) - 70
    e.move_to(BEHIND[0] - 20, BEHIND[1] + 30); e.curve_to(mx, my, mx + 40, my, hx, hy); e.stroke()
    ellipse(e, hx, hy, lerp(64, 40, off), lerp(56, 30, off)); e.fill()
    e.set_line_width(lerp(19, 11, off))
    curl = off*0.8
    for i in range(5):
        a = -0.9 + i*0.42 + 0.6*(1 - off)
        L = (95 + 25*math.sin(i*1.7))*(1 - 0.4*curl)
        fx, fy = hx + L*math.cos(a + curl), hy + L*math.sin(a + curl)
        e.move_to(hx, hy); e.curve_to(hx + 0.6*L*math.cos(a - 0.2), hy + 0.6*L*math.sin(a - 0.2), fx, fy - 6, fx, fy); e.stroke()
    e.restore()


def hiss_smoke(ctx, t):
    for t0, (x, y) in ((T_BURST, (LAMP_L[0] + 20, LAMP_L[1] - 60)), (T_HISS, (BEHIND[0] + 40, BEHIND[1] + 20))):
        k = t - t0
        if not (0 < k < 1.4): continue
        for i in range(7):
            q = (k*1.1 + i/7) % 1.0
            setc(ctx, (0.07, 0.06, 0.08, 0.45*(1 - q)*(1 - smooth((k - 0.8)/0.6))))
            circle(ctx, x + 70*math.sin(i*2.1) + 30*q, y - 160*q, 20 + 40*q); ctx.fill()


def creature_face(ctx, t):
    k = 1 - smooth((t - T_HISS - 0.3)/0.8)
    if k < 0.01: return
    bx, by = BEHIND[0] - 10, BEHIND[1] - 40
    bl = 0.1 if int(t*2.2) % 8 == 5 else 1.0
    sq = 1 - 0.5*smooth((t - T_BURST)/0.3)
    for kk in (-1, 1):
        emit_ellipse(ctx, bx + kk*34, by, 14, 9*bl*k*sq, (1, 1, 0.95, k))
    e = EMIT['ctx']
    if e is not None:
        e.save(); e.set_matrix(ctx.get_matrix()); setc(e, (0.92, 0.9, 0.82, 0.85*k))
        mo = mouth_env('03_palych', t)
        for i in range(-5, 6):
            mx = bx + i*10; my = by + 46 - 0.6*abs(i)**1.6
            e.move_to(mx - 5, my); e.line_to(mx + 5, my); e.line_to(mx, my + 11 + 8*mo); e.close_path(); e.fill()
        e.restore()


def eyes_right(ctx, t):
    """eyes far right in the dark while it speaks (before the body steps out)"""
    k = smooth((t - T_EYES_R)/0.6)*(1 - smooth((t - T_BODY)/0.3))
    if k < 0.01: return
    hx, hy = BX0 - 170, BY - 700*PSC
    bl = 0.1 if int(t*2.3) % 9 == 4 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*PSC - 4, hy + 5*PSC, 8, 8*bl, (1, 1, 0.95, k))


def body_dark(ctx, t, x, y, k, mo_name, lean=0.0):
    """Palych's body: dim figure, glowing eyes and the grin"""
    if k < 0.01: return
    s = PSC
    mo = mouth_env(mo_name, t)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-lean); ctx.translate(-x, -y)
    ctx.push_group()
    draw_person(ctx, 'palych', x, y, s, dict(la=(8, 5), ra=(10, 8), look=(-0.7, 0.1), copy=1.0, smile=1.0, mouth=mo,
                                             brow=-0.4, pale=0.75))
    g = ctx.pop_group()
    ctx.set_source(g); ctx.paint_with_alpha(k)
    ctx.restore()
    hx, hy = x + math.sin(lean)*(-700*s), y - 700*s
    bl = 0.1 if int(t*2.3) % 9 == 4 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*s - 4, hy + 5*s, 8, 8*bl, (1, 1, 0.95, k))
    e = EMIT['ctx']
    if e is not None:
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.75*k))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s); e.close_path(); e.fill()


def body_walk(ctx, t):
    u = smooth((t - T_BODY)/BODY_D)
    if t < T_BODY: return
    x = lerp(BX0, BX1, u)
    bob = 10*abs(math.sin((t - T_BODY)*4.0))*(1 - u)
    k = smooth((t - T_BODY)/0.8)
    body_dark(ctx, t, x, BY - bob, k, '__none__', lean=0.03*math.sin((t - T_BODY)*4.0)*(1 - u))


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def shadows(ctx, t, gp, vp, ip):
    p = power(t)
    if p < 0.05: return
    u = turn(t)
    a = 0.6*min(1, p)
    host_shadow(ctx, 'girl', ip, a*0.8, GIRLX, FEET + 40, GIRLX + lerp(-60, 220, u))
    host_shadow(ctx, 'vovan', vp, a, VX, VY, VX + lerp(-60, 260, u))
    host_shadow(ctx, 'gosha', gp, a, GX, FEET + 10, GX + lerp(-40, 300, u))


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp = gosha_state(t)
    vx, vy, vp = vovan_pose(t); ip = girl_pose(t)
    shadows(ctx, t, gp, vp, ip)
    lamp_shadow(ctx, t)
    whistle_floor(ctx, -30, FEET + 30)
    beam(ctx, t)
    draw_tripod(ctx, 2260, 1790, -1, 0.0)
    eyes_right(ctx, t)
    body_walk(ctx, t)
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    clear_emit(ctx, lambda c: draw_person(c, 'vovan', vx, vy, KID_S, vp))
    def figs(c):
        draw_person(c, 'gosha', gx, gy, KID_S, gp)
        draw_person(c, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
    figs(ctx)
    clear_emit(ctx, figs)
    hiss_smoke(ctx, t)
    rot, fx = draw_lamp_tripod(ctx, LAMP_L[0], 1790, yaw(t), power(t), tl(t), t)
    creature_face(ctx, t)
    black_arm(ctx, t, rot)


def lights(ctx, t):
    p = power(t); u = turn(t); c = lamp_col(t)
    z = max(ctx.get_matrix().xx, 0.7)
    out = []
    lx, ly = dev(ctx, *LAMP_L)
    out.append((lx, ly, 0.10*p + 0.06*slit(t), c, 1300*z, 40*z))
    out.append((lx, ly, lerp(1.5, 0.62, u)*p, c, lerp(1100, lerp(3000, 2300, yel(t)), u)*z, 0, ang(t), lerp(0.5, 0.36, u)))
    if u > 0.3:
        bx, by = dev(ctx, 1300, 1450)
        out.append((bx, by, 0.25*p*u, c, 900*z, 0))
    k = 0.006 + 0.07*p
    return out, (AMB[0] + k, AMB[1] + k*0.97, AMB[2] + k*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # darkness: a slit of light between black fingers
    k = smooth(t/4.0)
    begin(ctx, zoom=lerp(2.4, 1.7, k), cx=lerp(330, 340, k), cy=lerp(1270, 1300, k), shake=0.8, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene2(ctx, t):   # Gosha whispers
    a = S('02_gosha'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.6, 1.75, k), cx=lerp(520, 500, k), cy=FEET - 420, shake=0.8, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene3(ctx, t):   # Palych's voice behind the lamp
    a = S('03_palych'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.9, 2.2, k), cx=lerp(260, 240, k), cy=lerp(1200, 1190, k), shake=0.6, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene4(ctx, t):   # girl: don't let go! turn it!
    a = S('04_girl'); k = smooth((t - a)/2.4)
    begin(ctx, zoom=lerp(1.6, 1.7, k), cx=GIRLX - 120, cy=FEET - 330, shake=1.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene5(ctx, t):   # Vovan wrenches the lamp round: light bursts out
    a = S('05_narr'); k = smooth((t - a)/4.2)
    begin(ctx, zoom=lerp(1.15, 0.95, k), cx=lerp(480, 680, k), cy=lerp(1330, 1320, k), shake=0.6 + sh(t, T_BURST + 0.1, 8), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene6(ctx, t):   # Vovan: yes! the light is back!
    a = S('06_vovan'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.5, 1.6, k), cx=lerp(520, 500, k), cy=FEET - 440, shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene7(ctx, t):   # the hand hisses away; the beam turns yellow
    a = S('07_narr'); k = smooth((t - a)/5.0)
    begin(ctx, zoom=lerp(1.7, 1.05, k), cx=lerp(260, 640, k), cy=lerp(1200, 1320, k), shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene8(ctx, t):   # girl: why is it so dim?
    a = S('08_girl'); k = smooth((t - a)/2.4)
    begin(ctx, zoom=lerp(1.6, 1.7, k), cx=GIRLX - 100, cy=FEET - 330, shake=0.4, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene9(ctx, t):   # the battery gauge: one bar left
    a = S('09_gosha'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(2.6, 3.2, k), cx=lerp(330, 300, k), cy=lerp(1700, 1730, k), shake=0.4, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene10(ctx, t):  # Vovan: it wasn't covering the light. it was drinking it
    a = S('10_vovan'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=lerp(520, 500, k), cy=FEET - 440, shake=0.6, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene11(ctx, t):  # its voice from the dark on the right; eyes
    a = S('11_palych'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.0, 1.1, k), cx=lerp(1350, 1480, k), cy=lerp(1300, 1250, k), shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene12(ctx, t):  # the body steps out to the very edge of the beam
    a = S('12_narr'); k = smooth((t - a)/4.6)
    begin(ctx, zoom=lerp(0.95, 1.05, k), cx=lerp(1350, 1450, k), cy=lerp(1300, 1280, k), shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene13(ctx, t):  # it stands there, waiting; the light flickers
    a = S('13_final'); k = smooth((t - a)/4.0)
    hy = BY - 700*PSC
    begin(ctx, zoom=lerp(1.5, 2.2, k), cx=BX1, cy=lerp(hy + 200, hy + 60, k), shake=0.8 + sh(t, a + 1.4, 5, 0.4), t=t)
    world(ctx, t)
    return lights(ctx, t)


NAMES = ['01_narr', '02_gosha', '03_palych', '04_girl', '05_narr', '06_vovan', '07_narr', '08_girl', '09_gosha', '10_vovan', '11_palych', '12_narr', '13_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
END = S('13_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 27, 'ОДНО ДЕЛЕНИЕ'
