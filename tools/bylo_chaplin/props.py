exec(open('helpers.py').read())
# ---------- «Украденный Чаплин»: Швейцария, 1978 ----------
CHAP = dict(top=hexc('#5E6470'), pants=hexc('#4A505C'), shoes=hexc('#151515'), buttons=hexc('#2A2D33'), collar=hexc('#F1ECE0'), hair=hexc('#EDEAE4'), brow=hexc('#C9C4BC'))
OONA = dict(kind='dress', top=hexc('#2F4A6B'), skirt=hexc('#26405E'), lady=True, hair=hexc('#2A1E16'), brow=hexc('#2A1E16'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'))
POL = dict(top=hexc('#2B3A55'), pants=hexc('#222C40'), shoes=hexc('#111111'), buttons=hexc('#D9D2C0'), belt=hexc('#15151A'), collar=hexc('#1E2A40'))
POL2 = dict(POL, skin=SKIN2, hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
DET = dict(top=hexc('#8A6A48'), pants=hexc('#4A3A2E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), buttons=hexc('#5A3A26'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
MECH1 = dict(top=hexc('#3E6E9E'), pants=hexc('#3E6E9E'), shoes=hexc('#2A1E16'), belt=hexc('#2E5580'), buttons=hexc('#E9E2CF'), hair=hexc('#2A1E16'))
MECH2 = dict(top=hexc('#C9702E'), pants=hexc('#C9702E'), shoes=hexc('#2A1E16'), belt=hexc('#A85A22'), buttons=hexc('#E9E2CF'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), skin=SKIN2)
KEEP = dict(top=hexc('#4F7A4F'), pants=hexc('#5A4A3A'), shoes=hexc('#2A1E16'), hair=hexc('#8A8078'), brow=hexc('#6A6058'), belt=hexc('#3A2A1F'))
VIL = dict(top=hexc('#B2563E'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
CALLER = dict(top=hexc('#3A3D48'), pants=hexc('#2A2D33'), shoes=hexc('#151515'), collar=hexc('#8E3B36'), hair=hexc('#2A1E16'))
WOOD = hexc('#8A5A36'); WOOD2 = hexc('#6E4428'); STONE = hexc('#B9B4AA'); STONE2 = hexc('#9E998F'); DIRT = hexc('#6E4A2E'); DIRT2 = hexc('#57391F')
CONC = hexc('#BDBAB2'); CONC2 = hexc('#A7A39A')

def police_cap(ctx, x, y, s, col=hexc('#1E2A40')):
    hy = y - 680*s
    setc(ctx, col); rrect(ctx, x - 132*s, hy - 150*s, 264*s, 80*s, 26*s); ctx.fill()
    setc(ctx, hexc('#111111')); ellipse(ctx, x + 20*s, hy - 72*s, 150*s, 18*s); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x, hy - 112*s, 16*s); ctx.fill()

def cop(ctx, x, y, s, pose, outfit=POL, flip=1):
    d = dict(pose); d['flip'] = flip; d['stache'] = outfit is POL
    person(ctx, x, y, s, outfit, d); police_cap(ctx, x, y, s)

def chaplin(ctx, x, y, s, pose, flip=1):  # old Charlie Chaplin, 1970s: white hair, grey suit
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, CHAP, d)
    setc(ctx, hexc('#8E3B36')); hy = y - 260*s - 300*s  # tie
    ctx.move_to(x - 16*s, hy + 10*s); ctx.line_to(x + 16*s, hy + 10*s); ctx.line_to(x + 10*s, hy + 140*s); ctx.line_to(x, hy + 160*s); ctx.line_to(x - 10*s, hy + 140*s); ctx.close_path(); ctx.fill()

def oona(ctx, x, y, s, pose, flip=1):
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, OONA, d)
    setc(ctx, hexc('#FAF6EE'))
    for k in range(9):
        a = (k - 4)/4; circle(ctx, x + a*72*s*flip, y - 493*s + 45*(1 - a*a)*s, 11*s); ctx.fill()

def film_reel(ctx, x, y, r, ang=0.0, col=hexc('#2A2D33')):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    setc(ctx, col); circle(ctx, 0, 0, r); ctx.fill()
    setc(ctx, hexc('#C9CCD2')); circle(ctx, 0, 0, r*0.86); ctx.fill()
    setc(ctx, col)
    for k in range(6):
        a = k*math.pi/3; circle(ctx, math.cos(a)*r*0.5, math.sin(a)*r*0.5, r*0.2); ctx.fill()
    circle(ctx, 0, 0, r*0.1); ctx.fill()
    ctx.restore()

def film_strip(ctx, x, y, w, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    setc(ctx, hexc('#1E2026')); ctx.rectangle(-w/2, -55, w, 110); ctx.fill()
    setc(ctx, hexc('#F1ECE0'))
    n = int(w//40)
    for k in range(n): rrect(ctx, -w/2 + 10 + k*40, -46, 20, 14, 3); ctx.fill(); rrect(ctx, -w/2 + 10 + k*40, 32, 20, 14, 3); ctx.fill()
    setc(ctx, hexc('#7FA6C4'))
    for k in range(int(w//150)): ctx.rectangle(-w/2 + 20 + k*150, -26, 120, 52); ctx.fill()
    ctx.restore()

def tombstone(ctx, x, base, s, lines=('CHAPLIN', '1889–1977'), flowers=True):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); ellipse(ctx, 0, 0, 260, 30); ctx.fill()
    setc(ctx, STONE2); ctx.new_path(); ctx.move_to(-190, 0); ctx.line_to(-190, -420); ctx.arc(0, -420, 190, math.pi, 2*math.pi); ctx.line_to(190, 0); ctx.close_path(); ctx.fill()
    setc(ctx, STONE); ctx.new_path(); ctx.move_to(-165, 0); ctx.line_to(-165, -420); ctx.arc(0, -420, 165, math.pi, 2*math.pi); ctx.line_to(165, 0); ctx.close_path(); ctx.fill()
    setc(ctx, STONE2); ctx.rectangle(-12, -560, 24, 100); ctx.fill(); ctx.rectangle(-45, -530, 90, 22); ctx.fill()
    ctext(ctx, 0, -330, lines[0], 58, hexc('#4A4640'))
    if len(lines) > 1: ctext(ctx, 0, -250, lines[1], 44, hexc('#5A564F'))
    if flowers:
        for k, c in enumerate((RED, YELLOW, hexc('#F1ECE0'), RED, YELLOW)):
            fx = -120 + k*60; setc(ctx, GREEN); ctx.rectangle(fx - 4, -70, 8, 70); ctx.fill()
            setc(ctx, c); circle(ctx, fx, -80, 24); ctx.fill(); setc(ctx, hexc('#F4BE3C') if c != YELLOW else hexc('#C9702E')); circle(ctx, fx, -80, 9); ctx.fill()
    ctx.restore()

def ground(ctx, y0, col=hexc('#7FA05A'), col2=hexc('#6E9050')):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 3200); ctx.fill()
    setc(ctx, col2)
    for k in range(40): ellipse(ctx, (k*331) % 1900 - 400, y0 + 30 + (k*149) % 700, 50, 9); ctx.fill()

def pit(ctx, x, y, w, h, mound=True):
    if mound:
        setc(ctx, DIRT); ctx.move_to(x + w/2 + 20, y + 10); ctx.curve_to(x + w/2 + 80, y - 180, x + w/2 + 300, y - 170, x + w/2 + 380, y + 10); ctx.close_path(); ctx.fill()
        setc(ctx, DIRT2)
        for k in range(6): circle(ctx, x + w/2 + 90 + k*45, y - 30 - (k % 3)*30, 14); ctx.fill()
    setc(ctx, DIRT2); ellipse(ctx, x, y, w/2 + 20, h/2 + 12); ctx.fill()
    setc(ctx, hexc('#2A1A10')); ellipse(ctx, x, y + 6, w/2, h/2); ctx.fill()

def shovel(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, WOOD); rrect(ctx, -9, -300, 18, 300, 8); ctx.fill(); rrect(ctx, -40, -320, 80, 22, 10); ctx.fill()
    setc(ctx, hexc('#8A94A0')); ctx.move_to(-48, 0); ctx.line_to(48, 0); ctx.line_to(42, 110); ctx.curve_to(20, 150, -20, 150, -42, 110); ctx.close_path(); ctx.fill()
    ctx.restore()

def coffin(ctx, x, y, s, rot=0.0, buried=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#4A2A16')); ctx.move_to(-300, -60); ctx.line_to(-200, -110); ctx.line_to(300, -80); ctx.line_to(300, 80); ctx.line_to(-200, 110); ctx.line_to(-300, 60); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6E4428')); ctx.move_to(-280, -45); ctx.line_to(-195, -88); ctx.line_to(282, -62); ctx.line_to(282, 62); ctx.line_to(-195, 88); ctx.line_to(-280, 45); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD)
    for hx in (-120, 60, 220): rrect(ctx, hx - 30, -100, 60, 16, 8); ctx.fill(); rrect(ctx, hx - 30, 86, 60, 16, 8); ctx.fill()
    setc(ctx, hexc('#C9A66A')); ctx.rectangle(-40, -14, 160, 8); ctx.fill(); ctx.rectangle(36, -60, 8, 100); ctx.fill()
    ctx.restore()

def mountains(ctx, y0):
    for (mx, mw, mh, c) in ((-200, 700, 760, hexc('#8C9CB4')), (380, 820, 900, hexc('#7A8CA6')), (900, 700, 700, hexc('#8C9CB4'))):
        setc(ctx, c); ctx.move_to(mx - mw/2, y0); ctx.line_to(mx, y0 - mh); ctx.line_to(mx + mw/2, y0); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F4F6FA')); ctx.move_to(mx - mw*0.14, y0 - mh*0.72); ctx.line_to(mx, y0 - mh); ctx.line_to(mx + mw*0.14, y0 - mh*0.72)
        ctx.line_to(mx + mw*0.07, y0 - mh*0.76); ctx.line_to(mx, y0 - mh*0.7); ctx.line_to(mx - mw*0.07, y0 - mh*0.76); ctx.close_path(); ctx.fill()

def lake(ctx, y0, h, t):
    setc(ctx, hexc('#5E8FB4')); ctx.rectangle(-800, y0, 2700, h); ctx.fill()
    setc(ctx, (1, 1, 1, .35))
    for k in range(10):
        lx = (k*263 + t*30) % 1500 - 200; ctx.rectangle(lx, y0 + 20 + (k*37) % (h - 30), 90, 6); ctx.fill()

def chalet(ctx, x, base, w, h, col=hexc('#E9D9B0'), roof=hexc('#8E3B36')):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, roof); ctx.move_to(x - 40, base - h + 10); ctx.line_to(x + w/2, base - h - w*0.45); ctx.line_to(x + w + 40, base - h + 10); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD2); ctx.rectangle(x - 10, base - h*0.55, w + 20, 18); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for fx in (x + w*0.15, x + w*0.6): rrect(ctx, fx, base - h*0.42, w*0.25, h*0.22, 6); ctx.fill(); rrect(ctx, fx, base - h*0.9, w*0.25, h*0.2, 6); ctx.fill()

def swiss_flag(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(-8, 0, 16, 420); ctx.fill()
    w = math.sin(t*4)*8
    setc(ctx, hexc('#D52B1E')); ctx.move_to(8, 0); ctx.curve_to(80, w, 140, -w, 208, 0); ctx.line_to(208, 200); ctx.curve_to(140, 200 - w, 80, 200 + w, 8, 200); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(88, 40, 40, 120); ctx.fill(); ctx.rectangle(48, 80, 120, 40); ctx.fill()
    ctx.restore()

def xmas_tree(ctx, x, base, s, t):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, WOOD2); ctx.rectangle(-25, -80, 50, 80); ctx.fill()
    for k, (w, y) in enumerate(((260, -80), (210, -260), (160, -420))):
        setc(ctx, hexc('#2F6B4F')); ctx.move_to(-w, y); ctx.line_to(0, y - 260); ctx.line_to(w, y); ctx.close_path(); ctx.fill()
    for k in range(9):
        bx = ((k*97) % 300) - 150; by = -140 - k*55; on = (int(t*4) + k) % 3
        setc(ctx, (RED, YELLOW, hexc('#7FC4F0'))[on]); circle(ctx, bx*(1 - (k*55)/700), by, 18); ctx.fill()
    setc(ctx, YELLOW); star(ctx, 0, -690, 50); ctx.fill()
    ctx.restore()

def star(ctx, x, y, r):
    ctx.new_path()
    for k in range(10):
        a = -math.pi/2 + k*math.pi/5; rr = r if k % 2 == 0 else r*0.45
        (ctx.move_to if k == 0 else ctx.line_to)(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path()

def frame_portrait(ctx, x, y, s, t, ribbon=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -222, -282, 460, 580, 20); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, -230, -290, 460, 580, 20); ctx.fill()
    setc(ctx, hexc('#C9D3CF')); ctx.rectangle(-190, -250, 380, 500); ctx.fill()
    ctx.save(); ctx.rectangle(-190, -250, 380, 500); ctx.clip()
    chaplin(ctx, 0, 820, 1.0, dict(look=(0, 0), smile=.6, la=(15, 10), ra=(15, -10)))
    ctx.restore()
    if ribbon:
        setc(ctx, hexc('#1A1A1F')); ctx.move_to(130, -290); ctx.line_to(230, -290); ctx.line_to(230, -190); ctx.close_path(); ctx.fill()
        ctx.move_to(-130, -290); ctx.line_to(-230, -290); ctx.line_to(-230, -190); ctx.close_path(); ctx.fill()
    ctx.restore()

def candle(ctx, x, y, s, t):
    g = cairo.RadialGradient(x, y - 120*s, 5, x, y - 120*s, 240*s); g.add_color_stop_rgba(0, 1, .85, .4, .4); g.add_color_stop_rgba(1, 1, .85, .4, 0)
    ctx.set_source(g); circle(ctx, x, y - 120*s, 240*s); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, x - 22*s, y - 110*s, 44*s, 110*s, 6*s); ctx.fill()
    fl = 1 + .1*math.sin(t*13); setc(ctx, hexc('#F08A2E')); ellipse(ctx, x, y - 140*s, 14*s, 30*s*fl); ctx.fill()
    setc(ctx, hexc('#FFE08A')); ellipse(ctx, x, y - 134*s, 7*s, 16*s*fl); ctx.fill()

def phone(ctx, x, y, s, handset=True, ring=0.0, t=0.0):  # rotary desk phone, (x,y) = bottom centre
    ctx.save(); ctx.translate(x + ring*math.sin(t*60)*6, y); ctx.scale(s, s)
    setc(ctx, hexc('#C7372E')); ctx.move_to(-130, 0); ctx.line_to(-95, -120); ctx.line_to(95, -120); ctx.line_to(130, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); circle(ctx, 0, -55, 48); ctx.fill()
    setc(ctx, hexc('#C7372E'))
    for k in range(10):
        a = -math.pi*0.2 + k*math.pi*0.15; circle(ctx, math.cos(a)*32, -55 + math.sin(a)*32, 7); ctx.fill()
    if handset:
        setc(ctx, hexc('#A82E26')); rrect(ctx, -150, -175, 300, 44, 22); ctx.fill(); rrect(ctx, -160, -185, 70, 70, 24); ctx.fill(); rrect(ctx, 90, -185, 70, 70, 24); ctx.fill()
    ctx.restore()

def handset_at(ctx, x, y, s, rot=0.0):  # handset held at ear
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#A82E26')); rrect(ctx, -22, -150, 44, 300, 22); ctx.fill(); rrect(ctx, -36, -170, 72, 72, 24); ctx.fill(); rrect(ctx, -36, 98, 72, 72, 24); ctx.fill()
    ctx.restore()

def booth(ctx, x, base, s, glass=True, col=hexc('#E2B23C')):  # Swiss yellow phone booth
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); rrect(ctx, -170, -880, 340, 880, 14); ctx.fill()
    setc(ctx, hexc('#B98A1E')); ctx.rectangle(-170, -880, 340, 90); ctx.fill()
    ctext(ctx, 0, -815, 'TELEFON', 50, WHITE)
    if glass:
        setc(ctx, (0.75, 0.88, 0.95, 0.45)); ctx.rectangle(-140, -770, 280, 700); ctx.fill()
        setc(ctx, col); ctx.rectangle(-140, -430, 280, 14); ctx.fill()
    ctx.restore()

def booth_front(ctx, x, base, s, col=hexc('#E2B23C')):  # frame + tinted glass drawn over the person inside
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, (0.75, 0.88, 0.95, 0.28)); ctx.rectangle(-140, -770, 280, 700); ctx.fill()
    setc(ctx, col); ctx.set_line_width(26); ctx.rectangle(-153, -783, 306, 726); ctx.stroke(); ctx.rectangle(-140, -430, 280, 14); ctx.fill()
    setc(ctx, (1, 1, 1, .5)); ctx.move_to(-120, -700); ctx.line_to(-60, -760); ctx.line_to(-40, -760); ctx.line_to(-100, -700); ctx.close_path(); ctx.fill()
    ctx.restore()

def money_bag(ctx, x, y, s, col=hexc('#C9A66A')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-60, -150); ctx.curve_to(-200, -60, -190, 120, 0, 120); ctx.curve_to(190, 120, 200, -60, 60, -150); ctx.close_path(); ctx.fill()
    ellipse(ctx, 0, -175, 70, 40); ctx.fill()
    setc(ctx, hexc('#8E6A3A')); ctx.rectangle(-70, -158, 140, 18); ctx.fill()
    ctext(ctx, 0, 70, '$', 170, hexc('#2F6B4F'))
    ctx.restore()

def tape_recorder(ctx, x, y, s, t, spin=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#3A3D48')); rrect(ctx, -260, -200, 520, 320, 24); ctx.fill()
    setc(ctx, hexc('#2A2D33')); rrect(ctx, -230, 40, 460, 60, 12); ctx.fill()
    for k in range(5): setc(ctx, hexc('#C9CCD2')); rrect(ctx, -200 + k*86, 52, 60, 36, 8); ctx.fill()
    setc(ctx, hexc('#7A4A2A')); ctx.move_to(-130, -110); ctx.line_to(130, -110); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    for dx in (-130, 130):
        film_reel(ctx, x + dx*s, y - 110*s, 95*s, t*6 if spin else 0, col=hexc('#5A3A26'))
    setc(ctx, RED); circle(ctx, x + 220*s, y - 170*s, 14*s*(1 if int(t*3) % 2 else .6)); ctx.fill()

def headphones(ctx, x, y, s):
    hy = y - 680*s
    setc(ctx, hexc('#2A2D33')); ctx.set_line_width(26*s); ctx.new_path(); ctx.arc(x, hy - 10*s, 150*s, math.pi*1.05, math.pi*1.95); ctx.stroke()
    for d in (-1, 1): rrect(ctx, x + d*140*s - 32*s, hy - 30*s, 64*s, 110*s, 26*s); ctx.fill()

def wrench(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#A9B1BA')); rrect(ctx, -14, -40, 28, 220, 12); ctx.fill()
    ctx.set_line_width(30); ctx.new_path(); ctx.arc(0, -75, 34, math.pi*1.65, math.pi*3.35); ctx.stroke()
    ctx.restore()

def cuffs_link(ctx, x0, y0, x1, y1, s):
    setc(ctx, hexc('#C9CCD2')); ctx.set_line_width(10*s)
    for (cx, cy) in ((x0, y0), (x1, y1)): ctx.new_path(); ctx.arc(cx, cy, 30*s, 0, 2*math.pi); ctx.stroke()
    ctx.set_line_width(8*s); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()

def corn(ctx, x, base, h, t, ph=0.0):
    sw = math.sin(t*1.5 + ph)*10
    setc(ctx, hexc('#7A9A3E')); ctx.set_line_width(14); ctx.move_to(x, base); ctx.curve_to(x, base - h*0.5, x + sw, base - h*0.8, x + sw, base - h); ctx.stroke()
    setc(ctx, hexc('#8FB04A'))
    for k in range(3):
        yy = base - h*(0.3 + k*0.22); d = 1 if k % 2 else -1
        ctx.move_to(x, yy); ctx.curve_to(x + d*60, yy - 50, x + d*110, yy - 20, x + d*140, yy + 30); ctx.curve_to(x + d*90, yy - 10, x + d*50, yy - 10, x, yy + 16); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F2C94C')); ellipse(ctx, x + 22 + sw*0.6, base - h*0.62, 18, 48); ctx.fill()
    setc(ctx, hexc('#B9C77A')); ctx.move_to(x + 8 + sw*0.6, base - h*0.55); ctx.line_to(x + 40 + sw*0.6, base - h*0.7); ctx.line_to(x + 22 + sw*0.6, base - h*0.5); ctx.close_path(); ctx.fill()

def mixer(ctx, x, base, s, t):  # cement mixer
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#3A3D48')); ctx.rectangle(-160, -90, 320, 30); ctx.fill()
    for wx in (-110, 110): setc(ctx, hexc('#1E2026')); circle(ctx, wx, -40, 40); ctx.fill(); setc(ctx, hexc('#8A94A0')); circle(ctx, wx, -40, 14); ctx.fill()
    ctx.save(); ctx.translate(0, -230); ctx.rotate(-0.45)
    setc(ctx, hexc('#E2B23C')); ctx.move_to(-130, -110); ctx.line_to(80, -150); ctx.line_to(170, -60); ctx.line_to(170, 60); ctx.line_to(80, 150); ctx.line_to(-130, 110); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9971E'))
    for k in range(3):
        o = ((t*2 + k/3) % 1)*260 - 130; ctx.rectangle(o - 8, -110, 16, 220); ctx.fill()
    setc(ctx, hexc('#2A2D33')); ellipse(ctx, 170, 0, 20, 60); ctx.fill()
    ctx.restore()
    setc(ctx, hexc('#3A3D48')); ctx.rectangle(-20, -170, 40, 90); ctx.fill()
    ctx.restore()

def slab(ctx, x, base, w, h, wet=0.0):
    setc(ctx, CONC2); ctx.rectangle(x - w/2, base - h, w, h); ctx.fill()
    setc(ctx, CONC); ctx.move_to(x - w/2, base - h); ctx.line_to(x - w/2 + 40, base - h - 50); ctx.line_to(x + w/2 + 40, base - h - 50); ctx.line_to(x + w/2, base - h); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9A968D'))
    for k in range(10): circle(ctx, x - w/2 + 30 + (k*137) % (w - 60), base - h*0.3 - (k*53) % int(h*0.5), 5); ctx.fill()
    if wet > 0:
        setc(ctx, (0.55, 0.53, 0.5, 0.5*wet)); ctx.rectangle(x - w/2, base - h, w, 30); ctx.fill()

def pour(ctx, x0, y0, x1, y1, k):  # stream of concrete
    if k <= 0: return
    setc(ctx, hexc('#9E998F')); ctx.set_line_width(36); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.curve_to(x0 + 60, y0, x1, y0 + (y1 - y0)*0.3, x1, y0 + (y1 - y0)*k); ctx.stroke()

def sign_post(ctx, x, base, s, txt, rot=-0.05, arrow=1):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, WOOD2); ctx.rectangle(-12, -420, 24, 420); ctx.fill()
    ctx.rotate(rot); setc(ctx, hexc('#F1ECE0'))
    ctx.move_to(-150*arrow, -440); ctx.line_to(140*arrow, -440); ctx.line_to(200*arrow, -380); ctx.line_to(140*arrow, -320); ctx.line_to(-150*arrow, -320); ctx.close_path(); ctx.fill()
    ctext(ctx, 10*arrow, -358, txt, 64, RED)
    ctx.restore()

def on_phone(ctx, x, y, s, flip=1):  # handset held at the ear, with the hand over it
    hx, hy = hand(1, PHONE_ARM, x, y, s, flip)
    handset_at(ctx, hx, hy, s*0.75, rot=0.25*flip)
    setc(ctx, SKIN); circle(ctx, hx, hy, 30*s); ctx.fill()
PHONE_ARM = (90, 140)
