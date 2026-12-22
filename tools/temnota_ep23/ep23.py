# ================= episode 23 «Свисток у порога» =================
LAST = '11_vovan'
T_TAKE = WT('03_narr', 'ВЗЯЛ')                    # the girl lets go, Vovan takes the whistle
T_WALK = WT('03_narr', 'СВИСТОК') + 0.3           # Vovan walks to the door
WALK_D = 3.4
T_HOLD = WT('06_narr', 'ПРОТЯНУЛ')                # holds the whistle out to the body
T_LIPS = WT('06_narr', 'ПОДНЁС')                  # whistle to his lips
T_WH = LEND('06_narr') + 0.08                      # the whistle blows
T_WH1 = T_WH + 1.05
T_SLIDE = LT('07_vshadow') - 0.1                  # the freed shadow slides to his feet
T_ATTACH = WT('07_vshadow', 'ТЕБЕ!') + 0.3
T_TURN = LT('08_vovan') - 0.2
T_GRAB = WT('10_palych', 'ЗА')                    # a long black arm grabs his shadow


def S(name, d=0.2):
    if name == '12_final': return LEND(LAST) + 0.1
    return LT(name) - d


def power(t):
    dip = max(0.0, math.sin(t*2.1)*math.sin(t*17.0) - 0.74)
    p = 1.0 - 0.8*dip
    if T_WH < t < T_WH1: p -= 0.25*(1 if int(t*14) % 3 == 0 else 0)
    if t > S('12_final'): p -= 0.25*smooth((t - S('12_final'))/2) + (0.15 if int(t*9) % 5 == 0 else 0)
    return p


VX0, VX1 = 1005, 40
GX = 540
GIRLX = 1160
PX, PY, PSC = -190, FLOOR + 34, 0.88
SHX1 = 175          # Vovan's own shadow, held on the wall by the door (end of ep 22)


def girl_pose(t):
    look = (-1, 0.1)
    if t > T_WALK + 1.0: look = (-1, 0)
    p = dict(la=(26, 60), ra=(34, 118), look=look, brow=1.0, pale=0.4, mouth=mouth_env('01_girl', t))
    let = smooth((t - T_TAKE + 0.4)/0.4)
    p['la'] = (lerp(26, 70, let), lerp(60, 40, let))      # opens her hand, reaches after him
    if t > T_WALK + 1.5: p['la'] = (lerp(70, 30, smooth((t - T_WALK - 1.5)/0.8)), 40)
    return p


def walk_u(t): return smooth((t - T_WALK)/WALK_D)


def vovan_state(t):
    """x, y, pose, flip, hand_world (right hand)"""
    u = walk_u(t)
    x = lerp(VX0, VX1, u); y = FEET + 20
    warm = smooth((t - T_ATTACH)/1.2)
    p = dict(la=(22, 14), ra=(22, 40), look=(-1, 0), brow=1.0, pale=lerp(0.85, 0.15, warm),
             mouth=max(mouth_env('02_vovan', t), mouth_env('08_vovan', t), mouth_env('11_vovan', t)))
    flip = 1
    if t < T_TAKE + 0.5:            # still reaching for the whistle in the girl's hand (end of ep 22)
        r = 1 - smooth((t - T_TAKE)/0.5)
        hx, hy = _girl_hand(t)
        tx, ty = (hx - 30 - x)/KID_S, (hy - y)/KID_S + 270
        a = ik(1, tx, ty)
        p['ra'] = (lerp(40, a[0], r), lerp(30, a[1], r)); p['look'] = (1, 0.2)
        if t < S('02_vovan') + 0.3: p['look'] = (1, 0.2)
        else: p['look'] = (1, 0.0)
    elif t < T_TURN:                # walks left to the door, then faces it
        flip = -1
        p['look'] = (1, 0.05); p['ra'] = (40, 30)
        if 0 < u < 1: p['run'] = (t - T_WALK)*5.0; p['look'] = (1, 0)
        if t > T_HOLD - 0.3:
            h = smooth((t - T_HOLD + 0.3)/0.6)
            p['ra'] = (lerp(40, 92, h), lerp(30, 4, h))
        if t > T_LIPS - 0.2:
            l = smooth((t - T_LIPS + 0.2)/0.6)
            a = ik(1, 46, -352)
            p['ra'] = (lerp(p['ra'][0], a[0], l), lerp(p['ra'][1], a[1], l))
            p['mouth'] = 0.0
        if t > T_WH1:
            l = smooth((t - T_WH1)/0.5)
            a = ik(1, 46, -352)
            p['ra'] = (lerp(a[0], 30, l), lerp(a[1], 40, l))
    else:                           # turns to his friends, warm again
        p['look'] = (1, -0.05); p['ra'] = (30, 40); p['brow'] = lerp(1.0, 0.3, warm)
        if t > S('09_gosha'): p['brow'] = 1.0; p['look'] = (1, 0)
        if t > T_GRAB: p['look'] = (-1, 0.15); p['brow'] = 1.0
        if t > S('11_vovan'):
            p['tremble'] = t*0.07; p['look'] = (1, 0.1)
            p['sx'] = 6*math.sin(t*9)          # tries to move his legs
    # right hand in world space
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); c = cairo.Context(s)
    hx, hy = draw_person(c, 'vovan', x, y, KID_S, p)[1]
    if flip < 0: hx = 2*x - hx
    return x, y, p, flip, (hx, hy)


def _girl_hand(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); c = cairo.Context(s)
    return draw_person(c, 'girl', GIRLX, FEET + 40, GIRL_S, girl_pose(t))[0]


def gosha_state(t):
    x, y = GX, FEET + 10
    p = dict(la=(26, 30), ra=(24, 30), look=(-1, -0.1), brow=1.0, pale=0.3,
             mouth=max(mouth_env('04_gosha', t), mouth_env('09_gosha', t)))
    if t < T_WALK + 1.2: p['look'] = (1, 0)
    for a in (S('04_gosha'), S('09_gosha')):          # reaches toward Vovan when he shouts
        k = smooth((t - a)/0.3)*(1 - smooth((t - a - 2.8)/0.5))
        if k > 0: p['la'] = (lerp(26, 95, k), lerp(30, 8, k))
    return x, y, p


def held_shadow(ctx, t):
    """Vovan's own shadow: held by two long black arms (ep 22) -> freed by the whistle -> slides to his feet"""
    if t > T_ATTACH + 0.4: return
    rel = smooth((t - T_WH - 0.3)/0.5)                    # the arms let go
    sl = smooth((t - T_SLIDE)/(T_ATTACH - T_SLIDE))       # slides along the wall to him
    vx = vovan_state(t)[0]
    X = lerp(SHX1, vx + 130, sl)
    fade = 1 - smooth((t - T_ATTACH)/0.4)
    wr = math.sin(t*5.3)*6*(1 - rel)
    talk = mouth_env('07_vshadow', t)
    pose = dict(la=(20 + wr + 30*talk + 140*rel*(1 - sl), 30), ra=(20 - wr + 30*talk + 140*rel*(1 - sl), 30), look=(1, 0),
                lean=0.04*math.sin(t*3.1) + 0.05*talk + 0.25*sl*(1 - sl))
    as_shadow(ctx, 'vovan', X, FLOOR, SH_S, pose, 0.8*fade)
    if sl > 0.05:      # a streak on the floor while it slides
        floor_strip(ctx, vx, FEET + 16, X, KID_S, SH_S, 0.5*sl*fade)
    if rel < 0.99:
        long_arms(ctx, t, X, [(FLOOR - 560*SH_S, 0), (FLOOR - 440*SH_S, 40)], 1 - rel)


def long_arms(ctx, t, X, holds, reach=1.0, a=0.9):
    """long black arms from the dark doorway; reach 0 = pulled back into the door"""
    ctx.save(); ctx.rectangle(-900, GTOP - 100, 4400, FLOOR - GTOP + 100); ctx.clip()
    setc(ctx, (0.02, 0.018, 0.03, a)); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for k, (yy, dy) in enumerate(holds):
        bx0 = X - 60 + 120*k; by0 = yy + 8*math.sin(t*4 + k)
        bx = lerp(-60, bx0, reach); by = lerp(yy - 40, by0, reach)
        ctx.set_line_width(30)
        ctx.move_to(40, yy - 60 + dy); ctx.curve_to(70, yy - 160, bx - 80*reach, by - 130*reach, bx, by - 10); ctx.stroke()
        if reach > 0.15:
            ctx.set_line_width(12)
            for f in (-0.6, 0, 0.6):
                ctx.move_to(bx, by - 10); ctx.line_to(bx + 46*reach*math.sin(1.2 + f), by - 10 + 46*reach*math.cos(1.2 + f)); ctx.stroke()
    ctx.restore()


def vovan_cast(ctx, t, vx, vy, vp):
    """after the whistle: his own shadow is back under his feet ... and then it gets grabbed"""
    if t < T_ATTACH - 0.1: return
    a = smooth((t - T_ATTACH + 0.1)/0.5)
    g = smooth((t - T_GRAB)/0.9)
    sx = vx + 130 - 70*g
    p = dict(vp); p['tremble'] = 0.0; p['sx'] = 0.0
    host_shadow(ctx, 'vovan', p, 0.75*a, vx, vy, sx)
    if g > 0.01:
        floor_arm(ctx, t, vx, vy, g)


def floor_arm(ctx, t, vx, vy, g):
    """a long black arm crawls out of the doorway along the floor and closes on his shadow at his feet"""
    x0, y0 = 10, FLOOR + 20
    tx, ty = vx + 70, vy - 40
    ex, ey = lerp(x0, tx, g), lerp(y0, ty, g)
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, (0.02, 0.018, 0.03, 0.97))
    ctx.set_line_width(40)
    ctx.move_to(x0, y0); ctx.curve_to(x0 + 10, y0 + 120*g, ex - 140*g, ey - 30*g, ex, ey); ctx.stroke()
    grip = smooth((t - T_GRAB - 0.7)/0.4)
    ctx.set_line_width(14)
    for f in (-0.9, -0.3, 0.3, 0.9):
        a = f*lerp(1.0, 0.55, grip)
        L = 70*g
        mx, my = ex + L*math.cos(a)*0.8, ey + L*math.sin(a)*0.8
        ctx.move_to(ex, ey); ctx.line_to(mx, my)
        ctx.line_to(mx + 30*g*math.cos(a + 1.3*grip), my + 30*g*math.sin(a + 1.3*grip)); ctx.stroke()
    ctx.restore()


def body(ctx, t):
    k = smooth((t - S('05_palych') - 0.3)/0.5)*(1 - smooth((t - T_WH)/0.25))           # holds out its hand
    cr = smooth((t - T_WH)/0.2)*(1 - smooth((t - S('10_palych') + 0.6)/1.0))            # doubled up by the whistle
    sm = max(smooth((t - WT('05_palych', 'ДАВАЙ'))/0.5)*(1 - smooth((t - T_WH)/0.2)),
             smooth((t - WT('10_palych', 'А'))/0.5), smooth((t - S('12_final'))/0.4))
    mo = max(mouth_env('05_palych', t), mouth_env('10_palych', t))
    x = PX - 50*cr + 40*smooth((t - S('10_palych'))/1.5)
    ears = ik(1, 120, -440)
    ra = (lerp(lerp(10, 82, k), ears[0], cr), lerp(lerp(8, 22, k), ears[1], cr))
    la = (lerp(8, ears[0], cr), lerp(5, ears[1], cr))
    ctx.save()
    ctx.translate(x, PY); ctx.scale(1, 1 - 0.12*cr); ctx.translate(-x, -PY)
    draw_person(ctx, 'palych', x, PY, PSC, dict(la=la, ra=ra, look=(0.5, 0.1), copy=1.0, lean=0.3*cr,
                                                 eyes_glow=0.7, smile=sm, mouth=mo*(1 - 0.6*sm), brow=-0.3 + 1.2*cr, pale=0.75,
                                                 lid=0.9*cr))
    ctx.restore()


def eyes_behind(ctx, t):
    more = smooth((t - S('12_final') - 0.6)/0.8)
    hide = smooth((t - T_WH)/0.2)*(1 - smooth((t - S('10_palych'))/1.5))
    pts = ((-385, 640, 1.0), (-22, 600, 1.1), (-372, 860, 0.9), (8, 820, 1.0), (-290, 545, 0.9), (-100, 535, 1.0), (-392, 1060, 1.0), (14, 1030, 0.9),
           (-400, 740, 0.8), (5, 700, 0.9), (-405, 960, 0.8))
    extra = ((-330, 470, 0.8), (-60, 455, 0.8), (-410, 1180, 0.9), (20, 1160, 0.8))
    for i, (ex, ey, sz) in enumerate(pts + extra):
        o = 1.0 if i < len(pts) else smooth(more*len(extra) - (i - len(pts)))
        o *= 1 - hide
        bl = 0.1 if (int(t*3 + i*1.7) % 11 == 0) else 1.0
        if o > 0.01:
            for kk in (-1, 1): emit_ellipse(ctx, ex + kk*17*sz, ey, 11*sz, 11*sz*o*bl, (1, 1, 0.94, 1))


def whistle_waves(ctx, hx, hy, t, d=-1):
    if not (T_WH < t < T_WH1 + 0.3): return
    e = EMIT['ctx']
    if e is None: return
    e.set_matrix(ctx.get_matrix()); e.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(5):
        k = ((t - T_WH)*2.2 + i/5) % 1.0
        a = (1 - k)*0.8*(1 - smooth((t - T_WH1)/0.3))
        r = 40 + 420*k
        e.set_line_width(10*(1 - k) + 3); setc(e, (1, 1, 0.95, a))
        c = math.pi if d < 0 else 0.0
        e.new_sub_path(); e.arc(hx, hy, r, c - 0.6, c + 0.6); e.stroke()


def world(ctx, t):
    draw_gym(ctx); draw_switch(ctx, 0.0)
    gx, gy, gp = gosha_state(t); vx, vy, vp, vflip, vh = vovan_state(t)
    ip = girl_pose(t)
    shadow_of(ctx, 'girl', GIRLX, FEET + 40, GIRLX + 140, ip)
    shadow_of(ctx, 'gosha', gx, gy, gx + 130, dict(gp))
    held_shadow(ctx, t)
    vovan_cast(ctx, t, vx, vy, vp)
    ctx.save(); ctx.rectangle(-430, FLOOR - 860, 480, 860 + 60); ctx.clip()
    eyes_behind(ctx, t)
    body(ctx, t)
    ctx.restore()
    draw_person(ctx, 'gosha', gx, gy, KID_S, gp)
    h = draw_person(ctx, 'girl', GIRLX, FEET + 40, GIRL_S, ip)
    if t < T_TAKE + 0.05:
        whistle_hand(ctx, h[0][0] + 10, h[0][1] - 6, 0.8)
    person_flip(ctx, 'vovan', vx, vy, KID_S, vflip, vp)
    if t < T_TAKE + 0.5:            # his reaching arm in front of the girl, as in ep 22
        front_arm(ctx, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
    lips = T_LIPS - 0.2 < t < T_WH1 + 0.5
    if t >= T_TAKE + 0.05 and not lips:          # the whistle is in Vovan's hand now
        ctx.save()
        if vflip < 0: ctx.translate(2*vh[0], 0); ctx.scale(-1, 1)
        whistle_hand(ctx, vh[0] + 4, vh[1] - 4, 0.8, cord=t < T_LIPS or t > T_WH1 + 0.4)
        ctx.restore()
    if lips:     # redraw the arm over the face so the hand is at his lips
            ctx.save(); ctx.translate(2*vx, 0); ctx.scale(-1, 1)
            front_arm(ctx, 'vovan', vx, vy, KID_S, vp['ra'], vp['pale'])
            whistle_hand(ctx, (2*vx - vh[0]) + 4, vh[1] - 4, 0.8, cord=False)
            ctx.restore()
    if t < T_TAKE + 0.05:
        setc(ctx, mix(SKIN, SKIN_PALE, 0.85)); circle(ctx, h[0][0] - 20, h[0][1] - 4, 24); ctx.fill()
    if t < T_WALK:
        breath(ctx, vx + 70, vy - 445, t, 0.5 + 1.6*int(max(0, t - 0.5)/1.6), 0.8)
    whistle_waves(ctx, vh[0] - 20, vh[1] - 10, t)
    tripods(ctx, t)


def door_light(ctx, t, k=0.32):
    lx, ly = dev(ctx, -150, 1000)
    return gym_light(ctx, t, [(lx, ly, k, LAMP, 700, 0)])


def WH_SHAKE(t): return 7*clamp(1 - abs(t - T_WH - 0.4)/0.6)


# ---------- scenes ----------
def scene1(ctx, t):   # exactly where ep 22 stopped: Vovan's fingers on the whistle in the girl's hand
    k = smooth(t/3.0)
    begin(ctx, zoom=lerp(1.95, 1.75, k), cx=lerp(1110, 1080, k), cy=FEET - 360, shake=1.4, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene2(ctx, t):   # Vovan whispers: no shadow, it can't hold me
    a = S('02_vovan'); k = smooth((t - a)/3.5)
    begin(ctx, zoom=lerp(2.0, 2.2, k), cx=VX0 + 10, cy=FEET - 430, shake=0.8, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene3(ctx, t):   # the girl lets go, Vovan walks to the door
    a = S('03_narr'); k = smooth((t - a)/5.0)
    vx = vovan_state(t)[0]
    begin(ctx, zoom=lerp(1.5, 1.0, smooth((t - a)/2.5)), cx=lerp(1050, max(380, vx + 250), k), cy=lerp(FEET - 380, 1150, k), shake=0.6, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene4(ctx, t):   # Gosha: stop!
    a = S('04_gosha'); k = smooth((t - a)/2.2)
    begin(ctx, zoom=lerp(1.7, 1.85, k), cx=GX - 40, cy=FEET - 400, shake=1.6, t=t)
    world(ctx, t)
    return gym_light(ctx, t)


def scene5(ctx, t):   # the body holds out its hand
    a = S('05_palych'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.45, 1.6, k), cx=lerp(-110, -60, k), cy=lerp(930, 900, k), shake=0.6, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene6(ctx, t):   # at the threshold: holds it out ... and blows it
    a = S('06_narr'); k = smooth((t - a)/6.5)
    begin(ctx, zoom=lerp(1.15, 1.45, k), cx=lerp(40, 20, k), cy=lerp(1180, 1150, k), shake=0.6 + WH_SHAKE(t), t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene7(ctx, t):   # the freed shadow slides back to him
    a = S('07_vshadow'); k = smooth((t - a)/3.0)
    begin(ctx, zoom=lerp(1.2, 1.1, k), cx=lerp(120, 170, k), cy=lerp(1080, 1120, k), shake=0.5 + WH_SHAKE(t), t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene8(ctx, t):   # warm again: "my shadow!"
    a = S('08_vovan'); k = smooth((t - a)/4.0)
    begin(ctx, zoom=lerp(1.55, 1.75, k), cx=VX1 + 70, cy=lerp(FEET - 470, FEET - 440, k), shake=0.5, t=t)
    world(ctx, t)
    return door_light(ctx, t, 0.25)


def scene9(ctx, t):   # Gosha: back into the light!
    a = S('09_gosha'); k = smooth((t - a)/2.6)
    begin(ctx, zoom=lerp(1.0, 1.15, k), cx=lerp(420, 380, k), cy=1180, shake=1.4, t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene10(ctx, t):  # the body straightens: "thank you ... a shadow can be held"
    a = S('10_palych'); k = smooth((t - a)/7.0)
    begin(ctx, zoom=lerp(1.5, 1.2, k), cx=lerp(-110, 40, k), cy=lerp(900, 1050, k), shake=0.6 + 3*clamp(1 - abs(t - T_GRAB - 0.5)/0.4), t=t)
    world(ctx, t)
    return door_light(ctx, t)


def scene11(ctx, t):  # "I can't take a step"
    a = S('11_vovan'); k = smooth((t - a)/2.8)
    begin(ctx, zoom=lerp(1.8, 2.05, k), cx=VX1 + 230, cy=lerp(FEET - 420, FEET - 450, k), shake=1.6, t=t)
    world(ctx, t)
    return door_light(ctx, t, 0.22)


def scene12(ctx, t):  # wide: the arm holds his shadow, the body smiles, more eyes open
    a = S('12_final'); k = smooth((t - a)/3.2)
    begin(ctx, zoom=lerp(1.0, 1.3, k), cx=lerp(200, 40, k), cy=lerp(1150, 1080, k), shake=1.0 + 5*clamp(1 - abs(t - a - 0.9)/0.4), t=t)
    world(ctx, t)
    return door_light(ctx, t)


NAMES = ['01_girl', '02_vovan', '03_narr', '04_gosha', '05_palych', '06_narr', '07_vshadow', '08_vovan', '09_gosha', '10_palych', '11_vovan', '12_final']
FNS = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10, scene11, scene12]
END = S('12_final') + 4.0
def ST_(i): return 0.0 if i == 0 else S(NAMES[i])
SCENES = [(ST_(i), ST_(i + 1) if i + 1 < len(FNS) else END, fn) for i, fn in enumerate(FNS)]
DUR = END + 3.0
EP, EPNAME = 23, 'У ПОРОГА'
