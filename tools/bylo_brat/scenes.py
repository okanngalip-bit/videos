# ---------- «Брат убийцы» : characters, props, scenes ----------
NAVY = hexc('#2B3247'); BLACK = hexc('#1E1E24'); GREYC = hexc('#7C7F88')
ABE = dict(top=hexc('#1F1F26'), pants=hexc('#1F1F26'), shoes=hexc('#111111'), collar=hexc('#F1ECE0'), hatc=hexc('#15151A'),
           beardc=hexc('#1E1B1A'), skin=hexc('#D9A47E'))
ROB = dict(top=hexc('#3E4A6B'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=hexc('#2A1E16'), brow=hexc('#2A1E16'))
EDW = dict(top=hexc('#2F2A36'), pants=hexc('#2F2A36'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), hatc=hexc('#1A1A1F'),
           beardc=hexc('#1E1B1A'), skin=hexc('#EBC3A0'), sleeve=hexc('#2F2A36'), belt=hexc('#8E3B36'))
JWB = dict(top=hexc('#3A2A24'), pants=hexc('#26262C'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), hatc=hexc('#1A1A1F'),
           beardc=hexc('#1E1B1A'), skin=hexc('#E3B38E'))
PAS1 = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), hatc=hexc('#2A2A30'))
PAS2 = dict(kind='dress', top=hexc('#4E6E8E'), skirt=hexc('#6E5A48'), lady=True, hair=hexc('#5A3420'), shoes=hexc('#2A1E16'))
PAS3 = dict(top=hexc('#4F7A4F'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), hatc=hexc('#3A2A1F'), skin=SKIN2)
PAS4 = dict(kind='dress', top=hexc('#C79A3E'), skirt=hexc('#4C5E7A'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A1E16'))
CROWD2 = [PAS1, PAS2, PAS3, PAS4]
UNION = dict(top=hexc('#2F4A7A'), pants=hexc('#5B7BA8'), shoes=hexc('#1E1B1A'), belt=hexc('#1E1B1A'), buttons=GOLD, hatc=hexc('#24365A'))
CONF = dict(top=hexc('#8A8D94'), pants=hexc('#6E7178'), shoes=hexc('#1E1B1A'), belt=hexc('#1E1B1A'), buttons=GOLD, hatc=hexc('#6E7178'))

def mtalk(t, a, b, sp=14):
    return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def tophat(ctx, x, y, s, col=hexc('#15151A'), tall=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col); ellipse(ctx, 0, 0, 165, 30); ctx.fill()
    rrect(ctx, -105, -260*tall, 210, 260*tall, 14); ctx.fill()
    setc(ctx, hexc('#3A3A44')); ctx.rectangle(-105, -60, 210, 30); ctx.fill()
    ctx.restore()

def hatted(ctx, x, y, s, outfit, pose, hat='top', tall=1.0, hair='normal'):
    """person + top hat / cap drawn above the head (head center = y - 680*s)"""
    person(ctx, x, y, s, outfit, pose)
    hx = x; hy = y - 680*s - 112*s
    if hat == 'top': tophat(ctx, hx, hy, s, outfit.get('hatc', BLACK), tall)
    elif hat == 'kepi':
        ctx.save(); ctx.translate(hx, hy + 10*s); ctx.scale(s, s); setc(ctx, outfit['hatc'])
        ctx.move_to(-120, 10); ctx.line_to(-100, -120); ctx.line_to(110, -100); ctx.line_to(120, 10); ctx.close_path(); ctx.fill()
        setc(ctx, BLACK); ellipse(ctx, 60, 14, 110, 18); ctx.fill(); ctx.restore()

def wavy_hair(ctx, x, y, s, col=HAIR):
    """extra curls for the Booth brothers"""
    hy = y - 680*s
    setc(ctx, col)
    for dx, dy, r in ((-120, -60, 46), (-135, 0, 40), (120, -60, 46), (135, 0, 40), (-60, -120, 50), (20, -128, 52), (85, -105, 46)):
        circle(ctx, x + dx*s, hy + dy*s, r*s); ctx.fill()

def us_flag(ctx, x, y, w, t, wave=1.0):
    h = w*0.55
    for i in range(7):
        setc(ctx, RED if i % 2 == 0 else hexc('#F4EFE4'))
        ctx.new_path()
        for j in range(21):
            px = x + w*j/20; py = y + h*i/7 + math.sin(t*4 + j*0.4)*8*wave*(j/20)
            ctx.line_to(px, py) if j else ctx.move_to(px, py)
        for j in range(20, -1, -1):
            px = x + w*j/20; py = y + h*(i + 1)/7 + math.sin(t*4 + j*0.4)*8*wave*(j/20)
            ctx.line_to(px, py)
        ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2B3A6B')); ctx.rectangle(x, y, w*0.42, h*4/7); ctx.fill()
    setc(ctx, hexc('#F4EFE4'))
    for r in range(3):
        for c in range(4): circle(ctx, x + w*0.06 + c*w*0.1, y + h*0.09 + r*h*0.16, w*0.018); ctx.fill()

def flagpole(ctx, x, y, w, t):
    setc(ctx, hexc('#5A3420')); ctx.rectangle(x - 10, y - 20, 14, 700); ctx.fill()
    us_flag(ctx, x + 4, y, w, t)

def train_car(ctx, x, base, w, col=hexc('#7A3B2E'), win=hexc('#F2D27A')):
    setc(ctx, hexc('#2A2226')); ctx.rectangle(x + 20, base - 70, w - 40, 40); ctx.fill()
    setc(ctx, col); rrect(ctx, x, base - 420, w, 360, 20); ctx.fill()
    setc(ctx, hexc('#4A2620')); ctx.new_path(); ctx.move_to(x - 20, base - 410); ctx.curve_to(x + w*0.3, base - 470, x + w*0.7, base - 470, x + w + 20, base - 410); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(x, base - 120, w, 14); ctx.fill()
    setc(ctx, win)
    n = int(w//150)
    for i in range(n): rrect(ctx, x + 40 + i*(w - 80)/n, base - 360, (w - 80)/n - 30, 120, 14); ctx.fill()

def locomotive(ctx, x, base, t, k=1.0):
    setc(ctx, hexc('#2A2A30')); rrect(ctx, x, base - 330, 420, 230, 40); ctx.fill()   # boiler
    setc(ctx, hexc('#3B5A44')); ctx.rectangle(x + 300, base - 470, 220, 370); ctx.fill()  # cab
    setc(ctx, hexc('#2A2A30')); ctx.rectangle(x + 280, base - 490, 260, 30); ctx.fill()
    setc(ctx, win := hexc('#F2D27A')); rrect(ctx, x + 340, base - 430, 140, 110, 12); ctx.fill()
    setc(ctx, hexc('#2A2A30')); ctx.move_to(x + 40, base - 330); ctx.line_to(x + 20, base - 500); ctx.line_to(x + 140, base - 500); ctx.line_to(x + 120, base - 330); ctx.close_path(); ctx.fill()  # stack
    setc(ctx, RED); ctx.move_to(x, base - 100); ctx.line_to(x - 90, base - 30); ctx.line_to(x + 40, base - 30); ctx.close_path(); ctx.fill()  # cowcatcher
    setc(ctx, YELLOW); circle(ctx, x + 10, base - 270, 34); ctx.fill()  # lamp
    for wx in (x + 90, x + 230, x + 400):
        wheel(ctx, wx, base - 70, 70, -t*6*k)
    for i in range(5):  # smoke puffs
        ph = (t*0.9 + i/5) % 1
        setc(ctx, (0.93, 0.92, 0.9, 0.8*(1 - ph))); circle(ctx, x + 80 + ph*380, base - 540 - ph*380, 50 + ph*90); ctx.fill()

def bg_station(ctx, top=hexc('#9CC3D6'), bot=hexc('#F0DDB8')):
    sky(ctx, top, bot)
    setc(ctx, hexc('#8E5E44')); ctx.rectangle(-800, 380, 2700, 620); ctx.fill()  # station building
    setc(ctx, hexc('#6E4430')); ctx.move_to(-800, 380); ctx.line_to(540, 220); ctx.line_to(1900, 380); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for i in range(-3, 10): rrect(ctx, i*180 + 40, 540, 90, 150, 40); ctx.fill()
    setc(ctx, hexc('#FAF6EE')); circle(ctx, 540, 420, 60); ctx.fill()  # clock
    setc(ctx, INK); ctx.set_line_width(8); ctx.move_to(540, 420); ctx.line_to(540, 380); ctx.stroke(); ctx.move_to(540, 420); ctx.line_to(570, 430); ctx.stroke()

def platform(ctx, y0, col=hexc('#B79A72'), edge=hexc('#E8C46A')):
    setc(ctx, col); ctx.rectangle(-800, y0, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#A68A64'))
    for i in range(-8, 22): ctx.rectangle(i*140, y0, 8, 1400); ctx.fill()
    setc(ctx, edge); ctx.rectangle(-800, y0, 2700, 20); ctx.fill()

# ----- scene timings (audio offset 0.4 s included) -----
def s1(ctx, t):  # hook: Lincoln's son saved by... ? 0-6.6
    cam(ctx, lerp(1.0, 1.1, smooth(t/6.6)), 540, 1000, t, 2 + 8*bump(t, 4.47))
    bg_station(ctx, top=hexc('#E9B07A'), bot=hexc('#F3E1BA'))
    platform(ctx, 1300)
    flagpole(ctx, 880, 700, 300, t)
    hatted(ctx, 330, 1780, 0.78, ABE, dict(beard=40, look=(1, 0), la=(15, 10), ra=(40, 30), mouth=0.05, smile=0.2 if t < 3.9 else 0.0, brow=0.3 if t > 3.9 else 0), tall=1.15)
    person(ctx, 720, 1760, 0.62, ROB, dict(look=(-1, 0), smile=0.4 if t < 3.9 else 0.0, mouth=0.3 if t >= 3.9 else 0, brow=0.4 if t >= 3.9 else 0))
    tag_card(ctx, 110, 130, 860, 'АВРААМ ЛИНКОЛЬН', 'И ЕГО СЫН', RED, 1.78, t, icon='A', col2=hexc('#2B3A6B'))
    if t > 3.9:
        k = back_out((t - 3.9)/0.35)
        ctx.save(); ctx.translate(540, 760); ctx.scale(k, k)
        setc(ctx, (0.1, 0.1, 0.12, 0.92)); circle(ctx, 0, 0, 180); ctx.fill()
        ctext(ctx, 0, 75, '?', 220, YELLOW); ctx.restore()

def s2(ctx, t):  # Civil War 6.6-9.2
    cam(ctx, lerp(1.04, 1.12, smooth((t - 6.6)/2.6)), 540, 1000, t, 3)
    sky(ctx, hexc('#C9A27A'), hexc('#E8D3A8'))
    setc(ctx, hexc('#8A9A6A')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    for i in range(6):  # smoke clouds
        setc(ctx, (0.95, 0.93, 0.88, 0.6)); circle(ctx, 100 + i*190, 1180 + math.sin(t*2 + i)*20, 120 + (i % 3)*30); ctx.fill()
    for i in range(3):
        x = 110 + i*140
        hatted(ctx, x, 1700 + (i % 2)*40, 0.42, UNION, dict(look=(1, 0), brow=0.6, mouth=0.4, run=t*8 + i, la=(60, 40), ra=(80, 20)), hat='kepi')
        hatted(ctx, 1080 - x, 1700 + (i % 2)*40, 0.42, dict(CONF, skin=SKIN2 if i == 1 else SKIN), dict(look=(-1, 0), brow=0.6, mouth=0.4, run=t*8 + i, la=(60, 40), ra=(80, 20), flip=-1), hat='kepi')
    us_flag(ctx, 120, 820, 280, t)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(106, 800, 14, 520); ctx.fill()
    setc(ctx, hexc('#9E9E9E')); ctx.rectangle(820, 820, 220, 140); ctx.fill(); ctx.rectangle(1040, 800, 14, 520); ctx.fill()  # plain grey banner
    big_card(ctx, 540, 330, 'ГРАЖДАНСКАЯ ВОЙНА', 7.05, t, bg=RED, fg=WHITE, size=72)
    big_card(ctx, 540, 540, 'США', 8.07, t, size=80)

def s3(ctx, t):  # Robert on the train to Washington 9.2-12.2
    k = (t - 9.2)/3.0
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 2)
    sky(ctx, hexc('#8FC0DA'), hexc('#F1E3C0'))
    off = (t*900) % 400
    setc(ctx, hexc('#7FA66A'))
    for i in range(-1, 6): ctx.new_path(); ctx.arc(i*400 - off, 1250, 260, math.pi, 2*math.pi); ctx.fill()
    setc(ctx, hexc('#A9C38A')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#5A4636')); ctx.rectangle(-800, 1480, 2700, 30); ctx.fill()
    for i in range(-2, 14): ctx.rectangle(i*100 - (t*900) % 100, 1470, 30, 60); ctx.fill()
    train_car(ctx, 520, 1490, 700)
    setc(ctx, hexc('#2A2226')); ctx.rectangle(470, 1400, 60, 24); ctx.fill()
    locomotive(ctx, -40, 1490, t)
    # Robert in the car window (bust)
    ctx.save(); rrect(ctx, 560, 1130, 300, 260, 14); ctx.clip()
    setc(ctx, hexc('#F2D27A')); ctx.paint()
    person(ctx, 710, 1700, 0.62, ROB, dict(look=(-1, 0), smile=0.3, mouth=mtalk(t, 99, 99)))
    ctx.restore()
    tag_card(ctx, 110, 130, 860, 'РОБЕРТ ЛИНКОЛЬН', 'СЫН ПРЕЗИДЕНТА', hexc('#2B3A6B'), 9.75, t, icon='R', col2=RED)
    big_card(ctx, 540, 520, '→ ВАШИНГТОН', 11.35, t, size=70)

def s4(ctx, t):  # station Jersey City, crowd presses him to the car 12.2-15.4
    k = (t - 12.2)/3.2
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1050, t, 2 + 5*bump(t, 14.68))
    bg_station(ctx)
    train_car(ctx, 520, 1330, 900, col=hexc('#7A3B2E'))
    platform(ctx, 1330)
    push = smooth((t - 13.6)/0.8)
    rx = lerp(640, 760, push)
    person(ctx, rx, 1700, 0.7, ROB, dict(look=(-1, 0), brow=0.5*push, mouth=0.35*push, sweat=push > 0.5, la=(30, 25), ra=(20, -15)))
    for i, o in enumerate(CROWD2):
        x = lerp(80 + i*150, 250 + i*150, push) + math.sin(t*5 + i)*10
        p = dict(look=(1, 0), mouth=mtalk(t, 12.2, 15.4, 9 + i), la=(70, 30), ra=(60, 20))
        if o.get('kind') == 'dress': person(ctx, x, 1760 + (i % 2)*40, 0.6, o, p)
        else: hatted(ctx, x, 1760 + (i % 2)*40, 0.6, o, p, tall=0.6)
    tag_card(ctx, 110, 130, 860, 'СТАНЦИЯ', 'ДЖЕРСИ-СИТИ', GREEN, 12.89, t, icon='?', col2=hexc('#8E4F25'))

def s5(ctx, t):  # train moves, Robert falls into the gap 15.4-19.4 (end-on view)
    k = (t - 15.4)/4.0
    fall = smooth((t - 16.9)/0.7)
    cam(ctx, lerp(1.0, 1.12, smooth(k)), 540, 1050 + 150*fall, t, 3 + 14*bump(t, 17.06) + 6*fall*(t < 19.0))
    setc(ctx, hexc('#2A2428')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8'));
    # gap (dark) between platform (left) and car (right)
    setc(ctx, hexc('#141214')); ctx.rectangle(470, 1150, 170, 1300); ctx.fill()
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1150, 1270, 1300); ctx.fill()
    setc(ctx, hexc('#A68A64'))
    for i in range(10): ctx.rectangle(-700 + i*120, 1300, 90, 14); ctx.fill()
    setc(ctx, hexc('#E8C46A')); ctx.rectangle(-800, 1150, 1270, 22); ctx.fill()
    setc(ctx, hexc('#8E8A80')); ctx.rectangle(400, 1172, 70, 1300); ctx.fill()  # platform edge face
    # train car side, sliding (moving)
    mv = clamp((t - 15.47)/3.5)
    sh = -mv*mv*600
    setc(ctx, hexc('#7A3B2E')); ctx.rectangle(640, 300, 800, 1500); ctx.fill()
    setc(ctx, hexc('#F2D27A'))
    for i in range(-1, 4):
        wy = 420 + ((i*420 + sh) % 1680) - 420
        rrect(ctx, 720, wy, 160, 220, 16); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(640, 1080, 800, 16); ctx.fill()
    setc(ctx, hexc('#4A2620')); ctx.rectangle(640, 300, 30, 1500); ctx.fill()
    # motion lines when the train moves
    if mv > 0:
        setc(ctx, (1, 1, 1, 0.5*mv))
        for i in range(4):
            yy = (900 + i*260 + sh*1.5) % 1400 + 300
            ctx.rectangle(900, yy, 14, 120); ctx.fill()
    # Robert: first leaning on the car, then spins and drops into the gap
    spin = smooth((t - 16.0)/0.9)
    rx = lerp(380, 555, spin); ry = lerp(1500, 2350, fall)
    ctx.save(); ctx.translate(rx, ry); ctx.rotate(spin*0.5 - fall*0.2)
    person(ctx, 0, 0, 0.7, ROB, dict(look=(0.6, -1) if fall > 0.2 else (1, 0), brow=1.0 if t > 16.0 else 0.2, mouth=0.8 if t > 16.2 else 0.1,
                                     sweat=t > 16.0, la=(150, 20) if fall > 0.1 else (20, 10), ra=(160, -20) if fall > 0.1 else (20, -10)))
    ctx.restore()
    big_card(ctx, 540, 330, 'ПОЕЗД ТРОГАЕТСЯ!', 15.47, t, bg=RED, fg=WHITE, size=70)
    if t > 17.55:
        big_card(ctx, 300, 560, 'ЩЕЛЬ!', 17.55, t, size=86, rot=-0.06)

def s6(ctx, t):  # someone grabs him by the collar 19.4-22.2
    k = (t - 19.4)/2.8
    pull = smooth((t - 21.0)/0.9)
    cam(ctx, lerp(1.08, 1.0, smooth(k)), 540, 1350, t, 2 + 10*bump(t, 19.92))
    setc(ctx, hexc('#141214')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    sky(ctx, hexc('#9CC3D6'), hexc('#F0DDB8'))
    setc(ctx, hexc('#141214')); ctx.rectangle(330, 1150, 420, 1400); ctx.fill()
    setc(ctx, hexc('#B79A72')); ctx.rectangle(-800, 1150, 1130, 1300); ctx.fill()
    setc(ctx, hexc('#E8C46A')); ctx.rectangle(-800, 1150, 1130, 22); ctx.fill()
    setc(ctx, hexc('#7A3B2E')); ctx.rectangle(750, 300, 800, 1500); ctx.fill()
    setc(ctx, hexc('#F2D27A')); rrect(ctx, 820, 500, 160, 220, 16); ctx.fill()
    # Robert in the gap, being pulled up
    ry = lerp(1980, 1500, pull)
    rx = lerp(540, 330, pull)
    person(ctx, rx, ry, 0.7, ROB, dict(look=(0, -1), brow=0.8*(1 - pull), mouth=0.7*(1 - pull), smile=0.5*pull, sweat=True, la=(150, 20), ra=(160, -20)))
    # mysterious arm from the left, grabbing the collar
    if t > 19.92:
        reach = smooth((t - 19.92)/0.3)
        cx_, cy_ = rx - 20, ry - 0.7*560
        sx, sy = -200, 900
        ex_, ey_ = lerp(sx, cx_ - 20, reach), lerp(sy, cy_, reach)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, hexc('#2F2A36')); ctx.set_line_width(80)
        ctx.move_to(sx, sy); ctx.line_to(ex_ - 40, ey_); ctx.stroke()
        setc(ctx, hexc('#F1ECE0')); circle(ctx, ex_ - 40, ey_, 44); ctx.fill()
        setc(ctx, hexc('#EBC3A0')); circle(ctx, ex_, ey_, 42); ctx.fill()
    big_card(ctx, 540, 330, 'ЗА ВОРОТНИК!', 20.61, t, bg=GREEN, fg=WHITE, size=76)
    if t > 21.4:
        big_card(ctx, 540, 540, 'СПАСЁН', 21.4, t, size=80, rot=0.04)

def s7(ctx, t):  # reveal: Edwin Booth, famous actor 22.2-26.2
    k = (t - 22.2)/4.0
    cam(ctx, lerp(1.0, 1.1, smooth(k)), 540, 1000, t, 2 + 6*bump(t, 25.28))
    bg_station(ctx)
    platform(ctx, 1330)
    person(ctx, 250, 1760, 0.66, ROB, dict(look=(1, -0.2), smile=0.5, la=(30, 25), ra=(70, 40)))
    pe = dict(look=(-1, 0), smile=0.45, stache=True, la=(20, 10), ra=(60, 50))
    hatted(ctx, 760, 1780, 0.76, EDW, pe, tall=0.85)
    wavy_hair(ctx, 760, 1780, 0.76)
    tophat(ctx, 760, 1780 - 0.76*792, 0.76, EDW['hatc'], 0.85)
    if t > 22.8:  # spotlight sparkle "famous"
        for i in range(6):
            a = t*1.5 + i
            setc(ctx, (1, 0.9, 0.4, 0.6)); circle(ctx, 760 + math.cos(a)*300, 1100 + math.sin(a*1.3)*200, 10 + 4*math.sin(t*6 + i)); ctx.fill()
    tag_card(ctx, 110, 130, 860, 'ЗНАМЕНИТЫЙ АКТЁР', 'ЭДВИН БУТ', GOLD, 24.28, t, icon='Э', col2=RED)

def mask(ctx, x, y, s, happy=True, col=hexc('#FAF6EE')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-100, -90); ctx.curve_to(-60, -120, 60, -120, 100, -90); ctx.curve_to(110, 40, 60, 120, 0, 130)
    ctx.curve_to(-60, 120, -110, 40, -100, -90); ctx.close_path(); ctx.fill()
    setc(ctx, INK); ellipse(ctx, -42, -30, 26, 16); ctx.fill(); ellipse(ctx, 42, -30, 26, 16); ctx.fill()
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if happy: ctx.arc(0, 30, 50, 0.2, math.pi - 0.2)
    else: ctx.arc_negative(0, 90, 50, -0.2, -math.pi + 0.2)
    ctx.stroke(); ctx.restore()

def s8(ctx, t):  # "and now the interesting part" 26.2-28.2
    cam(ctx, lerp(1.0, 1.08, smooth((t - 26.2)/2.0)), 540, 960, t, 2)
    rays(ctx, t, base=hexc('#3A2E2A'))
    mask(ctx, 380, 900, 1.6, True); mask(ctx, 700, 960, 1.6, False, col=hexc('#E3D3B8'))
    big_card(ctx, 540, 330, 'САМОЕ ИНТЕРЕСНОЕ', 26.86, t, bg=RED, fg=WHITE, size=72)

def s9(ctx, t):  # April 1865, Ford's Theatre 28.2-33.9
    k = (t - 28.2)/5.7
    shot = t > 33.13
    cam(ctx, lerp(1.0, 1.14, smooth(k)), 540, 950, t, 2 + 18*bump(t, 33.13))
    setc(ctx, hexc('#3A1E1E')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    # red curtains
    for side in (-1, 1):
        setc(ctx, hexc('#8E2B26'))
        x0 = 540 + side*540
        ctx.move_to(x0, -400); ctx.line_to(540 + side*260, -400); ctx.curve_to(540 + side*300, 600, 540 + side*420, 1000, 540 + side*380, 1500); ctx.line_to(x0, 1500); ctx.close_path(); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-800, -60, 2700, 40); ctx.fill()
    # presidential box
    setc(ctx, hexc('#5E3F28')); ctx.rectangle(140, 1050, 800, 500); ctx.fill()
    us_flag(ctx, 180, 1100, 330, t, 0.3); us_flag(ctx, 570, 1100, 330, t + 1, 0.3)
    setc(ctx, GOLD); ctx.rectangle(140, 1040, 800, 24); ctx.fill()
    ctx.save(); ctx.rectangle(140, 500, 800, 550); ctx.clip()
    hatted(ctx, 540, 1300, 0.62, ABE, dict(beard=40, look=(1, 0) if not shot else (0, 0), smile=0.3 if not shot else 0, blink=shot), hat=None)
    ctx.restore()
    # shadow lurking at the door
    if t > 31.6 and not shot:
        a = smooth((t - 31.6)/0.8)
        setc(ctx, (0.05, 0.04, 0.05, 0.85*a)); circle(ctx, 960, 740, 90); ctx.fill(); rrect(ctx, 870, 830, 180, 260, 50); ctx.fill()
        setc(ctx, (1, 1, 1, a)); ellipse(ctx, 935, 735, 14, 16); ctx.fill(); ellipse(ctx, 985, 735, 14, 16); ctx.fill()
    tag_card(ctx, 110, 130, 860, 'АПРЕЛЬ', '1865', RED, 28.44, t, icon='!', col2=RED)
    big_card(ctx, 540, 520, 'ТЕАТР ФОРДА', 31.32, t, size=72)
    if shot:
        fl = 1 - clamp((t - 33.13)/0.25)
        setc(ctx, (1, 1, 1, fl)); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
        k2 = back_out((t - 33.13)/0.25)
        ctx.save(); ctx.translate(540, 820); ctx.scale(k2, k2); ctx.rotate(-0.08)
        setc(ctx, YELLOW)
        ctx.new_path()
        for i in range(16):
            a = i/16*2*math.pi; r = 230 if i % 2 == 0 else 140
            ctx.line_to(math.cos(a)*r*1.3, math.sin(a)*r)
        ctx.close_path(); ctx.fill()
        ctext(ctx, 0, 40, 'БАХ!', 110, RED); ctx.restore()

def s10(ctx, t):  # John Wilkes Booth — Edwin's brother 33.9-36.7
    k = (t - 33.9)/2.8
    both = t > 35.38
    cam(ctx, lerp(1.0, 1.08, smooth(k)), 540, 1000, t, 2 + 8*bump(t, 34.15))
    rays(ctx, t, base=hexc('#2E2626'), col=(0.85, 0.2, 0.18))
    jx = lerp(540, 750, smooth((t - 35.38)/0.4))
    pj = dict(look=(-0.5, 0.2), brow=-0.6, stache=True, mouth=0.05, la=(20, 10), ra=(20, -10))
    person(ctx, jx, 1760, 0.78, JWB, pj); wavy_hair(ctx, jx, 1760, 0.78)
    if both:
        a = smooth((t - 35.38)/0.4)
        ex = lerp(-200, 300, a)
        pe = dict(look=(1, 0), stache=True, brow=0.9, mouth=0.5, sweat=True, la=(20, 10), ra=(20, -10))
        person(ctx, ex, 1760, 0.78, EDW, pe); wavy_hair(ctx, ex, 1760, 0.78)
    tag_card(ctx, 110, 130, 860, 'УБИЙЦА', 'ДЖОН УИЛКС БУТ', RED, 34.15, t, icon='!', col2=RED)
    big_card(ctx, 540, 520, 'РОДНОЙ БРАТ', 35.38, t, bg=YELLOW, fg=INK, size=80, rot=-0.03)

def s11(ctx, t):  # one brother saved the son, the other killed the father 36.7-39.9
    k = (t - 36.7)/3.2
    cam(ctx, lerp(1.0, 1.06, smooth(k)), 540, 1000, t, 2 + 6*bump(t, 39.02))
    setc(ctx, hexc('#DDEBD0')); ctx.rectangle(-800, -400, 1340, 2800); ctx.fill()
    setc(ctx, hexc('#3A2424')); ctx.rectangle(540, -400, 1500, 2800); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(532, -400, 16, 2800); ctx.fill()
    pe = dict(look=(0.5, 0), stache=True, smile=0.5, la=(20, 10), ra=(20, -10))
    person(ctx, 270, 1700, 0.6, EDW, pe); wavy_hair(ctx, 270, 1700, 0.6)
    pj = dict(look=(-0.5, 0.2), stache=True, brow=-0.6, la=(20, 10), ra=(20, -10))
    person(ctx, 810, 1700, 0.6, JWB, pj); wavy_hair(ctx, 810, 1700, 0.6)
    for (cx, tin, txt, bg) in ((270, 37.11, 'СПАС', GREEN), (810, 38.78, 'УБИЛ', RED)):
        if t > tin:
            kk = back_out((t - tin)/0.3)
            ctx.save(); ctx.translate(cx, 560); ctx.scale(kk, kk)
            setc(ctx, bg); rrect(ctx, -210, -90, 420, 180, 40); ctx.fill()
            ctext(ctx, 0, 36, txt, 90, WHITE); ctx.restore()
    if t > 37.6: big_card(ctx, 270, 820, 'СЫНА', 37.6, t, size=56)
    if t > 39.27: big_card(ctx, 810, 820, 'ОТЦА', 39.27, t, size=56)

def s12(ctx, t):  # ending 39.9-41.8
    k = (t - 39.9)/1.9
    cam(ctx, lerp(1.0, 1.06, smooth(k)), 540, 1000, t, 1)
    bg_station(ctx, top=hexc('#F2B279'), bot=hexc('#F1DDB0'))
    platform(ctx, 1330)
    setc(ctx, hexc('#E8913E', 0.8)); circle(ctx, 900, 250, 110); ctx.fill()
    person(ctx, 300, 1760, 0.66, ROB, dict(look=(1, 0), smile=0.5, la=(30, 25), ra=(30, -20)))
    pe = dict(look=(-1, 0), stache=True, smile=0.5, la=(20, 10), ra=(20, -10))
    person(ctx, 760, 1780, 0.76, EDW, pe); wavy_hair(ctx, 760, 1780, 0.76)
    tophat(ctx, 760, 1780 - 0.76*792, 0.76, EDW['hatc'], 0.85)
    big_card(ctx, 540, 360, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 39.99, t, bg=RED, fg=WHITE, size=62)

SCENES = [(0.0, 6.6, s1), (6.6, 9.2, s2), (9.2, 12.2, s3), (12.2, 15.4, s4), (15.4, 19.4, s5), (19.4, 22.2, s6),
          (22.2, 26.2, s7), (26.2, 28.2, s8), (28.2, 33.9, s9), (33.9, 36.7, s10), (36.7, 39.9, s11), (39.9, DUR + 0.1, s12)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
