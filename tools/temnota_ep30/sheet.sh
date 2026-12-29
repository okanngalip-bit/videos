# bash sheet.sh out.jpg t1 t2 ... : contact sheet of stills
o=$1; shift; rm -f stills/*; h=$(( ($#+1)/2 ))
python3 render.py still ${@:1:$h} & python3 render.py still ${@:$((h+1))} & wait
python3 - $o <<'E'
import glob,sys
from PIL import Image
f=sorted(glob.glob('stills/*.jpg')); w,h=400,711; n=5
S=Image.new('RGB',(w*n,h*((len(f)+n-1)//n)))
for i,p in enumerate(f): S.paste(Image.open(p).resize((w,h)),(i%n*w,i//n*h))
S.save(sys.argv[1],quality=88); print(f)
E
