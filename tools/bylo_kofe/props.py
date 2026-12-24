exec(open('helpers.py').read())

WIG = hexc('#ECE8E0'); WIGD = hexc('#CFC8BC')
KING = dict(top=hexc('#2F4A8E'), pants=hexc('#E9E2CF'), shoes=hexc('#1E1B1A'), buttons=GOLD, collar=hexc('#F6F2E8'), hair=WIG, brow=hexc('#8A8078'), sleeve=hexc('#2F4A8E'))
PRIS1 = dict(top=hexc('#8C7E66'), pants=hexc('#6B5E4A'), shoes=hexc('#3A2A1F'), belt=hexc('#4A3A2A'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
PRIS2 = dict(PRIS1)
GUARD = dict(top=hexc('#2F5A8E'), pants=hexc('#E2D6B0'), shoes=hexc('#1E1B1A'), buttons=GOLD, belt=hexc('#E9E2CF'), collar=hexc('#F4BE3C'))
DOCA = dict(kind='robe', top=hexc('#26262C'), shoes=hexc('#151515'), trim=hexc('#8E3B36'), collar=hexc('#F1ECE0'), hatc=hexc('#1A1A1F'), hair=WIG, brow=hexc('#8A8078'))
DOCB = dict(DOCA, trim=GOLD, hair=hexc('#E0D6C0'))
OLD1 = dict(PRIS1, hair=hexc('#D8D4CC'), brow=hexc('#B8B2A8'), top=hexc('#6E5A46'))
GUEST1 = dict(kind='dress', top=hexc('#C74B5A'), skirt=hexc('#A83A4A'), lady=True, hair=WIG, brow=hexc('#9A9088'), shoes=hexc('#2A1E16'))
GUEST2 = dict(kind='dress', top=hexc('#4F8A6B'), skirt=hexc('#3E7058'), lady=True, hair=hexc('#E8D9B0'), brow=hexc('#A88234'), shoes=hexc('#2A1E16'))
GUEST3 = dict(top=hexc('#B08A3E'), pants=hexc('#5B3A5A'), shoes=hexc('#1E1B1A'), collar=hexc('#F6F2E8'), hair=WIG, buttons=hexc('#F6F2E8'))
CLOAK = dict(top=hexc('#1E1E26'), pants=hexc('#1E1E26'), shoes=hexc('#111111'), hair=hexc('#1E1B1A'))
MOD1 = dict(top=hexc('#E2B23C'), pants=hexc('#3E4A5E'), shoes=hexc('#F1ECE0'), hair=hexc('#E8D08A'), brow=hexc('#B89A50'))
MOD2 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#3E4A5E'), lady=True, hair=hexc('#F0DC9A'), brow=hexc('#B89A50'), shoes=hexc('#2A1E16'))
MOD3 = dict(top=hexc('#C74B5A'), pants=hexc('#2B2D3A'), shoes=hexc('#151515'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))

def wig_curls(ctx, x, y, s):  # powdered wig: rolled curls over the ears
    hy = y - 680*s
    for d in (-1, 1):
        for k in range(2):
            setc(ctx, WIG); circle(ctx, x + d*132*s, hy + (-10 + k*44)*s, 30*s); ctx.fill()
            setc(ctx, WIGD); circle(ctx, x + d*132*s, hy + (-10 + k*44)*s, 12*s); ctx.fill()

def crown(ctx, x, y, s, rot=0.0):
    hy = y - 680*s
    ctx.save(); ctx.translate(x, hy - 120*s); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.move_to(-95, 30); ctx.line_to(-110, -70); ctx.line_to(-55, -20); ctx.line_to(0, -95); ctx.line_to(55, -20); ctx.line_to(110, -70); ctx.line_to(95, 30); ctx.close_path(); ctx.fill()
    for (cx, cy, c) in ((-110, -70, RED), (0, -95, hexc('#2F6BA8')), (110, -70, RED)):
        setc(ctx, c); circle(ctx, cx, cy, 15); ctx.fill()
    setc(ctx, hexc('#B8892A')); ctx.rectangle(-95, 8, 190, 22); ctx.fill()
    ctx.restore()

def cape(ctx, x, y, s):  # royal ermine cape behind the body
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#B23A3A')); ctx.move_to(-130, -560); ctx.line_to(130, -560); ctx.line_to(200, -200); ctx.line_to(-200, -200); ctx.close_path(); ctx.fill()
    ctx.restore()

def king(ctx, x, y, s, pose, mask=False):
    cape(ctx, x, y, s)
    person(ctx, x, y, s, KING, pose)
    wig_curls(ctx, x, y, s)
    setc(ctx, hexc('#F6F2E8')); ctx.save(); ctx.translate(x, y - 525*s)  # jabot
    ctx.move_to(-30*s, 0); ctx.line_to(30*s, 0); ctx.line_to(18*s, 80*s); ctx.line_to(-18*s, 80*s); ctx.close_path(); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#2F6BA8')); ctx.save(); ctx.translate(x, y - 450*s); ctx.rotate(-0.6)  # sash
    ctx.rectangle(-170*s, -18*s, 340*s, 36*s); ctx.fill(); ctx.restore()
    if mask: masque(ctx, x, y, s, hexc('#1E1E26'))
    crown(ctx, x, y, s)

def masque(ctx, x, y, s, col=hexc('#1E1E26')):  # eye mask over the eyes (eyes stay visible)
    hy = y - 680*s + 8*s
    setc(ctx, col)
    ctx.new_path(); ctx.move_to(x - 112*s, hy - 10*s); ctx.curve_to(x - 100*s, hy - 60*s, x + 100*s, hy - 60*s, x + 112*s, hy - 10*s)
    ctx.curve_to(x + 100*s, hy + 52*s, x + 20*s, hy + 50*s, x, hy + 26*s); ctx.curve_to(x - 20*s, hy + 50*s, x - 100*s, hy + 52*s, x - 112*s, hy - 10*s); ctx.close_path(); ctx.fill()
    for ex in (-46, 46):
        setc(ctx, hexc('#FAF6EE')); ellipse(ctx, x + ex*s, hy, 26*s, 28*s); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, x + ex*s, hy, 8*s); ctx.fill()

def cup(ctx, x, y, s, col=hexc('#F6F2E8'), liquid=hexc('#4A2A18'), t=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); ellipse(ctx, 0, 6, 95, 16); ctx.fill()
    setc(ctx, col); ellipse(ctx, 0, 0, 90, 16); ctx.fill()
    ctx.move_to(-60, -90); ctx.curve_to(-60, -10, 60, -10, 60, -90); ctx.close_path(); ctx.fill()
    ctx.set_line_width(14); ctx.new_path(); ctx.arc(66, -60, 22, -math.pi/2, math.pi/2); ctx.stroke()
    setc(ctx, liquid); ellipse(ctx, 0, -88, 56, 12); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-58, -76, 116, 8); ctx.fill()
    ctx.restore()
    if t is not None: steam(ctx, x, y - 110*s, t, s*.6)

def coffeepot(ctx, x, y, s, col=hexc('#C9A05A')):  # tall brass pot with spout
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); ellipse(ctx, 0, 4, 90, 14); ctx.fill()
    setc(ctx, col); ctx.move_to(-70, 0); ctx.curve_to(-80, -120, -45, -200, -40, -260); ctx.line_to(40, -260); ctx.curve_to(45, -200, 80, -120, 70, 0); ctx.close_path(); ctx.fill()
    ctx.move_to(55, -120); ctx.curve_to(110, -140, 120, -210, 140, -250); ctx.line_to(152, -240); ctx.curve_to(135, -190, 120, -110, 62, -80); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.set_line_width(16); ctx.move_to(-62, -60); ctx.curve_to(-140, -80, -130, -210, -44, -220); ctx.stroke()
    setc(ctx, hexc('#A87E3E')); ellipse(ctx, 0, -262, 46, 12); ctx.fill(); circle(ctx, 0, -284, 14); ctx.fill()
    setc(ctx, (1, 1, 1, .25)); ctx.rectangle(-40, -220, 14, 190); ctx.fill()
    ctx.restore()

def teapot(ctx, x, y, s, col=hexc('#F1ECE0'), pat=hexc('#2F6BA8')):  # round porcelain teapot
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); ellipse(ctx, 0, 4, 100, 14); ctx.fill()
    setc(ctx, col); ellipse(ctx, 0, -95, 105, 92); ctx.fill()
    ctx.move_to(80, -100); ctx.curve_to(130, -110, 140, -170, 170, -185); ctx.line_to(178, -172); ctx.curve_to(160, -150, 150, -80, 90, -60); ctx.close_path(); ctx.fill()
    ctx.set_line_width(16); ctx.new_path(); ctx.arc(-110, -100, 42, math.pi/2, 1.5*math.pi); ctx.stroke()
    ellipse(ctx, 0, -184, 56, 14); ctx.fill(); circle(ctx, 0, -200, 14); ctx.fill()
    setc(ctx, pat)
    for k in (-1, 0, 1): circle(ctx, k*50, -95, 14); ctx.fill()
    ctx.rectangle(-100, -60, 200, 8); ctx.fill()
    ctx.restore()

def table(ctx, x, y, w, s=1.0, col=hexc('#7A4A2A')):
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(x - w/2, y, w, 26*s); ctx.fill()
    setc(ctx, col); ctx.rectangle(x - w/2, y + 26*s, w, 20*s); ctx.fill()
    for d in (-1, 1): ctx.rectangle(x + d*(w/2 - 40*s) - 14*s, y + 46*s, 28*s, 260*s); ctx.fill()

def throne_room(ctx, t):
    setc(ctx, hexc('#7E4A5A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#6E3E4E'))
    for i in range(-6, 16): ctx.rectangle(i*150, -400, 60, 1800); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-800, 230, 2700, 18); ctx.fill()
    for wx in (90, 870):  # tall windows
        setc(ctx, hexc('#F2D27A')); rrect(ctx, wx - 80, 330, 160, 420, 80); ctx.fill()
        setc(ctx, hexc('#C9A86A')); ctx.rectangle(wx - 6, 330, 12, 420); ctx.fill(); ctx.rectangle(wx - 80, 520, 160, 12); ctx.fill()
    setc(ctx, hexc('#B23A3A')); ctx.move_to(370, 250); ctx.line_to(710, 250); ctx.line_to(760, 1300); ctx.line_to(320, 1300); ctx.close_path(); ctx.fill()  # carpet banner behind throne
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1200); ctx.fill()
    setc(ctx, hexc('#B23A3A')); ctx.move_to(380, 1300); ctx.line_to(700, 1300); ctx.line_to(900, 2400); ctx.line_to(180, 2400); ctx.close_path(); ctx.fill()

def throne(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, GOLD); rrect(ctx, -190, -900, 380, 900, 40); ctx.fill()
    setc(ctx, hexc('#2F4A8E')); rrect(ctx, -150, -860, 300, 520, 30); ctx.fill()
    setc(ctx, GOLD); circle(ctx, -190, -900, 36); ctx.fill(); circle(ctx, 190, -900, 36); ctx.fill()
    crown_ic = ctx.get_matrix()
    ctx.restore()

def bars(ctx, x0, x1, y0, y1, n=7):
    setc(ctx, hexc('#2A2A30'))
    for k in range(n + 1):
        bx = x0 + (x1 - x0)*k/n; ctx.rectangle(bx - 10, y0, 20, y1 - y0); ctx.fill()
    ctx.rectangle(x0 - 10, y0, x1 - x0 + 20, 22); ctx.fill(); ctx.rectangle(x0 - 10, (y0 + y1)/2, x1 - x0 + 20, 18); ctx.fill()

def dungeon(ctx):
    setc(ctx, hexc('#6E6A66')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E5A56'))
    for r in range(14):
        for i in range(-6, 14): rrect(ctx, i*170 + (r % 2)*85, r*100 - 80, 150, 82, 10); ctx.fill()
    setc(ctx, hexc('#2A2A30')); rrect(ctx, 430, 640, 220, 160, 10); ctx.fill()
    setc(ctx, hexc('#9CC3D6')); rrect(ctx, 445, 655, 190, 130, 6); ctx.fill()
    setc(ctx, hexc('#2A2A30'))
    for k in range(4): ctx.rectangle(470 + k*45, 655, 10, 130); ctx.fill()
    setc(ctx, hexc('#7A6E5E')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#6E6252'))
    for k in range(30): ellipse(ctx, (k*331) % 1600 - 200, 1340 + (k*137) % 600, 50, 9); ctx.fill()

def scroll(ctx, x, y, s, rot, lines, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -230, -300, 470, 620, 14); ctx.fill()
    setc(ctx, hexc('#F3E6C4')); ctx.rectangle(-240, -310, 480, 620); ctx.fill()
    setc(ctx, hexc('#D9C49A')); ellipse(ctx, 0, -310, 260, 30); ctx.fill(); ellipse(ctx, 0, 310, 260, 30); ctx.fill()
    for i, (txt, c, sz) in enumerate(lines): ctext(ctx, 0, -170 + i*110, txt, sz, c)
    setc(ctx, hexc('#8C7E66'))
    for k in range(3): ctx.rectangle(-180, 120 + k*44, (360, 300, 330)[k], 12); ctx.fill()
    setc(ctx, RED); circle(ctx, 130, 255, 40); ctx.fill()
    ctx.restore()

def gravestone(ctx, x, y, s, label, hat=None, icon=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .2)); ellipse(ctx, 0, 0, 190, 26); ctx.fill()
    setc(ctx, hexc('#9A968E')); ctx.new_path(); ctx.move_to(-150, 0); ctx.line_to(-150, -330); ctx.arc(0, -330, 150, math.pi, 2*math.pi); ctx.line_to(150, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#86827A')); ctx.rectangle(-150, -40, 300, 40); ctx.fill()
    ctext(ctx, 0, -300, label, 52, hexc('#3A3A40'))
    setc(ctx, hexc('#6E6A62')); ctx.rectangle(-90, -250, 180, 12); ctx.fill(); ctx.rectangle(-70, -220, 140, 12); ctx.fill()
    ctx.restore()
    if hat == 'doctor':
        setc(ctx, hexc('#1A1A1F')); rrect(ctx, x - 100*s, y - 590*s, 200*s, 110*s, 30*s); ctx.fill()
        setc(ctx, hexc('#3B3B44')); rrect(ctx, x - 112*s, y - 500*s, 224*s, 30*s, 14*s); ctx.fill()
    if icon == 'tea': teapot(ctx, x + 40*s, y - 100*s, .45*s)
    if icon == 'crown': crown(ctx, x, y + 60*s, s*.8, -.15)

def grass(ctx, y0):
    setc(ctx, hexc('#7E9A5A')); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#6E8A4E'))
    for k in range(40): ellipse(ctx, (k*277) % 1700 - 300, y0 + 30 + (k*151) % 700, 46, 10); ctx.fill()

def ballroom(ctx, t):
    setc(ctx, hexc('#3E2E4E')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#4A3A5E'))
    for i in range(-6, 16): rrect(ctx, i*180 + 30, 300, 120, 700, 60); ctx.fill()
    for cx in (270, 810):  # chandeliers
        g = cairo.RadialGradient(cx, 220, 5, cx, 220, 300); g.add_color_stop_rgba(0, 1, .85, .45, .5); g.add_color_stop_rgba(1, 1, .85, .45, 0)
        ctx.set_source(g); circle(ctx, cx, 220, 300); ctx.fill()
        setc(ctx, GOLD); ctx.rectangle(cx - 4, -100, 8, 280); ctx.fill(); ellipse(ctx, cx, 200, 140, 26); ctx.fill()
        for k in range(-3, 4):
            setc(ctx, hexc('#F1ECE0')); ctx.rectangle(cx + k*40 - 6, 150, 12, 40); ctx.fill()
            setc(ctx, hexc('#FFD66A')); ellipse(ctx, cx + k*40, 140 + math.sin(t*12 + k)*2, 7, 13); ctx.fill()
    setc(ctx, hexc('#C9A86A')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#B8966A'))
    for r in range(10):
        for i in range(-8, 22):
            if (i + r) % 2 == 0: ctx.rectangle(i*110, 1300 + r*110, 110, 110); ctx.fill()

def confetti(ctx, t, n=40):
    cols = (YELLOW, RED, GREEN, WHITE, hexc('#2F6BA8'))
    for k in range(n):
        x = (k*197.3) % 1080; y = ((k*313.7) + t*160) % 1500 - 100
        setc(ctx, cols[k % 5]); ctx.save(); ctx.translate(x, y); ctx.rotate(t*2 + k); ctx.rectangle(-9, -5, 18, 10); ctx.fill(); ctx.restore()

def smoke_puff(ctx, x, y, k):
    if k <= 0: return
    for i, (dx, dy, r) in enumerate(((0, 0, 50), (40, -30, 40), (-35, -25, 36), (70, 10, 30))):
        setc(ctx, (0.92, 0.92, 0.92, max(0, 0.9 - k*0.5))); circle(ctx, x + dx*(1 + k), y + dy*(1 + k), r*(0.6 + k)); ctx.fill()

def pistol(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#3A3A40')); ctx.rectangle(0, -14, 150, 28); ctx.fill()
    setc(ctx, hexc('#6E4428')); ctx.move_to(-10, -18); ctx.line_to(30, -18); ctx.line_to(10, 80); ctx.line_to(-40, 80); ctx.close_path(); ctx.fill()
    ctx.restore()

def swe_flag(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-8, 0, 16, 420); ctx.fill()
    w = math.sin(t*4)*8
    setc(ctx, hexc('#2F6BA8')); ctx.move_to(8, 0); ctx.curve_to(80, -w, 160, w, 230, 0); ctx.line_to(230, 150); ctx.curve_to(160, 150 + w, 80, 150 - w, 8, 150); ctx.close_path(); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(70, 0, 30, 150); ctx.fill(); ctx.rectangle(8, 60, 222, 30); ctx.fill()
    ctx.restore()

def swe_town(ctx, t):
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0')); clouds(ctx, t)
    setc(ctx, hexc('#4E6E8E')); ctx.rectangle(-800, 1150, 2700, 160); ctx.fill()  # water
    setc(ctx, (1, 1, 1, .4))
    for k in range(8): ctx.rectangle((k*157 + t*40) % 1300 - 100, 1190 + (k % 3)*36, 90, 8); ctx.fill()
    cols = [hexc('#D9A27A'), hexc('#E8C46A'), hexc('#C74B3A'), hexc('#E9D9B0'), hexc('#B8C9A6'), hexc('#E3B6A8')]
    for i, hx in enumerate((-60, 140, 330, 520, 720, 900)):  # tall narrow gabled houses of Gamla stan
        h = 520 + (i*97) % 180; w = 190
        setc(ctx, cols[i]); ctx.rectangle(hx, 1150 - h, w, h); ctx.fill()
        ctx.move_to(hx, 1150 - h); ctx.line_to(hx + w/2, 1150 - h - 130); ctx.line_to(hx + w, 1150 - h); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#4A3A30'))
        for r in range(int((h - 80)//120)):
            for c in range(2): rrect(ctx, hx + 35 + c*80, 1150 - h + 40 + r*120, 40, 70, 6); ctx.fill()
    setc(ctx, hexc('#3E5A4A')); ctx.move_to(600, 610); ctx.line_to(640, 300); ctx.line_to(680, 610); ctx.close_path(); ctx.fill()  # green church spire
    setc(ctx, GOLD); ctx.rectangle(636, 260, 8, 50); ctx.fill()
    cobbles(ctx, 1310)

def cafe(ctx, t):
    setc(ctx, hexc('#E9D9B0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#DCCB9E'))
    for i in range(-6, 16): ctx.rectangle(i*140, -400, 60, 1700); ctx.fill()
    setc(ctx, hexc('#4F7A5A')); ctx.rectangle(-800, 200, 2700, 120); ctx.fill()
    ctext(ctx, 540, 290, 'FIKA', 90, hexc('#F4E6C0'))
    for wx in (160, 920):
        setc(ctx, hexc('#9CC3D6')); rrect(ctx, wx - 110, 420, 220, 330, 16); ctx.fill()
        setc(ctx, hexc('#F1ECE0')); ctx.rectangle(wx - 6, 420, 12, 330); ctx.fill(); ctx.rectangle(wx - 110, 580, 220, 12); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()

def bun(ctx, x, y, s):  # cinnamon bun
    setc(ctx, hexc('#C98A4A')); ellipse(ctx, x, y, 50*s, 30*s); ctx.fill()
    setc(ctx, hexc('#8E5A2E')); ctx.set_line_width(7*s); ctx.new_path(); ctx.arc(x, y - 3*s, 26*s, 0, 4.5); ctx.stroke()
    setc(ctx, (1, 1, 1, .9))
    for k in range(5): circle(ctx, x - 30*s + k*15*s, y - 18*s + (k % 2)*6*s, 4*s); ctx.fill()

def xmark(ctx, x, y, r, k, col=RED):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, col); ctx.set_line_width(r*0.28); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-r, -r); ctx.line_to(r, r); ctx.move_to(r, -r); ctx.line_to(-r, r); ctx.stroke(); ctx.restore()

def skull(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#F6F2E8')); circle(ctx, 0, 0, 70); ctx.fill(); rrect(ctx, -42, 40, 84, 50, 12); ctx.fill()
    setc(ctx, INK); circle(ctx, -26, 0, 20); ctx.fill(); circle(ctx, 26, 0, 20); ctx.fill()
    ctx.move_to(0, 22); ctx.line_to(-10, 42); ctx.line_to(10, 42); ctx.close_path(); ctx.fill()
    for k in (-20, 0, 20): ctx.rectangle(k - 3, 64, 6, 22); ctx.fill()
    ctx.restore()
