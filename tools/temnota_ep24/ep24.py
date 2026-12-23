# ================= episode 24 «Второй прожектор» =================
LAST = '11_palych'
T_RAISE = WT('02_vovan', 'СВИСТОК!', 1) - 0.4     # raises the whistle
T_LIPS = LEND('03_narr') - 0.6                     # whistle to his lips
T_WH = LEND('03_narr') + 0.05                      # the whistle blows
T_WH1 = T_WH + 1.5
T_PULL2 = LT('05_girl') - 0.3                      # the arm pulls harder
T_RUN = LT('06_gosha') + 0.1                       # Gosha runs to the left floodlight
RUN_D = 1.6
T_TURN = WT('07_narr', 'РАЗВЕРНУЛ')                # turns the lamp
TURN_D = 1.3
T_HIT = T_TURN + TURN_D - 0.15                     # the beam hits the doorway
T_BACK = T_HIT + 0.9                               # Vovan runs back into the room
BACK_D = 1.5
T_OFF = WT('10_narr', 'ПОГАС')                     # the second floodlight dies
T_PAL = LT('11_palych') - 1.2                      # Palych's eyes open in the dark behind them


def S(name, d=0.2):
    if name == '12_final': return LEND(LAST) + 0.15
    return LT(name) - d


def power(t):
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    p = 1.0 - 0.8*dip
    if T_WH < t < T_WH1: p -= 0.15*(1 if int(t*14) % 3 == 0 else 0)
    return p


def power_r(t):
    """the right floodlight: flickers and dies at T_OFF"""
    if t < T_OFF - 0.5: return power(t)
    if t < T_OFF + 0.4:
        k = (t - T_OFF + 0.5)/0.9
        return (1 - 0.6*k)*(0.15 if int(t*22) % 3 == 0 else 1.0)
    return 0.0


def turn_u(t): return smooth((t - T_TURN)/TURN_D)


VX0 = 40                 # Vovan at the threshold (end of ep 23)
GX0, GX1 = 540, 440       # Gosha: middle of the hall -> at the left floodlight
GIRLX = 1160
PX, PY, PSC = -150, FLOOR + 34, 0.88
LAMP_L = (290, 1790 - 510)
LAMP_R = (2260, 1790 - 510)
ANG_DOOR = math.atan2(930 - LAMP_L[1], -170 - LAMP_L[0])
BX, BY = 1850, FEET - 50  # where Palych's body stands in the dark behind them


def pull(t):
    """how far the arm has dragged Vovan toward the door (world x offset)"""
    a = 40*smooth(t/5.0) + 90*smooth((t - T_PULL2)/(T_TURN + 0.9 - T_PULL2))
    return a


def released(t): return smooth((t - T_HIT)/0.5)


def vovan_x(t):
    xd = VX0 - pull(min(t, T_HIT))
    return lerp(xd, 640, smooth((t - T_BACK)/BACK_D))


def vovan_state(t):
    x = vovan_x(t); y = FEET + 20
    held = 1 - released(t)
    p = dict(la=(22, 14), ra=(30, 40), look=(1, 0.1), brow=1.0, pale=0.15,
             mouth=max(mouth_env('02_vovan', t), mouth_env('08_vovan', t)))
    if t < T_HIT:
        p['tremble'] = t*0.07; p['sx'] = 6*math.sin(t*9); p['lean'] = 0.1 + 0.03*math.sin(t*5)
        p['la'] = (60 + 10*math.sin(t*4), 30)          # flails toward his friends
        if t > T_PULL2: p['la'] = (110, 10); p['look'] = (1, -0.1)
    if T_RAISE - 0.3 < t < T_LIPS:
        h = smooth((t - T_RAISE + 0.3)/0.5)
        p['ra'] = (lerp(30, 120, h), lerp(40, 40, h)); p['look'] = (1, -0.3)
    if T_LIPS <= t < T_WH1 + 0.6:
        l = smooth((t - T_LIPS)/0.4)*(1 - smooth((t - T_WH1)/0.6))
        a = ik(1, 46, -352)
        p['ra'] = (lerp(120, a[0], l), lerp(40, a[1], l)); p['mouth'] = 0.0
        p['look'] = (-1, 0.1)
    if t > T_WH1 and t < T_HIT:
        p['look'] = (-1, 0.05)                          # stares at the body: it didn't work
    if T_BACK < t < T_BACK + BACK_D:
        p['run'] = (t - T_BACK)*6.0; p['look'] = (1, 0); p['tremble'] = 0.0; p['sx'] = 0.0; p['lean'] = 0.08
    if t > T_BACK + BACK_D:
        p['look'] = (-1, 0); p['brow'] = 0.6; p['ra'] = (24, 30); p['la'] = (22, 14)
    if t > T_OFF - 0.2: p['brow'] = 1.0
    if t > S('11_palych'): p['look'] = (1, 0.05)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); c = cairo.Context(s)
    hx, hy = draw_person(c, 'vovan', x, y, KID_S, p)[1]
    return x, y, p, 1, (hx, hy), held


def gosha_state(t):
    u = smooth((t - T_RUN)/RUN_D)
    x, y = lerp(GX0, GX1, u), FEET + 10
    p = dict(la=(26, 30), ra=(24, 30), look=(-1, 0), brow=1.0, pale=0.3,
             mouth=mouth_env('06_gosha', t))
    flip = 1
    if 0 < u < 1:
        p['run'] = (t - T_RUN)*6.0; flip = -1; p['look'] = (1, 0)
    if t > T_RUN + RUN_D - 0.2:     # hands on the lamp head
        g = smooth((t - T_RUN - RUN_D + 0.2)/0.4)
        tw = turn_u(t)
        a = ik(-1, (LAMP_L[0] - 40 - x)/KID_S, (LAMP_L[1] - 10 + 30*tw - y)/KID_S + 270)
        b = ik(1, (LAMP_L[0] + 70 - 60*tw - x)/KID_S, (LAMP_L[1] + 20 - y)/KID_S + 270)
        p['la'] = (lerp(26, a[0], g), lerp(30, a[1], g)); p['ra'] = (lerp(24, b[0], g), lerp(30, b[1], g))
        p['look'] = (-1, -0.2)
    if t > T_HIT + 0.5: p['look'] = (-1, 0); p['brow'] = 0.8
    if t > T_OFF - 0.2: p['brow'] = 1.0
    if t > S('11_palych') + 0.3: p['look'] = (1, 0.05)
    return x, y, p, flip


def girl_pose(t):
    p = dict(la=(26, 60), ra=(34, 118), look=(-1, 0.1), brow=1.0, pale=0.4,
             mouth=max(mouth_env('05_girl', t), mouth_env('09_girl', t)))
    k = smooth((t - S('05_girl'))/0.3)*(1 - smooth((t - T_HIT - 0.5)/0.6))
    if k > 0: p['la'] = (lerp(26, 100, k), lerp(60, 10, k))           # reaches toward Vovan
    if t > S('11_palych') - 0.3:                                       # turns to the voice behind her
        p['look'] = (1, -0.1); p['la'] = (20, 30); p['ra'] = (lerp(34, 60, smooth((t - S('11_palych'))/0.4)), 100)
    return p


# ---------- props ----------
def draw_lamp_tripod(ctx, x, y, yaw, on):
    """left floodlight; yaw 0 = lens faces the camera, -1.25 = turned to the door"""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(16); setc(ctx, hexc('#2b2d31'))
    for dx in (-80, 0, 80):
        ctx.move_to(x, y - 330); ctx.line_to(x + dx, y); ctx.stroke()
    ctx.move_to(x, y - 330); ctx.line_to(x, y - 450); ctx.stroke()
    setc(ctx, hexc('#1f5c3a')); rrect(ctx, x - 60, y - 66, 120, 66, 8); ctx.fill()
    ctx.save(); ctx.translate(x, y - 510); ctx.rotate(-0.15*math.cos(yaw))
    setc(ctx, hexc('#d7a62c')); rrect(ctx, -100, -70, 200, 140, 14); ctx.fill()
    fw = max(10, 82*math.cos(yaw)); fx = 100*math.sin(yaw)*0.85
    setc(ctx, hexc('#9b7a22')); rrect(ctx, fx - fw - 8, -62, 2*fw + 16, 124, 10); ctx.fill()   # rim
    ctx.restore()
    e = EMIT['ctx']
    if on > 0.02 and e is not None:
        e.set_matrix(ctx.get_matrix()); e.save(); e.translate(x, y - 510); e.rotate(-0.15*math.cos(yaw))
        setc(e, (1, 0.98, 0.92, 0.95*on)); rrect(e, fx - fw, -54, 2*fw, 108, 8); e.fill(); e.restore()


def beam(ctx, t):
    """visible haze of the turned floodlight"""
    u = turn_u(t); e = EMIT['ctx']
    if u < 0.05 or e is None: return
    ang = lerp(-0.25, ANG_DOOR, u)
    x0, y0 = LAMP_L
    L = 900
    e.set_matrix(ctx.get_matrix()); e.save()
    g = cairo.LinearGradient(x0, y0, x0 + L*math.cos(ang), y0 + L*math.sin(ang))
    a = 0.22*u*power(t)
    g.add_color_stop_rgba(0, 1, 0.97, 0.88, a); g.add_color_stop_rgba(1, 1, 0.97, 0.88, 0)
    e.set_source(g)
    e.move_to(x0, y0)
    for s in (-0.22, 0.22):
        e.line_to(x0 + L*math.cos(ang + s), y0 + L*math.sin(ang + s))
    e.close_path(); e.fill(); e.restore()


def corridor(ctx, t):
    """the corridor behind the door, seen once the beam hits it"""
    k = smooth((t - T_HIT)/0.4)
    if k < 0.01: return
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.clip()
    setc(ctx, mix(hexc('#040405'), hexc('#4a453d'), k)); ctx.rectangle(-430, FLOOR - 860, 480, 860); ctx.fill()
    setc(ctx, mix(hexc('#040405'), hexc('#38342e'), k)); ctx.rectangle(-300, FLOOR - 620, 240, 500); ctx.fill()     # far end, darker
    setc(ctx, mix(hexc('#040405'), hexc('#6b5a45'), k))
    ctx.move_to(-430, FLOOR); ctx.line_to(-300, FLOOR - 120); ctx.line_to(-60, FLOOR - 120); ctx.line_to(50, FLOOR); ctx.close_path(); ctx.fill()
    setc(ctx, mix(hexc('#040405'), hexc('#5c564c'), k))
    ctx.move_to(-430, FLOOR - 860); ctx.line_to(-300, FLOOR - 620); ctx.line_to(-300, FLOOR - 120); ctx.line_to(-430, FLOOR); ctx.close_path(); ctx.fill()
    setc(ctx, mix(hexc('#040405'), hexc('#2a2622'), k)); ctx.rectangle(-250, FLOOR - 560, 130, 430); ctx.fill()         # a classroom door far away
    ctx.restore()


def floor_arm(ctx, t, tx, ty, g, grip=1.0):
    """long black arm from the doorway along the floor, gripping his shadow at his feet"""
    x0, y0 = 10, FLOOR + 20
    ex, ey = lerp(x0, tx, g), lerp(y0, ty, g)
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, (0.02, 0.018, 0.03, 0.97))
    w = 40 + 4*math.sin(t*11)
    ctx.set_line_width(w)
    ctx.move_to(x0 - 60, y0 - 30); ctx.curve_to(x0 + 10, y0 + 120*g, ex - 140*g, ey - 30*g, ex, ey); ctx.stroke()
    ctx.set_line_width(14)
    for f in (-0.9, -0.3, 0.3, 0.9):
        a = f*lerp(1.0, 0.55, grip)
        L = 70*g
        mx, my = ex + L*math.cos(a)*0.8, ey + L*math.sin(a)*0.8
        ctx.move_to(ex, ey); ctx.line_to(mx, my)
        ctx.line_to(mx + 30*g*math.cos(a + 1.3*grip), my + 30*g*math.sin(a + 1.3*grip)); ctx.stroke()
    ctx.restore()


def smoke(ctx, t, x, y):
    """the arm hisses in the light"""
    k = t - T_HIT
    if not (0 < k < 1.6): return
    for i in range(7):
        q = (k*1.4 + i/7) % 1.0
        setc(ctx, (0.75, 0.73, 0.7, 0.35*(1 - q)*(1 - smooth((k - 1.0)/0.6))))
        circle(ctx, x + 30*math.sin(i*2.1 + k*3) - 40*q, y - 160*q, 18 + 40*q); ctx.fill()


def body(ctx, t):
    hit = smooth((t - T_HIT)/0.25)
    gone = smooth((t - T_HIT - 0.3)/1.1)
    if gone > 0.99: return
    mo = mouth_env('04_palych', t)
    x = PX - 420*gone
    face = ik(1, 40, -430); face2 = ik(-1, -40, -430)
    hold = smooth((t - S('04_palych') - 0.4)/0.5)*(1 - hit)           # beckons: "come to me"
    ra = (lerp(lerp(10, 70, hold), face[0], hit), lerp(lerp(8, 30, hold), face[1], hit))
    la = (lerp(8, face2[0], hit), lerp(5, face2[1], hit))
    laugh = 4*math.sin(t*30)*mouth_env('04_palych', t)
    draw_person(ctx, 'palych', x, PY + laugh, PSC, dict(la=la, ra=ra, look=(0.6, 0.1), copy=1.0, lean=-0.15*hit,
                                                    eyes_glow=0.7, smile=1.0 - 0.6*hit, mouth=mo, brow=-0.4 + 1.2*hit,
                                                    pale=0.75, lid=0.9*hit))


def eyes_behind(ctx, t):
    hide = smooth((t - T_HIT)/0.3)
    if hide > 0.99: return
    pts = ((-385, 640, 1.0), (-22, 600, 1.1), (-372, 860, 0.9), (8, 820, 1.0), (-290, 545, 0.9), (-100, 535, 1.0), (-392, 1060, 1.0), (14, 1030, 0.9),
           (-400, 740, 0.8), (5, 700, 0.9), (-405, 960, 0.8), (-330, 470, 0.8), (-60, 455, 0.8), (-410, 1180, 0.9), (20, 1160, 0.8))
    for i, (ex, ey, sz) in enumerate(pts):
        bl = 0.1 if (int(t*3 + i*1.7) % 11 == 0) else 1.0
        for kk in (-1, 1): emit_ellipse(ctx, ex + kk*17*sz, ey, 11*sz, 11*sz*bl*(1 - hide), (1, 1, 0.94, 1))


def palych_dark(ctx, t):
    """Palych's body in the dark behind them: only the eyes and the grin are seen"""
    k = smooth((t - T_PAL)/0.8)
    if k < 0.01: return
    s = PSC
    mo = mouth_env('11_palych', t)
    lean = 0.08*smooth((t - S('12_final'))/2.0)
    ctx.save(); ctx.translate(BX, BY); ctx.rotate(-lean); ctx.translate(-BX, -BY)
    ctx.push_group()
    draw_person(ctx, 'palych', BX, BY, s, dict(la=(8, 5), ra=(10, 8), look=(-0.7, 0.1), copy=1.0, smile=1.0, mouth=mo,
                                               brow=-0.4, pale=0.75))
    g = ctx.pop_group()
    ctx.set_source(g); ctx.paint_with_alpha(k)
    ctx.restore()
    hx, hy = BX + math.sin(lean)*(-700*s), BY - 700*s
    bl = 0.1 if int(t*2.3) % 9 == 4 else 1.0
    for kk in (-1, 1):
        emit_ellipse(ctx, hx + kk*48*s - 4, hy + 5*s, 8, 8*bl, (1, 1, 0.95, k))
    e = EMIT['ctx']
    if e is not None:      # the grin
        e.set_matrix(ctx.get_matrix()); w = 74*s; my = hy + 72*s
        setc(e, (0.9, 0.88, 0.8, 0.75*k))
        for i in range(-3, 4):
            e.move_to(hx + i*w/4.5 - 5*s, my); e.line_to(hx + i*w/4.5 + 5*s, my); e.line_to(hx + i*w/4.5, my + 10*s); e.close_path(); e.fill()


def whistle_waves(ctx, hx, hy, t):
    if not (T_WH < t < T_WH1 + 0.3): return
    e = EMIT['ctx']
    if e is None: return
    e.set_matrix(ctx.get_matrix()); e.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(5):
        k = ((t - T_WH)*2.2 + i/5) % 1.0
        a = (1 - k)*0.8*(1 - smooth((t - T_WH1)/0.3))
        r = 40 + 420*k
        e.set_line_width(10*(1 - k) + 3); setc(e, (1, 1, 0.95, a))
        e.new_sub_path(); e.arc(hx, hy, r, math.pi - 0.6, math.pi + 0.6); e.stroke()


def shadows(ctx, t, gx, gy, gp, ip, vx, vy, vp, held):
    u = turn_u(t); pr = power_r(t)
    off = lerp(130, -130, u)
    a = 0.6*lerp(1.0, pr, u)
    host_shadow(ctx, 'girl', ip, a, GIRLX, FEET + 40, GIRLX + off)
    gq = dict(gp); gq.pop('run', None)
    host_shadow(ctx, 'gosha', gq, a, gx, gy, gx + off)
    vq = dict(vp); vq['tremble'] = 0.0; vq['sx'] = 0.0; vq.pop('run', None)
    if held > 0.01:            # his own shadow, gripped and dragged toward the door
        host_shadow(ctx, 'vovan', vq, 0.75, vx, vy, vx + 60 - 40*smooth((t - T_PULL2)/2))
    else:
        host_shadow(ctx, 'vovan', vq, a, vx, vy, vx + off)


def clear_emit(ctx, fn):
    """erase the glow layer under a figure that stands in front of glowing eyes"""
    e = EMIT['ctx']
    if e is None: return
    e.save(); e.set_matrix(ctx.get_matrix()); e.set_operator(cairo.OPERATOR_CLEAR)
    fn(e); e.restore()


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp, gflip = gosha_state(t)
    vx, vy, vp, vflip, vh, held = vovan_state(t)
    ip = girl_pose(t)
    shadows(ctx, t, gx, gy, gp, ip, vx, vy, vp, held)
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    corridor(ctx, t)
    eyes_behind(ctx, t)
    body(ctx, t)
    clear_emit(ctx, lambda e: body(e, t))
    ctx.restore()
    if held > 0.01:
        floor_arm(ctx, t, vx + 70, vy - 40, held)
    smoke(ctx, t, vx + 20, vy - 20)
    palych_dark(ctx, t)
    person_flip(ctx, 'gosha', gx, gy, KID_S, gflip, gp)
    draw_person(ctx, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    lips = T_LIPS < t < T_WH1 + 0.6
    if lips:
        front_arm(ctx, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
    if t < T_HIT + 0.2:
        whistle_hand(ctx, vh[0] + 4, vh[1] - 4, 0.8, cord=not lips)
    elif t < T_BACK + 0.2:        # drops the whistle when he is freed: it lies on the floor
        pass
    def _vov(e):
        draw_person(e, 'vovan', vx, vy, KID_S, vp)
        if lips: front_arm(e, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
    clear_emit(ctx, _vov)
    if t >= T_HIT + 0.2:
        whistle_floor(ctx, VX0 - pull(T_HIT) + 60, FEET + 30)
    whistle_waves(ctx, vh[0] - 20, vh[1] - 10, t)
    draw_lamp_tripod(ctx, *((LAMP_L[0], 1790)), lerp(0.35, -1.25, turn_u(t)), power(t))
    draw_tripod(ctx, LAMP_R[0], 1790, -1, power_r(t))
    beam(ctx, t)


def lights(ctx, t, door=0.0):
    pL, pR, u = power(t), power_r(t), turn_u(t)
    z = max(ctx.get_matrix().xx, 0.7)
    out = []
    lx, ly = dev(ctx, *LAMP_L)
    out.append((lx, ly, 0.27*pL*(1 - 0.6*u), LAMP, 1300*z, 110*z*(1 - u)))
    if u > 0.01:
        ang = lerp(-0.25, ANG_DOOR, u)
        out.append((lx, ly, 1.5*pL*u, LAMP, 1500*z, 0, ang, 0.33))
    rx, ry = dev(ctx, *LAMP_R)
    out.append((rx, ry, 0.27*pR, LAMP, 1300*z, 110*z*pR))
    fx, fy = dev(ctx, 950, 900)
    out.append((fx, fy, 0.10*pR, LAMP, 1500, 0))
    if door > 0:
        dx, dy = dev(ctx, -150, 1000)
        out.append((dx, dy, door*(1 - u), LAMP, 700, 0))
    if u > 0.01:          # light bouncing back from the lit doorway
        bx, by = dev(ctx, 100, 1150)
        out.append((bx, by, 0.28*u*pL, LAMP, 800*z, 0))
    k = 0.045 + 0.155*pR + 0.05*pL
    return out, (AMB[0] + k, AMB[1] + k*0.97, AMB[2] + k*0.93)


def WH_SHAKE(t): return 6*clamp(1 - abs(t - T_WH - 0.4)/0.7)
def HIT_SHAKE(t): return 7*clamp(1 - abs(t - T_HIT - 0.2)/0.5)


# ---------- scenes ----------
def scene1(ctx, t):   # where ep 23 stopped: the arm holds his shadow and drags him toward the door
    k = smooth(t/5.6)
    begin(ctx, zoom=lerp(1.25, 1.1, k), cx=lerp(120, 60, k), cy=lerp(1170, 1130, k), shake=1.2, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.3)


def scene2(ctx, t):   # "the whistle!"
    a = S('02_vovan'); k = smooth((t - a)/2.6)
    vx = vovan_x(t)
    begin(ctx, zoom=lerp(1.85, 2.05, k), cx=vx + 60, cy=FEET - 440, shake=1.2, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.2)


def scene3(ctx, t):   # he blows it as hard as he can ... and the body doesn't even flinch
    a = S('03_narr'); k = smooth((t - a)/4.0)
    vx = vovan_x(t)
    begin(ctx, zoom=lerp(1.5, 1.3, k), cx=lerp(vx + 40, vx - 60, k), cy=lerp(FEET - 420, 1050, k), shake=0.6 + WH_SHAKE(t), t=t)
    world(ctx, t)
    return lights(ctx, t, 0.3)


def scene4(ctx, t):   # "second time it doesn't work. I got used to it."
    a = S('04_palych'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.5, 1.7, k), cx=lerp(-120, -110, k), cy=lerp(900, 880, k), shake=0.6, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.35)


def scene5(ctx, t):   # the girl: it's dragging him! Gosha, the floodlight!
    a = S('05_girl'); k = smooth((t - a)/3.4)
    begin(ctx, zoom=lerp(1.75, 1.9, k), cx=GIRLX - 30, cy=FEET - 330, shake=1.6, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene6(ctx, t):   # Gosha runs to the floodlight, Vovan is dragged to the door
    a = S('06_gosha'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.0, 1.08, k), cx=lerp(380, 320, k), cy=1170, shake=1.4, t=t)
    world(ctx, t)
    return lights(ctx, t, 0.25)


def scene7(ctx, t):   # he turns the floodlight right at the door
    a = S('07_narr'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.15, 1.0, k), cx=lerp(260, 180, k), cy=lerp(1180, 1150, k), shake=0.6 + HIT_SHAKE(t), t=t)
    world(ctx, t)
    return lights(ctx, t, 0.25)


def scene8(ctx, t):   # "let go! I can walk!"
    a = S('08_vovan'); k = smooth((t - a)/3.4)
    vx = vovan_x(t)
    begin(ctx, zoom=lerp(1.5, 1.65, k), cx=lerp(500, vx + 40, k), cy=FEET - 430, shake=0.5, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene9(ctx, t):   # "...and where is Palych?" - the lit doorway is empty
    a = S('09_girl'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.35, 1.55, k), cx=lerp(-100, -170, k), cy=lerp(980, 940, k), shake=0.4, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene10(ctx, t):  # wide: the door is empty ... and the second floodlight dies behind them
    a = S('10_narr'); k = smooth((t - a)/4.8)
    begin(ctx, zoom=lerp(0.9, 0.82, k), cx=lerp(700, 1150, k), cy=lerp(1120, 1080, k), shake=0.5 + 4*clamp(1 - abs(t - T_OFF - 0.3)/0.4), t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene11(ctx, t):  # "I'm here, kids."
    a = S('11_palych'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.0, 1.15, k), cx=lerp(1400, 1600, k), cy=lerp(1120, 1080, k), shake=0.8, t=t)
    world(ctx, t)
    return lights(ctx, t)


def scene12(ctx, t):  # close: the eyes and the grin in the dark
    a = S('12_final'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.5, 2.1, k), cx=BX, cy=lerp(1100, 1060, k), shake=1.0 + 5*clamp(1 - abs(t - a - 1.2)/0.4), t=t)
    world(ctx, t)
    return lights(ctx, t)


NAMES = ['01_narr', '02_vovan', '03_narr', '04_palych', '05_girl', '06_gosha', '07_narr', '08_vovan', '09_girl', '10_narr', '11_palych', '12_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = S('12_final') + 4.6
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 24, 'ВТОРОЙ ПРОЖЕКТОР'
