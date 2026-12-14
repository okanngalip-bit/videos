# ---------- «Ледяная свадьба»: Ледяной дом Анны Иоанновны, Петербург, 1740 ----------
ICE = hexc('#BFE3F2'); ICE2 = hexc('#8CC8E3'); ICE3 = hexc('#6AAFD0'); ICEW = hexc('#EAF7FD')
SNOW = hexc('#F4F8FB'); SNOW2 = hexc('#DCE7EF')
PEARL = hexc('#F7F2E6'); FUR = hexc('#F1E6D0'); SHEEP = hexc('#9A6A3A'); SHEEP2 = hexc('#7A5030')
ELE = hexc('#8C8E99'); ELE2 = hexc('#70727D')

ANNA = dict(kind='dress', top=hexc('#C79A3E'), skirt=hexc('#8E2F3A'), apron=hexc('#D9A93A'), lady=True, hair=hexc('#2A1E16'),
            shoes=hexc('#3A2A1F'), brow=hexc('#2A1E16'), lace=hexc('#F1ECE0'))
JESTER = dict(top=hexc('#D9483B'), sleeve=hexc('#F4BE3C'), pants=hexc('#4FA36B'), shoes=hexc('#3A2A1F'), belt=hexc('#F4BE3C'),
              collar=hexc('#F4BE3C'), hair=hexc('#5A3A26'), brow=hexc('#5A3A26'))
BRIDE = dict(kind='dress', top=hexc('#E9E2CF'), skirt=hexc('#F1ECE0'), apron=hexc('#E3D3B0'), lady=True, hair=hexc('#1E1B1A'),
             shoes=hexc('#8E3B36'), skin=SKIN2, brow=hexc('#1E1B1A'))
GUARD = dict(top=hexc('#2F6B4F'), sleeve=hexc('#2F6B4F'), pants=hexc('#C7342E'), shoes=hexc('#1E1B1A'), belt=hexc('#F1ECE0'),
             buttons=GOLD, hair=hexc('#E8E2D4'), brow=hexc('#5A3A26'))
NOBLE1 = dict(top=hexc('#2F4A6B'), pants=hexc('#2A2A30'), shoes=hexc('#1E1B1A'), belt=GOLD, hair=hexc('#E8E2D4'))
NOBLE2 = dict(kind='dress', top=hexc('#4F7A4F'), skirt=hexc('#C79A3E'), lady=True, hair=hexc('#7A4A2A'), shoes=hexc('#3A2A1F'))
NOBLE3 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#1E1B1A'), belt=GOLD, hair=hexc('#E8E2D4'), skin=SKIN2)

def head_c(x, y, s): return x, y - 680*s
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def hand_pos(x, y, s, side, ang, flip=1):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

def crown(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy - 118*s); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.move_to(-80, 0); ctx.line_to(-90, -90); ctx.line_to(-45, -50); ctx.line_to(0, -120); ctx.line_to(45, -50)
    ctx.line_to(90, -90); ctx.line_to(80, 0); ctx.close_path(); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, -40, 16); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); circle(ctx, -50, -18, 9); ctx.fill(); circle(ctx, 50, -18, 9); ctx.fill()
    setc(ctx, GOLD); cross(ctx, 0, -140, 0.45)
    ctx.restore()

def jester_hat(ctx, x, y, s, t, flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    sw = math.sin(t*6)*12
    for d, c in ((-1, hexc('#D9483B')), (1, hexc('#F4BE3C'))):
        setc(ctx, c); ctx.move_to(0, -150); ctx.curve_to(d*90, -260, d*200, -230, d*230 + sw, -110)
        ctx.curve_to(d*170, -170, d*120, -140, d*120, -80); ctx.line_to(0, -90); ctx.close_path(); ctx.fill()
        setc(ctx, GOLD); circle(ctx, d*232 + sw, -98, 22); ctx.fill()
    setc(ctx, hexc('#4FA36B')); rrect(ctx, -135, -118, 270, 46, 20); ctx.fill()
    ctx.restore()

def wreath(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, (1, 1, 1, 0.85)); ctx.move_to(-130, -60); ctx.curve_to(-200, 80, -190, 200, -160, 260); ctx.line_to(-120, 120); ctx.close_path(); ctx.fill()
    ctx.move_to(130, -60); ctx.curve_to(200, 80, 190, 200, 160, 260); ctx.line_to(120, 120); ctx.close_path(); ctx.fill()
    for i in range(7):
        a = math.pi*(1.1 + i*0.8/6)
        setc(ctx, (YELLOW, WHITE, RED)[i % 3]); circle(ctx, math.cos(a)*128, -10 + math.sin(a)*128, 24); ctx.fill()
    ctx.restore()

def tricorn(ctx, x, y, s, flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, hexc('#1E1B1A')); ctx.move_to(-190, -70); ctx.curve_to(-100, -230, 100, -230, 190, -70); ctx.curve_to(80, -120, -80, -120, -190, -70); ctx.fill()
    setc(ctx, GOLD); ctx.set_line_width(10); ctx.move_to(-180, -76); ctx.curve_to(-80, -118, 80, -118, 180, -76); ctx.stroke()
    ctx.restore()

def halberd(ctx, x, y, s):
    """pole standing on ground at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#7A4F2A')); ctx.rectangle(-8, -900, 16, 900); ctx.fill()
    setc(ctx, hexc('#B8C2CC')); ctx.move_to(8, -820); ctx.curve_to(90, -840, 110, -760, 100, -700); ctx.line_to(8, -730); ctx.close_path(); ctx.fill()
    ctx.move_to(-8, -800); ctx.line_to(-50, -770); ctx.line_to(-8, -760); ctx.close_path(); ctx.fill()
    ctx.move_to(-10, -900); ctx.line_to(0, -990); ctx.line_to(10, -900); ctx.close_path(); ctx.fill()
    ctx.restore()

def snowfall(ctx, t, n=70, a=0.85, seed=4):
    r = np.random.default_rng(seed)
    for i in range(n):
        x0 = r.uniform(-80, 1160); sp = r.uniform(60, 160); ph = r.uniform(0, 6); sz = r.uniform(5, 13)
        y = -150 + (t*sp + r.uniform(0, 2300)) % 2300
        setc(ctx, (1, 1, 1, a)); circle(ctx, x0 + math.sin(t*1.3 + ph)*25, y, sz); ctx.fill()

def sparkle(ctx, x, y, r, t, ph=0):
    k = 0.5 + 0.5*math.sin(t*5 + ph)
    if k < 0.2: return
    setc(ctx, (1, 1, 1, 0.9*k)); rr = r*k
    ctx.move_to(x, y - rr); ctx.line_to(x + rr*0.22, y - rr*0.22); ctx.line_to(x + rr, y); ctx.line_to(x + rr*0.22, y + rr*0.22)
    ctx.line_to(x, y + rr); ctx.line_to(x - rr*0.22, y + rr*0.22); ctx.line_to(x - rr, y); ctx.line_to(x - rr*0.22, y - rr*0.22); ctx.close_path(); ctx.fill()

def winter_sky(ctx, night=False):
    if night: sky(ctx, hexc('#1B2440'), hexc('#3A4A72'))
    else: sky(ctx, hexc('#9CC3DE'), hexc('#EAF2F7'))

def frozen_river(ctx, y0):
    setc(ctx, SNOW); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, SNOW2)
    for i in range(8):
        ellipse(ctx, -100 + i*180, y0 + 120 + (i % 3)*140, 140, 18); ctx.fill()

def ice_house(ctx, x, base, s, t, grow=1.0):
    """facade of the Ice House: pilasters, windows, balustrade, pediment"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    if grow < 1:
        ctx.rectangle(-700, -900*grow - 10, 1400, 900*grow + 20); ctx.clip()
    setc(ctx, ICE2); ctx.rectangle(-520, -560, 1040, 560); ctx.fill()                 # main body
    setc(ctx, ICE); ctx.rectangle(-500, -540, 1000, 520); ctx.fill()
    setc(ctx, ICE2)
    for px in (-500, -250, 220, 470):
        ctx.rectangle(px, -540, 30, 540); ctx.fill()                                    # pilasters
    setc(ctx, ICE3)
    for wx in (-410, -160, 290):                                                          # windows
        rrect(ctx, wx - 50 + 25, -430, 100, 210, 40); ctx.fill()
    setc(ctx, ICEW)
    for wx in (-410, -160, 290):
        rrect(ctx, wx - 50 + 37, -418, 24, 120, 12); ctx.fill()
    setc(ctx, ICE3); ctx.new_path(); ctx.move_to(-70, 0); ctx.line_to(-70, -280); ctx.arc(0, -280, 70, math.pi, 2*math.pi); ctx.line_to(70, 0); ctx.close_path(); ctx.fill()   # door
    setc(ctx, ICE2); ctx.rectangle(-560, -620, 1120, 60); ctx.fill()                     # cornice
    setc(ctx, ICE)
    for bx in range(-520, 540, 52): rrect(ctx, bx, -700, 30, 80, 14); ctx.fill()        # balustrade
    setc(ctx, ICE2); ctx.rectangle(-560, -712, 1120, 20); ctx.fill()
    setc(ctx, ICE); ctx.move_to(-220, -712); ctx.line_to(0, -860); ctx.line_to(220, -712); ctx.close_path(); ctx.fill()  # pediment
    setc(ctx, ICE3); circle(ctx, 0, -770, 30); ctx.fill()
    for sx in (-480, 480):                                                                 # statues/urns on roof
        setc(ctx, ICE2); rrect(ctx, sx - 30, -800, 60, 90, 20); ctx.fill(); circle(ctx, sx, -820, 30); ctx.fill()
    ctx.restore()
    for i, (px, py) in enumerate(((-350, -480), (120, -620), (400, -300), (-120, -200), (0, -820))):
        sparkle(ctx, x + px*s, base + py*s*grow, 40*s, t, i*1.3)

def elephant(ctx, x, y, s, t, col=ELE, col2=ELE2, walk=0.0, trunk_up=0.0, eye=True, flip=1):
    """side view elephant facing right, feet at y"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    for i, lx in enumerate((-190, -110, 110, 190)):
        sw = math.sin(walk + i*1.6)*16 if walk else 0
        setc(ctx, col2 if i in (0, 2) else col); rrect(ctx, lx - 42 + sw*0.4, -330, 84, 330, 30); ctx.fill()
        setc(ctx, ICEW if col == ICE else hexc('#C9C4BA')); rrect(ctx, lx - 44 + sw*0.4, -30, 88, 30, 12); ctx.fill()
    setc(ctx, col); ellipse(ctx, 0, -400, 290, 190); ctx.fill()
    ctx.move_to(-280, -420); ctx.curve_to(-340, -380, -350, -300, -330, -250); ctx.line_to(-315, -255); ctx.curve_to(-320, -320, -300, -380, -270, -390); ctx.close_path(); ctx.fill()  # tail
    circle(ctx, 280, -500, 150); ctx.fill()                                    # head
    # trunk
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(70); setc(ctx, col)
    ctx.move_to(380, -460)
    if trunk_up > 0.5:
        ctx.curve_to(470, -430, 520, -560, 500, -680)
    else:
        ctx.curve_to(450, -380, 430, -250, 460, -170)
    ctx.stroke()
    setc(ctx, hexc('#F6F1E4')); ctx.move_to(360, -420); ctx.curve_to(420, -380, 450, -360, 470, -390); ctx.line_to(470, -370); ctx.curve_to(430, -330, 380, -360, 350, -400); ctx.close_path(); ctx.fill()  # tusk
    setc(ctx, col2); ellipse(ctx, 200, -500, 110, 140); ctx.fill()           # ear
    if eye:
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 330, -540, 30, 34); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, 338, -536, 10); ctx.fill()
    ctx.restore()

def fountain(ctx, x, y, t, k=1.0):
    """water arcs out of a raised trunk tip at (x,y)"""
    if k <= 0: return
    r = np.random.default_rng(9)
    for i in range(26):
        u = ((t*1.2 + i/26) % 1)
        vx = r.uniform(-260, 260); vy = r.uniform(-520, -380)
        px = x + vx*u*k; py = y + (vy*u + 700*u*u)*k
        setc(ctx, (0.85, 0.95, 1.0, 0.85*(1 - u))); circle(ctx, px, py, 12 + 10*u); ctx.fill()

def cage(ctx, x, y, s):
    """cage on the elephant back; base at y"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, RED); rrect(ctx, -230, -40, 460, 60, 16); ctx.fill()
    setc(ctx, GOLD)
    for bx in range(-200, 220, 50): ctx.rectangle(bx - 6, -360, 12, 330); ctx.fill()
    ctx.move_to(-240, -350); ctx.curve_to(-120, -470, 120, -470, 240, -350); ctx.line_to(240, -330); ctx.line_to(-240, -330); ctx.close_path(); ctx.fill()
    circle(ctx, 0, -470, 22); ctx.fill()
    ctx.restore()

def reindeer(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    c = hexc('#8A5A36'); d = hexc('#6E4428')
    for i, lx in enumerate((-120, -80, 90, 130)):
        sw = math.sin(t*9 + i*1.6)*20
        setc(ctx, d if i % 2 else c); rrect(ctx, lx - 14 + sw*0.4, -210, 28, 210, 12); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -250, 160, 75); ctx.fill()
    ctx.move_to(110, -280); ctx.line_to(180, -420); ctx.line_to(230, -400); ctx.line_to(170, -240); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(210, -420); ctx.rotate(0.4); rrect(ctx, -30, -30, 120, 58, 26); ctx.fill(); ctx.restore()
    setc(ctx, FUR); ellipse(ctx, 140, -290, 40, 50); ctx.fill()
    setc(ctx, hexc('#E6D2A8')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for d2 in (0, 26):
        ctx.move_to(200 + d2, -450); ctx.line_to(180 + d2, -540); ctx.line_to(150 + d2, -580); ctx.stroke()
        ctx.move_to(185 + d2, -520); ctx.line_to(230 + d2, -560); ctx.stroke()
    setc(ctx, hexc('#141414')); circle(ctx, 232, -420, 8); ctx.fill()
    setc(ctx, RED); circle(ctx, 300, -390, 12); ctx.fill()
    ctx.restore()

def sled(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.set_line_width(14); ctx.move_to(-200, -10); ctx.line_to(200, -10); ctx.curve_to(260, -10, 270, -80, 230, -90); ctx.stroke()
    setc(ctx, RED); rrect(ctx, -190, -170, 360, 140, 30); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-190, -110, 360, 14); ctx.fill()
    ctx.restore()

def camel(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    c = hexc('#D9A86A'); d = hexc('#B8874E')
    for i, lx in enumerate((-130, -90, 100, 140)):
        sw = math.sin(t*6 + i*1.6)*18
        setc(ctx, d if i % 2 else c); rrect(ctx, lx - 16 + sw*0.4, -330, 32, 330, 14); ctx.fill()
    setc(ctx, c); ellipse(ctx, 0, -370, 190, 85); ctx.fill()
    ellipse(ctx, -40, -440, 90, 90); ctx.fill()                              # hump
    ctx.move_to(150, -390); ctx.curve_to(230, -420, 220, -560, 260, -600); ctx.line_to(300, -580); ctx.curve_to(270, -520, 280, -400, 170, -330); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(290, -600); ctx.rotate(0.3); rrect(ctx, -30, -30, 120, 54, 26); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#141414')); circle(ctx, 300, -610, 8); ctx.fill()
    setc(ctx, RED); rrect(ctx, -140, -470, 200, 40, 12); ctx.fill()     # saddle cloth
    ctx.restore()

def ice_cannon(ctx, x, y, s, recoil=0.0):
    ctx.save(); ctx.translate(x - recoil*40*s, y); ctx.scale(s, s)
    ctx.save(); ctx.rotate(-0.35)
    setc(ctx, ICE2); rrect(ctx, -170, -60, 400, 120, 50); ctx.fill()
    setc(ctx, ICE); rrect(ctx, -160, -50, 380, 60, 30); ctx.fill()
    setc(ctx, ICE3); ellipse(ctx, 230, 0, 22, 58); ctx.fill()
    ctx.restore()
    setc(ctx, ICE3); ctx.move_to(-170, 20); ctx.line_to(80, -20); ctx.line_to(120, 110); ctx.line_to(-170, 110); ctx.close_path(); ctx.fill()
    for wx in (-110, 60):
        setc(ctx, ICE2); circle(ctx, wx, 110, 70); ctx.fill()
        setc(ctx, ICEW); circle(ctx, wx, 110, 22); ctx.fill()
    ctx.restore()

def ice_table(ctx, x, y, s, t, cards=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ICE2); ctx.rectangle(-230, -260, 40, 260); ctx.fill(); ctx.rectangle(190, -260, 40, 260); ctx.fill()
    setc(ctx, ICE); rrect(ctx, -280, -300, 560, 60, 20); ctx.fill()
    setc(ctx, ICEW); rrect(ctx, -250, -292, 200, 14, 7); ctx.fill()
    if cards > 0:
        for i in range(4):
            k = clamp(cards*4 - i)
            if k <= 0: continue
            ctx.save(); ctx.translate(-150 + i*100, -330 - 20*k); ctx.rotate(-0.25 + i*0.17); ctx.scale(back_out(k), back_out(k))
            setc(ctx, ICEW); rrect(ctx, -40, -58, 80, 116, 10); ctx.fill()
            setc(ctx, (ICE3, RED)[i % 2]); ctx.move_to(0, -30); ctx.line_to(22, 0); ctx.line_to(0, 30); ctx.line_to(-22, 0); ctx.close_path(); ctx.fill()
            ctx.restore()
    ctx.restore()

def ice_chair(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ICE2); ctx.rectangle(-90, -200, 26, 200); ctx.fill(); ctx.rectangle(64, -200, 26, 200); ctx.fill()
    setc(ctx, ICE); rrect(ctx, -110, -230, 220, 46, 16); ctx.fill()
    rrect(ctx, -100, -520, 200, 300, 60); ctx.fill()
    setc(ctx, ICEW); rrect(ctx, -70, -490, 30, 200, 15); ctx.fill()
    ctx.restore()

def ice_bed(ctx, x, y, s):
    """canopy bed of ice; mattress top around y-260*s"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ICE2)
    for px in (-420, 400): ctx.rectangle(px, -900, 24, 900); ctx.fill()
    setc(ctx, ICE); ctx.move_to(-450, -900); ctx.curve_to(-200, -990, 200, -990, 450, -900); ctx.line_to(450, -840); ctx.line_to(-450, -840); ctx.close_path(); ctx.fill()
    setc(ctx, (0.75, 0.89, 0.95, 0.6))
    for d in (-1, 1):
        ctx.move_to(d*440, -840); ctx.curve_to(d*380, -600, d*420, -400, d*470, -300); ctx.line_to(d*410, -300); ctx.curve_to(d*360, -500, d*360, -700, d*320, -840); ctx.close_path(); ctx.fill()
    setc(ctx, ICE2); rrect(ctx, -470, -520, 80, 520, 26); ctx.fill()           # headboard
    setc(ctx, ICE); rrect(ctx, -440, -260, 880, 150, 30); ctx.fill()           # mattress
    setc(ctx, ICE2); ctx.rectangle(-440, -120, 880, 120); ctx.fill()
    ctx.restore()

def necklace(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for i in range(15):
        a = math.pi*(0.08 + i*0.84/14)
        px, py = math.cos(a)*110, math.sin(a)*110 - 40
        setc(ctx, (0, 0, 0, 0.18)); circle(ctx, px + 3, py + 4, 17); ctx.fill()
        setc(ctx, PEARL); circle(ctx, px, py, 17); ctx.fill()
        setc(ctx, (1, 1, 1, 1)); circle(ctx, px - 5, py - 5, 5); ctx.fill()
    ctx.restore()

def tulup(ctx, x, y, s, rot=0.0):
    """sheepskin coat, centre (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, SHEEP); ctx.move_to(-130, -200); ctx.line_to(130, -200); ctx.line_to(200, 220); ctx.line_to(-200, 220); ctx.close_path(); ctx.fill()
    for d in (-1, 1):
        ctx.move_to(d*120, -200); ctx.line_to(d*250, -40); ctx.line_to(d*200, 10); ctx.line_to(d*110, -90); ctx.close_path(); ctx.fill()
    setc(ctx, FUR)
    ctx.move_to(-130, -200); ctx.line_to(0, -90); ctx.line_to(130, -200); ctx.line_to(90, -230); ctx.line_to(0, -150); ctx.line_to(-90, -230); ctx.close_path(); ctx.fill()
    ctx.rectangle(-10, -100, 30, 320); ctx.fill()
    ctx.rectangle(-200, 200, 400, 40); ctx.fill()
    for d in (-1, 1):
        ctx.save(); ctx.translate(d*228, -20); ctx.rotate(d*0.8); rrect(ctx, -40, -22, 80, 44, 20); ctx.fill(); ctx.restore()
    setc(ctx, SHEEP2)
    for by in (-40, 40, 120): circle(ctx, 40, by, 12); ctx.fill()
    ctx.restore()

def throne_room(ctx):
    setc(ctx, hexc('#7A2E2A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#6A2622'))
    for i in range(-6, 16): ctx.rectangle(i*160, -400, 24, 1800); ctx.fill()
    setc(ctx, GOLD)
    for cx in (60, 1020):
        ctx.rectangle(cx - 40, -400, 80, 1700); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for wx in (240, 760):
        rrect(ctx, wx - 80, 200, 160, 380, 80); ctx.fill()
    setc(ctx, (1, 1, 1, 0.8))
    for wx in (240, 760):   # frost/snow at the bottom of windows
        ellipse(ctx, wx, 570, 80, 26); ctx.fill()
    setc(ctx, hexc('#B98A4A')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#A0743A'))
    for i in range(-8, 22): ctx.move_to(i*120, 1300); ctx.line_to(i*120 - 200, 2400); ctx.line_to(i*120 - 190, 2400); ctx.line_to(i*120 + 10, 1300); ctx.fill()
    setc(ctx, hexc('#8E2F3A')); ctx.rectangle(330, 1300, 420, 1100); ctx.fill()   # carpet

def throne(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, GOLD); rrect(ctx, -230, -980, 460, 700, 90); ctx.fill()
    setc(ctx, hexc('#8E2F3A')); rrect(ctx, -180, -920, 360, 620, 70); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, -280, -360, 560, 120, 30); ctx.fill()
    ctx.rectangle(-260, -260, 50, 260); ctx.fill(); ctx.rectangle(210, -260, 50, 260); ctx.fill()
    circle(ctx, 0, -1010, 50); ctx.fill()
    ctx.restore()

def petersburg(ctx, t):
    winter_sky(ctx)
    # far bank: Admiralty-like building with golden spire + palace front
    setc(ctx, hexc('#E8C46A')); ctx.rectangle(-200, 700, 1500, 260); ctx.fill()
    setc(ctx, hexc('#F6F1E4'))
    for i in range(16): ctx.rectangle(-180 + i*95, 740, 26, 200); ctx.fill()
    setc(ctx, hexc('#D9A93A')); ctx.rectangle(-200, 680, 1500, 30); ctx.fill()
    setc(ctx, hexc('#E8C46A')); ctx.rectangle(420, 420, 240, 300); ctx.fill()
    setc(ctx, hexc('#F6F1E4')); ctx.new_path(); ctx.move_to(490, 720); ctx.line_to(490, 600); ctx.arc(540, 600, 50, math.pi, 2*math.pi); ctx.line_to(590, 720); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.move_to(470, 420); ctx.line_to(540, 340); ctx.line_to(610, 420); ctx.close_path(); ctx.fill()
    ctx.move_to(525, 340); ctx.line_to(540, 40); ctx.line_to(555, 340); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.move_to(540, 40); ctx.line_to(540, 0); ctx.stroke()
    ctx.move_to(520, 30); ctx.line_to(565, 30); ctx.line_to(555, 48); ctx.line_to(528, 48); ctx.close_path(); ctx.fill()  # little ship
    setc(ctx, SNOW); ctx.rectangle(-800, 940, 2700, 30); ctx.fill()
    setc(ctx, WHITE)
    for i in range(14): ellipse(ctx, -150 + i*100, 684, 60, 14); ctx.fill()   # snow on roof
    frozen_river(ctx, 960)

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-6.1: an empress built a whole house of ice - for one wedding?
    cam(ctx, lerp(1.02, 1.12, smooth(t/6.1)), 540, 1000, t, 1 + 5*bump(t, 4.16, 0.4))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.75, 0.9, 1.0))
    g = smooth((t - 0.3)/1.8)
    ice_house(ctx, 540, 1130, 0.78, t, grow=max(0.001, g))
    setc(ctx, SNOW); ctx.rectangle(-800, 1130, 2700, 1400); ctx.fill()
    person(ctx, 230, 1460, 0.5, ANNA, dict(look=(1, -0.3), mouth=mtalk(t, 1.0, 3.2), brow=0.3, smile=0.8 if t > 4.2 else 0,
                                           ra=(150, 20) if t > 0.6 else (20, -10), la=(25, 10)))
    crown(ctx, 230, 1460, 0.5)
    big_card(ctx, 540, 280, 'ДОМ ИЗО ЛЬДА?!', 2.7, t, bg=ICEW, fg=hexc('#2F4A6B'), size=72, rot=-0.03)
    big_card(ctx, 540, 480, 'РАДИ СВАДЬБЫ', 4.16, t, bg=YELLOW, fg=INK, size=70, rot=0.03)
    snowfall(ctx, t, 40, 0.7)

def s2(ctx, t):  # Petersburg, winter 1740 6.1-9.3
    cam(ctx, lerp(1.0, 1.08, smooth((t - 6.1)/3.2)), 540, 1000, t, 1)
    petersburg(ctx, t)
    for i, (x, o) in enumerate(((160, NOBLE1), (420, NOBLE2), (700, NOBLE3), (930, GUARD))):
        person(ctx, x + math.sin(t*1.2 + i)*20, 1450, 0.38, o, dict(look=(1 if i % 2 else -1, 0), run=t*4 + i, flip=1 if i % 2 else -1))
    tag_card(ctx, 70, 300, 640, 'ПЕТЕРБУРГ', 'зима 1740', hexc('#2F4A6B'), 6.3, t, col2=hexc('#2F6B9E'), icon='П')
    snowfall(ctx, t, 80)

def s3(ctx, t):  # Anna decides to marry her jester Golitsyn to Avdotya Buzheninova 9.3-14.6
    cam(ctx, lerp(1.0, 1.07, smooth((t - 9.3)/5.3)), 540, 1000, t, 1 + 4*bump(t, 11.58, 0.35))
    throne_room(ctx)
    throne(ctx, 540, 1330, 0.9)
    point = t > 10.5
    person(ctx, 540, 1330, 0.55, ANNA, dict(look=(0, 0.1), mouth=mtalk(t, 9.5, 11.2), brow=0.5, smile=0.9 if t > 13.8 else 0,
                                           ra=(100, 0) if point else (25, -10), la=(25, 10)))
    crown(ctx, 540, 1330, 0.55)
    if t > 11.58:
        k = back_out((t - 11.58)/0.35)
        person(ctx, 190, 1460, 0.45*k, JESTER, dict(look=(0.8, -0.2), brow=0.9, mouth=0.6, sweat=True,
                                                    la=(150, 40), ra=(30, -20)))
        jester_hat(ctx, 190, 1460, 0.45*k, t)
    if t > 13.58:
        k = back_out((t - 13.58)/0.35)
        person(ctx, 890, 1460, 0.45*k, BRIDE, dict(look=(-0.8, -0.2), brow=0.3, smile=0.5, la=(25, 10), ra=(150, 40), flip=-1))
        wreath(ctx, 890, 1460, 0.45*k)
    tag_card(ctx, 40, 140, 700, 'АННА ИОАННОВНА', 'императрица', RED, 9.5, t, col2=hexc('#8E2F3A'), icon='А')
    big_card(ctx, 300, 520, 'ШУТ', 11.58, t, bg=YELLOW, fg=INK, size=70, rot=-0.06)
    big_card(ctx, 790, 560, 'НЕВЕСТА', 13.58, t, bg=WHITE, fg=hexc('#8E2F3A'), size=60, rot=0.05)

def s4(ctx, t):  # right on the Neva an ice house grew 14.6-16.3
    cam(ctx, lerp(1.0, 1.08, smooth((t - 14.6)/1.7)), 540, 1050, t, 1 + 4*bump(t, 15.64, 0.35))
    winter_sky(ctx)
    setc(ctx, hexc('#E8C46A')); ctx.rectangle(-200, 760, 1500, 160); ctx.fill()
    setc(ctx, GOLD); ctx.move_to(1000, 760); ctx.line_to(1015, 420); ctx.line_to(1030, 760); ctx.close_path(); ctx.fill()
    frozen_river(ctx, 900)
    g = smooth((t - 14.7)/0.9)
    ice_house(ctx, 540, 1350, 0.85, t, grow=max(0.001, g))
    for i, x in enumerate((110, 970)):
        person(ctx, x, 1470, 0.32, (NOBLE1, NOBLE3)[i], dict(look=(1 if x < 500 else -1, -0.4), mouth=0.6, brow=0.8, la=(160, 30), ra=(160, 30)))
    big_card(ctx, 540, 300, 'ЛЕДЯНОЙ ДОМ', 15.64, t, bg=ICEW, fg=hexc('#2F4A6B'), size=84, rot=-0.03)
    snowfall(ctx, t, 50, 0.7)

def ice_interior(ctx):
    sky(ctx, hexc('#A9D6EA'), hexc('#DDF0F8'))
    setc(ctx, ICE)
    for i in range(-6, 16): ctx.rectangle(i*180, -400, 12, 1700); ctx.fill()
    setc(ctx, ICE3)
    for wx in (230, 850): rrect(ctx, wx - 90, 250, 180, 360, 80); ctx.fill()
    setc(ctx, ICEW)
    for wx in (230, 850): rrect(ctx, wx - 60, 280, 40, 200, 20); ctx.fill()
    setc(ctx, ICE2); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, ICE)
    for i in range(-8, 22): ctx.rectangle(i*140, 1300, 6, 1100); ctx.fill()

def s5(ctx, t):  # ice furniture, ice cards on the table 16.3-18.6
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.3)/2.3)), 540, 1050, t, 1)
    ice_interior(ctx)
    kf = back_out((t - 16.4)/0.4) if t > 16.4 else 0
    if kf > 0:
        ice_chair(ctx, 180, 1340, 0.9*kf)
        ice_chair(ctx, 900, 1340, 0.9*kf)
    ice_table(ctx, 540, 1340, 1.0*max(kf, 0.001), t, cards=clamp((t - 17.4)/0.8))
    for i, (px, py) in enumerate(((300, 900), (760, 820), (540, 640), (980, 1100))):
        sparkle(ctx, px, py, 40, t, i)
    big_card(ctx, 540, 300, 'ЛЕДЯНАЯ МЕБЕЛЬ', 16.4, t, bg=ICEW, fg=hexc('#2F4A6B'), size=66, rot=-0.03)
    big_card(ctx, 540, 500, 'ЛЕДЯНЫЕ КАРТЫ', 17.58, t, bg=YELLOW, fg=INK, size=64, rot=0.03)

def s6(ctx, t):  # ice cannons that really fired 18.6-20.7
    fire = 20.18
    cam(ctx, lerp(1.0, 1.08, smooth((t - 18.6)/2.1)), 540, 1050, t, 1 + 14*bump(t, fire, 0.5))
    winter_sky(ctx)
    ice_house(ctx, 540, 1100, 0.6, t)
    frozen_river(ctx, 1100)
    rec = clamp((t - fire)/0.08)*(1 - clamp((t - fire - 0.1)/0.5))
    ice_cannon(ctx, 330, 1300, 0.9, recoil=rec)
    ice_cannon(ctx, 840, 1360, 0.65, recoil=rec)
    if t > fire:
        u = clamp((t - fire)/0.5)
        bx, by = 330 + math.cos(-0.35)*216 + u*700, 1300 - 60 - u*500
        setc(ctx, ICEW); circle(ctx, bx, by, 40); ctx.fill()
        burst(ctx, 330 + math.cos(-0.35)*216, 1300 - 80, 170, 1 - clamp((t - fire)/0.35), col=hexc('#FFE7A0'))
        for k in range(5):
            setc(ctx, (1, 1, 1, 0.6*(1 - u))); circle(ctx, 540 + k*40 - u*80, 1180 - k*30 - u*120, 50 + 30*u); ctx.fill()
    big_card(ctx, 540, 300, 'ЛЕДЯНЫЕ ПУШКИ', 18.76, t, bg=ICEW, fg=hexc('#2F4A6B'), size=70, rot=-0.03)
    big_card(ctx, 540, 520, 'БАХ!', fire, t, bg=RED, fg=WHITE, size=110, rot=0.05)

def s7(ctx, t):  # at the entrance an ice elephant with a fountain 20.7-22.9
    cam(ctx, lerp(1.0, 1.07, smooth((t - 20.7)/2.2)), 540, 1050, t, 1 + 4*bump(t, 21.62, 0.35))
    winter_sky(ctx)
    ice_house(ctx, 240, 1150, 0.65, t)
    frozen_river(ctx, 1150)
    k = back_out((t - 21.62)/0.45) if t > 21.62 else 0
    if k > 0:
        elephant(ctx, 520, 1440, 0.8*k, t, col=ICE, col2=ICE2, trunk_up=1.0)
        if t > 22.0:
            fountain(ctx, 520 + 500*0.8, 1440 - 690*0.8, t, clamp((t - 22.0)/0.3))
        for i, (px, py) in enumerate(((400, 1100), (680, 1000), (500, 1300))):
            sparkle(ctx, px, py, 40, t, i)
    big_card(ctx, 540, 300, 'СЛОН ИЗО ЛЬДА', 21.62, t, bg=ICEW, fg=hexc('#2F4A6B'), size=70, rot=-0.03)
    big_card(ctx, 540, 500, 'С ФОНТАНОМ', 22.42, t, bg=YELLOW, fg=INK, size=64, rot=0.03)
    snowfall(ctx, t, 40, 0.7)

def couple_heads(ctx, x, y, s, t, shiver=0.0, cold=False):
    """jester and bride heads/shoulders behind bars or blanket; base y"""
    sh = math.sin(t*45)*6*shiver
    o1 = dict(JESTER, skin=hexc('#BFD8E8')) if cold else JESTER
    o2 = dict(BRIDE, skin=hexc('#B8CFDE')) if cold else BRIDE
    ctx.save(); ctx.translate(sh, 0)
    person(ctx, x - 90*s/0.4, y + 330*s, s, o1, dict(look=(0.6, -0.2), brow=0.8 if cold else 0.2, mouth=0.4 if cold else 0.0, smile=0 if cold else 0.6, la=(25, 10), ra=(25, -10)))
    jester_hat(ctx, x - 90*s/0.4, y + 330*s, s, t)
    person(ctx, x + 90*s/0.4, y + 330*s, s, o2, dict(look=(-0.6, -0.2), brow=0.8 if cold else 0.2, mouth=0.4 if cold else 0.0, smile=0 if cold else 0.6, la=(25, 10), ra=(25, -10), flip=-1))
    wreath(ctx, x + 90*s/0.4, y + 330*s, s)
    ctx.restore()

def s8(ctx, t):  # newlyweds carried through the city in a cage on a live elephant 22.9-25.4
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.9)/2.5)), 540, 1050, t, 1)
    petersburg(ctx, t)
    u = smooth((t - 22.9)/2.5)
    ex = lerp(330, 560, u)
    elephant(ctx, ex, 1460, 0.72, t, walk=t*5)
    # cage on its back
    cb = 1460 - 590*0.72
    if t > 23.9 or True:
        # people inside first, then bars over them
        ctx.save(); ctx.rectangle(ex - 170, cb - 250, 340, 245); ctx.clip()
        couple_heads(ctx, ex, cb - 20, 0.26, t)
        ctx.restore()
        cage(ctx, ex, cb, 0.72)
    for i, x in enumerate((70, 1010)):
        person(ctx, x, 1470, 0.3, (NOBLE2, NOBLE1)[i], dict(look=(1 if x < 500 else -1, -0.5), smile=0.8, la=(160, 30)))
    big_card(ctx, 540, 280, 'В КЛЕТКЕ', 24.02, t, bg=YELLOW, fg=INK, size=80, rot=-0.03)
    big_card(ctx, 540, 470, 'НА СЛОНЕ', 24.6, t, bg=WHITE, fg=INK, size=70, rot=0.03)
    snowfall(ctx, t, 40, 0.7)

def s9(ctx, t):  # hundreds of guests on reindeer and camels 25.4-27.6
    cam(ctx, lerp(1.0, 1.06, smooth((t - 25.4)/2.2)), 540, 1050, t, 1)
    winter_sky(ctx)
    setc(ctx, hexc('#E8C46A')); ctx.rectangle(-200, 760, 1500, 200); ctx.fill()
    setc(ctx, hexc('#F6F1E4'))
    for i in range(16): ctx.rectangle(-180 + i*95, 790, 26, 150); ctx.fill()
    frozen_river(ctx, 960)
    # background crowd of guests
    for i in range(7):
        x = -40 + i*170 + math.sin(t + i)*10
        person(ctx, x, 1250, 0.24, (NOBLE1, NOBLE2, NOBLE3, GUARD)[i % 4], dict(look=(1, 0), run=t*5 + i, smile=0.6))
    u = (t - 25.4)
    kr = back_out((t - 26.4)/0.4) if t > 26.4 else 0
    if kr > 0:
        rx = 380 + u*40
        sled(ctx, rx - 220*kr, 1460, 0.75*kr)
        person(ctx, rx - 230*kr, 1360, 0.26*kr, NOBLE3, dict(look=(1, -0.2), smile=0.9, la=(160, 20)))
        reindeer(ctx, rx + 60*kr, 1460, 0.8*kr, t)
    kc = back_out((t - 26.8)/0.4) if t > 26.8 else 0
    if kc > 0:
        cx = 820 + u*30
        camel(ctx, cx, 1470, 0.6*kc, t)
        person(ctx, cx - 25*kc, 1470 - 440*0.6*kc, 0.24*kc, NOBLE2, dict(look=(1, -0.2), smile=0.9, ra=(160, 20)))
    big_card(ctx, 540, 280, 'СОТНИ ГОСТЕЙ', 25.98, t, bg=WHITE, fg=INK, size=70, rot=-0.03)
    big_card(ctx, 330, 470, 'НА ОЛЕНЯХ', 26.62, t, bg=hexc('#8A5A36'), fg=WHITE, size=56, rot=-0.05)
    big_card(ctx, 770, 600, 'НА ВЕРБЛЮДАХ', 27.0, t, bg=YELLOW, fg=INK, size=52, rot=0.05)
    snowfall(ctx, t, 30, 0.6)

def s10(ctx, t):  # wedding night - on an ice bed, under guard 27.6-30.9
    cam(ctx, lerp(1.0, 1.08, smooth((t - 27.6)/3.3)), 540, 1050, t, 1 + 3*bump(t, 29.46, 0.35))
    sky(ctx, hexc('#1B2440'), hexc('#2E3E66'))
    setc(ctx, hexc('#2A3A5E'))
    for i in range(-6, 16): ctx.rectangle(i*180, -400, 12, 1700); ctx.fill()
    setc(ctx, hexc('#F2E6A0')); circle(ctx, 860, 340, 70); ctx.fill()        # moon through window
    setc(ctx, hexc('#1B2440')); circle(ctx, 890, 320, 60); ctx.fill()
    setc(ctx, hexc('#3A5078')); ctx.rectangle(-800, 1350, 2700, 1100); ctx.fill()
    if t < 29.3:
        ctext(ctx, 540, 1100, '?', 360, YELLOW)
    kb = back_out((t - 29.3)/0.4) if t > 29.3 else 0
    if kb > 0:
        ctx.save(); ctx.translate(540, 1450); ctx.scale(kb, kb); ctx.translate(-540, -1450)
        ice_bed(ctx, 540, 1450, 0.95)
        couple_heads(ctx, 520, 1450 - 260*0.95 - 10, 0.32, t, shiver=1.0, cold=True)
        setc(ctx, ICE); rrect(ctx, 540 - 400, 1450 - 260*0.95 - 40, 820, 170, 40); ctx.fill()   # ice blanket
        setc(ctx, ICEW); rrect(ctx, 540 - 360, 1450 - 260*0.95 - 30, 300, 24, 12); ctx.fill()
        ctx.restore()
    if t > 30.3:
        k = back_out((t - 30.3)/0.35)
        gx = 960
        person(ctx, gx, 1470, 0.36*k, GUARD, dict(look=(-1, 0), brow=0.9, la=(30, 10), ra=(20, -10), flip=-1))
        tricorn(ctx, gx, 1470, 0.36*k, flip=-1)
        halberd(ctx, gx - 65*k, 1470, 0.55*k)
    big_card(ctx, 540, 280, 'ЛЕДЯНАЯ КРОВАТЬ', 29.46, t, bg=ICEW, fg=hexc('#2F4A6B'), size=64, rot=-0.03)
    big_card(ctx, 540, 480, 'ПОД ОХРАНОЙ!', 30.38, t, bg=RED, fg=WHITE, size=66, rot=0.03)
    snowfall(ctx, t, 25, 0.4)

def s11(ctx, t):  # bride trades pearl necklace to guard for a sheepskin coat - both survive 30.9-34.8
    cam(ctx, lerp(1.0, 1.06, smooth((t - 30.9)/3.9)), 540, 1050, t, 1 + 4*bump(t, 34.34, 0.35))
    sky(ctx, hexc('#1B2440'), hexc('#2E3E66'))
    setc(ctx, hexc('#2A3A5E'))
    for i in range(-6, 16): ctx.rectangle(i*180, -400, 12, 1700); ctx.fill()
    setc(ctx, hexc('#3A5078')); ctx.rectangle(-800, 1250, 2700, 1100); ctx.fill()
    saved = t > 33.9
    if not saved:
        # bride (left) offers necklace, guard (right) offers tulup
        bx, gx = 300, 790
        person(ctx, bx, 1460, 0.5, dict(BRIDE, skin=hexc('#B8CFDE')), dict(look=(1, -0.2), brow=0.5, mouth=mtalk(t, 31.0, 33.4), ra=(95, 0), la=(25, 10), sweat=False))
        wreath(ctx, bx, 1460, 0.5)
        person(ctx, gx, 1460, 0.5, GUARD, dict(look=(-1, -0.1), brow=0.3 if t > 33.0 else 0.8, smile=0.7 if t > 33.0 else 0, ra=(95, 0), la=(25, 10), flip=-1))
        tricorn(ctx, gx, 1460, 0.5, flip=-1)
        if t > 32.52:
            hx, hy = hand_pos(gx, 1460, 0.5, 1, (95, 0), -1)
            tulup(ctx, hx - 60, hy + 40, 0.5*back_out((t - 32.52)/0.35), rot=0.1)
        if t > 32.98:   # necklace pops in bride's hand
            hx, hy = hand_pos(bx, 1460, 0.5, 1, (95, 0))
            necklace(ctx, hx - 5, hy + 30, 0.6*back_out((t - 32.98)/0.35))
        # swap arrows
        if t > 33.3:
            k = back_out((t - 33.3)/0.3)
            setc(ctx, YELLOW); ctx.set_line_width(18*k); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(400, 880); ctx.curve_to(480, 800, 600, 800, 680, 880); ctx.stroke()
            ctx.move_to(655, 845); ctx.line_to(685, 890); ctx.line_to(628, 895); ctx.stroke()
    else:
        k = back_out((t - 33.9)/0.4)
        # both wrapped in the tulup, happy
        ctx.save(); ctx.translate(540, 1460); ctx.scale(k, k); ctx.translate(-540, -1460)
        person(ctx, 440, 1460, 0.5, JESTER, dict(look=(0.5, -0.2), smile=1.0, la=(25, 10), ra=(25, -10)))
        jester_hat(ctx, 440, 1460, 0.5, t)
        person(ctx, 640, 1460, 0.5, BRIDE, dict(look=(-0.5, -0.2), smile=1.0, la=(25, 10), ra=(25, -10), flip=-1))
        wreath(ctx, 640, 1460, 0.5)
        tulup(ctx, 540, 1460 - 300*0.5 + 20, 0.8)
        ctx.restore()
        burst(ctx, 540, 900, 160, 1 - clamp((t - 33.9)/0.35), col=YELLOW)
    big_card(ctx, 540, 280, 'ТУЛУП', 32.52, t, bg=hexc('#9A6A3A'), fg=WHITE, size=76, rot=-0.04)
    big_card(ctx, 540, 470, '= ОЖЕРЕЛЬЕ', 33.38, t, bg=WHITE, fg=INK, size=62, rot=0.03)
    big_card(ctx, 540, 660, 'ВЫЖИЛИ!', 34.34, t, bg=GREEN, fg=WHITE, size=80, rot=-0.03)
    snowfall(ctx, t, 25, 0.4)

def confetti(ctx, t, t0):
    rng_ = np.random.default_rng(3)
    cols = (YELLOW, RED, GREEN, ICE, WHITE)
    for i in range(60):
        x0 = rng_.uniform(-50, 1130); sp = rng_.uniform(220, 420); ph = rng_.uniform(0, 6)
        y = -100 + ((t - t0)*sp + rng_.uniform(0, 1900)) % 2000
        setc(ctx, cols[i % 5]); ctx.save(); ctx.translate(x0 + math.sin(t*2 + ph)*30, y); ctx.rotate(t*3 + ph); ctx.rectangle(-12, -7, 24, 14); ctx.fill(); ctx.restore()

def burst(ctx, x, y, r, k, col=YELLOW, n=12):
    if k <= 0: return
    setc(ctx, col); ctx.new_path()
    for i in range(2*n):
        a = i*math.pi/n; rr = r*k*(1 if i % 2 == 0 else 0.5)
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def s12(ctx, t):  # ending 34.8-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 34.8)/2.2)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.75, 0.9, 1.0))
    confetti(ctx, t, 34.8)
    ice_house(ctx, 540, 1100, 0.6, t)
    setc(ctx, SNOW); ctx.rectangle(-800, 1100, 2700, 1400); ctx.fill()
    person(ctx, 300, 1470, 0.42, JESTER, dict(look=(0.5, -0.3), smile=1.0, ra=(170, 10), la=(25, 10)))
    jester_hat(ctx, 300, 1470, 0.42, t)
    person(ctx, 790, 1470, 0.42, BRIDE, dict(look=(-0.5, -0.3), smile=1.0, ra=(170, 10), la=(25, 10), flip=-1))
    wreath(ctx, 790, 1470, 0.42)
    big_card(ctx, 540, 330, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 34.9, t, bg=RED, fg=WHITE, size=60)
    snowfall(ctx, t, 40, 0.7)

SCENES = [(0.0, 6.1, s1), (6.1, 9.3, s2), (9.3, 14.6, s3), (14.6, 16.3, s4), (16.3, 18.6, s5), (18.6, 20.7, s6),
          (20.7, 22.9, s7), (22.9, 25.4, s8), (25.4, 27.6, s9), (27.6, 30.9, s10), (30.9, 34.8, s11),
          (34.8, DUR + 0.1, s12)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
