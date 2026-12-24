exec(open('helpers.py').read())
# ---------- «Рождественское перемирие»: Западный фронт, декабрь 1914 ----------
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

def note_float(ctx, x, y, t, t0, k=0, col=WHITE, s=.55):
    if t < t0: return
    u = (t - t0)*0.6 + k*0.33
    u = u % 1.0
    a = 1 - u
    ctx.save(); ctx.translate(x + 40*math.sin(t*2 + k), y - u*380); ctx.rotate(.2*math.sin(t*3 + k))
    note(ctx, 0, 0, s, col[:3] + (a,)); ctx.restore()


# ---------- «Джингл Беллс из космоса»: Джемини-6, 1965 ----------
TREE = hexc('#2F6B4F'); TREE2 = hexc('#26583F')
SUIT = dict(top=hexc('#E4E7EA'), pants=hexc('#D3D7DC'), shoes=hexc('#3A3D44'), belt=hexc('#8A9099'), collar=hexc('#2F5FA8'), buttons=hexc('#9AA3AE'), hair=hexc('#3A2A20'), brow=hexc('#3A2A20'))
SUIT2 = dict(SUIT, hair=hexc('#1E1B1A'), brow=hexc('#1E1B1A'), skin=hexc('#E2A884'))
SANTA = dict(top=hexc('#D3322B'), pants=hexc('#B32722'), shoes=hexc('#1E1B1A'), belt=hexc('#1E1B1A'), buttons=hexc('#F4F1EA'), collar=hexc('#F4F1EA'), hair=hexc('#F4F1EA'), brow=hexc('#F4F1EA'), beardc=hexc('#F4F1EA'))
CTRL = dict(top=hexc('#F1EFEA'), pants=hexc('#3A4050'), shoes=hexc('#151515'), collar=hexc('#F1EFEA'), belt=hexc('#2A2A30'))
CTRL2 = dict(CTRL, top=hexc('#DCE6EE'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), skin=SKIN2)
CTRL3 = dict(CTRL, hair=hexc('#8F8A84'), brow=hexc('#6A6560'))
VIS1 = dict(top=hexc('#2F6B4F'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'))
VIS2 = dict(kind='dress', top=hexc('#C74B5A'), skirt=hexc('#4C5E7A'), lady=True, hair=hexc('#A06A3A'), shoes=hexc('#2A1E16'))
VIS3 = dict(top=hexc('#E0A43A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), skin=SKIN2)

def helmet(ctx, x, y, s, col=hexc('#F4F5F7')):  # open-face pressure helmet around the head
    hx, hy = x, y - 680*s
    ctx.save(); setc(ctx, col); ctx.set_line_width(46*s); ctx.new_path()
    ctx.arc(hx, hy, 168*s, math.radians(150), math.radians(390)); ctx.stroke()
    setc(ctx, hexc('#2F5FA8')); ctx.set_line_width(10*s); ctx.new_path(); ctx.arc(hx, hy, 192*s, math.radians(200), math.radians(340)); ctx.stroke()
    ctx.restore()

def astro(ctx, x, y, s, pose, outfit=SUIT, hel=True, tag=None):
    person(ctx, x, y, s, outfit, pose)
    if hel: helmet(ctx, x, y, s)
    setc(ctx, hexc('#B32722')); rrect(ctx, x - 70*s, y - 470*s, 46*s, 30*s, 4*s); ctx.fill()  # flag patch
    setc(ctx, hexc('#2F5FA8')); rrect(ctx, x + 24*s, y - 470*s, 46*s, 30*s, 4*s); ctx.fill()

def santa(ctx, x, y, s, pose):
    d = dict(beard=70, smile=.6); d.update(pose)
    person(ctx, x, y, s, SANTA, d)
    hy = y - 680*s
    setc(ctx, hexc('#D3322B')); ctx.new_path(); ctx.move_to(x - 130*s, hy - 70*s); ctx.curve_to(x - 60*s, hy - 260*s, x + 120*s, hy - 280*s, x + 210*s, hy - 160*s)
    ctx.line_to(x + 130*s, hy - 70*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F4F1EA')); rrect(ctx, x - 145*s, hy - 100*s, 290*s, 48*s, 24*s); ctx.fill(); circle(ctx, x + 215*s, hy - 160*s, 30*s); ctx.fill()

def reindeer(ctx, x, y, s, t, k=0):
    ctx.save(); ctx.translate(x, y + 10*math.sin(t*6 + k)); ctx.scale(s, s)
    c = hexc('#8A5A36'); d = hexc('#5E3A22')
    for i, lx in enumerate((-70, -40, 50, 80)):
        sw = math.sin(t*9 + i*1.6 + k)*25
        setc(ctx, d if i % 2 else c); ctx.save(); ctx.translate(lx, -60); ctx.rotate(sw/90); rrect(ctx, -10, 0, 20, 90, 8); ctx.fill(); ctx.restore()
    setc(ctx, c); ellipse(ctx, 0, -80, 110, 48); ctx.fill()
    ctx.move_to(70, -100); ctx.line_to(110, -170); ctx.line_to(140, -160); ctx.line_to(110, -80); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(130, -175); ctx.rotate(.3); rrect(ctx, -20, -22, 80, 44, 20); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#F4F1EA')); ellipse(ctx, -100, -95, 18, 14); ctx.fill()
    setc(ctx, hexc('#6E4A2E')); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-8, 14):
        ctx.move_to(120 + dx, -195); ctx.line_to(105 + dx, -260); ctx.move_to(110 + dx, -232); ctx.line_to(85 + dx, -250); ctx.move_to(108 + dx, -245); ctx.line_to(130 + dx, -268)
    ctx.stroke()
    setc(ctx, hexc('#141414')); circle(ctx, 138, -184, 6); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, 50, -120, 60, 16, 6); ctx.fill()
    ctx.restore()

def sleigh_team(ctx, x, y, s, t, pose=None, n=8):  # sleigh with pilot, 8 reindeer in pairs in front (to the right)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C9A040')); ctx.set_line_width(5)
    ctx.move_to(170, -150); ctx.line_to(170 + (n//2)*230 - 80, -120); ctx.stroke()
    for i in range(n//2):
        for j in range(2):
            reindeer(ctx, 330 + i*230 + j*40, -40 - j*50, .8 - j*.06, t, i*1.3 + j)
    santa(ctx, -10, -40, .42, pose or dict(look=(1, 0), la=(60, 40), ra=(160, 20)))
    setc(ctx, hexc('#B32722')); ctx.new_path(); ctx.move_to(-200, -190); ctx.line_to(140, -190); ctx.curve_to(200, -190, 210, -120, 180, -40)
    ctx.line_to(-170, -40); ctx.curve_to(-220, -60, -240, -150, -200, -190); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.set_line_width(14); ctx.move_to(-220, 20); ctx.line_to(200, 20); ctx.curve_to(260, 20, 260, -30, 230, -40); ctx.stroke()
    ctx.move_to(-120, -40); ctx.line_to(-120, 20); ctx.move_to(100, -40); ctx.line_to(100, 20); ctx.stroke()
    setc(ctx, GOLD); ctx.rectangle(-200, -170, 340, 14); ctx.fill()
    ctx.restore()

def space_bg(ctx, t, earth=True, ey=1900, er=1100):
    sky(ctx, hexc('#0E1630'), hexc('#23305A'))
    for k in range(70):
        x = (k*277) % 1500 - 200; y = (k*131) % 2600 - 400
        setc(ctx, (1, 1, .95, .5 + .4*math.sin(t*2 + k))); circle(ctx, x, y, 2 + (k % 3)*1.3); ctx.fill()
    if earth: planet(ctx, 540, ey, er, t)

def planet(ctx, x, y, r, t):
    g = cairo.RadialGradient(x, y, r*.9, x, y, r*1.12); g.add_color_stop_rgba(0, .5, .8, 1, .55); g.add_color_stop_rgba(1, .5, .8, 1, 0)
    ctx.set_source(g); circle(ctx, x, y, r*1.12); ctx.fill()
    setc(ctx, hexc('#2E6FB0')); circle(ctx, x, y, r); ctx.fill()
    ctx.save(); circle(ctx, x, y, r); ctx.clip()
    off = t*14
    setc(ctx, hexc('#4FA36B'))
    for (cx, cy, rx, ry) in ((-420, -880, 260, 120), (-60, -960, 200, 90), (330, -860, 300, 140), (620, -980, 180, 80), (-700, -940, 160, 70), (120, -760, 140, 60)):
        ellipse(ctx, x + ((cx + off + 1400) % 2200) - 1100, y + cy*r/1100, rx, ry); ctx.fill()
    setc(ctx, (1, 1, 1, .55))
    for k in range(7): ellipse(ctx, x + ((k*330 + off*1.6) % 2400) - 1200, y - r + 80 + (k*53) % 160, 140, 22); ctx.fill()
    ctx.restore()

def capsule(ctx, x, y, s, rot=0.0, win=True):  # Gemini: black cone + white adapter, nose to the right
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F1F2F4')); ctx.move_to(-420, -170); ctx.line_to(-170, -110); ctx.line_to(-170, 110); ctx.line_to(-420, 170); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9CDD3')); ctx.rectangle(-420, -170, 30, 340); ctx.fill()
    setc(ctx, hexc('#2A2D33')); ctx.move_to(-170, -110); ctx.line_to(120, -60); ctx.line_to(120, 60); ctx.line_to(-170, 110); ctx.close_path(); ctx.fill()
    ctx.rectangle(120, -45, 120, 90); ctx.fill()
    setc(ctx, hexc('#3A3E46')); ctx.rectangle(240, -36, 60, 72); ctx.fill()
    for k in range(5): setc(ctx, hexc('#3A3E46')); ctx.rectangle(-150 + k*55, -95 + k*7, 6, 190 - k*14); ctx.fill()
    if win:
        setc(ctx, hexc('#F2D27A')); ctx.move_to(-60, -82); ctx.line_to(40, -66); ctx.line_to(40, -30); ctx.line_to(-60, -36); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B32722')); ctx.rectangle(-330, -60, 70, 44); ctx.fill()
    setc(ctx, hexc('#2F5FA8')); ctx.rectangle(-330, -60, 30, 22); ctx.fill()
    ctx.restore()

def harmonica(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#C9CDD3')); rrect(ctx, -110, -40, 220, 80, 14); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-110, -10, 220, 20); ctx.fill()
    setc(ctx, hexc('#2A2D33'))
    for k in range(8): rrect(ctx, -96 + k*25, -6, 16, 12, 3); ctx.fill()
    setc(ctx, hexc('#E9ECEF')); ctx.rectangle(-100, -32, 200, 10); ctx.fill()
    ctx.restore()

def bells(ctx, x, y, s, t=0.0, shake=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(shake*.25*math.sin(t*30)); ctx.scale(s, s)
    setc(ctx, hexc('#8E3B36')); rrect(ctx, -12, -120, 24, 140, 8); ctx.fill()
    setc(ctx, hexc('#2F6B4F')); ctx.rectangle(-60, -150, 120, 30); ctx.fill()
    for (bx, by) in ((-70, -40), (70, -40), (-40, 40), (40, 40), (0, -100)):
        setc(ctx, GOLD); circle(ctx, bx, by, 34); ctx.fill()
        setc(ctx, hexc('#F4D77A')); circle(ctx, bx - 10, by - 10, 10); ctx.fill()
        setc(ctx, hexc('#5A3A10')); ctx.rectangle(bx - 16, by + 6, 32, 6); ctx.fill()
    ctx.restore()

def mic(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2A2D33')); rrect(ctx, -18, -50, 36, 70, 14); ctx.fill()
    setc(ctx, hexc('#55606E')); ctx.set_line_width(8); ctx.move_to(0, 20); ctx.curve_to(0, 80, -60, 80, -70, 140); ctx.stroke()
    ctx.restore()

def cabin(ctx):  # Gemini cockpit interior
    setc(ctx, hexc('#4A5060')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#3A3F4C')); ctx.rectangle(-800, 1150, 2700, 1300); ctx.fill()
    for wx in (300, 780):  # two hatch windows with space & earth
        ctx.save(); ctx.translate(wx, 520)
        ctx.new_path(); ctx.move_to(-170, -150); ctx.line_to(170, -110); ctx.line_to(150, 150); ctx.line_to(-150, 150); ctx.close_path()
        ctx.save(); ctx.clip(); setc(ctx, hexc('#0E1630')); ctx.paint()
        setc(ctx, hexc('#2E6FB0')); circle(ctx, 0, 700, 640); ctx.fill(); setc(ctx, hexc('#4FA36B')); ellipse(ctx, -60, 90, 120, 40); ctx.fill()
        setc(ctx, (1, 1, 1, .8)); circle(ctx, -90, -60, 3); ctx.fill(); circle(ctx, 70, -20, 2.5); ctx.fill()
        ctx.restore()
        setc(ctx, hexc('#2A2D33')); ctx.set_line_width(26); ctx.move_to(-170, -150); ctx.line_to(170, -110); ctx.line_to(150, 150); ctx.line_to(-150, 150); ctx.close_path(); ctx.stroke()
        ctx.restore()
    setc(ctx, hexc('#2A2D33')); rrect(ctx, -100, 760, 1280, 300, 30); ctx.fill()  # instrument panel
    for k in range(12):
        cx = 60 + k*90
        setc(ctx, hexc('#E9ECEF')); circle(ctx, cx, 850, 30); ctx.fill()
        setc(ctx, hexc('#D9483B')); ctx.set_line_width(5); ctx.move_to(cx, 850); ctx.line_to(cx + 20*math.cos(k), 850 - 20*abs(math.sin(k))); ctx.stroke()
        setc(ctx, (GREEN, YELLOW, RED)[k % 3]); circle(ctx, cx, 960, 12); ctx.fill()

def console_room(ctx, t, red=False):
    setc(ctx, hexc('#3E4A5A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#1E2633')); rrect(ctx, 40, 160, 1000, 560, 20); ctx.fill()  # big wall map
    setc(ctx, hexc('#2E6FB0')); rrect(ctx, 70, 190, 940, 500, 14); ctx.fill()
    setc(ctx, hexc('#4FA36B'))
    for (cx, cy, rx, ry) in ((230, 360, 120, 90), (300, 560, 60, 100), (560, 340, 80, 60), (600, 520, 70, 110), (820, 380, 150, 80), (880, 590, 60, 40)):
        ellipse(ctx, cx, cy, rx, ry); ctx.fill()
    setc(ctx, YELLOW); ctx.set_line_width(6); ctx.new_path()
    for k in range(60):
        px = 70 + k*940/59; py = 440 + 150*math.sin(k/59*2*math.pi*1.5)
        (ctx.move_to if k == 0 else ctx.line_to)(px, py)
    ctx.stroke()
    u = (t*0.15) % 1; px = 70 + u*940; py = 440 + 150*math.sin(u*2*math.pi*1.5)
    setc(ctx, RED if red else WHITE); circle(ctx, px, py, 16); ctx.fill()
    setc(ctx, hexc('#6E7A8A')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()

def console(ctx, x, y, w, t):
    setc(ctx, hexc('#C9CDD3')); ctx.move_to(x, y); ctx.line_to(x + w, y); ctx.line_to(x + w + 30, y + 220); ctx.line_to(x - 30, y + 220); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2D33')); rrect(ctx, x + 20, y - 170, w - 40, 160, 10); ctx.fill()
    setc(ctx, hexc('#7FE0A0', .9))
    for k in range(4): ctx.rectangle(x + 40, y - 150 + k*34, (w - 80)*(.4 + .5*abs(math.sin(t*2 + k + x))), 10); ctx.fill()
    for k in range(int(w//50)):
        setc(ctx, (GREEN, YELLOW, RED, WHITE)[k % 4]); circle(ctx, x + 30 + k*50, y + 40, 10); ctx.fill()

def calendar(ctx, x, y, s, rot, top='ДЕКАБРЬ', num='16'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -190, -200, 400, 430, 20); ctx.fill()
    setc(ctx, hexc('#F6F2E8')); rrect(ctx, -200, -210, 400, 430, 20); ctx.fill()
    setc(ctx, RED); rrect(ctx, -200, -210, 400, 110, 20); ctx.fill(); ctx.rectangle(-200, -140, 400, 40); ctx.fill()
    ctext(ctx, 0, -135, top, 56, WHITE)
    ctext(ctx, 0, 140, num, 210, INK)
    ctx.restore()

def xtree(ctx, x, base, s, t):
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(x - 18*s, base - 60*s, 36*s, 60*s); ctx.fill()
    for k, (w, h) in enumerate(((170, 170), (130, 150), (90, 130))):
        yb = base - 50*s - k*100*s
        setc(ctx, (TREE, TREE2, TREE)[k]); ctx.move_to(x - w*s, yb); ctx.line_to(x, yb - h*s - 40*s); ctx.line_to(x + w*s, yb); ctx.close_path(); ctx.fill()
    for k in range(9):
        a = k*2.1; rx = x + math.sin(a)*90*s*(1 - (k % 3)/4); ry = base - 90*s - (k*37 % 260)*s
        setc(ctx, (RED, YELLOW, WHITE)[k % 3]); circle(ctx, rx, ry, (10 + 3*math.sin(t*4 + k))*s); ctx.fill()
    setc(ctx, YELLOW); star(ctx, x, base - 400*s, 34*s); ctx.fill()

def museum_case(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#4A3A30')); ctx.rectangle(-260, 0, 520, 380); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(-240, -10, 480, 30); ctx.fill()
    harmonica(ctx, -100, -60, .85, -.1); bells(ctx, 130, -60, .75)
    setc(ctx, (0.75, 0.9, 1, .22)); ctx.rectangle(-250, -300, 500, 300); ctx.fill()
    setc(ctx, (1, 1, 1, .6)); ctx.set_line_width(6); ctx.rectangle(-250, -300, 500, 300); ctx.stroke()
    ctx.move_to(-200, -270); ctx.line_to(-120, -170); ctx.stroke()
    setc(ctx, hexc('#F6F2E8')); rrect(ctx, -170, 90, 340, 110, 10); ctx.fill()
    setc(ctx, hexc('#8C7E66'))
    for k in range(3): ctx.rectangle(-140, 112 + k*28, (280, 220, 250)[k], 12); ctx.fill()
    ctx.restore()

def gantry_launch(ctx, t, t0):
    sky(ctx, hexc('#7FB2D9'), hexc('#F3E3BE'))
    setc(ctx, hexc('#C9B78A')); ctx.rectangle(-800, 1450, 2700, 1000); ctx.fill()
    setc(ctx, hexc('#B33A2E')); ctx.set_line_width(14)
    for k in range(10): ctx.move_to(780, 1450 - k*110); ctx.line_to(900, 1450 - (k + 1)*110); ctx.move_to(900, 1450 - k*110); ctx.line_to(780, 1450 - (k + 1)*110)
    ctx.stroke(); ctx.rectangle(770, 350, 24, 1100); ctx.fill(); ctx.rectangle(886, 350, 24, 1100); ctx.fill()
    up = max(0, t - t0)**2*120
    ctx.save(); ctx.translate(0, -up)
    if t > t0 - .6:  # exhaust
        for k in range(9):
            u = ((t*2.5 + k/9) % 1)
            setc(ctx, (1, .75 - .4*u, .3, 1 - u)); circle(ctx, 540 + 40*math.sin(k*2.3 + t*7), 1470 + u*260, 60 + 90*u); ctx.fill()
    setc(ctx, hexc('#ECEDEF')); rrect(ctx, 470, 560, 140, 900, 20); ctx.fill()  # Titan II
    setc(ctx, hexc('#2A2D33'))
    for yy in (700, 1000, 1300): ctx.rectangle(470, yy, 140, 26); ctx.fill()
    ctext(ctx, 540, 940, 'USA', 40, hexc('#2A2D33'))
    setc(ctx, hexc('#F1F2F4')); ctx.move_to(470, 560); ctx.line_to(610, 560); ctx.line_to(590, 470); ctx.line_to(490, 470); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2D33')); ctx.move_to(490, 470); ctx.line_to(590, 470); ctx.line_to(565, 330); ctx.line_to(515, 330); ctx.close_path(); ctx.fill()
    ctx.rectangle(522, 270, 36, 60); ctx.fill()
    ctx.restore()
    for k in range(6):
        setc(ctx, (.93, .93, .95, .9)); circle(ctx, 540 + (k - 2.5)*170, 1480 + 30*math.sin(k), 120 + 20*math.sin(t*2 + k)); ctx.fill()
