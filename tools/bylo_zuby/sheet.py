import sys
exec(open('render.py').read().split("if __name__")[0])
ts=[float(x) for x in sys.argv[2:]]; n=len(ts); c=5; r=-(-n//c)
S=Image.new('RGB',(c*400,r*711))
for i,t in enumerate(ts): S.paste(Image.fromarray(frame(t)).resize((396,704)),((i%c)*400,(i//c)*711))
S.save(sys.argv[1],quality=88); print([round(s,2) for s in CUTS],DUR)
