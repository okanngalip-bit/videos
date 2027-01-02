set -e
N=$(python3 -c "print(int(float('$(python3 render.py info | cut -d' ' -f1)')*30))"); S=$(( (N+3)/4 )); : > l.txt
for i in 0 1 2 3; do a=$((i*S)); b=$(( (i+1)*S<N ? (i+1)*S : N )); python3 render.py chunk $a $b c$i.mp4 & echo "file c$i.mp4" >> l.txt; done; wait; ls c0.mp4 c1.mp4 c2.mp4 c3.mp4 >/dev/null
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 7500k -maxrate 11M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$1"; rm c?.mp4 l.txt
