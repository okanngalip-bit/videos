# ---------- «Новый год Петра»: реквизит ----------
BOYAR1 = dict(kind='robe', top=hexc('#8E2F2A'), shoes=hexc('#3A2A1F'), trim=GOLD, beardc=hexc('#6A6058'), hair=hexc('#4A4038'), brow=hexc('#4A4038'))
BOYAR2 = dict(kind='robe', top=hexc('#3E5E7A'), shoes=hexc('#3A2A1F'), trim=hexc('#E6C46A'), beardc=hexc('#5A3A26'), hair=hexc('#5A3A26'), brow=hexc('#5A3A26'))
BOYAR3 = dict(kind='robe', top=hexc('#7A5A2E'), shoes=hexc('#3A2A1F'), trim=RED, beardc=hexc('#3A2A20'), hair=hexc('#3A2A20'), brow=hexc('#3A2A20'))
MONK = dict(kind='robe', top=hexc('#2A2630'), shoes=hexc('#151515'), trim=hexc('#3A3542'), beardc=hexc('#8A8078'), hair=hexc('#8A8078'), brow=hexc('#6A6058'), hatc=hexc('#1E1B22'))
TOWN1 = dict(top=hexc('#B5563E'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#E6C46A'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), beardc=hexc('#7A4A2A'))
TOWN2 = dict(kind='dress', top=hexc('#4F7A4F'), skirt=hexc('#8E3B36'), apron=hexc('#E9E2CF'), lady=True, hair=hexc('#5A3420'), brow=hexc('#4A2A18'), shoes=hexc('#2A1E16'))
TOWN3 = dict(top=hexc('#2F4A6B'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), belt=RED, hair=hexc('#2A1E16'), skin=SKIN2, beardc=hexc('#2A1E16'))
FIR = hexc('#2F6B4F'); FIR2 = hexc('#3F8A5E'); JUN = hexc('#4E7A6A')

def boyar_hat(ctx, x, y, s, band=RED):  # tall fur "gorlatnaya" hat
    hy = y - 680*s
    setc(ctx, hexc('#5A3D2B')); ctx.move_to(x - 115*s, hy - 60*s); ctx.line_to(x - 135*s, hy - 330*s)
    ctx.curve_to(x - 60*s, hy - 355*s, x + 60*s, hy - 355*s, x + 135*s, hy - 330*s); ctx.line_to(x + 115*s, hy - 60*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6E4C36'))
    for i in range(-2, 3): ctx.rectangle(x + (i*48 - 6)*s, hy - 320*s, 12*s, 240*s); ctx.fill()
    setc(ctx, band); rrect(ctx, x - 140*s, hy - 100*s, 280*s, 50*s, 20*s); ctx.fill()

def boyar(ctx, x, y, s, outfit, pose, band=RED, flip=1):
    d = dict(pose); d['flip'] = flip; d.setdefault('beard', 230)
    person(ctx, x, y, s, outfit, d); boyar_hat(ctx, x, y, s, band)

def snow(ctx, t, n=60, seed=3, alpha=0.85, big=1.0):
    setc(ctx, (1, 1, 1, alpha))
    for i in range(n):
        ph = (i*0.6180339*997 + seed) % 1
        x = (ph*1400 - 160 + math.sin(t*1.3 + i)*30) % 1400 - 160
        y = ((i*137.5 + t*(90 + (i % 5)*25)) % 2300) - 200
        circle(ctx, x, y, (5 + (i % 4)*3)*big); ctx.fill()

def snowground(ctx, y0, col=hexc('#EEF2F6'), dark=hexc('#D8E0EA')):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, dark)
    for i in range(-6, 18): ellipse(ctx, i*160 + (i % 3)*40, y0 + 120 + (i % 4)*90, 90, 16); ctx.fill()

def calendar_leaf(ctx, cx, cy, s, num, month, k=1.0, rot=0.0, col=RED):
    if k <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -170, -190, 360, 420, 30); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -180, -210, 360, 420, 30); ctx.fill()
    setc(ctx, col); rrect(ctx, -180, -210, 360, 110, 30); ctx.fill(); ctx.rectangle(-180, -140, 360, 40); ctx.fill()
    setc(ctx, hexc('#3A3A3A'))
    for dx in (-90, 90): rrect(ctx, dx - 12, -240, 24, 70, 12); ctx.fill()
    ctext(ctx, 0, -128, month, 50, WHITE)
    ctext(ctx, 0, 140, num, 230, INK)
    ctx.restore()

def leaf(ctx, x, y, s, rot, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); setc(ctx, col)
    ctx.move_to(0, -40); ctx.curve_to(30, -20, 30, 20, 0, 40); ctx.curve_to(-30, 20, -30, -20, 0, -40); ctx.fill()
    ctx.restore()

def falling_leaves(ctx, t, t0):
    if t < t0: return
    cols = (hexc('#E08A2E'), hexc('#C9482E'), hexc('#E8B43C'))
    for i in range(14):
        x = 80 + (i*167) % 960 + math.sin(t*2 + i)*40
        y = -100 + ((t - t0)*(260 + (i % 4)*60) + i*150) % 2000
        leaf(ctx, x, y, 1.2, t*2 + i, cols[i % 3])

def fir_branch(ctx, x, y, s, rot=0.0, col=FIR, kind='fir'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.set_line_width(10); ctx.move_to(0, 0); ctx.line_to(220, 0); ctx.stroke()
    setc(ctx, col)
    if kind == 'pine':  # long needles in tufts
        ctx.set_line_width(6)
        for i in range(5):
            bx = 40 + i*42
            for a in range(-3, 4):
                ctx.move_to(bx, 0); ctx.line_to(bx + 40*math.cos(a*0.4 - 0.9), 60*math.sin(a*0.4 - 0.9)*(1 if a % 2 else -1)); ctx.stroke()
    elif kind == 'juniper':  # bushy blobs with berries
        for i in range(6): circle(ctx, 30 + i*36, (i % 2)*16 - 8, 30); ctx.fill()
        setc(ctx, hexc('#3E4E8A'))
        for i in range(5): circle(ctx, 45 + i*38, 22 - (i % 2)*40, 9); ctx.fill()
    else:  # fir: short needles both sides
        for i in range(10):
            bx = 20 + i*20
            ctx.move_to(bx, 0); ctx.line_to(bx + 26, -38 + i*1.5); ctx.line_to(bx + 34, -30 + i*1.5); ctx.close_path(); ctx.fill()
            ctx.move_to(bx, 0); ctx.line_to(bx + 26, 38 - i*1.5); ctx.line_to(bx + 34, 30 - i*1.5); ctx.close_path(); ctx.fill()
    ctx.restore()

def fir_tree(ctx, x, base, s, col=FIR, col2=FIR2, deco=False, t=0.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-22, -80, 44, 80); ctx.fill()
    for i, (w, y0) in enumerate(((220, -80), (180, -230), (140, -370), (95, -490))):
        setc(ctx, col if i % 2 == 0 else col2)
        ctx.move_to(-w, y0); ctx.line_to(0, y0 - 230); ctx.line_to(w, y0); ctx.close_path(); ctx.fill()
    if deco:
        for i, (bx, by, c) in enumerate(((-110, -130, RED), (90, -170, YELLOW), (-60, -300, hexc('#7FC4F0')), (70, -330, RED), (-20, -450, YELLOW), (120, -100, hexc('#7FC4F0')))):
            setc(ctx, c); circle(ctx, bx, by, 20 + 3*math.sin(t*5 + i)); ctx.fill()
        setc(ctx, YELLOW); star5(ctx, 0, -735, 50)
    ctx.restore()

def star5(ctx, x, y, r):
    ctx.new_path()
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.45
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def scroll(ctx, x, y, w, h, k, title='УКАЗ', lines=None):
    hh = h*k
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, x - w/2 + 10, y + 14, w, hh, 12); ctx.fill()
    setc(ctx, hexc('#EFE2C0')); rrect(ctx, x - w/2, y, w, hh, 12); ctx.fill()
    setc(ctx, hexc('#C9B48A')); rrect(ctx, x - w/2 - 20, y - 26, w + 40, 52, 26); ctx.fill(); rrect(ctx, x - w/2 - 20, y + hh - 26, w + 40, 52, 26); ctx.fill()
    if k > 0.4:
        ctx.save(); ctx.rectangle(x - w/2, y + 26, w, hh - 52); ctx.clip()
        ctext(ctx, x, y + 120, title, 84, hexc('#6B2A1E'))
        setc(ctx, hexc('#9C8A66'))
        for i in range(5): rrect(ctx, x - w/2 + 60, y + 170 + i*56, w - 120 - (i % 3)*60, 16, 8); ctx.fill()
        setc(ctx, RED); circle(ctx, x + w/2 - 110, y + h - 110, 46); ctx.fill()
        ctx.restore()

def cannon(ctx, x, y, s, flip=1, recoil=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    ctx.save(); ctx.translate(-recoil*40, 0); ctx.rotate(-0.45)
    setc(ctx, hexc('#3A3A40')); rrect(ctx, -60, -60, 330, 110, 50); ctx.fill()
    setc(ctx, hexc('#55555E')); rrect(ctx, 230, -70, 60, 130, 20); ctx.fill(); rrect(ctx, 40, -66, 30, 122, 10); ctx.fill()
    ctx.restore()
    setc(ctx, hexc('#6E4428')); ctx.move_to(-150, 40); ctx.line_to(120, 40); ctx.line_to(60, -40); ctx.line_to(-110, -20); ctx.close_path(); ctx.fill()
    wheel(ctx, 0, 60, 80, recoil)
    ctx.restore()

def wheel(ctx, x, y, r, ang):
    setc(ctx, hexc('#4A2E20')); ctx.set_line_width(16); circle(ctx, x, y, r); ctx.stroke()
    ctx.set_line_width(10)
    for i in range(6):
        a = ang + i*math.pi/3; ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r, y + math.sin(a)*r); ctx.stroke()
    circle(ctx, x, y, 18); ctx.fill()

def smoke(ctx, x, y, k, s=1.0):
    if k <= 0 or k >= 1: return
    setc(ctx, (0.92, 0.9, 0.86, 0.8*(1 - k)))
    for i, (dx, dy, r) in enumerate(((0, 0, 90), (80, -40, 70), (-70, -30, 70), (30, -110, 60))):
        circle(ctx, x + dx*s*(0.5 + k), y + dy*s*(0.5 + k), r*s*(0.6 + k)); ctx.fill()

def flash(ctx, x, y, k, s=1.0):
    if k <= 0 or k >= 1: return
    setc(ctx, (1, 0.85, 0.3, 1 - k)); star5(ctx, x, y, 120*s*(0.5 + k))
    setc(ctx, (1, 1, 0.9, 1 - k)); circle(ctx, x, y, 50*s*(0.5 + k)); ctx.fill()

def rocket(ctx, x, y, s, rot=0.0, flame=True, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if flame:
        setc(ctx, (1, 0.6, 0.15, 0.9)); ctx.move_to(-22, 60); ctx.line_to(0, 150 + 30*abs(math.sin(t*30))); ctx.line_to(22, 60); ctx.close_path(); ctx.fill()
        setc(ctx, (1, 0.95, 0.5, 1)); ctx.move_to(-12, 60); ctx.line_to(0, 110 + 15*abs(math.sin(t*37))); ctx.line_to(12, 60); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A5A36')); ctx.rectangle(-4, 60, 8, 220); ctx.fill()   # stick
    setc(ctx, RED); rrect(ctx, -28, -60, 56, 130, 12); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-28, -10, 56, 16); ctx.fill()
    setc(ctx, hexc('#E9E2CF')); ctx.move_to(-28, -58); ctx.line_to(0, -120); ctx.line_to(28, -58); ctx.close_path(); ctx.fill()
    ctx.restore()

def spark_trail(ctx, x0, y0, x1, y1, t):
    for i in range(12):
        u = i/12; px = lerp(x0, x1, u) + math.sin(t*20 + i)*8; py = lerp(y0, y1, u)
        setc(ctx, (1, 0.8 + 0.2*u, 0.4, 0.15 + 0.6*u)); circle(ctx, px, py, 4 + 6*u); ctx.fill()

def burst(ctx, x, y, k, r=260, col=(1, 0.8, 0.25), n=16, seed=0):
    if k <= 0 or k >= 1: return
    rr = r*(1 - (1 - k)**3); a_ = (1 - k)**0.6
    for i in range(n):
        a = i/n*2*math.pi + seed
        ex, ey = x + math.cos(a)*rr, y + math.sin(a)*rr + 60*k*k
        setc(ctx, col + (a_,)); circle(ctx, ex, ey, 12*(1 - k*0.5)); ctx.fill()
        setc(ctx, col + (a_*0.4,)); ctx.set_line_width(6)
        ctx.move_to(x + math.cos(a)*rr*0.55, y + math.sin(a)*rr*0.55 + 30*k*k); ctx.line_to(ex, ey); ctx.stroke()
    setc(ctx, (1, 1, 0.9, a_*0.8)); circle(ctx, x, y, 30*(1 - k)); ctx.fill()

def bonfire(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (1, 0.7, 0.3, 0.18)); circle(ctx, 0, -80, 220 + 10*math.sin(t*9)); ctx.fill()
    setc(ctx, hexc('#5A3420'))
    for r in (-0.4, 0.4, 0):
        ctx.save(); ctx.rotate(r); rrect(ctx, -110, -20, 220, 36, 16); ctx.fill(); ctx.restore()
    for i, (c, w, h) in enumerate(((hexc('#D9483B'), 90, 220), (hexc('#F08A2E'), 66, 170), (hexc('#F4BE3C'), 40, 110))):
        hh = h*(1 + 0.12*math.sin(t*11 + i*2))
        setc(ctx, c); ctx.move_to(-w, -10); ctx.curve_to(-w, -hh*0.5, -w*0.2, -hh*0.6, math.sin(t*7 + i)*15, -hh)
        ctx.curve_to(w*0.2, -hh*0.6, w, -hh*0.5, w, -10); ctx.close_path(); ctx.fill()
    ctx.restore()

def onion(ctx, x, y, r, col):
    setc(ctx, col); ctx.move_to(x, y - r*2.2)
    ctx.curve_to(x + r*0.3, y - r*1.4, x + r*1.3, y - r*1.0, x + r, y); ctx.line_to(x - r, y)
    ctx.curve_to(x - r*1.3, y - r*1.0, x - r*0.3, y - r*1.4, x, y - r*2.2); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(x - 3, y - r*2.2 - 50, 6, 50); ctx.fill(); ctx.rectangle(x - 18, y - r*2.2 - 38, 36, 6); ctx.fill()

def night_sky(ctx, top=hexc('#0F1B3A'), bot=hexc('#33456E')):
    g = cairo.LinearGradient(0, -400, 0, 1300); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    for i in range(40):
        setc(ctx, (1, 1, 0.9, 0.5 + 0.4*((i*7) % 3)/2)); circle(ctx, (i*263) % 1300 - 110, (i*151) % 900 - 100, 3 + i % 3); ctx.fill()

def red_square(ctx, night=True):
    if night: night_sky(ctx)
    # tower (Spasskaya-like) on the left, cathedral domes on the right
    wall = hexc('#8E2F2A') if night else hexc('#B03A2E')
    setc(ctx, wall); ctx.rectangle(-800, 980, 2700, 340); ctx.fill()
    for i in range(-14, 30):
        mx = i*70
        ctx.move_to(mx, 980); ctx.line_to(mx, 930); ctx.line_to(mx + 20, 950); ctx.line_to(mx + 40, 930); ctx.line_to(mx + 40, 980); ctx.close_path(); ctx.fill()
    setc(ctx, wall); ctx.rectangle(80, 560, 220, 760); ctx.fill(); ctx.rectangle(110, 400, 160, 170); ctx.fill()
    setc(ctx, hexc('#2F5A3A')); ctx.move_to(100, 410); ctx.line_to(190, 140); ctx.line_to(280, 410); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#E9E2CF')); circle(ctx, 190, 480, 48); ctx.fill()  # clock
    setc(ctx, INK); ctx.set_line_width(6); ctx.move_to(190, 480); ctx.line_to(190, 445); ctx.stroke(); ctx.move_to(190, 480); ctx.line_to(212, 480); ctx.stroke()
    setc(ctx, hexc('#2A1E16')); ctx.new_path(); ctx.move_to(150, 1320); ctx.line_to(150, 1170); ctx.arc(190, 1170, 40, math.pi, 2*math.pi); ctx.line_to(230, 1320); ctx.close_path(); ctx.fill()
    # cathedral with colourful domes
    setc(ctx, hexc('#C9805A') if night else hexc('#D98A5A')); ctx.rectangle(600, 760, 400, 560); ctx.fill()
    for (dx, r, c) in ((800, 80, GOLD), (660, 52, GREEN), (940, 52, hexc('#2F4A6B')), (730, 44, RED), (870, 44, YELLOW)):
        setc(ctx, hexc('#C9805A') if night else hexc('#D98A5A')); ctx.rectangle(dx - r*0.8, 640 + (80 - r), r*1.6, 140); ctx.fill()
        onion(ctx, dx, 650 + (80 - r), r, c)
    setc(ctx, hexc('#DDE4EE') if night else hexc('#EEF2F6')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()  # snowy square
    setc(ctx, hexc('#C7D0DC'))
    for i in range(-6, 18): ellipse(ctx, i*160 + (i % 3)*40, 1420 + (i % 4)*90, 90, 16); ctx.fill()

def wooden_street(ctx, t, decorated=0.0):
    setc(ctx, hexc('#A9BFD0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    for i, hx in enumerate((-260, 140, 540, 940)):
        setc(ctx, hexc('#7A5232') if i % 2 else hexc('#8A5E3A')); ctx.rectangle(hx, 760, 340, 560); ctx.fill()
        setc(ctx, hexc('#5E3F28'))
        for r in range(9): ctx.rectangle(hx, 790 + r*60, 340, 8); ctx.fill()
        setc(ctx, hexc('#4F6B45') if i % 2 else hexc('#8E2F2A')); ctx.move_to(hx - 30, 780); ctx.line_to(hx + 170, 560); ctx.line_to(hx + 370, 780); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F4F7FA')); ctx.move_to(hx - 30, 780); ctx.line_to(hx + 170, 560); ctx.line_to(hx + 370, 780); ctx.line_to(hx + 330, 780); ctx.line_to(hx + 170, 610); ctx.line_to(hx + 10, 780); ctx.close_path(); ctx.fill()  # snow on roof
        setc(ctx, hexc('#F2D27A')); rrect(ctx, hx + 110, 920, 120, 140, 10); ctx.fill()
        setc(ctx, hexc('#EFE2C0')); ctx.rectangle(hx + 96, 906, 148, 14); ctx.fill(); ctx.rectangle(hx + 96, 1060, 148, 14); ctx.fill()
    snowground(ctx, 1300)
