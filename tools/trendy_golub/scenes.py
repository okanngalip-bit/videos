# ================= «Почему голубь качает головой» — scenes =================
KEYS = {'КАЧАЕТ', 'ОБМАН', 'ЗРЕНИЯ!', 'ЗАМИРАЕТ', 'ВОЗДУХЕ,', 'ДОГОНЯЕТ', 'СТОП.', 'ЗАЧЕМ', 'ГЛАЗА', 'БОКАМ',
        'ДВИГАЮТСЯ.', 'КАРТИНКА', 'ЗЁРНЫШКО,', 'КОШКУ.', 'ФОТО', 'ФОТО.', 'УЧЁНЫЕ', 'ХИТРО:', 'БЕГОВУЮ', 'ДОРОЖКУ.',
        'МИР', 'ПЕРЕСТАЁТ', 'КАЧАТЬСЯ!', 'КИВАЕТ.', 'РОВНО.', 'ГОЛУБЬ?', 'КОММЕНТАРИЯХ!'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC'); NAVY = hexc('#2E4A6B')
PG = hexc('#9AA3B5'); PG2 = hexc('#7D8699'); PG3 = hexc('#5E6577'); PHEAD = hexc('#8A93A8')
NECK1 = hexc('#4FA36B'); NECK2 = hexc('#8E5FA8'); LEG = hexc('#E86A5A'); BEAK = hexc('#3A3A40')
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
GROUND = 1240
P = 0.52   # step period, s

def head_off(t, v, amp=None):
    """head x relative to body for a walking pigeon: head is still in the world (hold), then thrusts forward"""
    if v == 0: return 0.0
    ph = (t/P) % 1; n = math.floor(t/P)
    hw = v*P*(n + smooth((ph - 0.62)/0.38))     # world head position
    return hw - v*t + v*P*0.55                  # offset around body

def pigeon(ctx, x, y, s, t, v=0.0, hd=None, look=(0.25, 0.0), flip=1, walk=True, blink=False):
    """feet at (x,y), faces right. v = body speed (px/s, world). hd = forced head offset (px at s=1)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    ph = (t/P) % 1 if walk else 0.0
    # legs
    for k, base in ((0, -26), (1, 26)):
        q = (ph + 0.5*k) % 1
        lift = max(0.0, math.sin(q*2*math.pi))*26 if walk else 0
        dx = (math.cos(q*2*math.pi))*28 if walk else 0
        setc(ctx, LEG); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(base*0.6, -150); ctx.line_to(base + dx, -lift - 8); ctx.stroke()
        for a in (-0.5, 0.0, 0.5):
            ctx.move_to(base + dx, -lift - 8); ctx.line_to(base + dx + 34*math.cos(a), -lift - 8 + 8*math.sin(a) + 4); ctx.stroke()
    bob = 6*math.sin(ph*4*math.pi) if walk else 0
    ctx.translate(0, -bob)
    # tail
    setc(ctx, PG3); ctx.move_to(-120, -250); ctx.line_to(-290, -300); ctx.line_to(-300, -250); ctx.line_to(-110, -190); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2F3340')); ctx.move_to(-265, -292); ctx.line_to(-300, -300); ctx.line_to(-305, -255); ctx.line_to(-270, -248); ctx.close_path(); ctx.fill()
    # body
    setc(ctx, PG); ellipse(ctx, 0, -250, 170, 120); ctx.fill()
    setc(ctx, hexc('#B7BECC')); ellipse(ctx, 50, -215, 110, 75); ctx.fill()
    # wing
    setc(ctx, PG2); ctx.move_to(-110, -320); ctx.curve_to(0, -360, 110, -300, 90, -240)
    ctx.curve_to(40, -200, -120, -200, -190, -240); ctx.close_path(); ctx.fill()
    setc(ctx, PG3); rrect(ctx, -90, -300, 130, 16, 8); ctx.fill(); rrect(ctx, -110, -262, 140, 16, 8); ctx.fill()
    # neck + head
    off = head_off(t, v) if hd is None else hd
    hx, hy = 120 + off, -420
    setc(ctx, PHEAD); ctx.move_to(60, -330); ctx.curve_to(80, -400, hx - 60, hy, hx - 40, hy + 20)
    ctx.line_to(hx + 40, hy + 40); ctx.curve_to(hx + 20, -300, 160, -280, 150, -250); ctx.close_path(); ctx.fill()
    setc(ctx, NECK1); ctx.move_to(80, -330); ctx.curve_to(100, -380, hx - 40, hy + 50, hx - 20, hy + 60); ctx.line_to(hx + 28, hy + 70)
    ctx.curve_to(hx, -320, 150, -300, 140, -280); ctx.close_path(); ctx.fill()
    setc(ctx, NECK2); ctx.move_to(100, -310); ctx.curve_to(120, -340, hx - 10, hy + 90, hx + 10, hy + 100); ctx.line_to(hx + 22, hy + 110)
    ctx.curve_to(hx - 10, -300, 150, -290, 145, -272); ctx.close_path(); ctx.fill()
    setc(ctx, PHEAD); circle(ctx, hx, hy, 70); ctx.fill()
    # beak
    setc(ctx, BEAK); ctx.move_to(hx + 58, hy - 8); ctx.line_to(hx + 118, hy + 6); ctx.line_to(hx + 58, hy + 20); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); ellipse(ctx, hx + 62, hy - 10, 12, 8); ctx.fill()
    # eye (big round, small pupil) on the side
    ex, ey = hx + 10, hy - 12
    setc(ctx, hexc('#E8833A')); circle(ctx, ex, ey, 34); ctx.fill()
    if blink:
        setc(ctx, PHEAD); circle(ctx, ex, ey, 36); ctx.fill(); setc(ctx, PG3); rrect(ctx, ex - 30, ey - 4, 60, 8, 4); ctx.fill()
    else:
        setc(ctx, WHITE); circle(ctx, ex, ey, 25); ctx.fill()
        setc(ctx, hexc('#151515')); circle(ctx, ex + look[0]*12, ey + look[1]*12, 9); ctx.fill()
        setc(ctx, (1, 1, 1, 0.9)); circle(ctx, ex + look[0]*12 - 3, ey + look[1]*12 - 4, 3); ctx.fill()
    ctx.restore()
    return x + flip*(hx + 10)*s, y + (ey - bob)*s   # eye position in parent coords

def square_bg(ctx, t, scroll=0.0):
    """evening city square: warm dusk sky, houses, paving that scrolls by"""
    sky(ctx, '#3A2F55', '#C9785A', -400, GROUND)
    setc(ctx, hexc('#F4E6B8', 0.9)); circle(ctx, 880, 260, 70); ctx.fill()
    for i, (hx, hw, hh, col) in enumerate(((-80, 300, 560, '#4A3D5E'), (200, 260, 700, '#5A4A6B'), (440, 300, 520, '#4A3D5E'),
                                            (720, 260, 640, '#5A4A6B'), (960, 300, 480, '#4A3D5E'))):
        x0 = hx - (scroll*0.3) % 1300
        for rep in (0, 1300):
            xx = x0 + rep
            setc(ctx, hexc(col)); ctx.rectangle(xx, GROUND - 120 - hh, hw, hh); ctx.fill()
            for r in range(3):
                for c in range(2):
                    setc(ctx, YELLOW if (r + c + i) % 3 else hexc('#E8A23C')); rrect(ctx, xx + 50 + c*(hw - 150), GROUND - 120 - hh + 80 + r*160, 60, 90, 8); ctx.fill()
    setc(ctx, hexc('#6B5A4E')); ctx.rectangle(-900, GROUND - 120, 2900, 140); ctx.fill()
    setc(ctx, hexc('#8C7A68')); ctx.rectangle(-900, GROUND, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#7A6858'))
    off = scroll % 160
    for k in range(-2, 12):
        ctx.rectangle(k*160 - off, GROUND, 8, 900); ctx.fill()
    for r in range(5): ctx.rectangle(-900, GROUND + 40 + r*110, 2900, 6); ctx.fill()

def grid_bg(ctx):
    sky(ctx, '#2E2A45', '#3E3458', -400, 2400)
    setc(ctx, (1, 1, 1, 0.06)); ctx.set_line_width(3)
    for i in range(0, 1200, 90): ctx.move_to(i, -100); ctx.line_to(i, 2100); ctx.stroke()
    for j in range(0, 2100, 90): ctx.move_to(-100, j); ctx.line_to(1200, j); ctx.stroke()
    setc(ctx, hexc('#5A4E70')); ctx.rectangle(-900, GROUND, 2900, 900); ctx.fill()

def dashed_v(ctx, x, y0, y1, col, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(8); ctx.set_dash([26, 18]); ctx.move_to(x, y0); ctx.line_to(x, y1); ctx.stroke(); ctx.set_dash([])

def grain(ctx, x, y, a=1.0):
    setc(ctx, YELLOW[:3] + (a,)); ellipse(ctx, x, y, 14, 9); ctx.fill()
    setc(ctx, hexc('#C9952C', a)); ellipse(ctx, x + 4, y + 2, 6, 4); ctx.fill()

def bush(ctx, x, y, s):
    setc(ctx, hexc('#3F7A4E'))
    for dx, dy, r in ((-120, 0, 110), (0, -60, 140), (120, 0, 110), (0, 20, 120)):
        circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()
    setc(ctx, hexc('#4F9A60'))
    for dx, dy, r in ((-60, -60, 60), (60, -100, 50)): circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()

def cat_head(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ORANGE)
    for d in (-1, 1):
        ctx.move_to(d*40, -60); ctx.line_to(d*95, -140); ctx.line_to(d*100, -40); ctx.close_path(); ctx.fill()
    circle(ctx, 0, 0, 100); ctx.fill()
    setc(ctx, hexc('#C9602A'))
    for d in (-1, 1): rrect(ctx, d*20 - 8, -95, 16, 40, 8); ctx.fill()
    for d in (-1, 1):
        setc(ctx, hexc('#9BCB5A')); circle(ctx, d*40, -10, 24); ctx.fill()
        setc(ctx, hexc('#151515')); ellipse(ctx, d*40 - 6, -10, 5, 15); ctx.fill()
    setc(ctx, hexc('#E88CA0')); ctx.move_to(-10, 22); ctx.line_to(10, 22); ctx.line_to(0, 34); ctx.close_path(); ctx.fill()
    ctx.restore()

def focus_ring(ctx, x, y, r, t_in, t, col=YELLOW):
    if t < t_in: return
    k = popin(t, t_in)
    ctx.save(); setc(ctx, col); ctx.set_line_width(10)
    rr = r*(1.6 - 0.6*k)
    for a in range(4):
        a0 = a*math.pi/2 + 0.25
        ctx.new_path(); ctx.arc(x, y, rr, a0, a0 + math.pi/2 - 0.5); ctx.stroke()
    ctx.restore()

def eye_fov(ctx, ex, ey, ang, a=0.25, col=YELLOW, length=900, spread=0.75):
    setc(ctx, col[:3] + (a,)); ctx.move_to(ex, ey)
    ctx.arc(ex, ey, length, ang - spread, ang + spread); ctx.close_path(); ctx.fill()

def frame_corners(ctx, x0, y0, x1, y1, col=WHITE, a=1.0, L=70):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (cx, cy, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        ctx.move_to(cx + dx*L, cy); ctx.line_to(cx, cy); ctx.line_to(cx, cy + dy*L); ctx.stroke()

def treadmill(ctx, x, y, w, t, speed):
    """belt top surface at y, centred x"""
    setc(ctx, hexc('#3A3F4B')); rrect(ctx, x - w/2 - 40, y - 10, w + 80, 120, 50); ctx.fill()
    setc(ctx, hexc('#22262F')); rrect(ctx, x - w/2, y, w, 70, 30); ctx.fill()
    setc(ctx, hexc('#4A505E'))
    off = (t*speed) % 90
    for k in range(-1, int(w/90) + 2):
        xx = x - w/2 + k*90 - off
        if x - w/2 + 20 < xx < x + w/2 - 30: ctx.rectangle(xx, y + 8, 14, 54); ctx.fill()
    for d in (-1, 1):
        setc(ctx, GREY); circle(ctx, x + d*(w/2 - 10), y + 35, 34); ctx.fill()
        setc(ctx, hexc('#6E7280')); circle(ctx, x + d*(w/2 - 10), y + 35, 12); ctx.fill()
    setc(ctx, hexc('#3A3F4B')); rrect(ctx, x + w/2 - 20, y - 420, 40, 420, 18); ctx.fill()
    setc(ctx, hexc('#2A2E38')); rrect(ctx, x + w/2 - 120, y - 470, 200, 90, 24); ctx.fill()
    setc(ctx, hexc('#9BCB5A')); rrect(ctx, x + w/2 - 95, y - 452, 150, 54, 12); ctx.fill()
    for d in (-1, 1):
        setc(ctx, hexc('#2A2E38')); rrect(ctx, x - w/2 + 30 + (d + 1)*(w - 80)/2, y + 100, 40, 140, 10); ctx.fill()

# ---------------- scenes ----------------
def s1(ctx, t):  # hook: pigeon walking on the square, head "nodding"
    t0 = SC[0]; v = 160
    cam(ctx, 1.0 + 0.015*t, 540, 960, t)
    square_bg(ctx, t, scroll=v*t)
    for gx in (200, 470, 880):
        grain(ctx, gx - (v*t) % 1300 + 300, GROUND + 30)
    pigeon(ctx, 520, GROUND + 40, 1.0, t, v)
    if t > T('это') - 0.05: label(ctx, 540, 330, 'ОБМАН ЗРЕНИЯ!', RED, T('это') - 0.05, t, 76)
    else: label(ctx, 540, 330, 'КИВАЕТ?', NAVY, 0.3, t, 84)

def s2(ctx, t):  # hold & thrust demonstration with a reference line
    t0 = SC[1]; v = 140
    cam(ctx, 1.0, 540, 960, t)
    grid_bg(ctx)
    tl = t - t0
    # loop: body walks across, camera static
    bx = 230 + v*(tl % 4.2)
    hd = head_off(tl, v)
    pigeon(ctx, bx, GROUND + 40, 1.0, tl, v)
    hx = bx + (120 + hd + 10)
    hold = ((tl/P) % 1) < 0.62
    dashed_v(ctx, hx, 380, GROUND - 20, YELLOW if hold else WHITE, 0.9)
    if t > T('замирает') - 0.05:
        label(ctx, 540, 300, 'СТОП' if hold else 'РЫВОК!', NAVY if hold else RED, T('замирает') - 0.05, t, 90)
    if t > T('тело') - 0.05:
        arrow(ctx, bx - 160, GROUND + 190, bx + 40, GROUND + 190, WHITE, 18)

def s3(ctx, t):  # eyes on the sides
    t0 = SC[2]
    z = lerp(1.0, 1.3, smooth((t - t0)/1.2))
    cam(ctx, z, 560, 1000, t)
    grid_bg(ctx)
    ex, ey = 520 + 120 + 10, GROUND + 40 - 420 - 12
    if t > T('бокам') - 0.1:
        k = smooth((t - T('бокам') + 0.1)/0.4)
        eye_fov(ctx, ex, ey, 0.15, 0.25*k, YELLOW, 700, 0.95)
    pigeon(ctx, 520, GROUND + 40, 1.0, t, 0, hd=0, walk=False, look=(0.3, -0.1), blink=(1.2 < (t - t0) < 1.3))
    if t < T('глаза') - 0.05: label(ctx, 540, 420, 'ЗАЧЕМ?', RED, t0 + 0.05, t, 90)
    else: label(ctx, 540, 420, 'ГЛАЗА ПО БОКАМ', NAVY, T('глаза') - 0.05, t, 60, ex - 20, ey - 40)

def s4(ctx, t):  # still picture → notices grain and cat
    t0 = SC[3]
    cam(ctx, 1.0, 540, 960, t)
    square_bg(ctx, t, scroll=0)
    bush(ctx, 900, GROUND - 60, 1.0)
    tc = T('кошку') - 0.3
    if t > tc:
        k = smooth((t - tc)/0.35)
        ctx.save(); ctx.rectangle(-100, -100, 1400, GROUND - 120); ctx.clip()
        cat_head(ctx, 900, GROUND - 120 - 170*k, 0.9, t)
        ctx.restore()
        bush(ctx, 900, GROUND - 40, 0.85)
    grain(ctx, 470, GROUND + 60); grain(ctx, 520, GROUND + 75); grain(ctx, 440, GROUND + 90)
    ex, ey = pigeon(ctx, 260, GROUND + 40, 0.9, t, 0, hd=0, walk=False, look=(0.6, 0.2))
    frame_corners(ctx, 60, 420, 1020, 1380, WHITE, 0.8)
    if t > T('зёрнышко') - 0.1: focus_ring(ctx, 480, GROUND + 75, 90, T('зёрнышко') - 0.1, t)
    if t > T('кошку') - 0.05: focus_ring(ctx, 900, GROUND - 200, 130, T('кошку') - 0.05, t, RED)
    label(ctx, 540, 300, 'КАРТИНКА СТОИТ', NAVY, t0 + 0.1, t, 66)

def s5(ctx, t):  # photo after photo
    t0 = SC[4]; v = 150
    cam(ctx, 1.0, 540, 960, t)
    tl = t - t0
    square_bg(ctx, t, scroll=v*tl)
    pigeon(ctx, 470, GROUND + 40, 1.0, tl, v)
    # flash at each hold start
    ph = (tl/P) % 1
    if ph < 0.12: setc(ctx, (1, 1, 1, 0.35*(1 - ph/0.12))); ctx.rectangle(-100, -100, 1300, 2200); ctx.fill()
    frame_corners(ctx, 80, 440, 1000, 1360, WHITE, 0.9)
    setc(ctx, RED); circle(ctx, 140, 500, 18); ctx.fill()
    n = 1 + int(tl/P)
    label(ctx, 540, 300, f'ФОТО №{n}', NAVY, t0 + 0.05, t, 78)

def s6(ctx, t):  # scientist + treadmill
    t0 = SC[5]
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx)
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-900, GROUND + 60, 2900, 900); ctx.fill()
    treadmill(ctx, 640, GROUND - 40, 640, t, 0)
    person(ctx, 170, GROUND + 160, 0.62, SCI, dict(la=(15, 10), ra=(120, -20), look=(0.8, -0.1), smile=0.6, brow=0.2))
    pigeon(ctx, 620, GROUND - 40, 0.8, t, 0, hd=0, walk=False, look=(-0.6, 0.1) if t < T('поставили') else (0.4, 0))
    label(ctx, 540, 300, 'ОПЫТ!', RED, t0 + 0.05, t, 90)
    if t > T('беговую') - 0.05: label(ctx, 540, 440, 'БЕГОВАЯ ДОРОЖКА', NAVY, T('беговую') - 0.05, t, 56)

def s7(ctx, t):  # walking on the treadmill — head doesn't bob
    t0 = SC[6]
    cam(ctx, 1.0, 540, 960, t)
    bg_lab(ctx)
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-900, GROUND + 60, 2900, 900); ctx.fill()
    treadmill(ctx, 640, GROUND - 40, 640, t, 120)
    ex, ey = pigeon(ctx, 620, GROUND - 40, 0.8, t, 0, hd=0, walk=True)
    dashed_v(ctx, ex - 10, 520, GROUND - 60, YELLOW, 0.9)
    if t > T('мир') - 0.05: label(ctx, 540, 300, 'МИР НЕ ЕДЕТ', NAVY, T('мир') - 0.05, t, 72)
    if t > T('перестаёт') - 0.05: burst(ctx, 820, 560, 0.75, T('перестаёт') - 0.05, t, 'НЕ КИВАЕТ!', RED, 1.6, 70)

def s8(ctx, t):  # holds the picture level
    t0 = SC[7]; v = 150
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    tl = t - t0
    square_bg(ctx, t, scroll=v*tl)
    ex, ey = pigeon(ctx, 480, GROUND + 40, 1.0, tl, v)
    frame_corners(ctx, 80, 440, 1000, 1360, WHITE, 0.6)
    if t > T('держит') - 0.05:
        setc(ctx, YELLOW); ctx.set_line_width(8); ctx.move_to(100, ey); ctx.line_to(980, ey); ctx.stroke()
        label(ctx, 540, 300, 'КАРТИНКА РОВНО', NAVY, T('держит') - 0.05, t, 66)
    else:
        label(ctx, 540, 300, 'НЕ КИВАЕТ', RED, t0 + 0.05, t, 80)

def s9(ctx, t):  # outro
    t0 = SC[8]; v = 140
    cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    tl = t - t0
    square_bg(ctx, t, scroll=v*tl)
    grain(ctx, 820, GROUND + 70); grain(ctx, 860, GROUND + 85)
    pigeon(ctx, 470, GROUND + 40, 1.0, tl, v, look=(0.5, 0.4))
    label(ctx, 540, 300, 'А ТЫ ЗАМЕЧАЛ?', RED, t0 + 0.05, t, 76)
    if t > T('пиши') - 0.1: label(ctx, 540, 450, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 54)

SC = [0.0] + [w - 0.07 for w in (T('смотри'), T('зачем'), PREV('пока'), T('как'), T('учёные'), T('он'), T('так', 1), PREV('ты'))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
