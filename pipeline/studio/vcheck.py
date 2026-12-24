import json,numpy as np,soundfile as sf
def f0(x,sr):
    x=x.mean(1) if x.ndim>1 else x;o=[];w=int(.04*sr)
    for i in range(0,len(x)-w,int(.02*sr)):
        s=x[i:i+w]
        if np.sqrt(np.mean(s**2))<.03: continue
        s=s-s.mean();a=np.correlate(s,s,'full')[w-1:];l0,l1=int(sr/330),int(sr/70);k=l0+np.argmax(a[l0:l1])
        if a[k]>.45*a[0]:o.append(sr/k)
    return np.median(o) if o else 0
def cen(x,sr):
    S=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/sr);m=(f>80)&(f<6000);return (S[m]*f[m]).sum()/S[m].sum()
db=lambda x:20*np.log10(np.sqrt(np.mean(x[np.abs(x)>.02]**2)))
fix={}
for n,k,t,e in json.load(open('lines/fix.json')): fix.setdefault(n,set()).add(k)
for n in ['07','08','09','10','11','12','13','14','15','16']:
    L=json.load(open(f'ep{n}.json'))['lines'];A=[];B=[]
    for i,l in enumerate(L):
        if l['spk']!='claude':continue
        x,sr=sf.read(l['file']);(B if i in fix[n] else A).append((f0(x,sr),cen(x,sr),db(x)))
    a=np.array(A);b=np.array(B);print(n,'old Claude F0 %.0f (%.0f-%.0f) cen %.0f dB %.1f | new F0 %s cen %.0f dB %.1f'%(np.median(a[:,0]),a[:,0].min(),a[:,0].max(),np.median(a[:,1]),np.median(a[:,2]),np.round(b[:,0]),np.median(b[:,1]),np.median(b[:,2])))
# guest lines byte-identical to the source recording?
import subprocess
E={}
for f in('e08_10','e11_13','e14_16'):E.update(json.load(open(f'lines/{f}.json')))
for n in ['08','09','10','11','12','13','15','16']:
    a,sr=sf.read(f'/home/claude/rm7/media/gtts/e{n}_dialog.wav');a=a.mean(1) if a.ndim>1 else a;ok=tot=0
    for i,l in enumerate(json.load(open(f'ep{n}.json'))['lines']):
        if i in fix[n]:continue
        x,_=sf.read(l['file']);m=x[len(x)//3:len(x)//3+3000];tot+=1
        c=np.lib.stride_tricks.sliding_window_view(a,1)[:,0];j=np.where(np.abs(a[:-3000]-m[0])<1e-9)[0];ok+=any(np.abs(a[q:q+3000]-m).max()<1e-4 for q in j[:200000])
    print(n,'unchanged lines identical to original recording:',ok,'/',tot)
