import json,sys,re,difflib,os,numpy as np,soundfile as sf
n=sys.argv[1]; E={**json.load(open('lines/e08_10.json')),**json.load(open('lines/e11_13.json')),**json.load(open('lines/e14_16.json')),**json.load(open('lines/t15_17.json')),**json.load(open('lines/t18_rec3.json')),**json.load(open('lines/t20_22.json')),**json.load(open('lines/t23_26.json'))}[n]; RM='/home/claude/rm7'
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
for _k,_v in {'16':{1:7.42,2:12.6},'14':{5:14.3,7:21.55}}.get(n,{}).items(): cuts[_k]=_v
cuts.append(len(a)/sr)
os.makedirs(f'cl{n}',exist_ok=True); DM=f'dm{n}' if n[0]=='t' else f'dm{int(n)}'; D=len(os.listdir(DM)); t=3.4; L=[]; ent=dem=None
for k,(sp,tx,en) in enumerate(E['L']):
    x=a[int(cuts[k]*sr):int(cuts[k+1]*sr)]; nz=np.where(np.abs(x)>.012)[0]; x=x[max(0,nz[0]-int(.05*sr)):nz[-1]+int(.12*sr)].copy(); m=int(.008*sr); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m)
    if k in FX: x=sf.read(f'fix/{n}_{k}.wav')[0]; tx,en=FX[k]
    fn=f'cl{n}/l{k:02d}.wav'; sf.write(fn,x,sr); d=len(x)/sr; r=[float(np.sqrt(np.mean(x[j:j+sr//30]**2)+1e-12)) for j in range(0,len(x),sr//30)]; mx=np.percentile(r,92)
    L.append(dict(spk='claude' if sp=='claude' else 'guest',text=tx,en=en,start=round(t,3),dur=round(d,3),env=[round(min(1,v/mx),3) for v in r],file=fn))
    hs=' '.join(w for w,s,e,p in W if cuts[k]<=(s+e)/2<cuts[k+1]); rt=difflib.SequenceMatcher(None,N(tx),N(hs),False).ratio(); print(k,sp[0],round(d,2),round(rt,2),hs if rt<.86 else '')
    t+=d+.28
    if k==1: ent=[round(t,3),round(t+2.6,3)]; t+=2.75
    if 'مانیتور رو ببینید' in tx: dem=[round(t+.55,3),round(t+.55+D/30,3)]; t=dem[1]+.35
out=round(t+.1,3); day=(n[1:] if n[0]=='t' else str(int(n)-(1 if int(n)<14 else 2))).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
json.dump(dict(**({'demoAudio':f'd{n[1:]}.wav'} if n in ('t18','t19','t20','t21','t22','t23','t24','t25','t26') else {}),guest=E['guest'],guestEn=E['guestEn'],guestRole=E['role'],dayLabel=f'روز {day} از ۲۶',next=E['next'],demoFrames=D,demoDir=DM,demoLabel=E['lab'] if 'lab' in E else {'08':'نمایش واقعی · کشیده‌شده با دستور سبک ون‌گوگ huashu-art-motion','09':'نمایش واقعی · ساخته‌شده با ClaudeAnimationBase','10':'نمایش واقعی · ساخته‌شده با اسکیل chart-animation'}[n],lines=L,t=dict(intro=3.4,enter=ent,demo=dem,outro=out,dur=round(out+4.6,3))),open(f'ep{n}.json','w'),ensure_ascii=False); print('T',ent,dem,out+4.6)
