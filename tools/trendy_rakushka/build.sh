R=../trendy_koshka/render.py
{ echo '"""Тренды: «Почему ракушка шумит как море». Фирменный плоский стиль канала."""'; sed -n '2,612p' $R; cat scenes.py; echo; sed -n '843,$p' $R; } > render.py
