# ================= «Почему в самолёте закладывает уши» — scenes =================
KEYS = {'ВАТОЙ,', 'ЩЁЛК!', 'ЩЁЛК,', 'СРЕДНЕЕ', 'УХО.', 'ДАВЛЕНИЕ', 'ПЕРЕПОНКУ', 'ГЛОХНУТ.', 'СЛУХОВАЯ', 'ТРУБА.',
        'ПОВОРОТ:', 'БОЛЬНЕЕ.', 'ГЛОТАЙ,', 'ЗЕВАЙ', 'ЖУЙ.', 'ЛЕГКО,', 'НЕОХОТНО.'}
HERO = dict(top=hexc('#E8833A'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
ORANGE = hexc('#E8833A'); BLUE = hexc('#5FA8D3'); WHITE = hexc('#FAF7F0'); NAVY = hexc('#2E4A6B')
AIRC = hexc('#BFE3F2'); TUBE = hexc('#C96A80'); TUBEL = hexc('#F4AFC0'); CANAL = hexc('#A8664A'); SKIN2 = hexc('#D99A74')

def plane(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#8E99A8')); ctx.move_to(-40, 20); ctx.line_to(90, 20); ctx.line_to(-30, 190); ctx.line_to(-110, 190); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C9D2DC')); ctx.move_to(-250, -30); ctx.line_to(-200, -30); ctx.line_to(-280, -170); ctx.line_to(-330, -170); ctx.close_path(); ctx.fill()
    setc(ctx, (0.97, 0.97, 0.95)); rrect(ctx, -330, -60, 640, 120, 60); ctx.fill()
    setc(ctx, RED); ctx.rectangle(-300, 18, 560, 14); ctx.fill()
    setc(ctx, hexc('#2E4A6B')); ctx.move_to(250, -40); ctx.curve_to(285, -40, 300, -20, 304, -5); ctx.line_to(240, -5); ctx.close_path(); ctx.fill()
    setc(ctx, BLUE)
    for i in range(8): circle(ctx, -220 + i*55, -12, 13); ctx.fill()
    setc(ctx, hexc('#6E7A8A')); ctx.move_to(-10, 10); ctx.line_to(70, 10); ctx.line_to(10, -110); ctx.line_to(-40, -110); ctx.close_path(); ctx.fill()
    ctx.restore()

def sky_scene(ctx, t, climb=1):
    sky(ctx, '#4F8FD0', '#CFE6F5')
    for i in range(6):
        px = ((i*240 + 60) % 1300) - 120; py = ((i*330 + climb*t*260) % 1900) - 200
        cloud(ctx, px, py, 1.0 + 0.3*(i % 2), (1, 1, 1, 0.8))

def seat(ctx, x, y):
    setc(ctx, hexc('#2F5AA8')); rrect(ctx, x - 230, y - 760, 460, 900, 90); ctx.fill()
    setc(ctx, hexc('#3B6BC0')); rrect(ctx, x - 200, y - 820, 400, 150, 60); ctx.fill()

def cotton(ctx, x, y, r, k):
    if k <= 0: return
    setc(ctx, (1, 1, 1, 0.95))
    for dx, dy, rr in ((0, 0, 1), (-0.6, -0.5, 0.7), (0.6, -0.4, 0.75), (0.1, 0.6, 0.7)):
        circle(ctx, x + dx*r*k, y + dy*r*k, rr*r*k); ctx.fill()

def gauge(ctx, x, y, r, val, title='ДАВЛЕНИЕ'):
    setc(ctx, (0, 0, 0, 0.25)); circle(ctx, x + 8, y + 12, r); ctx.fill()
    setc(ctx, WHITE); circle(ctx, x, y, r); ctx.fill()
    ctx.set_line_width(26)
    for a0, a1, c in ((math.pi*0.8, math.pi*1.25, RED), (math.pi*1.25, math.pi*1.75, YELLOW), (math.pi*1.75, math.pi*2.2, GREEN)):
        setc(ctx, c); ctx.new_path(); ctx.arc(x, y, r*0.72, a0, a1); ctx.stroke()
    a = math.pi*0.8 + val*math.pi*1.4
    setc(ctx, hexc('#222222')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a)*r*0.62, y + math.sin(a)*r*0.62); ctx.stroke()
    circle(ctx, x, y, 20); ctx.fill()
    mtext(ctx, title, x, y + r*0.55, 34, NAVY)

def air_buddy(ctx, x, y, r, t, mood='smile'):
    wob = 1 + 0.04*math.sin(t*6)
    setc(ctx, (1, 1, 1, 0.92)); circle(ctx, x, y, r*wob); ctx.fill()
    setc(ctx, (1, 1, 1, 1)); circle(ctx, x - r*0.4, y - r*0.42, r*0.14); ctx.fill()
    for sd in (-1, 1):
        setc(ctx, hexc('#141414')); circle(ctx, x + sd*r*0.3, y - r*0.08, r*0.1); ctx.fill()
    setc(ctx, hexc('#5a1a1a'))
    if mood == 'smile':
        ctx.new_path(); ctx.arc(x, y + r*0.15, r*0.25, 0.15*math.pi, 0.85*math.pi); ctx.set_line_width(r*0.08); ctx.stroke()
    elif mood == 'strain':
        ellipse(ctx, x, y + r*0.3, r*0.18, r*0.08); ctx.fill()
        setc(ctx, hexc('#F08A80', 0.6)); circle(ctx, x - r*0.55, y + r*0.15, r*0.14); ctx.fill(); circle(ctx, x + r*0.55, y + r*0.15, r*0.14); ctx.fill()
    else:
        ellipse(ctx, x, y + r*0.3, r*0.14, r*0.16); ctx.fill()

TUBE_PTS = [(640, 1000), (700, 1120), (800, 1230), (900, 1310)]
def tube_path(ctx):
    p = TUBE_PTS; ctx.new_path(); ctx.move_to(*p[0]); ctx.curve_to(p[1][0], p[1][1], p[2][0], p[2][1], p[3][0], p[3][1])

def bez(u):
    p = TUBE_PTS; m = 1 - u
    return (m**3*p[0][0] + 3*m*m*u*p[1][0] + 3*m*u*u*p[2][0] + u**3*p[3][0], m**3*p[0][1] + 3*m*m*u*p[1][1] + 3*m*u*u*p[2][1] + u**3*p[3][1])

def ear_scene(ctx, t, bulge=0.0, opn=0.0, glow=0.0, waves_a=1.0, buddy=0.0, mood='smile', flow=0.0, block=0.0):
    """side cut of the ear. bulge>0: eardrum bows outward (to the canal), <0: inward"""
    bg_lab(ctx, '#3B3350', '#2A2438')
    setc(ctx, SKIN); rrect(ctx, -100, 420, 1300, 1000, 140); ctx.fill()
    setc(ctx, SKIN2); ellipse(ctx, 70, 850, 110, 260); ctx.fill(); setc(ctx, SKIN); ellipse(ctx, 95, 850, 60, 190); ctx.fill()
    setc(ctx, CANAL); rrect(ctx, 60, 790, 400, 120, 50); ctx.fill()
    # throat
    setc(ctx, TUBE); rrect(ctx, 800, 1240, 250, 170, 50); ctx.fill()
    # cochlea
    setc(ctx, hexc('#F4BE3C', 0.9)); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path()
    for i in range(60):
        a = i*0.18; rr = 70 - i*0.95; ctx.line_to(880 + math.cos(a)*rr, 760 + math.sin(a)*rr)
    ctx.stroke()
    # middle ear room
    setc(ctx, AIRC); ellipse(ctx, 590, 850, 150, 175); ctx.fill()
    # tube
    tube_path(ctx); setc(ctx, TUBE); ctx.set_line_width(30 + 40*opn); ctx.stroke()
    if opn > 0.05:
        tube_path(ctx); setc(ctx, AIRC); ctx.set_line_width(36*opn); ctx.stroke()
    if glow > 0:
        tube_path(ctx); setc(ctx, YELLOW[:3] + (0.45*glow*(0.6 + 0.4*math.sin(t*8)),)); ctx.set_line_width(90); ctx.stroke()
    if flow > 0:
        for i in range(4):
            u = ((t*0.9 + i/4) % 1.0)
            x, y = bez(u); bubble(ctx, x, y, 18, flow)
    if block > 0:
        for i in range(3):
            u = 1 - ((t*0.7 + i/3) % 0.45)
            x, y = bez(u); bubble(ctx, x, y, 18, block)
    mtext(ctx, 'ГОРЛО', 925, 1392, 34, WHITE)
    # eardrum
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); setc(ctx, hexc('#E85A6B')); ctx.set_line_width(18)
    ctx.new_path(); ctx.move_to(450, 740); ctx.curve_to(450 - bulge*110, 800, 450 - bulge*110, 900, 450, 960); ctx.stroke()
    if buddy > 0: air_buddy(ctx, 600, 850, 70*buddy*(1 + 0.35*max(0, bulge)), t, mood)
    if waves_a > 0:
        waves(ctx, 120, 850, t, waves_a, YELLOW, 3, 40)

def s1(ctx, t):
    tc = T('щёлк') - 0.05; cam(ctx, 1.02 + 0.03*t, 540, 960, t, 3 if t < tc else 0)
    sky_scene(ctx, t)
    plane(ctx, 540, 300, 0.9, -0.28)
    seat(ctx, 540, 1410)
    covered = t > T('уши') - 0.1 and t < tc + 0.2
    pose = dict(la=(120, 109), ra=(120, 109), brow=0.7, mouth=0.3) if covered else dict(smile=0.6 if t > tc else 0, brow=0 if t > tc else 0.4, mouth=0.2)
    person(ctx, 540, 1410, 0.9, HERO, pose)
    hx, hy = head_c(540, 1410, 0.9)
    k = popin(t, T('ватой') - 0.1) if t < tc else 0
    cotton(ctx, hx - 150, hy, 46, k); cotton(ctx, hx + 150, hy, 46, k)
    burst(ctx, 820, 760, 0.6, tc, t, 'ЩЁЛК!', YELLOW, 1.2, 110)
    if t > T('что') - 0.1:
        label(ctx, 540, 590, 'ЧТО ЭТО БЫЛО?', RED, T('что') - 0.1, t, 60)

def s2(ctx, t):
    t0 = SC[1]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t)
    ear_scene(ctx, t, buddy=popin(t, T('воздухом') - 0.1), waves_a=0.9)
    label(ctx, 300, 560, 'ПЕРЕПОНКА', RED, T('барабанной') - 0.1, t, 50, 450, 760)
    label(ctx, 640, 300, 'СРЕДНЕЕ УХО', NAVY, T('среднее') - 0.1, t, 60, 600, 680)

def s3(ctx, t):
    t0 = SC[2]; cam(ctx, 1.0 + 0.012*(t - t0), 540, 960, t)
    sky_scene(ctx, t, 2)
    plane(ctx, 560, 560 - 80*(t - t0), 1.1, -0.3)
    tp = T('давление') - 0.1; v = 0.85 - 0.6*smooth((t - tp)/1.2)
    gauge(ctx, 540, 1120, 220, v)
    if t > tp + 0.6: arrow(ctx, 860, 1000, 860, 1260, RED, 22, smooth((t - tp - 0.6)/0.3))
    label(ctx, 540, 260, 'НАБОР ВЫСОТЫ', NAVY, t0 + 0.1, t, 60)

def s4(ctx, t):
    t0 = SC[3]; tb = T('выгибает') - 0.1; tg = T('звуки') - 0.1
    b = smooth((t - tb)/1.0); cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t, 2*b)
    ear_scene(ctx, t, bulge=b, buddy=1.0, mood='strain' if t > tb else 'smile', waves_a=1 - 0.8*smooth((t - tg)/0.5))
    if t > T('давит') - 0.1:
        a = smooth((t - T('давит') + 0.1)/0.3)
        for dy in (-60, 60): arrow(ctx, 560, 850 + dy, 470, 850 + dy, RED, 16, a)
    if t > tg: xcross(ctx, 230, 650, 0.9, popin(t, tg))
    label(ctx, 540, 300, 'ВОЗДУХ ВНУТРИ ДАВИТ', NAVY, t0 + 0.1, t, 54) if t < tg else label(ctx, 540, 300, 'ЗВУКИ ГЛОХНУТ', RED, tg, t, 62)

def s5(ctx, t):
    t0 = SC[4]; to = T('приоткрывается') - 0.1; tc = T('щёлк', 1) - 0.1
    opn = smooth((t - to)/0.6); b = 1 - smooth((t - to - 0.4)/(tc - to - 0.3))
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    ear_scene(ctx, t, bulge=b, opn=opn, glow=smooth((t - T('трубочка') + 0.1)/0.3)*(1 - opn), buddy=1.0,
              mood='smile' if t > tc else 'strain', flow=opn*(1 - smooth((t - tc)/0.5)), waves_a=0.2 + 0.8*smooth((t - tc)/0.4))
    burst(ctx, 300, 640, 0.75, tc, t, 'ЩЁЛК!', YELLOW, 1.0, 110)
    if t < T('давление', 1) - 0.1:
        label(ctx, 660, 300, 'СЛУХОВАЯ ТРУБА', NAVY, T('слуховая') - 0.1, t, 56, 775, 1195)
    else:
        label(ctx, 540, 300, 'ДАВЛЕНИЕ РАВНО', GREEN, T('давление', 1) - 0.1, t, 62)
        check(ctx, 900, 560, 0.8, popin(t, T('сравнялось') - 0.1))

def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.02 + 0.015*(t - t0), 540, 960, t, 2)
    sky_scene(ctx, t, -1)
    plane(ctx, 560, 250 + 40*(t - t0), 0.85, 0.25)
    seat(ctx, 540, 1410)
    hurt = t > T('больнее') - 0.15
    person(ctx, 540, 1410, 0.9, HERO, dict(la=(120, 109), ra=(120, 109), brow=1.0, mouth=0.6) if hurt else dict(brow=0.5, mouth=0.3, look=(0.5, -0.5)))
    pop_card(ctx, 540, 560, 560, 150, T('поворот') - 0.1, t, 'ПОВОРОТ!', RED)
    if hurt:
        hx, hy = head_c(540, 1410, 0.9)
        for sd in (-1, 1): needle_star(ctx, hx + sd*190, hy - 60, 46*popin(t, T('больнее') - 0.1), 1.0, RED)

def s7(ctx, t):
    t0 = SC[6]; tv = T('впускать') - 0.1
    cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t)
    ear_scene(ctx, t, bulge=-0.9*smooth((t - tv)/1.0), opn=0.0 if t > tv else 0.6*smooth((t - t0)/0.4), buddy=1.0,
              mood='strain' if t > tv else 'smile', flow=0.0 if t > tv else 1.0, block=smooth((t - tv)/0.3), waves_a=0.3)
    if t > tv - 0.1:
        a = smooth((t - tv)/0.3)
        for dy in (-60, 60): arrow(ctx, 330, 850 + dy, 425, 850 + dy, RED, 16, a)
    label(ctx, 300, 300, 'ВЫПУСК', GREEN, t0 + 0.1, t, 54); check(ctx, 300, 450, 0.6, popin(t, T('легко') - 0.1))
    label(ctx, 780, 300, 'ВПУСК', RED, tv, t, 54); xcross(ctx, 780, 450, 0.8, popin(t, T('неохотно') - 0.1))

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    bg_lab(ctx, '#2E4A6B', '#1E2E45')
    tg, tz, tj = T('глотай') - 0.1, T('зевай') - 0.1, T('жуй') - 0.1
    yawn = smooth((t - tz)/0.3)*(1 - smooth((t - tj)/0.3))
    chew = 0.5 + 0.5*math.sin((t - tj)*14) if t > tj else 0.2
    person(ctx, 540, 1420, 0.85, HERO, dict(yawn=yawn, mouth=chew, smile=0.0, brow=0.2))
    for i, (tt, txt) in enumerate(((tg, 'ГЛОТАЙ'), (tz, 'ЗЕВАЙ'), (tj, 'ЖУЙ'))):
        x = 190 + i*350; pop_card(ctx, x, 300, 310, 130, tt, t, txt, NAVY, size1=52)
        check(ctx, x, 440, 0.5, popin(t, T('откроют') - 0.1 + i*0.12))
    if t > T('мышцы') - 0.1: label(ctx, 540, 1000 - 380, 'ТРУБОЧКА ОТКРЫВАЕТСЯ', GREEN, T('мышцы') - 0.1, t, 46)

def s9(ctx, t):
    t0 = SC[8]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 960, t)
    sky_scene(ctx, t, 0.5)
    plane(ctx, 560, 470, 0.7, 0.0)
    seat(ctx, 540, 1410)
    person(ctx, 540, 1410, 0.9, HERO, dict(smile=0.8, brow=0.2, la=(20, 10), ra=(150, 40)))
    label(ctx, 540, 190, 'А У ТЕБЯ ЗАКЛАДЫВАЕТ?', RED, t0 + 0.05, t, 54); label(ctx, 540, 310, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('за'), T('самолёт', 1), T('а', 1), T('спасает'), T('а', 2), T('выпускать'), T('поэтому'), T('а', 4))]
DUR = round(WORDS[-1]['end'] + 1.3, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9))]
