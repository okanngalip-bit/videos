# «Кондитерская война» (Мексика, 1832 / 1838–1839) — сцены. Все времена — время ролика (озвучка + VO_OFF 0.4)

def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def head_pos(x, y, s, flip=1): return x, y - 680*s
def hand_pos(x, y, s, side, ang, flip=1):
    sx = side*108; a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    ex, ey = sx + math.sin(a1)*140, -260 + math.cos(a1)*140
    hx, hy = ex + math.sin(a2)*130, ey + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

BAKER = dict(top=hexc('#F4F1EA'), sleeve=hexc('#E6E1D6'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#D9483B'), hair=hexc('#3A2A20'), beardc=hexc('#3A2A20'))
MEXOFF = dict(top=hexc('#2F3F6B'), sleeve=hexc('#2F3F6B'), pants=hexc('#E9E2CF'), shoes=hexc('#1E1B1A'), belt=hexc('#D9483B'), buttons=GOLD, collar=hexc('#D9483B'), hatc=hexc('#1E1B1A'))
MEXOFF2 = dict(MEXOFF, top=hexc('#3A6B4A'), sleeve=hexc('#3A6B4A'), skin=SKIN2)
FROFF = dict(top=hexc('#2C4E9A'), sleeve=hexc('#2C4E9A'), pants=hexc('#C8342C'), shoes=hexc('#1E1B1A'), belt=hexc('#F4F1EA'), buttons=GOLD, collar=hexc('#F4F1EA'), hatc=hexc('#1E1B1A'), beardc=hexc('#3A2A20'))
SANTA = dict(top=hexc('#1F2C4F'), sleeve=hexc('#1F2C4F'), pants=hexc('#E9E2CF'), shoes=hexc('#1E1B1A'), belt=GOLD, buttons=GOLD, collar=hexc('#D9483B'), hatc=hexc('#1E1B1A'), skin=SKIN2)
CLERK = dict(top=hexc('#3A3236'), sleeve=hexc('#3A3236'), pants=hexc('#5B5A63'), shoes=hexc('#1E1B1A'), collar=hexc('#F4F1EA'), skin=SKIN2, hair=hexc('#2A1E16'))
VIS1 = dict(top=hexc('#C98A3A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'))
VIS2 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#8E3B36'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#3A2A1F'))
VIS3 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), skin=SKIN2, hair=hexc('#7A4A2A'))
SOLD = dict(top=hexc('#2F3F6B'), sleeve=hexc('#2F3F6B'), pants=hexc('#E9E2CF'), shoes=hexc('#1E1B1A'), belt=hexc('#F4F1EA'), skin=SKIN2, hatc=hexc('#1E1B1A'))

# ---------- headgear ----------
def toque(ctx, x, y, s):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, hexc('#FBFAF6')); rrect(ctx, -105, -190, 210, 110, 20); ctx.fill()
    for dx in (-70, 0, 70): circle(ctx, dx, -200, 70); ctx.fill()
    setc(ctx, hexc('#E3DED2')); rrect(ctx, -112, -110, 224, 34, 12); ctx.fill()
    ctx.restore()

def shako(ctx, x, y, s, col=hexc('#1E1B1A'), plume=hexc('#D9483B')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-115, -80); ctx.line_to(-100, -250); ctx.line_to(100, -250); ctx.line_to(115, -80); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-115, -110, 230, 18); ctx.fill(); circle(ctx, 0, -170, 24); ctx.fill()
    setc(ctx, hexc('#141414')); ellipse(ctx, 0, -78, 140, 18); ctx.fill()
    setc(ctx, plume); ellipse(ctx, 0, -290, 26, 50); ctx.fill()
    ctx.restore()

def bicorne(ctx, x, y, s, col=hexc('#1E1B1A')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-200, -80); ctx.curve_to(-120, -260, 120, -260, 200, -80); ctx.curve_to(80, -120, -80, -120, -200, -80); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2C4E9A')); circle(ctx, 0, -150, 28); ctx.fill(); setc(ctx, WHITE); circle(ctx, 0, -150, 18); ctx.fill(); setc(ctx, RED); circle(ctx, 0, -150, 9); ctx.fill()
    ctx.restore()

def epaulettes(ctx, x, y, s, flip=1):
    ctx.save(); ctx.translate(x, y - 260*s); ctx.scale(s*flip, s)
    setc(ctx, GOLD)
    for side in (-1, 1):
        ellipse(ctx, side*108, -282, 52, 22); ctx.fill()
        for k in range(5): ctx.rectangle(side*108 - 44 + k*20, -270, 8, 40); ctx.fill()
    ctx.restore()

def sideburns(ctx, x, y, s, col=hexc('#1E1B1A')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s); setc(ctx, col)
    for side in (-1, 1): rrect(ctx, side*118 - 14, -20, 28, 80, 12); ctx.fill()
    ctx.restore()

def officer(ctx, x, y, s, out, pose, hat='shako', ep=False):
    person(ctx, x, y, s, out, pose)
    if ep: epaulettes(ctx, x, y, s, pose.get('flip', 1))
    if hat == 'shako': shako(ctx, x, y, s)
    elif hat == 'bicorne': bicorne(ctx, x, y, s)

def baker(ctx, x, y, s, pose):
    d = dict(stache=True); d.update(pose)
    person(ctx, x, y, s, BAKER, d); toque(ctx, x, y, s)

def santa(ctx, x, y, s, pose):
    person(ctx, x, y, s, SANTA, pose); epaulettes(ctx, x, y, s, pose.get('flip', 1)); sideburns(ctx, x, y, s); bicorne(ctx, x, y, s)

# ---------- props ----------
def cake(ctx, x, y, s, bite=0.0):
    """layered cake standing on (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ellipse(ctx, 0, 6, 190, 22); ctx.fill()
    setc(ctx, hexc('#E3DED2')); ellipse(ctx, 0, 0, 180, 26); ctx.fill()
    setc(ctx, hexc('#C98A5A')); rrect(ctx, -150, -110, 300, 110, 18); ctx.fill()
    setc(ctx, hexc('#F7D7E0')); rrect(ctx, -150, -80, 300, 24, 8); ctx.fill()
    setc(ctx, hexc('#E8A6BC')); rrect(ctx, -115, -210, 230, 104, 18); ctx.fill()
    setc(ctx, hexc('#FBF4EC'))
    for i in range(6): circle(ctx, -95 + i*38, -212, 22); ctx.fill()
    setc(ctx, hexc('#D3322B')); circle(ctx, 0, -250, 28); ctx.fill()
    setc(ctx, hexc('#4F7A4F')); ctx.set_line_width(6); ctx.move_to(0, -275); ctx.curve_to(10, -300, 25, -305, 35, -310); ctx.stroke()
    ctx.restore()

def eclair(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#D9A06A')); rrect(ctx, -70, -22, 140, 44, 22); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -66, -24, 132, 22, 11); ctx.fill()
    ctx.restore()

def croissant(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#D99A4A')); ctx.new_path(); ctx.arc(0, 30, 70, math.pi*1.1, math.pi*1.9); ctx.arc_negative(0, 50, 40, math.pi*1.85, math.pi*1.15); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B87A30')); ctx.set_line_width(5)
    for a in (1.3, 1.5, 1.7): ctx.move_to(math.cos(math.pi*a)*42, 50 + math.sin(math.pi*a)*42); ctx.line_to(math.cos(math.pi*a)*68, 30 + math.sin(math.pi*a)*68); ctx.stroke()
    ctx.restore()

def shop_interior(ctx, t, broken=0.0):
    setc(ctx, hexc('#E8C9A0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#DDBA8C'))
    for i in range(-6, 16): ctx.rectangle(i*120, -400, 60, 1700); ctx.fill()
    # shelves with pastries
    for row, yy in enumerate((420, 700)):
        setc(ctx, hexc('#7A5232')); ctx.rectangle(-100, yy, 1280, 26); ctx.fill()
        for i in range(7):
            gone = broken > 0 and (i + row) % 2 == 0
            if gone: continue
            if i % 2: croissant(ctx, 80 + i*150, yy - 10, .8)
            else: eclair(ctx, 80 + i*150, yy - 26, .8)
    # sign
    setc(ctx, hexc('#5A3420')); rrect(ctx, 250, 90, 580, 150, 24); ctx.fill()
    ctext(ctx, 540, 190, 'PÂTISSERIE', 70, YELLOW)
    # floor
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()

def counter(ctx, y=1180):
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-100, y, 1280, 40); ctx.fill()
    setc(ctx, hexc('#8E6440')); ctx.rectangle(-100, y + 40, 1280, 240); ctx.fill()
    setc(ctx, hexc('#7A5232'))
    for i in range(6): rrect(ctx, -40 + i*220, y + 80, 160, 160, 14); ctx.fill()

def crumbs(ctx, t, t0, x, y, n=10):
    if t < t0: return
    for i in range(n):
        ph = ((t - t0)*1.3 + i/n) % 1
        setc(ctx, hexc('#C98A5A') if i % 2 else hexc('#E8A6BC'))
        circle(ctx, x + (i - n/2)*30*ph*2, y - 300*ph + 420*ph*ph, 12); ctx.fill()

def bill(ctx, x, y, s, line, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -146, -196, 300, 400, 12); ctx.fill()
    setc(ctx, hexc('#FBF7EC')); rrect(ctx, -150, -200, 300, 400, 12); ctx.fill()
    setc(ctx, hexc('#B9AFA0'))
    for i in range(5): ctx.rectangle(-110, -150 + i*45, 220 - (i % 2)*60, 14); ctx.fill()
    ctext(ctx, 0, 150, line, 54, RED)
    ctx.restore()

def cactus(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, hexc('#4F7A4F'))
    rrect(ctx, -40, -420, 80, 420, 40); ctx.fill()
    rrect(ctx, -140, -300, 60, 170, 30); ctx.fill(); rrect(ctx, -140, -170, 120, 50, 25); ctx.fill()
    rrect(ctx, 80, -360, 60, 150, 30); ctx.fill(); rrect(ctx, 20, -240, 120, 50, 25); ctx.fill()
    ctx.restore()

def adobe(ctx, x, base, w, h, col, door=True):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, hexc('#8E5A3A'))
    for i in range(int(w/90)): circle(ctx, x + 45 + i*90, base - h + 40, 14); ctx.fill()
    setc(ctx, hexc('#5A3420'))
    if door:
        ctx.new_path(); ctx.move_to(x + w/2 - 50, base); ctx.line_to(x + w/2 - 50, base - 150); ctx.arc(x + w/2, base - 150, 50, math.pi, 2*math.pi); ctx.line_to(x + w/2 + 50, base); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3E6E8E')); rrect(ctx, x + 40, base - h*0.62, 70, 80, 10); ctx.fill(); rrect(ctx, x + w - 110, base - h*0.62, 70, 80, 10); ctx.fill()

def mex_flag(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3E28')); ctx.rectangle(-8, -10, 16, 440); ctx.fill()
    wv = math.sin(t*3)*8
    setc(ctx, hexc('#2E8A4E')); ctx.rectangle(8, wv, 100, 170); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(108, 0, 100, 170); ctx.fill()
    setc(ctx, hexc('#D3322B')); ctx.rectangle(208, -wv, 100, 170); ctx.fill()
    setc(ctx, hexc('#8A5A36')); circle(ctx, 158, 85, 26); ctx.fill()
    ctx.restore()

def fr_flag(ctx, x, y, s, t, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3E28')); ctx.rectangle(-8, -10, 16, 440); ctx.fill()
    ctx.translate(0, (1 - k)*260)
    wv = math.sin(t*3)*8
    setc(ctx, hexc('#2C4E9A')); ctx.rectangle(8, wv, 100, 170); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(108, 0, 100, 170); ctx.fill()
    setc(ctx, hexc('#D3322B')); ctx.rectangle(208, -wv, 100, 170); ctx.fill()
    ctx.restore()

def sea_bg(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0'), y0=1000):
    sky(ctx, top, bot)
    setc(ctx, hexc('#3E7FA8')); ctx.rectangle(-800, y0, 2700, 1500); ctx.fill()
    setc(ctx, hexc('#5E9CC0'))
    for r in range(8):
        for i in range(-4, 14):
            xx = i*160 + (r % 2)*80 + math.sin(t*1.5 + r)*20
            ctx.new_path(); ctx.arc(xx, y0 + 50 + r*90, 40, math.pi*1.1, math.pi*1.9); ctx.set_line_width(8); ctx.stroke()

def ship(ctx, x, y, s, t, flip=1, fire=None):
    bob = math.sin(t*2 + x*0.01)*8
    ctx.save(); ctx.translate(x, y + bob); ctx.scale(s*flip, s)
    setc(ctx, hexc('#5A3420')); ctx.move_to(-260, -60); ctx.line_to(260, -60); ctx.line_to(200, 40); ctx.line_to(-220, 40); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1E1B1A')); ctx.rectangle(-240, -40, 470, 22); ctx.fill()
    setc(ctx, hexc('#F4F1EA'))
    for i in range(5): rrect(ctx, -200 + i*90, -36, 30, 14, 4); ctx.fill()
    setc(ctx, hexc('#4A2E20'))
    for mx in (-110, 60): ctx.rectangle(mx - 8, -420, 16, 360); ctx.fill()
    setc(ctx, hexc('#F4F1EA'))
    for mx in (-110, 60):
        ctx.move_to(mx - 100, -380); ctx.curve_to(mx - 70, -300, mx + 70, -300, mx + 100, -380); ctx.line_to(mx + 90, -230); ctx.curve_to(mx + 50, -180, mx - 50, -180, mx - 90, -230); ctx.close_path(); ctx.fill()
    # tricolor at the stern mast
    setc(ctx, hexc('#2C4E9A')); ctx.rectangle(68, -440, 40, 60); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(108, -440, 40, 60); ctx.fill()
    setc(ctx, hexc('#D3322B')); ctx.rectangle(148, -440, 40, 60); ctx.fill()
    ctx.restore()
    if fire is not None and fire >= 0:
        for i in range(3):
            k = clamp(fire*1.5 - i*0.15)
            if k <= 0: continue
            setc(ctx, (0.95, 0.93, 0.88, 0.85*(1 - clamp((fire - 0.6)/0.8))))
            circle(ctx, x + flip*s*(270 + 60*i*k), y - 20*s - 30*i*k, s*(50 + 60*k)); ctx.fill()
        if fire < 0.15:
            setc(ctx, (1, 0.8, 0.2, 1)); circle(ctx, x + flip*s*270, y - 20*s, s*60); ctx.fill()

def fortress(ctx, x, base, s, hit=0.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-320, -260, 640, 260); ctx.fill()
    ctx.rectangle(-120, -420, 240, 170); ctx.fill()
    for i in range(8): ctx.rectangle(-320 + i*85, -300, 50, 44); ctx.fill()
    for i in range(3): ctx.rectangle(-120 + i*95, -460, 50, 44); ctx.fill()
    setc(ctx, hexc('#8E7656'))
    for dx in (-220, -80, 80, 220): rrect(ctx, dx - 25, -180, 50, 70, 25); ctx.fill()
    ctx.restore()

def explosion(ctx, x, y, s, k):
    if k <= 0 or k >= 1: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*(0.5 + k), s*(0.5 + k))
    a = 1 - k
    setc(ctx, (0.85, 0.25, 0.12, a)); circle(ctx, 0, 0, 175); ctx.fill()
    setc(ctx, (1, 0.62, 0.15, a)); pts = 12
    ctx.new_path()
    for i in range(pts*2):
        r = 160 if i % 2 == 0 else 80; ang = i*math.pi/pts
        (ctx.move_to if i == 0 else ctx.line_to)(math.cos(ang)*r, math.sin(ang)*r)
    ctx.close_path(); ctx.fill()
    setc(ctx, (1, 0.9, 0.4, a)); circle(ctx, 0, 0, 70); ctx.fill()
    ctx.restore()

def coffin(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); ellipse(ctx, 0, 10, 260, 22); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -240, -120, 480, 120, 14); ctx.fill()
    setc(ctx, hexc('#7A4A2A')); rrect(ctx, -252, -140, 504, 34, 12); ctx.fill()
    setc(ctx, GOLD)
    for hx in (-180, 180): rrect(ctx, hx - 30, -70, 60, 20, 8); ctx.fill()
    # Mexican flag draped over the middle
    setc(ctx, hexc('#2E8A4E')); ctx.rectangle(-120, -140, 80, 110); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(-40, -140, 80, 110); ctx.fill()
    setc(ctx, hexc('#D3322B')); ctx.rectangle(40, -140, 80, 110); ctx.fill()
    setc(ctx, hexc('#8A5A36')); circle(ctx, 0, -95, 18); ctx.fill()
    ctx.restore()

def boot(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2A1E16')); rrect(ctx, -55, -230, 110, 220, 24); ctx.fill(); rrect(ctx, -55, -60, 190, 66, 28); ctx.fill()
    setc(ctx, hexc('#141010')); ctx.rectangle(-55, -6, 185, 14); ctx.fill(); ctx.rectangle(-55, -6, 40, 22); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-60, -232, 120, 22); ctx.fill(); circle(ctx, -62, -20, 14); ctx.fill()
    ctx.restore()

def crutch(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#8A5A36')); ctx.rectangle(-8, -560, 16, 560); ctx.fill(); rrect(ctx, -60, -580, 120, 26, 12); ctx.fill()
    ctx.restore()

def moneybag(ctx, x, y, s, label='$'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C7A86A')); ctx.move_to(-40, -200); ctx.curve_to(-200, -120, -170, 0, 0, 0); ctx.curve_to(170, 0, 200, -120, 40, -200); ctx.close_path(); ctx.fill()
    rrect(ctx, -50, -240, 100, 50, 20); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-46, -205, 92, 16); ctx.fill()
    ctext(ctx, 0, -50, label, 110, hexc('#5A3420'))
    ctx.restore()

def coin(ctx, x, y, r):
    setc(ctx, GOLD); circle(ctx, x, y, r); ctx.fill(); setc(ctx, hexc('#F4D87A')); circle(ctx, x, y, r*0.65); ctx.fill()

def qmark(ctx, x, y, s, t):
    ctext(ctx, x, y + math.sin(t*5)*10, '?', 220*s, YELLOW)

def desk(ctx, y=1200):
    setc(ctx, hexc('#6A4426')); ctx.rectangle(140, y, 800, 40); ctx.fill(); ctx.rectangle(180, y + 40, 40, 200); ctx.fill(); ctx.rectangle(860, y + 40, 40, 200); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # France started a war over pastries?
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.2)), 540, 1000, t, 2)
    rays(ctx, t, base=hexc('#2C4E9A'), col=(1, 1, 1))
    cake(ctx, 540, 1250, 1.5)
    officer(ctx, 170, 1460, .55, FROFF, dict(look=(.9, -.1), brow=1, mouth=mtalk(t, 1.4, 2.6), la=(15, 10), ra=(150, 20), stache=True), hat='bicorne')
    officer(ctx, 910, 1460, .55, MEXOFF, dict(look=(-.9, -.1), brow=1, mouth=.6, la=(15, 10), ra=(150, 20), flip=-1, stache=True), hat='shako')
    big_card(ctx, 540, 330, 'ВОЙНА', 1.82, t, bg=RED, fg=WHITE, size=120, rot=-.04)
    big_card(ctx, 540, 540, 'ИЗ-ЗА ПИРОЖНЫХ?', 2.66, t, bg=WHITE, size=76, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.0, 1.06, smooth((t - 3.2)/1.5)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#3A4A5A'))
    for i, (x, out) in enumerate(((200, VIS1), (540, VIS2), (880, VIS3))):
        person(ctx, x, 1420, .62, out, dict(look=(.2*(1 - i), -.3), brow=.9, mouth=.7 if t < 3.7 else .2, la=(15, 10), ra=(15, -10), flip=1 if i < 2 else -1))
    big_card(ctx, 540, 380, 'НЕТ?', 3.26, t, bg=WHITE, size=120, rot=-.03)

def s3(ctx, t):  # Mexico, 1832
    cam(ctx, lerp(1.0, 1.07, smooth((t - 4.7)/3.1)), 540, 1000, t, 1)
    sky(ctx, hexc('#7FB8D8'), hexc('#F4D9A0'))
    setc(ctx, hexc('#F2C230')); circle(ctx, 860, 300, 110); ctx.fill()
    setc(ctx, hexc('#C9A070')); ctx.move_to(-800, 900); ctx.curve_to(100, 760, 600, 820, 1900, 780); ctx.line_to(1900, 1200); ctx.line_to(-800, 1200); ctx.close_path(); ctx.fill()
    adobe(ctx, -60, 1200, 400, 380, hexc('#E3B07A'))
    adobe(ctx, 380, 1200, 360, 460, hexc('#E8C48A'))
    adobe(ctx, 780, 1200, 380, 360, hexc('#D99A6A'))
    setc(ctx, hexc('#D9B27A')); ctx.rectangle(-800, 1200, 2700, 1300); ctx.fill()
    cactus(ctx, 120, 1420, .7); cactus(ctx, 960, 1440, .6)
    mex_flag(ctx, 420, 720, .7, t)
    person(ctx, 560, 1520, .5, VIS3, dict(look=(.3, 0), la=(15, 10), ra=(15, -10), smile=.4))
    big_card(ctx, 540, 330, 'МЕКСИКА', 4.72, t, bg=WHITE, fg=hexc('#2E8A4E'), size=110, rot=-.03)
    if t > 5.5: big_card(ctx, 540, 530, '1832', 5.54, t, bg=YELLOW, size=110, rot=.03)

def s4(ctx, t):  # officers wreck the shop and leave without paying
    cam(ctx, lerp(1.0, 1.08, smooth((t - 7.8)/4.75)), 540, 1000, t, 4*bump(t, 8.34) + 1)
    wreck = t > 8.34
    shop_interior(ctx, t, broken=1.0 if wreck else 0.0)
    baker(ctx, 540, 1420, .5, dict(look=(0, -.2) if not wreck else (.6, 0), brow=1 if wreck else .2, mouth=.8 if wreck else 0.05, smile=0 if wreck else .6,
                                    la=(150, 30) if wreck else (15, 10), ra=(150, 30) if wreck else (15, -10), sweat=wreck))
    counter(ctx)
    for x in (270, 810): cake(ctx, x, 1180, .45)
    leave = smooth((t - 10.7)/1.6)
    for i, (x0, out) in enumerate(((150, MEXOFF), (930, MEXOFF2))):
        x = lerp(x0, x0 + (-500 if i == 0 else 500), leave)
        fl = 1 if i == 0 else -1
        if leave > 0.05: fl = -fl
        officer(ctx, x, 1450, .52, out, dict(look=(.8*fl, -.2), brow=.4, smile=.7 if wreck else 0, mouth=mtalk(t, 8.3, 9.3) if not wreck else .1,
                                              la=(15, 10), ra=(15, -10), flip=fl, run=t*9 if leave > 0 else 0, stache=(i == 0)), hat='shako')
    crumbs(ctx, t, 8.34, 540, 1150)
    big_card(ctx, 540, 340, 'РЕМОНТЕЛЬ', 9.78, t, bg=WHITE, size=86, rot=-.03)
    if t > 11.3: big_card(ctx, 540, 540, 'НЕ ЗАПЛАТИВ!', 11.35, t, bg=RED, fg=WHITE, size=76, rot=.03)

def s5(ctx, t):  # baker demands 60 000, though the shop was worth under 1000
    cam(ctx, lerp(1.0, 1.07, smooth((t - 12.55)/5.1)), 540, 1000, t, 1)
    shop_interior(ctx, t, broken=1.0)
    baker(ctx, 330, 1460, .62, dict(look=(.8, -.2), brow=1, mouth=mtalk(t, 12.6, 14.9), la=(15, 10), ra=(150, 40)))
    hx, hy = hand_pos(330, 1460, .62, 1, (150, 40))
    bill(ctx, hx + 150, hy - 40, .95, '60 000', rot=.08)
    if t > 16.5:
        k = back_out((t - 16.53)/.35)
        ctx.save(); ctx.translate(790, 1340); ctx.scale(k, k)
        setc(ctx, hexc('#FBF7EC')); rrect(ctx, -180, -120, 360, 170, 26); ctx.fill()
        ctext(ctx, 0, 0, '< 1000', 80, hexc('#2E8A4E'))
        ctx.restore()
    big_card(ctx, 540, 330, '60 000 ПЕСО', 13.50, t, bg=YELLOW, size=96, rot=-.03)
    if t > 15.3: big_card(ctx, 540, 530, 'ЛАВКА СТОИЛА…', 15.32, t, bg=WHITE, size=70, rot=.03)

def s6(ctx, t):  # Mexico refuses
    cam(ctx, lerp(1.04, 1.1, smooth((t - 17.65)/1.2)), 540, 1000, t, 2*bump(t, 18.16))
    setc(ctx, hexc('#C8A27A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#B48E66'))
    for i in range(-4, 12): ctx.rectangle(i*140, -400, 10, 1700); ctx.fill()
    mex_flag(ctx, 700, 600, .9, t)
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    desk(ctx, 1180)
    shake = math.sin(t*16)*0.25 if t > 18.1 else 0
    ctx.save(); ctx.translate(540, 900); ctx.rotate(shake*0.3); ctx.translate(-540, -900)
    person(ctx, 540, 1460, .62, CLERK, dict(look=(0, 0), brow=1, mouth=mtalk(t, 18.1, 18.8), la=(140, 60), ra=(15, -10), stache=True))
    ctx.restore()
    bill(ctx, 760, 1120, .5, '60 000', rot=-.15)
    big_card(ctx, 540, 330, 'НЕТ!', 18.16, t, bg=RED, fg=WHITE, size=130, rot=-.03)

def s7(ctx, t):  # who stood up for the baker? France!
    cam(ctx, lerp(1.0, 1.08, smooth((t - 18.85)/3.25)), 540, 1000, t, 3*bump(t, 20.89))
    fr = t > 20.89
    rays(ctx, t, base=hexc('#2C4E9A') if fr else hexc('#2E3A4A'), col=(1, 1, 1) if fr else (0.96, 0.75, 0.24))
    if not fr:
        baker(ctx, 540, 1460, .66, dict(look=(.3, -.6), brow=.9, mouth=.3, la=(15, 10), ra=(15, -10), sweat=True))
        qmark(ctx, 260, 700, 1.0, t); qmark(ctx, 820, 660, .8, t + 1)
        big_card(ctx, 540, 330, 'КТО ВСТУПИЛСЯ?', 19.34, t, bg=WHITE, size=80, rot=-.03)
    else:
        fr_flag(ctx, 380, 560, 1.4, t, smooth((t - 20.89)/.4))
        baker(ctx, 280, 1480, .55, dict(look=(.8, -.4), smile=.8, brow=.2, la=(150, 30), ra=(150, 30)))
        officer(ctx, 800, 1480, .6, FROFF, dict(look=(-.8, -.1), brow=1, mouth=.6, la=(15, 10), ra=(150, 20), flip=-1, stache=True), hat='bicorne', ep=True)
        big_card(ctx, 540, 330, 'ФРАНЦИЯ!', 20.92, t, bg=WHITE, fg=hexc('#2C4E9A'), size=116, rot=-.03)

def s8(ctx, t):  # France demands 600 000
    cam(ctx, lerp(1.0, 1.08, smooth((t - 22.1)/2.65)), 540, 1000, t, 3*bump(t, 23.2))
    setc(ctx, hexc('#DCCBB0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#CDB998'))
    for i in range(-4, 12): ctx.rectangle(i*160, -400, 80, 1700); ctx.fill()
    fr_flag(ctx, 120, 300, 1.0, t)
    setc(ctx, hexc('#6A4426')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    officer(ctx, 380, 1460, .64, FROFF, dict(look=(.8, -.1), brow=1, mouth=mtalk(t, 22.2, 24.2), la=(15, 10), ra=(95, 20), stache=True), hat='bicorne', ep=True)
    hx, hy = hand_pos(380, 1460, .64, 1, (95, 20))
    k = 0.6 + 0.6*smooth((t - 23.2)/.4)
    bill(ctx, hx + 190*k, hy - 30, k, '600 000', rot=.06)
    big_card(ctx, 540, 300, 'УЖЕ', 22.91, t, bg=WHITE, size=80, rot=-.03)
    if t > 23.15: big_card(ctx, 540, 480, '600 000 ПЕСО', 23.2, t, bg=YELLOW, size=88, rot=.02)

def s9(ctx, t):  # 1838: French ships blockade the ports
    cam(ctx, lerp(1.0, 1.07, smooth((t - 24.75)/4.15)), 540, 1000, t, 1)
    sea_bg(ctx, t, y0=950)
    setc(ctx, hexc('#D9B27A')); ctx.move_to(-800, 950); ctx.curve_to(-200, 900, 0, 880, 200, 950); ctx.close_path(); ctx.fill()
    adv = smooth((t - 24.75)/2.6)
    for i, (x, y, s) in enumerate(((lerp(1000, 800, adv), 1200, .7), (lerp(1100, 380, adv), 1330, .8), (lerp(1250, 880, adv), 1460, .85))):
        ship(ctx, x, y, s, t, flip=-1)
    big_card(ctx, 540, 330, '1838', 24.94, t, bg=YELLOW, size=150, rot=-.03)
    if t > 27.7: big_card(ctx, 540, 540, 'БЛОКАДА', 27.78, t, bg=WHITE, fg=hexc('#2C4E9A'), size=90, rot=.03)

def s10(ctx, t):  # bombardment of the fortress near Veracruz
    cam(ctx, lerp(1.02, 1.1, smooth((t - 28.9)/2.15)), 540, 1000, t, 6*bump(t, 29.1) + 6*bump(t, 29.75))
    sea_bg(ctx, t, top=hexc('#E0A070'), bot=hexc('#F4D9A0'), y0=1150)
    mex_flag(ctx, 300, 730, .5, t)
    fortress(ctx, 300, 1220, 1.0)
    for (te, ex, ey) in ((29.15, 230, 1000), (29.75, 420, 1080), (30.3, 160, 1120)):
        explosion(ctx, ex, ey, .8, (t - te)/.6)
    ship(ctx, 900, 1360, .7, t, flip=-1, fire=(t - 29.06) if t > 29.06 else None)
    ship(ctx, 760, 1460, .8, t, flip=-1, fire=(t - 29.7) if t > 29.7 else None)
    big_card(ctx, 540, 330, 'БАХ!', 29.06, t, bg=RED, fg=WHITE, size=120, rot=-.04)
    if t > 30.3: big_card(ctx, 540, 530, 'ВЕРАКРУС', 30.36, t, bg=YELLOW, size=90, rot=.03)

def s11(ctx, t):  # Santa Anna charges and loses a leg
    cam(ctx, lerp(1.0, 1.08, smooth((t - 31.05)/3.2)), 540, 1000, t, 8*bump(t, 33.29) + 1)
    sky(ctx, hexc('#E0A070'), hexc('#F4D9A0'))
    setc(ctx, hexc('#C9A070')); ctx.rectangle(-800, 1150, 2700, 1400); ctx.fill()
    for i in range(5):
        setc(ctx, (0.9, 0.88, 0.84, 0.6)); circle(ctx, (i*260 + t*40) % 1400 - 150, 800 + (i % 2)*90, 120); ctx.fill()
    hit = t > 33.29
    if not hit:
        run = smooth((t - 31.4)/1.9)
        x = lerp(220, 520, run)
        santa(ctx, x, 1460, .62, dict(look=(.8, -.1), brow=1, mouth=mtalk(t, 32.1, 33.2), la=(15, 10), ra=(165, 10), run=t*10, stache=True))
        hx, hy = hand_pos(x, 1460, .62, 1, (165, 10))
        setc(ctx, hexc('#C9C9C9')); ctx.set_line_width(12); ctx.move_to(hx, hy); ctx.line_to(hx + 30, hy - 230); ctx.stroke()
        for i, sx in enumerate((-80, 60)):
            person(ctx, x - 260 + sx, 1500, .45, SOLD, dict(look=(.8, 0), brow=.8, la=(15, 10), ra=(150, 20), run=t*10 + i, mouth=.6)); shako(ctx, x - 260 + sx, 1500, .45)
    else:
        crutch(ctx, 612, 1460, .56)
        santa(ctx, 520, 1460, .62, dict(look=(0, -.4), brow=1, mouth=.9, la=(150, 40), ra=(15, -5), peg=True, sweat=True, stache=True))
        explosion(ctx, 620, 1360, 1.2, (t - 33.29)/.7)
    big_card(ctx, 540, 330, 'САНТА-АННА', 31.53, t, bg=WHITE, fg=hexc('#2E8A4E'), size=90, rot=-.03)
    if hit: big_card(ctx, 540, 530, 'МИНУС НОГА', 33.73, t, bg=RED, fg=WHITE, size=80, rot=.03)

def s12(ctx, t):  # buries the leg with military honours
    cam(ctx, lerp(1.0, 1.06, smooth((t - 34.25)/2.35)), 540, 1000, t, 1)
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8'))
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1150, 2700, 1400); ctx.fill()
    mex_flag(ctx, 900, 560, .9, t)
    coffin(ctx, 560, 1250, 1.0)
    boot(ctx, 520, 1112, .6)
    crutch(ctx, 149, 1470, .495)
    santa(ctx, 230, 1470, .55, dict(look=(.7, .3), brow=.9, mouth=.1, la=(15, 5), ra=(165, 70), peg=True, stache=True))
    for i, x in enumerate((780, 950)):
        person(ctx, x, 1500, .45, SOLD, dict(look=(-.7, .2), brow=.6, la=(15, 10), ra=(165, 70), flip=-1)); shako(ctx, x, 1500, .45)
    big_card(ctx, 540, 330, 'ПОХОРОНЫ НОГИ', 34.67, t, bg=WHITE, size=78, rot=-.03)
    if t > 35.35: big_card(ctx, 540, 520, 'С ПОЧЕСТЯМИ', 35.38, t, bg=YELLOW, size=76, rot=.03)

def s13(ctx, t):  # Mexico agrees to pay all 600 000
    cam(ctx, lerp(1.0, 1.07, smooth((t - 36.6)/3.1)), 540, 1000, t, 2*bump(t, 38.66))
    rays(ctx, t, base=hexc('#4A5A3A'))
    person(ctx, 240, 1460, .58, CLERK, dict(look=(.8, 0), brow=.9, mouth=.1, la=(15, 10), ra=(110, 60), sweat=True, stache=True))
    officer(ctx, 840, 1460, .58, FROFF, dict(look=(-.8, -.1), smile=.8, brow=.2, la=(15, 10), ra=(110, 60), flip=-1, stache=True), hat='bicorne', ep=True)
    give = smooth((t - 37.4)/1.0)
    moneybag(ctx, lerp(420, 640, give), 1180, .9, '$')
    for i in range(8):
        ph = ((t - 36.6)*1.1 + i/8) % 1
        coin(ctx, 540 + (i - 4)*70, 500 + ph*600, 30)
    big_card(ctx, 540, 330, 'ВСЕ 600 000', 38.66, t, bg=YELLOW, size=100, rot=-.03)

def s14(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 39.7)/2.2)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#5A3A44'))
    baker(ctx, 540, 1440, .66, dict(look=(0, -.1), smile=.9, la=(150, 30), ra=(150, 30), brow=.3))
    cake(ctx, 540, 640, .9)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 39.75, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.2), (s2, 4.7), (s3, 7.8), (s4, 12.55), (s5, 17.65), (s6, 18.85), (s7, 22.1), (s8, 24.75), (s9, 28.9),
      (s10, 31.05), (s11, 34.25), (s12, 36.6), (s13, 39.7), (s14, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
