# props for «Конфетный бомбардировщик» (Берлин, 1948–1949)
PILOT = dict(top=hexc('#7A5236'), sleeve=hexc('#6E4A30'), pants=hexc('#A89468'), shoes=hexc('#2A1E16'), collar=hexc('#5A3A26'),
             belt=hexc('#3A2A1F'), buttons=hexc('#C9A45A'), hair=hexc('#C79A4E'), brow=hexc('#9A7438'))
GENERAL = dict(top=hexc('#5C6B44'), pants=hexc('#4A563A'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#4A563A'),
               belt=hexc('#3A2A1F'), hair=hexc('#8A8078'), brow=hexc('#6A6058'))
SOVS = dict(top=hexc('#7C8450'), pants=hexc('#3E4A3A'), shoes=hexc('#1A1A1A'), belt=hexc('#5A3A26'), buttons=hexc('#C9B07A'))
KIDS = [dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16')),
        dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#C79A3E'), lady=True, hair=hexc('#C79A4E'), shoes=hexc('#3A2A1F')),
        dict(top=hexc('#4F7A4F'), pants=hexc('#7A6A50'), shoes=hexc('#2A1E16'), hair=hexc('#7A4A2A'), skin=SKIN2),
        dict(kind='dress', top=hexc('#C74B5A'), skirt=hexc('#3E4A5E'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A1E16')),
        dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), hair=hexc('#5A3420')),
        dict(kind='dress', top=hexc('#6A8E5A'), skirt=hexc('#8E3B36'), lady=True, hair=hexc('#A06A3A'), shoes=hexc('#2A1E16'), skin=SKIN2)]
SILVER = hexc('#CBD1D9'); SILVER2 = hexc('#9AA3AF'); NAVY = hexc('#2B3F7A')

def peakcap(ctx, x, y, s, crown=hexc('#6B6A48'), badge=GOLD):
    hy = y - 680*s
    setc(ctx, crown); ellipse(ctx, x, hy - 108*s, 160*s, 50*s); ctx.fill()
    rrect(ctx, x - 125*s, hy - 112*s, 250*s, 52*s, 16*s); ctx.fill()
    setc(ctx, hexc('#1A1A1A')); ellipse(ctx, x + 20*s, hy - 58*s, 140*s, 20*s); ctx.fill()
    setc(ctx, badge); circle(ctx, x, hy - 100*s, 20*s); ctx.fill()

def sidecap(ctx, x, y, s, col=hexc('#7C8450')):
    hy = y - 680*s
    setc(ctx, col); ctx.move_to(x - 135*s, hy - 70*s); ctx.line_to(x - 110*s, hy - 150*s); ctx.line_to(x + 110*s, hy - 150*s)
    ctx.line_to(x + 135*s, hy - 70*s); ctx.close_path(); ctx.fill()
    star(ctx, x, hy - 105*s, 24*s, RED)

def star(ctx, x, y, r, col):
    setc(ctx, col); ctx.new_path()
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.42
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def roundel(ctx, x, y, r):
    setc(ctx, NAVY); circle(ctx, x, y, r); ctx.fill(); star(ctx, x, y, r*0.85, WHITE)

def pilot(ctx, x, y, s, pose=None):
    p = dict(la=(15, 10), ra=(15, -10), smile=.5); p.update(pose or {})
    person(ctx, x, y, s, PILOT, p)
    peakcap(ctx, x, y, s)

def general(ctx, x, y, s, pose=None):
    p = dict(la=(15, 10), ra=(15, -10), brow=.6); p.update(pose or {})
    person(ctx, x, y, s, GENERAL, p)
    peakcap(ctx, x, y, s, crown=hexc('#4A563A'))
    for dx in (-60, 60): star(ctx, x + dx*s, y - 545*s, 18*s, GOLD)   # shoulder stars

def sovsoldier(ctx, x, y, s, pose=None):
    p = dict(la=(15, 10), ra=(15, -10), brow=.8, look=(0, 0)); p.update(pose or {})
    person(ctx, x, y, s, SOVS, p)
    sidecap(ctx, x, y, s)

def kid(ctx, x, y, s, i, pose=None):
    p = dict(la=(15, 10), ra=(15, -10)); p.update(pose or {})
    person(ctx, x, y, s, KIDS[i % len(KIDS)], p)

def prop_disc(ctx, x, y, r, t):
    setc(ctx, (0.2, 0.2, 0.22, 0.25)); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, (0.15, 0.15, 0.17, 0.8)); ctx.set_line_width(r*0.14)
    a = t*40
    for k in range(4):
        b = a + k*math.pi/2
        ctx.move_to(x, y); ctx.line_to(x + math.cos(b)*r, y + math.sin(b)*r*0.35); ctx.stroke()

def plane_side(ctx, x, y, s, t, flip=1, rot=0.0):
    """C-54-like four-engine transport, side view; nose to the right (flip=-1 → left)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*flip, s)
    setc(ctx, SILVER2); ctx.move_to(-330, -10); ctx.line_to(-420, -170); ctx.line_to(-360, -170); ctx.line_to(-250, -30); ctx.close_path(); ctx.fill()  # fin
    setc(ctx, SILVER2); ellipse(ctx, -350, 0, 90, 16); ctx.fill()                                                                     # stabilizer
    setc(ctx, SILVER); ctx.move_to(-400, -20); ctx.curve_to(-300, -60, 200, -62, 300, -50); ctx.curve_to(400, -40, 420, 20, 380, 40)
    ctx.curve_to(300, 60, -200, 55, -380, 20); ctx.close_path(); ctx.fill()                                                         # fuselage
    setc(ctx, hexc('#2E3A4A')); ctx.move_to(300, -46); ctx.curve_to(340, -44, 372, -30, 386, -12); ctx.line_to(322, -12); ctx.close_path(); ctx.fill()  # cockpit
    setc(ctx, hexc('#3E4A5A'))
    for i in range(9): rrect(ctx, -220 + i*52, -26, 22, 18, 6); ctx.fill()
    setc(ctx, SILVER2); ellipse(ctx, 40, 18, 170, 22); ctx.fill()                                                                     # wing
    for ex in (-10, 110):
        setc(ctx, SILVER2); rrect(ctx, ex - 10, 22, 110, 40, 18); ctx.fill()
        prop_disc(ctx, ex + 102, 42, 42, t + ex)
    roundel(ctx, -150, 12, 28)
    ctx.restore()

def plane_front(ctx, x, y, s, t, roll=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(roll); ctx.scale(s, s)
    setc(ctx, SILVER2); ctx.move_to(-14, -60); ctx.line_to(-8, -230); ctx.line_to(8, -230); ctx.line_to(14, -60); ctx.close_path(); ctx.fill()  # fin
    rrect(ctx, -170, -95, 340, 18, 9); ctx.fill()                                                                                     # stabilizer
    setc(ctx, SILVER); ctx.move_to(-560, -30); ctx.line_to(560, -30); ctx.line_to(560, -2); ctx.line_to(-560, -2); ctx.close_path(); ctx.fill()  # wing
    setc(ctx, SILVER); circle(ctx, 0, -10, 80); ctx.fill()                                                                            # fuselage
    setc(ctx, hexc('#2E3A4A')); rrect(ctx, -46, -62, 40, 26, 8); ctx.fill(); rrect(ctx, 6, -62, 40, 26, 8); ctx.fill()
    for ex in (-380, -200, 200, 380):
        setc(ctx, SILVER2); circle(ctx, ex, -6, 34); ctx.fill()
        setc(ctx, hexc('#3A3A40')); circle(ctx, ex, -6, 12); ctx.fill()
        setc(ctx, (0.2, 0.2, 0.22, 0.22)); circle(ctx, ex, -6, 78); ctx.fill()
        setc(ctx, (0.12, 0.12, 0.14, 0.7)); ctx.set_line_width(10)
        for k in range(3):
            b = t*35 + k*2*math.pi/3 + ex
            ctx.move_to(ex, -6); ctx.line_to(ex + math.cos(b)*76, -6 + math.sin(b)*76); ctx.stroke()
    roundel(ctx, -480, -16, 14); roundel(ctx, 480, -16, 14)
    setc(ctx, hexc('#2A2A2E')); rrect(ctx, -6, 66, 12, 30, 4); ctx.fill(); circle(ctx, 0, 102, 14); ctx.fill()  # nose wheel
    ctx.restore()

def candy(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, YELLOW); rrect(ctx, -40, -18, 80, 36, 6); ctx.fill()
    setc(ctx, hexc('#6E3A22')); ctx.rectangle(-18, -18, 36, 36); ctx.fill()
    setc(ctx, RED); ctx.rectangle(-40, -4, 80, 8); ctx.fill()
    ctx.restore()

def parachute(ctx, x, y, s, t, ph=0.0):
    """white handkerchief canopy, candy bar hanging below; (x,y) = canopy centre"""
    sw = math.sin(t*2.2 + ph)*0.18
    ctx.save(); ctx.translate(x, y); ctx.rotate(sw); ctx.scale(s, s)
    setc(ctx, hexc('#6A6A70')); ctx.set_line_width(4)
    for dx in (-78, -28, 28, 78): ctx.move_to(dx, 4); ctx.line_to(0, 118); ctx.stroke()
    setc(ctx, hexc('#FBF8F0')); ctx.new_path(); ctx.arc(0, 8, 84, math.pi, 2*math.pi)
    for i in range(4):
        cx = 84 - 21 - i*42
        ctx.arc(cx, 8, 21, 0, math.pi)
    ctx.close_path(); ctx.fill()
    setc(ctx, (0.85, 0.3, 0.25, 0.55)); ctx.set_line_width(5)
    ctx.new_path(); ctx.arc(0, 8, 70, math.pi*1.05, math.pi*1.95); ctx.stroke()      # hanky stripe
    candy(ctx, 0, 136, 0.9)
    ctx.restore()

def gum(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); rrect(ctx, -86, -18, 180, 46, 8); ctx.fill()
    setc(ctx, hexc('#F3E9C8')); rrect(ctx, -90, -24, 180, 46, 8); ctx.fill()
    setc(ctx, hexc('#3FA36B')); ctx.rectangle(-30, -24, 60, 46); ctx.fill()
    ctx.restore()

def crate(ctx, x, y, s, lab=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#B98A52')); rrect(ctx, -70, -60, 140, 120, 8); ctx.fill()
    setc(ctx, hexc('#8E6438')); ctx.set_line_width(10)
    ctx.rectangle(-64, -54, 128, 108); ctx.stroke(); ctx.move_to(-64, -54); ctx.line_to(64, 54); ctx.stroke()
    ctx.restore()

def fence(ctx, y0, y1, t=0.0):
    """barbed-wire airfield fence between y0 (top) and y1 (ground)"""
    setc(ctx, hexc('#5A4A3A'))
    for px in range(-60, 1200, 260): rrect(ctx, px - 12, y0 - 20, 24, y1 - y0 + 20, 6); ctx.fill()
    ctx.set_line_width(5); setc(ctx, hexc('#4A4A50'))
    n = 6
    for i in range(n):
        yy = y0 + i*(y1 - y0 - 60)/(n - 1)
        ctx.move_to(-200, yy); ctx.line_to(1300, yy + 6); ctx.stroke()
        for bx in range(-180, 1300, 70):
            ctx.move_to(bx - 9, yy - 9); ctx.line_to(bx + 9, yy + 9); ctx.move_to(bx + 9, yy - 9); ctx.line_to(bx - 9, yy + 9); ctx.stroke()

def airfield(ctx, t, ground=1250):
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    setc(ctx, hexc('#B9B4A6')); ctx.rectangle(80, ground - 260, 520, 260); ctx.fill()          # hangar
    setc(ctx, hexc('#8E8A80')); ctx.new_path(); ctx.arc(340, ground - 250, 260, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A4A50')); ctx.rectangle(200, ground - 200, 280, 200); ctx.fill()
    setc(ctx, hexc('#A9BE86')); ctx.rectangle(-800, ground, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#8E8E92')); ctx.rectangle(-800, ground + 40, 2700, 90); ctx.fill()
    setc(ctx, WHITE)
    for i in range(-2, 12): ctx.rectangle(i*160, ground + 80, 80, 10); ctx.fill()

def ruins(ctx, base, cols=(hexc('#D8C8A8'), hexc('#C9A88A'), hexc('#BFB6A4'), hexc('#D9B98E'))):
    spec = ((-140, 300, 620, ((0, 0), (.3, -90), (.5, 40), (.8, -140), (1, -40))),
            (170, 280, 820, ((0, 0), (.4, 0), (.6, -120), (1, -60))),
            (460, 300, 560, ((0, -80), (.35, 30), (.6, -40), (1, 0))),
            (770, 300, 760, ((0, 0), (.3, -160), (.7, -40), (1, -200))),
            (1060, 260, 600, ((0, 0), (1, -40))))
    for i, (x, w, h, top) in enumerate(spec):
        setc(ctx, cols[i % len(cols)]); ctx.move_to(x, base)
        for fx, dy in top: ctx.line_to(x + fx*w, base - h - dy)
        ctx.line_to(x + w, base); ctx.close_path(); ctx.fill()
        for r in range(int((h - 200)//150)):
            for c in range(2):
                wx = x + 50 + c*(w - 150); wy = base - h + 80 + r*150
                setc(ctx, hexc('#4A4038')); rrect(ctx, wx, wy, 60, 90, 6); ctx.fill()
    setc(ctx, hexc('#A89A86'))
    for i in range(16): circle(ctx, -40 + i*80, base + 10 - (i % 3)*14, 46 + (i % 4)*8); ctx.fill()

def barrier(ctx, x, y, w, k=1.0):
    """striped boom across the road, k=1 closed"""
    setc(ctx, hexc('#3A3A40')); rrect(ctx, x - 20, y - 120, 40, 140, 8); ctx.fill()
    ctx.save(); ctx.translate(x, y - 100); ctx.rotate(-(1 - k)*1.2)
    for i in range(int(w//80)):
        setc(ctx, RED if i % 2 == 0 else WHITE); ctx.rectangle(i*80, -18, 80, 36); ctx.fill()
    ctx.restore()

def road_scene(ctx, t):
    sky(ctx, hexc('#9DB6C8'), hexc('#E9DCC0')); clouds(ctx, t)
    setc(ctx, hexc('#9AAE7A')); ctx.rectangle(-800, 1150, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#7A7A80')); ctx.move_to(440, 1150); ctx.line_to(640, 1150); ctx.line_to(1300, 2200); ctx.line_to(-220, 2200); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#E9E2CF'))
    for i in range(6):
        yy = 1180 + i*130; ww = 8 + i*5
        ctx.rectangle(540 - ww/2, yy, ww, 60 + i*10); ctx.fill()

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
