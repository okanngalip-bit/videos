# ================= «Почему кошка урчит басом» — scenes =================
KEYS = {'УРЧИТ', 'НИЗКИМ', 'БОЛЬШОЙ.', 'КИЛО!', 'МОЗГ', 'ТРИДЦАТЬ', 'ВЕНЫ', 'НЕ', 'НУЖНЫ!', 'ПОДУШЕЧКИ.', 'МЕДЛЕННО', 'НИЗКО.', 'ПОВОРОТ.', 'ЕСТЬ,', 'ПО-ДРУГОМУ.', 'ПЛАЧ', 'МЛАДЕНЦА!', 'АНГЛИИ.', 'СПЕШИТЬ.', 'УПРАВЛЯЕТ.', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
FR = dict(top=hexc('#5FA8D3'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#C98A3A'))
FUR = hexc('#E8944A'); FUR2 = hexc('#C9722E'); CREAM = hexc('#FBEBD3'); EAR = hexc('#F2A7A0'); FOLD = hexc('#E88C8C'); FOLD2 = hexc('#C9605F'); PAD = hexc('#FBD9C4')

def pines(ctx, y, cols=('#2F6B4F', '#3E8A58')):
    for i in range(-1, 9):
        x = i*150 + (i % 2)*30; h = 330 + (i*71 % 130); setc(ctx, hexc(cols[i % 2]))
        for k in range(3): ctx.move_to(x, y - h + k*80); ctx.line_to(x + 60 + k*26, y - h + 170 + k*90); ctx.line_to(x - 60 - k*26, y - h + 170 + k*90); ctx.close_path(); ctx.fill()

def heart(ctx, x, y, s, a=1.0):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, RED[:3] + (a,))
    ctx.move_to(0, 34); ctx.curve_to(-70, -10, -36, -56, 0, -22); ctx.curve_to(36, -56, 70, -10, 0, 34); ctx.fill(); ctx.restore()

def poly(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.stroke()

def cat_head(ctx, x, y, s, t, look=(0, 0), eye='open', mouth='w', brow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1):
        setc(ctx, FUR); ctx.move_to(sd*150, -40); ctx.line_to(sd*140, -230); ctx.line_to(sd*25, -125); ctx.close_path(); ctx.fill(); setc(ctx, EAR); ctx.move_to(sd*128, -90); ctx.line_to(sd*124, -190); ctx.line_to(sd*62, -128); ctx.close_path(); ctx.fill()
    setc(ctx, FUR); ellipse(ctx, 0, 0, 170, 145); ctx.fill()
    setc(ctx, FUR2)
    for dx, h in ((-38, 60), (0, 78), (38, 60)): rrect(ctx, dx - 9, -144, 18, h, 9); ctx.fill()
    for sd in (-1, 1):
        for k in (0, 1): rrect(ctx, (112 if sd > 0 else -164), 6 + k*34, 52, 15, 7); ctx.fill()
    setc(ctx, CREAM); ellipse(ctx, -34, 62, 52, 42); ctx.fill(); ellipse(ctx, 34, 62, 52, 42); ctx.fill()
    for sd in (-1, 1):
        if eye == 'open':
            setc(ctx, WHITE); ellipse(ctx, sd*66, -14, 44, 48); ctx.fill(); setc(ctx, DARK); circle(ctx, sd*66 + look[0]*17, -14 + look[1]*18, 15); ctx.fill()
        elif eye == 'big':
            setc(ctx, WHITE); ellipse(ctx, sd*66, -14, 50, 54); ctx.fill(); setc(ctx, DARK); ellipse(ctx, sd*66 + look[0]*8, -14 + look[1]*8, 34, 38); ctx.fill(); setc(ctx, (1, 1, 1, 1)); circle(ctx, sd*66 - 10, -32, 11); ctx.fill()
        elif eye == 'sly':
            setc(ctx, WHITE); ellipse(ctx, sd*66, -14, 44, 46); ctx.fill(); setc(ctx, DARK); circle(ctx, sd*66 + look[0]*17, -4, 15); ctx.fill(); setc(ctx, FUR); ctx.move_to(sd*14, -70); ctx.line_to(sd*118, -70); ctx.line_to(sd*118, -34); ctx.line_to(sd*14, -10); ctx.close_path(); ctx.fill()
        else: setc(ctx, hexc('#5A3018')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(sd*66, 6, 34, 1.15*math.pi, 1.85*math.pi); ctx.stroke()
        setc(ctx, CREAM); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in (-1, 0, 1): ctx.move_to(sd*78, 60 + k*12); ctx.line_to(sd*212, 50 + k*32 + 4*math.sin(t*30)*(eye == 'shut')); ctx.stroke()
    setc(ctx, hexc('#C9504F')); ctx.move_to(-20, 24); ctx.line_to(20, 24); ctx.line_to(0, 46); ctx.close_path(); ctx.fill()
    if mouth == 'open': setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, 84, 26, 26 + 8*math.sin(t*16)); ctx.fill()
    else:
        setc(ctx, hexc('#5A3018')); ctx.set_line_width(8); ctx.new_path(); ctx.arc(-20, 56, 20, 0, math.pi); ctx.stroke(); ctx.new_path(); ctx.arc(20, 56, 20, 0, math.pi); ctx.stroke()
    ctx.restore()

def cat(ctx, x, y, s, t, up=0.0, purr=False, **kw):
    """sitting cat, bottom at (x, y); up = front paw raised 0..1"""
    v = 4*math.sin(t*60) if purr else 0
    ctx.save(); ctx.translate(x + v, y); ctx.scale(s, s)
    sw = 30*math.sin(t*2.2); poly(ctx, _b((120, -40), (290, 0), (300 + sw, -120), (250 + sw, -250)), 52, FUR); poly(ctx, _b((120, -40), (290, 0), (300 + sw, -120), (250 + sw, -250))[-5:], 52, FUR2)
    setc(ctx, FUR); ctx.move_to(-95, -380); ctx.curve_to(-200, -220, -200, -20, -140, 0); ctx.line_to(140, 0); ctx.curve_to(200, -20, 200, -220, 95, -380); ctx.close_path(); ctx.fill()
    setc(ctx, CREAM); ellipse(ctx, 0, -190, 78, 130); ctx.fill()
    setc(ctx, FUR2)
    for sd in (-1, 1):
        for k in range(3): rrect(ctx, (108 if sd > 0 else -168), -220 + k*50, 60, 16, 8); ctx.fill()
    for sd in (-1, 1):
        if sd > 0 and up > 0: poly(ctx, ((75, -230), (170, lerp(-150, -300, up)), (190, lerp(-40, -420, up))), 58, FUR); setc(ctx, CREAM); circle(ctx, 190, lerp(-40, -430, up), 36); ctx.fill()
        else: poly(ctx, ((sd*52, -170), (sd*52, -30)), 58, FUR); setc(ctx, CREAM); ellipse(ctx, sd*54, -16, 44, 26); ctx.fill()
    ctx.restore(); cat_head(ctx, x + v, y - 470*s, s, t, **kw)

def _b(p0, p1, p2, p3, n=16): return [tuple((1-u)**3*p0[k] + 3*(1-u)**2*u*p1[k] + 3*(1-u)*u*u*p2[k] + u**3*p3[k] for k in (0, 1)) for u in [i/n for i in range(n + 1)]]

def bear(ctx, x, y, s, t):
    B1 = hexc('#7A5136'); B2 = hexc('#5E3C26'); m = 0.5 + 0.5*abs(math.sin(t*9))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1): setc(ctx, B2); rrect(ctx, sd*130 - 80, -190, 160, 200, 60); ctx.fill()
    setc(ctx, B1); rrect(ctx, -270, -640, 540, 560, 220); ctx.fill(); setc(ctx, hexc('#A87C58')); ellipse(ctx, 0, -330, 160, 200); ctx.fill()
    for sd in (-1, 1): poly(ctx, ((sd*230, -540), (sd*330, -400), (sd*300, -260)), 120, B1)
    for sd in (-1, 1): setc(ctx, B1); circle(ctx, sd*165, -930, 70); ctx.fill(); setc(ctx, hexc('#A87C58')); circle(ctx, sd*165, -930, 36); ctx.fill()
    setc(ctx, B1); circle(ctx, 0, -790, 215); ctx.fill(); setc(ctx, hexc('#A87C58')); ellipse(ctx, 0, -720, 105, 82); ctx.fill()
    for sd in (-1, 1): setc(ctx, WHITE); circle(ctx, sd*78, -840, 40); ctx.fill(); setc(ctx, DARK); circle(ctx, sd*78, -834, 14); ctx.fill()
    setc(ctx, DARK); ellipse(ctx, 0, -762, 34, 23); ctx.fill(); setc(ctx, hexc('#4a1515')); ellipse(ctx, 0, -695, 46, 18 + 30*m); ctx.fill(); ctx.restore()

def purrwaves(ctx, x, y, t, r0=200, n=3, col=YELLOW, a=0.9):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        u = (t*0.9 + k/n) % 1; r = r0 + u*230; setc(ctx, col[:3] + (a*(1 - u),)); ctx.set_line_width(17)
        for c in (0, math.pi): ctx.new_path(); ctx.arc(x, y, r, c - 0.42, c + 0.42); ctx.stroke()

def living(ctx, a='#5B4A86', b='#3A3060', fl='#6B4630', sofa=True):
    sky(ctx, a, b, -400, 1400); setc(ctx, (1, 1, 1, 0.05))
    for i in range(-3, 10): ctx.rectangle(i*170, -400, 60, 1800); ctx.fill()
    setc(ctx, hexc(fl)); ctx.rectangle(-900, 1330, 2900, 1200); ctx.fill()
    if sofa:
        setc(ctx, hexc('#2F6F73')); rrect(ctx, 90, 820, 900, 430, 70); ctx.fill(); setc(ctx, hexc('#3C8A8E')); rrect(ctx, 130, 1130, 820, 190, 40); ctx.fill()
        setc(ctx, hexc('#2A5F63')); rrect(ctx, 40, 990, 150, 360, 60); ctx.fill(); rrect(ctx, 890, 990, 150, 360, 60); ctx.fill()

def s1(ctx, t):
    cam(ctx, 1.02 + 0.014*t, 540, 940, t); living(ctx); purrwaves(ctx, 540, 830, t, 240); cat(ctx, 540, 1180, 0.95, t, purr=True, eye='shut')
    for i, (x, y) in enumerate(((190, 640), (880, 600))): mtext(ctx, 'МРРР', x + 6*math.sin(t*40 + i), y + 12*math.sin(t*3 + i), 66, YELLOW)
    if t < T('урчит') - 0.1: label(ctx, 540, 300, 'ТАКАЯ МАЛЕНЬКАЯ…', NAVY, 0.3, t, 68)
    else: label(ctx, 540, 300, '…А УРЧИТ БАСОМ!', RED, T('урчит') - 0.1, t, 72)

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t, shake=9); sky(ctx, '#3F7F86', '#A9C98A', -400, 1500); pines(ctx, 1330); setc(ctx, hexc('#4C7F4A')); ctx.rectangle(-900, 1300, 2900, 1200); ctx.fill()
    purrwaves(ctx, 540, 700, t, 330, 3, WHITE); bear(ctx, 540, 1430, 0.98, t); label(ctx, 540, 290, 'БАС = КТО-ТО БОЛЬШОЙ', RED, T('обычно') - 0.2, t, 62)

def s3(ctx, t):
    t0 = SC[2]; q = back_out((t - t0)/0.35); cam(ctx, 1.0 + 0.015*(t - t0), 540, 900, t); bg_lab(ctx, '#4F7FB5', '#2A4470')
    setc(ctx, hexc('#C9D3DC')); rrect(ctx, 230, 1150, 620, 60, 24); ctx.fill(); setc(ctx, hexc('#8B97A3')); ctx.move_to(300, 1210); ctx.line_to(780, 1210); ctx.line_to(860, 1440); ctx.line_to(220, 1440); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); circle(ctx, 540, 1325, 100); ctx.fill(); a = -math.pi*0.9 + 0.9*smooth((t - t0)/0.8) + 0.05*math.sin(t*9); poly(ctx, ((540, 1325), (540 + 75*math.cos(a), 1325 + 75*math.sin(a))), 12, RED)
    cat(ctx, 540, lerp(900, 1152, min(1, q)), 0.92, t, eye='big', look=(0, 0.2)); label(ctx, 540, 300, 'ВСЕГО 4 КИЛО!', RED, T('четыре') - 0.1, t, 80)

def s4(ctx, t):
    t0 = SC[3]; tk = T('командует') - 0.1; tr = T('тридцать') - 0.1; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#7A3B52', '#3C1E30')
    rope = [(540 + 22*math.sin(i*0.7), 720 + i*28) for i in range(14)]; poly(ctx, rope, 30, hexc('#B8860B')); poly(ctx, rope, 19, YELLOW); brain(ctx, 540, 610, 1.25, t)
    z = 1 + (0.10*math.sin(t*45) if t > tk else 0)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(540 + sd*135, 1240); ctx.rotate(sd*0.12); ctx.scale(z, 2 - z); setc(ctx, hexc('#C9493F')); ellipse(ctx, 0, 0, 105, 160); ctx.fill(); setc(ctx, hexc('#A93A33')); ctx.set_line_width(9)
        for o in (-50, 0, 50): ctx.move_to(o*0.6, -125); ctx.curve_to(o*1.5, -50, o*1.5, 50, o*0.6, 125); ctx.stroke()
        ctx.restore()
    if t > tk:
        for k in range(3): x, y = pt_at(rope, ((t - tk)*2.4 + k/3) % 1); needle_star(ctx, x, y, 48, 1, WHITE, t*7)
    label(ctx, 540, 290, 'РАНЬШЕ ДУМАЛИ ТАК:', NAVY, t0 + 0.1, t, 60); 
    if tk < t < tr: label(ctx, 800, 900, 'СЖАТЬ! РАЗЖАТЬ!', RED, tk, t, 44)
    label(ctx, 540, 1000, '30 РАЗ В СЕКУНДУ', RED, tr, t, 62)

def s5(ctx, t):
    t0 = SC[4]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); sky(ctx, '#7FB8DE', '#FBE3B8', -400, 1500)
    setc(ctx, hexc('#E3CFA3')); ctx.rectangle(60, 760, 960, 600); ctx.fill(); setc(ctx, hexc('#C9B07E')); ctx.move_to(260, 762); ctx.line_to(540, 600); ctx.line_to(820, 762); ctx.close_path(); ctx.fill(); ctx.rectangle(60, 752, 960, 26); ctx.fill()
    for i in range(7): setc(ctx, hexc('#8FA9BE')); rrect(ctx, 105 + i*130, 830, 70, 130, 30); ctx.fill()
    setc(ctx, hexc('#8B97A3')); ctx.rectangle(-900, 1330, 2900, 1100); ctx.fill()
    person(ctx, 265, 1410, 0.95, SCI, dict(look=(0.9, 0.4), brow=0.5, la=(12, 8), ra=(75, 25))); cat(ctx, 790, 1410, 0.72, t, purr=True, eye='open', look=(-0.8, 0))
    setc(ctx, hexc('#2A2A30')); rrect(ctx, 480, 950, 44, 120, 20); ctx.fill(); setc(ctx, GREY); circle(ctx, 502, 940, 42); ctx.fill(); label(ctx, 540, 300, 'ВЕНА, 2023', NAVY, T('вены') - 0.1, t, 80)

def s6(ctx, t):
    t0 = SC[5]; tn = T('не') - 0.1; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); bg_lab(ctx, '#3E7F86', '#23474F'); brain(ctx, 540, 860, 2.0, t)
    k = popin(t, tn); xcross(ctx, 540, 860, 4.2, k, RED); label(ctx, 540, 300, 'КОМАНДЫ НЕ НУЖНЫ!', RED, tn, t, 68)

def pillow(ctx, x, y, s, rot, col, t):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -118, -66, 250, 152, 46); ctx.fill(); setc(ctx, col); ctx.move_to(-130, -80); ctx.curve_to(-60, -58, 60, -58, 130, -80); ctx.curve_to(108, -30, 108, 30, 130, 80); ctx.curve_to(60, 58, -60, 58, -130, 80); ctx.curve_to(-108, 30, -108, -30, -130, -80); ctx.close_path(); ctx.fill()
    for sd in (-1, 1): setc(ctx, WHITE); circle(ctx, sd*36, -8, 20); ctx.fill(); setc(ctx, DARK); circle(ctx, sd*36, -4, 8); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(0, 14, 15, 0.1*math.pi, 0.9*math.pi); ctx.stroke(); ctx.restore()

def strings(ctx, t, amp, t_pad):
    """vocal folds shown as two thick strings with little pillows on them, under the cat's head"""
    cat_head(ctx, 540, 560, 0.95, t, eye='shut' if amp > 0.5 else 'open', look=(0, 0.9))
    setc(ctx, hexc('#2A2440')); rrect(ctx, 90, 760, 900, 590, 60); ctx.fill(); setc(ctx, hexc('#3D3560')); rrect(ctx, 115, 785, 850, 540, 44); ctx.fill()
    for i, y in enumerate((930, 1180)):
        f = lambda x: y + (48*amp + 4)*math.sin(math.pi*(x - 115)/850)*math.sin(t*(11 if amp > 0.5 else 30) + i*math.pi)
        pts = [(x, f(x)) for x in range(130, 956, 15)]; poly(ctx, pts, 44, hexc('#2F7F86')); poly(ctx, pts, 28, hexc('#5FC0BE'))
        for x in (130, 950): setc(ctx, YELLOW); circle(ctx, x, y, 34); ctx.fill()
        pillow(ctx, 540, f(540), 1.05*popin(t, t_pad + i*0.15), 0.05*math.sin(t*5 + i), (PAD, hexc('#F4BE3C'))[i], t)

def s7(ctx, t):
    t0 = SC[6]; tp = T('особые') - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650'); strings(ctx, t, 0.05, tp)
    label(ctx, 540, 260, 'ГОЛОСОВЫЕ СВЯЗКИ', NAVY, t0 + 0.1, t, 62) if t < tp else label(ctx, 540, 260, 'НА НИХ ПОДУШЕЧКИ!', RED, tp, t, 62)

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t, shake=6); bg_lab(ctx, '#B5654A', '#6E3548'); strings(ctx, t, 1.0, 0)
    label(ctx, 540, 260, 'МЕДЛЕННО И НИЗКО', RED, T('медленно') - 0.1, t, 68)

def s9(ctx, t):
    t0 = SC[8]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300); burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

def bowl(ctx, x, y, s, full=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, hexc('#B8342A')); ellipse(ctx, 0, -86, 150, 34); ctx.fill()
    if full > 0:
        setc(ctx, hexc('#8A5A35')); ellipse(ctx, 0, -92, 130*full, 40*full); ctx.fill(); setc(ctx, hexc('#B07A48'))
        for i in range(6): circle(ctx, -90 + i*36, -104 - 12*(i % 2), 18*full); ctx.fill()
    setc(ctx, RED); ctx.move_to(-150, -84); ctx.curve_to(-145, 10, -110, 10, -100, 10); ctx.line_to(100, 10); ctx.curve_to(110, 10, 145, 10, 150, -84); ctx.curve_to(90, -50, -90, -50, -150, -84); ctx.fill(); ctx.restore()

def s10(ctx, t):
    t0 = SC[9]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); living(ctx, '#D9A066', '#B87A48', '#7E5236', False); td = T('по-другому') - 0.15
    cat(ctx, 400, 1400, 1.05, t, eye='big', look=(0.3, -0.6), purr=t > T('урчит', 1), mouth='open' if t > td else 'w'); bowl(ctx, 830, 1400, 0.95)
    if t > T('урчит', 1): purrwaves(ctx, 400, 1000, t, 250, 3, RED if t > td else YELLOW)
    if t < td: label(ctx, 540, 300, 'ГОЛОДНАЯ КОШКА', NAVY, T('хочет') - 0.2, t, 68)
    else: label(ctx, 540, 300, 'УРЧИТ ПО-ДРУГОМУ!', RED, td, t, 68)

def baby(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, hexc('#BFE0EE')); rrect(ctx, -150, 60, 300, 260, 110); ctx.fill(); setc(ctx, hexc('#F2C6A4')); circle(ctx, 0, 0, 140); ctx.fill(); circle(ctx, -138, 10, 26); ctx.fill(); circle(ctx, 138, 10, 26); ctx.fill()
    setc(ctx, hexc('#8A5A32')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(6, -138, 24, 0.2*math.pi, 1.6*math.pi); ctx.stroke()
    for sd in (-1, 1):
        ctx.set_line_width(12); ctx.move_to(sd*80, -36); ctx.line_to(sd*32, -12); ctx.line_to(sd*80, 8); ctx.stroke()
    setc(ctx, hexc('#7FC4F0'))
    for sd in (-1, 1):
        for k in range(2): u = (t*1.6 + k/2) % 1; circle(ctx, sd*(95 + 50*u), 10 + 100*u, 13*(1 - u*0.5)); ctx.fill()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, 0, 66, 48, 40 + 9*math.sin(t*20)); ctx.fill(); setc(ctx, hexc('#E88080')); ellipse(ctx, 0, 88, 28, 14); ctx.fill(); ctx.restore()

def s11(ctx, t):
    t0 = SC[10]; tt = T('тонкий') - 0.1; tb = T('плач') - 0.15; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#4F7FB5', '#2A4470'); y0 = 760 if t < tb else 1170
    q = smooth((t - tb)/0.25); y0 = lerp(800, 1180, q)
    poly(ctx, [(x, y0 + 130*math.sin(x*0.0115 - t*5)) for x in range(-40, 1130, 14)], 46, YELLOW)
    if t > tt:
        n = int(1170*smooth((t - tt)/0.5)); poly(ctx, [(x, y0 + 130*math.sin(x*0.0115 - t*5) + 24*math.sin(x*0.16 - t*22)) for x in range(-40, -40 + max(12, n), 5)], 12, RED)
    if t < tb:
        label(ctx, 540, 300, 'МУРЧАНИЕ', hexc('#B8860B'), t0 + 0.1, t, 70); label(ctx, 540, 1150, 'ВНУТРИ — ТОНКИЙ ЗВУК', RED, tt, t, 58)
    else: baby(ctx, 540, 640, 1.15*back_out((t - tb)/0.3), t); label(ctx, 540, 290, 'КАК ПЛАЧ МЛАДЕНЦА!', RED, tb + 0.1, t, 64)

def s12(ctx, t):
    t0 = SC[11]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); bg_lab(ctx, '#3E7F86', '#23474F'); person(ctx, 330, 1410, 1.0, SCI, dict(look=(0.8, 0), brow=0.9, mouth=0.5, la=(12, 8), ra=(60, 100)))
    hy = 1410 - 680; setc(ctx, hexc('#2A2A30')); ctx.set_line_width(22); ctx.new_path(); ctx.arc(330, hy - 10, 150, 1.05*math.pi, 1.95*math.pi); ctx.stroke(); rrect(ctx, 165, hy - 40, 50, 100, 22); ctx.fill(); rrect(ctx, 445, hy - 40, 50, 100, 22); ctx.fill()
    setc(ctx, hexc('#2F3A4F')); rrect(ctx, 600, 820, 400, 300, 28); ctx.fill(); setc(ctx, hexc('#16202C')); rrect(ctx, 622, 842, 356, 256, 14); ctx.fill(); poly(ctx, [(x, 970 + 55*math.sin(x*0.035 - t*6) + 16*math.sin(x*0.4 - t*20)) for x in range(640, 962, 5)], 9, YELLOW)
    cat_head(ctx, 800, 1290, 0.55, t, look=(-0.6, 0)); label(ctx, 540, 300, 'АНГЛИЯ, 2009', NAVY, T('англии') - 0.2, t, 78)

def s13(ctx, t):
    t0 = SC[12]; u = t - t0; cam(ctx, 1.04, 540, 940, t, shake=7); living(ctx, '#C9605F', '#8E3B45', '#5A3030', False); setc(ctx, (1, 1, 1, 0.35)); ctx.set_line_width(12)
    for i in range(7): y = 620 + i*110; x = 1100 - ((t*1500 + i*333) % 1500); ctx.move_to(x, y); ctx.line_to(x + 200, y); ctx.stroke()
    b = 16*abs(math.sin(t*14)); person(ctx, 420, 1400 - b, 1.0, HERO, dict(look=(1, 0), brow=1.0, mouth=0.9, sweat=True, la=(50, -60), ra=(60, 50), bow=0.10)); bowl(ctx, 735, 960 - b, 0.72, 1.0)
    bolt(ctx, 160, 560, 0.7); bolt(ctx, 900, 560, 0.7); label(ctx, 540, 300, 'БЕГУ-БЕГУ!', RED, T('надо') - 0.1, t, 84)

def s14(ctx, t):
    t0 = SC[13]; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t); living(ctx); cat(ctx, 540, 1180, 1.0, t, eye='big', look=(0, -0.3), purr=True); tn = T('не', 1) - 0.1
    for i in range(3): heart(ctx, 300 + i*240, 520 - 18*math.sin(t*4 + i), 0.9)
    if t < tn: label(ctx, 540, 300, 'ОНА ПРОСИТ?', NAVY, t0 + 0.15, t, 76)
    else: label(ctx, 540, 300, 'НЕ ПРОСИТ…', RED, tn, t, 80)

def s15(ctx, t):
    t0 = SC[14]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); sky(ctx, '#3A2450', '#8E3B58', -400, 2200); a = 14*math.sin(t*6)
    px, py, ps = 540, 1440, 0.68
    hands = []
    for sd in (-1, 1):
        a1 = math.radians(125 + sd*a)*sd; a2 = a1 + math.radians(25)*sd; hands.append((px + (sd*108 + math.sin(a1)*140 + math.sin(a2)*130)*ps, py + (-520 + math.cos(a1)*140 + math.cos(a2)*130)*ps))
    for i, (hx, hy) in enumerate(hands + [(px, py - 800*ps)]): poly(ctx, ((540 + (-150, 150, 0)[i], 780 + (a if i == 0 else -a)*0.8*(i < 2)), (hx, hy)), 6, WHITE)
    person(ctx, px, py, ps, HERO, dict(la=(125 - a, 25), ra=(125 + a, 25), look=(0, -0.8), brow=0.7, mouth=0.3)); cat_head(ctx, 540, 600, 1.08, t, eye='sly', look=(0, 0.8))
    for i, x in enumerate((390, 690)): setc(ctx, CREAM); circle(ctx, x, 770 + (a if i == 0 else -a)*0.8, 46); ctx.fill()
    label(ctx, 540, 235, 'ОНА УПРАВЛЯЕТ!', RED, T('управляет') - 0.2, t, 78)

def s16(ctx, t):
    t0 = SC[15]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t); day_sky(ctx, t); hills(ctx); f = 5*math.sin(t*7)
    person(ctx, 250, 1400, 0.9, FR, dict(look=(0.8, 0.2), smile=0.7, la=(12, 8), ra=(50 + f, 95))); cat(ctx, 730, 1400, 0.95, t, eye='shut', purr=True, up=0.5 + 0.4*math.sin(t*7))
    label(ctx, 540, 300, 'ТВОЯ ТАК ДЕЛАЕТ?', RED, t0 + 0.05, t, 68); label(ctx, 540, 450, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 52)

SC = [0.0] + [w - 0.07 for w in (T('низкий'), T('а'), T('раньше'), T('но'), T('и'), T('в', 1), T('похоже'), T('и', 2), T('когда'), T('в', 2), T('это', 1), T('и', 3), T('так', 1), T('она', 2), T('а', 1))]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16))]
