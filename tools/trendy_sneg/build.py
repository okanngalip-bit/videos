# собирает render.py = общая библиотека + помощники зимних сцен + сцены серии + хвост (субтитры, кадр, рендер)
src = open('lib.py').read() + '\n' + open('helpers.py').read() + '\n' + open('scenes2.py').read() + '\n' + open('tail.py').read()
src = src.replace('Тренды: «Почему на морозе течёт из носа»', 'Тренды: «Почему снег скрипит на морозе»')
open('render.py', 'w').write(src)
