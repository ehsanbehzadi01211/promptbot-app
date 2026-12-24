import re
exec(open('mkaud2.py').read().split("# 21: 120 bpm")[0])
def piano(n,a=.2,d=1.4): x=X(d);return sum(np.sin(2*np.pi*mid(n)*k*x*(1+.0003*k*k))*np.exp(-x*(2.2+k*1.1))/k**1.3 for k in range(1,7))*np.minimum(1,x/.003)*np.minimum(1,(d-x)/.05)*a
def strg(ns,d,a): x=X(d);v=1+.004*np.sin(2*np.pi*5.2*x);return sum(sum(np.sin(2*np.pi*np.cumsum(mid(n)*k*v)/SR)/k*np.exp(-k*.25) for k in range(1,7)) for n in ns)*np.minimum(1,x/.12)*np.minimum(1,(d-x)/.18)*a
def noise(d,sm): return np.convolve(rng.standard_normal(int(d*SR)),np.ones(sm)/sm,'same')*np.sqrt(sm)
sq=lambda n,d,a: np.sign(np.sin(2*np.pi*mid(n)*X(d)))*np.exp(-X(d)*7)*a
# 23
b=np.zeros(int(17.4*SR));key(b,.15,11,.09)
for i in range(4): add(b,bell(72+[0,4,7,12][i],.16,.8),1.2+i*.25)
for c in(2.7,6,9.4,14.2): add(b,whoosh(.7,.5),c-.45);add(b,kick(1),c)
for i in range(13):
    t=2.7+i*.25;add(b,piano([60,64,67,72][i%4]+[0,5,7,0][i//4%4],.16),t)
    if i%2==0: add(b,kick(.45),t)
    add(b,hat(.06),t+.125)
for t,c in((6,[50,57,62,65]),(7.7,[46,53,58,62])): add(b,pad(c,1.9,.05),t)
for i in range(13): add(b,bell([74,77,81,86][i%4],.07,.6),6+i*.25)
mel=[72,0,76,79,0,76,84,79,77,0,81,77,79,76,72,74]
for i in range(32):
    t=9.4+i*.15
    if mel[i%16]: add(b,sq(mel[i%16],.14,.13),t)
    add(b,sq([48,55,53,55][i//4%4]-(0 if i%2 else 12),.14,.12),t)
    if i%4==0: add(b,kick(.5),t)
    if i%4==2: add(b,clap(.16),t)
for h in(11,21.5):
    t=9.4+(h-2.6+1)/5.9;x=X(.35);add(b,np.sin(2*np.pi*(300*x+900*x*x))*np.minimum(1,(.35-x)/.1)*.2,t)
for k in range(20):
    t=9.4+(3+1.3*k-.2+1)/5.9
    if t<14.15: add(b,sq(88,.05,.08),t);add(b,sq(93,.16,.08),t+.05)
add(b,strg([48,55,60,64],3.1,.05),14.2);add(b,strg([72],1.4,.05),14.8);add(b,strg([76,79],1.7,.045),15.5);add(b,kick(.9),15.5);save(b,'d23.wav')
# 24: 120 bpm; notes match the drawn staff
b=np.zeros(int(17.5*SR));S=[62,64,66,69,66,64,67,71,69,66,64,62]
for i,n in enumerate(S): add(b,piano(n,.42),.3+i*.25);add(b,piano(n-12,.16),.3+i*.25)
add(b,whoosh(.6,.4),3.5)
add(b,strg([38,50],1,.09),4);add(b,kick(1),4);add(b,kick(1),4.5)
add(b,strg([50,57],1,.05),5);[add(b,hat(.12,.04),5+i*.25) for i in range(4)]
x=noise(.03,2)*.35;add(b,x,5.98);add(b,kick(1),6);add(b,strg([50,57,62,66],1,.07),6);add(b,bell(86,.25),6)
for i in range(4): add(b,piano(S[i]+12,.3),6+i*.25)
CH=[[50,57,62,66],[43,55,59,62],[45,57,61,64],[47,54,59,62]]
for k,t in enumerate((7,8,8.5,9,9.5)):
    c=CH[k%4];add(b,strg(c,1 if k==0 else .5,.075),t);add(b,kick(1),t);add(b,clap(.3),t)
for i in range(12): t=7+i*.25;add(b,piano(S[i]+12,.3),t);add(b,hat(.09),t+.125);add(b,kick(.45),t) if i%2==0 else None
add(b,kick(1.2),10);add(b,strg([38,50,57,62,66,69],2.3,.075),10);[add(b,piano(n,.35,2.2),10+i*.12) for i,n in enumerate((62,66,69,74,78))]
m=lambda t:add(b,noise(.02,2)*.25,t)
m(13.1);key(b,13.35,4,.1);add(b,bell(81,.2),14);add(b,bell(86,.2),14.12);add(b,strg([50,57,62,66],3.2,.04),14.1)
for i in range(10): add(b,piano([62,66,69,74,71,69,66,64,62,50][i],.24,1.8),14.4+i*.25)
save(b,'d24.wav')
# 25: bouncy 116 bpm, hits on each word
b=np.zeros(int(17.4*SR));Bt=60/116
for i in range(int(17/Bt)):
    t=i*Bt;c=[45,45,41,43][i//4%4];add(b,kick(.6),t);add(b,hat(.07),t+Bt/2)
    if i%2: add(b,clap(.24),t)
    add(b,saw(c-12,.22,.16,.3),t);add(b,saw(c,.14,.1,.3),t+Bt*.5);[add(b,saw(c+q,.1,.045,.2),t+Bt*.5) for q in(12,15 if c==45 else 16,19)]
for t in(0,1,2.3,3.6+0,3.6+1,3.6+2.3): add(b,sq(79,.12,.12),t);add(b,whoosh(.22,.3),max(0,t-.1))
for i in range(4): add(b,bell([72,76,79,84][i],.2,.7),4.1+i*.55)
add(b,bell(88,.2),6.6)
for i,t in enumerate((8.1,8.95,9.8)): add(b,noise(.02,2)*.3,t);add(b,sq(72+i*4,.1,.14),t);add(b,sq(79+i*4,.2,.14),t+.09)
add(b,whoosh(.6,.5),10.5)
for i in range(9): add(b,sq([60,62,64,67,69,72,74,76,79][i]+12,.14,.15),10.98+i*.14)
[add(b,bell(n,.2),13.2+i*.08) for i,n in enumerate((76,81,88))];save(b,'d25.wav')
# 26: noir bass, stamp, warm ending
b=np.zeros(int(17.6*SR));w=[38,41,43,44,45,44,43,41]
def bass(n,a=.4): x=X(.42);return (np.sin(2*np.pi*mid(n)*x)+.5*np.sin(4*np.pi*mid(n)*x)+.2*np.sin(6*np.pi*mid(n)*x))*np.exp(-x*5)*np.minimum(1,x/.006)*a
for i in range(24): t=.1+i*.475;add(b,bass(w[i%8]),t);add(b,hat(.1,.06),t+(.32 if i%2 else 0));add(b,hat(.06,.04),t+.32)
for i,q in enumerate((.2,2.1,4,5.9)): add(b,strg([50+i,56+i,59+i],.5,.09),q);key(b,q+.04,8,.05);add(b,kick(1),q);add(b,noise(.05,8)*.3,q+.78)
add(b,whoosh(.5,.4),7.8)
for r in range(3): key(b,8.5+r*.62,9,.055)
add(b,kick(1.4),10.6);add(b,noise(.08,14)*.5,10.6)
for t,c in((11.6,[43,55,59,62]),(13.6,[48,55,60,64]),(15.6,[43,50,55,59,62,67])): add(b,strg(c,2.05,.05),t);add(b,kick(.8),t)
for i in range(16): add(b,piano([67,71,74,79,72,76,79,84][i//8*4+i%4],.22),11.6+i*.25)
add(b,noise(.02,2)*.3,12.13);add(b,bell(79,.25),12.15)
[add(b,bell(n,.18,2),15.6+i*.12) for i,n in enumerate((67,71,74,79,83))];save(b,'d26.wav')
