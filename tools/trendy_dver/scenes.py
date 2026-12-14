
# ================= «Почему забываешь, зачем пришёл» — scenes =================
KEYS = {'ЗАБЫЛ,', 'ДВЕРЬ.', 'ЭПИЗОДЫ,', 'ГРАНИЦА.', 'ПРОШЛОЙ', 'СЦЕНЕ.', '2011', 'РАДВАНСКИ', 'НОТР-ДАМ', 'ДВЕРЬ',
        'ЧАЩЕ,', 'ПОВОРОТ.', '2021', 'СРАБОТАЛА.', 'СЧИТАТЬ', 'ПЕРЕГРУЖЕНА.', 'ДЕСЯТИ', 'ПОРОГЕ?', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
BRAIN = hexc('#F08AA0'); BRAIN2 = hexc('#C96A80')
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
WOOD = hexc('#8A5A35'); WOOD2 = hexc('#6B4429')
FLOOR_Y = 1380
DOOR_X0, DOOR_X1, DOOR_TOP = 515, 565, 700

def key_icon(ctx, x, y, s, col=YELLOW, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.5)
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(16); circle(ctx, -40, 0, 28); ctx.stroke()
    rrect(ctx, -14, -9, 96, 18, 6); ctx.fill()
    rrect(ctx, 52, 6, 14, 26, 4); ctx.fill(); rrect(ctx, 72, 6, 12, 20, 4); ctx.fill()
    ctx.restore()

def thought(ctx, x, y, r, k, a=1.0, icon=True, tail=None):
    """thought bubble centred at (x,y); tail goes toward 'tail' point"""
    if k <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.25*a))
    for dx, dy, rr in ((-0.55, 0.05, 0.55), (0, -0.25, 0.65), (0.55, 0.05, 0.55), (0, 0.25, 0.6)):
        circle(ctx, dx*r + 8, dy*r + 12, rr*r); ctx.fill()
    setc(ctx, WHITE[:3] + (a,))
    for dx, dy, rr in ((-0.55, 0.05, 0.55), (0, -0.25, 0.65), (0.55, 0.05, 0.55), (0, 0.25, 0.6)):
        circle(ctx, dx*r, dy*r, rr*r); ctx.fill()
    if tail:
        tx, ty = (tail[0] - x)/k, (tail[1] - y)/k
        for i, f in enumerate((0.55, 0.78)):
            circle(ctx, tx*f, ty*f, r*(0.16 - 0.05*i)); ctx.fill()
    if icon: key_icon(ctx, 0, 0, r/110, YELLOW, a)
    ctx.restore()

def puff(ctx, x, y, t0, t, n=10, col=WHITE):
    d = t - t0
    if d < 0 or d > 0.6: return
    rnd = random.Random(7)
    for i in range(n):
        ang = i*2*math.pi/n + rnd.uniform(-0.2, 0.2); rr = 40 + 220*smooth(d/0.5)
        setc(ctx, col[:3] + (1 - d/0.6,)); circle(ctx, x + math.cos(ang)*rr, y + math.sin(ang)*rr, 26*(1 - d/0.6) + 4); ctx.fill()

def two_rooms(ctx, glow=0.0, dim_left=0.0):
    setc(ctx, hexc('#3B3350')); ctx.rectangle(-900, -400, DOOR_X0 + 900, 2800); ctx.fill()
    setc(ctx, hexc('#2F4A55')); ctx.rectangle(DOOR_X1, -400, 2000, 2800); ctx.fill()
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-900, FLOOR_Y, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#22303A')); ctx.rectangle(DOOR_X1, FLOOR_Y, 2000, 1200); ctx.fill()
    # left room: lamp + picture
    g = cairo.RadialGradient(170, 330, 0, 170, 330, 420); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.22); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.rectangle(-900, -400, DOOR_X0 + 900, 2800); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ctx.rectangle(166, -400, 8, 660); ctx.fill()
    setc(ctx, YELLOW); ctx.move_to(110, 330); ctx.line_to(230, 330); ctx.line_to(200, 260); ctx.line_to(140, 260); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2438')); rrect(ctx, 290, 520, 150, 120, 12); ctx.fill()
    setc(ctx, hexc('#B5654A')); rrect(ctx, 304, 534, 122, 92, 8); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 390, 560, 14); ctx.fill()
    # right room: window with moon + shelf
    setc(ctx, hexc('#22303A')); rrect(ctx, 740, 300, 260, 330, 26); ctx.fill()
    setc(ctx, hexc('#1E2A4A')); rrect(ctx, 758, 318, 224, 294, 18); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 920, 390, 30); ctx.fill()
    setc(ctx, hexc('#1E2A4A')); circle(ctx, 934, 380, 26); ctx.fill()
    setc(ctx, WOOD2); rrect(ctx, 760, 820, 240, 18, 6); ctx.fill()
    setc(ctx, GREEN); circle(ctx, 810, 785, 34); ctx.fill(); setc(ctx, hexc('#B5654A')); rrect(ctx, 790, 790, 40, 32, 6); ctx.fill()
    setc(ctx, BLUE); rrect(ctx, 880, 750, 30, 70, 6); ctx.fill(); setc(ctx, ORANGE); rrect(ctx, 918, 770, 30, 50, 6); ctx.fill()
    if dim_left > 0:
        setc(ctx, (0.05, 0.04, 0.08, 0.55*dim_left)); ctx.rectangle(-900, -400, DOOR_X0 + 900, 2800); ctx.fill()
    # dividing wall with the doorway
    setc(ctx, hexc('#1B1724')); ctx.rectangle(DOOR_X0 - 10, -400, DOOR_X1 - DOOR_X0 + 20, DOOR_TOP + 400); ctx.fill()
    setc(ctx, WOOD); ctx.rectangle(DOOR_X0 - 22, DOOR_TOP - 22, DOOR_X1 - DOOR_X0 + 44, 26); ctx.fill()
    if glow > 0:
        g = cairo.RadialGradient(540, 1040, 0, 540, 1040, 420)
        g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.45*glow); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
        ctx.set_source(g); ctx.rectangle(0, 500, 1080, 1100); ctx.fill()
    # door leaf swung open into the right room
    setc(ctx, WOOD); ctx.move_to(DOOR_X1 + 4, DOOR_TOP + 4); ctx.line_to(DOOR_X1 + 120, DOOR_TOP + 50)
    ctx.line_to(DOOR_X1 + 120, FLOOR_Y - 30); ctx.line_to(DOOR_X1 + 4, FLOOR_Y); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD2); ctx.move_to(DOOR_X1 + 30, DOOR_TOP + 90); ctx.line_to(DOOR_X1 + 96, DOOR_TOP + 120)
    ctx.line_to(DOOR_X1 + 96, 960); ctx.line_to(DOOR_X1 + 30, 960); ctx.close_path(); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, DOOR_X1 + 100, 1060, 10); ctx.fill()

def walk_x(t, t0, t1, x0, x1): return lerp(x0, x1, smooth((t - t0)/(t1 - t0)))
def walking(t, t0, t1): return t0 < t < t1
def hero_at(ctx, x, t, s=0.72, moving=False, pose=None, outfit=HERO):
    bob = -abs(math.sin(t*9))*14 if moving else 0
    rot = 0.05*math.sin(t*9) if moving else 0
    ctx.save(); ctx.translate(x, FLOOR_Y + bob); ctx.rotate(rot)
    pp = dict(la=(20, 15), ra=(20, 15))
    if moving: pp.update(la=(20 + 25*math.sin(t*9), 10), ra=(20 - 25*math.sin(t*9), 10))
    if pose: pp.update(pose)
    person(ctx, 0, 0, s, outfit, pp)
    ctx.restore()
    return x, FLOOR_Y - 830*s + bob  # head top

def qmark(ctx, x, y, s, k, col=YELLOW):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k*s, k*s)
    mtext(ctx, '?', 4, 8, 200, (0, 0, 0, 0.3)); mtext(ctx, '?', 0, 0, 200, col)
    ctx.restore()

def check(ctx, x, y, s, k, col=GREEN):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, col); circle(ctx, 0, 0, 80); ctx.fill()
    setc(ctx, WHITE); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-38, 2); ctx.line_to(-10, 32); ctx.line_to(40, -28); ctx.stroke()
    ctx.restore()

def xcross(ctx, x, y, s, k, col=RED):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, col); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-50, -50); ctx.line_to(50, 50); ctx.stroke(); ctx.move_to(50, -50); ctx.line_to(-50, 50); ctx.stroke()
    ctx.restore()

# ---------- s1: hook — walks into the room, the thought pops ----------
def s1(ctx, t):
    cam(ctx, 1.0 + 0.012*t, 540, 960, t)
    two_rooms(ctx, glow=smooth((t - T('дверь') + 0.1)/0.3)*(0.6 + 0.4*math.sin(t*8)) if t > T('дверь') - 0.1 else 0)
    t0, t1 = 0.0, T('забыл') - 0.05
    x, top = hero_at(ctx, walk_x(t, t0, t1, 230, 800), t, moving=walking(t, t0, t1),
                     pose=dict(look=(-0.6, -0.4), brow=0.6, mouth=0.4) if t > T('забыл') else dict(smile=0.4, look=(1, 0)))
    if t < T('забыл'):
        thought(ctx, x - 150, top - 150, 110, popin(t, 0.15), tail=(x - 40, top + 10))
    puff(ctx, x - 150, top - 150, T('забыл'), t)
    if t > T('зачем') - 0.1:
        qmark(ctx, x + 10, top - 60, 1.0, popin(t, T('зачем') - 0.1))
    if t > T('дверь') - 0.05:
        label(ctx, 540, 380, 'ВИНОВАТА ДВЕРЬ', RED, T('дверь') - 0.05, t, 64, 540, 680)

# ---------- s2: the brain cuts life into scenes ----------
def s2(ctx, t):
    t0 = SC[1]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    brain(ctx, 540, 640, 1.7, t)
    # scissors cut marks + film strip
    off = (t - t0)*160
    y0 = 1010; fh = 300; fw = 300
    setc(ctx, hexc('#1B1724')); ctx.rectangle(-100, y0 - 40, 1300, fh + 80); ctx.fill()
    setc(ctx, hexc('#3B3350'))
    for i in range(-2, 30):
        xx = i*60 - off % 60
        rrect(ctx, xx, y0 - 28, 30, 18, 4); ctx.fill(); rrect(ctx, xx, y0 + fh + 10, 30, 18, 4); ctx.fill()
    pal = [hexc('#B5654A'), hexc('#2F4A55'), hexc('#5E7F9C'), hexc('#4FA36B'), hexc('#8A5A35')]
    for i in range(-1, 6):
        fx = 80 + i*(fw + 50) - off % (fw + 50)
        k = int((off + 80 - fx)//(fw + 50)) if False else i + int(off//(fw + 50))
        setc(ctx, pal[k % len(pal)]); rrect(ctx, fx, y0, fw, fh, 14); ctx.fill()
        # tiny scene: a figure in each frame
        setc(ctx, SKIN); circle(ctx, fx + fw/2, y0 + 110, 40); ctx.fill()
        setc(ctx, hexc('#2A1A12')); ctx.new_path(); ctx.arc(fx + fw/2, y0 + 100, 42, math.pi, 2*math.pi); ctx.fill()
        setc(ctx, HERO['top']); rrect(ctx, fx + fw/2 - 50, y0 + 155, 100, 110, 30); ctx.fill()
        setc(ctx, WHITE); mtext(ctx, str(k % 9 + 1), fx + 40, y0 + 60, 46, WHITE)
        # cut line between frames
        if t > T('эпизоды') - 0.1:
            ctx.set_dash([16, 12]); setc(ctx, YELLOW); ctx.set_line_width(8)
            ctx.move_to(fx + fw + 25, y0 - 50); ctx.line_to(fx + fw + 25, y0 + fh + 50); ctx.stroke(); ctx.set_dash([])
    pop_card(ctx, 540, 250, 880, 190, T('эпизоды') - 0.15, t, 'ЖИЗНЬ = ЭПИЗОДЫ', hexc('#2E4A6B'), size1=78)

# ---------- s3: doorway = boundary between scenes ----------
def s3(ctx, t):
    t0 = SC[2]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx, glow=0.5 if t > T('граница') else 0, dim_left=smooth((t - T('закончилась'))/0.4))
    hero_at(ctx, 250, t, pose=dict(look=(1, 0), smile=0.3))
    if t > T('граница') - 0.1:
        k = smooth((t - T('граница') + 0.1)/0.35)
        ctx.set_dash([26, 16]); setc(ctx, YELLOW); ctx.set_line_width(12)
        ctx.move_to(540, 420); ctx.line_to(540, 420 + (FLOOR_Y - 420)*k); ctx.stroke(); ctx.set_dash([])
        label(ctx, 540, 330, 'ГРАНИЦА', RED, T('граница') - 0.1, t, 66)
    if t > T('старая') - 0.1:
        label(ctx, 260, 520, 'СЦЕНА 1', GREY if t > T('закончилась') else hexc('#2E4A6B'), T('старая') - 0.1, t, 50)
        if t > T('закончилась'):
            k = smooth((t - T('закончилась'))/0.25)
            setc(ctx, RED); ctx.set_line_width(10); ctx.move_to(150, 515); ctx.line_to(150 + 220*k, 515); ctx.stroke()
    if t > T('начинается') - 0.1:
        label(ctx, 820, 520, 'СЦЕНА 2', GREEN, T('начинается') - 0.1, t, 50)

# ---------- s4: walks through — the thought stays behind ----------
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx)
    w0, w1 = T('нёс') - 0.2, T('остаётся') + 0.25
    moving = walking(t, w0, w1)
    look_back = t > T('остаётся') + 0.3
    x, top = hero_at(ctx, walk_x(t, w0, w1, 250, 820), t, moving=moving,
                     pose=dict(look=(-1, -0.3), brow=0.6, mouth=0.4) if look_back else dict(look=(1, 0), smile=0.3))
    bx, by = 260, 420
    tail = (x - 40, top + 10) if t < w0 + 0.2 else None
    thought(ctx, bx, by, 115, popin(t, t0), tail=tail)
    if look_back: qmark(ctx, x + 10, top - 60, 0.8, popin(t, T('остаётся') + 0.3))
    if t > T('прошлой') - 0.1:
        label(ctx, 260, 640, 'ОСТАЛАСЬ ТУТ', ORANGE, T('прошлой') - 0.1, t, 46)

# ---------- s5: 2011, Notre Dame ----------
def s5(ctx, t):
    t0 = SC[4]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E3A50', '#1F2636')
    # lab board
    setc(ctx, hexc('#24303F')); rrect(ctx, 90, 560, 900, 420, 30); ctx.fill()
    setc(ctx, hexc('#3B4C63')); rrect(ctx, 110, 580, 860, 380, 22); ctx.fill()
    # door icon + brain icon on board
    setc(ctx, WOOD); rrect(ctx, 220, 640, 150, 260, 10); ctx.fill(); setc(ctx, YELLOW); circle(ctx, 345, 780, 10); ctx.fill()
    arrow(ctx, 410, 770, 600, 770, WHITE, 16, popin(t, T('психолог')))
    brain(ctx, 780, 770, 0.8, t, 1.0)
    person(ctx, 540, FLOOR_Y, 0.62, SCI, dict(la=(25, 15), ra=(140, 40), smile=0.4, look=(-0.6, -0.4)))
    pop_card(ctx, 540, 250, 560, 190, t0 + 0.05, t, '2011', RED, size1=120)
    if t > T('радвански') - 0.1:
        label(ctx, 540, 1250, 'ГАБРИЭЛЬ РАДВАНСКИ', hexc('#2E4A6B'), T('радвански') - 0.2, t, 46)
    if t > T('нотр-дам') - 0.1:
        label(ctx, 540, 430, 'УНИВЕРСИТЕТ НОТР-ДАМ, США', hexc('#2E4A6B'), T('нотр-дам') - 0.1, t, 40)

# ---------- s6: the experiment — with a door vs without ----------
def mini_lane(ctx, t, y_floor, door, t0, t1, forget_t=None, ok_t=None):
    top = y_floor - 400
    setc(ctx, hexc('#3B3350')); rrect(ctx, 40, top, 1000, 400, 24); ctx.fill()
    setc(ctx, hexc('#2A2438')); rrect(ctx, 40, y_floor - 30, 1000, 60, 12); ctx.fill()
    if door:
        setc(ctx, hexc('#2F4A55')); ctx.rectangle(560, top, 480, 370); ctx.fill()
        setc(ctx, hexc('#1B1724')); ctx.rectangle(530, top, 40, 150); ctx.fill()
        setc(ctx, WOOD); ctx.rectangle(520, top + 140, 60, 16); ctx.fill()
        setc(ctx, WOOD); ctx.move_to(572, top + 156); ctx.line_to(620, top + 176); ctx.line_to(620, y_floor - 40); ctx.line_to(572, y_floor - 30); ctx.close_path(); ctx.fill()
    for tx in (130, 950):
        setc(ctx, WOOD2); rrect(ctx, tx - 60, y_floor - 120, 120, 20, 6); ctx.fill()
        rrect(ctx, tx - 50, y_floor - 100, 14, 70, 4); ctx.fill(); rrect(ctx, tx + 36, y_floor - 100, 14, 70, 4); ctx.fill()
    setc(ctx, ORANGE); rrect(ctx, 950 - 30, y_floor - 175, 60, 55, 8); ctx.fill()
    x = walk_x(t, t0, t1, 240, 830)
    mv = walking(t, t0, t1)
    ctx.save(); ctx.translate(x, y_floor - 30 - (abs(math.sin(t*9))*8 if mv else 0))
    person(ctx, 0, 0, 0.36, HERO, dict(look=(1, 0), smile=0.3) if not (forget_t and t > forget_t) else dict(look=(0, -0.5), brow=0.6, mouth=0.4))
    ctx.restore()
    # carried object: a blue box held above head
    if not (forget_t and t > forget_t):
        setc(ctx, BLUE); rrect(ctx, x - 30, y_floor - 30 - 360, 60, 50, 8); ctx.fill()
    if forget_t and t > forget_t:
        qmark(ctx, x + 70, y_floor - 300, 0.55, popin(t, forget_t), RED)
    if ok_t and t > ok_t:
        check(ctx, x + 90, y_floor - 320, 0.7, popin(t, ok_t))

def s6(ctx, t):
    t0 = SC[5]
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx, '#2E3A50', '#1F2636')
    pop_card(ctx, 540, 140, 900, 130, t0 + 0.05, t, 'ВИРТУАЛЬНЫЕ КОМНАТЫ', hexc('#2E4A6B'), size1=56)
    w0, w1 = T('предметы'), T('дверь', 1) + 0.6
    mini_lane(ctx, t, 790, True, w0, w1, forget_t=T('забывали'))
    mini_lane(ctx, t, 1340, False, w0, w1, ok_t=T('без'))
    label(ctx, 300, 300, 'С ДВЕРЬЮ', RED, t0 + 0.2, t, 44)
    label(ctx, 300, 850, 'БЕЗ ДВЕРИ', GREEN, t0 + 0.35, t, 44)
    if t > T('забывали') - 0.05:
        label(ctx, 800, 300, 'ЗАБЫВАЮТ ЧАЩЕ', RED, T('забывали') - 0.05, t, 40)

# ---------- s7: twist — 2021, the door did nothing ----------
def s7(ctx, t):
    t0 = SC[6]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t, shake=5 if T('поворот') < t < T('поворот') + 0.4 else 0)
    two_rooms(ctx)
    w0, w1 = T('повторили'), T('дверь', 2) + 0.3
    x, top = hero_at(ctx, walk_x(t, w0, w1, 250, 820), t, moving=walking(t, w0, w1),
                     pose=dict(look=(1, 0), smile=0.6 if t > T('сработала') else 0.3))
    thought(ctx, x - 150, top - 150, 105, popin(t, T('2021')), tail=(x - 40, top + 10))
    burst(ctx, 540, 330, 0.95, T('поворот') - 0.05, t, 'ПОВОРОТ!', YELLOW, T('2021') - T('поворот') + 0.1, size=74)
    if T('2021') - 0.05 < t < T('сработала') - 0.1:
        pop_card(ctx, 540, 300, 860, 240, T('2021') - 0.05, t, '2021', RED, 'ЛОНДОН + АВСТРАЛИЯ' if t > T('лондона') - 0.1 else ' ', hexc('#2E4A6B'), 110, 56)
    if t > T('сработала') - 0.1:
        pop_card(ctx, 540, 300, 860, 190, T('сработала') - 0.1, t, 'ДВЕРЬ НЕ СРАБОТАЛА', GREEN, size1=60)
        check(ctx, x + 160, top - 40, 0.8, popin(t, T('сработала')))

# ---------- s8: forgetting only with mental arithmetic ----------
def s8(ctx, t):
    t0 = SC[7]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx, glow=0.6 if T('дверь', 3) - 0.1 < t < T('стирает') + 0.4 else 0)
    w0, w1 = T('дверь', 3) - 0.6, T('стирает') + 0.1
    over = t > T('считать') - 0.1
    x, top = hero_at(ctx, walk_x(t, w0, w1, 250, 820), t, moving=walking(t, w0, w1),
                     pose=dict(look=(0, -0.6), brow=0.7, mouth=0.3, sweat=over) if over else dict(look=(1, 0), smile=0.3))
    if t < T('стирает'):
        thought(ctx, x - 150, top - 150, 105, popin(t, t0), tail=(x - 40, top + 10))
    puff(ctx, x - 150, top - 150, T('стирает'), t)
    if over:
        k = popin(t, T('считать') - 0.1)
        nums = ['7+5', '×3', '19', '−4', '36', '+8']
        cx, cy = x, top + 100
        for i, s in enumerate(nums):
            a = t*1.6 + i*2*math.pi/len(nums)
            px, py = cx + math.cos(a)*210*k, cy + math.sin(a)*120*k - 40
            ctx.save(); ctx.translate(px, py); ctx.scale(k, k)
            setc(ctx, (0, 0, 0, 0.35)); rrect(ctx, -62, -34, 128, 70, 20); ctx.fill()
            setc(ctx, ORANGE if i % 2 else BLUE); rrect(ctx, -66, -40, 128, 70, 20); ctx.fill()
            mtext(ctx, s, -2, 14, 40, WHITE)
            ctx.restore()
    if T('только') - 0.1 < t < T('перегружена') - 0.1:
        pop_card(ctx, 540, 280, 880, 220, T('только') - 0.1, t, 'ЗАБЫВАЛИ, КОГДА', hexc('#2E4A6B'), 'СЧИТАЛИ В УМЕ', RED, 62, 62)
    if t > T('перегружена') - 0.1:
        pop_card(ctx, 540, 280, 880, 220, T('перегружена') - 0.1, t, 'ГОЛОВА', hexc('#2E4A6B'), 'ПЕРЕГРУЖЕНА', RED, 72, 72)

# ---------- s9: don't hold ten things at once ----------
def s9(ctx, t):
    t0 = SC[8]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 960, t)
    two_rooms(ctx)
    x, top = hero_at(ctx, 540, t, s=0.72, pose=dict(look=(0, -0.6), smile=0.5))
    k10 = popin(t, T('десяти') - 0.1)
    if k10 > 0:
        rnd = random.Random(3)
        for i in range(10):
            a = -math.pi + (i + 0.5)*math.pi/10
            px, py = 540 + math.cos(a)*400, top - 40 + math.sin(a)*330
            ctx.save(); ctx.translate(px, py); ctx.scale(k10, k10)
            setc(ctx, GREY); circle(ctx, 0, 0, 46); ctx.fill()
            mtext(ctx, str(i + 1), 0, 15, 40, hexc('#2A2438'))
            ctx.restore()
            if t > T('сразу') - 0.1: xcross(ctx, px, py, 0.55, popin(t, T('сразу') - 0.1 + 0.03*i))
    if t > T('сразу') + 0.2:
        thought(ctx, 540, top - 120, 100, popin(t, T('сразу') + 0.2), tail=(540, top + 10))
    pop_card(ctx, 540, 230, 860, 170, T('идёшь') - 0.1, t, 'ИДЁШЬ ЗА ЧЕМ-ТО?', hexc('#2E4A6B'), size1=62)

# ---------- s10: outro ----------
def s10(ctx, t):
    t0 = SC[9]
    cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t)
    two_rooms(ctx, glow=0.4)
    for i in range(14):
        a = i*2*math.pi/14 + t*0.3
        setc(ctx, YELLOW[:3] + (0.06,)); ctx.move_to(540, 1000); ctx.arc(540, 1000, 900, a, a + 0.12); ctx.close_path(); ctx.fill()
    x, top = hero_at(ctx, 540, t, s=0.72, pose=dict(la=(25, 30), ra=(150, 30), look=(0, -0.6), brow=0.4, mouth=0.4))
    qmark(ctx, 540, top - 40, 0.7, popin(t, t0 + 0.1))
    pop_card(ctx, 540, 280, 900, 250, t0 + 0.05, t, 'ЧТО ТЫ ЗАБЫВАЛ', hexc('#2E4A6B'), 'НА ПОРОГЕ?', RED, 72, 72)
    for j, (xx, yy, txt, col) in enumerate(((200, 760, 'КЛЮЧИ', ORANGE), (880, 760, 'ТЕЛЕФОН', BLUE), (200, 1000, 'ОЧКИ', GREEN), (880, 1000, 'ЗАЧЕМ ШЁЛ', RED))):
        if t > T('пиши') - 0.2 + 0.15*j:
            label(ctx, xx, yy, txt, col, T('пиши') - 0.2 + 0.15*j, t, 42)

SC = [0.0, T('мозг') - 0.12, T('дверной') - 0.12, T('мысль') - 0.1, T('2011') - 0.25, T('студенты') - 0.1,
      T('теперь') - 0.15, T('люди') - 0.1, T('так') - 0.1, T('ты', 1) - 0.15]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))]
CUTS = [b for (a, b, f) in SCENES[:-1]]

