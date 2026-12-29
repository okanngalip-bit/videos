# «Король под парковкой» (Ричард III, Лестер) — сцены. Все времена — время ролика (озвучка + VO_OFF 0.4)

def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def head_pos(x, y, s): return x, y - 680*s

KING = dict(top=hexc('#8E2E36'), sleeve=hexc('#6E1F28'), pants=hexc('#2A2A3A'), shoes=hexc('#1E1B1A'), belt=GOLD, buttons=GOLD, collar=hexc('#E9E2CF'))
KNIGHT = dict(top=hexc('#8A8F98'), sleeve=hexc('#6E737C'), pants=hexc('#5E626A'), shoes=hexc('#3A3A40'), belt=hexc('#8E3B36'))
KNIGHT2 = dict(KNIGHT, top=hexc('#2F4A6B'), belt=GOLD, skin=SKIN2)
MONK = dict(kind='robe', top=hexc('#7A6A58'), shoes=hexc('#3A2A1F'), trim=hexc('#5A4A3A'), hair=hexc('#5A4A3A'))
MONK2 = dict(MONK, top=hexc('#6A5A48'), skin=SKIN2)
WORK = dict(top=hexc('#B8763A'), pants=hexc('#4A3E30'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'))
PHIL = dict(top=hexc('#3E7A5E'), sleeve=hexc('#33664E'), pants=hexc('#2E3440'), shoes=hexc('#2A1E16'), lady=True, hair=hexc('#D9B26A'), brow=hexc('#A07A3A'), buttons=hexc('#E9E2CF'))
ARCH1 = dict(top=hexc('#F2C230'), sleeve=hexc('#E0B020'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), belt=hexc('#C9C9C9'))
ARCH2 = dict(ARCH1, top=hexc('#F08A2A'), sleeve=hexc('#D97A20'), skin=SKIN2)
ARCH3 = dict(ARCH1, lady=True, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
LAB = dict(kind='robe', top=hexc('#F4F1EA'), shoes=hexc('#2A2A2A'), trim=hexc('#D6D2C8'), hair=hexc('#5A3420'))
MIKE = dict(top=hexc('#B23A30'), sleeve=hexc('#B23A30'), pants=hexc('#3E5A7E'), shoes=hexc('#4A2E1C'), belt=hexc('#4A2E1C'), hair=hexc('#6A5040'), brow=hexc('#4A3020'))
VIS1 = dict(top=hexc('#C98A3A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'))
VIS2 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#8E3B36'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#3A2A1F'))
VIS3 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), skin=SKIN2, hair=hexc('#7A4A2A'))

# ---------- headgear & props ----------
def crown(ctx, x, y, s, tilt=0.0):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy - 118*s); ctx.rotate(tilt); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.move_to(-100, 30); ctx.line_to(-110, -60); ctx.line_to(-55, -15); ctx.line_to(0, -80); ctx.line_to(55, -15); ctx.line_to(110, -60); ctx.line_to(100, 30); ctx.close_path(); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, 5, 14); ctx.fill()
    setc(ctx, GREEN); circle(ctx, -55, 10, 10); ctx.fill(); circle(ctx, 55, 10, 10); ctx.fill()
    ctx.restore()

def hardhat(ctx, x, y, s, col=hexc('#F4F4F0')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.new_path(); ctx.arc(0, -78, 128, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, -155, -86, 310, 26, 12); ctx.fill()
    ctx.restore()

def helm(ctx, x, y, s):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, hexc('#9AA0A8')); ctx.new_path(); ctx.arc(0, -40, 135, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7A8088')); ctx.rectangle(-10, -175, 20, 120); ctx.fill()
    ctx.restore()

def hood(ctx, x, y, s, col):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.new_path(); ctx.move_to(-150, 80); ctx.curve_to(-175, -120, -110, -190, 0, -190)
    ctx.curve_to(110, -190, 175, -120, 150, 80); ctx.line_to(120, 80); ctx.curve_to(130, -60, 90, -125, 0, -128)
    ctx.curve_to(-90, -125, -130, -60, -120, 80); ctx.close_path(); ctx.fill()
    ctx.restore()

def king(ctx, x, y, s, pose, tilt=0.0):
    person(ctx, x, y, s, KING, pose); crown(ctx, x, y, s, tilt)

def car(ctx, x, y, s, col, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    setc(ctx, (0, 0, 0, 0.22)); ellipse(ctx, 0, 6, 250, 24); ctx.fill()
    setc(ctx, col); rrect(ctx, -240, -150, 480, 120, 40); ctx.fill()
    ctx.new_path(); ctx.move_to(-140, -148); ctx.curve_to(-110, -250, 110, -250, 150, -148); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#BFD8E6')); ctx.new_path(); ctx.move_to(-110, -150); ctx.curve_to(-90, -220, -10, -222, -8, -222); ctx.line_to(-8, -150); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.move_to(8, -150); ctx.line_to(8, -222); ctx.curve_to(80, -220, 110, -200, 120, -150); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F6E08A')); circle(ctx, 222, -100, 16); ctx.fill()
    for wx in (-140, 140):
        setc(ctx, hexc('#222226')); circle(ctx, wx, -30, 52); ctx.fill()
        setc(ctx, hexc('#A0A0A8')); circle(ctx, wx, -30, 20); ctx.fill()
    ctx.restore()

def lot_bg(ctx, t, top=hexc('#9CC6E0'), bot=hexc('#EADFC8'), y0=1150):
    sky(ctx, top, bot)
    for i, (bx, bw, bh, c) in enumerate(((-300, 420, 620, hexc('#B5654A')), (110, 380, 760, hexc('#C98A62')), (480, 360, 560, hexc('#A85A44')), (830, 460, 700, hexc('#C07A58')))):
        setc(ctx, c); ctx.rectangle(bx, y0 - bh, bw, bh); ctx.fill()
        setc(ctx, hexc('#F2D27A'))
        for r in range(int(bh/150)):
            for k in range(int(bw/110)):
                rrect(ctx, bx + 30 + k*110, y0 - bh + 50 + r*150, 60, 80, 8); ctx.fill()
    setc(ctx, hexc('#6E7076')); ctx.rectangle(-800, y0, 2700, 1500); ctx.fill()
    setc(ctx, hexc('#F2F2EE'))
    for i in range(-4, 12):
        ctx.save(); ctx.translate(i*260, y0 + 40); ctx.rectangle(0, 0, 14, 300); ctx.fill(); ctx.restore()

def letter_r(ctx, x, y, s, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s*0.55)
    if glow > 0:
        setc(ctx, (0.96, 0.75, 0.24, 0.35*glow)); circle(ctx, 0, 0, 260); ctx.fill()
    font_face(ctx, 380); ext = ctx.text_extents('R')
    setc(ctx, hexc('#F2F2EE')); ctx.move_to(-ext.width/2 - ext.x_bearing, ext.height/2); ctx.text_path('R'); ctx.fill()
    ctx.restore()

def skeleton(ctx, x, y, s, k=1.0):
    """lying skeleton, head to the left; spine is a strong S-curve (scoliosis)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    bone = hexc('#F1E8D2'); setc(ctx, bone); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # skull
    circle(ctx, -330, 0, 80); ctx.fill(); rrect(ctx, -300, 30, 70, 60, 16); ctx.fill()
    setc(ctx, hexc('#3A2E24')); circle(ctx, -350, -10, 20); ctx.fill(); circle(ctx, -305, -10, 20); ctx.fill()
    ctx.move_to(-330, 25); ctx.line_to(-340, 45); ctx.line_to(-320, 45); ctx.close_path(); ctx.fill()
    # wounds on skull (dark cracks)
    setc(ctx, hexc('#8E3B36')); ctx.set_line_width(7)
    ctx.move_to(-380, -50); ctx.line_to(-360, -30); ctx.line_to(-372, -12); ctx.stroke()
    ctx.move_to(-290, -62); ctx.line_to(-300, -40); ctx.stroke()
    # spine: S-curve
    setc(ctx, bone); ctx.set_line_width(26)
    ctx.move_to(-250, 0); ctx.curve_to(-160, -90 * k, -60, 90 * k, 60, 0); ctx.stroke()
    # vertebra ticks
    ctx.set_line_width(10)
    for i in range(1, 9):
        u = i/9; px = (1-u)**3*-250 + 3*(1-u)**2*u*-160 + 3*(1-u)*u*u*-60 + u**3*60
        py = 3*(1-u)**2*u*-90*k + 3*(1-u)*u*u*90*k
        ctx.move_to(px, py - 26); ctx.line_to(px, py + 26); ctx.stroke()
    # ribs
    ctx.set_line_width(10)
    for i in range(5):
        rx = -210 + i*36
        ctx.new_path(); ctx.arc(rx, -10 - 25*k*math.sin(i*0.6), 55, math.pi*1.15, math.pi*1.85); ctx.stroke()
        ctx.new_path(); ctx.arc(rx, 10 - 25*k*math.sin(i*0.6), 55, math.pi*0.15, math.pi*0.85); ctx.stroke()
    # pelvis
    ellipse(ctx, 90, 0, 45, 60); ctx.fill()
    # arms
    ctx.set_line_width(16)
    ctx.move_to(-220, -40); ctx.line_to(-110, -110); ctx.line_to(10, -90); ctx.stroke()
    ctx.move_to(-220, 40); ctx.line_to(-110, 110); ctx.line_to(10, 90); ctx.stroke()
    # legs
    ctx.set_line_width(20)
    ctx.move_to(110, -30); ctx.line_to(290, -50); ctx.line_to(450, -45); ctx.stroke()
    ctx.move_to(110, 30); ctx.line_to(290, 50); ctx.line_to(450, 45); ctx.stroke()
    for fy in (-45, 45): ellipse(ctx, 470, fy, 30, 18); ctx.fill()
    ctx.restore()

def rose(ctx, x, y, s, col=hexc('#F2F2EE')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col)
    for i in range(5):
        a = i*2*math.pi/5; circle(ctx, math.cos(a)*30, math.sin(a)*30, 26); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 0, 16); ctx.fill(); ctx.restore()

def banner(ctx, x, y, s, col, emblem=True, wave=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3E28')); ctx.rectangle(-8, -400, 16, 420); ctx.fill()
    setc(ctx, col); ctx.move_to(8, -400); ctx.curve_to(80, -420 + wave*20, 160, -380 - wave*20, 220, -400); ctx.line_to(220, -230); ctx.curve_to(160, -210 - wave*20, 80, -250 + wave*20, 8, -230); ctx.close_path(); ctx.fill()
    if emblem: rose(ctx, 115, -315, 1.2)
    ctx.restore()

def friary(ctx, x, base, s, col=hexc('#C9B08A'), dark=hexc('#8E7656'), broken=0.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.rectangle(-300, -500, 600, 500); ctx.fill()
    ctx.move_to(-330, -495); ctx.line_to(0, -760); ctx.line_to(330, -495); ctx.close_path(); ctx.fill()
    setc(ctx, dark)
    for dx in (-180, 0, 180):
        ctx.new_path(); ctx.move_to(dx - 45, -150); ctx.line_to(dx - 45, -330); ctx.arc(dx, -330, 45, math.pi, 2*math.pi); ctx.line_to(dx + 45, -150); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.move_to(-60, 0); ctx.line_to(-60, -100); ctx.arc(0, -100, 60, math.pi, 2*math.pi); ctx.line_to(60, 0); ctx.close_path(); ctx.fill()
    cross(ctx, 0, -820, 1.0)
    ctx.restore()

def grass_bg(ctx, top=hexc('#9CC3D6'), bot=hexc('#F0DDB8'), y0=1150, col=hexc('#8FA86A')):
    sky(ctx, top, bot)
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 1500); ctx.fill()

def dirt_pile(ctx, x, y, s):
    setc(ctx, hexc('#8A6440')); ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-200, 0); ctx.curve_to(-150, -140, 150, -140, 200, 0); ctx.close_path(); ctx.fill(); ctx.restore()

def shovel(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6A4426')); rrect(ctx, -10, -260, 20, 260, 8); ctx.fill()
    setc(ctx, hexc('#8A8F98')); ctx.move_to(-45, 0); ctx.line_to(45, 0); ctx.line_to(35, 90); ctx.line_to(0, 120); ctx.line_to(-35, 90); ctx.close_path(); ctx.fill()
    ctx.restore()

def maple(ctx, x, y, s, col=hexc('#D3322B')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col)
    pts = [(0, -100), (18, -60), (50, -70), (40, -20), (95, -35), (80, 0), (100, 15), (45, 40), (50, 60), (8, 50), (8, 100), (-8, 100), (-8, 50), (-50, 60), (-45, 40), (-100, 15), (-80, 0), (-95, -35), (-40, -20), (-50, -70), (-18, -60)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.fill(); ctx.restore()

def canada_flag(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3E28')); ctx.rectangle(-8, -10, 16, 420); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(8, 0, 300, 160); ctx.fill()
    setc(ctx, hexc('#D3322B')); ctx.rectangle(8, 0, 75, 160); ctx.fill(); ctx.rectangle(233, 0, 75, 160); ctx.fill()
    maple(ctx, 158, 82, 0.62)
    ctx.restore()

def helix(ctx, cx, cy, h, t):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    n = 26
    for i in range(n):
        yy = cy - h/2 + i*h/(n - 1); ph = i*0.5 + t*2.5
        x1 = cx + math.sin(ph)*150; x2 = cx - math.sin(ph)*150
        setc(ctx, (1, 1, 1, 0.5)); ctx.set_line_width(8); ctx.move_to(x1, yy); ctx.line_to(x2, yy); ctx.stroke()
        front = math.cos(ph) > 0
        setc(ctx, YELLOW if front else hexc('#6FB6E0')); circle(ctx, x1, yy, 20); ctx.fill()
        setc(ctx, hexc('#6FB6E0') if front else YELLOW); circle(ctx, x2, yy, 20); ctx.fill()

def checkmark(ctx, x, y, s, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*back_out(k), s*back_out(k))
    setc(ctx, GREEN); circle(ctx, 0, 0, 110); ctx.fill()
    setc(ctx, WHITE); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(-50, 0); ctx.line_to(-12, 40); ctx.line_to(55, -40); ctx.stroke(); ctx.restore()

def leicester_cathedral(ctx, x, base, s, col=hexc('#C9B08A'), dark=hexc('#8E7656')):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.rectangle(-380, -520, 760, 520); ctx.fill()
    ctx.rectangle(-110, -900, 220, 400); ctx.fill()
    ctx.move_to(-110, -900); ctx.line_to(0, -1350); ctx.line_to(110, -900); ctx.close_path(); ctx.fill()
    setc(ctx, dark)
    for dx in (-260, -130, 130, 260):
        ctx.new_path(); ctx.move_to(dx - 35, -150); ctx.line_to(dx - 35, -320); ctx.arc(dx, -320, 35, math.pi, 2*math.pi); ctx.line_to(dx + 35, -150); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.move_to(-70, 0); ctx.line_to(-70, -170); ctx.arc(0, -170, 70, math.pi, 2*math.pi); ctx.line_to(70, 0); ctx.close_path(); ctx.fill()
    for dx in (-50, 30): ctx.rectangle(dx, -820, 20, 140); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-5, -1410, 10, 70); ctx.fill()
    ctx.restore()

def tomb(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#3A3236')); rrect(ctx, -300, -40, 600, 60, 10); ctx.fill()
    setc(ctx, hexc('#E3DCCF')); ctx.move_to(-260, -40); ctx.line_to(-230, -230); ctx.line_to(230, -230); ctx.line_to(260, -40); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B9AFA0')); ctx.rectangle(-12, -225, 24, 180); ctx.fill(); ctx.rectangle(-80, -170, 160, 22); ctx.fill()
    ctx.restore()

def qmark(ctx, x, y, s, t):
    ctext(ctx, x, y + math.sin(t*5)*10, '?', 220*s, YELLOW)

# ---------- scenes ----------
def s1(ctx, t):  # a king under a car park
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.1)), 540, 980, t, 2)
    lot_bg(ctx, t, y0=950)
    # cut-away under the asphalt
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1110, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#7A5636'))
    for i in range(14): circle(ctx, (i*173) % 1100, 1200 + (i*97) % 300, 18 + (i % 3)*8); ctx.fill()
    setc(ctx, hexc('#5E6066')); ctx.rectangle(-800, 1080, 2700, 40); ctx.fill()
    car(ctx, 280, 1080, .8, hexc('#3E6EA8')); car(ctx, 820, 1080, .8, hexc('#D9483B'), -1)
    # king lies under the cars, peeks
    ctx.save(); ctx.translate(800, 1300); ctx.rotate(-math.pi/2)
    king(ctx, 0, 0, .62, dict(look=(-1, 0.6), brow=.8, mouth=.3, la=(160, 0), ra=(15, -10)))
    ctx.restore()
    big_card(ctx, 540, 330, 'КОРОЛЬ', 0.65, t, bg=YELLOW, size=110, rot=-.04)
    big_card(ctx, 540, 540, 'ПОД ПАРКОВКОЙ?', 2.5, t, bg=WHITE, size=78, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.0, 1.06, smooth((t - 3.1)/1.5)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#3A4A5A'))
    for i, (x, out) in enumerate(((200, VIS1), (540, VIS2), (880, VIS3))):
        person(ctx, x, 1420, .62, out, dict(look=(.2*(1 - i), -.3), brow=.9, mouth=.7 if t < 3.6 else .2, la=(15, 10), ra=(15, -10), flip=1 if i < 2 else -1))
    big_card(ctx, 540, 380, 'НЕТ?', 3.14, t, bg=WHITE, size=120, rot=-.03)

def s3(ctx, t):  # 1485
    cam(ctx, lerp(1.0, 1.07, smooth((t - 4.6)/2.6)), 540, 1000, t, 1)
    grass_bg(ctx, top=hexc('#C9A07A'), bot=hexc('#EAD2A8'), y0=1050, col=hexc('#7E9A5A'))
    for i, (x, c) in enumerate(((120, hexc('#B23A30')), (400, hexc('#F2F2EE')), (700, hexc('#2F4A6B')), (960, hexc('#B23A30')))):
        banner(ctx, x, 1120 + (i % 2)*40, .9, c, emblem=(c != hexc('#F2F2EE')), wave=math.sin(t*3 + i))
    for i, x in enumerate((60, 300, 560, 820, 1040)):
        person(ctx, x, 1440, .5, KNIGHT if i % 2 else KNIGHT2, dict(look=(.3, 0), la=(15, 10), ra=(150, 20), brow=.6)); helm(ctx, x, 1440, .5)
    big_card(ctx, 540, 400, '1485', 4.65, t, bg=YELLOW, size=150, rot=-.03)

def s4(ctx, t):  # Richard III dies at Bosworth
    cam(ctx, lerp(1.0, 1.1, smooth((t - 7.2)/3.0)), 540, 1000, t, 3 if t > 8.5 else 1)
    grass_bg(ctx, top=hexc('#C98A6A'), bot=hexc('#EAC89A'), y0=1100, col=hexc('#7E9A5A'))
    banner(ctx, 120, 1150, .8, hexc('#B23A30'), wave=math.sin(t*3)); banner(ctx, 980, 1150, .8, hexc('#2F4A6B'), wave=math.sin(t*3 + 1))
    hx = 540 + math.sin(t*8)*8
    king(ctx, hx, 1440, .62, dict(look=(.6, -.2), brow=1, mouth=mtalk(t, 7.3, 8.1), la=(150, 20), ra=(130, 40), run=0))
    for x in (130, 950):
        person(ctx, x, 1500, .5, KNIGHT2, dict(look=(.7 if x < 500 else -.7, 0), la=(15, 10), ra=(150, 30), brow=.8, flip=1 if x < 500 else -1)); helm(ctx, x, 1500, .5)
    big_card(ctx, 540, 330, 'РИЧАРД III', 7.3, t, bg=WHITE, fg=RED, size=100, rot=-.03)
    if t > 9.5: big_card(ctx, 540, 530, 'БОСВОРТ', 9.53, t, bg=YELLOW, size=80, rot=.03)

def s5(ctx, t):  # hastily buried in a friary
    cam(ctx, lerp(1.0, 1.06, smooth((t - 10.2)/1.9)), 540, 1000, t, 1)
    grass_bg(ctx, top=hexc('#8FB0C8'), bot=hexc('#E8D8B8'), y0=1150)
    friary(ctx, 540, 1150, .9)
    setc(ctx, hexc('#5A3E28')); ellipse(ctx, 540, 1350, 260, 60); ctx.fill()
    dirt_pile(ctx, 860, 1360, .8)
    for i, (x, out) in enumerate(((200, MONK), (880, MONK2))):
        person(ctx, x, 1440, .55, out, dict(look=(.7 if i == 0 else -.7, .5), la=(15, 10), ra=(120, 40), brow=.5, flip=1 if i == 0 else -1)); hood(ctx, x, 1440, .55, out['top'])
    shovel(ctx, 880 - 80, 1200, .9, -.5)
    big_card(ctx, 540, 320, 'НАСПЕХ', 10.5, t, bg=WHITE, size=96, rot=-.03)

def s6(ctx, t):  # friary pulled down, grave lost 500 years
    k = smooth((t - 12.0)/1.2)
    cam(ctx, lerp(1.0, 1.05, smooth((t - 12.05)/3.4)), 540, 1000, t, 4*bump(t, 12.4))
    grass_bg(ctx, top=hexc('#9CC3D6'), bot=hexc('#F0DDB8'), y0=1150)
    if k < 1:
        ctx.save(); ctx.translate(540, 1150); ctx.scale(1, 1 - k); ctx.translate(-540, -1150); friary(ctx, 540, 1150, .9); ctx.restore()
    if k > 0:
        setc(ctx, hexc('#B79A72'))
        for i in range(9): circle(ctx, 300 + i*60, 1150 - 30*math.sin(i*1.3)*k, 40*k); ctx.fill()
    # city grows over
    g = smooth((t - 13.3)/1.3)
    if g > 0:
        for i, (hx, w, h) in enumerate(((-100, 300, 600), (200, 320, 700), (560, 300, 560), (860, 320, 650))):
            ctx.save(); ctx.translate(0, 1150); ctx.scale(1, g); ctx.translate(0, -1150)
            house(ctx, hx, 1150, w, h, HOUSE_COLS[i % 5]); ctx.restore()
    big_card(ctx, 540, 360, '500 ЛЕТ', 14.47, t, bg=YELLOW, size=120, rot=.03)

def s7(ctx, t):  # 2012
    cam(ctx, lerp(1.0, 1.06, smooth((t - 15.5)/1.2)), 540, 1000, t, 1)
    lot_bg(ctx, t, y0=1150)
    car(ctx, 250, 1400, .8, hexc('#4F7A4F')); car(ctx, 830, 1400, .8, hexc('#E8C46A'), -1)
    big_card(ctx, 540, 400, '2012', 15.56, t, bg=YELLOW, size=150, rot=-.03)

def s8(ctx, t):  # Philippa Langley comes to the Leicester car park
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.65)/4.2)), 540, 1000, t, 1)
    lot_bg(ctx, t, y0=1100)
    car(ctx, 160, 1250, .7, hexc('#3E6EA8')); car(ctx, 940, 1250, .7, hexc('#D9483B'), -1)
    walk = smooth((t - 16.7)/2.4)
    px = lerp(-80, 360, walk)
    person(ctx, px, 1420, .62, PHIL, dict(run=t*9 if walk < 1 else 0, look=(.8, .3) if t > 19.3 else (.7, 0), la=(25 + 20*math.sin(t*9)*(walk < 1), 10), ra=(25 - 20*math.sin(t*9)*(walk < 1), -10),
                                          mouth=mtalk(t, 19.3, 19.8), brow=.9 if t > 19.3 else .3))
    letter_r(ctx, 650, 1300, .75, glow=smooth((t - 20.4)/.4))
    big_card(ctx, 540, 300, 'ФИЛИППА ЛЭНГЛИ', 16.95, t, bg=WHITE, size=66, rot=-.02)
    if t > 18.56: big_card(ctx, 540, 480, 'ЛЕСТЕР', 18.6, t, bg=YELLOW, size=80, rot=.03)

def s9(ctx, t):  # the R means "reserved" — digging starts there
    cam(ctx, lerp(1.04, 1.12, smooth((t - 20.85)/3.9)), 540, 1050, t, 3*bump(t, 23.3))
    setc(ctx, hexc('#6E7076')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#F2F2EE')); ctx.rectangle(150, 500, 18, 1200); ctx.fill(); ctx.rectangle(912, 500, 18, 1200); ctx.fill()
    dig = smooth((t - 23.3)/.6)
    letter_r(ctx, 540, 1000, 1.5, glow=.6 + .4*math.sin(t*6))
    if dig > 0:
        setc(ctx, hexc('#8A6440')); ellipse(ctx, 540, 1250, 300*dig, 70*dig); ctx.fill()
        setc(ctx, hexc('#5A3E28')); ellipse(ctx, 540, 1250, 230*dig, 45*dig); ctx.fill()
    person(ctx, 240, 1520, .55, PHIL, dict(look=(.8, .6), ra=(110, 60), la=(15, 10), brow=.9, smile=.6 if t > 22.4 else 0))
    if t > 23.3:
        person(ctx, 850, 1520, .55, ARCH1, dict(look=(-.8, .6), la=(140, 30), ra=(110, 40), brow=.6, flip=-1)); hardhat(ctx, 850, 1520, .55)
        for i in range(6):
            ph = ((t - 23.3)*1.6 + i/6) % 1
            setc(ctx, hexc('#8A6440')); circle(ctx, 540 + (i - 2.5)*60*ph*2, 1230 - 420*ph + 500*ph*ph, 16); ctx.fill()
    big_card(ctx, 540, 330, '«РЕЗЕРВ»', 22.34, t, bg=WHITE, size=100, rot=-.03)
    if t > 23.3: big_card(ctx, 540, 530, 'КОПАЕМ ТУТ!', 23.3, t, bg=YELLOW, size=76, rot=.03)

def s10(ctx, t):  # skeleton with curved spine and skull wounds
    cam(ctx, lerp(1.0, 1.08, smooth((t - 24.75)/3.4)), 540, 1000, t, 1)
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7A5636'))
    for i in range(30): circle(ctx, (i*137) % 1200 - 60, (i*211) % 1700, 14 + (i % 4)*6); ctx.fill()
    setc(ctx, hexc('#6A4A2E')); rrect(ctx, 20, 660, 1040, 420, 40); ctx.fill()
    skeleton(ctx, 560, 870, 1.0, k=1.0)
    # spine highlight and skull highlight
    if t > 26.2:
        a = smooth((t - 26.2)/.3); setc(ctx, (0.96, 0.75, 0.24, 0.9*a)); ctx.set_line_width(10)
        ellipse(ctx, 450, 870, 200, 140); ctx.stroke()
    if t > 27.3:
        a = smooth((t - 27.3)/.3); setc(ctx, (0.85, 0.28, 0.23, 0.9*a)); ctx.set_line_width(10)
        circle(ctx, 230, 860, 120); ctx.stroke()
    for i, (x, out) in enumerate(((180, ARCH3), (900, ARCH2))):
        person(ctx, x, 1440, .45, out, dict(look=(.5 if i == 0 else -.5, -.8), brow=1, mouth=.8, la=(15, 10), ra=(15, -10), flip=1 if i == 0 else -1)); hardhat(ctx, x, 1440, .45)
    big_card(ctx, 540, 260, 'СКЕЛЕТ!', 25.5, t, bg=WHITE, size=100, rot=-.03)
    if t > 26.13: big_card(ctx, 540, 440, 'КРИВОЙ ПОЗВОНОЧНИК', 26.15, t, bg=YELLOW, size=58, rot=.02)

def s11(ctx, t):  # who proved it?
    cam(ctx, lerp(1.0, 1.06, smooth((t - 28.2)/1.6)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2E3A4A'))
    person(ctx, 540, 1430, .7, LAB, dict(look=(.3, -.6), brow=.9, la=(15, 10), ra=(150, 50), mouth=.3))
    qmark(ctx, 300, 600, 1.0, t); qmark(ctx, 790, 560, .8, t + 1)
    big_card(ctx, 540, 330, 'КТО ДОКАЗАЛ?', 28.7, t, bg=WHITE, size=86, rot=-.03)

def s12(ctx, t):  # Canadian carpenter Michael Ibsen
    cam(ctx, lerp(1.0, 1.07, smooth((t - 29.75)/3.0)), 540, 1000, t, 1)
    setc(ctx, hexc('#C8A27A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#B48E66'))
    for i in range(-4, 12): ctx.rectangle(i*140, -400, 10, 1700); ctx.fill()
    canada_flag(ctx, 640, 420, 1.0, t)
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    # workbench with a plank
    setc(ctx, hexc('#5A3E28')); ctx.rectangle(560, 1140, 440, 40); ctx.fill(); ctx.rectangle(580, 1180, 30, 140); ctx.fill(); ctx.rectangle(950, 1180, 30, 140); ctx.fill()
    setc(ctx, hexc('#E0B87A')); ctx.rectangle(600, 1100, 360, 40); ctx.fill()
    person(ctx, 330, 1460, .66, MIKE, dict(look=(-.2, -.2), smile=.7, la=(15, 10), ra=(140, 50), brow=.4, stache=False))
    big_card(ctx, 540, 820, 'МАЙКЛ ИБСЕН', 30.4, t, bg=WHITE, size=78, rot=-.02)
    if t > 31.6: big_card(ctx, 540, 1000, 'РОДСТВЕННИК', 31.6, t, bg=YELLOW, size=68, rot=.03)

def s13(ctx, t):  # DNA matched
    cam(ctx, lerp(1.0, 1.06, smooth((t - 32.75)/1.4)), 540, 960, t, 2*bump(t, 33.4))
    setc(ctx, hexc('#2E4A5E')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    helix(ctx, 540, 1000, 900, t)
    big_card(ctx, 540, 330, 'ДНК', 32.79, t, bg=WHITE, size=120, rot=-.03)
    checkmark(ctx, 540, 1000, 1.2, smooth((t - 33.42)/.35))

def s14(ctx, t):  # reburied in Leicester Cathedral, 2015
    cam(ctx, lerp(1.0, 1.06, smooth((t - 34.1)/2.7)), 540, 1000, t, 1)
    grass_bg(ctx, top=hexc('#9CC6E0'), bot=hexc('#F0E2BC'), y0=1150, col=hexc('#9AA07A'))
    leicester_cathedral(ctx, 540, 1150, .85)
    tomb(ctx, 540, 1360, .8)
    for i, (x, out) in enumerate(((130, VIS1), (950, VIS2))):
        person(ctx, x, 1480, .5, out, dict(look=(.6 if i == 0 else -.6, .2), la=(15, 10), ra=(15, -10), smile=.5, flip=1 if i == 0 else -1))
    big_card(ctx, 540, 300, '2015', 34.2, t, bg=YELLOW, size=130, rot=-.03)
    if t > 36.3: big_card(ctx, 540, 500, 'СОБОР', 36.31, t, bg=WHITE, size=86, rot=.02)

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.75)/2.1)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#5A3A44'))
    king(ctx, 540, 1430, .7, dict(look=(0, -.1), smile=.8, la=(150, 30), ra=(150, 30), brow=.3))
    big_card(ctx, 540, 330, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 36.77, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.1), (s2, 4.6), (s3, 7.2), (s4, 10.2), (s5, 12.05), (s6, 15.5), (s7, 16.65), (s8, 20.85), (s9, 24.75),
      (s10, 28.2), (s11, 29.75), (s12, 32.75), (s13, 34.1), (s14, 36.75), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
