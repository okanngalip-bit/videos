# full render in 2 parallel lanes, then mux
set -e
mkdir -p chunks; N=$(python3 -c "import render;print(round(render.DUR*30))"); H=$((N/2))
python3 render.py chunk 0 $H chunks/a.mp4 & python3 render.py chunk $H $N chunks/b.mp4 & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > chunks/l.txt
ffmpeg -v error -y -f concat -safe 0 -i chunks/l.txt -i mix.wav -c:v libx264 -preset medium -b:v 4000k -maxrate 5500k -bufsize 8000k -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4
