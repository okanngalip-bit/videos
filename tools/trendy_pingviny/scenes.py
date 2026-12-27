# ================= «Почему пингвины не отмораживают лапы» — scenes =================
KEYS = {'ПИНГВИНЫ', 'ОТМОРАЖИВАЮТ', 'ЛАПЫ?', 'ЛЬДУ', 'ШЕРСТИ,', 'НОСКОВ!', 'СЕКРЕТ', 'ТЕПЛООБМЕННИКЕ.', 'ТЁПЛАЯ',
        'ВПЛОТНУЮ', 'ХОЛОДНАЯ.', 'ТЕПЛО,', 'ТЕЛО.', 'ПОВОРОТ:', 'ХОЛОДНЫЕ', 'СПЕЦИАЛЬНО!', 'ЛЕДЯНЫЕ', 'НЕ', 'ОТДАЮТ',
        'ЗАМЁРЗЛИ', 'ПОДКАЧИВАЕТ', 'КРОВИ.', 'ТРЮК', 'УТОК', 'ЧАЕК.', 'СЛАБЕНЬКАЯ', 'ПАЛЬЦЫ', 'МЁРЗНУТ.', 'НОГИ?',
        'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#A8352B'),
            gloves=hexc('#F4BE3C'))
PBLACK = hexc('#22232B'); PBELLY = hexc('#F6F3EA'); PORANGE = hexc('#F2A23A'); PORANGE2 = hexc('#D9822A')
ARTERY = hexc('#E0483B'); VEIN = hexc('#4F8FD8'); ICE2 = hexc('#A9D8F0')

def ice_scene(ctx, t, horizon=1250, snow=30):
    flat_bg(ctx, hexc('#24284A'), hexc('#4A4472'))
    setc(ctx, hexc('#F4E6B8')); circle(ctx, 840, 330, 60); ctx.fill()
    setc(ctx, hexc('#24284A')); circle(ctx, 866, 316, 54); ctx.fill()
    # far icebergs
    setc(ctx, hexc('#5A6A9A'))
    ctx.move_to(-100, horizon); ctx.line_to(60, horizon - 220); ctx.line_to(180, horizon - 160); ctx.line_to(300, horizon); ctx.close_path(); ctx.fill()
    ctx.move_to(620, horizon); ctx.line_to(760, horizon - 280); ctx.line_to(860, horizon - 200); ctx.line_to(1200, horizon); ctx.close_path(); ctx.fill()
    setc(ctx, ICE); ctx.rectangle(-900, horizon, 2900, 1400); ctx.fill()
    setc(ctx, hexc('#B9DDF0')); ctx.rectangle(-900, horizon, 2900, 40); ctx.fill()
    snowfall(ctx, t, snow, 0.7, 3)

def penguin(ctx, x, y, s, t, look=(0, 0), flap=0.0, mood='calm', feet_col=None, bob=True, xray=0.0):
    """cute flat penguin, feet at (x,y)"""
    ctx.save(); ctx.translate(x, y + (6*math.sin(t*3) if bob else 0)*s); ctx.scale(s, s)
    fc = feet_col or PORANGE
    # feet
    for sd in (-1, 1):
        setc(ctx, fc); ellipse(ctx, sd*70, -14, 70, 24); ctx.fill()
        setc(ctx, PORANGE2 if feet_col is None else fc)
        for k in (-1, 0, 1): circle(ctx, sd*70 + k*40, -6, 10); ctx.fill()
    # body
    setc(ctx, PBLACK); ellipse(ctx, 0, -300, 190, 290); ctx.fill()
    # wings
    for sd in (-1, 1):
        ang = sd*(0.25 + 0.35*flap*abs(math.sin(t*10)))
        ctx.save(); ctx.translate(sd*170, -380); ctx.rotate(-ang)
        setc(ctx, PBLACK); ellipse(ctx, sd*20, 120, 42, 140); ctx.fill(); ctx.restore()
    setc(ctx, PBELLY); ellipse(ctx, 0, -250, 140, 220); ctx.fill()
    # head
    setc(ctx, PBLACK); circle(ctx, 0, -560, 150); ctx.fill()
    setc(ctx, PBELLY); ellipse(ctx, 0, -520, 110, 95); ctx.fill()
    # eyes (big round, small pupils)
    lx, ly = look
    for ex in (-48, 48):
        setc(ctx, hexc('#FFFFFF')); ellipse(ctx, ex, -565, 36, 40); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + lx*12, -560 + ly*12, 10); ctx.fill()
    if mood == 'worried':
        setc(ctx, PBLACK); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sd in (-1, 1): ctx.move_to(sd*72, -628); ctx.line_to(sd*24, -612); ctx.stroke()
    # beak
    setc(ctx, PORANGE); ctx.move_to(-34, -510); ctx.line_to(34, -510); ctx.line_to(0, -462); ctx.close_path(); ctx.fill()
    # cheeks
    setc(ctx, hexc('#F08A80', 0.6)); circle(ctx, -88, -500, 18); ctx.fill(); circle(ctx, 88, -500, 18); ctx.fill()
    if xray > 0:
        # two vessels going down into the right foot
        for (dx, col) in ((-14, ARTERY), (14, VEIN)):
            setc(ctx, col[:3] + (xray,)); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(40 + dx, -330); ctx.curve_to(40 + dx, -160, 70 + dx, -90, 70 + dx, -20); ctx.stroke()
        setc(ctx, ARTERY[:3] + (xray,)); circle(ctx, 26, -340, 26); ctx.fill()
    ctx.restore()

def duck(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, PORANGE)
    for sd in (-1, 1): ellipse(ctx, sd*40, -12, 46, 16); ctx.fill()
    setc(ctx, PORANGE2); ctx.rectangle(-46, -80, 12, 70); ctx.fill(); ctx.rectangle(34, -80, 12, 70); ctx.fill()
    setc(ctx, hexc('#8A6A4A')); ellipse(ctx, 0, -170, 150, 100); ctx.fill()
    setc(ctx, hexc('#6E5236')); ellipse(ctx, 30, -180, 90, 55); ctx.fill()
    setc(ctx, hexc('#2F7A4F')); circle(ctx, -110, -310, 70); ctx.fill()
    setc(ctx, hexc('#2F7A4F')); rrect(ctx, -140, -290, 60, 120, 28); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -140, -245, 60, 14, 6); ctx.fill()
    setc(ctx, hexc('#F4BE3C')); ellipse(ctx, -185, -300, 46, 18); ctx.fill()
    setc(ctx, hexc('#FFFFFF')); circle(ctx, -118, -325, 20); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, -124, -322, 7); ctx.fill()
    ctx.restore()

def gull(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, PORANGE2); ctx.rectangle(-36, -90, 12, 80); ctx.fill(); ctx.rectangle(24, -90, 12, 80); ctx.fill()
    setc(ctx, PORANGE)
    for sd in (-1, 1): ellipse(ctx, sd*30, -12, 42, 14); ctx.fill()
    setc(ctx, hexc('#F2F2F0')); ellipse(ctx, 0, -180, 130, 95); ctx.fill()
    setc(ctx, hexc('#9AA3AE')); ellipse(ctx, 40, -195, 110, 55); ctx.fill()
    setc(ctx, hexc('#2A2A2A')); ctx.move_to(130, -200); ctx.line_to(200, -175); ctx.line_to(130, -170); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F2F2F0')); circle(ctx, 110, -300, 62); ctx.fill()
    setc(ctx, hexc('#F4BE3C')); ctx.move_to(165, -305); ctx.line_to(230, -295); ctx.line_to(165, -282); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FFFFFF')); circle(ctx, 120, -318, 18); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 127, -316, 7); ctx.fill()
    ctx.restore()

def heart(ctx, x, y, r, t, beat=1.0):
    k = 1 + 0.12*beat*max(0, math.sin(t*9))
    ctx.save(); ctx.translate(x, y); ctx.scale(r*k, r*k)
    setc(ctx, ARTERY); ctx.move_to(0, 0.9); ctx.curve_to(-1.4, -0.1, -0.7, -1.2, 0, -0.45); ctx.curve_to(0.7, -1.2, 1.4, -0.1, 0, 0.9); ctx.fill()
    ctx.restore()

def lerpc(a, b, u): return tuple(a[i] + (b[i] - a[i])*u for i in range(3)) + (1,)

def exchanger(ctx, x0, y0, y1, t, k=1.0, heat=1.0):
    """two vertical tubes side by side: artery (left, down) and vein (right, up)"""
    gap = 150; wd = 110
    ax, vx = x0 - gap/2, x0 + gap/2
    # tubes
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *ARTERY[:3]); g.add_color_stop_rgb(1, *lerpc(ARTERY, VEIN, 0.75)[:3])
    ctx.set_source(g); rrect(ctx, ax - wd/2, y0, wd, (y1 - y0)*k, 50); ctx.fill()
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *lerpc(VEIN, ARTERY, 0.75)[:3]); g.add_color_stop_rgb(1, *VEIN[:3])
    ctx.set_source(g); rrect(ctx, vx - wd/2, y0, wd, (y1 - y0)*k, 50); ctx.fill()
    # flowing cells
    L = y1 - y0
    for i in range(7):
        u = ((t*0.25 + i/7) % 1)
        yy = y0 + 40 + u*(L - 80)
        if yy < y0 + (L*k) - 30:
            setc(ctx, lerpc(hexc('#FFB0A0'), hexc('#CFE6FF'), u)); ellipse(ctx, ax, yy, 30, 20); ctx.fill()
        yv = y1 - 40 - u*(L - 80)
        if yv < y0 + (L*k) - 30:
            setc(ctx, lerpc(hexc('#CFE6FF'), hexc('#FFB0A0'), u)); ellipse(ctx, vx, yv, 30, 20); ctx.fill()
    # direction arrows
    arrow(ctx, ax - 120, y0 + 60, ax - 120, y0 + 300, ARTERY, 20, k)
    arrow(ctx, vx + 120, y1 - 60, vx + 120, y1 - 300, VEIN, 20, k)
    # heat transfer arrows
    if heat > 0:
        for j in range(4):
            yy = y0 + 160 + j*(L - 320)/3
            ph = (t*1.5 + j*0.3) % 1
            setc(ctx, YELLOW[:3] + (heat*(1 - ph*0.6),))
            xx = ax + 20 + ph*60
            ctx.move_to(xx, yy - 22); ctx.line_to(xx + 40, yy); ctx.line_to(xx, yy + 22); ctx.close_path(); ctx.fill()

def waves_up(ctx, x, y, t, n, col, a=1.0, h=160):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        xx = x + (i - (n - 1)/2)*60
        ph = (t*0.8 + i*0.25) % 1
        yy = y + 60 - ph*h
        ctx.move_to(xx, yy)
        for k in range(1, 7): ctx.line_to(xx + 14*math.sin(k*1.3 + t*5), yy - k*14)
        ctx.stroke()

def hand(ctx, x, y, s, t, cold=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, SKIN); rrect(ctx, -110, -90, 220, 200, 60); ctx.fill()
    rrect(ctx, -80, 90, 160, 120, 30); ctx.fill()
    for i, (dx, ln) in enumerate(((-80, 150), (-27, 190), (27, 180), (80, 140))):
        setc(ctx, SKIN); rrect(ctx, dx - 24, -90 - ln, 48, ln + 30, 24); ctx.fill()
        setc(ctx, lerpc(SKIN, hexc('#7FA8E0'), cold)); rrect(ctx, dx - 24, -90 - ln, 48, 70, 24); ctx.fill()
    ctx.save(); ctx.translate(-120, -20); ctx.rotate(-0.7)
    setc(ctx, SKIN); rrect(ctx, -24, -130, 48, 150, 24); ctx.fill()
    setc(ctx, lerpc(SKIN, hexc('#7FA8E0'), cold)); rrect(ctx, -24, -130, 48, 60, 24); ctx.fill()
    ctx.restore()
    ctx.restore()

# ---------- 1: hook — penguin on ice, no fur, no socks ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.015*t, 540, 960, t)
    ice_scene(ctx, t)
    penguin(ctx, 540, 1420, 0.95, t, look=(0, 0.6), mood='calm')
    pop_card(ctx, 540, 200, 880, 150, 0.25, t, 'ПОЧЕМУ НЕ МЁРЗНУТ ЛАПЫ?', YELLOW, bg=hexc('#2F3A4F'), size1=62)
    if t > T('шерсти') - 0.05:
        k = popin(t, T('шерсти') - 0.05)
        ctx.save(); ctx.translate(210, 600); ctx.scale(1.6*k, 1.6*k)
        setc(ctx, hexc('#9A6340')); ellipse(ctx, 0, 0, 90, 70); ctx.fill()
        for i in range(6): setc(ctx, hexc('#7A4A2E')); circle(ctx, -60 + i*24, -50 + 10*math.sin(i), 26); ctx.fill()
        ctx.restore(); xmark(ctx, 210, 600, 1.6, k)
    if t > T('носков') - 0.05:
        k = popin(t, T('носков') - 0.05)
        ctx.save(); ctx.translate(850, 600); ctx.scale(1.3*k, 1.3*k)
        setc(ctx, RED); rrect(ctx, -40, -110, 80, 150, 26); ctx.fill(); rrect(ctx, -40, 0, 140, 70, 34); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -46, -120, 92, 34, 12); ctx.fill()
        ctx.restore(); xmark(ctx, 870, 600, 1.6, k)

# ---------- 2: secret — x-ray of the leg ----------
def s2(ctx, t):
    t0 = SC[1]; u = smooth((t - t0)/0.8)
    cam(ctx, 1.0 + 0.5*u, 540 + 60*u, 960 + 250*u, t)
    ice_scene(ctx, t)
    penguin(ctx, 540, 1420, 0.95, t, look=(0.5, 0.8), xray=smooth((t - t0 - 0.3)/0.6), bob=False)
    ctx.identity_matrix()
    pop_card(ctx, 540, 220, 900, 200, t0 + 0.3, t, 'СЕКРЕТ:', YELLOW, 'ЖИВОЙ ТЕПЛООБМЕННИК', WHITE, size1=64, size2=58, bg=hexc('#2F3A4F'))

# ---------- 3: the exchanger itself ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    k = smooth((t - t0)/0.6)
    heart(ctx, 465, 330, 70, t)
    label(ctx, 300, 330, 'СЕРДЦЕ', RED, t0 + 0.2, t, 46)
    exchanger(ctx, 540, 430, 1300, t, k, heat=smooth((t - T('тёплая', 1))/0.4))
    # foot at bottom
    setc(ctx, PORANGE); ellipse(ctx, 540, 1350, 260, 70); ctx.fill()
    setc(ctx, PORANGE2)
    for i in (-1, 0, 1): circle(ctx, 540 + i*130, 1380, 30); ctx.fill()
    if t > T('тело') - 0.1:
        pop_card(ctx, 540, 170, 860, 120, T('тело') - 0.1, t, 'ТЕПЛО — ОБРАТНО В ТЕЛО', ORANGE, size1=54)
    else:
        label(ctx, 300, 900, 'ТЁПЛАЯ', ARTERY, t0 + 0.6, t, 46)
        label(ctx, 790, 900, 'ХОЛОДНАЯ', VEIN, T('холодная') - 0.1, t, 46)

# ---------- 4: twist — cold on purpose ----------
def foot_panel(ctx, cx, t, warm, t_in):
    k = popin(t, t_in)
    if k <= 0: return
    ctx.save(); ctx.translate(cx, 1050); ctx.scale(k, k)
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, -240, -420, 480, 700, 40); ctx.fill()
    setc(ctx, ICE); rrect(ctx, -220, 120, 440, 140, 30); ctx.fill()
    col = hexc('#F07A3A') if warm else hexc('#B9D4F0')
    setc(ctx, col); ellipse(ctx, 0, 100, 160, 46); ctx.fill()
    for i in (-1, 0, 1): circle(ctx, i*80, 118, 22); ctx.fill()
    ctx.restore()
    if warm:
        ctx.save(); ctx.translate(cx, 1050); ctx.scale(k, k)
        waves_up(ctx, 0, 230, t, 5, RED, 0.9, 140)
        mtext(ctx, 'ТЁПЛАЯ', 0, -320, 54, WHITE)
        mtext(ctx, 'ТЕРЯЕТ МНОГО', 0, -240, 40, RED)
        ctx.restore()
    else:
        ctx.save(); ctx.translate(cx, 1050); ctx.scale(k, k)
        waves_up(ctx, 0, 230, t, 1, BLUE, 0.6, 60)
        mtext(ctx, 'ХОЛОДНАЯ', 0, -320, 54, WHITE)
        mtext(ctx, 'ТЕРЯЕТ ЧУТЬ', 0, -240, 40, GREEN)
        ctx.restore()

def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#24284A'), hexc('#4A4472'))
    snowfall(ctx, t, 18, 0.5, 5)
    if t < T('почти') - 0.1:
        penguin(ctx, 540, 1400, 0.9, t, look=(0, 0.7), feet_col=hexc('#B9D4F0'))
        thermo(ctx, 900, 1320, 1.0, 0.12, BLUE)
        burst(ctx, 540, 470, 1.1, T('холодные') - 0.1, t, 'СПЕЦИАЛЬНО!', YELLOW, 2.0, 92)
        pop_card(ctx, 540, 200, 700, 120, t0 + 0.1, t, 'ПОВОРОТ', RED, size1=64)
    else:
        foot_panel(ctx, 290, t, True, T('почти') - 0.1)
        foot_panel(ctx, 790, t, False, T('почти') + 0.25)
        if t > T('отдают') - 0.1: check(ctx, 790, 560, 1.0, popin(t, T('отдают') - 0.1))
        pop_card(ctx, 540, 250, 880, 140, T('почти') - 0.1, t, 'ЛЬДУ ПОЧТИ НЕЧЕГО ОТДАТЬ', YELLOW, size1=54, bg=hexc('#2F3A4F'))

# ---------- 5: frost -> a bit more warm blood ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0, 540, 960, t, shake=4)
    ice_scene(ctx, t, snow=70)
    u = smooth((t - T('подкачивает'))/1.2)
    penguin(ctx, 460, 1420, 0.9, t, look=(0.3, 0.8), mood='worried' if u < 0.5 else 'calm',
            feet_col=lerpc(hexc('#9FC6F0'), PORANGE, u), xray=1.0)
    heart(ctx, 482, 1110, 46, t, 1 + u)
    thermo(ctx, 900, 1320, 1.0, 0.12 + 0.18*u, lerpc(BLUE, ORANGE, u))
    pop_card(ctx, 540, 200, 760, 120, t0 + 0.1, t, 'МОРОЗ КРЕПЧАЕТ', BLUE, size1=60)
    if t > T('подкачивает') - 0.1:
        pop_card(ctx, 540, 380, 760, 120, T('подкачивает') - 0.1, t, '+ ЧУТЬ ТЕПЛЕЕ', ORANGE, size1=60)

# ---------- 6: ducks and gulls too ----------
def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    ice_scene(ctx, t, snow=20)
    penguin(ctx, 540, 1430, 0.7, t, look=(0, 0.3))
    if t > T('уток') - 0.15:
        k = popin(t, T('уток') - 0.15)
        ctx.save(); ctx.translate(240, 1440); ctx.scale(0.85*k, 0.85*k); duck(ctx, 0, 0, 1.0, t); ctx.restore()
        check(ctx, 230, 1060, 0.8, k)
    if t > T('чаек') - 0.15:
        k = popin(t, T('чаек') - 0.15)
        ctx.save(); ctx.translate(915, 1440); ctx.scale(-0.85*k, 0.85*k); gull(ctx, 0, 0, 1.0, t); ctx.restore()
        check(ctx, 880, 1060, 0.8, k)
    pop_card(ctx, 540, 220, 760, 120, t0 + 0.05, t, 'ТОТ ЖЕ ТРЮК', YELLOW, size1=62, bg=hexc('#2F3A4F'))

# ---------- 7: humans — weak system, cold fingers ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0, 540, 960, t)
    street(ctx, t)
    jx = 4*math.sin(t*40)
    person(ctx, 300 + jx, 1500, 0.62, HERO, dict(la=(-25, 60), ra=(-25, 60), hat='ushanka', brow=1.0, mouth=0.3))
    hx, hy = head_c(300, 1500, 0.62)
    breath(ctx, hx + 50, hy + 40, 0.7, t, 0.7)
    cold = smooth((t - T('пальцы'))/0.6)
    if t > T('система') - 0.1:
        k = popin(t, T('система') - 0.1)
        ctx.save(); ctx.translate(770, 980); ctx.scale(k, k)
        setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 230); ctx.fill()
        hand(ctx, 0, 60, 0.85, t, cold)
        ctx.restore()
        for i in range(3):
            if cold > 0: snowflake(ctx, 640 + i*130, 700 + 40*math.sin(t*2 + i), 26*cold, ICE2)
    pop_card(ctx, 540, 220, 860, 120, T('система') - 0.1, t, 'У НАС — СЛАБЕНЬКАЯ', RED, size1=60)

# ---------- 8: CTA ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    ice_scene(ctx, t, snow=20)
    penguin(ctx, 330, 1450, 0.7, t, look=(0.6, -0.2), flap=1.0)
    person(ctx, 760, 1460, 0.58, HERO, dict(la=(150, 20), ra=(-25, 60), hat='ushanka', smile=0.6, look=(-0.5, -0.3)))
    if t > T('пиши') - 0.1:
        k = popin(t, T('пиши') - 0.1)
        ctx.save(); ctx.translate(540, 330); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -250 + 10, -110 + 14, 500, 200, 50); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -250, -110, 500, 200, 50); ctx.fill()
        ctx.move_to(-120, 80); ctx.line_to(-170, 160); ctx.line_to(-40, 80); ctx.close_path(); ctx.fill()
        for i in range(3):
            setc(ctx, (YELLOW, RED, GREEN)[i]); circle(ctx, -110 + i*110, -10, 34 + 6*math.sin(t*6 + i)); ctx.fill()
        ctx.restore()

SC = [0.0] + [w - 0.07 for w in (T('секрет'), T('тёплая'), PREV('вот'), PREV('чтобы'), T('такой'), PREV('нас', 0, 2), PREV('тебя', 0, 2))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8))]
