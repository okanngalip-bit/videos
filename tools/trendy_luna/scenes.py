# ================= «Почему Луна у горизонта огромная» — scenes =================
KEYS = {'ОГРОМНОЙ', 'ГОРИЗОНТА?', 'МОНЕТКА.', 'НЕ', 'МЕНЯЕТСЯ', 'ОДИНАКОВАЯ.', 'ДАЛЬШЕ', 'РАДИУС', 'ЗЕМЛИ.',
        'АРИСТОТЕЛЬ', 'ВОЗДУХ.', 'УГАДАЛ.', 'ГОЛОВЕ.', 'МОЗГ', 'ПРИПЛЮСНУТОЙ', 'КРЫШКОЙ:', 'ДАЛЕКО,', 'БЛИЗКО.',
        'ВЕЛИКАНОМ', 'НОГОТЬ', 'МИЗИНЦА', 'ВВЕРХ', 'НОГАМИ,', 'СДУВАЕТСЯ.', 'ГИГАНТСКУЮ', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#A8352B'))
FRIEND = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'), zip=hexc('#3D8A57'))
SAGE = dict(top=hexc('#EFE8D6'), pants=hexc('#EFE8D6'), shoes=hexc('#8A5A33'), hair=hexc('#B8B4AC'))
MOON_W = hexc('#F2E9CF'); MOON_O = hexc('#F2A65A'); CRATER = (0, 0, 0, 0.09)
NIGHT_T = hexc('#151A3A'); NIGHT_B = hexc('#4A3A6A')
GROUND = 1400

def mcol(k):  # k=0 warm orange, 1 pale
    return tuple(lerp(MOON_O[i], MOON_W[i], k) for i in range(3))

def moon(ctx, x, y, r, warm=0.0, glow=1.0, face=False, look=(0, 0)):
    if r <= 0.5: return
    c = mcol(1 - warm)
    g = cairo.RadialGradient(x, y, r*0.8, x, y, r*2.0); g.add_color_stop_rgba(0, c[0], c[1], c[2], 0.35*glow); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    ctx.set_source(g); circle(ctx, x, y, r*2.0); ctx.fill()
    setc(ctx, c); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, CRATER)
    for dx, dy, rr in ((-0.35, -0.3, 0.2), (0.3, 0.1, 0.26), (-0.15, 0.4, 0.14), (0.42, -0.42, 0.1), (-0.5, 0.15, 0.09)):
        circle(ctx, x + dx*r, y + dy*r, rr*r); ctx.fill()
    if face:
        for ex in (-0.3, 0.3):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x + ex*r, y - 0.05*r, 0.16*r, 0.19*r); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, x + ex*r + look[0]*0.06*r, y - 0.03*r + look[1]*0.06*r, 0.06*r); ctx.fill()
        setc(ctx, hexc('#5a1a1a')); ctx.move_to(x - 0.18*r, y + 0.25*r); ctx.curve_to(x - 0.08*r, y + 0.38*r, x + 0.08*r, y + 0.38*r, x + 0.18*r, y + 0.25*r); ctx.close_path(); ctx.fill()

def stars(ctx, t, a=1.0, seed=3, n=40, y1=1100):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(20, 1060); y = rnd.uniform(40, y1); r = rnd.uniform(2.5, 6)
        tw = 0.6 + 0.4*math.sin(t*2.5 + i*1.7)
        setc(ctx, (1, 0.97, 0.85, a*tw)); circle(ctx, x, y, r); ctx.fill()

def night_sky(ctx, t):
    flat_bg(ctx, NIGHT_T, NIGHT_B); stars(ctx, t)

def town(ctx, ground=GROUND, dark=hexc('#1E1A33'), lit=True, trees=False):
    for hx, hw, hh in ((-40, 230, 300), (170, 200, 420), (350, 170, 260), (720, 210, 360), (900, 220, 280)):
        setc(ctx, dark); ctx.rectangle(hx, ground - hh, hw, hh + 5); ctx.fill()
        ctx.new_path(); ctx.move_to(hx - 15, ground - hh); ctx.line_to(hx + hw/2, ground - hh - 90); ctx.line_to(hx + hw + 15, ground - hh); ctx.close_path(); ctx.fill()
        if lit:
            for r in range(2):
                for c in range(2):
                    if (r + c + hx//10) % 3 == 0: continue
                    setc(ctx, YELLOW if (r*2 + c + hx) % 2 else hexc('#E8A23C')); rrect(ctx, hx + 40 + c*(hw - 120), ground - hh + 60 + r*120, 44, 64, 6); ctx.fill()
    for tx, s in (((560, 0.8), (650, 0.6)) if trees else ()):
        setc(ctx, hexc('#1A2A2A')); ctx.new_path(); ctx.move_to(tx, ground - 330*s); ctx.line_to(tx + 90*s, ground); ctx.line_to(tx - 90*s, ground); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2440')); ctx.rectangle(-900, ground, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#3A3258')); ctx.rectangle(-900, ground, 2900, 14); ctx.fill()

def wow_pose(t, t0=0.0):
    return dict(la=(25, 15), ra=(150, 30), look=(0.4, -0.8), mouth=0.6 + 0.3*talking(t)*0, brow=1.0)

# ---------- 1: huge moon on the horizon, then it rises and shrinks ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.015*t, 540, 960, t)
    night_sky(ctx, t)
    k = smooth((t - T('через'))/(T('монетка') - T('через') + 0.2))
    mx, my = lerp(560, 780, k), lerp(GROUND - 300, 330, k)
    r = lerp(330, 62, smooth(k*1.15)); warm = 1 - k
    moon(ctx, mx, my, r, warm)
    town(ctx)
    pose = dict(la=(20, 10), ra=(20, -10), look=(0.5, -0.4 - 0.6*k), mouth=0.5 if k < 0.3 else 0.15, brow=0.8)
    if t > T('огромной'): pose['ra'] = (140, 20)
    person(ctx, 210, GROUND + 10, 0.6, HERO, pose)
    if t > T('монетка') - 0.1:
        kk = popin(t, T('монетка') - 0.1)
        ctx.save(); ctx.translate(mx - 170, my + 10); ctx.scale(kk, kk)
        setc(ctx, hexc('#C9A43A')); circle(ctx, 0, 0, 52); ctx.fill(); setc(ctx, YELLOW); circle(ctx, 0, 0, 42); ctx.fill()
        mtext(ctx, '1', 0, 18, 52, hexc('#8A6A1A')); ctx.restore()
        arrow(ctx, mx - 105, my + 5, mx - 80, my + 2, WHITE, 10, kk)
    pop_card(ctx, 540, 260, 760, 150, T('огромной'), t, 'ОГРОМНАЯ ЛУНА', RED) if t < T('через') else None

# ---------- 2: same size on photos ----------
def photo(ctx, cx, cy, w, h, t_in, t, low, cap):
    if t < t_in: return
    k = popin(t, t_in)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.05 if low else 0.05); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -w/2 + 10, -h/2 + 14, w, h, 16); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -w/2, -h/2, w, h, 16); ctx.fill()
    iw, ih = w - 50, h - 140
    ctx.save(); ctx.rectangle(-iw/2, -h/2 + 25, iw, ih); ctx.clip()
    flat_bg(ctx, NIGHT_T, NIGHT_B)
    gy = -h/2 + 25 + ih
    moon(ctx, 0, gy - 170 if low else -h/2 + 120, 48, 0.0)
    setc(ctx, hexc('#1E1A33'))
    for hx, hw, hh in ((-iw/2, 110, 80), (-iw/2 + 110, 60, 110), (iw/2 - 110, 110, 95)):
        ctx.rectangle(hx, gy - hh, hw, hh); ctx.fill()
    ctx.restore()
    mtext(ctx, cap, 0, h/2 - 45, 50, hexc('#222222'))
    ctx.restore()

def camera(ctx, x, y, s, flash=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, -150, -90, 300, 190, 34); ctx.fill(); rrect(ctx, -60, -125, 120, 50, 14); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 0, 5, 70); ctx.fill(); setc(ctx, hexc('#5FA8D3')); circle(ctx, 0, 5, 46); ctx.fill()
    setc(ctx, (1, 1, 1, 0.7)); circle(ctx, -15, -10, 14); ctx.fill()
    setc(ctx, YELLOW); rrect(ctx, 85, -70, 40, 26, 6); ctx.fill()
    ctx.restore()
    if flash > 0:
        g = cairo.RadialGradient(x + 105*s, y - 57*s, 0, x + 105*s, y - 57*s, 500*flash)
        g.add_color_stop_rgba(0, 1, 1, 0.9, 0.9*flash); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
        ctx.set_source(g); circle(ctx, x + 105*s, y - 57*s, 500*flash); ctx.fill()

def s2(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    night_sky(ctx, t)
    ts = T('сфотографируй')
    if t < ts:
        moon(ctx, 540, 720, 230, 0.0, face=True, look=(0, 0))
        pop_card(ctx, 540, 1180, 820, 150, T('меняется') - 0.1, t, 'РАЗМЕР ТОТ ЖЕ', GREEN)
    else:
        fl = max(0, 1 - (t - ts)/0.35) if t - ts < 0.35 else 0
        camera(ctx, 540, 330, 0.9, fl)
        photo(ctx, 285, 900, 440, 640, T('внизу'), t, True, 'ВНИЗУ')
        photo(ctx, 795, 900, 440, 640, T('наверху'), t, False, 'НАВЕРХУ')
        if t > T('одинаковая') - 0.1:
            k = popin(t, T('одинаковая') - 0.1)
            ctx.save(); ctx.translate(540, 900); ctx.scale(k, k)
            setc(ctx, GREEN); circle(ctx, 0, 0, 62); ctx.fill()
            setc(ctx, WHITE); rrect(ctx, -32, -22, 64, 14, 6); ctx.fill(); rrect(ctx, -32, 8, 64, 14, 6); ctx.fill()
            ctx.restore()

# ---------- 3: at the horizon the moon is even farther ----------
def s3(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#101530'), hexc('#2A2450')); stars(ctx, t, 0.8, 7, 50, 1800)
    ex, ey, R, D = 260, 1160, 260, 720
    ox, oy = ex, ey - R
    hx = ex + math.sqrt(D*D - R*R)
    # orbit
    setc(ctx, (1, 1, 1, 0.25)); ctx.set_line_width(6); ctx.set_dash([18, 18])
    ctx.new_path(); ctx.arc(ex, ey, D, -math.pi/2 - 0.35, 0.1); ctx.stroke(); ctx.set_dash([])
    # earth
    setc(ctx, hexc('#3C7FC0')); circle(ctx, ex, ey, R); ctx.fill()
    setc(ctx, GREEN)
    for dx, dy, rr in ((-80, -90, 90), (90, 40, 110), (-60, 130, 70), (150, -150, 50)):
        ctx.save(); circle(ctx, ex, ey, R); ctx.clip(); circle(ctx, ex + dx, ey + dy, rr); ctx.fill(); ctx.restore()
    # observer
    person(ctx, ox, oy + 4, 0.09, HERO, dict(look=(0.6, -0.6)))
    # overhead moon & horizon moon
    k1 = popin(t, SC[2] + 0.1); k2 = popin(t, T('горизонта', 1))
    moon(ctx, ex, ey - D, 54*k1, 0.0)
    moon(ctx, hx, oy, 54*k2, 0.0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if k1 > 0.5:
        setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(8); ctx.move_to(ox, oy - 70); ctx.line_to(ex, ey - D + 60); ctx.stroke()
    if t > T('дальше') - 0.15:
        a = smooth((t - T('дальше') + 0.15)/0.4)
        setc(ctx, RED[:3] + (a,)); ctx.set_line_width(12); ctx.move_to(ox + 30, oy - 30); ctx.line_to(lerp(ox + 30, hx - 64, a), oy - 30); ctx.stroke()
        label(ctx, (ox + hx)/2 + 40, oy - 120, 'ДАЛЬШЕ', RED, T('дальше'), t, 56)
    if t > T('радиус') - 0.1:
        a = smooth((t - T('радиус') + 0.1)/0.3)
        setc(ctx, YELLOW[:3] + (a,)); ctx.set_line_width(14); ctx.move_to(ex, ey); ctx.line_to(ex, lerp(ey, oy, a)); ctx.stroke()
        circle(ctx, ex, ey, 14); ctx.fill()
        label(ctx, ex + 290, ey + 50, '≈ 6400 КМ', YELLOW, T('радиус'), t, 56)
    pop_card(ctx, 540, 200, 820, 140, SC[2] + 0.1, t, 'БОЛЬШЕ ТОГО…', YELLOW, bg=hexc('#2F3A4F'))

# ---------- 4: Aristotle thought air magnifies it ----------
def s4(ctx, t):
    cam(ctx, 1.02, 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    # columns
    for cx in (110, 970):
        setc(ctx, hexc('#4A4262')); rrect(ctx, cx - 55, 520, 110, 900, 10); ctx.fill()
        rrect(ctx, cx - 85, 490, 170, 50, 8); ctx.fill(); rrect(ctx, cx - 85, 1380, 170, 50, 8); ctx.fill()
        setc(ctx, hexc('#3B3350'))
        for i in (-28, 0, 28): rrect(ctx, cx + i - 6, 560, 12, 800, 6); ctx.fill()
    setc(ctx, hexc('#24203A')); ctx.rectangle(-900, GROUND + 30, 2900, 1200); ctx.fill()
    sx, sy, ss = 520, GROUND + 30, 0.75
    talk = 0.6*talking(t) if t < T('угадал') else 0.0
    sad = t > T('угадал')
    person(ctx, sx, sy, ss, SAGE, dict(la=(20, 20), ra=(160, 10) if not sad else (40, 60), look=(0.6, -0.6) if not sad else (0, 0.5),
                                       mouth=talk, brow=1.0 if not sad else -0.8, sweat=sad))
    hx, hy = head_c(sx, sy, ss)
    setc(ctx, hexc('#D8D4CC')); ctx.new_path(); ctx.move_to(hx - 85*ss, hy + 45*ss)
    ctx.curve_to(hx - 90*ss, hy + 200*ss, hx + 90*ss, hy + 200*ss, hx + 85*ss, hy + 45*ss)
    ctx.curve_to(hx + 40*ss, hy + 85*ss, hx - 40*ss, hy + 85*ss, hx - 85*ss, hy + 45*ss); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 75*ss, 18*ss, (4 + 14*talk)*ss); ctx.fill()
    # thought bubble with air lens
    if t > T('думал') - 0.1:
        k = popin(t, T('думал') - 0.1)
        bx, by = 600, 470
        ctx.save(); ctx.translate(bx, by); ctx.scale(k, k)
        setc(ctx, WHITE); ellipse(ctx, 0, 0, 330, 250); ctx.fill()
        ctx.restore()
        setc(ctx, WHITE)
        for i, (px, py, rr) in enumerate(((560, 720, 34), (540, 790, 22))):
            circle(ctx, px, py, rr*k); ctx.fill()
        ctx.save(); ctx.translate(bx, by); ctx.scale(k, k)
        ctx.save(); ellipse(ctx, 0, 0, 300, 220); ctx.clip()
        flat_bg(ctx, NIGHT_T, NIGHT_B)
        grow = smooth((t - T('раздувает'))/0.6)
        moon(ctx, 0, 30, 70 + 70*grow, 0.6)
        # air waves
        setc(ctx, (0.6, 0.85, 1, 0.75)); ctx.set_line_width(10)
        for j in range(3):
            yy = 150 + j*28 - 60*grow*0
            ctx.move_to(-280, yy)
            for xx in range(-280, 300, 20): ctx.line_to(xx, yy + 10*math.sin(xx/40 + t*4 + j))
            ctx.stroke()
        ctx.restore()
        mtext(ctx, 'ВОЗДУХ?', 0, -150, 52, YELLOW) if t > T('воздух') - 0.1 else None
        ctx.restore()
        if t > T('угадал') - 0.1: xcross(ctx, bx, by, 2.2, popin(t, T('угадал') - 0.1))
    label(ctx, 540, 1110 - 900 + 120, 'АРИСТОТЕЛЬ', YELLOW, T('аристотель') - 0.1, t, 56) if False else None
    pop_card(ctx, 540, 170, 640, 120, T('аристотель') - 0.05, t, 'АРИСТОТЕЛЬ', hexc('#2F3A4F'))

# ---------- 5: the trick is in your head ----------
def s5(ctx, t):
    cam(ctx, 1.0 + 0.02*(t - SC[4]), 540, 960, t)
    flat_bg(ctx, hexc('#2B2E55'), hexc('#5B4E7A')); stars(ctx, t, 0.6, 11, 30, 900)
    person(ctx, 540, 2050, 1.25, HERO, dict(la=(20, 10), ra=(20, -10), look=(0, -0.5), mouth=0.3, brow=0.6))
    hx, hy = head_c(540, 2050, 1.25)
    k = popin(t, T('голове') - 0.15)
    if k > 0:
        g = cairo.RadialGradient(540, 560, 0, 540, 560, 330*k); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.5); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(g); circle(ctx, 540, 560, 330*k); ctx.fill()
        brain(ctx, 540, 560 + 8*math.sin(t*3), 1.4*k, t)
        setc(ctx, WHITE); ctx.set_line_width(10); ctx.set_dash([16, 14])
        ctx.move_to(540, 740); ctx.line_to(540, hy - 170*1.25); ctx.stroke(); ctx.set_dash([])
    pop_card(ctx, 540, 230, 720, 140, T('фокус'), t, 'ФОКУС МОЗГА', RED)

# ---------- 6: the flattened sky dome ----------
def s6(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    night_sky(ctx, t)
    gy = 1250
    setc(ctx, hexc('#2A2440')); ctx.rectangle(-900, gy, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#3A3258')); ctx.rectangle(-900, gy, 2900, 14); ctx.fill()
    person(ctx, 540, gy + 6, 0.28, HERO, dict(look=(0, -0.8), mouth=0.2))
    R = 470
    ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    # true round sky
    a1 = 1 - smooth((t - T('крышкой'))/0.5)
    if a1 > 0 and t > T('шаром') - 0.2:
        setc(ctx, (1, 1, 1, 0.75*a1)); ctx.set_dash([22, 18]); ctx.new_path(); ctx.arc(540, gy, R, math.pi, 2*math.pi); ctx.stroke(); ctx.set_dash([])
        mtext(ctx, 'ШАР', 820, gy - R + 40, 56, WHITE[:3] + (a1,))
        if t > T('шаром'): xcross(ctx, 960, gy - R + 20, 0.6, popin(t, T('шаром')) * a1)
    # flattened lid
    if t > T('крышкой') - 0.2:
        a2 = smooth((t - T('крышкой') + 0.2)/0.4)
        setc(ctx, YELLOW[:3] + (a2,))
        ctx.save(); ctx.translate(540, gy); ctx.scale(R, lerp(R, 250, a2)/1.0); ctx.new_path(); ctx.arc(0, 0, 1, math.pi, 2*math.pi); ctx.restore(); ctx.stroke()
    if t > T('далеко') - 0.1:
        a = popin(t, T('далеко') - 0.1)
        arrow(ctx, 470, gy - 40, 140, gy - 40, RED, 14, min(1, a)); arrow(ctx, 610, gy - 40, 940, gy - 40, RED, 14, min(1, a))
        label(ctx, 280, gy - 130, 'ДАЛЕКО', RED, T('далеко') - 0.1, t, 52)
    if t > T('близко') - 0.1:
        a = popin(t, T('близко') - 0.1)
        arrow(ctx, 540, gy - 270, 540, gy - 330, GREEN, 14, min(1, a))
        label(ctx, 540, gy - 420, 'БЛИЗКО', GREEN, T('близко') - 0.1, t, 52)
    tl = T('луну')
    if t > tl - 0.1:
        g = smooth((t - T('великаном') + 0.1)/0.7)
        r = (40 + 130*g)*popin(t, tl - 0.1)
        moon(ctx, 900 - 40*g, gy - 60 - 70*g, r, 0.6 + 0.4*g, face=g > 0.5, look=(-0.6, 0))
        if g > 0.05:
            for ang in (-0.6, 0.2, 1.0):
                ctx.save(); ctx.translate(900 - 40*g, gy - 60 - 70*g); ctx.rotate(ang - 1.57)
                arrow(ctx, 0, -(r + 30), 0, -(r + 80), WHITE, 10, g); ctx.restore()
    pop_card(ctx, 540, 230, 860, 140, SC[5] + 0.05, t, 'ЧТО ДУМАЕТ МОЗГ', YELLOW, bg=hexc('#2F3A4F'))

# ---------- 7: pinky nail test ----------
def pov_hand(ctx, x, y, s, k):
    """first-person hand from below, pinky raised; pinky tip at (x,y) when k=1"""
    ctx.save(); ctx.translate(x, y + 200*(1 - k)); ctx.scale(s, s)
    setc(ctx, HERO['top']); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(110)
    ctx.move_to(60, 300); ctx.line_to(150, 700); ctx.stroke()
    setc(ctx, SKIN); rrect(ctx, -70, 140, 150, 170, 60); ctx.fill()
    rrect(ctx, -17, 0, 34, 170, 17); ctx.fill()
    setc(ctx, hexc('#F7D2C2')); ellipse(ctx, 0, 22, 13, 18); ctx.fill()
    setc(ctx, hexc('#D99A74')); ctx.set_line_width(6)
    for yy in (190, 225, 260): ctx.move_to(-50, yy); ctx.line_to(50, yy); ctx.stroke()
    ctx.restore()

def s7(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#2F3A4F'), hexc('#1E2435'))
    for i, (px, low, tw) in enumerate(((290, True, T('внизу', 1)), (790, False, T('наверху', 1)))):
        k = popin(t, SC[6] + 0.05 + i*0.15)
        if k <= 0: continue
        ctx.save(); ctx.translate(px, 820); ctx.scale(k, k)
        w, h = 460, 900
        setc(ctx, (0, 0, 0, 0.35)); rrect(ctx, -w/2 + 10, -h/2 + 14, w, h, 30); ctx.fill()
        ctx.save(); rrect(ctx, -w/2, -h/2, w, h, 30); ctx.clip()
        flat_bg(ctx, NIGHT_T, NIGHT_B); stars(ctx, t, 0.8, 20 + i, 14, 300)
        my = h/2 - 300 if low else -h/2 + 150
        moon(ctx, 0, my, 12, 0.8 if low else 0.0)
        setc(ctx, hexc('#1E1A33'))
        for hx, hw, hh in ((-w/2, 140, 110), (-w/2 + 150, 100, 150), (w/2 - 150, 150, 120)):
            ctx.rectangle(hx, h/2 - hh, hw, hh); ctx.fill()
        kh = smooth((t - T('закроет') + 0.3)/0.5) if t > T('ноготь') - 0.2 else 0
        if t > T('вытяни') - 0.1:
            ky = smooth((t - T('вытяни') + 0.1)/0.5)
            pov_hand(ctx, lerp(60, 0, kh), lerp(my + 200, my - 22, kh) + (1 - ky)*400, 1.0, 1.0)
        ctx.restore()
        mtext(ctx, 'ВНИЗУ' if low else 'НАВЕРХУ', 0, -h/2 - 30, 56, WHITE)
        ctx.restore()
        if t > tw - 0.05: check(ctx, px, 1290, 0.75, popin(t, tw - 0.05))
    pop_card(ctx, 540, 175, 680, 120, SC[6] + 0.05, t, 'ПРОВЕРЬ САМ', YELLOW, bg=hexc('#2F3A4F'))

# ---------- 8: upside down between the knees ----------
def s8(ctx, t):
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#2A2440'), hexc('#2A2440'))
    rot = math.pi*smooth((t - T('вверх') + 0.1)/0.5)
    ctx.save(); ctx.translate(540, 900); ctx.rotate(rot); ctx.translate(-540, -900)
    night_sky(ctx, t)
    sh = smooth((t - T('сдувается'))/0.4)
    moon(ctx, 540, GROUND - 300, lerp(220, 100, sh), lerp(0.9, 0.3, sh))
    town(ctx)
    ctx.restore()
    # knees/legs framing
    if t > T('между') - 0.2:
        k = smooth((t - T('между') + 0.2)/0.4)
        for sd in (-1, 1):
            x0 = 540 + sd*lerp(900, 470, k)
            setc(ctx, HERO['pants']); rrect(ctx, x0 - 230, -200, 460, 2400, 120); ctx.fill()
            setc(ctx, hexc('#3A4259')); rrect(ctx, x0 - 230 + (40 if sd < 0 else 300), -200, 120, 2400, 60); ctx.fill()
    burst(ctx, 540, 1050, 0.8, T('сдувается'), t, 'ПФФ!', YELLOW, 1.2, 110)
    if t < T('вверх'):
        pop_card(ctx, 540, 230, 680, 140, SC[7] + 0.05, t, 'ЕЩЁ ОПЫТ', YELLOW, bg=hexc('#2F3A4F'))

# ---------- 9: CTA ----------
def s9(ctx, t):
    cam(ctx, 1.0 + 0.02*(t - SC[8]), 540, 960, t)
    night_sky(ctx, t)
    moon(ctx, 560, GROUND - 470, 300, 0.9, face=True, look=(-0.4, 0.4))
    town(ctx)
    person(ctx, 300, GROUND + 10, 0.6, HERO, dict(ra=(150, 20), look=(0.6, -0.5), smile=0.8))
    person(ctx, 800, GROUND + 10, 0.58, FRIEND, dict(la=(150, 20), look=(-0.5, -0.5), mouth=0.6, brow=1))
    if t > T('пиши') - 0.1:
        k = popin(t, T('пиши') - 0.1)
        ctx.save(); ctx.translate(540, 300); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -250 + 10, -110 + 14, 500, 200, 50); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -250, -110, 500, 200, 50); ctx.fill()
        ctx.move_to(-120, 80); ctx.line_to(-170, 160); ctx.line_to(-40, 80); ctx.close_path(); ctx.fill()
        for i in range(3):
            setc(ctx, (YELLOW, RED, GREEN)[i]); circle(ctx, -110 + i*110, -10, 34 + 6*math.sin(t*6 + i)); ctx.fill()
        ctx.restore()

SC = [0.0] + [w - 0.07 for w in (T('но'), T('больше'), T('ещё'), T('фокус'), T('по'), T('проверь'), PREV('если'), T('видел', 1))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
