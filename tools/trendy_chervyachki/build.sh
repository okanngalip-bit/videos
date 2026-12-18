# render.py = общие функции + scenes.py + субтитры/рендер
R=../trendy_ryvok/render.py
{ echo '"""Тренды: «Что за червячки плавают перед глазами». Фирменный плоский стиль канала."""'; sed -n '2,490p' $R; cat scenes.py; sed -n '917,$p' $R; } > render.py
