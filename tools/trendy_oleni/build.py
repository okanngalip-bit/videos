# собирает render.py = общая библиотека + сцены серии + хвост (субтитры, кадр, рендер)
src = open('lib.py').read() + '\n' + open('scenes.py').read() + '\n' + open('tail.py').read()
src = src.replace('Тренды: «Почему в самолёте закладывает уши»', 'Тренды: «Почему у оленей зимой синие глаза»')
open('render.py', 'w').write(src)
