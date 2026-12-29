# ================= «Зачем зебре полоски» — scenes =================
KEYS = {'ПОЛОСКИ?', 'ЛЬВОВ.', 'НЕТ,', 'СЕРАЯ', 'ЛОШАДКА.', 'АНГЛИИ', 'НАРЯДИЛИ', 'ПОПОНЫ:', 'ЧЕРНЫЕ,', 'БЕЛЫЕ', 'ПОЛОСАТЫЕ.', 'СЛЕПНЕЙ.',
        'БОЛЕЗНИ.', 'СПОКОЙНО,', 'ПРОМАХИВАЛИСЬ', 'ПРИЦЕЛ.', 'ПОВОРОТ.', 'ЯПОНИИ', 'КОРОВ', 'ВДВОЕ', 'РЕЖЕ.', 'ФУТБОЛКУ', 'КОММЕНТАРИЯХ.'}
HERO = dict(top=hexc('#D9483B'), pants=hexc('#2E3445'), shoes=hexc('#151515'), hair=hexc('#2A1A12'))
FARMER = dict(top=hexc('#4FA36B'), pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#1E1B1A'))
HORSE = hexc('#B07A48'); HORSE2 = hexc('#7E5236'); ZW = hexc('#FAF7F0'); ZB = hexc('#1E1B1A'); MUZ = hexc('#3A3530')
COW = hexc('#2A2624'); COWM = hexc('#E8A8A0')

def poly(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); setc(ctx, col); ctx.set_line_width(w); ctx.new_path()
    for p in pts: ctx.line_to(*p)
    ctx.stroke()

def stripes(ctx, col, x0=-400, x1=600, step=64, w=30, slant=0.35):
    setc(ctx, col)
    for x in range(x0, x1, step):
        ctx.move_to(x, -900); ctx.line_to(x + w, -900); ctx.line_to(x + w + 900*slant, 0); ctx.line_to(x + 900*slant, 0); ctx.close_path(); ctx.fill()

def _beast_shapes(ctx, t, kind, walk, grey=False):
    """filled silhouette parts of a quadruped facing right, feet at y=0"""
    for i, dx in enumerate((-160, -100, 110, 170)):
        sw = 18*math.sin(t*9 + i*1.7)*walk
        ctx.save(); ctx.translate(dx, -270); ctx.rotate(math.radians(sw)); rrect(ctx, -24, 0, 48, 262, 22); ctx.fill(); ctx.restore()
    ellipse(ctx, 0, -350, 235, 125); ctx.fill()
    ctx.move_to(120, -440); ctx.line_to(205, -640); ctx.line_to(300, -610); ctx.line_to(220, -330); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(300, -640); ctx.rotate(0.55 if kind != 'cow' else 0.3); ellipse(ctx, 40, 0, 125, 62 if kind != 'cow' else 80); ctx.fill(); ctx.restore()
    for k in (0, 1):
        ctx.move_to(226 + k*28, -680); ctx.line_to(222 + k*36, -770); ctx.line_to(268 + k*28, -690); ctx.close_path(); ctx.fill()

def beast(ctx, x, y, s, t, kind='horse', walk=0.0, look=(0.3, 0), coat=None, coat_k=1.0, flip=1, mood='calm', grey=0.0):
    """kind: horse / zebra / cow; coat: None / 'black' / 'white' / 'stripe' / 'paint' (white stripes painted on a black cow)"""
    base = {'horse': HORSE, 'zebra': ZW, 'cow': COW}[kind]
    ctx.save(); ctx.translate(x, y + 6*abs(math.sin(t*9))*walk); ctx.scale(s*flip, s)
    # tail
    tw = 0.25*math.sin(t*4)
    poly(ctx, ((-225, -380), (-275, -300 + 30*tw), (-285, -180)), 26, ZB if kind != 'cow' else COW)
    setc(ctx, ZB if kind != 'cow' else COW); ellipse(ctx, -286, -170, 26, 50); ctx.fill()
    ctx.push_group(); setc(ctx, base); _beast_shapes(ctx, t, kind, walk)
    ctx.set_operator(cairo.OPERATOR_ATOP)
    if kind == 'zebra': stripes(ctx, ZB, -460, 640, 70, 32, 0.25)
    if kind == 'horse': setc(ctx, HORSE2); rrect(ctx, -200, -40, 500, 40, 0); ctx.fill()
    if coat == 'paint' and coat_k > 0:
        ctx.save(); ctx.rectangle(-260, -900, 820*coat_k, 1000); ctx.clip(); stripes(ctx, ZW, -460, 640, 78, 30, 0.25); ctx.restore()
    if grey > 0: setc(ctx, (0.66, 0.64, 0.62, grey)); ctx.rectangle(-500, -1000, 1200, 1100); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER); ctx.pop_group_to_source(); ctx.paint()
    # mane
    if kind != 'cow':
        mc = ZB if kind == 'zebra' else HORSE2
        poly(ctx, ((120, -460), (165, -560), (210, -650), (240, -700)), 34, mc)
    # coat (horse blanket) on the back
    if coat in ('black', 'white', 'stripe') and coat_k > 0:
        ctx.save(); ctx.translate(0, -420*(1 - coat_k)); ctx.push_group()
        setc(ctx, (1, 1, 1)); ctx.move_to(-215, -400); ctx.curve_to(-100, -500, 120, -500, 200, -420); ctx.line_to(190, -280); ctx.curve_to(80, -250, -100, -250, -210, -290); ctx.close_path(); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_ATOP)
        if coat == 'black': setc(ctx, hexc('#1C1C22')); ctx.rectangle(-300, -600, 600, 400); ctx.fill()
        elif coat == 'white': setc(ctx, hexc('#F4F1EA')); ctx.rectangle(-300, -600, 600, 400); ctx.fill()
        else: setc(ctx, hexc('#F4F1EA')); ctx.rectangle(-300, -600, 600, 400); ctx.fill(); stripes(ctx, ZB, -420, 420, 62, 30, 0.0)
        setc(ctx, (0, 0, 0, 0.18)); ctx.rectangle(-300, -300, 600, 30); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER); ctx.pop_group_to_source(); ctx.paint(); ctx.restore()
    # face
    ctx.save(); ctx.translate(300, -640); ctx.rotate(0.55 if kind != 'cow' else 0.3)
    if kind == 'cow':
        setc(ctx, COWM); ellipse(ctx, 120, 10, 58, 62); ctx.fill(); setc(ctx, hexc('#8A4A48')); circle(ctx, 130, -10, 9); ctx.fill(); circle(ctx, 130, 28, 9); ctx.fill()
    else:
        setc(ctx, MUZ); ellipse(ctx, 128, 6, 46, 50); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, 140, -12, 8); ctx.fill()
    ctx.restore()
    if kind == 'cow':
        setc(ctx, hexc('#F1E6CF'))
        for k in (0, 1): poly(ctx, ((238 + k*30, -700), (226 + k*50, -760), (250 + k*60, -790)), 18, hexc('#F1E6CF'))
    ex, ey = 292, -672
    setc(ctx, WHITE); circle(ctx, ex, ey, 30); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, ex + look[0]*13, ey + look[1]*13, 12); ctx.fill()
    if mood == 'angry': setc(ctx, hexc('#141414')); ctx.set_line_width(10); ctx.move_to(ex - 30, ey - 46); ctx.line_to(ex + 26, ey - 30); ctx.stroke()
    if mood == 'happy': setc(ctx, base if kind != 'zebra' else ZW); ctx.rectangle(ex - 34, ey + 4, 70, 30); ctx.fill()
    ctx.restore()

def fly(ctx, x, y, s, t, ph=0.0, look=(0.5, 0), dizzy=False, flap=True, rot=0.0, mood='mean'):
    """horsefly: grey-brown body, huge green eyes, glassy wings"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    fa = math.sin(t*70 + ph) if flap else 0.3
    for sd in (-1, 1):
        ctx.save(); ctx.translate(-10, -30); ctx.rotate(sd*(0.5 + 0.35*fa) - math.pi/2); setc(ctx, (0.85, 0.93, 1.0, 0.55)); ellipse(ctx, 0, -70, 34, 72); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#6E6258')); ellipse(ctx, -40, 0, 70, 44); ctx.fill(); setc(ctx, hexc('#4C433C'))
    for k in range(3): ctx.rectangle(-90 + k*34, -40, 14, 80); ctx.fill()
    setc(ctx, hexc('#5A4F47')); circle(ctx, 30, -4, 42); ctx.fill()
    for sd in (-1, 1):
        setc(ctx, hexc('#4FA36B')); ellipse(ctx, 56, -4 + sd*30, 34, 32); ctx.fill(); setc(ctx, hexc('#9BCB5A')); ellipse(ctx, 50, -14 + sd*30, 14, 10); ctx.fill()
    for sd in (-1, 1):
        cx, cy = 62, -4 + sd*30
        if dizzy:
            setc(ctx, WHITE); ctx.set_line_width(5); ctx.new_path()
            for i in range(30): a = i*0.5 + t*12; r = 2 + i*0.6; ctx.line_to(cx + r*math.cos(a), cy + r*math.sin(a))
            ctx.stroke()
        else:
            setc(ctx, WHITE); circle(ctx, cx, cy, 15); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, cx + look[0]*6, cy + look[1]*6, 7); ctx.fill()
    if mood == 'mean' and not dizzy:
        setc(ctx, hexc('#141414')); ctx.set_line_width(7)
        for sd in (-1, 1): ctx.move_to(44, sd*62); ctx.line_to(80, sd*30); ctx.stroke()
    setc(ctx, hexc('#3A322C')); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(70, 0); ctx.line_to(105, 12); ctx.stroke()
    ctx.restore()

def savanna(ctx, t, top='#F0A050', bot='#FBD9A0', ground='#C9A25A'):
    sky(ctx, top, bot, -400, 1500); setc(ctx, hexc('#FFE7A0')); circle(ctx, 820, 420, 120); ctx.fill()
    setc(ctx, hexc(ground)); ctx.rectangle(-900, 1250, 2900, 1300); ctx.fill()
    # acacia
    setc(ctx, hexc('#6E4A2E')); ctx.move_to(170, 1260); ctx.line_to(200, 960); ctx.line_to(230, 1260); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4C7F4A')); ellipse(ctx, 200, 930, 200, 50); ctx.fill(); ellipse(ctx, 230, 890, 130, 40); ctx.fill()
    setc(ctx, hexc('#B08A48'))
    for i in range(14): x = i*85 - 20; ctx.move_to(x, 1262); ctx.line_to(x + 18, 1200 - (i*37 % 40)); ctx.line_to(x + 36, 1262); ctx.close_path(); ctx.fill()

def grass_front(ctx, t, y=1500, col='#8E9A48'):
    setc(ctx, hexc(col))
    for i in range(30):
        x = i*40 - 20; h = 180 + (i*53 % 90); sw = 14*math.sin(t*2 + i)
        ctx.move_to(x, y); ctx.line_to(x + 20 + sw, y - h); ctx.line_to(x + 40, y); ctx.close_path(); ctx.fill()

def lion(ctx, x, y, s, t, look=(0.6, 0), squint=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#9A5A28'))
    for i in range(16): a = i*2*math.pi/16; circle(ctx, 175*math.cos(a), 175*math.sin(a), 70); ctx.fill()
    setc(ctx, hexc('#E3A85A')); circle(ctx, 0, 0, 165); ctx.fill()
    for sd in (-1, 1): setc(ctx, hexc('#E3A85A')); circle(ctx, sd*120, -130, 44); ctx.fill(); setc(ctx, hexc('#C98A4A')); circle(ctx, sd*120, -130, 22); ctx.fill()
    setc(ctx, hexc('#F6D9A8')); ellipse(ctx, 0, 70, 90, 62); ctx.fill()
    for sd in (-1, 1):
        if squint: setc(ctx, hexc('#141414')); ctx.set_line_width(12); ctx.move_to(sd*90, -26); ctx.line_to(sd*30, -14); ctx.stroke()
        else: setc(ctx, WHITE); circle(ctx, sd*62, -20, 32); ctx.fill(); setc(ctx, hexc('#141414')); circle(ctx, sd*62 + look[0]*14, -20 + look[1]*14, 13); ctx.fill()
    setc(ctx, hexc('#5a2a1a')); ctx.move_to(-26, 34); ctx.line_to(26, 34); ctx.line_to(0, 60); ctx.close_path(); ctx.fill()
    ctx.restore()

def farm(ctx, t, top='#7FB8DE', bot='#DDEFD0', field='#7FB55A'):
    day_sky(ctx, t); setc(ctx, hexc(field)); ctx.rectangle(-900, 1230, 2900, 1300); ctx.fill()
    setc(ctx, hexc('#F4F1EA'))
    for i in range(9): ctx.rectangle(i*130, 1110, 20, 140); ctx.fill()
    ctx.rectangle(-20, 1140, 1120, 18); ctx.fill(); ctx.rectangle(-20, 1200, 1120, 18); ctx.fill()

def tally(ctx, x, y, n, col=hexc('#2A2A30')):
    for i in range(n):
        g, k = divmod(i, 5)
        if k < 4: poly(ctx, ((x + g*130 + k*24, y), (x + g*130 + k*24, y + 90)), 10, col)
        else: poly(ctx, ((x + g*130 - 14, y + 70), (x + g*130 + 90, y + 18)), 10, RED)

# ---------- scenes ----------
def s1(ctx, t):
    cam(ctx, 1.04 + 0.03*t, 540, 1000, t); savanna(ctx, t); beast(ctx, 470, 1420, 1.15, t, 'zebra', walk=0.4, look=(0.4, -0.2))
    label(ctx, 540, 300, 'ЗАЧЕМ ЗЕБРЕ ПОЛОСКИ?', RED, 0.25, t, 64)

def s2(ctx, t):
    t0 = SC[1]; tn = T('нет') - 0.08; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t); savanna(ctx, t)
    beast(ctx, 760, 1230, 0.42, t, 'zebra', look=(-0.6, 0)); lion(ctx, 330, 1350, 1.05, t, look=(0.9, -0.3)); grass_front(ctx, t, 1560)
    if t < tn: label(ctx, 540, 300, 'ПРЯТАТЬСЯ ОТ ЛЬВОВ?', NAVY, t0 + 0.1, t, 62)
    else: xcross(ctx, 540, 820, 3.2, popin(t, tn), RED); label(ctx, 540, 300, 'НЕТ!', RED, tn, t, 96)

def s3(ctx, t):
    t0 = SC[2]; tg = T('серая') - 0.15; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); savanna(ctx, t, '#D99A58', '#EFC98E', '#B8955A')
    g = smooth((t - T('издалека'))/0.6)
    # lion's-eye view: soft binocular mask
    beast(ctx, 540, 1270, 0.55, t, 'zebra', look=(-0.8, 0), grey=0.92*g, walk=0.3)
    ctx.push_group(); setc(ctx, (0.08, 0.06, 0.05, 0.9)); ctx.rectangle(-600, -600, 2300, 3200); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_CLEAR); circle(ctx, 370, 1050, 380); ctx.fill(); circle(ctx, 710, 1050, 380); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER); ctx.pop_group_to_source(); ctx.paint()
    lion(ctx, 920, 1680, 0.6, t, look=(-0.9, -0.6), squint=t < tg)
    label(ctx, 540, 300, 'ЛЕВ НЕ ВИДИТ ПОЛОСОК', NAVY, T('издалека') - 0.1, t, 56)
    if t > tg: label(ctx, 540, 470, 'ПРОСТО СЕРАЯ ЛОШАДКА', RED, tg, t, 56)

def s4(ctx, t):
    t0 = SC[3]; tn = T('нарядили') - 0.1; cam(ctx, 1.0 + 0.02*(t - t0), 540, 950, t); farm(ctx, t)
    beast(ctx, 600, 1420, 0.95, t, 'horse', look=(-0.7, 0.2), coat='stripe' if t > tn else None, coat_k=smooth((t - tn)/0.35))
    person(ctx, 190, 1430, 0.85, SCI, dict(look=(0.9, 0), smile=0.6, la=(12, 8), ra=(70, 40)))
    label(ctx, 540, 300, 'АНГЛИЯ', NAVY, T('англии') - 0.15, t, 80)
    if t > tn: label(ctx, 540, 450, 'НАРЯДИЛИ ЛОШАДЕЙ!', RED, tn, t, 58)

def s5(ctx, t):
    t0 = SC[4]; cam(ctx, 1.0 + 0.01*(t - t0), 540, 950, t); farm(ctx, t)
    ts = (T('черные') - 0.1, T('белые') - 0.1, T('полосатые') - 0.1)
    for i, (c, tt) in enumerate(zip(('black', 'white', 'stripe'), ts)):
        beast(ctx, 150 + i*330, 1330, 0.38, t + i, 'horse', look=(0.3, 0.2), coat=c, coat_k=smooth((t - tt)/0.3))
    label(ctx, 540, 300, 'ПОПОНЫ', NAVY, T('попоны') - 0.1, t, 80)

def s6(ctx, t):
    t0 = SC[5]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 900, t); bg_lab(ctx, '#4F7FB5', '#2A4470')
    setc(ctx, hexc('#8A5A35')); rrect(ctx, 250, 600, 580, 760, 30); ctx.fill(); setc(ctx, hexc('#FAF7F0')); rrect(ctx, 290, 660, 500, 660, 16); ctx.fill()
    setc(ctx, GREY); rrect(ctx, 440, 580, 200, 70, 20); ctx.fill()
    tally(ctx, 340, 760, int(clamp((t - t0 - 0.2)*9, 0, 14)))
    for i in range(3): fly(ctx, 200 + i*340 + 40*math.sin(t*3 + i), 520 + 60*math.sin(t*4 + i*2), 0.7, t, i, look=(0, 0.6))
    label(ctx, 540, 290, 'СЧИТАЕМ СЛЕПНЕЙ', RED, t0 + 0.1, t, 64)

def s7(ctx, t):
    t0 = SC[6]; tb = T('кусают') - 0.1; tz = T('разносят') - 0.1; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t, shake=4 if t > tb else 0)
    sky(ctx, '#7A3B52', '#3C1E30', -400, 2400); fly(ctx, 540, 800 + 20*math.sin(t*5), 3.0, t, look=(0.6, 0.3))
    label(ctx, 540, 300, 'СЛЕПЕНЬ', NAVY, t0 + 0.1, t, 84)
    if t > tb: label(ctx, 540, 1180, 'КУСАЕТ БОЛЬНО', RED, tb, t, 60)
    if t > tz: label(ctx, 540, 1320, 'И РАЗНОСИТ БОЛЕЗНИ', RED, tz, t, 54)

def land_pos(i):
    return [(400, 1060), (500, 1040), (600, 1050), (450, 1110), (560, 1110), (660, 1090)][i]

def s8(ctx, t):
    t0 = SC[7]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 950, t); farm(ctx, t)
    beast(ctx, 520, 1430, 1.0, t, 'horse', look=(-0.4, 0), coat='black', mood='angry' if t > T('садились') else 'calm')
    for i in range(6):
        lt = t0 + 0.3 + i*0.25; lx, ly = land_pos(i); u = smooth((t - (lt - 0.9))/0.9)
        sx, sy = (-150 if i % 2 else 1230), 500 + i*60
        x = lerp(sx, lx, u); y = lerp(sy, ly, u) - 120*math.sin(math.pi*u)
        fly(ctx, x, y, 0.45, t, i, flap=u < 1, look=(0, 0.8), rot=0 if u >= 1 else (0 if sx < 0 else math.pi)*0)
    label(ctx, 540, 300, 'ЧЁРНАЯ ПОПОНА', NAVY, t0 + 0.1, t, 70)
    if t > T('садились') - 0.1: label(ctx, 540, 450, 'САДЯТСЯ СПОКОЙНО', RED, T('садились') - 0.1, t, 56)

def s9(ctx, t):
    t0 = SC[8]; tm = T('промахивались') - 0.1; cam(ctx, 1.0 + 0.02*(t - t0), 540, 950, t); farm(ctx, t)
    beast(ctx, 520, 1430, 1.0, t, 'horse', look=(0.6, -0.4), coat='stripe', mood='happy')
    for i in range(5):
        ph = (t - t0)*0.9 + i/5; u = ph % 1
        a = 2*math.pi*u + i; r = 330 - 140*math.sin(math.pi*u)
        x = 520 + r*math.cos(a); y = 1000 + 0.55*r*math.sin(a)
        fly(ctx, x, y, 0.45, t, i, look=(0, 0.6), dizzy=t > tm and i % 2 == 0)
        if 0.42 < u < 0.58 and t > T('затормозить') - 0.2: needle_star(ctx, x, y - 40, 36, 1, YELLOW, t*6)
    label(ctx, 540, 300, 'ПОЛОСАТАЯ ПОПОНА', NAVY, t0 + 0.1, t, 64)
    if t > tm: label(ctx, 540, 450, 'ПРОМАХ! ПРОМАХ!', RED, tm, t, 64)

def s10(ctx, t):
    t0 = SC[9]; tp = T('прицел') - 0.1; cam(ctx, 1.0 + 0.03*(t - t0), 540, 900, t); bg_lab(ctx, '#3E7F86', '#23474F')
    ctx.save(); ctx.translate(540, 880); ctx.rotate(0.15*math.sin(t*3)); ctx.push_group(); setc(ctx, (1, 1, 1)); circle(ctx, 0, 0, 340); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_ATOP); ctx.translate(30*math.sin(t*7), 0); stripes(ctx, ZB, -700, 700, 90, 45, 0.25 + 0.15*math.sin(t*5)); ctx.set_operator(cairo.OPERATOR_OVER); ctx.pop_group_to_source(); ctx.paint(); ctx.restore()
    jx, jy = 140*math.sin(t*4.3), 120*math.sin(t*3.1 + 1)
    setc(ctx, RED); ctx.set_line_width(14); circle(ctx, 540 + jx, 880 + jy, 120); ctx.stroke()
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): ctx.move_to(540 + jx + dx*80, 880 + jy + dy*80); ctx.line_to(540 + jx + dx*170, 880 + jy + dy*170); ctx.stroke()
    fly(ctx, 260, 1330, 1.2, t, look=(0.6, -0.6), dizzy=t > tp)
    label(ctx, 540, 300, 'ПОЛОСКИ СБИВАЮТ ПРИЦЕЛ', RED, t0 + 0.1, t, 54)

def s11(ctx, t):
    t0 = SC[10]; tc = T('коров') - 0.1; tv = T('вдвое') - 0.1; cam(ctx, 1.0 + 0.02*(t - t0), 540, 950, t); farm(ctx, t, field='#8FBF5E')
    setc(ctx, hexc('#C9504F')); circle(ctx, 860, 520, 90); ctx.fill()
    beast(ctx, 480, 1430, 0.95, t, 'cow', look=(0.4, 0), coat='paint', coat_k=smooth((t - tc)/0.6), mood='happy' if t > tv else 'calm')
    person(ctx, 940, 1460, 0.6, FARMER, dict(look=(-0.9, 0), smile=0.7, la=(12, 8), ra=(150, 20)))
    if t > T('японии') - 0.1: label(ctx, 540, 300, 'ЯПОНИЯ', NAVY, T('японии') - 0.1, t, 80)
    if t > tv:
        label(ctx, 540, 450, 'УКУСОВ ВДВОЕ МЕНЬШЕ', RED, tv, t, 54)
    burst(ctx, 540, 860, 1.6, t0 + 0.02, t, 'ПОВОРОТ!', YELLOW, dur=0.75, size=90)

def s12(ctx, t):
    t0 = SC[11]; cam(ctx, 1.0 + 0.02*(t - t0), 540, 960, t); farm(ctx, t)
    ctx.save(); ctx.translate(0, 0)
    person(ctx, 540, 1450, 1.05, dict(top=ZW, pants=hexc('#2E4A6B'), shoes=hexc('#151515'), hair=hexc('#2A1A12')), dict(look=(0.4, -0.5), smile=0.8, la=(12, 8), ra=(150, 30)))
    ctx.restore()
    # stripes on the T-shirt: redraw shirt area striped by overlay band
    ctx.save(); ctx.rectangle(540 - 126*1.05, 1450 - 1.05*560, 252*1.05, 330*1.05); ctx.clip()
    setc(ctx, ZB)
    for k in range(6): ctx.rectangle(540 - 140, 1450 - 1.05*545 + k*58, 280, 24); ctx.fill()
    ctx.restore()
    for i in range(4):
        a = t*2.2 + i*math.pi/2; fly(ctx, 540 + 330*math.cos(a), 760 + 160*math.sin(a), 0.42, t, i, dizzy=True)
    label(ctx, 540, 280, 'А ТЫ БЫ НАДЕЛ?', RED, t0 + 0.05, t, 70); label(ctx, 540, 430, 'ПИШИ В КОММЕНТАХ', NAVY, T('пиши') - 0.1, t, 52)

SC = [0.0] + [w - 0.07 for w in (T('чтобы'), T('проверили'), T('тогда'), T('на', 1), T('и', 2), T('слепни'), T('к'), T('а'), T('полоски', 1), T('поворот'), T('ты'))]
DUR = round(WORDS[-1]['end'] + 1.4, 2)
SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12))]
