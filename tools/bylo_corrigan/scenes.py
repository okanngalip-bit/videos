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
def heart(ctx, x, y, s, col=RED):
    setc(ctx, col); ctx.new_path(); ctx.move_to(x, y + 60*s); ctx.curve_to(x - 110*s, y - 20*s, x - 60*s, y - 95*s, x, y - 35*s); ctx.curve_to(x + 60*s, y - 95*s, x + 110*s, y - 20*s, x, y + 60*s); ctx.close_path(); ctx.fill()

# ---------- «Лётчик, который ошибся океаном»: Дуглас Корриган, 1938 ----------
# все времена в сценах — «сырое» время озвучки (до ускорения), перевод: V(r)
TEMPO = 1.12
def V(r): return r/TEMPO + VO_OFF
def R(t): return (t - VO_OFF)*TEMPO
LEATHER = hexc('#7A4A2A'); LDARK = hexc('#5A3420'); SEA1 = hexc('#2F7F9A'); SEA2 = hexc('#256B85')
COR = dict(top=LEATHER, pants=hexc('#C2A878'), shoes=hexc('#2A1E16'), collar=hexc('#E9DCC0'), hair=hexc('#3A2418'), brow=hexc('#3A2418'))
OFF1 = dict(top=hexc('#3E4A66'), pants=hexc('#2E3850'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=GREY, brow=hexc('#6A6560'))
OFF2 = dict(top=hexc('#5A5A48'), pants=hexc('#44443A'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=hexc('#C9C0AC'), hair=hexc('#2A1E16'))
IRI = dict(top=hexc('#4E7A4A'), pants=hexc('#3E6040'), shoes=hexc('#1E1B1A'), buttons=GOLD, belt=LDARK, collar=hexc('#3E6040'), hair=hexc('#B5602E'), brow=hexc('#8A4420'))
FARM = dict(top=hexc('#E9E2CF'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=LDARK, hair=hexc('#B5602E'), brow=hexc('#8A4420'))

def helmet(ctx, x, y, s, flip=1):
    hy = y - 680*s; ctx.save(); ctx.translate(x, hy); ctx.scale(s*flip, s)
    setc(ctx, LDARK); ctx.new_path(); ctx.move_to(-150, 70); ctx.curve_to(-165, -60, -120, -152, 0, -152); ctx.curve_to(120, -152, 165, -60, 150, 70)
    ctx.line_to(112, 78); ctx.curve_to(122, -20, 100, -68, 0, -68); ctx.curve_to(-100, -68, -122, -20, -112, 78); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ctx.rectangle(-138, -108, 276, 20); ctx.fill()
    for d in (-1, 1):
        setc(ctx, GOLD); circle(ctx, d*44, -100, 40); ctx.fill(); setc(ctx, hexc('#A9DDEE')); circle(ctx, d*44, -100, 29); ctx.fill()
        setc(ctx, (1, 1, 1, .75)); ellipse(ctx, d*44 - 9, -109, 10, 6); ctx.fill()
    ctx.restore()
def cor(ctx, x, y, s, **pose):
    person(ctx, x, y, s, COR, pose); helmet(ctx, x, y, s, pose.get('flip', 1))
def wink(ctx, x, y, s, flip=1):  # closed right eye over the open one
    hy = y - 680*s + 8*s; ex = x + 46*s*flip
    setc(ctx, SKIN); ellipse(ctx, ex, hy, 37*s, 41*s); ctx.fill(); setc(ctx, HAIR); ctx.set_line_width(11*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.arc(ex, hy + 14*s, 26*s, math.pi*1.15, math.pi*1.85); ctx.stroke()
def peak(ctx, x, y, s, col=hexc('#2E3850'), badge=GOLD):  # officer's peaked cap
    hy = y - 680*s; setc(ctx, col); ellipse(ctx, x, hy - 128*s, 172*s, 50*s); ctx.fill(); rrect(ctx, x - 126*s, hy - 122*s, 252*s, 50*s, 12*s); ctx.fill()
    setc(ctx, INK); ellipse(ctx, x, hy - 70*s, 132*s, 17*s); ctx.fill(); setc(ctx, badge); circle(ctx, x, hy - 124*s, 20*s); ctx.fill()

def plane(ctx, x, y, s, t, flip=1, rot=0.0, look=(0.6, 0), mouth=0.1, spin=True, wheelr=True, leak=0.0, wob=0.0, brow=.3, pilot=True):
    """Curtiss Robin: high-wing monoplane, side view, nose to the right; (x,y)=fuselage centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); ctx.rotate(rot + wob*math.sin(t*22)*.02)
    body = hexc('#C9C2AE'); dk = hexc('#A39C88'); red = hexc('#C7483A')
    if leak > 0:
        setc(ctx, hexc('#F4BE3C', .9))
        for k in range(26):
            a = (t*1.6 + k/26) % 1
            if a < leak: ellipse(ctx, -10 - a*330 + 6*math.sin(k*5), 95 + a*a*300, 12 - a*4, 8 - a*2); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, LDARK); ctx.set_line_width(13)   # gear
    ctx.move_to(70, 70); ctx.line_to(105, 165); ctx.move_to(150, 70); ctx.line_to(110, 165); ctx.stroke()
    ctx.move_to(-330, 25); ctx.line_to(-345, 62); ctx.stroke(); circle(ctx, -346, 66, 13); ctx.fill()
    if wheelr: setc(ctx, hexc('#1E1B1A')); circle(ctx, 108, 172, 43); ctx.fill(); setc(ctx, GOLD); circle(ctx, 108, 172, 17); ctx.fill()
    setc(ctx, body); ctx.new_path(); ctx.move_to(220, -62); ctx.line_to(220, 66); ctx.curve_to(120, 100, 0, 92, -60, 78); ctx.line_to(-375, 22); ctx.line_to(-385, -18); ctx.line_to(-110, -55); ctx.line_to(-60, -130); ctx.line_to(120, -130); ctx.line_to(165, -62); ctx.close_path(); ctx.fill()
    setc(ctx, red); ctx.move_to(-300, -20); ctx.line_to(-365, -150); ctx.curve_to(-420, -160, -430, -60, -398, 20); ctx.line_to(-340, 10); ctx.close_path(); ctx.fill()  # fin
    rrect(ctx, -420, -12, 130, 18, 9); ctx.fill()
    ctx.rectangle(-240, 2, 440, 15); ctx.fill()
    setc(ctx, hexc('#9CCBDD')); rrect(ctx, -52, -120, 165, 100, 12); ctx.fill()     # cabin window with the pilot
    ctx.save(); rrect(ctx, -52, -120, 165, 100, 12); ctx.clip()
    ps = .33; py = -62 + 680*ps
    if pilot: cor(ctx, 30, py, ps, look=look, mouth=mouth, la=(10, 5), ra=(10, 5), brow=brow)
    ctx.restore()
    setc(ctx, dk); ctx.set_line_width(8); rrect(ctx, -52, -120, 165, 100, 12); ctx.stroke()
    setc(ctx, hexc('#8A5A3A')); ctx.save(); ctx.translate(-170, 5); ctx.rotate(.15); ctx.rectangle(-36, -24, 70, 44); ctx.fill(); ctx.restore()   # patches
    setc(ctx, hexc('#6E8B5A')); ctx.save(); ctx.translate(-88, 48); ctx.rotate(-.2); ctx.rectangle(-28, -20, 54, 38); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#3A3D48')); rrect(ctx, 205, -72, 78, 146, 26); ctx.fill(); setc(ctx, hexc('#5A5E6C'))     # engine
    for k in range(4): rrect(ctx, 222, -58 + k*31, 46, 18, 7); ctx.fill()
    setc(ctx, dk); ctx.set_line_width(11); ctx.move_to(40, 62); ctx.line_to(95, -140); ctx.move_to(-5, 62); ctx.line_to(-45, -140); ctx.stroke()  # struts
    setc(ctx, red); rrect(ctx, -150, -166, 350, 40, 20); ctx.fill(); setc(ctx, hexc('#E2695A')); rrect(ctx, -138, -162, 326, 11, 5); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 290, 0, 19); ctx.fill()
    if spin: setc(ctx, (.15, .12, .1, .22)); ellipse(ctx, 298, 0, 17, 150); ctx.fill(); q = abs(math.sin(t*31)); setc(ctx, hexc('#4A2E20', .75)); rrect(ctx, 291, -150*q - 8, 13, 300*q + 16, 6); ctx.fill()
    else: setc(ctx, hexc('#4A2E20')); rrect(ctx, 290, -145, 15, 290, 7); ctx.fill()
    ctx.restore()

def puff(ctx, x, y, s, a=1.0):
    setc(ctx, (1, 1, 1, a))
    for (dx, dy, r) in ((-120, 10, 70), (-40, -40, 95), (60, -25, 85), (135, 15, 62), (10, 30, 90)): circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()
def ocean(ctx, t, y0=1050, c1=SEA1, c2=SEA2):
    setc(ctx, c1); ctx.rectangle(-800, y0, 2700, 1600); ctx.fill()
    for r in range(8):
        yy = y0 + 50 + r*105; setc(ctx, c2 if r % 2 else hexc('#FFFFFF', .16)); ctx.set_line_width(13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(-3, 12):
            xx = i*170 + (r % 2)*85 - (t*60*(1 + r*.2)) % 170; ctx.new_path(); ctx.arc(xx, yy, 40, math.pi*.15, math.pi*.85); ctx.stroke()
def seaflight(ctx, t, night=False):
    if night: sky(ctx, hexc('#22335E'), hexc('#7A7FB0')); setc(ctx, hexc('#F4EBC8')); circle(ctx, 860, 480, 66); ctx.fill()
    else: sky(ctx, hexc('#78B8DA'), hexc('#F6E6C2'))
    if night:
        for k in range(30): setc(ctx, (1, 1, .9, .4 + .5*abs(math.sin(t*2 + k)))); circle(ctx, (k*k*37 + k*211) % 1080, 100 + (k*k*61 + k*97) % 820, 4); ctx.fill()
    ocean(ctx, t, 1120, *((hexc('#28476E'), hexc('#1F3A5E')) if night else (SEA1, SEA2)))
def runner(ctx, t, spd, n=3, y=700, s=.7, a=.85):
    for k in range(n): puff(ctx, 1500 - ((t*spd + k*1900/n) % 1900), y + (k*197) % 330, s*(.7 + .25*(k % 3)), a)
def dots(ctx, pts, u, col=RED):
    n = 22; setc(ctx, col)
    (x0, y0), (x1, y1), (x2, y2) = pts
    for k in range(int(n*clamp(u)) + 1):
        q = k/n; x = (1-q)**2*x0 + 2*q*(1-q)*x1 + q*q*x2; y = (1-q)**2*y0 + 2*q*(1-q)*y1 + q*q*y2; circle(ctx, x, y, 9); ctx.fill()
    return x, y
def atlas(ctx):  # simplified Atlantic: N. America left, Ireland + Britain + Europe right
    L = hexc('#D9B872'); LD = hexc('#B8945A')
    setc(ctx, hexc('#8FC4CF')); ctx.rectangle(0, 0, 900, 620); ctx.fill()
    setc(ctx, hexc('#FFFFFF', .35)); ctx.set_line_width(3)
    for k in range(1, 6): ctx.move_to(k*150, 0); ctx.line_to(k*150, 620); ctx.move_to(0, k*105); ctx.line_to(900, k*105); ctx.stroke()
    setc(ctx, L); ctx.new_path(); ctx.move_to(0, 60); ctx.curve_to(120, 20, 250, 60, 290, 110); ctx.curve_to(350, 130, 400, 210, 330, 230); ctx.curve_to(290, 250, 260, 290, 235, 320); ctx.curve_to(190, 370, 190, 420, 200, 480); ctx.curve_to(170, 470, 160, 430, 120, 440); ctx.curve_to(80, 450, 40, 470, 0, 500); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.move_to(900, 300); ctx.curve_to(850, 290, 800, 320, 780, 350); ctx.curve_to(800, 380, 780, 420, 740, 430); ctx.curve_to(720, 480, 750, 520, 790, 520); ctx.curve_to(830, 500, 870, 520, 900, 500); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.move_to(770, 130); ctx.curve_to(800, 120, 800, 170, 815, 200); ctx.curve_to(850, 240, 840, 280, 790, 285); ctx.curve_to(760, 285, 780, 250, 775, 230); ctx.curve_to(755, 190, 755, 150, 770, 130); ctx.close_path(); ctx.fill()
    setc(ctx, GREEN); ellipse(ctx, 712, 228, 34, 45); ctx.fill()

def skyline(ctx, base=1300, off=0, k=1.0):
    ctx.save(); ctx.translate(0, base*(1 - k)); ctx.scale(1, k); _sky(ctx, base, off); ctx.restore()
def _sky(ctx, base, off):
    for i, (x, w, h) in enumerate(((-120, 150, 420), (40, 120, 620), (170, 140, 480), (320, 110, 700), (640, 130, 560), (780, 120, 720), (910, 150, 500), (1070, 140, 640))):
        setc(ctx, (hexc('#7E6A72'), hexc('#8E7668'), hexc('#6E7684'))[i % 3]); ctx.rectangle(x + off, base - h, w, h); ctx.fill()
        if i % 2: ctx.rectangle(x + off + w*.25, base - h - 60, w*.5, 62); ctx.fill()
        for r in range(int(h//70) - 1):
            for c in range(3): setc(ctx, hexc('#F8D57A') if (r*5 + c*3 + i) % 4 else hexc('#4E505E')); ctx.rectangle(x + off + 18 + c*(w - 36)/3, base - h + 30 + r*70, (w - 36)/3 - 12, 36); ctx.fill()
    x = 500 + off; setc(ctx, hexc('#9A8A80')); ctx.rectangle(x - 85, base - 720, 170, 720); ctx.fill(); ctx.rectangle(x - 60, base - 880, 120, 170); ctx.fill(); ctx.rectangle(x - 34, base - 960, 68, 90); ctx.fill(); ctx.rectangle(x - 6, base - 1080, 12, 130); ctx.fill()
    for r in range(11):
        for c in range(4): setc(ctx, hexc('#F8D57A') if (r*3 + c*5) % 4 else hexc('#5A5460')); ctx.rectangle(x - 70 + c*37, base - 690 + r*62, 24, 34); ctx.fill()

def airfield(ctx, t):
    sky(ctx, hexc('#8CC0DA'), hexc('#F7E4BE')); clouds(ctx, t)
    setc(ctx, hexc('#8C9AA6')); ctx.rectangle(-60, 900, 470, 400); ctx.fill(); ctx.new_path(); ctx.save(); ctx.translate(175, 905); ctx.scale(1, .45); ctx.arc(0, 0, 236, math.pi, 2*math.pi); ctx.restore(); ctx.fill()
    setc(ctx, hexc('#4A5260')); ctx.rectangle(0, 1010, 350, 290); ctx.fill(); setc(ctx, hexc('#F1ECE0')); rrect(ctx, 30, 915, 290, 66, 8); ctx.fill(); ctext(ctx, 175, 966, 'АНГАР', 52, INK)
    setc(ctx, hexc('#8FB06A')); ctx.rectangle(-800, 1290, 2700, 1200); ctx.fill(); setc(ctx, hexc('#B5AD9C')); ctx.rectangle(-800, 1370, 2700, 190); ctx.fill()
    setc(ctx, WHITE); [(ctx.rectangle(i*230 - 400, 1455, 120, 12), ctx.fill()) for i in range(10)]
def windsock(ctx, x, base, t):
    setc(ctx, hexc('#E9E2CF')); ctx.rectangle(x - 6, base - 420, 12, 420); ctx.fill()
    for k in range(5): setc(ctx, RED if k % 2 == 0 else WHITE); w = 40 - k*5; ctx.rectangle(x + k*34, base - 420 + 6*math.sin(t*6 + k*.7) + k*3, 35, w); ctx.fill()

def meadow(ctx, t):
    sky(ctx, hexc('#9CC8DC'), hexc('#F2EBD0')); clouds(ctx, t)
    for c, y, d in (('#7FB567', 1010, 70), ('#5FA052', 1130, -50)):
        setc(ctx, hexc(c)); ctx.move_to(-800, y + 40); ctx.curve_to(0, y - 120 + d, 600, y + 60 + d, 1900, y - 60); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8F9A8A')); ctx.set_line_width(12)
    for k in range(14): circle(ctx, -40 + k*90, 1185 + 8*math.sin(k*2), 34); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(40, 985, 220, 150); ctx.fill(); setc(ctx, hexc('#C79A4E')); ctx.move_to(10, 990); ctx.line_to(70, 880); ctx.line_to(230, 880); ctx.line_to(290, 990); ctx.close_path(); ctx.fill()
    setc(ctx, GREEN); rrect(ctx, 128, 1040, 50, 95, 6); ctx.fill(); setc(ctx, hexc('#5A6A7E')); ctx.rectangle(62, 1035, 42, 42); ctx.fill(); ctx.rectangle(200, 1035, 42, 42); ctx.fill()
    setc(ctx, hexc('#6FB45A')); ctx.rectangle(-800, 1225, 2700, 1300); ctx.fill()
    for k in range(40): setc(ctx, hexc('#5A9E4A')); xx = (k*157) % 1200 - 60; yy = 1270 + (k*89) % 600; ctx.move_to(xx - 12, yy); ctx.line_to(xx, yy - 26); ctx.line_to(xx + 12, yy); ctx.close_path(); ctx.fill()
def sheep(ctx, x, y, s, t, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s); setc(ctx, HAIR)
    for lx in (-45, -15, 20, 50): rrect(ctx, lx - 8, -42, 16, 44, 6); ctx.fill()
    setc(ctx, hexc('#F7F2E6'))
    for (dx, dy, r) in ((-55, -75, 36), (-20, -98, 40), (25, -98, 40), (55, -72, 36), (0, -62, 46)): circle(ctx, dx, dy, r); ctx.fill()
    by = -100 + 5*math.sin(t*4); setc(ctx, HAIR); ellipse(ctx, 92, by, 30, 38); ctx.fill(); ellipse(ctx, 62, by - 22, 18, 9); ctx.fill()
    for ex in (82, 106): setc(ctx, WHITE); circle(ctx, ex, by - 8, 11); ctx.fill(); setc(ctx, INK); circle(ctx, ex + 2, by - 8, 4); ctx.fill()
    ctx.restore()
def compass(ctx, x, y, r, ang):
    setc(ctx, (0, 0, 0, .3)); circle(ctx, x + 14, y + 20, r*1.08); ctx.fill(); setc(ctx, GOLD); circle(ctx, x, y, r*1.08); ctx.fill(); setc(ctx, hexc('#FBF6E8')); circle(ctx, x, y, r*.93); ctx.fill()
    for k in range(24): a = k*math.pi/12; setc(ctx, INK); ctx.set_line_width(8 if k % 6 == 0 else 4); ctx.move_to(x + math.cos(a)*r*.88, y + math.sin(a)*r*.88); ctx.line_to(x + math.cos(a)*r*.8, y + math.sin(a)*r*.8); ctx.stroke()
    z = r*.24
    for a, l in ((-math.pi/2, 'С'), (0, 'В'), (math.pi/2, 'Ю'), (math.pi, 'З')): ctext(ctx, x + math.cos(a)*r*.62, y + math.sin(a)*r*.62 + z*.36, l, z, RED if l == 'С' else INK)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    setc(ctx, RED); ctx.move_to(-r*.1, 0); ctx.line_to(0, -r*.72); ctx.line_to(r*.1, 0); ctx.close_path(); ctx.fill(); setc(ctx, hexc('#4E5C6E')); ctx.move_to(-r*.1, 0); ctx.line_to(0, r*.72); ctx.line_to(r*.1, 0); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 0, r*.09); ctx.fill(); ctx.restore()
def confetti(ctx, t, n=130):
    rng = np.random.RandomState(7)
    for k in range(n):
        x0, y0, v, c = rng.rand()*1200 - 60, rng.rand()*1500, 170 + rng.rand()*190, rng.randint(5)
        ctx.save(); ctx.translate(x0 + math.sin(t*2 + k)*30, (y0 + (t + 5)*v) % 1500 - 40); ctx.rotate(t*4 + k); setc(ctx, (RED, YELLOW, WHITE, GREEN, hexc('#6FB7D6'))[c]); ctx.rectangle(-12, -6, 24, 12); ctx.fill(); ctx.restore()
def screwdriver(ctx, x, y, s, rot=0.0):  # tip points down
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); setc(ctx, hexc('#C8CCD2')); ctx.rectangle(-8, 30, 16, 150); ctx.fill(); ctx.move_to(-13, 176); ctx.line_to(13, 176); ctx.line_to(9, 206); ctx.line_to(-9, 206); ctx.close_path(); ctx.fill()
    setc(ctx, RED); rrect(ctx, -26, -90, 52, 125, 20); ctx.fill(); setc(ctx, hexc('#8E1F1A')); ctx.rectangle(-10, -78, 6, 100); ctx.fill(); ctx.rectangle(6, -78, 6, 100); ctx.fill(); ctx.restore()

def s1(ctx, t):  # hook: tiny plane over a huge ocean
    cam(ctx, lerp(1.0, 1.08, smooth((t + .4)/4.6)) + .03*bump(t, 3.34), 540, 960, t, 2 + 10*bump(t, 3.34))
    seaflight(ctx, t); runner(ctx, t, 260, 3, 560, .7)
    ctx.save(); q = t > 3.3
    plane(ctx, lerp(445, 560, smooth((t + .4)/2.6)), 860 + 16*math.sin(t*3), .98, t, rot=.03*math.sin(t*2.2), look=(math.sin(t*16)*.9, 0) if q else (.8, 0), mouth=.7 if q else .1, brow=1 if q else .3); ctx.restore()
    if t < 3.3: big_card(ctx, 540, 280, 'ЧЕРЕЗ ОКЕАН', 2.1, t, bg=YELLOW, size=88, rot=-.02)
    else: big_card(ctx, 540, 280, 'ПО ОШИБКЕ?!', 3.34, t, bg=RED, fg=WHITE, size=100, rot=.03)
def s2(ctx, t):  # the hero winks
    cam(ctx, lerp(1.0, 1.08, smooth((t - 4.2)/1.8)), 540, 1000, t, 1); rays(ctx, t, base=hexc('#2F6F86'), col=(1, .9, .5))
    ra = (48, 128) if t < 5.0 else (55, 112)
    cor(ctx, 540, 1440, .85, look=(0, 0), la=(40, -55), ra=ra, smile=.9, brow=.5)
    if 5.3 < t < 5.8: wink(ctx, 540, 1440, .85)
    if t < 5.0: qmark(ctx, 230, 620, 260, t, 4.3); qmark(ctx, 860, 560, 200, t, 4.4)
def s3(ctx, t):  # New York 1938
    u = (t - 6.02)/2.6; cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 1000, t, 1)
    sky(ctx, hexc('#7FB4D2'), hexc('#F8DDB0')); clouds(ctx, t); skyline(ctx, 1280, 0, .72)
    ocean(ctx, t, 1270); bx = lerp(150, 560, u); setc(ctx, hexc('#C7483A')); ctx.move_to(bx - 200, 1330); ctx.line_to(bx + 220, 1330); ctx.line_to(bx + 170, 1410); ctx.line_to(bx - 170, 1410); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, bx - 120, 1262, 230, 70, 10); ctx.fill(); setc(ctx, hexc('#26334F')); ctx.rectangle(bx - 40, 1195, 46, 70); ctx.fill()
    for k in range(5): setc(ctx, hexc('#5A6A7E')); circle(ctx, bx - 90 + k*42, 1297, 12); ctx.fill()
    for k in range(3): a = (t*.7 + k/3) % 1; setc(ctx, (1, 1, 1, .6*(1 - a))); circle(ctx, bx - 20 - a*90, 1180 - a*110, 18 + a*30); ctx.fill()
    big_card(ctx, 540, 210, 'НЬЮ-ЙОРК', 6.2, t, bg=WHITE, size=92, rot=-.02); big_card(ctx, 540, 375, '1938 ГОД', 7.14, t, bg=RED, fg=WHITE, size=72, rot=.02)
def s4(ctx, t):  # his dream on the map
    cam(ctx, lerp(1.0, 1.07, smooth((t - 8.62)/3.3)), 540, 1000, t, 1); office(ctx, hexc('#A9744E'), hexc('#9C6844'))
    setc(ctx, LDARK); ctx.rectangle(70, 455, 940, 660); ctx.fill(); ctx.save(); ctx.translate(90, 475); atlas(ctx); ctx.restore()
    P0, P1, P2 = (90 + 252, 475 + 292), (90 + 480, 475 + 60), (90 + 704, 475 + 222)
    u = clamp((t - 10.1)/1.5)
    if t > 10.1: x, y = dots(ctx, (P0, P1, P2), u); ctx.save(); plane(ctx, x, y - 26, .2, t, rot=lerp(-.5, .5, u)); ctx.restore()
    for (x, y), lab, t0, dy in ((P0, 'НЬЮ-ЙОРК', 10.55, 62), (P2, 'ИРЛАНДИЯ', 11.15, 92)):
        setc(ctx, RED); circle(ctx, x, y, 17); ctx.fill(); setc(ctx, WHITE); circle(ctx, x, y, 7); ctx.fill()
        if t > t0: ctext(ctx, x, y + dy, lab, 42, INK)
    cor(ctx, 540, 1440, .52, look=(.4, -1), la=(55, 105), ra=(55, 105), smile=.9, brow=.7)
    heart(ctx, 400, 1010 + 8*math.sin(t*5), .45); heart(ctx, 690, 1000 + 8*math.sin(t*5 + 2), .35)
    tag_card(ctx, 130, 190, 820, 'ЛЁТЧИК', 'ДУГЛАС КОРРИГАН', hexc('#2F7F9A'), 8.75, t, icon='Л')
def s5(ctx, t):  # officials refuse
    if t < 13.45:
        cam(ctx, lerp(1.0, 1.06, smooth((t - 11.95)/1.5)), 540, 1000, t, 1 + 12*bump(t, 12.75)); office(ctx, hexc('#5E7A86'), hexc('#557079'))
        for i, (x, o) in enumerate(((330, OFF1), (760, OFF2))): person(ctx, x, 1420, .6, o, dict(look=(0, .2), brow=-1, mouth=mtalk(t + i*.1, 12.1, 13.4), la=(30, 20), ra=(60, 115 + 12*math.sin(t*14 + i*2)) if i else (30, 20)))
        mous(ctx, 330, 1420, .6); bowler(ctx, 760, 1420, .6)
        setc(ctx, LDARK); ctx.rectangle(60, 1280, 960, 190); ctx.fill(); setc(ctx, hexc('#8A5A3A')); ctx.rectangle(35, 1255, 1010, 38); ctx.fill()
        for k in range(5): setc(ctx, WHITE if k % 2 else hexc('#E9E2CF')); ctx.rectangle(830 + (k % 2)*8, 1237 - k*18, 150, 18); ctx.fill()
        big_card(ctx, 540, 300, 'ЗАПРЕЩЕНО!', 12.7, t, bg=RED, fg=WHITE, size=110, rot=-.05)
    else:
        cam(ctx, lerp(1.0, 1.08, smooth((t - 13.45)/1.95)), 540, 1000, t, 1 + 10*bump(t, 14.45)); airfield(ctx, t)
        off = t > 14.45; d = clamp((t - 14.45)/.25)
        plane(ctx, 520, 1240 + 12*d, .98, t, spin=False, wheelr=not off, rot=.09*d, look=(math.sin(t*10)*.6, .3), brow=1, mouth=.5 if off else .1, wob=1)
        if off:
            wx = 625 + (t - 14.45)*330; wy = 1412 - abs(math.sin((t - 14.45)*7))*70*math.exp(-(t - 14.45)*1.6); setc(ctx, hexc('#1E1B1A')); circle(ctx, wx, wy, 42); ctx.fill(); setc(ctx, GOLD); circle(ctx, wx, wy, 17); ctx.fill()
            for k in range(6): a = clamp((t - 14.45)/.8); setc(ctx, (.75, .72, .66, .6*(1 - a))); circle(ctx, 620 + math.cos(k)*150*a, 1400 + math.sin(k)*60*a, 45); ctx.fill()
        big_card(ctx, 540, 300, 'РАЗВАЛЮХА!', 14.45, t, bg=YELLOW, size=100, rot=.04)
def s6(ctx, t):  # "then I'll fly home to California"
    cam(ctx, lerp(1.0, 1.08, smooth((t - 15.4)/3.0)), 540, 1000, t, 1); airfield(ctx, t); windsock(ctx, 600, 1300, t)
    plane(ctx, 820, 1200, .72, t, spin=False, flip=-1, pilot=False)
    ra = (40, 20) if t < 17.0 else (95, -5)
    cor(ctx, 360, 1440, .7, flip=-1, look=(.2 if t < 17 else .7, 0), la=(45, -60), ra=ra, mouth=mtalk(t, 16.85, 18.36) if t > 16.8 else .1, smile=.8 if t < 16.8 else 0, brow=.5)
    person(ctx, 860, 1450, .62, OFF1, dict(flip=-1, look=(.8, 0), la=(20, 10), ra=(55, 110), brow=.4 if t < 17 else -.2, smile=.5)); mous(ctx, 860, 1450, .62)
    if t > 17.65:
        k = back_out((t - 17.65)/.3); ctx.save(); ctx.translate(540, 560); ctx.scale(k, k); setc(ctx, LDARK); ctx.rectangle(-12, 0, 24, 190) if False else None
        setc(ctx, (0, 0, 0, .25)); ctx.move_to(-372, 12); ctx.line_to(-270, -78); ctx.line_to(370, -78); ctx.line_to(370, 102); ctx.line_to(-270, 102); ctx.close_path(); ctx.fill()
        setc(ctx, GREEN); ctx.move_to(-380, 0); ctx.line_to(-280, -90); ctx.line_to(360, -90); ctx.line_to(360, 90); ctx.line_to(-280, 90); ctx.close_path(); ctx.fill(); ctext(ctx, 30, 24, 'КАЛИФОРНИЯ', 74, WHITE); ctx.restore()
    big_card(ctx, 540, 280, '«ПОЛЕЧУ ДОМОЙ»', 17.1, t, bg=WHITE, size=78, rot=-.02)
def s7(ctx, t):  # take-off west, U-turn east, vanishes in clouds
    cam(ctx, lerp(1.0, 1.06, smooth((t - 18.4)/2.9)), 540, 960, t, 2)
    sky(ctx, hexc('#78B8DA'), hexc('#F6E6C2')); skyline(ctx, 1700, 0); setc(ctx, hexc('#8FB06A')); ctx.rectangle(-800, 1420, 2700, 1200); ctx.fill()
    setc(ctx, WHITE); puff(ctx, 160, 420, .6, .8)
    if t < 19.15: u = smooth((t - 18.4)/.75); plane(ctx, lerp(850, 430, u), lerp(1100, 830, u), .8, t, flip=-1, rot=-.22)
    elif t < 19.6:
        u = (t - 19.15)/.45; f = math.cos(u*math.pi); f = f if abs(f) > .12 else .12*(1 if f > 0 else -1)
        ctx.save(); ctx.translate(430 - 30*math.sin(u*math.pi), lerp(830, 800, u)); ctx.scale(abs(f), 1); plane(ctx, 0, 0, .8, t, flip=-1 if f > 0 else 1, rot=0); ctx.restore()
    else: u = smooth((t - 19.6)/1.0); plane(ctx, lerp(430, 1060, u), lerp(800, 760, u), .8*lerp(1, .75, u), t, rot=-.05)
    for (dx, dy, s, sp) in ((900, 820, 1.35, 1), (1080, 640, 1.2, .6), (760, 960, .9, 1.2)): puff(ctx, dx + (1 - smooth((t - 19.3)/.9))*600*sp, dy, s, 1)
    if t > 20.5: setc(ctx, WHITE); qmark(ctx, 880, 880, 230, t, 20.5, RED)
    def arrow(x, y, d, col, lab):
        k = back_out((t - (18.55 if d < 0 else 19.4))/.3); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); setc(ctx, col); ctx.move_to(d*250, 0); ctx.line_to(d*140, -100); ctx.line_to(d*140, -55); ctx.line_to(-d*240, -55); ctx.line_to(-d*240, 55); ctx.line_to(d*140, 55); ctx.line_to(d*140, 100); ctx.close_path(); ctx.fill(); ctext(ctx, -d*45, 22, lab, 60, WHITE); ctx.restore()
    if t < 19.35: arrow(540, 300, -1, GREEN, 'ЗАПАД')
    else: arrow(540, 300, 1, RED, 'ВОСТОК')
def cabin(ctx, t, fuel):
    setc(ctx, hexc('#6E6253')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#5E5346'))
    for i in range(-3, 9): ctx.rectangle(i*200, -400, 22, 1800); ctx.fill()
    for x in (90, 620):
        setc(ctx, hexc('#3A3D48')); rrect(ctx, x - 16, 504, 402, 332, 44); ctx.fill(); ctx.save(); rrect(ctx, x, 520, 370, 300, 34); ctx.clip()
        setc(ctx, hexc('#2B3F6E')); ctx.rectangle(x, 500, 400, 330); ctx.fill(); setc(ctx, hexc('#28476E')); ctx.rectangle(x, 730, 400, 120); ctx.fill()
        for k in range(8): setc(ctx, (1, 1, .9, .8)); circle(ctx, x + (k*k*53 + 40) % 360, 540 + (k*k*29 + k*47) % 160, 4); ctx.fill()
        puff(ctx, x + 420 - ((t*300 + x) % 700), 660, .45, .75); ctx.restore()
    setc(ctx, hexc('#A33E33')); rrect(ctx, 760, 900, 330, 260, 30); ctx.fill(); setc(ctx, hexc('#8E1F1A')); ctx.rectangle(800, 900, 18, 260); ctx.fill(); ctext(ctx, 940, 1050, 'БАК', 68, WHITE)   # tank
    setc(ctx, hexc('#4A4036')); ctx.rectangle(-800, 1440, 2700, 1000); ctx.fill(); setc(ctx, hexc('#3A322A'))
    for i in range(-4, 14): ctx.rectangle(i*150, 1440, 8, 900); ctx.fill()
    for k in range(6): a = (t*1.5 + k/6) % 1; setc(ctx, YELLOW); ellipse(ctx, 835, 1160 + a*a*260, 10, 16); ctx.fill()
    if fuel > 0:
        setc(ctx, hexc('#F4BE3C', .85)); ctx.new_path(); ctx.move_to(-200, 2000); ctx.line_to(-200, 1440 - fuel*60)
        for i in range(-2, 13): ctx.line_to(i*100, 1440 - fuel*60 + 8*math.sin(t*6 + i))
        ctx.line_to(1300, 2000); ctx.close_path(); ctx.fill()
def s8(ctx, t):  # fuel leak
    cam(ctx, lerp(1.0, 1.07, smooth((t - 21.3)/1.85)), 540, 1000, t, 3 + 8*bump(t, 22.1), .015*math.sin(t*3)); cabin(ctx, t, clamp((t - 21.5)/1.3))
    cor(ctx, 400, 1440, .75, look=(.5, 1), la=(50, 115), ra=(50, 115), mouth=.9 if t > 22.05 else .1, brow=1.1, sweat=True)
    setc(ctx, hexc('#F4BE3C', .55)); f = clamp((t - 21.5)/1.3); ctx.rectangle(-200, 1440 - f*60, 1500, 120) if f > 0 else None; ctx.fill()
    big_card(ctx, 540, 300, 'ПОТЁК БЕНЗИН!', 22.1, t, bg=RED, fg=WHITE, size=84, rot=-.03)
def s9(ctx, t):  # the screwdriver
    if t < 25.66:
        cam(ctx, lerp(1.0, 1.08, smooth((t - 23.15)/2.5)), 540, 1000, t, 2 + 14*bump(t, 24.65) + 10*bump(t, 25.0), .012*math.sin(t*3)); cabin(ctx, t, 1 - .6*clamp((t - 25.0)/.6))
        st = abs(math.sin((t - 24.3)*9)) if t > 24.4 else 1
        ra = (70, 112) if t < 24.4 else (52 - 24*(1 - st), 5)
        x0 = 420; cor(ctx, x0, 1440, .72, look=(.7, -.5) if t < 24.4 else (.8, 1), la=(30, 20), ra=ra, smile=.9 if t < 24.4 else 0, mouth=.4, brow=-.6 if t > 24.4 else .8)
        hx, hy = hand(1, ra, x0, 1440, .72); screwdriver(ctx, hx, hy, .95, 0 if t > 24.4 else 2.7); setc(ctx, SKIN); circle(ctx, hx, hy, 24); ctx.fill()
        setc(ctx, hexc('#F4BE3C', .5)); ctx.rectangle(-200, 1440 - 60*(1 - .6*clamp((t - 25.0)/.6)), 1500, 90); ctx.fill()
        if t > 24.6:
            setc(ctx, hexc('#12100E')); ellipse(ctx, 640, 1452, 66*clamp((t - 24.6)/.4), 20*clamp((t - 24.6)/.4)); ctx.fill()
            for k in range(7): a = ((t - 24.6)*2.2 + k/7) % 1; setc(ctx, YELLOW); circle(ctx, 640 + math.cos(-.4 - k*.38)*130*a, 1440 + math.sin(-.4 - k*.38)*150*a + 90*a*a, 9*(1 - a) + 2); ctx.fill()
        big_card(ctx, 540, 300, 'ОТВЁРТКА', 23.92, t, bg=YELLOW, size=88, rot=-.02) if t < 24.75 else big_card(ctx, 540, 300, 'ДЫРА В ПОЛУ!', 24.75, t, bg=RED, fg=WHITE, size=88, rot=.03)
    else:
        cam(ctx, lerp(1.0, 1.08, smooth((t - 25.66)/1.5)), 540, 960, t, 2); seaflight(ctx, t, True); runner(ctx, t, 420, 3, 500, .6, .5)
        plane(ctx, 590, 800 + 14*math.sin(t*4), 1.0, t, leak=clamp((t - 25.7)/.5), rot=.02*math.sin(t*3), look=(.4, .4), brow=.5)
def s10(ctx, t):  # 28 hours
    cam(ctx, lerp(1.0, 1.05, smooth((t - 27.15)/2.65)), 540, 960, t, 1)
    n = .5 + .5*math.cos((t - 27.15)*4.2); n = n if t < 28.65 else 0  # day/night flicker
    c = lambda a, b: tuple(lerp(hexc(a)[i], hexc(b)[i], n) for i in range(4))
    if t < 28.65:
        sky(ctx, c('#78B8DA', '#22335E'), c('#F6E6C2', '#7A7FB0')); a = (t - 27.15)*4.2
        for ph, col in ((0, hexc('#F4EBC8')), (math.pi, hexc('#FFD65A'))): setc(ctx, col); circle(ctx, 540 + 640*math.sin(a + ph), 1120 - 610*math.cos(a + ph), 70); ctx.fill()
        ocean(ctx, t, 1120, c('#2F7F9A', '#28476E'), c('#256B85', '#1F3A5E')); runner(ctx, t, 700, 3, 620, .6, .7)
        plane(ctx, 540, 900 + 12*math.sin(t*5), .9, t, look=(.5, 0), brow=-.3); big_card(ctx, 540, 290, '28 ЧАСОВ', 27.55, t, bg=YELLOW, size=120, rot=-.02)
    else:
        meadow(ctx, t); u = clamp((t - 28.65)/1.0); e = 1 - (1 - u)**2
        b = abs(math.sin((t - 29.15)*9))*30*clamp(1 - (t - 29.15)/.5) if t > 29.15 else 0
        plane(ctx, lerp(0, 470, e), lerp(620, 1235, clamp(u*1.9)) - b, .95, t, rot=lerp(.16, -.03, clamp(u*1.7)), look=(.5, .2), brow=.8, mouth=.4); sheep(ctx, 960, 1440, .95, t, -1)
        if t > 29.15:
            for k in range(5): a = clamp((t - 29.15)/.6); setc(ctx, (.8, .74, .6, .6*(1 - a))); circle(ctx, 420 - k*70*a, 1410 - 20*a, 30 + 30*a); ctx.fill()
def s11(ctx, t):  # Ireland!
    if t < 30.74:
        cam(ctx, lerp(1.0, 1.06, smooth((t - 29.8)/.9)) + .04*bump(t, 30.0), 540, 1000, t, 1 + 8*bump(t, 30.0)); meadow(ctx, t)
        plane(ctx, 800, 1170, .62, t, spin=False, flip=-1, pilot=False)
        for x, s, f in ((120, .95, 1), (330, .7, 1)): sheep(ctx, x, 1420, s, t + x, f)
        person(ctx, 560, 1440, .6, IRI, dict(look=(0, 0), brow=1.1, mouth=.9, la=(50, 115), ra=(50, 115))); peak(ctx, 560, 1440, .6, hexc('#3E6040'))
        setc(ctx, LDARK); ctx.rectangle(925, 520, 14, 910); ctx.fill()
        for k, c in enumerate((GREEN, WHITE, hexc('#EE8A3A'))):
            setc(ctx, c); ctx.rectangle(925 - (k + 1)*62, 524 + 5*math.sin(t*6 + k), 63, 130); ctx.fill()
        big_card(ctx, 540, 300, 'ИРЛАНДИЯ!', 30.0, t, bg=GREEN, fg=WHITE, size=110, rot=-.03)
    else:
        cam(ctx, lerp(1.0, 1.09, smooth((t - 30.74)/2.9)), 540, 1000, t, 1); meadow(ctx, t)
        plane(ctx, 200, 1150, .55, t, spin=False, pilot=False); sheep(ctx, 975, 1470, .8, t, -1)
        sh = t > 32.84; ra = (62, 78) if sh else (40, 30); la = (62, 78) if sh else (30, 20)
        cor(ctx, 350, 1440, .7, look=(.9, 0) if not sh else (math.sin(t*9), -.2), la=la, ra=ra, mouth=mtalk(t, 31.86, 33.6) if t > 31.8 else .1, smile=.8 if t < 31.8 else 0, brow=1)
        person(ctx, 770, 1440, .66, IRI, dict(flip=-1, look=(1, 0), brow=1.0, mouth=.7 if sh else .15, la=(20, 10), ra=(55, 130) if sh else (20, 10))); peak(ctx, 770, 1440, .66, hexc('#3E6040'))
        if t < 32.84: big_card(ctx, 540, 320, '«Я ИЗ НЬЮ-ЙОРКА»', 32.2, t, bg=WHITE, size=72, rot=-.02)
        else: big_card(ctx, 540, 320, '«А ГДЕ ЭТО Я?»', 32.95, t, bg=YELLOW, size=86, rot=.03)
def s12(ctx, t):  # the compass
    cam(ctx, lerp(1.0, 1.12, smooth((t - 33.67)/1.2)), 540, 900, t, 2); setc(ctx, LEATHER); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, LDARK)
    for i in range(-3, 16): ctx.rectangle(-800, i*160, 2700, 8); ctx.fill()
    compass(ctx, 540, 860, 400, math.sin(t*5)*2.4 + t*2)
def licence(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); setc(ctx, (0, 0, 0, .25)); rrect(ctx, -240, -150, 500, 320, 20); ctx.fill(); setc(ctx, hexc('#FBF3DC')); rrect(ctx, -250, -160, 500, 320, 20); ctx.fill()
    setc(ctx, hexc('#2F7F9A')); rrect(ctx, -250, -160, 500, 76, 20); ctx.fill(); ctext(ctx, 0, -104, 'ПРАВА ПИЛОТА', 50, WHITE); ctx.save(); ctx.rectangle(-225, -65, 170, 200); ctx.clip(); setc(ctx, hexc('#A9D0DC')); ctx.paint(); cor(ctx, -140, 325, .5, look=(0, 0), smile=.8); ctx.restore()
    setc(ctx, hexc('#BDB6A4')); [(rrect(ctx, -30, -50 + k*46, (240, 190, 220, 130)[k], 20, 6), ctx.fill()) for k in range(4)]; ctx.restore()
def s13(ctx, t):  # the "punishment"
    cam(ctx, lerp(1.0, 1.07, smooth((t - 34.83)/3.0)), 540, 1000, t, 1 + 9*bump(t, 36.9)); office(ctx, hexc('#5E7A86'), hexc('#557079'))
    g = smooth((t - 36.1)/.5); ra = (lerp(40, 92, g), lerp(110, 12, g))
    cor(ctx, 250, 1440, .62, look=(1, 0), la=(45, -60), ra=(20, 10) if t < 36.9 else (50, 125), brow=1 if t < 36.9 else .4, mouth=.15, smile=0 if t < 37.0 else 1, sweat=t < 36.9)
    ra2 = (82, 10) if t > 36.05 else (45, 120)
    person(ctx, 800, 1440, .66, OFF1, dict(flip=-1, look=(1, 0), brow=-1 if t < 36.9 else -.4, la=(20, 10), ra=ra2, mouth=.1)); mous(ctx, 800, 1440, .66)
    if t > 36.05:
        hx, hy = hand(1, ra2, 800, 1440, .66, -1); licence(ctx, hx + 10, hy - 60, .56, -.08 + .03*math.sin(t*6)); setc(ctx, SKIN); circle(ctx, hx, hy, 20); ctx.fill()
        big_card(ctx, 540, 235, 'ВСЕГО', 36.5, t, bg=WHITE, size=64, rot=-.03); big_card(ctx, 540, 440, '14 ДНЕЙ!', 36.88, t, bg=YELLOW, size=116, rot=.02)
    else: big_card(ctx, 540, 320, 'НАКАЗАНИЕ?', 35.5, t, bg=RED, fg=WHITE, size=96, rot=-.03)
def s14(ctx, t):  # Broadway parade
    u = (t - 37.87)/2.84; cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 1000, t, 2)
    sky(ctx, hexc('#7FB4D2'), hexc('#F8DDB0')); skyline(ctx, 1260, 0, .82)
    setc(ctx, hexc('#8C8A88')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    tops = [hexc(c) for c in ('#8E3B36', '#4E6E8E', '#C79A3E', '#4F7A4F', '#6A4A8E', '#B08A3E', '#C7783E')]
    for r in range(3):
        for k in range(13):
            x = -30 + k*95 + (r % 2)*46; y = 1150 + r*62 - abs(math.sin(t*7 + k*1.3 + r))*20; c = tops[(k*3 + r) % 7]; sk = SKIN if (k + r) % 3 else SKIN2
            setc(ctx, c); rrect(ctx, x - 36, y + 26, 72, 130, 24); ctx.fill(); ctx.set_line_width(19); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for d in (-1, 1): ctx.move_to(x + d*30, y + 48); ctx.line_to(x + d*50, y - 28 + 10*math.sin(t*9 + k + d)); ctx.stroke()
            setc(ctx, sk); circle(ctx, x, y, 34); ctx.fill(); setc(ctx, hexc(('#1E1B1A', '#7A4A2A', '#A06A3A')[(k + r) % 3])); ctx.new_path(); ctx.arc(x, y - 6, 36, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
            for d in (-1, 1): setc(ctx, WHITE); circle(ctx, x + d*12, y + 5, 9); ctx.fill(); setc(ctx, INK); circle(ctx, x + d*12, y + 5, 3.5); ctx.fill()
            setc(ctx, hexc('#5a1a1a')); ellipse(ctx, x, y + 21, 8, 6); ctx.fill()
    cx = lerp(440, 620, u)
    confetti(ctx, t)
    ctx.save(); ctx.rectangle(-800, -400, 2700, 1750); ctx.clip(); cor(ctx, cx - 20, 1480, .6, look=(0, 0), la=(130 + 15*math.sin(t*9), 25), ra=(130 - 15*math.sin(t*9), 25), smile=1, brow=.7); ctx.restore()
    setc(ctx, hexc('#26334F')); rrect(ctx, cx - 330, 1250, 480, 170, 40); ctx.fill(); rrect(ctx, cx + 80, 1270, 280, 150, 30); ctx.fill(); setc(ctx, BRASS); rrect(ctx, cx + 346, 1262, 24, 150, 10); ctx.fill(); ctx.rectangle(cx - 310, 1330, 640, 10); ctx.fill()
    setc(ctx, hexc('#FFE9A0')); circle(ctx, cx + 372, 1320, 28); ctx.fill()
    for wx in (-210, 240): setc(ctx, hexc('#141417')); circle(ctx, cx + wx, 1420, 66); ctx.fill(); setc(ctx, hexc('#C9BFA6')); circle(ctx, cx + wx, 1420, 44); ctx.fill(); wheel(ctx, cx + wx, 1420, 38, t*5)
    big_card(ctx, 540, 240, 'КАК ГЕРОЯ!', 38.95, t, bg=RED, fg=WHITE, size=84, rot=-.02) if t < 39.9 else big_card(ctx, 540, 240, 'МИЛЛИОН ЧЕЛОВЕК', 39.9, t, bg=YELLOW, size=76, rot=.02)
def s15(ctx, t):  # "simply a mistake"
    cam(ctx, lerp(1.0, 1.1, smooth((t - 40.71)/2.4)), 540, 1000, t, 1); office(ctx, hexc('#8A5A5E'), hexc('#7E5055'))
    sp = t > 41.9
    cor(ctx, 540, 1440, .78, look=(0, 0), la=(62, 78) if sp else (30, 20), ra=(62, 78) if sp else (30, 20), mouth=mtalk(t, 41.9, 42.6), smile=.9 if t > 42.65 or not sp else 0, brow=.9)
    if t > 42.7: wink(ctx, 540, 1440, .78)
    for i, (x, o, h) in enumerate(((95, REP1, fedora), (985, REP2, bowler))):
        fl = 1 if x < 540 else -1; person(ctx, x, 1470, .5, o, dict(look=(1, 0), flip=fl, la=(20, 10), ra=(78, 25), brow=.7)); h(ctx, x, 1470, .5)
        hx, hy = hand(1, (78, 25), x, 1470, .5, fl); setc(ctx, hexc('#2A2A30')); ctx.save(); ctx.translate(hx, hy); ctx.rotate(fl*.5); rrect(ctx, -9, -60, 18, 80, 8); ctx.fill(); setc(ctx, hexc('#C8CCD2')); ellipse(ctx, 0, -76, 25, 31); ctx.fill(); ctx.restore(); setc(ctx, SKIN if i == 0 else SKIN2); circle(ctx, hx, hy, 16); ctx.fill()
    big_card(ctx, 540, 320, '«ПРОСТО ОШИБСЯ»', 42.2, t, bg=WHITE, size=76, rot=-.02)
def s16(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 43.1)/2.2)), 540, 1000, t, 1); rays(ctx, t, base=hexc('#2F6F86'), col=(1, .9, .5))
    plane(ctx, 540 + 10*math.sin(t*2), 660 + 12*math.sin(t*4), .62, t, pilot=False, spin=True)
    person(ctx, 160, 1430, .46, OFF1, dict(look=(1, 0), brow=-1, la=(20, 10), ra=(50, 125))); mous(ctx, 160, 1430, .46); person(ctx, 925, 1430, .46, IRI, dict(flip=-1, look=(1, 0), smile=.8, la=(20, 10), ra=(130, 20))); peak(ctx, 925, 1430, .46, hexc('#3E6040'))
    ra = (60, 100); cor(ctx, 540, 1440, .62, look=(0, 0), la=(45, -60), ra=ra, smile=1, brow=.6); hx, hy = hand(1, ra, 540, 1440, .62); compass(ctx, hx + 12, hy - 30, 56, t*4); setc(ctx, SKIN); circle(ctx, hx, hy + 26, 18); ctx.fill()
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 43.2, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.2), (s2, 6.02), (s3, 8.62), (s4, 11.95), (s5, 15.4), (s6, 18.4), (s7, 21.3), (s8, 23.15), (s9, 27.15), (s10, 29.8), (s11, 33.67), (s12, 34.83), (s13, 37.87), (s14, 40.71), (s15, 43.1), (s16, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else V(b); SCENES.append((_a, b, (lambda g: lambda ctx, t: g(ctx, R(t)))(f))); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]] + [V(x) for x in (13.45, 25.66, 28.65, 30.74)])
