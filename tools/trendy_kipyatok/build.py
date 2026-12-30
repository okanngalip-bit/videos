# собирает render.py = общая библиотека + помощники зимних сцен + сцены серии + хвост (субтитры, кадр, рендер)
src = open('lib.py').read() + '\n' + open('helpers.py').read() + '\n' + open('scenes.py').read() + '\n' + open('tail.py').read()
src = src.replace('Тренды: «Почему на морозе течёт из носа»', 'Тренды: «Почему кипяток на морозе становится снегом»')
open('render.py', 'w').write(src)
