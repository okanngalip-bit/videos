exec(open('helpers.py').read())

# --- outfits (June 1845, Tennessee: mourners in dark clothes) ---
JACK = dict(top=hexc('#1E1E26'), pants=hexc('#1E1E26'), shoes=hexc('#111111'), collar=hexc('#F6F2E8'), hair=hexc('#E4E0D8'), brow=hexc('#B8B2A8'), buttons=hexc('#3A3A44'))
M1 = dict(top=hexc('#2E2A30'), pants=hexc('#26242A'), shoes=hexc('#111111'), collar=hexc('#F1ECE0'), buttons=hexc('#4A4650'))
M2 = dict(top=hexc('#3A3326'), pants=hexc('#2A2520'), shoes=hexc('#151515'), collar=hexc('#F1ECE0'), hair=hexc('#5A3A26'), brow=hexc('#4A2E1E'))
M3 = dict(top=hexc('#2F3A4A'), pants=hexc('#232C38'), shoes=hexc('#111111'), collar=hexc('#F1ECE0'), hair=hexc('#8A8078'), brow=hexc('#6A6058'))
L1 = dict(kind='dress', top=hexc('#26242A'), skirt=hexc('#1E1C22'), lady=True, hair=hexc('#3A2A1E'), brow=hexc('#2A1E16'), shoes=hexc('#111111'), collar=hexc('#F1ECE0'))
L2 = dict(kind='dress', top=hexc('#3A2F3E'), skirt=hexc('#2E2532'), lady=True, hair=hexc('#B8864A'), brow=hexc('#7A5A2E'), shoes=hexc('#111111'))
REV = dict(kind='robe', top=hexc('#1E1E24'), shoes=hexc('#111111'), trim=hexc('#F1ECE0'), collar=hexc('#F6F2E8'), hair=hexc('#8A8078'), brow=hexc('#5A5550'))
SERV = dict(top=hexc('#E9E2CF'), sleeve=hexc('#E9E2CF'), pants=hexc('#4A3A2E'), shoes=hexc('#2A1E16'), belt=hexc('#8E3B36'), skin=hexc('#8A5A3C'), hair=hexc('#1E1B1A'))
RACH = dict(kind='dress', top=hexc('#7A3A5A'), skirt=hexc('#6A2E4A'), lady=True, hair=hexc('#2A1E16'), brow=hexc('#2A1E16'), collar=hexc('#F1ECE0'))
CROWD_O = [M1, L1, M2, L2, M3]

PGREY = hexc('#8F949A'); PDARK = hexc('#6C7178'); PLIGHT = hexc('#B4B8BC'); PFACE = hexc('#E6E7E8'); PRED = hexc('#D23A30')

def parrot(ctx, x, y, s, t, flap=0.0, talk=0.0, look=(0, 0), angry=0.0, rot=0.0):
    """African grey, front view; feet at (x,y). height ~520*s"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    setc(ctx, PRED); ctx.move_to(-38, -90); ctx.line_to(38, -90); ctx.line_to(30, 60); ctx.line_to(-30, 60); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#B02A22')); ctx.rectangle(-4, -60, 8, 115); ctx.fill()
    # wings behind body edges
    for side in (-1, 1):
        a = 0.12 + flap*(0.75 + 0.55*math.sin(t*24 + (side > 0)*0.6))
        ctx.save(); ctx.translate(side*85, -270); ctx.rotate(-side*a)
        setc(ctx, PDARK); ellipse(ctx, 0, 100, 52, 125); ctx.fill()
        setc(ctx, hexc('#5A5F66')); ellipse(ctx, 0, 165, 34, 60); ctx.fill()
        ctx.restore()
    setc(ctx, PGREY); ellipse(ctx, 0, -190, 108, 150); ctx.fill()
    setc(ctx, PLIGHT); ellipse(ctx, 0, -175, 66, 108); ctx.fill()
    setc(ctx, PGREY)
    for i in range(3):
        for j in range(-1, 2):
            setc(ctx, (0.55, 0.57, 0.6, 0.35)); ellipse(ctx, j*36, -230 + i*48, 16, 8); ctx.fill()
    # feet
    setc(ctx, hexc('#7A7570'))
    for side in (-1, 1): ellipse(ctx, side*34, -6, 30, 14); ctx.fill()
    # head
    hy = -395
    setc(ctx, PGREY); circle(ctx, 0, hy, 108); ctx.fill()
    setc(ctx, PFACE); ellipse(ctx, -44, hy - 8, 46, 44); ctx.fill(); ellipse(ctx, 44, hy - 8, 46, 44); ctx.fill()
    lx, ly = look
    for ex in (-44, 44):
        setc(ctx, hexc('#FAF6EE')); circle(ctx, ex, hy - 10, 30); ctx.fill()
        setc(ctx, hexc('#141414')); circle(ctx, ex + lx*10, hy - 10 + ly*10, 9); ctx.fill()
    if angry > 0:
        setc(ctx, hexc('#3E4248')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            ctx.move_to(side*72, hy - 58 - 6*angry); ctx.line_to(side*18, hy - 44 + 10*angry); ctx.stroke()
    # beak: lower mandible opens with talk
    setc(ctx, hexc('#2A2A2E')); ellipse(ctx, 0, hy + 52 + 12*talk, 22, 10 + 16*talk); ctx.fill()
    setc(ctx, hexc('#1A1A1E')); ctx.new_path(); ctx.move_to(-30, hy + 18); ctx.curve_to(-30, hy + 50, -12, hy + 78, 4, hy + 86)
    ctx.curve_to(10, hy + 70, 30, hy + 50, 30, hy + 18); ctx.curve_to(20, hy + 8, -20, hy + 8, -30, hy + 18); ctx.close_path(); ctx.fill()
    ctx.restore()

def perch(ctx, x, y, s, legs=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#6E4428'))
    if legs:
        ctx.rectangle(-14, 0, 28, 640); ctx.fill()
        ctx.move_to(-110, 640); ctx.line_to(110, 640); ctx.line_to(60, 600); ctx.line_to(-60, 600); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A5A36')); rrect(ctx, -170, -10, 340, 30, 14); ctx.fill()
    ctx.restore()

def cage(ctx, x, y, s, t, bird=True, talk=0.0, flap=0.0, angry=0.0, look=(0, 0)):
    """bird cage, base at (x,y)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0.95, 0.9, 0.75, 0.18)); rrect(ctx, -180, -420, 360, 420, 20); ctx.fill()
    setc(ctx, hexc('#8A5A36')); rrect(ctx, -150, -150, 300, 20, 8); ctx.fill()
    if bird: parrot(ctx, 0, -140, 0.5, t, flap=flap, talk=talk, angry=angry, look=look)
    setc(ctx, BRASS); ctx.set_line_width(9)
    for i in range(9):
        bx = -180 + i*45
        top = -420 - math.sqrt(max(0, 180**2 - bx**2))*0.6
        ctx.move_to(bx, 0); ctx.line_to(bx, top); ctx.stroke()
    ctx.new_path(); ctx.save(); ctx.scale(1, 0.6); ctx.arc(0, -420/0.6, 180, math.pi, 2*math.pi); ctx.restore(); ctx.stroke()
    ctx.set_line_width(14); ctx.move_to(-180, -420); ctx.line_to(180, -420); ctx.stroke()
    circle(ctx, 0, -540, 24); ctx.stroke()
    setc(ctx, hexc('#B8862E')); rrect(ctx, -200, -24, 400, 40, 12); ctx.fill()
    ctx.restore()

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

def tree(ctx, x, base, s, col=hexc('#5E8A4E'), dark=hexc('#4E7840')):
    setc(ctx, hexc('#5A3A26')); ctx.rectangle(x - 22*s, base - 260*s, 44*s, 260*s); ctx.fill()
    setc(ctx, dark); circle(ctx, x - 70*s, base - 330*s, 120*s); ctx.fill(); circle(ctx, x + 80*s, base - 320*s, 115*s); ctx.fill()
    setc(ctx, col); circle(ctx, x, base - 420*s, 150*s); ctx.fill()

def mansion(ctx, t, x=540, base=1150, s=1.0):
    """The Hermitage: Greek-revival front with white two-storey columns"""
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s)
    setc(ctx, hexc('#E9DFC8')); ctx.rectangle(-430, -560, 860, 560); ctx.fill()
    setc(ctx, hexc('#5E5A58')); ctx.move_to(-460, -560); ctx.line_to(-380, -660); ctx.line_to(380, -660); ctx.line_to(460, -560); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#F7F3EA')); ctx.move_to(-280, -560); ctx.line_to(0, -700); ctx.line_to(280, -560); ctx.close_path(); ctx.fill()  # pediment
    setc(ctx, hexc('#8E8A84')); ctx.rectangle(-300, -150 - 300, 600, 18); ctx.fill()
    # windows with green shutters
    for wy in (-470, -250):
        for wx in (-380, -200, 160, 340):
            setc(ctx, hexc('#2F3A34')); ctx.rectangle(wx, wy, 40, 120); ctx.fill()
            setc(ctx, hexc('#3E6A4E')); ctx.rectangle(wx - 18, wy, 16, 120); ctx.fill(); ctx.rectangle(wx + 42, wy, 16, 120); ctx.fill()
    setc(ctx, hexc('#5A3420')); ctx.rectangle(-55, -200, 110, 200); ctx.fill()
    setc(ctx, hexc('#F2D27A')); ctx.new_path(); ctx.arc(0, -200, 55, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#FBF8F2'))
    for cx in (-260, -160, -60, 60, 160, 260):
        ctx.rectangle(cx - 20, -560, 40, 560); ctx.fill()
        ctx.rectangle(cx - 28, -572, 56, 20); ctx.fill()
    setc(ctx, hexc('#C9BFA8')); ctx.rectangle(-460, -14, 920, 28); ctx.fill()
    ctx.restore()

def estate(ctx, t, base=1150):
    sky(ctx, hexc('#8FC0DA'), hexc('#F3E6C4')); clouds(ctx, t)
    tree(ctx, 30, base + 20, 1.1); tree(ctx, 1060, base + 20, 1.2)
    mansion(ctx, t, 540, base, 1.0)
    setc(ctx, hexc('#7FA85E')); ctx.rectangle(-800, base, 2700, 1500); ctx.fill()
    setc(ctx, hexc('#D9C49A')); ctx.move_to(470, base); ctx.line_to(610, base); ctx.line_to(820, 2400); ctx.line_to(260, 2400); ctx.close_path(); ctx.fill()

def parlor(ctx, t, portrait=True):
    setc(ctx, hexc('#6E8B7A')); ctx.rectangle(-800, -400, 2700, 2800); ctx.fill()
    setc(ctx, hexc('#62806E'))
    for i in range(-6, 16): ctx.rectangle(i*120, -400, 50, 1800); ctx.fill()
    setc(ctx, hexc('#E9DFC8')); ctx.rectangle(-800, 1050, 2700, 30); ctx.fill()
    setc(ctx, hexc('#5A3A26')); ctx.rectangle(-800, 1080, 2700, 1400); ctx.fill()
    setc(ctx, hexc('#4E3220'))
    for i in range(-8, 22): ctx.rectangle(i*120, 1080, 8, 1400); ctx.fill()
    # tall window with curtains
    setc(ctx, hexc('#BFE0EE')); ctx.rectangle(760, 300, 260, 520); ctx.fill()
    setc(ctx, hexc('#F1ECE0')); ctx.rectangle(885, 300, 10, 520); ctx.fill(); ctx.rectangle(760, 550, 260, 10); ctx.fill()
    setc(ctx, hexc('#8E3B36')); ctx.rectangle(720, 260, 70, 600); ctx.fill(); ctx.rectangle(990, 260, 70, 600); ctx.fill()

def frame_portrait(ctx, x, y, w, h, outfit, extra=None, ribbon=False, pose=None):
    setc(ctx, (0, 0, 0, 0.3)); rrect(ctx, x - w/2 + 10, y - h/2 + 14, w, h, 10); ctx.fill()
    setc(ctx, GOLD); rrect(ctx, x - w/2, y - h/2, w, h, 10); ctx.fill()
    setc(ctx, hexc('#4A5E58')); ctx.rectangle(x - w/2 + 26, y - h/2 + 26, w - 52, h - 52); ctx.fill()
    ctx.save(); ctx.rectangle(x - w/2 + 26, y - h/2 + 26, w - 52, h - 52); ctx.clip()
    sc = (h - 52)/700
    person(ctx, x, y + h/2 - 26 + 300*sc, sc, outfit, pose or dict(smile=.3))
    if extra: extra(x, y + h/2 - 26 + 300*sc, sc)
    ctx.restore()
    if ribbon:
        setc(ctx, hexc('#141416'))
        ctx.move_to(x + w/2 - 150, y - h/2); ctx.line_to(x + w/2 - 70, y - h/2); ctx.line_to(x + w/2, y - h/2 + 70); ctx.line_to(x + w/2, y - h/2 + 150); ctx.close_path(); ctx.fill()

def jack_hair(x, y, s):  # Jackson's famous upswept white hair
    hy = y - 680*s
    ctx_ = _CTX[0]
    setc(ctx_, JACK['hair']); ellipse(ctx_, x, hy - 120*s, 130*s, 62*s); ctx_.fill()
    ellipse(ctx_, x + 30*s, hy - 160*s, 80*s, 40*s); ctx_.fill()
_CTX = [None]

def lectern(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#6E4428')); ctx.move_to(-120, -380); ctx.line_to(120, -380); ctx.line_to(90, 0); ctx.line_to(-90, 0); ctx.close_path(); ctx.fill()
    setc(ctx, hexc('#8A5A36')); ctx.move_to(-150, -420); ctx.line_to(150, -420); ctx.line_to(130, -370); ctx.line_to(-130, -370); ctx.close_path(); ctx.fill()
    cross(ctx, 0, -210, 0.9)
    ctx.restore()

def book(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, hexc('#3A1E16')); rrect(ctx, -110, -20, 220, 40, 8); ctx.fill()
    setc(ctx, hexc('#F6F0E0')); ctx.move_to(-104, -14); ctx.curve_to(-60, -34, -20, -30, 0, -14); ctx.curve_to(20, -30, 60, -34, 104, -14); ctx.line_to(104, 10); ctx.line_to(-104, 10); ctx.close_path(); ctx.fill()
    ctx.restore()

def ears_pose(**kw):  # hands clapped over the ears
    d = dict(la=(120, 110), ra=(120, 110), brow=.8, mouth=.5, lid=0)
    d.update(kw); return d
