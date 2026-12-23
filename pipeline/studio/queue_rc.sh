for n in "$@"; do D=$(python3 -c "import json;print(json.load(open('ep$n.json'))['t']['dur'])"); M=$(python3 -c "print(round($D/2))")
python3 mixrc.py ep$n.json mix$n.wav
node rec.mjs "recap.html?ep=ep$n.json" p${n}a.mp4 1920 1080 30 0 $M > r${n}a.log 2>&1 & node rec.mjs "recap.html?ep=ep$n.json" p${n}b.mp4 1920 1080 30 $M $D > r${n}b.log 2>&1 & wait
printf "file p${n}a.mp4\nfile p${n}b.mp4\n" > cc$n.txt; ffmpeg -v error -y -f concat -i cc$n.txt -i mix$n.wav -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart tmp$n.mp4 && mv tmp$n.mp4 studio_ai_ep${n}_16x9.mp4; echo done $n; done
