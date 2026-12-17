# ---------- «Пекарь с „Титаника“»: Чарльз Джафин, 15 апреля 1912 ----------
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
NIGHT1 = hexc('#141B33'); NIGHT2 = hexc('#2E3A5E'); SEA = hexc('#1F3550'); SEA2 = hexc('#2B4868'); SEA3 = hexc('#3E6385')
HULL = hexc('#1A1A1F'); SUPER = hexc('#EDE6D6'); FUN = hexc('#D9A250'); WOOD = hexc('#9A6A3E'); WOOD2 = hexc('#7A5030')
ICE = hexc('#DDEEF6'); ICE2 = hexc('#B5D3E3')

CHEF = dict(top=hexc('#F1ECE0'), pants=hexc('#3A3A44'), shoes=hexc('#1E1B1A'), buttons=hexc('#B9AE96'), hair=hexc('#5A3A26'), brow=hexc('#5A3A26'), beardc=hexc('#5A3A26'))
BAK1 = dict(top=hexc('#F1ECE0'), pants=hexc('#5B5A63'), shoes=hexc('#1E1B1A'), buttons=hexc('#B9AE96'), skin=SKIN2)
BAK2 = dict(top=hexc('#F1ECE0'), pants=hexc('#3E4A5E'), shoes=hexc('#1E1B1A'), buttons=hexc('#B9AE96'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
SAIL = dict(top=hexc('#2A3550'), pants=hexc('#2A3550'), shoes=hexc('#151515'), buttons=GOLD, hatc=hexc('#1A2238'))
LADYA = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#6B2A2E'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A1E16'))
LADYB = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#3E4A5E'), lady=True, hair=hexc('#A06A3A'), shoes=hexc('#2A1E16'), skin=SKIN2)
KID = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), hair=hexc('#7A4A2A'))
KID2 = dict(kind='dress', top=hexc('#E8C46A'), skirt=hexc('#D9A93A'), lady=True, hair=hexc('#3A2A20'), shoes=hexc('#2A1E16'))

def toque(ctx, x, y, s, flip=1):
    hx, hy = x, y - 680*s
    setc(ctx, hexc('#FBF8F0'))
    rrect(ctx, hx - 118*s, hy - 175*s, 236*s, 70*s, 14*s); ctx.fill()
    for dx, r in ((-80, 70), (0, 85), (80, 70)):
        circle(ctx, hx + dx*s, hy - 230*s, r*s); ctx.fill()
    setc(ctx, hexc('#E4DCC8')); ctx.rectangle(hx - 118*s, hy - 120*s, 236*s, 14*s); ctx.fill()

def chef(ctx, x, y, s, o, pose, hat=True):
    d = dict(stache=True); d.update(pose); person(ctx, x, y, s, o, d)
    if hat: toque(ctx, x, y, s)

def cap(ctx, x, y, s):
    hx, hy = x, y - 680*s
    setc(ctx, hexc('#1A2238')); rrect(ctx, hx - 125*s, hy - 160*s, 250*s, 60*s, 18*s); ctx.fill()
    setc(ctx, hexc('#0F1426')); ellipse(ctx, hx + 40*s, hy - 100*s, 140*s, 22*s); ctx.fill()
    setc(ctx, GOLD); circle(ctx, hx, hy - 130*s, 14*s); ctx.fill()

def stars_bg(ctx, t, n=60, seed=3):
    import random
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(-100, 1180); y = r.uniform(-100, 900); rr = r.uniform(2, 5)
        a = 0.5 + 0.5*math.sin(t*2 + i)
        setc(ctx, (1, 1, 0.9, 0.35 + 0.5*a)); circle(ctx, x, y, rr); ctx.fill()

def night(ctx, t):
    sky(ctx, NIGHT1, NIGHT2); stars_bg(ctx, t)

def sea(ctx, y0, t, col=SEA, col2=SEA2):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 2000); ctx.fill()
    setc(ctx, col2); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in range(8):
        for i in range(-4, 14):
            x = i*150 + (r % 2)*75 + math.sin(t*1.5 + r + i)*20; y = y0 + 40 + r*80
            ctx.move_to(x, y); ctx.curve_to(x + 20, y - 14, x + 40, y - 14, x + 60, y); ctx.stroke()

def titanic(ctx, x, y, s, ang=0.0, lights=1.0):
    """side view, bow to the right; origin = waterline amidships"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    # funnels (4, buff with black tops, raked aft)
    for fx in (250, 120, -10, -140):
        ctx.save(); ctx.translate(fx, -150); ctx.rotate(-0.1)
        setc(ctx, FUN); ctx.rectangle(-26, -170, 52, 175); ctx.fill()
        setc(ctx, HULL); ctx.rectangle(-26, -170, 52, 40); ctx.fill()
        ctx.restore()
    # masts
    setc(ctx, hexc('#6A5A48')); ctx.rectangle(430, -330, 8, 260); ctx.fill(); ctx.rectangle(-360, -320, 8, 250); ctx.fill()
    # superstructure
    setc(ctx, SUPER); ctx.rectangle(-330, -150, 650, 40); ctx.fill(); ctx.rectangle(-390, -110, 760, 45); ctx.fill()
    # hull
    setc(ctx, HULL); ctx.new_path(); ctx.move_to(-520, -70); ctx.line_to(540, -70); ctx.line_to(500, 60); ctx.line_to(-470, 60)
    ctx.curve_to(-500, 40, -520, 0, -520, -70); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E2F2A')); ctx.rectangle(-480, 30, 960, 30); ctx.fill()
    # lights
    setc(ctx, (0.98, 0.85, 0.45, lights))
    for i in range(30): circle(ctx, -440 + i*31, -40, 5); ctx.fill()
    for i in range(22): rrect(ctx, -360 + i*31, -100, 14, 14, 3); ctx.fill()
    for i in range(18): rrect(ctx, -300 + i*32, -140, 14, 12, 3); ctx.fill()
    ctx.restore()

def iceberg(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, ICE); ctx.move_to(-220, 0); ctx.line_to(-150, -180); ctx.line_to(-60, -150); ctx.line_to(20, -300); ctx.line_to(120, -160); ctx.line_to(220, 0); ctx.close_path(); ctx.fill()
    setc(ctx, ICE2); ctx.move_to(20, -300); ctx.line_to(120, -160); ctx.line_to(220, 0); ctx.line_to(60, 0); ctx.close_path(); ctx.fill()
    ctx.restore()

def lifeboat(ctx, x, y, s, col=hexc('#F1ECE0')):
    """origin at gunwale centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col); ctx.new_path(); ctx.move_to(-300, 0); ctx.line_to(300, 0); ctx.curve_to(280, 80, 200, 120, 0, 120); ctx.curve_to(-200, 120, -280, 80, -300, 0); ctx.close_path(); ctx.fill()
    setc(ctx, WOOD); ctx.rectangle(-300, -14, 600, 20); ctx.fill()
    setc(ctx, hexc('#C9C0AC')); ctx.set_line_width(4)
    for k in range(3): ctx.move_to(-260 + k*10, 30 + k*28); ctx.curve_to(-100, 40 + k*30, 100, 40 + k*30, 260 - k*10, 30 + k*28); ctx.stroke()
    ctx.restore()

def davit(ctx, x, y, s, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    setc(ctx, hexc('#3A3A44')); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.line_to(0, -260); ctx.curve_to(0, -340, 60, -360, 110, -330); ctx.stroke()
    ctx.restore()

def deckchair(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(20)
    setc(ctx, WOOD2)
    ctx.move_to(-120, 0); ctx.line_to(-110, -90); ctx.stroke(); ctx.move_to(130, 0); ctx.line_to(120, -70); ctx.stroke()
    setc(ctx, WOOD)
    ctx.move_to(-150, -230); ctx.line_to(-100, -90); ctx.line_to(80, -80); ctx.line_to(170, -60); ctx.stroke()
    setc(ctx, hexc('#C7A86A')); ctx.set_line_width(12)
    for k in range(4): ctx.move_to(-142 + k*12, -205 + k*34); ctx.line_to(-110 + k*12, -200 + k*34); ctx.stroke()
    ctx.restore()

def tumbler(ctx, x, y, s, fill=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0.85, 0.92, 0.96, 0.55)); ctx.move_to(-40, -100); ctx.line_to(40, -100); ctx.line_to(32, 0); ctx.line_to(-32, 0); ctx.close_path(); ctx.fill()
    if fill > 0:
        h = 60*fill
        setc(ctx, hexc('#C98A3A', 0.95)); ctx.move_to(-32 - 8*h/100, -h); ctx.line_to(32 + 8*h/100, -h); ctx.line_to(32, 0); ctx.line_to(-32, 0); ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, 0.6)); ctx.rectangle(-28, -90, 8, 70); ctx.fill()
    ctx.restore()

def bottle(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#4F7A4F')); rrect(ctx, -45, -200, 90, 200, 24); ctx.fill(); rrect(ctx, -16, -290, 32, 110, 10); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, -38, -140, 76, 70, 8); ctx.fill()
    setc(ctx, hexc('#8E3B36')); rrect(ctx, -18, -310, 36, 30, 6); ctx.fill()
    ctx.restore()

def bread(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C7783E')); ellipse(ctx, 0, 0, 90, 46); ctx.fill()
    setc(ctx, hexc('#E3A35E')); ctx.set_line_width(8)
    for dx in (-40, 0, 40): ctx.move_to(dx - 14, -26); ctx.line_to(dx + 14, 10); ctx.stroke()
    ctx.restore()

def clock(ctx, x, y, r, t, spin=1.0):
    setc(ctx, hexc('#FAF7F0')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, INK); ctx.set_line_width(r*0.08); circle(ctx, x, y, r); ctx.stroke()
    for i in range(12):
        a = i*math.pi/6; ctx.move_to(x + math.cos(a)*r*0.8, y + math.sin(a)*r*0.8); ctx.line_to(x + math.cos(a)*r*0.92, y + math.sin(a)*r*0.92); ctx.stroke()
    a1 = t*spin*6; a2 = t*spin*0.5
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(r*0.07); ctx.move_to(x, y); ctx.line_to(x + math.sin(a1)*r*0.75, y - math.cos(a1)*r*0.75); ctx.stroke()
    setc(ctx, RED); ctx.set_line_width(r*0.1); ctx.move_to(x, y); ctx.line_to(x + math.sin(a2)*r*0.5, y - math.cos(a2)*r*0.5); ctx.stroke()

def qmark(ctx, x, y, size, t, t_in):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctext(ctx, 0, 0, '?', size, YELLOW); ctx.restore()

def shiver_lines(ctx, x, y, t):
    setc(ctx, hexc('#9FD3F0')); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, dx in enumerate((-130, 130)):
        for k in range(3):
            xx = x + dx + (k*18 if dx > 0 else -k*18); yy = y - 40 + k*40 + math.sin(t*30 + k)*4
            ctx.move_to(xx, yy); ctx.line_to(xx + (16 if dx > 0 else -16), yy - 10); ctx.stroke()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-6.3
    cam(ctx, lerp(1.0, 1.1, smooth(t/6.3)), 540, 1000, t, 1)
    night(ctx, t)
    sea(ctx, 1000, t)
    titanic(ctx, 540, 1010, 0.95)
    # baker on the foreground deck
    setc(ctx, hexc('#6E4A2E')); ctx.rectangle(-800, 1330, 2700, 800); ctx.fill()
    setc(ctx, hexc('#C9C0AC')); ctx.rectangle(-800, 1250, 2700, 14); ctx.fill()
    for i in range(-4, 16): ctx.rectangle(i*90, 1250, 10, 90); ctx.fill()
    chef(ctx, 540, 1400, 0.5, CHEF, dict(look=(0.6, -0.3), smile=0.7 if t > 4.6 else 0, mouth=mtalk(t, 0.4, 4.6, 0), ra=(150, 20) if t > 4.2 else (25, 10)))
    if t > 4.2:
        k = back_out((t - 4.2)/0.3)
        tumbler(ctx, 540 + 160*0.5 + 70, 1400 - 680*0.5 - 40, 0.9*k, 0.7)
    qmark(ctx, 900, 640, 200, t, 1.4)
    big_card(ctx, 540, 260, '«ТИТАНИК»', 1.0, t, bg=YELLOW, fg=INK, size=80, rot=-0.02)

def s2(ctx, t):  # April 1912, ship sailing 6.3-8.85
    cam(ctx, lerp(1.0, 1.06, smooth((t - 6.3)/2.55)), 540, 1000, t, 1)
    night(ctx, t)
    sea(ctx, 1080, t)
    iceberg(ctx, 980, 1085, 0.9)
    titanic(ctx, lerp(380, 470, (t - 6.3)/2.55), 1090, 0.75)
    big_card(ctx, 540, 260, 'АПРЕЛЬ 1912', 6.5, t, bg=WHITE, fg=INK, size=84, rot=0.02)

def s3(ctx, t):  # Titanic is sinking 8.85-10.05
    u = (t - 8.85)/1.2
    cam(ctx, lerp(1.05, 1.12, smooth(u)), 540, 1000, t, 4)
    night(ctx, t)
    setc(ctx, SEA); ctx.rectangle(-800, 1080, 2700, 2000); ctx.fill()
    titanic(ctx, 540, 1100 + 30*u, 0.95, ang=0.1 + 0.05*u)
    sea(ctx, 1080, t)
    big_card(ctx, 540, 260, 'ТОНЕТ!', 9.4, t, bg=RED, fg=WHITE, size=96, rot=-0.03)

def galley(ctx):
    setc(ctx, hexc('#D9CBB0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#C9B996'))
    for i in range(-6, 14):
        for r in range(12): ctx.rectangle(i*120 + (r % 2)*60, r*80, 112, 72); ctx.fill()
    for ox in (60, 700):  # bread ovens
        setc(ctx, hexc('#5B6170')); rrect(ctx, ox, 500, 320, 420, 20); ctx.fill()
        setc(ctx, hexc('#2A2A30')); rrect(ctx, ox + 40, 600, 240, 140, 14); ctx.fill()
        setc(ctx, hexc('#F08A3A')); rrect(ctx, ox + 60, 640, 200, 80, 10); ctx.fill()
        setc(ctx, hexc('#2A2A30')); rrect(ctx, ox + 40, 780, 240, 100, 14); ctx.fill()
    setc(ctx, hexc('#8A6A4A')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#7A5A3A'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1200); ctx.fill()
    for (px, py) in ((180, 300), (900, 300)):  # portholes
        setc(ctx, hexc('#B79A72')); circle(ctx, px, py, 70); ctx.fill()
        setc(ctx, NIGHT2); circle(ctx, px, py, 52); ctx.fill()

def s4(ctx, t):  # chief baker sends bakers with bread 10.05-14.3
    cam(ctx, lerp(1.0, 1.07, smooth((t - 10.05)/4.25)), 540, 1000, t, 1)
    galley(ctx)
    chef(ctx, 540, 1380, 0.52, CHEF, dict(look=(1, 0), brow=0.6, mouth=mtalk(t, 11.9, 14.2, 13), ra=(110, 0) if t > 11.9 else (25, 10), la=(25, 10)))
    if t > 12.0:
        for i, (o, ph) in enumerate(((BAK1, 0), (BAK2, 1.3))):
            x = 760 + i*140 + (t - 12.0)*160
            person(ctx, x, 1400 + i*20, 0.4, o, dict(look=(1, 0), run=t*12 + ph, la=(150, 30), ra=(150, 30), mouth=0.3))
            toque(ctx, x, 1400 + i*20, 0.4)
            bread(ctx, x, 1400 + i*20 - 260*0.4 - 120, 0.6)
    else:
        for i, o in enumerate((BAK1, BAK2)):
            x = 760 + i*140
            person(ctx, x, 1400 + i*20, 0.4, o, dict(look=(-1, 0), la=(150, 30), ra=(150, 30)))
            toque(ctx, x, 1400 + i*20, 0.4)
            bread(ctx, x, 1400 + i*20 - 260*0.4 - 120, 0.6)
    tag_card(ctx, 180, 300, 720, 'ГЛАВНЫЙ ПЕКАРЬ', 'ЧАРЛЬЗ ДЖАФИН', hexc('#C7783E'), 10.3, t, col2=RED, icon='П')

def boatdeck(ctx, t):
    night(ctx, t)
    setc(ctx, SUPER); ctx.rectangle(-800, 700, 2700, 300); ctx.fill()
    setc(ctx, (0.98, 0.85, 0.45, 1))
    for i in range(-4, 14): rrect(ctx, i*110 + 20, 780, 50, 60, 8); ctx.fill()
    setc(ctx, hexc('#B89A70')); ctx.rectangle(-800, 1000, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#A68A64'))
    for i in range(-8, 22): ctx.rectangle(i*90, 1000, 6, 1400); ctx.fill()

def s5(ctx, t):  # puts women and children in the boats 14.3-16.5
    cam(ctx, lerp(1.0, 1.06, smooth((t - 14.3)/2.2)), 540, 1000, t, 1)
    boatdeck(ctx, t)
    davit(ctx, 120, 1000, 1.0); davit(ctx, 960, 1000, 1.0, -1)
    setc(ctx, hexc('#C9C0AC')); ctx.set_line_width(5)
    ctx.move_to(230, 670); ctx.line_to(250, 900); ctx.stroke(); ctx.move_to(850, 670); ctx.line_to(830, 900); ctx.stroke()
    # passengers inside the boat (drawn before the hull)
    for i, (x, o, s) in enumerate(((380, LADYA, 0.32), (520, KID2, 0.22), (660, LADYB, 0.32))):
        if t > 14.5 + i*0.4:
            person(ctx, x, 965, s, o, dict(look=(0, -0.4), brow=0.6, la=(30, 10), ra=(30, 10)))
    lifeboat(ctx, 540, 900, 1.0)
    # Joughin helping a boy into the boat
    chef(ctx, 860, 1420, 0.46, CHEF, dict(look=(-1, -0.4), mouth=mtalk(t, 14.4, 16.3, 12), la=(25, 10), ra=(140, 40), flip=-1))
    kx = lerp(700, 640, smooth((t - 14.6)/1.2)); ky = lerp(1420, 1300, smooth((t - 14.6)/1.2))
    person(ctx, kx, ky, 0.28, KID, dict(look=(-1, -0.5), la=(160, 10), ra=(160, 10), run=t*8))
    big_card(ctx, 540, 260, 'ЖЕНЩИН И ДЕТЕЙ', 14.9, t, bg=WHITE, fg=INK, size=66, rot=0.02)

def s6(ctx, t):  # a seat for him, he refuses 16.5-19.25
    cam(ctx, lerp(1.08, 1.16, smooth((t - 16.5)/2.75)), 540, 1050, t, 1)
    boatdeck(ctx, t)
    lifeboat(ctx, 300, 1000, 0.9)
    person(ctx, 260, 1050, 0.3, SAIL, dict(look=(1, 0), la=(30, 10), ra=(120, 40), mouth=mtalk(t, 16.6, 17.9, 10))); cap(ctx, 260, 1050, 0.3)
    lifeboat(ctx, 300, 1000, 0.9)
    no = t > 17.9
    chef(ctx, 760, 1400, 0.52, CHEF, dict(look=(-1 if not no else -0.3*math.sin(t*14), 0), brow=0.2 if not no else 0.9,
                                          mouth=0.3 if no else 0.05, la=(25, 10), ra=(160, 10) if no else (25, 10), flip=-1))
    big_card(ctx, 540, 260, 'МЕСТО В ШЛЮПКЕ', 16.7, t, bg=YELLOW, fg=INK, size=66, rot=-0.02)
    if no:
        big_card(ctx, 540, 460, 'ОТКАЗЫВАЕТСЯ', 18.2, t, bg=RED, fg=WHITE, size=60, rot=0.03)

def s7(ctx, t):  # goes to his cabin and has a drink 19.25-22.35
    cam(ctx, lerp(1.0, 1.08, smooth((t - 19.25)/3.1)), 540, 1000, t, 1)
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#6A4428'))
    for i in range(-6, 16): ctx.rectangle(i*140, -400, 16, 1800); ctx.fill()
    setc(ctx, hexc('#B79A72')); circle(ctx, 800, 600, 110); ctx.fill(); setc(ctx, NIGHT2); circle(ctx, 800, 600, 85); ctx.fill()
    setc(ctx, (1, 1, 0.9, 0.7)); circle(ctx, 770, 570, 5); ctx.fill(); circle(ctx, 830, 620, 4); ctx.fill()
    # bunk
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-100, 950, 420, 40); ctx.fill()
    setc(ctx, hexc('#E9E2CF')); ctx.rectangle(-100, 910, 400, 40); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    # little table
    setc(ctx, WOOD2); ctx.rectangle(640, 1080, 360, 34); ctx.fill(); ctx.rectangle(800, 1114, 40, 200); ctx.fill()
    bottle(ctx, 900, 1080, 0.6)
    drink = t > 20.6
    sip = smooth((t - 20.9)/0.5) if drink else 0
    chef(ctx, 470, 1400, 0.52, CHEF, dict(look=(1, -0.4 if drink else 0), lid=0.4 if drink else 0, smile=0.6 if t > 21.6 else 0,
                                          ra=(lerp(40, 160, smooth((t - 20.3)/0.4)), lerp(10, 60, sip)), la=(25, 10), run=0 if t > 20.2 else t*8))
    if t > 20.3:
        hx = 470 + math.sin(math.radians(lerp(40, 160, smooth((t - 20.3)/0.4))))*140*0.52 + 50
        tumbler(ctx, hx, lerp(1060, 990, sip), 0.8, 1 - 0.7*sip)
    else:
        tumbler(ctx, 720, 1080, 0.8, 1.0)
    if t > 21.6:
        setc(ctx, (0.9, 0.35, 0.35, 0.5)); circle(ctx, 470 - 78*0.52, 1400 - 680*0.52 + 52*0.52, 14); ctx.fill(); circle(ctx, 470 + 78*0.52, 1400 - 680*0.52 + 52*0.52, 14); ctx.fill()
    big_card(ctx, 540, 260, 'СТАКАНЧИК КРЕПКОГО', 20.9, t, bg=YELLOW, fg=INK, size=60, rot=0.02)

def s8(ctx, t):  # throws ~50 deck chairs overboard 22.35-26.3
    cam(ctx, lerp(1.0, 1.07, smooth((t - 22.35)/3.95)), 540, 1000, t, 2)
    night(ctx, t)
    sea(ctx, 1150, t)
    # deck edge on the left, rail
    setc(ctx, hexc('#B89A70')); ctx.move_to(-800, 1160); ctx.line_to(330, 1160); ctx.line_to(330, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, HULL); ctx.rectangle(320, 1160, 30, 1300); ctx.fill()
    setc(ctx, hexc('#C9C0AC')); ctx.rectangle(-800, 1010, 1150, 14); ctx.fill()
    for i in range(-8, 4): ctx.rectangle(i*90 + 340 - 4*90 + 360, 1010, 10, 150); ctx.fill()
    # stack of chairs
    for k in range(4): deckchair(ctx, 40, 1350 - k*40, 0.6)
    # flying chairs
    for k in range(6):
        t0 = 22.6 + k*0.55; u = (t - t0)/1.4
        if 0 < u < 1:
            x = lerp(240, 900 - (k % 3)*80, u); y = 1000 - 500*u + 650*u*u
            deckchair(ctx, x, y, 0.55, u*5 + k)
        elif u >= 1:
            fx = 900 - (k % 3)*80 + math.sin(t + k)*6
            deckchair(ctx, fx, 1190 + (k % 2)*60 + math.sin(t*2 + k)*6, 0.5, 0.15 + k*0.4)
    throw = (t*2.2) % 1
    chef(ctx, 200, 1420, 0.5, CHEF, dict(look=(1, -0.3), smile=0.3, mouth=0.4, la=(25, 10), ra=(lerp(60, 170, throw), lerp(60, 0, throw))), hat=False)
    big_card(ctx, 540, 260, '50 ШЕЗЛОНГОВ', 23.5, t, bg=WHITE, fg=INK, size=80, rot=-0.02)
    big_card(ctx, 540, 450, 'ЗА БОРТ!', 22.9, t, bg=RED, fg=WHITE, size=60, rot=0.03)

def stern(ctx, x, y, s, ang):
    """vertical stern section; origin at waterline centre"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, HULL); ctx.new_path(); ctx.move_to(-160, 300); ctx.line_to(-160, -700); ctx.curve_to(-160, -820, 160, -820, 160, -700); ctx.line_to(160, 300); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E2F2A')); ctx.rectangle(120, -680, 40, 980); ctx.fill()   # antifouling on keel side
    # propellers + rudder (keel side = right)
    setc(ctx, GOLD)
    for py in (-560, -420):
        ctx.save(); ctx.translate(210, py)
        for a in (0, 2.1, 4.2): ctx.save(); ctx.rotate(a); ellipse(ctx, 0, -34, 18, 40); ctx.fill(); ctx.restore()
        ctx.restore()
    setc(ctx, hexc('#7A2622')); ctx.rectangle(160, -760, 70, 140); ctx.fill()
    # deck rail on the left
    setc(ctx, hexc('#C9C0AC')); ctx.rectangle(-210, -760, 14, 1060); ctx.fill()
    for k in range(12): ctx.rectangle(-210, -740 + k*90, 50, 10); ctx.fill()
    setc(ctx, (0.98, 0.85, 0.45, 1))
    for k in range(9): circle(ctx, -60, -600 + k*95, 9); ctx.fill(); circle(ctx, 40, -600 + k*95, 9); ctx.fill()
    ctx.restore()

def s9(ctx, t):  # stern goes under, he holds on 26.3-29.85
    u = smooth((t - 26.3)/3.55)
    cam(ctx, lerp(1.0, 1.1, u), 540, 1000, t, 3)
    night(ctx, t)
    setc(ctx, SEA); ctx.rectangle(-800, 1250, 2700, 2000); ctx.fill()
    sy = lerp(1150, 1500, u)
    stern(ctx, 540, sy, 1.0, 0.12)
    # Joughin hanging on the rail
    hx = 540 + math.cos(0.12)*(-230) - math.sin(0.12)*(-640) + 0
    hy = sy + math.sin(0.12)*(-230) + math.cos(0.12)*(-640)
    chef(ctx, hx - 20, hy + 230, 0.34, CHEF, dict(look=(0, -0.6), brow=1.0, mouth=0.6, la=(170, 10), ra=(170, 10), run=t*4), hat=False)
    sea(ctx, 1250, t)
    big_card(ctx, 540, 260, 'ДО ПОСЛЕДНЕГО', 28.0, t, bg=YELLOW, fg=INK, size=70, rot=0.02)

def s10(ctx, t):  # in icy water ~2 hours 29.85-33.8
    cam(ctx, lerp(1.0, 1.08, smooth((t - 29.85)/3.95)), 540, 1050, t, 1)
    night(ctx, t)
    setc(ctx, SEA); ctx.rectangle(-800, 1150, 2700, 2000); ctx.fill()
    for (cx, s) in ((150, 0.5), (920, 0.6)):
        deckchair(ctx, cx, 1180 + math.sin(t*2 + cx)*8, s, 0.2)
    bob = math.sin(t*2.4)*12
    chef(ctx, 540, 1450 + bob, 0.55, CHEF, dict(look=(0, -0.3), brow=0.8, mouth=0.2 + 0.2*abs(math.sin(t*25)), la=(140, 30), ra=(140, 30)), hat=False)
    shiver_lines(ctx, 540, 1450 + bob - 680*0.55, t)
    setc(ctx, SEA); ctx.rectangle(-800, 1250 + bob*0.3, 2700, 2000); ctx.fill()
    sea(ctx, 1250 + bob*0.3, t, SEA, SEA3)
    if t > 31.9:
        k = back_out((t - 31.9)/0.35)
        ctx.save(); ctx.translate(820, 640); ctx.scale(k, k); clock(ctx, 0, 0, 120, t - 31.9, 3.0); ctx.restore()
    big_card(ctx, 540, 260, 'ЛЕДЯНАЯ ВОДА', 30.9, t, bg=hexc('#9FD3F0'), fg=INK, size=70, rot=-0.02)
    big_card(ctx, 380, 640, '~2 ЧАСА', 32.9, t, bg=RED, fg=WHITE, size=70, rot=0.03)

def s11(ctx, t):  # pulled out alive, only swollen feet 33.8-37.15
    cam(ctx, lerp(1.0, 1.07, smooth((t - 33.8)/3.35)), 540, 1000, t, 1)
    sky(ctx, hexc('#3E4A7A'), hexc('#E3A07A'))  # dawn
    setc(ctx, SEA); ctx.rectangle(-800, 1150, 2700, 2000); ctx.fill()
    sea(ctx, 1150, t)
    bob = math.sin(t*1.8)*8
    # sailor and Joughin sitting in the boat
    person(ctx, 320, 1270 + bob, 0.32, SAIL, dict(look=(1, 0), la=(60, 40), ra=(60, 40), smile=0.6)); cap(ctx, 320, 1270 + bob, 0.32)
    sw = smooth((t - 35.9)/0.5)
    chef(ctx, 600, 1270 + bob, 0.36, CHEF, dict(look=(0.4, 0.6) if t > 35 else (-0.5, 0), brow=0.8 if t > 35 else 0, mouth=mtalk(t, 35.2, 37.1, 11), smile=0.8 if t < 35 else 0,
                                                la=(40, 30), ra=(40, 30)), hat=False)
    lifeboat(ctx, 520, 1180 + bob, 0.95)
    # sits on the gunwale, legs dangle over the side, bare feet swell
    for i, dx in enumerate((-34, 34)):
        lx = 600 + dx; y0 = 1170 + bob; y1 = 1290 + bob
        setc(ctx, CHEF['pants']); rrect(ctx, lx - 24, y0, 48, y1 - y0, 18); ctx.fill()
        r = lerp(30, 52, sw) + (3*math.sin(t*10 + i) if sw > 0.9 else 0)
        setc(ctx, hexc('#E39A7E') if sw > 0.5 else SKIN)
        ellipse(ctx, lx + dx*0.3, y1 + r*0.9, r*0.85, r*1.15); ctx.fill()
        for k in range(5): circle(ctx, lx + dx*0.3 - r*0.62 + k*r*0.31, y1 + r*2.0 - abs(k - 2)*r*0.12, r*0.2); ctx.fill()
    if sw > 0.9:
        setc(ctx, RED); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            for k in range(3):
                x0 = 600 + side*(110 + k*6); y = 1330 + bob + (k - 1)*40
                ctx.move_to(x0, y); ctx.line_to(x0 + side*40, y + (k - 1)*14); ctx.stroke()
    big_card(ctx, 540, 260, 'ЖИВ!', 34.4, t, bg=GREEN, fg=WHITE, size=96, rot=-0.03)
    big_card(ctx, 540, 470, 'РАСПУХШИЕ НОГИ', 36.2, t, bg=WHITE, fg=RED, size=60, rot=0.02)

def s12(ctx, t):  # ending 37.15-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 37.15)/2.5)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.96, 0.75, 0.24))
    titanic(ctx, 540, 820, 0.7, lights=1.0)
    setc(ctx, SEA); ctx.rectangle(-800, 820, 2700, 300); ctx.fill()
    chef(ctx, 540, 1400, 0.5, CHEF, dict(look=(0, -0.2), smile=1.0, la=(170, 10), ra=(150, 30)))
    tumbler(ctx, 580 + 108*0.5 + math.sin(math.radians(150))*140*0.5 + math.sin(math.radians(180))*130*0.5, 1400 - 260*0.5 - 262*0.5 + math.cos(math.radians(150))*140*0.5 + math.cos(math.radians(180))*130*0.5 + 10 - 30, 0.7, 0.6)
    big_card(ctx, 540, 260, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.25, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 6.3, s1), (6.3, 8.85, s2), (8.85, 10.05, s3), (10.05, 14.3, s4), (14.3, 16.5, s5), (16.5, 19.25, s6),
          (19.25, 22.35, s7), (22.35, 26.3, s8), (26.3, 29.85, s9), (29.85, 33.8, s10), (33.8, 37.15, s11), (37.15, DUR + 0.1, s12)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
