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
# ---------- «Спасти пармезан»: Великий лондонский пожар, 1666 ----------
# все времена в сценах — «сырое» время озвучки (до ускорения 1.06), перевод: V(r)
TEMPO = 1.06
def V(r): return r/TEMPO + VO_OFF
def R(t): return (t - VO_OFF)*TEMPO
WIGC = hexc('#3A2418'); KWIG = hexc('#1E1B1A')
PEPYS = dict(top=hexc('#7A3E5E'), pants=hexc('#3A2A30'), shoes=hexc('#2A1E16'), collar=hexc('#F4EFE4'), buttons=GOLD, hair=WIGC, brow=WIGC)
KING = dict(top=hexc('#2F3E7A'), pants=hexc('#24305E'), shoes=hexc('#151515'), collar=hexc('#F4EFE4'), buttons=GOLD, belt=GOLD, hair=KWIG)
MAYOR = dict(kind='robe', top=hexc('#E9E2CF'), shoes=hexc('#8E3B36'), trim=hexc('#C9BFA8'), hair=GREY, brow=hexc('#6A6560'))
BAKER = dict(top=hexc('#F1ECE0'), pants=hexc('#6E5A46'), shoes=hexc('#2A1E16'), belt=hexc('#C9BFA8'), hair=hexc('#7A4A2A'))
CIT1 = dict(top=hexc('#5E7A4A'), pants=hexc('#4A3A2E'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1E'), hair=hexc('#5A3A26'))
CIT2 = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#6E5A46'), apron=hexc('#E9E2CF'), lady=True, hair=hexc('#7A4A2A'), shoes=hexc('#2A1E16'))
NIGHT_TOP = hexc('#2A2240'); NIGHT_BOT = hexc('#C8582E')
DARKH = [hexc('#6E4A3A'), hexc('#7A5640'), hexc('#5E4436'), hexc('#84604A')]

def wig(ctx, x, y, s, col=WIGC, flip=1):  # long curly periwig, drawn BEHIND person()
    hy = y - 680*s; setc(ctx, col)
    for d in (-1, 1):
        for k in range(5):
            circle(ctx, x + d*(128 + 8*(k % 2))*s, hy + (-40 + k*52)*s, 52*s); ctx.fill()
    circle(ctx, x, hy - 70*s, 140*s); ctx.fill()
def wigtop(ctx, x, y, s, col=WIGC):  # curls over the crown, drawn AFTER person()
    hy = y - 680*s; setc(ctx, col)
    for k in range(7):
        a = math.pi*(1.08 + k*0.14); circle(ctx, x + math.cos(a)*118*s, hy - 30*s + math.sin(a)*112*s, 40*s); ctx.fill()
def crown(ctx, x, y, s):
    hy = y - 680*s - 120*s
    setc(ctx, GOLD); ctx.new_path(); ctx.move_to(x - 100*s, hy + 40*s); ctx.line_to(x - 110*s, hy - 50*s); ctx.line_to(x - 55*s, hy - 5*s)
    ctx.line_to(x, hy - 75*s); ctx.line_to(x + 55*s, hy - 5*s); ctx.line_to(x + 110*s, hy - 50*s); ctx.line_to(x + 100*s, hy + 40*s); ctx.close_path(); ctx.fill()
    setc(ctx, RED); circle(ctx, x, hy + 12*s, 14*s); ctx.fill(); setc(ctx, hexc('#3E7AC0')); circle(ctx, x - 55*s, hy + 16*s, 10*s); ctx.fill(); circle(ctx, x + 55*s, hy + 16*s, 10*s); ctx.fill()
def nightcap(ctx, x, y, s, t):
    hy = y - 680*s; setc(ctx, hexc('#C7483A'))
    ctx.new_path(); ctx.move_to(x - 135*s, hy - 50*s); ctx.curve_to(x - 120*s, hy - 190*s, x + 60*s, hy - 230*s, x + 190*s, hy - 120*s + 10*s*math.sin(t*3))
    ctx.line_to(x + 135*s, hy - 50*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, x - 140*s, hy - 75*s, 280*s, 40*s, 18*s); ctx.fill(); circle(ctx, x + 195*s, hy - 115*s + 10*s*math.sin(t*3), 26*s); ctx.fill()
def bakerhat(ctx, x, y, s):
    hy = y - 680*s; setc(ctx, hexc('#FAF7F0')); rrect(ctx, x - 110*s, hy - 200*s, 220*s, 110*s, 40*s); ctx.fill(); rrect(ctx, x - 125*s, hy - 110*s, 250*s, 50*s, 18*s); ctx.fill()

def flame(ctx, x, base, w, h, t, ph=0.0):
    for k, (col, sc) in enumerate(((hexc('#D9483B'), 1.0), (hexc('#F08A2E'), .72), (hexc('#F4BE3C'), .45))):
        hh = h*sc*(1 + .12*math.sin(t*9 + ph + k)); ww = w*sc; sway = 14*math.sin(t*6 + ph*2 + k)*sc
        setc(ctx, col); ctx.new_path(); ctx.move_to(x - ww/2, base)
        ctx.curve_to(x - ww/2, base - hh*.45, x - ww*.15 + sway, base - hh*.7, x + sway*1.5, base - hh)
        ctx.curve_to(x + ww*.15 + sway, base - hh*.7, x + ww/2, base - hh*.45, x + ww/2, base); ctx.close_path(); ctx.fill()
def smoke(ctx, t, y0=700, n=7, a=.35, col=(.25, .2, .22)):
    for k in range(n):
        u = (t*.12 + k/n) % 1; x = 100 + k*150 + 40*math.sin(t + k)
        setc(ctx, col + (a*(1 - u),)); circle(ctx, x, y0 - u*700, 90 + u*120); ctx.fill()
def embers(ctx, t, n=40):
    for k in range(n):
        u = (t*.35 + k*.137) % 1; x = (k*263) % 1080 + 30*math.sin(t*2 + k)
        setc(ctx, hexc('#F4BE3C', .9*(1 - u))); circle(ctx, x, 1400 - u*1300, 7 - 4*u); ctx.fill()
def nightsky(ctx, glow=1.0):
    g = cairo.LinearGradient(0, -400, 0, 1300); g.add_color_stop_rgb(0, *NIGHT_TOP[:3])
    b = NIGHT_BOT; g.add_color_stop_rgb(1, *(lerp(.25, b[0], glow), lerp(.2, b[1], glow), lerp(.3, b[2], glow)))
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
def row(ctx, base, t, fire=1.0, cols=None, win=hexc('#F2D27A')):
    cols = cols or HOUSE_COLS
    for i, (hx, w, h) in enumerate(((-260, 330, 620), (60, 300, 720), (350, 330, 560), (670, 300, 690), (960, 340, 600))):
        house(ctx, hx, base, w, h, cols[i % len(cols)], win=win)
        if fire > 0: flame(ctx, hx + w/2, base - h - w*.55, w*.9*fire, (380 + 80*(i % 2))*fire, t, i*1.7)
def cheese(ctx, x, y, r, cut=True):  # parmesan wheel, side view; (x,y) = centre
    h = r*.55
    setc(ctx, hexc('#D99A2E')); rrect(ctx, x - r, y - h/2, 2*r, h, 18); ctx.fill()
    setc(ctx, hexc('#C4862A')); ctx.rectangle(x - r, y + h*.1, 2*r, 10); ctx.fill()
    setc(ctx, hexc('#F2D27A')); ellipse(ctx, x, y - h/2, r, r*.28); ctx.fill()
    if cut:
        setc(ctx, hexc('#FBE7A8')); ctx.move_to(x, y - h/2); ctx.line_to(x + r*.95, y - h/2 - r*.09); ctx.line_to(x + r*.95, y + h/2 - r*.09); ctx.line_to(x, y + h/2); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E3B36')); font_face(ctx, max(10, int(r*.2))); ctx.move_to(x - r*.7, y + h*.15); ctx.show_text('PARMA')
def bottle(ctx, x, y, s, rot=0.0):  # 17th-c. onion bottle; (x,y) bottom
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#2F5A3A')); ellipse(ctx, 0, -60, 70, 62); ctx.fill(); rrect(ctx, -18, -190, 36, 110, 10); ctx.fill()
    setc(ctx, hexc('#8E3B36')); rrect(ctx, -22, -205, 44, 22, 6); ctx.fill(); setc(ctx, (1, 1, 1, .3)); ellipse(ctx, -30, -75, 12, 26); ctx.fill()
    ctx.restore()
def spade(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#8A5A3A')); rrect(ctx, -9, -20, 18, 260, 8); ctx.fill(); rrect(ctx, -32, -34, 64, 20, 8); ctx.fill()
    setc(ctx, hexc('#A7ADB5')); ctx.move_to(-45, 230); ctx.line_to(45, 230); ctx.line_to(40, 330); ctx.curve_to(20, 360, -20, 360, -40, 330); ctx.close_path(); ctx.fill()
    ctx.restore()
def bucket(ctx, x, y, s, water=True):
    setc(ctx, hexc('#7A5232')); ctx.move_to(x - 42*s, y - 70*s); ctx.line_to(x + 42*s, y - 70*s); ctx.line_to(x + 32*s, y); ctx.line_to(x - 32*s, y); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A3A30')); ctx.rectangle(x - 40*s, y - 50*s, 80*s, 8*s); ctx.fill(); ctx.rectangle(x - 36*s, y - 22*s, 72*s, 8*s); ctx.fill()
    if water: setc(ctx, hexc('#7FC4F0')); ellipse(ctx, x, y - 70*s, 40*s, 10*s); ctx.fill()
def barrel(ctx, x, y, s):
    setc(ctx, hexc('#8A5A3A')); rrect(ctx, x - 70*s, y - 170*s, 140*s, 170*s, 40*s); ctx.fill()
    setc(ctx, hexc('#4A3A30')); ctx.rectangle(x - 72*s, y - 140*s, 144*s, 14*s); ctx.fill(); ctx.rectangle(x - 72*s, y - 44*s, 144*s, 14*s); ctx.fill()
    setc(ctx, INK); font_face(ctx, int(38*s)); ctx.move_to(x - 48*s, y - 72*s); ctx.show_text('XXX')
def stpauls(ctx, x, base, s, burn=0.0, t=0.0):  # Old St Paul's: long gothic nave, square crossing tower (no spire since 1561)
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    c = hexc('#B9A58A'); dk = hexc('#8A765E')
    setc(ctx, c); ctx.rectangle(-520, -380, 1040, 380); ctx.fill()
    setc(ctx, hexc('#6E5A4A')); ctx.move_to(-540, -380); ctx.line_to(-480, -470); ctx.line_to(480, -470); ctx.line_to(540, -380); ctx.close_path(); ctx.fill()
    setc(ctx, c); ctx.rectangle(-110, -760, 220, 400); ctx.fill()
    for dx in (-110, 80): ctx.rectangle(x*0 + dx, -800, 30, 60); ctx.fill()
    setc(ctx, dk)
    for k in range(-4, 5):
        ctx.new_path(); ctx.move_to(k*105 - 24, -80); ctx.line_to(k*105 - 24, -260); ctx.arc(k*105, -260, 24, math.pi, 2*math.pi); ctx.line_to(k*105 + 24, -80); ctx.close_path(); ctx.fill()
    for dx in (-60, 0, 60):
        ctx.new_path(); ctx.move_to(dx - 18, -480); ctx.line_to(dx - 18, -640); ctx.arc(dx, -640, 18, math.pi, 2*math.pi); ctx.line_to(dx + 18, -480); ctx.close_path(); ctx.fill()
    if burn > 0:
        for i, fx in enumerate((-420, -220, 0, 200, 400)): flame(ctx, fx, -440, 260*burn, 420*burn, t, i*1.3)
        flame(ctx, 0, -760, 240*burn, 380*burn, t, 4.0)
    ctx.restore()

def s1(ctx, t):  # hook: London burning
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.9)) + .02*bump(t, 2.28), 540, 960, t, 3 + 6*bump(t, 2.28))
    nightsky(ctx); smoke(ctx, t, 900, 8, .4)
    setc(ctx, hexc('#3A2A2E')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    for i, hx in enumerate(range(-200, 1200, 170)):
        h = 260 + (i*97) % 180; setc(ctx, hexc('#3A2A2E')); ctx.rectangle(hx, 1250 - h, 150, h); ctx.fill()
        ctx.move_to(hx - 15, 1250 - h); ctx.line_to(hx + 75, 1250 - h - 110); ctx.line_to(hx + 165, 1250 - h); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F4BE3C')); ctx.rectangle(hx + 30, 1250 - h + 60, 34, 40); ctx.fill(); ctx.rectangle(hx + 90, 1250 - h + 60, 34, 40); ctx.fill()
        flame(ctx, hx + 75, 1250 - h - 60, 200, 300 + 60*math.sin(i), t, i)
    embers(ctx, t)
    big_card(ctx, 540, 300, 'ВЕСЬ ЛОНДОН', 2.28, t, bg=RED, fg=WHITE, size=96, rot=-.03)
def s2(ctx, t):  # ... and the cheese?
    cam(ctx, lerp(1.0, 1.08, smooth((t - 4.85)/2.2)), 540, 1000, t, 1 + 8*bump(t, 4.91)); rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    wig(ctx, 540, 1460, .8)
    person(ctx, 540, 1460, .8, PEPYS, dict(look=(0, 0) if t < 6.4 else (.8, 0), la=(60, 95), ra=(60, 95), smile=.9 if t > 6.1 else 0, mouth=.6, brow=.8))
    wigtop(ctx, 540, 1460, .8)
    if 6.4 < t < 6.9:
        hy = 1460 - 680*.8 + 8*.8; setc(ctx, SKIN); ellipse(ctx, 540 + 46*.8, hy, 30, 34); ctx.fill(); setc(ctx, HAIR); ctx.set_line_width(9); ctx.new_path(); ctx.arc(540 + 46*.8, hy + 12, 22, math.pi*1.15, math.pi*1.85); ctx.stroke()
    cheese(ctx, 540, 1120, 200)
    big_card(ctx, 540, 300, 'СЫР?!', 4.91, t, bg=YELLOW, size=120, rot=.04)
    if t < 6.13: qmark(ctx, 190, 640, 230, t, 5.49); qmark(ctx, 890, 600, 190, t, 5.6)
def s3(ctx, t):  # London, 1666
    u = (t - 7.05)/2.6; cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    stpauls(ctx, 540, 1000, .55)
    for i, hx in enumerate((-260, 80, 420, 760)): house(ctx, hx, 1330, 330, 480 + (i % 2)*90, HOUSE_COLS[i % 5], door=(i == 1))
    cobbles(ctx, 1330)
    for i, (x, o) in enumerate(((180, CIT1), (900, CIT2))):
        person(ctx, x + 30*math.sin(t*1.5 + i), 1560, .42, o, dict(look=(1 - 2*i, 0), la=(15, 10), ra=(15, 10), run=t*6 + i, flip=1 if i == 0 else -1, smile=.5))
    big_card(ctx, 540, 230, 'ЛОНДОН', 7.12, t, bg=WHITE, size=92, rot=-.02); big_card(ctx, 540, 400, '1666 ГОД', 8.62, t, bg=RED, fg=WHITE, size=78, rot=.02)
def s4(ctx, t):  # night, the bakery on Pudding Lane
    u = (t - 9.6)/2.5; cam(ctx, lerp(1.0, 1.1, smooth(u)), 540, 1050, t, 1 + 6*bump(t, 11.09))
    nightsky(ctx, glow=.25 + .75*clamp((t - 11.0)/1.0))
    setc(ctx, (1, 1, .9, .9)); circle(ctx, 880, 260, 60); ctx.fill()
    for k in range(9): setc(ctx, (1, 1, 1, .7)); circle(ctx, (k*317) % 1080, 120 + (k*173) % 400, 4); ctx.fill()
    house(ctx, -300, 1330, 360, 700, DARKH[0]); house(ctx, 760, 1330, 360, 680, DARKH[2])
    on = t > 11.09; house(ctx, 110, 1330, 540, 760, hexc('#C9A27A'), win=hexc('#F08A2E') if on else hexc('#4A3A3A'), door=True)
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(640, 760, 150, 12); ctx.fill(); setc(ctx, hexc('#E9D9B0')); rrect(ctx, 660, 772, 120, 90, 12); ctx.fill()
    setc(ctx, hexc('#C4862A')); ellipse(ctx, 720, 817, 44, 26); ctx.fill(); setc(ctx, hexc('#8A5A2A')); ctx.set_line_width(5)
    for d in (-18, 0, 18): ctx.move_to(720 + d - 8, 800); ctx.line_to(720 + d + 8, 834); ctx.stroke()
    cobbles(ctx, 1330, hexc('#5E5248'), hexc('#4E443C'))
    if on:
        k = clamp((t - 11.09)/1.0)
        for fx in (110 + 540*.12 + 70, 110 + 540*.62 + 70): flame(ctx, fx, 1330 - 760*.42 + 40, 140*k + 40, 260*k + 60, t, fx)
        smoke(ctx, t, 600, 5, .3*k)
    tag_card(ctx, 110, 170, 860, 'ПЕКАРНЯ НА УЛИЦЕ', 'ПУДИНГ-ЛЕЙН', hexc('#C4862A'), 10.54, t, icon='П')
def s5(ctx, t):  # the mayor: "Nonsense!"
    cam(ctx, lerp(1.0, 1.08, smooth((t - 12.1)/4.2)), 540, 1000, t, 1 + 8*bump(t, 15.08))
    setc(ctx, hexc('#4E4A6A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#47435F'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#2A2240')); rrect(ctx, 640, 360, 330, 420, 16); ctx.fill()
    g = cairo.LinearGradient(0, 360, 0, 780); g.add_color_stop_rgb(0, .35, .2, .3); g.add_color_stop_rgb(1, .95, .45, .2); ctx.set_source(g); rrect(ctx, 660, 380, 290, 380, 10); ctx.fill()
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(797, 380, 16, 380); ctx.fill(); ctx.rectangle(660, 562, 290, 16); ctx.fill()
    woke = t > 12.18; wave = t > 14.07
    ra = (100 + 25*math.sin(t*12), 40) if wave else (30, 20)
    person(ctx, 400, 1460, .78, MAYOR, dict(look=(.8, -.3) if t < 14.0 else (0, 0), lid=0 if woke else 1.2, brow=-.6 if wave else .6, la=(55, 100), ra=ra,
           mouth=mtalk(t, 15.08, 16.05) if t > 15.0 else (.7 if woke and t < 12.9 else .1), smile=0))
    nightcap(ctx, 400, 1460, .78, t)
    hx, hy = hand(-1, (55, 100), 400, 1460, .78); setc(ctx, GOLD); rrect(ctx, hx - 26, hy - 10, 52, 22, 6); ctx.fill(); setc(ctx, WHITE); rrect(ctx, hx - 10, hy - 80, 20, 70, 6); ctx.fill()
    flame(ctx, hx, hy - 78, 26, 50, t)
    if t < 12.9: big_card(ctx, 540, 280, 'МЭР ЛОНДОНА', 12.25, t, bg=WHITE, size=80, rot=-.02)
    else: big_card(ctx, 540, 280, '«ПУСТЯКИ!»', 15.08, t, bg=YELLOW, size=104, rot=.04)
def s6(ctx, t):  # ... and back to bed
    cam(ctx, lerp(1.03, 1.1, smooth((t - 16.3)/1.0)), 540, 1060, t, 1)
    setc(ctx, hexc('#3A3656')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#5A3A22')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#6E4A2E')); rrect(ctx, 120, 820, 60, 560, 14); ctx.fill(); rrect(ctx, 900, 980, 60, 400, 14); ctx.fill(); ctx.rectangle(150, 1120, 790, 140); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, 190, 1000, 220, 110, 40); ctx.fill()
    hx, hy = 300, 960; setc(ctx, SKIN); circle(ctx, hx, hy, 100); ctx.fill()
    setc(ctx, HAIR); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for d in (-37, 37): ctx.new_path(); ctx.arc(hx + d, hy + 4, 22, math.pi*.15, math.pi*.85); ctx.stroke()
    setc(ctx, hexc('#5a1a1a')); ellipse(ctx, hx, hy + 55, 12, 6 + 4*math.sin(t*4)); ctx.fill()
    setc(ctx, hexc('#C7483A')); ctx.move_to(hx - 105, hy - 30); ctx.curve_to(hx - 90, hy - 150, hx + 60, hy - 170, hx + 160, hy - 90); ctx.line_to(hx + 105, hy - 30); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); circle(ctx, hx + 165, hy - 88, 22); ctx.fill()
    setc(ctx, hexc('#4F7AA8')); rrect(ctx, 330, 990, 600, 170, 50); ctx.fill(); setc(ctx, hexc('#6A92BE')); ctx.rectangle(330, 1030, 600, 22); ctx.fill()
    for k in range(3):
        u = ((t - 16.3)*1.1 + k/3) % 1; setc(ctx, (1, 1, 1, 1 - u)); ctext(ctx, 470 + u*200 + k*10, 760 - u*300, 'Z', 70 + k*25, (1, 1, 1, 1 - u))
    big_card(ctx, 540, 280, 'И ПОШЁЛ СПАТЬ', 16.4, t, bg=WHITE, size=76, rot=-.02)
def s7(ctx, t):  # the fire rages for four days
    cam(ctx, lerp(1.0, 1.1, smooth((t - 17.3)/1.9)), 540, 960, t, 6 + 10*bump(t, 18.24))
    nightsky(ctx); smoke(ctx, t, 1000, 8, .45)
    row(ctx, 1330, t, 1.0 + .2*clamp((t - 17.4)/1.5), DARKH, win=hexc('#F08A2E'))
    cobbles(ctx, 1330, hexc('#5E5248'), hexc('#4E443C')); embers(ctx, t, 60)
    big_card(ctx, 540, 280, 'ЧЕТЫРЕ ДНЯ!', 18.24, t, bg=RED, fg=WHITE, size=96, rot=.03)
def s8(ctx, t):  # 13 000 houses burnt
    cam(ctx, lerp(1.0, 1.06, smooth((t - 19.2)/2.3)), 540, 960, t, 1)
    nightsky(ctx, .55); smoke(ctx, t, 1100, 8, .5, (.3, .28, .3))
    for i, hx in enumerate(range(-200, 1200, 150)):
        h = 300 + (i*131) % 260; setc(ctx, hexc('#2A2224')); ctx.rectangle(hx, 1330 - h, 120, h); ctx.fill()
        setc(ctx, hexc('#F08A2E', .8)); ctx.rectangle(hx + 30, 1330 - h + 50, 26, 30); ctx.fill()
        setc(ctx, hexc('#2A2224')); ctx.move_to(hx - 10, 1330 - h); ctx.line_to(hx + 20, 1330 - h - 60); ctx.line_to(hx + 70, 1330 - h - 20); ctx.line_to(hx + 130, 1330 - h - 70); ctx.line_to(hx + 130, 1330 - h); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3A3234')); ctx.rectangle(-800, 1330, 2700, 1200); ctx.fill()
    if t > 20.02:
        n = int(13200*smooth((t - 20.02)/1.0)); txt = f'{n // 1000} {n % 1000:03d}' if n >= 1000 else str(n)
        k = back_out((t - 20.02)/.35); ctx.save(); ctx.translate(540, 520); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, .3)); rrect(ctx, -372, -142, 760, 300, 40); ctx.fill(); setc(ctx, hexc('#FAF7F0')); rrect(ctx, -380, -150, 760, 300, 40); ctx.fill()
        ctext(ctx, 0, 10, txt, 140, RED); ctext(ctx, 0, 110, 'ДОМОВ', 70, INK); ctx.restore()
def s9(ctx, t):  # St Paul's burns
    cam(ctx, lerp(1.0, 1.08, smooth((t - 21.5)/1.5)), 540, 960, t, 3)
    nightsky(ctx); smoke(ctx, t, 800, 8, .45)
    stpauls(ctx, 540, 1250, .9, burn=1.0, t=t)
    setc(ctx, hexc('#3A3234')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill(); embers(ctx, t, 50)
    big_card(ctx, 540, 260, 'СОБОР', 21.68, t, bg=WHITE, size=90, rot=-.02); big_card(ctx, 540, 420, 'СВЯТОГО ПАВЛА', 22.04, t, bg=RED, fg=WHITE, size=70, rot=.02)
def s10(ctx, t):  # King Charles II passes buckets
    cam(ctx, lerp(1.0, 1.07, smooth((t - 23.0)/3.1)), 540, 1000, t, 1)
    nightsky(ctx, .8); row(ctx, 1100, t, .8, DARKH, win=hexc('#F08A2E')); cobbles(ctx, 1100, hexc('#6E6258'), hexc('#5E544A'))
    ph = (t*1.6) % 1; sw = math.sin(ph*2*math.pi)
    for i, (x, o) in enumerate(((150, CIT1), (540, KING), (930, CIT2))):
        s = .62 if i == 1 else .52; y = 1460 if i == 1 else 1440
        if i == 1: wig(ctx, x, y, s, KWIG)
        la = (70 + 30*sw, 40); ra = (70 - 30*sw, 40)
        person(ctx, x, y, s, o, dict(look=(sw, 0), la=la, ra=ra, smile=.6 if i == 1 else 0, mouth=.3, stache=(i == 1), brow=.5))
        if i == 1: wigtop(ctx, x, y, s, KWIG); crown(ctx, x, y, s)
    bx = lerp(150, 930, ph); bucket(ctx, bx, 1290 - 40*math.sin(ph*math.pi), 1.2)
    bucket(ctx, lerp(150, 930, (ph + .5) % 1), 1290 - 40*math.sin(((ph + .5) % 1)*math.pi), 1.2)
    tag_card(ctx, 110, 170, 860, 'САМ КОРОЛЬ', 'КАРЛ ВТОРОЙ', hexc('#2F3E7A'), 23.37, t, icon='К')
def s11(ctx, t):  # gunpowder: houses blown up to make a firebreak
    boom = t > 27.0; cam(ctx, lerp(1.0, 1.08, smooth((t - 26.1)/2.7)), 540, 1000, t, 2 + 30*bump(t, 27.0, .6))
    nightsky(ctx, .7); smoke(ctx, t, 900, 6, .35)
    house(ctx, -260, 1330, 330, 640, DARKH[1]); flame(ctx, -95, 1330 - 640 - 180, 300, 420, t)
    if not boom: house(ctx, 360, 1330, 380, 700, DARKH[3], door=True)
    else:
        u = clamp((t - 27.0)/1.2)
        setc(ctx, hexc('#5E4436')); ctx.rectangle(360, 1330 - 90*(1 - u*.5), 380, 90); ctx.fill()
        for k in range(14):
            a = k*.45 + .3; d = 200 + 900*u; setc(ctx, hexc('#6E4A3A')); ctx.save(); ctx.translate(550 + math.cos(a)*d*.8, 1000 - math.sin(a)*d*.6 + 900*u*u); ctx.rotate(k + t*5); ctx.rectangle(-30, -16, 60, 32); ctx.fill(); ctx.restore()
        r = 260 + 500*smooth(u*2); setc(ctx, hexc('#F4BE3C', 1 - u)); circle(ctx, 550, 1050, r); ctx.fill(); setc(ctx, hexc('#F08A2E', (1 - u)*.8)); circle(ctx, 550, 1050, r*.6); ctx.fill()
    house(ctx, 860, 1330, 330, 600, DARKH[2])
    cobbles(ctx, 1330, hexc('#5E5248'), hexc('#4E443C'))
    if not boom:
        for bx in (420, 560, 690): barrel(ctx, bx, 1330, 1.0)
        fu = clamp((t - 26.2)/.8); setc(ctx, hexc('#F4BE3C')); circle(ctx, lerp(1000, 720, fu), 1310, 14 + 6*math.sin(t*30)); ctx.fill()
    big_card(ctx, 540, 280, 'ПОРОХОМ!', 27.02, t, bg=RED, fg=WHITE, size=100, rot=-.03)
def s12(ctx, t):  # Pepys digs a pit in his garden
    cam(ctx, lerp(1.0, 1.07, smooth((t - 28.85)/3.4)), 540, 1000, t, 1)
    nightsky(ctx, .6); smoke(ctx, t, 800, 7, .35)
    setc(ctx, hexc('#3E5A3A')); ctx.rectangle(-800, 1150, 2700, 1300); ctx.fill()
    setc(ctx, hexc('#4E6E3E'))
    for k in range(-2, 12): circle(ctx, k*110, 1150, 70); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ellipse(ctx, 760, 1330, 220, 60); ctx.fill()
    setc(ctx, hexc('#6E4A2E')); ctx.move_to(880, 1310); ctx.curve_to(920, 1180, 1040, 1180, 1080, 1310); ctx.close_path(); ctx.fill()
    dig = math.sin(t*7); ra = (130 + 25*dig, -60); la = (35, 25)
    wig(ctx, 470, 1460, .7)
    person(ctx, 470, 1460, .7, PEPYS, dict(look=(.9, .5), la=la, ra=ra, brow=.4, mouth=.4, sweat=True))
    wigtop(ctx, 470, 1460, .7)
    hx, hy = hand(1, ra, 470, 1460, .7); spade(ctx, hx, hy - 40, .9, -.9 + .25*dig)
    for k in range(5):
        u = (t*1.4 + k/5) % 1; setc(ctx, hexc('#6E4A2E')); circle(ctx, lerp(760, 960, u), 1300 - 260*math.sin(u*math.pi), 18); ctx.fill()
    tag_card(ctx, 110, 170, 860, 'ЧИНОВНИК ФЛОТА', 'СЭМЮЭЛ ПИПС', hexc('#7A3E5E'), 29.88, t, icon='П')
def s13(ctx, t):  # what did he hide?
    cam(ctx, lerp(1.0, 1.12, smooth((t - 32.3)/1.3)), 540, 960, t, 1); rays(ctx, t, base=hexc('#2A2240'), col=(1, .6, .3))
    look = math.sin(t*6)
    wig(ctx, 540, 1460, .85)
    person(ctx, 540, 1460, .85, PEPYS, dict(look=(look, 0), la=(30, 20), ra=(150, 40), brow=.9, smile=0, mouth=.05, lid=.4))
    wigtop(ctx, 540, 1460, .85)
    qmark(ctx, 190, 600, 260, t, 32.45); qmark(ctx, 890, 560, 220, t, 33.11)
    big_card(ctx, 540, 270, 'ЧТО ОН СПРЯТАЛ?', 33.11, t, bg=WHITE, size=72, rot=-.02)
def s14(ctx, t):  # wine ... and parmesan!
    cam(ctx, lerp(1.0, 1.08, smooth((t - 33.55)/1.5)), 540, 1000, t, 2 + 14*bump(t, 34.32))
    setc(ctx, hexc('#3E5A3A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    nightsky(ctx, .6); setc(ctx, hexc('#4E6E3E')); ctx.rectangle(-800, 820, 2700, 120); ctx.fill()
    setc(ctx, hexc('#6E4A2E')); ctx.rectangle(-800, 900, 2700, 1600); ctx.fill()
    setc(ctx, hexc('#3A2618')); rrect(ctx, 150, 900, 780, 460, 30); ctx.fill()
    for k, bx in enumerate((230, 330, 430)):
        u = smooth(clamp((t - 33.6 - k*.12)/.3)); bottle(ctx, bx, lerp(700, 1340, u), 1.0, .1*(k - 1))
    if t > 34.25:
        u = clamp((t - 34.25)/.25); cheese(ctx, 700, lerp(500, 1240, u*u), 210)
    if t < 34.3: big_card(ctx, 540, 280, 'ВИНО…', 33.6, t, bg=WHITE, size=96, rot=-.03)
    else: big_card(ctx, 540, 280, 'И ПАРМЕЗАН!', 34.32, t, bg=YELLOW, size=96, rot=.04)
def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 35.0)/1.6)), 540, 1000, t, 1); rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    wig(ctx, 540, 1460, .8)
    person(ctx, 540, 1460, .8, PEPYS, dict(look=(0, 0), la=(60, 95), ra=(60, 95), smile=1, brow=.6))
    wigtop(ctx, 540, 1460, .8)
    cheese(ctx, 540, 1120, 200); heart(ctx, 300, 820 + 8*math.sin(t*5), .5); heart(ctx, 780, 800 + 8*math.sin(t*5 + 2), .4)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 35.09, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.85), (s2, 7.05), (s3, 9.6), (s4, 12.1), (s5, 16.3), (s6, 17.3), (s7, 19.2), (s8, 21.5), (s9, 23.0), (s10, 26.1), (s11, 28.85), (s12, 32.3), (s13, 33.55), (s14, 35.0), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else V(b); SCENES.append((_a, b, (lambda g: lambda ctx, t: g(ctx, R(t)))(f))); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]] + [V(34.3)])
