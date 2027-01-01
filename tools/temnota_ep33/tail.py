XF = 0.3
def render_scene(fn, t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_GOOD)
    esurf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    EMIT['ctx'] = cairo.Context(esurf)
    lights, amb = fn(ctx, t)
    EMIT['ctx'] = None
    surf.flush(); esurf.flush()
    img = to_array(surf)
    out = light_pass(img, lights, amb)
    e = np.ndarray((H, W, 4), np.uint8, esurf.get_data())
    ea = e[..., 3:4].astype(np.float32)/255.0
    erg = e[..., [2, 1, 0]].astype(np.float32)/255.0
    return out*(1 - ea) + erg

def frame(t):
    if t >= END:
        out = np.zeros((H, W, 3), np.float32)
    else:
        idx = [i for i, (a, b, f) in enumerate(SCENES) if a <= t < b][0]
        a, b, fn = SCENES[idx]
        out = render_scene(fn, t)
        if idx + 1 < len(SCENES) and t > b - XF:
            a2, b2, fn2 = SCENES[idx + 1]
            u = smooth((t - (b - XF))/XF)
            out = out*(1 - u) + render_scene(fn2, a2 + 0.0001)*u
        if idx == len(SCENES) - 1:
            out *= 1 - smooth((t - (END - 0.45))/0.45)
        if t < 0.6:
            out *= smooth(t/0.6)
    out = np.clip(out, 0, 1)
    g = RNG.normal(0, 0.018, (H//2, W//2)).astype(np.float32)
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    out = np.clip(out + g[..., None], 0, 1)
    pil = Image.fromarray((out*255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    if 0.3 < t < 2.7:
        a = smooth((t - 0.3)/0.3) * (1 - smooth((t - 2.2)/0.4))
        d.text((70, 150), "ТЕМНОТА", font=MONO_BIG, fill=(int(230*a), int(60*a), int(50*a)))
        d.text((70, 230), f"СЕРИЯ {EP} · «{EPNAME}»", font=MONO, fill=(int(220*a),)*3)
    if t >= END:
        txt = "ПРОДОЛЖЕНИЕ СЛЕДУЕТ…"
        n = int(clamp((t - END - 0.3)/1.2) * len(txt))
        tw = d.textlength(txt, font=MONO_BIG)
        flick = 0.85 + 0.15*math.sin(t*40) if t < END + 1.7 else 1
        d.text(((W - tw)/2, 920), txt[:n], font=MONO_BIG, fill=(int(210*flick), 40, 35))
        if t > END + 1.5:
            a = smooth((t - END - 1.5)/0.4)
            for j, ln in enumerate(('ПОДПИШИСЬ, ЧТОБЫ УЗНАТЬ,', 'ЧТО БУДЕТ ДАЛЬШЕ')):
                d.text(((W - d.textlength(ln, font=MONO))/2, 1040 + j*62), ln, font=MONO, fill=(int(225*a),)*3)
    draw_captions(pil, t)
    return np.asarray(pil)

def render_chunk(i0, i1, path):
    tmp = path.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(i0, i1):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.rename(tmp, path)

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        os.makedirs('stills', exist_ok=True)
        for ts in sys.argv[2:]:
            t = float(ts)
            Image.fromarray(frame(t)).save(f'./stills/still_{t:05.1f}.jpg', quality=85)
    elif sys.argv[1] == 'info':
        for a, b, f in SCENES: print(f.__name__, round(a, 2), round(b, 2))
        print('END', END, 'DUR', DUR)
    else:
        i0, i1 = int(sys.argv[2]), int(sys.argv[3])
        render_chunk(i0, i1, sys.argv[4])
