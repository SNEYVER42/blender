# İP KOPTU: asansör. 1 birim = 10 cm. x: genişlik, y: kapı yönü (kamera -y), z: yukarı
from parca import *
random.seed(3);z=soz('ip');SR_=1245;KAT=30.
KUL,KAB,ZEH,HIZ,FRE=[set_(a) for a in('kuyu','kabin','ip','carkset','frenset')]
BET=duz('beton',(.23,.235,.25),.85,doku=(3,.35,.06));KAR=duz('koyu',(.05,.055,.065),.6);PAS=celik('pas',(.62,.63,.65),.28);CKM=celik('cekme',(.45,.46,.48),.4);HAL=celik('halat',(.42,.4,.37),.42);SRI=duz('sri',(.85,.5,.02),.38,Coat_Weight=.4);KRZ=duz('krz',(.62,.03,.02),.4,Coat_Weight=.3);AHS=duz('ahs',(.3,.16,.075),.45,doku=(4,.1,.02));KRM_=duz('krm',(.7,.66,.57),.7);YER=duz('yer',(.09,.1,.12),.5);MVI=duz('mvi',(.03,.16,.4),.4)
t_kop=z('kopuyor')-.35;t_dur=z('durdun');t_son=z.son
KES=kesit([(0,'ip1'),(z('on'),'ic1'),(z('öbür')-.05,'ip2'),(z('on',1)-.12,'dus'),(z('ama')-.05,'cark'),(z('kabinin')-.05,'fren'),(z('ama',1)-.05,'ara'),(z('kapı')-.05,'ic2'),(z('fren')-.05,'kay'),(z('a')-.05,'sa'),(z('b')-.05,'sb'),(z('yorumlara')-.05,'son')])
# --- kuyu ve katlar ---
KA,KB=4,14
for k in range(KA,KB):
    b=k*KAT
    for x in(-6.75,6.75):kut('duv',(4.5,.9,KAT),(x,6.9,b+KAT/2),BET,KUL,.02)
    kut('lento',(9,.9,9),(0,6.9,b+25.5),BET,KUL,.02);kut('doseme',(18,14,2.2),(0,14.3,b-1.1),BET,KUL,.05);kut('hali',(17.6,13.4,.15),(0,14.3,b+.05),YER,KUL,.02)
    [kut('duvs',(9,16,KAT-.3),(x,-.6,b+KAT/2),BET,KUL,.12) for x in(-13.5,13.5)];kut('serit',(9.05,.2,1.6),(-13.5,-8.65,b+.4),SRI,KUL,.03);kut('serit',(9.05,.2,1.6),(13.5,-8.65,b+.4),SRI,KUL,.03);harf(str(k),6.4,(-13.3,-8.7,b+13),isik('kn%d'%k,(1.,.75,.3),2.2),KUL,kal=.05)
    if k<6:harf(str(k),7.2,(0,6.35,b+25.6),yanar('no%d'%k,(1.,.72,.25),lambda t,k=k:.9),KUL,kal=.06)
    for s in(-1,1):
        o=kut('kkap',(4.55,.35,21),(s*2.27,7.6,b+10.5),PAS,KUL,.05);o['k'],o['s']=k,s
    kut('kasa',(.4,1.1,21.6),(-4.7,6.8,b+10.6),CKM,KUL,.05);kut('kasa',(.4,1.1,21.6),(4.7,6.8,b+10.6),CKM,KUL,.05);kut('kasau',(9.8,1.1,.5),(0,6.8,b+21.4),CKM,KUL,.05)
for x in(-7.6,7.6):kut('ray',(.5,.9,(KB-KA)*KAT),(x,0,(KA+KB)*KAT/2),CKM,KUL,.05);kut('rayt',(.35,2.2,(KB-KA)*KAT),(x+.4*(1 if x>0 else -1),0,(KA+KB)*KAT/2),CKM,KUL,.05)
kapk=[o for o in KUL.objects if o.name.startswith('kkap')]
DK=5;CS=DK*KAT-12.6 # durduğu yer: 5. kat döşemesi kabinin ortasında
# 5. kat koridoru
kut('kduv',(18,.6,30),(0,21,DK*KAT+15),KRM_,KUL,.02);kut('ktav',(18,14,.6),(0,14.3,DK*KAT+27),KRM_,KUL,.02)
for x in(-8.8,8.8):kut('kyan',(.6,14,28),(x,14.3,DK*KAT+14),KRM_,KUL,.02)
kut('tablo',(5,.3,3.6),(3.2,20.6,DK*KAT+15),AHS,KUL,.08);kut('tabl2',(4.2,.32,2.8),(3.2,20.55,DK*KAT+15),MVI,KUL,.02);nokta(KUL,(0,13,DK*KAT+24),2600,(1,.84,.6),1.2)
AYK=nes('ayak',None,KUL,None,None,(1.1,10.2,DK*KAT+.15));TUM.append(AYK)
for s in(-1,1):
    b=kut('tab',(1.05,2.9,.3),(s*.95,0,.15),SYH,KUL,.1,AYK);u=kut('ust',(1.,2.7,.8),(s*.95,.05,.62),AHS,KUL,.34,AYK);torna('paca',[(.75,.62),(1.1,.78),(4,.8),(9.5,.98),(17,1.15)],MVI,KUL,AYK,(s*.98,.65,0))
# --- kabin ---
C=nes('kabin',None,KAB);TUM.append(C);CB=nes('cb',None,KAB,None,C)
kut('ctab',(11.4,10.8,.9),(0,0,-.45),CKM,KAB,.08,C);kut('czem',(11,10.4,.1),(0,0,.05),YER,KAB,.02,C);kut('ctav',(11.4,10.8,.5),(0,0,23.2),CKM,KAB,.08,C)
for x in(-5.6,5.6):
    kut('cyan',(.3,10.8,23),(x,0,11.5),AHS,KAB,.03,C)
    for q in range(3):kut('pan',(.12,3.2,20.4),(x-.2*(1 if x>0 else -1),-3.5+q*3.5,11.2),AHS if q%2 else PAS,KAB,.05,C)
    sil('tut',.28,8.6,(x-.95*(1 if x>0 else -1),0,9.2),KROM,KAB,'Y',24,C);[sil('tutb',.16,.9,(x-.5*(1 if x>0 else -1),y,9.2),KROM,KAB,'X',16,C) for y in(-3.6,3.6)]
for x in(-4.75,4.75):kut('don',(1.6,.5,20.6),(x,4.95,10.3),PAS,KAB,.04,C)
kut('ust_',(11.1,.5,2.6),(0,4.95,21.7),PAS,KAB,.04,C);kut('ekr',(3.6,.15,1.9),(0,4.66,21.7),SYH,KAB,.08,C)
CKA=[]
for s in(-1,1):o=kut('ckap',(4.02,.3,20.4),(s*2.,5.45,10.25),PAS,KAB,.05,C);CKA.append((o,s));TUM.append(o)
kirm=lambda t:3.2;RAK={k:harf(k,1.7,(0,4.55,21.65),isik('rk'+k,(1.,.08,.03),4.5),KAB,C) for k in('12','5')}
LAM=yanar('lamba',(1.,.93,.8),lambda t:7. if t<z('söndü')-.05 or (z('söndü')+.05<t<z('söndü')+.12) else .02);kut('lam',(6,6,.15),(0,0,22.9),LAM,KAB,.05,C);ACL=yanar('acil',(1.,.06,.03),lambda t:.1 if t<z('söndü')+.2 else 5+2*math.sin(t*5));kut('acl',(1.6,.3,.7),(-4.2,4.6,21.7),ACL,KAB,.1,C)
LB=nokta(KAB,(0,-.5,21),1700,(1,.92,.8),1.6,C);LK=nokta(KAB,(-3.6,2,20.5),0,(1,.1,.05),.6,C)
kut('pano',(1.25,.12,9.4),(4.75,4.66,11.6),SYH,KAB,.06,C)
for i in range(12):
    p=(4.45+.6*(i%2),4.58,9.+1.*(i//2));sil('dg',.24,.16,p,KROM,KAB,'Y',24,C);harf(str(i+1),.26,(p[0],4.48,p[2]),SYH,KAB,C,kal=.005)
AY=yanar('alarm',(1.,.62,.02),lambda t:.5 if t<z('b') else 1.2+1.1*math.sin((t-z('b'))*9));ALM=sil('alarmd',.42,.26,(4.75,4.56,7.75),AY,KAB,'Y',40,C)
torna('can',[(0,.02),(.02,.2),(.07,.17),(.2,.13),(.27,.06),(.3,.01)],SYH,KAB,C,(4.75,4.38,7.63)).scale=(1,.12,1)
# üst: askı kirişi
for y in(-.9,.9):kut('kiris',(15.6,.5,1.7),(0,y,25.2),SRI,KAB,.08,C)
kut('plaka',(7,2.8,.45),(0,0,26.3),CKM,KAB,.06,C);[kut('ayk',(.7,1.6,2),(x,0,24.2),SRI,KAB,.05,C) for x in(-5,5)];kut('kutu',(3,2.4,1.5),(-3.2,-3.6,24.3),GRIK:=duz('grik',(.35,.37,.38),.5),KAB,.12,C)
for x in(-7.2,7.2):kut('pab',(1.5,1.8,2),(x,0,26.),SRI,KAB,.1,C);kut('pab2',(1.5,1.8,2),(x,0,-1.),SRI,KAB,.1,C)
XI=[-2.4,-1.2,0,1.2,2.4]
for x in XI:torna('sok',[(0,.34),(1.3,.34),(1.6,.2),(2.6,.16)],PAS,KAB,C,(x,0,26.5));torna('som',[(0,.42),(.35,.42)],KROM,KAB,C,(x,0,27.9),n=6)
# halatlar: 0 ortadaki ilk kopan
TK={2:.18,0:t_kop,3:t_kop+.35,1:t_kop+.62,4:t_kop+.85};ALT={i:halat('alt',.17,HAL,KAB,24,C) for i in range(5)};UST={i:halat('ust',.17,HAL,KAB,24,C) for i in range(5)}
TEL={i:[halat('tel',.045,HAL,KAB,6,C) for _ in range(6)] for i in range(5)};TELU={i:[halat('telu',.045,HAL,KAB,6,C) for _ in range(6)] for i in range(5)};Z0=29.;ZK={2:39.,0:37.5,3:40.5,1:36.6,4:39.6};SB=[np.random.default_rng(i).uniform(-1,1,(6,3)) for i in range(5)]
def ipler(t):
    for i,x in enumerate(XI):
        d=t-TK[i];zk=ZK[i];u=np.linspace(0,1,24)
        if d<0:
            ti=.05*math.sin(t*70+i)*np.sin(np.pi*u)*(1 if d>-.8 or i!=2 else 1);bukul(ALT[i],np.c_[x+ti*.5,0*u,lerp(Z0,zk,u)]);bukul(UST[i],np.c_[x+ti*.5,0*u,lerp(zk,95,u)])
            for K in(TEL[i],TELU[i]):
                for o in K:o.hide_render=True
            continue
        L=zk-Z0;a=(1.5+.55*math.sin(d*11)*math.exp(-d*1.6))*ss(0,.5,d)*(1 if i%2 else -1);th=a*u*1.15 # kopan alt parça yana devrilir
        dx=np.cumsum(np.sin(th))*L/24;dz=np.cumsum(np.cos(th))*L/24;P=np.c_[x+dx,.25*(i-2)*u+0*u,Z0+dz];bukul(ALT[i],P)
        y=zk+d*62+d*d*40;w=np.linspace(0,1,24);q=np.c_[x+2.6*np.sin(w*9-d*26)*np.exp(-w*2.4)*ss(0,.12,d),.8*np.cos(w*7-d*20)*np.exp(-w*3)*ss(0,.12,d),y+w*60];bukul(UST[i],q)
        for K,p,yon in((TEL[i],P[-1],np.array([math.sin(th[-1]),0,math.cos(th[-1])])),(TELU[i],q[0],np.array([0,0,-1.]))):
            for j,o in enumerate(K):o.hide_render=False;v=SB[i][j]*.55;bukul(o,[p+yon*h*1.5+v*h*h*1.3 for h in np.linspace(0,1,6)])
nokta(KAB,(-7,-16,44),5200,(1,.8,.55),2,C);nokta(KAB,(9,-10,30),1900,(.5,.7,1),2,C)
# --- hız çarkı ---
CX=400.;R0_=6.;cy_=lambda *a:(CX+a[0],a[1],a[2]);Q=nes('cark',None,HIZ,None,None,(CX,0,0));TUM.append(Q)
torna('jant',[(-.9,R0_),(-.5,R0_),(-.25,R0_-.55),(.25,R0_-.55),(.5,R0_),(.9,R0_)],CKM,HIZ,Q,eks='Y',n=96);torna('gob',[(-1.5,1.),(1.4,1.)],KROM,HIZ,Q,eks='Y')
torna('kapk',[(-1.05,R0_-.9),(-.92,R0_-.8)],SRI,HIZ,Q,eks='Y',n=96)
for i in range(5):a=2*PI*i/5+.3;sil('del',.85,.3,(3.6*math.cos(a+.63),-1.,3.6*math.sin(a+.63)),SYH,HIZ,'Y',40,Q)
AGR=[]
for s in(0,1): # savrulan ağırlıklar
    a=PI*s;m=nes('mil',None,HIZ,None,Q,(3.4*math.cos(a),-1.6,3.4*math.sin(a)),(0,-a,0));TUM.append(m);AGR.append((m,-a));prizma('agr',[(-.6,-.55),(.5,-.6),(1.6,.4),(2.05,2.),(1.7,3.2),(2.35,3.9),(1.3,4.1),(.5,3.3),(.3,1.6),(-.6,.6)],.8,KRZ,HIZ,m);sil('pim',.33,1.2,(0,0,0),KROM,HIZ,'Y',24,m)
DS=[]
for i in range(16):
    a=2*PI*i/16;c,s=math.cos(a),math.sin(a)
D=36;Pd=[]
for i in range(16):
    a=2*PI*i/16
    for da,r in((0,7.05),(.24,8.),(.39,8.)):Pd.append((r*math.cos(a+da),r*math.sin(a+da)))
dis=[(9.4*math.cos(-2*PI*i/96),9.4*math.sin(-2*PI*i/96)) for i in range(96)]
k=delikli('disler',dis,[Pd],.9,CKM,HIZ,(CX,-1.6,0));k.rotation_euler=(PI/2,0,0)
[sil('civ',.3,.5,(CX+8.7*math.cos(a),-2.1,8.7*math.sin(a)),KROM,HIZ,'Y',6) for a in np.linspace(.2,2*PI+.2,8,False)]
a_=np.linspace(0,PI,40);cizgi('hhalat',[(CX+R0_-.25,0,-60)]+[(CX+(R0_-.25)*math.cos(q),0,(R0_-.25)*math.sin(q)) for q in a_]+[(CX-R0_+.25,0,-60)],.3,HAL,HIZ)
for x in(-9.6,9.6):kut('bacak',(1.4,2.4,16),(CX+x,.6,-9),SRI,HIZ,.12)
kut('taban',(24,6,1.4),(CX,0,-17.6),SRI,HIZ,.12);kut('mduv',(90,1,120),(CX,14,10),duz('mduv',(.045,.07,.1),.85),HIZ,.02);[kut('mpan',(9,1.6,20),(CX+x,12.8,4),KAR,HIZ,.2) for x in(-17,17)]
alan(HIZ,(CX-18,-30,26),(CX,0,0),15000,9,9,(1,.88,.72));alan(HIZ,(CX+26,-16,4),(CX,0,0),6500,6,26,(.45,.66,1));LKZ=nokta(HIZ,(CX,-9,14),0,(1,.08,.04),1.5)
W0=z('ama');WK=z('kilitlendi')-.12
def aci(t):q=min(t,WK)-W0;return 5*q+1.55*q*q
# hedef: durduğunda bir ağırlığın ucu dişe değsin
# --- fren takozu ---
FX=800.;F=nes('fren',None,FRE,None,None,(FX,0,0));RY=nes('rayk',None,FRE,None,None,(FX,0,0));TUM.append(RY);TG=.18;G0=.5
kut('frr',(.9,2.6,420),(0,.4,100),celik('rayc',(.7,.71,.73),.2),FRE,.05,RY)
for i in range(-6,40):kut('ek',(2.6,.7,1.6),(0,2.15,i*9),CKM,FRE,.05,RY);kut('isr',(.92,.03,.12),(0,-.92,i*9+4.5),KRZ,FRE,.01,RY)
TKZ=[]
for s in(-1,1):
    H=3.35;prizma('govde',[(s*(H+.9),-5.5),(s*(H+.9-11*TG),5.5),(s*6.2,5.5),(s*6.2,-5.5)],3.4,SRI,FRE,F,pah=.1)
    w=nes('tk',None,FRE,None,F);TUM.append(w);b=H+.9-5.5*TG-.45-G0;prizma('takoz',[(0,-3.6),(s*(b+3.6*TG),-3.6),(s*(b-3.6*TG),3.6),(0,3.6)],3.,KRZ,FRE,w,pah=.06);[kut('dis',(.14,3.02,.22),(s*.05,0,q),SYH,FRE,.02,w) for q in np.arange(-3.2,3.4,.5)];sil('cubuk',.24,7,(s*1.2,0,-7),KROM,FRE,'Z',24,w);TKZ.append((w,s))
    [sil('gciv',.36,.35,(s*5.3,-1.8,q),KROM,FRE,'Y',6,F) for q in(-4.2,4.2)]
KP=nes('kopru',None,FRE,None,F);TUM.append(KP);kut('kpr',(5.2,1.4,.9),(0,-1.9,-10.2),CKM,FRE,.1,KP);cizgi('khal',[(5.6,-1.9,-60),(5.6,-1.9,60)],.2,HAL,FRE).parent=KP;kut('kol',(3.6,.7,.7),(4.1,-1.9,-10.2),CKM,FRE,.08,KP)
kut('ctabb',(26,9,2.4),(0,1,8.2),CKM,FRE,.12,F);kut('ctab2',(26,.6,30),(0,5.2,24.5),AHS,FRE,.05,F);kut('fduv',(90,1,160),(FX,10,0),duz('fduv',(.05,.065,.09),.85),FRE,.02)
KVL=[];KVM=isik('kiv',(1.,.55,.12),30)
for i in range(110):o=kut('kv',(.07,.07,.5),(0,0,0),KVM,FRE,.01);KVL.append((o,random.random(),random.choice((-1,1)),random.Random(i)));TUM.append(o)
alan(FRE,(FX-20,-30,20),(FX,0,0),15000,10,10,(1,.9,.76));alan(FRE,(FX+26,-18,-6),(FX,0,0),7000,6,26,(.45,.66,1));LKV=nokta(FRE,(FX,-4,-2),0,(1,.5,.15),.8)
TB=z('sıkışıyor')-.05;VF=46.
def ryol(t): # rayın yukarı kayması
    D_=t_dur-TB
    if t<TB:return VF*(t-TB)
    q=min(t-TB,D_);return VF*q-VF*q*q/(2*D_)
# --- kabinin yeri ---
KON=[(0,12*KAT),(z('on',1)-.4,12*KAT+4),(z('bir')+.1,11*KAT+6),(z('on',2)+.15,10*KAT+6),(z('dokuz')+.15,9*KAT+4),(z('hızlanıyorsun')+.4,7.2*KAT),(z('ama'),6*KAT)]
CZ=ari(*KON)
def cz(t,sh):
    if sh in('ip1','ic1','ip2'):return 12*KAT+.05*math.sin(t*23)*(sh!='ip1')
    if sh=='dus':return float(CZ(t)[0])
    k=z('korumaz');return CS-1.7*ss(k,k+.12,t)+.12*math.sin((t-k)*30)*math.exp(-(t-k)*5)*(t>k)
alan(KAB,(-24,-52,30),(0,0,8),13000,14,14,(1,.88,.72)).parent=C;alan(KAB,(30,-36,2),(0,0,8),6500,10,30,(.5,.7,1)).parent=C
def poz(t,sh):
    T=T0[0];guncelle(T);c=cz(t,sh);C.location=(0,0,c);sal=lambda g,h:g*math.sin(t*h)
    dis=sh in('ip1','ip2');kapali(*{'cark':(HIZ,),'fren':(FRE,)}.get(sh,(KUL,KAB)))
    ac=.0 if sh in('ip1','ic1','ip2','dus') else 1.
    for o,s in CKA:o.location=(s*(2.+ac*2.25),5.45,10.25)
    for o in kapk:o.location.x=o['s']*(2.27+(2.5 if o['k']==DK and ac else 0))
    RAK['12'].hide_render=sh!='ic1';RAK['5'].hide_render=sh not in('ic2','kay','sa','sb','son','ara')
    LB.data.energy=1700 if T<z('söndü')-.05 or z('söndü')+.05<T<z('söndü')+.12 else 0;LK.data.energy=0 if T<z('söndü')+.2 else 420+160*math.sin(T*5)
    ipler(99 if T>t_dur else T)
    if sh=='ara':
        for i in range(5):UST[i].hide_render=True;[setattr(o,'hide_render',True) for o in TELU[i]]
    else:
        for i in range(5):UST[i].hide_render=sh in('ic2','kay','sa','sb','son')
    for o in KAB.objects:
        if o.name.startswith('tut'):o.hide_render=sh=='sb'
    AYK.location.x=1.1+.05*math.sin(t*2)
    if sh=='ip1':
        d=t-.18;s=.35*math.exp(-max(0,d)*4)*math.sin(d*40)*(d>0);bak((.2+s,0,c+34+s),lerp(37,31,t/2.9),lerp(-70,-78,t/2.9),lerp(9,14,t/2.9),40,.006)
    elif sh=='ip2':u=(t-z('öbür'))/3.8;d=t-t_kop;s=.3*math.exp(-max(0,d%.3)*5)*math.sin(d*45)*(0<d<1.1);bak((s,0,c+33.5+s),lerp(40,34,u),lerp(-112,-98,u),lerp(2,16,u),42,.006)
    elif sh=='ic1':u=(t-z('on'))/2.6;bak((.6,5,c+lerp(14.5,17.5,u)),lerp(10.6,9.6,u),lerp(-96,-91,u),lerp(-4,-9,u),72,.002)
    elif sh=='dus':u=(t-z('on',1))/3.8;bak((sal(.12,37),0,c+13+2*u+sal(.12,43)),lerp(78,66,u),lerp(-84,-92,u),lerp(8,2,u),42,.003)
    elif sh=='ara':u=(t-z('ama',1))/2;bak((0,0,c+13),lerp(62,54,u),lerp(-104,-96,u),lerp(12,6,u),42,.003)
    elif sh=='ic2':u=(t-z('kapı'))/4.4;bak((lerp(-.4,.4,u),6,c+lerp(12.6,14.4,u)),lerp(10.8,10,u),lerp(-94,-86,u),lerp(-8,-14,u),74,.002)
    elif sh=='kay':u=(t-z('fren'))/3.7;bak((.3,6,c+lerp(15,15.6,u)),lerp(9.4,7.6,u),lerp(-98,-90,u),lerp(-10,-14,u),70,.002)
    elif sh in('sa','son'):u=(t-z('a' if sh=='sa' else 'yorumlara'))/(2.2 if sh=='sa' else 3.8);bak((.2,7,c+(16.6 if sh=='sa' else 14.6)),lerp(8.6,5.6,u) if sh=='sa' else lerp(12.4,11.6,u),lerp(-92,-88,u) if sh=='sa' else lerp(-100,-90,u),-12 if sh=='sa' else -8,66 if sh=='sa' else 76,.002)
    elif sh=='sb':u=(t-z('b'))/2.6;bak((4.6,4.5,c+lerp(7.6,6.7,u)),lerp(7.5,4.6,u),lerp(-108,-98,u),6,46,.02)
    elif sh=='cark':
        a=aci(t);Q.rotation_euler=(0,-a,0);q=ss(W0+.6,WK,t)
        for m,b in AGR:m.rotation_euler=(0,b+lerp(-.28,ACK,q),0)
        e=max(0,t-WK);s=.35*math.exp(-e*6)*math.sin(e*60)*(t>WK);LKZ.data.energy=9000*ss(WK,WK+.1,T)*(.6+.4*math.sin(T*16));u=(t-W0)/5;bak((CX+s,0,s-1.2),lerp(48,35,ss(0,1,u)),lerp(-118,-92,u),lerp(14,4,u),42,.006)
    elif sh=='fren':
        RY.location=(FX,0,(ryol(t)+400)%9-9 if t<TB else (ryol(t)+400)%9-9) if False else (FX,0,-180+ryol(t));q=ss(z('kabinin')+.9,TB+.02,t)
        for w,s in TKZ:w.location=(s*(.45+G0*(1-q)),0,q*G0/TG-1.2)
        KP.location=(0,0,q*G0/TG-1.2);e=t-TB;tr=.16*math.sin(t*90)*(0<e<t_dur-TB);yan=TB<T<t_dur;LKV.data.energy=(2600+1500*math.sin(T*70)) if yan else 0
        for o,f0,s,rr in KVL:
            w=.32;cc=math.floor(T/w+f0);td=t-(cc-f0)*w;r=random.Random(int(f0*1e6)+cc);vz=r.uniform(8,34);vx=s*r.uniform(2,14);vy=-r.uniform(2,16);o.location=(FX+s*.5+vx*td,-1.4+vy*td,r.uniform(-3,3)+vz*td-30*td*td);o.rotation_euler=(vy*.05,math.atan2(vx,vz-60*td),0);o.hide_render=not(TB<(cc-f0)*w<t_dur-.05)
        u=(t-z('kabinin'))/4.6;bak((FX+tr,0,-1.2+tr),lerp(40,28,ss(0,.8,u)),lerp(-66,-88,u),lerp(-14,2,u),42,.006)
# ağırlık dişe değdiği açı: ucun yarıçapı 7,9
def ucr(q):m=3.4+2.35*math.cos(q)+3.9*math.sin(q);n_=-2.35*math.sin(q)+3.9*math.cos(q);return math.hypot(m,n_)
ACK=min(np.linspace(-.3,1.2,400),key=lambda q:abs(ucr(q)-7.75));print('agirlik acisi',round(ACK,2),'sure',round(t_son,2),'kare',SR_)
grupla('takoz-',TKZ[0][0]);grupla('takoz+',TKZ[1][0]);grupla('ray',RY)
for o in F.children:
    if o.name.startswith('govde'):o['grup']='yuva'
if __name__=='__main__':basla(poz,KES,[('takoz-','yuva'),('takoz+','yuva')],sure=SR_)
