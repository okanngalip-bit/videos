# props for «Тюльпанная лихорадка» (Голландия, 1637)
exec(open('props_base.py').read())

# ---------- outfits (Dutch 17th c.) ----------
MERCH = dict(top=hexc('#26262C'), pants=hexc('#26262C'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=hexc('#C9C0AC'), belt=hexc('#5A3A22'))
MERCH2 = dict(top=hexc('#6E3B3A'), pants=hexc('#3A2A2A'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, skin=SKIN2, hair=hexc('#5A3420'))
MERCH3 = dict(top=hexc('#3E5A4A'), pants=hexc('#2E3A30'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=hexc('#8A5A2A'), beardc=hexc('#8A5A2A'))
LADYD = dict(kind='dress', top=hexc('#2A2A30'), skirt=hexc('#2A2A30'), apron=hexc('#E9E2CF'), lady=True, hair=hexc('#7A4A2A'), brow=hexc('#5A3420'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'))
LADYD2 = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#4C5E7A'), apron=hexc('#EDE4CF'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A2A2A'), skin=SKIN2)
SAILOR = dict(top=hexc('#E9E2CF'), pants=hexc('#3E4A6E'), shoes=hexc('#3A2A1F'), belt=hexc('#8E3B36'), hatc=hexc('#B8433A'), hair=hexc('#7A4A2A'), beardc=hexc('#7A4A2A'))
CRAFT = dict(top=hexc('#C98A3A'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), belt=hexc('#3A2A1F'), apron=None, hatc=hexc('#5A3420'))
AUCT = dict(kind='robe', top=hexc('#2A2A34'), shoes=hexc('#151515'), trim=hexc('#8E3B36'), collar=hexc('#F1ECE0'), hatc=hexc('#1A1A1F'), hair=hexc('#9A9088'), brow=hexc('#6A6058'), beardc=hexc('#9A9088'))

def head_pos(x, y, s): return x, y - (260 + 420)*s

def capotain(ctx, x, y, s, col=hexc('#1E1E24'), band=hexc('#8E3B36')):  # tall Dutch hat with brim
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.move_to(-105, -100); ctx.line_to(-85, -290); ctx.curve_to(-40, -310, 40, -310, 85, -290); ctx.line_to(105, -100); ctx.close_path(); ctx.fill()
    ellipse(ctx, 0, -100, 190, 34); ctx.fill()
    setc(ctx, band); ctx.move_to(-102, -150); ctx.line_to(102, -150); ctx.line_to(105, -112); ctx.line_to(-105, -112); ctx.close_path(); ctx.fill()
    ctx.restore()

def ruff(ctx, x, y, s, col=hexc('#F6F2E8')):  # millstone collar under the chin
    ctx.save(); ctx.translate(x, y - 545*s); ctx.scale(s, s)
    setc(ctx, col); ellipse(ctx, 0, 0, 150, 38); ctx.fill()
    setc(ctx, hexc('#D8D0BE')); ctx.set_line_width(4)
    for i in range(-5, 6): ctx.move_to(i*26, -34 + abs(i)*3); ctx.line_to(i*28, 38 - abs(i)*3); ctx.stroke()
    ctx.restore()

def knitcap(ctx, x, y, s, col=hexc('#B8433A')):  # sailor's knit cap
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, col); ctx.new_path(); ctx.arc(0, -60, 130, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    rrect(ctx, -138, -80, 276, 46, 20); ctx.fill()
    circle(ctx, 0, -195, 26); ctx.fill()
    ctx.restore()

def stripes(ctx, x, y, s):  # sailor's shirt stripes
    ctx.save(); ctx.translate(x, y - 260*s); ctx.scale(s, s)
    rrect(ctx, -120, -300, 240, 320, 60); ctx.clip()
    setc(ctx, hexc('#3E4A6E'))
    for i in range(6): ctx.rectangle(-130, -280 + i*52, 260, 20); ctx.fill()
    ctx.restore()

def spotlight(ctx, x, top, bot, w, a=0.35):
    setc(ctx, (1, .95, .7, a)); ctx.move_to(x - 60, top); ctx.line_to(x + 60, top); ctx.line_to(x + w, bot); ctx.line_to(x - w, bot); ctx.close_path(); ctx.fill()

def pedestal(ctx, x, base, s):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#E9DFC8')); rrect(ctx, -130, -60, 260, 60, 10); ctx.fill(); ctx.rectangle(-90, -380, 180, 330); ctx.fill(); rrect(ctx, -130, -420, 260, 50, 10); ctx.fill()
    setc(ctx, hexc('#CFC2A4')); ctx.rectangle(-90, -370, 24, 310); ctx.fill(); ctx.rectangle(66, -370, 24, 310); ctx.fill()
    ctx.restore()


# ---------- Swedish outfits ----------
KING = dict(top=hexc('#2F4A8A'), pants=hexc('#C7A86A'), shoes=hexc('#2A1E16'), collar=hexc('#F1ECE0'), buttons=GOLD, belt=GOLD, hair=hexc('#B8823A'), beardc=hexc('#B8823A'), brow=hexc('#8A5A2A'))
ADM = dict(top=hexc('#26262C'), pants=hexc('#3A2A2A'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, belt=hexc('#8E3B36'), hair=hexc('#9A9088'), beardc=hexc('#9A9088'), brow=hexc('#6A6058'))
OFF1 = dict(top=hexc('#6E3B3A'), pants=hexc('#3A2A2A'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, skin=SKIN2, hair=hexc('#5A3420'))
OFF2 = dict(top=hexc('#3E5A4A'), pants=hexc('#2E3A30'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), buttons=GOLD, hair=hexc('#8A5A2A'), beardc=hexc('#8A5A2A'))
SAIL2 = dict(SAILOR, hair=HAIR, skin=SKIN2)
VIS1 = dict(top=hexc('#D9483B'), pants=hexc('#3E4A6E'), shoes=hexc('#2A1E16'))
VIS2 = dict(kind='dress', top=hexc('#F4BE3C'), skirt=hexc('#4FA36B'), lady=True, hair=hexc('#7A4A2A'), shoes=hexc('#2A2A2A'))
VIS3 = dict(top=hexc('#4E6E8E'), pants=hexc('#5B5A63'), shoes=hexc('#2A1E16'), skin=SKIN2)
LADYW = dict(kind='dress', top=hexc('#8E3B36'), skirt=hexc('#4C5E7A'), apron=hexc('#EDE4CF'), lady=True, hair=hexc('#2A1E16'), shoes=hexc('#2A2A2A'), skin=SKIN2)

def sailor(ctx, x, y, s, pose, out=SAILOR):
    person(ctx, x, y, s, out, pose); stripes(ctx, x, y, s)
    person(ctx, x, y, s, dict(out, kind='none', top=(0, 0, 0, 0), sleeve=out['top'], belt=None), pose)
    knitcap(ctx, x, y, s)

def crown(ctx, x, y, s):
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, GOLD); ctx.move_to(-110, -95); ctx.line_to(-120, -200); ctx.line_to(-60, -150); ctx.line_to(0, -225); ctx.line_to(60, -150); ctx.line_to(120, -200); ctx.line_to(110, -95); ctx.close_path(); ctx.fill()
    setc(ctx, RED); circle(ctx, 0, -130, 16); ctx.fill(); setc(ctx, hexc('#3E7AC8')); circle(ctx, -62, -120, 11); ctx.fill(); circle(ctx, 62, -120, 11); ctx.fill()
    ctx.restore()

def admhat(ctx, x, y, s):  # wide plumed hat
    hx, hy = head_pos(x, y, s)
    ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s)
    setc(ctx, hexc('#1E1E24')); ellipse(ctx, 0, -100, 200, 36); ctx.fill(); ctx.new_path(); ctx.arc(0, -105, 110, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, WHITE); ctx.save(); ctx.translate(90, -190); ctx.rotate(0.9); ellipse(ctx, 0, 0, 30, 90); ctx.fill(); ctx.restore()
    ctx.restore()

def swe_flag(ctx, x, y, s, t, ph=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    w = math.sin(t*6 + ph)*8
    setc(ctx, hexc('#2F5FA8')); ctx.move_to(0, 0); ctx.curve_to(60, -w, 120, w, 180, 0); ctx.line_to(180, 110); ctx.curve_to(120, 110 + w, 60, 110 - w, 0, 110); ctx.close_path(); ctx.fill()
    setc(ctx, YELLOW); ctx.rectangle(50, 0, 24, 110); ctx.fill(); ctx.rectangle(0, 43, 180, 24); ctx.fill()
    ctx.restore()

def ship(ctx, x, y, s, t, tilt=0.0, ports=0.0, sails=True, masts=True, gold=0.0, flags=True):
    """(x,y) = waterline centre; bow to the right. ports: 0 closed .. 1 open w/ cannons"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    if masts:
        for i, mx in enumerate((-200, 30, 250)):
            mh = (720, 900, 760)[i]
            setc(ctx, hexc('#4A2E1C')); ctx.rectangle(mx - 14, -170 - mh, 28, mh); ctx.fill()
            if sails:
                for j, (sy, sw, sh) in enumerate(((-260, 300, 230), (-520, 250, 200), (-740, 190, 150))):
                    if -170 + sy - sh/2 < -170 - mh + 40: continue
                    cy = sy - 170 + 120; b = 26 + 6*math.sin(t*2 + i + j)
                    setc(ctx, hexc('#F2EAD6')); ctx.move_to(mx - sw/2, cy - sh/2); ctx.line_to(mx + sw/2, cy - sh/2)
                    ctx.curve_to(mx + sw/2 + b, cy, mx + sw/2 + b, cy + sh/4, mx + sw/2, cy + sh/2); ctx.line_to(mx - sw/2, cy + sh/2)
                    ctx.curve_to(mx - sw/2 + b, cy + sh/4, mx - sw/2 + b, cy, mx - sw/2, cy - sh/2); ctx.close_path(); ctx.fill()
                    setc(ctx, hexc('#4A2E1C')); ctx.rectangle(mx - sw/2 - 20, cy - sh/2 - 8, sw + 40, 14); ctx.fill()
            if flags: swe_flag(ctx, mx + 14, -170 - mh, .7, t, i)
        setc(ctx, hexc('#3A2A1F')); ctx.set_line_width(5)
        ctx.move_to(250, -930); ctx.line_to(520, -190); ctx.stroke()  # bowsprit stay
    # hull
    setc(ctx, hexc('#5A3420'))
    ctx.move_to(-470, -360); ctx.line_to(-300, -360); ctx.line_to(-290, -200); ctx.line_to(380, -190); ctx.line_to(470, -230)
    ctx.curve_to(470, -60, 380, 60, 300, 110); ctx.line_to(-330, 110); ctx.curve_to(-420, 40, -450, -120, -470, -360); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8E5A30'))  # bowsprit
    ctx.save(); ctx.translate(440, -220); ctx.rotate(-0.35); ctx.rectangle(0, -10, 200, 20); ctx.fill(); ctx.restore()
    setc(ctx, hexc('#3A2414')); ctx.rectangle(-440, -205, 880, 20); ctx.fill(); ctx.rectangle(-420, -10, 820, 16); ctx.fill()
    # gold carvings on stern + rail
    setc(ctx, GOLD if gold <= 0 else (1, .82 + .1*gold, .35, 1))
    ctx.rectangle(-460, -360, 170, 18); ctx.fill(); ctx.rectangle(-300, -205, 760, 8); ctx.fill()
    for k in range(4): circle(ctx, -430 + k*40, -300, 14); ctx.fill()
    for k in range(3): rrect(ctx, -440 + k*50, -260, 30, 50, 10); ctx.fill()
    circle(ctx, 470, -200, 30); ctx.fill()  # lion figurehead
    setc(ctx, hexc('#B8892A')); circle(ctx, 478, -196, 14); ctx.fill()
    # gunports: two rows
    for row, py in enumerate((-140, -60)):
        for k in range(8):
            px = -300 + k*85 + row*20
            setc(ctx, hexc('#141414') if ports > 0 else hexc('#8E3B36')); ctx.rectangle(px, py, 44, 40); ctx.fill()
            if ports > 0:
                setc(ctx, hexc('#2A2A2A')); ctx.rectangle(px + 10, py + 12, 34*ports + 6, 16); ctx.fill()
                setc(ctx, hexc('#D9483B')); ctx.rectangle(px - 2, py - 22*min(1, ports*2) - 4, 48, 12); ctx.fill()
    ctx.restore()

def water_front(ctx, y, t, col=(0.28, 0.52, 0.7, 1), x0=-800, x1=1900, amp=16):
    setc(ctx, col); ctx.move_to(x0, 2600); ctx.line_to(x0, y)
    xx = x0
    while xx <= x1:
        ctx.line_to(xx, y + math.sin(xx*0.012 + t*3)*amp); xx += 40
    ctx.line_to(x1, 2600); ctx.close_path(); ctx.fill()
    setc(ctx, (1, 1, 1, .35)); ctx.set_line_width(6)
    for i in range(7):
        wx = ((i*260 + t*60) % 1600) - 200; wy = y + 60 + (i % 3)*90
        ctx.move_to(wx, wy); ctx.curve_to(wx + 40, wy - 14, wx + 80, wy - 14, wx + 120, wy); ctx.stroke()

def harbor_bg(ctx, t, top=hexc('#9CC3D6'), bot=hexc('#F3E6C4')):
    sky(ctx, top, bot)
    setc(ctx, (1, 1, 1, .75))
    for (cx, cy, r) in ((150, 330, 55), (220, 310, 75), (300, 340, 50), (840, 470, 50), (910, 450, 68)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()
    # Stockholm skyline: houses + spire
    cols = [hexc('#D9A27A'), hexc('#E8C46A'), hexc('#B8573E'), hexc('#E3B6A8'), hexc('#C98A5A')]
    for i in range(9):
        hx = -60 + i*140; hh = 180 + (i*53 % 90)
        setc(ctx, cols[i % 5]); ctx.rectangle(hx, 1100 - hh, 130, hh); ctx.fill()
        setc(ctx, hexc('#8E3B36')); ctx.move_to(hx - 6, 1100 - hh); ctx.line_to(hx + 65, 1100 - hh - 60); ctx.line_to(hx + 136, 1100 - hh); ctx.close_path(); ctx.fill()
        setc(ctx, hexc('#F2D27A'))
        for k in range(2): ctx.rectangle(hx + 22 + k*55, 1100 - hh + 40, 30, 40); ctx.fill()
    setc(ctx, hexc('#4F7A6A')); ctx.move_to(700, 860); ctx.line_to(740, 560); ctx.line_to(780, 860); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B8573E')); ctx.rectangle(690, 860, 100, 240); ctx.fill()

def bubbles(ctx, t, n=20, x0=0, x1=1080):
    setc(ctx, (1, 1, 1, .45))
    for i in range(n):
        bx = x0 + (i*97.3) % (x1 - x0) + math.sin(t*2 + i)*15
        by = 1900 - ((t*220 + i*137) % 1900)
        circle(ctx, bx, by, 8 + (i % 4)*5); ctx.fill()

def letter(ctx, x, y, s, rot=0.0, lines=('НАЙТИ', 'ВИНОВНОГО!')):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, .25)); rrect(ctx, -250 + 10, -170 + 14, 500, 340, 16); ctx.fill()
    setc(ctx, hexc('#F3E6C4')); rrect(ctx, -250, -170, 500, 340, 16); ctx.fill()
    for i, l in enumerate(lines): ctext(ctx, 0, -40 + i*90, l, 64, RED if i else INK)
    setc(ctx, hexc('#B8433A')); circle(ctx, 170, 120, 34); ctx.fill()
    ctx.restore()
