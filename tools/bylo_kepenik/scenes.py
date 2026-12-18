# ---------- «Капитан из Кёпеника»: Вильгельм Фойгт, Германия, 16 октября 1906 ----------
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
PBLUE = hexc('#27406E'); PBLUE2 = hexc('#1C2F54'); PRED = hexc('#C23B2E'); BRASS = hexc('#E2B23C')
BRICK = hexc('#B4553F'); BRICK2 = hexc('#8F3F2F'); SAND = hexc('#EBDDBD'); GREY = hexc('#8F8A84'); SLATE = hexc('#4E5C6E')
VCIV = dict(top=hexc('#7A6A52'), pants=hexc('#4A4038'), shoes=hexc('#2A1E16'), buttons=hexc('#4A4038'), hair=GREY, brow=hexc('#6A6560'))
VCAP = dict(top=PBLUE, pants=hexc('#3A3D48'), shoes=hexc('#111111'), buttons=BRASS, collar=PRED, belt=hexc('#D8D2C4'), hair=GREY, brow=hexc('#6A6560'))
SOLD = dict(top=PBLUE, pants=hexc('#5A5F6C'), shoes=hexc('#111111'), buttons=BRASS, collar=PRED, belt=hexc('#15151A'))
SOLD2 = dict(SOLD, hair=hexc('#7A4A2A'), brow=hexc('#5A3420')); SOLD3 = dict(SOLD, skin=SKIN2)
MAYOR = dict(top=hexc('#2B2D3A'), pants=hexc('#4A4A55'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=hexc('#C9C0AC'), hair=hexc('#5A3A26'), brow=hexc('#5A3A26'), beardc=hexc('#5A3A26'))
CASHR = dict(top=hexc('#4F6E5A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), buttons=GOLD, skin=SKIN2)
GEND = dict(top=hexc('#2F6B4F'), pants=hexc('#3A3D48'), shoes=hexc('#111111'), buttons=BRASS, collar=hexc('#D8D2C4'), belt=hexc('#15151A'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
KAIS = dict(top=hexc('#F1ECE0'), pants=hexc('#3A3D48'), shoes=hexc('#111111'), buttons=BRASS, collar=PRED, belt=BRASS, hair=hexc('#4A3020'), brow=hexc('#4A3020'))
WARD = dict(top=hexc('#3A3D48'), pants=hexc('#2A2D38'), shoes=hexc('#111111'), buttons=BRASS, collar=hexc('#6A6E7A'), hair=hexc('#1E1B1A'), brow=hexc('#1E1B1A'), beardc=hexc('#1E1B1A'))
CIV1 = dict(top=hexc('#8E5A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), buttons=GOLD)
CIV2 = dict(top=hexc('#5E7A4A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), buttons=GOLD, skin=SKIN2, hair=hexc('#7A4A2A'))
FRAU = dict(kind='dress', top=hexc('#8E3B5A'), skirt=hexc('#6A2F48'), lady=True, hair=hexc('#A06A3A'), brow=hexc('#6A4020'), shoes=hexc('#2A1E16'))

def hand(side, ang, x, y, s, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130; hy = -260 - 260 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + hy*s

def pickel(ctx, x, y, s):  # spiked helmet
    hy = y - 680*s
    setc(ctx, hexc('#1B1B20')); ctx.new_path(); ctx.arc(x, hy - 62*s, 138*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, x - 158*s, hy - 78*s, 316*s, 26*s, 12*s); ctx.fill()
    setc(ctx, BRASS); rrect(ctx, x - 158*s, hy - 60*s, 316*s, 9*s, 4*s); ctx.fill()
    circle(ctx, x, hy - 196*s, 24*s); ctx.fill()
    ctx.move_to(x - 16*s, hy - 205*s); ctx.line_to(x, hy - 300*s); ctx.line_to(x + 16*s, hy - 205*s); ctx.close_path(); ctx.fill()
    ctx.move_to(x, hy - 168*s); ctx.line_to(x + 48*s, hy - 136*s); ctx.line_to(x + 22*s, hy - 88*s); ctx.line_to(x - 22*s, hy - 88*s); ctx.line_to(x - 48*s, hy - 136*s); ctx.close_path(); ctx.fill()

def officap(ctx, x, y, s, col=PBLUE2, band=PRED):  # officer's peaked cap
    hy = y - 680*s
    setc(ctx, col); ellipse(ctx, x, hy - 148*s, 168*s, 50*s); ctx.fill()
    setc(ctx, band); rrect(ctx, x - 128*s, hy - 136*s, 256*s, 56*s, 12*s); ctx.fill()
    setc(ctx, hexc('#111111')); ctx.new_path(); ctx.move_to(x - 130*s, hy - 84*s); ctx.curve_to(x - 90*s, hy - 48*s, x + 90*s, hy - 48*s, x + 130*s, hy - 84*s); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, hy - 110*s, 17*s); ctx.fill(); setc(ctx, hexc('#111111')); circle(ctx, x, hy - 110*s, 9*s); ctx.fill()

def flatcap(ctx, x, y, s, col=hexc('#5A4A3A')):
    hy = y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 70*s, 138*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ellipse(ctx, x, hy - 72*s, 152*s, 22*s); ctx.fill()

def bowler(ctx, x, y, s, col=hexc('#2A2622')):
    hy = y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 80*s, 124*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ellipse(ctx, x, hy - 80*s, 170*s, 24*s); ctx.fill()

def mous(ctx, x, y, s, col=GREY, up=0.0):  # big moustache; up>0 = kaiser's turned-up tips
    hy = y - 680*s + 52*s
    setc(ctx, col)
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(x, hy - 12*s); ctx.curve_to(x + d*30*s, hy - 20*s, x + d*60*s, hy - 5*s, x + d*88*s, hy + (14 - 62*up)*s)
        ctx.curve_to(x + d*66*s, hy + (26 - 10*up)*s, x + d*26*s, hy + 24*s, x, hy + 10*s); ctx.close_path(); ctx.fill()

def voigt(ctx, x, y, s, pose, cap=True, civ=False):
    d = dict(pose); person(ctx, x, y, s, VCIV if civ else VCAP, d); mous(ctx, x, y, s)
    if civ: flatcap(ctx, x, y, s)
    elif cap: officap(ctx, x, y, s)

def rifle(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6E4428')); rrect(ctx, -14, -190, 28, 400, 8); ctx.fill()
    ctx.move_to(-16, 120); ctx.line_to(16, 120); ctx.line_to(34, 300); ctx.line_to(-18, 300); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#55555E')); ctx.rectangle(-7, -330, 14, 200); ctx.fill()
    setc(ctx, hexc('#C8CCD2')); ctx.move_to(-5, -330); ctx.line_to(0, -450); ctx.line_to(6, -330); ctx.close_path(); ctx.fill()
    ctx.restore()

SOLDS = [SOLD, SOLD2, SOLD3]
def soldier(ctx, x, y, s, i, pose=None, gun=True):
    d = dict(la=(14, 8), ra=(28, 30), look=(0, 0)); d.update(pose or {})
    fl = d.get('flip', 1)
    person(ctx, x, y, s, SOLDS[i % 3], d); pickel(ctx, x, y, s)
    if i % 3 == 1: mous(ctx, x, y, s*0.8 if False else s, hexc('#5A3420'))
    if gun:
        hx, hy = hand(1, d['ra'], x, y, s, fl); rifle(ctx, hx, hy - 30*s, s, 0.06*fl)
        setc(ctx, SOLDS[i % 3].get('skin', SKIN)); circle(ctx, hx, hy, 30*s); ctx.fill()

def mbag(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C7A86A')); ellipse(ctx, 0, 0, 110, 100); ctx.fill()
    ctx.move_to(-40, -90); ctx.line_to(40, -90); ctx.line_to(60, -150); ctx.line_to(-60, -150); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-48, -100, 96, 16); ctx.fill()
    ctext(ctx, 0, 34, 'М', 100, hexc('#5A3420')); ctx.restore()

def qmark(ctx, x, y, size, t, t_in, col=YELLOW):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctext(ctx, 0, 0, '?', size, col); ctx.restore()

def clouds(ctx, t):
    setc(ctx, (1, 1, 1, 0.7))
    for (cx, cy, r) in ((130, 330, 55), (200, 310, 75), (280, 340, 50), (850, 480, 50), (920, 460, 68)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()

def rathaus(ctx, x, base, s, sign=True):
    """red-brick neo-gothic town hall with a tall clock tower"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, BRICK); ctx.rectangle(-430, -520, 860, 520); ctx.fill()
    setc(ctx, SLATE); ctx.move_to(-450, -520); ctx.line_to(-390, -640); ctx.line_to(390, -640); ctx.line_to(450, -520); ctx.close_path(); ctx.fill()
    for gx in (-300, 300):  # stepped gables
        setc(ctx, BRICK)
        for k in range(4): ctx.rectangle(gx - 110 + k*26, -560 - k*50, 220 - k*52, 60); ctx.fill()
        setc(ctx, SAND); rrect(ctx, gx - 20, -630, 40, 70, 18); ctx.fill()
    setc(ctx, BRICK2); ctx.rectangle(-100, -900, 200, 900); ctx.fill()       # tower
    setc(ctx, BRICK); ctx.rectangle(-84, -890, 168, 890); ctx.fill()
    setc(ctx, SLATE); ctx.move_to(-120, -900); ctx.line_to(0, -1130); ctx.line_to(120, -900); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-4, -1180, 8, 60); ctx.fill()
    setc(ctx, SAND); circle(ctx, 0, -800, 58); ctx.fill()
    setc(ctx, INK); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(0, -800); ctx.line_to(0, -838); ctx.move_to(0, -800); ctx.line_to(26, -786); ctx.stroke()
    for wx in (-370, -270, -190, 190, 270, 370):
        for wy in (-460, -260):
            setc(ctx, SAND); rrect(ctx, wx - 34, wy - 8, 68, 136, 32); ctx.fill()
            setc(ctx, hexc('#4A5568')); rrect(ctx, wx - 24, wy + 2, 48, 116, 24); ctx.fill()
    setc(ctx, SAND); rrect(ctx, -30, -680, 60, 120, 28); ctx.fill()
    ctx.new_path(); ctx.move_to(-84, 0); ctx.line_to(-84, -190); ctx.arc(0, -190, 84, math.pi, 2*math.pi); ctx.line_to(84, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.new_path(); ctx.move_to(-64, 0); ctx.line_to(-64, -185); ctx.arc(0, -185, 64, math.pi, 2*math.pi); ctx.line_to(64, 0); ctx.close_path(); ctx.fill()
    if sign:
        setc(ctx, SAND); rrect(ctx, -150, -540, 300, 76, 10); ctx.fill(); ctext(ctx, 0, -482, 'РАТУША', 56, INK)
    ctx.restore()

def bhouse(ctx, x, base, w, h, col):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, SLATE); ctx.move_to(x - 12, base - h); ctx.line_to(x + 36, base - h - 90); ctx.line_to(x + w - 36, base - h - 90); ctx.line_to(x + w + 12, base - h); ctx.close_path(); ctx.fill()
    setc(ctx, (0, 0, 0, 0.12)); ctx.rectangle(x, base - h, w, 16); ctx.fill(); ctx.rectangle(x, base - 230, w, 12); ctx.fill()
    n = max(2, int(w//105))
    for i in range(n):
        wx = x + (i + 0.5)*w/n
        for r in range(int((h - 260)//150)):
            setc(ctx, hexc('#F7F0E0')); rrect(ctx, wx - 33, base - h + 50 + r*150, 66, 104, 6); ctx.fill()
            setc(ctx, hexc('#F2D27A') if (i + r*2) % 4 == 0 else hexc('#4A5568')); ctx.rectangle(wx - 25, base - h + 58 + r*150, 50, 88); ctx.fill()
        setc(ctx, hexc('#4A3A30')); rrect(ctx, wx - 36, base - 180, 72, 180, 8); ctx.fill()

def berlin(ctx, t, top=hexc('#8FB8CE'), bot=hexc('#F4E2BE')):
    sky(ctx, top, bot); clouds(ctx, t)
    bhouse(ctx, -250, 1300, 470, 700, hexc('#D9B98A')); bhouse(ctx, 225, 1300, 330, 580, hexc('#C98F6E'))
    bhouse(ctx, 560, 1300, 300, 660, hexc('#DCCBA6')); bhouse(ctx, 865, 1300, 480, 760, hexc('#A9B59A'))
    cobbles(ctx, 1300, hexc('#A9A196'), hexc('#97907F'))

def square(ctx, t, s=1.0):
    sky(ctx, hexc('#8FB8CE'), hexc('#F4E2BE')); clouds(ctx, t)
    bhouse(ctx, -320, 1300, 380, 420, hexc('#D9B98A')); bhouse(ctx, 1020, 1300, 380, 440, hexc('#DCCBA6'))
    rathaus(ctx, 540, 1300, s); cobbles(ctx, 1300, hexc('#A9A196'), hexc('#97907F'))

def office(ctx, wall=hexc('#6B7F6A'), wall2=hexc('#617460')):
    setc(ctx, wall); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, wall2)
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#6E4A2E')); ctx.rectangle(-800, 1010, 2700, 290); ctx.fill()
    setc(ctx, hexc('#5A3A22'))
    for i in range(-6, 16): rrect(ctx, i*180 + 14, 1045, 150, 220, 8); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1200); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # hook: a cobbler robbed a town hall 0-2.7
    cam(ctx, lerp(1.0, 1.08, smooth(t/2.7)), 540, 1000, t, 1)
    square(ctx, t)
    x = lerp(540, 600, smooth(t/2.7))
    voigt(ctx, x, 1430, 0.55, dict(look=(math.sin(t*4), 0), la=(25, 20), ra=(60, 50), smile=0.6, brow=0.4), civ=True)
    if t > 1.75:
        hx, hy = hand(1, (60, 50), x, 1430, 0.55); k = back_out((t - 1.75)/0.3); mbag(ctx, hx + 10, hy + 40, 0.62*k)
    big_card(ctx, 540, 200, 'САПОЖНИК', 1.3, t, bg=YELLOW, size=84, rot=-0.02)

def s1b(ctx, t):  # with real soldiers helping 2.7-5.65
    cam(ctx, lerp(1.0, 1.09, smooth((t - 2.7)/2.9)), 540, 1000, t, 1)
    square(ctx, t)
    for i, x in enumerate((130, 335, 745, 950)):
        k = smooth((t - 2.75 - i*0.1)/0.3)
        soldier(ctx, x, 1420 + (1 - k)*700, 0.4, i, dict(look=(1 if x < 540 else -1, 0), flip=1 if x < 540 else -1))
    voigt(ctx, 540, 1450, 0.5, dict(look=(0, -0.1), smile=0.8, la=(25, 15), ra=(25, 15), brow=0.6), civ=True)
    big_card(ctx, 540, 200, 'НАСТОЯЩИЕ СОЛДАТЫ', 3.4, t, bg=PRED, fg=WHITE, size=62, rot=0.02)
    qmark(ctx, 190, 720, 220, t, 4.35); qmark(ctx, 890, 720, 220, t, 4.5)

def s2(ctx, t):  # Germany 1906 5.65-7.95
    u = (t - 5.65)/2.3
    cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 1000, t, 1)
    berlin(ctx, t)
    # flag
    setc(ctx, hexc('#5A3420')); ctx.rectangle(176, 480, 12, 300); ctx.fill()
    for k, c in enumerate((hexc('#1B1B20'), hexc('#F4F0E6'), PRED)):
        ctx.new_path(); w = math.sin(t*5)*8; setc(ctx, c)
        ctx.move_to(188, 490 + k*42); ctx.curve_to(250, 480 + k*42 + w, 300, 505 + k*42 - w, 370, 490 + k*42); ctx.line_to(370, 534 + k*42); ctx.curve_to(300, 549 + k*42 - w, 250, 524 + k*42 + w, 188, 534 + k*42); ctx.close_path(); ctx.fill()
    x = lerp(60, 330, u); person(ctx, x, 1400, 0.4, FRAU, dict(run=t*7, look=(1, 0), smile=0.4))
    x = lerp(1060, 780, u); person(ctx, x, 1430, 0.42, CIV1, dict(run=t*7, look=(-1, 0), flip=-1)); bowler(ctx, x, 1430, 0.42)
    big_card(ctx, 540, 230, 'ГЕРМАНИЯ, 1906', 5.75, t, size=76, rot=-0.02)

def s3(ctx, t):  # the ex-convict buys a worn captain's uniform 7.95-11.4
    cam(ctx, lerp(1.0, 1.07, smooth((t - 7.95)/3.4)), 540, 1000, t, 1)
    office(ctx, hexc('#8A6A4E'), hexc('#7E5F45'))
    # shelves with second-hand junk
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(-60, 760, 420, 22); ctx.fill(); ctx.rectangle(740, 620, 420, 22); ctx.fill()
    for i, c in enumerate((RED, hexc('#4F6E5A'), hexc('#2F4A6B'))):
        setc(ctx, c); rrect(ctx, 20 + i*105, 690, 80, 70, 12); ctx.fill()
    for i, c in enumerate((hexc('#D9A93A'), hexc('#8E3B5A'), hexc('#5A5E78'))):
        setc(ctx, c); rrect(ctx, 780 + i*105, 540, 76, 80, 10); ctx.fill()
    dressed = t >= 10.4
    if not dressed:
        # tailor's dummy wearing the uniform
        mx, my, s = 790, 1420, 0.55
        setc(ctx, hexc('#4A2E20')); ctx.rectangle(mx - 9, my - 330*s, 18, 330*s); ctx.fill(); rrect(ctx, mx - 80, my - 18, 160, 20, 8); ctx.fill()
        setc(ctx, PBLUE); rrect(ctx, mx - 120*s, my - 560*s, 240*s, 330*s, 50*s); ctx.fill()
        setc(ctx, PBLUE2)
        for d in (-1, 1): ctx.save(); ctx.translate(mx + d*118*s, my - 520*s); ctx.rotate(-d*0.12); rrect(ctx, -32*s, 0, 64*s, 270*s, 26*s); ctx.fill(); ctx.restore()
        setc(ctx, PRED); ellipse(ctx, mx, my - 550*s, 100*s, 30*s); ctx.fill()
        setc(ctx, BRASS)
        for k in range(5): circle(ctx, mx, my - (500 - k*52)*s, 10*s); ctx.fill()
        setc(ctx, hexc('#6E4428')); rrect(ctx, mx + 30*s, my - 350*s, 62*s, 56*s, 6); ctx.fill()  # patch
        setc(ctx, hexc('#4A2E20')); rrect(ctx, mx - 12*s, my - 620*s, 24*s, 60*s, 6); ctx.fill(); circle(ctx, mx, my - 640*s, 34*s); ctx.fill()
        officap(ctx, mx, my + 35*s, s)
        u = smooth((t - 9.4)/0.4)
        voigt(ctx, 350, 1420, 0.55, dict(look=(1, 0), la=(20, 10), ra=(lerp(20, 75, u), lerp(10, 20, u)), smile=0.6 if t > 9.5 else 0, brow=0.4), civ=True)
        if u > 0.5:
            hx, hy = hand(1, (75, 20), 350, 1420, 0.55)
            for k in range(3): setc(ctx, BRASS); circle(ctx, hx - 14 + k*16, hy - 14 - (k % 2)*12, 13); ctx.fill()
    else:
        k = back_out((t - 10.4)/0.35); ctx.save(); ctx.translate(540, 1430); ctx.scale(k, k); ctx.translate(-540, -1430)
        voigt(ctx, 540, 1430, 0.62, dict(look=(0, -0.2), la=(45, -80), ra=(45, -80), smile=0.7, brow=-0.4)); ctx.restore()
    tag_card(ctx, 90, 200, 900, 'БЫВШИЙ ЗАКЛЮЧЁННЫЙ', 'ВИЛЬГЕЛЬМ ФОЙГТ', SLATE, 8.05, t, icon='Ф')
    if dressed: big_card(ctx, 540, 500, '«КАПИТАН»', 10.75, t, bg=PBLUE, fg=WHITE, size=72, rot=-0.03)

def s4(ctx, t):  # orders the first soldiers to follow him 11.4-14.75
    cam(ctx, lerp(1.0, 1.06, smooth((t - 11.4)/3.3)) + 0.03*bump(t, 13.32), 540, 1000, t, 1 + 8*bump(t, 13.32))
    berlin(ctx, t)
    march = t > 14.05; m = max(0, t - 14.05)
    if march:
        for i, x in enumerate((90, 290, 490)):
            soldier(ctx, x + m*130, 1410, 0.4, i, dict(run=t*10 + i*0.4, look=(1, 0)))
        voigt(ctx, 780 + m*130, 1440, 0.5, dict(run=t*10, look=(1, 0), la=(30*math.sin(t*10), 10), ra=(30*math.sin(t*10 + 3), 10), smile=0.6))
    else:
        surprised = 12.9 < t
        for i, x in enumerate((560, 745, 930)):
            soldier(ctx, x, 1410, 0.4, i, dict(look=(-1, 0), flip=-1, brow=0.8 if surprised else 0, mouth=0.5 if 12.6 < t < 13.3 else 0.05))
        vx = lerp(-150, 260, smooth((t - 11.45)/1.0)); u = smooth((t - 13.15)/0.18)
        voigt(ctx, vx, 1440, 0.55, dict(run=t*9 if t < 12.4 else 0, look=(1, 0), la=(20, 10), ra=(lerp(20, 150, u), lerp(10, 20, u)), mouth=mtalk(t, 12.4, 13.95, 16) + (0.3 if t > 13.3 else 0), brow=-0.5))
    if not march: big_card(ctx, 540, 260, '«ЗА МНОЙ!»', 13.3, t, bg=YELLOW, size=100, rot=-0.03)
    else: big_card(ctx, 540, 260, 'И ОНИ ИДУТ!', 14.05, t, bg=GREEN, fg=WHITE, size=82, rot=0.02)

def s5(ctx, t):  # by train to Koepenick 14.75-16.85
    u = (t - 14.75)/2.1
    cam(ctx, lerp(1.0, 1.05, smooth(u)), 540, 1000, t, 3)
    sky(ctx, hexc('#8FB8CE'), hexc('#F4E2BE')); clouds(ctx, t)
    setc(ctx, hexc('#8FA86A')); ctx.move_to(-800, 900); ctx.curve_to(0, 820, 600, 900, 1900, 830); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    for k in range(-1, 7):
        tx = k*280 - (t*500) % 280; setc(ctx, hexc('#6F8F5A')); circle(ctx, tx, 820, 70); ctx.fill(); setc(ctx, hexc('#5A3420')); ctx.rectangle(tx - 9, 870, 18, 70); ctx.fill()
    # track
    setc(ctx, hexc('#8A8072')); ctx.rectangle(-800, 1330, 2700, 60); ctx.fill()
    setc(ctx, hexc('#5A3420'))
    for k in range(-2, 16): ctx.rectangle(k*110 - (t*900) % 110, 1330, 60, 26); ctx.fill()
    setc(ctx, hexc('#55555E')); ctx.rectangle(-800, 1318, 2700, 14); ctx.fill()
    b = math.sin(t*16)*4
    # carriage
    setc(ctx, hexc('#2F5A45')); rrect(ctx, -60, 800 + b, 760, 440, 18); ctx.fill()
    setc(ctx, hexc('#24302A')); rrect(ctx, -80, 770 + b, 800, 44, 18); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-60, 1120 + b, 760, 10); ctx.fill()
    for i, wx in enumerate((20, 240, 460)):
        ctx.save(); rrect(ctx, wx, 860 + b, 190, 230, 16); ctx.clip(); setc(ctx, hexc('#F2E2B0')); ctx.paint()
        if i == 2: voigt(ctx, wx + 95, 1260 + b, 0.36, dict(look=(1, 0), smile=0.7))
        else: soldier(ctx, wx + 95, 1270 + b, 0.36, i, dict(look=(1, 0), smile=0.4), gun=False)
        ctx.restore()
        setc(ctx, GOLD); ctx.set_line_width(8); rrect(ctx, wx, 860 + b, 190, 230, 16); ctx.stroke()
    # locomotive
    setc(ctx, hexc('#1E2026')); rrect(ctx, 790, 960 + b, 420, 230, 60); ctx.fill(); ctx.rectangle(740, 840 + b, 150, 400); ctx.fill()
    ctx.rectangle(690, 1190 + b, 520, 60); ctx.fill(); ctx.rectangle(980, 850 + b, 60, 130); ctx.fill()
    setc(ctx, PRED); ctx.rectangle(690, 1236 + b, 520, 14); ctx.fill()
    setc(ctx, hexc('#F2E2B0')); rrect(ctx, 765, 870 + b, 90, 90, 8); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(972, 840 + b, 76, 16); ctx.fill()
    for wx, r in ((60, 46), (190, 46), (450, 46), (590, 46), (800, 66), (950, 66), (1090, 50)): wheel(ctx, wx, 1318 - r, r - 8, t*14)
    for k in range(5):
        a = (t*1.6 + k*0.2) % 1.0; setc(ctx, (1, 1, 1, 0.75*(1 - a))); circle(ctx, 1010 - a*520, 820 - a*170, 30 + a*75); ctx.fill()
    big_card(ctx, 540, 250, 'КЁПЕНИК →', 16.3, t, bg=WHITE, size=84, rot=0.02)

def s6(ctx, t):  # occupies the town hall and arrests the mayor 16.85-19.4
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.85)/2.5)), 540, 1000, t, 1 + 8*bump(t, 18.1))
    if t < 17.95:
        square(ctx, t)
        for i, x in enumerate((110, 290, 790, 970)):
            soldier(ctx, x, 1410, 0.38, i, dict(look=(0, 0), flip=1 if x < 540 else -1))
        voigt(ctx, 540, 1440, 0.48, dict(look=(0, 0), la=(45, -80), ra=(150, 20), mouth=mtalk(t, 16.9, 17.9), brow=-0.4))
        big_card(ctx, 540, 180, 'РАТУША ЗАНЯТА', 17.0, t, bg=PBLUE, fg=WHITE, size=70, rot=-0.02)
    else:
        office(ctx)
        setc(ctx, GOLD); rrect(ctx, 400, 470, 280, 330, 10); ctx.fill(); setc(ctx, hexc('#9FC6DC')); ctx.rectangle(420, 490, 240, 290); ctx.fill()
        ctx.save(); ctx.rectangle(420, 490, 240, 290); ctx.clip(); rathaus(ctx, 540, 780, 0.22, sign=False); ctx.restore()
        soldier(ctx, 545, 1390, 0.42, 1, dict(look=(1, 0)), gun=False); soldier(ctx, 960, 1390, 0.42, 0, dict(look=(-1, 0), flip=-1))
        person(ctx, 760, 1430, 0.5, MAYOR, dict(look=(-1, 0), beard=40, mouth=0.8, brow=1.0, la=(150, 15), ra=(150, 15), sweat=True))
        voigt(ctx, 200, 1440, 0.55, dict(look=(1, 0), la=(45, -80), ra=(72, 5), mouth=mtalk(t, 18.0, 19.3), brow=-0.6))
        big_card(ctx, 540, 230, 'БУРГОМИСТР АРЕСТОВАН', 18.1, t, bg=PRED, fg=WHITE, size=56, rot=0.02)

def s7(ctx, t):  # and the police? keeping order! 19.4-21.1
    cam(ctx, lerp(1.0, 1.06, smooth((t - 19.4)/1.7)), 540, 1000, t, 1)
    square(ctx, t)
    for i, (x, o) in enumerate(((60, CIV1), (215, FRAU), (850, CIV2), (1000, CIV1))):
        person(ctx, x, 1390, 0.36, o, dict(look=(1 if x < 540 else -1, -0.2), mouth=0.4, brow=0.7))
        if o is not FRAU: (bowler if i % 2 == 0 else flatcap)(ctx, x, 1390, 0.36)
    u = smooth((t - 20.1)/0.25)
    ra = (lerp(20, 138, u), lerp(10, 100, u)); la = (lerp(20, 88, u), 4)
    person(ctx, 555, 1440, 0.56, GEND, dict(look=(0, 0), la=la, ra=ra, smile=0.7 if t > 20.1 else 0, brow=0.3, mouth=0.1)); pickel(ctx, 555, 1440, 0.56); mous(ctx, 555, 1440, 0.56, hexc('#5A3420'))
    if t < 20.1: big_card(ctx, 540, 210, 'А ПОЛИЦИЯ?', 19.45, t, bg=WHITE, size=80, rot=-0.02)
    else: big_card(ctx, 540, 210, 'ПОРЯДОК!', 20.15, t, bg=GREEN, fg=WHITE, size=90, rot=0.02)

def receipt(ctx, x, y, s, rot, sig=0.0, title=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -292, -352, 600, 740, 12); ctx.fill()
    setc(ctx, hexc('#FBF6E8')); rrect(ctx, -300, -360, 600, 740, 12); ctx.fill()
    ctext(ctx, 0, -255, 'РАСПИСКА', 84, PRED)
    setc(ctx, INK); ctx.rectangle(-240, -220, 480, 6); ctx.fill()
    ctext(ctx, 0, -120, 'ДЕНЬГИ', 66, INK); ctext(ctx, 0, -40, 'ПОЛУЧИЛ', 66, INK)
    setc(ctx, hexc('#BDB6A4'))
    for k in range(2): ctx.rectangle(-240, 20 + k*50, 480, 12); ctx.fill()
    setc(ctx, INK); ctx.rectangle(-240, 290, 480, 5); ctx.fill()
    if sig > 0:
        setc(ctx, hexc('#27406E')); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        n = int(90*clamp(sig)) + 1; ctx.new_path()
        for i in range(n):
            a = i/90; px = -200 + a*400; py = 235 + math.sin(a*26)*lerp(62, 16, a)
            px += math.cos(a*26)*18
            (ctx.move_to if i == 0 else ctx.line_to)(px, py)
        ctx.stroke()
    ctx.restore()

def s8(ctx, t):  # takes the whole cash box and leaves a receipt 21.1-23.65
    cam(ctx, lerp(1.0, 1.07, smooth((t - 21.1)/2.5)), 540, 1000, t, 1)
    office(ctx, hexc('#7A6A86'), hexc('#6E5F7A'))
    # open safe
    setc(ctx, hexc('#3A3D48')); rrect(ctx, 400, 640, 290, 370, 18); ctx.fill()
    setc(ctx, hexc('#15151A')); rrect(ctx, 428, 668, 234, 314, 10); ctx.fill()
    setc(ctx, hexc('#55586A')); ctx.move_to(690, 650); ctx.line_to(790, 620); ctx.line_to(790, 1030); ctx.line_to(690, 1000); ctx.close_path(); ctx.fill()
    setc(ctx, BRASS); circle(ctx, 745, 825, 24); ctx.fill()
    n = 3 - int(clamp((t - 21.3)/0.8)*3)
    for k in range(n): setc(ctx, hexc('#7FB07A')); rrect(ctx, 450 + (k % 2)*104, 930 - (k//2)*60, 92, 46, 6); ctx.fill()
    person(ctx, 860, 1420, 0.5, CASHR, dict(look=(-1, 0), brow=1.0, mouth=0.5, sweat=True, la=(25, 10), ra=(25, 10)))
    give = smooth((t - 22.5)/0.4)
    pr = (lerp(25, 92, give), lerp(10, 4, give)); pl = (55, 30)
    voigt(ctx, 320, 1440, 0.56, dict(look=(1, 0), la=pl, ra=pr, smile=0.7, brow=-0.2))
    hx, hy = hand(-1, pl, 320, 1440, 0.56); mbag(ctx, hx, hy + 50, 0.62)
    if give > 0.02:
        hx, hy = hand(1, pr, 320, 1440, 0.56); receipt(ctx, hx + 45, hy - 40, 0.22*give, 0.08, 1)
    big_card(ctx, 540, 220, 'ВСЯ КАССА', 21.95, t, bg=YELLOW, size=80, rot=-0.02)
    big_card(ctx, 540, 420, '+ РАСПИСКА', 23.05, t, bg=WHITE, fg=PRED, size=66, rot=0.02)

def s9(ctx, t):  # signed with the name of his prison's warden 23.65-26.65
    cam(ctx, lerp(1.0, 1.08, smooth((t - 23.65)/3.0)), 540, 960, t, 1 + 10*bump(t, 25.45))
    setc(ctx, hexc('#6E4428')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3A22'))
    for i in range(-6, 16): ctx.rectangle(-800, i*160, 2700, 8); ctx.fill()
    if t < 25.4:
        sg = (t - 23.8)/1.1; receipt(ctx, 540, 900, 1.15, 0.02, sg)
        a = clamp(sg); px = 540 + (-200 + a*400)*1.15; py = 900 + (235 + math.sin(a*26)*lerp(62, 16, a))*1.15
        ctx.save(); ctx.translate(px, py); ctx.rotate(0.5); setc(ctx, INK); ctx.move_to(0, 0); ctx.line_to(-14, -46); ctx.line_to(14, -46); ctx.close_path(); ctx.fill()
        setc(ctx, PRED); rrect(ctx, -13, -250, 26, 208, 10); ctx.fill(); ctx.restore()
        qmark(ctx, 900, 420, 240, t, 24.6)
    else:
        rays(ctx, t, base=hexc('#4A2A30'), col=(0.96, 0.6, 0.24))
        # portrait behind bars
        setc(ctx, GOLD); rrect(ctx, 230, 480, 620, 830, 16); ctx.fill()
        ctx.save(); ctx.rectangle(262, 512, 556, 766); ctx.clip(); setc(ctx, hexc('#8C96A4')); ctx.paint()
        setc(ctx, hexc('#78828F'))
        for r in range(9):
            for i in range(-1, 6): rrect(ctx, 262 + i*130 + (r % 2)*65, 520 + r*90, 118, 78, 6); ctx.fill()
        setc(ctx, hexc('#BBD4E0')); rrect(ctx, 655, 560, 120, 130, 8); ctx.fill(); setc(ctx, hexc('#2A2D38'))
        for k in range(4): ctx.rectangle(668 + k*28, 560, 10, 130); ctx.fill()
        person(ctx, 520, 1500, 0.85, WARD, dict(look=(0, 0), brow=1.0 if t > 25.9 else -0.5, beard=60, mouth=0.6 if t > 25.9 else 0.05, la=(15, 5), ra=(15, 5))); officap(ctx, 520, 1500, 0.85, hexc('#2A2D38'), hexc('#6A6E7A'))
        ctx.restore()
        big_card(ctx, 540, 280, 'НАЧАЛЬНИК ТЮРЬМЫ', 25.5, t, bg=PRED, fg=WHITE, size=66, rot=-0.02)

def s10(ctx, t):  # soldiers keep standing for half an hour 26.65-28.75
    cam(ctx, lerp(1.0, 1.06, smooth((t - 26.65)/2.1)), 540, 1000, t, 1)
    square(ctx, t)
    for i, x in enumerate((130, 335, 745, 950)):
        soldier(ctx, x, 1420, 0.42, i, dict(look=(math.sin(t*3 + i), 0), flip=1 if x < 540 else -1, sweat=i in (0, 3)))
    # big clock
    k = back_out((t - 27.4)/0.35) if t > 27.4 else 0
    if k > 0:
        ctx.save(); ctx.translate(540, 560); ctx.scale(k, k)
        setc(ctx, GOLD); circle(ctx, 0, 0, 170); ctx.fill(); setc(ctx, WHITE); circle(ctx, 0, 0, 148); ctx.fill()
        a = smooth((t - 27.5)/1.0)*math.pi
        setc(ctx, hexc('#F4BE3C', 0.7)); ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, 140, -math.pi/2, -math.pi/2 + a); ctx.close_path(); ctx.fill()
        setc(ctx, INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for h in range(12): circle(ctx, math.sin(h*math.pi/6)*126, math.cos(h*math.pi/6)*126, 7); ctx.fill()
        ctx.set_line_width(14); ctx.move_to(0, 0); ctx.line_to(math.sin(a)*112, -math.cos(a)*112); ctx.stroke(); ctx.set_line_width(18); ctx.move_to(0, 0); ctx.line_to(-62, -30); ctx.stroke(); circle(ctx, 0, 0, 14); ctx.fill()
        ctx.restore()
    big_card(ctx, 540, 230, 'СТОЯТЬ ПОЛЧАСА!', 27.0, t, bg=YELLOW, size=68, rot=-0.02)

def s10b(ctx, t):  # changes clothes and vanishes 28.75-30.35
    cam(ctx, lerp(1.0, 1.05, smooth((t - 28.75)/1.6)), 540, 1000, t, 1)
    sky(ctx, hexc('#C9855E'), hexc('#F4D9A0'))
    bhouse(ctx, -300, 1300, 520, 620, hexc('#B98F6A')); bhouse(ctx, 800, 1300, 520, 560, hexc('#A9B59A'))
    cobbles(ctx, 1300, hexc('#A08F7E'), hexc('#8E7E6C'))
    # folding screen he changes behind
    out = t > 29.35
    vx = lerp(540, 1250, smooth((t - 29.55)/0.75))
    if not out:
        voigt(ctx, 540, 1400, 0.5, dict(look=(math.sin(t*9), 0), la=(150 + 15*math.sin(t*22), 20), ra=(150 - 15*math.sin(t*22), 20)))
    for i in range(3):
        setc(ctx, hexc('#7A3A3A') if i % 2 else hexc('#8E4A44')); ctx.rectangle(330 + i*140, 1060, 140, 370); ctx.fill()
        setc(ctx, GOLD); ctx.rectangle(330 + i*140, 1060, 140, 10); ctx.fill(); ctx.rectangle(330 + i*140, 1420, 140, 10); ctx.fill()
    if not out:
        for k in range(3):
            a = ((t - 28.8)*1.7 + k/3) % 1.0; setc(ctx, (PBLUE, PRED, hexc('#7A6A52'))[k]); ctx.save(); ctx.translate(540 + (k - 1)*210*a, 1000 - math.sin(a*math.pi)*260); ctx.rotate(a*5); rrect(ctx, -42, -30, 84, 60, 14); ctx.fill(); ctx.restore()
    else:
        setc(ctx, PBLUE); ctx.save(); ctx.translate(400, 1062); rrect(ctx, -60, -14, 120, 150, 16); ctx.fill(); ctx.restore()
        voigt(ctx, vx, 1450, 0.52, dict(run=t*14, look=(1, 0), la=(40, 20), ra=(20, 10), smile=0.8), civ=True)
        hx, hy = hand(-1, (40, 20), vx, 1450, 0.52); mbag(ctx, hx, hy + 45, 0.55)
    big_card(ctx, 540, 260, 'ИСЧЕЗ!', 29.75, t, bg=PRED, fg=WHITE, size=100, rot=0.03)

def s11(ctx, t):  # caught after ten days 30.35-31.95
    cam(ctx, lerp(1.0, 1.06, smooth((t - 30.35)/1.6)), 540, 1000, t, 1 + 8*bump(t, 31.45))
    berlin(ctx, t, hexc('#7C93A8'), hexc('#E0D2B4'))
    voigt(ctx, 540, 1440, 0.52, dict(look=(0, 0.2), la=(20, -30), ra=(20, -30), brow=0.9, mouth=0.2), civ=True)
    c = smooth((t - 31.3)/0.2)
    for d in (-1, 1):
        x = 540 + d*lerp(420, 265, c)
        person(ctx, x, 1430, 0.5, GEND, dict(look=(-d, 0), flip=-d, la=(20, 10), ra=(lerp(20, 80, c), 10), brow=-0.6)); pickel(ctx, x, 1430, 0.5); mous(ctx, x, 1430, 0.5, hexc('#5A3420'))
    big_card(ctx, 540, 230, '10 ДНЕЙ СПУСТЯ', 30.6, t, size=76, rot=-0.02)
    big_card(ctx, 540, 430, 'ПОЙМАЛИ!', 31.4, t, bg=PRED, fg=WHITE, size=76, rot=0.03)

def npaper(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -130, -95, 260, 190, 8); ctx.fill(); ctext(ctx, 0, -42, 'ГАЗЕТА', 48, INK)
    setc(ctx, hexc('#BDB6A4'))
    for k in range(4): ctx.rectangle(-110, -18 + k*26, 220, 10); ctx.fill()
    ctx.restore()

def s12(ctx, t):  # the whole country laughs 31.95-33.08
    cam(ctx, lerp(1.0, 1.06, smooth((t - 31.95)/1.1)), 540, 1000, t, 2)
    berlin(ctx, t)
    for i, (x, o) in enumerate(((110, CIV2), (330, FRAU), (760, CIV1), (970, FRAU), (545, CIV1))):
        b = abs(math.sin(t*13 + i*1.3))*22; y = (1380 if i < 4 else 1440) - b; s = 0.42 if i < 4 else 0.52
        person(ctx, x, y, s, o, dict(look=(0, -0.2), smile=1.6, brow=0.6, la=(70, 70) if i == 4 else (30, -60), ra=(70, 70) if i == 4 else (30, -60)))
        if o is CIV1: bowler(ctx, x, y, s)
        elif o is CIV2: flatcap(ctx, x, y, s)
        if i == 4: npaper(ctx, x, y - 235*s, 0.8, 0.03)
    for k, (x, y) in enumerate(((170, 640), (520, 480), (880, 620))): big_card(ctx, x, y, 'ХА-ХА!', 32.05 + k*0.14, t, bg=YELLOW, size=52, rot=(-0.1, 0.04, 0.1)[k])

def s12b(ctx, t):  # the Kaiser pardons him 33.08-34.17
    cam(ctx, lerp(1.0, 1.06, smooth((t - 33.08)/1.1)), 540, 1000, t, 1 + 8*bump(t, 33.66))
    office(ctx, hexc('#8E3B36'), hexc('#7E322E'))
    setc(ctx, GOLD); ctx.rectangle(-800, 1000, 2700, 14); ctx.fill()
    # throne
    setc(ctx, GOLD); rrect(ctx, 320, 760, 440, 640, 60); ctx.fill()
    for fx in (350, 730): circle(ctx, fx, 750, 30); ctx.fill()
    ctx.move_to(460, 770); ctx.line_to(440, 660); ctx.line_to(500, 715); ctx.line_to(540, 630); ctx.line_to(580, 715); ctx.line_to(640, 660); ctx.line_to(620, 770); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5E1F2A')); rrect(ctx, 356, 800, 368, 420, 40); ctx.fill()
    setc(ctx, hexc('#7A2A36')); rrect(ctx, 340, 1210, 400, 80, 24); ctx.fill()
    setc(ctx, GOLD)
    for fx in (290, 750): rrect(ctx, fx, 1120, 60, 250, 20); ctx.fill()
    ctx.rectangle(300, 1370, 480, 30); ctx.fill()
    person(ctx, 540, 1440, 0.58, KAIS, dict(look=(0, 0), la=(45, -80), ra=(148, 10), smile=1.0, brow=0.4)); mous(ctx, 540, 1440, 0.58, hexc('#4A3020'), up=1.0); pickel(ctx, 540, 1440, 0.58)
    # sash
    big_card(ctx, 540, 220, 'КАЙЗЕР', 33.15, t, bg=GOLD, size=70, rot=-0.02)
    big_card(ctx, 540, 410, 'ПОМИЛОВАН!', 33.62, t, bg=GREEN, fg=WHITE, size=82, rot=0.03)

def s13(ctx, t):  # ending 34.17-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 34.17)/2.8)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#8A5A2E'), col=(1.0, 0.85, 0.4))
    for i, x in enumerate((150, 930)): soldier(ctx, x, 1400, 0.4, i, dict(look=(1 if i == 0 else -1, 0), flip=1 if i == 0 else -1, smile=0.5))
    ra = (138, 100)
    voigt(ctx, 540, 1440, 0.6, dict(look=(0, -0.1), la=(50, 30), ra=ra, smile=1.0, brow=0.3))
    hx, hy = hand(-1, (50, 30), 540, 1440, 0.6); mbag(ctx, hx, hy + 50, 0.62)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 34.25, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 2.7, s1), (2.7, 5.65, s1b), (5.65, 7.95, s2), (7.95, 11.4, s3), (11.4, 14.75, s4), (14.75, 16.85, s5), (16.85, 19.4, s6),
          (19.4, 21.1, s7), (21.1, 23.65, s8), (23.65, 26.65, s9), (26.65, 28.75, s10), (28.75, 30.35, s10b), (30.35, 31.95, s11),
          (31.95, 33.08, s12), (33.08, 34.17, s12b), (34.17, DUR + 0.1, s13)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
