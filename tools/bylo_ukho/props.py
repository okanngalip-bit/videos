exec(open('helpers.py').read())
# ---------- «Война за ухо Дженкинса»: персонажи и реквизит ----------
BLACK = hexc('#1E1E24')
SEA = hexc('#3F7FA6'); SEA2 = hexc('#356E92')
EARC = hexc('#E8A487'); EARD = hexc('#C97E66')

JENK = dict(top=hexc('#2F4A7A'), pants=hexc('#E9DFC8'), shoes=hexc('#1E1B1A'), buttons=GOLD, collar=hexc('#F1ECE0'), belt=hexc('#3A2A1F'),
            hair=hexc('#6A3E22'), brow=hexc('#4A2A16'))
FAND = dict(top=hexc('#2A2F45'), pants=hexc('#8E2F36'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#B23A2E'), belt=GOLD,
            hair=hexc('#1E1B1A'), skin=SKIN2)
SPAN1 = dict(top=hexc('#E9E4D6'), pants=hexc('#E9E4D6'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#B23A2E'), belt=hexc('#B23A2E'), skin=SKIN2)
SPAN2 = dict(SPAN1, skin=SKIN, hair=hexc('#3A2A1F'))
SAILOR = dict(top=hexc('#E9DFC8'), sleeve=hexc('#E9DFC8'), pants=hexc('#5B6B8A'), shoes=hexc('#2A1E16'), belt=hexc('#8E3B36'), hair=hexc('#7A4A2A'))
SAILOR2 = dict(SAILOR, top=hexc('#B8433A'), skin=SKIN2, hair=hexc('#1E1B1A'))
MP1 = dict(top=hexc('#2F5A3E'), pants=hexc('#2A2A30'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#F1ECE0'))
MP2 = dict(top=hexc('#7A2E36'), pants=hexc('#2A2A30'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#F1ECE0'), skin=SKIN2)
MP3 = dict(top=hexc('#4A4E7A'), pants=hexc('#2A2A30'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#F1ECE0'))
MP4 = dict(top=hexc('#8A6A3A'), pants=hexc('#2A2A30'), shoes=hexc('#151515'), buttons=GOLD, collar=hexc('#F1ECE0'))
MPS = [MP1, MP2, MP3, MP4]
KING = dict(kind='robe', top=hexc('#A8323A'), shoes=hexc('#151515'), trim=hexc('#F4F1EA'), collar=hexc('#F4F1EA'), skin=SKIN)
NARR = dict(top=hexc('#C98A3A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'))

def head_xy(x, y, s): return x, y - 680*s

def tricorne(ctx, x, y, s, col=hexc('#1E1E24'), trim=GOLD, cockade=None, flip=1):
    hx, hy = head_xy(x, y, s)
    ctx.save(); ctx.translate(hx, hy - 92*s); ctx.scale(s*flip, s)
    setc(ctx, col)
    ctx.new_path(); ctx.arc(0, 0, 118, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ctx.move_to(-205, -40); ctx.curve_to(-150, 30, 150, 30, 205, -40); ctx.curve_to(170, 0, 120, 5, 100, -60)
    ctx.curve_to(40, -10, -40, -10, -100, -60); ctx.curve_to(-120, 5, -170, 0, -205, -40); ctx.close_path(); ctx.fill()
    setc(ctx, trim); ctx.set_line_width(9)
    ctx.move_to(-200, -38); ctx.curve_to(-150, 26, 150, 26, 200, -38); ctx.stroke()
    if cockade:
        setc(ctx, cockade); circle(ctx, 70, -40, 26); ctx.fill()
    ctx.restore()

def wig(ctx, x, y, s, col=hexc('#EDEAE4'), shade=hexc('#D3CEC6'), long=False):
    hx, hy = head_xy(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col)
    ctx.new_path(); ctx.arc(0, -30, 136, math.pi*1.0, math.pi*2.0); ctx.close_path(); ctx.fill()
    for side in (-1, 1):
        n = 4 if long else 2
        for k in range(n):
            setc(ctx, col if k % 2 == 0 else shade)
            ellipse(ctx, side*128, -20 + k*48, 40, 30); ctx.fill()
    ctx.restore()

def crown(ctx, x, y, s):
    hx, hy = head_xy(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.move_to(-110, -95); ctx.line_to(-120, -200); ctx.line_to(-60, -150); ctx.line_to(0, -225); ctx.line_to(60, -150); ctx.line_to(120, -200); ctx.line_to(110, -95); ctx.close_path(); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, -130, 16); ctx.fill(); setc(ctx, hexc('#3E7AC8')); circle(ctx, -62, -120, 11); ctx.fill(); circle(ctx, 62, -120, 11); ctx.fill()
    ctx.restore()

def stache(ctx, x, y, s, col=hexc('#1E1B1A')):
    hx, hy = head_xy(x, y, s)
    setc(ctx, col)
    for d in (-1, 1):
        ctx.new_path(); ctx.move_to(hx, hy + 48*s); ctx.curve_to(hx + d*30*s, hy + 36*s, hx + d*62*s, hy + 46*s, hx + d*84*s, hy + 26*s)
        ctx.curve_to(hx + d*66*s, hy + 70*s, hx + d*26*s, hy + 68*s, hx, hy + 58*s); ctx.close_path(); ctx.fill()

def ear(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.18)); ellipse(ctx, 8, 10, 62, 92); ctx.fill()
    setc(ctx, EARC); ctx.new_path(); ctx.move_to(-10, 85); ctx.curve_to(-70, 60, -70, -90, 10, -90)
    ctx.curve_to(80, -90, 75, 0, 30, 30); ctx.curve_to(10, 45, 20, 80, -10, 85); ctx.close_path(); ctx.fill()
    setc(ctx, EARD); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path(); ctx.move_to(-20, 40); ctx.curve_to(-45, -10, -20, -60, 15, -60); ctx.curve_to(45, -60, 50, -20, 25, 0); ctx.stroke()
    ctx.restore()

def jar(ctx, x, y, s, t, with_ear=True, glow=0.0):
    """jar standing with bottom center at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0:
        setc(ctx, (1, .9, .4, .35*glow)); circle(ctx, 0, -150, 260); ctx.fill()
    setc(ctx, (0.75, 0.88, 0.9, 0.55)); rrect(ctx, -110, -300, 220, 300, 40); ctx.fill()
    setc(ctx, (0.85, 0.78, 0.35, 0.6)); rrect(ctx, -104, -210, 208, 204, 34); ctx.fill()
    if with_ear: ear(ctx, 0 + 6*math.sin(t*2), -110 + 6*math.sin(t*1.5), 0.85, 0.2 + 0.1*math.sin(t*1.3))
    setc(ctx, (1, 1, 1, 0.45)); rrect(ctx, -86, -270, 26, 220, 13); ctx.fill()
    setc(ctx, hexc('#6A4428')); rrect(ctx, -122, -335, 244, 50, 12); ctx.fill()
    setc(ctx, hexc('#8A5A36')); rrect(ctx, -100, -350, 200, 24, 10); ctx.fill()
    ctx.restore()

def union_1707(ctx, x, y, w, h):
    """flag of Great Britain 1707–1801: no St Patrick's saltire"""
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    setc(ctx, hexc('#1F3A7A')); ctx.rectangle(x, y, w, h); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    setc(ctx, hexc('#F4EFE4')); ctx.set_line_width(h*0.2)
    ctx.move_to(x, y); ctx.line_to(x + w, y + h); ctx.move_to(x + w, y); ctx.line_to(x, y + h); ctx.stroke()
    ctx.rectangle(x + w/2 - h/6, y, h/3, h); ctx.fill(); ctx.rectangle(x, y + h/3, w, h/3); ctx.fill()
    setc(ctx, RED); ctx.rectangle(x + w/2 - h/10, y, h/5, h); ctx.fill(); ctx.rectangle(x, y + h*0.4, w, h/5); ctx.fill()
    ctx.restore()

def spain_flag(ctx, x, y, w, h):
    """Cross of Burgundy (Spanish naval/military flag of the 18th century)"""
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    setc(ctx, hexc('#F4EFE4')); ctx.rectangle(x, y, w, h); ctx.fill()
    setc(ctx, hexc('#B8282E')); ctx.set_line_width(h*0.13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x + w*0.1, y + h*0.1); ctx.line_to(x + w*0.9, y + h*0.9); ctx.move_to(x + w*0.9, y + h*0.1); ctx.line_to(x + w*0.1, y + h*0.9); ctx.stroke()
    for (a, b) in ((0.1, 0.1), (0.9, 0.9), (0.9, 0.1), (0.1, 0.9)):
        for k in (0.25, 0.5, 0.75):
            px = x + w*(a + (0.5 - a)*k*2*0.8); py = y + h*(b + (0.5 - b)*k*2*0.8)
            circle(ctx, px, py, h*0.085); ctx.fill()
    ctx.restore()

def flag(ctx, kind, x, y, w, t, ph=0.0):
    h = w*0.6
    ctx.save(); ctx.translate(x, y); ctx.transform(cairo.Matrix(1, math.sin(t*3 + ph)*0.06, 0, 1, 0, 0))
    (union_1707 if kind == 'uk' else spain_flag)(ctx, 0, 0, w, h)
    ctx.restore()

def flag_pole(ctx, kind, x, y, w, t, pole=500, ph=0.0):
    setc(ctx, hexc('#5A3420')); ctx.rectangle(x - 8, y - 20, 14, pole); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x - 1, y - 26, 14); ctx.fill()
    flag(ctx, kind, x + 6, y, w, t, ph)

def sea(ctx, y0, t, col=SEA, dark=SEA2):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 2400); ctx.fill()
    setc(ctx, dark); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in range(16):
        yy = y0 + 40 + r*70
        for i in range(-6, 14):
            xx = i*170 + (r % 2)*85 + math.sin(t*1.5 + r)*20
            ctx.new_path(); ctx.arc(xx, yy, 30, math.pi*1.1, math.pi*1.9); ctx.stroke()

def palm(ctx, x, base, h, t, s=1.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#7A5A3A')); ctx.set_line_width(34); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.curve_to(20, -h*0.4, -10, -h*0.7, 30, -h); ctx.stroke()
    setc(ctx, hexc('#4F8A4F'))
    sw = math.sin(t*1.5)*0.05
    for a in (-2.6, -2.0, -1.2, -0.5, 0.1, 0.7):
        ctx.save(); ctx.translate(30, -h); ctx.rotate(a + sw)
        ctx.move_to(0, 0); ctx.curve_to(80, -50, 170, -30, 230, 30); ctx.curve_to(160, 0, 80, -10, 0, 14); ctx.close_path(); ctx.fill()
        ctx.restore()
    ctx.restore()

def ship(ctx, x, base, s, t, kind='uk', masts=2, ph=0.0, flip=1, fire=-1.0, name=None):
    """sailing ship, waterline at (x, base); kind uk = brown hull + British flag, es = dark hull, yellow band, Cross of Burgundy"""
    bob = math.sin(t*2 + ph)*10; roll = math.sin(t*1.6 + ph)*0.02
    ctx.save(); ctx.translate(x, base + bob); ctx.rotate(roll); ctx.scale(s*flip, s)
    mx_list = ((-130, 520), (130, 600)) if masts == 2 else ((-170, 560), (0, 640), (170, 520))
    for mx, mh in mx_list:
        setc(ctx, hexc('#4A2E20')); ctx.rectangle(mx - 9, -mh - 160, 18, mh + 20); ctx.fill()
        setc(ctx, hexc('#F1E9D4'))
        for k in range(3):
            yy = -mh - 120 + k*170; ww = 170 + k*30
            ctx.move_to(mx - ww/2, yy); ctx.curve_to(mx - ww/2 - 10, yy + 70, mx - ww/2 - 10, yy + 110, mx - ww/2 + 6, yy + 140)
            ctx.line_to(mx + ww/2 - 6, yy + 140); ctx.curve_to(mx + ww/2 + 10, yy + 110, mx + ww/2 + 10, yy + 70, mx + ww/2, yy); ctx.close_path(); ctx.fill()
    # stern flag
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(-330, -330, 10, 180); ctx.fill()
    ctx.save(); ctx.translate(-325, -330); ctx.scale(-1, 1)
    (union_1707 if kind == 'uk' else spain_flag)(ctx, 0, 0, 110, 66)
    ctx.restore()
    hull = hexc('#6A4428') if kind == 'uk' else hexc('#2A2226')
    band = hexc('#E9DFC8') if kind == 'uk' else hexc('#D9A93A')
    setc(ctx, hull); ctx.move_to(-350, -170); ctx.line_to(350, -170); ctx.line_to(290, 0); ctx.line_to(-290, 0); ctx.close_path(); ctx.fill()
    setc(ctx, band); ctx.rectangle(-330, -130, 650, 34); ctx.fill()
    setc(ctx, hexc('#141414'))
    for i in range(8): ctx.rectangle(-280 + i*72, -126, 30, 26); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(-355, -190, 710, 24); ctx.fill()
    ctx.move_to(350, -175); ctx.line_to(470, -240); ctx.line_to(470, -228); ctx.line_to(350, -160); ctx.close_path(); ctx.fill()  # bowsprit
    if name:
        ctx.save(); ctx.scale(flip, 1); ctext(ctx, 0, -40, name, 46, hexc('#F1E9D4')); ctx.restore()
    if fire >= 0:
        for i in range(4):
            boom_fx(ctx, 360 + 40*(i % 2), -113 + (i - 1.5)*10, clamp(fire - i*0.08), r=60)
    ctx.restore()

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

def bubble(ctx, x, y, txt, t_in, t, size=60, col=INK, tail=(-1, 1), bg=hexc('#FFFDF6'), rot=0.0):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    lines = txt.split('\n')
    font_face(ctx, size); w = max(ctx.text_extents(l).width for l in lines) + 90; h = size*1.25*len(lines) + size*0.7
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -w/2 + 8, -h/2 + 10, w, h, 50); ctx.fill()
    setc(ctx, bg); rrect(ctx, -w/2, -h/2, w, h, 50); ctx.fill()
    ctx.move_to(tail[0]*30, h/2 - 6); ctx.line_to(tail[0]*110, h/2 + 80*tail[1]); ctx.line_to(tail[0]*90, h/2 - 6); ctx.close_path(); ctx.fill()
    for i, ln in enumerate(lines):
        ctext(ctx, 0, (i - (len(lines) - 1)/2)*size*1.2 + size*0.36, ln, size, col)
    ctx.restore()

def barrel(ctx, x, y, s, open_=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#8A5A36')); ctx.move_to(-80, 0); ctx.curve_to(-105, -80, -105, -160, -80, -240); ctx.line_to(80, -240); ctx.curve_to(105, -160, 105, -80, 80, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A4A52')); ctx.rectangle(-96, -60, 192, 18); ctx.fill(); ctx.rectangle(-96, -190, 192, 18); ctx.fill()
    setc(ctx, hexc('#6A4428')); ellipse(ctx, 0, -240, 80, 20); ctx.fill()
    if open_:
        setc(ctx, hexc('#3A2A1F')); ellipse(ctx, 0, -240, 66, 14); ctx.fill()
    ctx.restore()

def crate(ctx, x, y, s, lid=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#B08A56')); ctx.rectangle(-120, -180, 240, 180); ctx.fill()
    setc(ctx, hexc('#8A6A3E'))
    for k in range(3): ctx.rectangle(-120, -170 + k*60, 240, 10); ctx.fill()
    ctx.rectangle(-120, -180, 16, 180); ctx.fill(); ctx.rectangle(104, -180, 16, 180); ctx.fill()
    ctx.save(); ctx.translate(-120, -180); ctx.rotate(-lid); setc(ctx, hexc('#9C784A')); ctx.rectangle(0, -24, 240, 24); ctx.fill(); ctx.restore()
    ctx.restore()

def cutlass(ctx, x, y, s, ang):
    """sword with grip at (x,y), blade direction ang (radians, 0 = up)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    setc(ctx, hexc('#D9DDE2')); ctx.move_to(-10, -20); ctx.curve_to(-14, -150, 10, -260, 40, -320); ctx.curve_to(30, -250, 14, -150, 12, -20); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, -40, -28, 80, 16, 6); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); rrect(ctx, -10, -14, 20, 60, 8); ctx.fill()
    ctx.restore()

def deck(ctx, t, y0=1250, sky_top=hexc('#7CC0D8'), sky_bot=hexc('#F4E3B8')):
    sky(ctx, sky_top, sky_bot)
    sea(ctx, 950, t)
    setc(ctx, hexc('#6A4428')); ctx.rectangle(-800, y0 - 140, 2700, 50); ctx.fill()
    setc(ctx, hexc('#5A3A22'))
    for i in range(-8, 24): ctx.rectangle(i*90, y0 - 100, 18, 100); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(14): ctx.rectangle(-800, y0 + 30 + i*80, 2700, 6); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(860, -400, 28, y0 + 400); ctx.fill()  # mast
    setc(ctx, hexc('#F1E9D4')); ctx.move_to(700, -300); ctx.line_to(1100, -300); ctx.line_to(1120, 300); ctx.line_to(690, 300); ctx.close_path(); ctx.fill()

def commons(ctx, t):
    """House of Commons: wood panels, green benches, Speaker's chair"""
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3F28'))
    for i in range(-6, 16): ctx.rectangle(i*150, -400, 20, 1800); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for wx in (90, 830):
        rrect(ctx, wx, 120, 160, 420, 80); ctx.fill()
        setc(ctx, hexc('#5E3F28')); ctx.rectangle(wx + 74, 120, 12, 420); ctx.fill(); ctx.rectangle(wx, 320, 160, 12); ctx.fill(); setc(ctx, hexc('#F2D27A'))
    # Speaker's chair with canopy
    setc(ctx, hexc('#4A2E1E')); ctx.rectangle(420, 260, 240, 600); ctx.fill()
    ctx.move_to(390, 270); ctx.line_to(540, 150); ctx.line_to(690, 270); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2F5A3E')); rrect(ctx, 450, 420, 180, 300, 20); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 540, 330, 40); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1200, 2700, 1400); ctx.fill()

def bench(ctx, y, x0=-300, x1=1400, col=hexc('#2F6B48'), dark=hexc('#245A3B')):
    setc(ctx, col); rrect(ctx, x0, y, x1 - x0, 130, 20); ctx.fill()
    setc(ctx, dark); ctx.rectangle(x0, y + 100, x1 - x0, 30); ctx.fill()
    setc(ctx, hexc('#5A3A22')); ctx.rectangle(x0, y + 130, x1 - x0, 300); ctx.fill()

def mp(ctx, x, y, s, o, pose, wigk=True):
    person(ctx, x, y, s, o, pose)
    if wigk: wig(ctx, x, y, s)

def calendar(ctx, x, y, s, txt, flip=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -250, -290, 520, 600, 30); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -260, -300, 520, 600, 30); ctx.fill()
    setc(ctx, RED); rrect(ctx, -260, -300, 520, 150, 30); ctx.fill(); ctx.rectangle(-260, -200, 520, 50); ctx.fill()
    setc(ctx, hexc('#3A3A44'))
    for dx in (-140, 140): rrect(ctx, dx - 14, -340, 28, 90, 12); ctx.fill()
    ctext(ctx, 0, 120, txt, 150, INK)
    if flip > 0:
        ctx.save(); ctx.translate(0, -150); ctx.scale(1, -math.cos(flip*math.pi) if flip < 0.5 else 0.001)
        ctx.restore()
    ctx.restore()

def door(ctx, x, y, w, h, k):
    """double door frame at (x, y top-left); k = how open 0..1; dark inside"""
    setc(ctx, hexc('#3A2416')); rrect(ctx, x - 30, y - 30, w + 60, h + 30, 20); ctx.fill()
    setc(ctx, hexc('#1A1410')); ctx.rectangle(x, y, w, h); ctx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, 1, .9, .6, .0); g.add_color_stop_rgba(1, 1, .9, .6, .35*k)
    ctx.set_source(g); ctx.rectangle(x, y, w, h); ctx.fill()
    for side in (0, 1):
        ww = w/2*(1 - 0.85*k)
        xx = x if side == 0 else x + w - ww
        setc(ctx, hexc('#6A4428')); ctx.rectangle(xx, y, ww, h); ctx.fill()
        setc(ctx, hexc('#5A3A22')); ctx.rectangle(xx + ww*0.15, y + 40, ww*0.7, h*0.4); ctx.fill(); ctx.rectangle(xx + ww*0.15, y + h*0.5, ww*0.7, h*0.4); ctx.fill()

def map_bg(ctx, t):
    sky(ctx, hexc('#E9DCC0'), hexc('#DCC9A2'))
    setc(ctx, hexc('#7FA6B8')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#C9B27A'))
    # Britain-ish blob (top right) and Caribbean islands (left)
    ctx.new_path(); ctx.move_to(780, 260); ctx.curve_to(860, 200, 900, 330, 860, 420); ctx.curve_to(900, 520, 860, 620, 760, 600); ctx.curve_to(720, 520, 770, 420, 740, 360); ctx.close_path(); ctx.fill()
    ctx.new_path(); ctx.move_to(820, 700); ctx.curve_to(960, 680, 1000, 800, 940, 880); ctx.curve_to(860, 900, 800, 820, 820, 700); ctx.close_path(); ctx.fill()  # Iberia
    ellipse(ctx, 200, 820, 170, 40); ctx.fill(); ellipse(ctx, 360, 900, 70, 26); ctx.fill(); ellipse(ctx, 90, 960, 50, 20); ctx.fill()
