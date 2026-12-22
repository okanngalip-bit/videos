exec(open('helpers.py').read())
# ---------- «Царь-дантист»: Пётр I рвёт зубы придворным ----------
PET = dict(top=hexc('#2F5A3A'), pants=hexc('#2A2D33'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#F1ECE0'), hair=hexc('#2A1E16'), brow=hexc('#2A1E16'), cuff=RED)
RUY = dict(kind='robe', top=hexc('#26262C'), shoes=hexc('#151515'), trim=hexc('#3A3A44'), collar=hexc('#F1ECE0'), hair=hexc('#B8B0A4'), brow=hexc('#8A8078'))
SAIL = dict(top=hexc('#E9E2CF'), pants=hexc('#2F4A6B'), shoes=hexc('#2A1E16'), belt=RED, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
APR = dict(top=hexc('#2F4A6B'), pants=hexc('#C9B48A'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#F1ECE0'), hair=hexc('#E6E0D2'), brow=hexc('#8A8078'), cuff=RED)
MENSH = dict(kind='dress', top=hexc('#C74B5A'), skirt=hexc('#A83A4A'), apron=None, lady=True, hair=hexc('#5A3420'), brow=hexc('#4A2A18'), shoes=hexc('#2A1E16'))
CRT1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), buttons=GOLD, collar=hexc('#F1ECE0'), hair=hexc('#D9CFB8'), brow=hexc('#8A7A5A'))
CRT2 = dict(top=hexc('#6A4A8E'), pants=hexc('#2A2D33'), shoes=hexc('#151515'), buttons=hexc('#E9E2CF'), collar=hexc('#F1ECE0'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'), skin=SKIN2)
CRT3 = dict(top=hexc('#C98A3A'), pants=hexc('#4A3A2E'), shoes=hexc('#2A1E16'), buttons=hexc('#5A3420'), collar=hexc('#F1ECE0'), hair=hexc('#2A1E16'))
BOY1 = dict(kind='robe', top=hexc('#8E2F2A'), shoes=hexc('#3A2A1F'), trim=GOLD, beardc=hexc('#6A6058'), hair=hexc('#4A4038'), brow=hexc('#4A4038'))
BOY2 = dict(kind='robe', top=hexc('#3E5E7A'), shoes=hexc('#3A2A1F'), trim=hexc('#E6C46A'), beardc=hexc('#5A3A26'), hair=hexc('#5A3A26'), brow=hexc('#5A3A26'))
DAM1 = dict(kind='dress', top=hexc('#4F7A4F'), skirt=hexc('#3F6A40'), lady=True, hair=hexc('#E2C88A'), brow=hexc('#A88234'), shoes=hexc('#2A1E16'))
DAM2 = dict(kind='dress', top=hexc('#5C7FA8'), skirt=hexc('#4A6A92'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A1E16'), skin=SKIN2)
STEEL = hexc('#B8C0C8'); STEEL2 = hexc('#8A94A0'); TOOTH = hexc('#FBF8F0'); TOOTH2 = hexc('#E4DCC8')

def cuffs(ctx, x, y, s, pose, flip=1, col=RED):
    for side, key in ((-1, 'la'), (1, 'ra')):
        a1 = math.radians(pose[key][0])*side; a2 = a1 + math.radians(pose[key][1])*side
        ex, ey = side*108 + math.sin(a1)*140, -520 + math.cos(a1)*140
        hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
        px = lambda u: (x + (ex + (hx - ex)*u)*s*flip, y + (ey + (hy - ey)*u)*s)
        (x0, y0), (x1, y1) = px(0.55), px(0.72)
        setc(ctx, col); ctx.set_line_width(66*s); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)

def tricorne(ctx, x, y, s, col=hexc('#1C1A1E')):
    hy = y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 70*s, 122*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ctx.move_to(x - 195*s, hy - 50*s); ctx.curve_to(x - 90*s, hy - 112*s, x + 90*s, hy - 112*s, x + 195*s, hy - 50*s)
    ctx.line_to(x + 150*s, hy - 140*s); ctx.curve_to(x + 60*s, hy - 95*s, x - 60*s, hy - 95*s, x - 150*s, hy - 140*s); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.set_line_width(8*s); ctx.move_to(x - 185*s, hy - 55*s); ctx.curve_to(x - 90*s, hy - 114*s, x + 90*s, hy - 114*s, x + 185*s, hy - 55*s); ctx.stroke()

def peter(ctx, x, y, s, pose, hat=True, flip=1):
    d = dict(pose); d['flip'] = flip; d['stache'] = True
    person(ctx, x, y, s, PET, d); cuffs(ctx, x, y, s, d, flip)
    # hands again on top of cuffs
    for side, key in ((-1, 'la'), (1, 'ra')):
        hx, hy = hand(side, d[key], x, y, s, flip); setc(ctx, SKIN); circle(ctx, hx, hy, 30*s); ctx.fill()
    if hat: tricorne(ctx, x, y, s)

def wig(ctx, x, y, s, col):  # long curly allonge wig drawn behind the head
    hx, hy = x, y - 680*s; setc(ctx, col)
    for d in (-1, 1):
        for k in range(5):
            circle(ctx, hx + d*(118 + (k % 2)*16)*s, hy - 60*s + k*62*s, 50*s); ctx.fill()
    for k in range(7):
        a = math.pi*(1.1 + k*0.13); circle(ctx, hx + math.cos(a)*112*s, hy - 30*s + math.sin(a)*108*s, 50*s); ctx.fill()

def courtier(ctx, x, y, s, outfit, pose, flip=1, wigc=None):
    wc = wigc or outfit.get('hair', hexc('#D9CFB8'))
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, outfit, d)
    hx, hy = x, y - 680*s; setc(ctx, wc)
    for k in range(7):
        a = math.pi*(1.1 + k*0.13); circle(ctx, hx + math.cos(a)*112*s, hy - 30*s + math.sin(a)*108*s, 48*s); ctx.fill()
    for dd in (-1, 1):
        for k in range(3): circle(ctx, hx + dd*(130 + (k % 2)*10)*s, hy - 20*s + k*58*s, 44*s); ctx.fill()

def bandage(ctx, x, y, s, swell=1.0, hand_on=True):  # swollen right cheek, kerchief under the chin knotted on top, hand on cheek
    hx, hy = x, y - 680*s
    setc(ctx, SKIN); circle(ctx, hx + 108*s, hy + 72*s, 46*s*swell); ctx.fill()
    setc(ctx, (0.85, 0.35, 0.35, 0.4)); circle(ctx, hx + 114*s, hy + 74*s, 24*s*swell); ctx.fill()
    setc(ctx, hexc('#F4F0E6')); ctx.set_line_width(30*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(hx, hy - 6*s, 152*s, -0.38*math.pi, 1.38*math.pi); ctx.stroke()
    ctx.new_path(); ctx.arc(hx, hy - 6*s, 152*s, 1.38*math.pi, 1.62*math.pi); ctx.stroke()
    for d in (-1, 1):
        ctx.move_to(hx + d*10*s, hy - 158*s); ctx.line_to(hx + d*48*s, hy - 205*s); ctx.stroke()
    if hand_on:
        setc(ctx, SKIN); circle(ctx, hx + 158*s, hy + 66*s, 32*s); ctx.fill()

def tooth(ctx, x, y, s, rot=0.0, sparkle=0.0, t=0.0, bad=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, TOOTH)
    ctx.move_to(-60, -40); ctx.curve_to(-70, -90, -30, -95, 0, -80); ctx.curve_to(30, -95, 70, -90, 60, -40)
    ctx.curve_to(58, 10, 48, 30, 40, 40); ctx.line_to(30, 110); ctx.curve_to(26, 125, 12, 125, 10, 110); ctx.line_to(2, 50)
    ctx.line_to(-2, 50); ctx.line_to(-10, 110); ctx.curve_to(-12, 125, -26, 125, -30, 110); ctx.line_to(-40, 40)
    ctx.curve_to(-48, 30, -58, 10, -60, -40); ctx.close_path(); ctx.fill()
    setc(ctx, TOOTH2); ctx.move_to(-40, 40); ctx.curve_to(-20, 30, 20, 30, 40, 40); ctx.line_to(30, 110); ctx.curve_to(26, 125, 12, 125, 10, 110)
    ctx.line_to(2, 50); ctx.line_to(-2, 50); ctx.line_to(-10, 110); ctx.curve_to(-12, 125, -26, 125, -30, 110); ctx.close_path(); ctx.fill()
    if bad:
        setc(ctx, hexc('#5A4A3A')); circle(ctx, 18, -40, 16); ctx.fill(); circle(ctx, -22, -10, 10); ctx.fill()
    setc(ctx, (1, 1, 1, 0.9)); ellipse(ctx, -30, -55, 12, 20); ctx.fill()
    ctx.restore()
    if sparkle > 0:
        for i, (dx, dy, r) in enumerate(((-80, -90, 26), (85, -60, 20), (60, 90, 16))):
            k = sparkle*(0.6 + 0.4*math.sin(t*9 + i*2))
            star4(ctx, x + dx*s, y + dy*s, r*s*k*1.6, YELLOW)

def star4(ctx, x, y, r, col):
    setc(ctx, col); ctx.move_to(x, y - r); ctx.curve_to(x + r*0.15, y - r*0.15, x + r*0.15, y - r*0.15, x + r, y)
    ctx.curve_to(x + r*0.15, y + r*0.15, x + r*0.15, y + r*0.15, x, y + r); ctx.curve_to(x - r*0.15, y + r*0.15, x - r*0.15, y + r*0.15, x - r, y)
    ctx.curve_to(x - r*0.15, y - r*0.15, x - r*0.15, y - r*0.15, x, y - r); ctx.close_path(); ctx.fill()

def pliers(ctx, x, y, s, rot=0.0, open_a=0.12):
    """dental forceps; (x,y) = handle grip point, jaws point 'up' before rotation"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.save(); ctx.rotate(d*open_a)
        setc(ctx, STEEL2); ctx.move_to(d*6, 0); ctx.line_to(d*30, 170); ctx.line_to(d*14, 175); ctx.line_to(d*-4, 10); ctx.close_path(); ctx.fill()   # handle
        setc(ctx, STEEL); ctx.move_to(d*-6, -10); ctx.curve_to(d*-20, -80, d*-14, -130, d*-26, -170); ctx.line_to(d*-6, -175); ctx.curve_to(d*2, -120, d*6, -70, d*10, -10); ctx.close_path(); ctx.fill()  # jaw
        ctx.restore()
    setc(ctx, hexc('#5A646E')); circle(ctx, 0, -8, 14); ctx.fill()
    ctx.restore()

def pelican(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6A4428')); rrect(ctx, -18, 0, 36, 150, 14); ctx.fill()
    setc(ctx, STEEL); ctx.rectangle(-8, -150, 16, 152); ctx.fill()
    ctx.set_line_width(14); setc(ctx, STEEL2); ctx.new_path(); ctx.arc(30, -150, 30, math.pi, 1.9*math.pi); ctx.stroke()
    ctx.restore()

def key_tool(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6A4428')); rrect(ctx, -70, -16, 140, 32, 14); ctx.fill()
    setc(ctx, STEEL); ctx.rectangle(-7, 0, 14, 170); ctx.fill()
    ctx.set_line_width(12); setc(ctx, STEEL2); ctx.new_path(); ctx.arc(22, 170, 22, 0.5*math.pi, 1.6*math.pi + math.pi); ctx.stroke()
    ctx.restore()

def toolcase(ctx, x, y, s, k_open, t):
    """leather case on a table; (x,y) = bottom centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); ellipse(ctx, 0, 10, 360, 30); ctx.fill()
    setc(ctx, hexc('#5A2E1A')); rrect(ctx, -330, -200, 660, 200, 22); ctx.fill()
    setc(ctx, hexc('#8E2F2A')); rrect(ctx, -305, -180, 610, 160, 14); ctx.fill()   # velvet
    if k_open > 0.3:
        a = clamp((k_open - 0.3)/0.7)
        tools = [(-220, 'p'), (-110, 'k'), (0, 'p2'), (110, 'pel'), (220, 'p')]
        for i, (tx, kind) in enumerate(tools):
            lift = back_out(clamp(a*1.6 - i*0.12))*60
            if kind == 'p': pliers(ctx, tx, -60 - lift, 0.55, rot=0.0)
            elif kind == 'p2': pliers(ctx, tx, -60 - lift, 0.6, rot=0.0, open_a=0.25)
            elif kind == 'k': key_tool(ctx, tx, -150 - lift, 0.6)
            else: pelican(ctx, tx, -100 - lift, 0.6)
    # lid
    ang = -k_open*1.9
    ctx.save(); ctx.translate(0, -200); ctx.scale(1, math.cos(min(ang, 0)*0.9) if k_open < 0.5 else -1*math.cos(ang*0.9))
    setc(ctx, hexc('#6E3A22')); rrect(ctx, -330, -170, 660, 170, 22); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, -40, -60, 80, 40, 8); ctx.fill()
    ctx.restore()
    ctx.restore()

def gable_house(ctx, x, base, w, h, col, steps=4, win=hexc('#F2D27A')):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    sw = w/(2*steps + 1)
    for i in range(steps):
        ctx.rectangle(x + i*sw, base - h - (i + 1)*sw*0.9, w - 2*i*sw, sw*0.9 + 1); ctx.fill()
    ctx.rectangle(x + steps*sw, base - h - (steps + 1)*sw*0.9 - sw*0.9, sw, sw*0.9 + 1); ctx.fill()
    setc(ctx, hexc('#FAF3E2'))
    nc = 3 if w > 240 else 2
    for r in range(int((h - 80)//160)):
        for c in range(nc):
            wx = x + (c + 0.5)*w/nc - 32; wy = base - h + 40 + r*160
            ctx.rectangle(wx - 6, wy - 6, 76, 116); ctx.fill()
    for r in range(int((h - 80)//160)):
        for c in range(nc):
            wx = x + (c + 0.5)*w/nc - 32; wy = base - h + 40 + r*160
            setc(ctx, win if (r + c) % 3 == 0 else hexc('#4A5568')); ctx.rectangle(wx, wy, 64, 104); ctx.fill()
            setc(ctx, hexc('#FAF3E2')); ctx.rectangle(wx + 29, wy, 6, 104); ctx.fill(); ctx.rectangle(wx, wy + 48, 64, 6); ctx.fill()

def canal(ctx, y0, t):
    setc(ctx, hexc('#4E7E94')); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, (1, 1, 1, 0.25)); ctx.set_line_width(6)
    for r in range(8):
        for i in range(-4, 12):
            xx = i*170 + (r % 2)*85 + math.sin(t*1.5 + r)*20; yy = y0 + 40 + r*80
            ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def jar(ctx, x, y, s, col=hexc('#C9D98A'), inside='tooth'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0.85, 0.93, 0.95, 0.55)); rrect(ctx, -70, -220, 140, 220, 26); ctx.fill()
    setc(ctx, col + (0.45,) if len(col) == 3 else col[:3] + (0.45,)); rrect(ctx, -62, -170, 124, 162, 22); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -60, -250, 120, 40, 10); ctx.fill()
    ctx.restore()
    if inside == 'tooth': tooth(ctx, x, y - 95*s, 0.6*s)

def skeleton_chart(ctx, x, y, w, h):  # tooth chart on a wall
    setc(ctx, hexc('#EFE6CF')); rrect(ctx, x, y, w, h, 10); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.set_line_width(8); ctx.new_path(); ctx.arc(x + w/2, y + h*0.55, w*0.32, math.pi*1.05, math.pi*1.95); ctx.stroke()
    for i in range(8):
        a = math.pi*(1.08 + i*0.12); tooth(ctx, x + w/2 + math.cos(a)*w*0.32, y + h*0.55 + math.sin(a)*w*0.32, 0.18)
    ctext(ctx, x + w/2, y + h - 30, 'DENTES', 40, hexc('#5A3420'))

def kunstkamera(ctx, cx, base, s=1.0):
    ctx.save(); ctx.translate(cx, base); ctx.scale(s, s)
    wall = hexc('#7FB7B0'); wh = hexc('#F4EFE4')
    setc(ctx, wall); ctx.rectangle(-560, -420, 1120, 420); ctx.fill()                  # wings
    setc(ctx, wh)
    for i in range(-5, 6):
        ctx.rectangle(i*100 - 14, -420, 28, 420); ctx.fill()
    ctx.rectangle(-560, -440, 1120, 30); ctx.fill(); ctx.rectangle(-560, -30, 1120, 30); ctx.fill()
    for i in range(-5, 5):
        for wy in (-370, -200):
            setc(ctx, wh); rrect(ctx, i*100 + 26, wy, 48, 120, 22); ctx.fill()
            setc(ctx, hexc('#3E5A6A')); rrect(ctx, i*100 + 32, wy + 6, 36, 108, 18); ctx.fill()
    # central tower
    setc(ctx, wall); ctx.rectangle(-170, -700, 340, 700); ctx.fill()
    setc(ctx, wh); ctx.rectangle(-170, -720, 340, 30); ctx.fill()
    for dx in (-150, -60, 60, 150): ctx.rectangle(dx - 12, -700, 24, 700); ctx.fill()
    setc(ctx, wall); ctx.rectangle(-120, -900, 240, 180); ctx.fill()
    setc(ctx, wh); ctx.rectangle(-130, -910, 260, 24); ctx.fill()
    setc(ctx, hexc('#3E5A6A')); rrect(ctx, -40, -860, 80, 110, 30); ctx.fill()
    setc(ctx, wall); ctx.rectangle(-80, -1040, 160, 130); ctx.fill()
    setc(ctx, hexc('#3E6E5A')); ctx.new_path(); ctx.arc(0, -1040, 90, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.set_line_width(8)                                                  # armillary sphere
    circle(ctx, 0, -1200, 60); ctx.stroke(); ellipse(ctx, 0, -1200, 60, 20); ctx.stroke(); ellipse(ctx, 0, -1200, 20, 60); ctx.stroke()
    ctx.rectangle(-5, -1140, 10, 100); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -60, -240, 120, 240, 50); ctx.fill()
    ctx.restore()

def vitrine(ctx, x, y, w, h, n, t, t_in):
    setc(ctx, hexc('#5A3420')); rrect(ctx, x - 24, y - 24, w + 48, h + 48, 16); ctx.fill()
    setc(ctx, hexc('#2E4A3E')); ctx.rectangle(x, y, w, h); ctx.fill()
    cols = 10; rows = -(-n//cols); cw = w/cols; rh = h/rows
    shown = int(clamp((t - t_in)/1.3)*n)
    for i in range(shown):
        r, c = divmod(i, cols)
        tooth(ctx, x + (c + 0.5)*cw, y + (r + 0.5)*rh, 0.28, rot=math.sin(i*1.7)*0.2)
    setc(ctx, (1, 1, 1, 0.12)); ctx.move_to(x, y); ctx.line_to(x + w*0.35, y); ctx.line_to(x, y + h*0.5); ctx.close_path(); ctx.fill()

def chandelier(ctx, x, y, s, t):
    setc(ctx, GOLD); ctx.rectangle(x - 3, y - 300, 6, 300); ctx.fill()
    ellipse(ctx, x, y, 140*s, 26*s); ctx.fill()
    for i in range(-2, 3):
        cx = x + i*60*s; setc(ctx, hexc('#F1ECE0')); ctx.rectangle(cx - 8*s, y - 60*s, 16*s, 50*s); ctx.fill()
        setc(ctx, hexc('#FFD36A', 0.9)); ellipse(ctx, cx, y - 78*s + math.sin(t*9 + i)*2, 9*s, 18*s); ctx.fill()

def ballroom(ctx, t):
    setc(ctx, hexc('#E6D3A8')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#D9C08E'))
    for i in range(-4, 10): ctx.rectangle(i*260 + 60, 100, 90, 1200); ctx.fill()
    setc(ctx, hexc('#9FC3D6'))
    for i in range(-4, 10): rrect(ctx, i*260 + 170, 360, 70, 520, 35); ctx.fill()
    for cx in (200, 880): chandelier(ctx, cx, 330, 1.0, t)
    setc(ctx, hexc('#8E5A3A')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#A26A44'))
    for i in range(-8, 20):
        for r in range(8): ctx.rectangle(i*140 + (r % 2)*70, 1300 + r*90, 70, 90); ctx.fill()

def port(ctx, t):
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    canal(ctx, 1050, t)
    # ship hull and masts
    ctx.save(); ctx.translate(780, 1060 + math.sin(t*1.5)*6)
    setc(ctx, hexc('#6A3E24')); ctx.move_to(-420, -120); ctx.line_to(420, -160); ctx.line_to(330, 40); ctx.line_to(-330, 40); ctx.close_path(); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(-400, -100, 800, 16); ctx.fill()
    setc(ctx, hexc('#4A2E1A'))
    for mx, mh in ((-180, 720), (120, 820)): ctx.rectangle(mx - 10, -120 - mh, 20, mh); ctx.fill()
    setc(ctx, hexc('#F1ECE0'))
    for mx, mh in ((-180, 720), (120, 820)):
        ctx.move_to(mx - 150, -120 - mh + 80); ctx.curve_to(mx - 60, -120 - mh + 200, mx + 60, -120 - mh + 200, mx + 150, -120 - mh + 80)
        ctx.line_to(mx + 170, -120 - mh*0.45); ctx.curve_to(mx + 60, -120 - mh*0.45 + 60, mx - 60, -120 - mh*0.45 + 60, mx - 170, -120 - mh*0.45); ctx.close_path(); ctx.fill()
    # St Andrew flag
    setc(ctx, WHITE); ctx.rectangle(130, -120 - 820 - 10, 130, 90); ctx.fill()
    setc(ctx, hexc('#2F5DA8')); ctx.set_line_width(16); ctx.move_to(130, -940 - 10); ctx.line_to(260, -850 - 10); ctx.move_to(260, -940 - 10); ctx.line_to(130, -850 - 10); ctx.stroke()
    ctx.restore()
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()   # pier
    setc(ctx, hexc('#7A5636'))
    for i in range(-8, 20): ctx.rectangle(i*120, 1250, 10, 1200); ctx.fill()

def table(ctx, y0, col=hexc('#6E4428')):
    setc(ctx, col); rrect(ctx, -60, y0, 1200, 90, 14); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-60, y0 + 90, 1200, 340); ctx.fill()

def bg_palace(ctx):
    setc(ctx, hexc('#D9CBB0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#C7B595'))
    for i in range(-3, 8): ctx.rectangle(i*300 + 40, 200, 70, 1100); ctx.fill()
    setc(ctx, hexc('#7FA6C4')); rrect(ctx, 330, 300, 420, 700, 200); ctx.fill()
    setc(ctx, hexc('#C7B595')); ctx.rectangle(530, 300, 20, 700); ctx.fill(); ctx.rectangle(330, 640, 420, 20); ctx.fill()
    setc(ctx, hexc('#9C7A55')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A6A48'))
    for i in range(-6, 18):
        for r in range(6): ctx.rectangle(i*160 + (r % 2)*80, 1300 + r*120, 80, 120); ctx.fill()
