# ---------- «Рядовой медведь»: Войтек, 2-й Польский корпус, 1942–1963 ----------
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
BROWN = hexc('#7A4E2E'); BROWN2 = hexc('#5E3A22'); MUZ = hexc('#C99A6A')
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

def boom_fx(ctx, x, y, k, r=110):
    if k <= 0 or k >= 1: return
    a = 1 - k
    setc(ctx, (0.6, 0.58, 0.55, 0.75*a))
    for (dx, dy, rr) in ((0, -20, 1), (60, -60, 0.8), (-60, -50, 0.75), (10, -110, 0.7)):
        circle(ctx, x + dx*(0.5 + k), y + dy*(0.5 + k), r*rr*(0.5 + k)); ctx.fill()
    if k < 0.4:
        b = 1 - k/0.4
        setc(ctx, (1, 0.8, 0.25, b)); circle(ctx, x, y, r*(0.5 + k)); ctx.fill()
        setc(ctx, (1, 0.45, 0.1, b)); circle(ctx, x, y, r*0.6*(0.5 + k)); ctx.fill()

def bowler(ctx, x, y, s, col=hexc('#3A2A20')):
    hx, hy = x, y - 680*s
    setc(ctx, col); ellipse(ctx, hx, hy - 110*s, 165*s, 28*s); ctx.fill()
    ctx.new_path(); ctx.arc(hx, hy - 112*s, 118*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()


def flatcap(ctx, x, y, s, col=hexc('#5B5A63')):
    hx, hy = x, y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(hx, hy - 95*s, 132*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ellipse(ctx, hx + 90*s, hy - 95*s, 90*s, 22*s); ctx.fill()


def bulb(ctx, x, y, s, t, t_in):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k*s, k*s)
    setc(ctx, (1, 0.9, 0.4, 0.35)); circle(ctx, 0, 0, 120 + 10*math.sin(t*10)); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 0, 0, 75); ctx.fill()
    setc(ctx, hexc('#8A8A90')); rrect(ctx, -34, 60, 68, 50, 8); ctx.fill()
    setc(ctx, YELLOW); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a in range(8):
        aa = a*math.pi/4; ctx.move_to(math.cos(aa)*140, math.sin(aa)*140); ctx.line_to(math.cos(aa)*175, math.sin(aa)*175); ctx.stroke()
    ctx.restore()


def qmark(ctx, x, y, size, t, t_in):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctext(ctx, 0, 0, '?', size, YELLOW); ctx.restore()


def stamp(ctx, x, y, s, k):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); rrect(ctx, -30, -200 - 140*k, 60, 130, 20); ctx.fill(); ellipse(ctx, 0, -210 - 140*k, 60, 40); ctx.fill()
    setc(ctx, hexc('#2A2A30')); rrect(ctx, -80, -80 - 140*k, 160, 70, 10); ctx.fill()
    ctx.restore()


# ---------- cast ----------
KHAKI = hexc('#8A7B4E'); KHAKI2 = hexc('#6E6340'); OLIVE = hexc('#5F6B45'); OLIVE2 = hexc('#4A5436')
WOOD = hexc('#B98A52'); WOOD2 = hexc('#8F6638'); SAND = hexc('#E2C48E'); SAND2 = hexc('#CFAE76')
SOL1 = dict(top=KHAKI, pants=KHAKI2, shoes=hexc('#2A1E16'), belt=hexc('#4A3420'), buttons=GOLD, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
SOL2 = dict(top=hexc('#7E7448'), pants=KHAKI2, shoes=hexc('#2A1E16'), belt=hexc('#4A3420'), buttons=GOLD, beardc=HAIR)
SOL3 = dict(top=hexc('#94865A'), pants=hexc('#746A46'), shoes=hexc('#2A1E16'), belt=hexc('#4A3420'), buttons=GOLD, skin=SKIN2, hair=hexc('#3A2A20'))
CLERK = dict(top=OLIVE, pants=OLIVE2, shoes=hexc('#2A1E16'), belt=hexc('#4A3420'), buttons=GOLD, hair=hexc('#8A8078'), brow=hexc('#6A6058'), beardc=hexc('#8A8078'))
SAILOR = dict(top=hexc('#26365A'), pants=hexc('#26365A'), shoes=hexc('#111111'), buttons=GOLD)
OLD1 = dict(top=hexc('#5A5E78'), pants=hexc('#3A3A44'), shoes=hexc('#151515'), buttons=hexc('#C9C0AC'), hair=hexc('#C9C4BC'), brow=hexc('#9A948A'), beardc=hexc('#C9C4BC'))
OLD2 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), buttons=GOLD, hair=hexc('#A8A299'), brow=hexc('#7A746A'), beardc=hexc('#A8A299'))
SALUTE = (130, 82); BSALUTE = (142, 68)

def hand_pos(x, y, s, ang, side, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130
    hy = -260 + (-262 + math.cos(a1)*140 + math.cos(a2)*130)
    return x + hx*s*flip, y + hy*s

def helmet(ctx, hx, hy, s):
    setc(ctx, OLIVE2); ellipse(ctx, hx, hy - 78*s, 178*s, 30*s); ctx.fill()
    setc(ctx, OLIVE); ctx.new_path(); ctx.save(); ctx.translate(hx, hy - 82*s); ctx.scale(128*s, 88*s); ctx.arc(0, 0, 1, math.pi, 2*math.pi); ctx.close_path(); ctx.restore(); ctx.fill()

def sidecap(ctx, hx, hy, s, w=1.0):
    """forage cap with a white-red cockade"""
    ctx.save(); ctx.translate(hx, hy - 96*s); ctx.rotate(-0.08); ctx.scale(s*w, s)
    setc(ctx, KHAKI2); ctx.move_to(-128, 20); ctx.curve_to(-110, -60, -40, -92, 10, -96); ctx.curve_to(60, -88, 112, -50, 128, 20); ctx.close_path(); ctx.fill()
    setc(ctx, KHAKI); ctx.move_to(-130, 24); ctx.line_to(130, 24); ctx.line_to(122, -14); ctx.curve_to(40, -34, -40, -34, -122, -14); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(-20, -40, 40, 18); ctx.fill(); setc(ctx, RED); ctx.rectangle(-20, -22, 40, 18); ctx.fill()
    ctx.restore()

def soldier(ctx, x, y, s, o, pose, hat='cap'):
    person(ctx, x, y, s, o, pose)
    if hat == 'cap': sidecap(ctx, x, y - 680*s, s)
    elif hat == 'helmet': helmet(ctx, x, y - 680*s, s)
    f = (pose or {}).get('flip', 1)
    for side, k in ((-1, 'la'), (1, 'ra')):      # saluting hand in front of the temple
        if (pose or {}).get(k) == SALUTE:
            a1 = math.radians(130); ex = x + side*(108 + math.sin(a1)*140)*s*f; ey = y + (-522 + math.cos(a1)*140)*s
            hx, hy = x + side*112*s*f, y - 738*s
            setc(ctx, o['top']); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(60*s); ctx.move_to(ex, ey); ctx.line_to(lerp(ex, hx, 0.75), lerp(ey, hy, 0.75)); ctx.stroke()
            setc(ctx, o.get('skin', SKIN)); circle(ctx, hx, hy, 32*s); ctx.fill()

def vbear(ctx, x, y, s, pose=None, cap=None):
    d = dict(collar=False); d.update(pose or {})
    bear(ctx, x, y, s, d)
    if cap:
        hx, hy = bear_head_c(x, y, s, d.get('sit', False))
        if cap == 'cap': sidecap(ctx, hx, hy - 10*s, s, 0.72)
        else: helmet(ctx, hx, hy - 34*s, s*0.8)
    if d.get('ra') == BSALUTE:
        hx, hy = bear_head_c(x, y, s, d.get('sit', False)); sy = hy + 150*s; a1 = math.radians(142)
        ex, ey = x + (130 + math.sin(a1)*120)*s, sy + math.cos(a1)*120*s
        px, py = x + 124*s, hy - 66*s
        setc(ctx, BROWN); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(80*s); ctx.move_to(ex, ey); ctx.line_to(lerp(ex, px, 0.6), lerp(ey, py, 0.6)); ctx.stroke()
        setc(ctx, BROWN2); circle(ctx, px, py, 46*s); ctx.fill()

def crate(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, WOOD); rrect(ctx, -170, -95, 340, 190, 8); ctx.fill()
    setc(ctx, WOOD2)
    for yy in (-36, 28): ctx.rectangle(-170, yy, 340, 8); ctx.fill()
    ctx.rectangle(-150, -95, 26, 190); ctx.fill(); ctx.rectangle(124, -95, 26, 190); ctx.fill()
    ctext(ctx, 0, 18, 'СНАРЯДЫ', 40, hexc('#3A2A1F'))
    ctx.restore()

def bear_crate(ctx, x, y, s, t, pose=None, cap=None):
    d = dict(la=(22, -18), ra=(22, -18)); d.update(pose or {})
    vbear(ctx, x, y, s, d, cap)
    cy = y - 275*s
    crate(ctx, x, cy, s*1.02)
    for side in (-1, 1):
        setc(ctx, BROWN2); circle(ctx, x + side*176*s, cy + 20*s, 46*s); ctx.fill()

def shell(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, GOLD); rrect(ctx, -42, -40, 84, 190, 8); ctx.fill()
    setc(ctx, hexc('#8A6A24')); ctx.rectangle(-48, 136, 96, 18); ctx.fill()
    setc(ctx, hexc('#5E6E84')); ctx.move_to(-42, -40); ctx.curve_to(-42, -130, -14, -180, 0, -200); ctx.curve_to(14, -180, 42, -130, 42, -40); ctx.close_path(); ctx.fill()
    setc(ctx, RED); ctx.rectangle(-42, -56, 84, 16); ctx.fill()
    ctx.restore()

def bottle(ctx, x, y, s, rot=0.0, level=1.0):
    """mouth of the bottle at (x,y); body extends away along +y before rotation"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#F3C9A0')); rrect(ctx, -14, -26, 28, 40, 12); ctx.fill()
    setc(ctx, hexc('#CFE6E2')); rrect(ctx, -20, 6, 40, 90, 10); ctx.fill(); rrect(ctx, -52, 80, 104, 230, 26); ctx.fill()
    setc(ctx, hexc('#FFFBEF')); rrect(ctx, -42, 300 - 205*level, 84, 205*level, 20); ctx.fill()
    ctx.restore()

def mug(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C9D6DA')); ctx.set_line_width(20); ctx.new_sub_path(); ctx.arc(72, 0, 42, -math.pi/2, math.pi/2); ctx.stroke()
    setc(ctx, YELLOW); rrect(ctx, -70, -80, 140, 160, 14); ctx.fill()
    setc(ctx, hexc('#DDA020'))
    for dx in (-40, 0, 40): rrect(ctx, dx - 8, -50, 16, 115, 8); ctx.fill()
    setc(ctx, WHITE)
    for dx, r in ((-54, 28), (-18, 36), (24, 34), (56, 26)): circle(ctx, dx, -84, r); ctx.fill()
    ctx.restore()

def truck(ctx, x, y, s, t=0.0):
    """army truck facing right, wheels on y"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, OLIVE2); ctx.rectangle(-420, -150, 820, 60); ctx.fill()
    setc(ctx, hexc('#B8A878')); ctx.new_path(); ctx.move_to(-420, -150); ctx.line_to(-420, -400); ctx.curve_to(-420, -450, 90, -450, 90, -400); ctx.line_to(90, -150); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#A09064'))
    for k in range(4): ctx.rectangle(-330 + k*110, -436, 10, 286); ctx.fill()
    setc(ctx, OLIVE); rrect(ctx, 110, -370, 170, 240, 16); ctx.fill(); rrect(ctx, 250, -230, 180, 120, 20); ctx.fill()
    setc(ctx, hexc('#9FC6DC')); rrect(ctx, 150, -340, 105, 95, 10); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(150, -210, 60, 20); ctx.fill(); setc(ctx, RED); ctx.rectangle(150, -190, 60, 20); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 420, -170, 18); ctx.fill()
    for wx in (-290, -120, 310):
        setc(ctx, hexc('#1E1B1A')); circle(ctx, wx, -70, 70); ctx.fill()
        setc(ctx, hexc('#8A8A80')); circle(ctx, wx, -70, 32); ctx.fill()
        setc(ctx, hexc('#4A4A44'))
        for k in range(5): a = t*10 + k*2*math.pi/5; circle(ctx, wx + math.cos(a)*19, -70 + math.sin(a)*19, 5); ctx.fill()
    ctx.restore()

def peaks(ctx, y, col, pts):
    setc(ctx, col); ctx.new_path(); ctx.move_to(-800, y + 10)
    for px, py in pts: ctx.line_to(px, py)
    ctx.line_to(1900, y + 10); ctx.close_path(); ctx.fill()

def iran_bg(ctx, t):
    sky(ctx, hexc('#7FB6D6'), hexc('#FBE3B0'))
    setc(ctx, (1, 0.93, 0.6, 0.9)); circle(ctx, 850, 420, 80); ctx.fill()
    peaks(ctx, 1100, hexc('#B99A8C'), ((-500, 760), (-200, 900), (80, 560), (330, 820), (560, 640), (830, 880), (1100, 680), (1500, 850)))
    setc(ctx, hexc('#F4EEE4')); ctx.move_to(80, 560); ctx.line_to(22, 630); ctx.line_to(60, 618); ctx.line_to(90, 648); ctx.line_to(118, 612); ctx.line_to(148, 632); ctx.close_path(); ctx.fill()
    ctx.move_to(560, 640); ctx.line_to(512, 682); ctx.line_to(550, 676); ctx.line_to(580, 694); ctx.line_to(622, 697); ctx.close_path(); ctx.fill()
    peaks(ctx, 1200, hexc('#A88468'), ((-500, 1000), (-100, 900), (250, 1060), (600, 930), (950, 1060), (1300, 900), (1600, 1030)))
    setc(ctx, SAND); ctx.rectangle(-800, 1180, 2700, 1400); ctx.fill()
    setc(ctx, SAND2)
    for i in range(40): ellipse(ctx, -500 + (i*337) % 2000, 1230 + (i*97) % 800, 46, 10); ctx.fill()

def tent(ctx, x, y, s, col=hexc('#B8A878')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-260, 0); ctx.line_to(0, -330); ctx.line_to(260, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5A4E34')); ctx.move_to(-70, 0); ctx.line_to(0, -260); ctx.line_to(70, 0); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD2); ctx.rectangle(-5, -370, 10, 50); ctx.fill()
    ctx.restore()

def camp_bg(ctx, t, evening=False):
    if evening: sky(ctx, hexc('#E39A6A'), hexc('#F8DCA0'))
    else: sky(ctx, hexc('#8CC3DC'), hexc('#F8E6BC'))
    peaks(ctx, 1150, hexc('#C0A08C'), ((-400, 900), (0, 780), (300, 960), (700, 800), (1100, 950), (1500, 800)))
    setc(ctx, SAND); ctx.rectangle(-800, 1130, 2700, 1400); ctx.fill()
    for x, s in ((60, 0.9), (1010, 1.0), (540, 0.75)): tent(ctx, x, 1200, s)
    setc(ctx, WOOD2); ctx.rectangle(770, 560, 14, 640); ctx.fill()
    w = math.sin(t*4)*8
    setc(ctx, WHITE); ctx.move_to(784, 570); ctx.line_to(960, 570 + w); ctx.line_to(960, 620 + w); ctx.line_to(784, 620); ctx.close_path(); ctx.fill()
    setc(ctx, RED); ctx.move_to(784, 620); ctx.line_to(960, 620 + w); ctx.line_to(960, 670 + w); ctx.line_to(784, 670); ctx.close_path(); ctx.fill()
    setc(ctx, SAND2)
    for i in range(30): ellipse(ctx, -500 + (i*337) % 2000, 1260 + (i*97) % 700, 46, 10); ctx.fill()

def office_bg(ctx):
    setc(ctx, hexc('#8C9A78')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7C8A69')); ctx.rectangle(-800, 1000, 2700, 320); ctx.fill()
    setc(ctx, hexc('#6A7758')); ctx.rectangle(-800, 990, 2700, 14); ctx.fill()
    setc(ctx, WOOD2); rrect(ctx, 60, 470, 300, 360, 8); ctx.fill()          # map board
    setc(ctx, hexc('#BFD9E4')); ctx.rectangle(80, 490, 260, 320); ctx.fill()
    setc(ctx, hexc('#D9C08E')); ctx.move_to(130, 500); ctx.line_to(220, 520); ctx.line_to(250, 620); ctx.line_to(310, 700); ctx.line_to(290, 760); ctx.line_to(240, 690); ctx.line_to(170, 600); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, 760, 470, 260, 330, 8); ctx.fill()   # poster
    setc(ctx, RED); ctx.rectangle(780, 640, 220, 70); ctx.fill(); setc(ctx, WHITE); ctx.rectangle(780, 570, 220, 70); ctx.fill()
    ctext(ctx, 890, 545, 'АРМИЯ', 44, INK); ctext(ctx, 890, 770, 'ПРИЗЫВ', 44, INK)
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1310, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#7A5636'))
    for i in range(-8, 22): ctx.rectangle(i*130, 1310, 8, 1200); ctx.fill()

def desk(ctx, x0, x1, y, h):
    setc(ctx, hexc('#6A4428')); ctx.rectangle(x0 + 20, y, x1 - x0 - 40, h); ctx.fill()
    setc(ctx, hexc('#5A3820')); ctx.rectangle((x0 + x1)/2 - 110, y + 60, 220, 60); ctx.fill()
    setc(ctx, GOLD); circle(ctx, (x0 + x1)/2, y + 90, 10); ctx.fill()
    setc(ctx, hexc('#8A5A36')); rrect(ctx, x0, y - 20, x1 - x0, 40, 10); ctx.fill()

def troopship(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y + math.sin(t*1.8)*5); ctx.scale(s, s)
    for i, fx in enumerate((-110, 110)):
        k = (t*0.5 + i*0.5) % 1
        setc(ctx, (0.4, 0.4, 0.43, 0.5*(1 - k))); circle(ctx, fx - 90*k, -520 - 130*k, 40 + 40*k); ctx.fill()
        setc(ctx, hexc('#C9A24A')); rrect(ctx, fx - 45, -480, 90, 190, 10); ctx.fill()
        setc(ctx, hexc('#2A2A2A')); ctx.rectangle(fx - 45, -480, 90, 34); ctx.fill()
    setc(ctx, hexc('#E9E4D6')); ctx.rectangle(-270, -320, 540, 80); ctx.fill(); ctx.rectangle(-340, -240, 680, 80); ctx.fill()
    setc(ctx, hexc('#4A6E7A'))
    for i in range(9): circle(ctx, -240 + i*60, -280, 13); ctx.fill()
    for i in range(11): circle(ctx, -300 + i*60, -200, 13); ctx.fill()
    setc(ctx, hexc('#5E6E7C')); ctx.move_to(-520, -170); ctx.line_to(540, -170); ctx.line_to(460, 60); ctx.line_to(-460, 60); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.move_to(-475, 20); ctx.line_to(475, 20); ctx.line_to(460, 60); ctx.line_to(-460, 60); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2E3A44'))
    for i in range(12): circle(ctx, -400 + i*72, -90, 14); ctx.fill()
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(-430, -480, 10, 310); ctx.fill(); ctx.rectangle(420, -480, 10, 310); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(-530, -480, 100, 34); ctx.fill(); setc(ctx, RED); ctx.rectangle(-530, -446, 100, 34); ctx.fill()
    ctx.restore()

def sea(ctx, y0, t):
    setc(ctx, hexc('#4C8CA0')); ctx.rectangle(-800, y0, 2700, 1500); ctx.fill()
    setc(ctx, hexc('#7FB4C0')); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in range(8):
        for i in range(-4, 14):
            xx = i*150 + (r % 2)*75 + math.sin(t*1.5 + r)*20; yy = y0 + 40 + r*50
            ctx.move_to(xx, yy); ctx.curve_to(xx + 20, yy - 12, xx + 40, yy - 12, xx + 60, yy); ctx.stroke()

def pier(ctx, y0):
    setc(ctx, hexc('#A9885C')); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#94744A'))
    for i in range(16): ctx.rectangle(-800, y0 + i*64, 2700, 7); ctx.fill()
    setc(ctx, hexc('#7A5C38')); ctx.rectangle(-800, y0 - 14, 2700, 22); ctx.fill()

def no_animals(ctx, x, y, s, t, t_in):
    if t < t_in: return
    k = back_out((t - t_in)/0.35)
    ctx.save(); ctx.translate(x, y); ctx.scale(k*s, k*s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -192, -182, 400, 400, 30); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -200, -190, 400, 400, 30); ctx.fill()
    setc(ctx, hexc('#4A3A30')); ellipse(ctx, 0, 50, 62, 50); ctx.fill()        # paw print
    for dx, dy in ((-72, -10), (-28, -54), (28, -54), (72, -10)): ellipse(ctx, dx, dy, 24, 32); ctx.fill()
    setc(ctx, RED); ctx.set_line_width(28); circle(ctx, 0, 10, 150); ctx.stroke()
    ctx.move_to(-106, -96); ctx.line_to(106, 116); ctx.stroke()
    ctx.restore()

def monastery(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#E6D4B0')); ctx.rectangle(-330, -170, 660, 170); ctx.fill(); ctx.rectangle(-90, -250, 180, 90); ctx.fill()
    setc(ctx, hexc('#CDB98F')); ctx.rectangle(-330, -60, 660, 60); ctx.fill()
    setc(ctx, hexc('#6A5A44'))
    for i in range(12):
        ctx.rectangle(-306 + i*54, -140, 20, 34); ctx.fill()
    # broken roofline
    setc(ctx, hexc('#C9694A')); ctx.move_to(-340, -170); ctx.line_to(-340, -190); ctx.line_to(-200, -190); ctx.line_to(-180, -170); ctx.close_path(); ctx.fill()
    ctx.move_to(130, -170); ctx.line_to(150, -192); ctx.line_to(340, -192); ctx.line_to(340, -170); ctx.close_path(); ctx.fill()
    ctx.restore()

def cassino_bg(ctx, t, boom=True):
    sky(ctx, hexc('#C98A62'), hexc('#F3D79C'))
    ctx.push_group(); setc(ctx, (0.45, 0.38, 0.36, 1))
    for i in range(4):
        cx, cy = (i*400 + t*14) % 1600 - 250, 470 + (i % 2)*90
        for dx, dy, rr in ((-110, 20, 50), (-45, -8, 72), (40, -14, 80), (115, 18, 54)): circle(ctx, cx + dx, cy + dy, rr); ctx.fill()
        rrect(ctx, cx - 150, cy + 10, 310, 60, 30); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(0.3)
    peaks(ctx, 1260, hexc('#A78468'), ((-500, 1000), (-100, 860), (300, 1000), (900, 880), (1500, 980)))
    peaks(ctx, 1260, hexc('#7F7A55'), ((-500, 1240), (60, 1000), (330, 690), (760, 690), (1050, 980), (1600, 1240)))
    monastery(ctx, 545, 700, 0.62)
    setc(ctx, hexc('#C9AE78')); ctx.set_line_width(20); ctx.move_to(540, 712); ctx.curve_to(700, 800, 350, 860, 560, 950); ctx.curve_to(740, 1030, 420, 1100, 500, 1260); ctx.stroke()
    if boom:
        for i, (bx, by) in enumerate(((190, 960), (860, 900), (330, 800), (960, 1080), (700, 1010), (80, 1110))):
            ph = (t*0.9 + i*0.37) % 1.6
            boom_fx(ctx, bx, by, ph/0.9, 70)
    setc(ctx, hexc('#8C7A50')); ctx.rectangle(-800, 1240, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#7A6A44'))
    for i in range(40): ellipse(ctx, -500 + (i*337) % 2000, 1280 + (i*97) % 700, 50, 12); ctx.fill()

def gun(ctx, x, y, s, flip=1, kick=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    ctx.save(); ctx.translate(0, -130); ctx.rotate(-0.5); setc(ctx, OLIVE2); rrect(ctx, -70 - 40*kick, -26, 420, 52, 14); ctx.fill(); ctx.rectangle(330 - 40*kick, -34, 34, 68); ctx.fill()
    if kick > 0.3: setc(ctx, (1, 0.8, 0.3, kick)); circle(ctx, 400, 0, 80*kick); ctx.fill()
    ctx.restore()
    setc(ctx, OLIVE); ctx.move_to(20, -250); ctx.line_to(70, -250); ctx.line_to(90, -50); ctx.line_to(0, -50); ctx.close_path(); ctx.fill()
    setc(ctx, OLIVE2); ctx.move_to(-20, -80); ctx.line_to(-300, 0); ctx.line_to(-250, 0); ctx.line_to(20, -50); ctx.close_path(); ctx.fill()
    wheel(ctx, 0, -80, 80, 0.3)
    ctx.restore()

def castle(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#6E6A66')); ctx.move_to(-460, 0); ctx.curve_to(-400, -160, -320, -210, -260, -230); ctx.line_to(280, -230); ctx.curve_to(360, -190, 420, -120, 470, 0); ctx.close_path(); ctx.fill()
    c = hexc('#A89C88'); d = hexc('#8C806C')
    setc(ctx, c); ctx.rectangle(-250, -360, 520, 140); ctx.fill(); ctx.rectangle(-180, -450, 150, 110); ctx.fill(); ctx.rectangle(60, -490, 130, 150); ctx.fill()
    for x0, x1, yy in ((-250, 270, -360), (-180, -30, -450), (60, 190, -490)):
        k = x0
        while k < x1 - 10: ctx.rectangle(k, yy - 20, 20, 22); ctx.fill(); k += 38
    setc(ctx, d)
    for i in range(8): ctx.rectangle(-220 + i*62, -310, 18, 36); ctx.fill()
    ctx.rectangle(-125, -410, 18, 36); ctx.fill(); ctx.rectangle(115, -440, 18, 36); ctx.fill()
    ctx.restore()

def zoo_bg(ctx, t):
    sky(ctx, hexc('#8FBFD8'), hexc('#EAF0DC'))
    setc(ctx, (1, 1, 1, 0.75))
    for (cx, cy, r) in ((140, 560, 50), (210, 540, 70), (280, 565, 48), (820, 450, 46), (890, 430, 62)): circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()
    castle(ctx, 300, 960, 0.75)
    setc(ctx, hexc('#7FA35E')); ctx.move_to(-800, 960); ctx.curve_to(0, 900, 700, 960, 1900, 920); ctx.line_to(1900, 2600); ctx.line_to(-800, 2600); ctx.close_path(); ctx.fill()
    for tx, ty, r in ((1000, 860, 100), (930, 900, 70), (30, 930, 60)):
        setc(ctx, WOOD2); ctx.rectangle(tx - 12, ty, 24, 120); ctx.fill(); setc(ctx, hexc('#5E8A4E')); circle(ctx, tx, ty, r); ctx.fill()

def zoo_wall(ctx, y):
    setc(ctx, hexc('#A39A8C')); ctx.rectangle(-800, y, 2700, 120); ctx.fill()
    setc(ctx, hexc('#8E8576'))
    for r in range(2):
        for i in range(-8, 20): rrect(ctx, i*120 + r*60, y + 14 + r*52, 108, 40, 10); ctx.fill()
    setc(ctx, hexc('#B8AF9F')); ctx.rectangle(-800, y - 18, 2700, 26); ctx.fill()
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, y + 120, 2700, 1200); ctx.fill()

def bubble(ctx, x, y, txt, size, t, t_in, tail=-1):
    if t < t_in: return
    k = back_out((t - t_in)/0.3); font_face(ctx, size); w = ctx.text_extents(txt).width + 80
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, WHITE); rrect(ctx, -w/2, -size*0.95, w, size*1.8, size*0.8); ctx.fill()
    ctx.move_to(tail*30 - 24, size*0.8); ctx.line_to(tail*30 + 30, size*0.8); ctx.line_to(tail*60, size*1.6); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, size*0.32, txt, size, INK); ctx.restore()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-4.2: a bear at the enlistment desk
    cam(ctx, lerp(1.0, 1.1, smooth(t/4.2)), 540, 1000, t, 1 + 5*bump(t, 2.5, 0.4))
    office_bg(ctx)
    amaze = t > 2.5
    soldier(ctx, 150, 1400, 0.42, SOL1, dict(look=(1, -0.1), mouth=0.8 if amaze else 0.1, brow=0.9 if amaze else 0))
    vbear(ctx, 470, 1430, 0.62, dict(look=(0.7, 0.1), smile=0.6, la=(22, 8), ra=BSALUTE if t > 1.4 else (25, 10)), 'cap')
    soldier(ctx, 860, 1400, 0.46, CLERK, dict(look=(-1, -0.2), stache=True, brow=1.0 if amaze else 0, mouth=0.7 if amaze else 0.05, la=(40, 30), ra=(35, 20), sweat=amaze))
    desk(ctx, 680, 1130, 1260, 260)
    setc(ctx, hexc('#FBF8F0')); ctx.move_to(740, 1238); ctx.line_to(880, 1238); ctx.line_to(900, 1256); ctx.line_to(715, 1256); ctx.close_path(); ctx.fill()
    big_card(ctx, 540, 280, 'НОВЫЙ СОЛДАТ?', 2.5, t, bg=RED, fg=WHITE, size=78, rot=-0.02)

def s2(ctx, t):  # Iran 1942, orphan cub 4.2-7.75
    u = (t - 4.2)/3.55
    cam(ctx, lerp(1.0, 1.08, smooth(u)), 540, 1020, t, 1)
    iran_bg(ctx, t)
    truck(ctx, lerp(-60, 170, smooth(u*1.8)), 1290, 0.78, t if u < 0.55 else 6.15)
    for i, (o, x0, x1) in enumerate(((SOL1, 240, 330), (SOL2, 60, 130))):
        x = lerp(x0, x1, smooth(u*1.6)); w = u < 0.55
        soldier(ctx, x, 1420 + i*14, 0.42, o, dict(look=(1, 0.4), run=t*8 if w else 0, brow=0.8 if t > 6.6 else 0, smile=0.5 if t > 6.9 else 0, stache=i == 1, ra=(50, 25) if t > 6.6 else (15, 10)))
    k = back_out((t - 6.55)/0.35) if t > 6.55 else 0
    setc(ctx, hexc('#9A7A5C')); ellipse(ctx, 800, 1440, 200, 50); ctx.fill()
    if k > 0: vbear(ctx, 800, 1440, 0.42*k, dict(sit=True, look=(-0.8, -0.4), brow=1.0, mouth=0.15))
    else: qmark(ctx, 800, 1380, 170, t, 5.5)
    big_card(ctx, 540, 280, 'ИРАН, 1942', 4.3, t, bg=WHITE, fg=INK, size=88, rot=0.02)

def s3(ctx, t):  # named Wojtek, fed from a bottle 7.75-10.55
    u = (t - 7.75)/2.8
    cam(ctx, lerp(1.0, 1.1, smooth(u)), 540, 1080, t, 1)
    camp_bg(ctx, t, evening=True)
    drink = t > 9.0
    soldier(ctx, 230, 1430, 0.58, SOL1, dict(look=(0.9, 0.2), smile=0.6, la=(15, 10), ra=(78, 18) if drink else (30, 10)))
    vbear(ctx, 700, 1440, 0.72, dict(sit=True, look=(-0.6, 0.2 if drink else -0.2), smile=0 if drink else 0.5, mouth=0.5 if drink else 0, la=(30, 60) if drink else (25, 10), ra=(25, 10)))
    if drink:
        bx, by = 700 - 14, 1440 + (-480 + 70)*0.72
        ang = 1.15; hx, hy = hand_pos(230, 1430, 0.58, (78, 18), 1)
        ctx.save(); bottle(ctx, bx, by, 0.95, math.atan2(-(hx - bx), hy - by), 1 - 0.6*clamp((t - 9.1)/1.5)); ctx.restore()
        setc(ctx, SKIN); circle(ctx, hx, hy, 30*0.58*1.25); ctx.fill()
    tag_card(ctx, 190, 230, 700, 'ИМЯ:', 'ВОЙТЕК', BROWN, 8.45, t, col2=RED, icon='В')
    if t > 9.2: big_card(ctx, 540, 520, 'СГУЩЁНКА', 9.28, t, bg=hexc('#FFFBEF'), fg=hexc('#2F4A6B'), size=60, rot=-0.03)

def s4(ctx, t):  # grew up, thinks he's a soldier 10.55-12.5
    cam(ctx, lerp(1.0, 1.06, smooth((t - 10.55)/1.95)), 540, 1020, t, 1)
    camp_bg(ctx, t)
    g = lerp(0.3, 0.66, back_out((t - 10.75)/0.5))
    soldier(ctx, 170, 1420, 0.46, SOL2, dict(look=(0.3, 0), stache=True))
    soldier(ctx, 910, 1420, 0.46, SOL3, dict(look=(-0.8, -0.2), brow=0.8 if t > 11.2 else 0, mouth=0.4 if t > 11.2 else 0.05))
    vbear(ctx, 540, 1430, g, dict(look=(0, 0), smile=0.7 if t > 11.6 else 0.2, la=(12, 4), ra=(12, 4)), 'cap' if t > 11.45 else None)
    big_card(ctx, 540, 290, 'Я ТОЖЕ СОЛДАТ!', 11.85, t, bg=YELLOW, fg=INK, size=76, rot=-0.02)

def s5(ctx, t):  # wrestling 12.5-13.42
    cam(ctx, lerp(1.02, 1.1, (t - 12.5)/0.92), 540, 1060, t, 5)
    camp_bg(ctx, t)
    rock = math.sin(t*13)*0.07
    soldier(ctx, 120, 1390, 0.38, SOL3, dict(look=(1, 0), smile=0.9, la=(150, 15), ra=(150, 15)))
    soldier(ctx, 970, 1390, 0.38, SOL2, dict(look=(-1, 0), smile=0.9, stache=True, la=(150, 15), ra=(150, 15)))
    for i in range(5):
        setc(ctx, (0.85, 0.72, 0.5, 0.7)); circle(ctx, 330 + i*110, 1440 + (i % 2)*12, 40 + 14*math.sin(t*12 + i)); ctx.fill()
    ctx.save(); ctx.translate(540, 1430); ctx.rotate(rock)
    vbear(ctx, 120, 0, 0.6, dict(look=(-1, 0.1), smile=0.8, la=(75, 25), ra=(40, 30)))
    person(ctx, -170, 0, 0.5, SOL1, dict(look=(1, -0.1), mouth=0.6, brow=-0.6, sweat=True, ra=(82, 6), la=(35, 30)))
    ctx.restore()
    big_card(ctx, 540, 300, 'БОРЬБА!', 12.55, t, bg=RED, fg=WHITE, size=90, rot=0.03)

def s6(ctx, t):  # salute, then beer 13.42-15.1
    cam(ctx, lerp(1.0, 1.08, (t - 13.42)/1.68), 540, 1020, t, 1)
    camp_bg(ctx, t, evening=True)
    beer = t > 14.2
    soldier(ctx, 250, 1420, 0.54, CLERK, dict(look=(0.8, 0), stache=True, la=(15, 5), ra=SALUTE if not beer else (95, 40), smile=0.6 if beer else 0), 'cap')
    vbear(ctx, 730, 1430, 0.66, dict(look=(-0.5, 0) if not beer else (0, 0.4), smile=0.9 if beer else 0.4, la=(15, 5), ra=BSALUTE if not beer else (62, 78)), 'cap')
    if beer:
        hx, hy = hand_pos(250, 1420, 0.54, (95, 40), 1); mug(ctx, hx, hy - 10, 0.55); setc(ctx, SKIN); circle(ctx, hx + 46, hy, 20); ctx.fill()
        a1 = math.radians(62); a2 = math.radians(140); px = 730 + (130 + math.sin(a1)*120 + math.sin(a2)*110)*0.66; py = 1430 + (-450 + math.cos(a1)*120 + math.cos(a2)*110)*0.66
        mug(ctx, px, py - 20, 0.85); setc(ctx, BROWN2); circle(ctx, px + 58, py - 10, 30); ctx.fill()
    if not beer: big_card(ctx, 540, 290, 'ЧЕСТЬ ИМЕЮ!', 13.6, t, bg=WHITE, fg=INK, size=78, rot=-0.02)
    else: big_card(ctx, 540, 290, 'ЛЮБИМОЕ: ПИВО', 14.25, t, bg=YELLOW, fg=INK, size=70, rot=0.02)

def s7(ctx, t):  # port, ship to Italy, animals not allowed 15.1-18.45
    u = (t - 15.1)/3.35
    cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 1020, t, 1 + 4*bump(t, 17.0, 0.4))
    sky(ctx, hexc('#8FC0DA'), hexc('#F8E6BC'))
    sea(ctx, 960, t); troopship(ctx, 600, 1030, 0.95, t); pier(ctx, 1200)
    no = t > 17.0
    soldier(ctx, 130, 1400, 0.42, SOL1, dict(look=(1, 0), brow=0.9 if no else 0, mouth=0.4 if no else 0.05))
    vbear(ctx, 400, 1430, 0.54, dict(look=(0.9, 0), smile=0 if no else 0.6, mouth=0.05, brow=1.2 if no else 0, la=(18, 6), ra=(18, 6)), 'cap')
    person(ctx, 900, 1410, 0.48, SAILOR, dict(look=(-1, 0), brow=-0.8, mouth=mtalk(t, 16.95, 18.3), la=(88, 2) if no else (20, 10), ra=(20, 10)))
    hx, hy = 900, 1410 - 680*0.48   # peaked cap
    setc(ctx, WHITE); ellipse(ctx, hx, hy - 62, 78, 26); ctx.fill(); setc(ctx, hexc('#1A2440')); rrect(ctx, hx - 62, hy - 58, 124, 24, 8); ctx.fill(); setc(ctx, GOLD); circle(ctx, hx, hy - 48, 9); ctx.fill()
    no_animals(ctx, 680, 1120, 0.42, t, 17.05)
    big_card(ctx, 540, 260, 'КУРС: ИТАЛИЯ', 15.95, t, bg=WHITE, fg=INK, size=72, rot=0.02)
    big_card(ctx, 540, 430, 'ЖИВОТНЫМ НЕЛЬЗЯ!', 17.1, t, bg=RED, fg=WHITE, size=62, rot=-0.02)

def s8(ctx, t):  # the idea, then drafted 18.45-21.35
    cam(ctx, lerp(1.0, 1.08, smooth((t - 18.45)/2.9)), 540, 1020, t, 1 + 8*bump(t, 20.4, 0.4))
    office_bg(ctx)
    idea = t > 19.4; draft = t > 19.9
    soldier(ctx, 160, 1400, 0.46, SOL1, dict(look=(0.8, -0.3), smile=0.8 if idea else 0, brow=0.5, la=(20, 8), ra=(140, 20) if idea else (120, 95)))
    soldier(ctx, 920, 1400, 0.46, SOL2, dict(look=(-0.8, -0.2), stache=True, smile=0.8 if idea else 0, la=(120, 95) if not idea else (30, 10), ra=(20, 8)))
    vbear(ctx, 540, 1400, 0.6, dict(look=(0, 0.5 if draft else 0), smile=0.8 if draft else 0, brow=0.8 if not idea else 0, mouth=0.05, la=(18, 6), ra=(18, 6)), 'cap' if draft else None)
    desk(ctx, 250, 830, 1290, 240)
    if draft:
        ctx.save(); ctx.translate(650, 1220)
        setc(ctx, hexc('#FBF8F0')); rrect(ctx, -150, -60, 300, 110, 8); ctx.fill(); setc(ctx, hexc('#C9C0AC'))
        for k in range(3): ctx.rectangle(-130, -40 + k*26, 130, 8); ctx.fill()
        if t > 20.4: setc(ctx, (0.85, 0.2, 0.15, 0.9)); ctx.set_line_width(8); circle(ctx, 80, -5, 38); ctx.stroke(); circle(ctx, 80, -5, 20); ctx.fill()
        ctx.restore()
        kk = 1 - smooth((t - 20.1)/0.3) if t < 20.45 else smooth((t - 20.5)/0.4)
        if t < 21.0: stamp(ctx, 730, 1215 + 8, 0.6, kk)
    if not draft: bulb(ctx, 540, 520, 0.95, t, 19.4)
    big_card(ctx, 540, 290, 'ПРИЗВАН!', 20.4, t, bg=GREEN, fg=WHITE, size=100, rot=-0.03)

def s9(ctx, t):  # ID booklet 21.35-23.55
    u = (t - 21.35)/2.2
    cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 960, t, 1)
    setc(ctx, hexc('#6A4428')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill(); setc(ctx, hexc('#5C3A22'))
    for i in range(-6, 16): ctx.rectangle(-800, i*160, 2700, 8); ctx.fill()
    ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.02)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -412, -505, 850, 1040, 30); ctx.fill()
    setc(ctx, OLIVE); rrect(ctx, -430, -520, 860, 1040, 30); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -400, -490, 800, 980, 16); ctx.fill()
    ctext(ctx, 0, -400, 'СОЛДАТСКАЯ КНИЖКА', 52, hexc('#4A5436'))
    setc(ctx, hexc('#4A5436')); ctx.rectangle(-350, -370, 700, 8); ctx.fill()
    ctx.save(); ctx.rectangle(-200, -330, 400, 400); ctx.clip()
    setc(ctx, hexc('#A9C4CE')); ctx.rectangle(-200, -330, 400, 400); ctx.fill()
    vbear(ctx, 0, 560, 0.98, dict(look=(0, 0), smile=0.5, la=(8, 2), ra=(8, 2)), 'cap')
    ctx.restore()
    setc(ctx, WHITE); ctx.set_line_width(14); ctx.rectangle(-200, -330, 400, 400); ctx.stroke()
    ctext(ctx, 0, 180, 'ВОЙТЕК', 92, INK)
    def row(y, a, b, t_in):
        font_face(ctx, 44); setc(ctx, hexc('#7A7260')); ctx.move_to(-350, y); ctx.show_text(a)
        if t > t_in:
            k = back_out((t - t_in)/0.3); ctx.save(); ctx.translate(190, y - 15); ctx.scale(k, k); ctext(ctx, 0, 17, b, 52, RED); ctx.restore()
    row(290, 'ЗВАНИЕ:', 'РЯДОВОЙ', 21.45); row(380, 'НОМЕР:', 'ЛИЧНЫЙ', 22.8); row(460, 'ПРИМЕТЫ:', 'МЕДВЕДЬ', 23.1)
    ctx.restore()

def s10(ctx, t):  # Monte Cassino 23.55-25.3
    cam(ctx, lerp(1.0, 1.1, smooth((t - 23.55)/1.75)), 540, 1060, t, 5)
    cassino_bg(ctx, t)
    kick = max(0, 1 - ((t - 23.7) % 0.8)/0.25)
    gun(ctx, 260, 1440, 0.95, 1, kick)
    soldier(ctx, 760, 1430, 0.42, SOL1, dict(look=(-0.6, -0.4), brow=0.8, la=(150, 60), ra=(150, 60)), 'helmet')
    soldier(ctx, 960, 1440, 0.42, SOL3, dict(look=(-0.6, -0.4), mouth=0.6, brow=-0.5, la=(95, 5), ra=(20, 10)), 'helmet')
    big_card(ctx, 540, 290, 'МОНТЕ-КАССИНО', 24.55, t, bg=hexc('#3A3F2E'), fg=YELLOW, size=78, rot=-0.02)

def s11(ctx, t):  # the bear hauls crates 25.3-29.4
    u = (t - 25.3)/4.1
    carry = t > 27.85
    cam(ctx, lerp(1.0, 1.08, smooth(u)), 540, 1040, t, 2)
    cassino_bg(ctx, t)
    truck(ctx, -20, 1300, 0.8, 0)
    for i in range(3): crate(ctx, 960, 1380 - i*94, 0.48)
    amaze = t > 27.0
    soldier(ctx, 800, 1440, 0.4, SOL2, dict(look=(-1, -0.2), stache=True, mouth=0.7 if amaze else mtalk(t, 25.35, 26.3), brow=0.9 if amaze else 0, la=(20, 10) if not amaze else (150, 70), ra=(20, 10)), 'helmet')
    if not carry:
        rise = smooth((t - 26.7)/0.6)
        if rise < 0.5: vbear(ctx, 420, 1440, 0.64, dict(sit=True, look=(0.5, 0), smile=0.3), 'helmet')
        else: vbear(ctx, 420, 1440, 0.64*lerp(0.9, 1, (rise - 0.5)*2), dict(look=(0.6, 0), smile=0.5, la=(60, 60), ra=(60, 60)), 'helmet')
        big_card(ctx, 540, 290, 'НА ЗАДНИЕ ЛАПЫ', 27.15, t, bg=WHITE, fg=INK, size=66, rot=0.02)
    else:
        bx = lerp(300, 500, (t - 27.85)/1.55)
        bear_crate(ctx, bx, 1440 - abs(math.sin(t*9))*12, 0.68, t, dict(look=(0.8, 0), smile=0.6, step=t*9), 'helmet')
        big_card(ctx, 540, 290, 'СИЛАЧ!', 28.3, t, bg=YELLOW, fg=INK, size=100, rot=-0.03)

def s12(ctx, t):  # company emblem 29.4-31.05
    cam(ctx, lerp(1.0, 1.1, smooth((t - 29.4)/1.65)), 540, 900, t, 1)
    rays(ctx, t, base=OLIVE2, col=(0.96, 0.86, 0.5))
    k = back_out((t - 29.5)/0.45) if t > 29.5 else 0.01
    ctx.save(); ctx.translate(540, 850); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); circle(ctx, 12, 18, 400); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 0, 400); ctx.fill(); setc(ctx, WHITE); circle(ctx, 0, 0, 360); ctx.fill()
    ctx.save(); circle(ctx, 0, 0, 345); ctx.clip()
    setc(ctx, hexc('#EFD9A0')); ctx.rectangle(-400, -400, 800, 800); ctx.fill()
    vbear(ctx, 0, 310, 0.84, dict(look=(0.6, 0), smile=0.5, la=(22, -18), ra=(22, -18)))
    shell(ctx, -20, 310 - 275*0.84 + 17, 1.25, math.pi/2)
    for side in (-1, 1): setc(ctx, BROWN2); circle(ctx, side*176*0.84, 310 - 255*0.84, 42); ctx.fill()
    ctx.restore(); ctx.restore()
    big_card(ctx, 540, 290, 'ЭМБЛЕМА РОТЫ', 30.3, t, bg=YELLOW, fg=INK, size=78, rot=-0.02)

def s13(ctx, t):  # Edinburgh zoo 31.05-33.55
    cam(ctx, lerp(1.0, 1.07, smooth((t - 31.05)/2.5)), 540, 1020, t, 1)
    zoo_bg(ctx, t)
    setc(ctx, hexc('#9A9488')); ellipse(ctx, 560, 1260, 330, 110); ctx.fill()
    vbear(ctx, 560, 1235, 0.62, dict(sit=True, look=(0.4*math.sin(t*1.5), 0.1), la=(20, 10), ra=(20, 10), mouth=0.05, brow=0.7))
    zoo_wall(ctx, 1250)
    big_card(ctx, 540, 270, 'ЭДИНБУРГ', 32.85, t, bg=hexc('#2F4A6B'), fg=WHITE, size=84, rot=-0.02)
    big_card(ctx, 540, 450, 'ЗООПАРК', 32.35, t, bg=GREEN, fg=WHITE, size=62, rot=0.02)

def s14(ctx, t):  # hears Polish and perks up 33.55-36.85
    cam(ctx, lerp(1.0, 1.08, smooth((t - 33.55)/3.3)), 540, 1040, t, 1)
    zoo_bg(ctx, t)
    up = t > 35.45
    setc(ctx, hexc('#9A9488')); ellipse(ctx, 780, 1260, 280, 100); ctx.fill()
    hop = abs(math.sin(t*8))*22 if up else 0
    vbear(ctx, 780, 1240 - hop, 0.58, dict(sit=True, look=(-0.9, 0.1) if t > 34.6 else (0.5, 0.3), smile=1.0 if up else 0, mouth=0.05, brow=0.2 if up else 0.7,
          la=(150, 15 + 25*math.sin(t*12)) if up else (20, 10), ra=(20, 10)))
    zoo_wall(ctx, 1250)
    for i, (o, x, hf) in enumerate(((OLD1, 130, bowler), (OLD2, 370, flatcap))):
        person(ctx, x, 1440, 0.46, o, dict(look=(1, -0.2), stache=True, smile=0.7 if up else 0, mouth=mtalk(t, 33.8, 35.4, 12 + i*3), la=(15, 8), ra=(140, 20 + 15*math.sin(t*9 + i)) if i else (15, 8)))
        hf(ctx, x, 1440, 0.46)
    if t < 36.3: bubble(ctx, 330, 905, 'DZIEŃ DOBRY!', 58, t, 34.1)
    big_card(ctx, 540, 290, 'СВОИ ПРИШЛИ!', 36.32, t, bg=YELLOW, fg=INK, size=84, rot=0.02)

def s15(ctx, t):  # ending 36.85-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.85)/2.6)), 540, 1020, t, 1)
    rays(ctx, t, base=hexc('#7A302C'), col=(0.96, 0.82, 0.4))
    setc(ctx, OLIVE2); ctx.rectangle(-800, 1370, 2700, 1200); ctx.fill()
    soldier(ctx, 190, 1430, 0.48, SOL1, dict(look=(0.3, 0), smile=0.7, la=SALUTE, ra=(15, 5)))
    soldier(ctx, 890, 1430, 0.48, SOL2, dict(look=(-0.3, 0), stache=True, smile=0.7, la=(15, 5), ra=SALUTE))
    vbear(ctx, 540, 1440, 0.72, dict(look=(0, 0), smile=0.8, la=(15, 5), ra=BSALUTE), 'cap')
    setc(ctx, GOLD); circle(ctx, 490, 1440 - 360*0.72, 24); ctx.fill(); setc(ctx, RED); ctx.rectangle(478, 1440 - 360*0.72 - 56, 24, 36); ctx.fill()
    big_card(ctx, 540, 290, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.95, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 4.2, s1), (4.2, 7.75, s2), (7.75, 10.55, s3), (10.55, 12.5, s4), (12.5, 13.42, s5), (13.42, 15.1, s6), (15.1, 18.45, s7), (18.45, 21.35, s8),
          (21.35, 23.55, s9), (23.55, 25.3, s10), (25.3, 29.4, s11), (29.4, 31.05, s12), (31.05, 33.55, s13), (33.55, 36.85, s14), (36.85, DUR + 0.1, s15)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
