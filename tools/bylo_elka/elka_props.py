# ---------- «Запрещённая ёлка»: реквизит 1930-х ----------
COAT1 = dict(top=hexc('#5A4A3A'), pants=hexc('#2E3440'), shoes=hexc('#1A1A1A'), buttons=hexc('#2A2018'), belt=hexc('#2A2018'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
COAT2 = dict(kind='dress', top=hexc('#7A3E3A'), skirt=hexc('#5E4A6A'), lady=True, hair=hexc('#2A1E16'), brow=hexc('#2A1E16'), shoes=hexc('#2A1E16'), collar=hexc('#D9CBB0'))
MILI = dict(top=hexc('#3E4A3E'), pants=hexc('#2E352E'), shoes=hexc('#111111'), buttons=GOLD, belt=hexc('#5A3A22'), collar=RED, hair=hexc('#2A1E16'))
POST = dict(top=hexc('#6B7350'), pants=hexc('#3A3D30'), shoes=hexc('#151515'), buttons=hexc('#4A4E36'), belt=hexc('#4A3020'), hair=hexc('#2A2420'), brow=hexc('#2A2420'))
KID1 = dict(top=hexc('#C74B3A'), pants=hexc('#2F4A6B'), shoes=hexc('#2A1E16'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
KID2 = dict(kind='dress', top=hexc('#E3B04A'), skirt=hexc('#2F7A62'), lady=True, hair=hexc('#E2B860'), brow=hexc('#A88234'), shoes=hexc('#2A1E16'))
KID3 = dict(top=hexc('#4F8A5A'), pants=hexc('#3E3A4A'), shoes=hexc('#2A1E16'), hair=hexc('#2A1E16'), skin=SKIN2)
KID4 = dict(kind='dress', top=hexc('#6A8EC4'), skirt=hexc('#C74B5A'), lady=True, hair=hexc('#5A3420'), brow=hexc('#4A2A18'), shoes=hexc('#2A1E16'))
FORESTER = dict(top=hexc('#4E6E4A'), pants=hexc('#3A3A30'), shoes=hexc('#2A1E16'), belt=hexc('#2A2018'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), beardc=hexc('#7A4A2A'))

def ushanka(ctx, x, y, s, col=hexc('#4A3828'), fur=hexc('#8A6E52')):
    hy = y - 680*s
    setc(ctx, fur)
    for d in (-1, 1): rrect(ctx, x + d*130*s - 40*s, hy - 60*s, 80*s, 150*s, 36*s); ctx.fill()  # ear flaps
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 60*s, 140*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, fur); rrect(ctx, x - 152*s, hy - 110*s, 304*s, 66*s, 30*s); ctx.fill()

def kepi(ctx, x, y, s, band=RED):  # 1930s militia peaked cap
    hy = y - 680*s
    setc(ctx, hexc('#2E352E')); ctx.new_path(); ctx.move_to(x - 135*s, hy - 70*s); ctx.curve_to(x - 150*s, hy - 200*s, x + 150*s, hy - 200*s, x + 135*s, hy - 70*s); ctx.close_path(); ctx.fill()
    setc(ctx, band); rrect(ctx, x - 135*s, hy - 104*s, 270*s, 36*s, 10*s); ctx.fill()
    setc(ctx, hexc('#151515')); ellipse(ctx, x + 20*s, hy - 62*s, 130*s, 20*s); ctx.fill()
    setc(ctx, RED); star5(ctx, x, hy - 140*s, 22*s)

def furaga(ctx, x, y, s):  # party leader's khaki cap
    hy = y - 680*s
    setc(ctx, hexc('#5E6646')); ellipse(ctx, x, hy - 120*s, 160*s, 50*s); ctx.fill()
    rrect(ctx, x - 125*s, hy - 125*s, 250*s, 60*s, 14*s); ctx.fill()
    setc(ctx, hexc('#151515')); ellipse(ctx, x + 15*s, hy - 66*s, 120*s, 18*s); ctx.fill()

def ushanka_man(ctx, x, y, s, outfit, pose, flip=1):
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, outfit, d); ushanka(ctx, x, y, s)

def militia(ctx, x, y, s, pose, flip=1):
    d = dict(pose); d['flip'] = flip; d['stache'] = True
    person(ctx, x, y, s, MILI, d); kepi(ctx, x, y, s)

def postyshev(ctx, x, y, s, pose, flip=1, cap=True):
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, POST, d)
    if cap: furaga(ctx, x, y, s)

def stamp(ctx, x, y, k, txt='ЗАПРЕЩЕНО', rot=-0.18, size=96):
    if k <= 0: return
    sc = 1 + 1.2*(1 - smooth(k/1.0)) if k < 1 else 1
    font_face(ctx, size); ext = ctx.text_extents(txt); w = ext.width + 80
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    setc(ctx, (0.85, 0.18, 0.15, 0.92)); ctx.set_line_width(14); rrect(ctx, -w/2, -size*0.85, w, size*1.6, 18); ctx.stroke()
    ctext(ctx, 0, size*0.36, txt, size, (0.85, 0.18, 0.15, 0.92))
    ctx.restore()

def cross_out(ctx, x, y, r, k):
    if k <= 0: return
    setc(ctx, (0.85, 0.18, 0.15, 0.95)); ctx.set_line_width(36); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    circle(ctx, x, y, r); ctx.stroke()
    a = clamp(k); d = r*0.72
    ctx.move_to(x - d, y - d); ctx.line_to(x - d + 2*d*a, y - d + 2*d*a); ctx.stroke()

def star8(ctx, x, y, r, col=GOLD):  # Bethlehem star
    setc(ctx, col); ctx.new_path()
    for i in range(16):
        a = -math.pi/2 + i*math.pi/8; rr = r if i % 2 == 0 else r*0.42
        if i % 4 == 2: rr = r*0.7 if i % 2 == 0 else rr
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def red_star(ctx, x, y, r):
    setc(ctx, hexc('#B8302A')); star5(ctx, x + 6, y + 8, r)
    setc(ctx, hexc('#E2463A')); star5(ctx, x, y, r)
    setc(ctx, (1, 1, 1, .35)); star5(ctx, x - r*0.12, y - r*0.12, r*0.35)

def big_tree(ctx, x, base, s, t, lit=1.0, top='red', topk=1.0, deco=True):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-30, -90, 60, 90); ctx.fill()
    setc(ctx, hexc('#8E3B36')); rrect(ctx, -90, -60, 180, 70, 12); ctx.fill()
    layers = ((300, -80), (250, -260), (200, -430), (150, -590), (100, -730))
    for i, (w, y0) in enumerate(layers):
        setc(ctx, FIR if i % 2 == 0 else FIR2)
        ctx.move_to(-w, y0); ctx.line_to(0, y0 - 260); ctx.line_to(w, y0); ctx.close_path(); ctx.fill()
    if deco:
        balls = ((-170, -130, RED), (120, -170, YELLOW), (-60, -230, hexc('#7FC4F0')), (190, -110, hexc('#7FC4F0')),
                 (-130, -330, YELLOW), (100, -360, RED), (-30, -480, hexc('#7FC4F0')), (80, -520, YELLOW), (-70, -640, RED), (40, -700, hexc('#7FC4F0')))
        for i, (bx, by, c) in enumerate(balls):
            setc(ctx, c); circle(ctx, bx, by, 26); ctx.fill()
            setc(ctx, (1, 1, 1, .5)); circle(ctx, bx - 8, by - 8, 7); ctx.fill()
        # garland lights
        for i in range(24):
            u = i/24; gy = -120 - u*650; gx = math.sin(u*25)*(260 - u*200)
            on = lit*(0.5 + 0.5*math.sin(t*6 + i*1.3))
            setc(ctx, (1, .9, .4, .25*on)); circle(ctx, gx, gy, 22); ctx.fill()
            setc(ctx, (1, .95, .6, .4 + .6*on)); circle(ctx, gx, gy, 9); ctx.fill()
    if top and topk > 0:
        ctx.save(); ctx.translate(0, -1050); ctx.scale(topk, topk)
        if top == 'red': red_star(ctx, 0, 0, 80)
        else: star8(ctx, 0, 0, 85)
        ctx.restore()
    ctx.restore()

def small_fir(ctx, x, base, s, col=FIR, snowy=True, tilt=0.0):
    ctx.save(); ctx.translate(x, base); ctx.rotate(tilt); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-14, -50, 28, 50); ctx.fill()
    for i, (w, y0) in enumerate(((130, -40), (100, -150), (70, -250))):
        setc(ctx, col); ctx.move_to(-w, y0); ctx.line_to(0, y0 - 160); ctx.line_to(w, y0); ctx.close_path(); ctx.fill()
        if snowy:
            setc(ctx, (1, 1, 1, .85)); ctx.move_to(-w*0.45, y0 - 90); ctx.line_to(0, y0 - 160); ctx.line_to(w*0.45, y0 - 90); ctx.line_to(0, y0 - 115); ctx.close_path(); ctx.fill()
    ctx.restore()

def forest(ctx, t, night=True):
    if night: night_sky(ctx, hexc('#14203E'), hexc('#3A4A72'))
    else: sky(ctx, hexc('#9CC3D6'), hexc('#EAF0F4'))
    setc(ctx, (1, 1, .9, .9) if night else (1, 1, 1, .9)); circle(ctx, 860, 260, 70); ctx.fill()
    if night: setc(ctx, hexc('#14203E')); circle(ctx, 890, 245, 62); ctx.fill()
    for i in range(9):
        small_fir(ctx, -80 + i*150, 1010 + (i % 2)*30, 1.5 + (i % 3)*0.3, col=hexc('#1F4A3A') if night else hexc('#2F6B4F'))
    snowground(ctx, 1080, hexc('#D6DEEA') if night else hexc('#EEF2F6'), hexc('#C2CCDC') if night else hexc('#D8E0EA'))

def axe(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#8A5A36')); rrect(ctx, -10, -230, 20, 260, 8); ctx.fill()
    setc(ctx, hexc('#9AA4AE')); ctx.move_to(-10, -230); ctx.line_to(-110, -260); ctx.curve_to(-125, -210, -125, -170, -110, -140); ctx.line_to(-10, -170); ctx.close_path(); ctx.fill()
    ctx.restore()

def sack(ctx, x, y, s, rot=0.0, tree=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if tree:
        setc(ctx, FIR); ctx.move_to(-40, -150); ctx.line_to(0, -290); ctx.line_to(40, -150); ctx.close_path(); ctx.fill()
        ctx.move_to(-60, -110); ctx.line_to(0, -230); ctx.line_to(60, -110); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B89A6A')); ctx.move_to(-90, -120); ctx.curve_to(-150, 0, -140, 110, 0, 120); ctx.curve_to(140, 110, 150, 0, 90, -120); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A6E48')); rrect(ctx, -70, -140, 140, 34, 14); ctx.fill()
    setc(ctx, hexc('#A08458')); ctx.set_line_width(6)
    for k in range(3): ctx.move_to(-60 + k*50, -40); ctx.line_to(-50 + k*50, 60); ctx.stroke()
    ctx.restore()

def poster(ctx, x, y, s, k, t):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*back_out(k), s*back_out(k))
    setc(ctx, (0, 0, 0, .3)); ctx.rectangle(-200, -260, 420, 540); ctx.fill()
    setc(ctx, hexc('#F1E6CC')); ctx.rectangle(-210, -270, 420, 540); ctx.fill()
    setc(ctx, RED); ctx.rectangle(-210, -270, 420, 90); ctx.fill()
    ctext(ctx, 0, -205, 'НЕТ!', 64, WHITE)
    small_fir(ctx, 0, 180, 0.9, snowy=False)
    cross_out(ctx, 0, 40, 150, 1.0)
    ctx.restore()

def leningrad(ctx, t):
    sky(ctx, hexc('#A9BFD0'), hexc('#E6ECF2'))
    # Admiralty-like spire in the distance
    setc(ctx, hexc('#E6C46A')); ctx.rectangle(470, 520, 140, 260); ctx.fill()
    setc(ctx, hexc('#D9A93A')); ctx.move_to(490, 520); ctx.line_to(540, 120); ctx.line_to(590, 520); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(200, 700, 680, 260); ctx.fill()
    setc(ctx, hexc('#C9B48A'))
    for i in range(9): ctx.rectangle(225 + i*72, 740, 34, 200); ctx.fill()
    cols = (hexc('#C98A6A'), hexc('#E3C47A'), hexc('#9EB2A0'), hexc('#D9A27A'))
    for i, hx in enumerate((-260, 820)):
        setc(ctx, cols[i]); ctx.rectangle(hx, 560, 520, 760); ctx.fill()
        setc(ctx, hexc('#F7F0E0'))
        for r in range(5):
            for c in range(3): rrect(ctx, hx + 70 + c*150, 620 + r*130, 70, 90, 6); ctx.fill()
        setc(ctx, (1, 1, 1, .9)); ctx.rectangle(hx - 10, 545, 540, 26); ctx.fill()
    snowground(ctx, 1300)

def room(ctx, t, warm=True):
    setc(ctx, hexc('#C9A878') if warm else hexc('#8E9AA8')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#B8966A') if warm else hexc('#7E8A98'))
    for i in range(-6, 16): ctx.rectangle(i*120, -400, 40, 1800); ctx.fill()
    # window with snowy night
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, 640, 340, 330, 460, 14); ctx.fill()
    setc(ctx, hexc('#25345C')); ctx.rectangle(660, 360, 290, 420); ctx.fill()
    setc(ctx, (1, 1, 1, .8))
    for i in range(14): circle(ctx, 670 + (i*53) % 280, 370 + ((i*91 + t*60) % 400), 5); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(797, 360, 16, 420); ctx.fill(); ctx.rectangle(660, 560, 290, 16); ctx.fill()
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#6A4428'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()

def desk_scene(ctx):
    setc(ctx, hexc('#6E7F6A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#647460'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(120, 260, 300, 420); ctx.fill()  # red banner
    setc(ctx, GOLD); star5(ctx, 270, 420, 70)
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()

def pravda(ctx, x, y, s, k=1.0, rot=0.0, headline=True):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, .28)); rrect(ctx, -290, -370, 600, 760, 10); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -300, -380, 600, 760, 10); ctx.fill()
    ctext(ctx, 0, -270, 'ПРАВДА', 110, RED)
    setc(ctx, INK); ctx.rectangle(-260, -240, 520, 8); ctx.fill()
    if headline:
        ctext(ctx, 0, -160, 'ДАВАЙТЕ ОРГАНИЗУЕМ', 40, INK)
        ctext(ctx, 0, -110, 'ДЕТЯМ ХОРОШУЮ ЁЛКУ!', 40, INK)
    setc(ctx, hexc('#DDE6E0')); ctx.rectangle(-260, -70, 250, 300); ctx.fill()
    small_fir(ctx, -135, 200, 0.75, snowy=False)
    setc(ctx, hexc('#BDB6A4'))
    for kk in range(9): ctx.rectangle(20, -60 + kk*42, 240, 16); ctx.fill()
    for kk in range(3): ctx.rectangle(-260, 270 + kk*36, 520, 14); ctx.fill()
    ctx.restore()

def sled_trees(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(4):
        ctx.save(); ctx.translate(-120 + k*40, -60 - k*24); ctx.rotate(-math.pi/2 + 0.05); small_fir(ctx, 0, 0, 0.9, snowy=False); ctx.restore()
    setc(ctx, hexc('#6E4428')); rrect(ctx, -330, -30, 620, 40, 12); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.set_line_width(14); ctx.move_to(-330, 30); ctx.line_to(300, 30); ctx.curve_to(350, 30, 360, -10, 340, -30); ctx.stroke()
    for xx in (-250, 0, 220): ctx.move_to(xx, 10); ctx.line_to(xx, 30); ctx.stroke()
    ctx.restore()
