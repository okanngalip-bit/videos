# ================= «Как кошка приземляется на лапы» — scenes =================
KEYS = {'ЛАПЫ.', 'КАК?!', '1894', 'МАРЕ', 'КАДРОМ.', 'НЕЛЬЗЯ!', 'ОТТОЛКНУТЬСЯ,', 'СЕКРЕТ', 'ГИБКИЙ', 'ПОЗВОНОЧНИК.', 'ПОЯСЕ.',
        'ПЕРЕДНЯЯ', 'БЫСТРО', 'ЗАДНЯЯ', 'ОБРАТНУЮ', 'НАОБОРОТ.', 'ВНИЗ.', 'ПОВОРОТ.', 'СТО', 'ТРИДЦАТЬ', 'ДВЕ', 'СЕДЬМОГО',
        'РЕЖЕ!', 'СТА', 'КИЛОМЕТРОВ', 'ПАРАШЮТ.', 'СОМНЕНИЯ:', 'НЕСЛИ.', 'ЗАКРЫВАЙТЕ!', 'КОММЕНТАРИЯХ.'}
FUR = hexc('#E8944A'); FUR2 = hexc('#C9722E'); CREAM = hexc('#FBEBD3'); EAR = hexc('#F2A7A0')
WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B'); DARK = hexc('#141414'); BLUE = hexc('#5FA8D3'); ORANGE = hexc('#E8833A')
MAREY = dict(top=hexc('#3A3A40'), pants=hexc('#2C2C30'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=hexc('#8A2A2A'), hair=hexc('#6A6A6A'))
VET = dict(top=hexc('#F2EFE8'), pants=hexc('#3A5F7F'), shoes=hexc('#151515'), shirt=hexc('#7FC4C0'), tie=hexc('#2F6B6F'), hair=hexc('#2A1A12'))
VET2 = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), hair=hexc('#C98A3A'))
SCI1 = dict(top=hexc('#2F3A4F'), pants=hexc('#252C3B'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=RED, hair=hexc('#9A968E'))
SCI2 = dict(top=hexc('#5B3A2E'), pants=hexc('#2C2C30'), shoes=hexc('#151515'), shirt=hexc('#F2EFE8'), tie=hexc('#2F3A4F'), hair=hexc('#1E1B1A'))
HOST = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))

def beard(ctx, x, y, s, col=hexc('#7A7A7A')):
    hx, hy = head_c(x, y, s); setc(ctx, col)
    ctx.new_path(); ctx.move_to(hx - 105*s, hy + 30*s); ctx.curve_to(hx - 100*s, hy + 190*s, hx + 100*s, hy + 190*s, hx + 105*s, hy + 30*s)
    ctx.curve_to(hx + 60*s, hy + 60*s, hx - 60*s, hy + 60*s, hx - 105*s, hy + 30*s); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 80*s, 18*s, 6*s); ctx.fill()

def half(ctx, cx, roll, tuck, front):
    """one half of a falling cat seen from the side. roll 0 = paws down, pi = paws up."""
    d = math.cos(roll); side = math.sin(roll)
    # legs first (behind body when pointing away)
    L = lerp(120, 45, tuck)
    for k, lx in enumerate((cx + (40 if front else -40), cx + (-10 if front else 10))):
        col = FUR2 if k else FUR
        ex = lx + (28 if front else -28)*tuck*(1 if d > 0 else -1)
        ey = d*(40 + L)
        poly(ctx, ((lx, 20*d), (ex, ey)), 46, col)
        setc(ctx, CREAM); circle(ctx, ex, ey + 6*d, 26); ctx.fill()
    setc(ctx, FUR); ellipse(ctx, cx, 0, 125, 82); ctx.fill()
    # belly towards the paws, stripes on the back
    if abs(d) > 0.08:
        setc(ctx, CREAM); ellipse(ctx, cx, 48*d, 92, 30*abs(d)); ctx.fill()
    setc(ctx, FUR2)
    for k in (-1, 0, 1):
        sx = cx + k*44; ctx.save(); ctx.translate(sx, -62*d); ctx.scale(1, max(0.15, abs(d))); rrect(ctx, -10, -18, 20, 36, 9); ctx.fill(); ctx.restore()
    if abs(side) > 0.5:  # side stripes when the half is turned edge-on
        for k in (-1, 1):
            rrect(ctx, cx + k*40 - 9, -40, 18, 80, 9); ctx.fill()

def fcat(ctx, x, y, s, t, rf=math.pi, rb=math.pi, tf=0.0, tb=0.0, bend=0.0, eye='big', look=(0, 0), tail=True, mouth='w'):
    """falling cat, side view, head to the right. rf/rb = roll of front/back half; tf/tb = paws tucked 0..1."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    db = math.cos(rb)
    if tail:
        sw = 18*math.sin(t*5)
        poly(ctx, _b((-190, 0), (-300, -40*db), (-340 + sw, -160*db), (-280 + sw, -230*db)), 40, FUR)
        poly(ctx, _b((-190, 0), (-300, -40*db), (-340 + sw, -160*db), (-280 + sw, -230*db))[-4:], 40, FUR2)
    ctx.save(); ctx.rotate(-bend); half(ctx, -95, rb, tb, False); ctx.restore()
    ctx.save(); ctx.rotate(bend); half(ctx, 95, rf, tf, True)
    ctx.save(); ctx.translate(235, -60*math.cos(rf)); ctx.rotate(rf if rf < math.pi else rf - 2*math.pi)
    cat_head(ctx, 0, 0, 0.62, t, eye=eye, look=look, mouth=mouth); ctx.restore()
    ctx.restore(); ctx.restore()

def spin_arrow(ctx, x, y, rx, ry, t, col, a=1.0, rev=False, speed=1.0):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ry/rx)
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(18*rx/ry if ry < rx else 18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ph = t*3*speed*(-1 if rev else 1)
    ctx.new_path(); ctx.arc(0, 0, rx, ph, ph + 4.2); ctx.stroke()
    e = ph + 4.2; hx, hy = rx*math.cos(e), rx*math.sin(e); tang = e + math.pi/2
    ctx.move_to(hx + math.cos(tang)*40, hy + math.sin(tang)*40); ctx.line_to(hx + math.cos(tang + 2.3)*40, hy + math.sin(tang + 2.3)*40)
    ctx.line_to(hx + math.cos(tang - 2.3)*40, hy + math.sin(tang - 2.3)*40); ctx.close_path(); ctx.fill()
    ctx.restore()

def floor_room(ctx):
    living(ctx, sofa=False)
    setc(ctx, hexc('#2A2540')); rrect(ctx, 620, 200, 360, 470, 30); ctx.fill(); setc(ctx, hexc('#7FB6E0')); rrect(ctx, 645, 225, 310, 420, 20); ctx.fill()
    setc(ctx, hexc('#2A2540')); ctx.rectangle(792, 225, 16, 420); ctx.fill()
    setc(ctx, hexc('#8A5A3A')); rrect(ctx, 80, 1180, 360, 40, 12); ctx.fill(); ctx.rectangle(110, 1210, 30, 130); ctx.fill(); ctx.rectangle(380, 1210, 30, 130); ctx.fill()

def standing_cat(ctx, x, y, s, t, **kw):
    """cat landed on all four paws: fcat with paws down; y = floor"""
    fcat(ctx, x, y - 160*s, s, t, rf=0.0, rb=0.0, **kw)

def speed_lines(ctx, t, a=0.5, n=14, up=True):
    rnd = random.Random(3)
    for i in range(n):
        x = rnd.uniform(40, 1040); L = rnd.uniform(120, 300); y = (rnd.uniform(0, 2200) + (t*1800 if up else 0)) % 2200 - 200
        setc(ctx, (1, 1, 1, a)); rrect(ctx, x, y, 10, L, 5); ctx.fill()

def s1(ctx, t):
    cam(ctx, 1.0, 540, 960, t); floor_room(ctx)
    u = clamp((t - 0.2)/2.3); y = lerp(160, 1180, u*u*0.4 + 0.6*smooth(u))
    r = lerp(math.pi, 0, smooth((t - 0.9)/1.2)); tf = 1 - smooth((t - 2.0)/0.4)
    if t < 2.6:
        fcat(ctx, 560, y, 0.95, t, rf=r, rb=lerp(math.pi, 0, smooth((t - 1.4)/1.1)), tf=0.8*tf, tb=0.3*tf, eye='big', look=(0, 0.5))
    else:
        standing_cat(ctx, 560, 1400, 0.95, t, eye='open', look=(0.6, -0.2))
        setc(ctx, (1, 1, 1, 0.5*(1 - clamp((t - 2.6)/0.4)))); ellipse(ctx, 560, 1400, 300, 30); ctx.fill()
    label(ctx, 540, 260, 'СПИНОЙ ВНИЗ…', NAVY, 0.3, t, 68) if t < T('приземляется') else label(ctx, 540, 260, '…А НА ЛАПЫ!', GREEN, T('приземляется'), t, 72)
    burst(ctx, 540, 640, 0.85, T('как') - 0.05, t, 'КАК?!', YELLOW, 1.2, 110)

def camera_box(ctx, x, y, s, t, flash=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#6B4630'))
    for a in (-0.25, 0, 0.25): ctx.save(); ctx.rotate(a); rrect(ctx, -10, 0, 20, 420, 8); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#8A5A3A')); rrect(ctx, -150, -200, 300, 200, 24); ctx.fill()
    setc(ctx, hexc('#6B4630')); rrect(ctx, -130, -180, 120, 160, 16); ctx.fill()
    setc(ctx, hexc('#2C2C30')); rrect(ctx, 150, -150, 90, 100, 14); ctx.fill(); setc(ctx, hexc('#7FB6E0')); circle(ctx, 245, -100, 40); ctx.fill()
    setc(ctx, (1, 1, 1, 0.7)); circle(ctx, 232, -112, 12); ctx.fill()
    # film reel on top, turning
    setc(ctx, hexc('#2C2C30')); circle(ctx, -40, -250, 70); ctx.fill(); setc(ctx, hexc('#8A8A8A'))
    for k in range(5): a = t*6 + k*2*math.pi/5; circle(ctx, -40 + 38*math.cos(a), -250 + 38*math.sin(a), 13); ctx.fill()
    ctx.restore()

def film_strip(ctx, x, y, w, t, t0, n=5):
    fh = 230; k = clamp((t - t0)/0.5)
    if k <= 0: return
    ctx.save(); ctx.translate(x - w/2*(1 - smooth(k))*0 , y)
    setc(ctx, hexc('#1E1B1A')); rrect(ctx, -w/2, -fh/2 - 40, w, fh + 80, 16); ctx.fill()
    setc(ctx, hexc('#F2EFE8'))
    for i in range(int(w/50)): rrect(ctx, -w/2 + 18 + i*50, -fh/2 - 30, 24, 18, 4); ctx.fill(); rrect(ctx, -w/2 + 18 + i*50, fh/2 + 12, 24, 18, 4); ctx.fill()
    fw = (w - 30)/n
    for i in range(n):
        show = t > t0 + 0.25*i
        fx = -w/2 + 15 + i*fw
        setc(ctx, hexc('#F4E6C8') if show else hexc('#3A3530')); rrect(ctx, fx + 6, -fh/2, fw - 12, fh, 8); ctx.fill()
        if show:
            ctx.save(); ctx.rectangle(fx + 6, -fh/2, fw - 12, fh); ctx.clip()
            r = lerp(math.pi, 0, i/(n - 1))
            fcat(ctx, fx + fw/2 - 8, -10 + i*8, 0.26, t0, rf=r, rb=lerp(math.pi, 0, max(0, i - 1)/(n - 2)), tf=0.8 if i < n - 1 else 0, tb=0.3, eye='open', tail=False)
            ctx.restore()
    ctx.restore()

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t); room(ctx, '#4A3A52', '#2E2638')
    camera_box(ctx, 330, 1060, 0.95, t)
    person(ctx, 820, 1400, 0.78, MAREY, dict(look=(-0.8, 0.1), la=(30, 40), ra=(10, 10), brow=0.3)); beard(ctx, 820, 1400, 0.78)
    label(ctx, 540, 230, 'ФРАНЦИЯ, 1894', NAVY, t0 + 0.1, t, 70)
    label(ctx, 540, 380, 'ЭТЬЕН-ЖЮЛЬ МАРЕ', RED, T('француз') - 0.1, t, 52)
    film_strip(ctx, 540, 600, 1000, t, T('заснял') - 0.1)

def qmark(ctx, x, y, s, a=1.0, col=YELLOW):
    if s <= 0: return
    mtext(ctx, '?', x, y, 150*s, col[:3] + (a,))

def s3(ctx, t):
    t0 = SC[2]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t); room(ctx, '#3B4A66', '#26304A')
    w = 6*math.sin(t*9)
    person(ctx, 230, 1420, 0.75, SCI1, dict(look=(0.8, -0.2), brow=0.8, mouth=0.5 + 0.4*abs(math.sin(t*8)), la=(15, 10), ra=(100 + w, 30)))
    person(ctx, 850, 1420, 0.75, SCI2, dict(look=(-0.8, -0.2), brow=0.8, mouth=0.4 + 0.4*abs(math.sin(t*9 + 1)), ra=(15, 10), la=(100 - w, 30)))
    beard(ctx, 230, 1420, 0.75, hexc('#9A968E'))
    bob = 20*math.sin(t*2.5)
    fcat(ctx, 560, 640 + bob, 0.62, t, rf=math.pi, rb=math.pi, tf=0.2, tb=0.2, eye='big', look=(0, -0.3))
    for i, (qx, qy) in enumerate(((300, 470), (820, 430))): qmark(ctx, qx, qy + 10*math.sin(t*3 + i), popin(t, t0 + 0.3 + 0.3*i))
    label(ctx, 540, 250, 'НЕ ОТ ЧЕГО ОТТОЛКНУТЬСЯ!', RED, T('воздухе') - 0.1, t, 56)
    if t > T('перевернуться') - 0.1: xcross(ctx, 560, 1000, 1.2, popin(t, T('нельзя') - 0.1))

def spine(ctx, cx, cy, bend, t, n=13, a=1.0):
    """x-ray spine: chain of vertebrae along an arc"""
    pts = []
    for i in range(n):
        u = (i - (n - 1)/2)/((n - 1)/2); ang = u*bend
        px = cx + 330*u; py = cy - 120*bend*(1 - u*u)
        pts.append((px, py, ang))
    for px, py, ang in pts:
        ctx.save(); ctx.translate(px, py); ctx.rotate(ang); setc(ctx, (1, 1, 1, a)); rrect(ctx, -20, -26, 40, 52, 12); ctx.fill()
        setc(ctx, hexc('#BFE3F2', a)); rrect(ctx, -6, -40, 12, 18, 6); ctx.fill(); ctx.restore()

def s4(ctx, t):
    t0 = SC[3]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t); bg_lab(ctx, '#1F3A5A', '#0F1E33')
    b = 0.55*smooth((t - T('сгибается'))/0.6) * (0.75 + 0.25*math.sin(t*3)) if t > T('сгибается') else 0.12*math.sin(t*4)
    ctx.save(); ctx.translate(540, 880); ctx.rotate(math.pi); ctx.translate(-540, -880)
    fcat(ctx, 540, 880, 1.0, t, rf=math.pi, rb=math.pi, tf=0.3, tb=0.2, bend=b*0.5, eye='open', tail=True)
    ctx.restore()
    # x-ray overlay
    setc(ctx, hexc('#0F1E33', 0.3)); rrect(ctx, 170, 760, 740, 180, 40); ctx.fill()
    spine(ctx, 540, 850, -b, t)
    label(ctx, 540, 260, 'ГИБКИЙ ПОЗВОНОЧНИК', YELLOW[:3] + (1,), T('гибкий') - 0.1, t, 60)
    if t > T('сгибается'): label(ctx, 540, 1230, 'СГИБАЕТСЯ В ПОЯСЕ', NAVY, T('сгибается') - 0.05, t, 56)

def s5(ctx, t):
    """front half turns fast (paws tucked), back half a little the other way; then vice versa"""
    t0 = SC[4]; cam(ctx, 1.0, 540, 960, t); bg_lab(ctx, '#3B3350', '#2A2438')
    p1 = T('быстро') - 0.2; p2 = T('а', 0) if False else T('задняя') - 0.1; p3 = T('потом') - 0.05; p4 = SC[5]
    rf = lerp(math.pi, 0.15, smooth((t - p1)/1.2))
    rb = lerp(math.pi, math.pi + 0.5, smooth((t - p2)/0.8))
    rb = lerp(rb, 0.0 + 2*math.pi*0, smooth((t - p3)/0.6)) if t > p3 else rb
    rf = lerp(rf, rf + 0.0, 1)
    if t > p3: rf = lerp(0.15, -0.25, smooth((t - p3)/0.5))
    tf = 1.0 if t < p3 else 1 - smooth((t - p3)/0.4)
    tb = 0.0 if t < p3 else smooth((t - p3)/0.4)
    fcat(ctx, 520, 860, 1.0, t, rf=rf, rb=rb, tf=tf, tb=tb, bend=0.18, eye='big', look=(0.2, 0.3))
    if t < p3:
        spin_arrow(ctx, 640, 860, 200, 120, t, YELLOW, popin(t, p1 - 0.1), speed=1.4)
        if t > p2: spin_arrow(ctx, 400, 860, 190, 110, t, BLUE, popin(t, p2), rev=True, speed=0.35)
        label(ctx, 540, 430, 'ЛАПЫ ПОДЖАТЫ → БЫСТРО', YELLOW[:3] + (1,), T('передняя') - 0.1, t, 44)
        if t > p2: label(ctx, 540, 1220, 'ЛАПЫ ВЫТЯНУТЫ → ЧУТЬ-ЧУТЬ', BLUE[:3] + (1,), p2, t, 42)
    else:
        spin_arrow(ctx, 400, 860, 200, 120, t, YELLOW, popin(t, p3), speed=1.4)
        label(ctx, 540, 520, 'ПОТОМ НАОБОРОТ!', RED, p3, t, 66)
    label(ctx, 540, 260, 'ДВЕ ПОЛОВИНКИ', NAVY, t0 + 0.05, t, 66)

def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.0, 540, 960, t); floor_room(ctx)
    u = clamp((t - t0)/0.5); y = lerp(1100, 1400, u*u)
    standing_cat(ctx, 560, y, 0.95, t, eye='open' if u < 1 else 'big', look=(0.5, -0.3))
    if u >= 1: setc(ctx, (1, 1, 1, 0.5*(1 - clamp((t - t0 - 0.5)/0.4)))); ellipse(ctx, 560, 1400, 320, 30); ctx.fill()
    burst(ctx, 540, 560, 0.85, t0 + 0.45, t, 'ЛАПАМИ ВНИЗ!', GREEN, 2.0, 80)

def building(ctx, x, y, w, floors, fh=105, col='#5C5470', win=True, hl=None):
    setc(ctx, hexc(col)); ctx.rectangle(x, y - floors*fh, w, floors*fh); ctx.fill()
    for f in range(floors):
        for c in range(int(w/110)):
            lit = ((f*7 + c*3 + x) % 5) < 3
            setc(ctx, YELLOW if lit else hexc('#3A3350')); rrect(ctx, x + 28 + c*110, y - (f + 1)*fh + 26, 60, 60, 8); ctx.fill()
    if hl is not None:
        setc(ctx, RED); ctx.set_line_width(10); ctx.move_to(x - 30, y - hl*fh); ctx.line_to(x + w + 30, y - hl*fh); ctx.stroke()

def s7(ctx, t):
    t0 = SC[6]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t); sky(ctx, '#2B2E55', '#6B5E8A', -400, 1500)
    for bx, fl, col in ((-60, 12, '#3A3358'), (240, 15, '#463C66'), (600, 11, '#3A3358'), (860, 14, '#463C66')): building(ctx, bx, 1420, 260, fl, 100, col)
    setc(ctx, hexc('#2A2438')); ctx.rectangle(-900, 1420, 2900, 1000); ctx.fill()
    burst(ctx, 540, 520, 0.9, t0 + 0.05, t, 'ПОВОРОТ!', YELLOW, T('ветеринары') - t0, 100)
    if t > T('ветеринары') - 0.1:
        person(ctx, 270, 1420, 0.72, VET, dict(look=(0.6, 0), smile=0.4, la=(15, 10), ra=(70, 60)))
        person(ctx, 800, 1420, 0.72, VET2, dict(look=(-0.6, 0), smile=0.4, ra=(15, 10), la=(70, 60)))
        label(ctx, 540, 260, 'НЬЮ-ЙОРК, 1987', NAVY, T('ветеринары') - 0.1, t, 70)
    if t > T('сто') - 0.1:
        k = popin(t, T('сто') - 0.1); n = int(clamp((t - T('сто'))/0.8)*132)
        pop_card(ctx, 540, 560, 640, 220, T('сто') - 0.1, t, f'{n} КОШКИ', RED, 'ВЫПАЛИ ИЗ ОКОН', NAVY, 96, 52)

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0, 540, 960, t); sky(ctx, '#4E9FD6', '#BFE3F2', -400, 1500)
    building(ctx, 140, 1420, 420, 12, 95, '#7A6E8F', hl=7)
    setc(ctx, hexc('#4C7F4A')); ctx.rectangle(-900, 1420, 2900, 1000); ctx.fill()
    mtext(ctx, '7', 100, 1420 - 7*95 + 30, 70, RED)
    # bars: injuries vs height
    bx = 640; base = 1180; setc(ctx, WHITE); rrect(ctx, bx - 20, 560, 420, 700, 30); ctx.fill()
    vals = (0.35, 0.6, 0.85, 1.0, 0.7, 0.5, 0.35)
    k = clamp((t - t0 - 0.2)/1.4)
    for i, v in enumerate(vals):
        h = 520*v*smooth(k*len(vals) - i)
        setc(ctx, RED if i < 4 else GREEN); rrect(ctx, bx + 15 + i*55, base - h, 40, h, 10); ctx.fill()
    mtext(ctx, 'ТРАВМЫ', bx + 190, 630, 46, NAVY); mtext(ctx, 'ЭТАЖ →', bx + 190, 1240, 40, NAVY)
    label(ctx, 540, 260, 'ВЫШЕ 7 ЭТАЖА — РЕЖЕ!', RED, T('реже') - 0.15, t, 60)
    u = clamp((t - t0)/1.3)
    if u < 1: fcat(ctx, 450, lerp(-150, 1372, u*u), 0.3, t, rf=lerp(math.pi, 0, smooth(u*2)), rb=lerp(math.pi, 0, smooth(u*2 - 0.3)), tf=0.6*(1 - u), tail=True, eye='big')
    else: standing_cat(ctx, 450, 1420, 0.3, t, eye='open', look=(0.5, -0.3))

def speedo(ctx, x, y, r, v, t):
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, hexc('#2E3445')); circle(ctx, x, y, r - 16); ctx.fill()
    for i in range(11):
        a = math.pi*0.8 + i*math.pi*1.4/10; setc(ctx, WHITE if i < 8 else RED); ctx.set_line_width(8)
        ctx.move_to(x + (r - 30)*math.cos(a), y + (r - 30)*math.sin(a)); ctx.line_to(x + (r - 58)*math.cos(a), y + (r - 58)*math.sin(a)); ctx.stroke()
    a = math.pi*0.8 + clamp(v/120)*math.pi*1.4 + 0.03*math.sin(t*30); poly(ctx, ((x, y), (x + (r - 50)*math.cos(a), y + (r - 50)*math.sin(a))), 12, RED)
    setc(ctx, WHITE); circle(ctx, x, y, 18); ctx.fill()
    mtext(ctx, f'{int(v)} КМ/Ч', x, y + r*0.55, 30, YELLOW)

def s9(ctx, t):
    t0 = SC[8]; cam(ctx, 1.0, 540, 960, t, shake=4); sky(ctx, '#4E9FD6', '#BFE3F2', -400, 2100)
    for i in range(3): cloud(ctx, ((i*400 + 100) % 1200) - 100, (((i*700) - (t - t0)*900) % 2600) - 300, 1.1, hexc('#DDF0F8'))
    speed_lines(ctx, t, 0.45)
    v = 100*smooth((t - t0)/2.2)
    relax = smooth((t - T('расслабляется') + 0.1)/0.7)
    spread = smooth((t - T('раскидывает') + 0.1)/0.6)
    # spread-eagle: seen from above-ish -> legs out, tail out
    ctx.save(); ctx.translate(540, 880 + 10*math.sin(t*3)); ctx.scale(1.0, 1.0)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        L = lerp(80, 230, spread); ang = math.atan2(sy*lerp(0.5, 1.0, spread), sx*lerp(0.3, 1.0, spread))
        ex, ey = sx*90 + L*math.cos(ang)*0.9, sy*130 + L*math.sin(ang)*0.6
        poly(ctx, ((sx*70, sy*110), (ex, ey)), 60, FUR); setc(ctx, CREAM); circle(ctx, ex, ey, 34); ctx.fill()
    poly(ctx, _b((0, 170), (0, 300), (60 + 20*math.sin(t*4), 360), (20, 440)), 44, FUR)
    setc(ctx, FUR); ellipse(ctx, 0, 0, lerp(150, 190, spread), 220); ctx.fill()
    setc(ctx, FUR2)
    for k in (-1, 0, 1): rrect(ctx, -lerp(110, 140, spread), k*70 - 12, 2*lerp(110, 140, spread), 24, 12); ctx.fill()
    ctx.restore()
    cat_head(ctx, 540, 600 + 10*math.sin(t*3), 0.75, t, eye='shut' if relax > 0.5 else 'big', look=(0, 0.3))
    speedo(ctx, 870, 1250, 160, v, t)
    label(ctx, 540, 250, 'СКОРОСТЬ ~100 КМ/Ч', NAVY, t0 + 0.1, t, 62)
    if spread > 0.3: label(ctx, 300, 1250, 'ПАРАШЮТ!', GREEN, T('парашют') - 0.15, t, 66)

def s10(ctx, t):
    t0 = SC[9]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t); room(ctx, '#3B4A66', '#26304A')
    # vet clinic door with cross
    setc(ctx, hexc('#F2EFE8')); rrect(ctx, 560, 520, 400, 880, 30); ctx.fill(); setc(ctx, hexc('#7FB6E0')); rrect(ctx, 620, 600, 280, 300, 20); ctx.fill()
    setc(ctx, RED); rrect(ctx, 730, 380, 60, 160, 10); ctx.fill(); rrect(ctx, 680, 430, 160, 60, 10); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 880, 1000, 20); ctx.fill()
    person(ctx, 300, 1420, 0.78, VET, dict(look=(0.7, -0.3), brow=0.9, mouth=0.3, la=(15, 10), ra=(150, 20)))
    for i, (qx, qy) in enumerate(((180, 480), (430, 420))): qmark(ctx, qx, qy + 10*math.sin(t*3 + i), popin(t, t0 + 0.2 + 0.3*i))
    label(ctx, 540, 250, 'ЕСТЬ СОМНЕНИЯ', RED, t0 + 0.05, t, 70)
    if t > T('разбившихся') - 0.1: pop_card(ctx, 540, 1180, 760, 200, T('разбившихся') - 0.1, t, 'НЕ ВСЕХ', NAVY, 'ДОВОЗИЛИ ДО ВРАЧА', RED, 70, 56)

def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0, 540, 960, t); floor_room(ctx)
    shut = smooth((t - t0 - 0.2)/0.8)
    # window sash closing over the opening
    setc(ctx, hexc('#2A2540')); rrect(ctx, 645, lerp(-200, 225, shut), 310, 420, 10); ctx.fill()
    setc(ctx, hexc('#A9D3F0', 0.85)); rrect(ctx, 665, lerp(-180, 245, shut), 270, 380, 8); ctx.fill()
    person(ctx, 380, 1420, 0.8, HOST, dict(look=(0.8, -0.3), smile=0.6, la=(15, 10), ra=(150, 20) if shut < 1 else (40, 60)))
    standing_cat(ctx, 760, 1400, 0.6, t, eye='open', look=(-0.6, -0.4))
    if t < T('а', 2) - 0.1: label(ctx, 540, 250, 'ОКНА ЗАКРЫВАЙТЕ!', RED, t0 + 0.1, t, 70)
    else:
        label(ctx, 540, 250, 'ВАШ КОТ ПАДАЛ?', RED, T('а', 2) - 0.1, t, 70)
        label(ctx, 540, 400, 'ПИШИТЕ В КОММЕНТАХ', NAVY, T('пишите') - 0.1, t, 52)

SC = [0.0] + [w - 0.07 for w in (T('в'), T('учёные'), T('секрет'), T('передняя'), T('и', 1), T('а', 1), T('те'), T('похоже'), T('правда'), T('так', 0))]
