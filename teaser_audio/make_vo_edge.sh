#!/usr/bin/env bash
set -u
OUT=teaser_audio/out; mkdir -p $OUT
pip install -q edge-tts
TEXT="زاهدان، میزبانِ رویدادی بزرگ در صنعتِ معدن. چهارمین نمایشگاهِ بین‌المللیِ معدن، صنعت، صنایعِ معدنی، فرآوریِ موادِ معدنی، فولاد، ماشین‌آلات و صنایعِ وابسته. فرصتی برای دیدارِ فعالانِ معدن و فولادِ کشور، و آشنایی با تازه‌ترین توانمندی‌ها و فناوری‌ها. هفتم تا دهمِ بهمن‌ماهِ هزار و چهارصد و پنج، از ساعتِ شانزده تا بیست و یک. محلِ دائمیِ نمایشگاه‌های بین‌المللیِ سیستان و بلوچستان، زاهدان. منتظرِ حضورِ گرمتان هستیم."
edge-tts --list-voices | grep -i "fa-" > $OUT/voices.txt || true
edge-tts --voice fa-IR-FaridNeural --rate=-4% --pitch=-6Hz --text "$TEXT" --write-media $OUT/vo_farid.mp3 2>> $OUT/log.txt || echo "farid failed" >> $OUT/log.txt
edge-tts --voice fa-IR-DilaraNeural --rate=-4% --text "$TEXT" --write-media $OUT/vo_dilara.mp3 2>> $OUT/log.txt || echo "dilara failed" >> $OUT/log.txt
ls -la $OUT >> $OUT/log.txt
