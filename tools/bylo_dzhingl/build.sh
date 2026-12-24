set -e
python3 audio.py
N=1140; Q=$((N/4+1))
for i in 0 1 2 3; do a=$((i*Q)); b=$(( (i+1)*Q < N ? (i+1)*Q : N )); python3 render.py chunk $a $b c$i.mp4 & done
wait
printf "file c0.mp4\nfile c1.mp4\nfile c2.mp4\nfile c3.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v libx264 -preset slow -b:v 4M -maxrate 6M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$1"
rm c?.mp4 l.txt
