# render.py = общие помощники из trendy_koshka/render.py (строки 1–701) + scenes.py + хвост (субтитры, кадр, рендер)
K=../trendy_koshka/render.py
{ sed -n 1,701p $K | sed 's/«Почему кошка урчит басом»/«Как кошка приземляется на лапы»/'; cat scenes.py; echo 'DUR = round(WORDS[-1]["end"] + 1.4, 2)'; echo 'SCENES = [(SC[i], SC[i+1] if i + 1 < len(SC) else DUR, f) for i, f in enumerate((s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11))]'; sed -n 842,953p $K; } > render.py
