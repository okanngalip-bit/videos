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


def letter(ctx, x, y, s, rot, sig='РЕБЕККА', show_sig=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); rrect(ctx, -190, -240, 400, 500, 10); ctx.fill()
    setc(ctx, hexc('#F6EED8')); rrect(ctx, -200, -250, 400, 500, 10); ctx.fill()
    setc(ctx, hexc('#8C7E66'))
    for k in range(7): ctx.rectangle(-160, -200 + k*48, (300, 260, 310, 240, 290, 200, 270)[k], 12); ctx.fill()
    if show_sig: ctext(ctx, 40, 200, sig, 52, hexc('#2F3E7A'))
    ctx.restore()

def candle(ctx, x, y, s, t):
    g = cairo.RadialGradient(x, y - 120*s, 5, x, y - 120*s, 260*s); g.add_color_stop_rgba(0, 1, .85, .4, .45); g.add_color_stop_rgba(1, 1, .85, .4, 0)
    ctx.set_source(g); circle(ctx, x, y - 120*s, 260*s); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, x - 22*s, y - 110*s, 44*s, 110*s, 6*s); ctx.fill()
    setc(ctx, GOLD); ellipse(ctx, x, y, 60*s, 14*s); ctx.fill()
    fl = 1 + .1*math.sin(t*13); setc(ctx, hexc('#F08A2E')); ellipse(ctx, x, y - 140*s, 14*s, 30*s*fl); ctx.fill()
    setc(ctx, hexc('#FFE08A')); ellipse(ctx, x, y - 134*s, 7*s, 16*s*fl); ctx.fill()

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

