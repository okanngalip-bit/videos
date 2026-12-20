# ---------- «Как знать провалилась в туалет»: Эрфурт, 26 июля 1184 ----------
def T(sub, n=0):
    st = lambda x: x.lower().strip('.,?!:«»—'); return [w for w in WORDS if st(w['text']) == sub][n]['start']
def qmark(ctx, x, y, size, t, t_in, col=YELLOW):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctext(ctx, 0, 0, '?', size, col); ctx.restore()
KING = dict(kind='robe', top=hexc('#2F5E9E'), shoes=hexc('#151515'), trim=GOLD, hair=hexc('#C98A3A'), brow=hexc('#8A5A22'))
BISH = dict(kind='robe', top=hexc('#7A3E86'), shoes=hexc('#151515'), trim=hexc('#F1ECE0'), hair=hexc('#9A9088'), brow=hexc('#6A6058'), beardc=hexc('#B8B0A6'))
LAND = dict(top=hexc('#B23A32'), pants=hexc('#3A3340'), shoes=hexc('#2A1E16'), belt=GOLD, hair=hexc('#4A2E1E'), beardc=hexc('#4A2E1E'), hatc=hexc('#4A2E1E'))
DIRTY = dict(LAND, top=hexc('#7A5230'), sleeve=hexc('#7A5230'), pants=hexc('#5E3D22'), belt=hexc('#94683E'), skin=hexc('#B98A62'))
for _o in (NOB1, NOB2, NOB3): _o['collar'] = None
N4 = dict(top=hexc('#2F6B6B'), pants=hexc('#5A3A2A'), shoes=hexc('#2A1E16'), belt=GOLD, hatc=hexc('#7A3E86'), hair=hexc('#8A8078')); N5 = dict(top=hexc('#6A4A8A'), pants=hexc('#2E3A4E'), shoes=hexc('#2A1E16'), belt=RED, hatc=hexc('#B5523E'), hair=hexc('#C98A3A'))
NS = [NOB1, N4, NOB3, N5, NOB2]
RK = hexc('#8E8A86'); RK2 = hexc('#77736F'); RK3 = hexc('#5C5956'); WD = hexc('#8A5A35'); WD2 = hexc('#6B4226')

def mitre(ctx, x, y, s):
    hx, hy = head_c(x, y, s); ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, hexc('#F1ECE0')); ctx.move_to(-118, -62); ctx.curve_to(-140, -190, -60, -250, 0, -310); ctx.curve_to(60, -250, 140, -190, 118, -62); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-120, -92, 240, 32); ctx.fill(); ctx.rectangle(-13, -270, 26, 190); ctx.fill(); ctx.rectangle(-52, -200, 104, 24); ctx.fill(); ctx.restore()
def king(ctx, x, y, s, p): person(ctx, x, y, s, KING, p); crown(ctx, x, y, s)
def bishop(ctx, x, y, s, p): d = dict(beard=40); d.update(p); person(ctx, x, y, s, BISH, d); mitre(ctx, x, y, s)
def land(ctx, x, y, s, p, o=LAND): d = dict(hat='beret', beard=30, stache=True); d.update(p); person(ctx, x, y, s, o, d)

def stones(ctx, col=RK, col2=RK2, y0=-400, y1=2400):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, y1 - y0); ctx.fill(); setc(ctx, col2)
    for r in range(int((y1 - y0)/100) + 1):
        if y0 + r*100 + 96 > y1: break
        for i in range(-5, 13): rrect(ctx, i*220 + (r % 2)*110 + 6, y0 + r*100 + 6, 208, 88, 12); ctx.fill()
def hall(ctx, floor=1300):
    stones(ctx, RK, hexc('#98948F')); setc(ctx, WD2); ctx.rectangle(-800, 120, 2700, 60); ctx.fill()
    for i in range(-2, 8): ctx.rectangle(i*260, -400, 44, 520); ctx.fill()
    for bx, c in ((130, RED), (950, hexc('#2F5E9E'))):
        setc(ctx, c); ctx.move_to(bx - 70, 180); ctx.line_to(bx + 70, 180); ctx.line_to(bx + 70, 520); ctx.line_to(bx, 470); ctx.line_to(bx - 70, 520); ctx.close_path(); ctx.fill(); setc(ctx, GOLD); circle(ctx, bx, 310, 34); ctx.fill()
    arch_window(ctx, 440, 420, 200, 380)
    setc(ctx, WD); ctx.rectangle(-800, floor, 2700, 1300); ctx.fill(); setc(ctx, WD2)
    for i in range(6): ctx.rectangle(-800, floor + i*110, 2700, 10); ctx.fill()

def section(ctx, t, tb=None, tb2=None, bend=0.0):
    """cut-away of the building: hall on the 2nd floor, room below, pit in the cellar; tb/tb2 = moments the floors break"""
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0'))
    setc(ctx, RK2); ctx.rectangle(40, 360, 1000, 1500); ctx.fill(); setc(ctx, ROOF); ctx.move_to(-20, 364); ctx.line_to(540, 90); ctx.line_to(1100, 364); ctx.close_path(); ctx.fill()
    for y0, y1, c in ((392, 840, '#D9C49A'), (880, 1160, '#A98F6C'), (1200, 1480, '#4A3626')): setc(ctx, hexc(c)); ctx.rectangle(80, y0, 920, y1 - y0); ctx.fill()
    for wx in (200, 780): arch_window(ctx, wx, 470, 100, 170)
    setc(ctx, DUNG2); ctx.rectangle(80, 1380, 920, 100); ctx.fill(); setc(ctx, DUNG)
    for i in range(12): ellipse(ctx, 120 + i*78, 1382 + 4*math.sin(t*2 + i), 46, 13); ctx.fill()
    for y, tk in ((840, tb), (1160, tb2)):
        n = 8
        for i in range(n):
            x0 = 80 + i*115; ctx.save()
            if tk is not None and t > tk:
                u = t - tk; ctx.translate(x0 + 57 + (i - 3.5)*25*u, y + 20 + 900*u*u + 60*u); ctx.rotate((i - 3.5)*1.3*u); ctx.translate(-57, -20)
            else: ctx.translate(x0, y + (bend if y == 840 else 0)*38*math.sin(math.pi*(i + 0.5)/n))
            setc(ctx, WD); rrect(ctx, 0, 0, 117, 40, 4); ctx.fill(); setc(ctx, WD2); ctx.rectangle(0, 26, 117, 14); ctx.fill(); ctx.restore()

def stonefall(ctx, t, n=12, seed=4):
    r = np.random.default_rng(seed)
    for i in range(n):
        x = r.uniform(40, 1040); y = (r.uniform(0, 2200) - t*900) % 2200 - 150; ctx.save(); ctx.translate(x, y); ctx.rotate(t*3 + i); setc(ctx, WD if i % 2 else WD2); rrect(ctx, -70, -14, 140, 28, 4); ctx.fill(); ctx.restore()

def s1(ctx, t):  # hook
    cam(ctx, 1.05, 540, 1000, t, 3); stones(ctx, RK, RK2); ctx.save(); off = (t*900) % 200; ctx.translate(0, -off); stones(ctx, RK, RK2, -400, 2600); ctx.restore(); speed_lines(ctx, t); stonefall(ctx, t)
    for i, (o, x, y) in enumerate(((NOB1, 250, 720), (N4, 560, 640), (NOB3, 850, 760), (N5, 360, 1120), (NOB2, 740, 1150))): body_at(ctx, x, y + 30*math.sin(t*3 + i), 0.36, o, 0.6*math.sin(t*2.3 + i*2), flail(t, i*1.7))
    if t < T('туалет') - 0.1: big_card(ctx, 540, 310, 'КУДА ОНИ ЛЕТЯТ?', T('зал'), t, bg=YELLOW, size=76, rot=-.03)
    if t >= T('туалет') - 0.1: big_card(ctx, 540, 310, 'В ТУАЛЕТ!', T('туалет') - 0.1, t, bg=RED, fg=WHITE, size=96, rot=.02)

def s2(ctx, t):
    t0 = C[1]; cam(ctx, lerp(1.0, 1.07, smooth((t - t0)/3)), 540, 1000, t, 1); bg_town(ctx)
    for i, x in enumerate((150, 900)): person(ctx, x + (40 if i == 0 else -40)*(t - t0), 1440, .42, (MAN1, LADY2)[i], dict(run=t*8, flip=1 if i == 0 else -1, look=(1, 0)))
    big_card(ctx, 540, 270, '1184 ГОД', T('тысяча') + .1, t, bg=YELLOW, size=92, rot=-.02); big_card(ctx, 540, 460, 'ЭРФУРТ, ГЕРМАНИЯ', T('город') - .1, t, size=60, rot=.02)

def s3(ctx, t):
    t0 = C[2]; tr = T('насмерть') - .1; cam(ctx, lerp(1.0, 1.06, smooth((t - t0)/3)), 540, 1000, t, 1 + (4 if t > tr else 0)); hall(ctx)
    a = 10*math.sin(t*13) if t > tr else 0; m = mtalk(t, tr, 99, 15)
    bishop(ctx, 270, 1430, .66, dict(look=(1, 0), brow=-1.4, mouth=m, la=(20, 10), ra=(75 + a, 10))); land(ctx, 810, 1430, .66, dict(look=(-1, 0), brow=-1.4, mouth=mtalk(t + .1, tr, 99, 13), la=(75 - a, 10), ra=(20, 10)))
    if t > T('из-за') - .1:
        k = back_out((t - T('из-за') + .1)/.35); ctx.save(); ctx.translate(540, 760); ctx.rotate(.05*math.sin(t*12)); ctx.scale(k, k); setc(ctx, hexc('#EBDDB6')); rrect(ctx, -170, -120, 340, 240, 16); ctx.fill()
        setc(ctx, hexc('#8FA86A')); ctx.move_to(-140, -90); ctx.line_to(10, -90); ctx.line_to(-30, 90); ctx.line_to(-140, 90); ctx.close_path(); ctx.fill(); setc(ctx, hexc('#D9A27A')); ctx.move_to(24, -90); ctx.line_to(140, -90); ctx.line_to(140, 90); ctx.line_to(-16, 90); ctx.close_path(); ctx.fill(); ctext(ctx, 0, 36, '?', 110, RED); ctx.restore()
    big_card(ctx, 285, 330, 'АРХИЕПИСКОП', t0 + .1, t, size=48); big_card(ctx, 810, 330, 'ЛАНДГРАФ', T('ландграф') - .1, t, size=48)

def s4(ctx, t):
    t0 = C[3]; u = t - t0; cam(ctx, 1.0 + .02*u, 540, 1000, t, 1); bg_street(ctx); x = lerp(240, 540, smooth(u/1.6))
    for i, sx in enumerate((x - 330, x + 330)): person(ctx, sx, 1430, .5, (SOLD1, SOLD2)[i], dict(run=t*9 if u < 1.6 else 0, look=(.5, 0))); helmet(ctx, sx, 1430, .5); pike(ctx, sx - 95, 1500, .62)
    king(ctx, x, 1445, .72, dict(look=(0, 0), smile=.6, brow=.3, la=(20, 10), ra=(150 + 8*math.sin(t*7), 10)))
    big_card(ctx, 540, 300, 'КОРОЛЬ ГЕНРИХ', T('король') - .1, t, bg=YELLOW, size=76, rot=-.02)

def s5(ctx, t):
    t0 = C[4]; u = t - t0; cam(ctx, 1.03, 540, 1000, t, 4); bg_town(ctx, cath=True)
    for i in range(8): noble(ctx, -420 + i*165 + u*430, 1400 + (i % 3)*35, .5, NS[i % 5], dict(run=t*15 + i, look=(1, -.1), smile=.6, la=(50, 60), ra=(60, 70)))
    big_card(ctx, 540, 320, 'ВСЯ ЗНАТЬ — НА СОВЕТ!', t0 + .25, t, size=62, rot=-.02)

def guests(ctx, t, tb=None, bend=0):
    ctx.save(); ctx.rectangle(80, -400, 920, 1795); ctx.clip()
    for i in range(13):
        x = 125 + i*69; row = i % 2; o = NS[i % 5]
        if tb is None or t < tb: noble(ctx, x, 842 - row*14 + bend*38*math.sin(math.pi*(x - 80)/920), .30, o, dict(look=(.8*math.sin(t*3 + i), .9*bend), mouth=mtalk(t + i*.21, 0, 99, 10) if bend < .6 else .7, brow=.3 + bend, la=(15, 10), ra=(15, 10)))
        else:
            u = t - tb; body_at(ctx, x, 720 + 700*u*u + 80*u + (i % 3)*20, .30, o, (i - 6)*.25*u*2, flail(t, i))
    ctx.restore()

def s6(ctx, t):
    t0 = C[5]; b = smooth((t - T('забит'))/.9); cam(ctx, lerp(1.0, 1.12, smooth((t - t0)/1.7)), 540, lerp(960, 800, smooth((t - t0)/1.7)), t, 1 + 4*b); section(ctx, t, bend=b); guests(ctx, t, bend=b)
    big_card(ctx, 540, 235, 'МЕСТ НЕТ!', T('забит') - .1, t, bg=RED, fg=WHITE, size=72, rot=-.03)

def s7(ctx, t):
    t0 = C[6]; th = T('хватит') - .1; cam(ctx, 1.0 + .04*(t - t0), 540, 960, t, 3 + (8 if t > th else 0)); setc(ctx, hexc('#D9C49A')); ctx.rectangle(-800, -400, 2700, 1300); ctx.fill(); setc(ctx, hexc('#33261C')); ctx.rectangle(-800, 900, 2700, 1600); ctx.fill()
    for i in range(6):                                             # only the feet of the crowd are seen
        x = 60 + i*190; setc(ctx, NS[i % 5]['pants']); rrect(ctx, x, 300, 62, 440, 20); ctx.fill(); rrect(ctx, x + 84, 300, 62, 440, 20); ctx.fill(); setc(ctx, hexc('#2A1E16')); rrect(ctx, x - 8, 690, 84, 60, 20); ctx.fill(); rrect(ctx, x + 76, 690, 84, 60, 20); ctx.fill()
        setc(ctx, NS[i % 5]['top']); rrect(ctx, x - 14, -300, 176, 660, 30); ctx.fill()
    setc(ctx, WD); rrect(ctx, -200, 745, 1480, 440, 20); ctx.fill(); setc(ctx, WD2)
    for yy in (790, 1130): ctx.rectangle(-200, yy, 1480, 12); ctx.fill()
    w = 5*math.sin(t*35)
    for sd in (-1, 1):
        setc(ctx, WHITE); ellipse(ctx, 540 + sd*120, 920 + w*.4, 70, 78); ctx.fill(); setc(ctx, INK); circle(ctx, 540 + sd*120, 890, 22); ctx.fill(); setc(ctx, hexc('#3A2416')); ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(540 + sd*50, 835); ctx.line_to(540 + sd*190, 800); ctx.stroke()
        setc(ctx, hexc('#7FC4F0')); ellipse(ctx, 540 + sd*265, 900 + (t*160 + sd*40) % 130, 15, 24); ctx.fill()
    setc(ctx, hexc('#3A1A12')); ellipse(ctx, 540, 1080, 90, 26 + (34 if t > th else 10*abs(math.sin(t*14)))); ctx.fill()
    if t > th:
        setc(ctx, hexc('#2A1810')); ctx.set_line_width(13)
        for sd in (-1, 1): ctx.move_to(540 + sd*330, 745); ctx.line_to(540 + sd*300, 860); ctx.line_to(540 + sd*370, 950); ctx.line_to(540 + sd*325, 1060); ctx.line_to(540 + sd*380, 1185); ctx.stroke()
    big_card(ctx, 540, 320, '— ХВАТИТ!', th, t, bg=YELLOW, size=104, rot=-.04)

def s8(ctx, t):
    tb = C[7] + .12; cam(ctx, 1.06, 540, 880, t, 4 + 16*bump(t, tb, .6)); section(ctx, t, tb=tb); guests(ctx, t, tb=tb); big_card(ctx, 540, 235, 'ХРЯСЬ!', tb, t, bg=RED, fg=WHITE, size=92, rot=-.05)

def s9(ctx, t):
    t0 = C[8]; tb = T('первый') - .1; cam(ctx, 1.1, 540, 1010, t, 5 + 14*bump(t, tb, .6)); section(ctx, t, tb=-9, tb2=tb)
    ctx.save(); ctx.rectangle(80, -400, 920, 1795); ctx.clip()
    for i in range(10):
        u = t - t0; y = lerp(560, 1010, smooth(u/(tb - t0))) if t < tb else 1010 + 420*(t - tb)
        x = 130 + i*90; y += (i % 3)*34 - 30
        if y < 1400: body_at(ctx, x, y, .28, NS[i % 5], .9*math.sin(t*2.6 + i*1.9), flail(t, i))
        elif y < 1520:
            k = (y - 1400)/120; setc(ctx, DUNG3)
            for q in (-1, 0, 1): circle(ctx, x + q*40*k*1.5, 1375 - 90*math.sin(math.pi*k), 14); ctx.fill()
    ctx.restore()
    big_card(ctx, 540, 250, 'И ЕЩЁ НИЖЕ!', T('ещё') - .1, t, bg=YELLOW, size=76, rot=.03)

def s10(ctx, t):
    t0 = C[9]; cam(ctx, 1.0 + .05*(t - t0), 540, 960, t, 1); setc(ctx, hexc('#1A1410')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    for i, (x, y) in enumerate(((250, 900), (540, 1060), (830, 880), (390, 1250), (720, 1270))):
        bl = (t*1.1 + i*.37) % 1 < .07
        for sd in (-1, 1): setc(ctx, WHITE); ellipse(ctx, x + sd*42, y, 34, 4 if bl else 38); ctx.fill(); setc(ctx, INK); circle(ctx, x + sd*42 + 10*math.sin(t*3 + i), y + 10, 0 if bl else 10); ctx.fill()
    qmark(ctx, 540, 640, 330, t, t0 + .1); stink(ctx, 540, 1440, t, 1.2)

def s11(ctx, t):
    t0 = C[10]; cam(ctx, lerp(1.12, 1.0, smooth((t - t0)/1.2)), 540, 960, t, 2); stones(ctx, RK2, RK3); setc(ctx, (.1, .07, .04, .35)); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    lv = 1120; setc(ctx, DUNG2); ctx.rectangle(-800, lv, 2700, 1500); ctx.fill()
    for i, (x, y, o) in enumerate(((190, 1400, NOB1), (540, 1330, N4), (880, 1400, NOB3))):
        ctx.save(); ctx.rectangle(-800, -400, 2700, lv + 400 + (40 if i != 1 else 0)); ctx.clip(); noble(ctx, x, y + 14*math.sin(t*3 + i) + 80, .66, o, dict(look=(0, -.6), mouth=.8, brow=1.2, la=(150 + 12*math.sin(t*9 + i), 15), ra=(150 - 12*math.sin(t*8 + i), 15))); ctx.restore()
        setc(ctx, DUNG); ellipse(ctx, x, lv + (40 if i != 1 else 0), 190, 30); ctx.fill()
    setc(ctx, DUNG3)
    for i in range(7): r = 12 + 22*((t*.8 + i*.31) % 1); circle(ctx, 90 + i*150, 1260 + (i % 3)*60, r); ctx.fill()
    for i in range(6): fly(ctx, 120 + i*170, 560 + (i % 2)*90, t, i*1.7)
    stink(ctx, 360, 640, t, 1.1); stink(ctx, 730, 620, t + 1, 1.1); big_card(ctx, 540, 290, 'ВЫГРЕБНАЯ ЯМА', T('выгребная') - .15, t, bg=hexc('#94683E'), fg=WHITE, size=82, rot=-.03)

def s12(ctx, t):
    t0 = C[11]; cam(ctx, 1.0 + .02*(t - t0), 540, 960, t); setc(ctx, hexc('#2A2838')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#1E1C28')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    for i in range(7):
        x = 120 + i*140; h = 150 + (i*53 % 90); g = cairo.RadialGradient(x, 1280 - h, 0, x, 1280 - h, 230); g.add_color_stop_rgba(0, 1, .8, .4, .35); g.add_color_stop_rgba(1, 1, .8, .4, 0); ctx.set_source(g); ctx.rectangle(x - 240, 800, 480, 500); ctx.fill()
        setc(ctx, hexc('#EDE4CF')); rrect(ctx, x - 24, 1300 - h, 48, h, 8); ctx.fill(); f = 4*math.sin(t*9 + i); setc(ctx, YELLOW); ctx.move_to(x + f, 1300 - h - 74); ctx.curve_to(x + 30, 1300 - h - 30, x + 18, 1300 - h - 4, x, 1300 - h - 4); ctx.curve_to(x - 18, 1300 - h - 4, x - 30, 1300 - h - 30, x + f, 1300 - h - 74); ctx.fill()
    big_card(ctx, 540, 620, 'ОКОЛО 60 ЧЕЛОВЕК', T('около') - .1, t, size=72)

def s13(ctx, t):
    t0 = C[12]; cam(ctx, 1.0 + .05*(t - t0), 540, 900, t); rays(ctx, t, base=hexc('#2E3A5E')); ctx.save(); ctx.translate(540, 1080); ctx.rotate(.06*math.sin(t*4)); crown(ctx, 0, 1290, 1.6); ctx.restore(); qmark(ctx, 540, 720, 300, t, t0 + .1); big_card(ctx, 540, 300, 'А КОРОЛЬ?', t0 + .15, t, bg=WHITE, size=84)

def niche(ctx, t, floor=True):
    stones(ctx, RK, hexc('#98948F')); setc(ctx, RK3); ctx.new_path(); ctx.move_to(170, 1110); ctx.line_to(170, 700); ctx.arc(540, 700, 370, math.pi, 2*math.pi); ctx.line_to(910, 1110); ctx.close_path(); ctx.fill(); arch_window(ctx, 450, 440, 180, 330)
    setc(ctx, hexc('#B8B3AC')); rrect(ctx, 130, 1100, 820, 70, 12); ctx.fill(); setc(ctx, RK2); ctx.rectangle(170, 1170, 740, 60 if not floor else 150); ctx.fill()
    if floor:
        setc(ctx, WD); ctx.rectangle(-800, 1310, 2700, 1300); ctx.fill(); setc(ctx, WD2); [(ctx.rectangle(-800, 1310 + i*100, 2700, 10), ctx.fill()) for i in range(6)]
    else:
        setc(ctx, hexc('#17110D')); ctx.rectangle(-800, 1230, 2700, 1400); ctx.fill()
        for i in range(9): setc(ctx, WD if i % 2 else WD2); ctx.save(); ctx.translate(-40 + i*145, 1225); ctx.rotate(.2*((i*7 % 5) - 2)); ctx.rectangle(0, 0, 60, 40 + (i*37 % 60)) if not 170 < -40 + i*145 < 860 else None; ctx.fill(); ctx.restore()

def sit(ctx, fn, x, y, s, p):
    ctx.save(); ctx.rectangle(-800, -400, 2700, 400 + 1102); ctx.clip(); fn(ctx, x, y, s, p); ctx.restore()
    setc(ctx, KING['top'] if fn is king else BISH['top']); rrect(ctx, x - 92, 1085, 184, 130, 30); ctx.fill(); setc(ctx, hexc('#151515'))
    for d in (-48, 48): rrect(ctx, x + d - 36, 1196 + 8*math.sin(T0[0]*5 + d), 72, 36, 14); ctx.fill()
T0 = [0.0]

def s14(ctx, t):
    t0 = C[13]; T0[0] = 0; cam(ctx, 1.0 + .02*(t - t0), 540, 960, t); niche(ctx, t); a = 6*math.sin(t*8)
    sit(ctx, king, 370, 1245, .58, dict(look=(.9, 0), smile=.4, la=(20, 10), ra=(35 + a, 70))); sit(ctx, bishop, 710, 1245, .58, dict(look=(-.9, 0), mouth=mtalk(t, 0, 99, 12), la=(35 - a, 70), ra=(20, 10)))
    big_card(ctx, 540, 250, 'КАМЕННАЯ НИША', T('каменной') - .1, t, size=68, rot=-.02)

def s15(ctx, t):
    t0 = C[14]; T0[0] = t; cam(ctx, 1.05, 540, 960, t, 5 + 8*bump(t, t0, .6)); niche(ctx, t, False); w = 4*math.sin(t*30)
    sit(ctx, king, 450 + w, 1245, .58, dict(look=(.2, 1), mouth=.9, brow=1.2, sweat=True, la=(30, 10), ra=(70, 40))); sit(ctx, bishop, 640 - w, 1245, .58, dict(look=(-.2, 1), mouth=1, brow=1.2, sweat=True, la=(70, 40), ra=(30, 10)))
    if t < T('ниша') - .1: big_card(ctx, 540, 250, 'ПОЛА НЕТ', T('исчез') - .1, t, bg=RED, fg=WHITE, size=84, rot=-.03)
    else: big_card(ctx, 540, 250, 'А НИША ЕСТЬ!', T('ниша') - .1, t, bg=GREEN, fg=WHITE, size=80, rot=.02)

def s16(ctx, t):
    t0 = C[15]; T0[0] = t; tl = T('принесли') - .3; cam(ctx, 1.0, 540, 960, t, 1); niche(ctx, t, False); q = smooth((t - tl)/.6)
    sit(ctx, king, 450, 1245, .58, dict(look=(-.3, 1 - 1.2*q), smile=.6*q, mouth=.3, brow=.8, la=(40, 20), ra=(70, 40))); sit(ctx, bishop, 640, 1245, .58, dict(look=(.2, 1), mouth=.4, brow=.8, la=(70, 40), ra=(40, 20)))
    if t > tl:
        for x, ly in ((225, lerp(2000, 1010, q)), (860, lerp(2100, 1030, q))):
            setc(ctx, hexc('#C98F55')); rrect(ctx, x - 70, ly, 22, 1200, 8); ctx.fill(); rrect(ctx, x + 48, ly, 22, 1200, 8); ctx.fill()
            for k in range(14): rrect(ctx, x - 64, ly + 50 + k*80, 128, 18, 6); ctx.fill()
    if t < tl: big_card(ctx, 540, 250, 'ДЕРЖИМСЯ…', T('держались') - .1, t, size=74)
    else: big_card(ctx, 540, 250, 'ЛЕСТНИЦЫ!', T('лестницы') - .15, t, bg=GREEN, fg=WHITE, size=80, rot=-.02)

def s17(ctx, t):
    t0 = C[16]; tv = T('но') - .05; cam(ctx, 1.0 + .03*(t - t0), 540, 1000, t, 1 + 5*bump(t, tv)); bg_street(ctx); heap(ctx, 540, 1470, 1.15, t)
    land(ctx, 540, 1400, .7, dict(look=(0, 0), mouth=.4, brow=.8, la=(25, 10), ra=(25, 10)) | (dict(smile=.7, ra=(160, 10)) if t > tv else {}), o=DIRTY); stink(ctx, 250, 900, t); stink(ctx, 830, 900, t + 1); stars(ctx, 540, 860, 140, t)
    big_card(ctx, 540, 320, 'ЛАНДГРАФ', t0 + .1, t, size=64) if t < tv else big_card(ctx, 540, 320, 'ВЫЖИЛ!', tv, t, bg=GREEN, fg=WHITE, size=96, rot=-.03)

def s18(ctx, t):
    t0 = C[17]; cam(ctx, 1.0 + .02*(t - t0), 540, 1000, t, 3); bg_town(ctx, cath=False); a = 10*math.sin(t*13)
    king(ctx, 540, 1390, .52, dict(look=(.9*math.sin(t*6), 0), brow=.9, la=(20, 8), ra=(20, 8), mouth=.05))
    bishop(ctx, 215, 1440, .62, dict(look=(1, 0), brow=-1.4, mouth=mtalk(t, 0, 99, 15), la=(20, 10), ra=(70 + a, 10))); land(ctx, 865, 1440, .62, dict(look=(-1, 0), brow=-1.4, mouth=mtalk(t + .1, 0, 99, 13), la=(70 - a, 10), ra=(20, 10)), o=DIRTY); stink(ctx, 940, 900, t, .8)
    big_card(ctx, 540, 320, 'СПОР ТАК И НЕ РЕШИЛИ', T('так', 1) - .3, t, bg=RED, fg=WHITE, size=62, rot=-.02)

def s19(ctx, t):
    t0 = C[18]; cam(ctx, 1.0 + .03*(t - t0), 540, 1000, t, 1); rays(ctx, t, base=hexc('#3E6E8E'), col=(1, .85, .4))
    bishop(ctx, 200, 1420, .5, dict(look=(1, 0), la=(20, 10), ra=(20, 10))); land(ctx, 880, 1420, .5, dict(look=(-1, 0), la=(20, 10), ra=(20, 10), mouth=.1), o=DIRTY); king(ctx, 540, 1440, .68, dict(look=(0, 0), smile=.7, la=(50, 115), ra=(50, 115))); stink(ctx, 900, 980, t, .7)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', t0 + .1, t, bg=RED, fg=WHITE, size=60)

C = [0.0] + [T(*a) - .07 for a in (('тысяча',), ('архиепископ',), ('мирить',), ('на',), ('зал', 1), ('и', 1), ('балки',), ('гости',), ('и', 3), ('огромная',), ('погибло',), ('а', 1), ('он',), ('пол', 1), ('так',), ('ландграф', 1), ('а', 3), ('вот',))]
SCENES = [(C[i], C[i+1] if i + 1 < len(C) else DUR + .1, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19))]
CUTS = [b for (a, b, f) in SCENES[:-1]]
