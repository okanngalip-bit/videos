R=../trendy_rakushka/render.py
{ echo '"""Тренды: «Почему видишь звёзды, если потереть глаза». Фирменный плоский стиль канала."""'; sed -n '2,612p' $R; cat scenes.py; echo; sed -n '886,$p' $R; } > render.py
