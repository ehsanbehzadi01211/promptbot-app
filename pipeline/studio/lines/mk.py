import json
H='claude'
E={}
E['08']=dict(guest='ghalam',guestEn='Ghalam',voice='Orus',name='قلم',role='huashu-art-motion · ⭐ 5.9K · MIT',next='ClaudeAnimationBase',gst='warm, wise old painter, calm and playful',demo=12,L=[
(H,"سلام، سلام! به استودیو ای‌آی خوش اومدید! امروز روز هشتمه و هفته‌ی دوم شروع شد؛ هفته‌ی حرکت و انیمیشن!","Hello, hello! Welcome to Studio AI! It's day eight, and week two begins: motion and animation week!"),
(H,"مهمون امروز، تابلوهای نقاشی رو زنده می‌کنه. لطفاً تشویق کنید؛ قلم!","Today's guest brings paintings to life. Please welcome Ghalam!"),
('g',"سلام کلاد جان! سلام به همه‌ی دوستای هنردوست!","Hello, dear Claude! Hello to everyone who loves art!"),
(H,"قلم جان، خودت رو معرفی کن.","Ghalam, introduce yourself."),
('g',"من نماینده‌ی هواشو آرت موشنم؛ یه اسکیل متن‌باز که به هوش مصنوعی یاد می‌ده سبک‌های نقاشی رو با کد بکشه و به حرکت دربیاره.","I represent huashu-art-motion, an open-source skill that teaches AI to paint art styles in code and set them in motion."),
(H,"یعنی چند تا سبک داری؟","So how many styles do you have?"),
('g',"سی و شش سبک هنری! از نقاشی غار و مصر باستان، تا ون‌گوگ و مونه، تا پیکسل آرت.","Thirty-six art styles! From cave painting and ancient Egypt, to Van Gogh and Monet, to pixel art."),
(H,"فرقت با لِمو چیه؟ اونم کلی سبک داشت.","How are you different from Lemo? He had lots of styles too."),
('g',"لِمو سبک فیلم داره، من سبک نقاشی. برای هر سبک یه دستور پخت دارم: رنگ‌ها، جهت ضربه‌ی قلم، و این‌که هر چیزی چطور تکون بخوره.","Lemo has film styles; I have painting styles. Each one comes with a recipe: the colors, the direction of the brush strokes, and how each thing should move."),
(H,"عالیه! یه نمونه نشونمون بده.","Great! Show us an example."),
('g',"این آسمون پرستاره رو کلاد با دستور ون‌گوگ من کشیده. هیچ عکسی در کار نیست؛ همه‌ش ضربه‌ی قلمه، با کد. مانیتور رو ببینید!","Claude painted this starry sky with my Van Gogh recipe. No photos at all: every bit is a brush stroke, in code. Watch the monitor!"),
(H,"وای! انگار خود تابلو داره نفس می‌کشه! به جز نقاشی، کار دیگه‌ای هم بلدی؟","Wow! It's as if the painting itself is breathing! Can you do anything besides painting?"),
('g',"بله! نُه مدل انیمیشن توضیحی هم دارم؛ مثلاً تخته‌ی سفید، نمودار مالی، و متن متحرک.","Yes! I also have nine kinds of explainer animation, like whiteboard, finance charts and moving type."),
(H,"هزینه‌ت چقدره؟","How much do you cost?"),
('g',"رایگانم، با لایسنس اِم‌آی‌تی. فقط شخصیت‌های کارتونی خود سازنده جزو این لایسنس نیستن.","I'm free, under the MIT license. Only the creator's own cartoon characters aren't covered by it."),
(H,"چی لازم داریم و چطور نصبت کنیم؟","What do we need, and how do we install you?"),
('g',"یو‌وی، اف‌اف‌ام‌پگ و پلی‌رایت لازمه. بعد فقط یه خط دستور می‌زنید؛ دستورش توی توضیحات ویدیو هست. راهنمای داخلم بیشترش چینیه، ولی کلاد راحت می‌خوندش.","You need uv, ffmpeg and Playwright. Then it's a single command, and it's in the video description. My inner guide is mostly in Chinese, but Claude reads it easily."),
(H,"مرسی قلم! دوستان، فردا یه مهمون کارتونی داریم! استودیو ای‌آی رو دنبال کنید. فعلاً خداحافظ!","Thanks, Ghalam! Friends, tomorrow we have a cartoon guest! Follow Studio AI. Bye for now!"),
])
E['09']=dict(guest='toon',guestEn='Toon',voice='Leda',name='تون',role='ClaudeAnimationBase · ⭐ 3.4K · MIT',next='motion-skills',gst='bubbly, cheeky young cartoon character, giggly and fast',demo=12,L=[
(H,"سلام، سلام! به استودیو ای‌آی خوش اومدید! امروز روز نهمه، و امروز قراره کارتون بسازیم!","Hello, hello! Welcome to Studio AI! It's day nine, and today we're making cartoons!"),
(H,"مهمون امروز یه لحظه هم آروم نمی‌گیره. لطفاً تشویق کنید؛ تون!","Today's guest never sits still for a second. Please welcome Toon!"),
('g',"سلام سلام سلام! من اومدم! وای چه استودیوی باحالی!","Hi hi hi! I'm here! Wow, what a cool studio!"),
(H,"تون جان، بگو ببینیم کی هستی؟","Toon, tell us who you are."),
('g',"من نماینده‌ی کلاد انیمیشن بِیسم؛ یه جعبه‌ابزار شروع که باهاش هوش مصنوعی کارتون دست‌کشیده می‌سازه، با قلم‌مو و رنگ و خط‌های لرزون.","I represent ClaudeAnimationBase, a starter kit that lets AI make hand-drawn cartoons, with brushes, paint and wobbly lines."),
(H,"خط لرزون؟ چرا لرزون؟","Wobbly lines? Why wobbly?"),
('g',"چون کارتون دستی واقعاً همین‌جوریه! خط‌ها ثانیه‌ای دوازده بار از نو کشیده می‌شن، برای همین انگار زنده‌ان.","Because real hand-drawn cartoons look exactly like that! The lines are redrawn twelve times a second, so they feel alive."),
(H,"شخصیت‌هات احساس هم دارن؟","Do your characters have feelings too?"),
('g',"سی و یک تا احساس! خوشحال، ترسیده، خجالتی، عصبانی. و هیچ‌وقت یهو عوض نمی‌شن؛ بازی می‌کنن!","Thirty-one emotions! Happy, scared, shy, angry. And they never just switch: they act!"),
(H,"خب یه نمونه ببینیم؟","So, shall we see an example?"),
('g',"این جوجه رو کلاد با ابزارهای من نقاشی کرده. می‌خواد یه ستاره بگیره! مانیتور رو ببینید!","Claude painted this chick with my tools. It wants to catch a star! Watch the monitor!"),
(H,"آخی، چقدر بامزه بود! پس می‌شه شخصیت خودمون رو هم بسازیم؟","Aww, that was so cute! So we can make our own character too?"),
('g',"آره! یه شخصیت آماده دارم، ولی می‌تونی بگی شخصیت خودت رو بکشه. فقط اول ازش بخواه استوری‌بورد بنویسه، بعد کد بزنه.","Yes! I come with a ready-made character, but you can ask for your own. Just have it write a storyboard first, then code."),
(H,"هزینه‌ت چقدره؟","How much do you cost?"),
('g',"هیچی! رایگان و متن‌بازم، با لایسنس اِم‌آی‌تی.","Nothing! I'm free and open source, under the MIT license."),
(H,"چی لازم داریم و چطور شروع کنیم؟","What do we need, and how do we start?"),
('g',"نود جی‌اِس، گوگل کروم و اف‌اف‌ام‌پگ. ریپو رو کلون کن، توی کلاد کد بازش کن و بگو: راهنما رو بخون و یه کارتون پونزده ثانیه‌ای بساز. اگه کارت گرافیک نداری، رندرش یه کم صبر می‌خواد!","Node.js, Google Chrome and ffmpeg. Clone the repo, open it in Claude Code and say: read the guide and make a 15-second cartoon. Without a graphics card, rendering takes a little patience!"),
(H,"مرسی تون! دوستان، فردا یه مهمون داریم که عددها رو به رقص درمیاره! استودیو ای‌آی رو دنبال کنید. فعلاً خداحافظ!","Thanks, Toon! Friends, tomorrow's guest makes numbers dance! Follow Studio AI. Bye for now!"),
])
E['10']=dict(guest='ritm',guestEn='Ritm',voice='Sadachbia',name='ریتم',role='iart motion-skills · ⭐ 3.2K · MIT',next='anidoodle',gst='lively confident DJ, rhythmic and cool',demo=12,L=[
(H,"سلام، سلام! به استودیو ای‌آی خوش اومدید! امروز روز دهمه! ده روز، ده قسمت!","Hello, hello! Welcome to Studio AI! It's day ten! Ten days, ten episodes!"),
(H,"مهمون امروز همه‌چی رو با ضرب و ریتم تکون می‌ده. لطفاً تشویق کنید؛ ریتم!","Today's guest moves everything to a beat. Please welcome Ritm!"),
('g',"سلام کلاد! سلام رفقا! آماده‌اید یه کم تکون بخوریم؟","Hey Claude! Hey friends! Ready to move a little?"),
(H,"ریتم جان، خودت رو معرفی کن.","Ritm, introduce yourself."),
('g',"من نماینده‌ی موشن اسکیلزم، از تیم آی‌آرت. یه مجموعه اسکیل متن‌باز که به هوش مصنوعی موشن گرافیک یاد می‌ده.","I represent motion-skills, from the iart team: a collection of open-source skills that teach AI motion graphics."),
(H,"مجموعه یعنی چند تا؟","A collection? How many is that?"),
('g',"ده تا اسکیل اصلی که با یه خط نصب می‌شن. کلش پنجاه و شش تاست، توی نوزده بسته: نمودار متحرک، ویدیوی توضیحی، زیرنویس و عنوان، حتی نقشه.","Ten core skills that install with one line. In total there are fifty-six, in nineteen packs: animated charts, explainers, titles and lower thirds, even maps."),
(H,"خب کلاد خودش هم بلده انیمیشن بسازه. تو چی اضافه می‌کنی؟","But Claude can already make animations. What do you add?"),
('g',"سلیقه! من می‌گم حرکت کِی تند بشه، کِی نرم وایسه، و عدد چقدر بمونه تا بیننده بخوندش. یه قانون مهم هم دارم: هر چیزی باید از روی شماره‌ی فریم حساب بشه، تا ویدیو نپره.","Taste! I say when motion should speed up, when it should settle, and how long a number stays so viewers can read it. And one key rule: compute everything from the frame number, so the video never flickers."),
(H,"یه نمونه نشونمون بده.","Show us an example."),
('g',"این نمودار، جمعیت دنیاست. ببینید هر یک میلیارد نفر، چقدر سریع‌تر از قبلی رسیده. مانیتور رو ببینید!","This chart is the world's population. See how each extra billion arrived faster than the one before. Watch the monitor!"),
(H,"چه خوب! آدم بدون هیچ توضیحی می‌فهمه چی شده!","So good! You get it without any explanation!"),
('g',"دقیقاً! نمودار خوب خودش حرف می‌زنه.","Exactly! A good chart speaks for itself."),
(H,"هزینه‌ت چقدره؟","How much do you cost?"),
('g',"اسکیل‌ها رایگان و متن‌بازن، با لایسنس اِم‌آی‌تی. یه سرویس آنلاین هم هست که جداست و لازم نیست بخریدش.","The skills are free and open source, under the MIT license. There's also a separate online service, and you don't need to buy it."),
(H,"چطور نصبت کنیم؟","How do we install you?"),
('g',"توی ترمینال یه خط می‌زنید؛ دستورش توی توضیحات ویدیو هست. بعد بگید: این عددها رو یه نمودار متحرک کن.","One line in the terminal; the command is in the video description. Then say: turn these numbers into an animated chart."),
(H,"مرسی ریتم! دوستان، فردا می‌ریم سراغ نقاشی‌های خط‌خطی! استودیو ای‌آی رو دنبال کنید. فعلاً خداحافظ!","Thanks, Ritm! Friends, tomorrow we're off to the world of doodles! Follow Studio AI. Bye for now!"),
])
json.dump(E,open('e08_10.json','w'),ensure_ascii=False,indent=1)
p='/home/claude/rm7/gemini_tts.json'; J=json.load(open(p))
B="Speak in Persian (Farsi), natural Tehrani accent, TV talk show. "
for n,e in E.items():
    J=[x for x in J if x['name']!=f'e{n}_dialog']
    J.append(dict(name=f'e{n}_dialog',no_fallback=True,style=B+f"A lively two-person TV talk show. Claude is an energetic, warm host. {e['guestEn']} is a {e['gst']}. Short clear pause between turns.",
     speakers=[dict(speaker='Claude',voice='Puck'),dict(speaker=e['guestEn'],voice=e['voice'])],
     lines=[dict(speaker='Claude' if s==H else e['guestEn'],text=t,style=B+('Energetic, warm TV host' if s==H else e['gst'])) for s,t,_ in e['L']]))
json.dump(J,open(p,'w'),ensure_ascii=False,indent=1)
print({n:(len(e['L']),sum(len(t) for _,t,_ in e['L'])) for n,e in E.items()})
