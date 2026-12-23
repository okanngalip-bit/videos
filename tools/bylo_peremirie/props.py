exec(open('helpers.py').read())
# ---------- «Рождественское перемирие»: Западный фронт, декабрь 1914 ----------
BRIT = dict(top=hexc('#8C7B4E'), pants=hexc('#76683F'), shoes=hexc('#4A3422'), belt=hexc('#5E4A2C'), buttons=hexc('#D9B44A'), collar=hexc('#7A6A40'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
BRIT2 = dict(BRIT, hair=hexc('#C47A3A'), brow=hexc('#9A5A2A'))
BRIT3 = dict(BRIT, skin=SKIN2, hair=hexc('#1E1B1A'))
GER = dict(top=hexc('#6F7763'), pants=hexc('#5B6250'), shoes=hexc('#1A1A1A'), belt=hexc('#2A2A2A'), buttons=hexc('#C9CCC4'), collar=hexc('#8E3B36'), hair=hexc('#C9A46A'), brow=hexc('#9A7A44'))
GER2 = dict(GER, hair=hexc('#2A1E16'), brow=hexc('#2A1E16'))
GER3 = dict(GER, skin=SKIN2, hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
GEN = dict(top=hexc('#8C7B4E'), pants=hexc('#76683F'), shoes=hexc('#3A2618'), belt=hexc('#5E3A22'), buttons=GOLD, collar=hexc('#C0392B'), hair=hexc('#B8B2AA'), brow=hexc('#8A847C'), skin=hexc('#E39A84'))
GENG = dict(top=hexc('#6F7763'), pants=hexc('#5B6250'), shoes=hexc('#1A1A1A'), belt=hexc('#2A2A2A'), buttons=GOLD, collar=hexc('#C0392B'), hair=hexc('#B8B2AA'), brow=hexc('#8A847C'), skin=hexc('#E39A84'))
NARR = dict(top=hexc('#B2563E'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
SNOW = hexc('#EEF2F5'); SNOW2 = hexc('#D9E1E8'); MUD = hexc('#6E5038'); MUD2 = hexc('#57402C')
SAND = hexc('#B89E72'); SAND2 = hexc('#9E865E'); TREE = hexc('#2F6B4F'); TREE2 = hexc('#26583F')
WOOD = hexc('#8A5A36'); WOOD2 = hexc('#6E4428')

def hand(side, ang, x, y, s, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130; hy = -260 - 260 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + hy*s

def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def star(ctx, x, y, r):
    ctx.new_path()
    for k in range(10):
        a = -math.pi/2 + k*math.pi/5; rr = r if k % 2 == 0 else r*0.45
        (ctx.move_to if k == 0 else ctx.line_to)(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path()

def tommy_cap(ctx, x, y, s, flip=1, col=hexc('#7E6E44')):  # British 1914 peaked service cap
    hy = y - 680*s
    setc(ctx, col); rrect(ctx, x - 140*s, hy - 158*s, 280*s, 82*s, 30*s); ctx.fill()
    setc(ctx, hexc('#6A5C38')); ctx.rectangle(x - 132*s, hy - 96*s, 264*s, 24*s); ctx.fill()
    setc(ctx, hexc('#3A2A1A')); ellipse(ctx, x + 26*s*flip, hy - 72*s, 140*s, 18*s); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x, hy - 120*s, 15*s); ctx.fill()

def pickel(ctx, x, y, s, flip=1, col=hexc('#7A7C66')):  # German Pickelhaube with field-grey cover
    hy = y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 52*s, 138*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2A2A')); ellipse(ctx, x + 30*s*flip, hy - 52*s, 158*s, 17*s); ctx.fill()
    setc(ctx, hexc('#B9B7A8')); ctx.rectangle(x - 22*s, hy - 206*s, 44*s, 22*s); ctx.fill()
    ctx.move_to(x - 18*s, hy - 206*s); ctx.line_to(x, hy - 290*s); ctx.line_to(x + 18*s, hy - 206*s); ctx.close_path(); ctx.fill()

def gen_cap(ctx, x, y, s, flip=1):  # British staff officer: red band
    hy = y - 680*s
    setc(ctx, hexc('#7E6E44')); rrect(ctx, x - 150*s, hy - 170*s, 300*s, 90*s, 34*s); ctx.fill()
    setc(ctx, hexc('#C0392B')); ctx.rectangle(x - 136*s, hy - 104*s, 272*s, 30*s); ctx.fill()
    setc(ctx, hexc('#2A1E16')); ellipse(ctx, x + 26*s*flip, hy - 72*s, 150*s, 20*s); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x, hy - 134*s, 18*s); ctx.fill()

def mous(ctx, x, y, s, col=hexc('#5A3420'), up=0.0):
    hy = y - 680*s + 52*s
    setc(ctx, col)
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(x, hy - 12*s); ctx.curve_to(x + d*30*s, hy - 20*s, x + d*60*s, hy - 5*s, x + d*88*s, hy + (14 - 62*up)*s)
        ctx.curve_to(x + d*66*s, hy + (26 - 10*up)*s, x + d*26*s, hy + 24*s, x, hy + 10*s); ctx.close_path(); ctx.fill()

def tommy(ctx, x, y, s, pose, outfit=BRIT, flip=1, cap=True):
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, outfit, d)
    if cap: tommy_cap(ctx, x, y, s, flip)

def fritz(ctx, x, y, s, pose, outfit=GER, flip=1, helmet=True, stache=False):
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, outfit, d)
    if stache: mous(ctx, x, y, s, outfit.get('brow', HAIR))
    if helmet: pickel(ctx, x, y, s, flip)

def rifle(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#2E2E33')); rrect(ctx, -10, -420, 20, 330, 6); ctx.fill()
    setc(ctx, hexc('#7A4A28')); ctx.move_to(-16, -150); ctx.line_to(16, -150); ctx.line_to(26, 40); ctx.line_to(30, 120); ctx.line_to(-30, 120); ctx.line_to(-18, 40); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2E2E33')); ctx.rectangle(-22, -90, 12, 40); ctx.fill()
    ctx.restore()

def snowfall(ctx, t, n=60, a=0.85):
    setc(ctx, (1, 1, 1, a))
    for k in range(n):
        x = (k*173 + 40*math.sin(t*0.8 + k)) % 1300 - 110
        y = ((k*311) % 2200 + t*(60 + (k % 5)*14)) % 2200 - 200
        circle(ctx, x, y, 4 + (k % 3)*2.5); ctx.fill()

def night_sky(ctx, t, moon=True):
    sky(ctx, hexc('#14203A'), hexc('#34476B'))
    setc(ctx, (1, 1, .9, .8))
    for k in range(40):
        x = (k*277) % 1500 - 200; y = (k*131) % 900 - 300
        circle(ctx, x, y, 2.5 + (k % 3)*1.5 + 1.2*math.sin(t*3 + k)); ctx.fill()
    if moon:
        setc(ctx, hexc('#F6EBC8')); circle(ctx, 860, 160, 80); ctx.fill()
        setc(ctx, hexc('#14203A', .35)); circle(ctx, 890, 140, 70); ctx.fill()

def day_sky(ctx):
    sky(ctx, hexc('#9FB3C6'), hexc('#E6E2D8'))

def snow_ground(ctx, y0):
    setc(ctx, SNOW); ctx.rectangle(-800, y0, 2700, 3200); ctx.fill()
    setc(ctx, SNOW2)
    for k in range(40): ellipse(ctx, (k*331) % 1900 - 400, y0 + 30 + (k*149) % 700, 70, 10); ctx.fill()

def stake_wire(ctx, x0, x1, y, h=110):
    setc(ctx, hexc('#4A3A2A'))
    xs = [x0 + i*(x1 - x0)/5 for i in range(6)]
    for x in xs:
        ctx.save(); ctx.translate(x, y); ctx.rotate(.25); ctx.rectangle(-8, -h, 16, h + 20); ctx.fill(); ctx.restore()
        ctx.save(); ctx.translate(x, y); ctx.rotate(-.25); ctx.rectangle(-8, -h, 16, h + 20); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#3A3A40')); ctx.set_line_width(4)
    for r in range(3):
        ctx.move_to(x0, y - 20 - r*30)
        for i in range(60):
            xx = x0 + (x1 - x0)*i/59; ctx.line_to(xx, y - 20 - r*30 + (10 if i % 2 else -10))
        ctx.stroke()

def sandbags(ctx, x0, x1, ytop, rows=3, snow=True, col=SAND, col2=SAND2):
    setc(ctx, hexc('#7E6A48')); ctx.rectangle(x0 - 300, ytop + 24, x1 - x0 + 600, rows*58); ctx.fill()
    for r in range(rows):
        y = ytop + r*58
        off = 0 if r % 2 else 60
        for i in range(int((x1 - x0)//120) + 2):
            bx = x0 - off + i*120
            setc(ctx, col2); rrect(ctx, bx + 4, y + 6, 116, 58, 24); ctx.fill()
            setc(ctx, col); rrect(ctx, bx, y, 116, 56, 24); ctx.fill()
            setc(ctx, col2); ctx.rectangle(bx + 18, y + 26, 80, 4); ctx.fill()
    if snow:
        setc(ctx, SNOW)
        for i in range(int((x1 - x0)//120) + 2):
            ellipse(ctx, x0 - 60 + i*120 + 58, ytop + 6, 52, 14); ctx.fill()

def candle_tree(ctx, x, base, s, t, lit=1.0, n=5):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    if lit > 0:
        g = cairo.RadialGradient(0, -190, 10, 0, -190, 330); g.add_color_stop_rgba(0, 1, .82, .4, .45*lit); g.add_color_stop_rgba(1, 1, .82, .4, 0)
        ctx.set_source(g); circle(ctx, 0, -190, 330); ctx.fill()
    setc(ctx, WOOD2); ctx.rectangle(-14, -50, 28, 50); ctx.fill()
    for (w, y, c) in ((130, -40, TREE2), (105, -150, TREE), (78, -250, TREE)):
        setc(ctx, c); ctx.move_to(-w, y); ctx.line_to(0, y - 150); ctx.line_to(w, y); ctx.close_path(); ctx.fill()
    setc(ctx, SNOW)
    for (w, y) in ((130, -40), (105, -150), (78, -250)):
        ellipse(ctx, -w*0.45, y - 8, w*0.35, 8); ctx.fill()
    pts = [(-80, -60), (70, -70), (-50, -170), (55, -175), (0, -275)][:n]
    for k, (cx, cy) in enumerate(pts):
        setc(ctx, hexc('#F7F1E3')); ctx.rectangle(cx - 7, cy - 34, 14, 34); ctx.fill()
        if lit > 0:
            fl = 1 + .15*math.sin(t*12 + k*1.7)
            setc(ctx, hexc('#F08A2E', lit)); ellipse(ctx, cx, cy - 46, 8, 15*fl); ctx.fill()
            setc(ctx, hexc('#FFE08A', lit)); ellipse(ctx, cx, cy - 43, 4, 8*fl); ctx.fill()
    setc(ctx, YELLOW); star(ctx, 0, -405, 26); ctx.fill()
    ctx.restore()

def note_float(ctx, x, y, t, t0, k=0, col=WHITE, s=.55):
    if t < t0: return
    u = (t - t0)*0.6 + k*0.33
    u = u % 1.0
    a = 1 - u
    ctx.save(); ctx.translate(x + 40*math.sin(t*2 + k), y - u*380); ctx.rotate(.2*math.sin(t*3 + k))
    note(ctx, 0, 0, s, col[:3] + (a,)); ctx.restore()

def smoke(ctx, x, y, t, s=1.0, col=(0.55, 0.55, 0.58)):
    for k in range(4):
        u = (t*0.35 + k/4) % 1
        setc(ctx, col + (.55*(1 - u),)); circle(ctx, x + 50*math.sin(k*2 + t*.5)*s + u*60*s, y - u*420*s, (50 + 90*u)*s); ctx.fill()

def crater(ctx, x, y, w):
    setc(ctx, MUD2); ellipse(ctx, x, y, w, w*0.18); ctx.fill()
    setc(ctx, SNOW2); ellipse(ctx, x, y - w*0.05, w*0.75, w*0.1); ctx.fill()

def trench_xsec(ctx, x, top, w, d):  # cut-away trench in snowy ground
    setc(ctx, MUD); ctx.move_to(x - w/2, top); ctx.line_to(x - w/2 + 40, top + d); ctx.line_to(x + w/2 - 40, top + d); ctx.line_to(x + w/2, top); ctx.close_path(); ctx.fill()
    setc(ctx, MUD2); ctx.rectangle(x - w/2 + 40, top + d - 30, w - 80, 30); ctx.fill()
    setc(ctx, WOOD)
    for i in range(int(w//90)):
        ctx.rectangle(x - w/2 + 60 + i*90, top + d - 24, 70, 14); ctx.fill()

def cigarettes(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -86, -116, 180, 240, 16); ctx.fill()
    setc(ctx, hexc('#C0392B')); rrect(ctx, -90, -120, 180, 240, 16); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, -60, -40, 120, 90, 10); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 5, 28); ctx.fill()
    for k in range(3):
        setc(ctx, hexc('#F7F3EA')); ctx.rectangle(-60 + k*44, -190, 32, 80); ctx.fill()
        setc(ctx, hexc('#D9A35A')); ctx.rectangle(-60 + k*44, -190, 32, 24); ctx.fill()
    ctx.restore()

def chocolate(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -146, -76, 300, 160, 14); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -150, -80, 300, 160, 14); ctx.fill()
    setc(ctx, hexc('#6E4428'))
    for i in range(4):
        for j in range(2): rrect(ctx, -136 + i*70, -66 + j*72, 60, 62, 8); ctx.fill()
    setc(ctx, hexc('#2F4A6B')); ctx.rectangle(-30, -82, 182, 166); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-30, -82, 14, 166); ctx.fill()
    ctx.restore()

def bottle(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -66, -96, 140, 230, 30); ctx.fill()
    setc(ctx, hexc('#4F8A6B')); rrect(ctx, -70, -100, 140, 230, 30); ctx.fill()
    rrect(ctx, -26, -190, 52, 110, 12); ctx.fill()
    setc(ctx, hexc('#2A1E16')); rrect(ctx, -30, -214, 60, 34, 8); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, -54, -30, 108, 90, 8); ctx.fill()
    setc(ctx, RED); ctx.rectangle(-40, -6, 80, 10); ctx.fill(); ctx.rectangle(-40, 18, 60, 8); ctx.fill()
    setc(ctx, (1, 1, 1, .3)); rrect(ctx, -52, -80, 18, 150, 9); ctx.fill()
    ctx.restore()

def ball(ctx, x, y, r, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    setc(ctx, (0, 0, 0, .2)); ellipse(ctx, 0, r*1.05, r*0.9, r*0.2); ctx.fill()
    setc(ctx, hexc('#A0683A')); circle(ctx, 0, 0, r); ctx.fill()  # 1914 leather ball
    setc(ctx, hexc('#7A4A28')); ctx.set_line_width(r*0.1)
    ctx.move_to(-r, 0); ctx.curve_to(-r*.3, -r*.25, r*.3, -r*.25, r, 0); ctx.stroke()
    ctx.move_to(0, -r); ctx.curve_to(-r*.25, -r*.3, -r*.25, r*.3, 0, r); ctx.stroke()
    setc(ctx, (1, 1, 1, .25)); circle(ctx, -r*.35, -r*.4, r*.22); ctx.fill()
    ctx.restore()

def wcross(ctx, x, base, s, col=hexc('#7A5A3E')):
    setc(ctx, col); ctx.rectangle(x - 12*s, base - 240*s, 24*s, 240*s); ctx.fill(); ctx.rectangle(x - 70*s, base - 190*s, 140*s, 22*s); ctx.fill()
    setc(ctx, SNOW); ellipse(ctx, x, base, 90*s, 18*s); ctx.fill()

def hq(ctx):
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#6E4A2C'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    # big map with front line
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, 168, 368, 760, 520, 10); ctx.fill()
    setc(ctx, hexc('#EFE6CC')); rrect(ctx, 160, 360, 760, 520, 10); ctx.fill()
    setc(ctx, hexc('#B9C9A6')); ctx.move_to(200, 420); ctx.curve_to(400, 380, 700, 470, 880, 420); ctx.line_to(880, 840); ctx.line_to(200, 840); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9CB7D0')); ctx.move_to(200, 400); ctx.line_to(330, 400); ctx.curve_to(300, 500, 230, 560, 200, 600); ctx.close_path(); ctx.fill()
    setc(ctx, RED); ctx.set_line_width(10); ctx.move_to(420, 400); ctx.curve_to(480, 520, 440, 650, 520, 860); ctx.stroke()
    for (px, py, c) in ((360, 600, hexc('#2F4A6B')), (590, 560, hexc('#2A2A2A')), (370, 760, hexc('#2F4A6B')), (610, 720, hexc('#2A2A2A'))):
        setc(ctx, c); circle(ctx, px, py, 16); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1200); ctx.fill()

def order_paper(ctx, x, y, s, rot, t, t_stamp):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -290, -370, 600, 760, 12); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -300, -380, 600, 760, 12); ctx.fill()
    ctext(ctx, 0, -270, 'ПРИКАЗ', 82, INK); setc(ctx, INK); ctx.rectangle(-240, -240, 480, 8); ctx.fill()
    ctext(ctx, 0, -150, 'НИКАКИХ', 60, INK); ctext(ctx, 0, -80, 'ПЕРЕМИРИЙ', 60, INK)
    setc(ctx, hexc('#BDB6A4'))
    for k in range(5): ctx.rectangle(-230, -10 + k*48, (460, 400, 440, 300, 380)[k], 16); ctx.fill()
    setc(ctx, hexc('#2F3E7A')); ctx.set_line_width(6); ctx.move_to(60, 300); ctx.curve_to(110, 250, 150, 330, 200, 280); ctx.curve_to(230, 260, 240, 300, 260, 290); ctx.stroke()
    ctx.restore()
    if t >= t_stamp:
        k = clamp((t - t_stamp)/0.18); sc = 1.8 - 0.8*k
        ctx.save(); ctx.translate(x, y + 60*s); ctx.rotate(rot - 0.25); ctx.scale(sc*s, sc*s)
        col = hexc('#C0392B', .9*k); setc(ctx, col); ctx.set_line_width(14)
        rrect(ctx, -320, -70, 640, 140, 20); ctx.stroke()
        ctext(ctx, 0, 26, 'ЗАПРЕЩЕНО', 76, col)
        ctx.restore()

def scoreboard(ctx, x, y, s, t, t_in):
    if t < t_in: return
    k = back_out((t - t_in)/.35)
    ctx.save(); ctx.translate(x, y); ctx.scale(k*s, k*s)
    setc(ctx, (0, 0, 0, .3)); rrect(ctx, -232, -132, 480, 280, 30); ctx.fill()
    setc(ctx, hexc('#2A2D33')); rrect(ctx, -240, -140, 480, 280, 30); ctx.fill()
    ctext(ctx, -120, -70, 'НЕМЦЫ', 40, hexc('#C9CCC4')); ctext(ctx, 120, -70, 'БРИТАНЦЫ', 34, hexc('#D9B44A'))
    ctext(ctx, 0, 90, '3 : 2', 150, YELLOW)
    ctx.restore()
