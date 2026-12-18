python3 - <<'P'
e=open('ep19.py').read().replace('#CORRIDOR#',open('corridor.part').read())
open('render.py','w').write(open('base.py').read()+e+'\n\n'+open('tail.py').read())
P
