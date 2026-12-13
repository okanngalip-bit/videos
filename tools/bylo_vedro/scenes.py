# ---------- «Похищенное ведро»: Модена против Болоньи (Дзапполино, 1325) ----------
BRICK = hexc('#B5654A'); BRICK2 = hexc('#9A4F3A'); BRICKL = hexc('#C8785A')
OAK = hexc('#9A6A3A'); OAK2 = hexc('#7A4F2A'); IRON = hexc('#3A3A40')
MBLUE = hexc('#2F5A9E'); MYEL = hexc('#F2C230'); BRED = hexc('#C8322B'); BWHITE = hexc('#F4F0E6')
STONE = hexc('#A9A196'); STONE2 = hexc('#8C8479'); GRASS = hexc('#8FA86A'); GRASS2 = hexc('#7A9658')
CYP = hexc('#3E5E3A'); MARBLE = hexc('#ECE6DC'); MARBLE2 = hexc('#D6CEC2')

MOD1 = dict(top=MBLUE, pants=MYEL, shoes=hexc('#3A2A1F'), belt=MYEL)
MOD2 = dict(top=MYEL, pants=MBLUE, shoes=hexc('#3A2A1F'), belt=MBLUE, skin=SKIN2)
MOD3 = dict(top=MBLUE, pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=MYEL, hair=hexc('#7A4A2A'), beardc=hexc('#7A4A2A'))
BOL1 = dict(top=BWHITE, pants=BRED, shoes=hexc('#3A2A1F'), belt=BRED)
BOL2 = dict(top=BRED, pants=BWHITE, shoes=hexc('#3A2A1F'), belt=hexc('#3A2A1F'), skin=SKIN2)
ENVOY = dict(kind='robe', top=BRED, shoes=hexc('#2A1E16'), trim=BWHITE, hair=hexc('#3A2A20'), brow=hexc('#3A2A20'), hatc=hexc('#7A1E1A'))
POET = dict(kind='robe', top=hexc('#2F4A6B'), shoes=hexc('#151515'), trim=GOLD, collar=hexc('#F1ECE0'), hair=hexc('#3A2A20'), brow=hexc('#3A2A20'), beardc=hexc('#3A2A20'), hatc=hexc('#1A1A1F'))

def head_c(x, y, s): return x, y - 680*s
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def hand_pos(x, y, s, side, ang, flip=1):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

def kettle(ctx, x, y, s, col=hexc('#B8BEC4')):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.new_path(); ctx.arc(0, -40, 132, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9AA0A8')); ellipse(ctx, 0, -40, 200, 30); ctx.fill()
    ctx.restore()

def soldier(ctx, x, y, s, o, spear=True, flip=1, **kw):
    d = dict(flip=flip); d.update(kw)
    if spear:
        hx, hy = hand_pos(x, y, s, 1, d.get('ra', (15, -10)), flip)
        setc(ctx, hexc('#6B4A2A')); ctx.set_line_width(14*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(hx, hy + 160*s); ctx.line_to(hx, hy - 520*s); ctx.stroke()
        setc(ctx, hexc('#C9CED4')); ctx.move_to(hx - 22*s, hy - 510*s); ctx.line_to(hx, hy - 610*s); ctx.line_to(hx + 22*s, hy - 510*s); ctx.close_path(); ctx.fill()
    person(ctx, x, y, s, o, d)
    kettle(ctx, x, y, s)

def flag(ctx, x, y, s, kind, t, ph=0.0):
    """pole foot at (x,y); kind 'mod' (yellow/blue) or 'bol' (white, red cross)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-8, -700, 16, 700); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, -705, 16); ctx.fill()
    def wave(u, v):
        return 10 + u*260, -680 + v*180 + math.sin(t*5 + ph - u*4)*18*u
    def quad(u0, u1, v0, v1, col):
        setc(ctx, col); ctx.new_path(); n = 8
        for i in range(n + 1): ctx.line_to(*wave(lerp(u0, u1, i/n), v0))
        for i in range(n + 1): ctx.line_to(*wave(lerp(u1, u0, i/n), v1))
        ctx.close_path(); ctx.fill()
    if kind == 'mod':
        quad(0, 1, 0, 0.5, MYEL); quad(0, 1, 0.5, 1, MBLUE)
    else:
        quad(0, 1, 0, 1, BWHITE); quad(0.4, 0.6, 0, 1, BRED); quad(0, 1, 0.4, 0.6, BRED)
    ctx.restore()

def bucket(ctx, x, y, s, glint=0.0, rot=0.0):
    """oak bucket, bottom centre at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 0, 6, 120, 16); ctx.fill()
    setc(ctx, IRON); ctx.set_line_width(12); ctx.new_path(); ctx.arc(0, -230, 118, math.pi*1.05, math.pi*1.95); ctx.stroke()
    setc(ctx, OAK); ctx.move_to(-115, -230); ctx.line_to(115, -230); ctx.line_to(92, 0); ctx.line_to(-92, 0); ctx.close_path(); ctx.fill()
    setc(ctx, OAK2)
    for k in range(-3, 4):
        ctx.move_to(k*32 - 3, -230); ctx.line_to(k*26 - 3, 0); ctx.line_to(k*26 + 3, 0); ctx.line_to(k*32 + 3, -230); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A2E1A')); ellipse(ctx, 0, -230, 115, 22); ctx.fill()
    setc(ctx, IRON)
    for (yy, ww) in ((-195, 112), (-40, 96)):
        ctx.move_to(-ww, yy - 12); ctx.line_to(ww, yy - 12); ctx.line_to(ww - 2, yy + 12); ctx.line_to(-ww + 2, yy + 12); ctx.close_path(); ctx.fill()
    circle(ctx, -116, -228, 12); ctx.fill(); circle(ctx, 116, -228, 12); ctx.fill()
    if glint > 0:
        setc(ctx, (1, 1, 1, glint)); gx, gy = 70, -170
        ctx.move_to(gx, gy - 40); ctx.line_to(gx + 9, gy - 9); ctx.line_to(gx + 40, gy); ctx.line_to(gx + 9, gy + 9)
        ctx.line_to(gx, gy + 40); ctx.line_to(gx - 9, gy + 9); ctx.line_to(gx - 40, gy); ctx.line_to(gx - 9, gy - 9); ctx.close_path(); ctx.fill()
    ctx.restore()

def well(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-190, -560, 26, 440); ctx.fill(); ctx.rectangle(164, -560, 26, 440); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.move_to(-240, -540); ctx.line_to(0, -680); ctx.line_to(240, -540); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6B4A2A')); ctx.rectangle(-190, -470, 380, 22); ctx.fill()
    setc(ctx, hexc('#C9B79A')); ctx.set_line_width(5); ctx.move_to(0, -460); ctx.line_to(0, -260); ctx.stroke()
    setc(ctx, STONE); ctx.rectangle(-210, -230, 420, 230); ctx.fill()
    setc(ctx, STONE2)
    for r in range(3):
        for i in range(5):
            rrect(ctx, -200 + i*84 + (r % 2)*40 - (20 if r % 2 else 0), -220 + r*74, 70, 56, 10); ctx.fill()
    setc(ctx, hexc('#C9C1B4')); ellipse(ctx, 0, -230, 220, 38); ctx.fill()
    setc(ctx, hexc('#2A2420')); ellipse(ctx, 0, -230, 170, 24); ctx.fill()
    ctx.restore()

def bubble(ctx, x, y, w, h, txt, size, t_in, t, tail=(-1, 1), bg=hexc('#FAF7F0'), fg=INK):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 40); ctx.fill()
    setc(ctx, bg); rrect(ctx, -w/2, -h/2, w, h, 40); ctx.fill()
    tx, ty = tail
    ctx.move_to(tx*w*0.15 - 30, h/2 - 2); ctx.line_to(tx*w*0.3, h/2 + 70*ty); ctx.line_to(tx*w*0.15 + 30, h/2 - 2); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, fg)
    ctx.restore()

def steed(ctx, x, y, s, t, flip=1, walk=0.0, cloth=None, look=(0, 0)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    c = hexc('#A0623A'); d = hexc('#6E3E22'); mane = hexc('#2A1E16')
    for i, lx in enumerate((-150, -105, 105, 150)):
        sw = math.sin(t*12 + i*1.6)*40*walk
        setc(ctx, d if i % 2 else c); rrect(ctx, lx - 20 + sw*0.4, -240, 40, 240, 16); ctx.fill()
        setc(ctx, hexc('#2A1E16')); rrect(ctx, lx - 24 + sw, -26, 48, 28, 8); ctx.fill()
    setc(ctx, mane); ctx.move_to(-195, -320); ctx.curve_to(-270, -290, -290, -220, -300, -200 + math.sin(t*8)*14)
    ctx.line_to(-262, -190); ctx.curve_to(-238, -240, -228, -280, -190, -285); ctx.close_path(); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -300, 210, 105); ctx.fill()
    if cloth:
        ctx.save(); ellipse(ctx, 0, -300, 210, 105); ctx.clip()
        setc(ctx, cloth[0]); ctx.rectangle(-140, -420, 220, 200); ctx.fill()
        setc(ctx, cloth[1]); ctx.rectangle(-140, -260, 220, 40); ctx.fill()
        ctx.restore()
    setc(ctx, c); ctx.move_to(120, -350); ctx.line_to(205, -500); ctx.line_to(275, -470); ctx.line_to(205, -255); ctx.close_path(); ctx.fill()
    setc(ctx, mane); ctx.move_to(118, -360); ctx.line_to(190, -505); ctx.line_to(222, -495); ctx.line_to(155, -340); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(240, -495); ctx.rotate(0.45)
    setc(ctx, c); rrect(ctx, -50, -55, 190, 95, 42); ctx.fill()
    setc(ctx, d); ellipse(ctx, 118, 4, 36, 38); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ellipse(ctx, 128, -6, 7, 10); ctx.fill()
    setc(ctx, c); ctx.move_to(-30, -50); ctx.line_to(-20, -110); ctx.line_to(10, -52); ctx.close_path(); ctx.fill()
    setc(ctx, mane); ctx.move_to(-45, -50); ctx.curve_to(-10, -95, 40, -80, 50, -50); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 25, -14, 28, 30); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 25 + look[0]*9, -14 + look[1]*9, 8); ctx.fill()
    ctx.restore()
    ctx.restore()

def rider(ctx, x, y, s, t, o, flip=1):
    """horse + jockey torso; horse feet at (x,y)"""
    bob = abs(math.sin(t*12))*14*s
    steed(ctx, x, y - bob, s, t, flip=flip, walk=1.0, cloth=(o['top'], o.get('belt', GOLD)))
    back = y - bob - 390*s
    ctx.save(); ctx.rectangle(x - 400*s, back - 900*s, 800*s, 900*s + 30*s); ctx.clip()
    ps = s*0.62
    person(ctx, x - 20*s*flip, back + 300*ps, ps, o, dict(flip=flip, look=(flip, 0), la=(70, 60), ra=(70, 60), smile=0.7, brow=0.4))
    ctx.restore()
    kettle(ctx, x - 20*s*flip, back + 300*ps, ps)

def hills_bg(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F3E3BE')):
    sky(ctx, top, bot)
    setc(ctx, hexc('#A9BC84')); ctx.move_to(-800, 1050); ctx.curve_to(0, 820, 500, 900, 1900, 980); ctx.line_to(1900, 1500); ctx.line_to(-800, 1500); ctx.close_path(); ctx.fill()
    setc(ctx, GRASS); ctx.move_to(-800, 1250); ctx.curve_to(200, 1100, 700, 1160, 1900, 1200); ctx.line_to(1900, 2600); ctx.line_to(-800, 2600); ctx.close_path(); ctx.fill()
    for (cx, by, h) in ((40, 1180, 300), (130, 1170, 240), (960, 1150, 280), (1060, 1160, 220)):
        setc(ctx, CYP); ellipse(ctx, cx, by - h/2, h*0.14, h/2); ctx.fill()
    setc(ctx, GRASS2)
    for i in range(30):
        gx = (i*173) % 1300 - 100; gy = 1300 + (i*97) % 600
        ctx.move_to(gx, gy); ctx.line_to(gx + 10, gy - 34); ctx.line_to(gx + 20, gy); ctx.close_path(); ctx.fill()

def town_sil(ctx, x, base, s, col, roof, kind, t):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.rectangle(-260, -180, 520, 180); ctx.fill()
    for i in range(-5, 6): ctx.rectangle(i*48 - 16, -210, 30, 34); ctx.fill()
    ctx.rectangle(-60, -560, 120, 400); ctx.fill(); ctx.rectangle(120, -380, 90, 220); ctx.fill(); ctx.rectangle(-200, -330, 90, 170); ctx.fill()
    setc(ctx, roof); ctx.move_to(-80, -560); ctx.line_to(0, -680); ctx.line_to(80, -560); ctx.close_path(); ctx.fill()
    ctx.move_to(110, -380); ctx.line_to(165, -450); ctx.line_to(220, -380); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.new_path(); ctx.move_to(-50, 0); ctx.line_to(-50, -80); ctx.arc(0, -80, 50, math.pi, 2*math.pi); ctx.line_to(50, 0); ctx.close_path(); ctx.fill()
    ctx.restore()
    flag(ctx, x, base - 680*s, s*0.6, kind, t)

def wall_bg(ctx, t, gate_open=1.0, heads=None, top=hexc('#8FC0DA'), bot=hexc('#F3E3BE')):
    """big brick city wall of Bologna with a gate; wall top at y=760"""
    sky(ctx, top, bot)
    setc(ctx, BRICK2); ctx.rectangle(-800, 380, 2700, 400); ctx.fill()         # towers behind
    for tx in (60, 1020):
        setc(ctx, BRICK2); ctx.rectangle(tx - 110, 240, 220, 600); ctx.fill()
        for i in range(4): ctx.rectangle(tx - 110 + i*62, 200, 36, 44); ctx.fill()
    if heads: heads()
    setc(ctx, BRICK); ctx.rectangle(-800, 760, 2700, 900); ctx.fill()
    for i in range(-8, 24): ctx.rectangle(i*96 - 10, 700, 56, 64); ctx.fill()
    setc(ctx, BRICKL)
    for r in range(11):
        for i in range(-8, 22):
            ctx.rectangle(i*96 + (r % 2)*48 + 6, 790 + r*72, 80, 8); ctx.fill()
    # gate
    setc(ctx, hexc('#2A1E16')); ctx.new_path(); ctx.move_to(380, 1460); ctx.line_to(380, 1120); ctx.arc(540, 1120, 160, math.pi, 2*math.pi); ctx.line_to(700, 1460); ctx.close_path(); ctx.fill()
    if gate_open < 1:
        ctx.save(); ctx.new_path(); ctx.move_to(380, 1460); ctx.line_to(380, 1120); ctx.arc(540, 1120, 160, math.pi, 2*math.pi); ctx.line_to(700, 1460); ctx.close_path(); ctx.clip()
        gy = lerp(1460, 940, gate_open)
        setc(ctx, hexc('#4A4A52')); ctx.set_line_width(14)
        for i in range(7): ctx.move_to(390 + i*50, 900); ctx.line_to(390 + i*50, gy); ctx.stroke()
        for j in range(12):
            yy = gy - j*60
            if yy > 940: ctx.move_to(370, yy); ctx.line_to(710, yy); ctx.stroke()
        ctx.restore()
    setc(ctx, hexc('#C9AE84')); ctx.rectangle(-800, 1460, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#B79A72'))
    for i in range(20):
        gx = (i*157) % 1300 - 100; gy = 1490 + (i*83) % 400
        ellipse(ctx, gx, gy, 30, 9); ctx.fill()

def wall_heads(ctx, t, xs, angry=True):
    def f():
        for i, x in enumerate(xs):
            o = BOL1 if i % 2 else BOL2
            shake = math.sin(t*14 + i)*8 if angry else 0
            person(ctx, x + shake, 760 + 340*0.42, 0.42, o, dict(look=(0, 0.6), brow=0.9, mouth=0.5 + 0.3*abs(math.sin(t*9 + i)), la=(150, 30), ra=(150, 30), sweat=False))
    return f

def tower_ghirlandina(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, MARBLE); ctx.rectangle(-110, -1250, 220, 1250); ctx.fill()
    setc(ctx, MARBLE2)
    for yy in (-1000, -760, -520, -280): ctx.rectangle(-120, yy, 240, 18); ctx.fill()
    setc(ctx, hexc('#6E6458'))
    for yy in (-930, -690, -450):
        for dx in (-50, 50):
            ctx.new_path(); ctx.move_to(dx - 22, yy + 120); ctx.line_to(dx - 22, yy + 30); ctx.arc(dx, yy + 30, 22, math.pi, 2*math.pi); ctx.line_to(dx + 22, yy + 120); ctx.close_path(); ctx.fill()
    setc(ctx, MARBLE); ctx.rectangle(-85, -1450, 170, 200); ctx.fill()
    setc(ctx, hexc('#6E6458'))
    for dx in (-40, 40):
        ctx.new_path(); ctx.move_to(dx - 18, -1280); ctx.line_to(dx - 18, -1380); ctx.arc(dx, -1380, 18, math.pi, 2*math.pi); ctx.line_to(dx + 18, -1280); ctx.close_path(); ctx.fill()
    setc(ctx, MARBLE2); ctx.move_to(-85, -1450); ctx.line_to(0, -1800); ctx.line_to(85, -1450); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-5, -1860, 10, 70); ctx.fill(); circle(ctx, 0, -1865, 14); ctx.fill()
    ctx.restore()

def book(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -300, -170, 620, 360, 20); ctx.fill()
    setc(ctx, hexc('#7A1E1A')); rrect(ctx, -310, -190, 620, 370, 20); ctx.fill()
    setc(ctx, hexc('#F6EED8')); ctx.rectangle(-290, -175, 285, 335); ctx.fill(); ctx.rectangle(5, -175, 285, 335); ctx.fill()
    setc(ctx, hexc('#D9CCAA')); ctx.rectangle(-6, -175, 12, 335); ctx.fill()
    ctext(ctx, -148, -120, 'LA SECCHIA', 34, INK); ctext(ctx, -148, -75, 'RAPITA', 40, BRED)
    setc(ctx, hexc('#8A7A60'))
    for i in range(2): ctx.rectangle(-250, -35 + i*30, 200 - (i % 2)*40, 9); ctx.fill()
    for i in range(7): ctx.rectangle(40, -140 + i*40, 210 - (i % 3)*30, 9); ctx.fill()
    ctx.restore()
    bucket(ctx, x - 148*s, y + 145*s, 0.34*s)

def quill(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.5 + 0.1*math.sin(t*10)); ctx.scale(s, s)
    setc(ctx, hexc('#F1ECE0')); ctx.move_to(0, 0); ctx.curve_to(-40, -120, -20, -230, 10, -260); ctx.curve_to(30, -200, 30, -100, 0, 0); ctx.fill()
    setc(ctx, INK); ctx.set_line_width(4); ctx.move_to(0, 0); ctx.line_to(8, -240); ctx.stroke()
    ctx.restore()

def podium(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#B8902E')); rrect(ctx, -260, -120, 520, 120, 14); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, -200, -300, 400, 190, 14); ctx.fill()
    setc(ctx, hexc('#B8902E')); rrect(ctx, -150, -250, 300, 90, 10); ctx.fill()
    ctx.restore()

def confetti(ctx, t, t0):
    if t < t0: return
    for i in range(40):
        ph = (t - t0)*0.6 + i*0.137
        cx = (i*211) % 1080; cy = ((ph % 1.0)*1800) - 200
        setc(ctx, (MYEL, MBLUE, RED, WHITE)[i % 4]); ctx.save(); ctx.translate(cx + math.sin(t*3 + i)*30, cy); ctx.rotate(t*4 + i)
        ctx.rectangle(-10, -5, 20, 10); ctx.fill(); ctx.restore()

# ---------- scenes (times = transcript + 0.4) ----------
def s1(ctx, t):  # hook 0-6.8: the main trophy of a whole war was... an ordinary bucket
    cam(ctx, lerp(1.02, 1.12, smooth(t/6.8)), 540, 1000, t, 1 + 7*bump(t, 4.28, 0.5))
    rays(ctx, t, base=hexc('#8E3B36'))
    podium(ctx, 540, 1380, 1.2)
    if t > 4.28:
        k = back_out((t - 4.28)/0.35)
        bucket(ctx, 540, 1380 - 300*1.2, 1.25*k, glint=max(0, math.sin((t - 4.28)*5)))
    else:   # mystery: covered trophy
        setc(ctx, hexc('#5E2254')); ctx.move_to(390, 1020); ctx.curve_to(400, 700, 680, 700, 690, 1020); ctx.close_path(); ctx.fill()
        setc(ctx, GOLD); ctext(ctx, 540, 930, '?', 130, GOLD)
    surpr = t > 4.28
    for (x, o, fl) in ((150, MOD1, 1), (930, BOL2, -1)):
        soldier(ctx, x, 1780, 0.42, o, flip=fl, look=(fl, -0.3), brow=0.8 if surpr else 0.2, mouth=0.6 if surpr else 0.05, sweat=surpr,
                la=(150, 30) if surpr else (15, 10), ra=(15, -10))
    big_card(ctx, 540, 380, 'ГЛАВНЫЙ ТРОФЕЙ', 1.6, t, bg=WHITE, fg=INK, size=76, rot=-0.03)
    big_card(ctx, 540, 590, 'ВЕДРО?!', 4.28, t, bg=YELLOW, fg=INK, size=100, rot=0.04)

def s2(ctx, t):  # Italy 1325: Modena and Bologna have long been enemies 6.8-11.8
    cam(ctx, lerp(1.0, 1.08, smooth((t - 6.8)/5.0)), 540, 1000, t, 1 + 6*bump(t, 11.12, 0.4))
    hills_bg(ctx, t)
    town_sil(ctx, 230, 1180, 0.55, hexc('#D9B98A'), hexc('#8E3B36'), 'mod', t)
    town_sil(ctx, 850, 1180, 0.55, BRICK, hexc('#7A2E22'), 'bol', t)
    angry = t > 11.12
    soldier(ctx, 250, 1760, 0.5, MOD1, look=(1, 0), brow=0.9 if angry else 0.5, mouth=0.4 if angry else 0.05)
    soldier(ctx, 830, 1760, 0.5, BOL1, flip=-1, look=(-1, 0), brow=0.9 if angry else 0.5, mouth=0.4 if angry else 0.05)
    if angry:   # lightning between them
        setc(ctx, YELLOW); ctx.move_to(520, 1060); ctx.line_to(580, 1160); ctx.line_to(530, 1170); ctx.line_to(590, 1290); ctx.line_to(490, 1150); ctx.line_to(540, 1140); ctx.close_path(); ctx.fill()
    tag_card(ctx, 70, 230, 560, 'ИТАЛИЯ', '1325 год', hexc('#2F6B4F'), 6.94, t, col2=RED, icon='I')
    big_card(ctx, 290, 560, 'МОДЕНА', 9.7, t, bg=MBLUE, fg=YELLOW, size=70, rot=-0.04)
    big_card(ctx, 800, 700, 'БОЛОНЬЯ', 10.32, t, bg=BRED, fg=WHITE, size=70, rot=0.04)

def s3(ctx, t):  # at Zappolino small Modena army smashes huge Bologna army 11.8-15.9
    hit = 14.32
    cam(ctx, lerp(1.0, 1.08, smooth((t - 11.8)/4.1)), 540, 1000, t, 1 + 12*bump(t, hit, 0.6))
    hills_bg(ctx, t)
    flee = smooth((t - hit)/0.5)
    for r in range(3):          # huge Bolognese host
        for i in range(5):
            x = 620 + i*100 + (r % 2)*50 + flee*200; y = 1300 + r*120
            soldier(ctx, x, y, 0.26, BOL1 if (i + r) % 2 else BOL2, flip=-1 if flee < 0.5 else 1, look=(-1 if flee < 0.5 else 1, 0),
                    brow=0.9 if flee > 0 else 0.3, mouth=0.6 if flee > 0 else 0.05, sweat=flee > 0)
    flag(ctx, 1000 + flee*200, 1300, 0.55, 'bol', t)
    adv = smooth((t - 13.06)/1.2)*120
    for i, (x, o) in enumerate(((130, MOD1), (270, MOD2), (200, MOD3))):
        y = 1560 + (i == 2)*120
        soldier(ctx, x + adv, y, 0.38, o, look=(1, 0), brow=0.7, mouth=0.5 if t > hit else 0.1, ra=(90, 0) if t > hit else (15, -10))
    flag(ctx, 60 + adv, 1500, 0.6, 'mod', t)
    tag_card(ctx, 70, 230, 660, 'ДЕРЕВНЯ', 'ДЗАППОЛИНО', hexc('#2F6B4F'), 11.98, t, col2=RED, icon='Д')
    big_card(ctx, 300, 600, '≈ 7 000', 13.06, t, bg=MBLUE, fg=YELLOW, size=66, rot=-0.04)
    big_card(ctx, 780, 760, '≈ 32 000', 14.8, t, bg=BRED, fg=WHITE, size=66, rot=0.04)

def s4(ctx, t):  # and chase them to the very walls 15.9-17.3
    cam(ctx, 1.05, 540 + (t - 15.9)*60, 1000, t, 4)
    hills_bg(ctx, t)
    setc(ctx, BRICK); ctx.rectangle(980, 780, 900, 500); ctx.fill()
    for i in range(10): ctx.rectangle(980 + i*96, 730, 56, 54); ctx.fill()
    for i, (x0, o) in enumerate(((300, BOL1), (430, BOL2), (560, BOL1), (690, BOL2))):
        x = x0 + (t - 15.9)*420
        ctx.save(); ctx.translate(0, -abs(math.sin(t*10 + i))*20)
        soldier(ctx, x, 1600, 0.34, o, spear=False, look=(1, 0), brow=0.9, mouth=0.6, sweat=True, run=t*12 + i, la=(150, 30), ra=(150, 30))
        ctx.restore()
    for i, (x0, o) in enumerate(((-60, MOD1), (60, MOD2))):
        x = x0 + (t - 15.9)*420
        ctx.save(); ctx.translate(0, -abs(math.sin(t*10 + i + 2))*20)
        soldier(ctx, x, 1680, 0.38, o, look=(1, 0), brow=0.6, mouth=0.5, run=t*12 + i, ra=(90, 0))
        ctx.restore()
    big_card(ctx, 540, 420, 'ДО САМЫХ СТЕН!', 16.9, t, bg=WHITE, fg=RED, size=76, rot=-0.03)

def s5(ctx, t):  # no strength to storm the city 17.3-19.45
    cam(ctx, lerp(1.0, 1.08, smooth((t - 17.3)/2.15)), 540, 1000, t, 1 + 5*bump(t, 18.78, 0.4))
    wall_bg(ctx, t, gate_open=1 - smooth((t - 17.3)/0.6), heads=wall_heads(ctx, t, (200, 420, 680, 900), angry=False))
    tired = t > 18.6
    for i, (x, o) in enumerate(((250, MOD1), (540, MOD2), (830, MOD3))):
        soldier(ctx, x, 1800, 0.42, o, look=(0, -1), brow=0.9, mouth=0.3, sweat=tired, ra=(15, -10))
    big_card(ctx, 540, 400, 'ШТУРМ?', 18.28, t, bg=WHITE, fg=INK, size=86, rot=-0.03)
    big_card(ctx, 540, 600, 'СИЛ НЕТ', 18.78, t, bg=RED, fg=WHITE, size=90, rot=0.04)

def s6(ctx, t):  # what did the winners take home? an oak bucket from the well by the gate 19.45-23.95
    lift = 21.56
    cam(ctx, lerp(1.0, 1.08, smooth((t - 19.45)/4.5)), 540, 1050, t, 1 + 7*bump(t, lift, 0.5))
    wall_bg(ctx, t, gate_open=0)
    well(ctx, 300, 1640, 0.8)
    up = smooth((t - lift)/0.4)
    sx = 720
    if t < lift:
        soldier(ctx, sx, 1760, 0.5, MOD2, spear=False, flip=-1, look=(-1, 0.3), brow=0.3, mouth=0.05, ra=(60, 40), la=(15, 10))
        bucket(ctx, 300, 1640 - 0.8*230, 0.5)          # sitting on the well rim
        bubble(ctx, 720, 840, 200, 150, '?', 100, 19.6, t, tail=(0, 1))
    else:
        soldier(ctx, sx, 1760, 0.5, MOD2, spear=False, flip=-1, look=(-0.3, -1), smile=0.8, brow=0.6, ra=(175, 0), la=(175, 0))
        hx, hy = hand_pos(sx, 1760, 0.5, 1, (175, 0), -1); hx2, hy2 = hand_pos(sx, 1760, 0.5, -1, (175, 0), -1)
        bucket(ctx, (hx + hx2)/2, lerp(1450, min(hy, hy2) - 5, up), 0.5, glint=max(0, math.sin((t - lift)*5)))
    big_card(ctx, 540, 380, 'ДУБОВОЕ ВЕДРО!', lift, t, bg=YELLOW, fg=INK, size=76, rot=-0.03)
    big_card(ctx, 540, 590, 'ИЗ КОЛОДЦА', 22.56, t, bg=WHITE, fg=INK, size=70, rot=0.03)

def s7(ctx, t):  # and held horse races under the walls, out of spite 23.95-26.95
    cam(ctx, lerp(1.0, 1.06, smooth((t - 23.95)/3.0)), 540, 1050, t, 1 + 6*bump(t, 26.26, 0.4))
    wall_bg(ctx, t, gate_open=0, heads=wall_heads(ctx, t, (160, 380, 700, 920)))
    for i, (x0, o) in enumerate(((-300, MOD1), (-700, MOD2), (-1100, MOD1))):
        x = x0 + (t - 23.95)*620
        rider(ctx, x, 1760 - (i % 2)*90, 0.42, t + i*0.3, o)
    big_card(ctx, 540, 380, 'СКАЧКИ', 25.54, t, bg=YELLOW, fg=INK, size=90, rot=-0.03)
    big_card(ctx, 540, 590, 'НАЗЛО!', 26.26, t, bg=RED, fg=WHITE, size=96, rot=0.04)

def s8(ctx, t):  # Bologna demanded it back. Modena refused 26.95-29.6
    no = 28.8
    cam(ctx, lerp(1.0, 1.07, smooth((t - 26.95)/2.65)), 540, 1000, t, 1 + 8*bump(t, no, 0.5))
    hills_bg(ctx, t)
    town_sil(ctx, 820, 1180, 0.5, hexc('#D9B98A'), hexc('#8E3B36'), 'mod', t)
    person(ctx, 260, 1740, 0.5, ENVOY, dict(look=(1, 0), mouth=mtalk(t, 27.06, 28.5), brow=0.6, ra=(110, 10), la=(15, 10)))
    soldier(ctx, 800, 1740, 0.5, MOD3, spear=False, flip=-1, look=(-1, 0), smile=0.7 if t > no else 0, brow=0.6,
            mouth=mtalk(t, no, 29.5), la=(60, 70), ra=(60, 70))
    bucket(ctx, 800, 1740 - 360*0.5 + 60, 0.42)
    bubble(ctx, 330, 860, 470, 140, 'ВЕРНИТЕ!', 70, 27.3, t, tail=(-0.3, 1))
    bubble(ctx, 760, 1060, 300, 140, 'НЕТ!', 80, no, t, tail=(0.2, 1), bg=MBLUE, fg=YELLOW)
    big_card(ctx, 540, 380, 'ОТКАЗ', no + 0.3, t, bg=RED, fg=WHITE, size=96, rot=-0.03)

def s9(ctx, t):  # a poem was even written about it: "The Stolen Bucket" 29.6-32.3
    cam(ctx, lerp(1.0, 1.08, smooth((t - 29.6)/2.7)), 540, 1000, t, 1 + 5*bump(t, 31.1, 0.4))
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#6A4628'))
    for i in range(-6, 16): ctx.rectangle(i*160, -400, 22, 1800); ctx.fill()
    setc(ctx, hexc('#F2D27A')); rrect(ctx, 760, 520, 200, 380, 100); ctx.fill()
    setc(ctx, hexc('#7A5232')); ctx.rectangle(852, 520, 16, 380); ctx.fill(); ctx.rectangle(760, 700, 200, 16); ctx.fill()
    person(ctx, 230, 1560, 0.62, POET, dict(look=(1, 0.5), brow=0.3, mouth=0.05, smile=0.5, ra=(100, 60), la=(15, 10), hat='beret'))
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-100, 1300, 1280, 60); ctx.fill(); ctx.rectangle(-100, 1360, 1280, 700); ctx.fill()
    book(ctx, 700, 1170, 0.95, t)
    qx, qy = hand_pos(230, 1560, 0.62, 1, (100, 60)); quill(ctx, qx + 10, qy, 0.7, t)
    tag_card(ctx, 60, 220, 600, 'А. ТАССОНИ', '1622', hexc('#2F4A6B'), 30.1, t, col2=RED, icon='Т')
    big_card(ctx, 540, 590, '«ПОХИЩЕННОЕ ВЕДРО»', 31.1, t, bg=YELLOW, fg=INK, size=62, rot=0.03)

def s10(ctx, t):  # the bucket is still kept in Modena 32.3-34.2
    cam(ctx, lerp(1.0, 1.08, smooth((t - 32.3)/1.9)), 540, 1000, t, 1 + 4*bump(t, 33.76, 0.4))
    sky(ctx, hexc('#8FC0DA'), hexc('#F3E3BE'))
    for (hx, w, h, c) in ((-120, 360, 520, hexc('#E8C46A')), (700, 420, 600, hexc('#D9A27A')), (980, 300, 480, hexc('#E9D9B0'))):
        setc(ctx, c); ctx.rectangle(hx, 1300 - h, w, h); ctx.fill()
        setc(ctx, hexc('#8E3B36')); ctx.move_to(hx - 20, 1300 - h); ctx.line_to(hx + w/2, 1300 - h - 90); ctx.line_to(hx + w + 20, 1300 - h); ctx.close_path(); ctx.fill()
    tower_ghirlandina(ctx, 460, 1300, 0.62)
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1300, 2700, 1400); ctx.fill()
    # display case with the bucket
    setc(ctx, hexc('#5A3420')); rrect(ctx, 600, 1180, 380, 70, 10); ctx.fill(); ctx.rectangle(640, 1250, 30, 400); ctx.fill(); ctx.rectangle(910, 1250, 30, 400); ctx.fill()
    bucket(ctx, 790, 1180, 0.6, glint=max(0, math.sin((t - 32.3)*4)))
    setc(ctx, (0.75, 0.88, 0.95, 0.35)); rrect(ctx, 620, 860, 340, 320, 10); ctx.fill()
    setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(6); ctx.move_to(660, 900); ctx.line_to(720, 1000); ctx.stroke()
    soldier(ctx, 220, 1800, 0.42, MOD1, look=(1, -0.3), smile=0.8, brow=0.4)
    big_card(ctx, 540, 380, 'ДО СИХ ПОР', 32.9, t, bg=WHITE, fg=INK, size=84, rot=-0.03)
    big_card(ctx, 540, 590, 'В МОДЕНЕ', 33.76, t, bg=MBLUE, fg=YELLOW, size=84, rot=0.03)

def s11(ctx, t):  # ending 34.2-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 34.2)/2.4)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.96, 0.75, 0.24))
    confetti(ctx, t, 34.2)
    podium(ctx, 540, 1380, 1.2)
    bucket(ctx, 540, 1380 - 300*1.2, 1.25, glint=max(0, math.sin((t - 34.2)*4)))
    soldier(ctx, 150, 1780, 0.42, MOD1, look=(1, -0.3), smile=0.9, la=(150, 30))
    soldier(ctx, 930, 1780, 0.42, MOD2, flip=-1, look=(-1, -0.3), smile=0.9, la=(150, 30))
    big_card(ctx, 540, 420, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 34.24, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 6.8, s1), (6.8, 11.8, s2), (11.8, 15.9, s3), (15.9, 17.3, s4), (17.3, 19.45, s5), (19.45, 23.95, s6),
          (23.95, 26.95, s7), (26.95, 29.6, s8), (29.6, 32.3, s9), (32.3, 34.2, s10), (34.2, DUR + 0.1, s11)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
