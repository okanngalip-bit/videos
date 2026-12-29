set -e
python3 audio.py
N=1257; P=4; Q=$((N/P+1))
for i in $(seq 0 $((P-1))); do a=$((i*Q)); b=$(( (i+1)*Q < N ? (i+1)*Q : N )); python3 render.py chunk $a $b c$i.mp4 & done
wait
: > l.txt; for i in $(seq 0 $((P-1))); do echo "file c$i.mp4" >> l.txt; done
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v libx264 -preset slow -b:v 4M -maxrate 6M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$1"
rm c?.mp4 l.txt
