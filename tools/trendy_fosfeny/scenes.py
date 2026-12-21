# ================= «Почему видишь звёзды, если потереть глаза» — scenes =================
KEYS = {'ЗВЁЗДЫ.', 'СВЕТ', 'СЕТЧАТКОЙ.', 'СЕТЧАТКУ,', 'МОЗГ.', 'НАЖИМА.', 'УЗОРЫ.', 'ФОСФЕНАМИ.', '1666', 'НЬЮТОН', 'ИГЛУ',
        'ПОВТОРЯЙ!', 'АПОЛЛОНА', 'ВСПЫШКИ', 'ЧАСТИЦЫ', 'КРУГИ'}
HERO = dict(top=hexc('#5FA8D3'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
NEWTON = dict(top=hexc('#7A3B2E'), pants=hexc('#3A2A22'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=hexc('#F2EFE8'), hair=hexc('#E9E4DA'))
ASTRO = dict(top=hexc('#ECEAE4'), pants=hexc('#D8D5CC'), shoes=hexc('#9A968E'), hair=hexc('#2A1A12'))
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); PURPLE = hexc('#9B6BD3'); PINKC = hexc('#E88CA0')
RAINBOW = (RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE)

def star(ctx, x, y, r):
    ctx.new_path()
    for i in range(10): rr = r if i % 2 == 0 else r*0.42; an = -math.pi/2 + i*math.pi/5; ctx.line_to(x + rr*math.cos(an), y + rr*math.sin(an))
    ctx.close_path(); ctx.fill()

def sparks(ctx, cx, cy, t, t0, n=14, spread=330, seed=1, a=1.0, size=34):
    """twinkling coloured stars around a point"""
    if t < t0: return
    for i in range(n):
        rnd = random.Random(seed*1000 + i); ang = rnd.uniform(0, 6.28); d = rnd.uniform(0.35, 1.0)*spread
        k = popin(t, t0 + i*0.04); tw = 0.6 + 0.4*math.sin(t*9 + i*1.7)
        col = RAINBOW[i % len(RAINBOW)] if i % 3 else (1, 1, 0.9)
        setc(ctx, col[:3] + (a*tw,)); star(ctx, cx + math.cos(ang)*d, cy + math.sin(ang)*d*0.8, size*k*rnd.uniform(0.6, 1.2))

def rub_hands(ctx, x, y, s, t, outfit, rub=True):
    """forearms + fists drawn over the eyes of person() with feet at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -260)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        wob = 10*math.sin(t*16 + sd) if rub else 0
        ex, ey = sd*190, -330; hx, hy = sd*50 + wob, -405 + 0.6*wob
        setc(ctx, outfit['top']); ctx.set_line_width(60); ctx.move_to(sd*108, -262); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        setc(ctx, SKIN); circle(ctx, hx, hy, 40); ctx.fill(); setc(ctx, hexc('#D99A74')); ctx.set_line_width(6)
        for k in (-14, 4): ctx.move_to(hx - 22, hy + k); ctx.line_to(hx + 22, hy + k); ctx.stroke()
    ctx.restore()

def lamp(ctx, x, y, s, on=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if on > 0:
        g = cairo.RadialGradient(0, -60, 0, 0, -60, 300); g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.6*on); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
        ctx.set_source(g); circle(ctx, 0, -60, 300); ctx.fill()
    setc(ctx, hexc('#2A2A30')); rrect(ctx, -8, -400, 16, 260, 8); ctx.fill()
    setc(ctx, YELLOW if on > 0.2 else hexc('#8A8578')); circle(ctx, 0, -60, 90); ctx.fill()
    setc(ctx, hexc('#C9C4B8')); rrect(ctx, -40, -170, 80, 60, 12); ctx.fill(); ctx.restore()

def finger(ctx, x, y, s, ang, push=0.0):
    """index finger pointing along ang (radians), tip at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.translate(-push*0, 0); ctx.scale(s, s)
    setc(ctx, SKIN); rrect(ctx, -420, -42, 440, 84, 42); ctx.fill()
    setc(ctx, hexc('#F3D3C0')); rrect(ctx, -46, -30, 40, 52, 16); ctx.fill()
    setc(ctx, hexc('#D99A74')); ctx.set_line_width(6); ctx.move_to(-150, -30); ctx.line_to(-150, 30); ctx.stroke(); ctx.move_to(-280, -32); ctx.line_to(-280, 32); ctx.stroke()
    setc(ctx, HERO['top']); rrect(ctx, -700, -95, 300, 190, 60); ctx.fill(); ctx.restore()

def pulse_path(ctx, pts, t, t0, col=YELLOW, n=3, r=22, speed=0.9):
    if t < t0: return
    L = len(pts) - 1
    for i in range(n):
        u = ((t - t0)*speed + i/n) % 1.0; f = u*L; j = min(int(f), L - 1); v = f - j
        x = lerp(pts[j][0], pts[j+1][0], v); y = lerp(pts[j][1], pts[j+1][1], v)
        setc(ctx, col[:3] + (0.35,)); circle(ctx, x, y, r*1.9); ctx.fill(); setc(ctx, GLOWC); circle(ctx, x, y, r); ctx.fill()
GLOWC = hexc('#FFF4C8')

def nerve_pts(cx, cy, R, bx, by):
    return [(cx + 0.9*R, cy + 0.28*R), (cx + 1.32*R, cy + 0.56*R), (bx - 60, by - 120), (bx, by)]

def dark_bg(ctx, top='#1A1630', bot='#0E0C1A'):
    sky(ctx, top, bot, -400, 2400); setc(ctx, (1, 1, 1, 0.035))
    for i in range(-4, 14): circle(ctx, 100 + (i % 4)*300, i*170, 60); ctx.fill()

def s1(ctx, t):
    tz = T('вспыхнут') - 0.1; tq = T('откуда') - 0.1; cam(ctx, 1.05 + 0.02*t, 540, 980, t); dark_bg(ctx, '#2A2148', '#141024')
    setc(ctx, hexc('#1E1934')); ctx.rectangle(-900, 1420, 2900, 1200); ctx.fill()
    person(ctx, 540, 1460, 1.0, HERO, dict(mouth=0.2, brow=0.6))
    rub_hands(ctx, 540, 1460, 1.0, t, HERO, rub=t < tq + 0.3)
    sparks(ctx, 540, 640, t, tz, 16, 420, 3, 1.0, 40)
    if t > tz:
        for i in range(3):
            k = smooth((t - tz - i*0.25)/0.6); setc(ctx, RAINBOW[i*2][:3] + (0.6*(1 - k),)); ctx.set_line_width(14); circle(ctx, 540, 680, 120 + 380*k); ctx.stroke()
    label(ctx, 540, 280, 'ПОТРИ ГЛАЗА…', NAVY, 0.15, t, 70) if t < tq else label(ctx, 540, 280, 'ОТКУДА СВЕТ?', RED, tq, t, 84)

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); dark_bg(ctx, '#3B3350', '#2A2438')
    on = 1.0 - smooth((t - t0 - 0.2)/0.3); lamp(ctx, 540, 1120, 1.6, on)
    k = popin(t, t0 + 0.35)
    if k > 0: xcross(ctx, 540, 1020, 3.0, k)
    label(ctx, 540, 300, 'СВЕТ НИ ПРИ ЧЁМ', RED, t0 + 0.05, t, 70)

def s3(ctx, t):
    t0 = SC[2]; ts = T('сетчаткой') - 0.1; tl = T('ловят') - 0.1; tsig = T('шлют') - 0.1; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#2F5F86', '#1E3A55')
    cx, cy, R = 430, 900, 300; bx, by = 820, 1260
    if t > tl:
        a = smooth((t - tl)/0.4)
        for dy in (-90, 0, 90): arrow(ctx, -40, cy + dy*1.3, cx - R - 40, cy + dy*0.25, YELLOW, 18, a)
    eye_cut(ctx, cx, cy, R)
    if t > ts:
        g = 0.55 + 0.45*math.sin((t - ts)*7); ctx.save(); ctx.translate(cx, cy); setc(ctx, (1, 0.85, 0.3, 0.55*g*popin(t, ts)))
        ctx.set_line_width(34); ctx.new_path(); ctx.arc(0, 0, 0.87*R, -1.35, 1.35); ctx.stroke(); ctx.restore()
    brain(ctx, bx, by, 1.15, t)
    pulse_path(ctx, nerve_pts(cx, cy, R, bx, by), t, tsig)
    label(ctx, 780, 560, 'СЕТЧАТКА', ORANGE, ts, t, 46, cx + 0.8*R, cy - 0.35*R)
    label(ctx, 540, 280, 'ВНУТРИ ГЛАЗА', NAVY, t0 + 0.1, t, 70) if t < tsig else label(ctx, 540, 280, 'СИГНАЛ → В МОЗГ', RED, tsig, t, 66)

def s4(ctx, t):
    t0 = SC[3]; tp = T('давишь', 1) - 0.1; tc = T('срабатывают') - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t, shake=5 if tp < t < tp + 0.4 else 0); bg_lab(ctx, '#6E3548', '#3A1E2C')
    cx, cy, R = 470, 980, 300; bx, by = 840, 1330
    push = smooth((t - t0 - 0.1)/0.4)*(0.6 + 0.4*smooth((t - tp)/0.3))
    eye_cut(ctx, cx, cy, R)
    # dent where the finger presses
    tip = (cx - 0.15*R, cy - R - 120 + 150*push)
    if push > 0.02: setc(ctx, hexc('#6E3548')); ellipse(ctx, tip[0], cy - R - 10 + 20*push, 90*push, 60*push); ctx.fill()
    finger(ctx, tip[0], tip[1], 1.0, math.pi/2 + 0.15)
    if t > tc:
        sparks(ctx, cx + 0.2*R, cy - 0.1*R, t, tc, 12, 0.55*R, 7, 1.0, 30)
        for i, ang in enumerate((-0.9, -0.3, 0.4)):
            bolt(ctx, cx + 0.78*R*math.cos(ang), cy + 0.78*R*math.sin(ang), 0.5*popin(t, tc + i*0.1))
        brain(ctx, bx, by, 1.0, t); pulse_path(ctx, nerve_pts(cx, cy, R, bx, by), t, tc, n=4, speed=1.3)
    else:
        brain(ctx, bx, by, 1.0, t)
    label(ctx, 540, 280, 'ДАВИШЬ НА ГЛАЗ', NAVY, t0 + 0.1, t, 70) if t < tc else label(ctx, 540, 280, 'КЛЕТКИ СРАБОТАЛИ!', RED, tc, t, 66)

def s5(ctx, t):
    t0 = SC[4]; ts = T('сигнал', 1) - 0.1; te = T('это', 1) - 0.1; cam(ctx, 1.0 + 0.015*(t - t0), 540, 900, t); bg_lab(ctx, '#B5654A', '#6E3548')
    ctx.save(); ctx.translate(540, 1000); ctx.rotate(0.04*math.sin(t*3)); brain(ctx, 0, 0, 2.5, t); ctx.restore()
    if t > ts:
        k = popin(t, ts); ctx.save(); ctx.translate(540, 560); ctx.scale(k, k); setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -330, -95, 680, 200, 50); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -340, -105, 680, 200, 50); ctx.fill(); ctx.move_to(-40, 90); ctx.line_to(-10, 170); ctx.line_to(40, 90); ctx.fill()
        big_eye(ctx, -200, -5, 62); mtext(ctx, '=', -60, 35, 110, NAVY)
        if t > te: lamp(ctx, 150, 75, 0.42, 1.0)
        else: mtext(ctx, '?', 150, 40, 110, RED)
        ctx.restore()
    label(ctx, 540, 280, 'МОЗГ ЗНАЕТ ОДНО', NAVY, t0 + 0.05, t, 70) if t < te else label(ctx, 540, 280, 'ЗНАЧИТ, ЭТО СВЕТ!', RED, te, t, 70)

def phos(ctx, t, t0):
    """moving phosphene patterns on black"""
    k = smooth((t - t0)/0.5)
    for i in range(7):
        r = ((t - t0)*140 + i*120) % 840; setc(ctx, RAINBOW[i % 6][:3] + (0.55*k*(1 - r/840),)); ctx.set_line_width(26); circle(ctx, 540, 900, r + 20); ctx.stroke()
    ctx.save(); ctx.translate(540, 900); ctx.rotate(t*0.6)
    for i in range(12):
        a = i*math.pi/6; setc(ctx, (RAINBOW[(i + 2) % 6])[:3] + (0.5*k,)); ctx.save(); ctx.rotate(a); rrect(ctx, 180, -22, 260, 44, 22); ctx.fill(); ctx.restore()
    ctx.restore()
    for i in range(6):
        cx = 540 + 330*math.cos(t*0.9 + i); cy = 900 + 420*math.sin(t*0.7 + i*1.3); setc(ctx, RAINBOW[i][:3] + (0.4*k,))
        for j in range(4):
            ctx.save(); ctx.translate(cx, cy); ctx.rotate(t + j*0.4); rrect(ctx, -30 - j*18, -30 - j*18, 60 + j*36, 60 + j*36, 10); ctx.set_line_width(10); ctx.stroke(); ctx.restore()

def s6(ctx, t):
    t0 = SC[5]; tf = T('фосфенами') - 0.1; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); sky(ctx, '#0E0C1A', '#05040A')
    phos(ctx, t, t0); sparks(ctx, 540, 900, t, t0 + 0.1, 20, 520, 11, 0.9, 30)
    k = popin(t, tf)
    if k > 0:
        ctx.save(); ctx.translate(540, 1000); ctx.scale(k, k); ctx.rotate(-0.04); setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -400, -110, 820, 240, 60); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -410, -125, 820, 240, 60); ctx.fill(); mtext(ctx, 'ФОСФЕНЫ', 0, 48, _fit('ФОСФЕНЫ', 140, 740), PURPLE); ctx.restore()
    label(ctx, 540, 280, 'МОЗГ РИСУЕТ УЗОРЫ', NAVY, t0 + 0.05, t, 62)

def wig(ctx, x, y, s):
    """curly wig over person() head, feet at (x,y)"""
    hx, hy = x, y - 680*s; setc(ctx, hexc('#E9E4DA'))
    for dx, dy, r in ((-150, -40, 52), (-160, 40, 55), (-150, 120, 52), (-130, 190, 46), (150, -40, 52), (160, 40, 55), (150, 120, 52), (130, 190, 46),
                      (-100, -110, 55), (0, -135, 60), (100, -110, 55)):
        circle(ctx, hx + dx*s, hy + dy*s, r*s); ctx.fill()
    setc(ctx, hexc('#CFC8BA'))
    for dx, dy in ((-150, 60), (150, 60), (-140, 160), (140, 160)): circle(ctx, hx + dx*s, hy + dy*s, 18*s); ctx.fill()

def notebook(ctx, x, y, s, t, t0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.05); setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -250, -170, 520, 360, 20); ctx.fill()
    setc(ctx, hexc('#F3E6C4')); rrect(ctx, -260, -180, 520, 360, 20); ctx.fill(); setc(ctx, hexc('#C9B58A')); ctx.rectangle(-4, -180, 8, 360); ctx.fill()
    setc(ctx, hexc('#9A8A68'))
    for i in range(6): rrect(ctx, -230, -140 + i*48, 190, 10, 5); ctx.fill()
    for i, c in enumerate(RAINBOW[:5]):
        k = smooth((t - t0 - i*0.12)/0.3)
        if k > 0: setc(ctx, c[:3] + (k,)); ctx.set_line_width(14); circle(ctx, 130, 0, 30 + i*26); ctx.stroke()
    ctx.restore()

def needle(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -150, -95, 310, 200, 40); ctx.fill(); setc(ctx, WHITE); rrect(ctx, -160, -105, 320, 200, 40); ctx.fill()
    setc(ctx, hexc('#9AA8BA')); ctx.rotate(-0.35); rrect(ctx, -120, -12, 240, 24, 12); ctx.fill(); setc(ctx, hexc('#6E7A8A')); circle(ctx, 112, 0, 18); ctx.fill()
    setc(ctx, WHITE); ellipse(ctx, -90, 0, 20, 6); ctx.fill(); ctx.restore()
    mtext(ctx, 'ТУПАЯ ИГЛА', x, y + 150*s*k, 40*k, YELLOW)

def s7(ctx, t):
    t0 = SC[6]; tn = T('ньютон') - 0.1; ti = T('иглу') - 0.15; tk = T('круги') - 0.3; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#5A4632', '#2E2218')
    setc(ctx, hexc('#2A1E14')); ctx.rectangle(-900, 1440, 2900, 1200); ctx.fill()
    # candle
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, 860, 1080, 50, 140, 10); ctx.fill(); setc(ctx, YELLOW); ellipse(ctx, 885, 1050 + 4*math.sin(t*12), 18, 34); ctx.fill()
    g = cairo.RadialGradient(885, 1050, 0, 885, 1050, 260); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0); ctx.set_source(g); circle(ctx, 885, 1050, 260); ctx.fill()
    person(ctx, 330, 1480, 0.95, NEWTON, dict(look=(0.7, 0.3), brow=0.3, mouth=0.2, ra=(40, 40))); wig(ctx, 330, 1480, 0.95)
    setc(ctx, hexc('#7E5236')); rrect(ctx, 420, 1220, 640, 50, 14); ctx.fill(); rrect(ctx, 470, 1260, 40, 200, 10); ctx.fill(); rrect(ctx, 970, 1260, 40, 200, 10); ctx.fill()
    notebook(ctx, 700, 1080, 0.62, t, tk)
    needle(ctx, 800, 700, 1.0, popin(t, ti))
    label(ctx, 540, 280, 'ГОД 1666', NAVY, t0 + 0.1, t, 76) if t < tn else label(ctx, 540, 280, 'ИСААК НЬЮТОН', RED, tn, t, 76)

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t, shake=8 if t < t0 + 0.4 else 0); sky(ctx, '#B5452F', '#6E1E1E')
    k = popin(t, t0 + 0.02)
    if k > 0:
        ctx.save(); ctx.translate(540, 900); ctx.scale(k, k); setc(ctx, (0, 0, 0, 0.3)); ctx.new_path()
        for i in range(3): a = -math.pi/2 + i*2*math.pi/3; ctx.line_to(14 + 380*math.cos(a), 20 + 380*math.sin(a))
        ctx.close_path(); ctx.fill(); setc(ctx, YELLOW); ctx.new_path()
        for i in range(3): a = -math.pi/2 + i*2*math.pi/3; ctx.line_to(380*math.cos(a), 380*math.sin(a))
        ctx.close_path(); ctx.fill(); mtext(ctx, '!', 0, 120, 340, DARK); ctx.restore()
    label(ctx, 540, 320, 'НЕ ПОВТОРЯЙ!', RED, t0 + 0.05, t, 90)

def space_bg(ctx, t):
    sky(ctx, '#0B0E24', '#1B1840', -400, 2400)
    for i in range(60):
        rnd = random.Random(i); x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, 2000); setc(ctx, (1, 1, 1, 0.4 + 0.4*math.sin(t*2 + i))); circle(ctx, x, y, rnd.uniform(2, 5)); ctx.fill()

def streak(ctx, x0, y0, x1, y1, u, col=(0.7, 0.9, 1.0)):
    """particle travelling from (x0,y0) to (x1,y1), u in 0..1"""
    if not 0 <= u <= 1: return
    x, y = lerp(x0, x1, u), lerp(y0, y1, u); tx, ty = lerp(x0, x1, max(0, u - 0.18)), lerp(y0, y1, max(0, u - 0.18))
    g = cairo.LinearGradient(tx, ty, x, y); g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, 0.95)
    ctx.set_source(g); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(tx, ty); ctx.line_to(x, y); ctx.stroke()
    setc(ctx, (1, 1, 1)); circle(ctx, x, y, 18); ctx.fill()

def s9(ctx, t):
    t0 = SC[8]; tv = T('вспышки') - 0.1; tz = T('закрытыми') - 0.1; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); space_bg(ctx, t)
    # capsule interior: big round window
    setc(ctx, hexc('#3A3F4B')); ctx.rectangle(-900, -400, 2900, 2800); ctx.fill()
    setc(ctx, hexc('#2A2E38')); circle(ctx, 540, 640, 330); ctx.fill(); ctx.save(); circle(ctx, 540, 640, 290); ctx.clip(); space_bg(ctx, t)
    setc(ctx, hexc('#5FA8D3')); circle(ctx, 760, 900, 260); ctx.fill(); setc(ctx, hexc('#4FA36B')); ellipse(ctx, 700, 800, 90, 50); ctx.fill(); ctx.restore()
    for i in range(8): a = i*math.pi/4; setc(ctx, hexc('#9AA8BA')); circle(ctx, 540 + 310*math.cos(a), 640 + 310*math.sin(a), 12); ctx.fill()
    x, y, s = 540, 1640, 0.85; closed = t > tz - 0.6
    person(ctx, x, y, s, ASTRO, dict(blink=closed, smile=0.3 if closed else 0, look=(0, -0.3), la=(30, 20), ra=(30, -20)))
    hx, hy = x, y - 680*s; setc(ctx, hexc('#BFE3F2')[:3] + (0.28,)); circle(ctx, hx, hy, 175*s); ctx.fill(); setc(ctx, hexc('#ECEAE4')); ctx.set_line_width(18); circle(ctx, hx, hy, 180*s); ctx.stroke()
    setc(ctx, (1, 1, 1, 0.5)); ctx.set_line_width(10); ctx.new_path(); ctx.arc(hx, hy, 150*s, 3.6, 4.3); ctx.stroke()
    if t > tv:
        for i in range(5):
            ph = (t - tv)*1.6 + i*0.37; u = ph % 1.0; f = math.sin(math.pi*u)
            rnd = random.Random(i*31 + int(ph)); px = hx + rnd.uniform(-90, 90); py = hy + rnd.uniform(-60, 40)
            setc(ctx, (1, 1, 0.85, 0.9*f)); star(ctx, px, py, 26*f + 4)
    label(ctx, 540, 200, 'АСТРОНАВТЫ «АПОЛЛОНА»', NAVY, t0 + 0.1, t, 52) if t < tz else label(ctx, 540, 200, 'ВСПЫШКИ С ЗАКРЫТЫМИ ГЛАЗАМИ', RED, tz, t, 42)

def s10(ctx, t):
    t0 = SC[9]; tm = T('мозг', 2) - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); space_bg(ctx, t)
    cx, cy, R = 470, 880, 290; bx, by = 840, 1260
    eye_cut(ctx, cx, cy, R)
    hits = []
    for i in range(3):
        ts = t0 + 0.3 + i*0.9; u = (t - ts)/0.8; y0 = cy - 700 + i*260; y1 = cy + 500 - i*200
        streak(ctx, -150, y0, 1230, y1, u)
        if u > 0.5: hits.append((i, ts + 0.4))
    for i, th in hits:
        k = smooth(1 - (t - th)/0.8)
        if k > 0:
            hx = cx + 0.85*R*0.95; setc(ctx, (1, 0.95, 0.6, 0.85*k)); star(ctx, cx + 0.6*R, cy - 0.5*R + i*0.45*R, 60*k + 10)
    brain(ctx, bx, by, 1.1, t)
    pulse_path(ctx, nerve_pts(cx, cy, R, bx, by), t, t0 + 0.8, n=3, speed=1.2)
    if t > tm:
        k = popin(t, tm); ctx.save(); ctx.translate(bx, by - 260); ctx.scale(k, k); setc(ctx, WHITE); rrect(ctx, -170, -70, 340, 130, 40); ctx.fill(); mtext(ctx, 'СВЕТ!', 0, 22, 64, RED); ctx.restore()
    label(ctx, 540, 280, 'ЧАСТИЦЫ СКВОЗЬ ГЛАЗ', NAVY, t0 + 0.1, t, 58)

def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 980, t); dark_bg(ctx, '#2A2148', '#141024')
    setc(ctx, hexc('#1E1934')); ctx.rectangle(-900, 1420, 2900, 1200); ctx.fill()
    person(ctx, 540, 1460, 1.0, HERO, dict(smile=0.7, brow=0.4, la=(20, 10), ra=(150, 40)))
    sparks(ctx, 540, 700, t, t0 + 0.05, 12, 400, 5, 0.9, 34)
    label(ctx, 540, 260, 'А ТЫ ВИДЕЛ ЗВЁЗДЫ?', RED, t0 + 0.05, t, 62); label(ctx, 540, 390, 'ПИШИ В КОММЕНТАХ', NAVY, t0 + 0.35, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('свет', 1), T('изнутри'), T('давишь'), T('а'), T('вот'), T('в', 2), T('не'), T('а', 1), T('это', 2))] + [WORDS[-1]['end'] + 0.15]
DUR = round(WORDS[-1]['end'] + 1.6, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11))]
