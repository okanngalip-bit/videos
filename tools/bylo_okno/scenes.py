# ---------- «Полёт из окна»: Пражская дефенестрация, 23 мая 1618 ----------
STONE = hexc('#E8DCC0'); STONE2 = hexc('#D6C7A6'); STONE3 = hexc('#C2B08C')
ROOF = hexc('#B5523E'); SLATE = hexc('#5B6170'); SLATE2 = hexc('#474C59')
DUNG = hexc('#7A5230'); DUNG2 = hexc('#5E3D22'); DUNG3 = hexc('#94683E')
GRASS = hexc('#8FA86A'); GRASS2 = hexc('#76915A')

REG1 = dict(kind='robe', top=hexc('#26262C'), shoes=hexc('#151515'), trim=GOLD, collar=hexc('#F1ECE0'),
            hair=hexc('#3A2A20'), brow=hexc('#3A2A20'), beardc=hexc('#3A2A20'), hatc=hexc('#1A1A1F'))
REG2 = dict(kind='robe', top=hexc('#6B2A2E'), shoes=hexc('#151515'), trim=hexc('#E9E2CF'), collar=hexc('#F1ECE0'),
            hair=hexc('#8A8078'), brow=hexc('#6A6058'), beardc=hexc('#8A8078'), hatc=hexc('#1A1A1F'))
SECR = dict(top=hexc('#3E4A5E'), pants=hexc('#2A2A30'), shoes=hexc('#1E1B1A'), belt=hexc('#3A2A1F'), collar=hexc('#F1ECE0'),
            hatc=hexc('#2A2A30'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
NOB1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=GOLD, hatc=hexc('#2F4A6B'), feather=hexc('#F1ECE0'), collar=hexc('#F1ECE0'))
NOB2 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), belt=hexc('#8E3B36'), hatc=hexc('#5A3420'), feather=YELLOW,
            hair=hexc('#7A4A2A'), beardc=hexc('#7A4A2A'), collar=hexc('#F1ECE0'))
NOB3 = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hatc=hexc('#8E3B36'), feather=hexc('#F1ECE0'),
            skin=SKIN2, collar=hexc('#F1ECE0'))
PRI = dict(kind='robe', top=hexc('#3A3550'), shoes=hexc('#151515'), trim=hexc('#E9E2CF'), hatc=hexc('#2A2638'), hair=hexc('#8A8078'), brow=hexc('#6A6058'))
EMP = dict(kind='robe', top=hexc('#8E2F3A'), shoes=hexc('#151515'), trim=GOLD, collar=hexc('#F1ECE0'), hair=hexc('#3A2A20'),
           brow=hexc('#3A2A20'), beardc=hexc('#3A2A20'))
SOLD1 = dict(top=hexc('#B8C2CC'), sleeve=hexc('#8E3B36'), pants=hexc('#8E3B36'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hatc=hexc('#9AA4AE'))
SOLD2 = dict(top=hexc('#B8C2CC'), sleeve=hexc('#2F4A6B'), pants=hexc('#2F4A6B'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), hatc=hexc('#9AA4AE'), skin=SKIN2)

def head_c(x, y, s): return x, y - 680*s
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def noble(ctx, x, y, s, o, pose):
    d = dict(hat='beret'); d.update(pose); person(ctx, x, y, s, o, d)

def regent(ctx, x, y, s, o, pose):
    d = dict(hat='doctor', beard=50); d.update(pose); person(ctx, x, y, s, o, d)

def body_at(ctx, cx, cy, s, o, ang, pose, kind='noble'):
    """draw a person centred at (cx,cy), rotated by ang"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    d = dict(pose)
    if kind == 'regent': regent(ctx, 0, 405*s, s, o, d)
    else: noble(ctx, 0, 405*s, s, o, d)
    ctx.restore()

def flail(t, ph=0):
    a = math.sin(t*14 + ph); b = math.sin(t*11 + ph*1.3)
    return dict(la=(140 + 35*a, 40 + 30*b), ra=(140 - 35*a, 40 - 30*b), run=t*12 + ph, mouth=0.9, brow=1.0, look=(0, -1))

def stars(ctx, x, y, r, t, n=4):
    for i in range(n):
        a = t*3 + i*2*math.pi/n
        sx, sy = x + math.cos(a)*r, y + math.sin(a)*r*0.35
        setc(ctx, YELLOW); ctx.new_path()
        for k in range(10):
            rr = 22 if k % 2 == 0 else 9; aa = k*math.pi/5 - math.pi/2
            ctx.line_to(sx + math.cos(aa)*rr, sy + math.sin(aa)*rr)
        ctx.close_path(); ctx.fill()

def fly(ctx, x, y, t, ph=0):
    fx = x + math.sin(t*7 + ph)*40; fy = y + math.cos(t*9 + ph*2)*25
    setc(ctx, hexc('#1E1B1A')); circle(ctx, fx, fy, 8); ctx.fill()
    setc(ctx, (1, 1, 1, 0.7)); ellipse(ctx, fx - 8, fy - 8, 8, 5); ctx.fill(); ellipse(ctx, fx + 8, fy - 8, 8, 5); ctx.fill()

def heap(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, DUNG2); ellipse(ctx, 0, 0, 380, 150); ctx.fill()
    setc(ctx, DUNG); ctx.move_to(-380, 0); ctx.curve_to(-300, -200, -120, -260, 0, -250); ctx.curve_to(150, -250, 300, -190, 380, 0); ctx.close_path(); ctx.fill()
    setc(ctx, DUNG3)
    for (hx, hy, r) in ((-200, -100, 50), (-60, -180, 44), (110, -150, 52), (240, -70, 40), (20, -80, 36)):
        circle(ctx, hx, hy, r); ctx.fill()
    setc(ctx, hexc('#C7A86A'))  # straw
    ctx.set_line_width(7)
    for i in range(14):
        a = i*0.45; sx = -300 + i*45; sy = -60 - (i % 4)*40
        ctx.move_to(sx, sy); ctx.line_to(sx + math.cos(a)*50, sy - math.sin(a)*30); ctx.stroke()
    ctx.restore()
    for i in range(4): fly(ctx, x - 200*s + i*130*s, y - 330*s, t, i*1.7)

def stink(ctx, x, y, t, s=1.0):
    setc(ctx, (0.55, 0.7, 0.35, 0.55)); ctx.set_line_width(14*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3):
        bx = x + (i - 1)*90*s; ph = t*3 + i
        ctx.move_to(bx, y)
        for k in range(1, 7):
            ctx.line_to(bx + math.sin(ph + k*1.1)*22*s, y - k*35*s)
        ctx.stroke()

def paper(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#FAF6EA')); ctx.rectangle(-45, -60, 90, 120); ctx.fill()
    setc(ctx, hexc('#B9AE96')); ctx.set_line_width(5)
    for k in range(5): ctx.move_to(-30, -40 + k*20); ctx.line_to(30, -40 + k*20); ctx.stroke()
    ctx.restore()

def arch_window(ctx, x, y, w, h, glass=hexc('#9CC3D6'), frame=hexc('#5A3420'), open_=False):
    setc(ctx, frame); ctx.new_path(); ctx.move_to(x - 16, y + h + 16); ctx.line_to(x - 16, y + w/2)
    ctx.arc(x + w/2, y + w/2, w/2 + 16, math.pi, 2*math.pi); ctx.line_to(x + w + 16, y + h + 16); ctx.close_path(); ctx.fill()
    setc(ctx, glass); ctx.new_path(); ctx.move_to(x, y + h); ctx.line_to(x, y + w/2)
    ctx.arc(x + w/2, y + w/2, w/2, math.pi, 2*math.pi); ctx.line_to(x + w, y + h); ctx.close_path(); ctx.fill()
    if not open_:
        setc(ctx, frame); ctx.rectangle(x + w/2 - 6, y, 12, h); ctx.fill(); ctx.rectangle(x, y + h*0.5, w, 12); ctx.fill()
    setc(ctx, STONE3); ctx.rectangle(x - 30, y + h + 10, w + 60, 26); ctx.fill()

def palace(ctx, x, base, w, h, s=1.0, win=None):
    """long Renaissance palace block with red roof and window rows"""
    setc(ctx, STONE); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, ROOF); ctx.move_to(x - 20, base - h); ctx.line_to(x + 40, base - h - 110*s); ctx.line_to(x + w - 40, base - h - 110*s); ctx.line_to(x + w + 20, base - h); ctx.close_path(); ctx.fill()
    setc(ctx, STONE2); ctx.rectangle(x, base - 40*s, w, 40*s); ctx.fill()
    n = int(w/(90*s))
    for r in range(int(h/(140*s))):
        for i in range(n):
            wx = x + 30*s + i*90*s; wy = base - h + 40*s + r*140*s
            setc(ctx, win or hexc('#4E6E8E')); rrect(ctx, wx, wy, 40*s, 70*s, 8*s); ctx.fill()

def cathedral_vitus(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, SLATE)
    ctx.rectangle(-260, -520, 520, 520); ctx.fill()
    for tx in (-200, 200):  # twin west spires
        ctx.rectangle(tx - 60, -900, 120, 400); ctx.fill()
        ctx.move_to(tx - 70, -900); ctx.line_to(tx, -1180); ctx.line_to(tx + 70, -900); ctx.close_path(); ctx.fill()
    setc(ctx, SLATE2)
    ctx.rectangle(240, -1000, 170, 1000); ctx.fill()  # great south tower
    ctx.move_to(220, -1000); ctx.curve_to(260, -1120, 390, -1120, 430, -1000); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4E8E6E')); ctx.move_to(270, -1080); ctx.line_to(325, -1260); ctx.line_to(380, -1080); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C7D6DF')); circle(ctx, 0, -330, 80); ctx.fill()
    setc(ctx, SLATE); circle(ctx, 0, -330, 34); ctx.fill()
    setc(ctx, SLATE2)
    for dx in (-150, 0, 150):
        ctx.new_path(); ctx.move_to(dx - 40, 0); ctx.line_to(dx - 40, -150); ctx.arc(dx, -150, 40, math.pi, 2*math.pi); ctx.line_to(dx + 40, 0); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 325, -1270, 14); ctx.fill()
    ctx.restore()

def hradcany(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F4E3C0')):
    sky(ctx, top, bot)
    setc(ctx, (1, 1, 1, 0.8))
    for (cx, cy, r) in ((200 + t*8, 300, 60), (280 + t*8, 280, 80), (360 + t*8, 300, 60), (800 - t*6, 420, 50), (870 - t*6, 400, 70)):
        circle(ctx, cx, cy, r); ctx.fill()
    cathedral_vitus(ctx, 560, 1000, 0.62)
    palace(ctx, -140, 1080, 640, 330, 0.9)
    palace(ctx, 620, 1060, 560, 300, 0.9)
    setc(ctx, GRASS); ctx.move_to(-800, 1080); ctx.curve_to(0, 1040, 700, 1040, 1900, 1100); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    for i, hx in enumerate((-80, 220, 560, 860)):
        house(ctx, hx, 1360, 260, 220 + (i % 2)*60, HOUSE_COLS[(i + 1) % 5])
    setc(ctx, hexc('#7FA9C4')); ctx.rectangle(-800, 1360, 2700, 1100); ctx.fill()  # Vltava
    setc(ctx, (1, 1, 1, 0.35))
    for i in range(8): ctx.rectangle(-100 + i*170 + (t*40) % 170, 1420 + (i % 3)*60, 90, 8); ctx.fill()

def chancellery(ctx, win_x=700, open_=False):
    setc(ctx, hexc('#E3D3B0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#CDB98F'))
    for i in range(-6, 16): ctx.rectangle(i*180, -400, 14, 1700); ctx.fill()
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 960, 2700, 40); ctx.fill()  # dado rail
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1000, 2700, 300); ctx.fill()
    arch_window(ctx, win_x, 340, 260, 560, open_=open_)
    setc(ctx, hexc('#8C6A44')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#7A5A38'))
    for i in range(-8, 22): ctx.rectangle(i*130, 1300, 8, 1200); ctx.fill()

def table(ctx, x, y, w):
    setc(ctx, hexc('#5A3420')); ctx.rectangle(x, y, w, 30); ctx.fill()
    ctx.rectangle(x + 20, y + 30, 26, 170); ctx.fill(); ctx.rectangle(x + w - 46, y + 30, 26, 170); ctx.fill()
    setc(ctx, hexc('#2F6B4F')); ctx.rectangle(x - 10, y - 12, w + 20, 18); ctx.fill()
    paper(ctx, x + w*0.3, y - 30, 0.5, 1.4); paper(ctx, x + w*0.6, y - 26, 0.5, 1.6)
    setc(ctx, hexc('#2A2A30')); rrect(ctx, x + w*0.8, y - 60, 40, 50, 8); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.move_to(x + w*0.8 + 20, y - 60); ctx.line_to(x + w*0.8 + 60, y - 150); ctx.line_to(x + w*0.8 + 30, y - 60); ctx.close_path(); ctx.fill()

def castle_wall(ctx, off=0.0, win_y=300):
    """tall wall seen from outside, window near top; off scrolls down (camera falling)"""
    setc(ctx, STONE); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, STONE2)
    for r in range(-6, 30):
        yy = r*110 - off % 220 + (0 if True else 0)
        for i in range(-4, 14):
            rrect(ctx, i*200 + (r % 2)*100 - 60, yy + 8, 180, 94, 10); ctx.fill()

def burst(ctx, x, y, r, k, col=YELLOW, n=12):
    if k <= 0: return
    setc(ctx, col); ctx.new_path()
    for i in range(2*n):
        a = i*math.pi/n; rr = r*k*(1 if i % 2 == 0 else 0.5)
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def speed_lines(ctx, t, n=14, a=0.5):
    r = np.random.default_rng(3); setc(ctx, (1, 1, 1, a)); ctx.set_line_width(8)
    for i in range(n):
        x = r.uniform(0, 1080); L = r.uniform(150, 400); y = (r.uniform(0, 2400) - t*2600) % 2400 - 200
        ctx.move_to(x, y); ctx.line_to(x, y + L); ctx.stroke()

def cannon(ctx, x, y, s, flip=1, fire=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    setc(ctx, hexc('#2A2A30')); ctx.save(); ctx.rotate(-0.2); rrect(ctx, -40, -70, 300, 70, 30); ctx.fill(); ctx.restore()
    wheel(ctx, 0, 0, 60, 0)
    if fire > 0:
        setc(ctx, (0.95, 0.95, 0.92, 0.9*fire))
        for k in range(4): circle(ctx, 320 + k*60, -110 - k*20, 60 + k*15*(1 - fire)); ctx.fill()
    ctx.restore()

def pike(ctx, x, y, s):
    setc(ctx, hexc('#7A4F2A')); ctx.rectangle(x - 6*s, y - 1100*s, 12*s, 1000*s); ctx.fill()
    setc(ctx, hexc('#B8C2CC')); ctx.move_to(x - 16*s, y - 1100*s); ctx.line_to(x, y - 1200*s); ctx.line_to(x + 16*s, y - 1100*s); ctx.close_path(); ctx.fill()

def helmet(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, hexc('#9AA4AE')); ctx.new_path(); ctx.arc(0, -60, 135, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ctx.move_to(-200, -60); ctx.curve_to(-120, -30, 120, -30, 200, -60); ctx.line_to(200, -40); ctx.curve_to(120, -10, -120, -10, -200, -40); ctx.close_path(); ctx.fill()
    ctx.move_to(-20, -190); ctx.curve_to(0, -260, 0, -260, 20, -190); ctx.fill()
    ctx.restore()

def crown(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy - 118*s); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.move_to(-80, 0); ctx.line_to(-90, -90); ctx.line_to(-45, -50); ctx.line_to(0, -120); ctx.line_to(45, -50)
    ctx.line_to(90, -90); ctx.line_to(80, 0); ctx.close_path(); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, -40, 16); ctx.fill()
    ctx.restore()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-5.65: in Prague a dispute was settled through a window?
    cam(ctx, lerp(1.02, 1.12, smooth(t/5.65)), 540, 1000, t, 1 + 6*bump(t, 3.5, 0.4))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.96, 0.75, 0.24))
    setc(ctx, STONE); ctx.rectangle(240, 380, 600, 820); ctx.fill()
    setc(ctx, STONE2)
    for r in range(7):
        for i in range(3): rrect(ctx, 260 + i*200 + (r % 2)*40, 400 + r*115, 150, 90, 10); ctx.fill()
    arch_window(ctx, 410, 480, 260, 460, open_=True)
    # head of a regent peeking out, shocked
    if t > 1.2:
        k = back_out((t - 1.2)/0.4)
        ctx.save(); ctx.rectangle(410, 480, 260, 460); ctx.clip()
        regent(ctx, 540, 1360 - 230*k, 0.42, REG1, dict(look=(0, -0.5), mouth=0.8, brow=1.0, sweat=t > 2.5, la=(150, 30), ra=(150, 30)))
        ctx.restore()
    big_card(ctx, 540, 260, 'СПОР ЧЕРЕЗ ОКНО?!', 2.7, t, bg=YELLOW, fg=INK, size=66, rot=-0.03)
    big_card(ctx, 540, 1290, 'ПРАГА', 0.9, t, bg=RED, fg=WHITE, size=64, rot=0.03)

def s2(ctx, t):  # May 1618, Prague Castle 5.65-9.75
    cam(ctx, lerp(1.0, 1.08, smooth((t - 5.65)/4.1)), 540, 1000, t, 1)
    hradcany(ctx, t)
    tag_card(ctx, 70, 230, 660, 'ПРАЖСКИЙ ГРАД', 'май 1618', RED, 5.9, t, col2=hexc('#8E2F3A'), icon='П')

def s3(ctx, t):  # angry Protestant nobles burst in on the emperor's regents 9.75-13.9
    cam(ctx, lerp(1.0, 1.07, smooth((t - 9.75)/4.15)), 540, 1000, t, 1 + 6*bump(t, 11.8, 0.4))
    chancellery(ctx, win_x=420)
    table(ctx, 560, 1120, 420)
    regent(ctx, 700, 1300, 0.46, REG1, dict(look=(-1, 0), mouth=mtalk(t, 12.5, 13.8), brow=0.8 if t > 11.8 else 0.2,
                                            sweat=t > 11.8, la=(25, 10), ra=(60, 40)))
    regent(ctx, 920, 1300, 0.46, REG2, dict(look=(-1, 0), mouth=0.6 if t > 11.8 else 0.05, brow=0.9 if t > 11.8 else 0.1,
                                            la=(25, 10), ra=(25, 10), flip=-1))
    # door on the left bursts open
    k = smooth((t - 11.6)/0.25)
    setc(ctx, hexc('#3A2414')); ctx.rectangle(20, 620, 300, 680); ctx.fill()
    if k > 0:
        x = lerp(-300, 180, smooth((t - 11.7)/0.5))
        for i, (dx, o) in enumerate(((0, NOB1), (-150, NOB2), (-300, NOB3))):
            noble(ctx, x + dx + 60, 1330, 0.46, o, dict(look=(1, 0), brow=1.0, mouth=mtalk(t, 11.8, 13.9, 12 + i), run=t*9 + i,
                                                        ra=(110, 40), la=(30, 10)))
    setc(ctx, hexc('#6E4428')); ctx.save(); ctx.translate(20, 620); ctx.scale(1 - 0.85*k, 1); ctx.rectangle(0, 0, 300, 680); ctx.fill(); ctx.restore()
    tag_card(ctx, 40, 140, 760, 'ДВОРЯНЕ-ПРОТЕСТАНТЫ', 'в ярости', hexc('#2F4A6B'), 10.0, t, col2=RED, icon='!')
    big_card(ctx, 780, 470, 'НАМЕСТНИКИ', 12.4, t, bg=WHITE, fg=hexc('#8E2F3A'), size=56, rot=0.04)

def s4(ctx, t):  # word by word - grabbed and thrown out of the window 13.9-18.15
    cam(ctx, lerp(1.0, 1.08, smooth((t - 13.9)/4.25)), 540, 1000, t, 1 + 8*bump(t, 17.3, 0.5))
    chancellery(ctx, win_x=700, open_=True)
    # argument: nobles vs regent
    if t < 15.3:
        noble(ctx, 260, 1330, 0.46, NOB1, dict(look=(1, 0), brow=1.0, mouth=mtalk(t, 13.9, 14.6), ra=(100, 30), la=(30, 10)))
        regent(ctx, 560, 1330, 0.46, REG1, dict(look=(-1, 0), brow=0.8, mouth=mtalk(t, 14.6, 15.3), la=(25, 10), ra=(90, 40), flip=-1))
        big_card(ctx, 420, 470, 'СЛОВО ЗА СЛОВО...', 14.0, t, bg=WHITE, fg=INK, size=54, rot=-0.03)
    else:
        lift = smooth((t - 15.3)/0.5)
        throw = smooth((t - 16.9)/0.55)
        # two nobles carrying regent overhead toward the window
        nx = lerp(220, 380, lift)
        noble(ctx, nx, 1330, 0.46, NOB1, dict(look=(1, -1), brow=1.0, mouth=0.5, ra=(165, 10), la=(165, 10), run=t*8))
        noble(ctx, nx + 220, 1330, 0.46, NOB2, dict(look=(1, -1), brow=1.0, mouth=0.5, ra=(165, 10), la=(165, 10), run=t*8 + 2))
        bx = lerp(nx + 110, 860, throw); by = lerp(lerp(1300, 760, lift), 640, throw) - math.sin(throw*math.pi)*200
        sc = lerp(0.4, 0.28, throw)
        if throw < 1:
            ctx.save()
            if throw > 0.6:
                ctx.new_path(); ctx.move_to(700, 900); ctx.line_to(700, 470); ctx.arc(830, 470, 130, math.pi, 2*math.pi); ctx.line_to(960, 900); ctx.close_path(); ctx.clip()
            body_at(ctx, bx, by, sc, REG1, -math.pi/2 + throw*2.5, flail(t), kind='regent')
            ctx.restore()
        noble(ctx, 120, 1330, 0.46, NOB3, dict(look=(1, -0.5), smile=0.8, ra=(150, 20), la=(30, 10)))
        if t > 17.3: burst(ctx, 830, 600, 180, back_out((t - 17.3)/0.3)*(1 - smooth((t - 17.7)/0.4)), col=(1, 1, 1, 0.8))
        big_card(ctx, 420, 330, 'В ОКНО!', 16.9, t, bg=RED, fg=WHITE, size=80, rot=0.04)

def s5(ctx, t):  # and the secretary after them 18.15-20.0
    cam(ctx, lerp(1.0, 1.06, smooth((t - 18.15)/1.85)), 540, 1000, t, 1 + 4*bump(t, 19.2, 0.4))
    castle_wall(ctx)
    arch_window(ctx, 410, 200, 260, 460, glass=hexc('#3A2A20'), open_=True)
    # two regents already falling below
    for i, (o, x) in enumerate(((REG1, 280), (REG2, 800))):
        y = 820 + (t - 18.15)*160 + i*90
        body_at(ctx, x, y, 0.26, o, 0.6*math.sin(t*4 + i) + (0.4 if i else -0.4), flail(t, i), kind='regent')
    k = smooth((t - 18.5)/1.2)
    sx = lerp(540, 600, k); sy = lerp(470, 900, k*k)
    body_at(ctx, sx, sy, 0.3*lerp(0.7, 1, k), SECR, k*3.5, flail(t, 2))
    for i in range(5):
        if t > 18.6: paper(ctx, 540 + (i - 2)*130*k + math.sin(t*3 + i)*20, 520 + k*(250 + i*60), 0.7, t*2 + i)
    tag_card(ctx, 140, 1220, 700, 'А СЛЕДОМ...', 'секретарь!', hexc('#3E4A5E'), 18.9, t, col2=hexc('#2F4A6B'), icon='С')

def s6(ctx, t):  # fall more than 15 meters... and guess what happened next 20.0-22.95
    tt = t - 20.0
    cam(ctx, 1.05, 540, 1000, t, 3 + 5*bump(t, 20.2, 0.6))
    castle_wall(ctx, off=tt*900)
    speed_lines(ctx, t)
    for i, (o, x, kind) in enumerate(((REG1, 260, 'regent'), (REG2, 560, 'regent'), (SECR, 840, 'noble'))):
        y = 820 + math.sin(t*3 + i)*40 + i*70
        body_at(ctx, x, y, 0.3, o, math.sin(t*2.5 + i*2)*0.7 + t*0.6*(i - 1), flail(t, i*1.7), kind=kind)
    # height ruler
    setc(ctx, hexc('#2A2A30', 0.8)); ctx.rectangle(60, 200, 18, 1100); ctx.fill()
    for k in range(12): ctx.rectangle(60, 200 + k*100 - (tt*300) % 100, 50, 10); ctx.fill()
    big_card(ctx, 540, 280, '15+ МЕТРОВ', 20.4, t, bg=YELLOW, fg=INK, size=78, rot=-0.04)
    big_card(ctx, 540, 1240, 'ЧТО ДАЛЬШЕ?', 21.6, t, bg=WHITE, fg=hexc('#8E2F3A'), size=60, rot=0.03)

def s7(ctx, t):  # all three survived! 22.95-24.1
    cam(ctx, lerp(1.05, 1.12, smooth((t - 22.95)/1.15)), 540, 1050, t, 2 + 10*bump(t, 22.95, 0.5))
    castle_wall(ctx)
    setc(ctx, GRASS2); ctx.rectangle(-800, 1150, 2700, 1400); ctx.fill()
    heap(ctx, 540, 1330, 1.2, t)
    regent(ctx, 300, 1250, 0.36, REG1, dict(look=(0.5, -0.3), mouth=0.6, brow=0.6, la=(70, 30), ra=(25, 10)))
    stars(ctx, *head_c(300, 1250, 0.36), 90, t)
    regent(ctx, 780, 1250, 0.36, REG2, dict(look=(-0.5, -0.3), mouth=0.6, brow=0.6, la=(25, 10), ra=(70, 30), flip=-1))
    stars(ctx, *head_c(780, 1250, 0.36), 90, t + 1)
    noble(ctx, 540, 1200, 0.33, SECR, dict(look=(0, -0.5), smile=0.6, la=(160, 20), ra=(160, 20)))
    stars(ctx, *head_c(540, 1200, 0.33), 90, t + 2)
    burst(ctx, 540, 380, 300, back_out((t - 23.2)/0.35), col=YELLOW)
    big_card(ctx, 540, 380, 'ВЫЖИЛИ!', 23.2, t, bg=RED, fg=WHITE, size=86, rot=-0.04)

def s8(ctx, t):  # Catholics: the Virgin Mary saved them 24.1-26.8
    cam(ctx, lerp(1.0, 1.07, smooth((t - 24.1)/2.7)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#4C5E7A'), col=(1.0, 0.92, 0.6))
    setc(ctx, (1, 0.95, 0.75, 0.35)); circle(ctx, 540, 330, 220); ctx.fill()
    setc(ctx, (1, 0.97, 0.85, 0.7)); circle(ctx, 540, 330, 120); ctx.fill()
    setc(ctx, hexc('#4C5E7A')); ctx.rectangle(-800, 1300, 2700, 1300); ctx.fill()
    person(ctx, 280, 1380, 0.46, PRI, dict(hat='priest', look=(0.6, -1), mouth=mtalk(t, 24.3, 26.6), brow=0.4, ra=(160, 10), la=(160, 10)))
    regent(ctx, 760, 1380, 0.46, REG1, dict(look=(-0.4, -1), smile=0.8, la=(150, 30), ra=(25, 10), flip=-1))
    tag_card(ctx, 60, 520, 640, 'КАТОЛИКИ', 'это чудо!', GOLD, 24.3, t, col2=hexc('#8E2F3A'), icon='К')

def s9(ctx, t):  # Protestants laughed: they just landed in garbage and manure 26.8-30.5
    cam(ctx, lerp(1.0, 1.1, smooth((t - 26.8)/3.7)), 540, 1050, t, 1 + 4*bump(t, 29.8, 0.4))
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0'))
    setc(ctx, STONE); ctx.rectangle(-800, -400, 2700, 1350); ctx.fill()
    setc(ctx, GRASS2); ctx.rectangle(-800, 950, 2700, 1500); ctx.fill()
    heap(ctx, 540, 1180, 1.35, t)
    stink(ctx, 540, 820, t, 1.2)
    for i, (x, o) in enumerate(((140, NOB1), (930, NOB2))):
        lean = math.sin(t*10 + i)*0.05
        ctx.save(); ctx.translate(x, 1400); ctx.rotate(lean); ctx.translate(-x, -1400)
        noble(ctx, x, 1400, 0.42, o, dict(look=(0, -0.4), smile=1.0, lid=0.6, ra=(60, 80), la=(60, 80), flip=1 if i == 0 else -1))
        ctx.restore()
    tag_card(ctx, 60, 200, 700, 'ПРОТЕСТАНТЫ', 'ха-ха-ха!', hexc('#2F4A6B'), 27.0, t, col2=RED, icon='П')
    big_card(ctx, 540, 600, 'КУЧА НАВОЗА', 29.9, t, bg=hexc('#5E3D22'), fg=YELLOW, size=70, rot=-0.04)

def s10(ctx, t):  # the secretary rushed to Vienna 30.5-33.2
    cam(ctx, lerp(1.0, 1.06, smooth((t - 30.5)/2.7)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F4E3C0'))
    setc(ctx, GRASS); ctx.move_to(-800, 1050); ctx.curve_to(0, 950, 700, 1000, 1900, 950); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    off = (t - 30.5)*500
    for i in range(6):
        tx = (i*360 - off) % 2160 - 300
        setc(ctx, hexc('#6F8F5A')); ctx.rectangle(tx - 14, 900, 28, 130); ctx.fill(); circle(ctx, tx, 880, 90); ctx.fill()
    setc(ctx, hexc('#C9A57A')); ctx.rectangle(-800, 1150, 2700, 200); ctx.fill()
    # road sign
    sx = 860 - (t - 30.5)*80
    setc(ctx, hexc('#5A3420')); ctx.rectangle(sx - 12, 780, 24, 380); ctx.fill()
    setc(ctx, YELLOW); ctx.move_to(sx - 150, 760); ctx.line_to(sx + 120, 760); ctx.line_to(sx + 180, 830); ctx.line_to(sx + 120, 900); ctx.line_to(sx - 150, 900); ctx.close_path(); ctx.fill()
    ctext(ctx, sx - 5, 855, 'ВЕНА', 60, INK)
    # dust puffs
    for k in range(5):
        a = ((t*3 + k*0.2) % 1.0)
        setc(ctx, (0.9, 0.85, 0.75, 0.7*(1 - a))); circle(ctx, 300 - a*260, 1300 - a*40, 30 + a*50); ctx.fill()
    bob = abs(math.sin(t*12))*20
    noble(ctx, 430, 1330 - bob, 0.46, SECR, dict(look=(1, 0), mouth=0.6, brow=0.7, run=t*14, ra=(60 + 50*math.sin(t*14), 60), la=(60 - 50*math.sin(t*14), 60), sweat=True))
    for i in range(3): paper(ctx, 200 - i*120 - ((t*300) % 200), 900 + i*80 + math.sin(t*5 + i)*30, 0.5, t*3 + i)
    tag_card(ctx, 60, 230, 600, 'СЕКРЕТАРЬ', 'бегом в Вену', hexc('#3E4A5E'), 30.6, t, col2=hexc('#2F4A6B'), icon='С')

def s11(ctx, t):  # title: Baron von Hohenfall = Baron of the High Fall 33.2-36.3
    cam(ctx, lerp(1.0, 1.07, smooth((t - 33.2)/3.1)), 540, 1000, t, 1 + 4*bump(t, 34.9, 0.4))
    rays(ctx, t, base=hexc('#6B2A2E'), col=(0.96, 0.75, 0.24))
    setc(ctx, hexc('#8E2F3A')); ctx.rectangle(-800, 1300, 2700, 1300); ctx.fill()
    person(ctx, 760, 1380, 0.5, EMP, dict(beard=50, look=(-1, 0), smile=0.6, ra=(120, 0), la=(25, 10), flip=-1))
    crown(ctx, 760, 1380, 0.5)
    # sword touching the secretary's shoulder
    noble(ctx, 330, 1380, 0.46, SECR, dict(look=(1, -0.3), smile=1.0, la=(25, 10), ra=(25, 10)))
    if t > 34.9:  # gold medal on the new baron
        k = back_out((t - 34.9)/0.35)
        setc(ctx, GOLD); ctx.set_line_width(8); ctx.move_to(290, 1135); ctx.line_to(330, 1185); ctx.line_to(370, 1135); ctx.stroke()
        circle(ctx, 330, 1205, 26*k); ctx.fill(); setc(ctx, RED); circle(ctx, 330, 1205, 10*k); ctx.fill()
    big_card(ctx, 540, 260, 'БАРОН ФОН ХОЭНФАЛЛЬ', 33.35, t, bg=YELLOW, fg=INK, size=58, rot=-0.02)
    big_card(ctx, 540, 450, '«БАРОН ВЫСОКОГО ПАДЕНИЯ»', 34.9, t, bg=WHITE, fg=hexc('#8E2F3A'), size=46, rot=0.02)

def s12(ctx, t):  # and from this window the Thirty Years' War began 36.3-39.05
    cam(ctx, lerp(1.0, 1.08, smooth((t - 36.3)/2.75)), 540, 1000, t, 2 + 6*bump(t, 37.6, 0.5))
    sky(ctx, hexc('#6E5A5A'), hexc('#E3B07A'))
    setc(ctx, (0.25, 0.2, 0.2, 0.5))
    for (cx, cy, r) in ((150, 700, 160), (400, 640, 200), (750, 700, 180), (1000, 660, 150)): circle(ctx, cx, cy, r); ctx.fill()
    setc(ctx, hexc('#7A7A5A')); ctx.rectangle(-800, 1000, 2700, 1500); ctx.fill()
    for i, (x, o) in enumerate(((120, SOLD1), (330, SOLD2), (750, SOLD2), (960, SOLD1))):
        pike(ctx, x + (60 if i < 2 else -60), 1350, 0.42)
        noble(ctx, x, 1350, 0.4, o, dict(hat=None, look=(1 if i < 2 else -1, 0), brow=1.0, mouth=mtalk(t, 36.5, 39, 10 + i),
                                          ra=(120, 30) if i < 2 else (25, 10), la=(25, 10) if i < 2 else (120, 30), flip=1 if i < 2 else -1, run=t*6 + i))
        helmet(ctx, x, 1350, 0.4)
    cannon(ctx, 540, 1250, 0.6, 1, fire=max(0, 1 - (t - 37.6)/0.8) if t > 37.6 else 0)
    big_card(ctx, 540, 260, 'ТРИДЦАТИЛЕТНЯЯ ВОЙНА', 37.5, t, bg=RED, fg=WHITE, size=56, rot=-0.02)
    tag_card(ctx, 230, 420, 620, 'ВОЙНА', '1618–1648', hexc('#2A2A30'), 38.0, t, col2=RED, icon='В')

def s13(ctx, t):  # ending 39.05-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 39.05)/2.0)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.96, 0.75, 0.24))
    setc(ctx, STONE); ctx.rectangle(330, 400, 420, 700); ctx.fill()
    arch_window(ctx, 410, 480, 260, 420, open_=True)
    setc(ctx, GRASS2); ctx.rectangle(-800, 1100, 2700, 1400); ctx.fill()
    heap(ctx, 540, 1320, 1.0, t)
    for i, (x, o, kind) in enumerate(((330, REG1, 'regent'), (540, SECR, 'noble'), (750, REG2, 'regent'))):
        f = regent if kind == 'regent' else noble
        f(ctx, x, 1160 + (0 if i == 1 else 60), 0.3, o, dict(look=(0, -0.3), smile=1.0, la=(170, 10), ra=(170, 10)))
    big_card(ctx, 540, 260, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 39.15, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 5.65, s1), (5.65, 9.75, s2), (9.75, 13.9, s3), (13.9, 18.15, s4), (18.15, 20.0, s5), (20.0, 22.95, s6),
          (22.95, 24.1, s7), (24.1, 26.8, s8), (26.8, 30.5, s9), (30.5, 33.2, s10), (33.2, 36.3, s11), (36.3, 39.05, s12),
          (39.05, DUR + 0.1, s13)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
