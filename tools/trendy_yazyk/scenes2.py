# ================= «Почему язык прилипает к железу на морозе» — scenes =================
KEYS = {'ПРИЛИП!', 'ТАК?', 'ТЁПЛЫЙ', 'МОКРЫЙ.', 'МЕТАЛЛ', 'ТЕПЛО', 'БЫСТРЕЕ', 'ЛЁД.', 'ЛЁД', 'ЯМКИ', 'КЛЕЙ.',
        'МЕДЛЕННО.', 'ТЕПЛЕЕ.', 'ОДИНАКОВАЯ!', 'ХОЛОДНЕЕ.', 'ВОРУЕТ', 'ДЁРГАЙ', 'ТЁПЛОЙ', 'ВОДОЙ:', 'КОММЕНТАРИЯХ!',
        'МОРОЗЕ', 'ПРИЛИП?'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'), zip=hexc('#A8352B'),
            gloves=hexc('#F4BE3C'))
FRIEND = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'), zip=hexc('#3D8A57'),
              gloves=hexc('#F2EFE8'))
TONGUE = hexc('#E8707F'); TONGUE2 = hexc('#C65466'); METAL = hexc('#9AA6B4'); METAL2 = hexc('#6E7A88'); METALL = hexc('#D5DDE6')
WOOD = hexc('#B07A4A'); WOOD2 = hexc('#8A5A33'); HEAT = hexc('#F2683C')

def playground(ctx, t, ground=1500, swings=True):
    """bright winter day: blue sky, sun, trees, snow ground"""
    flat_bg(ctx, hexc('#7FB6E6'), hexc('#CFE6F5'))
    setc(ctx, hexc('#FFF1B8')); circle(ctx, 880, 300, 80); ctx.fill()
    g = cairo.RadialGradient(880, 300, 0, 880, 300, 260); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.45); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    ctx.set_source(g); circle(ctx, 880, 300, 260); ctx.fill()
    for tx, s in ((-20, 1.0), (170, 0.8), (1000, 0.9)):
        setc(ctx, hexc('#2F6B4F')); ctx.new_path(); ctx.move_to(tx, ground - 620*s); ctx.line_to(tx + 150*s, ground - 60); ctx.line_to(tx - 150*s, ground - 60); ctx.close_path(); ctx.fill()
        setc(ctx, SNOW); ctx.new_path(); ctx.move_to(tx, ground - 620*s); ctx.line_to(tx + 55*s, ground - 400*s); ctx.line_to(tx - 55*s, ground - 400*s); ctx.close_path(); ctx.fill()
    if swings:
        setc(ctx, hexc('#5E6B7A')); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(560, ground - 40); ctx.line_to(640, ground - 560); ctx.line_to(720, ground - 40); ctx.stroke()
        ctx.move_to(900, ground - 40); ctx.line_to(980, ground - 560); ctx.line_to(1060, ground - 40); ctx.stroke()
        ctx.move_to(640, ground - 560); ctx.line_to(980, ground - 560); ctx.stroke()
        sw = 0.12*math.sin(t*2.2)
        ctx.save(); ctx.translate(810, ground - 560); ctx.rotate(sw)
        setc(ctx, hexc('#8A96A4')); ctx.set_line_width(8)
        ctx.move_to(-60, 0); ctx.line_to(-60, 360); ctx.stroke(); ctx.move_to(60, 0); ctx.line_to(60, 360); ctx.stroke()
        setc(ctx, RED); rrect(ctx, -85, 350, 170, 30, 10); ctx.fill()
        ctx.restore()
    setc(ctx, SNOW); ctx.rectangle(-900, ground - 50, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#D5DEE8')); ctx.rectangle(-900, ground - 50, 2900, 16); ctx.fill()
    snowfall(ctx, t, 22, 0.85, 4)

def pole(ctx, x, top, bottom, w=64):
    setc(ctx, (0, 0, 0, 0.18)); rrect(ctx, x + 10, top + 10, w, bottom - top, w/2); ctx.fill()
    g = cairo.LinearGradient(x, 0, x + w, 0)
    g.add_color_stop_rgb(0, *METAL2[:3]); g.add_color_stop_rgb(0.35, *METALL[:3]); g.add_color_stop_rgb(1, *METAL2[:3])
    ctx.set_source(g); rrect(ctx, x, top, w, bottom - top, w/2); ctx.fill()
    setc(ctx, SNOW); ellipse(ctx, x + w/2, top + 6, w*0.62, 18); ctx.fill()
    setc(ctx, (1, 1, 1, 0.6))
    for i in range(6):
        circle(ctx, x + w*0.3 + (i % 2)*w*0.35, top + 140 + i*170, 5); ctx.fill()

def heat(ctx, x, y, r, a=1.0):
    if a <= 0 or r <= 0.5: return
    g = cairo.RadialGradient(x, y, 0, x, y, r*1.9); g.add_color_stop_rgba(0, 1, 0.55, 0.25, 0.5*a); g.add_color_stop_rgba(1, 1, 0.55, 0.25, 0)
    ctx.set_source(g); circle(ctx, x, y, r*1.9); ctx.fill()
    setc(ctx, HEAT[:3] + (a,)); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, (1, 0.85, 0.5, 0.8*a)); circle(ctx, x - r*0.3, y - r*0.3, r*0.35); ctx.fill()

def frost_bits(ctx, x, y, r, a, t):
    if a <= 0: return
    for i in range(5):
        ang = i*1.3 + 0.4
        snowflake(ctx, x + math.cos(ang)*r, y + math.sin(ang)*r*0.8, 18, WHITE, t*0.6 + i, a)

def licker(ctx, x, y, s, t, stuck=1.0, frost=1.0, pose=None, tongue_out=1.0):
    """hero at a metal pole on his right; tongue from the mouth to the pole"""
    hx, hy = head_c(x, y, s)
    px = hx + 215*s
    pole(ctx, px, 300, y + 10, 64*s)
    p = dict(hat='ushanka', look=(0.9, 0.1), mouth=0.7, brow=0.8, la=(25, 10), ra=(150, 30))
    if pose: p.update(pose)
    person(ctx, x, y, s, HERO, p)
    my = hy + 70*s
    if tongue_out > 0:
        tl = lerp(0, px + 6*s - hx, tongue_out)
        setc(ctx, TONGUE); rrect(ctx, hx - 4*s, my - 20*s, tl + 4*s, 40*s, 18*s); ctx.fill()
        setc(ctx, TONGUE2); ctx.set_line_width(5*s); ctx.move_to(hx + 20*s, my); ctx.line_to(hx + tl - 16*s, my); ctx.stroke()
        if tongue_out > 0.95: frost_bits(ctx, px + 8*s, my, 44*s, frost, t)
    return hx, hy, px, my

def tongue_big(ctx, cx, cy, s, wet=1.0, t=0.0):
    """big cartoon tongue seen from above"""
    s = max(s, 1e-3)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ctx.new_path(); ctx.move_to(-230 + 14, -300 + 18); ctx.line_to(230 + 14, -300 + 18)
    ctx.curve_to(260 + 14, 120, 120 + 14, 330 + 18, 14, 330 + 18); ctx.curve_to(-120 + 14, 330 + 18, -260 + 14, 120, -230 + 14, -300 + 18); ctx.fill()
    setc(ctx, TONGUE); ctx.new_path(); ctx.move_to(-230, -300); ctx.line_to(230, -300)
    ctx.curve_to(260, 120, 120, 330, 0, 330); ctx.curve_to(-120, 330, -260, 120, -230, -300); ctx.fill()
    setc(ctx, TONGUE2); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -260); ctx.curve_to(10, -60, -10, 100, 0, 220); ctx.stroke()
    setc(ctx, (1, 0.8, 0.85, 0.5))
    for i in range(14):
        circle(ctx, -150 + (i % 5)*75, -200 + (i // 5)*130 + (i % 2)*30, 9); ctx.fill()
    if wet > 0:
        for i, (dx, dy, r) in enumerate(((-120, -120, 26), (110, -40, 22), (-60, 120, 20), (140, 160, 18), (40, -220, 16))):
            droplet(ctx, dx, dy + 6*math.sin(t*3 + i), r*1.3, wet)
    ctx.restore()

def thief_metal(ctx, x, y, s, t, k=1.0):
    """metal bar character with a thief's mask"""
    if k <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -140 + 12, -260 + 14, 280, 520, 60); ctx.fill()
    g = cairo.LinearGradient(-140, 0, 140, 0)
    g.add_color_stop_rgb(0, *METAL2[:3]); g.add_color_stop_rgb(0.35, *METALL[:3]); g.add_color_stop_rgb(1, *METAL2[:3])
    ctx.set_source(g); rrect(ctx, -140, -260, 280, 520, 60); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, -150, -150, 300, 80, 30); ctx.fill()
    for ex in (-55, 55):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -110, 34, 28); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + 10*math.sin(t*2), -108, 10); ctx.fill()
    setc(ctx, hexc('#3A2A2A')); ctx.move_to(-50, -10); ctx.curve_to(-20, 30, 20, 30, 50, -10); ctx.close_path(); ctx.fill()
    ctx.restore()

def sack(ctx, x, y, s, n_in):
    setc(ctx, hexc('#C9A46A')); ctx.new_path(); ctx.move_to(x - 90*s, y - 40*s)
    ctx.curve_to(x - 170*s, y + 160*s, x + 170*s, y + 160*s, x + 90*s, y - 40*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9C7C48')); rrect(ctx, x - 60*s, y - 70*s, 120*s, 40*s, 16*s); ctx.fill()
    for i in range(min(n_in, 5)):
        heat(ctx, x - 50*s + i*25*s, y - 70*s - (i % 2)*15*s, 18*s, 0.9)

def bench(ctx, x, y, w=420):
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, x + 10, y + 12, w, 50, 14); ctx.fill()
    setc(ctx, WOOD2); ctx.rectangle(x + 30, y + 40, 30, 200); ctx.fill(); ctx.rectangle(x + w - 60, y + 40, 30, 200); ctx.fill()
    setc(ctx, WOOD); rrect(ctx, x, y, w, 50, 14); ctx.fill(); rrect(ctx, x, y - 150, w, 46, 14); ctx.fill()
    setc(ctx, WOOD2); ctx.rectangle(x + 30, y - 104, 26, 104); ctx.fill(); ctx.rectangle(x + w - 56, y - 104, 26, 104); ctx.fill()
    setc(ctx, SNOW); rrect(ctx, x + 10, y - 14, w - 20, 20, 10); ctx.fill()

def railing(ctx, x, y, w=420):
    g = cairo.LinearGradient(0, y - 20, 0, y + 20)
    g.add_color_stop_rgb(0, *METALL[:3]); g.add_color_stop_rgb(1, *METAL2[:3])
    ctx.set_source(g); rrect(ctx, x, y - 20, w, 40, 20); ctx.fill()
    setc(ctx, METAL2)
    for i in range(5): ctx.rectangle(x + 20 + i*(w - 60)/4, y + 20, 18, 260); ctx.fill()

def kettle_cup(ctx, x, y, s, tilt):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, -60, -70, 120, 140, 24); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); ctx.set_line_width(16); ctx.new_path(); ctx.arc(-70, 0, 34, math.pi*0.5, math.pi*1.5); ctx.stroke()
    setc(ctx, RED); ctx.rectangle(-60, -20, 120, 24); ctx.fill()
    ctx.restore()

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: licked the pole, tongue stuck
    tp = T('прилип')
    sh = 7 if tp < t < tp + 0.6 else 0
    cam(ctx, 1.12 - 0.02*t, 470, 900, t, shake=sh)
    playground(ctx, t, swings=False)
    out = smooth((t - 0.3)/0.6)
    stuck = t > tp
    pose = dict(brow=0.9 if stuck else 0.0, look=(0.9, 0.0) if not stuck else (0.7, -0.4), sweat=stuck,
                la=(25, 10) if not stuck else (60 + 20*math.sin(t*14), 40), ra=(150, 30))
    licker(ctx, 360, 1580, 0.82, t, frost=smooth((t - 1.2)/0.6), pose=pose, tongue_out=out)
    label(ctx, 540, 230, 'МОРОЗ −20°', NAVY, 0.3, t, 56)
    if stuck: burst(ctx, 820, 1000, 0.55, tp, t, 'ПРИЛИП!', YELLOW, 1.4, 90)
    if t > T('почему') - 0.1: label(ctx, 540, 380, 'ПОЧЕМУ?', RED, T('почему') - 0.1, t, 64)

def s2(ctx, t):  # tongue is warm and wet
    t0 = SC[1]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#F6C9A8'), hexc('#E0957A'))
    k = popin(t, t0 + 0.02)
    tongue_big(ctx, 470, 880, 1.25*k, smooth((t - T('мокрый') + 0.15)/0.3), t)
    scale_therm(ctx, 900, 760, 0.8, 0.82, RED, '+36°', T('тёплый') - 0.1, t)
    label(ctx, 540, 230, 'ЯЗЫК', NAVY, t0 + 0.05, t, 62)
    if t > T('мокрый') - 0.1: pop_card(ctx, 540, 1330, 700, 120, T('мокрый') - 0.1, t, 'ТЁПЛЫЙ И МОКРЫЙ', RED, size1=58)

def s3(ctx, t):  # metal pulls heat much faster than wood
    t0 = SC[2]; tb = T('быстрее')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    for i, (bx, fast, name, col) in enumerate(((290, True, 'МЕТАЛЛ', METALL), (790, False, 'ДЕРЕВО', WOOD))):
        # warm source on top
        setc(ctx, TONGUE); rrect(ctx, bx - 180, 470, 360, 90, 40); ctx.fill()
        if fast:
            g = cairo.LinearGradient(bx - 150, 0, bx + 150, 0)
            g.add_color_stop_rgb(0, *METAL2[:3]); g.add_color_stop_rgb(0.4, *METALL[:3]); g.add_color_stop_rgb(1, *METAL2[:3])
            ctx.set_source(g)
        else: setc(ctx, WOOD)
        rrect(ctx, bx - 150, 580, 300, 620, 30); ctx.fill()
        if not fast:
            setc(ctx, WOOD2); ctx.set_line_width(8)
            for j in range(4):
                ctx.move_to(bx - 110 + j*70, 610); ctx.curve_to(bx - 80 + j*70, 800, bx - 140 + j*70, 1000, bx - 100 + j*70, 1170); ctx.stroke()
        # heat dots travelling down
        n = 10 if fast else 3; sp = 1.6 if fast else 0.35
        for j in range(n):
            ph = ((t - t0)*sp + j/n) % 1
            heat(ctx, bx + 60*math.sin(j*2.1), lerp(520, 1160, ph), 22, smooth((t - t0 - 0.2)/0.3))
        label(ctx, bx, 1290, name, NAVY if fast else ORANGE, t0 + 0.1, t, 60)
    label(ctx, 540, 230, 'КТО ЗАБИРАЕТ ТЕПЛО?', NAVY, t0 + 0.05, t, 54)
    if t > tb - 0.25: pop_card(ctx, 540, 380, 820, 120, tb - 0.25, t, 'ВО МНОГО РАЗ БЫСТРЕЕ', RED, size1=56)

def s4(ctx, t):  # saliva freezes into ice
    t0 = SC[3]; to = T('остывает'); tl = T('лёд')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#5F7FA8'), hexc('#2E3C66'))
    fr = smooth((t - to)/(tl - to + 0.3))
    # tongue (top), saliva layer, metal (bottom), cross-section
    setc(ctx, TONGUE); rrect(ctx, 80, 460, 920, 330, 60); ctx.fill()
    setc(ctx, (1, 0.8, 0.85, 0.5))
    for i in range(10): circle(ctx, 150 + i*90, 520 + (i % 2)*40, 10); ctx.fill()
    mtext(ctx, 'ЯЗЫК', 540, 650, 64, WHITE)
    lc = tuple(lerp(a, b, fr) for a, b in zip(WATER[:3], ICE[:3])) + (1,)
    setc(ctx, lc); ctx.rectangle(80, 790, 920, 110); ctx.fill()
    if fr > 0.05:
        rnd = random.Random(2)
        for i in range(12):
            snowflake(ctx, 120 + i*78, 845 + rnd.uniform(-15, 15), 28*fr, WHITE, rnd.uniform(0, 1), fr)
    else:
        for i in range(8): droplet(ctx, 140 + i*110, 845 + 8*math.sin(t*4 + i), 16, 0.9)
    g = cairo.LinearGradient(0, 900, 0, 1260); g.add_color_stop_rgb(0, *METALL[:3]); g.add_color_stop_rgb(1, *METAL2[:3])
    ctx.set_source(g); rrect(ctx, 80, 900, 920, 330, 30); ctx.fill()
    mtext(ctx, 'МЕТАЛЛ', 540, 1100, 64, hexc('#3A4452'))
    for j in range(6):
        ph = ((t - t0)*1.3 + j/6) % 1
        heat(ctx, 160 + j*150, lerp(700, 1200, ph), 18, 0.85*(1 - fr*0.3))
    label(ctx, 540, 230, 'СИЛЬНЫЙ МОРОЗ', NAVY, t0 + 0.05, t, 56)
    if t > tl - 0.1: pop_card(ctx, 540, 1350, 620, 120, tl - 0.1, t, 'СЛЮНА → ЛЁД', BLUE, size1=60)
    elif t > T('секунду') - 0.1: pop_card(ctx, 540, 1350, 520, 120, T('секунду') - 0.1, t, 'ЗА СЕКУНДУ', RED, size1=60)

def s5(ctx, t):  # ice flows into tiny pits and grips like glue
    t0 = SC[4]; tz = T('затекает'); tk = T('клей')
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#2E3C66'), hexc('#1E1A30'))
    cx, cy, R = 540, 860, 430
    ctx.save(); circle(ctx, cx, cy, R); ctx.clip()
    setc(ctx, hexc('#DDEFFA')); circle(ctx, cx, cy, R); ctx.fill()
    # tongue top
    setc(ctx, TONGUE); ctx.rectangle(cx - R, cy - R, 2*R, R - 60); ctx.fill()
    # metal with pits (zigzag surface)
    surf = [(cx - R + i*60, cy + 80 + (40 if i % 2 else 0) + (25 if i % 3 == 0 else 0)) for i in range(16)]
    fill = smooth((t - tz)/1.3)
    # ice between tongue and metal; first a thin layer, then into pits
    setc(ctx, ICE); ctx.new_path(); ctx.move_to(cx - R, cy - 60)
    ctx.line_to(cx + R, cy - 60)
    for (sx, sy) in reversed(surf): ctx.line_to(sx, lerp(cy + 70, sy, fill) if fill > 0 else cy + 70)
    ctx.close_path(); ctx.fill()
    if fill > 0.2:
        for i, (sx, sy) in enumerate(surf):
            if i % 2: snowflake(ctx, sx, sy - 40, 18, hexc('#6FA6CC'), i + t*0.3, fill)
    g = cairo.LinearGradient(0, cy + 60, 0, cy + R); g.add_color_stop_rgb(0, *METALL[:3]); g.add_color_stop_rgb(1, *METAL2[:3])
    ctx.set_source(g); ctx.new_path(); ctx.move_to(cx - R, cy + R)
    for (sx, sy) in surf: ctx.line_to(sx, sy)
    ctx.line_to(cx + R, cy + R); ctx.close_path(); ctx.fill()
    ctx.restore()
    setc(ctx, hexc('#3A3A48')); ctx.set_line_width(36); circle(ctx, cx, cy, R); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(60)
    ctx.move_to(cx + R*0.72, cy + R*0.72); ctx.line_to(cx + R*0.72 + 160, cy + R*0.72 + 160); ctx.stroke()
    label(ctx, 540, 230, 'ПОД ЛУПОЙ', NAVY, t0 + 0.05, t, 60)
    if t > T('ямки') - 0.1: label(ctx, 300, 1380, 'ЯМКИ', YELLOW, T('ямки') - 0.1, t, 56)
    if t > tk - 0.1: pop_card(ctx, 540, 380, 560, 120, tk - 0.1, t, 'КАК КЛЕЙ!', RED, size1=64)

def s6(ctx, t):  # wood gives heat slowly
    t0 = SC[5]; tm = T('медленно')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#F3D9A8'), hexc('#D9A86A'))
    k = popin(t, t0 + 0.05)
    ctx.save(); ctx.translate(540, 900); ctx.scale(max(k, 1e-3), max(k, 1e-3))
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -320 + 12, -170 + 14, 640, 340, 40); ctx.fill()
    setc(ctx, WOOD); rrect(ctx, -320, -170, 640, 340, 40); ctx.fill()
    setc(ctx, WOOD2); ctx.set_line_width(10)
    for j in range(3):
        ctx.move_to(-300, -100 + j*90); ctx.curve_to(-100, -140 + j*90, 100, -60 + j*90, 300, -100 + j*90); ctx.stroke()
    for ex in (-80, 80):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -20, 38, 42); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex, -12, 12); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(-60, 60); ctx.curve_to(-30, 110, 30, 110, 60, 60); ctx.close_path(); ctx.fill()
    ctx.restore()
    for j in range(2):
        ph = ((t - t0)*0.3 + j/2) % 1
        heat(ctx, 400 + j*280, lerp(560, 720, ph), 24, 0.9*k)
    label(ctx, 540, 230, 'А ДЕРЕВО?', NAVY, t0 + 0.05, t, 60)
    if t > T('такого') - 0.1: check(ctx, 880, 470, 1.0, smooth((t - T('такого') + 0.1)/0.3))
    if t > tm - 0.15: pop_card(ctx, 540, 1330, 860, 120, tm - 0.15, t, 'ОТДАЁТ ТЕПЛО МЕДЛЕННО', ORANGE, size1=52)

def s7(ctx, t):  # touch bench and railing: bench feels warmer
    t0 = SC[6]; tb = T('скамейка')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    playground(ctx, t, swings=False)
    bench(ctx, 40, 1180, 380)
    railing(ctx, 660, 1060, 420)
    person(ctx, 540, 1580, 0.78, HERO, dict(hat='ushanka', la=(70, 60), ra=(70, 60), look=(0, 0.2),
                                             smile=0.4 if t > tb else 0.0, brow=0.2))
    hx, hy = head_c(540, 1580, 0.78); breath(ctx, hx + 90, hy + 70, 0.8, t, 0.6)
    if t > tb - 0.1:
        k = smooth((t - tb + 0.1)/0.4)
        g = cairo.RadialGradient(230, 1150, 0, 230, 1150, 300); g.add_color_stop_rgba(0, 1, 0.6, 0.3, 0.45*k); g.add_color_stop_rgba(1, 1, 0.6, 0.3, 0)
        ctx.set_source(g); circle(ctx, 230, 1150, 300); ctx.fill()
        pop_card(ctx, 230, 860, 360, 110, tb - 0.1, t, 'ТЕПЛЕЕ', ORANGE, size1=58)
        pop_card(ctx, 870, 860, 360, 110, tb + 0.15, t, 'БРР!', BLUE, size1=58)
    label(ctx, 540, 230, 'ПОТРОГАЙ НА МОРОЗЕ', NAVY, t0 + 0.05, t, 54)

def s8(ctx, t):  # same temperature; metal just steals heat faster
    t0 = SC[7]; tm = T('металл', 1); tv = T('ворует')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    if t < tm - 0.05:
        flat_bg(ctx, hexc('#7FB6E6'), hexc('#CFE6F5'))
        scale_therm(ctx, 300, 820, 1.0, 0.2, BLUE, '−15°', t0 + 0.05, t)
        scale_therm(ctx, 780, 820, 1.0, 0.2, BLUE, '−15°', t0 + 0.25, t)
        label(ctx, 300, 1260, 'ДЕРЕВО', ORANGE, t0 + 0.1, t, 54); label(ctx, 780, 1260, 'МЕТАЛЛ', NAVY, t0 + 0.3, t, 54)
        if t > T('одинаковая') - 0.1:
            k = popin(t, T('одинаковая') - 0.1)
            ctx.save(); ctx.translate(540, 700); ctx.scale(k, k); setc(ctx, RED)
            rrect(ctx, -60, -40, 120, 26, 12); ctx.fill(); rrect(ctx, -60, 14, 120, 26, 12); ctx.fill(); ctx.restore()
            pop_card(ctx, 540, 380, 800, 120, T('одинаковая') - 0.1, t, 'ТЕМПЕРАТУРА ОДНА', RED, size1=54)
        label(ctx, 540, 230, 'ГРАДУСНИК ГОВОРИТ:', NAVY, t0 + 0.05, t, 52)
    else:
        flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
        thief_metal(ctx, 380, 900, 1.0, t, popin(t, tm - 0.05))
        caught = int(clamp((t - tv + 0.3)/1.2)*5)
        for j in range(5):
            if j < caught: continue
            ph = ((t - tm)*0.7 + j/5) % 1
            heat(ctx, 840 - 60*math.sin(j*1.7 + t), 520 + j*170, 26, 0.95)
        sack(ctx, 640, 1200, 1.0, caught)
        pop_card(ctx, 540, 260, 760, 120, tm - 0.05, t, 'НЕ ХОЛОДНЕЕ...', NAVY, size1=58)
        if t > tv - 0.1: pop_card(ctx, 540, 400, 760, 120, tv - 0.1, t, 'ВОРУЕТ ТЕПЛО!', RED, size1=60)

def s9(ctx, t):  # stuck? don't pull, pour warm water
    t0 = SC[8]; td = T('дёргай'); tpo = T('полей'); tr = T('растает'); to = T('отпустит')
    cam(ctx, 1.06, 470, 900, t)
    playground(ctx, t, swings=False)
    free = smooth((t - to)/0.4)
    melt = smooth((t - tr)/0.6)
    pose = dict(brow=0.9*(1 - free), sweat=free < 0.5, look=(0.7, -0.3) if free < 0.5 else (-0.3, 0.2),
                smile=0.7 if free > 0.5 else 0.0, mouth=0.7 if free < 0.5 else 0.0, la=(25, 10), ra=(150, 30) if free < 0.5 else (30, 10))
    hx, hy, px, my = licker(ctx, 360, 1580, 0.82, t, frost=1 - melt, pose=pose, tongue_out=1 - free)
    # friend pours warm water from a mug
    if t > tpo - 0.4:
        fx = lerp(1300, 800, smooth((t - tpo + 0.4)/0.5))
        person(ctx, fx, 1580, 0.74, FRIEND, dict(la=(150, 40), ra=(25, 10), look=(-0.8, 0.2), smile=0.5))
        cupx, cupy = fx - 125, 955
        tilt = -0.9*smooth((t - tpo)/0.3)
        kettle_cup(ctx, cupx, cupy, 0.8, tilt)
        if tpo < t < to + 0.2:
            setc(ctx, WATER[:3] + (0.85,)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(cupx - 40, cupy - 20); ctx.curve_to(cupx - 80, cupy + 20, px + 40, my - 60, px + 30, my - 5); ctx.stroke()
            for i in range(3):
                ph = (t*1.2 + i/3) % 1
                setc(ctx, (1, 1, 1, 0.5*(1 - ph))); circle(ctx, cupx - 20 + i*20, cupy - 90 - ph*90, 16 + 12*ph); ctx.fill()
    if td - 0.1 < t < tpo - 0.1:
        k = popin(t, td - 0.1)
        arrow(ctx, hx - 40, hy - 260, hx - 260, hy - 260, RED, 26, k)
        xcross(ctx, hx - 150, hy - 260, 1.0, smooth((t - td)/0.3))
        pop_card(ctx, 540, 380, 680, 120, td - 0.1, t, 'НЕ ДЁРГАЙ!', RED, size1=62)
    if t > tpo - 0.1 and t < to:
        pop_card(ctx, 540, 380, 720, 120, tpo - 0.1, t, 'ТЁПЛАЯ ВОДА', ORANGE, size1=60)
    if t > to:
        check(ctx, 820, 560, 1.2, smooth((t - to)/0.3))
        pop_card(ctx, 540, 380, 620, 120, to, t, 'СВОБОДЕН!', GREEN, size1=62)
    label(ctx, 540, 230, 'ПРИЛИП?', NAVY, t0 + 0.05, t, 60)

def s10(ctx, t):  # CTA: metal swings on the playground
    t0 = SC[9]; tp = T('пиши')
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    playground(ctx, t, swings=True)
    ph = (t - t0)*2.4; bob = 8*abs(math.sin(ph*math.pi))
    person(ctx, 300, 1580 - bob, 0.82, HERO, dict(hat='ushanka', la=(150, 40 + 20*math.sin(t*6)), ra=(25, 10), smile=0.8, look=(0.4, 0.1)))
    hx, hy = head_c(300, 1580 - bob, 0.82); breath(ctx, hx + 90, hy + 70, 0.8, t, 0.6)
    label(ctx, 540, 230, 'ЖЕЛЕЗНЫЕ КАЧЕЛИ', NAVY, t0 + 0.05, t, 56)
    if t > tp - 0.1: label(ctx, 540, 380, 'ПИШИ В КОММЕНТАРИЯХ', RED, tp - 0.1, t, 50)

def scale_therm(ctx, x, y, s, val, col, txt, t_in, t):
    k = popin(t, t_in)
    if k <= 0.01: return
    thermo(ctx, x, y, s*k, val, col)
    if k > 0.6: label(ctx, x, y + 170*s, txt, col, t_in + 0.1, t, 54)

SC = [0.0] + [w - 0.07 for w in (T('язык', 1), PREV('металл'), PREV('сильный'), T('лёд', 1), PREV('деревом', 0, 2),
                                  T('потрогай'), T('хотя'), T('прилип', 1), PREV('тебя'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]
