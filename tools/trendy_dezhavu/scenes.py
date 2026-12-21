# ================= «Почему бывает дежавю» — scenes =================
KEYS = {'БЫЛО.', 'ДЕЖАВЮ,', 'ДЕЖАВЮ', 'ДЕЖАВЮ?', 'ДВУМ', 'ТРЁХ.', '2012', 'ВИРТУАЛЬНЫМ', 'ЗАБЫЛ.', 'ЗНАКОМО!', 'ПОВОРОТ.', 'ЛАБОРАТОРИИ.',
        'СОН', 'ПАМЯТЬ,', 'ОШИБКИ.', 'СБОЙ,', 'ПРОВЕРКА,', 'ФАЛЬШИВОЕ', 'КОММЕНТАРИЯХ.'}
HERO = dict(top=hexc('#4FA36B'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
SCI = dict(top=hexc('#F2EFE8'), pants=hexc('#3A3F4B'), shoes=hexc('#151515'), shirt=hexc('#5E7F9C'), tie=hexc('#2F3A4F'), hair=hexc('#9A968E'))
GLOW = hexc('#FFE9A8'); SALT = hexc('#0065BD')

def dash_line(ctx, x0, y0, x1, y1, col, w=10, d=26, a=1.0):
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(w); ctx.set_dash([d, d*0.7]); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke(); ctx.set_dash([])

def sofa(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); dk = tuple(c*0.78 for c in col[:3])
    setc(ctx, dk); rrect(ctx, -190, -230, 380, 150, 50); ctx.fill()
    setc(ctx, col); rrect(ctx, -200, -120, 400, 110, 40); ctx.fill()
    for sd in (-1, 1): setc(ctx, dk); rrect(ctx, sd*200 - 45, -170, 90, 160, 40); ctx.fill()
    setc(ctx, hexc('#2A1E18')); ctx.rectangle(-170, -12, 26, 16); ctx.fill(); ctx.rectangle(144, -12, 26, 16); ctx.fill(); ctx.restore()

def lamp(ctx, x, y, s, t, on=1.0, col=YELLOW):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if on > 0:
        g = cairo.RadialGradient(0, -430, 0, 0, -430, 330); g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.55*on); g.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
        ctx.set_source(g); circle(ctx, 0, -430, 330); ctx.fill()
    setc(ctx, hexc('#2A2A30')); rrect(ctx, -8, -420, 16, 420, 8); ctx.fill(); ellipse(ctx, 0, -4, 70, 16); ctx.fill()
    setc(ctx, col); ctx.move_to(-95, -400); ctx.line_to(95, -400); ctx.line_to(60, -520); ctx.line_to(-60, -520); ctx.close_path(); ctx.fill(); ctx.restore()

def plant(ctx, x, y, s, col=hexc('#2F7F56')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, col)
    for a in (-0.9, -0.45, 0.0, 0.45, 0.9):
        ctx.save(); ctx.translate(0, -120); ctx.rotate(a); ellipse(ctx, 0, -90, 34, 95); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#B5654A')); ctx.move_to(-70, -130); ctx.line_to(70, -130); ctx.line_to(50, 0); ctx.line_to(-50, 0); ctx.close_path(); ctx.fill(); ctx.restore()

def picture(ctx, x, y, s, col=hexc('#5FA8D3')):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, hexc('#C9A46A')); rrect(ctx, -110, -80, 220, 160, 10); ctx.fill(); setc(ctx, col); ctx.rectangle(-92, -62, 184, 124); ctx.fill()
    setc(ctx, hexc('#F49B4A')); circle(ctx, 40, -20, 22); ctx.fill(); setc(ctx, hexc('#2F7F56')); ctx.move_to(-92, 62); ctx.line_to(-30, -10); ctx.line_to(30, 62); ctx.close_path(); ctx.fill(); ctx.restore()

def door(ctx, x, y, s, k):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, hexc('#2A1E18')); ctx.rectangle(-120, -560, 240, 560); ctx.fill()
    w = 240*(1 - 0.75*k); setc(ctx, hexc('#9A6A44')); ctx.rectangle(-120, -560, w, 560); ctx.fill(); setc(ctx, YELLOW); circle(ctx, -120 + w - 28, -280, 14); ctx.fill(); ctx.restore()

PAL_A = dict(wall='#6E5A8E', floor='#4A3A5C', sofa=hexc('#D9483B'), shade=YELLOW, plant=hexc('#2F7F56'), pic=hexc('#5FA8D3'))
PAL_B = dict(wall='#3F7F86', floor='#7E5236', sofa=hexc('#E8833A'), shade=hexc('#F4F1E8'), plant=hexc('#4FA36B'), pic=hexc('#E88CA0'))

def big_room(ctx, t, pal=PAL_A, doork=0.0):
    setc(ctx, hexc(pal['wall'])); ctx.paint(); setc(ctx, (1, 1, 1, 0.05))
    for i in range(-3, 10): ctx.rectangle(i*170, -400, 60, 1800); ctx.fill()
    setc(ctx, hexc(pal['floor'])); ctx.rectangle(-900, 1330, 2900, 1200); ctx.fill(); setc(ctx, (1, 1, 1, 0.14)); ctx.rectangle(-900, 1312, 2900, 18); ctx.fill()
    door(ctx, 130, 1330, 1.0, doork); picture(ctx, 640, 640, 1.0, pal['pic']); lamp(ctx, 940, 1330, 1.25, t, 1.0, pal['shade']); sofa(ctx, 620, 1330, 0.95, pal['sofa']); plant(ctx, 360, 1330, 0.9, pal['plant'])

def mini_room(ctx, cx, cy, w, h, t, pal, a=1.0, sepia=0.0):
    """framed panel with the same layout: picture, sofa, plant, lamp"""
    ctx.save(); setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, cx - w/2 + 10, cy - h/2 + 14, w, h, 40); ctx.fill(); setc(ctx, WHITE); rrect(ctx, cx - w/2 - 14, cy - h/2 - 14, w + 28, h + 28, 46); ctx.fill()
    rrect(ctx, cx - w/2, cy - h/2, w, h, 34); ctx.clip(); ctx.push_group()
    setc(ctx, hexc(pal['wall'])); ctx.paint(); fy = cy + h/2 - 70; setc(ctx, hexc(pal['floor'])); ctx.rectangle(cx - w/2, fy, w, 200); ctx.fill()
    s = h/760; picture(ctx, cx, fy - 430*s, s, pal['pic']); lamp(ctx, cx + w*0.36, fy, 1.15*s, t, 1.0, pal['shade']); sofa(ctx, cx, fy, 0.85*s, pal['sofa']); plant(ctx, cx - w*0.36, fy, 0.85*s, pal['plant'])
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if sepia > 0: setc(ctx, hexc('#C9A46A')[:3] + (0.45*sepia,)); ctx.paint(); setc(ctx, (0.1, 0.08, 0.06, 0.25*sepia)); ctx.paint()
    ctx.restore()

def swirl(ctx, x, y, t, r=70, a=1.0, col=YELLOW):
    for i in range(3):
        ang = t*3 + i*2*math.pi/3; px, py = x + r*math.cos(ang), y + r*0.35*math.sin(ang); setc(ctx, col[:3] + (a,)); star(ctx, px, py, 22)

def star(ctx, x, y, r):
    ctx.new_path()
    for i in range(10): rr = r if i % 2 == 0 else r*0.45; an = -math.pi/2 + i*math.pi/5; ctx.line_to(x + rr*math.cos(an), y + rr*math.sin(an))
    ctx.close_path(); ctx.fill()

def s1(ctx, t):
    tb = T('было') - 0.1; cam(ctx, 1.0 + 0.012*t, 540, 900, t); big_room(ctx, t, PAL_A, smooth(t/0.5))
    u = smooth((t - 0.15)/1.2); x = lerp(150, 430, u); bob = 14*abs(math.sin(t*9))*(1 - smooth((t - 1.2)/0.2))
    on = t > tb; look = (0.9*math.sin(t*3), 0) if T('чувство') - 0.1 < t < tb else ((0, -0.2) if on else (0.8, 0))
    person(ctx, x, 1400 - bob, 0.92, HERO, dict(look=look, brow=1.0 if on else 0.3, mouth=0.7 if on else 0.0, la=(20, 10), ra=(20, -10)))
    if on: swirl(ctx, x, 1400 - 0.92*800, t, 120, 1.0)
    label(ctx, 540, 300, 'ЗАХОДИШЬ В КОМНАТУ…', NAVY, 0.15, t, 60) if not on else label(ctx, 540, 300, 'ЭТО УЖЕ БЫЛО?!', RED, tb, t, 80)

def speech(ctx, x, y, s, k, a=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k); setc(ctx, WHITE[:3] + (a,)); rrect(ctx, -110, -70, 220, 120, 40); ctx.fill(); ctx.move_to(-40, 40); ctx.line_to(-70, 95); ctx.line_to(0, 45); ctx.fill()
    setc(ctx, hexc('#2E4A6B')[:3] + (a,))
    for i, ww in enumerate((150, 110)): rrect(ctx, -75, -40 + i*44, ww, 22, 11); ctx.fill()
    ctx.restore()

def s2(ctx, t):
    t0 = SC[1]; ts = T('свет') - 0.1; tw = T('слова') - 0.1; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#3B3350', '#2A2438')
    mini_room(ctx, 540, 650, 820, 420, t, PAL_A); mini_room(ctx, 540, 1150, 820, 420, t, PAL_A, sepia=1.0)
    for cy, sep in ((650, 0), (1150, 1)):
        person(ctx, 400, cy + 170, 0.33, HERO, dict(look=(0.6, 0), smile=0.5)); speech(ctx, 500, cy - 60, 0.75, popin(t, tw))
        if t > ts:
            g = 0.5 + 0.5*math.sin((t - ts)*8); setc(ctx, YELLOW[:3] + (0.35*g,)); circle(ctx, 540 + 820*0.36, cy - 80, 90); ctx.fill()
    label(ctx, 200, 455, 'СЕЙЧАС', NAVY, t0 + 0.05, t, 40); label(ctx, 230, 955, 'КОГДА-ТО?', hexc('#8A5A35'), t0 + 0.2, t, 40)
    label(ctx, 540, 260, 'ТОТ ЖЕ СВЕТ', RED, ts, t, 70) if t < tw else label(ctx, 540, 260, 'ТЕ ЖЕ СЛОВА', RED, tw, t, 70)

def bust(ctx, x, y, s, outfit, pose):
    ctx.save(); ctx.rectangle(-900, -900, 2900, y + 5 + 900); ctx.clip(); person(ctx, x, y + 330*s, s, outfit, pose); ctx.restore()

def s3(ctx, t):
    t0 = SC[2]; td = T('двум') - 0.1; tt = T('трёх') - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); sky(ctx, '#E8A85A', '#B5523F', -400, 2000)
    k = popin(t, t0 + 0.1)
    if k > 0:
        ctx.save(); ctx.translate(540, 560); ctx.scale(k, k); ctx.rotate(-0.04); setc(ctx, (0, 0, 0, 0.2)); rrect(ctx, -390, -110, 800, 240, 60); ctx.fill(); setc(ctx, WHITE); rrect(ctx, -400, -125, 800, 240, 60); ctx.fill()
        mtext(ctx, 'ДЕЖАВЮ', 0, 48, 150, RED); ctx.restore()
    outfits = (HERO, dict(top=hexc('#5FA8D3'), pants=NAVY, shoes=DARK, hair=hexc('#5A3A22')), dict(top=hexc('#B5654A'), pants=NAVY, shoes=DARK, hair=DARK))
    for i, (x, o) in enumerate(zip((230, 540, 850), outfits)):
        lit = i < 2 and t > td + i*0.15
        bust(ctx, x, 1380, 0.62, o, dict(look=(0, -0.3) if lit else (0.3*math.sin(t*2 + i), 0), brow=1.0 if lit else 0.0, mouth=0.6 if lit else 0.0, smile=0.0))
        if lit:
            kk = popin(t, td + i*0.15); ctx.save(); ctx.translate(x, 880); ctx.scale(kk, kk); setc(ctx, YELLOW); circle(ctx, 0, 0, 62); ctx.fill(); mtext(ctx, '!', 0, 30, 90, DARK); ctx.restore()
    label(ctx, 540, 300, 'ДВОЕ ИЗ ТРЁХ', NAVY, tt, t, 76)

def headset(ctx, x, y, s):
    """VR goggles over the eyes of person() at feet (x,y), scale s"""
    ctx.save(); ctx.translate(x, y - 260*s); ctx.scale(s, s); setc(ctx, hexc('#1E1E26')); rrect(ctx, -170, -470, 340, 120, 40); ctx.fill()
    setc(ctx, hexc('#56B4DE')); rrect(ctx, -140, -450, 280, 26, 13); ctx.fill(); setc(ctx, hexc('#1E1E26')); ctx.rectangle(-185, -440, 20, 40); ctx.fill(); ctx.rectangle(165, -440, 20, 40); ctx.fill(); ctx.restore()

def vr_grid(ctx, t, col=hexc('#56B4DE')):
    sky(ctx, '#1B1840', '#2E2A6B', -400, 2400); hy = 980
    setc(ctx, col[:3] + (0.6,)); ctx.set_line_width(5)
    for i in range(-12, 13): ctx.move_to(540 + i*40, hy); ctx.line_to(540 + i*260, 2200); ctx.stroke()
    for j in range(12): yy = hy + (2200 - hy)*((j + (t*0.6 % 1))/12)**2; ctx.move_to(-400, yy); ctx.line_to(1500, yy); ctx.stroke()
    for i in range(-3, 4): ctx.move_to(540 + i*130, -400); ctx.line_to(540 + i*130, hy); ctx.stroke()
    ctx.move_to(-400, hy); ctx.line_to(1500, hy); ctx.stroke()

def s4(ctx, t):
    t0 = SC[3]; ty = T('2012') - 0.1; tv = T('виртуальным') - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); vr_grid(ctx, t)
    for i, (x, y, s, c) in enumerate(((240, 900, 0.45, PAL_A['sofa']), (840, 880, 0.4, PAL_B['sofa']))):
        k = popin(t, tv + i*0.2)
        if k > 0: ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, -y); sofa(ctx, x, y, s, c); ctx.restore()
    if t > tv: lamp(ctx, 760, 900, 0.5, t, popin(t, tv + 0.3)*0.8, YELLOW) if popin(t, tv + 0.3) > 0 else None
    sw = 0.25*math.sin(t*1.6); person(ctx, 540, 1420, 0.95, HERO, dict(la=(60, -40), ra=(60, 40), mouth=0.5, bow=0.04*math.sin(t*1.6))); headset(ctx, 540, 1420, 0.95)
    label(ctx, 540, 300, 'ГОД 2012', NAVY, t0 + 0.6, t, 76) if t < tv else label(ctx, 540, 300, 'ВИРТУАЛЬНЫЕ КОМНАТЫ', RED, tv, t, 58)

def s5(ctx, t):
    t0 = SC[4]; tf = T('забыл') - 0.1; tl = T('стояли') - 0.1; cam(ctx, 1.0 + 0.008*(t - t0), 540, 900, t); bg_lab(ctx, '#2F7F86', '#1E4A55')
    fade = 1 - 0.55*smooth((t - tf)/0.5)
    mini_room(ctx, 540, 640, 760, 400, t, PAL_A, fade, sepia=1.0); mini_room(ctx, 540, 1160, 760, 400, t, PAL_B, 1.0)
    if t > tf:
        k = popin(t, tf); ctx.save(); ctx.translate(540, 640); ctx.scale(k, k); setc(ctx, (0.15, 0.1, 0.1, 0.75)); circle(ctx, 0, 0, 90); ctx.fill(); mtext(ctx, '?', 0, 40, 130, YELLOW); ctx.restore()
    if t > tl:
        s = 400/760; fyA = 640 + 200 - 70; fyB = 1160 + 200 - 70; a = smooth((t - tl)/0.4)
        for dx, dyA in ((0, -60*s), (-760*0.36, -90*s), (760*0.36, -440*s)):
            dash_line(ctx, 540 + dx, fyA + dyA, 540 + dx, fyB - 400 + dyA + 140, YELLOW, 10, 22, a)
    label(ctx, 220, 425, 'ВИДЕЛ', NAVY, t0 + 0.1, t, 40); label(ctx, 860, 945, 'НОВАЯ', RED, t0 + 0.4, t, 40)
    label(ctx, 540, 260, 'ТА ЖЕ РАССТАНОВКА', RED, tl, t, 60) if t > tl else label(ctx, 540, 260, 'ПОХОЖИЕ КОМНАТЫ', NAVY, t0 + 0.1, t, 60)

def s6(ctx, t):
    t0 = SC[5]; tz = T('знакомо', 1) - 0.1; tq = T('откуда', 1) - 0.1; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t, shake=6 if tz < t < tz + 0.6 else 0); bg_lab(ctx, '#B5654A', '#6E3548')
    wob = 0.05*math.sin(t*14) if t > tq else 0; ctx.save(); ctx.translate(540, 960); ctx.rotate(wob); brain(ctx, 0, 0, 2.3, t); ctx.restore()
    k = popin(t, tz)
    if k > 0:
        ctx.save(); ctx.translate(540, 560); ctx.scale(k, k); setc(ctx, YELLOW); n = 14; ctx.new_path()
        for i in range(2*n): r = 230 if i % 2 == 0 else 180; a = i*math.pi/n; ctx.line_to(r*math.cos(a), 0.55*r*math.sin(a))
        ctx.close_path(); ctx.fill(); mtext(ctx, 'ЗНАКОМО!', 0, 26, 74, DARK); ctx.restore()
    if t > tq:
        for i in range(5):
            a = (t - tq)*1.5 + i*2*math.pi/5; x, y = 540 + 430*math.cos(a), 1000 + 300*math.sin(a); kk = popin(t, tq + i*0.08); mtext(ctx, '?', x, y + 40*kk, 120*kk, WHITE)
    label(ctx, 540, 280, 'А ОТКУДА?', NAVY, tq, t, 80)

def s7(ctx, t):
    t0 = SC[6]; cam(ctx, 1.0 + 0.05*(t - t0), 540, 900, t); sky(ctx, '#B5452F', '#F0A050', -400, 2300); burst(ctx, 540, 860, 1.75, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=5, size=90)

def saltire(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, WHITE); rrect(ctx, -110, -76, 220, 152, 10); ctx.fill(); ctx.save(); ctx.rectangle(-100, -66, 200, 132); ctx.clip(); setc(ctx, SALT); ctx.paint()
    setc(ctx, WHITE); ctx.set_line_width(26); ctx.move_to(-100, -66); ctx.line_to(100, 66); ctx.stroke(); ctx.move_to(100, -66); ctx.line_to(-100, 66); ctx.stroke(); ctx.restore(); ctx.restore()

def clipboard(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); setc(ctx, hexc('#8A5A35')); rrect(ctx, -70, -95, 140, 190, 14); ctx.fill(); setc(ctx, WHITE); ctx.rectangle(-55, -75, 110, 155); ctx.fill()
    setc(ctx, GREY)
    for i in range(4): ctx.rectangle(-42, -55 + i*34, 84, 12); ctx.fill()
    ctx.restore()

def s8(ctx, t):
    t0 = SC[7]; tl = T('лаборатории') - 0.1; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#4A5F9A', '#2A2F5C')
    setc(ctx, hexc('#1E2440')); ctx.rectangle(-900, 1340, 2900, 1200); ctx.fill(); setc(ctx, hexc('#C9D3E0')); rrect(ctx, 80, 1080, 360, 40, 12); ctx.fill()
    for i, c in enumerate((hexc('#4FA36B'), hexc('#5FA8D3'), RED)):
        x = 140 + i*110; setc(ctx, c[:3] + (0.85,)); rrect(ctx, x - 28, 960 + 20*math.sin(t*3 + i), 56, 120 - 20*math.sin(t*3 + i), 20); ctx.fill(); setc(ctx, WHITE[:3] + (0.6,)); rrect(ctx, x - 32, 940, 64, 140, 26); ctx.set_line_width(6); ctx.stroke()
    person(ctx, 770, 1420, 0.9, SCI, dict(la=(20, 10), ra=(20, -10), look=(-0.6, 0), smile=0.5))
    person(ctx, 320, 1420, 0.78, HERO, dict(look=(0.7, 0), brow=0.5, mouth=0.3))
    k = popin(t, t0 + 0.1)
    if k > 0: saltire(ctx, 540, 520, 1.3*k)
    label(ctx, 540, 300, 'ШОТЛАНДИЯ', NAVY, t0 + 0.1, t, 76) if t < tl else label(ctx, 540, 300, 'ДЕЖАВЮ В ЛАБОРАТОРИИ', RED, tl, t, 56)

def card(ctx, x, y, s, k, txt, icon, a=1.0, col=WHITE, txtc=NAVY, dashed=False):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s*k, s*k)
    if dashed:
        setc(ctx, (1, 1, 1, 0.12*a)); rrect(ctx, -150, -170, 300, 340, 40); ctx.fill(); setc(ctx, (1, 1, 1, 0.8*a)); ctx.set_line_width(10); ctx.set_dash([28, 18]); rrect(ctx, -150, -170, 300, 340, 40); ctx.stroke(); ctx.set_dash([])
    else:
        setc(ctx, (0, 0, 0, 0.22*a)); rrect(ctx, -142, -158, 300, 340, 40); ctx.fill(); setc(ctx, col[:3] + (a,)); rrect(ctx, -150, -170, 300, 340, 40); ctx.fill()
    icon(); sz = _fit(txt, 52, 270); mtext(ctx, txt, 0, 130, sz, txtc[:3] + (a,)); ctx.restore()

def ic_pillow():
    setc(ctx_g[0], hexc('#BFD7EA')); rrect(ctx_g[0], -95, -110, 190, 120, 50); ctx_g[0].fill(); setc(ctx_g[0], hexc('#9CBCD6')); rrect(ctx_g[0], -60, -70, 120, 14, 7); ctx_g[0].fill()
def ic_bed():
    c = ctx_g[0]; setc(c, hexc('#8A5A35')); rrect(c, -110, -140, 30, 170, 10); c.fill(); setc(c, hexc('#5FA8D3')); rrect(c, -85, -60, 190, 60, 16); c.fill(); setc(c, WHITE); rrect(c, -80, -95, 70, 40, 18); c.fill(); setc(c, hexc('#8A5A35')); rrect(c, -110, 0, 220, 22, 8); c.fill()
def ic_moon():
    c = ctx_g[0]; setc(c, hexc('#2E2A6B')); circle(c, 0, -50, 85); c.fill(); setc(c, YELLOW); circle(c, -10, -50, 55); c.fill(); setc(c, hexc('#2E2A6B')); circle(c, 18, -66, 48); c.fill(); setc(c, WHITE); star(c, 45, -95, 10)
def ic_zzz():
    c = ctx_g[0]; mtext(c, 'Z', -40, -20, 90, YELLOW); mtext(c, 'z', 30, -60, 66, YELLOW); mtext(c, 'z', 70, -100, 44, YELLOW)
ctx_g = [None]

def s9(ctx, t):
    t0 = SC[8]; cam(ctx, 1.0 + 0.008*(t - t0), 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650'); ctx_g[0] = ctx
    for i, (w, ic) in enumerate((('подушка', ic_pillow), ('кровать', ic_bed), ('ночь', ic_moon))):
        ti = T(w) - 0.12; x = (200, 540, 880)[i]; card(ctx, x, 900 + 18*math.sin(t*2 + i), 0.95, popin(t, ti), w.upper(), ic)
    person(ctx, 540, 1430, 0.42, HERO, dict(look=(0, -0.6), brow=0.4))
    label(ctx, 540, 300, 'СЛОВА ПРО СОН', NAVY, t0 + 0.1, t, 72)

def s10(ctx, t):
    t0 = SC[9]; tn = T('было', 1) - 0.25; tk = T('казалось') - 0.1; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#5B4A86', '#2E2650'); ctx_g[0] = ctx
    for i, (w, ic) in enumerate((('ПОДУШКА', ic_pillow), ('КРОВАТЬ', ic_bed), ('НОЧЬ', ic_moon))): card(ctx, 200 + i*340, 560, 0.55, 1.0, w, ic)
    glow = smooth((t - tk)/0.4)
    if glow > 0:
        g = cairo.RadialGradient(540, 1000, 0, 540, 1000, 330); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.6*glow); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0); ctx.set_source(g); circle(ctx, 540, 1000, 330); ctx.fill()
    card(ctx, 540, 1000 + 12*math.sin(t*2.5), 1.15, 1.0, 'СОН', ic_zzz, 1.0, dashed=True, txtc=WHITE)
    k = popin(t, tn)
    if k > 0 and t < tk + 0.2:
        ctx.save(); ctx.translate(540, 1000); ctx.rotate(-0.25); ctx.scale(k, k); setc(ctx, RED); ctx.set_line_width(16); rrect(ctx, -230, -70, 460, 140, 24); ctx.stroke(); mtext(ctx, 'НЕ БЫЛО', 0, 28, 80, RED); ctx.restore()
    label(ctx, 540, 300, '«СОН» НЕ ЗВУЧАЛ', NAVY, t0 + 0.1, t, 66) if t < tk else label(ctx, 540, 300, 'НО ОНО ЗНАКОМО!', RED, tk, t, 70)

def scanner(ctx, cx, cy, R, t):
    setc(ctx, hexc('#C9D3E0')); circle(ctx, cx, cy, R + 70); ctx.fill(); setc(ctx, hexc('#1E2440')); circle(ctx, cx, cy, R); ctx.fill()
    setc(ctx, hexc('#9AA8BA')); ctx.set_line_width(10); circle(ctx, cx, cy, R + 35); ctx.stroke()
    for i in range(10): a = t*1.4 + i*math.pi/5; setc(ctx, hexc('#56B4DE')); circle(ctx, cx + (R + 35)*math.cos(a), cy + (R + 35)*math.sin(a), 10); ctx.fill()

def s11(ctx, t):
    t0 = SC[10]; tp = T('память') - 0.1; tz = T('зона') - 0.1; to = T('ошибки') - 0.1; cam(ctx, 1.0 + 0.01*(t - t0), 540, 900, t); bg_lab(ctx, '#2F3A4F', '#1E2430')
    scanner(ctx, 540, 900, 400, t); brain(ctx, 540, 930, 2.0, t)
    # memory zone (deep, middle-back) stays grey; front zone lights up
    if t > tp:
        a = popin(t, tp); setc(ctx, (0.6, 0.6, 0.65, 0.75)); circle(ctx, 560, 1062, 58*a); ctx.fill(); xcross(ctx, 560, 1062, 0.75, a)
    if t > tz:
        g = 0.75 + 0.25*math.sin(t*10); k = popin(t, tz); setc(ctx, YELLOW[:3] + (0.85*g,)); circle(ctx, 400, 785, 82*k); ctx.fill(); setc(ctx, GLOW[:3] + (0.9,)); circle(ctx, 400, 785, 38*k); ctx.fill()
    label(ctx, 760, 1210, 'ПАМЯТЬ', NAVY, tp, t, 44, 580, 1110) if t > tp else None
    label(ctx, 300, 600, 'ПРОВЕРКА', RED, tz, t, 44, 390, 720) if t > tz else None
    label(ctx, 540, 280, 'ЧТО НА ТОМОГРАФЕ?', NAVY, t0 + 0.1, t, 62) if t < to else label(ctx, 540, 280, 'ЛОВИТ ОШИБКИ!', RED, to, t, 76)

def magnifier(ctx, x, y, s, rot=0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); setc(ctx, hexc('#8A5A35')); rrect(ctx, -18, 95, 36, 150, 16); ctx.fill()
    setc(ctx, hexc('#CFE8F2')[:3] + (0.45,)); circle(ctx, 0, 0, 95); ctx.fill(); setc(ctx, hexc('#2F3A4F')); ctx.set_line_width(22); circle(ctx, 0, 0, 100); ctx.stroke(); ctx.restore()

def s12(ctx, t):
    t0 = SC[11]; ts = T('сбой') - 0.1; tp = T('проверка') - 0.1; tf = T('фальшивое') - 0.1; cam(ctx, 1.0 + 0.012*(t - t0), 540, 900, t); sky(ctx, '#4A3A78', '#8E5A86', -400, 2000)
    # a "memory" polaroid of the room
    ctx.save(); ctx.translate(640, 980); ctx.rotate(0.06); setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -250, -260, 520, 560, 20); ctx.fill(); setc(ctx, WHITE); rrect(ctx, -260, -275, 520, 560, 20); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(640, 980); ctx.rotate(0.06); mini_room(ctx, 0, -40, 440, 400, t, PAL_A, 1.0, sepia=0.6); ctx.restore()
    bx = 250 + 18*math.sin(t*2); brain(ctx, bx, 760, 1.15, t); magnifier(ctx, bx + 210, 900, 1.0, -0.6 + 0.1*math.sin(t*2))
    if t > tf:
        k = popin(t, tf); ctx.save(); ctx.translate(700, 1110); ctx.rotate(-0.15); ctx.scale(2 - k, 2 - k) if k < 1 else None; a = min(1, k)
        setc(ctx, WHITE[:3] + (0.85*a,)); rrect(ctx, -250, -75, 500, 150, 24); ctx.fill(); setc(ctx, RED[:3] + (a,)); ctx.set_line_width(16); rrect(ctx, -250, -75, 500, 150, 24); ctx.stroke(); mtext(ctx, 'ФАЛЬШИВКА', 0, 26, _fit('ФАЛЬШИВКА', 70, 430), RED[:3] + (a,)); ctx.restore()
    if t > ts and t < tp:
        k = popin(t, ts); xcross(ctx, 870, 560, 1.4, k)
    if t > tp: check(ctx, 870, 560, 1.4, popin(t, tp))
    label(ctx, 540, 280, 'НЕ СБОЙ…', NAVY, ts, t, 80) if t < tp else label(ctx, 540, 280, '…А ПРОВЕРКА!', RED, tp, t, 80)

def s13(ctx, t):
    t0 = SC[12]; tw = T('пиши') - 0.1; cam(ctx, 1.0 + 0.008*(t - t0), 540, 960, t); big_room(ctx, t, PAL_A, 1.0)
    person(ctx, 540, 1420, 0.95, HERO, dict(look=(0, 0), brow=0.6, smile=0.8, la=(20, 10), ra=(150, 40))); swirl(ctx, 540, 1420 - 0.95*800, t, 130, 0.9)
    label(ctx, 540, 290, 'ЧАСТО БЫВАЕТ ДЕЖАВЮ?', RED, t0 + 0.05, t, 56); label(ctx, 540, 410, 'ПИШИ В КОММЕНТАХ', NAVY, tw, t, 50)

SC = [0.0] + [w - 0.07 for w in (T('тот'), T('это', 1), T('откуда'), T('дежавю', 1), T('мозг'), T('а', 1), T('шотландии') - 0.06, T('людям', 1), T('слова', 2), T('томограф'), T('выходит'), T('а', 3))]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))]
