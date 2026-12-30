# собирает render.py = общая библиотека + сцены серии + хвост (субтитры, кадр, рендер)
src = open('lib.py').read() + '\n' + open('scenes.py').read() + '\n' + open('tail.py').read()
open('render.py', 'w').write(src)
