set -e
python3 audio.py
python3 render.py chunk 0 622 a.mp4 & p1=$!
python3 render.py chunk 622 1245 b.mp4 & p2=$!
wait $p1; wait $p2
printf "file a.mp4\nfile b.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -c:v libx264 -preset slow -b:v 4M -maxrate 6M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$1"
rm a.mp4 b.mp4 l.txt
