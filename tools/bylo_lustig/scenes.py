# ---------- «Как продали Эйфелеву башню»: Виктор Люстиг, Париж, 1925 ----------
def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05
TOWER = hexc('#9A5E3A'); TOWER2 = hexc('#74432A')
STONE = hexc('#E6D8BC'); STONE2 = hexc('#CDBB98'); ROOF = hexc('#5E6E84')
MONEY = hexc('#7FB07A'); MONEY2 = hexc('#4F8A55')

LUST = dict(top=hexc('#2B2D3A'), pants=hexc('#2B2D3A'), shoes=hexc('#151515'), buttons=hexc('#C9C0AC'), collar=hexc('#F1ECE0'), hair=hexc('#1E1B1A'), beardc=hexc('#1E1B1A'))
POIS = dict(top=hexc('#8E5A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), buttons=GOLD, belt=hexc('#3A2A1F'), hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), beardc=hexc('#7A4A2A'))
DEAL1 = dict(top=hexc('#4F6E5A'), pants=hexc('#3E4A5E'), shoes=hexc('#2A1E16'), buttons=GOLD, skin=SKIN2)
DEAL2 = dict(top=hexc('#5A5E78'), pants=hexc('#3A3A44'), shoes=hexc('#151515'), buttons=hexc('#C9C0AC'), hair=hexc('#9A9088'), brow=hexc('#6A6058'), beardc=hexc('#9A9088'))
DEAL3 = dict(top=hexc('#8E3B36'), pants=hexc('#2F3A4E'), shoes=hexc('#2A1E16'), buttons=GOLD)
COP = dict(top=hexc('#22305A'), pants=hexc('#22305A'), shoes=hexc('#111111'), buttons=GOLD, belt=hexc('#111111'))
WAIT = dict(top=hexc('#F1ECE0'), pants=hexc('#1E1B1A'), shoes=hexc('#111111'), belt=hexc('#1E1B1A'))

def tophat(ctx, x, y, s, col=hexc('#15151A')):
    hx, hy = x, y - 680*s
    setc(ctx, col); rrect(ctx, hx - 150*s, hy - 118*s, 300*s, 30*s, 12*s); ctx.fill()
    rrect(ctx, hx - 100*s, hy - 300*s, 200*s, 195*s, 14*s); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(hx - 100*s, hy - 150*s, 200*s, 28*s); ctx.fill()

def bowler(ctx, x, y, s, col=hexc('#3A2A20')):
    hx, hy = x, y - 680*s
    setc(ctx, col); ellipse(ctx, hx, hy - 110*s, 165*s, 28*s); ctx.fill()
    ctx.new_path(); ctx.arc(hx, hy - 112*s, 118*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()

def flatcap(ctx, x, y, s, col=hexc('#5B5A63')):
    hx, hy = x, y - 680*s
    setc(ctx, col); ctx.new_path(); ctx.arc(hx, hy - 95*s, 132*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    ellipse(ctx, hx + 90*s, hy - 95*s, 90*s, 22*s); ctx.fill()

def kepi(ctx, x, y, s):
    hx, hy = x, y - 680*s
    setc(ctx, hexc('#22305A')); rrect(ctx, hx - 105*s, hy - 230*s, 210*s, 130*s, 16*s); ctx.fill()
    setc(ctx, RED); ctx.rectangle(hx - 105*s, hy - 140*s, 210*s, 26*s); ctx.fill()
    setc(ctx, hexc('#111111')); ellipse(ctx, hx + 50*s, hy - 100*s, 120*s, 20*s); ctx.fill()

def lustig(ctx, x, y, s, pose, hat=True):
    d = dict(stache=True); d.update(pose); person(ctx, x, y, s, LUST, d)
    if hat: tophat(ctx, x, y, s)

def eiffel(ctx, x, base, s, col=TOWER, dark=TOWER2, rust=0.0, t=0.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    parts = []
    for side in (-1, 1):
        parts.append([(side*300, 0), (side*205, 0), (side*92, -340), (side*178, -340)])
    parts.append([(-178, -340), (178, -340), (62, -630), (-62, -630)])
    parts.append([(-56, -640), (56, -640), (14, -960), (-14, -960)])
    for poly in parts:
        ctx.new_path(); ctx.move_to(*poly[0])
        for p in poly[1:]: ctx.line_to(*p)
        ctx.close_path(); setc(ctx, col); ctx.fill_preserve()
        ctx.save(); ctx.clip(); setc(ctx, dark); ctx.set_line_width(7)
        for k in range(-30, 30):
            ctx.move_to(k*46 - 600, 0); ctx.line_to(k*46 + 600, -1200); ctx.stroke()
            ctx.move_to(k*46 + 600, 0); ctx.line_to(k*46 - 600, -1200); ctx.stroke()
        ctx.restore()
    # arch between the legs
    setc(ctx, col); ctx.set_line_width(26); ctx.new_path(); ctx.arc(0, 40, 250, math.pi*1.1, math.pi*1.9); ctx.stroke()
    # platforms
    setc(ctx, dark); ctx.rectangle(-200, -360, 400, 34); ctx.fill(); ctx.rectangle(-84, -652, 168, 24); ctx.fill()
    setc(ctx, col); ctx.rectangle(-24, -995, 48, 40); ctx.fill()
    setc(ctx, dark); ctx.rectangle(-5, -1080, 10, 90); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(-200, -362, 400, 8); ctx.fill()
    if rust > 0:
        setc(ctx, hexc('#C0602A', 0.9*rust))
        for (rx, ry, rr) in ((-210, -90, 26), (150, -200, 20), (-70, -470, 22), (30, -780, 14), (230, -40, 18), (-130, -250, 16)):
            circle(ctx, rx, ry, rr); ctx.fill()
    ctx.restore()

def sale_sign(ctx, x, y, s, txt, t_in, t, bg=YELLOW, fg=INK):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); sw = math.sin((t - t_in)*4)*0.08*math.exp(-(t - t_in)*1.2)
    ctx.save(); ctx.translate(x, y); ctx.rotate(sw); ctx.scale(k*s, k*s)
    setc(ctx, INK); ctx.set_line_width(5); ctx.move_to(0, -60); ctx.line_to(-120, 0); ctx.move_to(0, -60); ctx.line_to(120, 0); ctx.stroke()
    circle(ctx, 0, -60, 10); ctx.fill()
    font_face(ctx, 60); ext = ctx.text_extents(txt); w = ext.width + 80
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, -w/2 + 8, 8, w, 100, 18); ctx.fill()
    setc(ctx, bg); rrect(ctx, -w/2, 0, w, 100, 18); ctx.fill()
    ctext(ctx, 0, 74, txt, 60, fg)
    ctx.restore()

def haussmann(ctx, x, base, w, h, col=STONE):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, ROOF); ctx.move_to(x - 10, base - h); ctx.line_to(x + 30, base - h - 110); ctx.line_to(x + w - 30, base - h - 110); ctx.line_to(x + w + 10, base - h); ctx.close_path(); ctx.fill()
    setc(ctx, STONE2); ctx.rectangle(x, base - h, w, 18); ctx.fill(); ctx.rectangle(x, base - h*0.36, w, 14); ctx.fill()
    n = max(2, int(w//110))
    for i in range(n):
        wx = x + (i + 0.5)*w/n - 28
        setc(ctx, hexc('#F2D27A') if (i*7 + int(x)) % 3 == 0 else hexc('#4A5568'))
        for fy in (0.2, 0.45):
            rrect(ctx, wx, base - h + h*fy, 56, h*0.14, 6); ctx.fill()
        setc(ctx, hexc('#2A2A30')); ctx.rectangle(wx - 8, base - h + h*0.34, 72, 8); ctx.fill()
        setc(ctx, ROOF); rrect(ctx, wx + 8, base - h - 80, 40, 50, 8); ctx.fill()

def paris_bg(ctx, t, tower=True, top=hexc('#8FC0DA'), bot=hexc('#F6E6C6')):
    sky(ctx, top, bot)
    setc(ctx, (1, 1, 1, 0.7))
    for (cx, cy, r) in ((200, 250, 60), (280, 230, 80), (360, 260, 55), (820, 380, 50), (890, 360, 70)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()
    if tower: eiffel(ctx, 560, 1080, 0.8)
    haussmann(ctx, -260, 1300, 420, 560, STONE)
    haussmann(ctx, 840, 1300, 460, 600, hexc('#EADFC8'))
    cobbles(ctx, 1300, hexc('#A9A196'), hexc('#97907F'))

def banknotes(ctx, x, y, s, n=3, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for i in range(n):
        ctx.save(); ctx.translate(i*8, -i*14); ctx.rotate(-0.05 + i*0.04)
        setc(ctx, MONEY); rrect(ctx, -110, -55, 220, 110, 10); ctx.fill()
        setc(ctx, MONEY2); ctx.set_line_width(6); rrect(ctx, -95, -42, 190, 84, 8); ctx.stroke()
        circle(ctx, 0, 0, 28); ctx.fill()
        ctx.restore()
    ctx.restore()

def moneybag(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C7A86A')); ellipse(ctx, 0, 0, 110, 100); ctx.fill()
    ctx.move_to(-40, -90); ctx.line_to(40, -90); ctx.line_to(60, -150); ctx.line_to(-60, -150); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-48, -100, 96, 16); ctx.fill()
    ctext(ctx, 0, 34, 'F', 100, hexc('#5A3420'))
    ctx.restore()

def bulb(ctx, x, y, s, t, t_in):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(k*s, k*s)
    setc(ctx, (1, 0.9, 0.4, 0.35)); circle(ctx, 0, 0, 120 + 10*math.sin(t*10)); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, 0, 0, 75); ctx.fill()
    setc(ctx, hexc('#8A8A90')); rrect(ctx, -34, 60, 68, 50, 8); ctx.fill()
    setc(ctx, YELLOW); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a in range(8):
        aa = a*math.pi/4; ctx.move_to(math.cos(aa)*140, math.sin(aa)*140); ctx.line_to(math.cos(aa)*175, math.sin(aa)*175); ctx.stroke()
    ctx.restore()

def qmark(ctx, x, y, size, t, t_in):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctext(ctx, 0, 0, '?', size, YELLOW); ctx.restore()

def blush(ctx, x, y, s, a=0.6):
    setc(ctx, (0.9, 0.3, 0.3, a)); hy = y - 680*s
    circle(ctx, x - 78*s, hy + 52*s, 26*s); ctx.fill(); circle(ctx, x + 78*s, hy + 52*s, 26*s); ctx.fill()

# ---------- scenes ----------
def s1(ctx, t):  # hook 0-4.9: the Eiffel Tower for sale
    cam(ctx, lerp(1.0, 1.1, smooth(t/4.9)), 540, 1000, t, 1)
    sky(ctx, hexc('#7FB6D6'), hexc('#F6E2B8'))
    rays_a = 0.5 + 0.5*math.sin(t)
    eiffel(ctx, 540, 1330, 1.15)
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1320, 2700, 900); ctx.fill()
    setc(ctx, hexc('#7A9A5A')); ctx.rectangle(-800, 1320, 2700, 20); ctx.fill()
    sale_sign(ctx, 540, 1330 - 420*1.15 + 60, 1.0, 'ПРОДАЁТСЯ', 1.9, t, bg=YELLOW)
    big_card(ctx, 540, 250, 'НА МЕТАЛЛОЛОМ?', 2.5, t, bg=RED, fg=WHITE, size=70, rot=-0.02)
    qmark(ctx, 900, 560, 180, t, 3.6)

def s2(ctx, t):  # Paris 1925 4.9-7.8
    u = (t - 4.9)/2.9
    cam(ctx, lerp(1.0, 1.07, smooth(u)), 540, 1000, t, 1)
    paris_bg(ctx, t)
    # café awning
    setc(ctx, RED); ctx.rectangle(-260, 1000, 420, 60); ctx.fill()
    setc(ctx, WHITE)
    for i in range(6): ctx.rectangle(-260 + i*70, 1000, 35, 60); ctx.fill()
    for i, (o, ph, hatf) in enumerate(((DEAL3, 0.0, flatcap), (DEAL1, 1.7, bowler))):
        x = lerp(160 + i*620, 360 + i*380, u) if i == 0 else lerp(1000, 760, u)
        person(ctx, x, 1420 + i*10, 0.36, o, dict(run=t*7 + ph, look=(1 if i == 0 else -1, 0), flip=1 if i == 0 else -1))
        hatf(ctx, x, 1420 + i*10, 0.36)
    big_card(ctx, 540, 260, 'ПАРИЖ, 1925', 5.0, t, bg=WHITE, fg=INK, size=84, rot=0.02)

def cafe_bg(ctx):
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#E9D9B0')); rrect(ctx, 600, 300, 420, 520, 30); ctx.fill()
    setc(ctx, hexc('#9FC6DC')); rrect(ctx, 630, 330, 360, 460, 20); ctx.fill()
    eiffel(ctx, 810, 790, 0.42)
    setc(ctx, hexc('#E9D9B0')); ctx.rectangle(805, 330, 10, 460); ctx.fill(); ctx.rectangle(630, 550, 360, 10); ctx.fill()
    setc(ctx, hexc('#9C7448')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#8A6440'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1300, 8, 1200); ctx.fill()

def newspaper(ctx, x, y, s, rot=0.0, big=False, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -290, -370, 600, 760, 12); ctx.fill()
    setc(ctx, hexc('#F3EEDF')); rrect(ctx, -300, -380, 600, 760, 12); ctx.fill()
    ctext(ctx, 0, -290, 'ГАЗЕТА', 78, INK)
    setc(ctx, INK); ctx.rectangle(-260, -260, 520, 8); ctx.fill()
    if big:
        setc(ctx, hexc('#DCE6EA')); ctx.rectangle(-260, -230, 520, 380); ctx.fill()
        eiffel(ctx, 0, 140, 0.34, rust=1.0)
        ctext(ctx, 0, 230, 'БАШНЯ', 64, RED)
        ctext(ctx, 0, 300, 'ВЕТШАЕТ!', 64, RED)
    else:
        setc(ctx, hexc('#BDB6A4'))
        for k in range(9): ctx.rectangle(-260, -220 + k*55, 520, 18); ctx.fill()
    ctx.restore()

def s3(ctx, t):  # swindler Victor Lustig reads the paper 7.8-10.2
    cam(ctx, lerp(1.0, 1.06, smooth((t - 7.8)/2.4)), 540, 1000, t, 1)
    cafe_bg(ctx)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(80, 1100, 360, 34); ctx.fill(); ctx.rectangle(240, 1134, 40, 180); ctx.fill()
    setc(ctx, WHITE); ellipse(ctx, 200, 1090, 50, 14); ctx.fill(); setc(ctx, hexc('#5A3420')); rrect(ctx, 175, 1040, 50, 50, 10); ctx.fill()
    lustig(ctx, 540, 1420, 0.5, dict(look=(-0.6, 0.4), la=(120, 50), ra=(120, 50), brow=0.3, smile=0.4 if t > 9.0 else 0))
    newspaper(ctx, 450, 1230, 0.36, rot=-0.08)
    tag_card(ctx, 140, 260, 800, 'МОШЕННИК', 'ВИКТОР ЛЮСТИГ', RED, 8.0, t, col2=RED, icon='Л')

def s4(ctx, t):  # newspaper close-up: tower crumbling, repairs cost a fortune; a plan 10.2-14.1
    cam(ctx, lerp(1.0, 1.08, smooth((t - 10.2)/3.9)), 540, 960, t, 1)
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#4A2A18'))
    for i in range(-6, 16): ctx.rectangle(-800, i*160, 2700, 8); ctx.fill()
    newspaper(ctx, 540, 820, 1.1, rot=0.03, big=True, t=t)
    if t > 11.4:
        for k in range(4):
            tk = 11.4 + k*0.18
            if t > tk:
                kk = back_out((t - tk)/0.3)
                ctx.save(); ctx.translate(160 + k*250, 330); ctx.scale(kk, kk); banknotes(ctx, 0, 0, 0.6, 2, -0.2 + k*0.15); ctx.restore()
        big_card(ctx, 540, 200, 'РЕМОНТ = ОГРОМНЫЕ ДЕНЬГИ', 11.5, t, bg=YELLOW, fg=INK, size=50, rot=-0.02)
    if t > 12.8:
        bulb(ctx, 880, 1310, 0.75, t, 13.15)
        big_card(ctx, 400, 1330, 'ПЛАН!', 13.5, t, bg=GREEN, fg=WHITE, size=72, rot=0.03)

def stamp(ctx, x, y, s, k):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#5A3420')); rrect(ctx, -30, -200 - 140*k, 60, 130, 20); ctx.fill(); ellipse(ctx, 0, -210 - 140*k, 60, 40); ctx.fill()
    setc(ctx, hexc('#2A2A30')); rrect(ctx, -80, -80 - 140*k, 160, 70, 10); ctx.fill()
    ctx.restore()

def s5(ctx, t):  # forges letterheads, poses as an important official 14.1-17.55
    cam(ctx, lerp(1.0, 1.06, smooth((t - 14.1)/3.45)), 540, 1000, t, 1)
    setc(ctx, hexc('#6A4A6A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E405E'))
    for i in range(-6, 16): ctx.rectangle(i*140, -400, 60, 1800); ctx.fill()
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 1050, 2700, 60); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-800, 1110, 2700, 1400); ctx.fill()
    if t < 15.9:
        # letterhead on the desk, stamp comes down
        ctx.save(); ctx.translate(540, 760)
        setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -262, -332, 540, 700, 10); ctx.fill()
        setc(ctx, hexc('#FBF8F0')); rrect(ctx, -270, -340, 540, 700, 10); ctx.fill()
        ctext(ctx, 0, -250, 'МИНИСТЕРСТВО', 50, hexc('#2F4A6B'))
        setc(ctx, hexc('#2F4A6B')); ctx.rectangle(-220, -220, 440, 6); ctx.fill()
        setc(ctx, hexc('#C9C0AC'))
        for k in range(6): ctx.rectangle(-220, -170 + k*50, 440 - (k % 2)*120, 14); ctx.fill()
        ph = ((t - 14.3) % 0.7)/0.7 if t > 14.3 else 0
        hits = int((t - 14.3)/0.7) + 1 if t > 14.6 else 0
        for h in range(min(hits, 2)):
            setc(ctx, (0.85, 0.25, 0.2, 0.85)); ctx.set_line_width(10); circle(ctx, 120 - h*240, 220, 70); ctx.stroke()
            circle(ctx, 120 - h*240, 220, 42); ctx.stroke()
        k = abs(math.sin(ph*math.pi))
        stamp(ctx, 120 if hits % 2 == 0 else -120, 220, 1.0, k)
        ctx.restore()
        big_card(ctx, 540, 1250, 'ФАЛЬШИВЫЕ БЛАНКИ', 14.6, t, bg=RED, fg=WHITE, size=56, rot=-0.02)
    else:
        u = smooth((t - 15.9)/0.5)
        lustig(ctx, 540, 1420, 0.56, dict(look=(0, -0.2), smile=0.5, brow=-0.5, la=(20, 10), ra=(lerp(20, 150, u), lerp(10, 40, u)), lid=0.3))
        # official sash + medal
        setc(ctx, hexc('#2F4A6B')); ctx.save(); ctx.translate(540, 1420 - 260*0.56 - 150*0.56); ctx.rotate(-0.5); ctx.rectangle(-110*0.56, -20*0.56, 220*0.56, 44*0.56); ctx.fill(); ctx.restore()
        setc(ctx, GOLD); circle(ctx, 540 - 40*0.56, 1420 - 260*0.56 - 210*0.56, 20); ctx.fill()
        tag_card(ctx, 140, 260, 800, 'ВАЖНЫЙ', 'ЧИНОВНИК', hexc('#2F4A6B'), 16.5, t, col2=hexc('#2F4A6B'), icon='Ч')

def crillon(ctx, t):
    sky(ctx, hexc('#9CC3D6'), hexc('#F6E6C6'))
    eiffel(ctx, 980, 900, 0.45)
    setc(ctx, STONE); ctx.rectangle(-200, 380, 1480, 920); ctx.fill()
    setc(ctx, STONE2); ctx.rectangle(-200, 360, 1480, 40); ctx.fill(); ctx.rectangle(-200, 820, 1480, 30); ctx.fill()
    # pediment
    setc(ctx, STONE2); ctx.move_to(200, 360); ctx.line_to(540, 220); ctx.line_to(880, 360); ctx.close_path(); ctx.fill()
    # colonnade
    for i in range(9):
        cx = 120 + i*105
        setc(ctx, hexc('#F3EADB')); ctx.rectangle(cx - 22, 400, 44, 420); ctx.fill()
        setc(ctx, STONE2); ctx.rectangle(cx - 30, 400, 60, 20); ctx.fill(); ctx.rectangle(cx - 30, 800, 60, 20); ctx.fill()
        if i < 8:
            setc(ctx, hexc('#4A5568')); rrect(ctx, cx + 22, 470, 61, 280, 8); ctx.fill()
    # arcade ground floor
    for i in range(7):
        ax = 80 + i*155
        setc(ctx, hexc('#3A3A44') if i != 3 else hexc('#5A3420')); ctx.new_path(); ctx.move_to(ax, 1300); ctx.line_to(ax, 1000)
        ctx.arc(ax + 55, 1000, 55, math.pi, 2*math.pi); ctx.line_to(ax + 110, 1300); ctx.close_path(); ctx.fill()
        if i != 3:
            setc(ctx, hexc('#F2D27A')); rrect(ctx, ax + 15, 1010, 80, 120, 8); ctx.fill()
    cobbles(ctx, 1300, hexc('#A9A196'), hexc('#97907F'))
    setc(ctx, RED); ctx.rectangle(455, 1300, 170, 600); ctx.fill()

def s6(ctx, t):  # invites scrap dealers to the Hôtel de Crillon 17.55-21.0
    u = (t - 17.55)/3.45
    cam(ctx, lerp(1.0, 1.06, smooth(u)), 540, 1000, t, 1)
    crillon(ctx, t)
    for i, (o, hf, x0, x1) in enumerate(((DEAL1, bowler, -150, 330), (DEAL2, flatcap, 1250, 760), (POIS, bowler, -350, 150))):
        x = lerp(x0, x1, smooth(clamp(u*1.4 - i*0.15)))
        walking = 0 < u*1.4 - i*0.15 < 1
        fl = 1 if x1 > x0 else -1
        person(ctx, x, 1430 + (i % 2)*20, 0.4, o, dict(run=t*8 if walking else 0, look=(fl, 0), flip=fl, beard=50 if o is DEAL2 else None, stache=o is POIS))
        hf(ctx, x, 1430 + (i % 2)*20, 0.4)
    # letters flying in
    for k in range(3):
        tk = 17.7 + k*0.4
        if t > tk:
            uu = clamp((t - tk)/0.8)
            ex = lerp(540, 250 + k*290, uu); ey = lerp(1300, 950 - 60*k, uu) - math.sin(uu*math.pi)*200
            ctx.save(); ctx.translate(ex, ey); ctx.rotate(math.sin(t*6 + k)*0.2)
            setc(ctx, hexc('#FBF8F0')); rrect(ctx, -60, -40, 120, 80, 6); ctx.fill()
            setc(ctx, RED); ctx.move_to(-60, -40); ctx.line_to(0, 10); ctx.line_to(60, -40); ctx.set_line_width(5); ctx.stroke(); circle(ctx, 0, 8, 12); ctx.fill()
            ctx.restore()
    big_card(ctx, 540, 150, 'ТОРГОВЦЫ МЕТАЛЛОМ', 18.3, t, bg=WHITE, fg=INK, size=56, rot=0.02)
    big_card(ctx, 540, 320, 'ОТЕЛЬ «КРИЙОН»', 20.4, t, bg=YELLOW, fg=INK, size=64, rot=-0.02)

def salon(ctx):
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#7A302C'))
    for i in range(-6, 16): ctx.rectangle(i*120, -400, 50, 1800); ctx.fill()
    setc(ctx, GOLD); ctx.rectangle(-800, 140, 2700, 20); ctx.fill(); ctx.rectangle(-800, 1000, 2700, 16); ctx.fill()
    # chandelier
    setc(ctx, GOLD); ctx.rectangle(536, -100, 8, 230); ctx.fill(); ellipse(ctx, 540, 140, 150, 26); ctx.fill()
    setc(ctx, hexc('#FFF2B0'))
    for k in range(5): circle(ctx, 420 + k*60, 110, 14); ctx.fill()
    # painting of the tower on the wall
    setc(ctx, GOLD); rrect(ctx, 330, 300, 420, 440, 10); ctx.fill()
    setc(ctx, hexc('#9FC6DC')); ctx.rectangle(355, 325, 370, 390); ctx.fill()
    eiffel(ctx, 540, 715, 0.37)
    setc(ctx, hexc('#6E4A2E')); ctx.rectangle(-800, 1300, 2700, 1200); ctx.fill()

def s7(ctx, t):  # "the tower will be demolished, 7000 tons of iron, shh, state secret" 21.0-25.8
    cam(ctx, lerp(1.0, 1.07, smooth((t - 21.0)/4.8)), 540, 1000, t, 1)
    salon(ctx)
    shh = t > 24.0
    # dealers on the left and right, listening
    for (x, o, hf, fl, bd) in ((140, DEAL1, bowler, 1, None), (940, DEAL2, flatcap, -1, 50)):
        person(ctx, x, 1430, 0.38, o, dict(look=(fl, 0), flip=fl, beard=bd, mouth=0.5 if t > 22.5 else 0.05, brow=0.7 if t > 22.5 else 0))
        hf(ctx, x, 1430, 0.38)
    lustig(ctx, 540, 1430, 0.5, dict(look=(0, 0), mouth=mtalk(t, 21.1, 25.6, 13) if not shh else 0.05, brow=0.5,
                                     la=(25, 10), ra=(150, 175) if shh else (lerp(60, 130, 0.5 + 0.5*math.sin(t*3)), 20)))
    if 22.4 < t < 24.0:
        big_card(ctx, 540, 250, '7000 ТОНН ЖЕЛЕЗА', 22.45, t, bg=YELLOW, fg=INK, size=62, rot=-0.02)
    elif t <= 22.4:
        big_card(ctx, 540, 250, 'БАШНЮ СНЕСУТ', 21.5, t, bg=RED, fg=WHITE, size=72, rot=0.02)
    if shh:
        big_card(ctx, 540, 250, 'ТСС!', 24.05, t, bg=WHITE, fg=INK, size=90, rot=0.03)
        big_card(ctx, 540, 450, 'ГОСУДАРСТВЕННАЯ ТАЙНА', 24.7, t, bg=hexc('#2F4A6B'), fg=WHITE, size=50, rot=-0.02)

def s8(ctx, t):  # Poisson wants the deal so badly he also bribes the "official" 25.8-30.4
    cam(ctx, lerp(1.0, 1.08, smooth((t - 25.8)/4.6)), 540, 1000, t, 1)
    salon(ctx)
    give = smooth((t - 28.5)/0.6)
    person(ctx, 300, 1430, 0.5, POIS, dict(look=(1, -0.2), stache=True, smile=0.7 if t < 28.4 else 0.3, brow=0.6, la=(25, 10), ra=(lerp(40, 95, give), lerp(20, 0, give)), sweat=t > 28.4))
    bowler(ctx, 300, 1430, 0.5)
    lustig(ctx, 790, 1430, 0.5, dict(look=(-1, 0), smile=0.8 if t > 29.2 else 0.2, brow=-0.4 if t > 29.2 else 0, la=(lerp(30, 90, give), lerp(20, 0, give)), ra=(25, 10), lid=0.3, flip=-1))
    bx = lerp(430, 590, give); by = 1430 - 260*0.5 - 140*0.5
    banknotes(ctx, bx, by, 0.55, 3, 0.1)
    tag_card(ctx, 140, 230, 800, 'ТОРГОВЕЦ', 'АНДРЕ ПУАССОН', hexc('#8E5A3A'), 25.95, t, col2=hexc('#8E5A3A'), icon='П')
    big_card(ctx, 540, 520, 'ВЗЯТКА!', 29.85, t, bg=RED, fg=WHITE, size=80, rot=0.03)

def car(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#2F4A6B')); rrect(ctx, -300, -170, 600, 120, 30); ctx.fill()
    rrect(ctx, -170, -300, 300, 150, 24); ctx.fill()
    setc(ctx, hexc('#9FC6DC')); rrect(ctx, -140, -280, 110, 100, 12); ctx.fill(); rrect(ctx, -10, -280, 110, 100, 12); ctx.fill()
    setc(ctx, GOLD); circle(ctx, 290, -130, 22); ctx.fill()
    for wx in (-190, 190): wheel(ctx, wx, -40, 70, -t*12); setc(ctx, hexc('#1E1B1A')); ctx.set_line_width(20); circle(ctx, wx, -40, 74); ctx.stroke()
    ctx.restore()

def s9(ctx, t):  # takes the money and leaves for Austria 30.4-32.9
    u = (t - 30.4)/2.5
    cam(ctx, lerp(1.0, 1.05, smooth(u)), 540, 1000, t, 2)
    sky(ctx, hexc('#8FC0DA'), hexc('#F6E6C6'))
    setc(ctx, hexc('#8FA86A')); ctx.move_to(-800, 1100); ctx.curve_to(0, 980, 600, 1060, 1900, 980); ctx.line_to(1900, 2400); ctx.line_to(-800, 2400); ctx.close_path(); ctx.fill()
    eiffel(ctx, 140, 1080, 0.35)
    setc(ctx, hexc('#8A8478')); ctx.rectangle(-800, 1260, 2700, 160); ctx.fill()
    setc(ctx, WHITE)
    for i in range(-4, 14): ctx.rectangle(i*160 - (t*600) % 160, 1335, 80, 12); ctx.fill()
    # signpost
    setc(ctx, hexc('#5A3420')); ctx.rectangle(880, 640, 20, 620); ctx.fill()
    setc(ctx, WHITE); ctx.move_to(700, 600); ctx.line_to(990, 600); ctx.line_to(1040, 660); ctx.line_to(990, 720); ctx.line_to(700, 720); ctx.close_path(); ctx.fill()
    ctext(ctx, 860, 682, 'АВСТРИЯ', 46, INK)
    cx = lerp(150, 980, smooth((t - 31.0)/1.9)) if t > 31.0 else 150
    # Lustig in the car with the money bag
    lustig(ctx, cx + 20, 1260 - 120*0.9 + 0, 0.3, dict(look=(1, 0), smile=0.9, la=(160, 20), ra=(25, 10)))
    moneybag(ctx, cx - 80, 1260 - 330, 0.45)
    car(ctx, cx, 1300, 0.9, t)
    if t > 31.0:
        setc(ctx, (0.8, 0.8, 0.8, 0.6))
        for k in range(4): circle(ctx, cx - 330 - k*60, 1250 - k*10, 30 + k*10); ctx.fill()
    big_card(ctx, 540, 260, 'В АВСТРИЮ!', 32.2, t, bg=YELLOW, fg=INK, size=80, rot=-0.02)

def s10(ctx, t):  # Poisson too ashamed to go to the police 32.9-35.75
    cam(ctx, lerp(1.0, 1.06, smooth((t - 32.9)/2.85)), 540, 1000, t, 1)
    sky(ctx, hexc('#8FC0DA'), hexc('#F6E6C6'))
    haussmann(ctx, -200, 1300, 600, 800, hexc('#E3D6BE'))
    setc(ctx, hexc('#2F4A6B')); rrect(ctx, 30, 520, 340, 90, 12); ctx.fill()
    ctext(ctx, 200, 585, 'ПОЛИЦИЯ', 50, WHITE)
    setc(ctx, hexc('#5A3420')); ctx.new_path(); ctx.move_to(110, 1300); ctx.line_to(110, 1000); ctx.arc(200, 1000, 90, math.pi, 2*math.pi); ctx.line_to(290, 1300); ctx.close_path(); ctx.fill()
    haussmann(ctx, 700, 1300, 500, 700, STONE)
    cobbles(ctx, 1300, hexc('#A9A196'), hexc('#97907F'))
    person(ctx, 200, 1300, 0.3, COP, dict(look=(1, 0)))
    kepi(ctx, 200, 1300, 0.3)
    turn = t > 34.6
    fl = 1 if turn else -1
    px = 680 + (smooth((t - 34.6)/1.0)*300 if turn else 0)
    person(ctx, px, 1430, 0.5, POIS, dict(look=(fl*-1 if not turn else 1, 0.4), flip=fl, stache=True, brow=0.9, mouth=0.1, run=t*8 if turn else 0, la=(25, 10), ra=(25, 10) if turn else (150, 175)))
    bowler(ctx, px, 1430, 0.5)
    blush(ctx, px, 1430, 0.5, 0.5 + 0.3*math.sin(t*6))
    big_card(ctx, 540, 260, 'СТЫДНО!', 33.85, t, bg=hexc('#E39A9A'), fg=INK, size=84, rot=0.03)
    if t > 34.9: big_card(ctx, 760, 440, 'В ПОЛИЦИЮ? НЕТ!', 34.95, t, bg=WHITE, fg=RED, size=46, rot=-0.03)

def s11(ctx, t):  # half a year later he comes back to sell it again 35.75-39.4
    cam(ctx, lerp(1.0, 1.07, smooth((t - 35.75)/3.65)), 540, 1000, t, 1)
    sky(ctx, hexc('#E3A07A'), hexc('#F6E2B8'))
    eiffel(ctx, 540, 1250, 0.95)
    setc(ctx, hexc('#8FA86A')); ctx.rectangle(-800, 1240, 2700, 900); ctx.fill()
    big_card(ctx, 540, 230, 'ЧЕРЕЗ ПОЛГОДА', 35.9, t, bg=WHITE, fg=INK, size=70, rot=0.02)
    lx = lerp(-200, 260, smooth((t - 36.4)/1.0))
    lustig(ctx, lx, 1440, 0.48, dict(look=(1, -0.3), smile=0.9, run=t*8 if t < 37.4 else 0, la=(25, 10), ra=(150, 30) if t > 37.4 else (25, 10), lid=0.3 if t > 38.2 else 0))
    sale_sign(ctx, 540, 1250 - 420*0.95 + 60, 0.95, 'ПРОДАЁТСЯ', 37.8, t)
    big_card(ctx, 790, 1080, 'ЕЩЁ РАЗ!', 38.85, t, bg=RED, fg=WHITE, size=64, rot=0.04)

def s12(ctx, t):  # ending 39.4-end
    cam(ctx, lerp(1.0, 1.06, smooth((t - 39.4)/2.2)), 540, 1000, t, 1)
    rays(ctx, t, base=hexc('#2F4A6B'), col=(0.96, 0.75, 0.24))
    eiffel(ctx, 540, 1060, 0.62)
    lustig(ctx, 540, 1420, 0.5, dict(look=(0, -0.2), smile=1.0, la=(170, 10), ra=(170, 10)))
    banknotes(ctx, 540 - 230, 1420 - 260*0.5 - 260*0.5 - 270*0.5, 0.4, 2, -0.3)
    banknotes(ctx, 540 + 230, 1420 - 260*0.5 - 260*0.5 - 270*0.5, 0.4, 2, 0.3)
    big_card(ctx, 540, 230, 'ВОТ ТАКОЕ БЫЛО ДЕЛО', 39.55, t, bg=RED, fg=WHITE, size=60)

SCENES = [(0.0, 4.9, s1), (4.9, 7.8, s2), (7.8, 10.2, s3), (10.2, 14.1, s4), (14.1, 17.55, s5), (17.55, 21.0, s6),
          (21.0, 25.8, s7), (25.8, 30.4, s8), (30.4, 32.9, s9), (32.9, 35.75, s10), (35.75, 39.4, s11), (39.4, DUR + 0.1, s12)]
CUTS = [b for (a, b, f) in SCENES[:-1]]
