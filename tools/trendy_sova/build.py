src = open('lib.py').read() + '\n' + open('helpers.py').read() + '\n' + open('scenes.py').read() + '\n' + open('tail.py').read()
open('render.py', 'w').write(src)
