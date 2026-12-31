set -e
python3 build.py
python3 audio.py
N=$(python3 -c "exec(open('render.py').read().split('if __name__')[0]); print(int(DUR*FPS))"); P=4; S=$(( (N+P-1)/P )); : > l.txt
for i in $(seq 0 $((P-1))); do a=$((i*S)); b=$(( (i+1)*S < N ? (i+1)*S : N )); python3 render.py chunk $a $b c$i.mp4 & echo "file c$i.mp4" >> l.txt; done
wait
ls c0.mp4 c1.mp4 c2.mp4 c3.mp4
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v libx264 -preset veryfast -b:v 4M -maxrate 6M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$1"
rm c?.mp4 l.txt
