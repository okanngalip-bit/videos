# «Голубь Шер Ами» — сцены. Все времена — время ролика (озвучка + VO_OFF 0.4)

def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
def head_pos(x, y, s): return x, y - 680*s

OD = hexc('#6B6B3E'); OD2 = hexc('#5A5A34'); FG = hexc('#6E7468'); FG2 = hexc('#5C6157')
US1 = dict(top=OD, sleeve=hexc('#4E4E2C'), pants=OD2, shoes=hexc('#3A2A1F'), belt=hexc('#8A7A4A'), buttons=hexc('#B89A4A'))
US2 = dict(US1, skin=SKIN2)
US3 = dict(US1, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
MAJ = dict(top=hexc('#6E6A3E'), sleeve=hexc('#4A472A'), pants=hexc('#6A5E3E'), shoes=hexc('#2A1E16'), belt=hexc('#4A2E1C'), buttons=GOLD, collar=None)
GER = dict(top=FG, sleeve=hexc('#4E534A'), pants=FG2, shoes=hexc('#2A1E16'), belt=hexc('#2A2420'), buttons=hexc('#A8A8A0'))
GER2 = dict(GER, skin=SKIN2)
SIG = dict(US1, top=hexc('#7A7244'))
VIS1 = dict(top=hexc('#C98A3A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'))
VIS2 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#8E3B36'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#3A2A1F'))
VIS3 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), skin=SKIN2, hair=hexc('#7A4A2A'))

# ---------- helmets & soldiers ----------
def brodie(ctx, x, y, s, col=hexc('#5E5E36')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ellipse(ctx, 0, -92, 190, 34); ctx.fill()           # wide flat brim
    ctx.new_path(); ctx.arc(0, -96, 118, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()  # shallow dome
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 0, -86, 190, 14); ctx.fill()
    ctx.restore()

def stahl(ctx, x, y, s, col=hexc('#565C52')):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col)
    ctx.new_path(); ctx.move_to(-150, -10); ctx.curve_to(-150, -230, 150, -230, 150, -10)
    ctx.line_to(165, 40); ctx.line_to(120, 30); ctx.line_to(118, -40); ctx.line_to(-118, -40); ctx.line_to(-120, 30); ctx.line_to(-165, 40); ctx.close_path(); ctx.fill()
    setc(ctx, (0, 0, 0, 0.2)); circle(ctx, -100, -60, 12); ctx.fill(); circle(ctx, 100, -60, 12); ctx.fill()
    ctx.restore()

def glasses(ctx, x, y, s, flip=1):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy + 8*s); ctx.scale(s*flip, s)
    setc(ctx, hexc('#2A2A2A')); ctx.set_line_width(9)
    for ex in (-46, 46): circle(ctx, ex, 0, 42); ctx.stroke()
    ctx.move_to(-6, -6); ctx.line_to(6, -6); ctx.stroke()
    ctx.restore()

def rifle(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6A4426')); rrect(ctx, -40, -18, 150, 36, 10); ctx.fill()
    setc(ctx, hexc('#3A3A3E')); rrect(ctx, 100, -10, 260, 18, 6); ctx.fill()
    ctx.restore()

def soldier(ctx, x, y, s, out=US1, pose=None, helm='us'):
    person(ctx, x, y, s, out, pose)
    if helm == 'us': brodie(ctx, x, y, s)
    elif helm == 'de': stahl(ctx, x, y, s)

def major(ctx, x, y, s, pose):
    person(ctx, x, y, s, MAJ, pose)
    glasses(ctx, x, y, s, pose.get('flip', 1))
    hx, hy = head_pos(x, y, s)
    # officer's campaign hat replaced by helmet with gold oak leaf on the collar
    brodie(ctx, x, y, s, col=hexc('#62603A'))
    setc(ctx, GOLD); ellipse(ctx, x + 70*s, y - 540*s, 16*s, 10*s); ctx.fill()

# ---------- pigeon ----------
PIG = hexc('#4C5060'); PIG_D = hexc('#353845'); PIG_L = hexc('#6A6F80')
def pigeon(ctx, x, y, s, t=0.0, fly=False, flap=0.0, flip=1, eye_hurt=False, leg_hurt=False, look=(0.3, 0), capsule=True, medal=False, wobble=0.0, blink=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(wobble); ctx.scale(s*flip, s)
    wa = math.sin(flap)  # -1..1
    if fly:  # far wing (behind body)
        ctx.save(); ctx.translate(-10, -30); ctx.rotate(-0.4 - 0.9*wa)
        setc(ctx, PIG_D); ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-60, -120, -160, -230, -250, -250); ctx.curve_to(-200, -150, -120, -40, -60, 10); ctx.close_path(); ctx.fill()
        ctx.restore()
    # tail
    setc(ctx, PIG_D); ctx.move_to(-80, -10); ctx.line_to(-215, -45 if not fly else -10); ctx.line_to(-220, 20 if not fly else 40); ctx.line_to(-80, 30); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#1E1F26')); ctx.move_to(-195, -40 if not fly else -8); ctx.line_to(-220, -45 if not fly else -10); ctx.line_to(-222, 20 if not fly else 40); ctx.line_to(-197, 16 if not fly else 34); ctx.close_path(); ctx.fill()
    # legs
    if not fly:
        setc(ctx, hexc('#C95A5A')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(25, 55); ctx.line_to(30, 118); ctx.stroke()
        if leg_hurt:
            ctx.move_to(-15, 55); ctx.line_to(-30, 100); ctx.stroke()
            setc(ctx, hexc('#F1ECE0')); rrect(ctx, -32, 64, 26, 26, 6); ctx.fill()
        else:
            ctx.move_to(-15, 55); ctx.line_to(-18, 118); ctx.stroke()
            setc(ctx, hexc('#C95A5A'))
            for d in (-18, 0, 18): ctx.move_to(-18, 118); ctx.line_to(-18 + d, 124); ctx.stroke()
        setc(ctx, hexc('#C95A5A'))
        for d in (-18, 0, 18): ctx.move_to(30, 118); ctx.line_to(30 + d + 6, 124); ctx.stroke()
    else:
        setc(ctx, hexc('#C95A5A')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-30, 40); ctx.line_to(-90, 70); ctx.stroke()
        if leg_hurt:
            ctx.move_to(-10, 45); ctx.line_to(-30, 115 + 8*math.sin(t*9)); ctx.stroke()
        else:
            ctx.move_to(-10, 45); ctx.line_to(-75, 85); ctx.stroke()
    # body
    setc(ctx, PIG); ellipse(ctx, 0, 0, 125, 72); ctx.fill()
    setc(ctx, PIG_L); ellipse(ctx, 25, 22, 90, 45); ctx.fill()
    # neck + iridescent patch
    setc(ctx, PIG); ctx.move_to(40, -50); ctx.curve_to(60, -110, 90, -120, 120, -110); ctx.line_to(130, -40); ctx.curve_to(110, 10, 70, 20, 40, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3F8A6E')); ellipse(ctx, 98, -45, 34, 30); ctx.fill()
    setc(ctx, hexc('#7A4E8A', 0.8)); ellipse(ctx, 108, -32, 22, 18); ctx.fill()
    # head
    setc(ctx, PIG); circle(ctx, 115, -105, 50); ctx.fill()
    setc(ctx, hexc('#2A2A30')); ctx.move_to(158, -112); ctx.line_to(200, -100); ctx.line_to(158, -90); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#EDE8E0')); ellipse(ctx, 160, -112, 11, 7); ctx.fill()
    # eye (big white, small pupil)
    if eye_hurt:
        setc(ctx, hexc('#F1ECE0')); ctx.save(); ctx.translate(118, -110); ctx.rotate(-0.35); rrect(ctx, -48, -13, 96, 26, 10); ctx.fill(); ctx.restore()
        setc(ctx, hexc('#C9B9A0')); ctx.set_line_width(4); ctx.move_to(105, -122); ctx.line_to(131, -100); ctx.stroke()
    else:
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, 125, -115, 22, 24 if not blink else 3); ctx.fill()
        if not blink:
            setc(ctx, hexc('#141414')); circle(ctx, 125 + look[0]*8, -115 + look[1]*8, 7); ctx.fill()
    # near wing
    if fly:
        ctx.save(); ctx.translate(10, -25); ctx.rotate(-0.25 - 1.0*wa)
        setc(ctx, PIG_L); ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(-40, -140, -150, -260, -260, -290); ctx.curve_to(-210, -170, -130, -40, -70, 20); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#24252C'))
        for k in (0.45, 0.62):
            ctx.save(); ctx.translate(-260*k, -290*k + 30); ctx.rotate(-0.9); rrect(ctx, -40, -8, 80, 16, 8); ctx.fill(); ctx.restore()
        ctx.restore()
    else:
        ctx.save(); ctx.translate(-20, -8); ctx.rotate(-0.12)
        setc(ctx, PIG_D); ellipse(ctx, 0, 0, 100, 52); ctx.fill()
        setc(ctx, hexc('#24252C'))
        for bx in (-20, 20):
            ctx.save(); ctx.translate(bx, 0); ctx.rotate(0.55); rrect(ctx, -6, -34, 12, 68, 6); ctx.fill(); ctx.restore()
        ctx.restore()
    if leg_hurt and not fly:
        pass
    if capsule:
        cx, cy = (-18, 92) if not fly else (-45, 66)
        if leg_hurt and fly: cx, cy = (-22, 90 + 8*math.sin(t*9))
        if leg_hurt and not fly: cx, cy = (-26, 84)
        setc(ctx, hexc('#B8BCC4')); rrect(ctx, cx - 14, cy - 22, 28, 44, 10); ctx.fill()
        setc(ctx, hexc('#8A8E96')); ctx.rectangle(cx - 14, cy - 4, 28, 6); ctx.fill()
    if medal:
        croix(ctx, 70, 30, 0.42)
    ctx.restore()

def croix(ctx, x, y, s):
    """Croix de Guerre: bronze cross pattée, green ribbon with red stripes, palm"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2F8A4A')); ctx.rectangle(-60, -200, 120, 110); ctx.fill()
    setc(ctx, hexc('#C8322B'))
    for i in range(7): ctx.rectangle(-52 + i*16, -200, 6, 110); ctx.fill()
    setc(ctx, hexc('#A9874A')); ellipse(ctx, 0, -145, 40, 12); ctx.fill()  # palm
    setc(ctx, hexc('#B8893A'))
    for a in range(4):
        ctx.save(); ctx.rotate(a*math.pi/2)
        ctx.move_to(-22, -20); ctx.line_to(-50, -100); ctx.line_to(50, -100); ctx.line_to(22, -20); ctx.close_path(); ctx.fill()
        ctx.restore()
    setc(ctx, hexc('#D9A93A')); circle(ctx, 0, 0, 40); ctx.fill()
    setc(ctx, hexc('#B8893A')); circle(ctx, 0, 0, 26); ctx.fill()
    ctx.restore()

# ---------- props ----------
def explosion(ctx, x, y, r, k):
    """k: 0..1 life of explosion"""
    if k <= 0 or k >= 1: return
    rr = r*(0.4 + 0.8*smooth(k*2))
    a = 1 - smooth((k - 0.5)/0.5)
    setc(ctx, (0.45, 0.4, 0.36, 0.8*a))
    for i in range(6):
        ang = i*math.pi/3 + 0.3
        circle(ctx, x + math.cos(ang)*rr*0.6, y - rr*0.4 + math.sin(ang)*rr*0.45 - k*80, rr*0.45); ctx.fill()
    if k < 0.45:
        b = 1 - k/0.45
        setc(ctx, (1, 0.62, 0.15, b)); ctx.new_path()
        for i in range(18):
            ang = i*math.pi/9; q = rr*(1.0 if i % 2 == 0 else 0.5)
            ctx.line_to(x + math.cos(ang)*q, y - rr*0.3 + math.sin(ang)*q*0.8)
        ctx.close_path(); ctx.fill()
        setc(ctx, (1, 0.92, 0.5, b)); circle(ctx, x, y - rr*0.3, rr*0.35); ctx.fill()
    setc(ctx, (0.35, 0.26, 0.18, a))
    for i in range(8):
        ang = -math.pi*(0.15 + 0.7*i/7)
        d = rr*1.3*smooth(k*1.5)
        circle(ctx, x + math.cos(ang)*d, y + math.sin(ang)*d + k*k*200, 12); ctx.fill()

def muzzle(ctx, x, y, k, s=1.0):
    if k <= 0: return
    setc(ctx, (1, 0.85, 0.3, k)); ctx.new_path()
    for i in range(10):
        ang = i*math.pi/5; q = (60 if i % 2 == 0 else 24)*s
        ctx.line_to(x + math.cos(ang)*q, y + math.sin(ang)*q)
    ctx.close_path(); ctx.fill()

def tree(ctx, x, base, h, col=hexc('#5E7A4A'), trunk=hexc('#5A3E28')):
    setc(ctx, trunk); ctx.rectangle(x - 22, base - h, 44, h); ctx.fill()
    setc(ctx, col)
    for (dx, dy, r) in ((0, -h, 120), (-80, -h + 70, 95), (80, -h + 60, 100), (0, -h + 110, 90)):
        circle(ctx, x + dx, base + dy, r); ctx.fill()

def bush(ctx, x, y, s, col=hexc('#4F6E40')):
    setc(ctx, col)
    for (dx, dy, r) in ((-90, 0, 80), (0, -40, 100), (90, 0, 80), (40, 20, 70), (-40, 20, 70)):
        circle(ctx, x + dx*s, y + dy*s, r*s); ctx.fill()

def forest_bg(ctx, t, top=hexc('#A8BFA0'), bot=hexc('#E3D9B8'), smoke=0.0):
    sky(ctx, top, bot)
    setc(ctx, hexc('#8FA67E'))
    for i in range(8): ctx.rectangle(-200 + i*190, 300, 50, 1100); ctx.fill()
    for i in range(8): circle(ctx, -175 + i*190, 360, 140); ctx.fill()
    for i, x in enumerate((-60, 300, 760, 1120)):
        tree(ctx, x, 1300, 900 + (i % 2)*120)
    setc(ctx, hexc('#7A6A48')); ctx.move_to(-800, 1250); ctx.curve_to(0, 1200, 600, 1320, 1900, 1240); ctx.line_to(1900, 2600); ctx.line_to(-800, 2600); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6A5C3E'))
    for i in range(14): ellipse(ctx, -100 + i*100, 1340 + (i*37 % 60), 40, 12); ctx.fill()
    if smoke > 0:
        setc(ctx, (0.85, 0.82, 0.75, 0.35*smoke)); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()

def fields_bg(ctx, t):
    sky(ctx, hexc('#9CC3D6'), hexc('#F1E3C0'))
    clouds_(ctx, t)
    setc(ctx, hexc('#A9B97A')); ctx.move_to(-800, 1000); ctx.curve_to(0, 920, 600, 1050, 1900, 960); ctx.line_to(1900, 2600); ctx.line_to(-800, 2600); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9B57A')); ctx.move_to(-800, 1150); ctx.curve_to(200, 1100, 700, 1200, 1900, 1120); ctx.line_to(1900, 2600); ctx.line_to(-800, 2600); ctx.close_path(); ctx.fill()
    # trench line
    setc(ctx, hexc('#6E5A3A')); ctx.move_to(-800, 1330); ctx.curve_to(100, 1300, 600, 1380, 1900, 1320); ctx.line_to(1900, 1400); ctx.curve_to(600, 1450, 100, 1370, -800, 1400); ctx.close_path(); ctx.fill()
    # barbed wire posts
    setc(ctx, hexc('#4A3A28')); ctx.set_line_width(5)
    for i in range(9):
        px = -40 + i*140; ctx.rectangle(px, 1160, 12, 120); ctx.fill()
    for yy in (1185, 1225):
        ctx.move_to(-60, yy);
        for i in range(30): ctx.line_to(-60 + i*45, yy + (12 if i % 2 else -12))
        ctx.stroke()
    # little village with church
    for i, hx in enumerate((640, 760, 880)):
        setc(ctx, (hexc('#E9D9B0'), hexc('#E3B6A8'), hexc('#D9C49A'))[i]); ctx.rectangle(hx, 900, 100, 90); ctx.fill()
        setc(ctx, hexc('#8E3B36')); ctx.move_to(hx - 10, 905); ctx.line_to(hx + 50, 850); ctx.line_to(hx + 110, 905); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#E9DFC8')); ctx.rectangle(990, 820, 60, 170); ctx.fill()
    setc(ctx, hexc('#5A5A64')); ctx.move_to(985, 825); ctx.line_to(1020, 740); ctx.line_to(1055, 825); ctx.close_path(); ctx.fill()

def clouds_(ctx, t):
    setc(ctx, (1, 1, 1, 0.75))
    for (cx, cy, r) in ((130, 560, 55), (200, 540, 75), (280, 570, 50), (820, 700, 50), (890, 680, 68), (960, 705, 45)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()

def tricolor(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3E28')); ctx.rectangle(-8, -420, 16, 420); ctx.fill()
    for i, c in enumerate((hexc('#2F4A8A'), hexc('#F1ECE0'), hexc('#C8322B'))):
        setc(ctx, c); ctx.new_path()
        x0 = 8 + i*70
        for j in range(2):
            pass
        w0 = math.sin(t*4 + i)*10; w1 = math.sin(t*4 + i + 1)*10
        ctx.move_to(x0, -420 + w0); ctx.line_to(x0 + 70, -420 + w1); ctx.line_to(x0 + 70, -280 + w1); ctx.line_to(x0, -280 + w0); ctx.close_path(); ctx.fill()
    ctx.restore()

def basket(ctx, x, y, s, t, n=3):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#B8894A')); rrect(ctx, -230, -260, 460, 260, 30); ctx.fill()
    setc(ctx, hexc('#8E6232'))
    for i in range(7): ctx.rectangle(-230, -240 + i*36, 460, 8); ctx.fill()
    ctx.restore()
    for i in range(n):
        px = x + (-130 + i*130)*s; bob = math.sin(t*3 + i)*6
        pigeon(ctx, px, y - 230*s + bob, 0.55*s, t, look=(0.5 if i % 2 else -0.3, -0.2), flip=1 if i % 2 == 0 else -1, capsule=False, blink=(int(t*2 + i) % 7 == 0))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C99A5A')); rrect(ctx, -240, -160, 480, 160, 24); ctx.fill()
    setc(ctx, hexc('#9E7040'))
    for i in range(4): ctx.rectangle(-240, -140 + i*36, 480, 8); ctx.fill()
    ctx.restore()

def cannon(ctx, x, y, s, rot=-0.35, recoil=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#4E5236'))
    ctx.save(); ctx.translate(-60*recoil, 0); ctx.rotate(rot); rrect(ctx, -60, -36, 420, 72, 20); ctx.fill()
    setc(ctx, hexc('#3C3F2A')); rrect(ctx, 330, -44, 50, 88, 14); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#5E6240')); rrect(ctx, -120, -60, 200, 140, 26); ctx.fill()
    ctx.restore()
    wheel(ctx, x - 10*s, y + 90*s, 95*s, 0)

def note_paper(ctx, cx, cy, k, rot=-0.03):
    if k <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -400 + 10, -230 + 14, 800, 460, 20); ctx.fill()
    setc(ctx, hexc('#F4EEDC')); rrect(ctx, -400, -230, 800, 460, 20); ctx.fill()
    setc(ctx, hexc('#C9D6E6')); ctx.set_line_width(3)
    for i in range(7): ctx.move_to(-370, -160 + i*55); ctx.line_to(370, -160 + i*55); ctx.stroke()
    font_face(ctx, 34); setc(ctx, hexc('#3A3A5A'))
    for i, line in enumerate(('We are along the road', 'parallel 276.4. Our own', 'artillery is dropping a', 'barrage directly on us.')):
        ctx.move_to(-360, -170 + i*55); ctx.show_text(line)
    font_face(ctx, 44); setc(ctx, hexc('#C8322B')); ctx.move_to(-360, 75 + 0); ctx.show_text("For heaven's sake")
    ctx.move_to(-360, 130); ctx.show_text('stop it!')
    font_face(ctx, 30); setc(ctx, hexc('#3A3A5A')); ctx.move_to(130, 190); ctx.show_text('Whittlesey, Maj.')
    ctx.restore()

def loft(ctx, x, base, s):
    """mobile pigeon loft (wagon) at the HQ"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#8A6A3E')); ctx.rectangle(-300, -460, 600, 380); ctx.fill()
    setc(ctx, hexc('#6E5230'))
    for i in range(8): ctx.rectangle(-300 + i*80, -460, 8, 380); ctx.fill()
    setc(ctx, hexc('#5A5A34')); ctx.move_to(-340, -450); ctx.line_to(0, -600); ctx.line_to(340, -450); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2420')); rrect(ctx, -100, -420, 200, 120, 14); ctx.fill()  # landing hatch
    setc(ctx, hexc('#C9B57A')); ctx.rectangle(-140, -305, 280, 18); ctx.fill()  # landing board
    setc(ctx, WHITE); circle(ctx, -200, -250, 40); ctx.fill()
    setc(ctx, hexc('#C8322B')); ctx.rectangle(-210, -280, 20, 60); ctx.fill(); ctx.rectangle(-230, -260, 60, 20); ctx.fill()
    ctx.restore()
    wheel(ctx, x - 200*s, base - 30*s, 70*s, 0); wheel(ctx, x + 200*s, base - 30*s, 70*s, 0)

def clock(ctx, x, y, r, frac):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 10, r); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, YELLOW); ctx.move_to(x, y); ctx.arc(x, y, r*0.86, -math.pi/2, -math.pi/2 + 2*math.pi*frac); ctx.close_path(); ctx.fill()
    setc(ctx, INK); ctx.set_line_width(8)
    for i in range(12):
        a = i*math.pi/6; ctx.move_to(x + math.cos(a)*r*0.8, y + math.sin(a)*r*0.8); ctx.line_to(x + math.cos(a)*r*0.92, y + math.sin(a)*r*0.92); ctx.stroke()
    a = -math.pi/2 + 2*math.pi*frac; ctx.set_line_width(12)
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.75, y + math.sin(a)*r*0.75); ctx.stroke()
    circle(ctx, x, y, 14); ctx.fill()

def feathers(ctx, x, y, t, t0, n=7):
    if t < t0: return
    k = t - t0
    for i in range(n):
        ang = i/n*2*math.pi
        fx = x + math.cos(ang)*(60 + 240*min(k, 1.2)) + math.sin(k*3 + i)*20
        fy = y + math.sin(ang)*(40 + 160*min(k, 1.2)) + 120*k
        setc(ctx, (0.42, 0.44, 0.52, max(0, 1 - k/2)))
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(k*2 + i); ellipse(ctx, 0, 0, 34, 12); ctx.fill(); ctx.restore()

def spot(ctx, x, top, w, alpha):
    setc(ctx, (1, 0.95, 0.8, alpha)); ctx.move_to(x - 120, top); ctx.line_to(x + 120, top); ctx.line_to(x + w/2, 1500); ctx.line_to(x - w/2, 1500); ctx.close_path(); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # hook: a pigeon saved a whole battalion
    cam(ctx, lerp(1.0, 1.08, smooth(t/3.1)), 540, 1050, t, 1 + 6*bump(t, 2.71))
    forest_bg(ctx, t)
    for i, (x, out) in enumerate(((150, US1), (400, US2), (680, US3), (930, US1))):
        cheer = t > 2.71
        soldier(ctx, x, 2130 + (i % 2)*30, .5, out, dict(look=(0, -.6), la=(15, 10), ra=(165, 10) if cheer else (15, -10), smile=.7 if cheer else 0, mouth=.2))
    fy = 1050 + math.sin(t*3)*20
    pigeon(ctx, 560, fy - 120*smooth((t - 0.2)/1.2), .95, t, fly=True, flap=t*12, look=(.4, 0))
    big_card(ctx, 540, 260, 'ЦЕЛЫЙ БАТАЛЬОН', 1.56, t, bg=WHITE, size=74, rot=-.03)
    if t > 2.71: big_card(ctx, 540, 450, 'СПАС ГОЛУБЬ!', 2.71, t, bg=YELLOW, size=90, rot=.02)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 3.15)/1.3)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#4A5A3A'), col=(1, .85, .45))
    pigeon(ctx, 520, 1250, 1.9, t, look=(-.6, -.2) if t < 3.7 else (.6, -.3), blink=(3.9 < t < 4.0))
    big_card(ctx, 540, 300, 'НЕТ?', 3.23, t, bg=WHITE, size=110, rot=-.03)
    if t > 3.7: big_card(ctx, 540, 490, 'ТОГДА СЛУШАЙТЕ!', 3.7, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # France, October 1918
    cam(ctx, lerp(1.0, 1.07, smooth((t - 4.45)/2.9)), 540, 1050, t, 1)
    fields_bg(ctx, t)
    tricolor(ctx, 860, 1300, 1.0, t)
    for i, (x, out) in enumerate(((180, US1), (420, US2))):
        soldier(ctx, x + math.sin(t*6 + i)*6, 2180 - i*30, .55, out, dict(run=t*8 + i, look=(.6, 0), la=(40, 20), ra=(40, 20)))
        rifle(ctx, x + 90, 2180 - i*30 - 420*.55, .7, -0.9)
    big_card(ctx, 540, 260, 'ФРАНЦИЯ', 4.5, t, bg=WHITE, size=96, rot=-.03)
    if t > 5.24: big_card(ctx, 540, 450, 'ОКТЯБРЬ 1918', 5.24, t, bg=YELLOW, size=80, rot=.02)

def s4(ctx, t):  # Argonne forest, Whittlesey's battalion surrounded by Germans
    cam(ctx, lerp(1.0, 1.07, smooth((t - 7.35)/3.7)), 540, 1050, t, 1 + 6*bump(t, 10.09))
    forest_bg(ctx, t, top=hexc('#94AE8C'), bot=hexc('#D9D0AE'))
    if t > 10.09:  # Germans peeking from the bushes
        k = smooth((t - 10.09)/0.5)
        for i, (x, out) in enumerate(((60, GER), (1020, GER2), (300, GER2), (800, GER))):
            yy = 1260 if i < 2 else 1180
            soldier(ctx, x, yy + 300*(1 - k), .42, out, dict(look=(.5 if x < 540 else -.5, .2), brow=.8, la=(15, 10), ra=(15, 10), flip=1 if x < 540 else -1), helm='de')
            bush(ctx, x, yy - 30, .9)
    for i, (x, out) in enumerate(((190, US1), (890, US2))):
        soldier(ctx, x, 2150, .55, out, dict(look=(-.4 if i == 0 else .4, -.1), la=(15, 10), ra=(15, 10), brow=.6 if t > 10.09 else 0, sweat=t > 10.09, flip=1 if i == 0 else -1))
    major(ctx, 540, 1990, .88, dict(look=(0, 0) if t < 10.09 else (.7, 0), la=(15, 10), ra=(120, 30) if t < 10.09 else (15, -10), brow=.3 if t < 10.09 else .8, sweat=t > 10.09, mouth=mtalk(t, 8.46, 9.9) if t < 10.09 else .5))
    big_card(ctx, 540, 260, 'АРГОННСКИЙ ЛЕС', 7.4, t, bg=WHITE, size=74, rot=-.03)
    if t < 10.09: tag_card(ctx, 70, 420, 720, 'МАЙОР', 'УИТТЛСИ', hexc('#5A5A34'), 9.29, t, icon='М')
    else: big_card(ctx, 540, 450, 'ОКРУЖЕНЫ!', 10.09, t, bg=RED, fg=WHITE, size=96, rot=.02)

def s5(ctx, t):  # no radio — only carrier pigeons
    cam(ctx, lerp(1.04, 1.1, smooth((t - 11.05)/1.9)), 540, 1080, t, 1)
    rays(ctx, t, base=hexc('#5A4A34'), col=(1, .85, .45))
    basket(ctx, 540, 1600, 1.5, t)
    big_card(ctx, 540, 260, 'СВЯЗИ НЕТ', 11.15, t, bg=WHITE, size=96, rot=-.03)
    if t > 11.96: big_card(ctx, 540, 450, 'ТОЛЬКО ГОЛУБИ', 11.96, t, bg=YELLOW, size=78, rot=.02)

def s6(ctx, t):  # own artillery shells the battalion
    shells = [13.2, 13.75, 14.3, 14.8, 15.3]
    sh = sum(bump(t, b, .4) for b in shells)
    cam(ctx, lerp(1.0, 1.06, smooth((t - 12.95)/3)), 540, 1080, t, 1 + 14*sh)
    forest_bg(ctx, t, top=hexc('#B7A88A'), bot=hexc('#E3D2A8'), smoke=smooth((t - 13.2)/1.5))
    for i, (x, out) in enumerate(((180, US1), (900, US3))):
        soldier(ctx, x, 2150, .55, out, dict(look=(0, -.8), la=(170, 40), ra=(170, 40), brow=.9, mouth=.7, sweat=True, flip=1 if i == 0 else -1))
    for j, b in enumerate(shells):
        explosion(ctx, (300, 760, 520, 120, 940)[j], (1330, 1280, 1360, 1300, 1340)[j], 230, (t - b)/0.9)
    if t > 14.69:  # inset: American guns fire
        k = back_out((t - 14.69)/0.35)
        ctx.save(); ctx.identity_matrix(); ctx.translate(540, 700); ctx.scale(k, k)
        setc(ctx, (0, 0, 0, .3)); rrect(ctx, -380 + 10, -230 + 12, 760, 460, 36); ctx.fill()
        setc(ctx, hexc('#E8DCC0')); rrect(ctx, -380, -230, 760, 460, 36); ctx.fill()
        ctx.save(); rrect(ctx, -380, -230, 760, 460, 36); ctx.clip()
        setc(ctx, hexc('#B9A97A')); ctx.rectangle(-380, 90, 760, 200); ctx.fill()
        rc = max(0, 1 - (t - 15.0)/0.3) if t > 15.0 else 0
        cannon(ctx, -60, 60, .8, rot=-0.45, recoil=rc)
        if 15.0 < t < 15.35: muzzle(ctx, 250, -110, 1 - (t - 15.0)/0.35, 1.6)
        # US flag on pole
        setc(ctx, hexc('#5A3E28')); ctx.rectangle(240, -170, 10, 260); ctx.fill()
        for r in range(7):
            setc(ctx, hexc('#C8322B') if r % 2 == 0 else WHITE); ctx.rectangle(250, -170 + r*16, 110, 16); ctx.fill()
        setc(ctx, hexc('#2F4A8A')); ctx.rectangle(250, -170, 46, 64); ctx.fill()
        ctx.restore(); ctx.restore()
        big_card(ctx, 540, 260, 'СВОЯ АРТИЛЛЕРИЯ!', 14.69, t, bg=RED, fg=WHITE, size=70, rot=-.03)
    else:
        big_card(ctx, 540, 260, 'БАХ!', 13.2, t, bg=WHITE, size=110, rot=-.03)

def s7(ctx, t):  # the last pigeon: Cher Ami, "dear friend"
    cam(ctx, lerp(1.0, 1.07, smooth((t - 15.95)/3.35)), 540, 1050, t, 1)
    forest_bg(ctx, t, top=hexc('#A9A88C'), bot=hexc('#E3D6B0'), smoke=.5)
    major(ctx, 430, 1950, .8, dict(look=(.8, -.2), la=(15, 10), ra=(60, 80), brow=.6, smile=.3 if t > 18.08 else 0))
    hx, hy = hand(1, (60, 80), 430, 1950, .8)
    pigeon(ctx, hx + 60, hy - 20, .75, t, look=(-.6, -.1), flip=-1, blink=(18.3 < t < 18.4))
    big_card(ctx, 540, 260, 'ПОСЛЕДНИЙ ГОЛУБЬ', 16.48, t, bg=WHITE, size=68, rot=-.03)
    tag_card(ctx, 90, 400, 820, 'ШЕР АМИ', '«ДОРОГОЙ ДРУГ»', hexc('#2F4A8A'), 17.45, t, col2=RED, icon='Ш')

def hand(side, ang, x, y, s, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130; hy = -260 - 260 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + hy*s

def s8(ctx, t):  # capsule with the note
    cam(ctx, lerp(1.04, 1.1, smooth((t - 19.3)/3.2)), 540, 1050, t, 1 + 6*bump(t, 21.76))
    rays(ctx, t, base=hexc('#4A3A30'), col=(1, .85, .5))
    pigeon(ctx, 560, 1380, 1.0, t, look=(.5, -.2))
    note_paper(ctx, 540, 760, 0.85*back_out((t - 19.42)/0.4) if t > 19.42 else 0)
    big_card(ctx, 540, 260, 'ЗАПИСКА', 20.22, t, bg=WHITE, size=90, rot=-.03)
    if t > 21.76: big_card(ctx, 540, 1035, '«ПРЕКРАТИТЕ!»', 21.76, t, bg=RED, fg=WHITE, size=64, rot=.02)

def s9(ctx, t):  # takes off — Germans open fire
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.5)/2.25)), 540, 1050, t, 1 + 6*bump(t, 23.73))
    forest_bg(ctx, t, top=hexc('#A2BCCB'), bot=hexc('#E8DDBA'))
    k = smooth((t - 22.6)/2.0)
    pigeon(ctx, lerp(300, 700, k), lerp(1300, 700, k), .8, t, fly=True, flap=t*16, look=(.5, -.4), wobble=-0.15)
    for i, (x, out) in enumerate(((140, GER), (940, GER2))):
        soldier(ctx, x, 2150, .55, out, dict(look=(.6 if i == 0 else -.6, -.7), brow=.8, la=(150, 20), ra=(150, 20), flip=1 if i == 0 else -1), helm='de')
        rifle(ctx, x + (90 if i == 0 else -90), 2150 - 640*.55, .8, -1.0 if i == 0 else -math.pi + 1.0)
        if t > 23.73:
            ph = ((t - 23.73)*5 + i*0.5) % 1
            mx = x + (90 if i == 0 else -90) + (1 if i == 0 else -1)*math.cos(1.0)*290; my = 2150 - 640*.55 - math.sin(1.0)*290
            muzzle(ctx, mx, my, 1 - ph if ph < 0.4 else 0)
    big_card(ctx, 540, 260, 'ВЗЛЁТ!', 22.95, t, bg=WHITE, size=100, rot=-.03)
    if t > 23.73: big_card(ctx, 540, 450, 'ОГОНЬ!', 23.73, t, bg=RED, fg=WHITE, size=100, rot=.02)

def s10(ctx, t):  # wounded but flying on
    cam(ctx, lerp(1.0, 1.06, smooth((t - 24.75)/3)), 540, 1050, t, 1 + 12*bump(t, 24.86))
    sky(ctx, hexc('#B7C9D0'), hexc('#EADFC0'))
    clouds_(ctx, t)
    for i in range(6):  # forest passing below
        x = ((i*260 - t*400) % 1600) - 200
        tree(ctx, x, 2000, 500, col=hexc('#6E8A5A'))
    wob = 0.18*math.sin(t*7)
    pigeon(ctx, 560, 1080 + 30*math.sin(t*5), 1.15, t, fly=True, flap=t*14, look=(.6, 0), wobble=wob,
           eye_hurt=t > 25.84, leg_hurt=t > 26.58)
    feathers(ctx, 540, 1060, t, 24.86)
    big_card(ctx, 540, 260, 'ПУЛЯ В ГРУДЬ', 24.86, t, bg=RED, fg=WHITE, size=76, rot=-.03)
    if t > 25.84: big_card(ctx, 290, 450, 'ГЛАЗ', 25.84, t, bg=WHITE, size=72, rot=.03)
    if t > 26.58: big_card(ctx, 780, 450, 'ЛАПКА', 26.58, t, bg=WHITE, size=72, rot=-.03)

def s11(ctx, t):  # 25 minutes later reaches HQ
    cam(ctx, lerp(1.0, 1.06, smooth((t - 27.75)/2.35)), 540, 1050, t, 1 + 6*bump(t, 29.7))
    fields_bg(ctx, t)
    loft(ctx, 640, 1500, 1.0)
    k = smooth((t - 28.6)/1.1)
    pigeon(ctx, lerp(-100, 640, k), lerp(600, 1040, k), .5, t, fly=k < 1, flap=t*14, look=(.5, 0), eye_hurt=True, leg_hurt=True)
    if t > 29.4:
        soldier(ctx, 220, 2150, .55, SIG, dict(look=(.7, -.4), la=(15, 10), ra=(150, 10), smile=.8))
    clock(ctx, 540, 640, 150, min(1.0, smooth((t - 27.9)/1.0)*25/60))
    big_card(ctx, 540, 260, '25 МИНУТ', 28.2, t, bg=WHITE, size=96, rot=-.03)
    if t > 29.7: big_card(ctx, 540, 880, 'ДОЛЕТЕЛ!', 29.7, t, bg=YELLOW, size=96, rot=.02)

def s12(ctx, t):  # shelling stopped, 194 saved
    cam(ctx, lerp(1.0, 1.06, smooth((t - 30.1)/2.95)), 540, 1050, t, 1)
    forest_bg(ctx, t, smoke=max(0, .5 - smooth((t - 30.1)/1.2)*.5))
    for i, (x, out) in enumerate(((120, US2), (370, US1), (720, US3), (960, US2))):
        jump = abs(math.sin(t*6 + i))*30
        soldier(ctx, x, 2140 - jump - (i % 2)*30, .5, out, dict(look=(0, -.6), la=(165, 10), ra=(165, 10), smile=.9))
    major(ctx, 540, 2230 - abs(math.sin(t*5))*20, .62, dict(look=(0, -.5), la=(165, 10), ra=(165, 10), smile=.8))
    big_card(ctx, 540, 260, 'ОБСТРЕЛ ПРЕКРАЩЁН', 30.63, t, bg=WHITE, size=64, rot=-.03)
    if t > 31.65: big_card(ctx, 540, 450, '194 СПАСЕНЫ!', 31.65, t, bg=YELLOW, size=86, rot=.02)

def s13(ctx, t):  # French Croix de Guerre
    cam(ctx, lerp(1.04, 1.1, smooth((t - 33.05)/1.9)), 540, 1050, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    pigeon(ctx, 520, 1300, 1.6, t, look=(.3, -.2), eye_hurt=True, leg_hurt=True, capsule=False, medal=t > 34.58)
    if t > 34.58:
        g = back_out((t - 34.58)/0.35)
        croix(ctx, 540, 810, 1.3*g)
    big_card(ctx, 540, 260, 'ФРАНЦУЗСКИЙ', 33.37, t, bg=WHITE, size=86, rot=-.03)
    if t > 34.0: big_card(ctx, 540, 450, 'ВОЕННЫЙ КРЕСТ', 34.0, t, bg=YELLOW, size=76, rot=.02)

def s14(ctx, t):  # now in a museum in Washington
    cam(ctx, lerp(1.0, 1.07, smooth((t - 34.95)/2)), 540, 1100, t, 1)
    setc(ctx, hexc('#4A4452')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    spot(ctx, 540, -100, 900, .2)
    setc(ctx, hexc('#3A3442')); ctx.rectangle(-800, 1500, 2700, 1200); ctx.fill()
    # display case
    setc(ctx, hexc('#6A5A48')); ctx.rectangle(300, 1180, 480, 340); ctx.fill()
    setc(ctx, (0.8, 0.9, 1, 0.18)); ctx.rectangle(300, 760, 480, 420); ctx.fill()
    setc(ctx, (1, 1, 1, 0.35)); ctx.set_line_width(6); ctx.rectangle(300, 760, 480, 420); ctx.stroke()
    ctx.move_to(340, 800); ctx.line_to(420, 880); ctx.stroke()
    setc(ctx, hexc('#8A7A5A')); ctx.rectangle(470, 1110, 140, 70); ctx.fill()
    pigeon(ctx, 540, 1000, .62, t, look=(.3, 0), leg_hurt=True, eye_hurt=False, capsule=False, blink=False)
    setc(ctx, GOLD); rrect(ctx, 400, 1240, 280, 80, 10); ctx.fill()
    font_face(ctx, 40); setc(ctx, INK); ext = ctx.text_extents('CHER AMI'); ctx.move_to(540 - ext.width/2 - ext.x_bearing, 1295); ctx.show_text('CHER AMI')
    for i, (x, out) in enumerate(((120, VIS1), (930, VIS2))):
        person(ctx, x, 2200, .52, out, dict(look=(.7 if i == 0 else -.7, -.4), la=(15, 10), ra=(160, 10) if i == 0 else (15, -10), smile=.7, flip=1 if i == 0 else -1))
    big_card(ctx, 540, 260, 'МУЗЕЙ', 35.69, t, bg=WHITE, size=100, rot=-.03)
    if t > 36.27: big_card(ctx, 540, 450, 'ВАШИНГТОН', 36.27, t, bg=YELLOW, size=86, rot=.02)

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 36.95)/2.6)), 540, 1050, t, 1)
    forest_bg(ctx, t, top=hexc('#A8C8DA'), bot=hexc('#F0E2BC'))
    for i, (x, out) in enumerate(((170, US1), (910, US3))):
        soldier(ctx, x, 2150, .55, out, dict(look=(.5 if i == 0 else -.5, -.5), la=(15, 10), ra=(165, 10), smile=.8, flip=1 if i == 0 else -1))
    pigeon(ctx, 540, 1150 + 20*math.sin(t*3), 1.0, t, fly=True, flap=t*10, look=(.4, -.1), eye_hurt=True, leg_hurt=True, capsule=False, medal=True)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.04, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 3.15), (s2, 4.45), (s3, 7.35), (s4, 11.05), (s5, 12.95), (s6, 15.95), (s7, 19.3), (s8, 22.5), (s9, 24.75),
      (s10, 27.75), (s11, 30.1), (s12, 33.05), (s13, 34.95), (s14, 36.95), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
