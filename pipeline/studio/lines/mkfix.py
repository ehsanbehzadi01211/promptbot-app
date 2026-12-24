# Numbering rule (owner, 24 Dec): weekly recaps are a separate section and carry NO episode number; 26 tools = 26 numbered episodes.
import json
HI="سلام، سلام! به استودیو ای‌آی خوش اومدید! ";EH="Hello, hello! Welcome to Studio AI! "
F=[('07',1,"به آخر هفته‌ی اول رسیدیم؛ وقت مرور هفته‌ست!","We've reached the end of week one. Time for the weekly recap!"),
('08',0,HI+"امروز روز هفتمه و هفته‌ی دوم شروع شد؛ هفته‌ی حرکت و انیمیشن!",EH+"It's day seven, and week two begins: motion and animation week!"),
('09',0,HI+"امروز روز هشتمه، و امروز قراره کارتون بسازیم!",EH+"It's day eight, and today we're making cartoons!"),
('10',0,HI+"امروز روز نهمه! نُه روز، نُه ابزار!",EH+"It's day nine! Nine days, nine tools!"),
('11',0,HI+"امروز روز دهمه و دفترهای نقاشی رو باز می‌کنیم!",EH+"It's day ten, and we're opening our sketchbooks!"),
('11',5,"توی روز هفتم قلم هم با کد نقاشی می‌کشید. تو چه فرقی داری؟","On day seven, Ghalam painted in code too. What makes you different?"),
('12',0,HI+"امروز روز یازدهمه. به چشم‌هاتون اعتماد نکنید!",EH+"It's day eleven. Don't trust your eyes!"),
('13',0,HI+"امروز روز دوازدهمه و کفش ورزشی یادتون نره!",EH+"It's day twelve, and don't forget your sneakers!"),
('14',1,"به آخر هفته‌ی دوم رسیدیم؛ وقت مرور هفته‌ست!","We've reached the end of week two. Time for the weekly recap!"),
('14',4,"روز هفتم، قلم.","Day seven: Ghalam."),('14',6,"روز هشتم، تون.","Day eight: Toon."),('14',8,"روز نهم، ریتم.","Day nine: Ritm."),('14',10,"روز دهم، مداد.","Day ten: Medad."),('14',12,"روز یازدهم، وایب.","Day eleven: Vibe."),('14',14,"روز دوازدهم، مکس.","Day twelve: Max."),
('15',0,HI+"امروز روز سیزدهمه و از این هفته می‌ریم سراغ تدوین واقعی!",EH+"It's day thirteen, and this week we move on to real editing!"),
('16',0,HI+"امروز روز چهاردهمه و پامون به اتاق تدوین حرفه‌ای باز می‌شه!",EH+"It's day fourteen, and we're stepping into a professional editing room!")]
json.dump(F,open('/home/claude/st7/pipeline/studio/lines/fix.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    p='/home/claude/rm7/gemini_tts.json';J=[x for x in json.load(open(p)) if x['name']!='fix_numbers']
    J.append(dict(name='fix_numbers',no_fallback=True,voice='Puck',lines=[dict(text='\n\n'.join(f[2] for f in F),style="Speak in Persian (Farsi), natural Tehrani accent. Energetic, warm TV talk show host, upbeat. Read each paragraph as a separate take, with a clear one-second silent pause between paragraphs")]))
    json.dump(J,open(p,'w'),ensure_ascii=False,indent=1)
