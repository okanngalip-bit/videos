# ================= «Почему синий салют — редкость» — scenes =================
KEYS = {'СИНИЙ', 'ПОЧЕМУ?', 'МЕТАЛЛЫ.', 'СТРОНЦИЙ', 'БАРИЙ', 'НАТРИЙ', 'ЖАР', 'ЭЛЕКТРОНЫ', 'СВЕТОМ,', 'МЕДЬ.',
        'КАПРИЗНАЯ:', 'ПЕРЕГРЕЕШЬ', 'БЕЛЕЕТ.', 'НЕДОГРЕЕШЬ', 'ТУСКЛЫЙ.', 'УЗКОЕ', 'ОКНО', 'НЕБА.', 'ВЫСШИЙ',
        'ПИЛОТАЖ.', 'КОММЕНТАРИЯХ!'}
ORANGE = hexc('#E8833A'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
FRED = hexc('#E8483B'); FGREEN = hexc('#5CCB6B'); FGOLD = hexc('#F4BE3C'); FBLUE = hexc('#3D7BFF'); FBLUE_DIM = hexc('#2B3F8A')
COPPER = hexc('#C8743A')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
HERO2 = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
MASTER = dict(top=hexc('#E9E6DE'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
GROUND = 1400


def night(ctx, t, top='#10142E', bot='#2E2650'):
    sky(ctx, top, bot, -400, 2400)
    rnd = random.Random(3)
    for i in range(70):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, 1100); r = rnd.uniform(2, 5)
        a = 0.35 + 0.35*math.sin(t*2 + i)
        setc(ctx, (1, 1, 0.9, a)); circle(ctx, x, y, r); ctx.fill()

def city(ctx, y=GROUND, t=0.0):
    rnd = random.Random(7); x = -200
    while x < 1300:
        w = rnd.uniform(110, 200); h = rnd.uniform(220, 520)
        setc(ctx, hexc('#1B1830')); ctx.rectangle(x, y - h, w, h + 900); ctx.fill()
        for wx in range(int(x + 20), int(x + w - 30), 46):
            for wy in range(int(y - h + 30), int(y - 40), 64):
                if rnd.random() < 0.45:
                    setc(ctx, hexc('#F4BE3C', 0.75)); rrect(ctx, wx, wy, 24, 32, 4); ctx.fill()
        x += w + rnd.uniform(4, 20)
    setc(ctx, hexc('#EDEAF5')); ctx.rectangle(-900, y, 2900, 900); ctx.fill()   # snow
    setc(ctx, hexc('#D3CFE3')); ctx.rectangle(-900, y, 2900, 18); ctx.fill()

def fw(ctx, x, y, t, t0, col, r=260, n=26, dur=2.2, a=1.0, glow=1.0, rise=0.5, x0=None):
    """firework: rocket rises for `rise` s, then a burst of n rays with dots"""
    if t < t0: return
    lt = t - t0
    if lt < rise:
        k = smooth(lt/rise); sx = x if x0 is None else lerp(x0, x, k); sy = lerp(GROUND + 60, y, k)
        setc(ctx, col[:3] + (0.9*a,)); circle(ctx, sx, sy, 10); ctx.fill()
        setc(ctx, (1, 0.9, 0.6, 0.5*a)); ctx.set_line_width(6); ctx.move_to(sx, sy); ctx.line_to(sx, sy + 90); ctx.stroke()
        return
    u = lt - rise
    if u > dur: return
    e = 1 - (1 - min(1, u/0.7))**3                     # expansion
    fade = a*(1 - smooth((u - dur*0.55)/(dur*0.45)))
    rr = r*e
    if glow > 0:
        g = cairo.RadialGradient(x, y, 0, x, y, rr*1.5 + 1)
        g.add_color_stop_rgba(0, *col[:3], 0.45*fade*glow); g.add_color_stop_rgba(1, *col[:3], 0)
        ctx.set_source(g); circle(ctx, x, y, rr*1.5 + 1); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ang = i*2*math.pi/n + 0.13
        dr = rr + 4*math.sin(i*3.1); uu = min(u, 1.6); droop = 40*uu*uu
        ex, ey = x + math.cos(ang)*dr, y + math.sin(ang)*dr + droop
        setc(ctx, col[:3] + (0.55*fade,)); ctx.set_line_width(7)
        ctx.move_to(x + math.cos(ang)*dr*0.45, y + math.sin(ang)*dr*0.45 + droop*0.5); ctx.line_to(ex, ey); ctx.stroke()
        setc(ctx, (1, 1, 1, fade)); circle(ctx, ex, ey, 9); ctx.fill()
        setc(ctx, col[:3] + (fade,)); circle(ctx, ex, ey, 7); ctx.fill()

def qmark(ctx, x, y, s, k, col=YELLOW):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 8, 10, 110); ctx.fill()
    setc(ctx, col); circle(ctx, 0, 0, 110); ctx.fill()
    mtext(ctx, '?', 0, 50, 150, hexc('#222222'))
    ctx.restore()

def thermo(ctx, x, y, s, level, band=None):
    """vertical thermometer; level 0..1; band=(lo,hi) green window"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -38, -470, 90, 520, 45); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -45, -480, 90, 500, 45); ctx.fill(); circle(ctx, 0, 30, 80); ctx.fill()
    if band:
        setc(ctx, hexc('#4FA36B', 0.9)); ctx.rectangle(-60, -440 + 400*(1 - band[1]), 120, 400*(band[1] - band[0])); ctx.fill()
    col = RED
    setc(ctx, col); rrect(ctx, -20, -440 + 400*(1 - level), 40, 400*level + 60, 20); ctx.fill(); circle(ctx, 0, 30, 58); ctx.fill()
    for i in range(1, 8):
        setc(ctx, hexc('#555555')); ctx.rectangle(25, -440 + i*50, 18, 5); ctx.fill()
    ctx.restore()

def flame(ctx, x, y, s, t, col1=ORANGE, col2=YELLOW, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for c, k in ((col1, 1.0), (col2, 0.6)):
        w = 70*k; h = 190*k*(1 + 0.08*math.sin(t*15))
        setc(ctx, c[:3] + (a,)); ctx.move_to(-w, 0)
        ctx.curve_to(-w, -h*0.5, -w*0.2 + 8*math.sin(t*11), -h*0.7, 6*math.sin(t*9), -h)
        ctx.curve_to(w*0.3, -h*0.6, w, -h*0.5, w, 0); ctx.arc(0, 0, w, 0, math.pi); ctx.close_path(); ctx.fill()
    ctx.restore()


# ---------- scenes ----------
def s1(ctx, t):  # hook: New Year night, red/green/gold, then the missing blue
    cam(ctx, 1.0 + 0.02*t, 540, 900, t)
    night(ctx, t); city(ctx, GROUND, t)
    fw(ctx, 260, 430, t, T('красный') - 0.5, FRED, 240)
    fw(ctx, 800, 360, t, T('зелёный') - 0.5, FGREEN, 230)
    fw(ctx, 540, 640, t, T('золотой') - 0.5, FGOLD, 260)
    fw(ctx, 300, 820, t, 0.2, FGOLD, 150, dur=1.6, rise=0.3)
    # hero + friend watching from the snow
    lk = (0.0, -1.0)
    person(ctx, 380, 1400, 0.5, HERO, dict(look=lk, smile=0.6 if t < T('яркий') else 0.0, mouth=0.5 if t >= T('яркий') else 0, la=(150, 20), ra=(20, -10)))
    person(ctx, 700, 1400, 0.5, HERO2, dict(look=lk, smile=0.6 if t < T('яркий') else 0.0, mouth=0.5 if t >= T('яркий') else 0, la=(20, 10), ra=(150, -20)))
    # blue ghost burst with question mark
    tb = T('синий')
    if t >= tb:
        k = smooth((t - tb)/0.4)
        ctx.save(); setc(ctx, FBLUE[:3] + (0.8*k,)); ctx.set_line_width(10); ctx.set_dash([26, 20])
        circle(ctx, 540, 420, 200); ctx.stroke(); ctx.restore()
        qmark(ctx, 540, 420, 0.9, popin(t, T('почему')))

def s2(ctx, t):  # metals → colours
    cam(ctx, 1.0, 540, 900, t)
    night(ctx, t, '#1A1838', '#3A2F5C')
    pop_card(ctx, 540, 230, 640, 150, SC[1] + 0.1, t, 'ЦВЕТ = МЕТАЛЛ', hexc('#222222'), size1=72)
    items = (('стронций', 'Sr', FRED, 220), ('барий', 'Ba', FGREEN, 540), ('натрий', 'Na', FGOLD, 860))
    for w, sym, col, x in items:
        t0 = T(w) - 0.25
        # powder jar
        k = popin(t, SC[1] + 0.3)
        if k > 0:
            ctx.save(); ctx.translate(x, 1300); ctx.scale(k, k)
            setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -82, -160, 180, 220, 30); ctx.fill()
            setc(ctx, hexc('#E9E6DE')); rrect(ctx, -90, -170, 180, 220, 30); ctx.fill()
            setc(ctx, hexc('#8A6C55')); rrect(ctx, -100, -200, 200, 50, 18); ctx.fill()
            setc(ctx, col); circle(ctx, 0, -50, 62); ctx.fill()
            mtext(ctx, sym, 0, -26, 66, hexc('#FAF7F0'))
            ctx.restore()
        if t >= t0:
            fw(ctx, x, 700, t, t0 - 0.35, col, 170, n=20, dur=3.5, rise=0.35, x0=x)
            label(ctx, x, 1020, w.upper(), col if col != FGOLD else hexc('#B8860B'), t0 + 0.3, t, size=40)

def atom(ctx, cx, cy, t, t_jump, t_drop, col):
    setc(ctx, (1, 1, 1, 0.35)); ctx.set_line_width(6)
    for r in (170, 300): circle(ctx, cx, cy, r); ctx.stroke()
    setc(ctx, COPPER); circle(ctx, cx, cy, 80); ctx.fill()
    setc(ctx, hexc('#E39A5E')); circle(ctx, cx - 22, cy - 22, 30); ctx.fill()
    # electron
    if t < t_jump: r = 170
    elif t < t_drop: r = lerp(170, 300, smooth((t - t_jump)/0.4))
    else: r = lerp(300, 170, smooth((t - t_drop)/0.3))
    ang = t*2.2
    ex, ey = cx + math.cos(ang)*r, cy + math.sin(ang)*r
    shake = 6*math.sin(t*40) if t_jump <= t < t_drop else 0
    setc(ctx, hexc('#7FC4F0')); circle(ctx, ex + shake, ey, 34); ctx.fill()
    setc(ctx, WHITE); circle(ctx, ex + shake - 8, ey - 6, 9); ctx.fill(); circle(ctx, ex + shake + 10, ey - 6, 9); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, ex + shake - 8, ey - 5, 4); ctx.fill(); circle(ctx, ex + shake + 10, ey - 5, 4); ctx.fill()
    # emitted light wave
    if t >= t_drop:
        u = t - t_drop
        setc(ctx, col[:3] + (max(0, 1 - u/2.5),)); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path()
        for i in range(60):
            s = i/59; d = 60 + s*min(900, u*700)
            px = cx + 340 + 0 + d*0 ; px = cx + math.cos(-0.6)*d; py = cy + math.sin(-0.6)*d + 26*math.sin(s*14 - u*12)
            ctx.line_to(px, py) if i else ctx.move_to(px, py)
        ctx.stroke()

def s3(ctx, t):  # heat shakes electrons → they release light
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#2B2445', '#1E1A33')
    cyc = (FRED, FGREEN, FGOLD)
    ci = 0 if t < T('каждого') else int((t - T('каждого'))/0.45) % 3
    atom(ctx, 460, 760, t, T('раскачивает'), T('отдают'), cyc[ci] if t >= T('каждого') else FGOLD)
    flame(ctx, 460, 1320, 1.1, t, a=popin(t, SC[2] + 0.05))
    label(ctx, 300, 260, 'ЖАР', RED, SC[2] + 0.1, t, size=60)
    label(ctx, 780, 380, 'СВЕТ!', hexc('#B8860B'), T('светом') - 0.1, t, size=60)

def s4(ctx, t):  # copper — capricious
    cam(ctx, 1.0, 540, 900, t)
    night(ctx, t, '#141A3A', '#2A2A55')
    tp, tn = T('перегреешь'), T('недогреешь')
    if t < tp: lvl = 0.55
    elif t < tn: lvl = lerp(0.55, 0.95, smooth((t - tp)/0.5))
    else: lvl = lerp(0.95, 0.15, smooth((t - tn)/0.5))
    thermo(ctx, 900, 1180, 1.15, lvl, band=(0.48, 0.62))
    # copper jar
    ctx.save(); ctx.translate(250, 1250)
    setc(ctx, hexc('#E9E6DE')); rrect(ctx, -90, -170, 180, 220, 30); ctx.fill()
    setc(ctx, hexc('#8A6C55')); rrect(ctx, -100, -200, 200, 50, 18); ctx.fill()
    setc(ctx, COPPER); circle(ctx, 0, -50, 62); ctx.fill(); mtext(ctx, 'Cu', 0, -26, 66, WHITE)
    ctx.restore()
    label(ctx, 250, 930, "МЕДЬ", COPPER, SC[3] + 0.4, t, size=50)
    # one burst, colour depends on phase
    kw = smooth((t - T('вспышка'))/0.5); kd = smooth((t - tn)/0.5)
    col = tuple(lerp(lerp(FBLUE[i], 1.0, kw), FBLUE_DIM[i], kd) for i in range(3))
    fw(ctx, 480, 560, t, SC[3] + 0.1, col, 250 + 30*kw*(1 - kd), dur=12, rise=0.4, glow=1.0 + 0.5*kw - 1.2*kd, a=1 - 0.45*kd)
    if t < tp + 0.1: label(ctx, 480, 190, 'КАПРИЗНАЯ!', COPPER, T('капризная'), t, size=50)
    elif t < tn: label(ctx, 480, 190, 'ГОРЯЧО → БЕЛЫЙ', RED, T('вспышка'), t, size=48)
    else: label(ctx, 480, 190, 'ХОЛОДНО → ТУСКЛО', hexc('#2B3F8A'), T('тусклый') - 0.2, t, size=48)

def s5(ctx, t):  # masters catch the narrow window
    cam(ctx, 1.0, 540, 900, t)
    bg_lab(ctx, '#2B2445', '#1E1A33')
    u = smooth((t - SC[4])/1.2)
    lvl = lerp(0.85, 0.55, u) + 0.02*math.sin(t*6)
    thermo(ctx, 860, 1180, 1.1, lvl, band=(0.48, 0.62))
    person(ctx, 360, 1380, 0.8, MASTER, dict(look=(1, -0.5), brow=0.6, smile=0.5 if u > 0.9 else 0, ra=(70, 40), la=(20, 10)))
    # goggles
    hx, hy = head_c(360, 1380, 0.8)
    setc(ctx, hexc('#2F3A4F')); ctx.set_line_width(10); ctx.move_to(hx - 105, hy); ctx.line_to(hx + 105, hy); ctx.stroke()
    fw(ctx, 600, 320, t, SC[4] + 0.6, FBLUE, 200, dur=6, rise=0.3)
    pop_card(ctx, 540, 1700 - 1700 + 120 + 40, 600, 130, T('узкое'), t, 'УЗКОЕ ОКНО ЖАРА', hexc('#2F7A4A'), size1=58)

def s6(ctx, t):  # blue gets lost on the night sky
    cam(ctx, 1.0, 540, 900, t)
    night(ctx, t, '#1A2550', '#283670')
    city(ctx, GROUND, t)
    fw(ctx, 330, 560, t, SC[5] - 0.25, hexc('#4A6FD0'), 220, dur=5, rise=0.3, glow=0.3, a=0.8)
    fw(ctx, 790, 480, t, SC[5] + 0.2, FRED, 220, dur=5, rise=0.3)
    label(ctx, 330, 900, 'НЕ ВИДНО', hexc('#2B3F8A'), T('теряется'), t, size=44)

def s7(ctx, t):  # outro: bright blue = mastery
    cam(ctx, 1.02 - 0.01*(t - SC[6]), 540, 900, t)
    night(ctx, t, '#0E1230', '#2A2450')
    city(ctx, GROUND, t)
    fw(ctx, 540, 520, t, SC[6] - 0.3, FBLUE, 330, n=32, dur=6, rise=0.3, glow=1.6)
    fw(ctx, 230, 760, t, SC[6] + 0.6, hexc('#6FA0FF'), 160, dur=5, rise=0.3)
    fw(ctx, 860, 740, t, SC[6] + 0.9, hexc('#6FA0FF'), 160, dur=5, rise=0.3)
    cheer = t >= T('высший')
    person(ctx, 380, 1400, 0.5, HERO, dict(look=(0, -1), smile=1.0, la=(165, 10) if cheer else (20, 10), ra=(165, -10) if cheer else (20, -10)))
    person(ctx, 700, 1400, 0.5, HERO2, dict(look=(0, -1), smile=1.0, la=(165, 10) if cheer else (20, 10), ra=(165, -10) if cheer else (20, -10)))
    pop_card(ctx, 540, 870, 700, 140, T("высший"), t, 'ВЫСШИЙ ПИЛОТАЖ', hexc('#2F5FD0'), size1=66)
    qmark(ctx, 900, 220, 0.6, popin(t, T('видел')))


SC = [0.0] + [w - 0.07 for w in (T('цвет'), T('жар'), T('синий', 1), T('мастера'), PREV('ещё'), T('так'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7))]
