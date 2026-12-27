# props for «Война бродячей собаки» (граница Греции и Болгарии, октябрь 1925)
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def hand(side, ang, x, y, s, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130; hy = -260 - 260 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + hy*s

def qmark(ctx, x, y, size, t, t_in, col=YELLOW):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctext(ctx, 0, 0, '?', size, col); ctx.restore()

def bubble(ctx, x, y, txt, t_in, t, size=60, col=INK, tail=(-1, 1), bg=hexc('#FFFDF6'), rot=0.0):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    font_face(ctx, size); ext = ctx.text_extents(txt); w = ext.width + 80; h = size*1.8
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -w/2 + 8, -h/2 + 10, w, h, h/2); ctx.fill()
    setc(ctx, bg); rrect(ctx, -w/2, -h/2, w, h, h/2); ctx.fill()
    ctx.move_to(tail[0]*30, h/2 - 6); ctx.line_to(tail[0]*90, h/2 + 70*tail[1]); ctx.line_to(tail[0]*80, h/2 - 6); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, col)
    ctx.restore()

def clouds(ctx, t):
    setc(ctx, (1, 1, 1, 0.7))
    for (cx, cy, r) in ((130, 330, 55), (200, 310, 75), (280, 340, 50), (850, 480, 50), (920, 460, 68)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()

# ---------- uniforms ----------
GREEK = dict(top=hexc('#8C8A52'), pants=hexc('#76743F'), shoes=hexc('#2A1E16'), belt=hexc('#5A3A22'), buttons=hexc('#D9A93A'))
GREEK2 = dict(GREEK, skin=SKIN2)
BULG = dict(top=hexc('#5E6E62'), pants=hexc('#4C5A50'), shoes=hexc('#1E1A16'), belt=hexc('#3A2A1F'), buttons=hexc('#C9C0AC'))
GENERAL = dict(top=hexc('#6E6A3A'), pants=hexc('#4E4A2A'), shoes=hexc('#1E1A16'), belt=hexc('#8E3B36'), buttons=GOLD, hair=hexc('#2A2622'))
DIPLO = dict(top=hexc('#2A2A30'), pants=hexc('#2A2A30'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=hexc('#F1ECE0'))
DIPLO2 = dict(top=hexc('#3E4A5E'), pants=hexc('#2E3646'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), skin=SKIN2, hair=hexc('#9A9088'))

def cap(ctx, x, y, s, col=hexc('#6E6C3A'), band=hexc('#5A3A22'), flip=1):  # peaked military cap
    hx, hy = x, y - (260 + 420)*s
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, col); rrect(ctx, -135, -165, 270, 95, 40); ctx.fill()
    setc(ctx, band); ctx.rectangle(-130, -100, 260, 30); ctx.fill()
    setc(ctx, hexc('#1E1A16')); ctx.move_to(-20, -72); ctx.curve_to(60, -60, 140, -60, 170, -50); ctx.line_to(170, -38); ctx.curve_to(100, -40, 40, -48, -20, -52); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, -120, 16); ctx.fill()
    ctx.restore()

def tophat(ctx, x, y, s, col=hexc('#1E1E24')):
    hx, hy = x, y - (260 + 420)*s
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s); setc(ctx, col)
    rrect(ctx, -170, -112, 340, 30, 14); ctx.fill(); rrect(ctx, -105, -300, 210, 200, 16); ctx.fill()
    setc(ctx, RED); ctx.rectangle(-105, -140, 210, 26); ctx.fill(); ctx.restore()

def rifle(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6A4428')); rrect(ctx, -20, -40, 40, 220, 14); ctx.fill()
    setc(ctx, hexc('#3A3A40')); rrect(ctx, -9, -360, 18, 340, 8); ctx.fill()
    ctx.restore()

def dog(ctx, x, y, s, t, run=0.0, flip=1, sit=False, look=0.0):
    """feet at (x,y), body faces +x"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    fur = hexc('#C98A4A'); dark = hexc('#8E5A2E')
    ph = t*14 if run else 0
    if sit:
        setc(ctx, fur); ellipse(ctx, -30, -120, 110, 110); ctx.fill()
        setc(ctx, dark); rrect(ctx, -110, -40, 90, 40, 18); ctx.fill()
        setc(ctx, fur); ellipse(ctx, 60, -190, 75, 95); ctx.fill()
        rrect(ctx, 30, -190, 44, 190, 18); ctx.fill(); rrect(ctx, 80, -190, 44, 190, 18); ctx.fill()
        setc(ctx, hexc('#4A2E1A')); rrect(ctx, 24, -22, 56, 24, 10); ctx.fill(); rrect(ctx, 74, -22, 56, 24, 10); ctx.fill()
        setc(ctx, dark); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-130, -60); ctx.curve_to(-200, -60, -220, -110 + math.sin(t*10)*25, -200, -150 + math.sin(t*10)*25); ctx.stroke()
        hx, hy = 70, -300
    else:
        for i, lx in enumerate((-110, -70, 90, 130)):
            sw = math.sin(ph + i*1.7)*35*run
            setc(ctx, dark if i % 2 else fur); rrect(ctx, lx - 18 + sw*0.5, -140, 36, 140, 14); ctx.fill()
            setc(ctx, hexc('#4A2E1A')); rrect(ctx, lx - 22 + sw, -20, 50, 24, 10); ctx.fill()
        bob = abs(math.sin(ph))*12*run
        setc(ctx, fur); ellipse(ctx, 10, -170 - bob, 170, 70); ctx.fill()
        setc(ctx, dark); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        wag = math.sin(t*12)*25
        ctx.move_to(-150, -190 - bob); ctx.curve_to(-200, -220, -230, -270 + wag, -220, -300 + wag); ctx.stroke()
        hx, hy = 170, -260 - bob
    setc(ctx, fur); circle(ctx, hx, hy, 85); ctx.fill()
    ellipse(ctx, hx + 80, hy + 25, 55, 38); ctx.fill()
    setc(ctx, hexc('#1E1414')); circle(ctx, hx + 128, hy + 14, 16); ctx.fill()
    setc(ctx, dark); ctx.save(); ctx.translate(hx - 45, hy - 40); ctx.rotate(0.5 + math.sin(t*9)*0.15*run); ellipse(ctx, 0, 40, 30, 70); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#FAF6EE')); ellipse(ctx, hx + 30, hy - 15, 28, 32); ctx.fill()
    setc(ctx, hexc('#141414')); circle(ctx, hx + 38 + look*8, hy - 12, 8); ctx.fill()
    if run or sit:
        setc(ctx, hexc('#E2607A')); ellipse(ctx, hx + 95, hy + 66, 16, 24); ctx.fill()
    setc(ctx, RED); ctx.rectangle(hx - 70, hy + 50, 60, 16); ctx.fill()  # collar
    ctx.restore()

# ---------- border ----------
def mountains(ctx, top=hexc('#8FC0DA'), bot=hexc('#F1E3C0')):
    g = cairo.LinearGradient(0, -400, 0, 1300); g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#8E9AA6'))
    ctx.move_to(-800, 1100); ctx.line_to(-200, 520); ctx.line_to(150, 860); ctx.line_to(520, 440); ctx.line_to(880, 820); ctx.line_to(1250, 520); ctx.line_to(1900, 1100); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F1ECE0'))
    for (px, py) in ((-200, 520), (520, 440), (1250, 520)):
        ctx.move_to(px - 70, py + 70); ctx.line_to(px, py); ctx.line_to(px + 70, py + 70); ctx.line_to(px + 30, py + 55); ctx.line_to(px, py + 80); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7E9A62')); ctx.move_to(-800, 1250); ctx.curve_to(0, 1000, 600, 1100, 1900, 980); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#94AE6E')); ctx.rectangle(-800, 1500, 2700, 1000); ctx.fill()
    setc(ctx, hexc('#5E7E4A'))
    for (tx, ty, r) in ((60, 1150, 60), (180, 1120, 75), (960, 1060, 70), (1060, 1090, 55)):
        ctx.rectangle(tx - 10, ty, 20, 80); ctx.fill(); circle(ctx, tx, ty - 10, r); ctx.fill()

def border_line(ctx, x, y0=1450, y1=2200):
    setc(ctx, (1, 1, 1, 0.75)); ctx.set_line_width(12); ctx.set_dash([40, 30])
    ctx.move_to(x, y0); ctx.line_to(x, y1); ctx.stroke(); ctx.set_dash([])

def signpost(ctx, x, base, txt, col, flip=1, s=1.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(-12, -380, 24, 380); ctx.fill()
    font_face(ctx, 52); ext = ctx.text_extents(txt); w = ext.width + 90
    x0 = 0 if flip > 0 else -w
    setc(ctx, col); ctx.new_path()
    if flip > 0: ctx.move_to(x0, -400); ctx.line_to(x0 + w - 40, -400); ctx.line_to(x0 + w, -350); ctx.line_to(x0 + w - 40, -300); ctx.line_to(x0, -300)
    else: ctx.move_to(x0 + w, -400); ctx.line_to(x0 + 40, -400); ctx.line_to(x0, -350); ctx.line_to(x0 + 40, -300); ctx.line_to(x0 + w, -300)
    ctx.close_path(); ctx.fill()
    ctext(ctx, x0 + w/2, -332, txt, 52, WHITE)
    ctx.restore()

def sentry_box(ctx, x, base, s, col=hexc('#E9E2CF'), stripe=hexc('#4F7A4F')):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.rectangle(-110, -520, 220, 520); ctx.fill()
    setc(ctx, stripe)
    for i in range(5): ctx.rectangle(-110, -500 + i*100, 220, 40); ctx.fill()
    setc(ctx, hexc('#5A3A22')); ctx.move_to(-140, -510); ctx.line_to(0, -620); ctx.line_to(140, -510); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2A2420')); rrect(ctx, -60, -420, 120, 400, 20); ctx.fill()
    ctx.restore()

def barrier(ctx, x, y, w, ang=0.0):
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(x - 18, y - 160, 36, 160); ctx.fill()
    ctx.save(); ctx.translate(x, y - 140); ctx.rotate(ang)
    for i in range(int(w/60)):
        setc(ctx, RED if i % 2 == 0 else WHITE); ctx.rectangle(i*60, -16, 60, 32); ctx.fill()
    ctx.restore()

def flash(ctx, x, y, r, k):
    if k <= 0: return
    setc(ctx, (1, .9, .4, k)); ctx.new_path()
    for i in range(16):
        a = i*math.pi/8; rr = r if i % 2 == 0 else r*0.45
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

# ---------- paper, clock, money ----------
def scroll(ctx, x, y, s, title, lines, rot=0.0, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*k, s*k)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -250 + 12, -330 + 14, 500, 660, 20); ctx.fill()
    setc(ctx, hexc('#F3E6C4')); rrect(ctx, -250, -330, 500, 660, 20); ctx.fill()
    setc(ctx, hexc('#D9C392')); rrect(ctx, -270, -360, 540, 60, 30); ctx.fill(); rrect(ctx, -270, 300, 540, 60, 30); ctx.fill()
    ctext(ctx, 0, -210, title, 54, RED)
    for i, ln in enumerate(lines): ctext(ctx, 0, -90 + i*90, ln, 46, INK)
    setc(ctx, RED); circle(ctx, 150, 230, 50); ctx.fill()
    ctx.restore()

def clock(ctx, x, y, r, t, label='48'):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 10, r); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, RED); ctx.set_line_width(r*0.12); circle(ctx, x, y, r*0.94); ctx.stroke()
    setc(ctx, INK)
    for i in range(12):
        a = i*math.pi/6; ctx.rectangle(x + math.cos(a)*r*0.78 - 6, y + math.sin(a)*r*0.78 - 6, 12, 12); ctx.fill()
    ctx.set_line_width(r*0.07); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a = t*6; ctx.move_to(x, y); ctx.line_to(x + math.sin(a)*r*0.7, y - math.cos(a)*r*0.7); ctx.stroke()
    a = t*0.5; ctx.move_to(x, y); ctx.line_to(x + math.sin(a)*r*0.45, y - math.cos(a)*r*0.45); ctx.stroke()
    circle(ctx, x, y, r*0.08); ctx.fill()

def moneybag(ctx, x, y, s, txt='£'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); ellipse(ctx, 0, 10, 190, 30); ctx.fill()
    setc(ctx, hexc('#C79A5A')); ctx.move_to(-60, -260); ctx.curve_to(-260, -150, -220, 0, 0, 0); ctx.curve_to(220, 0, 260, -150, 60, -260); ctx.close_path(); ctx.fill()
    ellipse(ctx, 0, -280, 90, 40); ctx.fill()
    setc(ctx, hexc('#8E5A2E')); ctx.rectangle(-70, -268, 140, 22); ctx.fill()
    ctext(ctx, 0, -60, txt, 170, hexc('#5A3A22'))
    ctx.restore()

def coin(ctx, x, y, r):
    setc(ctx, hexc('#B8892A')); circle(ctx, x + 4, y + 6, r); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, x, y, r*0.7); ctx.fill()

def palace(ctx):  # League of Nations hall, Geneva — light classical facade
    g = cairo.LinearGradient(0, -400, 0, 1300); g.add_color_stop_rgb(0, .55, .75, .86); g.add_color_stop_rgb(1, .95, .9, .8)
    ctx.set_source(g); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7E9AB0')); ctx.move_to(-800, 1000); ctx.line_to(-100, 640); ctx.line_to(300, 900); ctx.line_to(800, 600); ctx.line_to(1900, 1000); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#E9E2CF')); ctx.rectangle(-60, 620, 1200, 700); ctx.fill()
    setc(ctx, hexc('#D8CDB2')); ctx.move_to(-100, 640); ctx.line_to(540, 380); ctx.line_to(1180, 640); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9BC9C')); ctx.rectangle(-80, 620, 1240, 40); ctx.fill()
    setc(ctx, hexc('#F6F1E4'))
    for i in range(7): rrect(ctx, 0 + i*165, 690, 70, 600, 10); ctx.fill()
    setc(ctx, hexc('#B7A982')); ctx.rectangle(-100, 1300, 1280, 60); ctx.fill()
    setc(ctx, hexc('#C9B48E')); ctx.rectangle(-800, 1360, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#B79F78'))
    for r in range(8): ctx.rectangle(-800, 1420 + r*110, 2700, 8); ctx.fill()

def hq(ctx):  # Athens HQ: office with map
    setc(ctx, hexc('#6B7F6A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#617460'))
    for i in range(-6, 16): ctx.rectangle(i*140, -400, 60, 1800); ctx.fill()
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(140, 380, 800, 520); ctx.fill()
    setc(ctx, hexc('#E9DFC0')); ctx.rectangle(170, 410, 740, 460); ctx.fill()
    setc(ctx, hexc('#A8C49A')); ctx.move_to(200, 440); ctx.line_to(880, 440); ctx.line_to(880, 600); ctx.curve_to(700, 640, 500, 580, 200, 640); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9B07A')); ctx.move_to(200, 640); ctx.curve_to(500, 580, 700, 640, 880, 600); ctx.line_to(880, 840); ctx.line_to(200, 840); ctx.close_path(); ctx.fill()
    setc(ctx, RED); ctx.set_line_width(8); ctx.set_dash([20, 14])
    ctx.move_to(200, 640); ctx.curve_to(500, 580, 700, 640, 880, 600); ctx.stroke(); ctx.set_dash([])
    setc(ctx, INK)
    font_face(ctx, 34); ctx.move_to(420, 520); ctx.show_text('БОЛГАРИЯ'); ctx.move_to(440, 760); ctx.show_text('ГРЕЦИЯ')
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#6E4A2C'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()
