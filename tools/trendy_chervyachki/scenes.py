# ================= «Что за червячки плавают перед глазами» — scenes =================
KEYS = {'ЧЕРВЯЧКОВ', 'НАСТОЯЩИЕ.', 'ВНУТРИ', 'ГЕЛЕМ.', 'КОМОЧКИ.', 'ТЕНЬ.', 'УДИРАЕТ!', 'КАЧАЕТСЯ', 'ПОВОРОТ.', 'ГОЛУБОЕ', 'НЕБО,', 'СОЛНЦЕ.',
        'СВЕТЛЫЕ', 'ТОЧКИ?', 'БЕЛЫЕ', 'КРОВЯНЫЕ', 'КЛЕТКИ.', 'СОСУДАМ', 'ПОГЛОЩАЮТ,', 'ПРОПУСКАЮТ.', 'КРОВЬ!', 'МНОГО', 'ВСПЫШКИ,', 'СРОЧНО',
        'ВРАЧУ.', 'СВОИХ?', 'КОММЕНТАРИЯХ.'}
NAVY = hexc('#2E4A6B'); DARK = hexc('#141414')
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
HERO2 = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#5A3A22'))
GELC = hexc('#BFE3EC'); GELD = hexc('#9CCFDD'); RETINA = hexc('#E8833A'); IRIS = hexc('#6B4630'); SCL = hexc('#FAF6EE')
RBC = hexc('#D9483B'); RBC2 = hexc('#B3372C'); INK = hexc('#3E4C60')

def floater(ctx, x, y, s, t, seed=0, a=0.55, face=False, look=(0, 0), scared=False, rot=0.0, n=9, col=INK):
    """translucent squiggle; drawn as one group so overlaps stay even"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group()
    pts = [(-i*34 + 34*(n - 1)/2, 34*math.sin(i*0.85 + t*(9 if scared else 2.2) + seed) + 10*math.sin(i*1.9 + seed*2)) for i in range(n)]
    def curve():
        ctx.move_to(*pts[0]); px, py = pts[0]
        for i in range(1, n - 1):
            qx, qy = pts[i]; mx, my = (qx + pts[i+1][0])/2, (qy + pts[i+1][1])/2
            ctx.curve_to(px + (qx - px)*2/3, py + (qy - py)*2/3, mx + (qx - mx)*2/3, my + (qy - my)*2/3, mx, my); px, py = mx, my
        ctx.line_to(*pts[-1]); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, col); ctx.set_line_width(46); curve()
    ctx.set_operator(cairo.OPERATOR_SOURCE); setc(ctx, col[:3] + (0.35,)); ctx.set_line_width(26); curve()
    ctx.set_operator(cairo.OPERATOR_OVER)
    if face:
        setc(ctx, col); circle(ctx, pts[0][0], pts[0][1], 44); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if face:
        hx, hy = pts[0]
        for ex in (-17, 17):
            setc(ctx, WHITE); circle(ctx, hx + ex, hy - 6, 17); ctx.fill()
            setc(ctx, DARK); circle(ctx, hx + ex + look[0]*7, hy - 6 + look[1]*7, 6); ctx.fill()
        setc(ctx, hexc('#FFFFFF')); ctx.set_line_width(5); ctx.new_path()
        if scared: ellipse(ctx, hx, hy + 24, 8, 10); ctx.fill()
        else: ctx.arc(hx, hy + 14, 13, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
    ctx.restore()

def day_sky(ctx, t, clouds=True):
    sky(ctx, '#4E9FD6', '#BFE3F2', -400, 2100)
    if clouds:
        cloud(ctx, 40 + 5*math.sin(t*0.5), 500, 0.9, hexc('#DDF0F8')); cloud(ctx, 800 + 5*math.sin(t*0.4), 640, 0.85, hexc('#DDF0F8'))

def hills(ctx):
    setc(ctx, hexc('#4FA36B')); ellipse(ctx, 200, 1620, 800, 330); ctx.fill(); ctx.rectangle(-900, 1600, 2900, 900); ctx.fill()
    setc(ctx, hexc('#3E8A58')); ellipse(ctx, 950, 1850, 900, 500); ctx.fill()

def eye_cut(ctx, cx, cy, R, ang=0.0, lens=True):
    """side cut of an eye: cornea and lens on the left, retina on the right"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    setc(ctx, YELLOW); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(0.24*R)   # optic nerve
    ctx.move_to(0.9*R, 0.28*R); ctx.curve_to(1.1*R, 0.36*R, 1.2*R, 0.42*R, 1.32*R, 0.56*R); ctx.stroke()
    setc(ctx, hexc('#D6EFF5')); circle(ctx, -0.62*R, 0, 0.56*R); ctx.fill()
    setc(ctx, SCL); circle(ctx, 0, 0, R); ctx.fill()
    setc(ctx, hexc('#D6EFF5')); ctx.new_path(); ctx.arc(0, 0, 1.005*R, math.pi - 0.53, math.pi + 0.53); ctx.line_to(0, 0); ctx.close_path(); ctx.fill()
    setc(ctx, RETINA); circle(ctx, 0, 0, 0.91*R); ctx.save(); ctx.clip(); ctx.rectangle(-0.3*R, -R, 1.4*R, 2*R); ctx.fill(); ctx.restore()
    g = cairo.RadialGradient(-0.2*R, -0.3*R, 0, 0, 0, 0.84*R); g.add_color_stop_rgb(0, *hexc('#D9F1F5')[:3]); g.add_color_stop_rgb(1, *GELD[:3])
    ctx.set_source(g); circle(ctx, 0, 0, 0.84*R); ctx.fill()
    if lens:
        setc(ctx, hexc('#D6EFF5')); ctx.save(); circle(ctx, 0, 0, 0.84*R); ctx.clip(); ctx.rectangle(-R, -R, 0.36*R, 2*R); ctx.fill(); ctx.restore()
        setc(ctx, IRIS)
        rrect(ctx, -0.70*R, -0.56*R, 0.08*R, 0.36*R, 0.04*R); ctx.fill(); rrect(ctx, -0.70*R, 0.20*R, 0.08*R, 0.36*R, 0.04*R); ctx.fill()
        setc(ctx, hexc('#FFFFFF')); ellipse(ctx, -0.53*R, 0, 0.12*R, 0.32*R); ctx.fill()
        setc(ctx, hexc('#E4F4F8')); ellipse(ctx, -0.51*R, 0, 0.08*R, 0.26*R); ctx.fill()
    ctx.restore()

def big_eye(ctx, cx, cy, R, look=(0, 0), iris='#6FA84F', iris2='#4C8036'):
    """front view of an eyeball"""
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, cx + 10, cy + 22, R); ctx.fill()
    setc(ctx, SCL); circle(ctx, cx, cy, R); ctx.fill()
    ix, iy = cx + look[0]*R*0.3, cy + look[1]*R*0.3
    setc(ctx, hexc(iris2)); circle(ctx, ix, iy, 0.62*R); ctx.fill()
    setc(ctx, hexc(iris)); circle(ctx, ix, iy, 0.55*R); ctx.fill()
    setc(ctx, hexc(iris2)); ctx.set_line_width(0.02*R); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(28):
        a = i*2*math.pi/28; ctx.move_to(ix + math.cos(a)*0.36*R, iy + math.sin(a)*0.36*R); ctx.line_to(ix + math.cos(a)*0.50*R, iy + math.sin(a)*0.50*R); ctx.stroke()
    setc(ctx, DARK); circle(ctx, ix, iy, 0.30*R); ctx.fill()
    setc(ctx, (1, 1, 1, 0.9)); circle(ctx, ix - 0.2*R, iy - 0.24*R, 0.09*R); ctx.fill()

def wbc(ctx, x, y, r, t, mood='smile', look=(0.5, 0)):
    setc(ctx, (0, 0, 0, 0.15)); circle(ctx, x + 6, y + 10, r*1.05); ctx.fill()
    setc(ctx, hexc('#FFFFFF')); ctx.new_path()
    for i in range(144):
        a = i*2*math.pi/144; rr = r*(1 + 0.05*math.sin(a*8 + t*4)); ctx.line_to(x + rr*math.cos(a), y + rr*math.sin(a))
    ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#DDD3EC')); circle(ctx, x, y + r*0.05, r*0.8); ctx.fill()
    for sx in (-1, 1):
        setc(ctx, WHITE); circle(ctx, x + sx*r*0.32, y - r*0.1, r*0.25); ctx.fill()
        setc(ctx, DARK); circle(ctx, x + sx*r*0.32 + look[0]*r*0.1, y - r*0.1 + look[1]*r*0.1, r*0.08); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.move_to(x - r*0.25, y + r*0.25); ctx.curve_to(x - r*0.12, y + r*0.55, x + r*0.12, y + r*0.55, x + r*0.25, y + r*0.25); ctx.close_path(); ctx.fill()

def rbc(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    setc(ctx, RBC); ellipse(ctx, 0, 0, r, r*0.82); ctx.fill(); setc(ctx, RBC2); ellipse(ctx, 0, 0, r*0.52, r*0.4); ctx.fill(); ctx.restore()

def dots_sky(ctx, t, t0, n=16, region=(60, 250, 1020, 1380)):
    """fast bright dots on short winding paths, each lives < 1 s"""
    for i in range(n):
        life = 0.85; ph = (t - t0)/life + i*0.618; k = math.floor(ph); u = ph - k
        if t < t0 + i*0.03: continue
        rnd = random.Random(i*100 + k)
        x0 = rnd.uniform(region[0] + 120, region[2] - 120); y0 = rnd.uniform(region[1] + 100, region[3] - 100); a = rnd.uniform(0, 6.28); L = 260
        def P(v): return (x0 + math.cos(a)*L*(v - 0.5) - math.sin(a)*38*math.sin(v*9 + i), y0 + math.sin(a)*L*(v - 0.5) + math.cos(a)*38*math.sin(v*9 + i))
        al = math.sin(math.pi*u)
        for j in range(7):
            v = u - j*0.035
            if v < 0: break
            x, y = P(v); setc(ctx, (1, 1, 1, al*(0.95 if j == 0 else 0.45*(1 - j/7)))); circle(ctx, x, y, 17 - j*1.8); ctx.fill()

def bolt(ctx, x, y, s, a=1.0, flip=1):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); setc(ctx, YELLOW[:3] + (a,))
    for i, (px, py) in enumerate(((20, -110), (-45, 15), (-5, 15), (-25, 110), (50, -25), (8, -25))):
        (ctx.move_to if i == 0 else ctx.line_to)(px, py)
    ctx.close_path(); ctx.fill(); ctx.restore()

def sun(ctx, x, y, r, t):
    setc(ctx, YELLOW)
    for i in range(12):
        a = i*math.pi/6 + t*0.4; ctx.save(); ctx.translate(x, y); ctx.rotate(a); rrect(ctx, r*1.2, -r*0.09, r*0.4, r*0.18, r*0.09); ctx.fill(); ctx.restore()
    circle(ctx, x, y, r); ctx.fill()

FL = ((250, 620, 0.95, 1), (800, 480, 1.05, 4), (830, 1000, 0.8, 7), (210, 1060, 0.75, 9))
# s1: worms in front of the eyes
def s1(ctx, t):
    cam(ctx, 1.05 + 0.02*t, 540, 900, t)
    day_sky(ctx, t); hills(ctx)
    person(ctx, 540, 1700, 1.15, HERO, dict(look=(0.9*math.sin(t*2.2), -0.3 + 0.5*math.sin(t*1.5)), brow=0.5, mouth=0.35))
    for i, (x, y, s, sd) in enumerate(FL):
        k = popin(t, 0.15 + i*0.18)
        if k > 0: floater(ctx, x + 35*math.sin(t*1.1 + sd), y + 25*math.sin(t*0.9 + sd*2), s*k, t, sd, 0.6, face=True, look=(0.5*math.sin(t + sd), 0.3), rot=0.4*math.sin(sd))
    label(ctx, 540, 330, 'ОНИ НАСТОЯЩИЕ!', RED, T('настоящие') - 0.1, t, 70)

# s2: they swim inside the eye
def s2(ctx, t):
    t0 = SC[1]; u = t - t0
    cam(ctx, 1.0 + 0.06*u, 540, 840, t)
    bg_lab(ctx, '#3B5A7A', '#22324A')
    R = 430; big_eye(ctx, 540, 840, R, (0.15*math.sin(t*1.5), 0.1*math.sin(t)))
    ctx.save(); circle(ctx, 540, 840, R - 6); ctx.clip()
    for i, (dx, dy, s, sd) in enumerate(((-190, -190, 0.75, 1), (170, 10, 0.85, 4), (-110, 210, 0.75, 7))):
        floater(ctx, 540 + dx + 60*math.sin(t*1.3 + sd), 840 + dy + 30*math.cos(t*1.1 + sd), s, t, sd, 0.85, face=True, look=(0.6, 0), rot=0.3*math.sin(t + sd), col=hexc('#7C90A8'))
    ctx.restore()
    label(ctx, 540, 270, 'ВНУТРИ ГЛАЗА', NAVY, T('внутри') - 0.1, t, 70)

# s3: gel
def s3(ctx, t):
    t0 = SC[2]; u = t - t0
    cam(ctx, 1.0 + 0.02*u, 540, 900, t)
    bg_lab(ctx, '#4A3358', '#2A2036')
    eye_cut(ctx, 520, 860, 400)
    k = smooth((t - T('прозрачным') + 0.2)/0.6)
    if k > 0:
        ctx.save(); circle(ctx, 520, 860, 336); ctx.clip(); setc(ctx, (1, 1, 1, 0.55*k))
        for i in range(9):
            bx = 430 + (i*71 % 400); by = 1160 - ((i*133 + u*60) % 640); circle(ctx, bx, by, 12 + (i % 3)*7); ctx.fill()
        ctx.restore()
    label(ctx, 540, 300, 'ГЛАЗ В РАЗРЕЗЕ', NAVY, t0 + 0.1, t, 58)
    label(ctx, 800, 1330, 'ГЕЛЬ', RED, T('гелем') - 0.2, t, 66, 590, 960)

# s4: fibres clump together
def s4(ctx, t):
    t0 = SC[3]
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 900, t)
    sky(ctx, '#CFECF2', '#86BFD0', -400, 2100)
    k = smooth((t - T('волокна') + 0.1)/1.2)
    cs = ((330, 720), (760, 900), (400, 1160))
    rnd = random.Random(5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(42):
        cx, cy = cs[i % 3]; hx, hy = rnd.uniform(0, 1080), rnd.uniform(430, 1400); a = rnd.uniform(0, 3.14); L = rnd.uniform(150, 260)
        ex, ey = cx + rnd.uniform(-60, 60), cy + rnd.uniform(-45, 45)
        x, y = lerp(hx, ex, k), lerp(hy, ey, k) ; L = lerp(L, 130, k); a += 0.15*math.sin(t*2 + i) + 1.5*k
        dx, dy = math.cos(a)*L/2, math.sin(a)*L/2; w = 22*math.sin(t*2 + i) + 40
        setc(ctx, hexc('#4F7F96')[:3] + (lerp(0.55, 0.8, k),)); ctx.set_line_width(lerp(7, 11, k))
        ctx.move_to(x - dx, y - dy); ctx.curve_to(x - dx*0.3 - dy/L*w, y - dy*0.3 + dx/L*w, x + dx*0.3 + dy/L*w, y + dy*0.3 - dx/L*w, x + dx, y + dy); ctx.stroke()
    q = popin(t, T('комочки') - 0.1)
    if q > 0:
        for i, (cx, cy) in enumerate(cs):
            for ex in (-26, 26):
                setc(ctx, WHITE); circle(ctx, cx + ex*q, cy, 26*q); ctx.fill(); setc(ctx, DARK); circle(ctx, cx + ex*q + 6*math.sin(t*3 + i), cy + 3, 9*q); ctx.fill()
    if t < T('комочки') - 0.1: label(ctx, 540, 320, 'ВОЛОКНА ГЕЛЯ', NAVY, T('волокна') - 0.15, t, 62)
    else: label(ctx, 540, 320, 'КОМОЧКИ', RED, T('комочки') - 0.1, t, 72)

# s5: light -> shadow on the retina
def s5(ctx, t):
    t0 = SC[4]; u = t - t0
    cam(ctx, 1.0 + 0.02*u, 540, 900, t)
    bg_lab(ctx, '#3B3350', '#241F30')
    R = 370; cx, cy = 615, 860
    eye_cut(ctx, cx, cy, R)
    k = smooth(u/0.7); gx, gy = cx + 60, cy - 10
    sh = smooth((t - T('тень') + 0.35)/0.35)
    xr = cx + 0.84*R
    # light: a bundle through the pupil, interrupted behind the clump
    for dy in (-60, -36, -12, 12, 36, 60):
        blocked = abs(dy) < 30; x1 = lerp(95, gx - 60 if blocked else xr - 6, k)
        setc(ctx, hexc('#FFE08A')[:3] + (0.9,)); ctx.set_line_width(13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(95, cy - 10 + dy); ctx.line_to(x1, cy - 10 + dy); ctx.stroke()
    sun(ctx, 95, cy - 10, 52, t)
    if sh > 0:
        setc(ctx, (0.1, 0.12, 0.2, 0.35*sh)); ctx.move_to(gx + 40, gy - 27); ctx.line_to(xr, gy - 27); ctx.line_to(xr, gy + 27); ctx.line_to(gx + 40, gy + 27); ctx.close_path(); ctx.fill()
        setc(ctx, (0.08, 0.08, 0.14, 0.95*sh)); rrect(ctx, xr - 8, gy - 44, 30, 88, 14); ctx.fill()
    floater(ctx, gx, gy, 0.40, t, 2, 0.95, face=True, look=(-0.8, 0))
    label(ctx, 540, 300, 'СВЕТ', hexc('#B8860B'), T('свет') - 0.05, t, 62) if t < T('тень') - 0.15 else label(ctx, 540, 300, 'ТЫ ВИДИШЬ ТЕНЬ', RED, T('тень') - 0.1, t, 68)
    label(ctx, 820, 1340, 'СЕТЧАТКА', NAVY, T('сетчатке') - 0.15, t, 56, xr - 60, cy + 235)

# s6: look straight at it - it flees
def s6(ctx, t):
    t0 = SC[5]; u = t - t0
    tr = T('удирает') - 0.35; e = smooth((t - tr)/0.9)
    cam(ctx, 1.0 + 0.015*u, 540, 900, t)
    day_sky(ctx, t)
    wx, wy = 560 + 12*math.sin(t*2), 800
    ax = lerp(170, 540, smooth((t - T('посмотреть'))/1.0)); ay = lerp(1150, 800, smooth((t - T('посмотреть'))/1.0))
    x = lerp(wx, 790, e); y = lerp(wy, 560, e) + 18*math.sin(t*3)*e
    ax = lerp(ax, 470, e); ay = lerp(ay, 880, e)
    near = t > tr - 0.4
    if 0.02 < e < 0.95:
        for i in range(3):
            setc(ctx, (1, 1, 1, 0.8)); rrect(ctx, x - 330 - i*25, y + 60 + i*45, 130, 14, 7); ctx.fill()
    floater(ctx, x, y, 1.15, t, 3, 0.7, face=True, look=(-0.9, 0.7) if near else (0.3, -0.2), scared=near, rot=-0.3*e)
    # gaze sight
    setc(ctx, RED); ctx.set_line_width(14); circle(ctx, ax, ay, 120); ctx.stroke()
    for a in range(4):
        c, s = math.cos(a*math.pi/2), math.sin(a*math.pi/2); ctx.move_to(ax + c*95, ay + s*95); ctx.line_to(ax + c*150, ay + s*150); ctx.stroke()
    circle(ctx, ax, ay, 12); ctx.fill()
    label(ctx, 540, 300, 'СМОТРИ ПРЯМО НА НЕГО', NAVY, t0 + 0.15, t, 56) if t < tr else label(ctx, 540, 300, 'УДИРАЕТ!', RED, tr, t, 76)
    person(ctx, 540, 1860, 0.85, HERO, dict(look=(clamp((ax - 540)/250, -1, 1), -1), brow=0.4, mouth=0.1))

# s7: the gel lags behind the eye
def s7(ctx, t):
    t0 = SC[6]; u = t - t0
    cam(ctx, 1.0 + 0.015*u, 540, 900, t)
    bg_lab(ctx, '#2F5A58', '#1E3436')
    a = 0.42*math.sin(u*4.2); lag = 0.42*math.sin(u*4.2 - 1.0)
    eye_cut(ctx, 530, 860, 400, a)
    ctx.save(); ctx.translate(530, 860); ctx.rotate(lag*1.5)
    for (x, y, s, sd) in ((60, -150, 0.5, 1), (110, 60, 0.55, 4), (-40, 190, 0.45, 8)):
        floater(ctx, x, y, s, t, sd, 0.85, face=True, look=(0.5*math.cos(u*4), 0), rot=0.5*(lag - a))
    ctx.restore()
    v = math.cos(u*4.2); sg = 1 if v > 0 else -1
    setc(ctx, YELLOW); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a0, a1 = -math.pi/2 - 0.45, -math.pi/2 + 0.45; ctx.new_path(); ctx.arc(530, 860, 470, a0, a1); ctx.stroke()
    ae = a1 if sg > 0 else a0; ex, ey = 530 + math.cos(ae)*470, 860 + math.sin(ae)*470; tx, ty = -math.sin(ae)*sg, math.cos(ae)*sg; nx, ny = math.cos(ae), math.sin(ae)
    ctx.move_to(ex + tx*55, ey + ty*55); ctx.line_to(ex + nx*38, ey + ny*38); ctx.line_to(ex - nx*38, ey - ny*38); ctx.close_path(); ctx.fill()
    label(ctx, 540, 260, 'ГЕЛЬ КАЧАЕТСЯ', NAVY, T('гель') - 0.05, t, 62)

# s8: twist
def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t)
    sky(ctx, '#2F5C9A', '#7FB8DE', -400, 2300)
    burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

# s9: blue sky, not the sun
def s9(ctx, t):
    t0 = SC[8]; u = t - t0
    cam(ctx, 1.0 + 0.015*u, 540, 900, t)
    sky(ctx, '#2F86CC', '#A8DAF0', -400, 2100); hills(ctx)
    sun(ctx, 820, 560, 95, t)
    k = popin(t, T('только') - 0.05)
    if k > 0:
        setc(ctx, RED); ctx.set_line_width(26); circle(ctx, 820, 560, 175*k); ctx.stroke()
        ctx.move_to(820 - 124*k, 560 - 124*k); ctx.line_to(820 + 124*k, 560 + 124*k); ctx.stroke()
    person(ctx, 350, 1480, 1.0, HERO, dict(look=(-0.6, -1), brow=0.6, smile=0.7, la=(150, 10), ra=(20, 10)))
    label(ctx, 540, 260, 'ГОЛУБОЕ НЕБО', NAVY, T('голубое') - 0.1, t, 62) if t < T('только') - 0.05 else label(ctx, 540, 260, 'НЕ НА СОЛНЦЕ!', RED, T('только') - 0.05, t, 62)

# s10: the dots
def s10(ctx, t):
    t0 = SC[9]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t)
    sky(ctx, '#2A78C0', '#5FAEE0', -400, 2300)
    dots_sky(ctx, t, t0 - 0.5, 22)
    label(ctx, 540, 270, 'ВИДИШЬ ТОЧКИ?', NAVY, T('точки') - 0.15, t, 66)

# s11: not clumps - white blood cells
def s11(ctx, t):
    t0 = SC[10]; tw = T('твои') - 0.2
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    if t < tw:
        bg_lab(ctx, '#3B5A7A', '#22324A')
        floater(ctx, 540, 840, 1.7, t, 3, 0.95, face=True, look=(0, 0.4), col=hexc('#8FA3BA'))
        xcross(ctx, 540, 860, 3.6, popin(t, T('не', 1) - 0.1))
        label(ctx, 540, 320, 'НЕ КОМОЧКИ', RED, T('не', 1) - 0.1, t, 68)
    else:
        bg_lab(ctx, '#8E2F33', '#4A1A22')
        for i in range(8):
            x = (i*173 + 130*(t - tw)) % 1300 - 110; rbc(ctx, x, 520 + (i*271 % 860), 62, t + i)
        k = popin(t, tw); wbc(ctx, 540, 880, max(1, 270*k), t, look=(0.6*math.sin(t*3), 0))
        label(ctx, 540, 320, 'БЕЛЫЕ КРОВЯНЫЕ КЛЕТКИ', NAVY, T('белые') - 0.1, t, 60)

def vessel(ctx, y, h):
    setc(ctx, hexc('#F0A7A0')); ctx.rectangle(-900, y - h/2 - 22, 2900, h + 44); ctx.fill()
    setc(ctx, hexc('#8E2F33')); ctx.rectangle(-900, y - h/2, 2900, h); ctx.fill()

# s12: running along the capillaries in front of the retina
def s12(ctx, t):
    t0 = SC[11]; u = t - t0
    cam(ctx, 1.0 + 0.015*u, 540, 900, t)
    sky(ctx, '#3A2B52', '#2A2036', -400, 2300)
    setc(ctx, RETINA); ctx.rectangle(-900, 1180, 2900, 900); ctx.fill()
    setc(ctx, hexc('#C96A2A'))
    for i in range(-2, 14): rrect(ctx, i*100 - 20, 1215, 60, 200, 30); ctx.fill()
    setc(ctx, hexc('#F2A25E'));
    for i in range(-2, 14): circle(ctx, i*100 + 10, 1245, 17); ctx.fill()
    vessel(ctx, 820, 300)
    wx = 200 + 260*u
    for i in range(-5, 5):
        x = wx + i*270
        if i == 0: continue
        rbc(ctx, x, 820 + 50*math.sin(i*2.1 + t*2), 92, 0.5*math.sin(t*2 + i))
    for j in range(3): setc(ctx, (1, 1, 1, 0.7)); rrect(ctx, wx - 175 + 8*math.sin(t*20 + j), 775 + j*42, 36, 10, 5); ctx.fill()
    wbc(ctx, wx, 820 - 14*abs(math.sin(t*9)), 128, t, look=(0.9, 0))
    label(ctx, 540, 380, 'СОСУД', RED, T('сосудам') - 0.15, t, 62)
    label(ctx, 540, 1335, 'СЕТЧАТКА', NAVY, T('сетчаткой') - 0.15, t, 60)

# s13: red absorb blue light, white let it through
def s13(ctx, t):
    t0 = SC[12]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    sky(ctx, '#232A52', '#1C2038', -400, 2300)
    setc(ctx, RETINA); ctx.rectangle(-900, 1220, 2900, 900); ctx.fill()
    vessel(ctx, 820, 290)
    tb = T('белые', 1) - 0.1; tp = T('пропускают') - 0.15
    cells = (190, 890); blue = hexc('#5CB4FF')
    kl = smooth((t - T('синий') + 0.2)/0.4)
    def ray(x, y1, a=1.0):
        setc(ctx, blue[:3] + (a,)); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(x, 400); ctx.line_to(x, y1); ctx.stroke()
        ctx.move_to(x, y1 + 34); ctx.line_to(x - 30, y1 - 10); ctx.line_to(x + 30, y1 - 10); ctx.close_path(); ctx.fill()
    kw = smooth((t - tp)/0.35)
    if kw > 0:
        setc(ctx, (0.75, 0.9, 1, 0.35*kw)); ctx.move_to(430, 400); ctx.line_to(650, 400); ctx.line_to(690, 1230); ctx.line_to(390, 1230); ctx.close_path(); ctx.fill()
        setc(ctx, (1, 1, 1, 0.95*kw)); ellipse(ctx, 540, 1262, 170*kw, 34); ctx.fill()
    for c in cells:
        for dx in (-65, 0, 65):
            if kl > 0: ray(c + dx, lerp(420, 670, kl))
        if t > T('поглощают'):
            setc(ctx, (0.05, 0.05, 0.1, 0.45*smooth((t - T('поглощают'))/0.3))); ellipse(ctx, c, 1262, 150, 30); ctx.fill()
    for c in cells: rbc(ctx, c, 820, 130 + 5*math.sin(t*6), 0.1*math.sin(t*2 + c))
    for dx in (-60, 0, 60):
        if kl > 0: ray(540 + dx, lerp(420, 660, kl) if kw == 0 else lerp(660, 1170, kw), 1 if abs(dx) > 0 or kw == 0 else 0.9)
    ctx.save(); wbc(ctx, 540, 820, 128, t, look=(0, 0)); ctx.restore()
    label(ctx, 540, 320, 'СИНИЙ СВЕТ', NAVY, T('синий') - 0.1, t, 60)
    label(ctx, 205, 1070, 'СТОП', RED, T('поглощают') - 0.05, t, 54); label(ctx, 875, 1070, 'СТОП', RED, T('поглощают') + 0.05, t, 54)
    if t > tp: label(ctx, 540, 1365, 'СВЕТЛАЯ ТОЧКА', GREEN, tp + 0.1, t, 54)

# s14: you literally see your blood flowing
def s14(ctx, t):
    t0 = SC[13]; u = t - t0
    cam(ctx, 1.0 + 0.03*u, 540, 860, t, shake=5)
    sky(ctx, '#2A78C0', '#8CCBEC', -400, 2300)
    dots_sky(ctx, t, t0 - 0.5, 12, (60, 200, 1020, 760))
    x, y, s = 540, 1600, 1.3
    person(ctx, x, y, s, HERO, dict(look=(0.4*math.sin(t*4), -0.9), brow=0.9, mouth=0.9, la=(38, 62), ra=(38, 62)))
    if t > T('внутри', 1) - 0.1:
        k = smooth((t - T('внутри', 1) + 0.1)/0.4)
        # round window on the chest: blood running inside
        cx, cy, rr = 540, 1085, 128*popin(t, T('внутри', 1) - 0.1)
        setc(ctx, WHITE); circle(ctx, cx, cy, rr + 14); ctx.fill()
        ctx.save(); circle(ctx, cx, cy, rr); ctx.clip(); setc(ctx, hexc('#8E2F33')); ctx.rectangle(cx - 200, cy - 200, 400, 400); ctx.fill()
        for i in range(12):
            x2 = cx - 200 + (i*137 + 330*t) % 400; y2 = cy - 90 + (i % 4)*60
            if i % 6 == 2: wbc(ctx, x2, y2, 34, t)
            else: rbc(ctx, x2, y2, 27, t + i)
        ctx.restore()
    label(ctx, 540, 280, 'ЭТО ТВОЯ КРОВЬ!', RED, T('течёт') - 0.1, t, 68)

# s15: warning
def s15(ctx, t):
    t0 = SC[14]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t)
    td = T('срочно') - 0.12
    if t < td:
        bg_lab(ctx, '#7A4A3A', '#3A2420')
        eye = (540, 840); R = 400
        fl = t > T('вспышки') - 0.15
        big_eye(ctx, *eye, R, (0, 0))
        ctx.save(); circle(ctx, *eye, R - 6); ctx.clip()
        rnd = random.Random(8)
        for i in range(13):
            x, y = 540 + rnd.uniform(-300, 300), 840 + rnd.uniform(-300, 300); k = popin(t, T('червячков', 1) + i*0.07)
            if k > 0: floater(ctx, x + 20*math.sin(t*2 + i), y, 0.42*k, t, i, 0.95, rot=rnd.uniform(-1, 1), col=hexc('#5C6C84'))
        ctx.restore()
        if fl:
            f = 0.5 + 0.5*math.sin(t*16)
            for i, (x, y, fp) in enumerate(((130, 560, 1), (950, 560, -1), (150, 1190, 1), (930, 1190, -1))): bolt(ctx, x, y, 1.1*popin(t, T('вспышки') - 0.15 + i*0.05), 0.55 + 0.45*f, fp)
        label(ctx, 540, 280, 'ВДРУГ МНОГО', RED, T('вдруг') - 0.1, t, 64) if not fl else label(ctx, 540, 280, 'ВСПЫШКИ', RED, T('вспышки') - 0.15, t, 72)
    else:
        bg_lab(ctx, '#35706B', '#1F3A3F')
        person(ctx, 540, 1440, 1.0, DOC, dict(look=(0, 0), brow=-0.3, mouth=0.3, la=(15, 10), ra=(130, 25)))
        setc(ctx, WHITE); circle(ctx, 200, 760, 100); ctx.fill(); setc(ctx, RED); rrect(ctx, 180, 696, 40, 128, 8); ctx.fill(); rrect(ctx, 136, 740, 128, 40, 8); ctx.fill()
        pop_card(ctx, 540, 400, 840, 180, td + 0.05, t, 'СРОЧНО К ВРАЧУ', RED, size1=86)

# s16: CTA
def s16(ctx, t):
    t0 = SC[15]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    day_sky(ctx, t); hills(ctx)
    f = 10*math.sin(t*6)
    person(ctx, 300, 1430, 0.82, HERO, dict(look=(0.5, -0.9), brow=0.5, mouth=0.4, ra=(150 + f*0.5, 8)))
    person(ctx, 780, 1430, 0.82, HERO2, dict(look=(-0.5, -0.9), smile=0.7, la=(150 - f*0.5, 8)))
    floater(ctx, 540 + 30*math.sin(t*1.5), 700, 1.0, t, 3, 0.75, face=True, look=(0.5*math.sin(t*3), 0.4))
    label(ctx, 540, 300, 'А ТЫ ВИДЕЛ СВОИХ?', RED, t0 + 0.05, t, 64)
    label(ctx, 540, 450, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 52)

SC = [0.0, PREV('плавают') - 0.08, T('глаз') - 0.08, T('с') - 0.1, T('свет') - 0.12, T('попробуй') - 0.08, T('гель') - 0.1, PREV('теперь') - 0.06,
      T('взгляни') - 0.04, T('заметил') - 0.1, T('это') - 0.1, T('они', 1) - 0.08, T('красные') - 0.12, PREV('буквально') - 0.08, T('но') - 0.12, PREV('видел', 0, 2) - 0.08]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16))]
CUTS = [b for (a, b, f) in SCENES[:-1]]

