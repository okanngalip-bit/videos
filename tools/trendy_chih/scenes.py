# ===== «Почему от солнца чихают» — scenes =====
_pop_card_orig = pop_card
def _fit(txt, size, maxw):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10); c = cairo.Context(surf)
    c.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    while size > 30:
        c.set_font_size(size)
        if c.text_extents(txt).x_advance <= maxw: break
        size -= 2
    return size
def pop_card(ctx, cx, cy, w, h, t_in, t, line1, col1, line2=None, col2=RED, size1=70, size2=60, bg=hexc('#FAF7F0')):
    size1 = _fit(line1, size1, w - 80)
    if line2: size2 = _fit(line2, size2, w - 80)
    return _pop_card_orig(ctx, cx, cy, w, h, t_in, t, line1, col1, line2, col2, size1, size2, bg)

DUR = round(WORDS[-1]['end'] + 1.3, 2)
KEYS = {'СОЛНЦЕ', 'ЧИХНУЛ?', 'АЛЛЕРГИЯ.', 'ЧЕТВЁРТЫЙ', 'АРИСТОТЕЛЬ', 'НОС.', 'БЭКОН', 'ЗАКРЫТЫМИ', 'ГЛАЗАМИ',
        'ЧИХНУЛ.', 'ГЛАЗА.', 'ПРОВОДА.', 'СВЕТ', 'СИГНАЛ,', 'НЕРВ,', 'НОС,', 'МОЗГ', 'ЧИХАЙ!', 'СМЕШНОЕ.',
        'АЧУ.', 'БУКВЫ', 'НАСЛЕДСТВУ.', 'ПЯТЬДЕСЯТ', 'ПЯТЬДЕСЯТ.', 'СОЛНЦЕ?', 'КОММЕНТАРИЯХ.'}
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); GREY = hexc('#B8B4AC')
TOGA = dict(top=hexc('#EDE6D6'), pants=hexc('#D9CFBA'), shoes=hexc('#7A5A3A'), hair=hexc('#9A968E'))
BACON = dict(top=hexc('#2B2733'), pants=hexc('#221F28'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
MOM = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
KID = dict(top=hexc('#F4BE3C'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
GUY2 = dict(top=hexc('#5E7F9C'), pants=hexc('#2E3445'), shoes=hexc('#151515'))
GUY3 = dict(top=hexc('#8A5A8C'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))

def popin(t, t0): return back_out((t - t0)/0.3) if t >= t0 else 0.0
def head_c(x, y, s): return x, y - 680*s

def closed_eyes(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    for ex in (-46, 46):
        setc(ctx, SKIN); ellipse(ctx, hx + ex*s, hy + 8*s, 39*s, 43*s); ctx.fill()
        setc(ctx, HAIR); ctx.set_line_width(9*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path(); ctx.arc(hx + ex*s, hy + 2*s, 26*s, 0.15*math.pi, 0.85*math.pi); ctx.stroke()

def sneeze_face(ctx, x, y, s, k=1.0):
    """closed eyes + wide mouth + spray (k 0..1)"""
    closed_eyes(ctx, x, y, s)
    hx, hy = head_c(x, y, s)
    setc(ctx, SKIN); ellipse(ctx, hx, hy + 72*s, 40*s, 26*s); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 78*s, (24 + 14*k)*s, (8 + 30*k)*s); ctx.fill()
    if k > 0.3:
        rr = random.Random(3)
        for i in range(14):
            a = rr.uniform(-0.9, 0.9) + math.pi/2*0; d = (80 + rr.uniform(0, 260))*k
            ang = rr.uniform(-1.0, 1.0)
            px = hx + math.sin(ang)*d*s; py = hy + 90*s + math.cos(ang)*d*0.5*s + 20*s
            setc(ctx, (0.75, 0.88, 0.97, 0.75*k)); circle(ctx, px, py, rr.uniform(5, 13)*s); ctx.fill()

def beard(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    setc(ctx, GREY)
    ctx.new_path(); ctx.move_to(hx - 118*s, hy + 20*s)
    ctx.curve_to(hx - 120*s, hy + 190*s, hx + 120*s, hy + 190*s, hx + 118*s, hy + 20*s)
    ctx.curve_to(hx + 70*s, hy + 60*s, hx - 70*s, hy + 60*s, hx - 118*s, hy + 20*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9A968E')); ellipse(ctx, hx - 32*s, hy + 62*s, 40*s, 14*s); ctx.fill(); ellipse(ctx, hx + 32*s, hy + 62*s, 40*s, 14*s); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 88*s, 16*s, 6*s); ctx.fill()

def ruff(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    cy = hy + 132*s
    setc(ctx, WHITE)
    for k in range(-5, 6):
        circle(ctx, hx + k*22*s, cy + abs(k)*2*s, 22*s); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ctx.new_path(); ctx.arc(hx, hy - 60*s, 135*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, hx - 100*s, hy - 260*s, 200*s, 200*s, 20*s); ctx.fill()
    rrect(ctx, hx - 175*s, hy - 80*s, 350*s, 34*s, 14*s); ctx.fill()

def sun(ctx, x, y, r, t, glow=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r*3.2)
    g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.55*glow); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
    ctx.set_source(g); circle(ctx, x, y, r*3.2); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.rotate(t*0.4)
    setc(ctx, hexc('#F7D774'))
    for i in range(12):
        ctx.save(); ctx.rotate(i*math.pi/6); rrect(ctx, r*1.18, -10, r*0.45, 20, 10); ctx.fill(); ctx.restore()
    ctx.restore()
    setc(ctx, YELLOW); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#F7D774')); circle(ctx, x - r*0.25, y - r*0.25, r*0.55); ctx.fill()

def sunny(ctx, t):
    sky(ctx, '#F2B65A', '#E07B45', 0, 1500)
    setc(ctx, hexc('#6B4A3A')); ctx.rectangle(-900, 1350, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#5A3D30')); ctx.rectangle(-900, 1350, 2900, 30); ctx.fill()

def burst(ctx, x, y, s, t_in, t, txt, col=YELLOW, dur=1.0, size=100):
    if t < t_in or t > t_in + dur: return
    k = back_out((t - t_in)/0.25); fade = 1 - smooth((t - t_in - dur + 0.2)/0.2)
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); ctx.rotate(-0.1)
    n = 12
    for off, cc in (((12, 16), (0, 0, 0, 0.25*fade)), ((0, 0), col[:3] + (fade,))):
        setc(ctx, cc); ctx.new_path()
        for i in range(2*n):
            r = 220 if i % 2 == 0 else 150; a = i*math.pi/n
            ctx.line_to(off[0] + r*math.cos(a), off[1] + r*math.sin(a))
        ctx.close_path(); ctx.fill()
    sz = _fit(txt, size, 330)
    mtext(ctx, txt, 0, sz*0.36, sz, hexc('#222222')[:3] + (fade,))
    ctx.restore()

def arrow(ctx, x0, y0, x1, y1, col, w=22, a=1.0):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, col[:3] + (a,)); ctx.set_line_width(w)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x1 + math.cos(ang)*w, y1 + math.sin(ang)*w)
    ctx.line_to(x1 + math.cos(ang + 2.5)*w*2.2, y1 + math.sin(ang + 2.5)*w*2.2)
    ctx.line_to(x1 + math.cos(ang - 2.5)*w*2.2, y1 + math.sin(ang - 2.5)*w*2.2); ctx.close_path(); ctx.fill()

def heat(ctx, x, y, t, a=1.0):
    setc(ctx, (1, 0.55, 0.3, 0.8*a)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        ctx.new_path()
        for i in range(20):
            yy = y - i*6; xx = x + k*40 + math.sin(i*0.6 - t*8)*10
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        ctx.stroke()

# --- S1: step into the sun -> sneeze
def s1(ctx, t):
    t1 = SC[1]; tc = T('чихнул?')
    cam(ctx, lerp(1.0, 1.08, smooth(t/t1)), 540, 1000, t, 2 + 16*max(0, 1 - abs(t - tc - 0.1)/0.25))
    sunny(ctx, t)
    sun(ctx, 830, 330, 110, t)
    # door on the left
    setc(ctx, hexc('#8A5A3A')); rrect(ctx, -60, 520, 300, 860, 20); ctx.fill()
    setc(ctx, hexc('#3A2A20')); rrect(ctx, -30, 560, 240, 820, 12); ctx.fill()
    x = lerp(150, 480, smooth((t - 0.1)/0.9))
    bow = -0.12 if tc - 0.35 <= t < tc else (0.18 if tc <= t < tc + 0.5 else 0)
    person(ctx, x, 1760, 1.05, HERO, dict(legs=False, look=(0.6, -0.6), lid=0.6 if t > 0.7 else 0,
                                          la=(20, 25), ra=(20, 25), brow=0.6 if t > 0.7 else 0))
    if bow == 0 and t > 0.7 and t < tc - 0.35:
        pass
    if tc <= t < tc + 0.7:
        sneeze_face(ctx, x, 1760, 1.05, smooth((t - tc)/0.15))
    burst(ctx, 760, 760, 0.95, tc, t, 'АПЧХИ!', dur=1.1)
    ta = T('аллергия.')
    if t > ta:
        pop_card(ctx, 540, 200, 760, 150, ta, t, 'ЭТО НЕ АЛЛЕРГИЯ', RED, size1=66)

# --- S2: 1 in 4 people
def s2(ctx, t):
    t0, t1 = SC[1], SC[2]; tk = T('четвёртый')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 540, 260, 90, t)
    outs = [GUY2, MOM, HERO, GUY3]
    for i, o in enumerate(outs):
        x = 150 + i*260
        k = popin(t, t0 + 0.08*i)
        if k <= 0: continue
        sneezy = (i == 2)
        ctx.save(); ctx.translate(x, 1420); ctx.scale(1, k); ctx.translate(-x, -1420)
        if sneezy and t > tk:
            g = cairo.RadialGradient(x, 1050, 0, x, 1050, 260); g.add_color_stop_rgba(0, 0.96, 0.75, 0.24, 0.55); g.add_color_stop_rgba(1, 0.96, 0.75, 0.24, 0)
            ctx.set_source(g); circle(ctx, x, 1050, 260); ctx.fill()
        person(ctx, x, 1420, 0.5, o, dict(look=(0, -0.5), smile=0.6 if not sneezy else 0))
        if sneezy and t > tk:
            sneeze_face(ctx, x, 1420, 0.5, 1.0)
        ctx.restore()
    if t > tk:
        pop_card(ctx, 540, 560, 560, 200, tk, t, '1 ИЗ 4', RED, size1=120)

# --- S3: Aristotle thinks the sun warms the nose
def s3(ctx, t):
    t0, t1 = SC[2], SC[3]; tn = T('нос.')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#F2C46A', '#D9874A', 0, 1500)
    setc(ctx, hexc('#C9A77A')); ctx.rectangle(-900, 1350, 2900, 1200); ctx.fill()
    # columns
    for cx in (80, 1000):
        setc(ctx, hexc('#EDE3CF')); rrect(ctx, cx - 60, 500, 120, 860, 10); ctx.fill()
        setc(ctx, hexc('#D6C9AE'))
        for k in (-30, 0, 30): ctx.rectangle(cx + k - 6, 520, 12, 820); ctx.fill()
        setc(ctx, hexc('#EDE3CF')); rrect(ctx, cx - 90, 470, 180, 50, 8); ctx.fill(); rrect(ctx, cx - 90, 1330, 180, 40, 8); ctx.fill()
    sun(ctx, 860, 300, 90, t)
    person(ctx, 470, 1800, 1.0, TOGA, dict(legs=False, look=(0.6, -0.7), la=(20, 30), ra=(150, 130)))
    # toga sash
    setc(ctx, hexc('#D9CFBA')); ctx.new_path(); ctx.move_to(470 - 120, 1800 - 260 - 300 + 40); ctx.line_to(470 - 60, 1800 - 260 - 300)
    ctx.line_to(470 + 120, 1800 - 260 + 20); ctx.line_to(470 + 40, 1800 - 260 + 20); ctx.close_path(); ctx.fill()
    beard(ctx, 470, 1800, 1.0)
    pop_card(ctx, 540, 200, 640, 140, t0 + 0.1, t, 'АРИСТОТЕЛЬ', hexc('#B5654A'), size1=76)
    tb = T('решил,')
    if t > tb:
        k = popin(t, tb)
        ctx.save(); ctx.translate(790, 760); ctx.scale(k, k)
        setc(ctx, WHITE)
        for dx, dy, r in ((-40, 50, 120), (60, 30, 130), (10, -50, 120), (-90, -20, 90), (120, -40, 90)): circle(ctx, dx, dy, r); ctx.fill()
        circle(ctx, -170, 230, 28); ctx.fill(); circle(ctx, -215, 290, 16); ctx.fill()
        # nose + heat
        setc(ctx, SKIN); ellipse(ctx, 10, 40, 60, 75); ctx.fill()
        setc(ctx, hexc('#C98C6A')); ellipse(ctx, -14, 90, 12, 9); ctx.fill(); ellipse(ctx, 34, 90, 12, 9); ctx.fill()
        heat(ctx, 10, -30, t, smooth((t - tn + 0.6)/0.3))
        ctx.restore()
    if t > tn:
        pop_card(ctx, 540, 1250, 620, 130, tn, t, 'ГРЕЕТ НОС?', RED, size1=70)

# --- S4: Bacon walks into sun with eyes closed — no sneeze
def s4(ctx, t):
    t0, t1 = SC[3], SC[4]; tw = T('вышел', 1); tz = T('закрытыми'); tn = T('чихнул.')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 860, 320, 95, t)
    x = lerp(250, 520, smooth((t - tw)/1.2))
    person(ctx, x, 1780, 1.0, BACON, dict(legs=False, look=(0.5, -0.3), la=(20, 25), ra=(20, 25), smile=0.5 if t > tn else 0))
    ruff(ctx, x, 1780, 1.0)
    if t > tz - 0.2:
        closed_eyes(ctx, x, 1780, 1.0)
    pop_card(ctx, 540, 200, 720, 190, t0 + 0.1, t, 'ФРЭНСИС БЭКОН', hexc('#B5654A'), '1600-е', hexc('#555555'), size1=66, size2=52)
    if t > tn:
        pop_card(ctx, 790, 760, 470, 150, tn, t, 'НЕ ЧИХНУЛ!', hexc('#2F7A4A'), size1=66)

# --- S5: it's the eyes
def eye_big(ctx, x, y, s, t, look=(0, 0), pupil=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, SKIN); ellipse(ctx, 0, 0, 330, 210); ctx.fill()
    setc(ctx, WHITE); ellipse(ctx, 0, 0, 280, 170); ctx.fill()
    setc(ctx, hexc('#6B8F5A')); circle(ctx, look[0]*60, look[1]*40, 120); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, look[0]*60, look[1]*40, 60*pupil); ctx.fill()
    setc(ctx, (1, 1, 1, 0.9)); circle(ctx, look[0]*60 + 35, look[1]*40 - 40, 24); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(0, 130, 330, 1.18*math.pi, 1.82*math.pi); ctx.stroke()
    ctx.restore()

def s5(ctx, t):
    t0, t1 = SC[4], SC[5]; tg = T('глаза.')
    cam(ctx, lerp(1.0, 1.1, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1)
    sky(ctx, '#3B3350', '#221E30')
    for i in range(10):
        a = i*math.pi/5 + t*0.6
        setc(ctx, (0.96, 0.75, 0.24, 0.25)); ctx.new_path(); ctx.move_to(540, 880)
        ctx.arc(540, 880, 1200, a, a + 0.25); ctx.close_path(); ctx.fill()
    eye_big(ctx, 540, 880, 1.1, t, pupil=lerp(1.0, 0.45, smooth((t - t0)/0.5)))
    if t > tg - 0.1:
        pop_card(ctx, 540, 260, 820, 160, tg - 0.1, t, 'ВИНОВАТЫ ГЛАЗА!', RED, size1=74)

# --- S6: tangled wires
def s6(ctx, t):
    t0, t1 = SC[5], SC[6]; tp = T('провода.')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sky(ctx, '#2D2A40', '#1A1828')
    for col, ph in ((YELLOW, 0.0), (BLUE, 2.0)):
        setc(ctx, col); ctx.set_line_width(36); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.new_path()
        for i in range(80):
            u = i/79; xx = lerp(-60, 1140, u)
            yy = 880 + math.sin(u*9 + ph)*170*math.sin(u*math.pi) + (60 if ph else -60)*(1 - math.sin(u*math.pi))
            (ctx.move_to if i == 0 else ctx.line_to)(xx, yy)
        ctx.stroke()
    # sparks where they cross
    if t > tp - 0.3:
        for k, (sx, sy) in enumerate(((330, 870), (540, 880), (760, 890))):
            ph = (t*3 + k*0.3) % 1
            setc(ctx, (1, 1, 0.8, 1 - ph)); ctx.set_line_width(8)
            for j in range(6):
                a = j*math.pi/3 + k
                ctx.move_to(sx + math.cos(a)*30, sy + math.sin(a)*30); ctx.line_to(sx + math.cos(a)*(50 + 60*ph), sy + math.sin(a)*(50 + 60*ph)); ctx.stroke()
    pop_card(ctx, 540, 300, 700, 140, t0 + 0.1, t, 'ПРОВОДА ПЕРЕПУТАЛИСЬ', hexc('#B5654A'), size1=60)

# --- S7: head cutaway, eye signal hops onto the nose nerve
EYE_P = [(760, 760), (650, 730), (560, 700), (450, 640)]
NOSE_P = [(850, 960), (720, 900), (600, 800), (470, 680)]
def along(pts, u):
    u = clamp(u); n = len(pts) - 1; f = u*n; i = min(int(f), n - 1); r = f - i
    return lerp(pts[i][0], pts[i+1][0], r), lerp(pts[i][1], pts[i+1][1], r)
def polyline(ctx, pts, col, w):
    setc(ctx, col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.stroke()

def s7(ctx, t):
    t0, t1 = SC[6], SC[7]
    ts = T('шлёт'); tn = T('соседний'); tm = T('мозг'); tc = T('чихай!')
    cam(ctx, lerp(1.0, 1.04, smooth((t - t0)/(t1 - t0))), 540, 900, t, 1 + 16*max(0, 1 - abs(t - tc - 0.1)/0.25))
    sky(ctx, '#3B3350', '#221E30')
    sun(ctx, 1020, 300, 70, t, 0.8)
    # light beam to the eye
    tl = T('свет')
    if t > tl - 0.3:
        a = smooth((t - tl + 0.3)/0.3)
        setc(ctx, (1, 0.9, 0.5, 0.35*a)); ctx.move_to(1000, 300); ctx.line_to(790, 730); ctx.line_to(790, 800); ctx.line_to(1040, 330); ctx.close_path(); ctx.fill()
    # head profile facing right
    setc(ctx, SKIN); circle(ctx, 500, 720, 380); ctx.fill()
    rrect(ctx, 330, 980, 300, 420, 80); ctx.fill()
    ctx.new_path(); ctx.move_to(840, 800); ctx.curve_to(930, 900, 960, 960, 900, 1000); ctx.line_to(820, 1010); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C98C6A')); ellipse(ctx, 870, 990, 18, 10); ctx.fill()
    setc(ctx, HAIR); ctx.new_path(); ctx.arc(500, 720, 385, math.pi*1.02, math.pi*1.75); ctx.line_to(500, 560); ctx.close_path(); ctx.fill()
    setc(ctx, SKIN); circle(ctx, 300, 760, 50); ctx.fill()
    # brain
    mood = 'shock' if t > tm else 'calm'
    brain(ctx, 420, 620, 0.62, t, look=(0.5, 0), mood=mood, cereb=0)
    # eye
    setc(ctx, WHITE); circle(ctx, 770, 760, 48); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 795, 760, 20 if t < tl else 12); ctx.fill()
    # nerves
    polyline(ctx, EYE_P, YELLOW, 18)
    polyline(ctx, NOSE_P, BLUE, 18)
    # signal pulse
    def dot(p, col):
        g = cairo.RadialGradient(p[0], p[1], 0, p[0], p[1], 60); g.add_color_stop_rgba(0, 1, 1, 1, 0.9); g.add_color_stop_rgba(1, *col[:3], 0)
        ctx.set_source(g); circle(ctx, p[0], p[1], 60); ctx.fill()
        setc(ctx, (1, 1, 1, 1)); circle(ctx, p[0], p[1], 16); ctx.fill()
    if ts <= t < tn:
        dot(along(EYE_P, (t - ts)/(tn - ts)*0.4), YELLOW)
    elif tn <= t < tm + 0.3:
        u = (t - tn)/(tm + 0.3 - tn)
        if u < 0.15:
            a = along(EYE_P, 0.4); b = along(NOSE_P, 0.55); dot((lerp(a[0], b[0], u/0.15), lerp(a[1], b[1], u/0.15)), BLUE)
        else:
            dot(along(NOSE_P, lerp(0.55, 1.0, (u - 0.15)/0.85)), BLUE)
    tl2 = T('нос,')
    if t > tn:
        pop_card(ctx, 300, 1180, 380, 110, tn, t, 'НЕРВ НОСА', BLUE, size1=54)
    pop_card(ctx, 760, 1180, 360, 110, t0 + 0.4, t, 'НЕРВ ГЛАЗА', hexc('#C9962A'), size1=50)
    burst(ctx, 760, 330, 0.9, tc, t, 'ЧИХАЙ!', col=RED, dur=1.0)

# --- S8: "achoo" in English
def s8(ctx, t):
    t0, t1 = SC[7], SC[8]; ta = T('По-английски'); tz = T('ачу.', 0)
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1 + 10*max(0, 1 - abs(t - tz - 0.1)/0.25))
    sunny(ctx, t); sun(ctx, 860, 330, 90, t)
    pop_card(ctx, 540, 220, 740, 150, t0 + 0.05, t, 'САМОЕ СМЕШНОЕ', RED, size1=70)
    if t > ta - 0.1:
        person(ctx, 420, 1800, 1.0, GUY2, dict(legs=False, look=(0.5, -0.5), la=(20, 25), ra=(20, 25), lid=0.5))
        if t > tz:
            sneeze_face(ctx, 420, 1800, 1.0, smooth((t - tz)/0.15))
        if t > ta:
            pop_card(ctx, 760, 640, 520, 130, ta, t, 'ПО-АНГЛИЙСКИ', hexc('#555555'), size1=56)
        burst(ctx, 780, 880, 0.95, tz, t, 'ACHOO!', dur=2.0)

# --- S9: the long name -> ACHOO
LINES = [('A', 'UTOSOMAL DOMINANT'), ('C', 'OMPELLING'), ('H', 'ELIO-'), ('O', 'PHTHALMIC'), ('O', 'UTBURST')]
def s9(ctx, t):
    t0, t1 = SC[8], SC[9]; tn = T('название'); tb = T('буквы'); ta = T('ачу.', 1)
    cam(ctx, 1.0, 540, 960, t, 0)
    sky(ctx, '#3B3350', '#221E30')
    setc(ctx, WHITE); rrect(ctx, 70, 330, 940, 900, 40); ctx.fill()
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    fl = smooth((t - ta + 0.5)/0.5)   # letters fly into a word
    for i, (L, rest) in enumerate(LINES):
        ti = tn - 0.6 + i*0.18
        if t < ti: continue
        k = popin(t, ti)
        y = 470 + i*160
        hl = smooth((t - tb - i*0.12)/0.2)
        # rest of word fades when letters fly
        size = 80
        ctx.set_font_size(size); lw = ctx.text_extents(L).x_advance
        rs = _fit(rest, 64, 760)
        ctx.save(); ctx.translate(130, y); ctx.scale(k, k)
        mtext(ctx, rest, lw + 4, 0, rs, hexc('#333333')[:3] + (1 - fl,), center=False)
        ctx.restore()
        # first letter
        lx0, ly0 = 130, y
        lx1, ly1 = 540 - 2.5*140 + i*140 + 20, 900
        lx = lerp(lx0, lx1, fl); ly = lerp(ly0, ly1, fl)
        sc = lerp(1.0 + 0.25*hl, 2.0, fl)
        col = tuple(lerp(a, b, hl) for a, b in zip(hexc('#333333'), RED))
        ctx.save(); ctx.translate(lx, ly); ctx.scale(k*sc, k*sc)
        mtext(ctx, L, 0, 0, size, col, center=False)
        ctx.restore()
    if t > ta + 0.1:
        mtext(ctx, '= АПЧХИ!', 540, 1120, 80, hexc('#2F7A4A')[:3] + (smooth((t - ta - 0.1)/0.3),))
    pop_card(ctx, 540, 200, 760, 140, t0 + 0.05, t, 'НАУЧНОЕ НАЗВАНИЕ', hexc('#B5654A'), size1=64)

# --- S10: inherited 50/50
def s10(ctx, t):
    t0, t1 = SC[9], SC[10]; tm = T('мама'); tp = T('пятьдесят', 0); tc = T('чихают')
    cam(ctx, lerp(1.0, 1.05, smooth((t - t0)/(t1 - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 540, 280, 85, t)
    person(ctx, 330, 1700, 0.85, MOM, dict(look=(0.5, -0.5), smile=0.4, la=(20, 25), ra=(40, 40)))
    if tc <= t < tc + 0.8: sneeze_face(ctx, 330, 1700, 0.85, smooth((t - tc)/0.15))
    person(ctx, 720, 1700, 0.55, KID, dict(look=(-0.5, -0.6), smile=0.6))
    pop_card(ctx, 540, 560, 700, 140, t0 + 0.1, t, 'ПО НАСЛЕДСТВУ', hexc('#B5654A'), size1=66)
    if t > tp:
        pop_card(ctx, 760, 820, 400, 180, tp, t, '50/50', RED, size1=120)

# --- S11: question + sunglasses
def s11(ctx, t):
    t0 = SC[10]; tq = T('пиши')
    cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/(DUR - t0))), 540, 960, t, 1)
    sunny(ctx, t); sun(ctx, 860, 300, 95, t)
    person(ctx, 540, 1780, 1.0, HERO, dict(legs=False, look=(0.3, -0.3), smile=0.7, la=(20, 25), ra=(150, 140)))
    pop_card(ctx, 540, 220, 820, 210, t0 + 0.05, t, 'А ТЫ ЧИХАЕШЬ', RED, 'НА СОЛНЦЕ?', hexc('#333333'), size1=70, size2=70)
    if t > tq:
        k = popin(t, tq)
        ctx.save(); ctx.translate(800, 760); ctx.scale(k, k)
        setc(ctx, WHITE); rrect(ctx, -170, -100, 340, 180, 40); ctx.fill()
        ctx.move_to(-80, 70); ctx.line_to(-120, 140); ctx.line_to(-20, 70); ctx.close_path(); ctx.fill()
        for dx in (-80, 0, 80): setc(ctx, RED); circle(ctx, dx, -10, 20); ctx.fill()
        ctx.restore()

SC = [0.0, T('Так') - 0.1, T('Ещё') - 0.1, T('Почти') - 0.1, T('Значит,') - 0.1, T('Учёные', 0) - 0.1, T('Глаз') - 0.1,
      T('А', 1) - 0.1, T('И', 4) - 0.1, T('И', 5) - 0.1, PREV('ты') - 0.1]
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11))]
CUTS = [b for (a, b, f) in SCENES[:-1]]
