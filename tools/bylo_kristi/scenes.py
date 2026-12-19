# ---------- «Исчезновение Агаты Кристи»: Англия, 3–14 декабря 1926 ----------
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
GREY = hexc('#8F8A84'); SLATE = hexc('#4E5C6E'); BRASS = hexc('#E2B23C')
def hand(side, ang, x, y, s, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130; hy = -260 - 260 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + hy*s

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

def qmark(ctx, x, y, size, t, t_in, col=YELLOW):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctext(ctx, 0, 0, '?', size, col); ctx.restore()

def clouds(ctx, t):
    setc(ctx, (1, 1, 1, 0.7))
    for (cx, cy, r) in ((130, 330, 55), (200, 310, 75), (280, 340, 50), (850, 480, 50), (920, 460, 68)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()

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

BOB = dict(top=hexc('#26334F'), pants=hexc('#1E2A42'), shoes=hexc('#111111'), buttons=hexc('#C8CCD2'), collar=hexc('#1B2438'), belt=hexc('#15151A'))
AUB = hexc('#A8592E')
AG = dict(kind='dress', top=hexc('#2F7A62'), skirt=hexc('#28664F'), lady=True, hair=AUB, brow=hexc('#7A3C1E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'))
NEE = dict(kind='dress', top=hexc('#C74B5A'), skirt=hexc('#A83A4A'), lady=True, hair=hexc('#E2B860'), brow=hexc('#A88234'), shoes=hexc('#2A1E16'))
MED = dict(kind='dress', top=hexc('#6A4A8E'), skirt=hexc('#573A78'), lady=True, hair=hexc('#1E1B1A'), shoes=hexc('#2A1E16'), collar=GOLD)
ARCH = dict(top=hexc('#5A6478'), pants=hexc('#3A4050'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=hexc('#C9C0AC'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
DOYL = dict(top=hexc('#7A5A3E'), pants=hexc('#4A3A2E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=GREY, brow=hexc('#6A6560'))
REP1 = dict(top=hexc('#8E5A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'))
REP2 = dict(top=hexc('#B08A3E'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), skin=SKIN2, hair=hexc('#2A1E16'))
VOL = dict(top=hexc('#5E7A4A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), buttons=GOLD)
PORT = dict(top=hexc('#8E2F36'), pants=hexc('#2B2D3A'), shoes=hexc('#151515'), buttons=GOLD, collar=GOLD, hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))

def cloche(ctx, x, y, s, col=hexc('#8E3B5A'), band=hexc('#F4BE3C')):
    hy = y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 62*s, 146*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 172*s, hy - 44*s); ctx.curve_to(x - 130*s, hy - 92*s, x + 130*s, hy - 92*s, x + 172*s, hy - 44*s)
    ctx.curve_to(x + 110*s, hy - 66*s, x - 110*s, hy - 66*s, x - 172*s, hy - 44*s); ctx.close_path(); ctx.fill()
    setc(ctx, band); ctx.new_path(); ctx.move_to(x - 146*s, hy - 74*s); ctx.curve_to(x - 80*s, hy - 104*s, x + 80*s, hy - 104*s, x + 146*s, hy - 74*s)
    ctx.line_to(x + 142*s, hy - 102*s); ctx.curve_to(x + 80*s, hy - 132*s, x - 80*s, hy - 132*s, x - 142*s, hy - 102*s); ctx.close_path(); ctx.fill()
    circle(ctx, x + 96*s, hy - 112*s, 24*s); ctx.fill()

def agatha(ctx, x, y, s, pose, hat=True):
    person(ctx, x, y, s, AG, pose)
    setc(ctx, hexc('#FAF6EE'))
    for k in range(9):
        a = (k - 4)/4; circle(ctx, x + a*72*s, y - (505 - 45*(1 - a*a) + 0)*s + 12*s, 11*s); ctx.fill()
    if hat: cloche(ctx, x, y, s)

def bobhat(ctx, x, y, s):
    hy = y - 680*s
    setc(ctx, hexc('#1B2438')); ctx.new_path(); ctx.move_to(x - 132*s, hy - 66*s); ctx.curve_to(x - 130*s, hy - 260*s, x + 130*s, hy - 260*s, x + 132*s, hy - 66*s); ctx.close_path(); ctx.fill()
    rrect(ctx, x - 156*s, hy - 82*s, 312*s, 28*s, 13*s); ctx.fill()
    setc(ctx, hexc('#C8CCD2')); circle(ctx, x, hy - 134*s, 27*s); ctx.fill(); circle(ctx, x, hy - 214*s, 13*s); ctx.fill()

def bobby(ctx, x, y, s, pose, st=True):
    person(ctx, x, y, s, BOB, pose); bobhat(ctx, x, y, s)
    if st: mous(ctx, x, y, s*1.0, hexc('#5A3420'))

def fedora(ctx, x, y, s, col=hexc('#6E5A46')):
    hy = y - 680*s
    setc(ctx, col); ellipse(ctx, x, hy - 78*s, 178*s, 26*s); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 118*s, hy - 80*s); ctx.curve_to(x - 112*s, hy - 220*s, x - 40*s, hy - 215*s, x, hy - 190*s); ctx.curve_to(x + 40*s, hy - 215*s, x + 112*s, hy - 220*s, x + 118*s, hy - 80*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ctx.rectangle(x - 118*s, hy - 112*s, 236*s, 26*s); ctx.fill()

def lantern(ctx, x, y, s, glow=1.0):
    g = cairo.RadialGradient(x, y + 50*s, 5, x, y + 50*s, 230*s); g.add_color_stop_rgba(0, 1, .85, .4, .55*glow); g.add_color_stop_rgba(1, 1, .85, .4, 0)
    ctx.set_source(g); circle(ctx, x, y + 50*s, 230*s); ctx.fill()
    setc(ctx, hexc('#2A2A30')); ctx.set_line_width(6*s); ctx.new_path(); ctx.arc(x, y + 14*s, 22*s, math.pi, 2*math.pi); ctx.stroke()
    rrect(ctx, x - 30*s, y + 12*s, 60*s, 16*s, 4*s); ctx.fill(); rrect(ctx, x - 34*s, y + 82*s, 68*s, 16*s, 4*s); ctx.fill()
    setc(ctx, hexc('#FFE08A')); ctx.rectangle(x - 24*s, y + 28*s, 48*s, 54*s); ctx.fill()

def paper(ctx, x, y, s, l1, l2, rot=0.0, face=True, hc=RED):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -290, -370, 600, 760, 12); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -300, -380, 600, 760, 12); ctx.fill()
    ctext(ctx, 0, -290, 'ГАЗЕТА', 78, INK); setc(ctx, INK); ctx.rectangle(-260, -262, 520, 8); ctx.fill()
    ctext(ctx, 0, -170, l1, 84, hc)
    if l2: ctext(ctx, 0, -95, l2, 64, INK)
    setc(ctx, hexc('#C9D3CF')); ctx.rectangle(-260, -60, 270, 400); ctx.fill()
    if face:
        ctx.save(); ctx.rectangle(-260, -60, 270, 400); ctx.clip(); agatha(ctx, -125, 560, 0.62, dict(look=(0, 0), la=(12, 5), ra=(12, 5), smile=0.4)); ctx.restore()
    else: ctext(ctx, -125, 250, '?', 320, hc)
    setc(ctx, hexc('#BDB6A4'))
    for k in range(8): ctx.rectangle(40, -50 + k*50, 220, 18); ctx.fill()
    ctx.restore()

def typewriter(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#FBF6E8')); ctx.rectangle(-85, -290, 170, 180); ctx.fill()
    setc(ctx, hexc('#8F8A84'))
    for k in range(4): ctx.rectangle(-65, -268 + k*30, (130, 110, 125, 70)[k], 10); ctx.fill()
    setc(ctx, hexc('#3A3D48')); rrect(ctx, -150, -135, 300, 36, 16); ctx.fill()
    setc(ctx, hexc('#1E2026')); ctx.move_to(-120, -105); ctx.line_to(120, -105); ctx.line_to(165, 0); ctx.line_to(-165, 0); ctx.close_path(); ctx.fill()
    for r in range(3):
        for k in range(8):
            d = 5 if int(t*14) % 8 == k and r == int(t*5) % 3 else 0
            setc(ctx, hexc('#F1ECE0')); circle(ctx, -105 + k*30 - r*3 + (r*k*0.8), -78 + r*28 + d, 10); ctx.fill()
    ctx.restore()

def acar(ctx, x, y, s, lights=True, spin=0.0):
    """1920s Morris-like car, facing right; y = ground"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if lights:
        g = cairo.LinearGradient(330, 0, 900, 0); g.add_color_stop_rgba(0, 1, .9, .55, .75); g.add_color_stop_rgba(1, 1, .9, .55, 0)
        ctx.set_source(g); ctx.move_to(325, -175); ctx.line_to(900, -330); ctx.line_to(900, 40); ctx.line_to(325, -135); ctx.close_path(); ctx.fill()
    G = hexc('#7A8A94'); GD = hexc('#56646E')
    setc(ctx, hexc('#26282E')); rrect(ctx, -215, -400, 350, 34, 16); ctx.fill()               # roof
    for px in (-205, -50, 108): ctx.rectangle(px, -380, 14, 170); ctx.fill()
    setc(ctx, hexc('#26282E')); ctx.rectangle(-205, -380, 60, 160); ctx.fill()
    setc(ctx, hexc('#BBD8E4', 0.55)); ctx.rectangle(-36, -366, 144, 130); ctx.fill()
    setc(ctx, G); rrect(ctx, -240, -235, 370, 170, 34); ctx.fill()                             # body
    rrect(ctx, 90, -215, 220, 140, 26); ctx.fill()                                             # bonnet
    setc(ctx, GD); ctx.rectangle(112, -190, 10, 100); ctx.fill()
    for k in range(5): ctx.rectangle(150 + k*24, -180, 10, 70); ctx.fill()
    ctx.set_line_width(8); rrect(ctx, -36, -220, 130, 140, 14); ctx.stroke()
    setc(ctx, BRASS); rrect(ctx, 296, -222, 26, 146, 10); ctx.fill(); rrect(ctx, 62, -160, 24, 10, 4); ctx.fill()
    setc(ctx, hexc('#FFE9A0') if lights else hexc('#D8D2C4')); circle(ctx, 330, -155, 28); ctx.fill()
    setc(ctx, hexc('#1E2026')); rrect(ctx, -290, -84, 620, 26, 12); ctx.fill()
    for wx in (-170, 215):
        ctx.new_path(); ctx.arc(wx, -62, 98, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    for wx in (-170, 215):
        setc(ctx, hexc('#141417')); circle(ctx, wx, -70, 76); ctx.fill(); setc(ctx, hexc('#C9BFA6')); circle(ctx, wx, -70, 52); ctx.fill()
        wheel(ctx, wx, -70, 46, spin); 
    ctx.restore()

def coat(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    F = hexc('#8A5A36'); FD = hexc('#6E4428')
    for d in (-1, 1): ctx.save(); ctx.translate(d*78, -110); ctx.rotate(-d*0.28); setc(ctx, FD); rrect(ctx, -34, 0, 68, 210, 30); ctx.fill(); ctx.restore()
    setc(ctx, F); ctx.move_to(-85, -130); ctx.line_to(85, -130); ctx.line_to(125, 160); ctx.line_to(-125, 160); ctx.close_path(); ctx.fill()
    for k in range(-5, 6): circle(ctx, k*24, 160, 16); ctx.fill()
    setc(ctx, hexc('#C79A6A')); ellipse(ctx, 0, -128, 98, 40); ctx.fill(); setc(ctx, FD); ellipse(ctx, 0, -134, 46, 16); ctx.fill()
    ctx.rectangle(-5, -90, 10, 250); ctx.fill(); setc(ctx, GOLD)
    for k in range(3): circle(ctx, 22, -50 + k*60, 10); ctx.fill()
    ctx.restore()

def suitcase(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#4A2E20')); ctx.set_line_width(18); rrect(ctx, -50, -120, 100, 70, 22); ctx.stroke()
    setc(ctx, hexc('#B0703A')); rrect(ctx, -150, -90, 300, 200, 22); ctx.fill()
    setc(ctx, hexc('#7A4A26')); ctx.rectangle(-100, -90, 24, 200); ctx.fill(); ctx.rectangle(76, -90, 24, 200); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, -104, -20, 32, 28, 5); ctx.fill(); rrect(ctx, 72, -20, 32, 28, 5); ctx.fill()
    ctx.restore()

def glove(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F1ECE0')); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(25)
    for k, (a, l) in enumerate(((-0.28, 92), (-0.08, 106), (0.1, 100), (0.3, 80))):
        bx = -36 + k*24; ctx.move_to(bx, -30); ctx.line_to(bx + math.sin(a)*l, -30 - math.cos(a)*l); ctx.stroke()
    ctx.move_to(-38, 35); ctx.line_to(-88, -12); ctx.stroke()
    rrect(ctx, -50, -45, 100, 110, 30); ctx.fill(); ctx.rectangle(-40, 40, 80, 70); ctx.fill()
    setc(ctx, hexc('#D9A93A')); rrect(ctx, -50, 96, 100, 24, 10); ctx.fill()
    ctx.restore()

def snow(ctx, t, n=70, a=0.85):
    rng = np.random.RandomState(4)
    for k in range(n):
        x0, y0, r, v = rng.rand()*1200 - 60, rng.rand()*1500, 3 + rng.rand()*5, 60 + rng.rand()*90
        setc(ctx, (1, 1, 1, a)); circle(ctx, x0 + math.sin(t*1.3 + k)*18, (y0 + t*v) % 1500 - 60, r); ctx.fill()

def tree(ctx, x, y, s, col=hexc('#2E5A4A'), top=True):
    setc(ctx, hexc('#4A3426')); ctx.rectangle(x - 12*s, y - 60*s, 24*s, 60*s); ctx.fill(); setc(ctx, col)
    for k in range(3):
        w = (150 - k*35)*s; b = y - (50 + k*95)*s; ctx.move_to(x - w, b); ctx.line_to(x, b - 190*s); ctx.line_to(x + w, b); ctx.close_path(); ctx.fill()
    if not top: return
    setc(ctx, (1, 1, 1, 0.75)); ctx.move_to(x - 34*s, y - 350*s); ctx.line_to(x, y - 430*s); ctx.line_to(x + 34*s, y - 350*s); ctx.line_to(x + 10*s, y - 366*s); ctx.line_to(x - 12*s, y - 346*s); ctx.close_path(); ctx.fill()

def nightfield(ctx, t, road=True):
    sky(ctx, hexc('#2E4470'), hexc('#8FA6C4'))
    setc(ctx, hexc('#F4EBC8')); circle(ctx, 840, 560, 70); ctx.fill(); setc(ctx, hexc('#F4EBC8', 0.18)); circle(ctx, 840, 560, 115); ctx.fill()
    setc(ctx, hexc('#6E86A8')); ctx.move_to(-800, 1060); ctx.curve_to(0, 900, 500, 1010, 1900, 900); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    for (x, s) in ((60, .75), (250, .55), (1010, .8), (700, .5)): tree(ctx, x, 1090, s, hexc('#33586A'))
    setc(ctx, hexc('#C9D6E2')); ctx.move_to(-800, 1110); ctx.curve_to(0, 1060, 600, 1120, 1900, 1070); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    if road:
        setc(ctx, hexc('#7F8794')); ctx.rectangle(-800, 1330, 2700, 190); ctx.fill()
        setc(ctx, hexc('#A9B3C0')); ctx.rectangle(-800, 1322, 2700, 14); ctx.fill()

def cottage(ctx, x, base, w, h, col):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, hexc('#8E4A3A')); ctx.rectangle(x + w*0.7, base - h - w*0.62, w*0.13, w*0.4); ctx.fill()
    setc(ctx, hexc('#6A4636')); ctx.move_to(x - 34, base - h + 8); ctx.line_to(x + w/2, base - h - w*0.55); ctx.line_to(x + w + 34, base - h + 8); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F4F7FA')); ctx.move_to(x + w*0.2, base - h - w*0.2); ctx.line_to(x + w/2, base - h - w*0.57); ctx.line_to(x + w*0.8, base - h - w*0.2); ctx.line_to(x + w*0.62, base - h - w*0.26); ctx.line_to(x + w*0.48, base - h - w*0.18); ctx.line_to(x + w*0.34, base - h - w*0.27); ctx.close_path(); ctx.fill()
    for fx in (0.12, 0.64):
        setc(ctx, WHITE); rrect(ctx, x + w*fx, base - h*0.8, w*0.24, h*0.3, 6); ctx.fill()
        setc(ctx, hexc('#F8D57A')); ctx.rectangle(x + w*fx + 7, base - h*0.8 + 7, w*0.24 - 14, h*0.3 - 14); ctx.fill()
        setc(ctx, WHITE); ctx.rectangle(x + w*(fx + 0.12) - 3, base - h*0.8, 6, h*0.3); ctx.fill()
    setc(ctx, hexc('#2F6B4F')); rrect(ctx, x + w*0.4, base - h*0.42, w*0.2, h*0.42, 10); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x + w*0.56, base - h*0.2, 6); ctx.fill()

def hotel(ctx, t, lit=True):
    setc(ctx, hexc('#CDBB9A')); ctx.rectangle(80, 560, 920, 740); ctx.fill()
    setc(ctx, hexc('#4E5C6E')); ctx.move_to(50, 560); ctx.line_to(130, 440); ctx.line_to(950, 440); ctx.line_to(1030, 560); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(125, 432, 830, 14); ctx.fill()
    for cx in (200, 880): setc(ctx, hexc('#8E4A3A')); ctx.rectangle(cx - 30, 350, 60, 100); ctx.fill()
    for r in range(3):
        for c in range(6):
            if r == 2 and c in (2, 3): continue
            wx = 125 + c*148; wy = 700 + r*190
            setc(ctx, hexc('#F4EEDF')); rrect(ctx, wx, wy, 90, 130, 8); ctx.fill(); setc(ctx, hexc('#F8D57A') if (r*6 + c) % 4 else hexc('#5A6A7E')); ctx.rectangle(wx + 9, wy + 9, 72, 112); ctx.fill()
            setc(ctx, hexc('#F4EEDF')); ctx.rectangle(wx + 42, wy, 6, 130); ctx.fill(); ctx.rectangle(wx, wy + 60, 90, 6); ctx.fill()
    setc(ctx, hexc('#2F6B4F')); rrect(ctx, 300, 590, 480, 92, 12); ctx.fill(); ctext(ctx, 540, 662, 'ОТЕЛЬ', 74, hexc('#FFE08A'))
    setc(ctx, hexc('#8E2F36')); ctx.move_to(400, 1080); ctx.line_to(680, 1080); ctx.line_to(720, 1140); ctx.line_to(360, 1140); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(430, 1140, 220, 160); ctx.fill(); setc(ctx, hexc('#F8D57A')); ctx.rectangle(446, 1156, 88, 144); ctx.fill(); ctx.rectangle(546, 1156, 88, 144); ctx.fill()
    for k in range(17):  # garland
        x = 90 + k*56; setc(ctx, (RED, YELLOW, GREEN)[k % 3] if (int(t*4) + k) % 2 else hexc('#FFF1C0')); circle(ctx, x, 575 + 12*math.sin(k*0.9), 10); ctx.fill()

def lounge(ctx, t):
    office(ctx, hexc('#4F7A72'), hexc('#476E67'))
    setc(ctx, hexc('#8A5A3A')); ctx.rectangle(-60, 760, 300, 560); ctx.fill()   # fireplace
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(-60, 730, 330, 36); ctx.fill(); setc(ctx, hexc('#1E1512')); rrect(ctx, -60, 900, 230, 400, 20); ctx.fill()
    for k in range(4):
        h = 130 + 40*math.sin(t*9 + k*2); setc(ctx, (hexc('#F08A3C'), YELLOW)[k % 2]); ctx.move_to(-30 + k*45, 1300); ctx.curve_to(-40 + k*45, 1230, -10 + k*45, 1300 - h, 0 + k*45, 1300 - h); ctx.curve_to(10 + k*45, 1300 - h*.6, 40 + k*45, 1230, 30 + k*45, 1300); ctx.close_path(); ctx.fill()
    tree(ctx, 930, 1330, 1.35, top=False)
    setc(ctx, YELLOW); ctx.new_path()
    for k in range(10): a = k*math.pi/5 - math.pi/2; q = 42 if k % 2 == 0 else 18; ctx.line_to(930 + math.cos(a)*q, 752 + math.sin(a)*q)
    ctx.close_path(); ctx.fill()
    for k in range(12):
        yy = 900 + (k//3)*100; w = 25 + (k//3)*28; setc(ctx, (RED, YELLOW, hexc('#E9E2CF'))[(k + int(t*3)) % 3]); circle(ctx, 930 + ((k % 3) - 1)*w*1.2, yy + (k % 2)*16, 13); ctx.fill()

def s1(ctx, t):  # queen of detective stories types, then vanishes
    cam(ctx, lerp(1.0, 1.09, smooth(t/3.8)), 540, 1000, t, 1 + 10*bump(t, 2.65))
    office(ctx, hexc('#8A5A5E'), hexc('#7E5055'))
    setc(ctx, hexc('#5A3420')); ctx.rectangle(60, 640, 300, 20); ctx.fill(); ctx.rectangle(740, 640, 300, 20); ctx.fill()
    for i in range(6):
        for bx in (75, 755): setc(ctx, (RED, hexc('#2F6B4F'), GOLD, hexc('#2F4A6B'), hexc('#E9E2CF'), hexc('#6A4A8E'))[i]); rrect(ctx, bx + i*44, 520 + (i % 3)*14, 36, 120 - (i % 3)*14, 5); ctx.fill()
    setc(ctx, hexc('#7A4A2A')); rrect(ctx, 400, 880, 280, 460, 40); ctx.fill(); setc(ctx, hexc('#8E3B36')); rrect(ctx, 425, 905, 230, 300, 30); ctx.fill()
    if t < 2.7:
        agatha(ctx, 540, 1420, 0.62, dict(look=(0.2*math.sin(t*3), 0.5 if t < 1.4 else 0), la=(30, -45 + 8*math.sin(t*24)), ra=(30, -45 - 8*math.sin(t*24)), smile=0.5), hat=False)
        if t > 1.4:  # crown
            k = back_out((t - 1.45)/0.3) if t > 1.45 else 0.002; ctx.save(); ctx.translate(540, 1420 - 815*0.62); ctx.scale(k, k); setc(ctx, YELLOW)
            ctx.move_to(-70, 12); ctx.line_to(-84, -70); ctx.line_to(-38, -32); ctx.line_to(0, -92); ctx.line_to(38, -32); ctx.line_to(84, -70); ctx.line_to(70, 12); ctx.close_path(); ctx.fill(); setc(ctx, RED); circle(ctx, 0, -14, 11); ctx.fill(); ctx.restore()
    else:
        u = (t - 2.7)/0.9
        for k in range(9):
            a = k*0.7; r = 60 + 330*smooth(u); setc(ctx, (1, 1, 1, 0.7*clamp(1 - u))); circle(ctx, 540 + math.cos(a)*r, 1020 + math.sin(a)*r*0.8, 85*(1 - 0.5*clamp(u))); ctx.fill()
        qmark(ctx, 540, 1130, 330, t, 2.85)
    setc(ctx, hexc('#6E4428')); ctx.rectangle(130, 1290, 820, 46); ctx.fill(); ctx.rectangle(170, 1336, 40, 160); ctx.fill(); ctx.rectangle(870, 1336, 40, 160); ctx.fill()
    typewriter(ctx, 540, 1292, 0.72, t if t < 2.7 else 0.1)
    setc(ctx, WHITE); rrect(ctx, 790, 1232, 70, 58, 12); ctx.fill(); ctx.set_line_width(8); circle(ctx, 866, 1258, 17); ctx.stroke()
    if t < 2.65: big_card(ctx, 540, 260, 'КОРОЛЕВА ДЕТЕКТИВОВ', 1.45, t, bg=YELLOW, size=58, rot=-0.02)
    else: big_card(ctx, 540, 260, 'ПРОПАЛА!', 2.65, t, bg=RED, fg=WHITE, size=104, rot=0.03)

def s1b(ctx, t):  # newspaper under a magnifying glass
    u = (t - 3.85)/1.55
    cam(ctx, lerp(1.0, 1.08, smooth(u)), 540, 960, t, 1)
    setc(ctx, hexc('#8A5A3A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#7A4E31'))
    for i in range(-3, 16): ctx.rectangle(-800, i*160, 2700, 8); ctx.fill()
    k = back_out(u/0.25); paper(ctx, 540, 860, 1.15*k, 'ПРОПАЛА!', 'ГДЕ ОНА?', rot=-0.04 + (1 - k)*2, face=False)
    mx = lerp(850, 420, smooth(u*1.2)); my = lerp(700, 1010, smooth(u*1.2))
    ctx.save(); ctx.translate(mx, my); ctx.rotate(-0.7); setc(ctx, hexc('#4A2E20')); rrect(ctx, -22, 150, 44, 240, 18); ctx.fill(); setc(ctx, GOLD); ctx.set_line_width(26); circle(ctx, 0, 0, 150); ctx.stroke(); setc(ctx, (0.8, 0.93, 1, 0.28)); circle(ctx, 0, 0, 140); ctx.fill(); setc(ctx, (1, 1, 1, 0.5)); ctx.set_line_width(14); ctx.new_path(); ctx.arc(0, 0, 112, 3.4, 4.4); ctx.stroke(); ctx.restore()

def s2(ctx, t):  # England 100 years ago
    u = (t - 5.4)/1.8
    cam(ctx, lerp(1.0, 1.06, smooth(u)), 540, 1000, t, 1)
    sky(ctx, hexc('#7FA3C4'), hexc('#F4E2C8'))
    setc(ctx, hexc('#B9CBD8')); ctx.move_to(-800, 1080); ctx.curve_to(0, 930, 600, 1040, 1900, 950); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(0, 70); setc(ctx, hexc('#A89A88')); ctx.rectangle(490, 800, 110, 420); ctx.fill(); setc(ctx, hexc('#5E6A78')); ctx.move_to(480, 802); ctx.line_to(545, 590); ctx.line_to(610, 802); ctx.close_path(); ctx.fill(); cross(ctx, 545, 570, 0.6)
    setc(ctx, hexc('#F1ECE0')); circle(ctx, 545, 870, 34); ctx.fill(); setc(ctx, INK); ctx.set_line_width(6); ctx.move_to(545, 846); ctx.line_to(545, 870); ctx.line_to(562, 878); ctx.stroke(); ctx.restore()
    cottage(ctx, -60, 1300, 400, 300, hexc('#E3CDA6')); cottage(ctx, 700, 1300, 420, 330, hexc('#D9B394')); tree(ctx, 420, 1300, .6); tree(ctx, 640, 1300, .5)
    setc(ctx, hexc('#EEF3F7')); ctx.rectangle(-800, 1296, 2700, 1200); ctx.fill(); setc(ctx, hexc('#B9BFC6')); ctx.rectangle(-800, 1360, 2700, 90); ctx.fill()
    acar(ctx, lerp(150, 700, u), 1440, 0.62, False, t*9)
    snow(ctx, t, 50)
    big_card(ctx, 540, 230, 'АНГЛИЯ', 5.5, t, bg=WHITE, size=96, rot=-0.02); big_card(ctx, 540, 400, 'ДЕКАБРЬ 1926', 6.1, t, bg=RED, fg=WHITE, size=66, rot=0.02)

def s3(ctx, t):  # abandoned car
    cam(ctx, lerp(1.0, 1.08, smooth((t - 7.2)/4.4)), 520, 1020, t, 1 + 5*bump(t, 9.2))
    nightfield(ctx, t)
    on = t > 9.15
    acar(ctx, 350, 1400, 0.85, on)
    for (x, s) in ((-10, 60), (70, 45)): setc(ctx, hexc('#4A6A5A')); circle(ctx, x, 1390, s); ctx.fill(); circle(ctx, x + 50, 1405, s*.8); ctx.fill()
    if t > 7.7:
        bx = lerp(1250, 900, smooth((t - 7.7)/0.9)) + 20; ra = (34, 24)
        bobby(ctx, bx, 1440, 0.5, dict(look=(-1, 0), flip=-1, run=t*9 if t < 8.6 else 0, la=(20, 10), ra=ra, brow=0.9, mouth=0.5 if t > 8.6 else 0.1))
        hx, hy = hand(1, ra, bx, 1440, 0.5, -1); lantern(ctx, hx, hy, 0.9)
    snow(ctx, t, 40, 0.7)
    if t > 10.35:
        for x, k0, f, lab in ((320, 10.35, coat, 'ШУБА'), (760, 10.95, suitcase, 'ЧЕМОДАН')):
            if t > k0:
                k = back_out((t - k0)/0.35); ctx.save(); ctx.translate(x, 660); ctx.scale(k, k); setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -182, -192, 380, 400, 40); ctx.fill(); setc(ctx, hexc('#FAF3DE')); rrect(ctx, -190, -200, 380, 400, 40); ctx.fill()
                f(ctx, 0, -10 if f is coat else 0, 0.85 if f is coat else 1.0); ctext(ctx, 0, 178, lab, 46, INK); ctx.restore()
    big_card(ctx, 540, 260, 'МАШИНА ПУСТАЯ', 8.1, t, bg=YELLOW, size=76, rot=-0.02)

def s4(ctx, t):  # poster: Agatha Christie
    cam(ctx, lerp(1.0, 1.08, smooth((t - 11.65)/2.9)) + .03*bump(t, 13.75), 540, 960, t, 1 + 10*bump(t, 13.75))
    setc(ctx, hexc('#A65E48')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#8E4C3A'))
    for r in range(-4, 24):
        ctx.rectangle(-800, r*90, 2700, 10); ctx.fill()
        for i in range(-5, 16): ctx.rectangle(i*180 + (r % 2)*90, r*90, 10, 90); ctx.fill()
    k = back_out((t - 11.7)/0.35) if t > 11.7 else 0.002
    ctx.save(); ctx.translate(540, 870); ctx.rotate(-0.02); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); ctx.rectangle(-340, -500, 710, 1060); ctx.fill(); setc(ctx, hexc('#F6ECD2')); ctx.rectangle(-355, -520, 710, 1060); ctx.fill()
    ctext(ctx, 0, -395, 'ПРОПАЛА', 106, RED)
    setc(ctx, hexc('#A9C4C0')); ctx.rectangle(-270, -350, 540, 620); ctx.fill()
    ctx.save(); ctx.rectangle(-270, -350, 540, 620); ctx.clip(); agatha(ctx, 0, 800, 1.18, dict(look=(0.4*math.sin(t*2), 0), la=(10, 5), ra=(10, 5), smile=0.5)); ctx.restore()
    if t > 12.6: kk = back_out((t - 12.6)/0.3); ctx.save(); ctx.translate(0, 390); ctx.scale(kk, kk); ctext(ctx, 0, 0, 'АГАТА КРИСТИ', 74, INK); ctext(ctx, 0, 90, 'писательница', 58, hexc('#8E5A3A')); ctx.restore()
    for px in (-325, 325): setc(ctx, RED); circle(ctx, px, -490, 16); ctx.fill()
    ctx.restore()
    big_card(ctx, 540, 230, 'НИГДЕ НЕТ!', 13.75, t, bg=RED, fg=WHITE, size=86, rot=0.03)

def s5(ctx, t):  # thousands search
    u = (t - 14.6)/1.65
    cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 1000, t, 1)
    nightfield(ctx, t, False)
    for k in range(26):  # far crowd with lanterns
        x = -40 + k*46 + 12*math.sin(t*3 + k); y = 1120 + (k % 3)*22; setc(ctx, hexc('#2A3A56')); circle(ctx, x, y - 52, 13); ctx.fill(); rrect(ctx, x - 14, y - 40, 28, 48, 10); ctx.fill(); setc(ctx, hexc('#FFE08A')); circle(ctx, x + 22, y - 18, 8); ctx.fill(); setc(ctx, hexc('#FFE08A', .25)); circle(ctx, x + 22, y - 18, 24); ctx.fill()
    for i, (x, o) in enumerate(((190, VOL), (400, None), (660, REP1), (880, None))):
        xx = x + u*50; y = 1400 + (i % 2)*45; s = .45; ra = (32, 22)
        pz = dict(run=t*7 + i, look=(math.sin(t*5 + i), .3), la=(20, 10), ra=ra, brow=.6, mouth=.4)
        if o: person(ctx, xx, y, s, o, pz); (flatcap if i == 0 else bowler)(ctx, xx, y, s)
        else: bobby(ctx, xx, y, s, pz)
        hx, hy = hand(1, ra, xx, y, s); lantern(ctx, hx, hy, .7)
    snow(ctx, t, 40, .7)
    big_card(ctx, 540, 260, 'ИЩУТ ТЫСЯЧИ!', 15.2, t, bg=YELLOW, size=80, rot=-.02)

def s6(ctx, t):  # Conan Doyle gives her glove to a medium
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.25)/3.0)), 540, 1000, t, 1)
    office(ctx, hexc('#4E3F6E'), hexc('#453762'))
    for d in (-1, 1):
        setc(ctx, hexc('#8E2F4A')); ctx.move_to(540 + d*560, 200); ctx.line_to(540 + d*330, 200); ctx.curve_to(540 + d*360, 700, 540 + d*470, 900, 540 + d*470, 1300); ctx.line_to(540 + d*560, 1300); ctx.close_path(); ctx.fill()
    for k in range(10): setc(ctx, hexc('#F4E3A0', .5 + .5*math.sin(t*4 + k))); circle(ctx, 250 + (k*173) % 600, 480 + (k*97) % 330, 6); ctx.fill()
    g = smooth((t - 17.75)/.5); ra = (lerp(20, 82, g), lerp(10, 12, g))
    person(ctx, 790, 1365, .56, MED, dict(look=(-1, 0), la=(62 + 8*math.sin(t*4), 45), ra=(62 + 8*math.sin(t*4 + 1), 45), mouth=.5 if t > 18.4 else .1, brow=.8))
    hy = 1365 - 680*.56; setc(ctx, GOLD); rrect(ctx, 790 - 78, hy - 78, 156, 28, 12); ctx.fill(); setc(ctx, RED); circle(ctx, 790, hy - 66, 16); ctx.fill()
    person(ctx, 270, 1440, .58, DOYL, dict(look=(1, 0), la=(20, 10), ra=ra, brow=.4)); mous(ctx, 270, 1440, .58, hexc('#6A6560'))
    setc(ctx, hexc('#8E2F4A')); ctx.move_to(590, 1250); ctx.line_to(960, 1250); ctx.line_to(1000, 1470); ctx.line_to(550, 1470); ctx.close_path(); ctx.fill(); setc(ctx, GOLD); ctx.rectangle(585, 1244, 380, 14); ctx.fill()
    gr = cairo.RadialGradient(775, 1150, 10, 775, 1165, 130); gr.add_color_stop_rgba(0, .7, .95, 1, .6); gr.add_color_stop_rgba(1, .7, .95, 1, 0); ctx.set_source(gr); circle(ctx, 775, 1165, 130); ctx.fill()
    setc(ctx, GOLD); ctx.move_to(725, 1248); ctx.line_to(745, 1215); ctx.line_to(805, 1215); ctx.line_to(825, 1248); ctx.close_path(); ctx.fill(); setc(ctx, hexc('#A9DDEE')); circle(ctx, 775, 1160, 72); ctx.fill(); setc(ctx, (1, 1, 1, .7)); ellipse(ctx, 750, 1130, 20, 12); ctx.fill()
    hx, hy = hand(1, ra, 270, 1440, .58)
    if g > .05: glove(ctx, hx + 20, hy - 45, .85*g, .15)
    tag_card(ctx, 85, 210, 910, 'АВТОР ШЕРЛОКА ХОЛМСА', 'АРТУР КОНАН ДОЙЛ', hexc('#8E5A3A'), 16.35, t, icon='Д')

def s7(ctx, t):  # everyone suspects
    cam(ctx, lerp(1.0, 1.07, smooth((t - 19.3)/1.3)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FA9BE'), hexc('#EBD9BC')); bhouse(ctx, -220, 1300, 500, 640, hexc('#B98F7A')); bhouse(ctx, 290, 1300, 440, 560, hexc('#C9B090')); bhouse(ctx, 740, 1300, 500, 680, hexc('#A9968A')); cobbles(ctx, 1300, hexc('#A9A196'), hexc('#97907F'))
    for i, (x, o, h) in enumerate(((130, REP1, fedora), (340, NEE, None), (770, VOL, flatcap), (960, REP2, bowler))):
        person(ctx, x, 1390, .43, dict(NEE, top=hexc('#4E6E8E'), skirt=hexc('#3E5A78'), hair=hexc('#5A3A26')) if o is NEE else o, dict(look=(1 if x < 540 else -1, 0), flip=1 if x < 540 else -1, mouth=.2 + .5*abs(math.sin(t*9 + i)), brow=.8, la=(20, 10), ra=(50, 90)))
        if h: h(ctx, x, 1390, .43)
    ra = (40, 135); bobby(ctx, 550, 1440, .56, dict(look=(0, -.5), la=(25, 15), ra=ra, brow=.6))
    for k, (x, y, s) in enumerate(((240, 760, 190), (540, 640, 270), (850, 750, 190))): qmark(ctx, x, y, s, t, 19.4 + k*.15)
    big_card(ctx, 540, 250, 'КТО ВИНОВАТ?', 19.45, t, bg=WHITE, size=82, rot=-.02)

def heart(ctx, x, y, s, col=RED):
    setc(ctx, col); ctx.new_path(); ctx.move_to(x, y + 60*s); ctx.curve_to(x - 110*s, y - 20*s, x - 60*s, y - 95*s, x, y - 35*s); ctx.curve_to(x + 60*s, y - 95*s, x + 110*s, y - 20*s, x, y + 60*s); ctx.close_path(); ctx.fill()

def s8(ctx, t):  # husband leaving for his mistress
    cam(ctx, lerp(1.0, 1.07, smooth((t - 20.6)/2.5)), 540, 1000, t, 1 + 8*bump(t, 20.87))
    if t < 21.3:
        rays(ctx, t, base=hexc('#6A2A30'), col=(1, .6, .3))
        person(ctx, 540, 1440, .68, ARCH, dict(look=(.8*math.sin(t*12), 0), la=(35, -20), ra=(35, -20), brow=1, mouth=.4, sweat=True))
        for d in (-1, 1):  # pointing hands
            px = 540 + d*lerp(620, 330, back_out((t - 20.75)/.25)); setc(ctx, hexc('#26334F')); rrect(ctx, min(px, px + d*400), 985, 400, 74, 20); ctx.fill(); setc(ctx, SKIN); circle(ctx, px, 1022, 44); ctx.fill(); rrect(ctx, px - (100 if d > 0 else 0), 1000, 100, 28, 14); ctx.fill()
        big_card(ctx, 540, 300, 'МУЖ!', 20.87, t, bg=RED, fg=WHITE, size=130, rot=-.03)
    else:
        sky(ctx, hexc('#7FA3C4'), hexc('#F4E2C8')); cottage(ctx, -110, 1300, 400, 330, hexc('#E3CDA6')); cottage(ctx, 790, 1300, 420, 330, hexc('#D9B394')); setc(ctx, hexc('#DDE5EC')); ctx.rectangle(-800, 1296, 2700, 1200); ctx.fill()
        u = smooth((t - 21.35)/1.2); x = lerp(230, 530, u); la = (22, 6)
        person(ctx, x, 1440, .54, ARCH, dict(run=t*9 if u < 1 else 0, look=(1, 0), la=la, ra=(lerp(20, 75, u), 15), smile=.8)); fedora(ctx, x, 1440, .54, hexc('#3A4050'))
        hx, hy = hand(-1, la, x, 1440, .54); suitcase(ctx, hx, hy + 55, .45)
        person(ctx, 850, 1440, .52, NEE, dict(look=(-1, 0), flip=-1, la=(20, 10), ra=(80, 20 + 10*math.sin(t*8)), smile=1)); 
        for k in range(3):
            a = ((t - 22)*.8 + k/3) % 1
            if t > 22: heart(ctx, 690 + 40*math.sin(a*6 + k*2), 1000 - a*260, .45 + .35*a, hexc('#D9483B', 1 - a*.8))
        big_card(ctx, 540, 270, 'УХОДИЛ К ЛЮБОВНИЦЕ', 22.1, t, bg=YELLOW, size=62, rot=.02)

def s9(ctx, t):  # 11 days later, found in a hotel
    cam(ctx, lerp(1.0, 1.05, smooth((t - 23.1)/2.7)), 540, 1000, t, 1)
    sky(ctx, hexc('#4A6A94'), hexc('#E9C9A8')); tree(ctx, 20, 1300, .9); tree(ctx, 1060, 1300, .9); hotel(ctx, t)
    setc(ctx, hexc('#E6EDF3')); ctx.rectangle(-800, 1296, 2700, 1200); ctx.fill(); setc(ctx, hexc('#C2B49C')); ctx.move_to(430, 1300); ctx.line_to(650, 1300); ctx.line_to(980, 2200); ctx.line_to(100, 2200); ctx.close_path(); ctx.fill()
    u = smooth((t - 23.3)/1.0)
    for i, d in enumerate((-1, 1)):
        x = 540 + d*lerp(640, 290, u); bobby(ctx, x, 1440, .46, dict(look=(-d, 0), flip=-d, run=t*10 if u < 1 else 0, la=(20, 10), ra=(20, 10) if t < 24.8 else (85, 10), brow=.9, mouth=.6 if t > 24.6 else .1), st=i == 0)
    if t > 24.4: ctx.save(); ctx.rectangle(430, 1100, 220, 200 + 200); ctx.clip(); agatha(ctx, 540, lerp(1330, 1320, 1), .3, dict(look=(0, 0), smile=.6, la=(15, 8), ra=(130 + 18*math.sin(t*10), 20))); ctx.restore()
    snow(ctx, t, 60)
    big_card(ctx, 540, 190, '11 ДНЕЙ СПУСТЯ', 23.3, t, bg=WHITE, size=74, rot=-.02); big_card(ctx, 540, 355, 'НАШЛАСЬ!', 24.5, t, bg=GREEN, fg=WHITE, size=76, rot=.02)

def s10(ctx, t):  # reads about herself
    cam(ctx, lerp(1.0, 1.1, smooth((t - 25.85)/3.0)), 540, 1020, t, 1)
    lounge(ctx, t)
    setc(ctx, hexc('#8E3B36')); rrect(ctx, 290, 900, 500, 480, 80); ctx.fill(); setc(ctx, hexc('#A64A42')); rrect(ctx, 340, 940, 400, 380, 60); ctx.fill()
    agatha(ctx, 540, 1440, .62, dict(look=(.5*math.sin(t*3), .7 if t < 27.9 else 0), la=(38, -40), ra=(38, -40), smile=.7, brow=.5), hat=False)
    for d in (-1, 1): setc(ctx, hexc('#8E3B36')); rrect(ctx, 540 + d*250 - 50, 1150, 100, 290, 40); ctx.fill()
    py = 1285
    paper(ctx, 540, py, .46, 'ГДЕ АГАТА?', 'ИЩУТ ВСЕ!', rot=.01)
    for d in (-1, 1): hx, hy = hand(d, (38, -40), 540, 1440, .62); setc(ctx, SKIN); circle(ctx, hx + d*14, hy, 19); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(120, 1280, 130, 18); ctx.fill(); ctx.rectangle(178, 1298, 16, 150); ctx.fill(); setc(ctx, WHITE); rrect(ctx, 150, 1230, 60, 50, 12); ctx.fill()
    for k in range(3):
        a = (t*.6 + k/3) % 1; setc(ctx, (1, 1, 1, .4*(1 - a))); circle(ctx, 180 + 10*math.sin(a*8 + k), 1215 - a*110, 10 + a*12); ctx.fill()
    big_card(ctx, 540, 240, 'ЧИТАЕТ О СЕБЕ!', 27.0, t, bg=YELLOW, size=80, rot=-.02)

def gbook(ctx, t, name):
    setc(ctx, hexc('#6E4428')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#5E3A22'))
    for i in range(-3, 16): ctx.rectangle(-800, i*160, 2700, 8); ctx.fill()
    setc(ctx, (0, 0, 0, .3)); rrect(ctx, 95, 470, 910, 900, 24); ctx.fill(); setc(ctx, hexc('#2F6B4F')); rrect(ctx, 80, 450, 920, 900, 24); ctx.fill(); setc(ctx, hexc('#FBF6E8')); rrect(ctx, 110, 475, 860, 850, 10); ctx.fill()
    ctext(ctx, 540, 590, 'КНИГА ГОСТЕЙ', 78, hexc('#2F6B4F')); setc(ctx, hexc('#2F6B4F')); ctx.rectangle(170, 625, 740, 6); ctx.fill()
    setc(ctx, hexc('#BDB6A4'))
    for k in range(5): ctx.rectangle(170, 760 + k*130, 740, 5); ctx.fill()
    setc(ctx, hexc('#A89F8C'))
    for yy, ww in ((720, 420), (1110, 360), (1240, 460)):
        ctx.set_line_width(8); ctx.new_path()
        for i in range(60): px = 190 + i/60*ww; (ctx.move_to if i == 0 else ctx.line_to)(px, yy + math.sin(i*1.3)*14)
        ctx.stroke()
    setc(ctx, hexc('#F4BE3C', .45)); ctx.rectangle(160, 895, 760, 122); ctx.fill()

def s11(ctx, t):  # guest book
    if t < 30.0:
        cam(ctx, lerp(1.0, 1.1, smooth((t - 28.85)/1.9)), 540, 930, t, 1)
        gbook(ctx, t, '')
        ctext(ctx, 340, 985, 'ГОСТЬЯ:', 64, INK); qmark(ctx, 660, 1005, 150, t, 29.5, RED)
    else:
        cam(ctx, lerp(1.0, 1.05, smooth((t - 30.0)/.75)), 540, 1000, t, 1)
        office(ctx, hexc('#4F7A72'), hexc('#476E67')); setc(ctx, hexc('#5A3420')); rrect(ctx, 250, 560, 580, 330, 12); ctx.fill()
        for r in range(3):
            for c in range(6): setc(ctx, hexc('#3A2216')); rrect(ctx, 270 + c*92, 580 + r*102, 80, 86, 6); ctx.fill(); setc(ctx, GOLD); circle(ctx, 310 + c*92, 606 + r*102, 11); ctx.fill(); ctx.rectangle(306 + c*92, 612 + r*102, 8, 38); ctx.fill()
        person(ctx, 540, 1440, .62, PORT, dict(look=(.6*math.sin(t*8), 0), la=(50, 115), ra=(50, 115), brow=1, mouth=.4)); mous(ctx, 540, 1440, .62, hexc('#5A3A26'))
        setc(ctx, hexc('#7A4A2A')); ctx.rectangle(60, 1290, 960, 170); ctx.fill(); setc(ctx, hexc('#9C6A3E')); ctx.rectangle(40, 1270, 1000, 34); ctx.fill()
        setc(ctx, BRASS); ctx.new_path(); ctx.arc(250, 1268, 52, math.pi, 2*math.pi); ctx.close_path(); ctx.fill(); circle(ctx, 250, 1212, 10); ctx.fill()

def s12(ctx, t):  # the mistress's surname
    if t < 31.75:
        cam(ctx, lerp(1.0, 1.1, smooth((t - 30.75)/1.0)), 540, 930, t, 1)
        gbook(ctx, t, ''); u = clamp((t - 30.85)/.55); ctx.save(); ctx.rectangle(160, 880, 760*u, 160); ctx.clip(); ctext(ctx, 540, 985, 'ТЕРЕЗА НИЛ', 92, hexc('#27406E')); ctx.restore()
        px = 200 + 660*u; ctx.save(); ctx.translate(px, 975); ctx.rotate(.5); setc(ctx, INK); ctx.move_to(0, 0); ctx.line_to(-14, -46); ctx.line_to(14, -46); ctx.close_path(); ctx.fill(); setc(ctx, RED); rrect(ctx, -13, -250, 26, 208, 10); ctx.fill(); ctx.restore()
    else:
        cam(ctx, lerp(1.0, 1.06, smooth((t - 31.75)/.9)), 540, 1000, t, 1 + 8*bump(t, 31.85))
        rays(ctx, t, base=hexc('#7A2A40'), col=(1, .7, .4))
        person(ctx, 330, 1440, .6, ARCH, dict(look=(1, 0), brow=1.2, mouth=1.2, la=(150, 15), ra=(150, 15), sweat=True))
        person(ctx, 760, 1440, .58, NEE, dict(look=(-1, 0), brow=1.2, mouth=1.0, la=(45, 120), ra=(45, 120)))
        big_card(ctx, 540, 320, 'НЭНСИ НИЛ', 31.8, t, bg=YELLOW, size=92, rot=-.02); big_card(ctx, 540, 520, 'ЛЮБОВНИЦА МУЖА', 31.95, t, bg=WHITE, fg=RED, size=58, rot=.02)

def s13(ctx, t):  # memory loss; not everyone believed
    cam(ctx, lerp(1.0, 1.08, smooth((t - 32.65)/3.35)), 540, 1000, t, 1 + 5*bump(t, 34.95))
    sky(ctx, hexc('#8FA9BE'), hexc('#EBD9BC')); hotel(ctx, t); setc(ctx, hexc('#E6EDF3')); ctx.rectangle(-800, 1296, 2700, 1200); ctx.fill()
    no = t > 34.9
    agatha(ctx, 540, 1400, .6, dict(look=(.7*math.sin(t*2.5), -.5 if not no else 0), la=(25, 15), ra=(60, 128) if not no else (25, 15), mouth=mtalk(t, 32.9, 34.8, 13), brow=.8) | (dict(smile=.5) if no else {}))
    for i, (x, o, h) in enumerate(((130, REP1, fedora), (310, REP2, bowler), (785, VOL, flatcap), (955, REP1, fedora))):
        fl = 1 if x < 540 else -1; y = 1450 - (i in (1, 2))*25; pz = dict(look=(fl, 0), flip=fl, la=(20, 10), ra=(75, 60) if not no else (30, -60), brow=-.9 if no else .5, mouth=.1)
        person(ctx, x, y, .43, o, pz); h(ctx, x, y, .43)
        if not no:
            hx, hy = hand(1, (75, 60), x, y, .43, fl); setc(ctx, hexc('#2A2A30')); rrect(ctx, hx - 38, hy - 42, 76, 56, 8); ctx.fill(); setc(ctx, hexc('#A9C4D0')); circle(ctx, hx, hy - 14, 18); ctx.fill()
            f = (t*1.7 + i*.37) % 1
            if f < .12: setc(ctx, (1, 1, 1, .85*(1 - f/.12))); circle(ctx, hx, hy - 60, 80); ctx.fill()
    if not no: big_card(ctx, 540, 250, '«ПОТЕРЯЛА ПАМЯТЬ»', 33.9, t, bg=WHITE, size=66, rot=-.02)
    else:
        big_card(ctx, 540, 250, 'ПОВЕРИЛИ НЕ ВСЕ', 34.95, t, bg=RED, fg=WHITE, size=72, rot=.02)

def s14(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.0)/2.6)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#9A5A34'), col=(1, .85, .4))
    bobby(ctx, 125, 1410, .42, dict(look=(1, 0), la=(20, 10), ra=(50, 130), brow=.5)); person(ctx, 930, 1410, .42, ARCH, dict(look=(-1, 0), flip=-1, sweat=True, brow=.9, la=(20, 10), ra=(20, 10)))
    ra = (40, 148)
    agatha(ctx, 540, 1440, .64, dict(look=(0, 0), la=(45, 40), ra=ra, smile=.8, brow=.4))
    hx, hy = hand(1, ra, 540, 1440, .64)
    setc(ctx, hexc('#F3EEDF')); ctx.save(); lx, ly = hand(-1, (45, 40), 540, 1440, .64); ctx.restore(); paper(ctx, lx - 10, ly + 10, .24, 'НАШЛАСЬ', '', rot=-.1); setc(ctx, SKIN); circle(ctx, lx + 32, ly + 10, 19); ctx.fill()
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.1, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0, 3.85, s1), (3.85, 5.4, s1b), (5.4, 7.2, s2), (7.2, 11.65, s3), (11.65, 14.6, s4), (14.6, 16.25, s5), (16.25, 19.3, s6), (19.3, 20.6, s7), (20.6, 23.1, s8),
          (23.1, 25.85, s9), (25.85, 28.85, s10), (28.85, 30.75, s11), (30.75, 32.65, s12), (32.65, 36.0, s13), (36.0, DUR + .1, s14)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
