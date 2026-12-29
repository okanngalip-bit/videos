def whistle_hand(ctx, x, y, k=1.0, cord=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    if cord:
        setc(ctx, hexc('#e4e6ea')); ctx.set_line_width(6)
        ctx.move_to(22, 4); ctx.curve_to(60, 60, 30, 130, 44, 150); ctx.curve_to(60, 120, 50, 60, 22, 4); ctx.stroke()
    setc(ctx, hexc('#c3c7cd')); rrect(ctx, -44, -14, 62, 26, 8); ctx.fill(); circle(ctx, 12, 6, 22); ctx.fill()
    setc(ctx, hexc('#3a3d42')); rrect(ctx, -14, -14, 16, 9, 2); ctx.fill()
    ctx.restore()


def person_flip(ctx, who, x, y, s, flip, pose):
    ctx.save()
    if flip < 0: ctx.translate(2*x, 0); ctx.scale(-1, 1)
    h = draw_person(ctx, who, x, y, s, pose)
    ctx.restore()
    return h


def shadow_of(ctx, who, x, y, sx, pose, flip=1):
    if flip < 0:   # mirrored runner: mirror the cast shadow as well
        ctx.save(); ctx.translate(2*sx, 0); ctx.scale(-1, 1)
        k = SH_S; p = dict(pose); as_shadow(ctx, who, sx, FLOOR, k, p, 0.48); ctx.restore()
        floor_strip(ctx, x, y - 4, sx, KID_S, SH_S, 0.36)
    else:
        host_shadow(ctx, who, pose, 0.6, x, y, sx)


def tripods(ctx, t):
    for (x, y), d in zip(TRIPODS, (1, -1)): draw_tripod(ctx, x, y, d, power(t))


def front_arm(ctx, who, x, y, s, ang, pale=0.4):
    """redraw the right arm over the head (hand at the mouth)"""
    ch = CHARS[who]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -270)
    a1 = math.radians(ang[0]); a2 = a1 + math.radians(ang[1])
    ex, ey = 112 + math.sin(a1)*150, -270 + math.cos(a1)*150
    hx, hy = ex + math.sin(a2)*140, ey + math.cos(a2)*140
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, ch['jacket']); ctx.set_line_width(64); ctx.move_to(112, -270); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
    setc(ctx, mix(SKIN, SKIN_PALE, pale)); circle(ctx, hx, hy, 32); ctx.fill()
    ctx.restore()


