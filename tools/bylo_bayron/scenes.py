# ---------- «Медведь лорда Байрона» (Кембридж, Тринити-колледж, 1807) : characters, props, scenes ----------
BROWN = hexc('#7A4E2E'); BROWN2 = hexc('#5E3A22'); MUZ = hexc('#C99A6A'); BRICK = hexc('#B5654A'); BRICK2 = hexc('#9A5038')
STONE = hexc('#E3D6B8'); STONE2 = hexc('#CDBE9C'); LAWN = hexc('#7FA35E'); LAWN2 = hexc('#6E9150')
BYRON = dict(top=hexc('#2B3A55'), sleeve=hexc('#2B3A55'), pants=hexc('#E3D6B8'), shoes=hexc('#1A1A1A'), collar=hexc('#FAF7F0'),
             buttons=GOLD, hair=hexc('#2A1A12'), brow=hexc('#2A1A12'))
GOWN = dict(kind='robe', top=hexc('#22222A'), shoes=hexc('#151515'), trim=hexc('#22222A'), collar=hexc('#F1ECE0'))
GOWN2 = dict(GOWN, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
GOWN3 = dict(GOWN, skin=SKIN2, hair=hexc('#3A2A20'))
PROF = dict(kind='robe', top=hexc('#26262C'), shoes=hexc('#151515'), trim=hexc('#8E3B36'), collar=hexc('#F1ECE0'), hatc=hexc('#1A1A1F'),
            beardc=hexc('#B8B0A8'), hair=hexc('#B8B0A8'), brow=hexc('#8A8078'))
PROF2 = dict(PROF, trim=GOLD, beardc=hexc('#5A4A3A'), hair=hexc('#5A4A3A'), brow=hexc('#5A4A3A'))
PROF3 = dict(PROF, trim=hexc('#2F6B4F'), skin=SKIN2, hair=hexc('#8A8078'), brow=hexc('#6A6058'))

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def head_c(x, y, s): return x, y - 680*s

def hand_pos(x, y, s, ang, side, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130
    hy = -260 + (-260 + math.cos(a1)*140 + math.cos(a2)*130)
    return x + hx*s*flip, y + hy*s

def curls(ctx, x, y, s, col=hexc('#2A1A12')):
    hx, hy = head_c(x, y, s)
    setc(ctx, col)
    for (dx, dy, r) in ((-118, -40, 30), (118, -40, 30), (-100, -100, 34), (100, -100, 34), (-55, -140, 34), (0, -150, 34), (55, -140, 34), (-20, -112, 26), (30, -118, 26)):
        circle(ctx, hx + dx*s, hy + dy*s, r*s); ctx.fill()

def mortar(ctx, x, y, s, col=hexc('#1A1A1F'), tassel=YELLOW, tilt=0.0):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy - 110*s); ctx.rotate(tilt); ctx.scale(s, s)
    setc(ctx, col); rrect(ctx, -105, -10, 210, 60, 14); ctx.fill()
    ctx.move_to(-190, -20); ctx.line_to(0, -70); ctx.line_to(190, -20); ctx.line_to(0, 30); ctx.close_path(); ctx.fill()
    setc(ctx, tassel); circle(ctx, 0, -22, 10); ctx.fill()
    ctx.set_line_width(7); ctx.move_to(0, -22); ctx.line_to(150, -10); ctx.line_to(150, 70); ctx.stroke()
    rrect(ctx, 140, 60, 20, 40, 6); ctx.fill()
    ctx.restore()

def bear(ctx, x, y, s, pose=None):
    """front-view tame bear, feet at (x,y); channel style: round head, big white eyes"""
    p = dict(la=(25, 15), ra=(25, -15), look=(0, 0), mouth=0.0, smile=0.0, brow=0.0, sit=False, blink=False, step=0.0, collar=True, hat=None)
    if pose: p.update(pose)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if p['sit']:
        setc(ctx, BROWN); ellipse(ctx, 0, -210, 190, 200); ctx.fill()
        setc(ctx, MUZ); ellipse(ctx, 0, -190, 115, 140); ctx.fill()
        for side in (-1, 1):
            setc(ctx, BROWN2); ellipse(ctx, side*120, -30, 80, 50); ctx.fill()
            setc(ctx, MUZ); ellipse(ctx, side*125, -30, 40, 28); ctx.fill()
        sy = -330
    else:
        for i, side in enumerate((-1, 1)):
            lift = max(0, math.sin(p['step'] + i*math.pi))*30
            setc(ctx, BROWN2); rrect(ctx, side*75 - 50, -200 - lift, 100, 200, 44); ctx.fill()
            setc(ctx, BROWN2); ellipse(ctx, side*80, -16 - lift, 70, 30); ctx.fill()
        setc(ctx, BROWN); ellipse(ctx, 0, -330, 170, 210); ctx.fill()
        setc(ctx, MUZ); ellipse(ctx, 0, -300, 100, 140); ctx.fill()
        sy = -450
    # arms
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for side, ang in ((-1, p['la']), (1, p['ra'])):
        sx = side*130; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
        ex, ey = sx + math.sin(a1)*120, sy + math.cos(a1)*120
        hx, hy = ex + math.sin(a2)*110, ey + math.cos(a2)*110
        setc(ctx, BROWN); ctx.set_line_width(80); ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        setc(ctx, BROWN2); circle(ctx, hx, hy, 46); ctx.fill()
    hy = sy - 150
    # ears
    for side in (-1, 1):
        setc(ctx, BROWN); circle(ctx, side*100, hy - 95, 50); ctx.fill()
        setc(ctx, MUZ); circle(ctx, side*100, hy - 95, 25); ctx.fill()
    setc(ctx, BROWN); circle(ctx, 0, hy, 140); ctx.fill()
    if p['collar']:
        setc(ctx, RED); rrect(ctx, -100, hy + 112, 200, 34, 14); ctx.fill()
        setc(ctx, GOLD); circle(ctx, 0, hy + 150, 16); ctx.fill()
        setc(ctx, BROWN); circle(ctx, 0, hy + 150, 7); ctx.fill()
    # face
    lx, ly = p['look']
    for ex in (-50, 50):
        ey = hy - 30
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, ey, 30, 34 if not p['blink'] else 4); ctx.fill()
        if not p['blink']:
            setc(ctx, hexc('#141414')); circle(ctx, ex + lx*11, ey + ly*11, 8); ctx.fill()
    setc(ctx, BROWN2); ctx.set_line_width(12)
    for side in (-1, 1):
        ex = side*50; b = p['brow']
        ctx.move_to(ex - side*22, hy - 78 - b*10); ctx.line_to(ex + side*22, hy - 72 + b*4); ctx.stroke()
    setc(ctx, MUZ); ellipse(ctx, 0, hy + 50, 70, 52); ctx.fill()
    setc(ctx, hexc('#2A1A12')); ellipse(ctx, 0, hy + 25, 26, 17); ctx.fill()
    my = hy + 66
    setc(ctx, hexc('#5a1a1a'))
    if p['smile'] > 0:
        ctx.move_to(-30, my - 6); ctx.curve_to(-14, my + 22*p['smile'], 14, my + 22*p['smile'], 30, my - 6); ctx.close_path(); ctx.fill()
    else:
        m = p['mouth']; ellipse(ctx, 0, my, 14 + 6*m, 3 + 16*m); ctx.fill()
    ctx.restore()

def bear_head_c(x, y, s, sit=False): return x, y + ((-330 if sit else -450) - 150)*s
def bear_collar(x, y, s, sit=False):
    hx, hy = bear_head_c(x, y, s, sit); return hx, hy + 150*s

def chain(ctx, x0, y0, x1, y1, sag=60):
    setc(ctx, hexc('#8A8A90')); ctx.set_line_width(7); ctx.set_dash([16, 8])
    mx = (x0 + x1)/2; my = max(y0, y1) + sag
    ctx.move_to(x0, y0); ctx.curve_to(mx, my, mx, my, x1, y1); ctx.stroke(); ctx.set_dash([])

def dog(ctx, x, y, s, t, flip=1, col=hexc('#2A2420'), white=hexc('#F1ECE0')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    for i, lx in enumerate((-70, -40, 50, 80)):
        setc(ctx, col); rrect(ctx, lx - 14, -110, 28, 110, 10); ctx.fill()
    setc(ctx, col); ellipse(ctx, 0, -130, 120, 60); ctx.fill()
    setc(ctx, white); ellipse(ctx, 40, -110, 60, 36); ctx.fill()
    wag = math.sin(t*14)*0.4
    ctx.save(); ctx.translate(-110, -150); ctx.rotate(-0.8 + wag); setc(ctx, col); rrect(ctx, -10, -80, 20, 80, 10); ctx.fill(); ctx.restore()
    setc(ctx, col); circle(ctx, 120, -200, 58); ctx.fill()
    setc(ctx, white); ellipse(ctx, 160, -180, 38, 26); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 194, -188, 10); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 128, -214, 16, 18); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, 132, -212, 6); ctx.fill()
    setc(ctx, BROWN2); ctx.save(); ctx.translate(86, -230); ctx.rotate(0.3); ellipse(ctx, 0, 30, 22, 46); ctx.fill(); ctx.restore()
    setc(ctx, RED); ctx.rectangle(70, -170, 22, 40); ctx.fill()
    ctx.restore()

def no_dog_sign(ctx, x, y, s, t, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-14, 0, 28, 520); ctx.fill()
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -250 + 8, -300 + 12, 500, 340, 30); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -250, -300, 500, 340, 30); ctx.fill()
    dog(ctx, -50, -60, 0.9, t)
    setc(ctx, RED); ctx.set_line_width(26); circle(ctx, 0, -150, 130); ctx.stroke()
    ctx.move_to(-92, -242); ctx.line_to(92, -58); ctx.stroke()
    ctx.restore()

def parchment(ctx, x, y, w, h, col=hexc('#F2E3BE')):
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, x + 10, y + 14, w, h, 20); ctx.fill()
    setc(ctx, col); rrect(ctx, x, y, w, h, 20); ctx.fill()
    setc(ctx, hexc('#D9C08E')); rrect(ctx, x - 20, y - 30, w + 40, 60, 30); ctx.fill(); rrect(ctx, x - 20, y + h - 30, w + 40, 60, 30); ctx.fill()

def quill(ctx, x, y, s, rot=-0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#FAF7F0')); ctx.move_to(0, 0); ctx.curve_to(30, -60, 40, -160, 10, -240); ctx.curve_to(-20, -160, -20, -60, 0, 0); ctx.fill()
    setc(ctx, hexc('#8A8078')); ctx.set_line_width(4); ctx.move_to(0, 0); ctx.line_to(10, -230); ctx.stroke()
    ctx.restore()

def candle(ctx, x, y, s, t):
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(x - 14*s, y - 90*s, 28*s, 90*s); ctx.fill()
    f = 1 + 0.15*math.sin(t*14)
    setc(ctx, (1, 0.85, 0.4, 0.25)); circle(ctx, x, y - 112*s, 60*s); ctx.fill()
    setc(ctx, (1, 0.8, 0.3, 0.95)); ellipse(ctx, x, y - 112*s, 12*s, 24*s*f); ctx.fill()

def bubble(ctx, x, y, w, h, txt, size, t_in, t, tail=(-1, 1)):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 40); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -w/2, -h/2, w, h, 40); ctx.fill()
    tx, ty = tail
    ctx.move_to(tx*w*0.15 - 30, h/2 - 2); ctx.line_to(tx*w*0.3, h/2 + 70*ty); ctx.line_to(tx*w*0.15 + 30, h/2 - 2); ctx.close_path(); ctx.fill()
    lines = txt.split('\n')
    for i, ln in enumerate(lines):
        ctext(ctx, 0, (i - (len(lines) - 1)/2)*size*1.15 + size*0.36, ln, size, INK)
    ctx.restore()

def sun(ctx, x, y, r, col=hexc('#FFE08A')):
    setc(ctx, col[:3] + (0.35,)); circle(ctx, x, y, r*1.4); ctx.fill()
    setc(ctx, col); circle(ctx, x, y, r); ctx.fill()

def cloud(ctx, x, y, s, a=0.9):
    setc(ctx, (1, 1, 1, a))
    for (dx, dy, r) in ((0, 0, 60), (60, -20, 70), (130, 0, 55), (60, 20, 60)):
        circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()

def battlements(ctx, x, y, w, n, col):
    setc(ctx, col); bw = w/(2*n - 1)
    for i in range(n): ctx.rectangle(x + i*2*bw, y - bw*0.8, bw, bw*0.8); ctx.fill()

def great_gate(ctx, x, base, s):
    """Trinity Great Gate: Tudor brick gatehouse, four corner turrets, big arch"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, BRICK); ctx.rectangle(-260, -760, 520, 760); ctx.fill()
    battlements(ctx, -260, -760, 520, 7, BRICK)
    for tx in (-330, 230):
        setc(ctx, BRICK2); ctx.rectangle(tx, -900, 100, 900); ctx.fill()
        battlements(ctx, tx, -900, 100, 3, BRICK2)
        setc(ctx, STONE2)
        for yy in (-640, -360): ctx.rectangle(tx, yy, 100, 16); ctx.fill()
        setc(ctx, hexc('#4A3A30')); rrect(ctx, tx + 34, -820, 32, 70, 14); ctx.fill(); rrect(ctx, tx + 34, -560, 32, 70, 14); ctx.fill()
    setc(ctx, STONE); ctx.rectangle(-260, -420, 520, 22); ctx.fill()
    setc(ctx, STONE); ctx.new_path(); ctx.move_to(-150, 0); ctx.line_to(-150, -240); ctx.arc(0, -240, 150, math.pi, 2*math.pi); ctx.line_to(150, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A3020')); ctx.new_path(); ctx.move_to(-120, 0); ctx.line_to(-120, -240); ctx.arc(0, -240, 120, math.pi, 2*math.pi); ctx.line_to(120, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5E3E28'))
    for i in range(-2, 3): ctx.rectangle(i*48 - 4, -350, 8, 350); ctx.fill()
    # oriel window + statue niche
    setc(ctx, STONE); rrect(ctx, -170, -700, 340, 220, 10); ctx.fill()
    setc(ctx, hexc('#6E9AB0'))
    for i in range(4): rrect(ctx, -150 + i*80, -680, 60, 180, 8); ctx.fill()
    setc(ctx, STONE); ctx.new_path(); ctx.move_to(-45, -430); ctx.line_to(-45, -470); ctx.arc(0, -470, 45, math.pi, 2*math.pi); ctx.line_to(45, -430); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E8070')); circle(ctx, 0, -490, 16); ctx.fill(); rrect(ctx, -18, -476, 36, 46, 8); ctx.fill()
    ctx.restore()

def college_row(ctx, base, h=520, col=STONE, win=hexc('#6E9AB0')):
    setc(ctx, col); ctx.rectangle(-800, base - h, 2700, h); ctx.fill()
    battlements(ctx, -800, base - h, 2700, 60, col)
    setc(ctx, win)
    for i in range(-6, 16):
        wx = i*160
        ctx.new_path(); ctx.move_to(wx, base - h*0.25); ctx.line_to(wx, base - h*0.62); ctx.arc(wx + 40, base - h*0.62, 40, math.pi, 2*math.pi); ctx.line_to(wx + 80, base - h*0.25); ctx.close_path(); ctx.fill()

def fountain(ctx, x, base, s, t):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, STONE2); rrect(ctx, -260, -90, 520, 90, 16); ctx.fill()
    setc(ctx, hexc('#7FC4D8')); ellipse(ctx, 0, -90, 240, 26); ctx.fill()
    setc(ctx, STONE)
    for cx in (-160, -55, 55, 160): ctx.rectangle(cx - 18, -470, 36, 380); ctx.fill()
    ctx.rectangle(-210, -500, 420, 40); ctx.fill()
    ctx.new_path(); ctx.arc(0, -500, 170, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, -690, 18); ctx.fill(); ctx.rectangle(-5, -690, 10, 30); ctx.fill()
    setc(ctx, (0.6, 0.85, 0.95, 0.8))
    for i in range(5):
        k = (t*1.5 + i*0.2) % 1
        circle(ctx, -40 + i*20, -200 + 100*k, 8); ctx.fill()
    ctx.restore()

def court_bg(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0'), fount=True):
    sky(ctx, top, bot)
    cloud(ctx, 120, 300, 1.0); cloud(ctx, 760, 220, 0.8)
    college_row(ctx, 1150)
    setc(ctx, LAWN); ctx.rectangle(-800, 1150, 2700, 1300); ctx.fill()
    setc(ctx, LAWN2)
    for i in range(-6, 16): ctx.rectangle(i*160, 1150, 80, 1300); ctx.fill()
    setc(ctx, hexc('#D9C9A0')); ctx.move_to(380, 1150); ctx.line_to(700, 1150); ctx.line_to(1100, 2400); ctx.line_to(-20, 2400); ctx.close_path(); ctx.fill()
    if fount: fountain(ctx, 820, 1180, 0.55, t)

def room_bg(ctx, night=False):
    setc(ctx, hexc('#6E4A30') if not night else hexc('#4A3226')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3F28') if not night else hexc('#3E2A20'))
    for i in range(-6, 16): ctx.rectangle(i*180, 800, 14, 600); ctx.fill()
    ctx.rectangle(-800, 780, 2700, 30); ctx.fill()
    # window
    setc(ctx, STONE2); rrect(ctx, 650, 230, 330, 470, 20); ctx.fill()
    setc(ctx, hexc('#9CC8DE') if not night else hexc('#22304A')); rrect(ctx, 675, 255, 280, 420, 14); ctx.fill()
    if night:
        setc(ctx, hexc('#F4E3B8')); circle(ctx, 880, 340, 34); ctx.fill()
        setc(ctx, hexc('#22304A')); circle(ctx, 866, 330, 30); ctx.fill()
    setc(ctx, STONE2); ctx.rectangle(808, 255, 14, 420); ctx.fill(); ctx.rectangle(675, 455, 280, 14); ctx.fill()
    # bookshelf
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(60, 220, 440, 520); ctx.fill()
    cols = [RED, GREEN, YELLOW, hexc('#2F4A6B'), hexc('#C7A86A'), hexc('#8E3B36')]
    for r in range(3):
        y0 = 250 + r*165
        setc(ctx, hexc('#3A2418')); ctx.rectangle(60, y0 + 140, 440, 18); ctx.fill()
        for i in range(9):
            setc(ctx, cols[(i + r*2) % 6]); ctx.rectangle(80 + i*46, y0 + 20 + (i % 3)*10, 36, 120 - (i % 3)*10); ctx.fill()
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#7A5636'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()

def hall_bg(ctx):
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for i in range(-6, 16): ctx.rectangle(i*160, -400, 22, 1800); ctx.fill()
    ctx.rectangle(-800, 160, 2700, 40); ctx.fill()
    for i, (px, c) in enumerate(((140, hexc('#8E3B36')), (540, hexc('#2F4A6B')), (940, hexc('#2F6B4F')))):  # portraits
        setc(ctx, GOLD); ctx.rectangle(px - 120, 260, 240, 320); ctx.fill()
        setc(ctx, c); ctx.rectangle(px - 100, 280, 200, 280); ctx.fill()
        setc(ctx, SKIN); circle(ctx, px, 380, 50); ctx.fill()
        setc(ctx, hexc('#22222A')); ctx.move_to(px - 90, 560); ctx.curve_to(px - 80, 450, px + 80, 450, px + 90, 560); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#E8E2D8')); ctx.rectangle(px - 50, 320, 100, 30); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()

def byron(ctx, x, y, s, **kw):
    d = dict(look=(0, 0)); d.update(kw)
    person(ctx, x, y, s, BYRON, d); curls(ctx, x, y, s)

def student(ctx, x, y, s, o, **kw):
    person(ctx, x, y, s, o, kw); mortar(ctx, x, y, s)

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-5.1: Byron walks a bear across the court, a student gasps
    cam(ctx, lerp(1.02, 1.12, smooth(t/5.1)), 540, 980, t, 1 + 6*bump(t, 3.45, 0.5))
    court_bg(ctx, t, fount=False)
    f = smooth(t/4.0)
    bx = lerp(200, 380, f); brx = lerp(560, 740, f)
    ra = (35, 10)
    byron(ctx, bx, 1500, 0.5, look=(1, 0), smile=0.5, ra=ra, la=(15, 10), run=t*6)
    bear(ctx, brx, 1520, 0.5, dict(look=(-0.6, 0), step=t*6, smile=0.3))
    hx, hy = hand_pos(bx, 1500, 0.5, ra, 1); cx, cy = bear_collar(brx, 1520, 0.5)
    chain(ctx, hx, hy, cx, cy, 40)
    student(ctx, 880, 1380, 0.36, GOWN2, look=(-1, 0), mouth=0.8 if t > 2.7 else 0.1, brow=0.9 if t > 2.7 else 0, sweat=t > 2.7,
            la=(150, 20) if t > 2.7 else (20, 10), ra=(150, 20) if t > 2.7 else (20, -10))
    if t > 2.7: big_card(ctx, 540, 620, 'МЕДВЕДЬ?!', 2.7, t, bg=YELLOW, fg=INK, size=84, rot=-0.04)
    if t > 3.45: big_card(ctx, 880, 400, '?', 3.45, t, bg=RED, fg=WHITE, size=90, rot=0.08)

def s2(ctx, t):  # Cambridge, Trinity Great Gate 5.1-8.95
    cam(ctx, lerp(1.0, 1.1, smooth((t - 5.1)/3.85)), 540, 960, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0'))
    cloud(ctx, 80, 260, 1.0); cloud(ctx, 780, 330, 0.8)
    setc(ctx, STONE2); ctx.rectangle(-800, 760, 2700, 440); ctx.fill()
    great_gate(ctx, 540, 1200, 0.95)
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1200, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#A68A64'))
    for r in range(10):
        for i in range(-8, 22): rrect(ctx, i*110 + (r % 2)*55, 1220 + r*70, 90, 50, 18); ctx.fill()
    for i, (o, x0, v) in enumerate(((GOWN, -100, 1), (GOWN3, 1180, -1), (GOWN2, 300, 1))):
        px = x0 + v*(t - 5.1)*110
        student(ctx, px, 1460 + i*30, 0.36, o, look=(v, 0), run=t*7 + i, flip=1)
    if t > 5.22: tag_card(ctx, 70, 240, 640, 'КЕМБРИДЖ', '1807 ГОД', GREEN, 5.22, t, col2=hexc('#2F6B4F'), icon='!')
    if t > 7.7: big_card(ctx, 540, 520, 'ТРИНИТИ-КОЛЛЕДЖ', 7.7, t, bg=RED, fg=WHITE, size=64, rot=-0.03)

def s3(ctx, t):  # Byron learns: no dogs 8.95-12.6
    cam(ctx, lerp(1.0, 1.08, smooth((t - 8.95)/3.65)), 540, 1000, t, 1 + 5*bump(t, 11.77, 0.4))
    court_bg(ctx, t)
    k = back_out((t - 10.68)/0.35) if t > 10.68 else 0
    no_dog_sign(ctx, 760, 900, 0.75, t, k)
    sad = t > 11.77
    ra = (30, 15)
    byron(ctx, 330, 1520, 0.55, look=(1, -0.3) if t > 10.7 else (0, 0), brow=-0.6 if sad else 0.3, mouth=0.4 if sad else 0.05,
          smile=0 if t > 10.7 else 0.5, ra=ra, la=(20, 10))
    hx, hy = hand_pos(330, 1520, 0.55, ra, 1)
    dog(ctx, 620, 1520, 0.65, t)
    chain(ctx, hx, hy, 620 + 80*0.65, 1520 - 160*0.65, 30)
    if t > 9.63: tag_card(ctx, 70, 240, 640, 'ЛОРД БАЙРОН', '19 ЛЕТ, СТУДЕНТ', hexc('#2B3A55'), 9.63, t, col2=hexc('#8E3B36'), icon='Б')
    if sad: big_card(ctx, 600, 1260, 'ЗАПРЕЩЕНО!', 11.77, t, bg=RED, fg=WHITE, size=70, rot=-0.06)

def s4(ctx, t):  # sad, then rereads the rules 12.6-15.45
    reading = t > 13.78
    cam(ctx, lerp(1.0, 1.1, smooth((t - 12.6)/2.85)), 540, 1000, t, 0.5)
    room_bg(ctx)
    candle(ctx, 960, 1290, 1.0, t)
    la = (15, 10); ra = (120, 30) if reading else (15, -10)
    byron(ctx, 400, 1640, 0.62, look=(0, 0.7) if not reading else (1, -0.4), brow=-0.7 if not reading else 0.6,
          mouth=0.0, lid=0.4 if not reading else 0, la=la, ra=ra)
    if not reading:
        setc(ctx, hexc('#7FC4F0')); hx, hy = head_c(400, 1640, 0.62)
        ellipse(ctx, hx - 50, hy + 50 + ((t*1.5) % 1)*40, 9, 14); ctx.fill()
    else:
        k = back_out((t - 13.78)/0.3)
        ctx.save(); ctx.translate(740, 1070); ctx.rotate(0.06); ctx.scale(k, k)
        parchment(ctx, -170, -120, 340, 240)
        ctext(ctx, 0, -40, 'ПРАВИЛА', 46, INK)
        setc(ctx, hexc('#8A7A5A'))
        for i in range(3): ctx.rectangle(-120, 0 + i*34, 240, 10); ctx.fill()
        ctx.restore()

def s5(ctx, t):  # the rules: dogs yes, bears - not a word 15.45-18.85
    cam(ctx, lerp(1.0, 1.06, smooth((t - 15.45)/3.4)), 540, 960, t, 1 + 8*bump(t, 18.07, 0.4))
    setc(ctx, hexc('#6E4A30')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    parchment(ctx, 110, 300, 860, 1060)
    ctext(ctx, 540, 430, 'ПРАВИЛА КОЛЛЕДЖА', 54, hexc('#5A3420'))
    setc(ctx, hexc('#B8A27A')); ctx.rectangle(200, 470, 680, 8); ctx.fill()
    if t > 15.7:
        k = back_out((t - 15.7)/0.3)
        ctx.save(); ctx.translate(540, 680); ctx.scale(k, k)
        dog(ctx, -230, 60, 0.55, t)
        font_face(ctx, 60); setc(ctx, INK); ctx.move_to(-60, 20); ctx.show_text('СОБАКИ')
        ctx.restore()
    if t > 16.32:
        k = back_out((t - 16.32)/0.3)
        ctx.save(); ctx.translate(540, 820); ctx.scale(k, k)
        ctext(ctx, 0, 20, 'НЕЛЬЗЯ!', 64, RED)
        ctx.restore()
    if t > 17.06:
        k = back_out((t - 17.06)/0.3)
        ctx.save(); ctx.translate(540, 1050); ctx.scale(k, k)
        bear(ctx, -250, 120, 0.22, dict(look=(1, -0.5), smile=0.4))
        font_face(ctx, 60); setc(ctx, INK); ctx.move_to(-110, 20); ctx.show_text('МЕДВЕДИ')
        ctx.restore()
    if t > 18.07: big_card(ctx, 540, 1250, 'НИ СЛОВА!', 18.07, t, bg=YELLOW, fg=INK, size=78, rot=-0.05)

def s6(ctx, t):  # the bear moves into the college 18.85-22.2
    cam(ctx, lerp(1.0, 1.1, smooth((t - 18.85)/3.35)), 540, 1000, t, 1 + 6*bump(t, 21.11, 0.4))
    court_bg(ctx, t)
    f = smooth((t - 19.6)/1.6)
    bx = lerp(-250, 260, f); brx = lerp(-60, 560, f)
    ra = (35, 10)
    shocked = t > 21.11
    for i, (px, py, o) in enumerate(((820, 1380, GOWN), (980, 1420, GOWN3), (700, 1330, GOWN2))):
        student(ctx, px, py, 0.32, o, look=(-1, 0), mouth=0.8 if shocked else 0.1, brow=0.9 if shocked else 0.2, sweat=shocked,
                la=(150, 20) if shocked and i != 1 else (20, 10), ra=(150, 20) if shocked else (20, -10))
    byron(ctx, bx, 1560, 0.52, look=(1, 0), smile=0.6, ra=ra, la=(15, 10), run=t*6 if f < 1 else 0)
    bear(ctx, brx, 1580, 0.55, dict(look=(-0.3, 0), step=t*6 if f < 1 else 0, smile=0.5,
                                   la=(150, 30) if shocked else (25, 15)))
    hx, hy = hand_pos(bx, 1560, 0.52, ra, 1); cx, cy = bear_collar(brx, 1580, 0.55)
    chain(ctx, hx, hy, cx, cy, 40)
    if t > 19.1: big_card(ctx, 540, 400, 'КТО ПОСЕЛИЛСЯ?', 19.1, t, bg=hexc('#FAF7F0'), fg=INK, size=60, rot=0.03)
    if shocked: big_card(ctx, 540, 620, 'РУЧНОЙ МЕДВЕДЬ!', 21.11, t, bg=YELLOW, fg=INK, size=72, rot=-0.04)

def s7(ctx, t):  # Byron writes to a friend 22.2-27.1
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.2)/4.9)), 540, 1000, t, 0.5)
    room_bg(ctx, night=True)
    w = math.sin(t*9)*8
    rp = (55 + w, 45)
    byron(ctx, 330, 1640, 0.56, look=(0.6, 0.8), smile=0.4, ra=rp, la=(25, 20))
    # low writing desk in front of Byron (covers legs only)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(150, 1430, 470, 34); ctx.fill(); ctx.rectangle(180, 1464, 410, 260); ctx.fill()
    setc(ctx, hexc('#F2E3BE')); ctx.save(); ctx.translate(380, 1418); ctx.rotate(-0.04); ctx.rectangle(0, 0, 200, 16); ctx.fill(); ctx.restore()
    hx, hy = hand_pos(330, 1640, 0.56, rp, 1)
    quill(ctx, hx + 6, hy + 4, 0.4, rot=0.5)
    candle(ctx, 210, 1430, 0.9, t)
    bear(ctx, 800, 1660, 0.55, dict(sit=True, look=(-0.7, -0.2), smile=0.6, blink=(t % 3) < 0.12))
    if t > 22.3: tag_card(ctx, 70, 200, 680, 'ПИСЬМО ПОДРУГЕ', '26 ОКТЯБРЯ 1807', hexc('#2B3A55'), 22.3, t, col2=hexc('#8E3B36'), icon='@')
    if t > 23.69:
        k = back_out((t - 23.69)/0.3)
        ctx.save(); ctx.translate(540, 650); ctx.scale(k, k); ctx.rotate(-0.02)
        setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -400 + 8, -170 + 12, 800, 340, 24); ctx.fill()
        setc(ctx, hexc('#F7ECCF')); rrect(ctx, -400, -170, 800, 340, 24); ctx.fill()
        ctext(ctx, 0, -80, '«У МЕНЯ НОВЫЙ ДРУГ,', 42, INK)
        if t > 24.95: ctext(ctx, 0, 0, 'ЛУЧШИЙ В МИРЕ.', 42, INK)
        if t > 25.93: ctext(ctx, 0, 90, 'РУЧНОЙ МЕДВЕДЬ»', 52, RED)
        ctx.restore()

def s8(ctx, t):  # professors in horror 27.1-29.7
    cam(ctx, lerp(1.05, 1.15, smooth((t - 27.1)/2.6)), 540, 1000, t, 2 + 6*bump(t, 27.8, 0.4))
    hall_bg(ctx)
    for i, (px, o, beard) in enumerate(((200, PROF, 60), (520, PROF2, 0), (840, PROF3, 30))):
        ph = i*1.3
        person(ctx, px, 1640 + (i % 2)*30, 0.5, o, dict(look=(0.2*math.sin(t*6 + ph), -0.3), brow=1.0, mouth=0.75 + 0.15*math.sin(t*8 + ph),
                                                     sweat=True, beard=beard or None, stache=beard == 0,
                                                     la=(160, 30 + 10*math.sin(t*7 + ph)), ra=(160, 30 + 10*math.sin(t*7 + ph)), hat='doctor'))
    if t > 27.2: tag_card(ctx, 70, 220, 640, 'ПРОФЕССОРА', 'В УЖАСЕ', RED, 27.2, t, icon='!')
    if t > 28.41: big_card(ctx, 540, 640, 'ЧТО ДЕЛАТЬ СО ЗВЕРЕМ?', 28.41, t, bg=YELLOW, fg=INK, size=54, rot=0.03)

def s9(ctx, t):  # Byron: let him sit an exam 29.7-33.6
    cam(ctx, lerp(1.0, 1.08, smooth((t - 29.7)/3.9)), 540, 1000, t, 1 + 5*bump(t, 32.25, 0.4))
    hall_bg(ctx)
    pointing = t > 31.0
    byron(ctx, 250, 1640, 0.55, look=(0.8, 0), smile=0.5 if not 29.77 <= t < 33.57 else 0, mouth=mtalk(t, 29.77, 33.57), brow=0.4,
          ra=(95, 0) if pointing else (20, -10), la=(20, 10))
    # bear at an exam desk with a square cap and a quill
    bear(ctx, 770, 1500, 0.5, dict(sit=True, look=(0, 0.6), brow=0.6, mouth=0.1, ra=(150, 30), la=(60, 40)))
    hx, hy = bear_head_c(770, 1500, 0.5, sit=True)
    ctx.save(); ctx.translate(hx, hy - 60); ctx.scale(0.5, 0.5)
    setc(ctx, hexc('#1A1A1F')); rrect(ctx, -110, -60, 220, 70, 14); ctx.fill()
    ctx.move_to(-200, -70); ctx.line_to(0, -125); ctx.line_to(200, -70); ctx.line_to(0, -15); ctx.close_path(); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 0, -70, 12); ctx.fill(); ctx.set_line_width(8); ctx.move_to(0, -70); ctx.line_to(160, -60); ctx.line_to(160, 30); ctx.stroke()
    ctx.restore()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(540, 1420, 470, 40); ctx.fill(); ctx.rectangle(570, 1460, 30, 220); ctx.fill(); ctx.rectangle(950, 1460, 30, 220); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); ctx.save(); ctx.translate(700, 1405); ctx.rotate(-0.05); ctx.rectangle(0, 0, 170, 22); ctx.fill(); ctx.restore()
    quill(ctx, 880, 1410, 0.35, rot=0.4)
    bubble(ctx, 470, 470, 640, 200, 'ПУСТЬ СДАЁТ\nЭКЗАМЕН!', 62, 31.07, t, tail=(-1, 1))
    if t > 32.25: big_card(ctx, 540, 760, 'НА НАУЧНОГО СОТРУДНИКА!', 32.25, t, bg=YELLOW, fg=INK, size=48, rot=-0.03)

def s10(ctx, t):  # ending 33.6-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 33.6)/2.7)), 540, 960, t, 1)
    sky(ctx, hexc('#E39A6A'), hexc('#F4D69A'))
    sun(ctx, 820, 700, 110, col=hexc('#FFD27A'))
    setc(ctx, hexc('#D9BE96')); ctx.rectangle(-800, 760, 2700, 440); ctx.fill()
    great_gate(ctx, 540, 1200, 0.95)
    setc(ctx, hexc('#A88A62')); ctx.rectangle(-800, 1200, 2700, 1200); ctx.fill()
    ra = (35, 10)
    byron(ctx, 330, 1560, 0.5, look=(1, 0), smile=0.6, ra=ra, la=(150, 30))
    bear(ctx, 700, 1580, 0.52, dict(look=(-0.6, 0), smile=0.6, la=(150, 30)))
    hx, hy = hand_pos(330, 1560, 0.5, ra, 1); cx, cy = bear_collar(700, 1580, 0.52)
    chain(ctx, hx, hy, cx, cy, 40)
    big_card(ctx, 540, 380, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 33.69, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 5.1, s1), (5.1, 8.95, s2), (8.95, 12.6, s3), (12.6, 15.45, s4), (15.45, 18.85, s5), (18.85, 22.2, s6),
          (22.2, 27.1, s7), (27.1, 29.7, s8), (29.7, 33.6, s9), (33.6, DUR + 0.1, s10)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
