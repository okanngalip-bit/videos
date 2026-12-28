# ================= «Почему фламинго розовые» — scenes =================
KEYS = {'ЦВЕТА', 'ФЛАМИНГО?', 'СЕРОГО!', 'СЕРЫМ', 'КОМОЧКОМ.', 'РОЗОВЫМ', 'ЕДА.', 'ЦЕДЯТ', 'РАЧКОВ', 'ВОДОРОСЛИ.',
        'ПИГМЕНТЫ', 'КАРОТИНОИДЫ,', 'МОРКОВКУ.', 'ПЕЧЕНЬ', 'КРАСКУ,', 'ЛЕТ', 'ПЕРЬЯХ.', 'НЕТ', 'БЛЕДНЕЕТ.',
        'ЗООПАРКАХ', 'КОРМ.', 'ПОВОРОТ.', 'ОБА', 'МОЛОКОМ', 'ГОРЛА.', 'КРАСКА.', 'МАМА', 'ПАПА', 'БЛЕДНЕЮТ.',
        'БЛЕДНЫЙ', 'ЗАБОТЛИВЫЙ', 'РОДИТЕЛЬ.', 'ЗНАЛ?', 'КОММЕНТАРИЯХ!'}
FPINK = hexc('#F07C98'); FPINK2 = hexc('#D95E7E'); FPALE = hexc('#F3DCDF'); FPALE2 = hexc('#DDBFC4')
CHICK = hexc('#A7A3A0'); CHICK2 = hexc('#8C8885'); BEAKB = hexc('#2A2226'); WATER2 = hexc('#4A6B8A')
SHRIMP = hexc('#F08A5A'); ALGAE = hexc('#5FAE6B'); CARROT = hexc('#F28C28'); LIVER = hexc('#9C3B3B'); MILK = hexc('#F2A0A8')

def popin(t, t0): return max(1e-3, back_out((t - t0)/0.3)) if t >= t0 else 0.0

def lerpc(a, b, u): u = clamp(u); return tuple(a[i] + (b[i] - a[i])*u for i in range(3)) + (1,)

def lake(ctx, t, horizon=1180):
    flat_bg(ctx, hexc('#3B3350'), hexc('#B5654A'))
    setc(ctx, hexc('#F4BE3C', 0.9)); circle(ctx, 780, horizon - 40, 120); ctx.fill()
    setc(ctx, hexc('#5A4466')); ctx.move_to(-100, horizon); ctx.curve_to(200, horizon - 160, 400, horizon - 60, 600, horizon); ctx.fill()
    setc(ctx, WATER2); ctx.rectangle(-900, horizon, 2900, 1500); ctx.fill()
    setc(ctx, hexc('#F4BE3C', 0.35))
    for i in range(5):
        w = 200 - i*30; y = horizon + 30 + i*40 + 4*math.sin(t*2 + i)
        rrect(ctx, 780 - w/2, y, w, 10, 5); ctx.fill()
    setc(ctx, hexc('#FFFFFF', 0.12))
    for i in range(8):
        x = (i*170 + t*30) % 1300 - 100; y = horizon + 300 + (i % 3)*140
        rrect(ctx, x, y, 120, 8, 4); ctx.fill()

def flamingo(ctx, x, y, s, t, col=FPINK, col2=None, down=0.0, look=(0.3, 0.2), flip=1, leg_up=True, bob=True, mood='calm'):
    """flat flamingo, feet at (x,y). down: 0 = head up, 1 = head down in water"""
    col2 = col2 or lerpc(col, hexc('#B04060'), 0.25)
    ctx.save(); ctx.translate(x, y + (5*math.sin(t*2.5) if bob else 0)*s); ctx.scale(s*flip, s)
    # legs
    setc(ctx, col2); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(0, -520); ctx.line_to(0, -270); ctx.line_to(0, 0); ctx.stroke()
    circle(ctx, 0, -270, 13); ctx.fill()
    ctx.move_to(-30, 0); ctx.line_to(40, 0); ctx.stroke()
    if leg_up:
        ctx.move_to(10, -520); ctx.line_to(30, -330); ctx.line_to(-60, -400); ctx.stroke()
        circle(ctx, 30, -330, 13); ctx.fill()
    else:
        ctx.move_to(40, -520); ctx.line_to(60, -270); ctx.line_to(60, 0); ctx.stroke()
        ctx.move_to(30, 0); ctx.line_to(100, 0); ctx.stroke()
    # body
    setc(ctx, col); ellipse(ctx, 20, -610, 190, 120); ctx.fill()
    # tail
    ctx.move_to(170, -640); ctx.line_to(260, -600); ctx.line_to(170, -570); ctx.close_path(); ctx.fill()
    # wing
    setc(ctx, col2); ellipse(ctx, 60, -625, 120, 70); ctx.fill()
    setc(ctx, BEAKB); ctx.move_to(150, -650); ctx.curve_to(210, -640, 220, -610, 175, -585); ctx.close_path(); ctx.fill()
    # neck (S-curve) + head
    d = clamp(down)
    hx = lerp(-150, -230, d); hy = lerp(-1010, -330, d)
    setc(ctx, col); ctx.set_line_width(46)
    ctx.move_to(-120, -640)
    ctx.curve_to(lerp(-260, -300, d), lerp(-700, -620, d), lerp(-40, -300, d), lerp(-880, -450, d), hx, hy + 40)
    ctx.stroke()
    circle(ctx, hx, hy, 62); ctx.fill()
    # beak (bent, black tip)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(lerp(0, 1.25, d))
    setc(ctx, hexc('#F5EDE6')); ctx.move_to(-40, -20); ctx.line_to(-120, 10); ctx.line_to(-140, 50); ctx.line_to(-110, 40); ctx.line_to(-30, 24); ctx.close_path(); ctx.fill()
    setc(ctx, BEAKB); ctx.move_to(-108, 2); ctx.line_to(-128, 14); ctx.line_to(-142, 52); ctx.line_to(-110, 40); ctx.close_path(); ctx.fill()
    ctx.restore()
    if d < 0.5:
        lx, ly = look
        setc(ctx, hexc('#FFFFFF')); ellipse(ctx, hx + 10, hy - 14, 26, 28); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, hx + 10 - lx*8*flip, hy - 12 + ly*8, 8); ctx.fill()
        if mood == 'worried':
            setc(ctx, col2); ctx.set_line_width(8); ctx.move_to(hx - 14, hy - 52); ctx.line_to(hx + 34, hy - 40); ctx.stroke()
    ctx.restore()

def chick(ctx, x, y, s, t, col=CHICK, look=(0, 0.2), mouth=0.0):
    """fluffy grey chick, feet at (x,y)"""
    ctx.save(); ctx.translate(x, y + 4*math.sin(t*4)*s); ctx.scale(s, s)
    setc(ctx, hexc('#C9867A')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1): ctx.move_to(sd*45, -90); ctx.line_to(sd*45, 0); ctx.stroke(); ctx.move_to(sd*45 - 25, 0); ctx.line_to(sd*45 + 25, 0); ctx.stroke()
    c2 = lerpc(col, hexc('#000000'), 0.15)
    setc(ctx, c2)
    for i in range(12):
        a = i*math.pi/6; circle(ctx, 22*math.cos(a), -200 + 150*math.sin(a)*0.75, 150 - 2*(i % 2)); ctx.fill()
    setc(ctx, col); circle(ctx, 0, -210, 150); ctx.fill()
    setc(ctx, lerpc(col, hexc('#FFFFFF'), 0.25)); ellipse(ctx, 0, -160, 90, 70); ctx.fill()
    lx, ly = look
    for ex in (-50, 50):
        setc(ctx, hexc('#FFFFFF')); ellipse(ctx, ex, -250, 36, 40); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + lx*12, -246 + ly*12, 10); ctx.fill()
    # short straight beak
    setc(ctx, hexc('#E9E1D8')); ctx.move_to(-30, -205); ctx.line_to(30, -205); ctx.line_to(0, -205 + 50 + 20*mouth); ctx.close_path(); ctx.fill()
    if mouth > 0:
        setc(ctx, hexc('#C24A5A')); ellipse(ctx, 0, -190, 18, 10*mouth); ctx.fill()
    setc(ctx, hexc('#F08A80', 0.5)); circle(ctx, -95, -200, 18); ctx.fill(); circle(ctx, 95, -200, 18); ctx.fill()
    ctx.restore()

def egg(ctx, x, y, s, crack=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#F4EFE6')); ellipse(ctx, 0, -150, 115, 150); ctx.fill()
    if crack > 0:
        setc(ctx, hexc('#3A3340')); ctx.set_line_width(8)
        ctx.move_to(-110, -170); n = int(2 + 6*crack)
        for i in range(n): ctx.line_to(-110 + i*30, -170 + (20 if i % 2 else -20))
        ctx.stroke()
    ctx.restore()

def nest(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#8A6A52')); ctx.move_to(-300, 0); ctx.curve_to(-260, -170, 260, -170, 300, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6E5240')); ellipse(ctx, 0, -120, 200, 30); ctx.fill()
    ctx.restore()

def shrimp(ctx, x, y, s, t=0, col=SHRIMP):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.2*math.sin(t*3))
    setc(ctx, col)
    for i in range(6):
        a = math.pi*0.15 + i*0.28; r = 70 - i*6
        circle(ctx, 60*math.cos(a + math.pi), -60*math.sin(a), r*0.5); ctx.fill()
    ctx.move_to(70, 10); ctx.line_to(110, -20); ctx.line_to(110, 40); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, -55, -20, 8); ctx.fill()
    setc(ctx, col); ctx.set_line_width(4)
    ctx.move_to(-70, -10); ctx.curve_to(-120, -60, -150, -40, -170, -80); ctx.stroke()
    ctx.restore()

def algae(ctx, x, y, s, t=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ALGAE); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, dx in enumerate((-40, 0, 40)):
        ctx.move_to(dx, 0)
        for k in range(1, 6): ctx.line_to(dx + 14*math.sin(k*1.2 + t*2 + i), -k*30)
        ctx.stroke()
    ctx.restore()

def carrot(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ALGAE)
    for a in (-0.4, 0, 0.4):
        ctx.save(); ctx.rotate(a); ellipse(ctx, 0, -150, 22, 60); ctx.fill(); ctx.restore()
    setc(ctx, CARROT); ctx.move_to(-55, -100); ctx.line_to(55, -100); ctx.line_to(0, 130); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#D9701A')); ctx.set_line_width(6)
    for yy in (-50, 0, 50): ctx.move_to(-30 + yy*0.2, yy); ctx.line_to(10 + yy*0.1, yy); ctx.stroke()
    ctx.restore()

def liver(ctx, x, y, s, t):
    k = 1 + 0.04*math.sin(t*4)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, LIVER); ctx.move_to(-160, -40); ctx.curve_to(-120, -130, 140, -120, 170, -60); ctx.curve_to(160, 40, 40, 90, -40, 70); ctx.curve_to(-140, 50, -180, 10, -160, -40); ctx.fill()
    setc(ctx, hexc('#B85050')); ellipse(ctx, 40, -50, 90, 30); ctx.fill()
    setc(ctx, WHITE); ellipse(ctx, -50, -30, 22, 24); ctx.fill(); ellipse(ctx, 20, -30, 22, 24); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, -46, -26, 8); ctx.fill(); circle(ctx, 24, -26, 8); ctx.fill()
    setc(ctx, hexc('#141414')); ctx.set_line_width(6); ctx.arc(-15, 10, 26, 0.2, math.pi - 0.2); ctx.stroke()
    ctx.restore()

def feather(ctx, x, y, s, col, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(0, -120); ctx.curve_to(70, -60, 60, 80, 0, 120); ctx.curve_to(-60, 80, -70, -60, 0, -120); ctx.fill()
    setc(ctx, lerpc(col, hexc('#FFFFFF'), 0.4)); ctx.set_line_width(6); ctx.move_to(0, -110); ctx.line_to(0, 150); ctx.stroke()
    ctx.restore()

def bowl(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#F27A5A'))
    for i in range(9): circle(ctx, -90 + i*22, -30 - 12*math.sin(i*1.7), 24); ctx.fill()
    setc(ctx, hexc('#5E7F9C')); ctx.move_to(-130, -30); ctx.line_to(130, -30); ctx.line_to(90, 40); ctx.line_to(-90, 40); ctx.close_path(); ctx.fill()
    ctx.restore()

def heart(ctx, x, y, r, t, col=RED):
    k = 1 + 0.1*max(0, math.sin(t*6))
    ctx.save(); ctx.translate(x, y); ctx.scale(r*k, r*k)
    setc(ctx, col); ctx.move_to(0, 0.9); ctx.curve_to(-1.4, -0.1, -0.7, -1.2, 0, -0.45); ctx.curve_to(0.7, -1.2, 1.4, -0.1, 0, 0.9); ctx.fill()
    ctx.restore()

def drop_flow(ctx, x0, y0, x1, y1, t, col, n=4, a=1.0):
    for i in range(n):
        u = (t*0.9 + i/n) % 1
        x = lerp(x0, x1, u); y = lerp(y0, y1, u) - 60*math.sin(math.pi*u)
        setc(ctx, col[:3] + (a,)); circle(ctx, x, y, 18); ctx.fill()

# ---------- 1: hook — what colour is a baby flamingo? ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.012*t, 540, 960, t)
    lake(ctx, t)
    flamingo(ctx, 830, 1440, 0.85, t, look=(1, 0.6), flip=-1)
    nest(ctx, 380, 1450, 1.0)
    tc = T('серого') - 0.1
    if t < tc:
        egg(ctx, 380, 1340, 0.95, clamp((t - 0.8)/1.0))
    else:
        k = popin(t, tc)
        ctx.save(); ctx.translate(380, 1340); ctx.scale(k, k); chick(ctx, 0, 0, 0.95, t, look=(0.5, -0.2)); ctx.restore()
        setc(ctx, hexc('#F4EFE6')); ctx.move_to(250, 1345); ctx.line_to(300, 1290); ctx.line_to(330, 1330); ctx.line_to(360, 1300); ctx.line_to(420, 1345); ctx.close_path(); ctx.fill()
    pop_card(ctx, 540, 220, 900, 150, 0.25, t, 'КАКОГО ЦВЕТА ПТЕНЕЦ?', YELLOW, bg=hexc('#2F3A4F'), size1=62)
    burst(ctx, 380, 760, 1.0, tc, t, 'СЕРОГО!', hexc('#C9C5C0'), 2.2, 84)

# ---------- 2: pink comes from food ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.03*(t - t0), 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    u = smooth((t - T('еда') + 0.2)/0.8)
    chick(ctx, 540, 1380, 1.6, t, col=lerpc(CHICK, FPINK, u*0.85), look=(0, -0.3))
    pop_card(ctx, 540, 260, 860, 200, t0 + 0.1, t, 'РОЗОВЫЙ ЦВЕТ', FPINK, 'ДАЁТ ЕДА', YELLOW, size1=64, size2=60, bg=hexc('#2F3A4F'))
    if t > T('еда') - 0.1:
        k = popin(t, T('еда') - 0.1)
        ctx.save(); ctx.translate(860, 620); ctx.scale(k, k)
        setc(ctx, WHITE); circle(ctx, 0, 0, 110); ctx.fill()
        shrimp(ctx, 10, 10, 0.75, t)
        ctx.restore()

# ---------- 3: filter feeding ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    lake(ctx, t, horizon=1000)
    d = smooth((t - t0 - 0.2)/0.6)
    flamingo(ctx, 640, 1440, 1.0, t, down=d, bob=False, leg_up=False)
    # ripples where the head is
    setc(ctx, hexc('#FFFFFF', 0.4*d)); ctx.set_line_width(6)
    for i in range(3):
        r = 40 + ((t*60 + i*40) % 120); ellipse(ctx, 410, 1120, r, r*0.25); ctx.stroke()
    pop_card(ctx, 540, 220, 820, 130, t0 + 0.1, t, 'ЦЕДЯТ ВОДУ КЛЮВОМ', YELLOW, size1=60, bg=hexc('#2F3A4F'))
    if t > T('рачков') - 0.1:
        k = popin(t, T('рачков') - 0.1)
        for i, (x, y) in enumerate(((180, 1250), (290, 1330), (150, 1390))):
            shrimp(ctx, x, y, 0.55*k, t + i)
        label(ctx, 230, 470, 'РАЧКИ', SHRIMP, T('рачков') - 0.1, t, 52)
    if t > T('водоросли') - 0.1:
        k = popin(t, T('водоросли') - 0.1)
        algae(ctx, 900, 1420, 1.2*k, t); algae(ctx, 780, 1440, 0.9*k, t + 1)
        label(ctx, 820, 470, 'ВОДОРОСЛИ', ALGAE, T('водоросли') - 0.1, t, 52)

# ---------- 4: carotenoids, like in carrots ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    pop_card(ctx, 540, 260, 860, 200, t0 + 0.1, t, 'ПИГМЕНТЫ', YELLOW, 'КАРОТИНОИДЫ', ORANGE, size1=64, size2=64, bg=hexc('#2F3A4F'))
    k1 = max(1e-3, popin(t, t0 + 0.05))
    ctx.save(); ctx.translate(300, 780); ctx.scale(k1, k1); setc(ctx, WHITE); circle(ctx, 0, 0, 150); ctx.fill(); shrimp(ctx, 10, 10, 1.0, t); ctx.restore()
    ctx.save(); ctx.translate(780, 780); ctx.scale(k1, k1); setc(ctx, WHITE); circle(ctx, 0, 0, 150); ctx.fill(); algae(ctx, 0, 80, 1.0, t); ctx.restore()
    # pigment dots floating up
    if t > T('каротиноиды') - 0.1:
        a = smooth((t - T('каротиноиды') + 0.1)/0.4)
        for i in range(10):
            u = (t*0.5 + i*0.1) % 1
            setc(ctx, lerpc(ORANGE, FPINK, i/9)[:3] + (a*(1 - u),)); circle(ctx, 200 + i*75, 1000 - u*120, 16); ctx.fill()
    if t > T('морковку') - 0.15:
        k = popin(t, T('морковку') - 0.15)
        ctx.save(); ctx.translate(540, 1260); ctx.scale(k, k)
        setc(ctx, WHITE); circle(ctx, 0, 0, 190); ctx.fill(); carrot(ctx, 0, 20, 1.0)
        ctx.restore()
        label(ctx, 540, 1000, 'КАК В МОРКОВКЕ', ORANGE, T('морковку') - 0.1, t, 50)

# ---------- 5: liver -> paint -> feathers over years ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0, 540, 960, t)
    flat_bg(ctx, hexc('#3B3350'), hexc('#2A2438'))
    liver(ctx, 280, 640, 1.1, t)
    label(ctx, 280, 430, 'ПЕЧЕНЬ', LIVER, t0 + 0.1, t, 50)
    ta = T('краску') - 0.1
    arrow(ctx, 470, 640, 640, 640, YELLOW, 22, smooth((t - ta)/0.3))
    if t > ta:
        k = popin(t, ta)
        ctx.save(); ctx.translate(820, 640); ctx.scale(k, k)
        setc(ctx, FPINK); ctx.move_to(-80, -60); ctx.curve_to(-90, 80, 90, 80, 80, -60); ctx.close_path(); ctx.fill()
        setc(ctx, FPINK2); ellipse(ctx, 0, -60, 80, 24); ctx.fill()
        setc(ctx, WHITE); mtext(ctx, 'КРАСКА', 0, 150, 46, WHITE)
        ctx.restore()
    tl = T('лет') - 0.3
    u = smooth((t - tl)/2.2)
    for i in range(3):
        feather(ctx, 300 + i*240, 1250 + 20*math.sin(t*2 + i), 1.0, lerpc(hexc('#D8D2CC'), FPINK, u - i*0.12), -0.3 + i*0.3)
    if t > tl:
        yrs = 1 + int(min(2, (t - tl)/0.8))
        pop_card(ctx, 540, 960, 600, 110, tl, t, f'ГОД {yrs}' if yrs < 3 else 'НЕСКОЛЬКО ЛЕТ', YELLOW, size1=54, bg=hexc('#2F3A4F'))

# ---------- 6: no such food -> pale; zoo feed ----------
def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    lake(ctx, t)
    u = smooth((t - T('бледнеет') + 0.3)/1.0)
    tz = T('зоопарках') - 0.1
    if t < tz:
        flamingo(ctx, 600, 1440, 0.95, t, col=lerpc(FPINK, FPALE, u), mood='worried' if u > 0.5 else 'calm', look=(0.2, 0.6))
        ctx.save(); ctx.translate(230, 1300)
        setc(ctx, WHITE); circle(ctx, 0, 0, 120); ctx.fill(); shrimp(ctx, 10, 10, 0.8, t)
        ctx.restore(); xmark(ctx, 230, 1300, 1.3, popin(t, t0 + 0.1))
        pop_card(ctx, 540, 220, 760, 130, T('бледнеет') - 0.1, t, 'БЛЕДНЕЕТ', FPALE2, size1=64, bg=hexc('#2F3A4F'))
    else:
        w = smooth((t - T('корм') + 0.2)/1.0)
        flamingo(ctx, 640, 1440, 0.95, t, col=lerpc(FPALE, FPINK, w), look=(1, 0.9), flip=-1)
        k = popin(t, T('корм') - 0.15)
        if k > 0:
          ctx.save(); ctx.translate(330, 1400); ctx.scale(k, k); bowl(ctx, 0, 0, 1.2); ctx.restore()
        pop_card(ctx, 540, 260, 820, 200, tz, t, 'В ЗООПАРКЕ —', YELLOW, 'ОСОБЫЙ КОРМ', FPINK, size1=60, size2=64, bg=hexc('#2F3A4F'))

# ---------- 7: twist — both parents feed crop milk ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0, 540, 960, t)
    lake(ctx, t)
    nest(ctx, 540, 1460, 0.9)
    flamingo(ctx, 830, 1460, 0.8, t, look=(-0.6, 0.8), flip=1, leg_up=False)
    flamingo(ctx, 250, 1460, 0.8, t, look=(-0.6, 0.8), flip=-1, leg_up=False)
    chick(ctx, 540, 1370, 0.75, t, look=(0, -0.5), mouth=1.0 if t > T('молоком') - 0.2 else 0.0)
    pop_card(ctx, 540, 220, 640, 130, t0 + 0.05, t, 'ПОВОРОТ', RED, size1=66)
    if t > T('оба') - 0.1:
        check(ctx, 330, 500, 0.6, popin(t, T('оба') - 0.1)); check(ctx, 750, 500, 0.6, popin(t, T('оба')))
    if t > T('молоком') - 0.2:
        a = smooth((t - T('молоком') + 0.2)/0.3)
        drop_flow(ctx, 470, 700, 530, 1150, t, MILK, 4, a)
        drop_flow(ctx, 610, 700, 550, 1150, t + 0.3, MILK, 4, a)
        label(ctx, 540, 390, 'ПТИЧЬЕ МОЛОКО', FPINK2, T('молоком') - 0.1, t, 52)

# ---------- 8: colour leaves the parents ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0, 540, 960, t)
    lake(ctx, t)
    u = smooth((t - T('краска') + 0.3)/2.5)
    pc = lerpc(FPINK, FPALE, u)
    nest(ctx, 540, 1460, 0.9)
    flamingo(ctx, 830, 1460, 0.8, t, col=pc, look=(-0.6, 0.8), flip=1, leg_up=False, mood='worried' if u > 0.6 else 'calm')
    flamingo(ctx, 250, 1460, 0.8, t, col=pc, look=(-0.6, 0.8), flip=-1, leg_up=False, mood='worried' if u > 0.6 else 'calm')
    chick(ctx, 540, 1370, 0.75, t, look=(0, -0.5), mouth=0.6)
    a = 1 - smooth((t - T('пока') )/0.5)
    if a > 0:
        drop_flow(ctx, 470, 700, 530, 1150, t, FPINK, 4, a)
        drop_flow(ctx, 610, 700, 550, 1150, t + 0.3, FPINK, 4, a)
    if t < T('пока'):
        pop_card(ctx, 540, 220, 860, 130, t0 + 0.1, t, 'КРАСКА УХОДИТ МАЛЫШУ', FPINK, size1=56, bg=hexc('#2F3A4F'))
    else:
        label(ctx, 250, 480, 'МАМА', FPINK2, T('мама') - 0.1, t, 52)
        label(ctx, 830, 480, 'ПАПА', FPINK2, T('папа') - 0.1, t, 52)
        pop_card(ctx, 540, 220, 760, 130, T('бледнеют') - 0.1, t, 'БЛЕДНЕЮТ', FPALE2, size1=64, bg=hexc('#2F3A4F'))

# ---------- 9: pale = caring parent + CTA ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    lake(ctx, t)
    nest(ctx, 540, 1460, 0.9)
    flamingo(ctx, 830, 1460, 0.8, t, col=FPALE, look=(-0.6, 0.8), flip=1, leg_up=False)
    flamingo(ctx, 250, 1460, 0.8, t, col=FPALE, look=(-0.6, 0.8), flip=-1, leg_up=False)
    chick(ctx, 540, 1370, 0.75, t, look=(0, -0.6))
    for i, (x, y) in enumerate(((370, 500), (710, 500))):
        if t > T('заботливый') - 0.1 + i*0.15:
            k = popin(t, T('заботливый') - 0.1 + i*0.15)
            heart(ctx, x, y + 10*math.sin(t*3 + i), 60*k, t)
    if t < T('пиши') - 0.1:
        pop_card(ctx, 540, 260, 860, 200, t0 + 0.1, t, 'БЛЕДНЫЙ ФЛАМИНГО', FPALE2, 'ЗАБОТЛИВЫЙ РОДИТЕЛЬ', YELLOW, size1=58, size2=58, bg=hexc('#2F3A4F'))
    else:
        k = popin(t, T('пиши') - 0.1)
        ctx.save(); ctx.translate(540, 330); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -250 + 10, -110 + 14, 500, 200, 50); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, -250, -110, 500, 200, 50); ctx.fill()
        ctx.move_to(-120, 80); ctx.line_to(-170, 160); ctx.line_to(-40, 80); ctx.close_path(); ctx.fill()
        for i in range(3):
            setc(ctx, (YELLOW, FPINK, GREEN)[i]); circle(ctx, -110 + i*110, -10, 34 + 6*math.sin(t*6 + i)); ctx.fill()
        ctx.restore()

SC = [0.0] + [w - 0.07 for w in (T('розовым'), T('фламинго', 1), T('в', 0) if False else PREV('них'), T('печень'), T('нет'),
                                  PREV('теперь'), T('и', 2) if False else PREV('вместе'), T('бледный'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
