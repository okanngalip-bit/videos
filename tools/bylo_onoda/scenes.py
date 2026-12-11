# ---------- «Солдат, который не знал, что война кончилась» (Хироо Онода, Лубанг, 1944–1974) ----------
OLIVE = hexc('#6B7A3E'); OLIVE2 = hexc('#55622F'); OLIVE3 = hexc('#7F8C4C')
LEAF = hexc('#3F7A45'); LEAF2 = hexc('#2F6238'); LEAF3 = hexc('#5C9A4E'); TRUNK = hexc('#6E4A30')
ONODA = dict(top=OLIVE, sleeve=OLIVE, pants=OLIVE2, shoes=hexc('#4A3324'), belt=hexc('#4A3324'), buttons=GOLD)
ONODA_OLD = dict(ONODA, top=hexc('#6E7444'), sleeve=hexc('#6E7444'), pants=hexc('#5C5F38'))
MAJOR = dict(top=OLIVE3, sleeve=OLIVE3, pants=OLIVE2, shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), buttons=GOLD)
MAJOR_OLD = dict(top=hexc('#5A4A3E'), sleeve=hexc('#5A4A3E'), pants=hexc('#4A3E34'), shoes=hexc('#1A1A1A'), collar=hexc('#F1ECE0'),
                 hair=hexc('#B8B0A8'), brow=hexc('#8A8078'), beardc=hexc('#B8B0A8'))
SUZUKI = dict(top=hexc('#C8453A'), sleeve=hexc('#C8453A'), pants=hexc('#3E5A7E'), shoes=hexc('#3A2A1F'), belt=None, hair=hexc('#1E1B1A'))
SOLD = [dict(ONODA, top=OLIVE3, sleeve=OLIVE3), dict(ONODA, skin=SKIN2), dict(ONODA, top=hexc('#74824A'), sleeve=hexc('#74824A'))]

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def head_c(x, y, s): return x, y - 680*s

def hand_pos(x, y, s, ang, side, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130
    hy = -260 + (-260 + math.cos(a1)*140 + math.cos(a2)*130)
    return x + hx*s*flip, y + hy*s

def field_cap(ctx, x, y, s, col=OLIVE, flip=1, star=True):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col); ctx.new_path(); ctx.move_to(-138, -40); ctx.curve_to(-140, -175, 140, -175, 138, -40); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3A3A22')); ctx.rectangle(-138, -62, 276, 24); ctx.fill()
    setc(ctx, hexc('#3A2E1E')); ellipse(ctx, 70, -38, 110, 20); ctx.fill()
    if star:
        setc(ctx, YELLOW); ctx.new_path()
        for i in range(10):
            r = 22 if i % 2 == 0 else 9; a = -math.pi/2 + i*math.pi/5
            ctx.line_to(math.cos(a)*r, -100 + math.sin(a)*r)
        ctx.close_path(); ctx.fill()
    ctx.restore()

def glasses(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    setc(ctx, hexc('#2A2A2A')); ctx.set_line_width(8*s)
    for ex in (-46, 46): circle(ctx, hx + ex*s, hy + 8*s, 44*s); ctx.stroke()
    ctx.move_to(hx - 2*s, hy + 4*s); ctx.line_to(hx + 2*s, hy + 4*s); ctx.stroke()

def backpack(ctx, x, y, s, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    setc(ctx, hexc('#D9A93A')); rrect(ctx, -170, -560, 80, 260, 26); ctx.fill()
    setc(ctx, hexc('#B8892A')); rrect(ctx, -180, -470, 40, 90, 12); ctx.fill()
    ctx.restore()

def rifle(ctx, x, y, s, rot=-0.9):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#2E2A26')); rrect(ctx, -10, -330, 20, 250, 6); ctx.fill()
    setc(ctx, hexc('#8A5A36')); rrect(ctx, -18, -110, 36, 170, 10); ctx.fill()
    ctx.move_to(-18, 50); ctx.line_to(18, 50); ctx.line_to(30, 150); ctx.line_to(-30, 150); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A3A2A')); ctx.rectangle(-22, -30, 44, 12); ctx.fill()
    ctx.restore()

def onoda(ctx, x, y, s, o=ONODA, flip=1, **kw):
    d = dict(look=(0, 0), flip=flip); d.update(kw)
    person(ctx, x, y, s, o, d); field_cap(ctx, x, y, s, flip=flip)

def major_young(ctx, x, y, s, flip=1, **kw):
    d = dict(look=(0, 0), stache=True, flip=flip); d.update(kw)
    person(ctx, x, y, s, MAJOR, d); field_cap(ctx, x, y, s, col=OLIVE3, flip=flip)

def major_old(ctx, x, y, s, flip=1, **kw):
    d = dict(look=(0, 0), stache=True, flip=flip); d.update(kw)
    person(ctx, x, y, s, MAJOR_OLD, d); glasses(ctx, x, y, s)

def suzuki(ctx, x, y, s, flip=1, **kw):
    d = dict(look=(0, 0), flip=flip); d.update(kw)
    backpack(ctx, x, y, s, flip)
    person(ctx, x, y, s, SUZUKI, d)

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

def leaf(ctx, x, y, s, rot, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(0, 0); ctx.curve_to(60, -40, 200, -40, 260, 0); ctx.curve_to(200, 40, 60, 40, 0, 0); ctx.fill()
    ctx.restore()

def palm(ctx, x, base, h, s=1.0, sway=0.0):
    setc(ctx, TRUNK); ctx.set_line_width(46*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    tx = x + 60*s + sway*20
    ctx.move_to(x, base); ctx.curve_to(x + 10*s, base - h*0.5, tx - 20*s, base - h*0.8, tx, base - h); ctx.stroke()
    for i in range(7):
        a = -math.pi + i*math.pi/6 + sway*0.05
        leaf(ctx, tx, base - h, 1.1*s, a, LEAF2 if i % 2 else LEAF)

def bush(ctx, x, y, s, col=LEAF, col2=LEAF3):
    for (dx, dy, r, c) in ((-120, 0, 110, col), (0, -50, 140, col2), (130, 0, 115, col), (60, 40, 100, col2), (-60, 40, 100, col)):
        setc(ctx, c); circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()

def jungle_bg(ctx, t, top=hexc('#9CCFC0'), bot=hexc('#E6E2B0'), ground=hexc('#7A6A3E')):
    sky(ctx, top, bot)
    setc(ctx, hexc('#7FAE7A')); ctx.move_to(-800, 900); ctx.curve_to(0, 760, 600, 820, 1900, 760); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    sw = math.sin(t*1.3)
    palm(ctx, 120, 1250, 820, 1.0, sw); palm(ctx, 900, 1260, 900, 1.1, -sw); palm(ctx, 560, 1150, 600, 0.75, sw*0.5)
    setc(ctx, ground); ctx.rectangle(-800, 1240, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#6A5C34'))
    for i in range(-6, 16): ellipse(ctx, i*150 + 40, 1300 + (i % 3)*60, 50, 12); ctx.fill()

def front_ferns(ctx, t, y=1700):
    sw = math.sin(t*1.7)*0.05
    for i, x in enumerate((-60, 200, 880, 1120)):
        for j in range(5):
            leaf(ctx, x, y + 60, 1.2, -math.pi/2 - 0.9 + j*0.45 + sw, LEAF2 if (i + j) % 2 else LEAF)

def leaflet(ctx, x, y, s, rot, txt=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.18)); ctx.rectangle(-56, -36, 120, 84); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); ctx.rectangle(-60, -42, 120, 84); ctx.fill()
    setc(ctx, hexc('#8A8078'))
    for i in range(3): ctx.rectangle(-44, -24 + i*20, 88, 8); ctx.fill()
    ctx.restore()

def plane(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5E6A72')); rrect(ctx, -170, -26, 340, 52, 26); ctx.fill()
    ctx.move_to(-40, 0); ctx.line_to(40, 0); ctx.line_to(-20, 150); ctx.line_to(-80, 150); ctx.close_path(); ctx.fill()
    ctx.move_to(-40, 0); ctx.line_to(40, 0); ctx.line_to(-20, -150); ctx.line_to(-80, -150); ctx.close_path(); ctx.fill()
    ctx.move_to(-150, 0); ctx.line_to(-120, 0); ctx.line_to(-170, -80); ctx.line_to(-190, -80); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#BFD8E4')); circle(ctx, 120, -6, 14); ctx.fill()
    ctx.restore()

def tick(ctx, x, y, s, col=GREEN):
    setc(ctx, col); ctx.set_line_width(14*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(x - 26*s, y); ctx.line_to(x - 6*s, y + 22*s); ctx.line_to(x + 30*s, y - 26*s); ctx.stroke()

def panda_icon(ctx, x, y, r):
    setc(ctx, hexc('#1E1B1A')); circle(ctx, x - r*0.7, y - r*0.7, r*0.35); ctx.fill(); circle(ctx, x + r*0.7, y - r*0.7, r*0.35); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ellipse(ctx, x - r*0.38, y - r*0.05, r*0.24, r*0.3); ctx.fill(); ellipse(ctx, x + r*0.38, y - r*0.05, r*0.24, r*0.3); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x - r*0.36, y - r*0.08, r*0.09); ctx.fill(); circle(ctx, x + r*0.36, y - r*0.08, r*0.09); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ellipse(ctx, x, y + r*0.35, r*0.14, r*0.09); ctx.fill()

def yeti_icon(ctx, x, y, r):
    setc(ctx, hexc('#E4ECF2'))
    for i in range(10):
        a = i/10*2*math.pi; circle(ctx, x + math.cos(a)*r*0.85, y + math.sin(a)*r*0.85, r*0.3); ctx.fill()
    circle(ctx, x, y, r*0.9); ctx.fill()
    setc(ctx, hexc('#8FB3CC')); ellipse(ctx, x, y + r*0.1, r*0.55, r*0.5); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x - r*0.22, y, r*0.17); ctx.fill(); circle(ctx, x + r*0.22, y, r*0.17); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, x - r*0.22, y + r*0.02, r*0.06); ctx.fill(); circle(ctx, x + r*0.22, y + r*0.02, r*0.06); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, x, y + r*0.35, r*0.16, r*0.08); ctx.fill()

def soldier_icon(ctx, x, y, r):
    setc(ctx, SKIN); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, OLIVE); ctx.new_path(); ctx.move_to(x - r*1.05, y - r*0.25); ctx.curve_to(x - r*1.05, y - r*1.35, x + r*1.05, y - r*1.35, x + r*1.05, y - r*0.25); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3A2E1E')); ellipse(ctx, x + r*0.5, y - r*0.25, r*0.8, r*0.15); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, x, y - r*0.75, r*0.12); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x - r*0.35, y + r*0.12, r*0.22, r*0.25); ctx.fill(); ellipse(ctx, x + r*0.35, y + r*0.12, r*0.22, r*0.25); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, x - r*0.35, y + r*0.14, r*0.07); ctx.fill(); circle(ctx, x + r*0.35, y + r*0.14, r*0.07); ctx.fill()

def tent(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#8C8A5A')); ctx.move_to(-260, 0); ctx.line_to(0, -300); ctx.line_to(260, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5E5C3A')); ctx.move_to(-70, 0); ctx.line_to(0, -200); ctx.line_to(70, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A3A2A')); ctx.rectangle(-6, -330, 12, 40); ctx.fill()
    ctx.restore()

def sea_bg(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0'), sand=hexc('#E6CF98')):
    sky(ctx, top, bot)
    cloud(ctx, 100, 280, 1.0); cloud(ctx, 760, 200, 0.8)
    setc(ctx, hexc('#4F9DB8')); ctx.rectangle(-800, 880, 2700, 300); ctx.fill()
    setc(ctx, hexc('#7FC0D4'))
    for i in range(-6, 16): rrect(ctx, i*170 + (t*30) % 170, 930 + (i % 3)*60, 90, 10, 5); ctx.fill()
    setc(ctx, sand); ctx.move_to(-800, 1180); ctx.curve_to(0, 1120, 600, 1140, 1900, 1100); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()

def bookshop_bg(ctx):
    setc(ctx, hexc('#6E4A30')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    cols = [RED, GREEN, YELLOW, hexc('#2F4A6B'), hexc('#C7A86A'), hexc('#8E3B36'), hexc('#E9E2CF')]
    for sx in (-40, 560):
        setc(ctx, hexc('#4A2E20')); ctx.rectangle(sx, 180, 560, 980); ctx.fill()
        for r in range(5):
            y0 = 200 + r*190
            setc(ctx, hexc('#3A2418')); ctx.rectangle(sx, y0 + 160, 560, 20); ctx.fill()
            for i in range(11):
                hh = 130 - (i*7 % 3)*14
                setc(ctx, cols[(i + r*3 + sx) % 7]); ctx.rectangle(sx + 20 + i*48, y0 + 160 - hh, 38, hh); ctx.fill()
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#7A5636'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-6.5: a soldier peeks out of the jungle
    cam(ctx, lerp(1.02, 1.12, smooth(t/6.5)), 540, 1000, t, 1 + 6*bump(t, 3.42, 0.5) + 5*bump(t, 5.13, 0.4))
    jungle_bg(ctx, t)
    peek = smooth((t - 0.5)/1.2)
    onoda(ctx, 560, 1640 + 12*math.sin(t*2.5), 0.6, look=(math.sin(t*1.6), 0), brow=0.6, ra=(15, -10), la=(15, 10))
    rifle(ctx, 700, 1460 + 12*math.sin(t*2.5), 0.6, rot=0.35)
    bush(ctx, 560, 1520, 1.3)
    front_ferns(ctx, t)
    big_card(ctx, 540, 420, '29 ЛЕТ', 3.0, t, bg=YELLOW, fg=INK, size=110, rot=-0.04)
    big_card(ctx, 540, 640, 'ПОСЛЕ ВОЙНЫ?!', 4.1, t, bg=RED, fg=WHITE, size=72, rot=0.03)

def s2(ctx, t):  # 1944 order: never surrender 6.5-12.45
    cam(ctx, lerp(1.0, 1.08, smooth((t - 6.5)/5.95)), 540, 1000, t, 1 + 9*bump(t, 11.62, 0.45))
    sea_bg(ctx, t)
    tent(ctx, 820, 1180, 0.9)
    palm(ctx, 80, 1200, 760, 0.9, math.sin(t*1.3))
    for i, (px, o) in enumerate(((620, SOLD[0]), (760, SOLD[1]), (900, SOLD[2]))):
        onoda(ctx, px, 1290, 0.3, o=o, look=(-1, 0), ra=(15, -10), la=(15, 10))
    salute = t > 9.0
    major_young(ctx, 250, 1560, 0.55, look=(1, 0), brow=0.8, mouth=mtalk(t, 9.9, 12.3), ra=(95, 0) if t > 10.6 else (20, -10), la=(20, 10))
    onoda(ctx, 760, 1580, 0.55, flip=-1, look=(1, 0), brow=0.3, ra=(140, 120) if salute else (15, -10), la=(15, 10))
    if t < 7.95: tag_card(ctx, 70, 230, 600, 'ФИЛИППИНЫ', '1944 ГОД', GREEN, 6.61, t, col2=hexc('#2F6B4F'), icon='!')
    else: tag_card(ctx, 70, 230, 680, 'ЛЕЙТЕНАНТ', 'ХИРОО ОНОДА', OLIVE, 8.0, t, col2=RED, icon='О')
    bubble(ctx, 420, 600, 560, 170, 'НЕ СДАВАТЬСЯ!', 58, 10.62, t, tail=(-1, 1))
    big_card(ctx, 640, 860, 'НИКОГДА!', 11.62, t, bg=RED, fg=WHITE, size=84, rot=-0.05)

def s3(ctx, t):  # 1945: leaflets fall from the sky 12.45-16.25
    cam(ctx, lerp(1.0, 1.08, smooth((t - 12.45)/3.8)), 540, 1000, t, 1 + 6*bump(t, 14.91, 0.4))
    jungle_bg(ctx, t, top=hexc('#A8D6E6'))
    px = lerp(-300, 1400, clamp((t - 12.5)/3.4))
    plane(ctx, px, 330, 0.8)
    rng_ = [(0.13, 0.7), (0.29, 1.4), (0.41, 2.1), (0.55, 0.3), (0.67, 1.1), (0.78, 2.6), (0.88, 1.8), (0.21, 2.9), (0.5, 3.4), (0.95, 0.9)]
    for i, (fx, ph) in enumerate(rng_):
        t0 = 13.0 + (i % 5)*0.25
        if t > t0:
            k = t - t0
            leaflet(ctx, fx*1080 + math.sin(k*2 + ph)*60, 380 + k*300, 0.9, math.sin(k*3 + ph)*0.6)
    onoda(ctx, 540, 1560, 0.6, look=(0, -1), brow=0.7, mouth=0.4 if t > 14.3 else 0.05, ra=(15, -10), la=(15, 10))
    rifle(ctx, 700, 1360, 0.6, rot=0.35)
    front_ferns(ctx, t, 1760)
    tag_card(ctx, 70, 230, 600, 'ВОЙНА КОНЧИЛАСЬ', '1945 ГОД', RED, 12.62, t, icon='!')
    if t > 14.91:
        k = back_out((t - 14.91)/0.3)
        ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.05); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.25)); ctx.rectangle(-340 + 10, -130 + 14, 680, 260); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); ctx.rectangle(-340, -130, 680, 260); ctx.fill()
        ctext(ctx, 0, -20, 'ЯПОНИЯ', 74, INK); ctext(ctx, 0, 80, 'СДАЛАСЬ!', 74, RED)
        ctx.restore()

def s4(ctx, t):  # close-up: "an enemy trick" 16.25-18.35
    cam(ctx, lerp(1.0, 1.08, smooth((t - 16.25)/2.1)), 540, 1000, t, 1 + 6*bump(t, 17.29, 0.4))
    jungle_bg(ctx, t)
    ang = t > 17.29
    ra = (120, 20)
    onoda(ctx, 470, 1900, 1.0, look=(0.8, 0.2) if not ang else (0, 0), brow=-0.2 if not ang else 1.0, mouth=0.1, ra=ra, la=(15, 10),
          lid=0.3 if ang else 0)
    hx, hy = hand_pos(470, 1900, 1.0, ra, 1)
    leaflet(ctx, hx + 40, hy - 60, 1.6, 0.15)
    bubble(ctx, 560, 470, 660, 190, 'УЛОВКА ВРАГА!', 66, 17.29, t, tail=(-1, 1))

def s5(ctx, t):  # hides in the jungle for years 18.35-22.0
    tt = t - 18.35
    cam(ctx, lerp(1.0, 1.1, smooth(tt/3.65)), 540, 1000, t, 1 + 4*bump(t, 21.26, 0.4))
    day = 0.5 + 0.5*math.cos(max(0, t - 20.4)*9) if t > 20.4 else 1.0
    top = tuple(lerp(a, b, day) for a, b in zip(hexc('#1E2A44'), hexc('#9CCFC0')))
    bot = tuple(lerp(a, b, day) for a, b in zip(hexc('#3A4A5A'), hexc('#E6E2B0')))
    jungle_bg(ctx, t, top=top, bot=bot)
    if day > 0.5: sun(ctx, 820, 330, 70)
    else:
        setc(ctx, hexc('#F4E3B8')); circle(ctx, 820, 330, 60); ctx.fill()
    onoda(ctx, 560, 1560, 0.6, o=ONODA_OLD if t > 21.26 else ONODA, look=(math.sin(t*2.2), 0), brow=0.6, ra=(15, -10), la=(15, 10))
    bush(ctx, 330, 1460, 1.4); bush(ctx, 800, 1470, 1.3)
    front_ferns(ctx, t)
    tag_card(ctx, 70, 230, 680, 'ОСТРОВ ЛУБАНГ', 'ФИЛИППИНЫ', GREEN, 18.62, t, col2=hexc('#2F6B4F'), icon='!')
    lab = None
    if t > 21.26: lab = '20 ЛЕТ'
    elif t > 20.9: lab = '10 ЛЕТ'
    elif t > 20.6: lab = '1 ГОД'
    if lab:
        t_in = 21.26 if lab == '20 ЛЕТ' else 20.9 if lab == '10 ЛЕТ' else 20.6
        big_card(ctx, 540, 650, lab, t_in, t, bg=YELLOW, fg=INK, size=100, rot=-0.03)

def s6(ctx, t):  # 1974: the traveller and his list 22.0-28.25
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.0)/6.25)), 540, 1000, t, 1 + 4*bump(t, 27.07, 0.4))
    jungle_bg(ctx, t)
    f = smooth((t - 22.0)/1.4)
    suzuki(ctx, lerp(-150, 300, f), 1600, 0.55, look=(1, 0), smile=0.6 if t > 23.5 else 0, mouth=0.1, run=t*7 if f < 1 else 0,
           ra=(150, 30) if t > 23.6 else (15, -10), la=(15, 10))
    onoda(ctx, 800, 1580, 0.55, o=ONODA_OLD, flip=-1, look=(1, 0), brow=0.8, mouth=0.6 if t > 22.5 else 0.1, ra=(15, -10), la=(15, 10))
    if t < 23.5: tag_card(ctx, 70, 230, 600, 'ПРОШЛО 29 ЛЕТ', '1974 ГОД', RED, 22.12, t, icon='!')
    else: tag_card(ctx, 70, 230, 700, 'ПУТЕШЕСТВЕННИК', 'НОРИО СУДЗУКИ', hexc('#C8453A'), 23.63, t, col2=hexc('#2B3A55'), icon='С')
    if t > 24.59:
        k = back_out((t - 24.59)/0.3)
        ctx.save(); ctx.translate(540, 760); ctx.rotate(0.02); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -330 + 10, -230 + 14, 660, 460, 30); ctx.fill()
        setc(ctx, hexc('#F7ECCF')); rrect(ctx, -330, -230, 660, 460, 30); ctx.fill()
        ctext(ctx, 0, -168, 'ЧТО ИСКАТЬ:', 40, hexc('#8A6440'))
        rows = [(25.02, soldier_icon, '1. ОНОДА'), (25.49, panda_icon, '2. ПАНДА'), (26.15, yeti_icon, '3. ЙЕТИ')]
        for i, (ti, ic, txt) in enumerate(rows):
            if t > ti:
                kk = back_out((t - ti)/0.25); y = -80 + i*120
                ctx.save(); ctx.translate(-220, y); ctx.scale(kk, kk); ic(ctx, 0, 0, 42); ctx.restore()
                font_face(ctx, 52); setc(ctx, INK); ctx.move_to(-150, y + 18); ctx.show_text(txt)
        if t > 27.07: tick(ctx, 250, -80, 1.6)
        ctx.restore()

def s7(ctx, t):  # "only on my commander's order" 28.25-30.75
    cam(ctx, lerp(1.04, 1.12, smooth((t - 28.25)/2.5)), 540, 1000, t, 1 + 5*bump(t, 30.08, 0.4))
    jungle_bg(ctx, t)
    suzuki(ctx, 260, 1600, 0.5, look=(1, 0), brow=0.9, mouth=0.5, sweat=t > 29.2, ra=(160, 70), la=(15, 10))
    onoda(ctx, 720, 1640, 0.62, o=ONODA_OLD, flip=-1, look=(1, 0), brow=1.0, mouth=mtalk(t, 28.4, 30.7), ra=(80, -150), la=(80, -150))
    bubble(ctx, 560, 560, 760, 260, 'ТОЛЬКО ПО ПРИКАЗУ\nКОМАНДИРА!', 58, 28.6, t, tail=(1, 1))

def s8(ctx, t):  # who was brought? the old major, now a bookseller 30.75-34.8
    cam(ctx, lerp(1.0, 1.08, smooth((t - 30.75)/4.05)), 540, 1000, t, 1 + 5*bump(t, 32.3, 0.4))
    bookshop_bg(ctx)
    rev = t > 32.3
    if rev:
        k = smooth((t - 32.3)/0.3)
        major_old(ctx, 540, 1600, 0.75*(0.85 + 0.15*k), look=(0, 0.3) if t < 33.6 else (0, 0), brow=0.3, smile=0.4 if t > 34.24 else 0, mouth=0.1,
                  ra=(15, -10), la=(15, 10))
    setc(ctx, hexc('#5A3420')); ctx.rectangle(80, 1330, 920, 50); ctx.fill(); ctx.rectangle(110, 1380, 860, 400); ctx.fill()
    for i in range(4):
        setc(ctx, [RED, GREEN, hexc('#2F4A6B'), YELLOW][i]); ctx.rectangle(150 + i*70, 1270 - i*8, 60, 60 + i*8); ctx.fill()
    if not rev:
        setc(ctx, (0.12, 0.08, 0.06, 0.92)); circle(ctx, 540, 1000, 150); ctx.fill(); rrect(ctx, 380, 1120, 320, 260, 80); ctx.fill()
        ctext(ctx, 540, 1050, '?', 160, YELLOW)
    big_card(ctx, 540, 470, 'КОГО ПРИВЕЗЛИ?', 30.86, t, bg=YELLOW, fg=INK, size=70, rot=-0.03) if not rev else None
    if rev: tag_card(ctx, 70, 230, 720, 'МАЙОР ТАНИГУТИ', 'ПРОДАВЕЦ КНИГ', OLIVE, 32.3, t, col2=RED, icon='М')

def s9(ctx, t):  # the major reads the order 34.8-37.24
    cam(ctx, lerp(1.0, 1.08, smooth((t - 34.8)/2.44)), 540, 1000, t, 1 + 6*bump(t, 36.3, 0.4))
    jungle_bg(ctx, t)
    rp = (80, -150)
    major_old(ctx, 280, 1600, 0.55, look=(0, 0.5), brow=0.3, mouth=mtalk(t, 35.0, 36.3), ra=rp, la=rp)
    hx, hy = hand_pos(280, 1600, 0.55, rp, 1)
    setc(ctx, hexc('#FAF7F0')); ctx.save(); ctx.translate(280, hy + 40); ctx.rotate(-0.04); ctx.rectangle(-85, -60, 170, 120); ctx.fill()
    setc(ctx, hexc('#8A8078'))
    for i in range(4): ctx.rectangle(-65, -42 + i*24, 130, 8); ctx.fill()
    ctx.restore()
    sal = t > 36.3
    onoda(ctx, 780, 1620, 0.58, o=ONODA_OLD, flip=-1, look=(1, 0), brow=0.3 if sal else 0.6, mouth=0.05,
          ra=(140, 120) if sal else (15, -10), la=(15, 10), lid=0.25 if sal else 0)
    tag_card(ctx, 70, 230, 600, 'ЛУБАНГ', '9 МАРТА 1974', GREEN, 34.92, t, col2=hexc('#2F6B4F'), icon='!')
    big_card(ctx, 540, 720, 'ВОЙНА ОКОНЧЕНА!', 36.3, t, bg=RED, fg=WHITE, size=70, rot=-0.03)

def s10(ctx, t):  # ending 37.24-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 37.24)/2.2)), 540, 960, t, 1)
    sea_bg(ctx, t, top=hexc('#E39A6A'), bot=hexc('#F4D69A'), sand=hexc('#E2C48A'))
    sun(ctx, 760, 860, 110, col=hexc('#FFD27A'))
    setc(ctx, hexc('#4F9DB8')); ctx.rectangle(-800, 880, 2700, 60); ctx.fill()
    palm(ctx, 960, 1220, 780, 0.9, math.sin(t*1.3))
    major_old(ctx, 330, 1580, 0.5, look=(1, 0), smile=0.6, ra=(15, -10), la=(15, 10))
    onoda(ctx, 700, 1590, 0.52, o=ONODA_OLD, flip=-1, look=(1, 0), smile=0.6, ra=(15, -10), la=(15, 10))
    big_card(ctx, 540, 400, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.3, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 6.5, s1), (6.5, 12.45, s2), (12.45, 16.25, s3), (16.25, 18.35, s4), (18.35, 22.0, s5), (22.0, 28.25, s6),
          (28.25, 30.75, s7), (30.75, 34.8, s8), (34.8, 37.24, s9), (37.24, DUR + 0.1, s10)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
