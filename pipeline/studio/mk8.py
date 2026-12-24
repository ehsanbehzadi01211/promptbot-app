import json
H='claude'
R=[('hi',"سلام، سلام! به استودیو ای‌آی خوش اومدید!","Hello, hello! Welcome to Studio AI!"),
('hi',"امروز مرور هفته‌ی چهارمه، و پایان این سفر!","Today we look back at week four, and the end of this journey!"),
('pan',"این هفته هفت تا مهمون داشتیم؛ از معلم تا کارآگاه.","This week we had seven guests, from a teacher to a detective."),
('pan',"بزن بریم!","Let's go!"),
(1,"فهیم، روز بیستم؛ معلمی که هر موضوعی رو با نقاشی توضیح می‌ده.","Fahim, day twenty: the teacher who explains any topic with drawings."),
(2,"قُپی، روز بیست و یکم؛ با یه دستور کوتاه، پُز پروژه‌ت رو می‌ده.","Ghopi, day twenty-one: one short command, and he brags about your project."),
(3,"نما، روز بیست و دوم؛ از صفحه‌ی سایتت، تیزر سینمایی می‌سازه.","Nama, day twenty-two: she turns your web page into a cinematic promo."),
(4,"رنگین، روز بیست و سوم؛ یه شخصیت رو از نقاشی می‌بره توی بازی و فیلم.","Rangin, day twenty-three: she takes one character from a drawing into games and films."),
(5,"ملودی، روز بیست و چهارم؛ اول آهنگ می‌سازه، بعد فیلم.","Melody, day twenty-four: first the music, then the film."),
(6,"دوقلو، روز بیست و پنجم؛ از یه الگو، ده‌ها نسخه درمیاره.","Dogholu, day twenty-five: from one template, dozens of versions."),
(7,"و سِمِج، روز بیست و ششم؛ این قدر می‌پرسه تا فیلم‌نامه‌ت کامل بشه.","And Semej, day twenty-six: she keeps asking until your script is complete."),
('ask',"خب، کدوم به درد تو می‌خوره؟","So, which one is right for you?"),
('p1',"برای ویدیوی آموزشی انگلیسی، فهیم.","For English explainer videos: Fahim."),
('p2',"برای معرفی سریع پروژه، قُپی.","For a quick project launch: Ghopi."),
('p3',"برای تیزر سایت و برنامه، نما.","For a website or app promo: Nama."),
('p4',"برای ساختن بازی و شخصیت، رنگین.","For games and characters: Rangin."),
('p5',"اگه آهنگ و ریتم برات مهمه، ملودی.","If music and rhythm matter to you: Melody."),
('p6',"برای تبلیغ در چند نسخه، دوقلو.","For ads in many versions: Dogholu."),
('p7',"و اگه نمی‌دونی از کجا شروع کنی، سِمِج!","And if you don't know where to start: Semej!"),
('lic',"مثل همیشه، قبل از کار تجاری، هزینه و لایسنس هر کدوم رو چک کنید.","As always, check each tool's cost and license before commercial work."),
('next',"بیست و شش روز، بیست و شش ابزار، و یه عالمه خنده! همه‌ی قسمت‌ها توی لیست پخش کانال هستن.","Twenty-six days, twenty-six tools, and a whole lot of laughs! Every episode is in the channel's playlist."),
('out',"حالا نوبت شماست! توی کامنت‌ها بنویسید با کدوم ابزار شروع می‌کنید.","Now it's your turn! Tell us in the comments which tool you'll start with."),
('out',"من کلادم، و این استودیو ای‌آی بود. ممنون که کنار ما بودید. خداحافظ!","I'm Claude, and this was Studio AI. Thank you for being with us. Goodbye!")]
E={'rec4':dict(guest=None,L=[(H,a,b) for _,a,b in R],secs=[s for s,_,_ in R])}
json.dump(E,open('/home/claude/st7/pipeline/studio/lines/rec4.json','w'),ensure_ascii=False,indent=1)
p='/home/claude/rm7/gemini_tts.json';J=[x for x in json.load(open(p)) if x['name']!='erec4_dialog']
J.append(dict(name='erec4_dialog',no_fallback=True,voice='Puck',lines=[dict(text=' '.join(a for _,a,_ in R),style="Speak in Persian (Farsi), natural Tehrani accent. Energetic friendly TV show host recapping the final week, upbeat, warm at the end, clear pauses between sentences")]))
json.dump(J,open(p,'w'),ensure_ascii=False,indent=1)
