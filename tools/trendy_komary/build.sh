# render.py = общие функции + scenes.py + субтитры/рендер
R=../trendy_chervyachki/render.py
{ echo '"""Тренды: «Почему комары кусают именно тебя». Фирменный плоский стиль канала."""'; sed -n '2,612p' $R; cat scenes.py; sed -n '897,$p' $R; } > render.py
