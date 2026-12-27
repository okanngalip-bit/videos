# props for «Тюльпанная лихорадка» (Голландия, 1637)
exec(open('props_base.py').read())

# ---------- outfits (Dutch 17th c.) ----------
MERCH = dict(top=hexc('#26262C'), pants=hexc('#26262C'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=hexc('#C9C0AC'), belt=hexc('#5A3A22'))
MERCH2 = dict(top=hexc('#6E3B3A'), pants=hexc('#3A2A2A'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, skin=SKIN2, hair=hexc('#5A3420'))
MERCH3 = dict(top=hexc('#3E5A4A'), pants=hexc('#2E3A30'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=hexc('#8A5A2A'), beardc=hexc('#8A5A2A'))
LADYD = dict(kind='dress', top=hexc('#2A2A30'), skirt=hexc('#2A2A30'), apron=hexc('#E9E2CF'), lady=True, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'))
LADYD2 = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#4C5E7A'), apron=hexc('#EDE4CF'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A2A2A'), skin=SKIN2)
SAILOR = dict(top=hexc('#E9E2CF'), pants=hexc('#3E4A6E'), shoes=hexc('#3A2A1F'), belt=hexc('#8E3B36'), hatc=hexc('#B8433A'), hair=hexc('#7A4A2A'), beardc=hexc('#7A4A2A'))
CRAFT = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), apron=None, hatc=hexc('#5A3420'))
AUCT = dict(kind='robe', top=hexc('#2A2A34'), shoes=hexc('#151515'), trim=hexc('#8E3B36'), collar=hexc('#F1ECE0'), hatc=hexc('#1A1A1F'), hair=hexc('#9A9088'), brow=hexc('#6A6058'), beardc=hexc('#9A9088'))

def head_pos(x, y, s): return x, y - (260 + 420)*s

def capotain(ctx, x, y, s, col=hexc('#1E1E24'), band=hexc('#8E3B36')):  # tall Dutch hat with brim
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-105, -100); ctx.line_to(-85, -290); ctx.curve_to(-40, -310, 40, -310, 85, -290); ctx.line_to(105, -100); ctx.close_path(); ctx.fill()
    ellipse(ctx, 0, -100, 190, 34); ctx.fill()
    setc(ctx, band); ctx.move_to(-102, -150); ctx.line_to(102, -150); ctx.line_to(105, -112); ctx.line_to(-105, -112); ctx.close_path(); ctx.fill()
    ctx.restore()

def ruff(ctx, x, y, s, col=hexc('#F6F2E8')):  # millstone collar under the chin
    ctx.save(); ctx.translate(x, y - 545*s); ctx.scale(s, s)
    setc(ctx, col); ellipse(ctx, 0, 0, 150, 38); ctx.fill()
    setc(ctx, hexc('#D8D0BE')); ctx.set_line_width(4)
    for i in range(-5, 6): ctx.move_to(i*26, -34 + abs(i)*3); ctx.line_to(i*28, 38 - abs(i)*3); ctx.stroke()
    ctx.restore()

def knitcap(ctx, x, y, s, col=hexc('#B8433A')):  # sailor's knit cap
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.new_path(); ctx.arc(0, -60, 130, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, -138, -80, 276, 46, 20); ctx.fill()
    circle(ctx, 0, -195, 26); ctx.fill()
    ctx.restore()

def stripes(ctx, x, y, s):  # sailor's shirt stripes
    ctx.save(); ctx.translate(x, y - 260*s); ctx.scale(s, s)
    rrect(ctx, -120, -300, 240, 320, 60); ctx.clip()
    setc(ctx, hexc('#3E4A6E'))
    for i in range(6): ctx.rectangle(-130, -280 + i*52, 260, 20); ctx.fill()
    ctx.restore()

# ---------- tulips ----------
def tulip(ctx, x, y, s, col=RED, col2=None, stem=hexc('#4F8A4F'), sway=0.0, flame=False):
    """y = bottom of stem"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(s, s)
    setc(ctx, stem); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.curve_to(6, -80, -6, -160, 0, -230); ctx.stroke()
    ctx.move_to(0, -30); ctx.curve_to(-70, -60, -80, -140, -60, -180); ctx.curve_to(-40, -120, -20, -80, 0, -60); ctx.close_path(); ctx.fill()
    ctx.move_to(0, -50); ctx.curve_to(60, -80, 70, -150, 52, -190); ctx.curve_to(36, -130, 18, -95, 0, -80); ctx.close_path(); ctx.fill()
    ctx.translate(0, -230)
    def cup():
        ctx.new_path(); ctx.move_to(-60, -10); ctx.curve_to(-70, -60, -66, -110, -50, -140); ctx.line_to(-28, -98); ctx.line_to(0, -150)
        ctx.line_to(28, -98); ctx.line_to(50, -140); ctx.curve_to(66, -110, 70, -60, 60, -10); ctx.curve_to(40, 20, -40, 20, -60, -10); ctx.close_path()
    setc(ctx, col); cup(); ctx.fill()
    if flame and col2:  # "broken" striped petals like Semper Augustus
        ctx.save(); cup(); ctx.clip(); setc(ctx, col2)
        for dx in (-44, -16, 14, 42):
            ctx.move_to(dx - 7, 20); ctx.curve_to(dx - 14, -40, dx + 8, -90, dx, -160); ctx.line_to(dx + 9, -160); ctx.curve_to(dx + 16, -90, dx - 2, -40, dx + 7, 20); ctx.close_path(); ctx.fill()
        ctx.restore()
    else:
        setc(ctx, (1, 1, 1, 0.18)); ctx.move_to(-20, -10); ctx.curve_to(-40, -60, -30, -100, -20, -120); ctx.line_to(-6, -40); ctx.close_path(); ctx.fill()
    ctx.restore()

def bulb(ctx, x, y, s, col=hexc('#C98A5A'), dark=hexc('#8E5A3A'), bite=0.0):
    """tulip bulb; y = bottom"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.22)); ellipse(ctx, 0, 6, 110, 18); ctx.fill()
    setc(ctx, hexc('#E9DFC8'))
    for i in range(-3, 4): ctx.move_to(i*14, 0); ctx.line_to(i*22, 22); ctx.set_line_width(5); ctx.stroke()  # roots
    setc(ctx, col); ctx.new_path(); ctx.move_to(0, -230); ctx.curve_to(30, -190, 120, -150, 110, -70); ctx.curve_to(100, -10, 50, 0, 0, 0)
    ctx.curve_to(-50, 0, -100, -10, -110, -70); ctx.curve_to(-120, -150, -30, -190, 0, -230); ctx.close_path(); ctx.fill()
    setc(ctx, dark); ctx.set_line_width(6)
    for k in (-60, 0, 60):
        ctx.move_to(k*0.2, -220); ctx.curve_to(k*1.3, -150, k*1.3, -60, k*0.6, -6); ctx.stroke()
    setc(ctx, hexc('#F1E3C0', 0.5)); ellipse(ctx, -50, -110, 18, 40); ctx.fill()
    if bite > 0:  # bite marks (cut out with background-coloured circles drawn by caller)
        pass
    ctx.restore()

def onion(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C9A0C8')); ctx.new_path(); ctx.move_to(0, -200); ctx.curve_to(20, -160, 110, -130, 100, -60); ctx.curve_to(90, 0, -90, 0, -100, -60)
    ctx.curve_to(-110, -130, -20, -160, 0, -200); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9A6A9A')); ctx.set_line_width(5)
    for k in (-50, 0, 50): ctx.move_to(0, -190); ctx.curve_to(k*1.4, -130, k*1.4, -40, k*0.5, -4); ctx.stroke()
    ctx.restore()

def herring(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#8FA3B0')); ellipse(ctx, 0, 0, 150, 38); ctx.fill()
    ctx.move_to(130, 0); ctx.line_to(210, -45); ctx.line_to(195, 0); ctx.line_to(210, 45); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9D6DE')); ellipse(ctx, -10, 12, 120, 16); ctx.fill()
    setc(ctx, hexc('#5E6E7A')); ellipse(ctx, -10, -20, 120, 10); ctx.fill()
    setc(ctx, WHITE); circle(ctx, -110, -6, 11); ctx.fill(); setc(ctx, INK); circle(ctx, -112, -6, 5); ctx.fill()
    ctx.restore()

def contract(ctx, x, y, s, rot=0.0, title='ДОГОВОР'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -100 + 8, -130 + 10, 200, 260, 10); ctx.fill()
    setc(ctx, hexc('#FAF3DE')); rrect(ctx, -100, -130, 200, 260, 10); ctx.fill()
    ctext(ctx, 0, -80, title, 30, INK)
    setc(ctx, (.35, .35, .35, 1))
    for i in range(5): ctx.rectangle(-70, -50 + i*30, 140 - (i % 2)*30, 8); ctx.fill()
    tulip(ctx, 50, 110, 0.22, col=RED)
    setc(ctx, RED); circle(ctx, -55, 92, 20); ctx.fill()
    ctx.restore()

def mug(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#8E6A3A')); rrect(ctx, -45, -120, 90, 120, 12); ctx.fill()
    ctx.set_line_width(16); ctx.new_path(); ctx.arc(52, -60, 30, -math.pi/2, math.pi/2); ctx.stroke()
    setc(ctx, hexc('#F6EBC8')); ellipse(ctx, 0, -120, 50, 20); ctx.fill(); circle(ctx, -20, -128, 18); ctx.fill(); circle(ctx, 18, -130, 16); ctx.fill()
    setc(ctx, hexc('#6E4A2A')); ctx.rectangle(-45, -90, 90, 10); ctx.fill(); ctx.rectangle(-45, -30, 90, 10); ctx.fill()
    ctx.restore()

def gavel(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#6E4428')); rrect(ctx, -10, -10, 20, 170, 8); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -70, -50, 140, 60, 18); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-48, -50, 12, 60); ctx.fill(); ctx.rectangle(36, -50, 12, 60); ctx.fill()
    ctx.restore()

def hammer(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#8E6A3A')); rrect(ctx, -9, -10, 18, 170, 6); ctx.fill()
    setc(ctx, hexc('#5E6470')); rrect(ctx, -60, -40, 120, 44, 8); ctx.fill()
    ctx.restore()

def scale_beam(ctx, cx, top, s, tilt):
    """balance scale; tilt>0 = left pan lower"""
    ctx.save(); ctx.translate(cx, top); ctx.scale(s, s)
    setc(ctx, hexc('#8E6A3A')); ctx.rectangle(-16, 0, 32, 640); ctx.fill(); rrect(ctx, -140, 620, 280, 40, 14); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 0, 0, 26); ctx.fill()
    ctx.rotate(-tilt)
    setc(ctx, hexc('#B8892A')); rrect(ctx, -420, -12, 840, 24, 12); ctx.fill()
    ctx.restore()
    pans = []
    for side in (-1, 1):
        ex = cx + side*420*s*math.cos(tilt); ey = top - side*420*s*math.sin(tilt)
        py = ey + 300*s
        setc(ctx, hexc('#8E6A3A')); ctx.set_line_width(5)
        ctx.move_to(ex, ey); ctx.line_to(ex - 150*s, py); ctx.move_to(ex, ey); ctx.line_to(ex + 150*s, py); ctx.stroke()
        setc(ctx, hexc('#B8892A')); ctx.new_path(); ctx.move_to(ex - 170*s, py); ctx.curve_to(ex - 120*s, py + 60*s, ex + 120*s, py + 60*s, ex + 170*s, py); ctx.close_path(); ctx.fill()
        pans.append((ex, py))
    return pans

def mini_house(ctx, x, base, s, col=hexc('#B8573E')):
    """little Dutch gable house (sits on the scale)"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-100, 0); ctx.line_to(-100, -200); ctx.line_to(-60, -200); ctx.line_to(-60, -250); ctx.line_to(-25, -250)
    ctx.line_to(-25, -300); ctx.line_to(25, -300); ctx.line_to(25, -250); ctx.line_to(60, -250); ctx.line_to(60, -200); ctx.line_to(100, -200); ctx.line_to(100, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for (wx, wy) in ((-60, -170), (20, -170), (-60, -100), (20, -100), (-15, -265)):
        rrect(ctx, wx, wy, 40 if wy > -200 else 30, 50 if wy > -200 else 30, 4); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, -20, -60, 40, 60, 6); ctx.fill()
    ctx.restore()

# ---------- Dutch backgrounds ----------
GABLE_COLS = [hexc('#B8573E'), hexc('#8E4A38'), hexc('#D9A27A'), hexc('#6E4A3A'), hexc('#C98A5A')]
def gable_house(ctx, x, base, w, h, col, win=hexc('#F2D27A'), snow=False):
    step = w/6
    setc(ctx, col); ctx.move_to(x, base); ctx.line_to(x, base - h); ctx.line_to(x + step, base - h); ctx.line_to(x + step, base - h - 60)
    ctx.line_to(x + 2*step, base - h - 60); ctx.line_to(x + 2*step, base - h - 120); ctx.line_to(x + 4*step, base - h - 120)
    ctx.line_to(x + 4*step, base - h - 60); ctx.line_to(x + 5*step, base - h - 60); ctx.line_to(x + 5*step, base - h); ctx.line_to(x + w, base - h)
    ctx.line_to(x + w, base); ctx.close_path(); ctx.fill()
    if snow:
        setc(ctx, hexc('#FBFBFF'))
        for (sx, sy, sw) in ((x, base - h, step), (x + step, base - h - 60, step), (x + 2*step, base - h - 120, 2*step), (x + 4*step, base - h - 60, step), (x + 5*step, base - h, step)):
            rrect(ctx, sx - 4, sy - 12, sw + 8, 18, 8); ctx.fill()
    setc(ctx, win)
    rows = int((h - 120)/130)
    for r in range(rows):
        for c in range(3):
            rrect(ctx, x + w*0.12 + c*w*0.28, base - h + 50 + r*130, w*0.18, 80, 6); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(x + 2*step + 10, base - h - 90, 2*step - 20, 14); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); rrect(ctx, x + w/2 - 34, base - 110, 68, 110, 10); ctx.fill()

def windmill(ctx, x, base, s, t, col=hexc('#6E4A3A')):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-90, 0); ctx.line_to(-55, -420); ctx.line_to(55, -420); ctx.line_to(90, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.move_to(-70, -420); ctx.curve_to(-60, -500, 60, -500, 70, -420); ctx.close_path(); ctx.fill()
    rrect(ctx, -25, -90, 50, 90, 10); ctx.fill()
    ctx.translate(0, -430); ctx.rotate(t*0.8)
    for i in range(4):
        ctx.save(); ctx.rotate(i*math.pi/2)
        setc(ctx, hexc('#4A2E20')); ctx.rectangle(-8, 0, 16, 300); ctx.fill()
        setc(ctx, hexc('#EDE4CF')); ctx.rectangle(10, 60, 60, 230); ctx.fill()
        setc(ctx, hexc('#CFC4AA'))
        for k in range(4): ctx.rectangle(10, 90 + k*55, 60, 6); ctx.fill()
        ctx.restore()
    setc(ctx, hexc('#2A1E16')); circle(ctx, 0, 0, 20); ctx.fill()
    ctx.restore()

def snowfall(ctx, t, n=50, a=0.85):
    setc(ctx, (1, 1, 1, a))
    for i in range(n):
        x = (i*137.5 + math.sin(t*0.8 + i)*40) % 1200 - 60
        y = (i*263.1 + t*(90 + (i % 5)*20)) % 2100 - 100
        circle(ctx, x, y, 5 + (i % 4)*2); ctx.fill()

def canal_town(ctx, t, top=hexc('#A9C6DA'), bot=hexc('#EEF1F4'), snow=True):
    sky(ctx, top, bot)
    windmill(ctx, 900, 900, 0.7, t)
    for i, (hx, hw, hh) in enumerate(((-120, 300, 620), (180, 280, 720), (460, 300, 600), (760, 280, 680), (1040, 300, 640))):
        gable_house(ctx, hx, 1200, hw, hh, GABLE_COLS[i % 5], snow=snow)
    setc(ctx, hexc('#7A6A5A')); ctx.rectangle(-800, 1200, 2700, 60); ctx.fill()
    g = cairo.LinearGradient(0, 1260, 0, 2400); g.add_color_stop_rgb(0, .55, .7, .8); g.add_color_stop_rgb(1, .78, .86, .92)
    ctx.set_source(g); ctx.rectangle(-800, 1260, 2700, 1200); ctx.fill()  # frozen canal
    setc(ctx, (1, 1, 1, 0.35))
    for i in range(6): rrect(ctx, -100 + i*230 + (i % 2)*60, 1380 + (i % 3)*140, 200, 14, 7); ctx.fill()

def tavern(ctx):
    setc(ctx, hexc('#6E4A2E')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5A3C24'))
    for i in range(-6, 16): ctx.rectangle(i*180, -400, 16, 1800); ctx.fill()
    setc(ctx, hexc('#4A2E1C')); ctx.rectangle(-800, 120, 2700, 50); ctx.fill()
    # window with lead glass + snow outside
    setc(ctx, hexc('#4A2E1C')); rrect(ctx, 300, 420, 480, 420, 20); ctx.fill()
    setc(ctx, hexc('#BFD3E2')); rrect(ctx, 320, 440, 440, 380, 12); ctx.fill()
    setc(ctx, hexc('#4A2E1C')); ctx.set_line_width(6)
    for i in range(1, 6): ctx.move_to(320 + i*73, 440); ctx.line_to(320 + i*73, 820); ctx.stroke()
    for i in range(1, 5): ctx.move_to(320, 440 + i*76); ctx.line_to(760, 440 + i*76); ctx.stroke()
    # lamps
    for lx in (120, 960):
        setc(ctx, (1, .85, .45, .18)); circle(ctx, lx, 560, 140); ctx.fill()
        setc(ctx, hexc('#F2D27A')); rrect(ctx, lx - 30, 520, 60, 80, 14); ctx.fill()
        setc(ctx, hexc('#3A2A1F')); ctx.rectangle(lx - 4, 170, 8, 350); ctx.fill()
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1320, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#7A5636'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1320, 8, 1100); ctx.fill()

def table(ctx, x, y, w):
    setc(ctx, hexc('#4A2E1C')); ctx.rectangle(x - w/2 + 40, y, 36, 300); ctx.fill(); ctx.rectangle(x + w/2 - 76, y, 36, 300); ctx.fill()
    setc(ctx, hexc('#9C6A3E')); rrect(ctx, x - w/2, y - 30, w, 60, 12); ctx.fill()
    setc(ctx, hexc('#7A4E2A')); ctx.rectangle(x - w/2, y + 14, w, 16); ctx.fill()

def spotlight(ctx, x, top, bot, w, a=0.35):
    setc(ctx, (1, .95, .7, a)); ctx.move_to(x - 60, top); ctx.line_to(x + 60, top); ctx.line_to(x + w, bot); ctx.line_to(x - w, bot); ctx.close_path(); ctx.fill()

def pedestal(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#E9DFC8')); rrect(ctx, -130, -60, 260, 60, 10); ctx.fill(); ctx.rectangle(-90, -380, 180, 330); ctx.fill(); rrect(ctx, -130, -420, 260, 50, 10); ctx.fill()
    setc(ctx, hexc('#CFC2A4')); ctx.rectangle(-90, -370, 24, 310); ctx.fill(); ctx.rectangle(66, -370, 24, 310); ctx.fill()
    ctx.restore()

def crash_chart(ctx, x, y, w, h, k, t):
    """price chart: rises then crashes; k = 0..1 progress of the line"""
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, x, y, w, h, 24); ctx.fill()
    setc(ctx, hexc('#D8D0BE')); ctx.set_line_width(3)
    for i in range(1, 5): ctx.move_to(x + 30, y + i*h/5); ctx.line_to(x + w - 30, y + i*h/5); ctx.stroke()
    pts = [(0, .82), (.15, .78), (.3, .7), (.45, .55), (.6, .3), (.7, .12), (.76, .1), (.82, .5), (.9, .85), (1, .9)]
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    path = []
    for (a, b) in pts:
        if a <= k: path.append((a, b))
    if path and path[-1][0] < k:
        i = len(path); a0, b0 = pts[i - 1]; a1, b1 = pts[min(i, len(pts) - 1)]
        f = (k - a0)/max(1e-6, a1 - a0); path.append((k, b0 + (b1 - b0)*f))
    for i in range(1, len(path)):
        a0, b0 = path[i - 1]; a1, b1 = path[i]
        setc(ctx, GREEN if b1 <= b0 else RED)
        ctx.move_to(x + 40 + a0*(w - 80), y + 30 + b0*(h - 60)); ctx.line_to(x + 40 + a1*(w - 80), y + 30 + b1*(h - 60)); ctx.stroke()
    if path:
        a, b = path[-1]; px, py = x + 40 + a*(w - 80), y + 30 + b*(h - 60)
        tulip(ctx, px, py + 10, 0.32, col=RED if a > .76 else YELLOW, sway=0.6 if a > .76 else 0)
