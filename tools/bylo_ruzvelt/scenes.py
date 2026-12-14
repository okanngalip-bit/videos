# ---------- «Пуля и речь»: Теодор Рузвельт, Милуоки, 1912 ----------
SUIT = hexc('#3A3F4E'); SUIT2 = hexc('#2C303C'); SHIRT = hexc('#F1ECE0')
BRICK = hexc('#B5654A'); BRICK2 = hexc('#9A4F3A'); STONE = hexc('#C9BBA2')
CAR = hexc('#2F4A3A'); CAR2 = hexc('#22382C'); BRASS = hexc('#D9A93A')
PAPER = hexc('#F6F1E4'); STEEL = hexc('#9AA3AD'); STEEL2 = hexc('#6E7782')
MOOSE = hexc('#7A5232'); MOOSE2 = hexc('#5E3F28'); ANTLER = hexc('#E6D2A8')

TR = dict(top=SUIT, sleeve=SUIT, pants=SUIT2, shoes=hexc('#1E1B1A'), collar=SHIRT, buttons=hexc('#1E1B1A'),
          hair=hexc('#5A3A26'), brow=hexc('#5A3A26'), beardc=hexc('#5A3A26'))
MAN1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'))
MAN2 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), belt=hexc('#8E3B36'), hair=hexc('#7A4A2A'), skin=SKIN2)
MAN3 = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'))
LADY1 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#8E3B36'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#3A2A1F'))
LADY2 = dict(kind='dress', top=hexc('#C79A3E'), skirt=hexc('#4C5E7A'), lady=True, hair=hexc('#A06A3A'), shoes=hexc('#2A2A2A'), skin=SKIN2)
GUNMAN = dict(top=hexc('#4A4A52'), pants=hexc('#2E2E34'), shoes=hexc('#1A1A1A'), belt=hexc('#1A1A1A'), hair=hexc('#2A2420'))
CROWD = [MAN1, LADY1, MAN2, LADY2, MAN3]

def head_c(x, y, s): return x, y - 680*s
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def hand_pos(x, y, s, side, ang, flip=1):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

def specs(ctx, x, y, s, flip=1):
    """round pince-nez over the eyes of a person drawn at feet (x,y) scale s"""
    hx, hy = head_c(x, y, s); hy += 8*s
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, hexc('#1E1B1A')); ctx.set_line_width(9)
    for ex in (-46, 46): circle(ctx, ex, 0, 44); ctx.stroke()
    ctx.move_to(-4, -6); ctx.line_to(4, -6); ctx.stroke()
    ctx.restore()

def hat(ctx, x, y, s, col=hexc('#2A2A30'), flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col); ellipse(ctx, 0, -95, 175, 30); ctx.fill()
    rrect(ctx, -115, -200, 230, 115, 36); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-115, -118, 230, 22); ctx.fill()
    ctx.restore()

def teddy(ctx, x, y, s, flip=1, hat_on=False, **kw):
    d = dict(stache=True, flip=flip); d.update(kw)
    person(ctx, x, y, s, TR, d)
    if not d.get('blink'): specs(ctx, x, y, s, flip)
    if hat_on: hat(ctx, x, y, s, flip=flip)

def folk(ctx, x, y, s, o, **kw):
    person(ctx, x, y, s, o, kw)

def car(ctx, x, y, s, t, move=0.0):
    """1912 open touring car, ground at y, centre x"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, CAR); rrect(ctx, -330, -260, 660, 150, 30); ctx.fill()
    rrect(ctx, -330, -370, 250, 130, 26); ctx.fill()                       # rear seat back
    setc(ctx, CAR2); rrect(ctx, 120, -330, 220, 90, 20); ctx.fill()         # hood
    setc(ctx, BRASS); rrect(ctx, 320, -340, 40, 110, 10); ctx.fill()        # radiator
    circle(ctx, 360, -230, 26); ctx.fill()                                  # lamp
    setc(ctx, hexc('#1E1B1A')); ctx.set_line_width(10); ctx.move_to(60, -260); ctx.line_to(20, -420); ctx.stroke()  # steering
    ellipse(ctx, 20, -420, 50, 14); ctx.fill()
    setc(ctx, CAR2); ctx.rectangle(-360, -130, 760, 26); ctx.fill()          # running board
    for wx in (-220, 230):
        wheel(ctx, wx, -80, 85, move)
        setc(ctx, hexc('#1E1B1A')); ctx.set_line_width(14); circle(ctx, wx, -80, 92); ctx.stroke()
    ctx.restore()

def hotel(ctx):
    sky(ctx, hexc('#5E6E9E'), hexc('#E8B98A'))   # evening
    setc(ctx, BRICK); ctx.rectangle(-200, 100, 1500, 1250); ctx.fill()
    setc(ctx, BRICK2)
    for r in range(0, 1250, 70): ctx.rectangle(-200, 100 + r, 1500, 6); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for row in range(3):
        for c in range(5):
            rrect(ctx, 40 + c*210, 230 + row*260, 120, 170, 14); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); rrect(ctx, 380, 300, 320, 110, 16); ctx.fill()
    ctext(ctx, 540, 375, 'ОТЕЛЬ', 66, YELLOW)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-200, 1290, 1500, 60); ctx.fill()
    setc(ctx, hexc('#9C9488')); ctx.rectangle(-800, 1350, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A8276'))
    for i in range(-8, 22): ctx.rectangle(i*140, 1350, 8, 1100); ctx.fill()
    for lx in (60, 1020):   # street lamps
        setc(ctx, hexc('#2A2A30')); ctx.rectangle(lx - 8, 900, 16, 460); ctx.fill()
        setc(ctx, hexc('#FFE7A0')); circle(ctx, lx, 890, 34); ctx.fill()

def city(ctx, t):
    sky(ctx, hexc('#8FC0DA'), hexc('#F3E3BE'))
    cols = (BRICK, STONE, hexc('#D9B98A'), BRICK2, hexc('#B8A890'))
    for i, (bx, bw, bh) in enumerate(((-120, 300, 700), (190, 260, 900), (460, 280, 620), (750, 300, 820), (1040, 260, 560))):
        setc(ctx, cols[i]); ctx.rectangle(bx, 1300 - bh, bw, bh); ctx.fill()
        setc(ctx, hexc('#F2D27A'))
        for r in range(1300 - bh + 60, 1260, 120):
            for c in range(bx + 40, bx + bw - 40, 90): ctx.rectangle(c, r, 46, 70); ctx.fill()
    # chimney smoke
    for k in range(3):
        u = ((t*0.4 + k/3) % 1)
        setc(ctx, (1, 1, 1, 0.5*(1 - u))); circle(ctx, 300 + u*60, 360 - u*300, 40 + u*50); ctx.fill()
    setc(ctx, hexc('#2A2A30')); ctx.rectangle(270, 330, 50, 80); ctx.fill()
    setc(ctx, hexc('#9C9488')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#7E776C')); ctx.rectangle(-800, 1300, 2700, 30); ctx.fill()

def hall(ctx, t, flags=True):
    setc(ctx, hexc('#6E3F2E')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#8E3B36'))   # curtains
    for cx, d in ((-60, 1), (1140, -1)):
        ctx.move_to(cx, -400); ctx.line_to(cx + d*330, -400); ctx.curve_to(cx + d*200, 300, cx + d*260, 800, cx + d*160, 1100); ctx.line_to(cx, 1100); ctx.close_path(); ctx.fill()
    if flags:   # US-style bunting
        for i in range(6):
            bx = 90 + i*180
            for j, c in enumerate((RED, WHITE, hexc('#2F4A9E'))):
                setc(ctx, c); ctx.move_to(bx - 90, 120 + j*26); ctx.curve_to(bx - 40, 230 + j*20, bx + 40, 230 + j*20, bx + 90, 120 + j*26)
                ctx.line_to(bx + 90, 146 + j*26); ctx.curve_to(bx + 40, 256 + j*20, bx - 40, 256 + j*20, bx - 90, 146 + j*26); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#4A2A18')); ctx.rectangle(-800, 1250, 2700, 30); ctx.fill()

def lectern(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#7A4F2A')); ctx.move_to(-150, 0); ctx.line_to(150, 0); ctx.line_to(120, -330); ctx.line_to(-120, -330); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9A6A3A')); rrect(ctx, -190, -380, 380, 70, 14); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, -180, 50); ctx.fill()
    ctx.restore()

def speech(ctx, x, y, s, rot=0.0, holes=0.0, pages=6):
    """folded speech manuscript, centre (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for i in range(pages, 0, -1):
        setc(ctx, hexc('#E6DECB') if i % 2 else PAPER); rrect(ctx, -170 + i*5, -230 + i*5, 340, 460, 14); ctx.fill()
    setc(ctx, PAPER); rrect(ctx, -170, -230, 340, 460, 14); ctx.fill()
    setc(ctx, hexc('#B8AE98'))
    for r in range(-180, 200, 46): rrect(ctx, -130, r, 260 - (r % 3)*20, 14, 7); ctx.fill()
    if holes > 0:
        for hx, hy in ((-30, -40), (40, 20)):
            setc(ctx, hexc('#2A1E16')); circle(ctx, hx, hy, 22*holes); ctx.fill()
            setc(ctx, hexc('#7A5A3A')); ctx.set_line_width(6); circle(ctx, hx, hy, 28*holes); ctx.stroke()
    ctx.restore()

def glasses_case(ctx, x, y, s, rot=0.0, dent=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, STEEL2); rrect(ctx, -200, -70, 400, 140, 70); ctx.fill()
    setc(ctx, STEEL); rrect(ctx, -190, -64, 380, 110, 60); ctx.fill()
    setc(ctx, (1, 1, 1, 0.55)); rrect(ctx, -150, -50, 220, 22, 11); ctx.fill()
    if dent > 0:
        setc(ctx, STEEL2); circle(ctx, 40, 0, 30*dent); ctx.fill()
    ctx.restore()

def bullet(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#C8902E')); rrect(ctx, -40, -18, 50, 36, 6); ctx.fill()
    setc(ctx, hexc('#8C8C94')); ctx.move_to(10, -18); ctx.curve_to(60, -18, 70, 0, 70, 0); ctx.curve_to(70, 0, 60, 18, 10, 18); ctx.close_path(); ctx.fill()
    ctx.restore()

def pistol(ctx, x, y, s, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    setc(ctx, hexc('#2A2A30')); rrect(ctx, -20, -30, 170, 44, 10); ctx.fill()
    rrect(ctx, -30, -20, 50, 110, 14); ctx.fill()
    ctx.restore()

def moose(ctx, x, y, s, t, mouth=0.0):
    """big friendly moose head, centre (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ANTLER)
    for d in (-1, 1):
        ctx.save(); ctx.scale(d, 1)
        ctx.move_to(90, -150); ctx.curve_to(200, -200, 300, -260, 380, -330); ctx.line_to(400, -250); ctx.line_to(450, -300)
        ctx.line_to(440, -200); ctx.line_to(500, -220); ctx.curve_to(430, -120, 300, -100, 120, -100); ctx.close_path(); ctx.fill()
        ctx.move_to(250, -230); ctx.line_to(260, -340); ctx.line_to(300, -250); ctx.close_path(); ctx.fill()
        ctx.restore()
    setc(ctx, MOOSE2)
    for d in (-1, 1):
        ctx.save(); ctx.translate(d*150, -60); ctx.rotate(d*0.5); ellipse(ctx, 0, 0, 70, 34); ctx.fill(); ctx.restore()
    setc(ctx, MOOSE); ellipse(ctx, 0, -40, 150, 150); ctx.fill()
    rrect(ctx, -110, -20, 220, 300, 100); ctx.fill()
    setc(ctx, MOOSE2); ellipse(ctx, 0, 230, 130, 90); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ellipse(ctx, -45, 220, 18, 26); ctx.fill(); ellipse(ctx, 45, 220, 18, 26); ctx.fill()
    ellipse(ctx, 0, 290, 40, 6 + 26*mouth); ctx.fill()
    for ex in (-60, 60):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -50, 34, 38); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + 6*math.sin(t*1.3), -46, 10); ctx.fill()
    setc(ctx, MOOSE2); ctx.move_to(-40, 310); ctx.curve_to(-30, 400, 30, 400, 40, 310); ctx.close_path(); ctx.fill()  # bell
    ctx.restore()

def clock(ctx, x, y, r, t, spin):
    setc(ctx, hexc('#5A3420')); circle(ctx, x, y, r + 26); ctx.fill()
    setc(ctx, PAPER); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, INK)
    for i in range(12):
        a = i*math.pi/6; ctx.save(); ctx.translate(x + math.sin(a)*r*0.82, y - math.cos(a)*r*0.82); ctx.rotate(a); ctx.rectangle(-6, -18, 12, 36); ctx.fill(); ctx.restore()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ln, w, a in ((r*0.75, 12, spin*2*math.pi*12), (r*0.5, 20, spin*2*math.pi)):
        ctx.set_line_width(w); ctx.move_to(x, y); ctx.line_to(x + math.sin(a)*ln, y - math.cos(a)*ln); ctx.stroke()
    setc(ctx, RED); circle(ctx, x, y, 18); ctx.fill()

def burst(ctx, x, y, r, k, col=YELLOW, n=12):
    if k <= 0: return
    setc(ctx, col); ctx.new_path()
    for i in range(2*n):
        a = i*math.pi/n; rr = r*k*(1 if i % 2 == 0 else 0.5)
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def confetti(ctx, t, t0):
    rng_ = np.random.default_rng(3)
    cols = (YELLOW, RED, GREEN, hexc('#2F4A9E'), WHITE)
    for i in range(60):
        x0 = rng_.uniform(-50, 1130); sp = rng_.uniform(220, 420); ph = rng_.uniform(0, 6)
        y = -100 + ((t - t0)*sp + rng_.uniform(0, 1900)) % 2000
        setc(ctx, cols[i % 5]); ctx.save(); ctx.translate(x0 + math.sin(t*2 + ph)*30, y); ctx.rotate(t*3 + ph); ctx.rectangle(-12, -7, 24, 14); ctx.fill(); ctx.restore()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-6.1: shot, and still went on stage?
    cam(ctx, lerp(1.02, 1.12, smooth(t/6.1)), 540, 1000, t, 1 + 6*bump(t, 2.5, 0.4))
    rays(ctx, t, base=hexc('#2F4A6B'))
    teddy(ctx, 540, 1420, 0.72, look=(0, -0.2), mouth=mtalk(t, 4.4, 6.1), brow=0.6 if t > 2.5 else 0.2,
          la=(150, 40) if t > 4.06 else (20, 10), ra=(25, -10))
    lectern(ctx, 540, 1500, 1.1)
    if t > 2.5:   # little bullet hole badge
        burst(ctx, 640, 1080, 70, back_out((t - 2.5)/0.3), col=YELLOW)
        bullet(ctx, 600, 1080, 0.9*back_out((t - 2.5)/0.3))
    big_card(ctx, 540, 330, 'В НЕГО ВЫСТРЕЛИЛИ...', 2.45, t, bg=WHITE, fg=INK, size=64, rot=-0.03)
    big_card(ctx, 540, 540, 'А ОН НА СЦЕНУ?!', 4.06, t, bg=YELLOW, fg=INK, size=80, rot=0.03)

def s2(ctx, t):  # Milwaukee 1912 6.1-8.5
    cam(ctx, lerp(1.0, 1.08, smooth((t - 6.1)/2.4)), 540, 1000, t, 1)
    city(ctx, t)
    for i, (x, o) in enumerate(((150, MAN1), (380, LADY1), (700, MAN2), (930, LADY2))):
        folk(ctx, x + math.sin(t*1.5 + i)*20, 1760, 0.38, o, look=(1 if i % 2 else -1, 0), run=t*4 + i, flip=1 if i % 2 else -1)
    tag_card(ctx, 70, 260, 620, 'МИЛУОКИ, США', '1912 год', hexc('#2F4A9E'), 6.3, t, col2=RED, icon='М')

def s3(ctx, t):  # Roosevelt gets into the car by the hotel 8.5-11.1
    cam(ctx, lerp(1.0, 1.07, smooth((t - 8.5)/2.6)), 540, 1050, t, 1)
    hotel(ctx)
    car(ctx, 600, 1560, 0.95, t)
    teddy(ctx, 470, 1380, 0.5, hat_on=True, look=(-0.6, -0.2), smile=0.7, la=(170, 20) , ra=(20, -10))
    for i, (x, o) in enumerate(((90, MAN3), (1000, LADY1))):
        folk(ctx, x, 1800, 0.42, o, look=(1 if x < 500 else -1, -0.3), smile=0.6, la=(160, 30))
    tag_card(ctx, 40, 470, 720, 'ТЕОДОР РУЗВЕЛЬТ', 'бывший президент', hexc('#8E3B36'), 8.76, t, col2=hexc('#2F4A6B'), icon='Т')

def s4(ctx, t):  # suddenly from the crowd - a shot! 11.1-13.0
    hit = 12.34
    cam(ctx, lerp(1.0, 1.1, smooth((t - 11.1)/1.9)), 540, 1050, t, 1 + 16*bump(t, hit, 0.6))
    hotel(ctx)
    shot = t >= hit
    for i, (x, o) in enumerate(((120, MAN1), (330, LADY2), (760, MAN2), (980, LADY1))):
        folk(ctx, x, 1820, 0.44, o, look=(1 if x < 540 else -1, 0), mouth=0.7 if shot else 0.05, brow=0.9 if shot else 0.2,
             sweat=shot, la=(160, 40) if shot else (15, 10), ra=(160, 40) if shot else (15, -10))
    # the gunman in the middle of the crowd
    gx, gy, gs = 545, 1720, 0.5
    ra = (95, 0)
    folk(ctx, gx, gy, gs, GUNMAN, look=(1, 0), brow=0.9, ra=ra, flip=-1)
    hx, hy = hand_pos(gx, gy, gs, 1, ra, -1)
    pistol(ctx, hx, hy - 10, 0.55, flip=-1)
    if shot:
        k = 1 - clamp((t - hit)/0.35)
        burst(ctx, hx - 120, hy - 20, 140, k, col=hexc('#FFE7A0'))
    big_card(ctx, 540, 520, 'БАХ!', hit, t, bg=RED, fg=WHITE, size=120, rot=-0.05)

def s5(ctx, t):  # the bullet hit him right in the chest 13.0-14.6
    hit = 13.12
    cam(ctx, lerp(1.06, 1.16, smooth((t - 13.0)/1.6)), 540, 1050, t, 1 + 10*bump(t, hit, 0.5))
    rays(ctx, t, base=hexc('#6E2A26'), col=(0.96, 0.55, 0.3))
    teddy(ctx, 540, 1620, 0.78, hat_on=True, look=(0, -0.1), mouth=0.6, brow=0.9, sweat=True, ra=(10, -150) if t > 13.7 else (20, -10), la=(25, 10))
    # bullet flying into chest
    u = clamp((t - hit)/0.4)
    bx = lerp(1150, 600, u)
    if u < 1: bullet(ctx, bx, 1250, 1.4, rot=math.pi)
    elif t < 13.7: burst(ctx, 600, 1250, 80, back_out((t - hit - 0.4)/0.3), col=YELLOW)
    big_card(ctx, 540, 360, 'ПРЯМО В ГРУДЬ', 13.9, t, bg=RED, fg=WHITE, size=80, rot=0.03)

def s6(ctx, t):  # what saved him? speech of 50 pages + steel glasses case 14.6-19.2
    cam(ctx, lerp(1.0, 1.06, smooth((t - 14.6)/4.6)), 540, 1000, t, 1 + 6*bump(t, 18.2, 0.4))
    sky(ctx, hexc('#3A3F4E'), hexc('#2C303C'))
    # inside of the jacket: lining + pocket
    setc(ctx, hexc('#7A2E2A')); rrect(ctx, 120, 500, 840, 1000, 60); ctx.fill()
    setc(ctx, hexc('#6A2622'))
    for i in range(8): ctx.rectangle(120, 520 + i*120, 840, 10); ctx.fill()
    if t < 15.8:
        ctext(ctx, 540, 1080, '?', 300, YELLOW)
    ks = back_out((t - 15.8)/0.35) if t > 15.8 else 0
    if ks > 0: speech(ctx, 400, 960, 0.95*ks, rot=-0.06, holes=1.0 if t > 18.2 else 0)
    kc = back_out((t - 17.16)/0.35) if t > 17.16 else 0
    if kc > 0: glasses_case(ctx, 690, 1180, 1.0*kc, rot=0.12, dent=1.0 if t > 18.2 else 0)
    # pocket front
    setc(ctx, SUIT); rrect(ctx, 160, 1180, 760, 320, 40); ctx.fill()
    setc(ctx, SUIT2); ctx.rectangle(160, 1180, 760, 24); ctx.fill()
    if t > 18.2:
        bullet(ctx, 770, 1150, 1.3*back_out((t - 18.2)/0.3), rot=math.pi*0.85)
        burst(ctx, 760, 1150, 90, 1 - clamp((t - 18.2)/0.3), col=WHITE)
    big_card(ctx, 540, 280, 'ЧТО ЕГО СПАСЛО?', 14.7, t, bg=WHITE, fg=INK, size=70, rot=-0.03)
    big_card(ctx, 330, 470, '50 СТРАНИЦ', 16.08, t, bg=YELLOW, fg=INK, size=64, rot=-0.05)
    big_card(ctx, 760, 620, 'ФУТЛЯР', 17.5, t, bg=STEEL, fg=INK, size=64, rot=0.05)

def s7(ctx, t):  # coughed into palm - no blood, lungs fine 19.2-23.0
    cam(ctx, lerp(1.04, 1.12, smooth((t - 19.2)/3.8)), 540, 1050, t, 1)
    hotel(ctx)
    cough = 19.86 <= t < 20.9
    shake = math.sin(t*40)*6 if cough else 0
    ctx.save(); ctx.translate(shake, 0)
    teddy(ctx, 540, 1720, 0.8, hat_on=True, look=(0.3, 0.6) if t > 20.9 else (0, 0), lid=0.6 if cough else 0,
          mouth=0.7 if cough else 0.05, brow=0.6 if t < 20.9 else 0.1, smile=0.8 if t > 22.2 else 0,
          ra=(110, -215) if 19.6 < t < 21.0 else ((20, -10) if t < 22.4 else (165, 20)), la=(20, 10))
    ctx.restore()
    if t > 20.98:
        k = back_out((t - 20.98)/0.35)
        setc(ctx, GREEN); circle(ctx, 880, 1000, 110*k); ctx.fill()
        setc(ctx, WHITE); ctx.set_line_width(26*k); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(880 - 50*k, 1000); ctx.line_to(880 - 10*k, 1000 + 40*k); ctx.line_to(880 + 55*k, 1000 - 50*k); ctx.stroke()
    big_card(ctx, 540, 330, 'КРОВИ НЕТ', 20.98, t, bg=WHITE, fg=INK, size=80, rot=-0.03)
    big_card(ctx, 540, 540, 'ЛЁГКИЕ ЦЕЛЫ', 22.2, t, bg=GREEN, fg=WHITE, size=72, rot=0.03)

def s8(ctx, t):  # and he went to speak! 23.0-24.4
    cam(ctx, lerp(1.0, 1.06, smooth((t - 23.0)/1.4)), 540, 1050, t, 1 + 5*bump(t, 23.74, 0.4))
    city(ctx, t)
    u = smooth((t - 23.0)/1.4)
    cx = lerp(80, 900, u)
    teddy(ctx, cx - 140, 1250, 0.42, hat_on=True, look=(1, -0.3), smile=0.9, ra=(170, 10), la=(20, 10))
    car(ctx, cx, 1500, 0.9, t, move=t*12)
    for k in range(4):   # dust puffs
        setc(ctx, (1, 1, 1, 0.5)); circle(ctx, cx - 380 - k*70, 1460 - k*10, 30 + k*12); ctx.fill()
    big_card(ctx, 540, 420, 'ВЫСТУПАТЬ!', 23.74, t, bg=YELLOW, fg=INK, size=90, rot=-0.04)

def s9(ctx, t):  # his party was nicknamed the "Bull Moose" party 24.4-26.6
    cam(ctx, lerp(1.0, 1.08, smooth((t - 24.4)/2.2)), 540, 1000, t, 1 + 6*bump(t, 25.5, 0.4))
    rays(ctx, t, base=hexc('#2F6B4F'), col=(0.96, 0.85, 0.5))
    moose(ctx, 540, 900, 1.15*back_out((t - 24.5)/0.45), t, mouth=0.4 if t > 25.5 else 0)
    big_card(ctx, 540, 1300, '«ПАРТИЯ ЛОСЯ»', 25.5, t, bg=WHITE, fg=hexc('#2F6B4F'), size=80, rot=-0.03)

def s10(ctx, t):  # tells the hall: it takes more than that to kill a bull moose 26.6-29.5
    cam(ctx, lerp(1.0, 1.08, smooth((t - 26.6)/2.9)), 540, 1050, t, 1 + 6*bump(t, 29.06, 0.4))
    hall(ctx, t)
    up = t > 27.6
    teddy(ctx, 540, 1250, 0.7, look=(0, -0.1), mouth=mtalk(t, 27.7, 29.3), brow=0.8,
          ra=(175, 10) if up else (25, -10), la=(25, 10))
    if up:
        hx, hy = hand_pos(540, 1250, 0.7, 1, (175, 10))
        speech(ctx, hx + 20, hy - 150, 0.6, rot=0.08, holes=1.0)
    lectern(ctx, 540, 1350, 1.0)
    for i, x in enumerate((60, 260, 820, 1020)):   # audience backs/heads
        setc(ctx, CROWD[i % 5]['top']); rrect(ctx, x - 110, 1560, 220, 400, 60); ctx.fill()
        setc(ctx, hexc('#1E1B1A') if i % 2 else hexc('#5A3420')); circle(ctx, x, 1520, 95); ctx.fill()
    big_card(ctx, 540, 330, 'ЭТОГО МАЛО!', 29.06, t, bg=RED, fg=WHITE, size=86, rot=0.03)

def s11(ctx, t):  # spoke for almost an hour and a half 29.5-31.2
    cam(ctx, lerp(1.0, 1.06, smooth((t - 29.5)/1.7)), 540, 1000, t, 1)
    hall(ctx, t, flags=False)
    clock(ctx, 540, 900, 300, t, smooth((t - 29.6)/1.5)*1.5)
    big_card(ctx, 540, 1320, 'ПОЧТИ 1,5 ЧАСА', 30.4, t, bg=YELLOW, fg=INK, size=78, rot=-0.03)

def s12(ctx, t):  # the bullet stayed in him for the rest of his life 31.2-33.3
    cam(ctx, lerp(1.0, 1.07, smooth((t - 31.2)/2.1)), 540, 1000, t, 1)
    setc(ctx, hexc('#14243A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#1E3552')); rrect(ctx, 140, 420, 800, 1040, 40); ctx.fill()
    # x-ray silhouette
    setc(ctx, (0.75, 0.88, 1.0, 0.35)); circle(ctx, 540, 600, 130); ctx.fill()
    rrect(ctx, 300, 760, 480, 680, 140); ctx.fill()
    setc(ctx, (0.9, 0.96, 1.0, 0.9)); ctx.rectangle(528, 780, 24, 620); ctx.fill()
    ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6):
        y = 860 + i*80
        for d in (-1, 1):
            ctx.move_to(540 + d*20, y); ctx.curve_to(540 + d*160, y - 40, 540 + d*230, y + 10, 540 + d*210, y + 60); ctx.stroke()
    pulse = 1 + 0.12*math.sin(t*8)
    bullet(ctx, 650, 1110, 1.1*pulse, rot=math.pi*0.85)
    setc(ctx, YELLOW); ctx.set_line_width(10); circle(ctx, 660, 1110, 90*pulse); ctx.stroke()
    big_card(ctx, 540, 260, 'ПУЛЯ ОСТАЛАСЬ', 31.94, t, bg=YELLOW, fg=INK, size=74, rot=-0.03)

def s13(ctx, t):  # ending 33.3-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 33.3)/2.7)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.96, 0.75, 0.24))
    confetti(ctx, t, 33.3)
    moose(ctx, 830, 1010, 0.55, t, mouth=0.3)
    teddy(ctx, 400, 1700, 0.72, hat_on=True, look=(0.5, -0.3), smile=1.0, ra=(170, 10), la=(25, 10))
    big_card(ctx, 540, 420, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 33.48, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 6.1, s1), (6.1, 8.5, s2), (8.5, 11.1, s3), (11.1, 13.0, s4), (13.0, 14.6, s5), (14.6, 19.2, s6),
          (19.2, 23.0, s7), (23.0, 24.4, s8), (24.4, 26.6, s9), (26.6, 29.5, s10), (29.5, 31.2, s11), (31.2, 33.3, s12),
          (33.3, DUR + 0.1, s13)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
