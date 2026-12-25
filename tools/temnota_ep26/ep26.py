# ================= episode 26 «За прожектором» =================
LAST = '12_narr'
T_FREEZE = LT('02_gosha') - 0.4                 # Gosha can't move
T_WALK0 = WT('03_girl', 'СВЕТИ')                # Vovan runs to the floodlight
T_WALK1 = WT('04_narr', 'ОПУСТИЛ') + 0.1
T_TILT = WT('04_narr', 'ОПУСТИЛ') + 0.1         # Vovan tilts it down to Gosha's feet
TILT_D = 1.2
T_HIT = WT('04_narr', 'ЛУЧ')                    # the beam hits the shadow: hiss
T_FREE = WT('05_gosha', 'ОТПУСТИЛО!') - 0.1
T_LOOK = WT('07_vovan', 'ПРОЖЕКТОРОМ.')         # everybody looks at the lamp
T_ARM = WT('08_narr', 'МЕДЛЕННО') - 0.3          # black arm creeps out from behind the lamp
ARM_D = 2.6
T_FACE = LT('09_palych') - 0.4                  # eyes + grin in the lamp's own shadow
T_COVER = WT('10_narr', 'ЛЕГЛА') - 0.2           # the hand slides onto the glass
T_OUT = WT('12_narr', 'ТЕМНО.') - 0.1            # total darkness


def S(name, d=0.2):
    if name == '13_final': return LEND(LAST) + 0.15
    return LT(name) - d


def power(t):
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    p = 1.0 - 0.8*dip
    c = smooth((t - T_COVER)/2.4)                    # the hand covers the glass
    fl = 0.75 + 0.25*math.sin(t*31) if T_COVER < t < T_OUT else 1.0
    p *= lerp(1.0, 0.16, c)*fl
    p *= 1 - smooth((t - T_OUT)/0.35)
    return p


def power_r(t): return 0.0


GX, GIRLX = 510, 1180
LAMP_L = (290, 1790 - 510)
ANG_DOOR = math.atan2(930 - LAMP_L[1], -170 - LAMP_L[0])
EYE0 = (435, 1518)                               # where ep 25 left the eyes in Gosha's shadow
ANG_DOWN = math.atan2(EYE0[1] + 40 - LAMP_L[1], EYE0[0] - LAMP_L[0])
YAW_D, YAW_DOWN = -1.25, 0.9
BEHIND = (175, 1150)                             # the dark spot behind the floodlight head
VX0, VY0 = 730, FEET + 20
VX1, VY1 = 420, FEET - 40


def tilt(t): return smooth((t - T_TILT)/TILT_D)
def ang(t): return lerp(ANG_DOOR, ANG_DOWN, tilt(t))
def yaw(t): return lerp(YAW_D, YAW_DOWN, tilt(t))
def door_lit(t): return clamp(1 - 2.5*tilt(t))
def walk(t): return smooth((t - T_WALK0)/(T_WALK1 - T_WALK0))


def vovan_xy(t):
    u = walk(t)
    return lerp(VX0, VX1, u), lerp(VY0, VY1, u)


def gosha_state(t):
    x, y = GX, FEET + 10
    p = dict(look=(-1, -0.1), brow=1.0, pale=0.3,
             mouth=max(mouth_env('02_gosha', t), mouth_env('05_gosha', t)))
    a = ik(-1, (LAMP_L[0] - 40 - x)/KID_S, (LAMP_L[1] - 10 - y)/KID_S + 270)
    b = ik(1, (LAMP_L[0] + 60 - x)/KID_S, (LAMP_L[1] + 20 - y)/KID_S + 270)
    p['la'], p['ra'] = a, b
    if T_FREEZE < t < T_FREE:
        p['tremble'] = t*0.07; p['sx'] = 3*math.sin(t*11); p['look'] = (0.2, 0.9)   # frozen, staring at his feet
    if t >= T_FREE:                                   # lets go of the lamp, steps aside
        k = smooth((t - T_FREE)/0.6)
        p['la'] = (lerp(a[0], 24, k), lerp(a[1], 20, k)); p['ra'] = (lerp(b[0], 28, k), lerp(b[1], 30, k))
        p['look'] = (0.6, 0.4) if t < S('06_girl') else (-1, -0.3)
        p['pale'] = 0.2
    if t > T_FACE: p['look'] = (-1, -0.4)
    return x, y, p, 1


def vovan_pose(t):
    x, y = vovan_xy(t)
    p = dict(la=(22, 14), ra=(30, 40), look=(-1, 0.05), brow=1.0, pale=0.0, mouth=mouth_env('07_vovan', t))
    u = walk(t)
    if 0 < u < 1:
        p['la'] = (lerp(22, 60, math.sin(u*math.pi)), 30); p['ra'] = (lerp(30, 70, math.sin(u*math.pi)), 30)
    if t >= T_WALK1 - 0.3:                           # hands on the floodlight
        hy = LAMP_L[1] + 30*tilt(t)
        a = ik(-1, (LAMP_L[0] - 60 - x)/KID_S, (hy - 30 - y)/KID_S + 270)
        b = ik(1, (LAMP_L[0] + 40 - x)/KID_S, (hy + 10 - y)/KID_S + 270)
        k = smooth((t - T_WALK1 + 0.3)/0.3)
        p['la'] = (lerp(p['la'][0], a[0], k), lerp(p['la'][1], a[1], k)); p['ra'] = (lerp(p['ra'][0], b[0], k), lerp(p['ra'][1], b[1], k))
        p['look'] = (0.4, 0.8) if t < T_FREE else (-0.6, -0.2)
    if t > T_FACE:
        p['look'] = (-1, -0.5); p['tremble'] = t*0.07; p['sx'] = 3*math.sin(t*9)
    return x, y, p


def girl_pose(t):
    p = dict(la=(26, 60), ra=(34, 118), look=(-1, 0.3), brow=1.0, pale=0.4,
             mouth=max(mouth_env('03_girl', t), mouth_env('06_girl', t), mouth_env('11_girl', t)))
    k = smooth((t - S('03_girl'))/0.3)*(1 - smooth((t - T_TILT)/0.6))
    if k > 0: p['la'] = (lerp(26, 105, k), lerp(60, 15, k)); p['look'] = (-1, 0.1)     # points at the lamp
    if t > S('06_girl'): p['look'] = (-1, -0.2)
    if t > S('11_girl'):
        p['la'] = (150, 20); p['ra'] = (150, 20); p['look'] = (-1, -0.3)             # hands up to her face
    return p


# ---------- props ----------
def draw_lamp_tripod(ctx, x, y, yw, on, tl=0.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    rot = -0.15*math.cos(yw) + 0.55*tl
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(rot)
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    fw = max(10, 82*math.cos(yw)); fx = 100*math.sin(yw)*0.85
    setc(ctx, hexc('#9b7a22')); rrect(ctx, fx - fw - 8, -62, 2*fw + 16, 124, 10); ctx.fill()
    ctx.restore()
    e = EMIT['ctx']
    if on > 0.02 and e is not None:
        e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(rot)
        setc(e, (1, 0.98, 0.92, 0.95*min(1, on))); rrect(e, fx - fw, -54, 2*fw, 108, 8); e.fill(); e.restore()
    return rot, fx


def beam(ctx, t):
    e = EMIT['ctx']
    if e is None: return
    a0 = ang(t); x0, y0 = LAMP_L; L = lerp(1500, 700, tilt(t))
    e.set_matrix(ctx.get_matrix()); e.save()
    g = cairo.LinearGradient(x0, y0, x0 + L*math.cos(a0), y0 + L*math.sin(a0))
    a = 0.2*power(t)
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, a); g.add_color_stop_rgba(1, 1, 0.97, 0.88, 0)
    e.set_source(g)
    e.move_to(x0, y0)
    for s in (-0.2, 0.2):
        e.line_to(x0 + L*math.cos(a0 + s), y0 + L*math.sin(a0 + s))
    e.close_path(); e.fill(); e.restore()
    if tilt(t) > 0.5:                                    # the hot spot on the floor at Gosha's feet
        e.save(); e.set_matrix(ctx.get_matrix())
        setc(e, (1, 0.97, 0.88, 0.22*power(t)*smooth((tilt(t) - 0.5)/0.5))); ellipse(e, EYE0[0] + 20, EYE0[1] + 60, 150, 55); e.fill(); e.restore()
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


# ---------- the creature ----------
def eyes_pos(t):
    """the eyes in Gosha's shadow; after the hit they shrink and slide to the lamp base"""
    k = smooth((t - T_HIT - 0.3)/1.3)
    return lerp(EYE0[0], LAMP_L[0] + 20, k), lerp(EYE0[1], 1760, k)


def shadow_eyes(ctx, t):
    if t > T_HIT + 1.7: return
    x, y = eyes_pos(t)
    sq = 1 - 0.55*smooth((t - T_HIT)/0.3)                  # squints in the light
    fade = 1 - smooth((t - T_HIT - 1.2)/0.5)
    bl = 0.1 if int(t*2.0) % 7 == 3 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, x + kk*30*sq, y, 15*sq, 7*bl*sq, (1, 1, 0.95, fade))
    e = EMIT['ctx']
    g = 1 - smooth((t - T_HIT)/0.3)
    if g > 0.01 and e is not None:                          # the grin (as ep 25 ended)
        e.set_matrix(ctx.get_matrix()); setc(e, (0.92, 0.9, 0.82, 0.8*g))
        for i in range(-4, 5):
            mx = x + i*11
            e.move_to(mx - 5, y + 26); e.line_to(mx + 5, y + 26); e.line_to(mx, y + 35); e.close_path(); e.fill()


def shadow_blot(ctx, t):
    """the dark blot in Gosha's shadow that hisses and slides away"""
    k = 1 - smooth((t - T_HIT - 1.2)/0.5)
    if k < 0.01: return
    x, y = eyes_pos(t)
    sq = 1 - 0.5*smooth((t - T_HIT)/0.3)
    setc(ctx, (0.0, 0.0, 0.01, 0.6*k)); ellipse(ctx, x, y + 4, 95*sq, 40*sq); ctx.fill()


def hiss_smoke(ctx, t):
    k = t - T_HIT
    if not (0 < k < 1.4): return
    x, y = EYE0
    for i in range(7):
        q = (k*1.1 + i/7) % 1.0
        setc(ctx, (0.07, 0.06, 0.08, 0.45*(1 - q)*(1 - smooth((k - 0.8)/0.6))))
        circle(ctx, x + 70*math.sin(i*2.1) + 30*q, y - 160*q, 20 + 40*q); ctx.fill()


def lamp_shadow(ctx, t):
    """the floodlight's own shadow: a dark patch behind its head, where the light never reaches"""
    k = smooth((t - T_TILT)/1.0)
    if k < 0.01: return
    bx, by = BEHIND
    g = cairo.RadialGradient(bx, by, 10, bx, by, 230)
    g.add_color_stop_rgba(0, 0, 0, 0.01, 0.85*k); g.add_color_stop_rgba(1, 0, 0, 0.01, 0)
    ctx.set_source(g); ellipse(ctx, bx, by, 230, 200); ctx.fill()


def black_arm(ctx, t, rot):
    """a long black arm creeps out from behind the lamp and lays its hand on the glass"""
    k = smooth((t - T_ARM)/ARM_D)
    if k < 0.01: return
    e = EMIT['ctx']
    if e is None: return
    c = smooth((t - T_COVER)/2.0)
    hx0, hy0 = LAMP_L[0] - 60, LAMP_L[1] - 150          # hovering above the head
    cx, cy = LAMP_L[0] + 60, LAMP_L[1] + 10             # on the glass
    hx = lerp(BEHIND[0] - 10, lerp(hx0, cx, c), k); hy = lerp(BEHIND[1] + 20, lerp(hy0, cy, c), k)
    e.save(); e.set_matrix(ctx.get_matrix())
    e.set_line_cap(cairo.LINE_CAP_ROUND); e.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(e, (0.02, 0.015, 0.03, 0.97))
    e.set_line_width(30)
    mx, my = lerp(BEHIND[0], hx, 0.5) - 40, min(BEHIND[1], hy) - 70
    e.move_to(BEHIND[0] - 20, BEHIND[1] + 30); e.curve_to(mx, my, mx + 40, my, hx, hy); e.stroke()
    ellipse(e, hx, hy, 40, 30); e.fill()
    e.set_line_width(11)
    for i in range(5):                                       # long fingers, spread over the glass
        a = -0.9 + i*0.42 + 0.6*c
        L = 95 + 25*math.sin(i*1.7)
        fx, fy = hx + L*math.cos(a), hy + L*math.sin(a)
        e.move_to(hx, hy); e.curve_to(hx + 0.6*L*math.cos(a - 0.2), hy + 0.6*L*math.sin(a - 0.2), fx, fy - 6, fx, fy); e.stroke()
    e.restore()


def creature_face(ctx, t):
    k = smooth((t - T_FACE)/0.6)
    if k < 0.01: return
    bx, by = BEHIND[0] - 10, BEHIND[1] - 40
    bl = 0.1 if int(t*2.2) % 8 == 5 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, bx + kk*34, by, 14, 9*bl*k, (1, 1, 0.95, k))
    e = EMIT['ctx']
    g = smooth((t - T_FACE - 0.5)/0.6)
    if g > 0.01 and e is not None:
        e.save(); e.set_matrix(ctx.get_matrix()); setc(e, (0.92, 0.9, 0.82, 0.85*g))
        for i in range(-5, 6):
            mx = bx + i*10; my = by + 46 + 0.6*abs(i)**1.6*-1
            e.move_to(mx - 5, my); e.line_to(mx + 5, my); e.line_to(mx, my + 11*g); e.close_path(); e.fill()
        e.restore()


def clear_emit(ctx, fn):
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def shadows(ctx, t, gp, vp, vx, vy, ip):
    p = power(t)
    if p < 0.02: return
    off = lerp(-150, -60, tilt(t))
    a = 0.6*min(1, p)
    host_shadow(ctx, 'girl', ip, a, GIRLX, FEET + 40, GIRLX + off*0.8)
    host_shadow(ctx, 'vovan', vp, a, vx, vy, vx + off)
    ga = lerp(0.75, 0.3, tilt(t))*min(1, p)                 # light from above: Gosha's shadow shrinks
    host_shadow(ctx, 'gosha', gp, ga, GX, FEET + 10, GX + lerp(-150, -40, tilt(t)))


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp, gflip = gosha_state(t)
    vx, vy, vp = vovan_pose(t); ip = girl_pose(t)
    shadows(ctx, t, gp, vp, vx, vy, ip)
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    corridor(ctx, t)
    clear_emit(ctx, lambda e: None)
    ctx.restore()
    lamp_shadow(ctx, t)
    shadow_blot(ctx, t)
    whistle_floor(ctx, -30, FEET + 30)
    beam(ctx, t)
    draw_tripod(ctx, 2260, 1790, -1, 0.0)
    shadow_eyes(ctx, t)
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    clear_emit(ctx, lambda c: draw_person(c, 'vovan', vx, vy, KID_S, vp))
    def figs(c):
        draw_person(c, 'gosha', gx, gy, KID_S, gp)
        draw_person(c, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
    figs(ctx)
    hiss_smoke(ctx, t)
    rot, fx = draw_lamp_tripod(ctx, LAMP_L[0], 1790, yaw(t), power(t), tilt(t))
    creature_face(ctx, t)
    black_arm(ctx, t, rot)


def lights(ctx, t):
    pL = power(t); u = tilt(t)
    z = max(ctx.get_matrix().xx, 0.7)
    out = []
    lx, ly = dev(ctx, *LAMP_L)
    out.append((lx, ly, 0.10*pL, LAMP, 1300*z, 40*z))
    out.append((lx, ly, 1.5*pL*(1 - 0.3*u), LAMP, lerp(1700, 1100, u)*z, 0, ang(t), lerp(0.33, 0.5, u)))
    dk = door_lit(t)
    if dk > 0.01:
        bx, by = dev(ctx, 100, 1150)
        out.append((bx, by, 0.28*dk*pL, LAMP, 800*z, 0))
    if u > 0.01:
        bx, by = dev(ctx, EYE0[0] + 20, EYE0[1] + 60)
        out.append((bx, by, 0.35*u*pL, LAMP, 900*z, 0))
    k = 0.01 + 0.07*pL
    return out, (AMB[0] + k, AMB[1] + k*0.97, AMB[2] + k*0.93)


def sh(t, t0, a=5, w=0.5): return a*clamp(1 - abs(t - t0)/w)


# ---------- scenes ----------
def scene1(ctx, t):   # where ep 25 stopped: eyes in Gosha's shadow
    k = smooth(t/4.0)
    begin(ctx, zoom=lerp(2.4, 1.45, k), cx=lerp(EYE0[0] + 10, 560, k), cy=lerp(EYE0[1] - 120, FEET - 380, k), shake=1.0, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene2(ctx, t):   # Gosha: I can't move!
    a = S('02_gosha'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.65, 1.8, k), cx=GX + 20, cy=FEET - 400, shake=1.4, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene3(ctx, t):   # girl: Vovan! shine under his feet!
    a = S('03_girl'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.6, 1.7, k), cx=GIRLX - 120, cy=FEET - 320, shake=1.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene4(ctx, t):   # Vovan tilts the lamp down - the beam hits the shadow
    a = S('04_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.0, 1.15, k), cx=lerp(620, 470, k), cy=lerp(1330, 1400, k), shake=0.6 + sh(t, T_HIT + 0.1, 6), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene5(ctx, t):   # Gosha: let go! where did it go?
    a = S('05_gosha'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.45, 1.55, k), cx=lerp(500, 470, k), cy=FEET - 420, shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene6(ctx, t):   # girl: quiet. where is it darkest now?
    a = S('06_girl'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.6, 1.75, k), cx=GIRLX - 80, cy=FEET - 330, shake=0.4, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene7(ctx, t):   # Vovan: behind the floodlight itself
    a = S('07_vovan'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.4, 1.55, k), cx=lerp(420, 340, k), cy=lerp(FEET - 450, 1260, k), shake=0.6, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene8(ctx, t):   # a black arm creeps out from behind the lamp
    a = S('08_narr'); k = smooth((t - a)/4.2)
    begin(ctx, zoom=lerp(1.6, 1.9, k), cx=lerp(300, 250, k), cy=lerp(1250, 1200, k), shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene9(ctx, t):   # "Good boy, Vovan. Light doesn't shine on itself."
    a = S('09_palych'); k = smooth((t - a)/4.2)
    begin(ctx, zoom=lerp(1.25, 1.4, k), cx=lerp(330, 300, k), cy=lerp(1250, 1230, k), shake=0.5 + sh(t, T_FACE + 0.3, 4), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene10(ctx, t):  # the hand lies on the glass
    a = S('10_narr'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(2.0, 2.3, k), cx=lerp(300, 320, k), cy=lerp(1240, 1270, k), shake=0.7, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene11(ctx, t):  # girl: no! not the light!
    a = S('11_girl'); k = smooth((t - a)/2.4)
    begin(ctx, zoom=lerp(1.5, 1.6, k), cx=GIRLX - 120, cy=FEET - 330, shake=1.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene12(ctx, t):  # and the gym went completely dark
    a = S('12_narr'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.0, 0.9, k), cx=lerp(600, 680, k), cy=lerp(1330, 1300, k), shake=0.5 + sh(t, T_OUT + 0.2, 5), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene13(ctx, t):  # in the dark: only its eyes and grin
    a = S('13_final'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.6, 2.2, k), cx=BEHIND[0] - 10, cy=BEHIND[1] - 10, shake=0.8 + sh(t, a + 1.4, 5, 0.4), t=t)
    world(ctx, t)
    return lights(ctx, t)


NAMES = ['01_narr', '02_gosha', '03_girl', '04_narr', '05_gosha', '06_girl', '07_vovan', '08_narr', '09_palych', '10_narr', '11_girl', '12_narr', '13_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
END = S('13_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 26, 'ЗА ПРОЖЕКТОРОМ'
