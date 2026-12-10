# ---------- «Самая короткая война» (Занзибар, 27 августа 1896) : characters, props, scenes ----------
DARK = hexc('#8A5A3C'); DARK2 = hexc('#6E4630')
KHALID = dict(kind='robe', top=hexc('#F1ECE0'), shoes=hexc('#5A3420'), trim=GOLD, skin=DARK, hair=hexc('#1E1B1A'),
              beardc=hexc('#1E1B1A'), brow=hexc('#1E1B1A'))
OLDSULTAN = dict(kind='robe', top=hexc('#E9E2CF'), shoes=hexc('#5A3420'), trim=hexc('#8E3B36'), skin=DARK, hair=hexc('#D8D2C8'),
                 beardc=hexc('#D8D2C8'), brow=hexc('#B8B2A8'))
GUARD1 = dict(top=hexc('#B2563E'), pants=hexc('#E9E2CF'), shoes=hexc('#3A2A1F'), belt=hexc('#2A1E16'), skin=DARK)
GUARD2 = dict(top=hexc('#4F7A4F'), pants=hexc('#E9E2CF'), shoes=hexc('#3A2A1F'), belt=hexc('#8E3B36'), skin=DARK2)
SERVANT = dict(kind='robe', top=hexc('#C79A3E'), shoes=hexc('#3A2A1F'), trim=hexc('#8E3B36'), skin=DARK2)
ADMIRAL = dict(top=hexc('#1F2A44'), sleeve=hexc('#1F2A44'), pants=hexc('#1F2A44'), shoes=hexc('#111111'), buttons=GOLD, belt=GOLD,
               hair=hexc('#8A8078'), beardc=hexc('#9A9088'), brow=hexc('#6A6058'))
SAILOR = dict(top=hexc('#F4F1EA'), pants=hexc('#F4F1EA'), shoes=hexc('#1A1A1A'), collar=hexc('#2F4A7A'), belt=None)
SAILOR2 = dict(SAILOR, skin=hexc('#E3A884'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
KID = dict(top=hexc('#4F7A4F'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), hair=hexc('#5A3420'))
WALL = hexc('#F2EAD8'); WALL2 = hexc('#DCCFB4'); SEA = hexc('#3E9AA6'); SEA2 = hexc('#2E7E8C'); FLAGRED = hexc('#C8322B')

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def head_c(x, y, s): return x, y - 680*s

def turban(ctx, x, y, s, col=hexc('#F4F1EA'), band=None):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ellipse(ctx, 0, -95, 150, 78); ctx.fill()
    rrect(ctx, -140, -110, 280, 70, 34); ctx.fill()
    setc(ctx, band or hexc('#D8D0BE'))
    ctx.set_line_width(12); ctx.move_to(-130, -70); ctx.curve_to(-40, -120, 40, -130, 135, -95); ctx.stroke()
    ctx.move_to(-120, -125); ctx.curve_to(-30, -165, 50, -165, 120, -140); ctx.stroke()
    setc(ctx, GOLD); circle(ctx, 0, -100, 14); ctx.fill()
    ctx.restore()

def navy_cap(ctx, x, y, s, col=hexc('#1F2A44'), white=False, flip=1):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s*flip, s)
    setc(ctx, hexc('#F4F1EA') if white else col); ellipse(ctx, 0, -112, 150, 44); ctx.fill()
    setc(ctx, col); rrect(ctx, -122, -112, 244, 48, 14); ctx.fill()
    if not white:
        setc(ctx, hexc('#111111')); ellipse(ctx, 40, -66, 90, 16); ctx.fill()
        setc(ctx, GOLD); circle(ctx, 0, -90, 16); ctx.fill()
    else:
        setc(ctx, hexc('#111111')); ctx.rectangle(-122, -82, 244, 14); ctx.fill()
    ctx.restore()

def bandage(ctx, x, y, s):
    hx, hy = head_c(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, hexc('#FFFFFF')); ctx.set_line_width(34)
    ctx.move_to(-128, -60); ctx.curve_to(-40, -90, 40, -90, 128, -60); ctx.stroke()
    setc(ctx, hexc('#D9483B')); circle(ctx, 60, -78, 12); ctx.fill()
    ctx.restore()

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

def red_flag(ctx, px, py, pole, t, drop=0.0, w=150, h=95):
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(px - 6, py - pole, 12, pole); ctx.fill()
    fy = py - pole + 10 + drop*(pole - h - 20)
    setc(ctx, FLAGRED); ctx.move_to(px + 6, fy)
    for i in range(9):
        xx = px + 6 + w*i/8; ctx.line_to(xx, fy + math.sin(t*6 + i*0.8)*8*(i/8))
    for i in range(8, -1, -1):
        xx = px + 6 + w*i/8; ctx.line_to(xx, fy + h + math.sin(t*6 + i*0.8)*8*(i/8))
    ctx.close_path(); ctx.fill()

def ensign(ctx, px, py, t, w=110, h=70):
    """Royal Navy white ensign: white, red St George cross, small union canton"""
    ctx.save(); ctx.translate(px, py)
    setc(ctx, hexc('#FAFAF7')); ctx.rectangle(0, 0, w, h); ctx.fill()
    setc(ctx, FLAGRED); ctx.rectangle(w*0.42, 0, w*0.14, h); ctx.fill(); ctx.rectangle(0, h*0.42, w, h*0.16); ctx.fill()
    setc(ctx, hexc('#1F3A7A')); ctx.rectangle(0, 0, w*0.42, h*0.42); ctx.fill()
    setc(ctx, hexc('#FAFAF7')); ctx.rectangle(w*0.17, 0, w*0.08, h*0.42); ctx.fill(); ctx.rectangle(0, h*0.16, w*0.42, h*0.1); ctx.fill()
    setc(ctx, FLAGRED); ctx.rectangle(w*0.19, 0, w*0.04, h*0.42); ctx.fill(); ctx.rectangle(0, h*0.185, w*0.42, h*0.05); ctx.fill()
    ctx.restore()

def palace(ctx, x, base, s, t, flag=True, drop=0.0, damage=0.0):
    """white sultan's palace: arcaded block + clock tower + red flag"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, WALL); ctx.rectangle(-300, -520, 600, 520); ctx.fill()
    setc(ctx, WALL2); ctx.rectangle(-300, -360, 600, 18); ctx.fill(); ctx.rectangle(-300, -190, 600, 18); ctx.fill()
    setc(ctx, hexc('#4A6E7A'))
    for row, (y0, hh) in enumerate(((-490, 110), (-330, 120), (-160, 140))):
        for i in range(6):
            cx = -250 + i*100
            ctx.new_path(); ctx.move_to(cx - 30, y0 + hh); ctx.line_to(cx - 30, y0 + 30); ctx.arc(cx, y0 + 30, 30, math.pi, 2*math.pi)
            ctx.line_to(cx + 30, y0 + hh); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-320, -540, 640, 26); ctx.fill()   # roof cornice
    setc(ctx, WALL); ctx.rectangle(-70, -760, 140, 230); ctx.fill()              # tower
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-84, -780, 168, 26); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); circle(ctx, 0, -670, 46); ctx.fill()
    setc(ctx, INK); ctx.set_line_width(7); ctx.move_to(0, -670); ctx.line_to(0, -705); ctx.stroke(); ctx.move_to(0, -670); ctx.line_to(-28, -670); ctx.stroke()
    if damage > 0:
        setc(ctx, (0.25, 0.22, 0.2, 0.8*damage))
        for (dx, dy, r) in ((-180, -420, 60), (120, -250, 75), (-40, -120, 55), (230, -460, 45)):
            circle(ctx, dx, dy, r); ctx.fill()
        setc(ctx, (0.55, 0.5, 0.45, 0.9*damage))
        ctx.move_to(170, -520); ctx.line_to(300, -520); ctx.line_to(300, -380); ctx.line_to(240, -440); ctx.close_path(); ctx.fill()
    ctx.restore()
    if flag:
        red_flag(ctx, x, base - 780*s, 220*s, t, drop, w=150*s, h=95*s)

def water(ctx, y0, t, col=SEA, col2=SEA2):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 1600); ctx.fill()
    setc(ctx, col2); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for r in range(8):
        yy = y0 + 40 + r*60
        for i in range(-4, 14):
            xx = i*150 + (r % 2)*75 + math.sin(t*1.5 + r)*20
            ctx.move_to(xx, yy); ctx.curve_to(xx + 20, yy - 12, xx + 40, yy - 12, xx + 60, yy); ctx.stroke()

def warship(ctx, x, y, s, t, fire=0.0, flip=-1):
    """steel gunboat facing left by default; y = waterline"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    bob = math.sin(t*1.8 + x)*4; ctx.translate(0, bob)
    setc(ctx, hexc('#3A3F48')); ctx.move_to(-260, -70); ctx.line_to(300, -70); ctx.line_to(250, 30); ctx.line_to(-230, 30); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-240, 10, 480, 20); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(-150, -140, 240, 70); ctx.fill()
    setc(ctx, hexc('#4A6E7A'))
    for i in range(5): circle(ctx, -120 + i*50, -105, 12); ctx.fill()
    setc(ctx, hexc('#C9A24A')); rrect(ctx, -60, -260, 50, 130, 8); ctx.fill(); rrect(ctx, 20, -250, 50, 120, 8); ctx.fill()
    setc(ctx, hexc('#2A2A2A')); ctx.rectangle(-60, -260, 50, 18); ctx.fill(); ctx.rectangle(20, -250, 50, 18); ctx.fill()
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(-210, -380, 10, 310); ctx.fill(); ctx.rectangle(160, -340, 10, 270); ctx.fill()
    setc(ctx, hexc('#2A2E35')); rrect(ctx, 150, -120, 90, 50, 14); ctx.fill()     # gun at bow
    ctx.rectangle(230, -104, 110, 18); ctx.fill()
    for i, sx in enumerate((-35, 45)):                                            # funnel smoke
        k = (t*0.6 + i*0.5) % 1
        setc(ctx, (0.35, 0.35, 0.38, 0.5*(1 - k))); circle(ctx, sx - 60*k, -280 - 120*k, 26 + 30*k); ctx.fill()
    if fire > 0:
        a = clamp(1 - fire)
        setc(ctx, (1, 0.85, 0.3, a)); circle(ctx, 360, -95, 40 + 60*fire); ctx.fill()
        setc(ctx, (1, 0.55, 0.15, a)); circle(ctx, 360, -95, 24 + 40*fire); ctx.fill()
        setc(ctx, (0.92, 0.92, 0.9, 0.7*a)); circle(ctx, 400 + 80*fire, -110 - 40*fire, 50 + 70*fire); ctx.fill()
    ctx.restore()
    if flip == -1: ensign(ctx, x + 205*s - 110*s, y - 380*s + bob*s, t, 110*s, 70*s)
    else: ensign(ctx, x - 205*s, y - 380*s + bob*s, t, 110*s, 70*s)

def yacht(ctx, x, y, s, t, sink=0.0):
    ctx.save(); ctx.translate(x, y + sink*260*s); ctx.rotate(sink*0.45); ctx.scale(s, s)
    setc(ctx, hexc('#FAF7F0')); ctx.move_to(-280, -60); ctx.line_to(300, -60); ctx.line_to(240, 30); ctx.line_to(-250, 30); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-270, -40, 550, 12); ctx.fill()
    setc(ctx, hexc('#E9E2CF')); ctx.rectangle(-120, -130, 220, 70); ctx.fill()
    setc(ctx, hexc('#C8322B')); rrect(ctx, -20, -230, 46, 100, 8); ctx.fill()
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(-200, -360, 10, 300); ctx.fill(); ctx.rectangle(180, -320, 10, 260); ctx.fill()
    red_flag(ctx, -195, -330, 40, t, 0, 90, 56)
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

def clock(ctx, x, y, r, hh, mm, rim=hexc('#8E3B36')):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 12, r + 18); ctx.fill()
    setc(ctx, rim); circle(ctx, x, y, r + 18); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, INK)
    for i in range(12):
        a = i*math.pi/6; circle(ctx, x + math.sin(a)*r*0.82, y - math.cos(a)*r*0.82, r*0.05); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ah = (hh % 12 + mm/60)*math.pi/6; am = mm*math.pi/30
    ctx.set_line_width(r*0.1); ctx.move_to(x, y); ctx.line_to(x + math.sin(ah)*r*0.5, y - math.cos(ah)*r*0.5); ctx.stroke()
    ctx.set_line_width(r*0.06); ctx.move_to(x, y); ctx.line_to(x + math.sin(am)*r*0.75, y - math.cos(am)*r*0.75); ctx.stroke()
    circle(ctx, x, y, r*0.07); ctx.fill()

def bubble(ctx, x, y, w, h, txt, size, t_in, t, tail=(-1, 1)):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -w/2 + 6, -h/2 + 10, w, h, 40); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); rrect(ctx, -w/2, -h/2, w, h, 40); ctx.fill()
    tx, ty = tail
    ctx.move_to(tx*w*0.15 - 30, h/2 - 2); ctx.line_to(tx*w*0.3, h/2 + 70*ty); ctx.line_to(tx*w*0.15 + 30, h/2 - 2); ctx.close_path(); ctx.fill()
    lines = txt.split('\n')
    for i, ln in enumerate(lines):
        ctext(ctx, 0, (i - (len(lines) - 1)/2)*size*1.15 + size*0.36, ln, size, INK)
    ctx.restore()

def bed(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#6A4428')); ctx.rectangle(-420, -260, 40, 300); ctx.fill(); ctx.rectangle(380, -160, 40, 200); ctx.fill()
    setc(ctx, hexc('#8E3B36')); rrect(ctx, -400, -140, 800, 110, 20); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); rrect(ctx, -380, -200, 180, 80, 30); ctx.fill()
    ctx.restore()

def blanket(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C79A3E')); rrect(ctx, -220, -190, 610, 90, 40); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-150, -190, 18, 90); ctx.fill(); ctx.rectangle(100, -190, 18, 90); ctx.fill()
    ctx.restore()

def candle(ctx, x, y, s, t):
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(x - 14*s, y - 90*s, 28*s, 90*s); ctx.fill()
    f = 1 + 0.15*math.sin(t*14)
    setc(ctx, (1, 0.8, 0.3, 0.9)); ellipse(ctx, x, y - 112*s, 12*s, 24*s*f); ctx.fill()

def german_flag(ctx, px, py, t, w=170, h=110):
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(px - 6, py - 40, 12, 300); ctx.fill()
    for i, c in enumerate((hexc('#1A1A1A'), hexc('#FAFAF7'), FLAGRED)):
        setc(ctx, c); ctx.move_to(px + 6, py + i*h/3)
        for j in range(9):
            ctx.line_to(px + 6 + w*j/8, py + i*h/3 + math.sin(t*5 + j*0.8)*6*(j/8))
        for j in range(8, -1, -1):
            ctx.line_to(px + 6 + w*j/8, py + (i + 1)*h/3 + math.sin(t*5 + j*0.8)*6*(j/8))
        ctx.close_path(); ctx.fill()

def zsky(ctx, top=hexc('#7CC0D8'), bot=hexc('#F4E3B8')): sky(ctx, top, bot)

def sun(ctx, x, y, r, col=hexc('#FFE08A')):
    setc(ctx, col[:3] + (0.35,)); circle(ctx, x, y, r*1.4); ctx.fill()
    setc(ctx, col); circle(ctx, x, y, r); ctx.fill()

def harbor_bg(ctx, t, palace_x=330, damage=0.0, flag=True, drop=0.0):
    zsky(ctx)
    sun(ctx, 860, 260, 70)
    water(ctx, 1080, t)
    setc(ctx, hexc('#E3CD98')); ctx.move_to(-800, 1180); ctx.line_to(700, 1180); ctx.curve_to(760, 1100, 800, 1080, 820, 1080); ctx.line_to(-800, 1080); ctx.close_path(); ctx.fill()
    palace(ctx, palace_x, 1090, 0.9, t, flag=flag, drop=drop, damage=damage)
    palm(ctx, -40, 1140, 420, t, 0.9); palm(ctx, 640, 1130, 360, t + 1, 0.8)

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-5.8: classroom, clock, kid
    cam(ctx, lerp(1.02, 1.12, smooth(t/5.8)), 540, 980, t, 1 + 6*bump(t, 4.44, 0.5))
    setc(ctx, hexc('#B8C9A6')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#2F4A3E')); rrect(ctx, 80, 380, 620, 400, 16); ctx.fill()              # blackboard
    setc(ctx, hexc('#6A4428')); ctx.rectangle(60, 780, 660, 24); ctx.fill()
    setc(ctx, (1, 1, 1, 0.85)); font_face(ctx, 60); ctx.move_to(130, 500); ctx.show_text('ИСТОРИЯ')
    ctx.set_line_width(6); ctx.move_to(130, 560); ctx.line_to(560, 560); ctx.stroke()
    clock(ctx, 880, 520, 110, 9, 40 + 5*clamp(t/5.8))
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    person(ctx, 540, 1560, 0.62, KID, dict(look=(0.8, -0.8) if t < 3.0 else (0, 0), mouth=0.05, brow=0.6 if t > 3.8 else 0,
                                         ra=(160, 10) if 2.9 < t < 4.4 else (20, -10), la=(20, 10), lid=0.5 if t < 2.0 else 0))
    setc(ctx, hexc('#6A4428')); rrect(ctx, 260, 1300, 560, 50, 10); ctx.fill(); ctx.rectangle(300, 1340, 40, 260); ctx.fill(); ctx.rectangle(740, 1340, 40, 260); ctx.fill()
    setc(ctx, hexc('#FAF7F0')); ctx.save(); ctx.translate(430, 1290); ctx.rotate(-0.08); ctx.rectangle(0, -20, 150, 26); ctx.fill(); ctx.restore()
    if t > 2.88: big_card(ctx, 540, 1000, 'УРОК: 45 МИНУТ', 2.88, t, bg=YELLOW, fg=INK, size=62, rot=-0.04)
    if t > 4.44: big_card(ctx, 880, 820, '?', 4.44, t, bg=RED, fg=WHITE, size=90, rot=0.08)

def s2(ctx, t):  # Zanzibar harbor 1896  5.8-9.3
    cam(ctx, lerp(1.0, 1.1, smooth((t - 5.8)/3.5)), 540, 960, t, 1)
    harbor_bg(ctx, t)
    for i, (dx, sx) in enumerate(((760, 0.5), (980, 0.4))):
        yy = 1250 + i*120
        setc(ctx, hexc('#7A5232')); ctx.move_to(dx - 120*sx*2, yy); ctx.line_to(dx + 120*sx*2, yy); ctx.line_to(dx + 80*sx*2, yy + 50*sx*2); ctx.line_to(dx - 90*sx*2, yy + 50*sx*2); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F1ECE0')); ctx.move_to(dx, yy - 10); ctx.line_to(dx, yy - 300*sx*2); ctx.line_to(dx + 160*sx*2, yy - 20); ctx.close_path(); ctx.fill()
    if t > 6.0: tag_card(ctx, 70, 240, 640, 'ЗАНЗИБАР', 'АВГУСТ 1896', GREEN, 6.0, t, col2=hexc('#2F6B4F'), icon='!')

def s3(ctx, t):  # old sultan dies 9.3-11.45
    cam(ctx, lerp(1.0, 1.08, smooth((t - 9.3)/2.15)), 540, 1000, t, 0.5)
    setc(ctx, hexc('#E3D3B0')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#C9A57A'))
    for wx in (120, 760):
        ctx.new_path(); ctx.move_to(wx, 900); ctx.line_to(wx, 520); ctx.arc(wx + 100, 520, 100, math.pi, 2*math.pi); ctx.line_to(wx + 200, 900); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#7CC0D8'))
    for wx in (150, 790):
        ctx.new_path(); ctx.move_to(wx, 870); ctx.line_to(wx, 530); ctx.arc(wx + 70, 530, 70, math.pi, 2*math.pi); ctx.line_to(wx + 140, 870); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#9C5A3A')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    bed(ctx, 540, 1330, 1.0)
    LX = 250 + 680*0.42
    lying(ctx, LX, 1262, 0.42, OLDSULTAN, beard=40, sweat=False, mouth=0.05)
    ctx.save(); ctx.translate(LX, 1262 - 125*0.42); ctx.rotate(-math.pi/2); turban(ctx, 0, 0, 0.42); ctx.restore()
    blanket(ctx, 600, 1330, 0.95)
    candle(ctx, 900, 1180, 1.0, t)
    for i, (px, o) in enumerate(((180, SERVANT), (900, GUARD1))):
        person(ctx, px, 1690, 0.5, o, dict(look=(0.6 if i == 0 else -0.6, 0.4), brow=-0.5, mouth=0.05, la=(30, 60), ra=(30, 60)))
        turban(ctx, px, 1690, 0.5, col=hexc('#E9E2CF') if i == 0 else hexc('#8E3B36'), band=hexc('#C8BBA0') if i == 0 else hexc('#6E2A26'))
    if t > 9.42: tag_card(ctx, 70, 240, 640, 'УМИРАЕТ', 'СУЛТАН ХАМАД', RED, 9.42, t, icon='!')

def s4(ctx, t):  # Khalid takes the palace 11.45-13.35
    cam(ctx, lerp(1.05, 1.15, smooth((t - 11.45)/1.9)), 540, 900, t, 1 + 5*bump(t, 12.3, 0.4))
    harbor_bg(ctx, t, palace_x=540, flag=t > 12.3)
    for i, (px, o) in enumerate(((260, GUARD1), (420, GUARD2), (660, GUARD1), (820, GUARD2))):
        person(ctx, px, 1560 + (i % 2)*40, 0.4, o, dict(look=(0, -1), mouth=0.4, smile=0.3 if t > 12.3 else 0, ra=(170, 0) if t > 12.3 and i % 2 else (20, -10)))
        turban(ctx, px, 1560 + (i % 2)*40, 0.4, col=hexc('#E9E2CF'), band=hexc('#C8BBA0'))
    person(ctx, 540, 1180, 0.34, KHALID, dict(stache=True, beard=30, look=(0, 0.2), smile=0.6, ra=(150, 20), la=(20, 10)))
    turban(ctx, 540, 1180, 0.34)
    if t > 11.52: tag_card(ctx, 70, 240, 640, 'ХАЛИД', 'ЗАНИМАЕТ ДВОРЕЦ', GOLD, 11.52, t, col2=hexc('#8E3B36'), icon='!')

def s5(ctx, t):  # British ultimatum 13.35-16.0
    cam(ctx, lerp(1.0, 1.08, smooth((t - 13.35)/2.65)), 540, 1000, t, 1 + 6*bump(t, 14.66, 0.4))
    zsky(ctx); water(ctx, 1240, t)
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()      # deck
    setc(ctx, hexc('#7A5636'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(-800, 1220, 2700, 24); ctx.fill()
    for i in range(-4, 16): ctx.rectangle(i*90, 1220, 12, 90); ctx.fill()
    setc(ctx, hexc('#5A4A3A')); ctx.rectangle(860, 200, 18, 1100); ctx.fill()
    ensign(ctx, 878, 240, t, 150, 95)
    person(ctx, 380, 1720, 0.64, ADMIRAL, dict(stache=True, beard=30, look=(1, 0), brow=0.7, mouth=mtalk(t, 14.66, 15.8), ra=(95, 0) if t > 14.5 else (20, -10), la=(20, 10)))
    navy_cap(ctx, 380, 1720, 0.64)
    for i, px in enumerate((760, 960)):
        person(ctx, px, 1700, 0.48, SAILOR if i == 0 else SAILOR2, dict(look=(-1, 0), mouth=0.05))
        navy_cap(ctx, px, 1700, 0.48, col=hexc('#2F4A7A'), white=True)
    if t > 13.44: tag_card(ctx, 70, 240, 640, 'БРИТАНЦЫ', 'ПРОТИВ', hexc('#1F3A7A'), 13.44, t, col2=hexc('#1F3A7A'), icon='X')
    bubble(ctx, 600, 620, 620, 200, 'УХОДИ\nДО 9:00!', 70, 14.66, t, tail=(-1, 1))

def s6(ctx, t):  # Khalid answers 16.0-19.95
    cam(ctx, lerp(1.0, 1.1, smooth((t - 16.0)/3.95)), 540, 1000, t, 1 + 4*bump(t, 17.42, 0.4))
    zsky(ctx)
    setc(ctx, WALL); ctx.rectangle(-800, 500, 2700, 2000); ctx.fill()
    setc(ctx, hexc('#4A6E7A'))
    for cx in (-60, 1140):
        ctx.new_path(); ctx.move_to(cx - 90, 1300); ctx.line_to(cx - 90, 760); ctx.arc(cx, 760, 90, math.pi, 2*math.pi); ctx.line_to(cx + 90, 1300); ctx.close_path(); ctx.fill()
    red_flag(ctx, 880, 1150, 760, t, w=200, h=125)
    setc(ctx, hexc('#C9A57A')); ctx.rectangle(-800, 1300, 2700, 60); ctx.fill()   # balcony rail
    for i in range(-6, 18): rrect(ctx, i*80, 1360, 34, 200, 14); ctx.fill()
    ctx.rectangle(-800, 1560, 2700, 900); ctx.fill()
    person(ctx, 440, 1700, 0.7, KHALID, dict(stache=True, beard=30, look=(0.4, 0), brow=0.5 if t > 18.5 else 0.2,
                                          smile=0.5 if t > 19.35 else 0, mouth=mtalk(t, 17.42, 19.4), la=(70, 120), ra=(70, 120)))
    turban(ctx, 440, 1700, 0.7)
    bubble(ctx, 560, 380, 700, 170, 'ФЛАГ НЕ СПУСТИМ!', 56, 17.42, t, tail=(-1, 1))
    if t > 18.62: big_card(ctx, 600, 640, 'И СТРЕЛЯТЬ НЕ СТАНЕТЕ', 18.62, t, bg=YELLOW, fg=INK, size=48, rot=-0.03)

def s7(ctx, t):  # 9:00, ships open fire 19.95-23.05
    shots = (21.95, 22.25, 22.55, 22.8)
    sh = sum(bump(t, s0, 0.35) for s0 in shots)
    cam(ctx, lerp(1.0, 1.06, smooth((t - 19.95)/3.1)), 540, 960, t, 1 + 16*sh)
    harbor_bg(ctx, t, palace_x=230, damage=smooth((t - 22.2)/0.8))
    for i, (sx, sy, sc) in enumerate(((760, 1200, 0.55), (980, 1330, 0.5), (620, 1420, 0.6))):
        f = (t - shots[i]) / 0.5 if t > shots[i] else 0
        warship(ctx, sx, sy, sc, t, fire=f if 0 < f < 1 else 0)
    for i, s0 in enumerate(shots):
        boom_fx(ctx, (120, 300, 200, 360)[i], (820, 760, 960, 900)[i], (t - s0 - 0.15)/0.9, 90)
    if t < 21.9:
        k = back_out((t - 20.1)/0.35) if t > 20.1 else 0
        if k > 0:
            ctx.save(); ctx.identity_matrix(); ctx.translate(560, 560); ctx.scale(k, k); clock(ctx, 0, 0, 160, 9, 0); ctx.restore()
    if t > 22.1: big_card(ctx, 540, 380, 'ОГОНЬ!', 22.1, t, bg=RED, fg=WHITE, size=90, rot=-0.05)

def s8(ctx, t):  # Khalid runs out the back 23.05-25.95
    cam(ctx, 1.04, 540, 980, t, 2 + 10*bump(t, 23.6, 0.4) + 10*bump(t, 24.9, 0.4))
    zsky(ctx, top=hexc('#C9A57A'), bot=hexc('#F4E3B8'))
    setc(ctx, WALL); ctx.rectangle(-800, 300, 1500, 1100); ctx.fill()
    setc(ctx, WALL2); ctx.rectangle(-800, 560, 1500, 20); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); ctx.new_path(); ctx.move_to(220, 1300); ctx.line_to(220, 1000); ctx.arc(320, 1000, 100, math.pi, 2*math.pi); ctx.line_to(420, 1300); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#E3CD98')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    palm(ctx, 960, 1320, 520, t, 1.0)
    boom_fx(ctx, 0, 500, (t - 23.4)/1.0, 150); boom_fx(ctx, 500, 380, (t - 24.7)/1.0, 130)
    f = clamp((t - 23.9)/2.0)
    kx = lerp(320, 1000, f)
    person(ctx, kx, 1640, 0.55, KHALID, dict(stache=True, beard=30, look=(1, 0), brow=1.0, mouth=0.7, sweat=True, run=t*14,
                                          la=(70 + 40*math.sin(t*14), 50), ra=(70 - 40*math.sin(t*14), 50)))
    turban(ctx, kx, 1640, 0.55)
    if t > 24.98: big_card(ctx, 540, 360, 'ЧЁРНЫЙ ХОД', 24.98, t, bg=INK, fg=WHITE, size=72, rot=0.04)

def s9(ctx, t):  # royal yacht sinks 25.95-28.3
    cam(ctx, lerp(1.0, 1.08, smooth((t - 25.95)/2.35)), 540, 960, t, 1 + 12*bump(t, 26.3, 0.4))
    zsky(ctx); sun(ctx, 200, 300, 60)
    sink = smooth((t - 26.4)/1.8)
    yacht(ctx, 560, 1125, 0.95, t, sink=sink)
    water(ctx, 1150, t)
    boom_fx(ctx, 600, 1060, (t - 26.2)/0.9, 120)
    if sink > 0.3:
        setc(ctx, (1, 1, 1, 0.7))
        for i in range(6):
            k = (t*1.4 + i*0.33) % 1
            circle(ctx, 500 + i*40, 1180 - 120*k, 10 + 6*(i % 2)); ctx.fill()
    if t > 26.3: tag_card(ctx, 70, 240, 700, 'КОРОЛЕВСКАЯ ЯХТА', 'ИДЁТ КО ДНУ', hexc('#2F4A7A'), 26.3, t, col2=hexc('#2F4A7A'), icon='!')

def s10(ctx, t):  # ~40 minutes later: flag lowered 28.3-31.45
    cam(ctx, lerp(1.05, 1.15, smooth((t - 28.3)/3.15)), 480, 860, t, 1)
    harbor_bg(ctx, t, palace_x=420, damage=1.0, drop=smooth((t - 29.66)/1.2))
    for i, (sx, sy, sc) in enumerate(((880, 1220, 0.45),)):
        warship(ctx, sx, sy, sc, t)
    if t > 28.9:
        k = back_out((t - 28.9)/0.35)
        ctx.save(); ctx.identity_matrix(); ctx.translate(760, 420); ctx.scale(k, k); clock(ctx, 0, 0, 120, 9, 40, rim=GREEN); ctx.restore()
        big_card(ctx, 700, 650, 'ОКОЛО 40 МИНУТ', 29.3, t, bg=YELLOW, fg=INK, size=48)

def s11(ctx, t):  # war is over 31.45-32.65
    cam(ctx, lerp(1.0, 1.1, smooth((t - 31.45)/1.2)), 540, 960, t, 2 + 8*bump(t, 31.96, 0.4))
    rays(ctx, t, base=hexc('#2F4A3E'))
    clock(ctx, 540, 1000, 200, 9, 40, rim=RED)
    big_card(ctx, 540, 520, 'ВОЙНА ОКОНЧЕНА!', 31.64, t, bg=RED, fg=WHITE, size=76, rot=-0.04)

def s12(ctx, t):  # British losses: one wounded sailor 32.65-35.15
    cam(ctx, lerp(1.0, 1.08, smooth((t - 32.65)/2.5)), 540, 1000, t, 1)
    zsky(ctx); water(ctx, 1240, t)
    setc(ctx, hexc('#8A6440')); ctx.rectangle(-800, 1300, 2700, 1100); ctx.fill()
    setc(ctx, hexc('#7A5636'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1100); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(-800, 1220, 2700, 24); ctx.fill()
    for i in range(-4, 16): ctx.rectangle(i*90, 1220, 12, 90); ctx.fill()
    person(ctx, 540, 1700, 0.66, SAILOR2, dict(look=(0, 0), smile=0.4 if t > 34.0 else 0, brow=0.3, ra=(160, 30) if t > 34.0 else (20, -10), la=(20, 10)))
    bandage(ctx, 540, 1700, 0.66)
    for i, (px, o) in enumerate(((180, SAILOR), (900, SAILOR))):
        person(ctx, px, 1640, 0.45, o, dict(look=(0.7 if i == 0 else -0.7, 0), smile=0.4))
        navy_cap(ctx, px, 1640, 0.45, col=hexc('#2F4A7A'), white=True)
    if t > 32.78: tag_card(ctx, 70, 220, 640, 'ПОТЕРИ БРИТАНЦЕВ', '1 РАНЕНЫЙ', RED, 32.78, t, icon='+')

def s13(ctx, t):  # Khalid hides at the German consulate 35.15-37.45
    cam(ctx, lerp(1.0, 1.1, smooth((t - 35.15)/2.3)), 540, 900, t, 0.5)
    zsky(ctx)
    setc(ctx, hexc('#E8D9B8')); ctx.rectangle(80, 360, 920, 1000); ctx.fill()
    setc(ctx, hexc('#8A6440')); ctx.rectangle(60, 340, 960, 30); ctx.fill()
    german_flag(ctx, 840, 230, t, w=150, h=96)
    setc(ctx, hexc('#4A6E7A'))
    for wx in (180, 780): rrect(ctx, wx, 480, 120, 180, 10); ctx.fill()
    setc(ctx, hexc('#3A2A1F')); rrect(ctx, 460, 1060, 160, 300, 10); ctx.fill()
    # window with Khalid peeking
    setc(ctx, hexc('#2A3A44')); rrect(ctx, 400, 600, 280, 300, 14); ctx.fill()
    ctx.save(); rrect(ctx, 400, 600, 280, 300, 14); ctx.clip()
    peek = smooth((t - 35.3)/0.5)
    ky = 1240 - 160*peek
    person(ctx, 540, ky, 0.5, KHALID, dict(stache=True, beard=30, look=(math.sin(t*3)*0.9, 0), brow=0.9, mouth=0.05, sweat=True))
    turban(ctx, 540, ky, 0.5)
    ctx.restore()
    setc(ctx, hexc('#8A6440')); ctx.rectangle(390, 890, 300, 24); ctx.fill()
    setc(ctx, hexc('#E3CD98')); ctx.rectangle(-800, 1360, 2700, 1100); ctx.fill()
    palm(ctx, 1000, 1380, 460, t, 0.9)
    if t > 35.6: tag_card(ctx, 70, 1050 - 840, 680, 'ГЕРМАНСКОЕ', 'КОНСУЛЬСТВО', INK, 36.32, t, col2=hexc('#8E3B36'), icon='?')

def s14(ctx, t):  # ending 37.45-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 37.45)/2.15)), 540, 960, t, 1)
    zsky(ctx, top=hexc('#E39A6A'), bot=hexc('#F4D69A'))
    sun(ctx, 760, 900, 110, col=hexc('#FFD27A'))
    water(ctx, 1080, t, col=hexc('#4A8A96'), col2=hexc('#3A7480'))
    setc(ctx, hexc('#D9BE86')); ctx.move_to(-800, 1180); ctx.line_to(700, 1180); ctx.curve_to(760, 1100, 800, 1080, 820, 1080); ctx.line_to(-800, 1080); ctx.close_path(); ctx.fill()
    palace(ctx, 330, 1090, 0.9, t, flag=False, damage=1.0)
    palm(ctx, -40, 1140, 420, t, 0.9)
    warship(ctx, 850, 1260, 0.45, t)
    big_card(ctx, 540, 380, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.56, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 5.8, s1), (5.8, 9.3, s2), (9.3, 11.45, s3), (11.45, 13.35, s4), (13.35, 16.0, s5), (16.0, 19.95, s6),
          (19.95, 23.05, s7), (23.05, 25.95, s8), (25.95, 28.3, s9), (28.3, 31.45, s10), (31.45, 32.65, s11),
          (32.65, 35.15, s12), (35.15, 37.45, s13), (37.45, DUR + 0.1, s14)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
