import json,numpy as np,soundfile as sf
a,sr=sf.read('/home/claude/rm7/media/gtts/e07_dialog.wav'); a=a.mean(1) if a.ndim>1 else a
G=.45
# (start,end,sec,en)  sec: None=host/panel, 1..6 tool, 'pN' pick, 'lic','next','out'
C=[(0,2.80,'hi',"Hello, hello! Welcome to Studio AI!"),
(2.80,5.92,'hi',"Today is day seven — the end of week one!"),
(5.92,10.66,'pan',"Six guests came by this week, and all of them are tools that make video with code."),
(10.66,12.45,'pan',"Let's run through them quickly!"),
(12.45,14.1,1,"Day one: Frame."),
(14.1,17.85,1,"In HyperFrames you write HTML and get a video back."),
(17.85,20.58,1,"The simplest way to start making video with code!"),
(20.85,22.7,2,"Day two: Remotion."),
(22.7,24.35,2,"It builds video with React."),
(24.35,28.75,2,"If you know React, or want to generate videos automatically from data, it's a good choice."),
(28.75,30.45,3,"Day three: Tag."),
(30.45,33.92,3,"html-video renders everything on your own laptop,"),
(33.92,36.45,3,"with no server and no cloud rendering bill."),
(36.45,37.85,3,"It has ready-made templates too."),
(37.85,39.6,4,"Day four: Mani."),
(39.6,44.45,4,"The Manim skill, for math and science animations that build up step by step."),
(44.45,46.25,5,"Day five: Lemo."),
(46.25,51.33,5,"A library of 99 film styles: you name the style and the topic, Claude does the rest."),
(51.33,53.25,6,"Day six: Onetake."),
(53.25,56.02,6,"Promo films in the form of one continuous take."),
(56.02,59.55,6,"Just remember: commercial work needs the Pro license."),
(59.55,61.3,'ask',"So, which one should we pick?"),
(61.3,63.9,'p1',"Just getting started? Go with Frame."),
(63.9,65.9,'p2',"If you know React: Remotion."),
(65.9,68.7,'p4',"To explain math and science: Mani."),
(68.7,71.0,'p5',"For a cinematic mood: Lemo."),
(71.0,73.55,'p6',"And for a promo film: Onetake."),
(73.55,76.85,'lic',"One important note: each one has a different license."),
(76.85,80.45,'lic',"Before any commercial use, be sure to read its license."),
(80.45,83.75,'next',"In week two we move on to motion and animation,"),
(83.75,85.55,'next',"with six new guests!"),
(85.55,89.3,'out',"Tell us in the comments which of this week's tools you liked most."),
(89.3,90.9,'out',"Thanks for being with us!"),
(90.9,92.75,'out',"Follow Studio AI."),
(92.75,94.0,'out',"Bye for now!")]
t=3.4;prev=None;L=[];secs=[]
for i,(s,e,k,en) in enumerate(C):
    if prev is not None and k!=prev and not(str(k)[0]=='p' and str(prev)[0]=='p' and k!='pan'): t+=G
    x=a[int(s*sr):int(e*sr)].copy()
    if i==1: x=sf.read('fix/07_1.wav')[0]; en="We've reached the end of week one. Time for the weekly recap!"
    f=int(.006*sr);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    fn=f'cl/l{i:02d}.wav';sf.write(fn,x,sr);d=len(x)/sr
    if not secs or secs[-1]['k']!=k: secs.append({'k':k,'t':round(t,3)})
    r=np.array([np.sqrt(np.mean(x[j:j+sr//30]**2)+1e-12) for j in range(0,len(x),sr//30)])
    L.append(dict(spk='claude',en=en,text=en,start=round(t,3),dur=round(d,3),env=[round(float(min(1,v/.16)),3) for v in r],file=fn))
    secs[-1]['e']=round(t+d,3)
    t+=d;prev=k
out=round(t+.2,3)
EP=dict(dayLabel='مرور هفته‌ی ۱',next='هفته‌ی دوم: حرکت و انیمیشن',lines=L,secs=secs,t=dict(intro=3.4,enter=[secs[1]['t'],secs[1]['t']+1.6],demo=[-99,-98],outro=out,dur=round(out+4.6,3)))
json.dump(EP,open('ep07.json','w'),ensure_ascii=False);print(EP['t'],[(s['k'],s['t'],s['e']) for s in secs])
