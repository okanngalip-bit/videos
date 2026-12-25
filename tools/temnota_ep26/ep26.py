# ================= episode 25 «Под ногами» =================
LAST = '11_narr'
T_SW1 = WT('03_narr', 'ЛУЧ') - 0.75            # Gosha swings the lamp back to the dark half
SW_D = 1.1
T_GONE1 = T_SW1 + SW_D - 0.25                 # the beam arrives: the body is gone
T_DOOR = LT('05_palych') - 1.0                # the body is in the doorway now
T_SW2 = WT('08_narr', 'НАВЁЛ') - 0.1          # back to the door
T_GONE2 = T_SW2 + SW_D - 0.25
T_EYES = WT('11_narr', 'ОТКРЫЛИСЬ')           # white eyes open in Gosha's shadow


def S(name, d=0.2):
    if name == '12_final': return LEND(LAST) + 0.15
    return LT(name) - d


def power(t):
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    return 1.0 - 0.8*dip


def power_r(t): return 0.0


GX, GIRLX, VX = 510, 1180, 730
PX, PY, PSC = -150, FLOOR + 34, 0.88
LAMP_L = (290, 1790 - 510)
ANG_DOOR = math.atan2(930 - LAMP_L[1], -170 - LAMP_L[0])
BX, BY = 1850, FEET - 50
ANG_R = math.atan2(1000 - LAMP_L[1], BX - LAMP_L[0])
YAW_D, YAW_R = -1.25, 1.2


def aim(t):
    """0 = at the door, 1 = at the dark right half"""
    return smooth((t - T_SW1)/SW_D) - smooth((t - T_SW2)/SW_D)


def ang(t): return lerp(ANG_DOOR, ANG_R, aim(t))
def yaw(t): return lerp(YAW_D, YAW_R, aim(t))


def door_lit(t):
    return clamp(1 - 3*aim(t))


def gosha_state(t):
    x, y = GX, FEET + 10
    u = aim(t)
    p = dict(la=(26, 30), ra=(24, 30), look=(lerp(-1, 1, u), -0.1), brow=1.0, pale=0.3,
             mouth=max(mouth_env('04_gosha', t), mouth_env('09_gosha', t)))
    tw = 0.5 + 0.5*math.sin(yaw(t))
    a = ik(-1, (LAMP_L[0] - 40 - x)/KID_S, (LAMP_L[1] - 10 + 30*tw - y)/KID_S + 270)
    b = ik(1, (LAMP_L[0] + 70 - 60*tw - x)/KID_S, (LAMP_L[1] + 20 - y)/KID_S + 270)
    p['la'], p['ra'] = a, b
    if t > S('10_palych') + 0.6:                 # looks down at his feet
        p['look'] = (0.3, 0.9); p['brow'] = 1.0
    return x, y, p, 1


def vovan_pose(t):
    p = dict(la=(22, 14), ra=(30, 40), look=(1, 0.05), brow=1.0, pale=0.0,
             mouth=mouth_env('06_vovan', t))
    u = aim(t)
    p['look'] = (lerp(-1, 1, u), 0.05)
    if T_DOOR < t < T_SW2 + 0.5:
        p['look'] = (-1, 0.0)
        p['tremble'] = t*0.07; p['sx'] = 4*math.sin(t*9)       # frozen with fear, staring at the door
    if t > S('10_palych') + 0.9: p['look'] = (-0.6, 0.8)
    return p


def girl_pose(t):
    p = dict(la=(26, 60), ra=(34, 118), look=(1, 0.0), brow=1.0, pale=0.4,
             mouth=max(mouth_env('02_girl', t), mouth_env('07_girl', t)))
    k = smooth((t - S('02_girl'))/0.3)*(1 - smooth((t - T_SW1 - 0.4)/0.6))
    if k > 0: p['la'] = (lerp(26, 105, k), lerp(60, 15, k)); p['look'] = (-1, 0.1)     # points: the lamp!
    if t > T_SW1: p['look'] = (lerp(-1, 1, aim(t)), 0.05)
    if t > T_DOOR + 0.3: p['look'] = (-1, 0.05)
    if t > S('10_palych') + 0.9: p['look'] = (-1, 0.7)
    return p


# ---------- props ----------
def draw_lamp_tripod(ctx, x, y, yw, on):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.15*math.cos(yw))
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    fw = max(10, 82*math.cos(yw)); fx = 100*math.sin(yw)*0.85
    setc(ctx, hexc('#9b7a22')); rrect(ctx, fx - fw - 8, -62, 2*fw + 16, 124, 10); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if on > 0.02 and e is not None:
        e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(-0.15*math.cos(yw))
        setc(e, (1, 0.98, 0.92, 0.95*on)); rrect(e, fx - fw, -54, 2*fw, 108, 8); e.fill(); e.restore()


def beam(ctx, t):
    e = EMIT['ctx']
    if e is None: return
    a0 = ang(t); x0, y0 = LAMP_L; L = 1500
    e.set_matrix(ctx.get_matrix()); e.save()
    g = cairo.LinearGradient(x0, y0, x0 + L*math.cos(a0), y0 + L*math.sin(a0))
    a = 0.2*power(t)
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, a); g.add_color_stop_rgba(1, 1, 0.97, 0.88, 0)
    e.set_source(g)
    e.move_to(x0, y0)
    for s in (-0.2, 0.2):
        e.line_to(x0 + L*math.cos(a0 + s), y0 + L*math.sin(a0 + s))
    e.close_path(); e.fill(); e.restore()


def corridor(ctx, t):
    k = door_lit(t)
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.clip()
    setc(ctx, mix(hexc('#040405'), hexc('#4a453d'), k)); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.fill()
    if k > 0.01:
        setc(ctx, mix(hexc('#040405'), hexc('#38342e'), k)); ctx.rectangle(-300, FLOOR - 620, 240, 500); ctx.fill()
        setc(ctx, mix(hexc('#040405'), hexc('#6b5a45'), k))
        ctx.move_to(-430, FLOOR); ctx.line_to(-300, FLOOR - 120); ctx.line_to(-60, FLOOR - 120); ctx.line_to(50, FLOOR); ctx.close_path(); ctx.fill()
        setc(ctx, mix(hexc('#040405'), hexc('#5c564c'), k))
        ctx.move_to(-430, FLOOR - 860); ctx.line_to(-300, FLOOR - 620); ctx.line_to(-300, FLOOR - 120); ctx.line_to(-430, FLOOR); ctx.close_path(); ctx.fill()
        setc(ctx, mix(hexc('#040405'), hexc('#2a2622'), k)); ctx.rectangle(-250, FLOOR - 560, 130, 430); ctx.fill()
    ctx.restore()


def body_dark(ctx, t, x, y, k, mo_name, lean=0.0):
    """Palych's body in the dark: dim figure, glowing eyes and the grin"""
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


def body_right(ctx, t):
    k = 1 - smooth((t - T_GONE1)/0.15)
    body_dark(ctx, t, BX, BY, k, '__none__')


def body_door(ctx, t):
    k = smooth((t - T_DOOR)/0.6)*(1 - smooth((t - T_GONE2)/0.15))
    body_dark(ctx, t, PX, PY, k, '05_palych' if t < S('07_girl') else '__none__')


def puff(ctx, t, t0, x, y):
    k = t - t0
    if not (0 < k < 1.2): return
    for i in range(8):
        q = (k*1.2 + i/8) % 1.0
        setc(ctx, (0.08, 0.07, 0.09, 0.5*(1 - q)*(1 - smooth((k - 0.7)/0.5))))
        circle(ctx, x + 60*math.sin(i*2.3) + 40*q*math.cos(i), y - 300*q - 150*i/8, 30 + 60*q); ctx.fill()


EYE_U = 0.5


def shadow_eyes_pos(t):
    sx = GX + shadow_off(t)
    return lerp(GX, sx, EYE_U), lerp(FEET + 6, FLOOR, EYE_U)


def shadow_off(t):
    return lerp(-150, 320, aim(t))


def shadow_eyes(ctx, t):
    k = smooth((t - T_EYES)/0.35)
    if k < 0.01: return
    x, y = shadow_eyes_pos(t)
    bl = 0.1 if int(t*2.0) % 7 == 3 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, x + kk*30, y, 15, 7*k*bl, (1, 1, 0.95, 1.0))
    g = smooth((t - T_EYES - 1.6)/0.6)
    e = EMIT['ctx']
    if g > 0.01 and e is not None:
        e.set_matrix(ctx.get_matrix()); setc(e, (0.92, 0.9, 0.82, 0.8*g))
        for i in range(-4, 5):
            mx = x + i*11
            e.move_to(mx - 5, y + 26); e.line_to(mx + 5, y + 26); e.line_to(mx, y + 26 + 9*g); e.close_path(); e.fill()


def shadows(ctx, t, gp, vp, ip):
    off = shadow_off(t)
    a = 0.6
    host_shadow(ctx, 'girl', ip, a, GIRLX, FEET + 40, GIRLX + off)
    host_shadow(ctx, 'vovan', vp, a, VX, FEET + 20, VX + off)
    host_shadow(ctx, 'gosha', gp, 0.75, GX, FEET + 10, GX + off)
    k = smooth((t - T_EYES + 0.6)/0.8)           # the shadow at his feet gets darker
    if k > 0.01:
        x, y = shadow_eyes_pos(t)
        setc(ctx, (0.0, 0.0, 0.01, 0.55*k)); ellipse(ctx, x, y + 4, 95, 40); ctx.fill()


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp, gflip = gosha_state(t)
    vp = vovan_pose(t); ip = girl_pose(t)
    shadows(ctx, t, gp, vp, ip)
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    corridor(ctx, t)
    body_door(ctx, t)
    clear_emit(ctx, lambda e: None)
    ctx.restore()
    puff(ctx, t, T_GONE2, PX, PY - 300)
    body_right(ctx, t)
    puff(ctx, t, T_GONE1, BX, BY - 300)
    whistle_floor(ctx, -30, FEET + 30)
    beam(ctx, t)
    draw_tripod(ctx, 2260, 1790, -1, 0.0)
    def figs(c):
        draw_person(c, 'gosha', gx, gy, KID_S, gp)
        draw_person(c, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
        draw_person(c, 'vovan', VX, FEET + 20, KID_S, vp)
    figs(ctx)
    clear_emit(ctx, figs)
    draw_lamp_tripod(ctx, LAMP_L[0], 1790, yaw(t), power(t))
    shadow_eyes(ctx, t)


def lights(ctx, t):
    pL = power(t); u = aim(t)
    z = max(ctx.get_matrix().xx, 0.7)
    out = []
    lx, ly = dev(ctx, *LAMP_L)
    out.append((lx, ly, 0.10*pL, LAMP, 1300*z, 40*z))
    out.append((lx, ly, 1.5*pL*(1 - 0.68*u), LAMP, 1700*z, 0, ang(t), 0.33))
    dk = door_lit(t)
    if dk > 0.01:
        bx, by = dev(ctx, 100, 1150)
        out.append((bx, by, 0.28*dk*pL, LAMP, 800*z, 0))
    if u > 0.01:
        bx, by = dev(ctx, 1500, 1350)
        out.append((bx, by, 0.22*u*pL, LAMP, 1100*z, 0))
    k = 0.04 + 0.04*pL
    return out, (AMB[0] + k, AMB[1] + k*0.97, AMB[2] + k*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # where ep 24 stopped: Palych's body in the dark behind them
    k = smooth(t/4.5)
    begin(ctx, zoom=lerp(1.9, 0.95, k), cx=lerp(BX, 1150, k), cy=lerp(1100, 1150, k), shake=1.0, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene2(ctx, t):   # the girl: Gosha, turn the floodlight!
    a = S('02_girl'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.7, 1.85, k), cx=GIRLX - 60, cy=FEET - 330, shake=1.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene3(ctx, t):   # he swings it - the beam hits the dark half: nobody
    a = S('03_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(0.9, 0.82, k), cx=lerp(1250, 1400, k), cy=lerp(1150, 1120, k), shake=0.6 + sh(t, T_GONE1), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene4(ctx, t):   # Gosha: empty... he's not there!
    a = S('04_gosha'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.6, 1.75, k), cx=GX + 60, cy=FEET - 430, shake=0.8, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene5(ctx, t):   # "I'm here, Gosha" - from the doorway
    a = S('05_palych'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.4, 1.6, k), cx=lerp(-60, -110, k), cy=lerp(940, 900, k), shake=0.6 + sh(t, T_DOOR + 0.3, 4), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene6(ctx, t):   # Vovan: he's in the door! how so fast?
    a = S('06_vovan'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.25, 1.35, k), cx=lerp(280, 240, k), cy=FEET - 450, shake=1.0, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene7(ctx, t):   # the girl: he walks through the dark
    a = S('07_girl'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=lerp(1000, 1080, k), cy=FEET - 380, shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene8(ctx, t):   # beam back on the door - the body vanishes again
    a = S('08_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(0.9, 0.85, k), cx=lerp(330, 170, k), cy=lerp(1150, 1120, k), shake=0.6 + sh(t, T_GONE2), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene9(ctx, t):   # Gosha: where will he hide now? It's light everywhere!
    a = S('09_gosha'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.35, 1.5, k), cx=lerp(560, 500, k), cy=FEET - 430, shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene10(ctx, t):  # "Not everywhere, Gosha. Look under your feet." - camera tilts down
    a = S('10_palych'); k = smooth((t - a)/3.8)
    begin(ctx, zoom=lerp(1.3, 1.7, k), cx=lerp(520, 430, k), cy=lerp(FEET - 420, FEET - 230, k), shake=0.8, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene11(ctx, t):  # white eyes open in his shadow on the floor
    a = S('11_narr'); k = smooth((t - a)/4.0)
    ex, ey = shadow_eyes_pos(t)
    begin(ctx, zoom=lerp(1.6, 1.9, k), cx=lerp(ex + 40, ex + 20, k), cy=lerp(ey - 260, ey - 200, k), shake=0.6 + sh(t, T_EYES + 0.2, 4), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene12(ctx, t):  # close: the eyes and the grin at his feet
    a = S('12_final'); k = smooth((t - a)/4.0)
    ex, ey = shadow_eyes_pos(t)
    begin(ctx, zoom=lerp(2.0, 2.6, k), cx=ex + 10, cy=lerp(ey - 160, ey - 60, k), shake=1.0 + sh(t, a + 1.3, 5, 0.4), t=t)
    world(ctx, t)
    return lights(ctx, t)


NAMES = ['01_narr', '02_girl', '03_narr', '04_gosha', '05_palych', '06_vovan', '07_girl', '08_narr', '09_gosha', '10_palych', '11_narr', '12_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = S('12_final') + 4.2
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 25, 'ПОД НОГАМИ'
