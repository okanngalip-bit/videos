# ================= «Почему ракушка шумит как море» — scenes =================
KEYS = {'МОРЕ?', 'НЕТ.', 'КРОВЬ', 'ПОБЕГАЙ', 'КОЛОТИТСЯ,', 'ТОЧНО', 'ТИХИЙ', 'ШУМ', 'ВЕТЕР,', 'ХОЛОДИЛЬНИК,', 'МАШИНЫ', 'СКАЧЕТ', 'ГРОМЧЕ,', 'ГАСНУТ.', 'ГУЛ,', 'ВОЛНЫ.', 'ПОВОРОТ.', 'МОЛЧИТ.', 'КУХНЕ!', 'КРУЖКУ.', 'ПРИБОЙ!', 'СОБСТВЕННУЮ', 'КОМНАТУ.', 'ЛАДОНЬ?', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#F4BE3C'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SH1 = hexc('#F3C9A0'); SH2 = hexc('#E29B6C'); SH3 = hexc('#C97A4E'); LIP = hexc('#F7A8A0'); HOLE = hexc('#8E3B45')
SEA1 = hexc('#2F8FC4'); SEA2 = hexc('#56B4DE'); FOAM = hexc('#F4FBFD')

def poly(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.stroke()

def shell(ctx, x, y, s, rot=0.0, flip=1, hole=True):
    """whelk: spire on top, pink opening; about 380 x 620 units around (x, y)"""
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*flip, s)
    for i in range(5, -1, -1):
        k = 0.76**i; setc(ctx, SH2 if i % 2 else SH1); ellipse(ctx, 0, -120 - 175*(1 - 0.72**i), 160*k, 78*k); ctx.fill()
    def body(): ctx.new_path(); ctx.move_to(-172, -110); ctx.curve_to(-235, 40, -120, 190, -20, 300); ctx.curve_to(0, 318, 40, 318, 50, 290); ctx.curve_to(110, 190, 225, 60, 172, -110); ctx.curve_to(110, -185, -110, -185, -172, -110); ctx.close_path()
    body(); setc(ctx, SH1); ctx.fill(); ctx.save(); body(); ctx.clip()
    for k in range(3): poly(ctx, _b((-240, -70 + k*95), (-120, 0 + k*95), (60, 10 + k*95), (240, -90 + k*95)), 30, SH2)
    ctx.restore()
    if not hole: ctx.restore(); return
    ctx.save(); ctx.translate(50, 70); ctx.rotate(0.22); setc(ctx, LIP); ellipse(ctx, 0, 0, 84, 178); ctx.fill(); setc(ctx, HOLE); ellipse(ctx, 6, -4, 52, 138); ctx.fill(); setc(ctx, hexc('#5E2433')); ellipse(ctx, 16, -10, 32, 104); ctx.fill(); ctx.restore()
    ctx.restore()

def _b(p0, p1, p2, p3, n=20): return [tuple((1-u)**3*p0[k] + 3*(1-u)**2*u*p1[k] + 3*(1-u)*u*u*p2[k] + u**3*p3[k] for k in (0, 1)) for u in [i/n for i in range(n + 1)]]

def mug(ctx, x, y, s, rot=0.0, flip=1, col=RED):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*flip, s); setc(ctx, hexc('#B8342A') if col is RED else col); ctx.set_line_width(34); ctx.new_path(); ctx.arc(120, 5, 62, -math.pi/2, math.pi/2); ctx.stroke()
    setc(ctx, col); rrect(ctx, -120, -130, 240, 270, 44); ctx.fill(); ctx.rectangle(-120, -130, 240, 80); ctx.fill(); ellipse(ctx, 0, -130, 120, 34); ctx.fill(); setc(ctx, hexc('#6E1D18')); ellipse(ctx, 0, -130, 100, 24); ctx.fill()
    setc(ctx, WHITE); rrect(ctx, -120, 10, 240, 34, 4); ctx.fill(); ctx.restore()

EAR = (115, 98)
def ear_at(x, y, s, side=1): return x + side*164*s, y - 690*s
def holder(ctx, x, y, s, what, t, side=1, **pose):
    """person holding a shell / mug at the ear"""
    p = dict(la=(14, 8), ra=EAR); p.update(pose)
    if side < 0: p['la'] = EAR; p['ra'] = pose.get('ra', (14, 8))
    person(ctx, x, y, s, HERO, p); hx, hy = ear_at(x, y, s, side)
    if what == 'shell': shell(ctx, hx + side*52*s, hy - 12*s, 0.52*s, side*0.35, -side)
    elif what == 'mug': mug(ctx, hx + side*62*s, hy - 5*s, 0.62*s, -side*math.pi/2, 1 if side > 0 else -1)
    setc(ctx, SKIN)
    if what: 
        for k in range(3): circle(ctx, hx + side*(40 + k*28)*s, hy + (62 - 6*k)*s, 25*s); ctx.fill()

def sndwaves(ctx, x, y, t, col=SEA2, r0=80, n=3, side=1, a=1.0, w=18, span=130):
    c = 0 if side > 0 else math.pi
    for k in range(n):
        u = (t*0.9 + k/n) % 1; setc(ctx, col[:3] + (a*math.sin(math.pi*min(1, u + 0.12)),)); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(x, y, r0 + u*span, c - 0.6, c + 0.6); ctx.stroke()

def seaband(ctx, x0, x1, y, y1, t, amp=26, col=SEA1, sp=2.0, wl=210, ph=0.0, foam=True):
    pts = [(x, y + amp*math.sin(x*2*math.pi/wl + t*sp + ph)) for x in range(int(x0), int(x1) + 12, 12)]
    ctx.new_path(); ctx.move_to(x0, y1); [ctx.line_to(*p) for p in pts]; ctx.line_to(x1, y1); ctx.close_path(); setc(ctx, col); ctx.fill()
    if foam: poly(ctx, pts, 14, FOAM)

def seabubble(ctx, cx, cy, rx, ry, t):
    ctx.save(); ellipse(ctx, cx, cy, rx + 16, ry + 16); setc(ctx, WHITE); ctx.fill(); ellipse(ctx, cx, cy, rx, ry); ctx.clip(); setc(ctx, hexc('#FCE3B0')); ctx.paint(); sunc = (cx + rx*0.45, cy - ry*0.35); setc(ctx, hexc('#F49B4A')); circle(ctx, *sunc, 46); ctx.fill()
    seaband(ctx, cx - rx, cx + rx, cy + 5, cy + ry + 40, t, 20, SEA2); seaband(ctx, cx - rx, cx + rx, cy + 75, cy + ry + 40, t, 22, SEA1, -2.4, 240, 1); ctx.restore()

def home(ctx, a='#3F7F86', b='#2A5560', fl='#7E5236'):
    sky(ctx, a, b, -400, 1400); setc(ctx, (1, 1, 1, 0.05))
    for i in range(-3, 10): ctx.rectangle(i*170, -400, 60, 1800); ctx.fill()
    setc(ctx, hexc(fl)); ctx.rectangle(-900, 1330, 2900, 1200); ctx.fill(); setc(ctx, (1, 1, 1, 0.16)); ctx.rectangle(-900, 1312, 2900, 18); ctx.fill()

def fridge(ctx, x, y, s, t, shake=True):
    ctx.save(); ctx.translate(x + (3*math.sin(t*50) if shake else 0), y); ctx.scale(s, s); setc(ctx, hexc('#E4ECEF')); rrect(ctx, -120, -460, 240, 460, 34); ctx.fill(); setc(ctx, hexc('#B7C7CE')); ctx.rectangle(-120, -300, 240, 12); ctx.fill()
    setc(ctx, hexc('#7E929B')); rrect(ctx, -92, -400, 18, 76, 9); ctx.fill(); rrect(ctx, -92, -260, 18, 110, 9); ctx.fill(); setc(ctx, YELLOW); circle(ctx, 52, -380, 18); ctx.fill(); setc(ctx, RED); rrect(ctx, 22, -230, 52, 52, 8); ctx.fill(); ctx.restore()

def car(ctx, x, y, s, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col); rrect(ctx, -150, -100, 300, 76, 30); ctx.fill(); ctx.move_to(-95, -95); ctx.line_to(-62, -160); ctx.line_to(58, -160); ctx.line_to(102, -95); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#CFE8F2')); ctx.move_to(-72, -98); ctx.line_to(-50, -146); ctx.line_to(-6, -146); ctx.line_to(-6, -98); ctx.close_path(); ctx.fill(); ctx.move_to(10, -98); ctx.line_to(10, -146); ctx.line_to(50, -146); ctx.line_to(76, -98); ctx.close_path(); ctx.fill()
    for dx in (-85, 85): setc(ctx, DARK); circle(ctx, dx, -24, 34); ctx.fill(); setc(ctx, GREY); circle(ctx, dx, -24, 15); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 140, -70, 12); ctx.fill(); ctx.restore()

def heart(ctx, x, y, s):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, RED); ctx.move_to(0, 44); ctx.curve_to(-92, -14, -48, -74, 0, -28); ctx.curve_to(48, -74, 92, -14, 0, 44); ctx.fill(); setc(ctx, (1, 1, 1, 0.45)); ellipse(ctx, -27, -24, 10, 8); ctx.fill(); ctx.restore()

def s1(ctx, t):
    cam(ctx, 1.0 + 0.012*t, 540, 900, t); home(ctx); tm = T('море') - 0.15; k = popin(t, tm)
    if k > 0:
        ctx.save(); ctx.translate(540, 524); ctx.scale(k, k); ctx.translate(-540, -524); seabubble(ctx, 540, 524, 320, 138, t); ctx.restore()
    holder(ctx, 480, 1425, 0.88, 'shell', t, look=(0.9, -0.5 if k > 0 else 0), brow=0.9, smile=0.9); sndwaves(ctx, 735, 815, t, YELLOW, 70, 3, 1, 1, 16, 110)
    if t < tm: label(ctx, 540, 300, 'ПРИЛОЖИ К УХУ', NAVY, 0.3, t, 74)
    else: label(ctx, 540, 290, 'СЛЫШИШЬ МОРЕ?', RED, tm, t, 80)

def s2(ctx, t):
    t0 = SC[1]; tn = T('нет') - 0.12; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t); sky(ctx, '#E8A85A', '#B5523F', -400, 1900); w = 0.10*math.sin((t - t0)*13)*(1 - smooth((t - tn)/0.2))
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 540, 1400, 300, 46); ctx.fill(); shell(ctx, 520, 960, 1.22, 0.12 + w); label(ctx, 540, 300, 'МОРЯ ТАМ НЕТ!', RED, tn, t, 86)
    k = popin(t, tn)
    if k > 0:
        ctx.save(); ctx.translate(850, 600); ctx.scale(k, k); setc(ctx, WHITE); circle(ctx, 0, 0, 130); ctx.fill(); circle(ctx, 0, 0, 114); ctx.clip(); setc(ctx, hexc('#FCE3B0')); ctx.paint(); seaband(ctx, -130, 130, 5, 140, t, 14, SEA1, 2, 120); ctx.restore(); xcross(ctx, 850, 600, 1.7, k)

def s3(ctx, t):
    t0 = SC[2]; tk = T('кровь') - 0.15; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); bg_lab(ctx, '#7A3B52', '#3C1E30')
    holder(ctx, 450, 1860, 1.45, 'shell', t, look=(0.7, -0.6), brow=0.7, mouth=0.15)
    hx, hy = 450, 1860 - 680*1.45
    if t > tk:
        B = [_b((hx - 28, hy + 190), (hx - 60, hy + 120), (hx - 215, hy + 60), (hx - 95, hy - 110), 24) + _b((hx - 95, hy - 110), (hx - 20, hy - 165), (hx + 120, hy - 120), (hx + 178, hy + 10), 22)[1:]]
        for pts in B:
            n = max(2, int(len(pts)*smooth((t - tk)/0.4))); poly(ctx, pts[:n], 40, hexc('#B3372C')); poly(ctx, pts[:n], 27, hexc('#E98D86'))
            for i in range(9):
                u = ((t - tk)*0.8 + i/9) % 1
                if u*len(pts) < n: rx, ry = pt_at(pts, u); setc(ctx, hexc('#A3241C')); circle(ctx, rx, ry, 11); ctx.fill()
    label(ctx, 540, 300, 'МНОГИЕ ДУМАЮТ…', NAVY, t0 + 0.1, t, 68) if t < tk else label(ctx, 540, 300, 'ЭТО ШУМИТ КРОВЬ?', RED, tk, t, 72)

def runner(ctx, x, y, s, t, **pose):
    """side-run: swinging bent legs under the normal body"""
    ph = t*11; b = 22*abs(math.sin(ph)); Y = y - b*s
    for i, col in ((0, hexc('#243B57')), (1, HERO['pants'])):
        a = 0.75*math.sin(ph + i*math.pi); kx, ky = x + (math.sin(a)*125 + (i*60 - 30))*s, Y + (-262 + math.cos(a)*125)*s; a2 = a - 0.25 - 0.75*max(0, math.cos(ph + i*math.pi)); fx, fy = kx + math.sin(a2)*118*s, ky + math.cos(a2)*118*s
        poly(ctx, ((x + (i*60 - 30)*s, Y - 270*s), (kx, ky), (fx, fy)), 66*s, col); setc(ctx, HERO['shoes']); rrect(ctx, fx - 32*s, fy - 8*s, 100*s, 44*s, 20*s); ctx.fill()
    sw = 38*math.sin(ph); person(ctx, x, Y, s, HERO, dict(legs=False, la=(38 + sw, -75), ra=(38 + sw, 70), look=(0.9, 0), brow=0.6, **pose))

def s4(ctx, t):
    t0 = SC[3]; tr = T('побегай') - 0.12; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); day_sky(ctx, t); hills(ctx); off = ((t - t0)*700) % 520
    for i in range(-1, 4): x = i*520 - off + 260; setc(ctx, hexc('#7A5136')); rrect(ctx, x - 18, 1080, 36, 240, 10); ctx.fill(); setc(ctx, hexc('#2F7F56')); circle(ctx, x, 1010, 115); ctx.fill(); circle(ctx, x - 70, 1060, 75); ctx.fill(); circle(ctx, x + 70, 1060, 75); ctx.fill()
    setc(ctx, hexc('#C9785A')); ctx.rectangle(-900, 1310, 2900, 1300); ctx.fill(); setc(ctx, hexc('#E9D3B8'))
    for i in range(-1, 6): ctx.rectangle(i*260 - off*1.0 % 260, 1450, 130, 14); ctx.fill()
    runner(ctx, 470, 1420, 1.0, t, mouth=0.7, sweat=True); u = (t - t0)/(SC[4] - t0); k = popin(t, tr)
    if k > 0:
        ctx.save(); ctx.translate(860, 620); ctx.scale(k, k); setc(ctx, hexc('#2F3A4F')); rrect(ctx, -22, -175, 44, 50, 10); ctx.fill(); circle(ctx, 0, 0, 135); ctx.fill(); setc(ctx, WHITE); circle(ctx, 0, 0, 112); ctx.fill(); setc(ctx, YELLOW); ctx.move_to(0, 0); ctx.arc(0, 0, 100, -math.pi/2, -math.pi/2 + 2*math.pi*clamp((t - tr)/1.0)); ctx.close_path(); ctx.fill(); setc(ctx, DARK); circle(ctx, 0, 0, 12); ctx.fill(); ctx.restore()
    label(ctx, 540, 300, 'ПРОВЕРИТЬ ЛЕГКО!', NAVY, t0 + 0.1, t, 66) if t < tr else label(ctx, 540, 300, 'ПОБЕГАЙ МИНУТУ', RED, tr, t, 74)

def meter(ctx, x, y, w, name, v, col):
    setc(ctx, hexc('#1E2A3A')); rrect(ctx, x, y, w, 74, 37); ctx.fill(); setc(ctx, col); rrect(ctx, x + 9, y + 9, max(56, (w - 18)*v), 56, 28); ctx.fill(); mtext(ctx, name, x + w/2, y + 51, 40, WHITE)

def s5(ctx, t):
    t0 = SC[4]; ta = T('а') - 0.07; cam(ctx, 1.0 + 0.008*(t - t0), 540, 900, t); home(ctx, '#5FA8D3', '#3A6E9C', '#6B4630')
    b = 5*math.sin(t*9); holder(ctx, 540, 1425 + b, 0.86, 'shell', t, look=(0.6, 0.3), brow=1.0, mouth=0.8, sweat=True)
    z = 1.5 + 0.35*max(0, math.sin(t*16)); heart(ctx, 215, 1010, z)
    v = lerp(0.3, 0.95, smooth((t - t0)/0.9)) + 0.03*math.sin(t*16); meter(ctx, 130, 420, 820, 'КРОВЬ', min(0.98, v), RED); meter(ctx, 130, 520, 820, 'РАКУШКА', 0.42 + 0.012*math.sin(t*3), SEA1)
    sndwaves(ctx, 790, 835, t, YELLOW, 60, 3, 1, 1, 15, 90)
    label(ctx, 540, 290, 'СЕРДЦЕ КОЛОТИТСЯ!', RED, t0 + 0.1, t, 66) if t < ta else label(ctx, 540, 290, 'А ШУМ ТОТ ЖЕ!', NAVY, ta + 0.1, t, 78)

def tile(ctx, cx, cy, k, bg, fn):
    if k <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k); setc(ctx, (0, 0, 0, 0.22)); rrect(ctx, -152, -142, 320, 310, 50); ctx.fill(); setc(ctx, WHITE); rrect(ctx, -160, -155, 320, 310, 50); ctx.fill(); rrect(ctx, -145, -140, 290, 280, 38); ctx.clip(); setc(ctx, hexc(bg)); ctx.paint(); fn(); ctx.restore()

def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.0 + 0.006*(t - t0), 540, 900, t); bg_lab(ctx, '#4A5F9A', '#2A2F5C'); shell(ctx, 540, 1130, 0.98, 0.1)
    def wind():
        setc(ctx, hexc('#7A5136')); a = 22*math.sin(t*5); poly(ctx, ((10, 140), (10, 60), (10 + a*0.5, 0)), 26, hexc('#7A5136')); setc(ctx, hexc('#2F7F56')); circle(ctx, 10 + a, -30, 66); ctx.fill(); circle(ctx, 60 + a, 10, 46); ctx.fill(); circle(ctx, -44 + a, 10, 46); ctx.fill()
        for i, y in enumerate((-90, -10, 70)): x = -260 + ((t*320 + i*170) % 420); poly(ctx, _b((x, y), (x + 40, y - 22), (x + 70, y + 22), (x + 110, y)), 11, WHITE)
    def fr(): fridge(ctx, 0, 125, 0.52, t)
    def cars():
        setc(ctx, hexc('#5A6270')); ctx.rectangle(-160, 60, 320, 100); ctx.fill(); x = -330 + ((t*260) % 660); car(ctx, x, 105, 0.72, RED); car(ctx, -x, 60, 0.5, YELLOW)
    P = ((200, 660, T('ветер') - 0.1, '#8CCBE8', wind), (540, 520, T('холодильник') - 0.1, '#E8A85A', fr), (880, 660, T('машины') - 0.1, '#A9D6C0', cars))
    for x, y, ti, bg, f in P:
        if t > ti:
            for k in range(3):
                u = ((t - ti)*0.8 + k/3) % 1; xx, yy = lerp(x, 585, u), lerp(y + 140, 1120, u); ang = math.atan2(1120 - y - 140, 585 - x); setc(ctx, YELLOW[:3] + (math.sin(math.pi*u),)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(xx - 60*math.cos(ang), yy - 60*math.sin(ang), 70, ang - 0.5, ang + 0.5); ctx.stroke()
    for x, y, ti, bg, f in P: tile(ctx, x, y, popin(t, ti), bg, f)
    label(ctx, 540, 290, 'ЛОВИТ ТИХИЙ ШУМ', RED, T('ловит') - 0.1, t, 70)

def s7(ctx, t):
    t0 = SC[6]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); bg_lab(ctx, '#B5654A', '#6E3548'); brain(ctx, 540, 900, 2.1, t)
    setc(ctx, hexc('#2F3A4F')); ctx.set_line_width(40); ctx.new_path(); ctx.arc(540, 880, 345, 1.08*math.pi, 1.92*math.pi); ctx.stroke()
    for sd in (-1, 1): setc(ctx, YELLOW); rrect(ctx, 540 + sd*335 - 48, 790, 96, 220, 44); ctx.fill()
    for i in range(4):
        sd = -1 if i % 2 else 1; u = ((t - t0)*0.9 + i*0.25) % 1; r = 455 + 30*math.sin(math.pi*u); note(ctx, 540 + sd*r*0.97, 640 + i*150 - 90*u, 0.8, WHITE, 0.9)
    label(ctx, 540, 300, 'МОЗГ ПРИВЫК К ШУМУ', NAVY, t0 + 0.1, t, 62)

def s8(ctx, t):
    """cutaway: curled tube with a sound ball bouncing between the walls"""
    t0 = SC[7]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); bg_lab(ctx, '#2F7F86', '#1E4A55')
    def c(u): a = -0.2*math.pi + u*2.9*math.pi; r = lerp(360, 60, u**0.8); return 540 + r*math.cos(a), 930 + r*math.sin(a), a
    N = 90; Q = [c(i/N) for i in range(N + 1)]; W_ = lambda u: lerp(150, 46, u)
    for extra, col in ((76, SH2), (40, SH1), (0, HOLE)):
        ctx.push_group()
        for i in range(N): poly(ctx, (Q[i][:2], Q[i + 1][:2]), W_(i/N) + extra*(1 - 0.45*i/N), col)
        ctx.pop_group_to_source(); ctx.paint()
    def pos(tt):
        u = 0.5 - 0.5*math.cos(tt*1.5); x, y, a = c(u*0.92 + 0.02); z = (2/math.pi)*math.asin(math.sin(tt*15)); d = z*(W_(u)/2 - 24); return x + d*math.cos(a), y + d*math.sin(a)
    for i in range(11, 0, -1): x, y = pos(t - t0 - i*0.022 + 0.3); setc(ctx, YELLOW[:3] + (0.5*(1 - i/12),)); circle(ctx, x, y, 24 - i*1.4); ctx.fill()
    x, y = pos(t - t0 + 0.3); setc(ctx, YELLOW); circle(ctx, x, y, 29); ctx.fill()
    for e in (-10, 10): setc(ctx, WHITE); circle(ctx, x + e, y - 4, 10); ctx.fill(); setc(ctx, DARK); circle(ctx, x + e, y - 4, 4); ctx.fill()
    label(ctx, 540, 290, 'РАКУШКА ВНУТРИ', NAVY, t0 + 0.1, t, 70) if t < T('скачет') - 0.1 else label(ctx, 540, 290, 'ЗВУК СКАЧЕТ!', RED, T('скачет') - 0.1, t, 80)

def s9(ctx, t):
    t0 = SC[8]; tg = T('громче') - 0.35; td = T('гаснут') - 0.3; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650'); setc(ctx, hexc('#1E1A38')); rrect(ctx, 90, 500, 900, 850, 60); ctx.fill()
    up = {1, 2, 4}
    for i in range(7):
        g = smooth((t - tg)/0.4); d = smooth((t - td)/0.4); v = 0.45 + 0.04*math.sin(t*9 + i*1.7)
        if i in up: v = lerp(v, 0.92 + 0.05*math.sin(t*10 + i), g); col = YELLOW if g > 0.1 else SEA2
        else: v = lerp(v, 0.10 + 0.015*math.sin(t*8 + i), d); col = tuple(lerp(SEA2[k], GREY[k]*0.6, d) for k in range(3)) + (1,)
        h = 760*v; x = 135 + i*120; setc(ctx, col); rrect(ctx, x, 1305 - h, 90, h, 30); ctx.fill()
        if h > 150:
            for e in (-17, 17): setc(ctx, WHITE); circle(ctx, x + 45 + e, 1305 - h + 55, 15); ctx.fill(); setc(ctx, DARK); circle(ctx, x + 45 + e, 1305 - h + 58, 6); ctx.fill()
    label(ctx, 540, 300, 'ОДНИ — ГРОМЧЕ', hexc('#B8860B'), t0 + 0.1, t, 74) if t < td else label(ctx, 540, 300, 'ДРУГИЕ ГАСНУТ', NAVY, td, t, 74)

def s10(ctx, t):
    t0 = SC[9]; tw = T('волны') - 0.5; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); sky(ctx, '#F3A35C', '#FCE3B0', -400, 1200); setc(ctx, hexc('#F4733C')); circle(ctx, 800, 640, 110); ctx.fill()
    seaband(ctx, -200, 1300, 880, 2400, t, 26, SEA2, 1.6, 320); bob = 16*math.sin(t*2.4); shell(ctx, 500, 930 + bob, 0.92, -0.35 + 0.08*math.sin(t*1.8))
    seaband(ctx, -200, 1300, 1060, 2400, t, 32, SEA1, -2.0, 380, 1); seaband(ctx, -200, 1300, 1260, 2400, t, 34, hexc('#24709E'), 2.3, 430, 2)
    label(ctx, 540, 300, 'РОВНЫЙ ГУЛ', NAVY, T('ровный') - 0.1, t, 80) if t < tw else label(ctx, 540, 300, 'КАК ВОЛНЫ!', RED, tw, t, 86)

def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300); burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

def s12(ctx, t):
    t0 = SC[11]; tm = T('молчит') - 0.15; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); setc(ctx, hexc('#3A4150')); ctx.paint()
    for j in range(-1, 12):
        for i in range(-1, 8):
            x, y = i*150, j*150 - 40; setc(ctx, hexc('#4E576A')); ctx.rectangle(x + 5, y + 5, 140, 140); ctx.fill(); setc(ctx, hexc('#68738A'))
            if (i + j) % 2: [(ctx.move_to(x + 5 + k*47, y + 5), ctx.line_to(x + 28 + k*47, y + 5), ctx.line_to(x + 28 + k*47, y + 145), ctx.line_to(x + 5 + k*47, y + 145), ctx.close_path(), ctx.fill()) for k in range(3)]
            else: [(ctx.rectangle(x + 5, y + 5 + k*47, 140, 23), ctx.fill()) for k in range(3)]
    setc(ctx, hexc('#2A303C')); ctx.rectangle(-900, 1360, 2900, 1200); ctx.fill()
    holder(ctx, 480, 1420, 0.97, 'shell', t, look=(0.9 if t > tm else -0.6*math.sin(t*2.5), 0), brow=0.8, flat=True)
    if t > tm: mute_icon(ctx, 880, 1030, 1.0, popin(t, tm))
    label(ctx, 540, 300, 'КОМНАТА БЕЗ ЗВУКОВ', NAVY, t0 + 0.1, t, 62) if t < tm else label(ctx, 540, 300, 'РАКУШКА МОЛЧИТ!', RED, tm, t, 72)

def kitchen(ctx):
    home(ctx, '#EBCB8B', '#D9A066', '#7E5236'); setc(ctx, hexc('#F7E6C4'))
    for j in range(4):
        for i in range(-2, 10): rrect(ctx, i*130 + (j % 2)*65, 720 + j*85, 120, 75, 8); ctx.fill()
    setc(ctx, hexc('#3E8A7E'))
    for i in range(3): rrect(ctx, 60 + i*330, 400, 300, 230, 18); ctx.fill()
    setc(ctx, YELLOW)
    for i in range(3): rrect(ctx, 195 + i*330, 585, 34, 16, 8); ctx.fill()

def s13(ctx, t):
    t0 = SC[12]; tk = T('кухне') - 0.2; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); kitchen(ctx); setc(ctx, hexc('#2F6B62')); ctx.rectangle(-200, 1230, 1500, 900); ctx.fill(); setc(ctx, hexc('#8A5A35')); rrect(ctx, -200, 1180, 1500, 60, 10); ctx.fill()
    k = 1 + 0.04*math.sin(t*9); u = smooth((t - t0)/0.4)
    ctx.save(); ctx.translate(520, 1185 - 155*1.35); ctx.scale(k, 2 - k); mug(ctx, 0, 0, 1.35)
    ctx.restore(); sy = 1185 - 290*1.35 + 30
    ctx.save(); ctx.rectangle(0, 0, 1080, sy + 2); ctx.clip()          # a little sea rising out of the mug
    for i, (dx, h, rr) in enumerate(((-78, 46, 62), (78, 58, 66), (0, 96, 84))):
        yy = sy + 60 - (h + 60)*u + 9*math.sin(t*5 + i*2); col = SEA2 if i < 2 else SEA1
        setc(ctx, col); circle(ctx, 520 + dx, yy, rr); ctx.fill(); ctx.rectangle(520 + dx - rr, yy, 2*rr, 300); ctx.fill()
        for q in range(7): an = math.pi*(1 + q/6); setc(ctx, FOAM); circle(ctx, 520 + dx + rr*math.cos(an), yy + rr*math.sin(an), 19 + 3*math.sin(t*6 + q)); ctx.fill()
    ctx.restore(); setc(ctx, SEA1); ellipse(ctx, 520, sy, 132, 30); ctx.fill()
    for i in range(6): v = (t*0.9 + i/6) % 1; sd = -1 if i % 2 else 1; setc(ctx, SEA2); circle(ctx, 520 + sd*(60 + 190*v), sy - 120 - 260*v*(1 - v)*2 + 190*v*v, 15*(1 - v) + 4); ctx.fill()
    mtext(ctx, 'ШШШ', 200, 900 + 10*math.sin(t*4), 70, SEA1); mtext(ctx, 'ШШШ', 880, 850 + 10*math.sin(t*4 + 1), 70, SEA1)
    label(ctx, 540, 290, 'МОРЕ ЕСТЬ НА КУХНЕ!', RED, T('есть') - 0.1, t, 64)

def s14(ctx, t):
    t0 = SC[13]; tp = T('прибой') - 0.35; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); kitchen(ctx)
    on = t > tp; holder(ctx, 460, 1415, 0.97, 'mug', t, look=(0.9, 0), brow=1.0 if on else 0.4, smile=1.0 if on else 0.0, mouth=0.1)
    if on:
        seaband(ctx, -200, 1300, lerp(1600, 1250, smooth((t - tp)/0.35)), 2400, t, 30, SEA1, 2.5, 330)
        sndwaves(ctx, 800, 740, t, SEA1, 60, 3, 1, 1, 18, 120)
    label(ctx, 540, 290, 'ПУСТАЯ КРУЖКА', NAVY, T('пустую') - 0.1, t, 76) if not on else label(ctx, 540, 290, 'ТОТ ЖЕ ПРИБОЙ!', RED, tp, t, 78)

def s15(ctx, t):
    t0 = SC[14]; tc = T('собственную') - 0.15; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); sky(ctx, '#4A3A78', '#8E5A86', -400, 2000)
    shell(ctx, 540, 955, 1.42, 0.0, 1, False); R = 270; cx, cy = 540, 950; setc(ctx, LIP); circle(ctx, cx, cy, R + 34); ctx.fill()
    ctx.save(); circle(ctx, cx, cy, R); ctx.clip(); q = smooth((t - tc)/0.25)
    setc(ctx, hexc('#FCE3B0')); ctx.paint(); seaband(ctx, 200, 900, 940, 1400, t, 22, SEA2); seaband(ctx, 200, 900, 1040, 1400, t, 24, SEA1, -2.2, 260)
    if q > 0:
        ctx.save(); ctx.translate(0, lerp(600, 0, q)); setc(ctx, hexc('#3F7F86')); ctx.rectangle(200, 600, 720, 560); ctx.fill(); setc(ctx, hexc('#7E5236')); ctx.rectangle(200, 1105, 720, 260); ctx.fill()
        setc(ctx, WHITE); rrect(ctx, 590, 745, 190, 170, 14); ctx.fill(); setc(ctx, hexc('#8CCBE8')); ctx.rectangle(604, 759, 162, 142); ctx.fill(); setc(ctx, WHITE); ctx.rectangle(680, 750, 10, 160); ctx.fill()
        fridge(ctx, 420, 1125, 0.72, t); person(ctx, 640, 1180, 0.36, HERO, dict(smile=0.8, look=(0, -0.3), la=(130 + 10*math.sin(t*8), 20), ra=(20, 10))); ctx.restore()
    ctx.restore()
    label(ctx, 540, 290, 'НЕ МОРЕ…', NAVY, T('слушал') - 0.1, t, 84) if t < tc else label(ctx, 540, 290, '…А СВОЮ КОМНАТУ!', RED, tc, t, 72)

def s16(ctx, t):
    t0 = SC[15]; cam(ctx, 1.0 + 0.008*(t - t0), 540, 960, t); day_sky(ctx, t); hills(ctx); tk = T('кружка') - 0.1; tl = T('ладонь') - 0.1
    look = -0.9 if tk < t < tl else (0.9 if tl < t < tl + 0.8 else 0)
    person(ctx, 540, 1430, 1.0, HERO, dict(la=EAR, ra=EAR, look=(look, 0), brow=0.6, smile=0.8)); hx, hy = ear_at(540, 1430, 1.0, -1); mug(ctx, hx - 62, hy - 5, 0.62, math.pi/2, -1)
    setc(ctx, SKIN)
    for k in range(3): circle(ctx, hx - (40 + k*28), hy + 62 - 6*k, 25); ctx.fill()
    hx, hy = ear_at(540, 1430, 1.0, 1)          # cupped palm over the other ear
    rrect(ctx, hx - 34, hy - 72, 56, 120, 28); ctx.fill()
    for k in range(4): rrect(ctx, hx - 36 + k*4, hy - 92 + k*9, 26, 80, 13); ctx.fill()
    sndwaves(ctx, 260, 740, t, YELLOW, 70, 3, -1, 1, 16, 100); sndwaves(ctx, 730, 740, t, YELLOW, 50, 3, 1, 1, 16, 100)
    label(ctx, 250, 545, 'КРУЖКА', RED, tk, t, 58); label(ctx, 830, 545, 'ЛАДОНЬ', NAVY, tl, t, 58)
    label(ctx, 540, 290, 'ЧТО ШУМИТ ГРОМЧЕ?', RED, t0 + 0.05, t, 64); label(ctx, 540, 410, 'ПИШИ В КОММЕНТАХ', NAVY, T('напиши') - 0.1, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('так'), T('многие'), T('проверить'), T('сердце'), T('на'), T('ты'), T('внутри'), T('одни'), T('и'), T('а', 1), T('в', 1), T('зато'), T('приложи', 1), T('выходит'), T('что', 1))]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16))]
