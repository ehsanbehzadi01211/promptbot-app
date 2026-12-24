import json,sys,re,difflib,os,numpy as np,soundfile as sf
n=sys.argv[1]; E=json.load(open('lines/t18_rec3.json'))[n]; RM='/home/claude/rm7'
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
_m=int(np.argmin(rms[6230:6272]))+6230
for _k,_v in {6:17.3,7:19.02,8:22.12,9:24.02,10:26.92,11:28.8,12:32.2,13:33.9,14:37.5,15:39.3,16:42.05,17:43.7,18:46.7,19:48.58,20:50.8,21:52.86,22:55.83,23:58.04,24:60.29,25:_m*.01}.items(): cuts[_k]=_v
CONT={5,7,9,11,13,15,17,25}  # no pause after the guest's name: keep the original audio unbroken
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
EP=dict(dayLabel='مرور هفته‌ی ۳',base=12,next='هفته‌ی چهارم: ویدیوی تبلیغاتی',keys=['ghaychi','davin','achar','action','pari','naghal','ava'],
 tools=[['video-use'],['DaVinci Resolve MCP'],['herk-edit-kit'],['agent-video-toolkit'],['Pireel'],['narrator-ai-cli-skill'],['ElevenLabs MCP']],
 pick=dict(p1='LOTS OF STUMBLES? <b>video-use</b>',p2='USE DAVINCI? <b>DaVinci Resolve MCP</b>',p3='ONE STEADY STYLE? <b>herk-edit-kit</b>',p4='FROM SCRATCH? <b>agent-video-toolkit</b>',p5='NO TERMINAL? <b>Pireel</b>',p6='TELL A STORY? <b>narrator-ai</b>',p7='ANY SOUND? <b>ElevenLabs MCP</b>'),
 lic=[['video-use','MIT · needs ElevenLabs key'],['DaVinci Resolve MCP','MIT · Studio version best'],['herk-edit-kit','MIT'],['agent-video-toolkit','MIT · cloud GPU cost',1],['Pireel','AGPL-3.0 · AI is extra',1],['narrator-ai-cli-skill','MIT · paid points',1],['ElevenLabs MCP','Paid plan for business',1]],
 demos=[['dm15',150,240],['dm16',150,235],['dmt15',55,240],['dmt16',212,220],['dmt17',195,235],['dmt18n',96,230],['dmt19',378,144]],
 lines=L,secs=secs,t=dict(intro=3.4,enter=[secs[1]['t'],secs[1]['t']+1.6],demo=[-99,-98],outro=out,dur=round(out+4.6,3)))
json.dump(EP,open(f'ep{n}.json','w'),ensure_ascii=False);print(EP['t'],[(s['k'],s['t'],s['e']) for s in secs])
