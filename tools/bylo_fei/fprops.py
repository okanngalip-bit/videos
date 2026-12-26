# props for «Феи из Коттингли» (Англия, 1917–1920, признание 1983)
def star(ctx, x, y, r, col):
    setc(ctx, col); ctx.new_path()
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.42
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def sparkle(ctx, x, y, r, col=YELLOW):
    setc(ctx, col); ctx.new_path()
    for i in range(8):
        a = i*math.pi/4; rr = r if i % 2 == 0 else r*0.22
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def bubble(ctx, x, y, txt, t_in, t, size=60, col=INK, tail=(-1, 1), bg=hexc('#FFFDF6'), rot=0.0):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    font_face(ctx, size); ext = ctx.text_extents(txt); w = ext.width + 80; h = size*1.8
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -w/2 + 8, -h/2 + 10, w, h, h/2); ctx.fill()
    setc(ctx, bg); rrect(ctx, -w/2, -h/2, w, h, h/2); ctx.fill()
    ctx.move_to(tail[0]*30, h/2 - 6); ctx.line_to(tail[0]*90, h/2 + 70*tail[1]); ctx.line_to(tail[0]*80, h/2 - 6); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, col)
    ctx.restore()

# ---------- characters ----------
ELSIE = dict(kind='dress', top=hexc('#F1ECE0'), skirt=hexc('#6E8B5A'), lady=True, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), shoes=hexc('#3A2A1F'), collar=hexc('#D9483B'))
FRAN = dict(kind='dress', top=hexc('#E3B6A8'), skirt=hexc('#4E6E8E'), lady=True, hair=hexc('#D9A95A'), brow=hexc('#A87A34'), shoes=hexc('#3A2A1F'), collar=hexc('#F1ECE0'))
FATHER = dict(top=hexc('#5A6478'), pants=hexc('#3A4050'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), buttons=hexc('#C9C0AC'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'), sleeve=hexc('#F1ECE0'))
EXPERT = dict(top=hexc('#2F3A4A'), pants=hexc('#2A303C'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=hexc('#3A2A20'), brow=hexc('#2A1E16'))
DOYLE = dict(top=hexc('#6E5A42'), pants=hexc('#4A3E30'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=hexc('#6A6058'), brow=hexc('#5A5048'))
OLDE = dict(kind='dress', top=hexc('#8E3B5A'), skirt=hexc('#6E3048'), lady=True, hair=hexc('#D8D4CE'), brow=hexc('#A8A49E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'))
OLDF = dict(kind='dress', top=hexc('#4F7A8E'), skirt=hexc('#3E5E6E'), lady=True, hair=hexc('#E8E4DE'), brow=hexc('#B8B4AE'), shoes=hexc('#2A1E16'), collar=GOLD)
VILL = [dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F')),
        dict(kind='dress', top=hexc('#C79A3E'), skirt=hexc('#4C5E7A'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A1E16'), apron=hexc('#EDE4CF')),
        dict(top=hexc('#4F7A4F'), pants=hexc('#7A6A50'), shoes=hexc('#2A1E16'), hair=hexc('#7A4A2A'), skin=SKIN2)]

def hairbow(ctx, x, y, s, col=RED):
    hy = y - 680*s
    setc(ctx, col)
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(x + 70*s, hy - 120*s); ctx.line_to(x + 70*s + d*60*s, hy - 160*s); ctx.line_to(x + 70*s + d*60*s, hy - 80*s); ctx.close_path(); ctx.fill()
    circle(ctx, x + 70*s, hy - 120*s, 18*s); ctx.fill()

def glasses(ctx, x, y, s, flip=1, col=hexc('#2A2A30')):
    hy = y - 680*s + 8*s
    setc(ctx, col); ctx.set_line_width(9*s)
    for ex in (-46, 46):
        circle(ctx, x + ex*s, hy, 42*s); ctx.stroke()
    ctx.move_to(x - 4*s, hy); ctx.line_to(x + 4*s, hy); ctx.stroke()

def bun(ctx, x, y, s, col):
    hy = y - 680*s
    setc(ctx, col); circle(ctx, x, hy - 140*s, 62*s); ctx.fill()

def walrus(ctx, x, y, s, col=hexc('#5A4A3E')):  # big drooping moustache
    hy = y - 680*s + 52*s
    setc(ctx, col)
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(x, hy - 14*s); ctx.curve_to(x + d*40*s, hy - 26*s, x + d*80*s, hy - 6*s, x + d*96*s, hy + 34*s)
        ctx.curve_to(x + d*70*s, hy + 28*s, x + d*30*s, hy + 22*s, x, hy + 12*s); ctx.close_path(); ctx.fill()

def doyle(ctx, x, y, s, pose):
    p = dict(la=(15, 10), ra=(15, -10)); p.update(pose)
    person(ctx, x, y, s, DOYLE, p); walrus(ctx, x, y, s)

def flatcap(ctx, x, y, s, col=hexc('#5A4A3A')):
    hy = y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 70*s, 138*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ellipse(ctx, x + 30*s, hy - 72*s, 160*s, 24*s); ctx.fill()

def hand(side, ang, x, y, s, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130; hy = -260 - 260 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + hy*s

# ---------- fairy ----------
FAIRY_COLS = [(hexc('#F2A7C3'), hexc('#E8C46A')), (hexc('#F4BE3C'), hexc('#7A4A2A')), (hexc('#9BD3A8'), hexc('#2A1E16')), (hexc('#B9A6E8'), hexc('#C98A3A'))]
def _fairy_shapes(ctx, t, ph, ci, flap, white=False):
    dress, hair = FAIRY_COLS[ci % len(FAIRY_COLS)]
    W_ = (1, 1, 1, 1)
    # wings
    for d in (-1, 1):
        for (wy, rx, ry, a) in ((-150, 70, 105, 0.5), (-90, 50, 70, 0.9)):
            ctx.save(); ctx.translate(d*20, wy); ctx.rotate(-d*a); ctx.scale(d*flap, 1)
            setc(ctx, W_ if white else (0.78, 0.93, 1.0, 0.75)); ellipse(ctx, rx*0.8, -20, rx, ry*0.6); ctx.fill(); ctx.restore()
    # legs
    kick = math.sin(t*6 + ph)
    setc(ctx, W_ if white else SKIN); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-14, -40); ctx.line_to(-24 - 20*kick, 10); ctx.stroke(); ctx.move_to(14, -40); ctx.line_to(30 + 10*kick, 0); ctx.stroke()
    # dress
    setc(ctx, W_ if white else dress); ctx.new_path(); ctx.move_to(-26, -150); ctx.line_to(26, -150); ctx.line_to(64, -40); ctx.line_to(-64, -40); ctx.close_path(); ctx.fill()
    # arms up dancing
    a = math.sin(t*5 + ph)
    setc(ctx, W_ if white else SKIN); ctx.set_line_width(14)
    ctx.move_to(-20, -140); ctx.line_to(-60, -190 - 20*a); ctx.stroke(); ctx.move_to(20, -140); ctx.line_to(62, -180 + 20*a); ctx.stroke()
    # head + hair
    setc(ctx, W_ if white else SKIN); circle(ctx, 0, -195, 44); ctx.fill()
    if not white:
        setc(ctx, hair); ctx.new_path(); ctx.arc(0, -205, 48, math.pi*1.0, math.pi*2.0); ctx.close_path(); ctx.fill()
        for ex in (-16, 16):
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -190, 11, 13); ctx.fill()
            setc(ctx, hexc('#141414')); circle(ctx, ex, -188, 4); ctx.fill()
        setc(ctx, hexc('#5a1a1a')); ctx.move_to(-12, -170); ctx.curve_to(-6, -160, 6, -160, 12, -170); ctx.close_path(); ctx.fill()

def fairy(ctx, x, y, s, t, ph=0.0, ci=0, paper=False, bob=True, glow=True):
    """feet at (x,y). paper=True → flat cutout with white rim, no flapping"""
    dy = 0 if (paper or not bob) else math.sin(t*3 + ph)*14
    flap = 1.0 if paper else 0.65 + 0.35*abs(math.sin(t*18 + ph))
    ctx.save(); ctx.translate(x, y + dy*s); ctx.scale(s, s)
    if glow and not paper:
        g = cairo.RadialGradient(0, -130, 5, 0, -130, 200); g.add_color_stop_rgba(0, 1, .95, .6, .45); g.add_color_stop_rgba(1, 1, .95, .6, 0)
        ctx.set_source(g); circle(ctx, 0, -130, 200); ctx.fill()
    if paper:
        setc(ctx, (0, 0, 0, 0.18)); ctx.save(); ctx.translate(8, 8); ctx.scale(1.1, 1.08); _fairy_shapes(ctx, 0, ph, ci, 1, white=True); ctx.restore()
        ctx.save(); ctx.translate(0, 0); ctx.scale(1.1, 1.08); _fairy_shapes(ctx, 0, ph, ci, 1, white=True); ctx.restore()
        _fairy_shapes(ctx, 0, ph, ci, 1)
    else:
        _fairy_shapes(ctx, t, ph, ci, flap)
        for k in range(3):
            u = (t*0.9 + k/3 + ph) % 1
            sparkle(ctx, math.sin(k*2.1 + ph)*110, -60 - u*240, 16*(1 - u) + 4, (1, .9, .4, 1 - u))
    ctx.restore()

def hatpin(ctx, x, ytop, ybot, s=1.0):
    setc(ctx, hexc('#9AA3AF')); ctx.set_line_width(6*s); ctx.move_to(x, ytop); ctx.line_to(x, ybot); ctx.stroke()
    setc(ctx, hexc('#F7F2E8')); circle(ctx, x, ytop, 18*s); ctx.fill()
    setc(ctx, (1, 1, 1, 1)); circle(ctx, x - 6*s, ytop - 6*s, 5*s); ctx.fill()

# ---------- objects ----------
def camera(ctx, x, y, s, rot=0.0, flash=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -142, -92, 300, 210, 18); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -150, -100, 300, 210, 18); ctx.fill()
    setc(ctx, hexc('#3A2216'))
    for k in range(6): ctx.rectangle(-150, -70 + k*32, 300, 6); ctx.fill()
    setc(ctx, hexc('#C9A45A')); rrect(ctx, -60, -140, 120, 44, 10); ctx.fill()
    setc(ctx, hexc('#1E1E22')); circle(ctx, 0, 5, 72); ctx.fill()
    setc(ctx, hexc('#9AA3AF')); ctx.set_line_width(10); circle(ctx, 0, 5, 72); ctx.stroke()
    setc(ctx, hexc('#3B4A6A')); circle(ctx, 0, 5, 38); ctx.fill()
    setc(ctx, (1, 1, 1, .7)); circle(ctx, -14, -10, 11); ctx.fill()
    setc(ctx, hexc('#1E1E22')); rrect(ctx, 90, -90, 44, 34, 6); ctx.fill()
    if flash > 0:
        g = cairo.RadialGradient(0, 5, 5, 0, 5, 420); g.add_color_stop_rgba(0, 1, 1, .9, .9*flash); g.add_color_stop_rgba(1, 1, 1, .9, 0)
        ctx.set_source(g); circle(ctx, 0, 5, 420); ctx.fill()
    ctx.restore()

def magnifier(ctx, x, y, s, rot=-0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); rrect(ctx, -18, 90, 36, 170, 14); ctx.fill()
    setc(ctx, (0.8, 0.92, 1, 0.35)); circle(ctx, 0, 0, 95); ctx.fill()
    setc(ctx, GOLD); ctx.set_line_width(18); circle(ctx, 0, 0, 95); ctx.stroke()
    setc(ctx, (1, 1, 1, .6)); ctx.set_line_width(8); ctx.new_path(); ctx.arc(0, 0, 66, math.pi*1.1, math.pi*1.45); ctx.stroke()
    ctx.restore()

def book(ctx, x, y, s, rot=0.0, col=hexc('#2F4A6B')):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -110, -150, 230, 310, 10); ctx.fill()
    setc(ctx, col); rrect(ctx, -120, -160, 230, 310, 10); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(100, -150, 14, 290); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-90, -120, 160, 10); ctx.fill(); ctx.rectangle(-90, 100, 160, 10); ctx.fill()
    # pipe emblem
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(-60, -10); ctx.curve_to(-20, 20, 10, 20, 30, 0); ctx.stroke()
    rrect(ctx, 22, -40, 40, 56, 10); ctx.fill()
    ctx.restore()

def photo(ctx, cx, cy, w, h, t, rot=0.0, inner=None, k=1.0):
    """old sepia photograph with white border"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, .3)); rrect(ctx, -w/2 + 10, -h/2 + 14, w, h, 8); ctx.fill()
    setc(ctx, hexc('#FBF7EC')); rrect(ctx, -w/2, -h/2, w, h, 8); ctx.fill()
    ctx.save(); ctx.rectangle(-w/2 + 30, -h/2 + 30, w - 60, h - 60); ctx.clip()
    if inner: inner(ctx, w - 60, h - 60)
    setc(ctx, (0.55, 0.38, 0.18, 0.28)); ctx.rectangle(-w/2, -h/2, w, h); ctx.fill()
    ctx.restore(); ctx.restore()

def magazine(ctx, x, y, s, t, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .3)); rrect(ctx, -290, -390, 600, 800, 10); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -300, -400, 600, 800, 10); ctx.fill()
    setc(ctx, hexc('#2F5A8E')); ctx.rectangle(-300, -400, 600, 190); ctx.fill()
    ctext(ctx, 0, -270, 'СТРЭНД', 112, WHITE)
    setc(ctx, RED); ctx.rectangle(-300, -210, 600, 60); ctx.fill()
    ctext(ctx, 0, -166, 'РОЖДЕСТВО 1920', 44, WHITE)
    # cover picture: fairy in a green glade
    setc(ctx, hexc('#9CC79A')); rrect(ctx, -250, -120, 500, 430, 12); ctx.fill()
    setc(ctx, hexc('#6F9F6A')); ctx.move_to(-250, 200); ctx.curve_to(-100, 120, 100, 160, 250, 140); ctx.line_to(250, 310); ctx.line_to(-250, 310); ctx.close_path(); ctx.fill()
    fairy(ctx, -90, 230, 1.1, t, 0.3, 0); fairy(ctx, 120, 210, 0.9, t, 1.7, 3)
    ctext(ctx, 0, 370, 'ФЕИ СФОТОГРАФИРОВАНЫ!', 36, INK)
    ctx.restore()

def holly(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2F6B4F'))
    for a in (-0.5, 0.5, 2.6):
        ctx.save(); ctx.rotate(a); ellipse(ctx, 0, -60, 26, 60); ctx.fill(); ctx.restore()
    setc(ctx, RED)
    for (bx, by) in ((-14, 0), (14, 4), (0, -18)): circle(ctx, bx, by, 16); ctx.fill()
    ctx.restore()

# ---------- backgrounds ----------
def clouds(ctx, t):
    setc(ctx, (1, 1, 1, 0.7))
    for (cx, cy, r) in ((130, 330, 55), (200, 310, 75), (280, 340, 50), (850, 480, 50), (920, 460, 68)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()

def cottage(ctx, x, base, w, h, col=hexc('#D8C8A8'), roof=hexc('#5E6470')):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, (0, 0, 0, .08))
    for r in range(int(h//40)):
        for k in range(int(w//70) + 1): rrect(ctx, x + k*70 + (r % 2)*35, base - h + r*40 + 4, 60, 32, 6); ctx.fill()
    setc(ctx, roof); ctx.move_to(x - 25, base - h); ctx.line_to(x + 40, base - h - 110); ctx.line_to(x + w - 40, base - h - 110); ctx.line_to(x + w + 25, base - h); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A7E70')); ctx.rectangle(x + w - 90, base - h - 170, 50, 90); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for fx in (x + w*0.15, x + w*0.65): rrect(ctx, fx, base - h*0.7, w*0.2, h*0.3, 6); ctx.fill()
    setc(ctx, hexc('#2F5A4A')); rrect(ctx, x + w*0.42, base - h*0.5, w*0.16, h*0.5, 6); ctx.fill()

def village(ctx, t):
    sky(ctx, hexc('#9CC8DE'), hexc('#F1E6C8')); clouds(ctx, t)
    setc(ctx, hexc('#8FB070')); ctx.move_to(-800, 1000); ctx.curve_to(0, 820, 600, 900, 1900, 780); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7FA060')); ctx.move_to(-800, 1150); ctx.curve_to(200, 1050, 700, 1120, 1900, 1020); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    cottage(ctx, -60, 1300, 380, 300); cottage(ctx, 420, 1280, 300, 260, col=hexc('#CDB894')); cottage(ctx, 800, 1300, 360, 290)
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#A68A64'))
    for k in range(-6, 20): rrect(ctx, k*120, 1300, 100, 40, 14); ctx.fill()
    setc(ctx, hexc('#9AA07A')); ctx.rectangle(-800, 1340, 2700, 1200); ctx.fill()

def tree(ctx, x, base, s, col=hexc('#4F7A4F')):
    setc(ctx, hexc('#5A3A26')); ctx.rectangle(x - 22*s, base - 360*s, 44*s, 360*s); ctx.fill()
    setc(ctx, col)
    for (dx, dy, r) in ((0, -440, 150), (-100, -360, 110), (100, -370, 115), (0, -560, 110)):
        circle(ctx, x + dx*s, base + dy*s, r*s); ctx.fill()

def fern(ctx, x, base, s, col=hexc('#5E9A5A')):
    setc(ctx, col)
    for a in (-0.9, -0.45, 0, 0.45, 0.9):
        ctx.save(); ctx.translate(x, base); ctx.rotate(a); ellipse(ctx, 0, -90*s, 22*s, 90*s); ctx.fill(); ctx.restore()

def glade(ctx, t, water=True):
    sky(ctx, hexc('#A8D4C0'), hexc('#F2EBC8'))
    tree(ctx, 60, 1150, 1.2, hexc('#5E8A5A')); tree(ctx, 1000, 1120, 1.3, hexc('#4F7A4F')); tree(ctx, 560, 1000, .9, hexc('#6E9A62'))
    setc(ctx, hexc('#8FBF70')); ctx.move_to(-800, 1050); ctx.curve_to(0, 980, 700, 1060, 1900, 980); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    if water:
        setc(ctx, hexc('#7FB8D8')); ctx.move_to(-800, 1250); ctx.curve_to(200, 1180, 700, 1300, 1900, 1220); ctx.line_to(1900, 1380); ctx.curve_to(700, 1440, 200, 1330, -800, 1400); ctx.close_path(); ctx.fill()
        setc(ctx, (1, 1, 1, .6)); ctx.set_line_width(6)
        for k in range(6):
            xx = ((k*230 + t*60) % 1400) - 150; ctx.move_to(xx, 1290 + (k % 3)*25); ctx.line_to(xx + 70, 1290 + (k % 3)*25); ctx.stroke()
    setc(ctx, hexc('#7FAE62')); ctx.rectangle(-800, 1400 if water else 1300, 2700, 1200); ctx.fill()
    for k in range(8): fern(ctx, (k*163) % 1180 - 40, 1420 + (k % 2)*30, .8 + .3*(k % 3), hexc('#5E9A5A') if k % 2 else hexc('#4F8A4F'))

def study(ctx):  # Doyle's study: wood panels, bookshelf
    setc(ctx, hexc('#6B4A32')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for i in range(-6, 16): ctx.rectangle(i*160, -400, 18, 1800); ctx.fill()
    setc(ctx, hexc('#4A2E1E')); ctx.rectangle(560, 450, 520, 760); ctx.fill()
    cols = [hexc('#8E3B36'), hexc('#2F4A6B'), hexc('#4F7A4F'), hexc('#C79A3E'), hexc('#5A3A5A')]
    for r in range(4):
        setc(ctx, hexc('#3A2216')); ctx.rectangle(560, 450 + r*190 + 170, 520, 20); ctx.fill()
        for k in range(9):
            setc(ctx, cols[(k + r*2) % 5]); ctx.rectangle(580 + k*54, 450 + r*190 + 40 + (k % 3)*10, 44, 130 - (k % 3)*10); ctx.fill()
    setc(ctx, hexc('#F2D27A')); rrect(ctx, 80, 450, 300, 420, 20); ctx.fill()
    setc(ctx, hexc('#5E3F28')); ctx.rectangle(222, 450, 16, 420); ctx.fill(); ctx.rectangle(80, 652, 300, 16); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1200); ctx.fill()

def desk(ctx, x, y, w):
    setc(ctx, hexc('#4A2E1E')); ctx.rectangle(x - w/2, y, w, 40); ctx.fill()
    setc(ctx, hexc('#3A2216')); ctx.rectangle(x - w/2 + 20, y + 40, 60, 400); ctx.fill(); ctx.rectangle(x + w/2 - 80, y + 40, 60, 400); ctx.fill()

def parlour(ctx):  # 1983 living room
    setc(ctx, hexc('#C9A87A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#BC9A6C'))
    for i in range(-6, 16):
        for r in range(12): circle(ctx, i*120 + (r % 2)*60, r*120, 18); ctx.fill()
    setc(ctx, hexc('#8FC0DA')); rrect(ctx, 640, 420, 340, 420, 10); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.set_line_width(16); rrect(ctx, 640, 420, 340, 420, 10); ctx.stroke(); ctx.move_to(810, 420); ctx.line_to(810, 840); ctx.stroke()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(600, 380, 60, 500); ctx.fill(); ctx.rectangle(960, 380, 60, 500); ctx.fill()
    setc(ctx, hexc('#6E8B5A')); rrect(ctx, -60, 1000, 640, 320, 40); ctx.fill()
    setc(ctx, hexc('#5E7A4A')); rrect(ctx, -60, 900, 640, 160, 40); ctx.fill()
    setc(ctx, hexc('#8A6E52')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#7A5E44')); ellipse(ctx, 540, 1700, 600, 160); ctx.fill()
