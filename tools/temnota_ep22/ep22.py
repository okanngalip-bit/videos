# ================= episode 22 «Обмен» =================
LAST = '12_girl'
T_STEP = WT('02_gosha', 'СВЕТ!') - 0.1          # Gosha steps toward the door
T_GIVE = WT('03_palych', 'ОТДАЙ') - 0.1          # the body holds out its hand
T_PUSH = WT('06_narr', 'ЧЁРНЫЕ')                  # the shadow is pushed out of the doorway
T_WALK = WT('10_narr', 'И') - 0.1
T_REACH = WT('10_narr', 'ПРОТЯНУЛ')
T_TOUCH = WT('11_vovan', 'СВИСТОК.') + 0.2


def S(name, d=0.2):
    if name == '13_final': return LEND(LAST) + 0.1
    return LT(name) - d


def power(t):
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    p = 1.0 - 0.8*dip
    if t > S('13_final'): p -= 0.25*smooth((t - S('13_final'))/2) + (0.15 if int(t*9) % 5 == 0 else 0)
    return p


VX0, VX1 = 690, 1005
GX0, GX1 = 915, 540
GIRLX = 1160
PX, PY, PSC = -190, FLOOR + 34, 0.88
SHX0, SHX1 = -40, 175          # Vovan's own shadow, pushed out onto the wall by the door


def girl_pose(t, extra=None):
    hide = smooth((t - WT('04_girl', 'НЕ'))/0.3)
    look = (-1, 0)
    if t > S('10_narr') + 0.5: look = (-1, 0.1)
    p = dict(la=(26, 60), ra=(34, 118), look=look, brow=1.0, pale=0.4,
             mouth=max(mouth_env('04_girl', t), mouth_env('12_girl', t)))
    if extra: p.update(extra)
    return p


def _girl_hand(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); c = cairo.Context(s)
    return draw_person(c, 'girl', GIRLX, FEET + 40, GIRL_S, girl_pose(t))[0]


def gosha_state(t):
    u = smooth((t - T_STEP)/0.9)
    x = lerp(GX0, GX1, u); y = FEET + 10
    p = dict(la=(26, 30), ra=(24, 30), look=(-1, -0.1), brow=1.0, pale=0.3, mouth=mouth_env('02_gosha', t))
    if 0 < u < 1: p['run'] = (t - T_STEP)*11
    pt = smooth((t - WT('02_gosha', 'ОНО') + 0.2)/0.3)*(1 - smooth((t - S('03_palych') - 0.6)/0.5))
    p['la'] = (lerp(26, 95, pt), lerp(30, 8, pt))      # points at the door
    if t > S('07_vovan'): p['look'] = (1, 0)
    if t > S('10_narr') + 1.0: p['look'] = (1, 0.1)
    return x, y, p


def vovan_state(t):
    w = smooth((t - T_WALK)/1.6)
    x = lerp(VX0, VX1, w); y = FEET + 20
    p = dict(la=(22, 14), ra=(22, 40), look=(-1, 0), brow=1.0, pale=0.85, tremble=t*0.05 if t > S('10_narr') else 0.0,
             mouth=max(mouth_env('07_vovan', t), mouth_env('11_vovan', t)))
    if 0 < w < 1: p['run'] = (t - T_WALK)*4.5
    if t > T_REACH - 0.6: p['look'] = (1, 0.2)
    r = smooth((t - T_REACH)/(T_TOUCH - T_REACH))
    if r > 0:
        hx, hy = _girl_hand(t)
        tx, ty = (hx - 30 - x)/KID_S, (hy - y)/KID_S + 270
        a = ik(1, tx, ty)
        p['ra'] = (lerp(22, a[0], r), lerp(40, a[1], r))
    return x, y, p


def own_shadow(ctx, t, squeeze=0.0):
    """Vovan's own shadow, held by two long black arms from the dark doorway"""
    if t < T_PUSH - 0.2: return
    u = smooth((t - T_PUSH)/1.4)
    X = lerp(SHX0, SHX1, u)
    wr = math.sin(t*5.3)*(6 + 10*squeeze)
    talk = mouth_env('08_vshadow', t)
    pose = dict(la=(20 + wr + 30*talk, 30), ra=(20 - wr + 30*talk, 30), look=(1, 0), lean=0.04*math.sin(t*3.1) + 0.05*talk)
    as_shadow(ctx, 'vovan', X, FLOOR, SH_S, pose, 0.8)
    # the arms that hold it
    ctx.save(); ctx.rectangle(-900, GTOP - 100, 4400, FLOOR - GTOP + 100); ctx.clip()
    setc(ctx, (0.02, 0.018, 0.03, 0.9)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for k, (yy, dy) in enumerate(((FLOOR - 560*SH_S, 0), (FLOOR - 440*SH_S, 40))):
        bx = X - 60 + 120*k; by = yy + 8*math.sin(t*4 + k)
        ctx.set_line_width(30)
        ctx.move_to(40, yy - 60 + dy); ctx.curve_to(70, yy - 160, bx - 80, by - 130, bx, by - 10); ctx.stroke()
        ctx.set_line_width(12)
        for f in (-0.6, 0, 0.6):
            ctx.move_to(bx, by - 10); ctx.line_to(bx + 46*math.sin(1.2 + f + 0.2*squeeze), by - 10 + 46*math.cos(1.2 + f)); ctx.stroke()
    ctx.restore()


def body(ctx, t):
    k = smooth((t - T_GIVE)/0.5)*(1 - smooth((t - S('04_girl') - 0.2)/0.5))
    sm = max(smooth((t - WT('05_palych', 'ТОГДА'))/0.5)*(1 - smooth((t - S('06_narr') - 0.6)/0.6)),
             smooth((t - WT('09_palych', 'РЕШАЙ,'))/0.5), smooth((t - S('13_final'))/0.4))
    mo = max(mouth_env('03_palych', t), mouth_env('05_palych', t), mouth_env('09_palych', t))
    draw_person(ctx, 'palych', PX, PY, PSC, dict(la=(8, 5), ra=(lerp(10, 82, k), lerp(8, 22, k)), look=(0.5, 0.1), copy=1.0,
                                                  eyes_glow=0.7, smile=sm, mouth=mo*(1 - 0.6*sm), brow=-0.3, pale=0.75))
    if sm < 0.5:
        ctx.save(); ctx.translate(PX, PY); ctx.scale(PSC, PSC); ctx.translate(0, -270)
        setc(ctx, hexc('#4a4644')); rrect(ctx, -52, -388, 104, 22, 10); ctx.fill(); ctx.restore()


def eyes_behind(ctx, t):
    more = smooth((t - S('13_final') - 0.6)/0.8)
    pts = ((-385, 640, 1.0), (-22, 600, 1.1), (-372, 860, 0.9), (8, 820, 1.0), (-290, 545, 0.9), (-100, 535, 1.0), (-392, 1060, 1.0), (14, 1030, 0.9))
    extra = ((-400, 740, 0.8), (5, 700, 0.9), (-405, 960, 0.8))
    for i, (ex, ey, sz) in enumerate(pts + extra):
        o = 1.0 if i < len(pts) else smooth(more*len(extra) - (i - len(pts)))
        bl = 0.1 if (int(t*3 + i*1.7) % 11 == 0) else 1.0
        if o > 0.01:
            for kk in (-1, 1): emit_ellipse(ctx, ex + kk*17*sz, ey, 11*sz, 11*sz*o*bl, (1, 1, 0.94, 1))


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp = gosha_state(t); vx, vy, vp = vovan_state(t)
    ip = girl_pose(t)
    shadow_of(ctx, 'girl', GIRLX, FEET + 40, GIRLX + 140, ip)
    shadow_of(ctx, 'gosha', gx, gy, gx + 130, dict(gp))
    sq = smooth((t - S('09_palych'))/0.5)
    own_shadow(ctx, t, sq)
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    eyes_behind(ctx, t)
    body(ctx, t)
    ctx.restore()
    draw_person(ctx, 'vovan', vx, vy, KID_S, vp)
    if t > S('10_narr') + 0.4:
        breath(ctx, vx + 70, vy - 445, t, S('10_narr') + 0.5 + 1.6*int((t - S('10_narr') - 0.5)/1.6), 0.8)
    person_flip(ctx, 'gosha', gx, gy, KID_S, -1 if 0 < smooth((t - T_STEP)/0.9) < 1 else 1, gp)
    h = draw_person(ctx, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
    whistle_hand(ctx, h[0][0] + 10, h[0][1] - 6, 0.8)
    if t > T_REACH:            # Vovan's reaching arm goes in front of the girl
        front_arm(ctx, 'vovan', vx, vy, KID_S, vp['ra'], 0.85)
    if t > T_TOUCH - 0.05:      # Vovan's fingers over the whistle, drawn on top
        setc(ctx, mix(SKIN, SKIN_PALE, 0.85)); circle(ctx, h[0][0] - 20, h[0][1] - 4, 24); ctx.fill()
    tripods(ctx, t)


DOOR_CAM = (-150, 960)


def door_light(ctx, t):
    lx, ly = dev(ctx, -150, 1000)
    return gym_light(ctx, t, [(lx, ly, 0.32, LAMP, 700, 0)])


# ---------- scenes ----------
def scene1(ctx, t):   # exactly where episode 21 stopped: the body in the doorway
    k = smooth(t/4.5)
    begin(ctx, zoom=lerp(0.85, 0.95, k), cx=lerp(420, 330, k), cy=lerp(1050, 1020, k), shake=0.8, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene2(ctx, t):   # Gosha: it can't come into the light
    a = S('02_gosha'); k = smooth((t - a)/2.5)
    gx = gosha_state(t)[0]
    begin(ctx, zoom=1.3, cx=lerp(gx + 60, 380, k), cy=FEET - 420, shake=1.2, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene3(ctx, t):   # the body talks, holds out its hand
    a = S('03_palych'); k = smooth((t - a)/5)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=lerp(-120, -60, k), cy=lerp(930, 900, k), shake=0.6, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene4(ctx, t):   # the girl
    a = S('04_girl'); k = smooth((t - a)/1.4)
    begin(ctx, zoom=lerp(1.9, 2.0, k), cx=GIRLX - 20, cy=FEET - 330, shake=1.5, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene5(ctx, t):   # "then let's trade"
    a = S('05_palych'); k = smooth((t - a)/3.6)
    begin(ctx, zoom=lerp(1.7, 2.0, k), cx=-170, cy=lerp(850, 800, k), shake=0.6, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene6(ctx, t):   # the black arms push Vovan's shadow out of the dark
    a = S('06_narr'); k = smooth((t - a)/5.5)
    begin(ctx, zoom=lerp(1.25, 1.05, k), cx=lerp(-60, 120, k), cy=lerp(1000, 960, k), shake=0.8 + 3*clamp(1 - abs(t - T_PUSH - 0.6)/0.4), t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene7(ctx, t):   # Vovan recognises it
    a = S('07_vovan'); k = smooth((t - a)/2.4)
    vx = vovan_state(t)[0]
    begin(ctx, zoom=lerp(1.8, 1.95, k), cx=vx - 40, cy=FEET - 400, shake=1.2, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene8(ctx, t):   # the shadow whispers
    a = S('08_vshadow'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.3, 1.4, k), cx=SHX1 + 20, cy=lerp(830, 800, k), shake=0.6, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene9(ctx, t):   # the deal
    a = S('09_palych'); k = smooth((t - a)/4)
    begin(ctx, zoom=lerp(1.15, 1.35, k), cx=lerp(0, -20, k), cy=lerp(980, 940, k), shake=0.8, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene10(ctx, t):  # Vovan, frozen, walks to the girl and reaches out
    a = S('10_narr'); k = smooth((t - a)/6.5)
    begin(ctx, zoom=lerp(1.5, 1.3, k), cx=lerp(760, 1020, k), cy=FEET - 380, shake=0.6, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene11(ctx, t):  # "give me the whistle"
    a = S('11_vovan'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.75, 2.1, k), cx=lerp(1080, 1100, k), cy=lerp(FEET - 380, FEET - 340, k), shake=1.0, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene12(ctx, t):  # "Vovan... no!"
    a = S('12_girl'); k = smooth((t - a)/2.2)
    begin(ctx, zoom=lerp(1.9, 2.05, k), cx=GIRLX - 40, cy=FEET - 340, shake=1.5, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene13(ctx, t):  # the body smiles, more eyes open behind it
    a = S('13_final'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.2, 1.7, k), cx=lerp(-60, -180, k), cy=lerp(950, 870, k), shake=1.0 + 5*clamp(1 - abs(t - a - 0.9)/0.4), t=t)
    world(ctx, t)
    return door_light(ctx, t)


NAMES = ['01_narr', '02_gosha', '03_palych', '04_girl', '05_palych', '06_narr', '07_vovan', '08_vshadow', '09_palych', '10_narr', '11_vovan', '12_girl', '13_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12, scene13]
END = S('13_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 22, 'ОБМЕН'
