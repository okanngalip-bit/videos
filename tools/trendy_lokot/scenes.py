# ================= «Почему удар локтем бьёт током» — scenes =================
KEYS = {'ТОК?', 'КОСТЬ', 'НЕРВ.', 'МИЗИНЦА.', 'МЫШЦЫ,', 'ЖИР', 'КОСТИ.', 'ГОЛЫЙ.', 'УГОЛ', 'ЗАЖАТ', 'ТРЕВОГИ.', 'ПОВОРОТ.', 'МИЗИНЕЦ!', 'МОЗГ', 'ТАМ.',
        'МИНУТ.', 'НЕМЕЮТ', 'ВРАЧУ.', 'ЧАЩЕ?', 'КОММЕНТАРИЯХ!'}
HERO = dict(top=hexc('#E8833A'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
HERO2 = dict(top=hexc('#4FA36B'), pants=hexc('#3A3340'), shoes=hexc('#151515'), hair=hexc('#C98A3A'))
WOOD = hexc('#A9703F'); WOOD2 = hexc('#7E4F2A'); MUS = hexc('#C9493F'); MUS2 = hexc('#A93A33'); FAT = hexc('#F3D27A'); SK2 = hexc('#D99A74')
S0 = (190, 430); E0 = (400, 1130); H0 = (770, 735)
_dx, _dy = H0[0] - E0[0], H0[1] - E0[1]; _L = math.hypot(_dx, _dy); DX, DY = _dx/_L, _dy/_L; NX, NY = -DY, DX     # along forearm / towards the little finger

def _bez(p0, p1, p2, p3, n=24):
    return [tuple((1-u)**3*p0[k] + 3*(1-u)**2*u*p1[k] + 3*(1-u)*u*u*p2[k] + u**3*p3[k] for k in (0, 1)) for u in [i/n for i in range(n + 1)]]
PIN_B = (H0[0] + DX*95 + NX*80, H0[1] + DY*95 + NY*80); PIN_T = (PIN_B[0] + DX*105 + NX*28, PIN_B[1] + DY*105 + NY*28)
_w0 = (H0[0] + NX*46, H0[1] + NY*46)
NERVE_PTS = _bez((S0[0] - 120, -380), (S0[0] - 60, S0[1] + 60), (E0[0] - 130, E0[1] - 140), (E0[0] - 62, E0[1] + 30)) \
    + _bez((E0[0] - 62, E0[1] + 30), (E0[0] - 25, E0[1] + 105), (E0[0] + 45, E0[1] + 85), (E0[0] + 90, E0[1] + 8))[1:] \
    + _bez((E0[0] + 90, E0[1] + 8), (E0[0] + 180, E0[1] - 90), (_w0[0] - 70, _w0[1] + 75), _w0)[1:] + _bez(_w0, (_w0[0] + 30, _w0[1] - 25), (PIN_B[0] - 25, PIN_B[1] + 25), PIN_T)[1:]
ELB = 36/96                                   # parameter of the bare spot

def poly(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.stroke()

def bone(ctx, p, q, w, col=BONE):
    poly(ctx, (p, q), w, col); a = math.atan2(q[1] - p[1], q[0] - p[0])
    for (x, y) in (p, q):
        for sd in (-1, 1): setc(ctx, col); circle(ctx, x - math.sin(a)*sd*w*0.45, y + math.cos(a)*sd*w*0.45, w*0.62); ctx.fill()

def muscle(ctx, p, q, w, k):
    if k <= 0: return
    cx, cy = (p[0] + q[0])/2, (p[1] + q[1])/2; L = math.hypot(q[0] - p[0], q[1] - p[1])/2
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.atan2(q[1] - p[1], q[0] - p[0])); setc(ctx, MUS); ellipse(ctx, 0, 0, L*k, w*k); ctx.fill()
    setc(ctx, MUS2); ctx.set_line_width(6)
    for o in (-0.4, 0, 0.4): ctx.move_to(-L*0.65*k, o*w*k); ctx.curve_to(-L*0.2*k, o*w*1.4*k, L*0.2*k, o*w*1.4*k, L*0.65*k, o*w*k); ctx.stroke()
    ctx.restore()

def big_arm(ctx, t, nerve=1.0, bones=1.0, mus=0.0, fat=0.0, pulse=None, pinky=0.0):
    """bent arm: shoulder top left, elbow at the bottom, hand top right, little finger on the outer side"""
    top = (S0[0] - 110, -420)
    for (o, c) in ((14, (0, 0, 0, 0.18)), (0, SKIN)):
        poly(ctx, [(x + o, y + o) for x, y in (top, S0, E0)], 215, c); poly(ctx, [(x + o, y + o) for x, y in (E0, H0)], 180, c)
    if fat > 0:
        poly(ctx, (top, S0, (lerp(S0[0], E0[0], 0.8), lerp(S0[1], E0[1], 0.8))), 188*fat, FAT); poly(ctx, ((lerp(E0[0], H0[0], 0.25), lerp(E0[1], H0[1], 0.25)), (lerp(E0[0], H0[0], 0.8), lerp(E0[1], H0[1], 0.8))), 154*fat, FAT)
    wob = 7*math.sin(t*40)*pinky                        # hand
    for i, o in enumerate((-66, -22, 24)):
        b = (H0[0] + DX*95 + NX*o, H0[1] + DY*95 + NY*o); L = (150, 170, 152)[i]; poly(ctx, (b, (b[0] + DX*L + NX*o*0.25, b[1] + DY*L + NY*o*0.25)), 46, SKIN)
    poly(ctx, ((H0[0] - NX*60, H0[1] - NY*60), (H0[0] - NX*150 + DX*70, H0[1] - NY*150 + DY*70)), 52, SKIN)
    pt = (PIN_T[0] + NX*wob, PIN_T[1] + NY*wob); poly(ctx, (PIN_B, pt), 46, SKIN if pinky <= 0 else hexc('#F0806A'))
    poly(ctx, ((H0[0] - DX*10, H0[1] - DY*10), (H0[0] + DX*60, H0[1] + DY*60)), 190, SKIN)
    if bones > 0:
        ctx.push_group(); bone(ctx, (S0[0] - 5, S0[1] - 60), (E0[0] - 18, E0[1] - 62), 52); bone(ctx, (E0[0] + 30, E0[1] - 42), (H0[0] - DX*70, H0[1] - DY*70), 40, BONE2)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(bones)
    muscle(ctx, (S0[0] + 10, S0[1] - 40), (E0[0] + 25, E0[1] - 250), 62, mus); muscle(ctx, (E0[0] + 95, E0[1] - 120), (H0[0] - DX*70, H0[1] - DY*70), 46, mus)
    if nerve > 0:
        n = max(2, int(len(NERVE_PTS)*clamp(nerve))); poly(ctx, NERVE_PTS[:n], 30, hexc('#B8860B')); poly(ctx, NERVE_PTS[:n], 19, YELLOW)
    if pulse is not None and 0 <= pulse <= 1:
        x, y = pt_at(NERVE_PTS, pulse); needle_star(ctx, x, y, 78, 1, WHITE, t*6); needle_star(ctx, x, y, 50, 1, RED, -t*6)

def nervy(ctx, x, y, s, t, mood='calm', squash=1.0, towel=False):
    """the nerve as a character: a yellow cord with a face"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = 190*squash; pts = [(26*squash*math.sin(i*0.55 + t*(16 if mood == 'pain' else 2.4)), -1200 + i*56) for i in range(40)]
    poly(ctx, pts, w + 22, hexc('#B8860B')); poly(ctx, pts, w, YELLOW)
    ctx.save(); ctx.scale(min(1, 0.45 + 0.6*squash), 1)
    for sd in (-1, 1):
        setc(ctx, WHITE); ellipse(ctx, sd*42, -110, 36, 42 if mood != 'pain' else 50); ctx.fill(); setc(ctx, DARK); circle(ctx, sd*42 + (6*math.sin(t*2) if mood == 'shy' else 0), -104, 11 if mood != 'pain' else 8); ctx.fill()
        setc(ctx, hexc('#6B4A08')); ctx.set_line_width(11); ctx.move_to(sd*20, -176 - (14 if mood != 'calm' else 0)); ctx.line_to(sd*68, -164 + (6 if mood != 'calm' else 0)); ctx.stroke()
        if mood == 'shy': setc(ctx, hexc('#E8705A', 0.75)); circle(ctx, sd*68, -46, 22); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if mood == 'pain': ellipse(ctx, 0, -10, 38, 46 + 8*math.sin(t*25)); ctx.fill()
    else: ctx.set_line_width(10); ctx.move_to(-22, -30); ctx.curve_to(-8, -40, 8, -20, 22, -30); ctx.stroke()
    ctx.restore()
    if towel:
        setc(ctx, hexc('#5FA8D3')); rrect(ctx, -160, 120, 320, 230, 26); ctx.fill(); setc(ctx, WHITE); ctx.rectangle(-160, 165, 320, 22); ctx.fill(); ctx.rectangle(-160, 290, 320, 22); ctx.fill()
    ctx.restore()

def skin_floor(ctx):
    setc(ctx, SK2); ctx.rectangle(-900, 1330, 2900, 900); ctx.fill(); setc(ctx, SKIN); ctx.rectangle(-900, 1364, 2900, 900); ctx.fill()

def table(ctx, x, y, w=900):
    setc(ctx, WOOD2); ctx.rectangle(x + 70, y + 40, 60, 420); ctx.fill(); setc(ctx, WOOD); rrect(ctx, x, y, w, 64, 12); ctx.fill(); setc(ctx, WOOD2); ctx.rectangle(x + 12, y + 46, w, 18); ctx.fill()

def home(ctx, a='#D9A066', b='#B87A48', fl='#6B4630'):
    sky(ctx, a, b, -400, 1400); setc(ctx, (1, 1, 1, 0.06))
    for i in range(-3, 10): ctx.rectangle(i*180, -400, 70, 1800); ctx.fill()
    setc(ctx, hexc(fl)); ctx.rectangle(-900, 1330, 2900, 1200); ctx.fill()
    setc(ctx, hexc('#F7E3B8')); rrect(ctx, 720, 420, 280, 330, 18); ctx.fill(); setc(ctx, hexc('#7FC0DE')); rrect(ctx, 740, 440, 240, 290, 8); ctx.fill(); setc(ctx, hexc('#F7E3B8')); ctx.rectangle(853, 440, 14, 290); ctx.fill()

def sparks(ctx, x, y, t, r=110, n=5, s=0.45):
    for i in range(n):
        a = i*2*math.pi/n + t*1.3; rr = r*(0.85 + 0.25*math.sin(t*17 + i*2)); bolt(ctx, x + math.cos(a)*rr, y + math.sin(a)*rr, s)

def s1(ctx, t):
    sh = 10*(1 - smooth((t - 0.7)/0.5)) if t > 0.55 else 0
    cam(ctx, 1.04 + 0.012*t, 540, 940, t, shake=sh); home(ctx)
    q = smooth((t - 0.15)/0.35); hit = t > 0.5; x = lerp(330, 400, q); w = 5*math.sin(t*38) if hit else 0
    person(ctx, x, 1400, 1.0, HERO, dict(la=(12, 8), ra=(40 + w, 92 + w), look=(0.9, 0.5), brow=0.9 if hit else 0, flat=not hit, mouth=1.0 if hit else 0, sweat=hit))
    table(ctx, 612, 990)
    if hit:
        ex, ey = x + 108 + 90, 1400 - 520 + 107; [bolt(ctx, ex + dx, ey + dy, 0.5*(0.85 + 0.25*math.sin(t*20 + dx))) for dx, dy in ((-5, -135), (75, -215), (170, -90))]; u = (t*1.8) % 1; needle_star(ctx, lerp(ex, ex + 98, u), lerp(ey, ey - 88, u), 34, 1, WHITE, t*8)
    label(ctx, 540, 300, 'АЙ! КАК ТОКОМ!', RED, T('и') - 0.1, t, 74)

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650')
    ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.6 + 0.05*math.sin(t*6)); bone(ctx, (-270, 0), (270, 0), 110)
    for ex in (-48, 48): setc(ctx, WHITE); circle(ctx, ex, -8, 36); ctx.fill(); setc(ctx, DARK); circle(ctx, ex, -2, 11); ctx.fill()
    ctx.restore()
    k = popin(t, T('ни') - 0.05); xcross(ctx, 540, 890, 3.9, k, RED); label(ctx, 540, 300, 'КОСТЬ НИ ПРИ ЧЁМ', RED, t0 + 0.1, t, 68)

def s3(ctx, t):
    t0 = SC[2]; u = t - t0; tt = T('тянется') - 0.1
    z = lerp(1.35, 1.0, smooth((t - tt + 0.3)/0.6)); cam(ctx, z, lerp(440, 540, smooth((t - tt + 0.3)/0.6)), lerp(1060, 900, smooth((t - tt + 0.3)/0.6)), t); bg_lab(ctx, '#3E7F86', '#23474F')
    if t < tt:
        big_arm(ctx, t, nerve=0); k = popin(t, T('нерв') - 0.1)
        seg = NERVE_PTS[26:50]
        if t > T('кожей') - 0.2: poly(ctx, seg, 30, hexc('#B8860B')); poly(ctx, seg, 19, YELLOW)
        if k > 0: label(ctx, 620, 1290, 'НЕРВ', hexc('#B8860B'), T('нерв') - 0.1, t, 70)
    else:
        big_arm(ctx, t, nerve=smooth((t - tt)/(T('мизинца') + 0.2 - tt)), pinky=0.01 if t > T('мизинца') else 0)
        label(ctx, 480, 330, 'ОТ ШЕИ…', NAVY, T('шеи') - 0.1, t, 66); label(ctx, 700, 1290, '…ДО МИЗИНЦА', RED, T('мизинца') - 0.1, t, 66)

def s4(ctx, t):
    t0 = SC[3]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); bg_lab(ctx, '#4F7FB5', '#2A4470')
    km = smooth((t - T('мышцы') + 0.1)/0.25); kf = smooth((t - T('жир') + 0.1)/0.25); big_arm(ctx, t, bones=1.0 if t > T('кости') - 0.1 else 0.35, mus=km, fat=kf)
    for w, txt, x, y, c in (('мышцы', 'МЫШЦЫ', 640, 400, MUS), ('жир', 'ЖИР', 830, 1010, hexc('#B8860B')), ('кости', 'КОСТИ', 720, 1260, NAVY)): label(ctx, x, y, txt, c, T(w) - 0.1, t, 64)

def s5(ctx, t):
    t0 = SC[4]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); bg_lab(ctx, '#B5654A', '#6E3548')
    nervy(ctx, 540 + 12*math.sin(t*3), 900, 1.0, t, 'shy', towel=t > T('почти', 1) - 0.1); skin_floor(ctx)
    label(ctx, 540, 290, 'ПОЧТИ ГОЛЫЙ!', RED, T('почти', 1) - 0.1, t, 76)

def s6(ctx, t):
    t0 = SC[5]; th = T('угол') - 0.05; q = smooth((t - t0)/(th - t0)); tz = T('зажат') - 0.1; z = smooth((t - tz)/0.15)
    cam(ctx, 1.0 + 0.015*(t - t0), 540, 900, t, shake=14*(1 - clamp((t - tz)/0.5)) if t > tz else 0); bg_lab(ctx, '#7A3B52', '#3C1E30')
    edge = lerp(lerp(120, 330, q), 440, z); bx = lerp(700, 640, z)
    nervy(ctx, (edge + bx)/2, 900, 1.0, t, 'pain' if t > tz else 'calm', squash=lerp(1.0, 0.8, z))
    setc(ctx, WOOD); rrect(ctx, edge - 1200, 640, 1200, 560, 46); ctx.fill(); setc(ctx, WOOD2)
    for i in range(4): rrect(ctx, edge - 1200, 720 + i*120, 1130 - (i % 2)*90, 14, 7); ctx.fill()
    setc(ctx, BONE2); circle(ctx, bx + 330, 920, 330); ctx.fill(); setc(ctx, BONE); circle(ctx, bx + 345, 910, 305); ctx.fill()
    mtext(ctx, 'СТОЛ', edge - 150, 945, 76, WHITE); mtext(ctx, 'КОСТЬ', bx + 225, 935, 76, hexc('#8A7448'))
    skin_floor(ctx)
    if t > tz: [bolt(ctx, (edge + bx)/2 + dx, 900 + dy, 0.7*(0.85 + 0.2*math.sin(t*20 + dy))) for dx, dy in ((-200, -330), (200, -350), (-190, 350), (170, 360))]; label(ctx, 540, 300, 'НЕРВ ЗАЖАТ!', RED, tz, t, 78)
    else: label(ctx, 540, 300, 'УДАР!', RED, th, t, 78)

def s7(ctx, t):
    t0 = SC[6]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t, shake=6); sky(ctx, '#8E2F36', '#3A1830', -400, 2100)
    a = 0.25 + 0.2*math.sin(t*14); setc(ctx, (1, 0.3, 0.25, a)); ctx.rectangle(-900, -400, 2900, 2900); ctx.fill()
    pts = [(540 + 26*math.sin(i*0.6), 1460 - i*28) for i in range(16)]; poly(ctx, pts, 34, hexc('#B8860B')); poly(ctx, pts, 22, YELLOW)
    brain(ctx, 540, 830, 2.1 + 0.05*math.sin(t*16), t)
    for k in range(2): u = ((t - t0)*1.7 + k/2) % 1; x, y = pt_at(pts, u); needle_star(ctx, x, y, 56, 1, WHITE, t*7)
    for sd in (-1, 1): vib(ctx, 540, 830, 330, t) if sd > 0 else None
    label(ctx, 540, 300, 'ТРЕВОГА!', RED, T('сигнал') - 0.1, t, 88)

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300); burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

def s9(ctx, t):
    t0 = SC[8]; tz = T('звенит') - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t, shake=8 if t < t0 + 0.4 else 0); bg_lab(ctx, '#5B4A86', '#2E2650')
    u = clamp((t - t0 - 0.35)/(tz - t0 - 0.35)); big_arm(ctx, t, pulse=lerp(ELB, 1, u) if u < 1 else None, pinky=1.0 if t > tz else 0)
    if t < tz: burst(ctx, 400, 1285, 0.85, t0 + 0.05, t, 'БАМ!', RED, dur=0.9, size=80)
    else:
        sparks(ctx, PIN_T[0] - 5, PIN_T[1], t, 120, 6, 0.42); label(ctx, 540, 290, 'А ЗВЕНИТ МИЗИНЕЦ!', RED, tz, t, 70)

def s10(ctx, t):
    t0 = SC[9]; tb = T('мозг', 1) - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    if t < tb:
        bg_lab(ctx, '#3E7F86', '#23474F'); big_arm(ctx, t, pinky=0.01, pulse=ELB + (1 - ELB)*(((t - t0)*0.9) % 1)); label(ctx, 540, 290, 'ЭТО НЕРВ МИЗИНЦА', NAVY, T('нерв', 2) - 0.1, t, 68)
    else:
        bg_lab(ctx, '#7A3B52', '#3C1E30'); brain(ctx, 330, 1140, 1.55, t)
        k = popin(t, tb + 0.15)
        if k > 0:
            for x, y, r in ((500, 930, 18), (555, 870, 28)): setc(ctx, WHITE); circle(ctx, x, y, r*k); ctx.fill()
            ctx.save(); ctx.translate(690, 640); ctx.scale(k, k); setc(ctx, WHITE); rrect(ctx, -270, -210, 540, 420, 90); ctx.fill()
            o = 6*math.sin(t*30)
            for i, h in enumerate((150, 170, 150)): poly(ctx, ((-120 + i*56, 60), (-125 + i*54, 60 - h)), 46, SKIN)
            poly(ctx, ((-165, 110), (-215, 40)), 46, SKIN); poly(ctx, ((-70, 100), (0, 100)), 170, SKIN); poly(ctx, ((55, 70), (88 + o, -40)), 46, hexc('#E0503F'))
            bolt(ctx, 160, -90, 0.6); bolt(ctx, 195, 10, 0.5, 1, -1); ctx.restore()
        label(ctx, 540, 300, 'БЕДА ТАМ!', RED, T('беда') - 0.1, t, 80)

def s11(ctx, t):
    t0 = SC[10]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); home(ctx, '#7FB8A0', '#4F8A78', '#3A5A50')
    person(ctx, 350, 1400, 1.0, HERO, dict(la=(12, 8), ra=(48, 112 + 4*math.sin(t*8)), look=(0.5, -0.2), smile=0.8))
    k = popin(t, T('пару') - 0.1)
    if k > 0:
        ctx.save(); ctx.translate(800, 960); ctx.scale(k, k); setc(ctx, NAVY); circle(ctx, 0, 0, 175); ctx.fill(); setc(ctx, WHITE); circle(ctx, 0, 0, 148); ctx.fill()
        setc(ctx, GREEN); ctx.move_to(0, 0); ctx.arc(0, 0, 130, -math.pi/2, -math.pi/2 + math.pi*smooth((t - T('пару'))/0.8)); ctx.close_path(); ctx.fill()
        a = -math.pi/2 + math.pi*smooth((t - T('пару'))/0.8); poly(ctx, ((0, 0), (115*math.cos(a), 115*math.sin(a))), 14, DARK); setc(ctx, DARK); circle(ctx, 0, 0, 16); ctx.fill(); ctx.restore()
    label(ctx, 540, 300, 'ПРОЙДЁТ САМО', GREEN, t0 + 0.2, t, 74)

def s12(ctx, t):
    t0 = SC[11]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); sky(ctx, '#BFDDE6', '#E6F0F0', -400, 1400); setc(ctx, hexc('#8FB4BE')); ctx.rectangle(-900, 1330, 2900, 1100); ctx.fill()
    tv = T('покажись') - 0.15
    person(ctx, 300, 1400, 0.95, HERO, dict(la=(12, 8), ra=(50, 80), look=(0.8, 0.4), brow=0.8, flat=True, sweat=True))
    hx, hy = 300 + 0.95*(108 + math.sin(math.radians(50))*140 + math.sin(math.radians(130))*130), 1400 + 0.95*(-520 + math.cos(math.radians(50))*140 + math.cos(math.radians(130))*130)
    if t < tv:
        for i in range(6): a = i*math.pi/3 + t; setc(ctx, hexc('#6A5A98')); circle(ctx, hx + math.cos(a)*62, hy + math.sin(a)*62, 9 + 4*math.sin(t*9 + i)); ctx.fill()
        label(ctx, 540, 300, 'НЕМЕЮТ ПОСТОЯННО?', RED, T('немеют') - 0.1, t, 64)
    else:
        q = back_out((t - tv)/0.4); person(ctx, lerp(1300, 800, q), 1400, 0.95, DOC, dict(la=(50, 80), ra=(12, 8), look=(-0.8, 0.3), smile=0.5))
        setc(ctx, RED); ctx.rectangle(505, 480, 70, 210); ctx.fill(); ctx.rectangle(435, 550, 210, 70); ctx.fill(); label(ctx, 540, 300, 'К ВРАЧУ!', RED, tv, t, 80)

def s13(ctx, t):
    t0 = SC[12]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t); day_sky(ctx, t); hills(ctx); f = 5*math.sin(t*7)
    person(ctx, 290, 1400, 0.95, HERO, dict(look=(0.8, -0.3), smile=0.7, la=(50 + f, 100), ra=(12, 8))); person(ctx, 790, 1400, 0.95, HERO2, dict(look=(-0.8, -0.3), mouth=0.4, brow=0.4, ra=(50 - f, 100), la=(12, 8)))
    label(ctx, 290, 600, 'ЛЕВЫМ?', NAVY, T('каким') - 0.05, t, 56); label(ctx, 790, 600, 'ПРАВЫМ?', hexc('#2F7A4B'), T('каким') + 0.15, t, 56)
    label(ctx, 540, 300, 'КАКИМ ЧАЩЕ?', RED, t0 + 0.05, t, 74); label(ctx, 540, 450, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 52)

SC = [0.0] + [w - 0.07 for w in (T('хотя'), T('у'), T('почти'), T('а'), T('бьёшься'), T('он', 2), T('и', 4), T('ударил'), T('потому'), T('обычно'), T('но'), T('а', 2))]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))]
