import json,sys,re,difflib,os,numpy as np,soundfile as sf
n=sys.argv[1]; E=json.load(open('lines/rec4.json'))[n]; RM='/home/claude/rm7'
FX={k:(t,e) for m,k,t,e in json.load(open('lines/fix.json')) if m==n}
a,sr=sf.read(f'{RM}/media/gtts/e{n}_dialog.wav'); a=a.mean(1) if a.ndim>1 else a
W=json.load(open(f'{RM}/transcripts/gtts/e{n}_dialog.wav.json'))
def N(s): return re.sub('[^\u0621-\u06cca-z0-9]','',s.lower().replace('ي','ی').replace('ك','ک').replace('آ','ا').replace('\u200c',''))
A='';at=[]
for w,s,e,p in W:
    q=N(w)
    for i,ch in enumerate(q): A+=ch; at.append(s+(e-s)*(i/len(q)))
at.append(len(a)/sr)
B='';bd=[]
for s,t,en in E['L']: bd.append(len(B)); B+=N(t)
bd.append(len(B))
M=[];  # B index -> time
for i,j,k in difflib.SequenceMatcher(None,B,A,False).get_matching_blocks():
    for q in range(k): M.append((i+q,at[j+q]))
bi=[m[0] for m in M]; bt=[m[1] for m in M]
f=int(.01*sr); rms=np.array([np.sqrt(np.mean(a[i:i+f]**2)+1e-12) for i in range(0,len(a),f)]); th=.02*rms.max()
q=rms<max(th,.006); sil=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=12: sil.append((i*.01,j*.01))
        i=j
    else: i+=1
cuts=[0]
for b in bd[1:-1]:
    g=np.interp(b-.5,bi,bt)
    c=min((s for s in sil if s[1]>cuts[-1]+.4),key=lambda s:max(0,s[0]-g,g-s[1])-.25*min(.8,s[1]-s[0])); cuts.append((c[0]+c[1])/2)
    if abs((c[0]+c[1])/2-g)>.7: print('  far cut',len(cuts)-1,round(g,2),c)
CONT=set()
cuts.append(len(a)/sr)

os.makedirs(f'cl{n}',exist_ok=True); G=.45; t=3.4; prev=None; L=[]; secs=[]
for i,((sp,tx,en),k) in enumerate(zip(E['L'],E['secs'])):
    if prev is not None and i not in CONT: t+=.1 if k==prev else (.2 if str(k)[0]=='p' and str(prev)[0]=='p' and 'pan' not in (k,prev) else G)
    x=a[int(cuts[i]*sr):int(cuts[i+1]*sr)]; nz=np.where(np.abs(x)>.012)[0]; h0=i in CONT; h1=i+1 in CONT; x=x[0 if h0 else max(0,nz[0]-int(.05*sr)):len(x) if h1 else nz[-1]+int(.12*sr)].copy(); m=int(.008*sr)
    if not h0: x[:m]*=np.linspace(0,1,m)
    if not h1: x[-m:]*=np.linspace(1,0,m)
    if i in FX: x=sf.read(f'fix/{n}_{i}.wav')[0]; tx,en=FX[i]
    fn=f'cl{n}/l{i:02d}.wav'; sf.write(fn,x,sr); d=len(x)/sr
    if not secs or secs[-1]['k']!=k: secs.append({'k':k,'t':round(t,3)})
    r=np.array([np.sqrt(np.mean(x[j:j+sr//30]**2)+1e-12) for j in range(0,len(x),sr//30)]); mx=np.percentile(r,92)
    L.append(dict(spk='claude',en=en,text=tx,start=round(t,5),dur=round(d,5),env=[round(float(min(1,v/mx)),3) for v in r],file=fn)); t+=d; secs[-1]['e']=round(t,3); prev=k
    hs=' '.join(w for w,s,e,p in W if cuts[i]<=(s+e)/2<cuts[i+1]); rt=difflib.SequenceMatcher(None,N(tx),N(hs),False).ratio(); print(i,k,round(d,2),round(rt,2),hs if rt<.86 else '')
g=[]
for i in range(len(L)):
    if i in CONT: g[-1].append(i)
    else: g.append([i])
for q in g:
    if len(q)>1:
        pk=max(float(np.abs(sf.read(L[i]['file'])[0]).max()) for i in q)
        for i in q: L[i]['pk']=pk
out=round(t+.2,3)
nx=next(s for s in secs if s['k']=='next')
EP=dict(demoLabel='شبیه‌سازی · ساخته‌شده با کد Claude',dayLabel='مرور هفته‌ی ۴',base=19,endTop='پایان این سفر',next='۲۶ روز · ۲۶ ابزار · ۲۶ مهمون',keys=['fahim','ghopi','nama','rangin','melody','dogholu','semej'],
 fam=['hyperframes','remotion','htmlvideo','manim','lemo','onetake','ghalam','toon','ritm','medad','vibe','max','ghaychi','davin','achar','action','pari','naghal','ava'],

 tools=[['explainroo'],['brag'],['video-shotcraft'],['Scenario Skills'],['huashu-motion'],['Hypit'],['video-spec-builder']],
 pick=dict(p1='TEACH SOMETHING? <b>explainroo</b>',p2='LAUNCH FAST? <b>brag</b>',p3='PROMO FOR A SITE? <b>video-shotcraft</b>',p4='GAMES &amp; CHARACTERS? <b>Scenario</b>',p5='MUSIC MATTERS? <b>huashu-motion</b>',p6='MANY VERSIONS? <b>Hypit</b>',p7='NO PLAN YET? <b>video-spec-builder</b>'),
 lic=[['explainroo','MIT · no Persian yet'],['brag','MIT'],['video-shotcraft','Apache-2.0 · uses Remotion',1],['Scenario Skills','MIT · service has credits',1],['huashu-motion','MIT · tested on Mac'],['Hypit','Apache-2.0 + conditions',1],['video-spec-builder','MIT']],
 demos=[['dmt20',408,100],['dmt21',290,200],['dmt22',95,230],['dmt23',290,230],['dmt24',150,230],['dmt25',327,190],['dmt26',360,165]],
 lines=L,secs=secs,t=dict(intro=3.4,enter=[secs[1]['t'],secs[1]['t']+1.6],demo=[-99,-98],outro=out,dur=round(out+4.6,3)))
json.dump(EP,open(f'ep{n}.json','w'),ensure_ascii=False);print(EP['t'],[(s['k'],s['t'],s['e']) for s in secs])
