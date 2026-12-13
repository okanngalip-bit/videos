# ---------- «Конь-консул»: Калигула и Инцитат (Рим, I век) ----------
MARBLE = hexc('#ECE6DC'); MARBLE2 = hexc('#D6CEC2'); VEIN = hexc('#B9B0A4')
PURPLE = hexc('#7A2E6E'); PURPLE2 = hexc('#5E2254'); IVORY = hexc('#F3EAD2'); IVORY2 = hexc('#DCCFAE')
TERRA = hexc('#B5563E'); CYP = hexc('#3E5E3A'); WOOD = hexc('#7A4A2A'); WOOD2 = hexc('#5A3420')
NIGHT1 = hexc('#1E2A4A'); NIGHT2 = hexc('#3A4A72')

CALIG = dict(kind='robe', top=hexc('#F1ECE0'), shoes=hexc('#6B4226'), trim=PURPLE, hair=hexc('#5A3A22'), brow=hexc('#5A3A22'))
SEN1 = dict(kind='robe', top=hexc('#EFE8DA'), shoes=hexc('#5A3420'), trim=hexc('#B23A3A'), hair=hexc('#8A8078'), brow=hexc('#6A6058'))
SEN2 = dict(kind='robe', top=hexc('#E6DCC6'), shoes=hexc('#3A2A1F'), trim=hexc('#B23A3A'), hair=hexc('#2A2018'), skin=SKIN2)
SEN3 = dict(kind='robe', top=hexc('#F1ECE0'), shoes=hexc('#5A3420'), trim=hexc('#B23A3A'), hair=hexc('#B8B0A6'), brow=hexc('#8A8078'))
SLAVE = dict(top=hexc('#B8A27A'), pants=hexc('#6B5A44'), shoes=hexc('#3A2A1F'), belt=hexc('#5A3420'))
SLAVE2 = dict(top=hexc('#8FA0B0'), pants=hexc('#5B5A63'), shoes=hexc('#3A2A1F'), belt=hexc('#5A3420'), skin=SKIN2)
SOLD = dict(top=hexc('#B23A3A'), pants=hexc('#C98E66'), shoes=hexc('#5A3420'), belt=GOLD)
CIT1 = dict(top=hexc('#4E6E8E'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'))
CIT2 = dict(kind='dress', top=hexc('#C79A3E'), skirt=hexc('#4C5E7A'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A2A2A'))
HIST = dict(top=hexc('#4F7A4F'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), hair=hexc('#9A9088'), brow=hexc('#6A6058'))

def head_c(x, y, s, flip=1): return x, y - 680*s

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def hand_pos(x, y, s, side, ang, flip=1):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

def laurel(ctx, cx, cy, s, col=GOLD):
    """wreath around a head centred at (cx, cy) of radius ~125*s"""
    setc(ctx, col)
    for side in (-1, 1):
        for i in range(6):
            a = math.pi*(1.05 + 0.08*i) if side < 0 else math.pi*(1.95 - 0.08*i)
            lx, ly = cx + math.cos(a)*128*s, cy - 40*s + math.sin(a)*70*s
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(a + math.pi/2 + side*0.5); ellipse(ctx, 0, 0, 12*s, 26*s); ctx.fill(); ctx.restore()

def helmet(ctx, x, y, s, flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, hexc('#B8BEC4')); ctx.new_path(); ctx.arc(0, -30, 140, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, -150, -42, 300, 26, 10); ctx.fill()
    setc(ctx, hexc('#D9483B')); ctx.new_path(); ctx.move_to(-110, -150); ctx.curve_to(-60, -250, 60, -250, 110, -150)
    ctx.line_to(80, -140); ctx.curve_to(40, -200, -40, -200, -80, -140); ctx.close_path(); ctx.fill()
    ctx.restore()

def caligula(ctx, x, y, s, **kw):
    person(ctx, x, y, s, CALIG, kw)
    hx, hy = head_c(x, y, s)
    laurel(ctx, hx, hy, s)

def senator(ctx, x, y, s, o, **kw):
    person(ctx, x, y, s, o, kw)

def soldier(ctx, x, y, s, flip=1, **kw):
    d = dict(flip=flip); d.update(kw)
    person(ctx, x, y, s, SOLD, d)
    helmet(ctx, x, y, s, flip)

def steed(ctx, x, y, s, t, flip=1, walk=0.0, blanket=False, collar=False, toga=False, wreath=False, sleep=False,
          look=(0, 0), mouth=0.0, sweat=False, nod=0.0, legs=True, glint=0.0):
    """Incitatus: chestnut horse in the channel style, faces right (flip=-1 faces left). feet at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    c = hexc('#A0623A'); d = hexc('#6E3E22'); mane = hexc('#2A1E16')
    if legs:
        for i, lx in enumerate((-150, -105, 105, 150)):
            sw = math.sin(t*8 + i*1.6)*18*walk
            setc(ctx, d if i % 2 else c); rrect(ctx, lx - 20 + sw*0.4, -240, 40, 240, 16); ctx.fill()
            setc(ctx, hexc('#2A1E16')); rrect(ctx, lx - 24 + sw, -26, 48, 28, 8); ctx.fill()
    # tail
    setc(ctx, mane); ctx.move_to(-195, -320); ctx.curve_to(-270, -290, -280, -180, -250, -130 + math.sin(t*4)*10)
    ctx.line_to(-222, -140); ctx.curve_to(-238, -220, -228, -280, -190, -285); ctx.close_path(); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -300, 210, 105); ctx.fill()
    if blanket:
        ctx.save(); ellipse(ctx, 0, -300, 210, 105); ctx.clip()
        setc(ctx, PURPLE); ctx.rectangle(-150, -420, 270, 190); ctx.fill()
        setc(ctx, GOLD); ctx.rectangle(-150, -250, 270, 18); ctx.fill(); ctx.rectangle(-150, -420, 14, 190); ctx.fill(); ctx.rectangle(106, -420, 14, 190); ctx.fill()
        ctx.restore()
    if toga:
        setc(ctx, hexc('#F4EFE4')); ctx.move_to(-170, -380); ctx.curve_to(-60, -420, 80, -420, 150, -370)
        ctx.line_to(120, -230); ctx.curve_to(40, -210, -100, -210, -160, -240); ctx.close_path(); ctx.fill()
        setc(ctx, PURPLE); ctx.set_line_width(22); ctx.move_to(150, -370); ctx.line_to(120, -230); ctx.stroke()
        ctx.move_to(-130, -390); ctx.line_to(60, -230); ctx.stroke()
    # neck + head (head pivots with nod)
    setc(ctx, c); ctx.move_to(120, -350); ctx.line_to(205, -500); ctx.line_to(275, -470); ctx.line_to(205, -255); ctx.close_path(); ctx.fill()
    setc(ctx, mane); ctx.move_to(118, -360); ctx.line_to(190, -505); ctx.line_to(222, -495); ctx.line_to(155, -340); ctx.close_path(); ctx.fill()
    if collar:
        ctx.save(); ctx.translate(205, -345); ctx.rotate(0.45)
        setc(ctx, GOLD); rrect(ctx, -70, -16, 140, 32, 14); ctx.fill()
        for k, gc in enumerate((hexc('#D9483B'), hexc('#4FA36B'), hexc('#3E7BD6'), hexc('#D9483B'))):
            setc(ctx, gc); circle(ctx, -45 + k*30, 0, 11); ctx.fill()
        if glint > 0:
            setc(ctx, (1, 1, 1, glint)); gx, gy = 20, -30
            ctx.move_to(gx, gy - 30); ctx.line_to(gx + 7, gy - 7); ctx.line_to(gx + 30, gy); ctx.line_to(gx + 7, gy + 7)
            ctx.line_to(gx, gy + 30); ctx.line_to(gx - 7, gy + 7); ctx.line_to(gx - 30, gy); ctx.line_to(gx - 7, gy - 7); ctx.close_path(); ctx.fill()
        ctx.restore()
    ctx.save(); ctx.translate(240, -495); ctx.rotate(0.45 + nod)
    setc(ctx, c); rrect(ctx, -50, -55, 190, 95, 42); ctx.fill()
    setc(ctx, d); ellipse(ctx, 118, 4, 36, 38); ctx.fill()                       # muzzle
    setc(ctx, hexc('#2A1E16')); ellipse(ctx, 128, -6, 7, 10); ctx.fill()           # nostril
    setc(ctx, c); ctx.move_to(-30, -50); ctx.line_to(-20, -110); ctx.line_to(10, -52); ctx.close_path(); ctx.fill()  # ear
    setc(ctx, mane); ctx.move_to(-45, -50); ctx.curve_to(-10, -95, 40, -80, 50, -50); ctx.close_path(); ctx.fill()   # forelock
    if sleep:
        setc(ctx, hexc('#2A1E16')); ctx.set_line_width(7); ctx.move_to(4, -12); ctx.curve_to(16, 0, 34, 0, 46, -12); ctx.stroke()
    else:
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 25, -14, 28, 30); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, 25 + look[0]*9, -14 + look[1]*9, 8); ctx.fill()
    if mouth > 0:
        setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 105, 34, 22, 6 + 14*mouth); ctx.fill()
    if sweat:
        setc(ctx, hexc('#7FC4F0')); ctx.move_to(-20, -60); ctx.curve_to(-34, -30, -30, -12, -18, -12); ctx.curve_to(-6, -12, -2, -30, -20, -60); ctx.fill()
    if wreath:
        setc(ctx, GOLD)
        for i in range(7):
            a = math.pi*(1.1 + 0.11*i); lx, ly = 40 + math.cos(a)*80, -40 + math.sin(a)*40
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(a + math.pi/2); ellipse(ctx, 0, 0, 9, 20); ctx.fill(); ctx.restore()
    ctx.restore()
    ctx.restore()

def bubble(ctx, x, y, w, h, txt, size, t_in, t, tail=(-1, 1)):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 40); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -w/2, -h/2, w, h, 40); ctx.fill()
    tx, ty = tail
    ctx.move_to(tx*w*0.15 - 30, h/2 - 2); ctx.line_to(tx*w*0.3, h/2 + 70*ty); ctx.line_to(tx*w*0.15 + 30, h/2 - 2); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, INK)
    ctx.restore()

def zzz(ctx, x, y, t):
    for k in range(3):
        ph = (t*0.7 + k/3) % 1.0
        ctext(ctx, x + ph*90 + k*10, y - ph*220, 'Z', 50 + 30*ph, (1, 1, 1, 1 - ph))

def column(ctx, x, base, h, w=70, col=MARBLE, dark=MARBLE2):
    setc(ctx, col); ctx.rectangle(x - w/2, base - h, w, h); ctx.fill()
    rrect(ctx, x - w/2 - 18, base - h - 30, w + 36, 34, 8); ctx.fill(); rrect(ctx, x - w/2 - 14, base - 26, w + 28, 26, 6); ctx.fill()
    setc(ctx, dark)
    for k in (-0.25, 0.05, 0.3): ctx.rectangle(x + k*w, base - h + 4, 6, h - 30); ctx.fill()

def temple(ctx, x, base, s, col=MARBLE, dark=MARBLE2, roof=TERRA):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, dark); ctx.rectangle(-330, -40, 660, 40); ctx.fill(); ctx.rectangle(-360, -10, 720, 30); ctx.fill()
    for cx in (-270, -150, -30, 90, 210): column(ctx, cx + 30, -40, 420, 64, col, dark)
    setc(ctx, col); ctx.rectangle(-320, -520, 640, 60); ctx.fill()
    setc(ctx, roof); ctx.move_to(-350, -520); ctx.line_to(0, -700); ctx.line_to(350, -520); ctx.close_path(); ctx.fill()
    setc(ctx, col); ctx.move_to(-270, -540); ctx.line_to(0, -670); ctx.line_to(270, -540); ctx.close_path(); ctx.fill()
    ctx.restore()

def cypress(ctx, x, base, h):
    setc(ctx, CYP); ellipse(ctx, x, base - h/2, h*0.14, h/2); ctx.fill()

def rome_bg(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F3E3BE'), night=False):
    if night:
        sky(ctx, NIGHT1, NIGHT2)
        setc(ctx, (1, 1, 0.9, 0.9))
        for i in range(26):
            sx = (i*137) % 1400 - 160; sy = (i*251) % 700 + 40
            circle(ctx, sx, sy, 3 + (i % 3)*1.5 + 0.8*math.sin(t*3 + i)); ctx.fill()
        setc(ctx, hexc('#F3EBC8')); circle(ctx, 820, 300, 80); ctx.fill(); setc(ctx, NIGHT1); circle(ctx, 855, 280, 72); ctx.fill()
        bcol, roof, ground = hexc('#5E5A70'), hexc('#6E3A3A'), hexc('#4A4652')
    else:
        sky(ctx, top, bot)
        bcol, roof, ground = hexc('#E8C9A0'), TERRA, hexc('#C9AE84')
    # hills and houses with red-tile roofs
    setc(ctx, hexc('#8FA86A') if not night else hexc('#34405A')); ctx.move_to(-800, 1000); ctx.curve_to(0, 820, 600, 860, 1900, 960); ctx.line_to(1900, 1400); ctx.line_to(-800, 1400); ctx.close_path(); ctx.fill()
    temple(ctx, 560, 1080, 0.75, col=MARBLE if not night else hexc('#8A88A0'), dark=MARBLE2 if not night else hexc('#6E6C86'), roof=roof)
    for i, (hx, w, h) in enumerate(((-220, 340, 360), (860, 380, 320), (1150, 300, 420))):
        setc(ctx, bcol); ctx.rectangle(hx, 1300 - h, w, h); ctx.fill()
        setc(ctx, roof); ctx.move_to(hx - 24, 1300 - h); ctx.line_to(hx + w/2, 1300 - h - 90); ctx.line_to(hx + w + 24, 1300 - h); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F2D27A') if night else hexc('#5A3420'))
        for k in range(2): rrect(ctx, hx + 50 + k*(w - 150), 1300 - h + 80, 60, 90, 20); ctx.fill()
    for (cx, h) in ((60, 380), (180, 300), (1000, 340)): cypress(ctx, cx, 1300, h)
    setc(ctx, ground); ctx.rectangle(-800, 1300, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#B79A72') if not night else hexc('#3E3A46'))
    for r in range(10):
        for i in range(-8, 22):
            rrect(ctx, i*120 + (r % 2)*60, 1320 + r*72, 96, 50, 18); ctx.fill()

def stable_bg(ctx, t, marble_k=1.0):
    setc(ctx, hexc('#C9B79A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    if marble_k > 0:
        ctx.save(); ctx.rectangle(-800, 1400 - 1800*marble_k, 2700, 1800*marble_k); ctx.clip()
        setc(ctx, MARBLE); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
        setc(ctx, VEIN); ctx.set_line_width(5)
        for i in range(9):
            x0 = -200 + i*170
            ctx.move_to(x0, 150); ctx.curve_to(x0 + 80, 450, x0 - 60, 800, x0 + 40, 1300); ctx.stroke()
        ctx.restore()
    setc(ctx, MARBLE2 if marble_k > 0.5 else hexc('#B8A68A'))
    ctx.new_path(); ctx.move_to(130, 1400); ctx.line_to(130, 620); ctx.arc(540, 620, 410, math.pi, 2*math.pi); ctx.line_to(950, 1400)
    ctx.line_to(890, 1400); ctx.line_to(890, 620); ctx.arc_negative(540, 620, 350, 2*math.pi, math.pi); ctx.line_to(190, 1400); ctx.close_path(); ctx.fill()
    if marble_k > 0.5:
        setc(ctx, GOLD); rrect(ctx, 400, 150, 280, 70, 20); ctx.fill()
        ctext(ctx, 540, 203, 'INCITATVS', 40, hexc('#5A3420'))
    for cx in (60, 1020): column(ctx, cx, 1400, 1250, 100)
    setc(ctx, hexc('#8E7A5E')); ctx.rectangle(-800, 1400, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#D9B86A'))   # straw
    for i in range(40):
        sx = (i*97) % 1300 - 100; sy = 1420 + (i*53) % 300
        ctx.save(); ctx.translate(sx, sy); ctx.rotate((i % 5 - 2)*0.3); ctx.rectangle(-30, -3, 60, 6); ctx.fill(); ctx.restore()

def manger(ctx, x, base, s, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, base); ctx.scale(s*k, s*k)
    setc(ctx, IVORY2); rrect(ctx, -170, -30, 340, 30, 8); ctx.fill()
    setc(ctx, IVORY); ctx.move_to(-200, -220); ctx.line_to(200, -220); ctx.line_to(160, -30); ctx.line_to(-160, -30); ctx.close_path(); ctx.fill()
    setc(ctx, IVORY2)
    for i in range(-2, 3): ctx.rectangle(i*60 - 6, -200, 12, 160); ctx.fill()
    setc(ctx, hexc('#D9B86A')); ctx.move_to(-190, -220); ctx.curve_to(-100, -290, 100, -290, 190, -220); ctx.close_path(); ctx.fill()
    ctx.restore()

def table(ctx, x0, x1, top_y):
    setc(ctx, (0, 0, 0, 0.15)); ctx.rectangle(x0 + 10, top_y + 14, x1 - x0, 40); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(x0, top_y, x1 - x0, 300); ctx.fill()
    setc(ctx, hexc('#B23A3A')); ctx.rectangle(x0, top_y + 40, x1 - x0, 16); ctx.fill()
    setc(ctx, hexc('#E3DCCB'))
    for i in range(int((x1 - x0)/80)): ctx.rectangle(x0 + i*80 + 30, top_y + 70, 8, 230); ctx.fill()

def bowl(ctx, x, y, s, glint=0.0, gold=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if gold:
        setc(ctx, hexc('#F4D35E'))
        for (dx, dy) in ((-50, -30), (-20, -44), (10, -36), (40, -42), (60, -28), (-70, -20), (25, -22), (-30, -18)):
            ellipse(ctx, dx, dy, 12, 8); ctx.fill()
    setc(ctx, GOLD); ctx.new_path(); ctx.move_to(-100, -20); ctx.curve_to(-90, 50, 90, 50, 100, -20); ctx.close_path(); ctx.fill()
    if glint > 0:
        setc(ctx, (1, 1, 1, glint)); gx, gy = 60, -70
        ctx.move_to(gx, gy - 30); ctx.line_to(gx + 7, gy - 7); ctx.line_to(gx + 30, gy); ctx.line_to(gx + 7, gy + 7)
        ctx.line_to(gx, gy + 30); ctx.line_to(gx - 7, gy + 7); ctx.line_to(gx - 30, gy); ctx.line_to(gx - 7, gy - 7); ctx.close_path(); ctx.fill()
    ctx.restore()

def goblet(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.move_to(-40, -90); ctx.curve_to(-40, -20, 40, -20, 40, -90); ctx.close_path(); ctx.fill()
    ctx.rectangle(-7, -40, 14, 60); ctx.fill(); ellipse(ctx, 0, 22, 30, 9); ctx.fill()
    setc(ctx, hexc('#7A1E2E')); ellipse(ctx, 0, -88, 38, 8); ctx.fill()
    ctx.restore()

def scroll_h(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#F1E3C0')); ctx.rectangle(-110, -150, 220, 300); ctx.fill()
    setc(ctx, hexc('#C9A86A')); rrect(ctx, -130, -175, 260, 40, 20); ctx.fill(); rrect(ctx, -130, 135, 260, 40, 20); ctx.fill()
    setc(ctx, hexc('#8A7A60'))
    for i in range(6): ctx.rectangle(-80, -110 + i*40, 160 - (i % 3)*30, 10); ctx.fill()
    ctx.restore()

def throne(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, GOLD); rrect(ctx, -170, -620, 340, 620, 30); ctx.fill()
    setc(ctx, PURPLE); rrect(ctx, -130, -580, 260, 420, 24); ctx.fill()
    setc(ctx, hexc('#B8902E')); rrect(ctx, -200, -260, 400, 80, 20); ctx.fill(); ctx.rectangle(-180, -180, 40, 180); ctx.fill(); ctx.rectangle(140, -180, 40, 180); ctx.fill()
    ctx.restore()

def senate_bg(ctx, t, tint=None):
    setc(ctx, hexc('#D8C6A6')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#C4B08C'))
    for i in range(-4, 12): ctx.rectangle(i*180, -400, 90, 1700); ctx.fill()
    for cx in (-40, 300, 780, 1120): column(ctx, cx, 1250, 1100, 110)
    setc(ctx, hexc('#A68A64')); ctx.rectangle(-800, 1250, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#B79A72'))
    for r in range(8):
        for i in range(-8, 22): ctx.rectangle(i*140 + (r % 2)*70, 1270 + r*90, 120, 70); ctx.fill()
    if tint: setc(ctx, tint); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()

def rays(ctx, t, base=hexc('#2E3A3A'), col=(0.96, 0.75, 0.24)):
    setc(ctx, base); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    for i in range(18):
        a = i/18*2*math.pi + t*0.3
        setc(ctx, col + (0.10 if i % 2 else 0.04,))
        ctx.move_to(540, 900); ctx.line_to(540 + math.cos(a)*1900, 900 + math.sin(a)*1900); ctx.line_to(540 + math.cos(a + 0.17)*1900, 900 + math.sin(a + 0.17)*1900); ctx.close_path(); ctx.fill()

def shh_pose(): return dict(ra=(160, 70), brow=0.8, mouth=0.15)

# ---------- scenes (times = transcript + 0.4) ----------
def s1(ctx, t):  # hook 0-5.7: emperor almost made his horse a consul
    cam(ctx, lerp(1.02, 1.12, smooth(t/5.7)), 540, 1000, t, 1 + 6*bump(t, 4.25, 0.5))
    rays(ctx, t, base=hexc('#8E3B36'))
    throne(ctx, 330, 1640, 0.85)
    caligula(ctx, 330, 1640, 0.62, look=(1, -0.2), smile=0.7 if t < 2.7 else 0, mouth=0.05 if t < 2.7 else mtalk(t, 2.7, 4.2),
             brow=0.3, la=(15, 10), ra=(120, 20) if t > 2.7 else (15, -10))
    surprised = t > 4.25
    steed(ctx, 760, 1680, 0.7, t, flip=-1, toga=t > 2.8, wreath=t > 2.8, look=(-1, -0.3), mouth=0.4 if surprised else 0, sweat=surprised)
    big_card(ctx, 540, 380, 'КОНСУЛ...', 2.8, t, bg=WHITE, fg=INK, size=90, rot=-0.03)
    big_card(ctx, 540, 600, 'КОНЬ?!', 3.86, t, bg=RED, fg=WHITE, size=100, rot=0.04)

def s2(ctx, t):  # Rome, 1st century; Caligula loved his horse Incitatus 5.7-10.25
    cam(ctx, lerp(1.0, 1.08, smooth((t - 5.7)/4.55)), 540, 1000, t, 1 + 6*bump(t, 9.5, 0.4))
    rome_bg(ctx, t)
    k = smooth((t - 6.9)/1.0)
    cx = lerp(-300, 330, k)
    caligula(ctx, cx, 1700, 0.5, look=(1, -0.3), smile=0.8, la=(15, 10), ra=(70, 40))
    steed(ctx, cx + 420, 1720, 0.55, t, flip=-1, walk=1 - smooth((t - 7.9)/0.3), look=(-1, -0.2), nod=0.08*math.sin(t*5))
    if t > 8.5:   # hearts: he adores him
        for i in range(3):
            ph = ((t - 8.5)*0.8 + i/3) % 1
            setc(ctx, (0.85, 0.28, 0.25, 1 - ph)); hx, hy = cx + 220 + i*40, 980 - ph*250
            ctx.save(); ctx.translate(hx, hy); ctx.scale(1.2, 1.2); ctx.move_to(0, 18); ctx.curve_to(-40, -10, -20, -40, 0, -20); ctx.curve_to(20, -40, 40, -10, 0, 18); ctx.fill(); ctx.restore()
    tag_card(ctx, 70, 230, 600, 'РИМ', 'I век н. э.', hexc('#8E3B36'), 5.76, t, col2=RED, icon='Р')
    big_card(ctx, 540, 560, 'КАЛИГУЛА', 7.46, t, bg=YELLOW, fg=INK, size=84, rot=-0.03)
    big_card(ctx, 540, 760, 'ИНЦИТАТ', 9.5, t, bg=WHITE, fg=RED, size=84, rot=0.03)

STABLE_CARDS = [(10.9, 'МРАМОР', WHITE, INK), (12.28, 'СЛОНОВАЯ КОСТЬ', IVORY, INK), (13.84, 'ПУРПУР', PURPLE, WHITE), (15.02, 'КАМНИ', YELLOW, INK)]
def s3(ctx, t):  # marble stall, ivory manger, purple blankets, jewelled collar 10.25-16.95
    cam(ctx, lerp(1.0, 1.08, smooth((t - 10.25)/6.7)), 540, 1000, t, 1 + 5*bump(t, 15.02, 0.4))
    stable_bg(ctx, t, marble_k=smooth((t - 10.9)/0.5))
    manger(ctx, 830, 1400, 1.0, back_out((t - 12.28)/0.35) if t > 12.28 else 0)
    steed(ctx, 380, 1400, 1.0, t, blanket=t > 13.84, collar=t > 15.02, glint=max(0, math.sin((t - 15.02)*5)) if t > 15.02 else 0,
          look=(1, -0.3), nod=0.06*math.sin(t*3))
    cur = [c for c in STABLE_CARDS if t >= c[0]]
    if cur:
        t0, txt, bg, fg = cur[-1]
        big_card(ctx, 540, 400, txt, t0, t, bg=bg, fg=fg, size=86, rot=-0.03 if len(cur) % 2 else 0.03)

def s4(ctx, t):  # own house, servants, guests invited in the horse's name 16.95-21.3
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.95)/4.35)), 540, 1000, t, 1 + 6*bump(t, 20.22, 0.5))
    senate_bg(ctx, t)
    setc(ctx, PURPLE); ctx.move_to(-100, 150); ctx.line_to(1180, 150); ctx.line_to(1180, 230); ctx.curve_to(800, 320, 280, 320, -100, 230); ctx.close_path(); ctx.fill()  # drapery
    steed(ctx, 540, 1360, 0.55, t, blanket=True, collar=True, look=(0, 0.3), nod=0.05*math.sin(t*2))
    for i, (gx, o) in enumerate(((140, SEN1), (920, SEN2))):   # guests
        senator(ctx, gx, 1720, 0.44, o, flip=1 if gx < 540 else -1, look=(1 if gx < 540 else -1, -0.3),
                brow=0.7, mouth=0.5 if t > 20.22 else 0.05, sweat=t > 20.22, la=(15, 10), ra=(15, -10))
    table(ctx, 200, 880, 1420)
    bowl(ctx, 540, 1430, 0.7, gold=False)
    # servants bring plates (slaves of the horse)
    if t > 18.46:
        k = smooth((t - 18.46)/0.6)
        for i, (sx, o) in enumerate(((lerp(-200, 330, k), SLAVE), (lerp(1280, 760, k), SLAVE2))):
            fl = 1 if i == 0 else -1
            person(ctx, sx, 1260, 0.32, o, dict(flip=fl, look=(fl, 0), ra=(120, 40), la=(15, 10), smile=0.4))
            px, py = hand_pos(sx, 1260, 0.32, 1, (120, 40), fl); bowl(ctx, px, py - 10, 0.35, gold=False)
    big_card(ctx, 540, 380, 'СВОЙ ДОМ', 17.9, t, bg=WHITE, fg=INK, size=90, rot=-0.03)
    big_card(ctx, 540, 580, 'ОТ ИМЕНИ КОНЯ!', 20.22, t, bg=RED, fg=WHITE, size=80, rot=0.03)

def s5(ctx, t):  # before races soldiers demand silence from the whole neighbourhood 21.3-24.85
    cam(ctx, lerp(1.0, 1.07, smooth((t - 21.3)/3.55)), 540, 1000, t, 1 + 5*bump(t, 24.04, 0.4))
    rome_bg(ctx, t, night=True)
    for i, (cx, o) in enumerate(((140, CIT1), (330, CIT2))):   # townsfolk startled
        person(ctx, cx, 1640, 0.4, o, dict(look=(1, 0), brow=0.8, mouth=0.0 if t > 24.04 else 0.4, sweat=True, la=(150, 30) if t < 24.04 else (15, 10), ra=(150, 30) if t < 24.04 else (15, -10)))
    for i, sx in enumerate((700, 900)):
        soldier(ctx, sx, 1660, 0.46, flip=-1, look=(-1, 0), **(shh_pose() if t > 22.3 else dict(brow=0.6)))
    big_card(ctx, 540, 380, 'ТИШИНА!', 24.04, t, bg=hexc('#2A2A30'), fg=WHITE, size=100, rot=-0.04)

def s6(ctx, t):  # so Incitatus could sleep 24.85-26.6
    cam(ctx, lerp(1.0, 1.06, smooth((t - 24.85)/1.75)), 540, 1000, t, 0)
    stable_bg(ctx, t)
    setc(ctx, (0.1, 0.12, 0.25, 0.55)); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    manger(ctx, 830, 1400, 1.0)
    steed(ctx, 380, 1400, 1.0, t, blanket=True, collar=True, sleep=True, nod=0.12)
    zzz(ctx, 760, 760, t)
    big_card(ctx, 540, 420, 'ТСС!', 25.2, t, bg=WHITE, fg=INK, size=110, rot=0.04)

def s7(ctx, t):  # dinner: golden barley, drinks to his health 26.6-31.25
    cam(ctx, lerp(1.0, 1.07, smooth((t - 26.6)/4.65)), 540, 1000, t, 1 + 5*bump(t, 28.66, 0.4))
    senate_bg(ctx, t, tint=(0.9, 0.55, 0.2, 0.12))
    cheers = t > 29.98
    caligula(ctx, 280, 1500, 0.5, look=(1, -0.2), smile=0.8 if not (27.0 < t < 29.0) else 0, mouth=mtalk(t, 27.0, 29.0),
             la=(15, 10), ra=(150, 30) if cheers else (60, 60))
    steed(ctx, 720, 1500, 0.5, t, flip=-1, blanket=True, collar=True, look=(-0.5, 0.5) if t < 29.9 else (-1, -0.2), mouth=0.3*abs(math.sin(t*8)) if 28.6 < t < 29.9 else 0)
    table(ctx, 60, 1020, 1380)
    bowl(ctx, 640, 1390, 0.8, glint=max(0, math.sin((t - 28.66)*5)) if t > 28.66 else 0, gold=t > 28.66)
    if cheers:
        gx, gy = hand_pos(280, 1500, 0.5, 1, (150, 30)); goblet(ctx, gx, gy + 10, 0.8)
    else:
        goblet(ctx, 330, 1385, 0.8)
    big_card(ctx, 540, 380, 'УЖИН', 27.72, t, bg=WHITE, fg=INK, size=90, rot=-0.03)
    big_card(ctx, 540, 580, 'ЗОЛОТОЙ ЯЧМЕНЬ', 28.66, t, bg=YELLOW, fg=INK, size=76, rot=0.03)
    bubble(ctx, 330, 860, 520, 140, 'ЗА ЗДОРОВЬЕ!', 60, 29.98, t, tail=(-0.3, 1))

def s8(ctx, t):  # then promised to make the horse consul 31.25-34.1
    boom = 33.32
    cam(ctx, lerp(1.0, 1.1, smooth((t - 31.25)/2.85)), 540, 1000, t, 1 + 12*bump(t, boom, 0.6))
    senate_bg(ctx, t)
    for i, (gx, o) in enumerate(((120, SEN1), (300, SEN3), (800, SEN2), (980, SEN1))):
        shock = t > boom
        senator(ctx, gx, 1760, 0.4, o, flip=1 if gx < 540 else -1, look=(1 if gx < 540 else -1, -0.5),
                brow=0.9 if shock else 0.3, mouth=0.7 if shock else 0.05, sweat=shock, la=(150, 30) if shock else (15, 10), ra=(150, 30) if shock else (15, -10))
    caligula(ctx, 330, 1420, 0.45, look=(1, -0.2), mouth=mtalk(t, 31.25, 33.9), brow=0.4, la=(15, 10), ra=(150, 10) if t > 32.5 else (60, 60))
    steed(ctx, 730, 1440, 0.5, t, flip=-1, toga=t > boom, wreath=t > boom, look=(-1, -0.3), nod=0.05*math.sin(t*3))
    big_card(ctx, 540, 380, 'ОБЕЩАЛ...', 31.66, t, bg=WHITE, fg=INK, size=86, rot=-0.03)
    big_card(ctx, 540, 600, 'КОНЯ — В КОНСУЛЫ!', boom, t, bg=RED, fg=WHITE, size=72, rot=0.03)

def s9(ctx, t):  # didn't manage: Caligula was killed 34.1-36.05
    cam(ctx, lerp(1.0, 1.08, smooth((t - 34.1)/1.95)), 540, 1000, t, 1 + 8*bump(t, 35.36, 0.5))
    rays(ctx, t, base=hexc('#3A2A2E'), col=(0.85, 0.3, 0.25))
    throne(ctx, 420, 1600, 0.85)
    fall = smooth((t - 35.36)/0.6)
    ctx.save(); ctx.translate(420, lerp(980, 1560, fall)); ctx.rotate(fall*0.8)
    laurel(ctx, 0, 40, 1.2); ctx.restore()
    steed(ctx, 870, 1420, 0.42, t, flip=-1, blanket=True, look=(-1, -0.4), sweat=True, mouth=0.3)
    big_card(ctx, 540, 380, 'НЕ УСПЕЛ', 34.1, t, bg=WHITE, fg=INK, size=90, rot=-0.03)
    big_card(ctx, 540, 600, 'УБИТ', 35.36, t, bg=RED, fg=WHITE, size=100, rot=0.04)

def s10(ctx, t):  # historians: it was mockery of the senate 36.05-38.55
    cam(ctx, lerp(1.0, 1.07, smooth((t - 36.05)/2.5)), 540, 1000, t, 1 + 5*bump(t, 37.98, 0.4))
    senate_bg(ctx, t)
    person(ctx, 250, 1720, 0.5, HIST, dict(look=(1, -0.2), mouth=mtalk(t, 36.1, 38.4), brow=0.4, la=(95, 40), ra=(15, -10)))
    sx, sy = hand_pos(250, 1720, 0.5, -1, (95, 40)); scroll_h(ctx, sx + 20, sy - 40, 0.45)
    for i, (gx, o) in enumerate(((680, SEN1), (900, SEN2))):
        senator(ctx, gx, 1600, 0.36, o, flip=-1, look=(-1, 0), brow=0.9, mouth=0.4, sweat=True, la=(15, 10), ra=(15, -10))
    big_card(ctx, 540, 380, 'ИЗДЁВКА', 37.42, t, bg=YELLOW, fg=INK, size=96, rot=-0.03)
    big_card(ctx, 540, 600, 'НАД СЕНАТОМ', 37.98, t, bg=WHITE, fg=RED, size=84, rot=0.03)

def s11(ctx, t):  # ending 38.55-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 38.55)/2.0)), 540, 1000, t, 1)
    rome_bg(ctx, t, top=hexc('#E39A6A'), bot=hexc('#F4D69A'))
    steed(ctx, 560, 1720, 0.62, t, blanket=True, collar=True, wreath=True, look=(-1, 0), nod=0.06*math.sin(t*4))
    big_card(ctx, 540, 420, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 38.6, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 5.7, s1), (5.7, 10.25, s2), (10.25, 16.95, s3), (16.95, 21.3, s4), (21.3, 24.85, s5), (24.85, 26.6, s6),
          (26.6, 31.25, s7), (31.25, 34.1, s8), (34.1, 36.05, s9), (36.05, 38.55, s10), (38.55, DUR + 0.1, s11)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
