import json
# from here on the file key is t<TOOL NUMBER>
H='claude';E={}
E['t15']=dict(guest='achar',guestEn='Achar',voice='Achird',name='آچار',role='herk-edit-kit · ⭐ 2.4K · MIT',next='agent-video-toolkit',gst='friendly warm handyman, practical, jokes a lot, down to earth',lab='بازسازی روش کار · هر ایراد، یک قانون تازه (herk-edit-kit)',L=[
(H,"سلام، سلام! به استودیو ای‌آی خوش اومدید! امروز روز پونزدهمه و یه کیف پر از ابزار داریم!","Hello, hello! Welcome to Studio AI! It's day fifteen, and we have a bag full of tools!"),
(H,"مهمون امروز هر چیزی رو تعمیر می‌کنه، حتی ویدیو. لطفاً تشویق کنید؛ آچار!","Today's guest can fix anything, even videos. Please welcome Achar!"),
('g',"سلام کلاد جان! اون در استودیو صدا می‌داد، سر راه روغن‌کاریش کردم.","Hi Claude! That studio door was squeaking, so I oiled it on my way in."),
(H,"دستت درد نکنه! توی کیفت چی داری؟","Thank you! What's in your bag?"),
('g',"من نماینده‌ی هِرک اِدیت کیت‌ام؛ جعبه‌ابزار تدوین نِیت هِرک، یه یوتیوبر. ویدیوی حرف زدنت رو می‌گیرم و با کلاد کد تدوینش می‌کنم.","I represent Herk Edit Kit, the editing toolbox of Nate Herk, a YouTuber. I take your talking video and edit it with Claude Code."),
(H,"چند تا ابزار داری؟","How many tools do you have?"),
('g',"پونزده تا اسکیل، از بریدن سکوت تا ساختن ریلز. به‌علاوه‌ی چهارصد و شش تا کارت گرافیکی آماده که متنش رو خودت عوض می‌کنی.","Fifteen skills, from cutting silence to making reels. Plus four hundred and six ready graphic cards whose text you can change."),
(H,"قیچی هم سکوت‌ها رو می‌برید. تو چی اضافه داری؟","Gheychi cut silences too. What do you add?"),
('g',"من یاد می‌گیرم! هر ایرادی که از تدوین بگیری، تبدیل به یه قانون می‌شه. دفعه‌ی بعد، همون اشتباه تکرار نمی‌شه.","I learn! Every complaint you have about an edit becomes a rule. Next time, the same mistake doesn't happen."),
(H,"چه شاگرد خوبی! یه نمونه نشون بده.","What a good student! Show us an example."),
('g',"سه تا ایراد می‌گیریم. ببین چطور ویدیو درست می‌شه و قانونش توی دفترچه نوشته می‌شه. مانیتور رو ببینید!","We'll make three complaints. See how the video gets fixed and the rule goes into the notebook. Watch the monitor!"),
(H,"یعنی هر چی بیشتر غر بزنم، بهتر می‌شه؟","So the more I complain, the better it gets?"),
('g',"دقیقاً! بهترین ابزار من، غر زدن توئه!","Exactly! My best tool is your complaining!"),
(H,"هزینه‌ت چقدره؟","How much do you cost?"),
('g',"خود جعبه رایگان و متن‌بازه، با لایسنس اِم‌آی‌تی. برای تبدیل حرف به متن می‌تونی از ویسپر استفاده کنی که رایگانه، یا سرویس پولی بگیری.","The box itself is free and open source, under the MIT license. For speech to text you can use Whisper, which is free, or a paid service."),
(H,"و نصبش؟","And installation?"),
('g',"نود بیست و دو، گیت، کروم و اف‌اف‌ام‌پگ لازمه. دستورها توی توضیحات ویدیوئه. یه نمونه‌ی آماده هم داره که بدون هیچ کلیدی اجرا می‌شه.","You need Node 22, Git, Chrome and ffmpeg. The commands are in the video description. There's also a ready demo that runs without any key."),
(H,"مرسی آچار! دوستان، فردا یه مهمون داریم که با یه جمله، یه ویدیوی کامل تحویل می‌ده! استودیو ای‌آی رو دنبال کنید. فعلاً خداحافظ!","Thanks, Achar! Friends, tomorrow's guest delivers a whole video from one sentence! Follow Studio AI. Bye for now!"),
])
E['t16']=dict(guest='action',guestEn='Action',voice='Rasalgethi',name='اکشن',role='agent-video-toolkit · ⭐ 1.9K · MIT',next='Pireel',gst='theatrical bossy movie director, dramatic and funny, big energy',lab='شبیه‌سازی مراحل · ویدیوی آخر را Claude با کد ساخته',L=[
(H,"سلام، سلام! به استودیو ای‌آی خوش اومدید! امروز روز شونزدهمه. دوربین آماده؟","Hello, hello! Welcome to Studio AI! It's day sixteen. Is the camera ready?"),
(H,"مهمون امروز یه گروه فیلم‌سازی کامله، توی یه نفر! لطفاً تشویق کنید؛ اکشن!","Today's guest is a whole film crew in one person! Please welcome Action!"),
('g',"کات! این ورود رو دوباره می‌گیریم! شوخی کردم. سلام به همه!","Cut! Let's shoot that entrance again! Just kidding. Hello, everyone!"),
(H,"ترسوندیم! خودت رو معرفی کن، آقای کارگردان.","You scared me! Introduce yourself, Mr. Director."),
('g',"من نماینده‌ی ایجنت ویدیو تولکیت‌ام؛ قبلاً اسمم کلاد کد ویدیو تولکیت بود. تو می‌گی چه ویدیویی می‌خوای، من از متن تا رندر رو انجام می‌دم.","I represent Agent Video Toolkit, formerly called Claude Code Video Toolkit. You say what video you want, and I do everything from script to render."),
(H,"یعنی خودش صدا و تصویر هم می‌سازه؟","So it makes the voice and pictures too?"),
('g',"بله! متن، صدای گوینده، عکس، موسیقی و تدوین. همه‌شون با مدل‌های متن‌بازی که روی حساب ابری خودت اجرا می‌شن.","Yes! Script, narration, images, music and editing. All with open models that run on your own cloud account."),
(H,"به درد چه ویدیوهایی می‌خوره؟","What kind of videos is it good for?"),
('g',"معرفی محصول، آموزش، گزارش کار تیم و ویدیوی توضیحی کوتاه. برای هر کدوم یه قالب آماده دارم.","Product demos, tutorials, team reports and short explainers. I have a ready template for each."),
(H,"امتحانت کنیم؟ یه سؤال ساده: چرا آسمون آبیه؟","Shall we test you? A simple question: why is the sky blue?"),
('g',"عالیه! پنج مرحله رو ببین، بعد خود فیلم پخش می‌شه. مانیتور رو ببینید! اکشن!","Great! See the five stages, then the film itself plays. Watch the monitor! Action!"),
(H,"توی چند ثانیه فهمیدم چرا آبیه! خرجش چقدر می‌شه؟","I got why it's blue in seconds! What does it cost?"),
('g',"خودم رایگانم. سازنده‌ش می‌گه یه ویدیوی نود ثانیه‌ای، حدود سی و سه سنت هزینه‌ی ابری داشته. سرویس مودال هم ماهی سی دلار اعتبار رایگان می‌ده.","I'm free myself. Its maker says a ninety-second video cost about thirty-three cents in cloud time. And Modal gives thirty dollars of free credit a month."),
(H,"کار باهاش سخته؟","Is it hard to use?"),
('g',"دو تا دستور! اول ستاپ، بعد ویدیو. بقیه‌ش رو خودم قدم به قدم می‌پرسم.","Two commands! First setup, then video. I ask you the rest step by step."),
(H,"چی باید نصب داشته باشیم؟","What do we need installed?"),
('g',"نود بیست و دو و کلاد کد. لینک و دستورها توی توضیحات ویدیوئه. لایسنسم هم اِم‌آی‌تیه.","Node 22 and Claude Code. The link and commands are in the video description. And my license is MIT."),
(H,"کات! عالی بود! دوستان، فردا یه مهمون جادویی با چوب جادوش میاد! استودیو ای‌آی رو دنبال کنید. فعلاً خداحافظ!","Cut! That was great! Friends, tomorrow a magical guest comes with her wand! Follow Studio AI. Bye for now!"),
])
E['t17']=dict(guest='pari',guestEn='Pari',voice='Despina',name='پری',role='Pireel · ⭐ 1K+ · AGPL-3.0',next='narrator-ai-cli-skill',gst='sweet playful magical fairy, sparkling and kind, light giggle',lab='شبیه‌سازی محیط کار · با ویدیوهای خود استودیو',L=[
(H,"سلام، سلام! به استودیو ای‌آی خوش اومدید! امروز روز هفدهمه و یه کم جادو لازم داریم!","Hello, hello! Welcome to Studio AI! It's day seventeen, and we need a little magic!"),
(H,"مهمون امروز با چوب جادوش تدوین می‌کنه. لطفاً تشویق کنید؛ پری!","Today's guest edits with a magic wand. Please welcome Pari!"),
('g',"سلام کلاد! سلام دوستای قشنگم! یه آرزوی ویدیویی بکنید!","Hi Claude! Hi, lovely friends! Make a video wish!"),
(H,"آرزو می‌کنم خودت رو معرفی کنی!","I wish you would introduce yourself!"),
('g',"برآورده شد! من نماینده‌ی پی‌ریل‌ام؛ یه برنامه‌ی تدوین متن‌باز با هوش مصنوعی، مخصوص ویدیوهایی که یکی جلوی دوربین حرف می‌زنه.","Wish granted! I represent Pireel, an open-source AI video editor made for videos where someone talks to the camera."),
(H,"مهمون‌های قبلی توی ترمینال کار می‌کردن. تو هم همین‌طوری؟","Our earlier guests worked in the terminal. You too?"),
('g',"نه! من یه برنامه‌ی واقعی‌ام با پنجره و دکمه و تایم‌لاین. می‌تونی خودت با دست تدوین کنی، یا به هوش مصنوعی بگی انجام بده.","No! I'm a real app with windows, buttons and a timeline. You can edit by hand, or tell the AI to do it."),
(H,"چه کارهایی بلدی؟","What can you do?"),
('g',"زیرنویس، بریدن از روی متن، تصویر در تصویر و بیست و چهار تا افکت جابه‌جایی تازه.","Captions, cutting from the transcript, picture in picture, and twenty-four new transitions."),
(H,"چوب جادوت رو تکون بده ببینیم!","Wave your wand, let's see!"),
('g',"سه تا آرزو! زیرنویس، تصویر در تصویر و یه جابه‌جایی قشنگ. مانیتور رو ببینید!","Three wishes! Captions, picture in picture, and a pretty transition. Watch the monitor!"),
(H,"وای، چه تمیز! اگه بخوام بقیه‌ش رو توی پریمیر ادامه بدم چی؟","Wow, so clean! What if I want to continue in Premiere?"),
('g',"می‌شه! خروجی می‌تونه ویدیوی آماده باشه، یا تایم‌لاین برای پریمیر و داوینچی. داوین خوشحال می‌شه!","You can! The output can be a finished video, or a timeline for Premiere and DaVinci. Davin will be happy!"),
(H,"رایگانی؟","Are you free?"),
('g',"نسخه‌ی متن‌بازم رایگانه، با لایسنس اِی‌جی‌پی‌اِل. تدوین دستی روی سیستم خودت کار می‌کنه، ولی بخش هوش مصنوعی سرویس جدا می‌خواد. نسخه‌ی آنلاین هم بخش پولی داره.","My open-source version is free, under the AGPL license. Hand editing works on your own machine, but the AI part needs a separate service. The online version also has paid plans."),
(H,"چطور نصبت کنیم؟","How do we install you?"),
('g',"برای ویندوز و مک برنامه‌ی آماده داره و کلاد کد خودت رو بهش وصل می‌کنی. لینک توی توضیحات ویدیوئه.","There's a ready app for Windows and Mac, and you connect your own Claude Code to it. The link is in the video description."),
(H,"مرسی پری! دوستان، فردا نوبت یه قصه‌گوی خوش‌صداست! استودیو ای‌آی رو دنبال کنید. فعلاً خداحافظ!","Thanks, Pari! Friends, tomorrow it's a storyteller with a lovely voice! Follow Studio AI. Bye for now!"),
])
json.dump(E,open('/home/claude/st7/pipeline/studio/lines/t15_17.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    p='/home/claude/rm7/gemini_tts.json';J=json.load(open(p));B="Speak in Persian (Farsi), natural Tehrani accent, TV talk show. "
    J=[x for x in J if x['name'] not in [f'e{n}_dialog' for n in E]]
    for n,e in E.items():
        J.append(dict(name=f'e{n}_dialog',no_fallback=True,style=B+f"A lively two-person TV talk show. Claude is an energetic, warm host. {e['guestEn']} is a {e['gst']}. Short clear pause between turns.",speakers=[dict(speaker='Claude',voice='Puck'),dict(speaker=e['guestEn'],voice=e['voice'])],
         lines=[dict(speaker='Claude' if s==H else e['guestEn'],text=t,style=B+('Energetic, warm TV host' if s==H else e['gst'])) for s,t,_ in e['L']]))
    json.dump(J,open(p,'w'),ensure_ascii=False,indent=1);print({n:(len(e['L']),sum(len(t) for _,t,_ in e['L'])) for n,e in E.items()})
