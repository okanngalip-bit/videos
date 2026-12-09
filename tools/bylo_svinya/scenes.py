# ---------- «Свиная война» : characters, props, scenes ----------
BLACK = hexc('#1E1E24')
UNION = dict(top=hexc('#2F4A7A'), pants=hexc('#5B7BA8'), shoes=hexc('#1E1B1A'), belt=hexc('#1E1B1A'), buttons=GOLD, hatc=hexc('#24365A'))
UNION2 = dict(UNION, skin=SKIN2)
PICKETT = dict(UNION, top=hexc('#26406E'), belt=hexc('#D9A93A'), hair=hexc('#6A4A2A'), beardc=hexc('#6A4A2A'), brow=hexc('#6A4A2A'))
REDC = dict(top=hexc('#B23A2E'), pants=hexc('#262A3A'), shoes=hexc('#151515'), belt=hexc('#F1ECE0'), buttons=GOLD, hatc=hexc('#1A1A1F'))
REDC2 = dict(REDC, skin=SKIN2)
FARMER = dict(top=hexc('#5E8A4E'), sleeve=hexc('#E9DFC8'), pants=hexc('#6A5440'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'),
              hatc=hexc('#D9B46A'), hair=hexc('#7A4A2A'), beardc=hexc('#7A4A2A'), brow=hexc('#5A3420'))
GRIFF = dict(top=hexc('#6B4A33'), pants=hexc('#3E3A40'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD,
             hatc=hexc('#1A1A1F'), beardc=hexc('#3A2A20'), skin=hexc('#EBC3A0'))
ADMIRAL = dict(top=hexc('#1F2A44'), pants=hexc('#F1ECE0'), shoes=hexc('#151515'), buttons=GOLD, belt=GOLD, collar=hexc('#F1ECE0'),
               hatc=hexc('#15151A'), hair=hexc('#B8B0A8'), beardc=hexc('#B8B0A8'), brow=hexc('#8A8078'))
KAISER = dict(top=hexc('#2C3448'), pants=hexc('#2C3448'), shoes=hexc('#151515'), buttons=GOLD, belt=hexc('#9A9AA4'), collar=hexc('#B23A2E'),
              hatc=hexc('#1A1A1F'), hair=hexc('#E9E4DC'), beardc=hexc('#E9E4DC'), brow=hexc('#D9D4CC'))
PINK = hexc('#F0A3A8'); PINK2 = hexc('#D9828A')

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def hand_pos(x, y, s, ang, side=1, flip=1):
    """world position of a hand for person(x, y, s) with arm angles ang=(a1, a2) on side (-1 left, +1 right)"""
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130
    hy = -262 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + (hy - 260)*s

def tophat(ctx, x, y, s, col=hexc('#15151A'), tall=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col); ellipse(ctx, 0, 0, 165, 30); ctx.fill()
    rrect(ctx, -105, -260*tall, 210, 260*tall, 14); ctx.fill()
    setc(ctx, hexc('#3A3A44')); ctx.rectangle(-105, -60, 210, 30); ctx.fill()
    ctx.restore()

def hat(ctx, x, y, s, kind, col, flip=1):
    """hat sitting on head of person(x, y, s); hy = top of head"""
    hx = x; hy = y - 680*s - 112*s
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col)
    if kind == 'top':
        ctx.restore(); tophat(ctx, hx, hy + 10*s, s, col, 0.85); return
    if kind == 'kepi':
        ctx.move_to(-120, 20); ctx.line_to(-100, -110); ctx.line_to(110, -90); ctx.line_to(120, 20); ctx.close_path(); ctx.fill()
        setc(ctx, BLACK); ellipse(ctx, 60, 22, 110, 18); ctx.fill()
        setc(ctx, GOLD); circle(ctx, 0, -40, 14); ctx.fill()
    elif kind == 'shako':
        rrect(ctx, -105, -190, 210, 210, 16); ctx.fill()
        setc(ctx, BLACK); ellipse(ctx, 50, 22, 120, 18); ctx.fill()
        setc(ctx, GOLD); circle(ctx, 0, -100, 26); ctx.fill()
        setc(ctx, hexc('#F1ECE0')); ellipse(ctx, 0, -215, 26, 34); ctx.fill()
    elif kind == 'straw':
        ellipse(ctx, 0, 14, 210, 36); ctx.fill()
        rrect(ctx, -110, -110, 220, 130, 40); ctx.fill()
        setc(ctx, hexc('#8E3B36')); ctx.rectangle(-110, -20, 220, 26); ctx.fill()
    elif kind == 'bicorne':
        ctx.move_to(-230, 20); ctx.curve_to(-160, -40, -80, -150, 0, -150); ctx.curve_to(80, -150, 160, -40, 230, 20); ctx.close_path(); ctx.fill()
        setc(ctx, GOLD); ctx.set_line_width(12); ctx.move_to(-225, 14); ctx.line_to(225, 14); ctx.stroke()
        circle(ctx, 0, -60, 22); ctx.fill()
    elif kind == 'pickel':
        ellipse(ctx, 0, -20, 135, 110); ctx.fill(); ctx.rectangle(-135, -20, 270, 40); ctx.fill()
        setc(ctx, GOLD); ctx.move_to(-14, -120); ctx.line_to(0, -230); ctx.line_to(14, -120); ctx.close_path(); ctx.fill()
        ellipse(ctx, 0, -60, 46, 40); ctx.fill()
        setc(ctx, BLACK); ellipse(ctx, 60, 22, 120, 16); ctx.fill()
    ctx.restore()

def rifle(ctx, x, y, s, ang):
    """rifle with grip at (x,y), pointing at angle ang (radians, 0 = right)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, hexc('#6A4428')); ctx.move_to(-170, -14); ctx.line_to(60, -14); ctx.line_to(60, 14); ctx.line_to(-120, 14); ctx.line_to(-180, 44); ctx.line_to(-200, 20); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3A3A44')); ctx.rectangle(40, -10, 280, 14); ctx.fill()
    ctx.rectangle(-20, -18, 40, 10); ctx.fill()
    ctx.restore()

def pig(ctx, x, y, s, t, flip=1, dig=0.0, look=(0.6, 0.0), dead=False, ghost=False, blink=False):
    """pig standing with feet at (x,y), facing right (flip=-1 faces left)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    if dead:
        ctx.translate(0, -150); ctx.rotate(math.pi); ctx.translate(0, 150)
    if not ghost and not dead:
        setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 0, 4, 190, 24); ctx.fill()
    c1 = PINK if not ghost else (1, 1, 1, 0.85); c2 = PINK2 if not ghost else (0.9, 0.9, 0.95, 0.85)
    for i, lx in enumerate((-110, -60, 60, 110)):
        sw = math.sin(t*10 + i*1.7)*6*dig
        setc(ctx, c2 if i % 2 else c1); rrect(ctx, lx - 20 + sw, -110, 40, 110, 14); ctx.fill()
        setc(ctx, hexc('#8E5A5E') if not ghost else c2); rrect(ctx, lx - 20 + sw, -18, 40, 18, 6); ctx.fill()
    setc(ctx, c1); ellipse(ctx, 0, -150, 175, 105); ctx.fill()
    # curly tail
    setc(ctx, c2); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.arc(-190, -185, 22, 0, 1.7*math.pi); ctx.stroke()
    # head
    ctx.save(); ctx.translate(150, -190); ctx.rotate(0.45*dig + 0.08*math.sin(t*9)*dig)
    setc(ctx, c2)
    ctx.move_to(-50, -55); ctx.line_to(-10, -125); ctx.line_to(20, -55); ctx.close_path(); ctx.fill()
    setc(ctx, c1); circle(ctx, 20, 0, 90); ctx.fill()
    setc(ctx, c2); ctx.move_to(40, -60); ctx.line_to(90, -120); ctx.line_to(95, -45); ctx.close_path(); ctx.fill()
    setc(ctx, c2); ellipse(ctx, 102, 18, 40, 34); ctx.fill()
    setc(ctx, hexc('#8E4A52')); ellipse(ctx, 92, 18, 7, 11); ctx.fill(); ellipse(ctx, 114, 18, 7, 11); ctx.fill()
    for ex in (0, 52):
        if dead:
            setc(ctx, hexc('#3A1A1E')); ctx.set_line_width(8)
            ctx.move_to(ex - 14, -34); ctx.line_to(ex + 14, -6); ctx.move_to(ex + 14, -34); ctx.line_to(ex - 14, -6); ctx.stroke()
        else:
            setc(ctx, hexc('#FAF6EE')); ellipse(ctx, ex, -20, 22, 26 if not blink else 3); ctx.fill()
            if not blink:
                setc(ctx, hexc('#141414')); circle(ctx, ex + look[0]*8, -20 + look[1]*8, 7); ctx.fill()
    if dead:
        setc(ctx, hexc('#C9505A')); ellipse(ctx, 60, 56, 16, 22); ctx.fill()
    ctx.restore()
    if ghost:
        setc(ctx, YELLOW); ctx.set_line_width(14); ellipse(ctx, 170, -330, 70, 18); ctx.stroke()
        setc(ctx, (1, 1, 1, 0.9))
        for side in (-1, 1):
            ctx.save(); ctx.translate(-20, -240); ctx.rotate(side*0.5 + math.sin(t*8)*0.25*side)
            ellipse(ctx, side*-0 + -90, -40, 90, 40); ctx.fill(); ctx.restore()
    ctx.restore()

def union_jack(ctx, x, y, w, h):
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    setc(ctx, hexc('#1F3A7A')); ctx.rectangle(x, y, w, h); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    setc(ctx, hexc('#F4EFE4')); ctx.set_line_width(h*0.2)
    ctx.move_to(x, y); ctx.line_to(x + w, y + h); ctx.move_to(x + w, y); ctx.line_to(x, y + h); ctx.stroke()
    setc(ctx, RED); ctx.set_line_width(h*0.066)
    ctx.move_to(x, y); ctx.line_to(x + w, y + h); ctx.move_to(x + w, y); ctx.line_to(x, y + h); ctx.stroke()
    setc(ctx, hexc('#F4EFE4')); ctx.rectangle(x + w/2 - h/6, y, h/3, h); ctx.fill(); ctx.rectangle(x, y + h/3, w, h/3); ctx.fill()
    setc(ctx, RED); ctx.rectangle(x + w/2 - h/10, y, h/5, h); ctx.fill(); ctx.rectangle(x, y + h*0.4, w, h/5); ctx.fill()
    ctx.restore()

def us_flag(ctx, x, y, w):
    h = w*0.55
    for i in range(7):
        setc(ctx, RED if i % 2 == 0 else hexc('#F4EFE4')); ctx.rectangle(x, y + h*i/7, w, h/7 + 1); ctx.fill()
    setc(ctx, hexc('#2B3A6B')); ctx.rectangle(x, y, w*0.42, h*4/7); ctx.fill()
    setc(ctx, hexc('#F4EFE4'))
    for r in range(3):
        for c in range(4): circle(ctx, x + w*0.06 + c*w*0.1, y + h*0.09 + r*h*0.16, w*0.018); ctx.fill()

def flag_on_pole(ctx, x, y, w, kind, t, pole=600):
    setc(ctx, hexc('#5A3420')); ctx.rectangle(x - 8, y - 20, 14, pole); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x - 1, y - 26, 14); ctx.fill()
    ctx.save(); ctx.translate(x + 6, y)
    ctx.transform(cairo.Matrix(1, math.sin(t*3)*0.06, 0, 1, 0, 0))
    if kind == 'us': us_flag(ctx, 0, 0, w)
    else: union_jack(ctx, 0, 0, w, w*0.5)
    ctx.restore()

def sea(ctx, y0, t, col=hexc('#3F7FA6'), dark=hexc('#356E92')):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 2400); ctx.fill()
    setc(ctx, dark); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in range(14):
        yy = y0 + 40 + r*70
        for i in range(-6, 14):
            xx = i*170 + (r % 2)*85 + math.sin(t*1.5 + r)*20
            ctx.new_path(); ctx.arc(xx, yy, 30, math.pi*1.1, math.pi*1.9); ctx.stroke()

def island(ctx, cx, cy, s, col=hexc('#7FA35E'), sand=hexc('#E3CF9A')):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for (c, g) in ((sand, 30), (col, 0)):
        setc(ctx, c); ctx.new_path()
        pts = [(-300, -40), (-220, -230), (-60, -300), (80, -250), (240, -280), (320, -120), (260, 60), (300, 220), (120, 300), (-80, 250), (-260, 200), (-330, 80)]
        for i, (px, py) in enumerate(pts):
            px *= 1 + g/300; py *= 1 + g/300
            if i == 0: ctx.move_to(px, py)
            else:
                qx, qy = pts[i-1]; qx *= 1 + g/300; qy *= 1 + g/300
                ctx.curve_to(qx + (px - qx)*0.3, qy + (py - qy)*0.1, qx + (px - qx)*0.7, qy + (py - qy)*0.9, px, py)
        ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5E8A4E'))
    for (tx, ty) in ((-150, -120), (-60, -180), (120, -150), (60, 60), (-180, 90), (180, 160), (-40, 180)):
        circle(ctx, tx, ty, 44); ctx.fill(); circle(ctx, tx + 30, ty + 20, 34); ctx.fill()
    ctx.restore()

def ship(ctx, x, base, s, t, ph=0.0, flag=True):
    bob = math.sin(t*2 + ph)*10; roll = math.sin(t*1.6 + ph)*0.02
    ctx.save(); ctx.translate(x, base + bob); ctx.rotate(roll); ctx.scale(s, s)
    for mx, mh in ((-170, 560), (0, 640), (170, 520)):
        setc(ctx, hexc('#4A2E20')); ctx.rectangle(mx - 9, -mh - 160, 18, mh + 20); ctx.fill()
        setc(ctx, hexc('#F1E9D4'))
        for k in range(3):
            yy = -mh - 120 + k*170; ww = 150 - k*0 + (2 - k)*-20 + 40
            ctx.move_to(mx - ww/2, yy); ctx.curve_to(mx - ww/2 - 10, yy + 70, mx - ww/2 - 10, yy + 110, mx - ww/2 + 6, yy + 140)
            ctx.line_to(mx + ww/2 - 6, yy + 140); ctx.curve_to(mx + ww/2 + 10, yy + 110, mx + ww/2 + 10, yy + 70, mx + ww/2, yy); ctx.close_path(); ctx.fill()
    if flag:
        setc(ctx, hexc('#4A2E20')); ctx.rectangle(-330, -320, 10, 180); ctx.fill()
        union_jack(ctx, -440, -320, 110, 55)
    setc(ctx, hexc('#2A2226')); ctx.move_to(-340, -170); ctx.line_to(340, -170); ctx.line_to(290, 0); ctx.line_to(-290, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#E9DFC8')); ctx.rectangle(-325, -130, 640, 34); ctx.fill()
    setc(ctx, hexc('#141414'))
    for i in range(9): ctx.rectangle(-290 + i*68, -126, 30, 26); ctx.fill()
    setc(ctx, hexc('#6A4428')); ctx.rectangle(-345, -190, 690, 24); ctx.fill()
    ctx.restore()

def rowboat(ctx, x, base, s, t):
    ctx.save(); ctx.translate(x, base + math.sin(t*2.4)*8); ctx.scale(s, s)
    setc(ctx, hexc('#8A5A36')); ctx.move_to(-420, -120); ctx.line_to(420, -120); ctx.curve_to(380, 20, 300, 40, 0, 40); ctx.curve_to(-300, 40, -380, 20, -420, -120); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6A4428')); ctx.rectangle(-420, -130, 840, 22); ctx.fill()
    setc(ctx, hexc('#F1E9D4')); ctx.rectangle(-380, -80, 760, 14); ctx.fill()
    ctx.restore()

def cabin(ctx, x, base, w, h):
    setc(ctx, hexc('#8A5A36')); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, hexc('#6A4428'))
    for i in range(int(h//44)): ctx.rectangle(x, base - h + i*44 + 34, w, 8); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.move_to(x - 40, base - h + 4); ctx.line_to(x + w/2, base - h - w*0.45); ctx.line_to(x + w + 40, base - h + 4); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F2D27A')); rrect(ctx, x + w*0.15, base - h*0.7, w*0.25, h*0.3, 8); ctx.fill()
    setc(ctx, hexc('#4A2E20')); rrect(ctx, x + w*0.58, base - h*0.62, w*0.24, h*0.62, 8); ctx.fill()

def fence(ctx, y, x0=-200, x1=1300):
    setc(ctx, hexc('#C7A86A'))
    ctx.rectangle(x0, y - 120, x1 - x0, 18); ctx.fill(); ctx.rectangle(x0, y - 60, x1 - x0, 18); ctx.fill()
    for xx in range(x0, x1, 90):
        ctx.move_to(xx, y); ctx.line_to(xx, y - 150); ctx.line_to(xx + 15, y - 170); ctx.line_to(xx + 30, y - 150); ctx.line_to(xx + 30, y); ctx.close_path(); ctx.fill()

def garden(ctx, y0):
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, y0, 2700, 1500); ctx.fill()
    for r in range(8):
        yy = y0 + 40 + r*80
        setc(ctx, hexc('#6A4428')); rrect(ctx, -300, yy, 1700, 46, 23); ctx.fill()
        setc(ctx, hexc('#5E9A4E'))
        for i in range(-3, 16):
            px = i*95 + (r % 2)*47
            ctx.move_to(px, yy + 20); ctx.line_to(px - 26, yy - 22); ctx.line_to(px - 6, yy - 10); ctx.line_to(px, yy - 38); ctx.line_to(px + 6, yy - 10); ctx.line_to(px + 26, yy - 22); ctx.close_path(); ctx.fill()

def potato(ctx, x, y, s=1.0):
    setc(ctx, hexc('#C9A066')); ellipse(ctx, x, y, 34*s, 24*s); ctx.fill()
    setc(ctx, hexc('#8E6A3A')); circle(ctx, x - 10*s, y - 4*s, 4*s); ctx.fill(); circle(ctx, x + 12*s, y + 6*s, 4*s); ctx.fill()

def farm_bg(ctx, t, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0')):
    sky(ctx, top, bot)
    setc(ctx, hexc('#5E7A8E')); ctx.move_to(-800, 900); ctx.curve_to(-200, 640, 300, 700, 600, 780); ctx.curve_to(900, 640, 1300, 700, 1900, 900); ctx.line_to(1900, 1200); ctx.line_to(-800, 1200); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4F7A4F'))
    for (tx, h) in ((-60, 380), (60, 300), (980, 360), (1100, 300)):
        ctx.move_to(tx - 90, 1050); ctx.line_to(tx, 1050 - h); ctx.line_to(tx + 90, 1050); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1000, 2700, 300); ctx.fill()
    cabin(ctx, 640, 1080, 360, 260)
    fence(ctx, 1160)
    garden(ctx, 1150)

def puff(ctx, x, y, k, r=60):
    if k <= 0 or k >= 1: return
    a = 1 - k
    setc(ctx, (0.95, 0.95, 0.92, 0.85*a))
    for (dx, dy, rr) in ((0, 0, 1), (50, -20, 0.8), (-40, -30, 0.7), (20, -60, 0.6)):
        circle(ctx, x + dx*(0.5 + k), y + dy*(0.5 + k), r*rr*(0.6 + k)); ctx.fill()

def cloud_bolt(ctx, x, y, s, flash):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#4A4E5E'))
    for (dx, dy, r) in ((-110, 10, 80), (0, -30, 110), (110, 10, 85), (0, 40, 90)):
        circle(ctx, dx, dy, r); ctx.fill()
    if flash > 0:
        setc(ctx, YELLOW + (1,) if len(YELLOW) == 3 else YELLOW)
        ctx.move_to(-10, 80); ctx.line_to(-70, 260); ctx.line_to(-10, 250); ctx.line_to(-50, 420); ctx.line_to(70, 200); ctx.line_to(10, 210); ctx.line_to(50, 80); ctx.close_path(); ctx.fill()
    ctx.restore()

def handcuffs(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#B8BCC6')); ctx.set_line_width(16)
    circle(ctx, -60, 0, 42); ctx.stroke(); circle(ctx, 60, 0, 42); ctx.stroke()
    ctx.set_line_width(10); ctx.move_to(-18, 0); ctx.line_to(18, 0); ctx.stroke()
    ctx.restore()

def gavel(ctx, x, y, s, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, hexc('#6A4428')); rrect(ctx, -12, -20, 24, 220, 10); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -80, -70, 160, 70, 18); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-50, -70, 12, 70); ctx.fill(); ctx.rectangle(38, -70, 12, 70); ctx.fill()
    ctx.restore()

def coin_card(ctx, cx, cy, txt, t_in, t, col=GREEN, size=110):
    big_card(ctx, cx, cy, txt, t_in, t, bg=col, fg=WHITE, size=size)

def soldier(ctx, x, y, s, outfit, hatk, t, flip=1, aim=False, **kw):
    ang_r = (75, 25) if aim else (20, 60)
    pose = dict(look=(0.7*flip, 0), ra=ang_r, la=(40, 70), flip=flip); pose.update(kw)
    person(ctx, x, y, s, outfit, pose)
    hat(ctx, x, y, s, hatk, outfit['hatc'], flip)
    hx, hy = hand_pos(x, y, s, ang_r, 1, flip)
    if aim: rifle(ctx, hx - 60*s*flip, hy, s, 0 if flip > 0 else math.pi)
    else: rifle(ctx, hx, hy, s, -math.pi/2 + 0.15*flip)

# ---------- scenes ----------
def s1(ctx, t):  # hook: US vs Britain ... over a pig 0-6.2
    k = t/6.2
    cam(ctx, lerp(1.02, 1.12, smooth(k)), 540, 1000, t, 2 + 6*bump(t, 2.98, 0.5))
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8'))
    setc(ctx, hexc('#8FA86A')); ctx.move_to(-800, 1100); ctx.curve_to(0, 1040, 700, 1060, 1900, 1100); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    if t > 1.2: flag_on_pole(ctx, 90, 520 + 60*(1 - back_out((t - 1.2)/0.4)), 230, 'us', t, 600)
    if t > 1.7: flag_on_pole(ctx, 760, 520 + 60*(1 - back_out((t - 1.7)/0.4)), 230, 'uk', t, 600)
    soldier(ctx, 190, 1600, 0.62, UNION, 'kepi', t, 1, aim=True, brow=0.7)
    soldier(ctx, 890, 1600, 0.62, REDC, 'shako', t, -1, aim=True, brow=0.7, stache=True)
    lk = (math.sin(t*2.5), 0) if t < 3.8 else (0, -0.3)
    pig(ctx, 520, 1480, 0.55, t, 1, look=lk, blink=(4.2 < t < 4.4))
    big_card(ctx, 540, 300, 'ВОЙНА ИЗ-ЗА СВИНЬИ?!', 2.98, t, bg=RED, fg=WHITE, size=70)

def s2(ctx, t):  # 1859, San Juan Island 6.2-10.0
    k = (t - 6.2)/3.8
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 960, t, 1)
    sea(ctx, -400, t)
    setc(ctx, hexc('#7FA35E')); ctx.move_to(-800, -400); ctx.line_to(1900, -400); ctx.line_to(1900, 120); ctx.curve_to(1000, 200, 400, 60, -800, 180); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#6E8F52')); ctx.move_to(-800, 1700); ctx.curve_to(0, 1600, 600, 1800, 1900, 1650); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    island(ctx, 540, 960, 1.0)
    big_card(ctx, 540, 360, '1859', 6.4, t, bg=YELLOW, fg=INK, size=110)
    if t > 9.24:
        kk = back_out((t - 9.24)/0.35)
        ctx.save(); ctx.translate(540, 1000); ctx.scale(kk, kk)
        setc(ctx, RED); circle(ctx, 0, -70, 46); ctx.fill(); ctx.move_to(-40, -50); ctx.line_to(0, 20); ctx.line_to(40, -50); ctx.close_path(); ctx.fill()
        setc(ctx, WHITE); circle(ctx, 0, -70, 18); ctx.fill(); ctx.restore()
        big_card(ctx, 540, 1250, 'ОСТРОВ САН-ХУАН', 9.24, t, size=62)

def s3(ctx, t):  # both countries claim it 10.0-12.2
    k = (t - 10.0)/2.2
    cam(ctx, lerp(1.08, 1.16, smooth(k)), 540, 980, t, 1)
    sea(ctx, -400, t)
    island(ctx, 540, 1000, 1.25)
    if t > 10.05:
        kk = back_out((t - 10.05)/0.35)
        ctx.save(); ctx.translate(380, 980); ctx.scale(kk, kk); flag_on_pole(ctx, 0, -330, 170, 'us', t, 340); ctx.restore()
    if t > 10.5:
        kk = back_out((t - 10.5)/0.35)
        ctx.save(); ctx.translate(700, 980); ctx.scale(kk, kk); flag_on_pole(ctx, 0, -330, 170, 'uk', t, 340); ctx.restore()
    if t > 11.34:
        big_card(ctx, 540, 1330, 'ЧЕЙ ОСТРОВ?', 11.34, t, bg=RED, fg=WHITE, size=66)

def s4(ctx, t):  # farmer Cutlar sees a pig digging his potatoes 12.2-17.0
    k = (t - 12.2)/4.8
    zoom = lerp(1.0, 1.12, smooth(k))
    cam(ctx, zoom, 540, 1000, t, 1)
    farm_bg(ctx, t)
    surprised = t > 14.6
    person(ctx, 260, 1560, 0.62, FARMER, dict(look=(1, 0.3), stache=True, brow=0.9 if surprised else 0.0, mouth=mtalk(t, 99, 0) if not surprised else 0.6,
                                               la=(20, 10), ra=(100, 40) if surprised else (20, -10), sweat=surprised))
    hat(ctx, 260, 1560, 0.62, 'straw', FARMER['hatc'])
    if t > 13.51: tag_card(ctx, 60, 300, 560, 'ФЕРМЕР', 'КАТЛАР', GREEN, 13.51, t, col2=hexc('#2F6B4F'), icon='US')
    px = lerp(1150, 740, smooth((t - 14.4)/1.0))
    pig(ctx, px, 1480, 0.55, t, -1, dig=1.0 if t > 15.3 else 0.0, look=(-0.6, 0.4))
    if t > 15.5:
        for i, (dx, dy) in enumerate(((-40, -60), (30, -110), (-90, -130), (60, -40))):
            tt = (t - 15.5 - i*0.18) % 0.9
            potato(ctx, px - 230 + dx*1.0 - tt*120, 1440 + dy - 200*tt + 300*tt*tt, 0.9)

def s5(ctx, t):  # Bang! no more pig 17.0-19.3
    k = (t - 17.0)/2.3
    cam(ctx, lerp(1.1, 1.18, smooth(k)), 540, 1050, t, 2 + 14*bump(t, 17.13, 0.4))
    farm_bg(ctx, t)
    soldier_pose = dict(look=(1, 0), stache=True, brow=0.8, la=(70, 30))
    person(ctx, 240, 1560, 0.62, FARMER, dict(soldier_pose, ra=(75, 25)))
    hat(ctx, 240, 1560, 0.62, 'straw', FARMER['hatc'])
    hx, hy = hand_pos(240, 1560, 0.62, (75, 25))
    rifle(ctx, hx - 40, hy, 0.62, -0.05)
    puff(ctx, hx + 200, hy - 20, (t - 17.13)/0.9, 50)
    dead = t > 17.2
    pig(ctx, 800, 1480, 0.55, t, -1, dead=dead, look=(-0.6, 0.0))
    if 17.13 < t < 17.5:
        big_card(ctx, 640, 700, 'БАХ!', 17.13, t, bg=YELLOW, fg=INK, size=130, rot=-0.08)
    if t > 17.98:
        big_card(ctx, 640, 700, 'СВИНЬИ БОЛЬШЕ НЕТ', 17.98, t, bg=INK, fg=WHITE, size=56)

def s6(ctx, t):  # owner demands $100, farmer: lightning 19.3-23.6
    k = (t - 19.3)/4.3
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 1 + 8*bump(t, 22.62, 0.5))
    farm_bg(ctx, t, top=hexc('#A9B7C2') if t > 22.4 else hexc('#8FC0DA'))
    person(ctx, 260, 1560, 0.62, FARMER, dict(look=(1, 0), stache=True, brow=-0.5, mouth=mtalk(t, 21.1, 23.2), la=(20, 10),
                                               ra=(150, 20) if t > 21.5 else (20, -10)))
    hat(ctx, 260, 1560, 0.62, 'straw', FARMER['hatc'])
    person(ctx, 820, 1560, 0.62, GRIFF, dict(look=(-1, 0), stache=True, brow=0.7, mouth=mtalk(t, 19.36, 20.8),
                                              ra=(140, 30) if 19.9 < t < 21.0 else (20, -10), la=(20, 10), flip=1))
    hat(ctx, 820, 1560, 0.62, 'top', GRIFF['hatc'])
    if 19.36 < t < 22.35: tag_card(ctx, 420, 250, 620, 'ХОЗЯИН СВИНЬИ', 'ГРИФФИН', RED, 19.36, t, col2=RED, icon='UK')
    if 20.35 < t < 22.35: coin_card(ctx, 760, 620, '$100', 20.35, t, col=GREEN, size=100)
    if t > 22.35:
        fl = 1.0 if t > 22.62 else 0.0
        cloud_bolt(ctx, 820, 520, 1.0, fl)
        if 22.62 < t < 22.8:
            setc(ctx, (1, 1, 0.85, 0.5)); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()

def s7(ctx, t):  # British want to arrest him 23.6-25.7
    k = (t - 23.6)/2.1
    cam(ctx, lerp(1.04, 1.12, smooth(k)), 540, 1000, t, 2)
    farm_bg(ctx, t)
    person(ctx, 190, 1560, 0.6, FARMER, dict(look=(1, 0), stache=True, brow=0.9, mouth=0.5, sweat=True, la=(160, 20), ra=(160, 20)))
    hat(ctx, 190, 1560, 0.6, 'straw', FARMER['hatc'])
    adv = smooth((t - 23.6)/1.6)
    for i, xx in enumerate((700, 930)):
        x = xx + 200*(1 - adv)
        person(ctx, x, 1560 + i*20, 0.58, REDC if i == 0 else REDC2, dict(look=(-1, 0), stache=(i == 0), brow=0.8, run=t*8*(1 - adv), la=(20, 10),
                                                                           ra=(80, 10), flip=-1))
        hat(ctx, x, 1560 + i*20, 0.58, 'shako', REDC['hatc'], -1)
        if i == 0:
            hx, hy = hand_pos(x, 1560, 0.58, (80, 10), 1, -1)
            handcuffs(ctx, hx - 30, hy, 0.8, math.sin(t*6)*0.2)
    if t > 24.91: big_card(ctx, 540, 420, 'АРЕСТОВАТЬ!', 24.91, t, bg=RED, fg=WHITE, size=80, rot=0.05)

def s8(ctx, t):  # who came to defend? Pickett's soldiers 25.7-29.3
    k = (t - 25.7)/3.6
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 1 + 5*bump(t, 27.59, 0.4))
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8'))
    setc(ctx, hexc('#6E8F52')); ctx.move_to(-800, 900); ctx.curve_to(0, 860, 500, 880, 1900, 920); ctx.line_to(1900, 1000); ctx.line_to(-800, 1000); ctx.close_path(); ctx.fill()
    sea(ctx, 980, t)
    bx = lerp(1500, 540, smooth((t - 25.8)/1.6))
    show = t > 26.37
    if show:
        for i, (dx, o, hk) in enumerate(((-260, UNION, 'kepi'), (-10, PICKETT, 'kepi'), (240, UNION2, 'kepi'))):
            sx = bx + dx; sy = 1540 + math.sin(t*2.4)*8
            if i == 1:
                person(ctx, sx, sy, 0.6, o, dict(look=(-0.3, 0), stache=True, beard=30, brow=-0.4, la=(20, 10), ra=(150, 30) if t > 27.6 else (20, -10)))
                hat(ctx, sx, sy, 0.6, hk, o['hatc'])
            else:
                soldier(ctx, sx, sy, 0.55, o, hk, t, -1 if i == 0 else 1, brow=-0.3)
    rowboat(ctx, bx, 1620, 1.0, t)
    flag_on_pole(ctx, bx + 380, 1060 + math.sin(t*2.4)*8, 200, 'us', t, 420)
    big_card(ctx, 540, 330, 'КТО ПРИПЛЫЛ?', 25.85, t, size=72)
    if t > 28.69: tag_card(ctx, 160, 520, 760, 'КАПИТАН', 'ДЖОРДЖ ПИКЕТТ', hexc('#2F4A7A'), 28.69, t, col2=hexc('#2F4A7A'), icon='US')

def s9(ctx, t):  # British send warships 29.3-31.7
    k = (t - 29.3)/2.4
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2)
    sky(ctx, hexc('#9AB3C6'), hexc('#E9D6B4'))
    sea(ctx, 1000, t)
    for i, (sx, base, s, d) in enumerate(((180, 1130, 0.42, 29.4), (900, 1150, 0.42, 29.75), (560, 1460, 0.8, 30.1))):
        if t > d:
            slide = 1 - smooth((t - d)/0.8)
            ship(ctx, sx + 500*slide, base, s, t, ph=i)
    if t > 31.11:
        tag_card(ctx, 110, 300, 860, 'КОРОЛЕВСКИЙ ФЛОТ', 'ВОЕННЫЕ КОРАБЛИ', RED, 31.11, t, col2=RED, icon='UK')

def s10(ctx, t):  # admiral refuses war over a pig 31.7-34.8
    k = (t - 31.7)/3.1
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 1)
    sky(ctx, hexc('#9AB3C6'), hexc('#E9D6B4'))
    sea(ctx, 1000, t)
    ship(ctx, 900, 1150, 0.45, t, ph=2, flag=True)
    setc(ctx, hexc('#8A5A36')); ctx.rectangle(-800, 1400, 2700, 1000); ctx.fill()   # deck
    setc(ctx, hexc('#6A4428'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1400, 8, 1000); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-800, 1330, 2700, 70); ctx.fill()
    no = t > 32.99
    person(ctx, 330, 1700, 0.68, ADMIRAL, dict(look=(1, 0), stache=True, beard=10, brow=-0.7 if no else 0.0, mouth=0.3 if no else 0.05,
                                                ra=(95, -20) if no else (20, -10), la=(20, 10)))
    hat(ctx, 330, 1700, 0.68, 'bicorne', ADMIRAL['hatc'])
    setc(ctx, GOLD)
    for side in (-1, 1): rrect(ctx, 330 + side*80*0.68 - 34, 1700 - 0.68*(260 + 300) - 6, 68, 20, 8); ctx.fill()
    if t > 32.55: tag_card(ctx, 40, 260, 620, 'АДМИРАЛ', 'БЕЙНС', hexc('#1F2A44'), 32.55, t, col2=hexc('#1F2A44'), icon='UK')
    if t > 33.3:
        kk = back_out((t - 33.3)/0.35)
        ctx.save(); ctx.translate(720, 720); ctx.scale(kk, kk)
        setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -222, -142, 460, 320, 40); ctx.fill()
        setc(ctx, hexc('#FAF7F0')); rrect(ctx, -230, -150, 460, 320, 40); ctx.fill()
        ctext(ctx, 0, -70, 'ВОЙНА', 54, INK)
        ctext(ctx, 0, -12, 'ИЗ-ЗА', 40, INK)
        pig(ctx, -20, 150, 0.24, t, 1)
        if t > 33.8:
            setc(ctx, RED); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            p = smooth((t - 33.8)/0.2); ctx.move_to(-190, -120); ctx.line_to(-190 + 380*p, -120 + 240*p); ctx.stroke()
            ctx.move_to(190, -120); ctx.line_to(190 - 380*p, -120 + 240*p); ctx.stroke()
        ctx.restore()

def s11(ctx, t):  # German Kaiser settled it 34.8-37.0
    k = (t - 34.8)/2.2
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 1 + 6*bump(t, 36.55, 0.4))
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for i in range(-6, 16): ctx.rectangle(i*160, -400, 22, 1800); ctx.fill()
    # German imperial flag (black-white-red) banners
    for bx in (160, 920):
        for j, c in enumerate((hexc('#1A1A1F'), hexc('#F4EFE4'), hexc('#C7322B'))):
            setc(ctx, c); ctx.rectangle(bx - 90, 120 + j*110, 180, 110); ctx.fill()
    up = t < 36.4
    person(ctx, 540, 1500, 0.72, KAISER, dict(look=(0, 0.3), stache=True, beard=60, brow=0.3 if up else -0.5, la=(20, 10),
                                               ra=(150, 20) if up else (60, 60)))
    hat(ctx, 540, 1500, 0.72, 'pickel', KAISER['hatc'])
    hx, hy = hand_pos(540, 1500, 0.72, (150, 20) if up else (60, 60))
    setc(ctx, hexc('#6A4428')); ctx.rectangle(-800, 1180, 2700, 600); ctx.fill()   # judge's bench
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-800, 1180, 2700, 40); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, 380, 1230, 320, 60, 14); ctx.fill()
    gavel(ctx, hx, hy if up else 1170, 0.8, -0.9 if up else -1.4)
    if t > 35.1: tag_card(ctx, 160, 230, 760, 'КАЙЗЕР ГЕРМАНИИ', 'ВИЛЬГЕЛЬМ I', hexc('#2C3448'), 35.1, t, col2=hexc('#2C3448'), icon='DE')
    if t > 36.55: big_card(ctx, 540, 560, '1872: ОСТРОВ — США', 36.55, t, bg=hexc('#2F4A7A'), fg=WHITE, size=58)

def s12(ctx, t):  # the only casualty: the pig 37.0-39.25
    k = (t - 37.0)/2.25
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 980, t, 1)
    sky(ctx, hexc('#F2C48A'), hexc('#F1E3C0'))
    setc(ctx, hexc('#8FA86A')); ctx.move_to(-800, 1150); ctx.curve_to(0, 1080, 700, 1100, 1900, 1150); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    flag_on_pole(ctx, 120, 780, 180, 'us', t, 400)
    flag_on_pole(ctx, 790, 780, 180, 'uk', t, 400)
    person(ctx, 230, 1600, 0.6, UNION, dict(look=(0.6, -1), smile=0.4, la=(20, 10), ra=(20, -10)))
    hat(ctx, 230, 1600, 0.6, 'kepi', UNION['hatc'])
    person(ctx, 850, 1600, 0.6, REDC, dict(look=(-0.6, -1), smile=0.4, stache=True, la=(20, 10), ra=(20, -10), flip=-1))
    hat(ctx, 850, 1600, 0.6, 'shako', REDC['hatc'], -1)
    rise = smooth((t - 37.2)/1.4)
    pig(ctx, 470, 1300 - 420*rise + math.sin(t*3)*14, 0.55, t, 1, ghost=True)
    big_card(ctx, 540, 330, 'ЖЕРТВЫ: 1 СВИНЬЯ', 37.4, t, bg=INK, fg=WHITE, size=64)

def s13(ctx, t):  # ending 39.25-end
    k = (t - 39.25)/2.75
    cam(ctx, lerp(1.0, 1.06, smooth(k)), 540, 1000, t, 1)
    sky(ctx, hexc('#F2B279'), hexc('#F1DDB0'))
    sea(ctx, 1100, t, col=hexc('#5F8FAE'), dark=hexc('#54809E'))
    island(ctx, 540, 1180, 0.7)
    setc(ctx, hexc('#E8913E', 0.8)); circle(ctx, 880, 300, 110); ctx.fill()
    pig(ctx, 540, 1060, 0.4, t, 1, look=(0, 0))
    big_card(ctx, 540, 620, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 39.36, t, bg=RED, fg=WHITE, size=62)

SCENES = [(0.0, 6.2, s1), (6.2, 10.0, s2), (10.0, 12.2, s3), (12.2, 17.0, s4), (17.0, 19.3, s5), (19.3, 23.6, s6),
          (23.6, 25.7, s7), (25.7, 29.3, s8), (29.3, 31.7, s9), (31.7, 34.8, s10), (34.8, 37.0, s11), (37.0, 39.25, s12),
          (39.25, DUR + 0.1, s13)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
