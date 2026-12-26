exec(open('helpers.py').read())

# --- outfits: England, 1640s–1660 ---
CROM = dict(top=hexc('#8A6A44'), sleeve=hexc('#7A5A38'), pants=hexc('#4A3A2E'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'),
            hair=hexc('#6A4A2E'), brow=hexc('#4A2E1E'), beardc=hexc('#6A4A2E'), belt=hexc('#C98E3A'))
PUR1 = dict(top=hexc('#26262C'), pants=hexc('#1E1E24'), shoes=hexc('#111111'), collar=hexc('#F6F2E8'), hair=hexc('#3A2A20'), brow=hexc('#2A1E16'))
PUR2 = dict(PUR1, top=hexc('#33323A'), hair=hexc('#7A7068'), brow=hexc('#5A5550'))
PURL = dict(kind='dress', top=hexc('#2E2E36'), skirt=hexc('#26262E'), apron=hexc('#F1ECE0'), lady=True, hair=hexc('#3A2A1E'), brow=hexc('#2A1E16'),
            shoes=hexc('#111111'), collar=hexc('#F6F2E8'), coifc=hexc('#F6F2E8'))
MAYOR = dict(kind='robe', top=hexc('#A8322E'), shoes=hexc('#151515'), trim=hexc('#F1ECE0'), collar=hexc('#F1ECE0'), hair=hexc('#8A8078'),
             brow=hexc('#6A6058'), beardc=hexc('#8A8078'))
SOLD = dict(top=hexc('#B8352E'), sleeve=hexc('#A82E28'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#5A3A26'), collar=hexc('#E9E2CF'),
            buttons=hexc('#E2C26A'))
SOLD2 = dict(SOLD, skin=SKIN2)
KING = dict(kind='robe', top=hexc('#B0302E'), shoes=hexc('#151515'), trim=hexc('#F6F2EA'), collar=hexc('#F6F2EA'), hair=hexc('#1A1616'), brow=hexc('#1A1616'))
SPEAK = dict(kind='robe', top=hexc('#1E1E24'), shoes=hexc('#111111'), trim=hexc('#1E1E24'), collar=hexc('#F6F2E8'), hair=hexc('#E4E0D8'), brow=hexc('#9A948C'))
SHOPK = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), apron=None, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'))
TOWN = [MAN1, LADY2, MAN2, LADY3, MAN3]

def capotain(ctx, x, y, s, col=hexc('#1A1A1E'), band=hexc('#3A3A42')):
    """Puritan tall-crowned hat with buckle; (x,y) = person's feet"""
    hy = y - 680*s
    setc(ctx, col)
    ctx.move_to(x - 118*s, hy - 92*s); ctx.line_to(x - 96*s, hy - 310*s); ctx.curve_to(x - 60*s, hy - 330*s, x + 60*s, hy - 330*s, x + 96*s, hy - 310*s)
    ctx.line_to(x + 118*s, hy - 92*s); ctx.close_path(); ctx.fill()
    ellipse(ctx, x, hy - 92*s, 185*s, 30*s); ctx.fill()
    setc(ctx, band); ctx.rectangle(x - 114*s, hy - 150*s, 228*s, 40*s); ctx.fill()
    setc(ctx, GOLD); ctx.set_line_width(9*s); ctx.rectangle(x - 26*s, hy - 156*s, 52*s, 52*s); ctx.stroke()

def pothelmet(ctx, x, y, s, col=hexc('#9AA0A6'), dark=hexc('#70767C')):
    """'lobster-pot' helmet of the New Model Army: dome, front peak, neck guard"""
    hy = y - 680*s
    setc(ctx, dark)
    for side in (-1, 1):
        ctx.move_to(x + side*112*s, hy - 40*s); ctx.line_to(x + side*150*s, hy - 30*s); ctx.line_to(x + side*160*s, hy + 70*s); ctx.line_to(x + side*120*s, hy + 60*s); ctx.close_path(); ctx.fill()
    setc(ctx, col); ctx.new_path(); ctx.arc(x, hy - 40*s, 138*s, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, dark); rrect(ctx, x - 142*s, hy - 52*s, 284*s, 24*s, 10*s); ctx.fill()
    ctx.move_to(x - 120*s, hy - 32*s); ctx.line_to(x + 120*s, hy - 32*s); ctx.line_to(x + 90*s, hy - 6*s); ctx.line_to(x - 90*s, hy - 6*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#C4C9CE')); ctx.rectangle(x - 6*s, hy - 176*s, 12*s, 130*s); ctx.fill()

def pike(ctx, x, y_hand, s, up=900):
    setc(ctx, hexc('#6E4428')); ctx.rectangle(x - 9*s, y_hand - up*s, 18*s, (up + 420)*s); ctx.fill()
    setc(ctx, hexc('#C4C9CE')); ctx.move_to(x - 22*s, y_hand - up*s); ctx.line_to(x, y_hand - (up + 110)*s); ctx.line_to(x + 22*s, y_hand - up*s); ctx.close_path(); ctx.fill()

def crown(ctx, x, y, s):
    """crown sitting on head of person whose feet are at (x,y)"""
    hy = y - 680*s - 112*s
    setc(ctx, GOLD); ctx.move_to(x - 100*s, hy); ctx.line_to(x - 110*s, hy - 110*s); ctx.line_to(x - 55*s, hy - 55*s); ctx.line_to(x, hy - 130*s)
    ctx.line_to(x + 55*s, hy - 55*s); ctx.line_to(x + 110*s, hy - 110*s); ctx.line_to(x + 100*s, hy); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B8862E')); ctx.rectangle(x - 100*s, hy - 26*s, 200*s, 26*s); ctx.fill()
    setc(ctx, RED); circle(ctx, x, hy - 13*s, 11*s); ctx.fill()
    setc(ctx, hexc('#3F7FC0')); circle(ctx, x - 55*s, hy - 13*s, 9*s); ctx.fill(); circle(ctx, x + 55*s, hy - 13*s, 9*s); ctx.fill()
    setc(ctx, WHITE)
    for dx, dy in ((-110, -110), (0, -130), (110, -110)): circle(ctx, x + dx*s, hy + dy*s, 12*s); ctx.fill()

def curls(ctx, x, y, s, col):
    """long curly wig falling to the shoulders (Charles II)"""
    hy = y - 680*s; setc(ctx, col)
    for side in (-1, 1):
        for i in range(5):
            circle(ctx, x + side*(128 + (i % 2)*16)*s, hy - 30*s + i*48*s, 42*s); ctx.fill()

def long_hair(ctx, x, y, s, col):
    """straight shoulder-length hair (Cromwell)"""
    hy = y - 680*s; setc(ctx, col)
    for side in (-1, 1):
        rrect(ctx, x + (side*130 - 22)*s, hy - 60*s, 44*s, 190*s, 18*s); ctx.fill()

def crom_face(ctx, x, y, s):
    hy = y - 680*s
    mous(ctx, x, y, s*0.8, col=CROM['beardc'])
    setc(ctx, CROM['beardc']); ctx.move_to(x - 14*s, hy + 100*s); ctx.line_to(x + 14*s, hy + 100*s); ctx.line_to(x, hy + 128*s); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B07A5A')); circle(ctx, x + 62*s, hy + 52*s, 9*s); ctx.fill()   # the famous wart

def chain(ctx, x, y, s):
    """mayor's gold chain of office"""
    by = y - 260*s - 290*s
    setc(ctx, GOLD); ctx.set_line_width(14*s); ctx.new_path(); ctx.arc(x, by, 110*s, 0.15*math.pi, 0.85*math.pi); ctx.stroke()
    circle(ctx, x, by + 120*s, 26*s); ctx.fill()

def holly(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for side in (-1, 1):
        ctx.save(); ctx.rotate(side*0.5)
        setc(ctx, hexc('#2F7A46')); ctx.move_to(0, 0)
        pts = [(18, -20), (8, -40), (24, -62), (10, -84), (24, -108), (0, -130), (-24, -108), (-10, -84), (-24, -62), (-8, -40), (-18, -20)]
        for px, py in pts: ctx.line_to(px*1.2, py)
        ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#24603A')); ctx.rectangle(-2, -120, 4, 112); ctx.fill()
        ctx.restore()
    setc(ctx, hexc('#D3322B'))
    for bx, by in ((-12, 2), (12, 2), (0, -14)): circle(ctx, bx, by, 13); ctx.fill()
    ctx.restore()

def pudding(ctx, x, y, s):
    """round plum pudding on a plate; (x,y) = plate centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#E9E2CF')); ellipse(ctx, 0, 0, 170, 34); ctx.fill()
    setc(ctx, hexc('#5A3020')); ctx.new_path(); ctx.arc(0, -10, 120, math.pi, 2*math.pi); ctx.curve_to(120, 10, -120, 10, -120, -10); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#3E2016'))
    for px, py in ((-60, -40), (20, -70), (60, -30), (-20, -90), (-80, -16), (40, -100)): circle(ctx, px, py, 9); ctx.fill()
    setc(ctx, hexc('#F6F0E0')); ctx.move_to(-70, -98); ctx.curve_to(-40, -135, 40, -135, 70, -98)
    ctx.curve_to(60, -70, 50, -86, 40, -64); ctx.curve_to(30, -86, 10, -80, 0, -70); ctx.curve_to(-10, -90, -40, -80, -50, -60); ctx.curve_to(-55, -86, -66, -80, -70, -98); ctx.close_path(); ctx.fill()
    ctx.restore()
    holly(ctx, x, y - 126*s, 0.55*s)

def goose(ctx, x, y, s):
    """roast goose on a platter; (x,y) = platter centre"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#C9C0AC')); ellipse(ctx, 0, 0, 200, 40); ctx.fill()
    setc(ctx, hexc('#B8682E')); ellipse(ctx, 0, -60, 150, 80); ctx.fill()
    setc(ctx, hexc('#D98A40')); ellipse(ctx, -20, -80, 90, 40); ctx.fill()
    setc(ctx, hexc('#A85A26'))
    for side in (-1, 1):
        ctx.save(); ctx.translate(side*120, -90); ctx.rotate(side*0.6); ellipse(ctx, 0, 0, 34, 60); ctx.fill(); ctx.restore()
        setc(ctx, hexc('#F1ECE0')); circle(ctx, side*150, -150, 14); ctx.fill(); setc(ctx, hexc('#A85A26'))
    ctx.restore()

def candle2(ctx, x, y, s, t):
    setc(ctx, hexc('#F1E8CF')); ctx.rectangle(x - 16*s, y - 120*s, 32*s, 120*s); ctx.fill()
    fl = 1 + 0.15*math.sin(t*13 + x)
    setc(ctx, (1, .8, .3, .35)); circle(ctx, x, y - 150*s, 40*s*fl); ctx.fill()
    setc(ctx, YELLOW); ellipse(ctx, x, y - 148*s, 12*s, 26*s*fl); ctx.fill()

def no_sign(ctx, x, y, r, k=1.0):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    setc(ctx, RED); ctx.set_line_width(r*0.18); circle(ctx, 0, 0, r); ctx.stroke()
    ctx.move_to(-r*0.7, -r*0.7); ctx.line_to(r*0.7, r*0.7); ctx.stroke()
    ctx.restore()

def stamp(ctx, cx, cy, txt, t_in, t, size=92, rot=-0.18, col=RED):
    if t < t_in: return
    k = 1 + 0.8*(1 - smooth((t - t_in)/0.18))
    a = clamp((t - t_in)/0.1)
    font_face(ctx, size); ext = ctx.text_extents(txt); w = ext.width + 90; h = size*1.6
    ctx.save(); ctx.identity_matrix(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k)
    setc(ctx, (1, 1, 1, .85*a)); rrect(ctx, -w/2, -h/2, w, h, 22); ctx.fill()
    setc(ctx, col[:3] + (a,)); ctx.set_line_width(14); rrect(ctx, -w/2 + 12, -h/2 + 12, w - 24, h - 24, 16); ctx.stroke()
    ctext(ctx, 0, size*0.36, txt, size, col[:3] + (a,))
    ctx.restore()

def scroll(ctx, x, y, s, rot=0.0, l1='УКАЗ', l2='РОЖДЕСТВО', l3='ОТМЕНЕНО'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -150, -190, 310, 400, 12); ctx.fill()
    setc(ctx, hexc('#F3E6C4')); ctx.rectangle(-160, -200, 320, 400); ctx.fill()
    setc(ctx, hexc('#D9C49A')); ellipse(ctx, 0, -200, 175, 24); ctx.fill(); ellipse(ctx, 0, 200, 175, 24); ctx.fill()
    ctext(ctx, 0, -110, l1, 44, INK); ctext(ctx, 0, -20, l2, 40, INK)
    ctext(ctx, 0, 70, l3, 40, RED)
    setc(ctx, hexc('#9E2A24')); circle(ctx, 70, 140, 30); ctx.fill()
    ctx.restore()

def table(ctx, x, top, w, col=hexc('#7A4A2A'), cloth=hexc('#F1ECE0')):
    setc(ctx, col); ctx.rectangle(x - w/2 + 30, top, 40, 330); ctx.fill(); ctx.rectangle(x + w/2 - 70, top, 40, 330); ctx.fill()
    setc(ctx, cloth); rrect(ctx, x - w/2, top - 20, w, 110, 14); ctx.fill()
    setc(ctx, hexc('#E2D8C0')); ctx.rectangle(x - w/2, top + 60, w, 30); ctx.fill()

def interior(ctx, wall=hexc('#8A6A4A'), beam=hexc('#5E4430'), floor=hexc('#6E4A30')):
    setc(ctx, wall); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, beam)
    for i in range(-6, 16): ctx.rectangle(i*220, -400, 30, 1800); ctx.fill()
    ctx.rectangle(-800, 160, 2700, 40); ctx.fill()
    setc(ctx, floor); ctx.rectangle(-800, 1250, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#5E3E28'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1250, 8, 1400); ctx.fill()

def garland(ctx, y, t):
    setc(ctx, hexc('#2F6B3E')); ctx.set_line_width(26)
    for i in range(-1, 4):
        x0 = i*360; ctx.move_to(x0, y); ctx.curve_to(x0 + 120, y + 110, x0 + 240, y + 110, x0 + 360, y); ctx.stroke()
    for i in range(-1, 5): holly(ctx, i*360, y + 10, 0.6)

def window_lead(ctx, x, y, w, h, broken=0.0, t=0.0):
    """17th-c. leaded diamond-pane window; broken 0..1"""
    setc(ctx, hexc('#4A3020')); rrect(ctx, x - 22, y - 22, w + 44, h + 44, 10); ctx.fill()
    setc(ctx, hexc('#BFE0EE')); ctx.rectangle(x, y, w, h); ctx.fill()
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    setc(ctx, hexc('#6E7A80')); ctx.set_line_width(5)
    for i in range(-8, 12):
        ctx.move_to(x + i*60, y); ctx.line_to(x + i*60 + h*0.6, y + h); ctx.stroke()
        ctx.move_to(x + i*60, y); ctx.line_to(x + i*60 - h*0.6, y + h); ctx.stroke()
    if broken > 0:
        cx, cy = x + w*0.45, y + h*0.45
        setc(ctx, hexc('#2A2420')); ctx.move_to(cx, cy)
        for k in range(12):
            a = k/12*2*math.pi; r = (90 + 50*((k*7) % 3))*broken
            ctx.line_to(cx + math.cos(a)*r, cy + math.sin(a)*r)
        ctx.close_path(); ctx.fill()
        setc(ctx, WHITE); ctx.set_line_width(5)
        for k in range(9):
            a = k/9*2*math.pi + .3; r1 = 100*broken; r2 = 300*broken
            ctx.move_to(cx + math.cos(a)*r1, cy + math.sin(a)*r1); ctx.line_to(cx + math.cos(a + .1)*r2, cy + math.sin(a + .1)*r2); ctx.stroke()
    ctx.restore()
    setc(ctx, hexc('#4A3020')); ctx.rectangle(x + w/2 - 8, y, 16, h); ctx.fill()

def shards(ctx, x, y, t, t0):
    if t < t0: return
    d = t - t0
    setc(ctx, hexc('#DFF0F7'))
    for k in range(10):
        a = k*0.63 + 0.2; vx = math.cos(a)*420; vy = math.sin(a)*300 - 200
        px = x + vx*d; py = y + vy*d + 900*d*d
        ctx.save(); ctx.translate(px, py); ctx.rotate(d*8 + k); ctx.move_to(-18, -10); ctx.line_to(20, -4); ctx.line_to(0, 22); ctx.close_path(); ctx.fill(); ctx.restore()

def rock(ctx, x, y, s):
    setc(ctx, hexc('#7A746C')); ellipse(ctx, x, y, 34*s, 26*s); ctx.fill()
    setc(ctx, hexc('#9A948C')); ellipse(ctx, x - 8*s, y - 8*s, 14*s, 9*s); ctx.fill()

def shopfront(ctx, x, base, w, h, col, open_sign=True, t=0.0, sign_t=0.0):
    setc(ctx, col); ctx.rectangle(x, base - h, w, h); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.move_to(x - 30, base - h + 6); ctx.line_to(x + w/2, base - h - w*0.55); ctx.line_to(x + w + 30, base - h + 6); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#4A2E20')); ctx.rectangle(x, base - h, w, 16); ctx.fill(); ctx.rectangle(x, base - h*0.55, w, 14); ctx.fill()
    # awning
    for i in range(6):
        setc(ctx, RED if i % 2 == 0 else hexc('#F1ECE0'))
        ctx.move_to(x + i*w/6, base - h*0.5); ctx.line_to(x + (i + 1)*w/6, base - h*0.5); ctx.line_to(x + (i + 1)*w/6 + 10, base - h*0.38); ctx.line_to(x + i*w/6 + 10, base - h*0.38); ctx.close_path(); ctx.fill()
    # window with goods (loaves)
    setc(ctx, hexc('#F2D27A')); rrect(ctx, x + w*0.08, base - h*0.34, w*0.5, h*0.22, 8); ctx.fill()
    setc(ctx, hexc('#C98A3A'))
    for i in range(3): ellipse(ctx, x + w*(0.18 + i*0.15), base - h*0.16, w*0.06, h*0.035); ctx.fill()
    setc(ctx, hexc('#5A3420')); rrect(ctx, x + w*0.66, base - h*0.36, w*0.26, h*0.36, 8); ctx.fill()
    # counter
    setc(ctx, hexc('#7A4A2A')); ctx.rectangle(x - 10, base - h*0.12, w*0.62, h*0.12); ctx.fill()
    if open_sign and t >= sign_t:
        k = back_out((t - sign_t)/0.35)
        ctx.save(); ctx.translate(x + w*0.5, base - h*0.66); ctx.scale(k, k); ctx.rotate(math.sin(t*3)*0.05)
        setc(ctx, hexc('#4A2E20')); ctx.set_line_width(5); ctx.move_to(-90, -70); ctx.line_to(0, -120); ctx.line_to(90, -70); ctx.stroke()
        setc(ctx, hexc('#F3E6C4')); rrect(ctx, -170, -70, 340, 100, 14); ctx.fill()
        ctext(ctx, 0, 0, 'ОТКРЫТО', 52, GREEN)
        ctx.restore()

def canterbury(ctx, x, base, s, col=hexc('#D9C49A'), dark=hexc('#B8A47A')):
    """Canterbury Cathedral: tall central Bell Harry tower with corner pinnacles, two west towers"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, col)
    ctx.rectangle(-560, -380, 1120, 380); ctx.fill()                         # nave/choir
    ctx.move_to(-580, -380); ctx.line_to(-480, -470); ctx.line_to(480, -470); ctx.line_to(580, -380); ctx.close_path(); ctx.fill()
    ctx.rectangle(-130, -1000, 260, 620); ctx.fill()                         # Bell Harry tower
    for dx in (-130, 104):
        ctx.rectangle(dx, -1060, 26, 680); ctx.fill()
        ctx.move_to(dx, -1060); ctx.line_to(dx + 13, -1130); ctx.line_to(dx + 26, -1060); ctx.close_path(); ctx.fill()
    for tx in (-560, -420):                                                  # west towers
        ctx.rectangle(tx, -760, 120, 760); ctx.fill()
        for dx in (0, 96):
            ctx.move_to(tx + dx, -760); ctx.line_to(tx + dx + 12, -820); ctx.line_to(tx + dx + 24, -760); ctx.close_path(); ctx.fill()
    setc(ctx, dark)
    for wy in (-900, -720, -540):
        for dx in (-80, 30):
            ctx.new_path(); ctx.move_to(dx, wy + 120); ctx.line_to(dx, wy + 20); ctx.arc(dx + 25, wy + 20, 25, math.pi, 2*math.pi); ctx.line_to(dx + 50, wy + 120); ctx.close_path(); ctx.fill()
    for wx in range(-340, 560, 120):
        if -160 < wx < 160: continue
        ctx.new_path(); ctx.move_to(wx, -120); ctx.line_to(wx, -270); ctx.arc(wx + 30, -270, 30, math.pi, 2*math.pi); ctx.line_to(wx + 60, -120); ctx.close_path(); ctx.fill()
    for tx in (-560, -420):
        ctx.rectangle(tx + 40, -650, 40, 160); ctx.fill()
    ctx.restore()

def commons(ctx):
    """Parliament chamber: dark panelling, green benches, Speaker's chair"""
    setc(ctx, hexc('#6E4A2E')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#5E3E26'))
    for i in range(-6, 16):
        rrect(ctx, i*150 + 20, 260, 110, 300, 8); ctx.fill(); rrect(ctx, i*150 + 20, 620, 110, 300, 8); ctx.fill()
    setc(ctx, hexc('#4A3020')); ctx.rectangle(-800, 200, 2700, 40); ctx.fill()
    # Speaker's chair (centre back)
    setc(ctx, hexc('#4A2E1C')); rrect(ctx, 400, 420, 280, 560, 30); ctx.fill()
    setc(ctx, GOLD); ctx.new_path(); ctx.arc(540, 470, 60, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    # green benches, left & right
    for k, (y0, x0, x1) in enumerate(((1020, -800, 300), (1020, 780, 1900), (1180, -800, 230), (1180, 850, 1900))):
        setc(ctx, hexc('#3F6E4A')); ctx.rectangle(x0, y0, x1 - x0, 90); ctx.fill()
        setc(ctx, hexc('#2F5A3A')); ctx.rectangle(x0, y0 + 90, x1 - x0, 40); ctx.fill()
    setc(ctx, hexc('#7A5232')); ctx.rectangle(-800, 1320, 2700, 1200); ctx.fill()
    setc(ctx, hexc('#2F5A3A')); ctx.rectangle(340, 1320, 400, 1200); ctx.fill()   # green carpet
    # table of the House with mace
    setc(ctx, hexc('#5A3420')); ctx.rectangle(380, 1180, 320, 140); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, 420, 1160, 240, 22, 10); ctx.fill(); circle(ctx, 660, 1171, 26); ctx.fill()
def grawlix(ctx, x, y, s, t, t_in, txt='#@$%!', tail=(-1, 1), col=RED, rot=0.0):
    if t < t_in: return
    k = back_out((t - t_in)/0.3); wob = math.sin(t*30)*0.04
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + wob); ctx.scale(k*s, k*s)
    font_face(ctx, 96); ext = ctx.text_extents(txt); w = ext.width + 90
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -w/2 + 8, -82, w, 160, 60); ctx.fill()
    setc(ctx, hexc('#FFFDF6')); rrect(ctx, -w/2, -90, w, 160, 60); ctx.fill()
    ctx.move_to(tail[0]*40, 60); ctx.line_to(tail[0]*110, 140*tail[1]); ctx.line_to(tail[0]*90, 60); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, 24, txt, 96, col)
    ctx.restore()
