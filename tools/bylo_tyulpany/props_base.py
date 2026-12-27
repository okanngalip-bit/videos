def mtalk(t, a, b, sp=14): return 0.15 + 0.45*abs(math.sin(t*sp)) if a <= t < b else 0.05

def hand(side, ang, x, y, s, flip=1):
    a1 = math.radians(ang[0])*side; a2 = a1 + math.radians(ang[1])*side
    hx = side*108 + math.sin(a1)*140 + math.sin(a2)*130; hy = -260 - 260 + math.cos(a1)*140 + math.cos(a2)*130
    return x + hx*s*flip, y + hy*s

def qmark(ctx, x, y, size, t, t_in, col=YELLOW):
    if t < t_in: return
    k = back_out((t - t_in)/0.35); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctext(ctx, 0, 0, '?', size, col); ctx.restore()

def bubble(ctx, x, y, txt, t_in, t, size=60, col=INK, tail=(-1, 1), bg=hexc('#FFFDF6'), rot=0.0):
    if t < t_in: return
    k = back_out((t - t_in)/0.3)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    font_face(ctx, size); ext = ctx.text_extents(txt); w = ext.width + 80; h = size*1.8
    setc(ctx, (0, 0, 0, 0.25)); rrect(ctx, -w/2 + 8, -h/2 + 10, w, h, h/2); ctx.fill()
    setc(ctx, bg); rrect(ctx, -w/2, -h/2, w, h, h/2); ctx.fill()
    ctx.move_to(tail[0]*30, h/2 - 6); ctx.line_to(tail[0]*90, h/2 + 70*tail[1]); ctx.line_to(tail[0]*80, h/2 - 6); ctx.close_path(); ctx.fill()
    ctext(ctx, 0, size*0.36, txt, size, col)
    ctx.restore()

def clouds(ctx, t):
    setc(ctx, (1, 1, 1, 0.7))
    for (cx, cy, r) in ((130, 330, 55), (200, 310, 75), (280, 340, 50), (850, 480, 50), (920, 460, 68)):
        circle(ctx, cx + math.sin(t*0.3)*20, cy, r); ctx.fill()

def flash(ctx, x, y, r, k):
    if k <= 0: return
    setc(ctx, (1, .9, .4, k)); ctx.new_path()
    for i in range(16):
        a = i*math.pi/8; rr = r if i % 2 == 0 else r*0.45
        ctx.line_to(x + math.cos(a)*rr, y + math.sin(a)*rr)
    ctx.close_path(); ctx.fill()

def moneybag(ctx, x, y, s, txt='£'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.25)); ellipse(ctx, 0, 10, 190, 30); ctx.fill()
    setc(ctx, hexc('#C79A5A')); ctx.move_to(-60, -260); ctx.curve_to(-260, -150, -220, 0, 0, 0); ctx.curve_to(220, 0, 260, -150, 60, -260); ctx.close_path(); ctx.fill()
    ellipse(ctx, 0, -280, 90, 40); ctx.fill()
    setc(ctx, hexc('#8E5A2E')); ctx.rectangle(-70, -268, 140, 22); ctx.fill()
    ctext(ctx, 0, -60, txt, 170, hexc('#5A3A22'))
    ctx.restore()

def coin(ctx, x, y, r):
    setc(ctx, hexc('#B8892A')); circle(ctx, x + 4, y + 6, r); ctx.fill()
    setc(ctx, GOLD); circle(ctx, x, y, r); ctx.fill()
    setc(ctx, YELLOW); circle(ctx, x, y, r*0.7); ctx.fill()

