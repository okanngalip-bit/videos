# собирает render.py = общая библиотека + помощники + сцены серии + хвост (субтитры, кадр, рендер)
src = open('lib.py').read() + '\n' + open('helpers.py').read() + '\n' + open('scenes.py').read() + '\n' + open('tail.py').read()
src = src.replace('Тренды: «Почему в самолёте закладывает уши»', 'Тренды: «Почему Луна у горизонта огромная»')
open('render.py', 'w').write(src)
