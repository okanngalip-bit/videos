# bash dl.sh status.json... : download every completed take
for f in "$@"; do jq -r '.media[]?|"\(.generation_id) \(.url)"' "$f"; done | while read id url; do
  line=$(grep "$id" ids.txt) || continue; set -- $line
  [ "$2" = "$id" ] && tk=a || tk=b
  o=vo_raw/${1}_$tk.mp3; [ -s $o ] || curl -s -o $o "$url" && echo $o
done
