# ===== «Почему мы икаем» — scenes =====
DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'ИК!', 'ИКАЕМ?', 'ДИАФРАГМА.', 'ДЁРГАЕТ:', 'ЕДА', 'ЗАЛПОМ,', 'ГАЗИРОВКА,', 'СМЕХ.', 'ДИАФРАГМА', 'ВДОХ,',
        'СВЯЗКИ', 'ЗАХЛОПЫВАЮТСЯ.', 'ДВЕРЬ', 'ГЛУПОСТЬ?', 'ПОВОРОТ:', 'ПРЕДКОВ', 'ВОДЫ.', 'ГОЛОВАСТИК', 'ЖАБРЫ',
        'ЛЁГКИЕ.', 'МАЛЫШИ', 'РОЖДЕНИЯ,', 'МОЗГ', 'ДЫХАНИЯ.', 'РЕКОРД', 'ШЕСТЬДЕСЯТ', 'ВОСЕМЬ', 'ЛЕТ', 'ПОДРЯД!',
        'ИКОТУ?', 'КОММЕНТАРИЯХ!'}
BLUE = hexc('#5FA8D3'); BLUE_L = hexc('#9ED3F0'); ORANGE = hexc('#E8833A')
MUSC = hexc('#C9473F'); MUSC2 = hexc('#A8352F'); LUNG = hexc('#E88CA0'); LUNG2 = hexc('#C96A80')
WATER = hexc('#2E6F8E'); TAD = hexc('#5B4A3A'); TAD2 = hexc('#7A6450')

def hic_times():
    return [T('ик!', 0), T('ик!', 1)]

def burst(ctx, x, y, s, t_in, t, txt='ИК!', col=YELLOW, dur=0.9):
    """comic burst star with text"""
    if t < t_in or t > t_in + dur: return
    k = back_out((t - t_in)/0.25); fade = 1 - smooth((t - t_in - dur + 0.2)/0.2)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(-0.12)
    n = 12
    setc(ctx, (0, 0, 0, 0.25*fade)); ctx.new_path()
    for i in range(2*n):
        r = 190 if i % 2 == 0 else 130; a = i*math.pi/n
        ctx.line_to(10 + r*math.cos(a), 14 + r*math.sin(a))
    ctx.close_path(); ctx.fill()
    setc(ctx, col[:3] + (fade,)); ctx.new_path()
    for i in range(2*n):
        r = 190 if i % 2 == 0 else 130; a = i*math.pi/n
        ctx.line_to(r*math.cos(a), r*math.sin(a))
    ctx.close_path(); ctx.fill()
    mtext(ctx, txt, 0, 36, 110, hexc('#222222')[:3] + (fade,))
    ctx.restore()

def hop(t, t0, h=60):
    d = t - t0
    if 0 <= d < 0.35: return -h*math.sin(math.pi*d/0.35)
    return 0.0

def torso(ctx, cx, cy, s, t, dia=0.0, jerk=0.0, glow=0.0):
    """front cutaway: two lungs, dome diaphragm below. dia: -1..1 breathing; jerk: sudden pull down"""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    # body silhouette
    setc(ctx, hexc('#3E4A63')); rrect(ctx, -330, -420, 660, 860, 200); ctx.fill()
    setc(ctx, hexc('#2E3850')); rrect(ctx, -280, -370, 560, 760, 170); ctx.fill()
    # windpipe
    setc(ctx, hexc('#D9A0A8')); rrect(ctx, -26, -470, 52, 260, 20); ctx.fill()
    drop = 40*dia + 90*jerk
    infl = 1 + 0.06*dia + 0.12*jerk
    for side in (-1, 1):
        ctx.save(); ctx.translate(side*130, -60 + drop*0.3); ctx.scale(infl, infl)
        setc(ctx, LUNG); ellipse(ctx, 0, 0, 120, 200); ctx.fill()
        setc(ctx, LUNG2); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-side*90, -170); ctx.curve_to(-side*40, -60, side*0, 0, side*40, 80); ctx.stroke()
        ctx.restore()
    # bronchi
    setc(ctx, hexc('#D9A0A8')); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -220); ctx.line_to(-90, -150 + drop*0.3); ctx.stroke(); ctx.move_to(0, -220); ctx.line_to(90, -150 + drop*0.3); ctx.stroke()
    # diaphragm dome
    if glow > 0:
        g = cairo.RadialGradient(0, 220 + drop, 0, 0, 220 + drop, 320)
        g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.6*glow); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); circle(ctx, 0, 220 + drop, 320); ctx.fill()
    y0 = 250 + drop; peak = 120 - 60*dia - 110*jerk
    setc(ctx, MUSC); ctx.new_path()
    ctx.move_to(-280, y0 + 40); ctx.curve_to(-200, y0 - peak, 200, y0 - peak, 280, y0 + 40)
    ctx.line_to(280, y0 + 90); ctx.curve_to(200, y0 - peak + 50, -200, y0 - peak + 50, -280, y0 + 90); ctx.close_path(); ctx.fill()
    setc(ctx, MUSC2); ctx.set_line_width(5)
    for k in range(-3, 4):
        ctx.move_to(k*70, y0 - peak*0.75 + 10 + abs(k)*8); ctx.line_to(k*76, y0 - peak*0.75 + 50 + abs(k)*10); ctx.stroke()
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, col, w=22, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0); L = w*2.2
    ctx.move_to(x1 + math.cos(ang)*L*0.6, y1 + math.sin(ang)*L*0.6)
    ctx.line_to(x1 + math.cos(ang + 2.4)*L, y1 + math.sin(ang + 2.4)*L)
    ctx.line_to(x1 + math.cos(ang - 2.4)*L, y1 + math.sin(ang - 2.4)*L); ctx.close_path(); ctx.fill()

# --- S1: hook — hiccup jolt
def s1(ctx, t):
    t1 = SC[1]; th = T('ик!', 0)
    cam(ctx, lerp(1.0, 1.08, smooth(t/t1)), 540, 1000, t, 2 + 14*max(0, 1 - abs(t - th - 0.05)/0.2))
    room(ctx)
    jump = hop(t, th, 70)
    person(ctx, 540, 1780 + jump, 1.15, HERO, dict(legs=False, la=(20, 30), ra=(20, 30), look=(0, -0.3) if t > 0.6 else (0, 0),
                                                    mouth=0.9 if th <= t < th + 0.3 else 0.2, brow=1.0 if t > th else 0, sweat=t > 0.6))
    burst(ctx, 800, 520, 1.0, th, t, dur=1.2)
    if t > 0.5:
        pop_card(ctx, 520, 270, 760, 150, 0.5, t, 'ПОЧЕМУ МЫ ИКАЕМ?', RED, size1=64)

# --- S2: the diaphragm, calm breathing
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]; td = T('диафрагма', 0)
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#2D2A40', '#1A1828')
    br = math.sin((t - t0)*2.4)
    torso(ctx, 540, 820, 1.0, t, dia=br, glow=smooth((t - td)/0.4))
    if t > td:
        pop_card(ctx, 540, 1300, 640, 150, td, t, 'ДИАФРАГМА', RED, size1=80)
        a = smooth((t - td)/0.4)
        arrow(ctx, 930, 1180, 830, 1100, YELLOW, 18, a)
    pop_card(ctx, 540, 230, 620, 140, t0 + 0.1, t, 'ПОД ЛЁГКИМИ', hexc('#B5654A'), size1=70)

def burger(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#D9963B')); ctx.new_path(); ctx.arc(0, -10, 90, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, GREEN); rrect(ctx, -100, -10, 200, 22, 10); ctx.fill()
    setc(ctx, hexc('#6B3A22')); rrect(ctx, -95, 12, 190, 34, 14); ctx.fill()
    setc(ctx, hexc('#D9963B')); rrect(ctx, -90, 46, 180, 34, 16); ctx.fill()
    setc(ctx, hexc('#FAF0D0'))
    for sx, sy in ((-40, -60), (0, -75), (40, -55), (-15, -40), (25, -35)):
        ellipse(ctx, sx, sy, 7, 4); ctx.fill()
    ctx.restore()

def soda(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, RED); ctx.move_to(-70, -110); ctx.line_to(70, -110); ctx.line_to(55, 110); ctx.line_to(-55, 110); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -64, -20, 128, 50, 6); ctx.fill()
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, -80, -135, 160, 30, 12); ctx.fill()
    setc(ctx, YELLOW); ctx.set_line_width(14); ctx.move_to(20, -130); ctx.line_to(45, -220); ctx.stroke()
    setc(ctx, (1, 1, 1, 0.8))
    for k in range(5):
        ph = (t*1.2 + k*0.21) % 1
        circle(ctx, -40 + k*20, -140 - ph*90, 8 + 3*(k % 2)); ctx.fill()
    ctx.restore()

def laugh(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, YELLOW); circle(ctx, 0, 0, 100); ctx.fill()
    setc(ctx, hexc('#3A2A1A')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ex in (-38, 38):
        ctx.new_path(); ctx.arc(ex, -15, 18, math.pi*1.1, math.pi*1.9); ctx.stroke()
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(-55, 20); ctx.curve_to(-35, 85, 35, 85, 55, 20); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7FC4F0')); circle(ctx, -78, 5, 12); ctx.fill(); circle(ctx, 78, 5, 12); ctx.fill()
    ctx.restore()

def popin(t, t0): return back_out((t - t0)/0.3) if t >= t0 else 0.0

# --- S3: triggers
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]
    cam(ctx, 1.0, 540, 960, t, 1)
    sky(ctx, '#3B3350', '#221E30')
    jit = 8*math.sin(t*40)*smooth((t - T('дёргает'))/0.2)
    torso(ctx, 540 + jit, 820, 0.62, t, dia=math.sin(t*3)*0.5, glow=0.5)
    for (fn, x, y, w) in ((lambda k: burger(ctx, 210, 1250, 0.95*k), 0, 0, 'еда'),
                          (lambda k: soda(ctx, 540, 1250, 0.85*k, t), 0, 0, 'газировка'),
                          (lambda k: laugh(ctx, 870, 1250, 0.95*k), 0, 0, 'смех')):
        k = popin(t, T(w))
        if k > 0: fn(k)
    pop_card(ctx, 540, 230, 760, 140, t0 + 0.1, t, 'ЧТО ЕЁ ДЁРГАЕТ?', RED, size1=66)

# --- S4: jerk, vocal cords snap shut, air hits the door — HIC
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]
    tv = T('вдох'); tz = T('захлопываются'); th = T('ик!', 1)
    cam(ctx, 1.0, 540, 960, t, 1 + 12*max(0, 1 - abs(t - th)/0.25))
    sky(ctx, '#2D2A40', '#1A1828')
    jerk = smooth((t - (t0 + 0.1))/0.25)*(1 - smooth((t - tv - 0.6)/0.5)*0.3)
    torso(ctx, 540, 1000, 0.7, t, jerk=jerk, glow=jerk)
    # throat window at top: windpipe with two cords
    setc(ctx, hexc('#4A3A55')); rrect(ctx, 290, 160, 500, 420, 60); ctx.fill()
    setc(ctx, hexc('#D9A0A8')); rrect(ctx, 470, 160, 140, 420, 30); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); rrect(ctx, 495, 160, 90, 420, 24); ctx.fill()
    close = smooth((t - tz)/0.12)
    gap = lerp(40, 0, close)
    setc(ctx, hexc('#F2EFE8'))
    ctx.move_to(495, 360); ctx.line_to(540 - gap, 380); ctx.line_to(495, 400); ctx.close_path(); ctx.fill()
    ctx.move_to(585, 360); ctx.line_to(540 + gap, 380); ctx.line_to(585, 400); ctx.close_path(); ctx.fill()
    # air rushing up
    if t > tv - 0.2:
        for k in range(3):
            ph = ((t - tv)*1.6 + k*0.33) % 1
            yy = lerp(860, 420, ph) if close < 1 else lerp(860, 420, min(ph, 1))
            if close >= 1: yy = max(yy, 420)
            arrow(ctx, 540, yy + 70, 540, yy, BLUE_L, 16, 0.85)
    if close > 0.5:
        pop_card(ctx, 540, 660, 420, 110, tz, t, 'ХЛОП!', RED, size1=70)
    burst(ctx, 820, 300, 0.8, th, t, dur=1.0)
    if t > tv - 0.1 and t < tz:
        pop_card(ctx, 540, 1350, 560, 140, tv - 0.1, t, 'РЕЗКИЙ ВДОХ', ORANGE, size1=70)
    if t >= tz:
        pop_card(ctx, 540, 1350, 640, 140, tz, t, 'СВЯЗКИ ЗАКРЫТЫ', RED, size1=64)

# --- S5: why such a silly thing
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.06, 540, 1000, t, 1)
    room(ctx)
    person(ctx, 540, 1780, 1.1, HERO, dict(legs=False, la=(20, 30), ra=(160, 30), look=(0.6, -0.5), brow=-0.5, mouth=0.3))
    k = popin(t, t0 + 0.15)
    if k > 0:
        ctx.save(); ctx.translate(820, 600); ctx.scale(k, k)
        mtext(ctx, '?', 0, 0, 260, YELLOW); ctx.restore()
    pop_card(ctx, 520, 270, 560, 150, t0 + 0.1, t, 'ЗАЧЕМ?', RED, size1=96)

def fish(ctx, x, y, s, t, col=hexc('#5FA8D3')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    wag = math.sin(t*6)*0.25
    setc(ctx, tuple(c*0.8 for c in col[:3]) + (1,))
    ctx.save(); ctx.translate(-150, 0); ctx.rotate(wag)
    ctx.move_to(0, 0); ctx.line_to(-110, -80); ctx.line_to(-110, 80); ctx.close_path(); ctx.fill(); ctx.restore()
    setc(ctx, col); ellipse(ctx, 0, 0, 170, 100); ctx.fill()
    setc(ctx, tuple(c*0.8 for c in col[:3]) + (1,)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        ctx.new_path(); ctx.arc(70 - k*22, 0, 60, math.pi*0.6, math.pi*1.4); ctx.stroke()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 110, -25, 26); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 116, -25, 9); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(7); ctx.move_to(140, 35); ctx.curve_to(150, 45, 160, 40, 165, 30); ctx.stroke()
    ctx.restore()

def underwater(ctx, t):
    sky(ctx, '#2E6F8E', '#123447')
    setc(ctx, (1, 1, 1, 0.06))
    for k in range(5):
        x = -100 + k*280 + 40*math.sin(t + k)
        ctx.move_to(x, -400); ctx.line_to(x + 120, -400); ctx.line_to(x + 300, 2400); ctx.line_to(x + 180, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1E4A3A'))
    for k in range(7):
        x = -60 + k*190; h = 260 + 80*(k % 3)
        ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x, 2000); ctx.curve_to(x + 40*math.sin(t*1.5 + k), 2000 - h*0.5, x - 40*math.sin(t*1.5 + k), 2000 - h*0.8, x + 20, 2000 - h); ctx.stroke()
    setc(ctx, hexc('#C9B48A')); ctx.rectangle(-900, 1900, 2900, 600); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5))
    for k in range(10):
        ph = (t*0.25 + k*0.137) % 1
        circle(ctx, 80 + (k*97) % 920, 1900 - ph*2000, 8 + (k % 3)*5); ctx.stroke() if False else ctx.fill()

# --- S6: twist — a hello from our water ancestors
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]
    cam(ctx, lerp(1.0, 1.08, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    underwater(ctx, t)
    fish(ctx, lerp(300, 620, smooth((t - t0)/(t1 - t0))), 860, 1.5, t)
    pop_card(ctx, 540, 250, 560, 150, t0 + 0.05, t, 'ПОВОРОТ', YELLOW, size1=90, bg=hexc('#222222'))
    tp = T('предков')
    if t > tp:
        pop_card(ctx, 540, 1300, 700, 150, tp, t, 'ПРИВЕТ ИЗ ВОДЫ', BLUE, size1=72)

def tadpole(ctx, x, y, s, t, pump=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # tail
    setc(ctx, TAD2); ctx.new_path(); ctx.move_to(-80, -50)
    for i in range(0, 21):
        u = i/20; xx = -80 - u*420; yy = math.sin(t*7 - u*5)*50*u - 50*(1 - u)
        ctx.line_to(xx, yy - 45*(1 - u))
    for i in range(20, -1, -1):
        u = i/20; xx = -80 - u*420; yy = math.sin(t*7 - u*5)*50*u + 50*(1 - u)
        ctx.line_to(xx, yy + 45*(1 - u))
    ctx.close_path(); ctx.fill()
    # body
    setc(ctx, TAD); ellipse(ctx, 40, 0, 190, 150*(1 + 0.06*pump)); ctx.fill()
    # gills (feathery tufts) on the side
    setc(ctx, hexc('#E88CA0'))
    for k in range(3):
        ellipse(ctx, -20 - k*10, 120 + k*18, 40, 18); ctx.fill()
    # eye + smile
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 120, -50, 36); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 128, -50, 12); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(170, 40); ctx.curve_to(185, 55, 205, 50, 212, 32); ctx.stroke()
    ctx.restore()

# --- S7: tadpole pumps water through gills, not into lungs
def s7(ctx, t):
    t0, t1 = SC[6], SC[7]; tg = T('гонит'); tl = T('лёгкие')
    cam(ctx, 1.0, 540, 960, t, 1)
    underwater(ctx, t)
    pump = abs(math.sin((t - t0)*4))
    tadpole(ctx, 600, 820, 1.25, t, pump)
    if t > tg:
        # water in through mouth, out through gills
        for k in range(3):
            ph = ((t - tg)*1.2 + k*0.33) % 1
            a = math.sin(ph*math.pi)
            arrow(ctx, lerp(1060, 900, ph), 860, lerp(1010, 850, ph), 860, BLUE_L, 14, a)
            arrow(ctx, lerp(560, 420, ph), lerp(990, 1080, ph), lerp(520, 380, ph), lerp(1010, 1100, ph), BLUE_L, 14, a)
    if t > tl - 0.3:
        k = popin(t, tl - 0.3)
        ctx.save(); ctx.translate(250, 560); ctx.scale(k, k)
        setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, 0, 110); ctx.fill()
        setc(ctx, LUNG); ellipse(ctx, -32, 0, 30, 55); ctx.fill(); ellipse(ctx, 32, 0, 30, 55); ctx.fill()
        setc(ctx, RED); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-70, -70); ctx.line_to(70, 70); ctx.stroke(); ctx.move_to(70, -70); ctx.line_to(-70, 70); ctx.stroke()
        ctx.restore()
    pop_card(ctx, 540, 250, 620, 150, t0 + 0.05, t, 'ГОЛОВАСТИК', GREEN, size1=84)
    tj = T('жабры')
    if t > tj:
        pop_card(ctx, 600, 1320, 680, 140, tj, t, 'ВОДА — В ЖАБРЫ', BLUE, size1=66)

def fetus(ctx, x, y, s, t, hic=0.0):
    ctx.save(); ctx.translate(x, y + hic*-14); ctx.scale(s, s)
    # curled body
    setc(ctx, SKIN); ellipse(ctx, 20, 60, 120, 95); ctx.fill()
    # head
    circle(ctx, -40, -70, 100); ctx.fill()
    # little arm and leg
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(40)
    ctx.move_to(-10, 20); ctx.curve_to(-50, 40, -80, 30, -90, 0); ctx.stroke()
    ctx.move_to(110, 100); ctx.curve_to(60, 150, 0, 150, -30, 130); ctx.stroke()
    # closed eyes, tiny smile
    setc(ctx, hexc('#3A2A1A')); ctx.set_line_width(8)
    for ex in (-80, -20):
        ctx.new_path(); ctx.arc(ex, -70, 16, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
    setc(ctx, hexc('#C96A6A')); circle(ctx, -100, -35, 14); ctx.fill(); circle(ctx, 5, -35, 14); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(7); ctx.new_path(); ctx.arc(-50, -25, 14, 0.2*math.pi, 0.8*math.pi); ctx.stroke()
    ctx.restore()

# --- S8: babies hiccup before birth
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#4A2E3A', '#2A1A24')
    # warm womb circle
    g = cairo.RadialGradient(540, 820, 0, 540, 820, 470)
    g.add_color_stop_rgb(0, *hexc('#E8A08A')[:3]); g.add_color_stop_rgb(1, *hexc('#B5654A')[:3])
    ctx.set_source(g); circle(ctx, 540, 820, 430); ctx.fill()
    setc(ctx, (1, 0.9, 0.8, 0.25)); circle(ctx, 540, 820, 470); ctx.set_line_width(30); ctx.stroke()
    hic = 0.0; per = 1.1; ph = ((t - t0 - 0.4) % per)
    if t > t0 + 0.4 and ph < 0.25: hic = math.sin(ph/0.25*math.pi)
    fetus(ctx, 560, 840, 1.45, t, hic)
    # tiny ик puffs
    for n in range(4):
        tn = t0 + 0.4 + n*per
        d = t - tn
        if 0 <= d < 0.8:
            a = 1 - d/0.8
            mtext(ctx, 'ик', 760 + 30*d, 560 - 140*d, 64, YELLOW[:3] + (a,))
    pop_card(ctx, 540, 250, 700, 150, t0 + 0.05, t, 'ДО РОЖДЕНИЯ', ORANGE, size1=80)

# --- S9: brain learns to feel the breathing muscle
def s9(ctx, t):
    t0, t1 = SC[8], SC[9]; tm = T('мышцу')
    cam(ctx, 1.0, 540, 960, t, 1)
    sky(ctx, '#2D2A40', '#1A1828')
    tc = T('чувствовать')
    on = smooth((t - tc)/0.4)
    brain(ctx, 540, 520, 0.95, t, look=(0, 1), mood='calm' if on < 0.5 else 'smug')
    # diaphragm strip below
    ctx.save(); ctx.translate(540, 1150); ctx.scale(1.2, 1.2)
    setc(ctx, MUSC); ctx.new_path(); ctx.move_to(-280, 40); ctx.curve_to(-200, -100, 200, -100, 280, 40)
    ctx.line_to(280, 90); ctx.curve_to(200, -50, -200, -50, -280, 90); ctx.close_path(); ctx.fill()
    ctx.restore()
    # signal dots travelling along wire
    setc(ctx, YELLOW[:3] + (0.35 + 0.65*on,)); ctx.set_line_width(10); ctx.set_dash([24, 18], -(t*120) % 42)
    ctx.move_to(540, 760); ctx.curve_to(640, 900, 440, 1000, 540, 1090); ctx.stroke(); ctx.set_dash([])
    if on > 0:
        for k in range(3):
            ph = ((t - tc)*1.0 + k*0.33) % 1
            u = ph
            x = (1-u)**3*540 + 3*(1-u)**2*u*640 + 3*(1-u)*u**2*440 + u**3*540
            y = (1-u)**3*760 + 3*(1-u)**2*u*900 + 3*(1-u)*u**2*1000 + u**3*1090
            setc(ctx, YELLOW[:3] + (on,)); circle(ctx, x, y, 18); ctx.fill()
    pop_card(ctx, 540, 230, 680, 140, t0 + 0.05, t, 'МОЗГ УЧИТСЯ', BLUE, size1=80)
    if t > tm:
        pop_card(ctx, 540, 1340, 700, 140, tm, t, 'МЫШЦА ДЫХАНИЯ', RED, size1=66)

OLD = dict(top=hexc('#4F6A8A'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#D8D8D8'), shirt=hexc('#F2EFE8'), tie=hexc('#7A3B2E'))

# --- S10: record — 68 years
def s10(ctx, t):
    t0, t1 = SC[9], SC[10]; tn = T('шестьдесят')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#3B3350', '#221E30')
    # flying calendar pages
    rng_ = random.Random(5)
    for k in range(9):
        sp = 0.3 + rng_.random()*0.4; ph = ((t - t0)*sp + rng_.random()) % 1
        x = rng_.random()*1080; y = lerp(-100, 1900, ph); r = (t*1.5 + k)*0.8
        ctx.save(); ctx.translate(x, y); ctx.rotate(r)
        setc(ctx, (0.98, 0.97, 0.94, 0.7)); rrect(ctx, -50, -60, 100, 120, 10); ctx.fill()
        setc(ctx, RED[:3] + (0.7,)); rrect(ctx, -50, -60, 100, 28, 8); ctx.fill()
        ctx.restore()
    per = 1.3; ph = (t - t0) % per
    jump = -40*math.sin(ph/0.3*math.pi) if ph < 0.3 else 0
    person(ctx, 540, 1880 + jump, 1.0, OLD, dict(legs=False, la=(20, 30), ra=(20, 30), look=(0, 0), mouth=0.8 if ph < 0.3 else 0.2, brow=0.6))
    for n in range(5):
        d = t - (t0 + n*per)
        if 0 <= d < 0.7:
            mtext(ctx, 'ИК!', 800 + 40*d, 860 - 160*d, 80, YELLOW[:3] + (1 - d/0.7,))
    pop_card(ctx, 540, 230, 560, 140, t0 + 0.05, t, 'РЕКОРД', YELLOW, size1=90, bg=hexc('#222222'))
    if t > tn:
        k = popin(t, tn)
        ctx.save(); ctx.translate(540, 520); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -292, -128, 600, 260, 50); ctx.fill()
        setc(ctx, RED); rrect(ctx, -300, -140, 600, 260, 50); ctx.fill()
        mtext(ctx, '68 ЛЕТ', 0, 50, 150, hexc('#FAF7F0'))
        ctx.restore()

def glass(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0.85, 0.93, 1.0, 0.5)); ctx.move_to(-60, -100); ctx.line_to(60, -100); ctx.line_to(48, 100); ctx.line_to(-48, 100); ctx.close_path(); ctx.fill()
    setc(ctx, BLUE[:3] + (0.9,)); ctx.move_to(-54, -40); ctx.line_to(54, -40); ctx.line_to(48, 100); ctx.line_to(-48, 100); ctx.close_path(); ctx.fill()
    ctx.restore()

# --- S11: outro
def s11(ctx, t):
    t0 = SC[10]; tc = T('Пиши')
    cam(ctx, 1.05, 540, 1000, t, 1)
    room(ctx)
    hands = person(ctx, 520, 1780, 1.05, HERO, dict(legs=False, la=(15, 10), ra=(150, 20), look=(0, 0), smile=0.9))
    glass(ctx, 520 + 200*1.05, 1780 - 769*1.05 + 10, 0.8)
    pop_card(ctx, 540, 260, 640, 150, t0 + 0.05, t, 'А КАК У ТЕБЯ?', RED, size1=78)
    if t > tc:
        k = back_out((t - tc)/0.35)
        ctx.save(); ctx.translate(540, 480); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -372, -88, 760, 160, 50); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -100, 760, 160, 50); ctx.fill()
        ctx.move_to(-220, 55); ctx.line_to(-170, 120); ctx.line_to(-140, 55); ctx.close_path(); ctx.fill()
        mtext(ctx, 'ПИШИ В КОММЕНТЫ', 0, 2, 58, hexc('#222222'))
        ctx.restore()

SC = [0.0, T('Под') - 0.1, T('но', 0) - 0.1, T('Диафрагма', 1) - 0.1, T('Но', 1) - 0.1, T('Поворот') - 0.1,
      T('Головастик') - 0.1, PREV('малыши', 0, 2) - 0.1, T('Учёные') - 0.1, PREV('рекорд') - 0.1, PREV('как') - 0.1]
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11))]
CUTS = [b for (a, b, f) in SCENES[:-1]]

