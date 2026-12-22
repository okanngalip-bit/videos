exec(open('helpers.py').read())
# ---------- «Эйнштейн — президент?»: Израиль предлагает пост, ноябрь 1952 ----------
# все времена — время ролика (озвучка + VO_OFF 0.4)
WHITEH = hexc('#ECEAE4'); WBROW = hexc('#CFCBC2')
EIN = dict(top=hexc('#7C8088'), pants=hexc('#4A4E58'), shoes=hexc('#2A1E16'), collar=hexc('#F4EFE4'), buttons=hexc('#5A5E66'), hair=WHITEH, brow=WBROW)
BGU = dict(top=hexc('#9A9468'), pants=hexc('#55523E'), shoes=hexc('#2A1E16'), collar=hexc('#B8B288'), hair=SKIN, brow=WBROW)
EBAN = dict(top=hexc('#2A3550'), pants=hexc('#222A40'), shoes=hexc('#151515'), collar=hexc('#F4EFE4'), buttons=hexc('#C8CCD2'), hair=hexc('#2A2420'), brow=hexc('#2A2420'))
AIDE = dict(top=hexc('#8E3B36'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), collar=hexc('#F4EFE4'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
WEIZ = dict(top=hexc('#2A2A32'), pants=hexc('#24242A'), shoes=hexc('#151515'), collar=hexc('#F4EFE4'), hair=SKIN, brow=hexc('#6A6560'), beardc=hexc('#6A6560'))
MIN1 = dict(top=hexc('#4E6E8E'), pants=hexc('#3A3A44'), shoes=hexc('#222222'), collar=hexc('#F4EFE4'), hair=hexc('#3A2A20'))
MIN2 = dict(top=hexc('#C98A3A'), pants=hexc('#3A3A44'), shoes=hexc('#222222'), collar=hexc('#F4EFE4'), hair=hexc('#1E1B1A'), skin=SKIN2)
MIN3 = dict(top=hexc('#4F7A4F'), pants=hexc('#3A3A44'), shoes=hexc('#222222'), collar=hexc('#F4EFE4'), hair=hexc('#7A4A2A'))
LADYM = dict(kind='dress', top=hexc('#6A4A8E'), skirt=hexc('#573A78'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A1E16'))
BLUE = hexc('#2F5DA8')

def ein_hair(ctx, x, y, s):
    hx, hy = x, y - 680*s; setc(ctx, WHITEH)
    for k in range(9):
        a = math.pi*(1.08 + k*0.105)
        circle(ctx, hx + math.cos(a)*128*s, hy - 20*s + math.sin(a)*118*s, (48 + 10*(k % 2))*s); ctx.fill()
    for d in (-1, 1):
        circle(ctx, hx + d*150*s, hy - 30*s, 48*s); ctx.fill(); circle(ctx, hx + d*165*s, hy - 85*s, 40*s); ctx.fill()

def sash(ctx, x, y, s, flip=1):
    ctx.save(); ctx.rectangle(x - 100*s, y - 560*s, 200*s, 300*s); ctx.clip()
    for w, c in ((64, WHITE), (44, BLUE)):
        setc(ctx, c); ctx.set_line_width(w*s); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.move_to(x - 130*s*flip, y - 580*s); ctx.line_to(x + 130*s*flip, y - 250*s); ctx.stroke()
    ctx.restore()

def einstein(ctx, x, y, s, pose, sash_on=False, flip=1):
    d = dict(pose); d['flip'] = flip
    ein_hair(ctx, x, y, s)
    person(ctx, x, y, s, EIN, d)
    mous(ctx, x, y, s, col=WBROW)
    if sash_on: sash(ctx, x, y, s, flip)

def bengurion(ctx, x, y, s, pose, flip=1):
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, BGU, d)
    hx, hy = x, y - 680*s; setc(ctx, WHITEH)
    for dd in (-1, 1):
        circle(ctx, hx + dd*138*s, hy - 50*s, 56*s); ctx.fill(); circle(ctx, hx + dd*118*s, hy - 110*s, 44*s); ctx.fill()
        circle(ctx, hx + dd*150*s, hy + 5*s, 38*s); ctx.fill()

def glasses(ctx, x, y, s):
    hy = y - 680*s + 8*s; setc(ctx, hexc('#1A1A1A')); ctx.set_line_width(7*s)
    for ex in (-46, 46): circle(ctx, x + ex*s, hy, 42*s); ctx.stroke()
    ctx.move_to(x - 6*s, hy); ctx.line_to(x + 6*s, hy); ctx.stroke()

def eban(ctx, x, y, s, pose, flip=1):
    d = dict(pose); d['flip'] = flip
    person(ctx, x, y, s, EBAN, d); glasses(ctx, x, y, s)
    setc(ctx, hexc('#8E3B36')); ctx.move_to(x, y - 545*s); ctx.line_to(x - 16*s, y - 440*s); ctx.line_to(x, y - 400*s); ctx.line_to(x + 16*s, y - 440*s); ctx.close_path(); ctx.fill()

def star6(ctx, x, y, r, col, lw):
    setc(ctx, col); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for off in (-math.pi/2, math.pi/2):
        for i in range(3):
            a = off + i*2*math.pi/3
            (ctx.move_to if i == 0 else ctx.line_to)(x + math.cos(a)*r, y + math.sin(a)*r)
        ctx.close_path(); ctx.stroke()

def flag_il(ctx, x, y, w, t, wave=True):
    h = w*0.727; ctx.save(); ctx.translate(x, y)
    setc(ctx, hexc('#6A4A2E')); ctx.rectangle(-14, -20, 14, h + 420); ctx.fill()
    ctx.translate(0, math.sin(t*3)*4 if wave else 0)
    setc(ctx, (0, 0, 0, .15)); ctx.rectangle(6, 6, w, h); ctx.fill()
    setc(ctx, WHITE); ctx.rectangle(0, 0, w, h); ctx.fill()
    setc(ctx, hexc('#0038B8')); ctx.rectangle(0, h*0.1, w, h*0.15); ctx.fill(); ctx.rectangle(0, h*0.75, w, h*0.15); ctx.fill()
    star6(ctx, w/2, h/2, h*0.2, hexc('#0038B8'), w*0.025)
    ctx.restore()

def blackboard(ctx, x, y, w, h, lines):
    setc(ctx, hexc('#6E4A2E')); rrect(ctx, x - 18, y - 18, w + 36, h + 36, 10); ctx.fill()
    setc(ctx, hexc('#2F4A3E')); ctx.rectangle(x, y, w, h); ctx.fill()
    for i, (txt, sz) in enumerate(lines): ctext(ctx, x + w/2, y + 110 + i*(h - 80)/max(1, len(lines)), txt, sz, hexc('#F1ECE0'))

def globe(ctx, x, y, r, t):
    setc(ctx, hexc('#3E7CB8')); circle(ctx, x, y, r); ctx.fill()
    ctx.save(); circle(ctx, x, y, r); ctx.clip(); setc(ctx, hexc('#5FA86A'))
    sh = (t*60) % (2*r)
    for (cx, cy, rx, ry) in ((-0.5, -0.3, .35, .25), (0.2, 0.1, .25, .4), (0.7, -0.4, .3, .2), (-0.2, 0.6, .3, .15)):
        for o in (0, 2*r): ellipse(ctx, x + cx*r + sh - o, y + cy*r, rx*r, ry*r); ctx.fill()
    ctx.restore()
    setc(ctx, (1, 1, 1, .18)); circle(ctx, x - r*.35, y - r*.35, r*.35); ctx.fill()

def violin(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, hexc('#A8592E')); ellipse(ctx, 0, 40, 80, 70); ctx.fill(); ellipse(ctx, 0, -60, 65, 60); ctx.fill()
    setc(ctx, hexc('#2A1E16')); rrect(ctx, -12, -260, 24, 220, 6); ctx.fill(); rrect(ctx, -18, -300, 36, 50, 8); ctx.fill()
    for d in (-1, 1): ctx.rectangle(d*28 - 3, -20, 6, 50); ctx.fill()
    ctx.restore()

def table(ctx, y0, col=hexc('#6E4428')):
    setc(ctx, col); rrect(ctx, -60, y0, 1200, 90, 14); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-60, y0 + 90, 1200, 340); ctx.fill()

def leaves(ctx, t):
    for k in range(14):
        u = (t*0.18 + k*0.071) % 1
        x = (k*173) % 1100 + 60*math.sin(t*2 + k); y = -100 + u*1500
        setc(ctx, (hexc('#D9822E'), hexc('#C9482E'), YELLOW)[k % 3])
        ctx.save(); ctx.translate(x, y); ctx.rotate(t*2 + k); ellipse(ctx, 0, 0, 22, 11); ctx.fill(); ctx.restore()

def redx(ctx, x, y, r, k):
    if k <= 0: return
    setc(ctx, RED); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - r, y - r); ctx.line_to(x - r + 2*r*min(1, k*2), y - r + 2*r*min(1, k*2)); ctx.stroke()
    if k > .5: ctx.move_to(x + r, y - r); ctx.line_to(x + r - 2*r*(k*2 - 1), y - r + 2*r*(k*2 - 1)); ctx.stroke()

def check(ctx, x, y, r, k):
    if k <= 0: return
    setc(ctx, GREEN); ctx.set_line_width(34); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(x - r, y); ctx.line_to(x - r*.3, y + r*.7*min(1, k*2))
    if k > .5: ctx.line_to(x - r*.3 + 1.3*r*(k*2 - 1), y + r*.7 - 1.7*r*(k*2 - 1))
    ctx.stroke()

def princeton_house(ctx, x, base):
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(x, base - 520, 560, 520); ctx.fill()
    setc(ctx, hexc('#4E5C6E')); ctx.move_to(x - 40, base - 510); ctx.line_to(x + 280, base - 720); ctx.line_to(x + 600, base - 510); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#2F5A3E'))
    for wx in (x + 60, x + 400):
        for wy in (base - 450, base - 250): ctx.rectangle(wx - 14, wy, 14, 130); ctx.fill(); ctx.rectangle(wx + 100, wy, 14, 130); ctx.fill()
    for wx in (x + 60, x + 400):
        for wy in (base - 450, base - 250):
            setc(ctx, hexc('#F2D27A')); ctx.rectangle(wx, wy, 100, 130); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(x + 230, base - 230, 100, 230); ctx.fill()
    setc(ctx, hexc('#E3DDCD')); ctx.rectangle(x + 200, base - 250, 160, 20); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # hook
    cam(ctx, lerp(1.0, 1.08, smooth(t/4.75)), 540, 1000, t, 1 + 8*bump(t, 3.3))
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    on = t > 3.3
    einstein(ctx, 540, 1440, .78, dict(look=(0, -.2), la=(25, 15), ra=(25, 15) if not on else (150, 30), smile=.5 if not on else 0, mouth=.0 if not on else .7, brow=.6 if on else 0), sash_on=on)
    if not on:
        k = smooth((t - 2.5)/.8); sash_y = lerp(-300, 600, k)
        if t > 2.5:
            ctx.save(); ctx.translate(540, sash_y); ctx.rotate(.5); setc(ctx, WHITE); ctx.rectangle(-180, -32, 360, 64); ctx.fill(); setc(ctx, BLUE); ctx.rectangle(-180, -22, 360, 44); ctx.fill(); ctx.restore()
    big_card(ctx, 540, 250, 'ЭЙНШТЕЙН', 1.6, t, bg=WHITE, size=96, rot=-.03)
    if on: big_card(ctx, 540, 420, 'ПРЕЗИДЕНТ?!', 3.3, t, bg=YELLOW, size=88, rot=.03)
    if t > 4.2: qmark(ctx, 150, 760, 200, t, 4.2); qmark(ctx, 930, 720, 170, t, 4.3)

def s2(ctx, t):  # Нет? Тогда слушайте
    cam(ctx, lerp(1.05, 1.12, smooth((t - 4.75)/1.5)), 540, 960, t, 1)
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    ear = t > 5.3
    einstein(ctx, 540, 1440, .8, dict(look=(-.6, -.2) if ear else (0, 0), la=(110, 40) if not ear else (25, 15), ra=(110, 40) if not ear else (165, 150), brow=.7, mouth=.3 if not ear else 0, smile=.6 if ear else 0))
    big_card(ctx, 540, 260, 'НЕТ?', 4.85, t, bg=WHITE, size=110, rot=-.03)
    if ear: big_card(ctx, 540, 440, 'ТОГДА СЛУШАЙТЕ!', 5.32, t, bg=YELLOW, size=72, rot=.02)

def s3(ctx, t):  # November 1952, Princeton
    cam(ctx, lerp(1.0, 1.07, smooth((t - 6.25)/2.6)), 540, 1000, t, 1)
    sky(ctx, hexc('#9FB8C8'), hexc('#F1DFC0')); clouds(ctx, t)
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1150, 2700, 1400); ctx.fill()
    for (tx, r) in ((80, 150), (1000, 170)):
        setc(ctx, hexc('#5A3A22')); ctx.rectangle(tx - 20, 900, 40, 300); ctx.fill()
        setc(ctx, hexc('#D9822E')); circle(ctx, tx, 820, r); ctx.fill(); setc(ctx, hexc('#C9482E')); circle(ctx, tx + 60, 760, r*.6); ctx.fill()
    princeton_house(ctx, 260, 1200)
    setc(ctx, hexc('#C9B48A')); ctx.move_to(520, 1200); ctx.line_to(600, 1200); ctx.line_to(700, 1500); ctx.line_to(420, 1500); ctx.close_path(); ctx.fill()
    leaves(ctx, t)
    big_card(ctx, 540, 270, 'НОЯБРЬ 1952', 6.37, t, bg=RED, fg=WHITE, size=92, rot=-.02)
    tag_card(ctx, 110, 430, 860, 'ДОМ ЭЙНШТЕЙНА', 'ПРИНСТОН, США', BLUE, 7.2, t, icon='А')

def s4(ctx, t):  # Weizmann dies
    cam(ctx, lerp(1.0, 1.06, smooth((t - 8.85)/3.0)), 540, 1000, t, 1)
    setc(ctx, hexc('#5E5A66')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#55515C'))
    for i in range(-6, 16): ctx.rectangle(i*130, -400, 55, 1700); ctx.fill()
    setc(ctx, hexc('#6E4428')); ctx.rectangle(-800, 1250, 2700, 1200); ctx.fill()
    # portrait
    setc(ctx, GOLD); rrect(ctx, 290, 560, 500, 600, 16); ctx.fill()
    setc(ctx, hexc('#C9D3CF')); ctx.rectangle(320, 590, 440, 540); ctx.fill()
    ctx.save(); ctx.rectangle(320, 590, 440, 540); ctx.clip()
    person(ctx, 540, 1350, .78, WEIZ, dict(look=(0, 0), la=(12, 5), ra=(12, 5), beard=8)); mous(ctx, 540, 1350, .78, col=hexc('#6A6560'))
    ctx.restore()
    setc(ctx, hexc('#141414')); ctx.move_to(660, 560); ctx.line_to(790, 560); ctx.line_to(790, 690); ctx.close_path(); ctx.fill()
    candle(ctx, 220, 1250, 1.0, t); candle(ctx, 860, 1250, 1.0, t + 1)
    if t > 10.3: flag_il(ctx, 40, 620, 190, t)
    tag_card(ctx, 110, 210, 860, 'ПЕРВЫЙ ПРЕЗИДЕНТ', 'ХАИМ ВЕЙЦМАН', hexc('#0038B8'), 10.85, t, icon='I')
    big_card(ctx, 540, 1380, 'УМЕР', 8.97, t, bg=hexc('#222222'), fg=WHITE, size=64)

def s5(ctx, t):  # government decides
    cam(ctx, lerp(1.0, 1.06, smooth((t - 11.9)/1.45)), 540, 1000, t, 1 + 5*bump(t, 12.71))
    office(ctx, hexc('#B9A27A'), hexc('#AD966E'))
    flag_il(ctx, 860, 330, 170, t)
    for i, (x, o) in enumerate(((150, MIN1), (390, LADYM), (690, MIN2), (930, MIN3))):
        person(ctx, x, 1420, .5, o, dict(look=((540 - x)/400, 0), la=(25, 15), ra=(25, 15), mouth=mtalk(t, 12.1 + i*.1, 12.8), smile=.5 if t > 12.75 else 0))
    table(ctx, 1150)
    big_card(ctx, 540, 250, 'ПРАВИТЕЛЬСТВО', 12.13, t, bg=WHITE, size=80, rot=-.02)
    if t > 12.71: big_card(ctx, 540, 420, 'РЕШАЕТ!', 12.71, t, bg=YELLOW, size=88, rot=.03)

def s6(ctx, t):  # most famous scientist on the planet
    cam(ctx, lerp(1.0, 1.08, smooth((t - 13.35)/3.55)), 540, 1000, t, 1 + 6*bump(t, 15.54))
    rays(ctx, t, base=hexc('#2E3A5A'), col=(1, .85, .45))
    setc(ctx, (1, 1, 1, .8))
    for k in range(20): circle(ctx, (k*263) % 1080, (k*151) % 700 + 120, 4 + (k % 3)*2); ctx.fill()
    globe(ctx, 540, 1500, 430, t)
    k = back_out((t - 13.5)/.5)
    ctx.save(); ctx.translate(540, 1090); ctx.scale(k, k); ctx.translate(-540, -1090)
    einstein(ctx, 540, 1090, .62, dict(look=(0, 0), la=(150, 30), ra=(150, 30), smile=.9, brow=.3))
    ctx.restore()
    big_card(ctx, 540, 250, 'САМЫЙ ЗНАМЕНИТЫЙ', 14.46, t, bg=WHITE, size=70, rot=-.02)
    if t > 15.54: big_card(ctx, 540, 410, 'УЧЁНЫЙ ПЛАНЕТЫ!', 15.54, t, bg=YELLOW, size=76, rot=.03)

def s7(ctx, t):  # Abba Eban writes
    cam(ctx, lerp(1.0, 1.07, smooth((t - 16.9)/2.45)), 540, 1000, t, 1)
    office(ctx, hexc('#6B7F6A'), hexc('#617460'))
    flag_il(ctx, 90, 420, 170, t)
    wr = 17.95 <= t < 19.2
    ra = (70 + (8*math.sin(t*16) if wr else 0), 60)
    eban(ctx, 540, 1380, .7, dict(look=(.3, .6), la=(25, 15), ra=ra, mouth=.05, brow=.2))
    table(ctx, 1190, col=hexc('#7A5232'))
    if t > 17.95: letter(ctx, 660, 1120, .4, -.08, show_sig=False)
    tag_card(ctx, 110, 210, 860, 'ПОСОЛ ИЗРАИЛЯ', 'АББА ЭБАН', hexc('#0038B8'), 17.41, t, icon='П')
    if t > 18.85: big_card(ctx, 540, 520, 'ПИСЬМО ЭЙНШТЕЙНУ', 18.85, t, bg=YELLOW, size=62, rot=.02)

def s8(ctx, t):  # Einstein reads the letter
    cam(ctx, lerp(1.0, 1.08, smooth((t - 19.35)/3.2)), 540, 1000, t, 1)
    office(ctx, hexc('#8E6E5A'), hexc('#836452'))
    blackboard(ctx, 620, 560, 400, 300, [('E=mc²', 80)])
    einstein(ctx, 380, 1440, .74, dict(look=(.7, .4), la=(60, 70), ra=(25, 15), brow=.4 if t < 20.4 else 0, smile=.7 if t > 20.4 else 0))
    hx, hy = hand(-1, (60, 70), 380, 1440, .74); letter(ctx, hx + 70, hy - 40, .42, .12, show_sig=False)
    big_card(ctx, 540, 260, 'ПЕРЕЕЗЖАЙТЕ!', 19.43, t, bg=WHITE, size=84, rot=-.03)
    if t > 20.42: big_card(ctx, 540, 430, 'НАУКА — СКОЛЬКО ХОТИТЕ', 20.42, t, bg=GREEN, fg=WHITE, size=54, rot=.02)

def s9(ctx, t):  # Ben-Gurion and his aide
    cam(ctx, lerp(1.0, 1.06, smooth((t - 22.55)/3.15)), 540, 1000, t, 1)
    office(ctx, hexc('#B9A27A'), hexc('#AD966E'))
    flag_il(ctx, 860, 330, 170, t)
    lean = smooth((t - 24.4)/.4)
    ctx.save(); ctx.translate(380, 1440); ctx.rotate(.12*lean); ctx.translate(-380, -1440)
    bengurion(ctx, 380, 1440, .74, dict(look=(.8, 0), la=(25, 15), ra=(lerp(25, 160, lean), lerp(15, 140, lean)), brow=.4*lean, mouth=mtalk(t, 24.44, 25.6)*(1 - lean*.5)))
    ctx.restore()
    person(ctx, 800, 1440, .66, AIDE, dict(look=(-.8, 0), la=(25, 15), ra=(25, 15), flip=-1, brow=.3*lean))
    tag_card(ctx, 110, 210, 860, 'ПРЕМЬЕР-МИНИСТР', 'БЕН-ГУРИОН', hexc('#0038B8'), 23.18, t, icon='П')
    if t > 24.44: big_card(ctx, 540, 520, 'ШЁПОТОМ…', 24.44, t, bg=WHITE, size=64, rot=.02)

def s10(ctx, t):  # "what if he says yes?"
    cam(ctx, lerp(1.06, 1.14, smooth((t - 25.7)/2.65)), 540, 900, t, 1 + 10*bump(t, 27.39, .5))
    rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    sc = t > 27.39
    bengurion(ctx, 540, 1460, .82, dict(look=(0, 0), la=(140, 40) if sc else (25, 15), ra=(140, 40) if sc else (25, 15), brow=1 if sc else .5, mouth=mtalk(t, 25.84, 28.2), sweat=sc))
    big_card(ctx, 540, 250, 'А ЧТО МЫ БУДЕМ ДЕЛАТЬ,', 25.84, t, bg=WHITE, size=54, rot=-.02)
    if t > 26.9: big_card(ctx, 540, 410, 'ЕСЛИ ОН СОГЛАСИТСЯ?!', 26.9, t, bg=YELLOW, size=62, rot=.02)

def s11(ctx, t):  # what did Einstein answer?
    cam(ctx, lerp(1.0, 1.08, smooth((t - 28.35)/1.75)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(1, .85, .45))
    einstein(ctx, 540, 1440, .78, dict(look=(-.4, -.6), la=(25, 15), ra=(160, 150), brow=.5))
    big_card(ctx, 540, 260, 'ЧТО ОТВЕТИЛ', 29.03, t, bg=WHITE, size=84, rot=-.02)
    if t > 29.48: big_card(ctx, 540, 420, 'ЭЙНШТЕЙН?', 29.48, t, bg=YELLOW, size=84, rot=.03)
    qmark(ctx, 160, 800, 190, t, 28.55); qmark(ctx, 930, 760, 170, t, 28.7)

def s12(ctx, t):  # "thank you, I'm moved"
    cam(ctx, lerp(1.02, 1.1, smooth((t - 30.1)/1.8)), 540, 980, t, 1)
    rays(ctx, t, base=hexc('#3F6E4E'), col=(1, .9, .5))
    einstein(ctx, 540, 1440, .8, dict(look=(0, 0), la=(25, 15), ra=(95, 120), smile=.8, brow=.2, lid=.4))
    heart(ctx, 540, 640 + 8*math.sin(t*5), .5*back_out((t - 31.0)/.4) if t > 31.0 else 0.001)
    big_card(ctx, 540, 260, 'СПАСИБО,', 30.21, t, bg=WHITE, size=90, rot=-.02)
    if t > 31.28: big_card(ctx, 540, 420, 'Я ТРОНУТ', 31.28, t, bg=YELLOW, size=88, rot=.03)

def s13(ctx, t):  # science vs people
    cam(ctx, lerp(1.0, 1.06, smooth((t - 31.9)/3.05)), 540, 1000, t, 1)
    office(ctx, hexc('#8E6E5A'), hexc('#836452'))
    blackboard(ctx, 40, 520, 460, 420, [('E=mc²', 76), ('R = 2GM/c²', 52), ('G = 8πT', 56)])
    einstein(ctx, 270, 1440, .62, dict(look=(-.5, -.3), la=(25, 15), ra=(25, 15), smile=.8))
    for i, (x, o) in enumerate(((640, MIN1), (800, LADYM), (960, MIN2), (720, MIN3), (900, AIDE))):
        yy = 1300 if i < 3 else 1440; ss = .42 if i < 3 else .5
        person(ctx, x, yy, ss, o, dict(look=(-.8, 0), la=(140, 30), ra=(25, 15), mouth=mtalk(t, 32 + i*.07, 35, 12 + i), flip=-1))
    check(ctx, 270, 420, 70, smooth((t - 33.43)/.35))
    redx(ctx, 800, 420, 80, smooth((t - 34.36)/.35))
    if t > 33.43: big_card(ctx, 270, 260, 'НАУКА', 33.43, t, bg=GREEN, fg=WHITE, size=70)
    if t > 34.36: big_card(ctx, 800, 260, 'ЛЮДИ', 34.36, t, bg=RED, fg=WHITE, size=70)

def s14(ctx, t):  # refused, walks off with violin
    cam(ctx, lerp(1.0, 1.07, smooth((t - 34.95)/2.3)), 540, 1000, t, 1 + 6*bump(t, 35.58))
    sky(ctx, hexc('#9FB8C8'), hexc('#F1DFC0')); clouds(ctx, t)
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1150, 2700, 1400); ctx.fill()
    princeton_house(ctx, 560, 1200)
    off = t > 35.58
    if off:
        k = smooth((t - 35.58)/.9)
        ctx.save(); ctx.translate(lerp(380, -200, k), lerp(900, 300, k)); ctx.rotate(.5 + k*4); setc(ctx, WHITE); ctx.rectangle(-180, -32, 360, 64); ctx.fill(); setc(ctx, BLUE); ctx.rectangle(-180, -22, 360, 44); ctx.fill(); ctx.restore()
    ra = (150, 40)
    einstein(ctx, 380, 1440, .72, dict(look=(.5, 0), la=(60, 60), ra=ra, smile=.8, run=t*6 if off else 0), sash_on=not off)
    hx, hy = hand(-1, (60, 60), 380, 1440, .72); violin(ctx, hx + 20, hy - 40, .75, -.6)
    big_card(ctx, 540, 260, 'ГЕНИЙ', 35.25, t, bg=WHITE, size=90, rot=-.02)
    if off: big_card(ctx, 540, 420, 'ОТКАЗАЛСЯ!', 35.58, t, bg=RED, fg=WHITE, size=86, rot=.03)

def s15(ctx, t):  # ending
    cam(ctx, lerp(1.0, 1.06, smooth((t - 37.25)/2.3)), 540, 1000, t, 1); rays(ctx, t, base=hexc('#8E3B36'), col=(1, .8, .4))
    einstein(ctx, 360, 1440, .7, dict(look=(.6, 0), la=(25, 15), ra=(150 + 15*math.sin(t*8), 40), smile=1, brow=.4))
    bengurion(ctx, 780, 1440, .64, dict(look=(-.6, 0), la=(25, 15), ra=(25, 15), smile=.6, brow=.3), flip=-1)
    big_card(ctx, 540, 300, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 37.32, t, bg=RED, fg=WHITE, size=60)

_S = [(s1, 4.75), (s2, 6.25), (s3, 8.85), (s4, 11.9), (s5, 13.35), (s6, 16.9), (s7, 19.35), (s8, 22.55), (s9, 25.7), (s10, 28.35), (s11, 30.1), (s12, 31.9), (s13, 34.95), (s14, 37.25), (s15, 99)]
SCENES = []; _a = 0
for f, b in _S:
    b = DUR + .1 if b == 99 else b; SCENES.append((_a, b, f)); _a = b
CUTS = sorted([b for (a, b, f) in SCENES[:-1]])
