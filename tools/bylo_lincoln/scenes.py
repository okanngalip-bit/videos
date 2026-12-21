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
# ---------- «Линкольн и дуэль на палашах»: Иллинойс, 1842 ----------
# words.json уже в итоговом времени (озвучка ускорена в 1.1 раза), сцены — время ролика
LHAIR = hexc('#1E1B1A')
LINC = dict(top=hexc('#2A2730'), pants=hexc('#24222A'), shoes=hexc('#151515'), collar=hexc('#F4EFE4'), buttons=hexc('#5A5560'), hair=LHAIR, brow=LHAIR, beardc=LHAIR)
SHI = dict(top=hexc('#3F6E4E'), pants=hexc('#C9B48A'), shoes=hexc('#2A1E16'), collar=hexc('#F4EFE4'), buttons=GOLD, belt=hexc('#2A3A2E'), hair=hexc('#6A3A22'), brow=hexc('#5A2E1A'))
FR1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F4EFE4'), buttons=GOLD, hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
FR2 = dict(top=hexc('#4E6E8E'), pants=hexc('#4A3A2E'), shoes=hexc('#2A1E16'), collar=hexc('#F4EFE4'), hair=hexc('#A06A3A'), brow=hexc('#7A4A2A'), skin=SKIN2)
CIT1 = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hair=hexc('#5A3A26'))
CIT2 = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#6E5A46'), apron=hexc('#E9E2CF'), lady=True, hair=hexc('#7A4A2A'), shoes=hexc('#2A1E16'))
CIT3 = dict(kind='dress', top=hexc('#4F7A4F'), skirt=hexc('#C7A86A'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A1E16'), skin=SKIN2)
WOOD = [hexc('#C9A27A'), hexc('#B98E62'), hexc('#D9B98A'), hexc('#A87C52')]

def stovepipe(ctx, x, y, s, col=hexc('#1A181C')):
    hy = y - 680*s
    setc(ctx, col); rrect(ctx, x - 160*s, hy - 120*s, 320*s, 34*s, 14*s); ctx.fill()
    ctx.move_to(x - 112*s, hy - 104*s); ctx.line_to(x - 104*s, hy - 400*s); ctx.line_to(x + 104*s, hy - 400*s); ctx.line_to(x + 112*s, hy - 104*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3A3640')); ctx.rectangle(x - 110*s, hy - 160*s, 220*s, 30*s); ctx.fill()

def bowtie(ctx, x, y, s, col=hexc('#111114')):
    cy = y - 556*s; setc(ctx, col)
    for d in (-1, 1):
        ctx.move_to(x, cy); ctx.line_to(x + d*48*s, cy - 24*s); ctx.line_to(x + d*48*s, cy + 24*s); ctx.close_path(); ctx.fill()
    circle(ctx, x, cy, 12*s); ctx.fill()

def lincoln(ctx, x, y, s, pose, pres=False, flip=1):
    d = dict(pose); d['flip'] = flip
    if pres: d['beard'] = 40
    person(ctx, x, y, s, LINC, d); bowtie(ctx, x, y, s)
    if pres: stovepipe(ctx, x, y, s)

def shields(ctx, x, y, s, pose, flip=1):
    d = dict(pose); d['flip'] = flip; person(ctx, x, y, s, SHI, d)
    hy = y - 680*s; setc(ctx, SHI['hair'])
    for dd in (-1, 1): rrect(ctx, x + dd*112*s - 14*s, hy - 10*s, 28*s, 80*s, 12*s); ctx.fill()  # sideburns
    bowtie(ctx, x, y, s, hexc('#8E3B36'))

def palash(ctx, x, y, s, ang, L=1.0):
    """cavalry broadsword; (x,y) = hand on the grip, ang = direction of the blade (0 = up, radians clockwise)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); rrect(ctx, -11, -10, 22, 70, 8); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 66, 15); ctx.fill()
    ctx.set_line_width(9); ctx.new_path(); ctx.move_to(-46, -12); ctx.curve_to(-60, 30, -30, 64, 0, 66); ctx.stroke()
    rrect(ctx, -46, -22, 92, 16, 6); ctx.fill()
    bl = 520*L
    setc(ctx, hexc('#D8DEE4')); ctx.move_to(-16, -22); ctx.line_to(-16, -bl + 40); ctx.curve_to(-14, -bl, 4, -bl - 10, 16, -bl - 20); ctx.line_to(16, -22); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9AA6B2')); ctx.rectangle(-3, -bl + 30, 6, bl - 60); ctx.fill()
    setc(ctx, (1, 1, 1, .7)); ctx.rectangle(-12, -bl + 60, 5, bl - 120); ctx.fill()
    ctx.restore()

def letter(ctx, x, y, s, rot, sig='РЕБЕККА', show_sig=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); rrect(ctx, -190, -240, 400, 500, 10); ctx.fill()
    setc(ctx, hexc('#F6EED8')); rrect(ctx, -200, -250, 400, 500, 10); ctx.fill()
    setc(ctx, hexc('#8C7E66'))
    for k in range(7): ctx.rectangle(-160, -200 + k*48, (300, 260, 310, 240, 290, 200, 270)[k], 12); ctx.fill()
    if show_sig: ctext(ctx, 40, 200, sig, 52, hexc('#2F3E7A'))
    ctx.restore()

def quill(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F1ECE0')); ctx.move_to(0, 0); ctx.curve_to(-40, -120, -20, -260, 30, -320); ctx.curve_to(40, -220, 30, -100, 0, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2A30')); ctx.set_line_width(4); ctx.move_to(0, 0); ctx.line_to(22, -300); ctx.stroke()
    ctx.restore()

def candle(ctx, x, y, s, t):
    g = cairo.RadialGradient(x, y - 120*s, 5, x, y - 120*s, 260*s); g.add_color_stop_rgba(0, 1, .85, .4, .45); g.add_color_stop_rgba(1, 1, .85, .4, 0)
    ctx.set_source(g); circle(ctx, x, y - 120*s, 260*s); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, x - 22*s, y - 110*s, 44*s, 110*s, 6*s); ctx.fill()
    setc(ctx, GOLD); ellipse(ctx, x, y, 60*s, 14*s); ctx.fill()
    fl = 1 + .1*math.sin(t*13); setc(ctx, hexc('#F08A2E')); ellipse(ctx, x, y - 140*s, 14*s, 30*s*fl); ctx.fill()
    setc(ctx, hexc('#FFE08A')); ellipse(ctx, x, y - 134*s, 7*s, 16*s*fl); ctx.fill()

def gazette(ctx, x, y, s, rot=0.0, cartoon=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -290, -370, 600, 760, 12); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -300, -380, 600, 760, 12); ctx.fill()
    ctext(ctx, 0, -290, 'ГАЗЕТА', 78, INK); setc(ctx, INK); ctx.rectangle(-260, -262, 520, 8); ctx.fill()
    ctext(ctx, 0, -180, 'ПИСЬМО РЕБЕККИ', 50, RED)
    setc(ctx, hexc('#DCD3BE')); ctx.rectangle(-260, -130, 300, 420); ctx.fill()
    if cartoon:  # caricature: Shields as a puffed-up dandy
        ctx.save(); ctx.rectangle(-260, -130, 300, 420); ctx.clip()
        shields(ctx, -110, 430, .5, dict(look=(.5, -.4), brow=-.4, smile=.3, la=(150, 30), ra=(20, 10)))
        ctx.restore()
    setc(ctx, hexc('#BDB6A4'))
    for k in range(9): ctx.rectangle(70, -120 + k*46, 190, 16); ctx.fill()
    ctx.restore()

def tree(ctx, x, base, s, t, branch=True, cut_t=None):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#6E4A2E')); ctx.move_to(-50, 0); ctx.curve_to(-40, -300, -60, -600, -20, -900); ctx.line_to(30, -900); ctx.curve_to(10, -600, 40, -300, 60, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4F7A3A'))
    for (cx, cy, r) in ((-120, -980, 200), (90, -1040, 210), (0, -1180, 200), (-220, -1120, 150), (200, -900, 150)):
        circle(ctx, cx + 6*math.sin(t*1.3 + cx), cy, r); ctx.fill()
    ctx.restore()

def branch_obj(ctx, x, y, s, rot):  # willow branch (x,y) = cut point
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6E4A2E')); ctx.move_to(0, -12); ctx.curve_to(-150, -30, -300, -10, -420, 30); ctx.line_to(-420, 44); ctx.curve_to(-300, 10, -150, 0, 0, 12); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6FA04A'))
    for k in range(9):
        lx = -60 - k*42; ly = -14 + k*4 + (k % 2)*20
        ctx.save(); ctx.translate(lx, ly); ctx.rotate(.5 + (k % 3)*.4); ellipse(ctx, 0, 30, 12, 34); ctx.fill(); ctx.restore()
    ctx.restore()

def river(ctx, y0, t):
    setc(ctx, hexc('#4F8EB0')); ctx.rectangle(-800, y0, 2700, 1600); ctx.fill()
    setc(ctx, (1, 1, 1, .35)); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(10):
        wx = ((k*233 + t*60) % 1400) - 200; wy = y0 + 60 + (k*97) % 500
        ctx.move_to(wx, wy); ctx.line_to(wx + 90, wy); ctx.stroke()

def boat(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y + 8*math.sin(t*2)); ctx.scale(s, s)
    setc(ctx, hexc('#6E4A2E')); ctx.move_to(-220, -40); ctx.line_to(220, -40); ctx.line_to(170, 40); ctx.line_to(-170, 40); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A5A36')); ctx.rectangle(-220, -50, 440, 16); ctx.fill()
    setc(ctx, hexc('#C9A27A')); ctx.set_line_width(12); ctx.move_to(60, -40); ctx.line_to(200, 90); ctx.stroke()
    ctx.restore()

def frame_house(ctx, x, base, w, h, col, door=False):  # wooden frontier house
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, (0, 0, 0, .08))
    for k in range(int(h//40)): ctx.rectangle(x, base - h + k*40, w, 6); ctx.fill()
    setc(ctx, hexc('#5E4436')); ctx.move_to(x - 24, base - h + 4); ctx.line_to(x + w/2, base - h - w*.42); ctx.line_to(x + w + 24, base - h + 4); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F7F0E0'))
    for fx in (x + w*.15, x + w*.6): rrect(ctx, fx, base - h*.72, w*.25, h*.28, 6); ctx.fill()
    setc(ctx, hexc('#4A5568'))
    for fx in (x + w*.15, x + w*.6): ctx.rectangle(fx + 8, base - h*.72 + 8, w*.25 - 16, h*.28 - 16); ctx.fill()
    if door: setc(ctx, hexc('#5A3420')); rrect(ctx, x + w*.4, base - h*.38, w*.2, h*.38, 6); ctx.fill()

def prairie(ctx, t, y0=1300):
    sky(ctx, hexc('#8FC0DA'), hexc('#F3E6C4')); clouds(ctx, t)
    setc(ctx, hexc('#B9C77A')); ctx.move_to(-800, y0 - 150); ctx.curve_to(0, y0 - 230, 600, y0 - 120, 1900, y0 - 200); ctx.line_to(1900, y0); ctx.line_to(-800, y0); ctx.close_path(); ctx.fill()

def dust(ctx, y0, col=hexc('#C9A878'), dark=hexc('#B8966A')):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, dark)
    for k in range(30): ellipse(ctx, (k*331) % 1600 - 200, y0 + 40 + (k*137) % 600, 60, 10); ctx.fill()

def steam(ctx, x, y, t, s=1.0):
    for k in range(3):
        u = (t*1.5 + k/3) % 1
        setc(ctx, (1, 1, 1, .8*(1 - u))); circle(ctx, x + (k - 1)*90*s + 20*math.sin(t*5 + k), y - u*220*s, (30 + 40*u)*s); ctx.fill()

def glove(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, -50, -30, 100, 110, 30); ctx.fill()
    for k in range(4): rrect(ctx, -48 + k*25, -100, 22, 90, 11); ctx.fill()
    ctx.save(); ctx.translate(55, 0); ctx.rotate(.6); rrect(ctx, -10, -60, 22, 70, 11); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#C9BFA8')); ctx.rectangle(-50, 60, 100, 20); ctx.fill()
    ctx.restore()

def pistol(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#4A4E56')); rrect(ctx, -10, -22, 230, 28, 8); ctx.fill()
    setc(ctx, hexc('#6E4428')); ctx.move_to(-10, -22); ctx.curve_to(-60, -20, -110, 20, -120, 80); ctx.line_to(-70, 90); ctx.curve_to(-60, 40, -20, 20, 10, 6); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, -6, 12); ctx.fill()
    ctx.restore()

def heightbar(ctx, x, top, base, txt, t, t_in, col, cx=None):
    if t < t_in: return
    k = smooth((t - t_in)/.4); yy = lerp(base, top, k)
    setc(ctx, col); ctx.rectangle(x - 6, yy, 12, base - yy); ctx.fill(); rrect(ctx, x - 40, yy - 6, 80, 12, 6); ctx.fill()
    if k > .6: big_card(ctx, cx or x, yy - 80, txt, t_in + .25, t, bg=col, fg=WHITE, size=58)

# ---------- scenes ----------
def s1(ctx, t):  # hook: Lincoln with a giant sword?!
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.4)), 540, 1000, t, 1 + 8*bump(t, 2.62))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    up = smooth((t - 2.0)/.4)
    ra = (lerp(30, 150, up), lerp(20, -10, up))
    lincoln(ctx, 540, 1460, .78, dict(look=(.3, -.3*up), la=(25, 15), ra=ra, brow=.6*up, smile=.4 if t < 2.0 else 0, mouth=.5*up))
    hx, hy = hand(1, ra, 540, 1460, .78); palash(ctx, hx, hy, .9, lerp(1.2, .25, up))
    big_card(ctx, 540, 250, 'ЛИНКОЛЬН', 1.2, t, bg=WHITE, size=96, rot=-.03)
    if t > 2.62: big_card(ctx, 540, 420, 'НА МЕЧАХ?!', 2.62, t, bg=YELLOW, size=88, rot=.03)
    if t > 3.16: qmark(ctx, 170, 760, 200, t, 3.16); qmark(ctx, 900, 720, 170, t, 3.3)

def s2(ctx, t):  # Illinois, 1842
    cam(ctx, lerp(1.0, 1.07, smooth((t - 4.4)/2.6)), 540, 1000, t, 1)
    prairie(ctx, t)
    for i, hx in enumerate((-240, 120, 470, 800)): frame_house(ctx, hx, 1300, 300, 380 + (i % 2)*90, WOOD[i], door=(i in (1, 2)))
    dust(ctx, 1300)
    for i, (x, o) in enumerate(((180, CIT1), (900, CIT2))):
        person(ctx, x + 30*math.sin(t*1.5 + i), 1560, .42, o, dict(look=(1 - 2*i, 0), run=t*6 + i, flip=1 if i == 0 else -1, smile=.5))
    big_card(ctx, 540, 230, 'ИЛЛИНОЙС', 4.54, t, bg=WHITE, size=92, rot=-.02); big_card(ctx, 540, 400, '1842 ГОД', 5.16, t, bg=RED, fg=WHITE, size=78, rot=.02)

def s3(ctx, t):  # Lincoln writes the "Rebecca" letters by candlelight
    cam(ctx, lerp(1.0, 1.08, smooth((t - 7.0)/3.7)), 540, 1000, t, 1 + 5*bump(t, 10.11))
    setc(ctx, hexc('#5E4A6A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#56435F'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#2A2240')); rrect(ctx, 90, 380, 300, 380, 16); ctx.fill()
    setc(ctx, (1, 1, .9, .9)); circle(ctx, 240, 500, 40); ctx.fill()
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    w = math.sin(t*9)
    ra = (62 + 6*w, 8)
    lincoln(ctx, 720, 1460, .72, dict(look=(-.6, .7), la=(62, 8), ra=ra, smile=.9 if t > 8.0 else .3, brow=.3, lid=.25))
    setc(ctx, hexc('#7A4A2E')); ctx.rectangle(80, 1060, 940, 50); ctx.fill(); ctx.rectangle(130, 1110, 40, 350); ctx.fill(); ctx.rectangle(930, 1110, 40, 350); ctx.fill()
    letter(ctx, 340, 980, .55, -.08, show_sig=t > 10.11)
    quill(ctx, 440 + 18*w, 1040, .5, -.3)
    candle(ctx, 140, 1060, .8, t)
    tag_card(ctx, 110, 170, 860, 'МОЛОДОЙ ЮРИСТ', 'АВРААМ ЛИНКОЛЬН', hexc('#2A2730'), 7.36, t, icon='Л')
    if t > 10.11: big_card(ctx, 540, 480, 'ПОДПИСЬ: «РЕБЕККА»', 10.11, t, bg=YELLOW, size=58, rot=.03)

def s4(ctx, t):  # the town laughs at Shields
    cam(ctx, lerp(1.0, 1.07, smooth((t - 10.7)/2.4)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    for i, (x, o) in enumerate(((170, CIT1), (910, CIT3))):
        bob = abs(math.sin(t*9 + i))*16
        person(ctx, x, 1560 - bob, .5, o, dict(look=(1 - 2*i, 0), la=(160, 20), ra=(30, 20), smile=1, flip=1 if i == 0 else -1, brow=.5))
    gazette(ctx, 540, 980, .82, -.04)
    tag_card(ctx, 110, 170, 860, 'РЕВИЗОР ШТАТА', 'ДЖЕЙМС ШИЛДС', hexc('#3F6E4E'), 11.35, t, icon='Ш')

def s5(ctx, t):  # Shields furious -> duel challenge
    hit = 15.73; cam(ctx, lerp(1.0, 1.1, smooth((t - 13.0)/3.2)), 540, 1000, t, 2 + 6*bump(t, 13.58) + 14*bump(t, hit))
    rays(ctx, t, base=hexc('#6E2A26'), col=(1, .45, .3))
    thrown = t > hit - .2
    ra = (150, 10) if not thrown else (lerp(150, 60, smooth((t - hit + .2)/.2)), 20)
    shields(ctx, 540, 1460, .8, dict(look=(0, 0), brow=-.9, mouth=mtalk(t, 13.1, 16.1), la=(40, 60), ra=ra, skin=hexc('#E89A80') if t > 13.5 else SKIN))
    if t > 13.5: steam(ctx, 540, 1460 - 680*.8 - 150, t)
    if t < hit - .2:
        hx, hy = hand(1, ra, 540, 1460, .8); glove(ctx, hx, hy - 30, .8, .3)
    else:
        u = clamp((t - hit + .2)/.4); glove(ctx, lerp(760, 820, u), lerp(700, 1350, u*u), .9, 1.5*u + .3)
    big_card(ctx, 540, 260, 'КТО АВТОР?!', 14.29, t, bg=WHITE, size=86, rot=-.03)
    if t > hit: big_card(ctx, 540, 430, 'ДУЭЛЬ!', hit, t, bg=RED, fg=WHITE, size=110, rot=.04)

def s6(ctx, t):  # the challenged one chooses the weapon
    cam(ctx, lerp(1.0, 1.08, smooth((t - 16.2)/2.7)), 540, 1000, t, 1)
    office(ctx)
    pistol(ctx, 760, 1150, 1.0, -.1); pistol(ctx, 820, 1210, 1.0, .05)
    look = (.8, .3) if t < 17.73 else (math.sin(t*5), -.3)
    lincoln(ctx, 330, 1460, .72, dict(look=look, la=(30, 20), ra=(150, 60) if t > 17.4 else (30, 20), brow=.6, smile=.2 if t > 17.73 else 0))
    big_card(ctx, 540, 250, 'ОРУЖИЕ ВЫБИРАЕТ', 16.33, t, bg=WHITE, size=72, rot=-.02); big_card(ctx, 540, 400, 'ВЫЗВАННЫЙ', 17.11, t, bg=YELLOW, size=78, rot=.02)
    if t > 17.73: qmark(ctx, 560, 760, 170, t, 18.05)

def s7(ctx, t):  # giant cavalry broadswords!
    cam(ctx, lerp(1.0, 1.1, smooth((t - 18.9)/2.0)), 540, 1000, t, 2 + 18*bump(t, 19.53) + 10*bump(t, 20.45))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    for k, (x, a) in enumerate(((400, -.35), (680, .35))):
        if t > 19.5 + k*.12:
            u = back_out((t - 19.5 - k*.12)/.35); palash(ctx, x, 1300, 1.25*u, a*u, 1.2)
    big_card(ctx, 540, 250, 'ПАЛАШИ!', 19.53, t, bg=RED, fg=WHITE, size=110, rot=-.04)
    big_card(ctx, 540, 1560 - 160, 'САМЫЕ БОЛЬШИЕ!', 20.45, t, bg=YELLOW, size=72, rot=.03)

def s8(ctx, t):  # height: 1.75 vs 1.93, long arms
    cam(ctx, lerp(1.0, 1.05, smooth((t - 20.9)/4.7)), 540, 960, t, 1)
    sky(ctx, hexc('#E9DFC8'), hexc('#F6EEDC'))
    setc(ctx, hexc('#D9CDB2'))
    for k in range(15): ctx.rectangle(-200, 1460 - k*80, 1500, 3); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1460, 2700, 1000); ctx.fill()
    reach = smooth((t - 24.69)/.4)
    sh_s = .66; li_s = .73  # 1.75 : 1.93
    shields(ctx, 230, 1460, sh_s, dict(look=(.8, -.5), brow=-.4 if t < 24.6 else .8, la=(20, 10), ra=(20, 10), sweat=t > 24.7, mouth=.3 if t > 24.7 else 0))
    lra = (lerp(20, 80, reach), 0); lla = (lerp(20, 80, reach), 0)
    lincoln(ctx, 740, 1460, li_s, dict(look=(-.8, .3), la=lla, ra=lra, smile=.6))
    top_s = 1460 - (680 + 125)*sh_s; top_l = 1460 - (680 + 125)*li_s
    heightbar(ctx, 60, top_s, 1460, '1,75 М', t, 21.6, hexc('#3F6E4E'), 190)
    heightbar(ctx, 1030, top_l, 1460, '1,93 М', t, 23.56, hexc('#2A2730'), 890)
    if t > 24.69: big_card(ctx, 540, 260, 'ДЛИННЮЩИЕ РУКИ', 24.69, t, bg=YELLOW, size=68, rot=-.02)

def s9(ctx, t):  # island in the Mississippi
    cam(ctx, lerp(1.0, 1.08, smooth((t - 25.6)/2.2)), 540, 1000, t, 1)
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8')); clouds(ctx, t)
    river(ctx, 900, t)
    setc(ctx, hexc('#C9B07A')); ellipse(ctx, 540, 1040, 420, 90); ctx.fill()
    setc(ctx, hexc('#8FA86A')); ellipse(ctx, 540, 1010, 380, 70); ctx.fill()
    tree(ctx, 420, 1010, .5, t); tree(ctx, 700, 1000, .42, t)
    boat(ctx, lerp(1100, 860, smooth((t - 25.6)/2.2)), 1320, .9, t)
    big_card(ctx, 540, 260, 'ОСТРОВ', 26.42, t, bg=WHITE, size=90, rot=-.02); big_card(ctx, 540, 420, 'НА МИССИСИПИ', 27.09, t, bg=RED, fg=WHITE, size=74, rot=.02)

def s10(ctx, t):  # Lincoln slices a branch high above Shields' head
    cut = 29.76; cam(ctx, lerp(1.0, 1.07, smooth((t - 27.8)/3.9)), 540, 1000, t, 2 + 16*bump(t, cut))
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8'))
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    tree(ctx, 1000, 1300, .95, t)
    bx, by = 1000 - 40, 1300 - 640*.95  # branch root on the trunk
    if t < cut: branch_obj(ctx, bx, by, 1.0, 0)
    else:
        u = clamp((t - cut)/.7); branch_obj(ctx, lerp(bx, bx + 40, u), lerp(by, 1240, u*u), 1.0, -.12*u)
    swing = smooth((t - (cut - .45))/.45)
    ra = (170, -10)
    lincoln(ctx, 260, 1460, .73, dict(look=(.9, -.6), la=(25, 15), ra=ra, brow=.6, smile=.5 if t > cut + .3 else 0))
    hx, hy = hand(1, ra, 260, 1460, .73); palash(ctx, hx, hy, .95, lerp(-.25, .95, swing), 1.15)
    if t > cut - .1 and t < cut + .3:
        setc(ctx, (1, 1, 1, .7*(1 - clamp((t - cut + .1)/.4)))); ctx.set_line_width(26); ctx.new_path(); ctx.arc(hx, hy, 560, -1.9, -.55); ctx.stroke()
    shields(ctx, 760, 1460, .62, dict(look=(-.5, -.8), brow=1.0, mouth=.8 if t > cut else .2, la=(40, 30), ra=(40, 30), sweat=t > cut, flip=-1))
    big_card(ctx, 540, 250, 'ПО ЛЕГЕНДЕ', 28.44, t, bg=WHITE, size=84, rot=-.03)
    if t > cut: big_card(ctx, 540, 410, 'ВЖУХ!', cut, t, bg=YELLOW, size=96, rot=.04)

def s11(ctx, t):  # friends intervene and reconcile them
    cam(ctx, lerp(1.0, 1.06, smooth((t - 31.6)/1.9)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#3F6E4E'), col=(1, .9, .5))
    shake = smooth((t - 32.9)/.3); hs = math.sin(t*14)*8*shake
    lincoln(ctx, 340, 1460, .73, dict(look=(.8, 0), la=(25, 15), ra=(lerp(30, 62, shake), 8*math.sin(t*14)*shake), smile=.8*shake + .1))
    shields(ctx, 740, 1460, .66, dict(look=(-.8, 0), la=(25, 15), ra=(lerp(30, 62, shake), 8*math.sin(t*14)*shake), smile=.8*shake + .1, flip=-1))
    for i, (x, o) in enumerate(((90, FR1), (990, FR2))):
        k = smooth((t - 31.84 - i*.15)/.4)
        person(ctx, lerp(x - 200*(1 - 2*i), x, k), 1560, .5, o, dict(look=(1 - 2*i, 0), la=(140, 20), ra=(30, 20), mouth=mtalk(t, 31.84, 32.7), flip=1 if i == 0 else -1, smile=.5 if t > 32.9 else 0))
    big_card(ctx, 540, 260, 'ДРУЗЬЯ', 32.26, t, bg=WHITE, size=90, rot=-.02)
    if t > 32.98: big_card(ctx, 540, 420, 'ПОМИРИЛИ!', 32.98, t, bg=YELLOW, size=92, rot=.03); heart(ctx, 540, 760 + 8*math.sin(t*5), .6)

def s12(ctx, t):  # President Lincoln: "never mention it again"
    cam(ctx, lerp(1.0, 1.1, smooth((t - 33.5)/3.1)), 540, 980, t, 1 + 6*bump(t, 35.66))
    office(ctx, hexc('#8E6E5A'), hexc('#836452'))
    setc(ctx, hexc('#B23A3A')); rrect(ctx, 70, 300, 200, 300, 10); ctx.fill(); setc(ctx, hexc('#F1ECE0'))
    for k in range(4): ctx.rectangle(70, 330 + k*70, 200, 30); ctx.fill()
    setc(ctx, hexc('#2F3E7A')); ctx.rectangle(70, 300, 90, 150); ctx.fill()
    shh = t > 35.3
    ra = (160, 150) if shh else (30, 20)
    lincoln(ctx, 600, 1460, .78, dict(look=(-.5, 0) if not shh else (0, 0), la=(25, 15), ra=ra, brow=.6 if shh else .2, smile=.3 if not shh else 0, mouth=.05), pres=True)
    tag_card(ctx, 110, 170, 860, 'ПРЕЗИДЕНТ США', 'АВРААМ ЛИНКОЛЬН', hexc('#2F3E7A'), 33.8, t, icon='П')
    if t > 35.66: big_card(ctx, 540, 520, 'НИКОГДА НЕ ВСПОМИНАТЬ!', 35.66, t, bg=RED, fg=WHITE, size=56, rot=.02)

def s13(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.5)/1.7)), 540, 1000, t, 1); rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    lincoln(ctx, 360, 1460, .74, dict(look=(.6, 0), la=(25, 15), ra=(150, 40), smile=1, brow=.4))
    hx, hy = hand(1, (150, 40), 360, 1460, .74); palash(ctx, hx, hy, .8, .15)
    shields(ctx, 770, 1460, .66, dict(look=(-.6, 0), la=(25, 15), ra=(25, 15), smile=.7, flip=-1))
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.64, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.4), (s2, 7.0), (s3, 10.7), (s4, 13.0), (s5, 16.2), (s6, 18.9), (s7, 20.9), (s8, 25.6), (s9, 27.8), (s10, 31.6), (s11, 33.5), (s12, 36.5), (s13, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
