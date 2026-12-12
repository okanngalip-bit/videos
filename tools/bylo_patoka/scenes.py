# ---------- «Патоковый потоп» (Бостон, 15 января 1919) ----------
MOL = hexc('#5A2E12'); MOL2 = hexc('#7A4318'); MOLH = hexc('#B8742E')   # molasses: dark, mid, highlight
TANKG = hexc('#9AA3A8'); TANKG2 = hexc('#7E878C'); TANKB = hexc('#6B4226'); TANKB2 = hexc('#55331D')
BRICK = hexc('#B5654A'); BRICK2 = hexc('#9A5440')

COAT1 = dict(top=hexc('#4E5A6E'), sleeve=hexc('#4E5A6E'), pants=hexc('#3A3A40'), shoes=hexc('#1E1A18'), buttons=hexc('#2A2A2A'))
COAT2 = dict(top=hexc('#7A5A3E'), sleeve=hexc('#7A5A3E'), pants=hexc('#4A4038'), shoes=hexc('#1E1A18'), skin=SKIN2)
COAT3 = dict(top=hexc('#2F6B4F'), sleeve=hexc('#2F6B4F'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), hair=hexc('#7A4A2A'))
WORKER = dict(top=hexc('#3E6A9A'), sleeve=hexc('#3E6A9A'), pants=hexc('#4A5A7A'), shoes=hexc('#2A1E16'), belt=hexc('#5A3420'))
BOSS = dict(top=hexc('#2A2A30'), sleeve=hexc('#2A2A30'), pants=hexc('#2A2A30'), shoes=hexc('#111111'), collar=hexc('#F1ECE0'), buttons=GOLD,
            beardc=hexc('#3A2A20'))
LADYB = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#4C5E7A'), apron=None, lady=True, hair=hexc('#3A2A20'), shoes=hexc('#2A1E16'))
JUDGE = dict(kind='robe', top=hexc('#1E1E24'), shoes=hexc('#111111'), trim=hexc('#1E1E24'), collar=hexc('#F1ECE0'), hair=hexc('#D8D2C8'), brow=hexc('#A8A098'))
KID = dict(top=hexc('#D9A93A'), sleeve=hexc('#D9A93A'), pants=hexc('#4A5A7A'), shoes=hexc('#2A1E16'))

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def head_c(x, y, s): return x, y - 680*s

def flatcap(ctx, x, y, s, col=hexc('#4A4A50'), flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col); ctx.new_path(); ctx.move_to(-140, -50); ctx.curve_to(-140, -170, 140, -170, 140, -50); ctx.close_path(); ctx.fill()
    ellipse(ctx, 70, -50, 120, 24); ctx.fill()
    ctx.restore()

def bowler(ctx, x, y, s, col=hexc('#1E1E22'), flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col); ellipse(ctx, 0, -78, 175, 28); ctx.fill()
    ctx.new_path(); ctx.move_to(-115, -80); ctx.curve_to(-115, -230, 115, -230, 115, -80); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-115, -112, 230, 24); ctx.fill()
    ctx.restore()

def guy(ctx, x, y, s, o, hat='cap', hatc=None, flip=1, **kw):
    d = dict(flip=flip); d.update(kw)
    person(ctx, x, y, s, o, d)
    if hat == 'cap': flatcap(ctx, x, y, s, col=hatc or hexc('#4A4A50'), flip=flip)
    elif hat == 'bowler': bowler(ctx, x, y, s, flip=flip)

def bubble(ctx, x, y, w, h, txt, size, t_in, t, tail=(-1, 1)):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 40); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -w/2, -h/2, w, h, 40); ctx.fill()
    tx, ty = tail
    ctx.move_to(tx*w*0.15 - 30, h/2 - 2); ctx.line_to(tx*w*0.3, h/2 + 70*ty); ctx.line_to(tx*w*0.15 + 30, h/2 - 2); ctx.close_path(); ctx.fill()
    lines = txt.split('\n')
    for i, ln in enumerate(lines):
        ctext(ctx, 0, (i - (len(lines) - 1)/2)*size*1.15 + size*0.36, ln, size, INK)
    ctx.restore()

def sun(ctx, x, y, r, col=hexc('#FFE08A')):
    setc(ctx, col[:3] + (0.35,)); circle(ctx, x, y, r*1.4); ctx.fill()
    setc(ctx, col); circle(ctx, x, y, r); ctx.fill()

def cloud(ctx, x, y, s, a=0.9):
    setc(ctx, (1, 1, 1, a))
    for (dx, dy, r) in ((0, 0, 60), (60, -20, 70), (130, 0, 55), (60, 20, 60)):
        circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()

def brick_house(ctx, x, base, w, h, col=BRICK, win=hexc('#F2D27A')):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, hexc('#4A3A34')); ctx.rectangle(x - 12, base - h - 26, w + 24, 30); ctx.fill()
    setc(ctx, win)
    rows = int(h // 190)
    for r in range(rows):
        for c in range(3):
            rrect(ctx, x + w*0.1 + c*w*0.3, base - h + 50 + r*190, w*0.2, 110, 6); ctx.fill()

def street_bg(ctx, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0'), ground=hexc('#B79A72')):
    sky(ctx, top, bot)
    brick_house(ctx, -300, 1300, 420, 900, BRICK)
    brick_house(ctx, 140, 1300, 400, 760, hexc('#C98A5A'))
    brick_house(ctx, 560, 1300, 420, 980, BRICK2)
    brick_house(ctx, 1000, 1300, 380, 820, hexc('#C98A5A'))
    cobbles(ctx, 1300, col=ground, dark=hexc('#A68A64'))

def elevated(ctx, y=1000):
    """Atlantic Avenue elevated railway: girder on posts"""
    setc(ctx, hexc('#3E4650'))
    ctx.rectangle(-800, y, 2700, 50); ctx.fill()
    for i in range(-4, 12): ctx.rectangle(i*260, y + 50, 26, 260); ctx.fill()
    setc(ctx, hexc('#2E343C'))
    for i in range(-20, 50): ctx.move_to(i*60, y); ctx.line_to(i*60 + 30, y + 50); ctx.line_to(i*60 + 60, y); ctx.set_line_width(6); ctx.stroke()

def tank(ctx, cx, base, w, h, painted=0.0, leaks=0, t=0.0, crack=0.0):
    """wide squat steel tank (real one: ~15 m tall, ~27 m wide)"""
    body = tuple(lerp(a, b, painted) for a, b in zip(TANKG, TANKB))
    dark = tuple(lerp(a, b, painted) for a, b in zip(TANKG2, TANKB2))
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, cx + 20, base + 10, w*0.58, 40); ctx.fill()
    setc(ctx, body); ctx.rectangle(cx - w/2, base - h, w, h); ctx.fill()
    ellipse(ctx, cx, base, w/2, 40); ctx.fill()
    setc(ctx, dark); ellipse(ctx, cx, base - h, w/2, 46); ctx.fill()
    setc(ctx, body); ctx.move_to(cx - w/2, base - h); ctx.curve_to(cx - w/4, base - h - 90, cx + w/4, base - h - 90, cx + w/2, base - h); ctx.close_path(); ctx.fill()
    # rivet bands
    setc(ctx, dark)
    for k in range(1, 5):
        yy = base - h + k*h/5
        for i in range(14): circle(ctx, cx - w/2 + 20 + i*(w - 40)/13, yy, 6); ctx.fill()
    ctx.rectangle(cx - w/2, base - h, 18, h); ctx.fill()
    # leaks
    for i in range(leaks):
        lx = cx - w*0.35 + i*w*0.7/max(1, leaks - 1)
        ly = base - h*0.25 - (i % 3)*h*0.18
        ln = 50 + 30*math.sin(t*2 + i) + 30
        setc(ctx, MOL); rrect(ctx, lx - 9, ly, 18, ln, 9); ctx.fill()
        dy = ((t*1.4 + i*0.37) % 1.0)
        circle(ctx, lx, ly + ln + dy*(base - ly - ln), 10); ctx.fill()
        setc(ctx, MOL2); ellipse(ctx, lx, base + 18, 36, 9); ctx.fill()
    if crack > 0:
        setc(ctx, MOL); ctx.set_line_width(14); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        pts = [(cx - 20, base), (cx + 30, base - h*0.2), (cx - 15, base - h*0.4), (cx + 25, base - h*0.6), (cx - 10, base - h*0.8)]
        n = max(2, int(len(pts)*clamp(crack)))
        ctx.move_to(*pts[0])
        for p in pts[1:n]: ctx.line_to(*p)
        ctx.stroke()

def wave(ctx, front_x, base, height, t, top=-400):
    """molasses wave moving right, crest at front_x, curling lip in front"""
    ctx.new_path(); ctx.move_to(-900, base + 400); ctx.line_to(-900, base - height*0.85)
    for i in range(0, 13):
        xx = -900 + i*(front_x - 150 + 900)/12
        ctx.line_to(xx, base - height*0.85 + 25*math.sin(t*6 + i))
    ctx.curve_to(front_x - 60, base - height*1.05, front_x + 150, base - height*1.02, front_x + 210, base - height*0.78)
    ctx.curve_to(front_x + 170, base - height*0.70, front_x + 120, base - height*0.66, front_x + 130, base - height*0.5)
    ctx.curve_to(front_x + 150, base - height*0.25, front_x + 250, base - 20, front_x + 330, base)
    ctx.line_to(front_x + 330, base + 400); ctx.close_path()
    setc(ctx, MOL); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    setc(ctx, MOL2)
    for i in range(7):
        xx = front_x - 150 - i*170 + 40*math.sin(t*3 + i)
        ellipse(ctx, xx, base - height*0.45 + (i % 2)*80, 70, 22); ctx.fill()
    setc(ctx, MOLH[:3] + (0.8,)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(front_x - 220, base - height*0.9); ctx.curve_to(front_x - 80, base - height*1.0, front_x + 80, base - height*0.98, front_x + 170, base - height*0.82); ctx.stroke()
    ctx.restore()
    setc(ctx, MOL)
    for i in range(6):   # splash drops at the crest
        ph = (t*2.2 + i*0.31) % 1.0
        circle(ctx, front_x + 120 + i*24 + ph*90, base - height*0.9 - math.sin(ph*math.pi)*110, 14 - i); ctx.fill()

def puddle(ctx, y, col=MOL, h=500):
    setc(ctx, col); ctx.new_path(); ctx.move_to(-800, y)
    for i in range(30): ctx.line_to(-800 + i*100, y + 10*math.sin(i*1.7))
    ctx.line_to(1900, y + h); ctx.line_to(-800, y + h); ctx.close_path(); ctx.fill()
    setc(ctx, MOL2)
    for i in range(-4, 14): ellipse(ctx, i*130 + 30, y + 60 + (i % 3)*50, 50, 10); ctx.fill()

def thermo(ctx, x, y, s, lvl):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -40, -300, 80, 330, 40); ctx.fill(); circle(ctx, 0, 40, 62); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 40, 44); ctx.fill()
    hh = 40 + 220*clamp(lvl); rrect(ctx, -16, 20 - hh, 32, hh + 10, 16); ctx.fill()
    setc(ctx, hexc('#8A8078'))
    for i in range(6): ctx.rectangle(20, -250 + i*44, 22, 6); ctx.fill()
    ctx.restore()

def bomb(ctx, x, y, r, t):
    setc(ctx, hexc('#1E1E22')); circle(ctx, x, y, r); ctx.fill()
    rrect(ctx, x + r*0.4, y - r*1.15, r*0.5, r*0.4, 6); ctx.fill()
    setc(ctx, hexc('#8A6A4A')); ctx.set_line_width(r*0.1); ctx.move_to(x + r*0.65, y - r*1.15); ctx.curve_to(x + r*0.8, y - r*1.6, x + r*1.2, y - r*1.3, x + r*1.25, y - r*1.6); ctx.stroke()
    sp = 1 + 0.3*math.sin(t*30)
    setc(ctx, YELLOW); circle(ctx, x + r*1.25, y - r*1.6, r*0.22*sp); ctx.fill()
    setc(ctx, (1, 1, 1, 0.5)); circle(ctx, x - r*0.35, y - r*0.35, r*0.2); ctx.fill()

def smell(ctx, x, y, s, t, ph=0.0):
    setc(ctx, (0.85, 0.55, 0.25, 0.7)); ctx.set_line_width(14*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        off = ((t*0.6 + k/3 + ph) % 1.0)
        a = 1 - off
        setc(ctx, (0.85, 0.55, 0.25, 0.75*a))
        yy = y - off*260*s
        ctx.move_to(x + (k - 1)*50*s, yy)
        for j in range(1, 6):
            ctx.line_to(x + (k - 1)*50*s + 18*s*math.sin(j*1.6 + t*4), yy - j*24*s)
        ctx.stroke()

def harbor_bg(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0')):
    sky(ctx, top, bot)
    setc(ctx, hexc('#5E8FA8')); ctx.rectangle(-800, 1030, 2700, 140); ctx.fill()
    setc(ctx, hexc('#4F7D96'))
    for i in range(-6, 16): ellipse(ctx, i*140 + 40*math.sin(t + i), 1080 + (i % 2)*40, 50, 8); ctx.fill()
    # ship on the horizon
    setc(ctx, hexc('#3A3A40')); ctx.move_to(-60, 1030); ctx.line_to(260, 1030); ctx.line_to(230, 1070); ctx.line_to(-30, 1070); ctx.close_path(); ctx.fill()
    ctx.rectangle(40, 980, 30, 50); ctx.fill(); ctx.rectangle(120, 990, 30, 40); ctx.fill()
    setc(ctx, hexc('#C7B28A')); ctx.rectangle(-800, 1170, 2700, 1300); ctx.fill()

def court_bg(ctx):
    setc(ctx, hexc('#8A5E3A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#74502F'))
    for i in range(-6, 16): ctx.rectangle(i*180, -400, 90, 1700); ctx.fill()
    setc(ctx, hexc('#F1E3C0')); rrect(ctx, 330, 300, 420, 300, 20); ctx.fill()   # window
    setc(ctx, hexc('#8FC0DA')); ctx.rectangle(350, 320, 180, 260); ctx.fill(); ctx.rectangle(550, 320, 180, 260); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-5.25: the city "flooded with molasses"
    cam(ctx, lerp(1.02, 1.12, smooth(t/5.25)), 540, 1000, t, 1 + 6*bump(t, 2.8, 0.5))
    street_bg(ctx)
    lvl = smooth((t - 0.6)/1.8)
    puddle(ctx, 1520 - 260*lvl, h=800)
    guy(ctx, 330, 1560, 0.5, COAT1, hat='bowler', look=(1, -0.5), brow=0.8, mouth=0.6, la=(150, 30), ra=(150, 30))
    guy(ctx, 760, 1580, 0.5, COAT3, hat='cap', hatc=hexc('#5A4A3A'), flip=-1, look=(-1, -0.3), brow=0.7, mouth=0.5, sweat=True, la=(120, 40), ra=(120, 40))
    setc(ctx, MOL); ctx.rectangle(-800, 1700 - 300*lvl, 2700, 900); ctx.fill()   # brown rises over the legs
    big_card(ctx, 540, 420, 'ГОРОД', 0.9, t, bg=WHITE, fg=INK, size=90, rot=-0.03)
    big_card(ctx, 540, 640, 'В ПАТОКЕ?!', 2.75, t, bg=hexc('#7A4318'), fg=WHITE, size=96, rot=0.03)

def s2(ctx, t):  # Boston, January 1919, unusually warm 5.25-9.45
    cam(ctx, lerp(1.0, 1.08, smooth((t - 5.25)/4.2)), 540, 1000, t, 1)
    harbor_bg(ctx, t, top=hexc('#86BFE0'), bot=hexc('#F6E6C0'))
    sun(ctx, 820, 420, 90 + 10*math.sin(t*3))
    cloud(ctx, 120, 560, 1.0); cloud(ctx, 560, 700, 0.7)
    elevated(ctx, 860)
    warm = t > 8.6
    guy(ctx, 300, 1560, 0.5, COAT2, hat=None if warm else 'bowler', look=(1, -0.6), smile=0.5 if warm else 0, mouth=0.1,
        la=(15, 10), ra=(165, 20) if warm else (15, -10))
    if warm:
        hx, hy = 300 + 133*0.5, 1560 - 784*0.5
        setc(ctx, hexc('#1E1E22')); ellipse(ctx, hx, hy - 10, 80, 14); ctx.fill()
        ctx.new_path(); ctx.move_to(hx - 52, hy - 12); ctx.curve_to(hx - 52, hy - 90, hx + 52, hy - 90, hx + 52, hy - 12); ctx.close_path(); ctx.fill()
    person(ctx, 720, 1570, 0.5, LADYB, dict(flip=-1, look=(-1, -0.6), smile=0.6 if warm else 0, mouth=0.1))
    tag_card(ctx, 70, 230, 620, 'БОСТОН, США', 'ЯНВАРЬ 1919', hexc('#2F4A6B'), 5.3, t, col2=RED, icon='Б')
    if t > 8.5: thermo(ctx, 900, 1060, 0.8, smooth((t - 8.6)/0.6)*0.85)
    big_card(ctx, 540, 640, 'ТЕПЛО!', 8.7, t, bg=YELLOW, fg=INK, size=86, rot=-0.04)

def s3(ctx, t):  # the giant tank: almost 9 million litres 9.45-13.25
    z = lerp(0.9, 1.0, smooth((t - 9.45)/3.8))
    cam(ctx, z, 540, 1000, t, 1 + 5*bump(t, 10.79, 0.4))
    harbor_bg(ctx, t)
    elevated(ctx, 800)
    tank(ctx, 540, 1350, 900, 560, painted=0.0, leaks=0, t=t)
    for i, px in enumerate((150, 300, 820, 950)):
        guy(ctx, px, 1450, 0.2, [COAT1, COAT2, COAT3, WORKER][i], hat='cap', look=(0, -1), flip=1 if px < 540 else -1)
    big_card(ctx, 540, 380, 'ГИГАНТСКИЙ БАК', 10.3, t, bg=WHITE, fg=INK, size=70)
    big_card(ctx, 540, 600, '≈ 9 000 000 Л', 11.2, t, bg=hexc('#7A4318'), fg=WHITE, size=84, rot=-0.03)

def s4(ctx, t):  # leaks; owners just paint it brown 13.25-18.05
    cam(ctx, lerp(1.0, 1.07, smooth((t - 13.25)/4.8)), 540, 1000, t, 1)
    harbor_bg(ctx, t)
    p = smooth((t - 15.3)/1.5)
    tank(ctx, 540, 1350, 1000, 700, painted=p, leaks=5 if t < 16.6 else 0, t=t)
    if t < 15.2:   # local kids catch the drips with cups
        guy(ctx, 230, 1470, 0.28, KID, hat='cap', hatc=hexc('#8E3B36'), look=(0.5, -1), smile=0.6, ra=(120, 30), la=(15, 10))
        setc(ctx, hexc('#E9E2CF')); rrect(ctx, 288, 1290, 40, 46, 8); ctx.fill()
        big_card(ctx, 540, 400, 'ТЕЧЁТ!', 13.85, t, bg=RED, fg=WHITE, size=86, rot=-0.04)
    else:
        guy(ctx, 860, 1500, 0.36, WORKER, hat='cap', hatc=hexc('#3E4650'), flip=-1, look=(-1, -0.5), ra=(150, 30), la=(15, 10))
        hx, hy = 860 - 133*0.36, 1500 - 784*0.36
        sw = 30*math.sin(t*9)
        setc(ctx, hexc('#8A5A36')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(hx, hy); ctx.line_to(hx - 70, hy - 90 + sw); ctx.stroke()
        setc(ctx, hexc('#3A2A1F')); rrect(ctx, hx - 110, hy - 150 + sw, 70, 50, 8); ctx.fill()
        setc(ctx, TANKB2); rrect(ctx, hx - 115, hy - 115 + sw, 80, 40, 10); ctx.fill()
        setc(ctx, hexc('#5A5A60')); rrect(ctx, 930, 1440, 90, 70, 10); ctx.fill()   # paint bucket
        setc(ctx, TANKB); ellipse(ctx, 975, 1442, 45, 10); ctx.fill()
        guy(ctx, 220, 1520, 0.38, BOSS, hat='bowler', look=(1, -0.3), smile=0.7, stache=True, ra=(150, 40), la=(15, 10))
        big_card(ctx, 540, 400, 'ПОКРАСИЛИ!', 15.35, t, bg=hexc('#6B4226'), fg=WHITE, size=80, rot=-0.03)
        bubble(ctx, 360, 700, 520, 140, 'НЕ ВИДНО!', 58, 17.0, t, tail=(-1, 1))

def s5(ctx, t):  # crash! the tank bursts 18.05-20.75
    sh = 3 + 22*bump(t, 18.93, 0.9) + 16*bump(t, 19.75, 0.8)
    cam(ctx, lerp(1.05, 1.15, smooth((t - 18.05)/2.7)), 540, 1050, t, sh)
    harbor_bg(ctx, t, top=hexc('#B8A890'), bot=hexc('#F1D8B0'))
    br = smooth((t - 19.75)/0.6)
    if br < 1:
        ctx.save(); ctx.translate(540, 1350); ctx.scale(1 + 0.04*br, 1 - 0.1*br); ctx.translate(-540, -1350)
        tank(ctx, 540, 1350, 1000, 700, painted=1.0, t=t, crack=smooth((t - 18.93)/0.8)); ctx.restore()
    if br > 0:   # the wall bursts open, molasses pours out, steel sheets fly
        setc(ctx, MOL)
        r = 480 + 300*br
        ctx.new_path(); ctx.move_to(540 - r, 1500)
        for i in range(9):
            a = math.pi + i*math.pi/8
            rr = (480 if i % 2 else 380)*(0.4 + 0.6*br)
            ctx.line_to(540 + math.cos(a)*r*0.9, 1380 + math.sin(a)*rr)
        ctx.line_to(540 + r, 1500); ctx.line_to(540 + r, 2200); ctx.line_to(540 - r, 2200); ctx.close_path(); ctx.fill()
        setc(ctx, MOL2); ellipse(ctx, 540, 1420, r*0.6, 90); ctx.fill()
        for i, (dx, rot) in enumerate(((-1, -0.6), (1, 0.7), (-0.5, -1.2), (0.55, 1.0))):
            px = 540 + dx*(200 + 220*br); py = 1100 - 500*br*(1.2 - 0.6*br)*(1 + i*0.15)
            ctx.save(); ctx.translate(px, py); ctx.rotate(rot*br*2)
            setc(ctx, TANKB); ctx.rectangle(-90, -110, 180, 220); ctx.fill()
            setc(ctx, TANKB2)
            for k in range(4): circle(ctx, -65 + k*43, -85, 6); ctx.fill()
            ctx.restore()
        for i in range(12):
            a = -math.pi + i*math.pi/11; ph = br
            setc(ctx, MOL); circle(ctx, 540 + math.cos(a)*(300 + 300*ph), 1250 + math.sin(a)*(250 + 450*ph), 26); ctx.fill()
    big_card(ctx, 540, 400, 'БА-БАХ!', 18.93, t, bg=RED, fg=WHITE, size=110, rot=-0.06)

def s6(ctx, t):  # wave through the streets: ~5 m, 56 km/h 20.75-25.75
    cam(ctx, lerp(1.0, 1.06, smooth((t - 20.75)/5)), 540, 1000, t, 4 + 4*bump(t, 23.2, 0.5) + 5*bump(t, 23.98, 0.5))
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0'))
    off = (t - 20.75)*120
    for i in range(6):
        hx = -400 + i*420 - off % 420
        brick_house(ctx, hx, 1300, 380, 760 + (i % 3)*120, [BRICK, hexc('#C98A5A'), BRICK2][i % 3])
    elevated(ctx, 820)
    cobbles(ctx, 1300)
    fx = lerp(-60, 400, smooth((t - 20.75)/4.8))
    # people run away to the right
    for i, (px, o, h) in enumerate(((760, COAT1, 'bowler'), (960, COAT3, 'cap'), (600, COAT2, 'cap'))):
        run = t*14 + i
        rx = px + (t - 20.75)*80 + 10*math.sin(run)
        guy(ctx, rx, 1560 - abs(math.sin(run))*18, 0.42, o, hat=h, flip=-1, look=(-1, 0), brow=0.9, mouth=0.7, sweat=True,
            run=run, la=(60 + 40*math.sin(run), 40), ra=(60 - 40*math.sin(run), 40))
    wave(ctx, fx, 1575, 820, t)
    big_card(ctx, 540, 380, 'ВОЛНА ≈ 5 М', 22.45, t, bg=hexc('#7A4318'), fg=WHITE, size=84, rot=-0.03)
    big_card(ctx, 540, 600, '56 КМ/Ч!', 23.98, t, bg=RED, fg=WHITE, size=96, rot=0.04)

def s7(ctx, t):  # 21 people died 25.75-27.35 (quiet, respectful)
    cam(ctx, lerp(1.0, 1.04, smooth((t - 25.75)/1.6)), 540, 1000, t, 0)
    street_bg(ctx, top=hexc('#9AA6B2'), bot=hexc('#D9CDB8'))
    puddle(ctx, 1280, h=900)
    for i, (px, o) in enumerate(((300, COAT1), (780, COAT3))):
        guy(ctx, px, 1640, 0.45, o, hat='cap', hatc=hexc('#3E4650'), flip=1 if i == 0 else -1, look=(0, 0.6), brow=-0.3, mouth=0.05, la=(15, 10), ra=(15, -10))
    setc(ctx, MOL); ctx.rectangle(-800, 1440, 2700, 800); ctx.fill()   # people wade waist-deep
    setc(ctx, MOL2)
    for i in range(-4, 14): ellipse(ctx, i*130 + 30, 1470 + (i % 3)*40, 50, 10); ctx.fill()
    big_card(ctx, 540, 520, '21 ЧЕЛОВЕК', 26.19, t, bg=hexc('#2A2A30'), fg=WHITE, size=92)

def s8(ctx, t):  # who did the company blame? anarchists! 27.35-29.62
    cam(ctx, lerp(1.0, 1.08, smooth((t - 27.35)/2.3)), 540, 1000, t, 1 + 7*bump(t, 28.86, 0.4))
    court_bg(ctx)
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    # wanted-style poster
    k = back_out((t - 28.8)/0.35) if t > 28.8 else 0
    if k > 0:
        ctx.save(); ctx.translate(700, 760); ctx.rotate(0.05); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.25)); ctx.rectangle(-226, -296, 460, 600); ctx.fill()
        setc(ctx, hexc('#F1E3C0')); ctx.rectangle(-230, -300, 460, 600); ctx.fill()
        ctext(ctx, 0, -200, 'АНАРХИСТЫ?', 62, RED)
        bomb(ctx, 0, 30, 110, t)
        ctx.restore()
    guy(ctx, 260, 1600, 0.55, BOSS, hat='bowler', look=(1, -0.2), brow=0.9 if t > 28.8 else 0.2, stache=True,
        mouth=0.6 if t > 28.8 else 0.05, ra=(95, 0) if t > 28.8 else (15, -10), la=(15, 10))
    tag_card(ctx, 70, 230, 640, 'КОМПАНИЯ', 'ОБВИНИЛА…', hexc('#2A2A30'), 27.9, t, col2=RED, icon='?')

def s9(ctx, t):  # court: the tank itself is to blame 29.62-31.37
    cam(ctx, lerp(1.0, 1.06, smooth((t - 29.62)/1.75)), 540, 1000, t, 1 + 8*bump(t, 30.8, 0.4))
    court_bg(ctx)
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    person(ctx, 540, 1180, 0.5, JUDGE, dict(look=(0, 0.2), brow=0.6, mouth=mtalk(t, 29.98, 31.3)))
    hit = bump(t, 30.8, 0.3)
    setc(ctx, hexc('#6E4A30')); rrect(ctx, 100, 1080, 880, 260, 20); ctx.fill()     # bench
    setc(ctx, hexc('#5E3F28')); ctx.rectangle(100, 1140, 880, 14); ctx.fill()
    ctx.save(); ctx.translate(820, 1060 - 60*(1 - hit)); ctx.rotate(-0.5 + 0.5*hit)
    setc(ctx, hexc('#4A2E1E')); ctx.rectangle(-10, -10, 20, 140); ctx.fill(); rrect(ctx, -60, -40, 120, 60, 14); ctx.fill()
    ctx.restore()
    big_card(ctx, 540, 400, 'ВИНОВАТ БАК', 30.4, t, bg=RED, fg=WHITE, size=84, rot=-0.03)

def s10(ctx, t):  # sweet smell lingered for decades 31.37-33.78
    cam(ctx, lerp(1.0, 1.07, smooth((t - 31.37)/2.4)), 540, 1000, t, 1)
    street_bg(ctx, top=hexc('#E3A87A'), bot=hexc('#F6DDB0'))
    for i, (x, y) in enumerate(((200, 1150), (540, 1000), (880, 1160), (380, 1300), (720, 1290))):
        smell(ctx, x, y, 1.0, t, ph=i*0.21)
    guy(ctx, 300, 1580, 0.48, COAT2, hat='cap', look=(0.5, -0.8), smile=0.4, blink=True, la=(15, 10), ra=(15, -10))
    person(ctx, 770, 1590, 0.48, LADYB, dict(flip=-1, look=(-0.5, -0.8), smile=0.4, blink=True))
    big_card(ctx, 540, 400, 'ЗАПАХ ПАТОКИ', 31.8, t, bg=YELLOW, fg=INK, size=72, rot=-0.03)
    big_card(ctx, 540, 610, 'ДЕСЯТКИ ЛЕТ', 33.15, t, bg=hexc('#7A4318'), fg=WHITE, size=80, rot=0.03)

def s11(ctx, t):  # ending 33.78-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 33.78)/2.4)), 540, 1000, t, 1)
    harbor_bg(ctx, t, top=hexc('#E39A6A'), bot=hexc('#F4D69A'))
    sun(ctx, 760, 900, 110, col=hexc('#FFD27A'))
    setc(ctx, hexc('#5E8FA8')); ctx.rectangle(-800, 1030, 2700, 140); ctx.fill()
    elevated(ctx, 860)
    setc(ctx, hexc('#8A8078')); ellipse(ctx, 540, 1380, 460, 60); ctx.fill()   # empty concrete base of the tank
    setc(ctx, hexc('#A8A098')); ellipse(ctx, 540, 1365, 430, 48); ctx.fill()
    guy(ctx, 320, 1600, 0.48, COAT1, hat='bowler', look=(1, 0), smile=0.5, la=(15, 10), ra=(15, -10))
    guy(ctx, 760, 1600, 0.48, WORKER, hat='cap', hatc=hexc('#3E4650'), flip=-1, look=(-1, 0), smile=0.5, la=(15, 10), ra=(15, -10))
    big_card(ctx, 540, 400, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 33.85, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 5.25, s1), (5.25, 9.45, s2), (9.45, 13.25, s3), (13.25, 18.05, s4), (18.05, 20.75, s5), (20.75, 25.75, s6),
          (25.75, 27.35, s7), (27.35, 29.62, s8), (29.62, 31.37, s9), (31.37, 33.78, s10), (33.78, DUR + 0.1, s11)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
