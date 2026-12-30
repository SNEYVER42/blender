# KARE KAPAK: rögar kapağı neden yuvarlak. 1 birim = 10 cm. Kâğıt kesim sokak, turuncu-yeşil. Kapak merkezi (0,0), yol yüzü z=0
from parca import *
random.seed(8);z=soz('kapak');SR_=int(z.son*30)
SOK,KAREK,YUV,KES_=[set_(a) for a in('sokak','kare','yuvarlak','kesitset')]
TG_=z('ertesi')-.05;gun=lambda t:1. if t>=TG_ else 0.
sc.view_settings.exposure=.1;BG=W.node_tree.nodes['Background']
def kagit(ad,gece,gunduz=None,parla=0.,doku=.35):
    n=N(ad);P=n('TexCoord').outputs['Object'];g=n.gur(9.,6,P);g2=n.gur(.35,4,P);r=n.mix(deger(n,gun),gece,gunduz or gece);k=n.mix(n.ara(g2,.3,.7,0,1),n.mix(.16,r,(0.,0.,0.)),r)
    if parla:n.bag(Emission_Color=r,Emission_Strength=parla)
    return n.bag(Base_Color=k,Roughness=.88,Specular_IOR_Level=.25,Normal=n.kab(g,doku,.03))
YOLM=kagit('yolm',(.035,.09,.085),(.2,.3,.25));KLDM=kagit('kldm',(.12,.17,.13),(.62,.55,.38));CZM=kagit('czm',(.55,.42,.2),(.95,.85,.6));DMR=kagit('dmr',(.09,.115,.105),(.12,.15,.14),0,.6);DMA=kagit('dma',(.2,.24,.2),(.27,.31,.27),0,.6);BRZ=kagit('brz',(.62,.28,.05),(.75,.34,.06));KIRM=kagit('kirm',(.7,.11,.03));KRMM=kagit('krmm',(.8,.7,.48))
TUG=N('tug');b_=TUG('TexBrick',{'Vector':TUG('Mapping',{'Vector':TUG('TexCoord').outputs['UV'],'Scale':(1.,1.,1.)}).outputs[0],'Color1':(.5,.17,.045),'Color2':(.36,.11,.035),'Mortar':(.1,.075,.05),'Scale':1.,'Mortar Size':.05,'Brick Width':1.7,'Row Height':.8});TUG=TUG.bag(Base_Color=b_.outputs[0],Roughness=.9,Normal=TUG.kab(b_.outputs[1],-.5,.08))
TEN=kagit('ten',(.85,.36,.06),(.9,.4,.07),0,.2);EKL=kagit('ekl',(.03,.12,.1),(.03,.14,.12),0,.2)
# --- yol: iki sürüm (kare delik, yuvarlak delik) ---
RY,RK=3.,3.4;KE,KK=3.,3.3;cem=lambda r,n=72:[(r*math.cos(-2*PI*i/n),r*math.sin(-2*PI*i/n)) for i in range(n)]
kr=lambda a:[(-a,-a),(-a,a),(a,a),(a,-a)]
def yolset(c,dl,cer,duvar,x0=0):
    delikli('yolk',dort(150,26,0,-4),[dl],.6,YOLM,c,(x0,0,-.32));delikli('yolk2',dort(150,26,0,-4),[cer],.5,BRZ,c,(x0,0,-.9));delikli('yolk3',dort(150,26,0,-4),[cer],.6,KLDM,c,(x0,0,-1.5))
yolset(KAREK,kr(3.45),kr(KE),None);yolset(YUV,cem(3.55),cem(RY),None)
delikli('cerk',kr(3.95)[::-1],[kr(3.45)],.12,BRZ,KAREK,(0,0,.03));delikli('cery',cem(4.05)[::-1],[cem(3.55)],.12,BRZ,YUV,(0,0,.03))
D_=46.
def ic(ad,P,c,x0=0): # içe bakan tuğla kuyu
    n=len(P);L=0;v=[];uv=[]
    for i in range(n+1):a=P[i%n];v+=[(a[0]+x0,a[1],-1.7),(a[0]+x0,a[1],-D_)];uv+=[(L,0),(L,D_)];L+=math.dist(P[i%n],P[(i+1)%n])
    return nes(ad,ag(ad,v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],uv),c,TUG)
ic('kuyuk',kr(KE),KAREK);ic('kuyuy',cem(RY),YUV)
for c in(KAREK,YUV):
    for i in range(18):cizgi('bas',[(-.9,2.95,-3.5-i*2.3),(-.9,2.3,-3.5-i*2.3),(.9,2.3,-3.5-i*2.3),(.9,2.95,-3.5-i*2.3)],.13,DMA,c)
    kut('su',(7,7,.3),(0,0,-D_+1),yanar('su_'+c.name,(.05,.5,.42),lambda t:.5),c,.02)
KL=nokta(KAREK,(0,0,-22),1400,(1,.5,.15),1);YL=nokta(YUV,(0,0,-22),1400,(1,.5,.15),1)
# --- kapaklar ---
def kapak_kare(c,par=None):
    k=nes('kkok',None,c,None,par);kut('kk',(2*KK,2*KK,.44),(0,0,0),DMR,c,.1,k)
    for i in range(5):
        for j in range(5):kut('kb',(.86,.86,.14),((i-2)*1.2,(j-2)*1.2,.26),DMA if (i+j)%2 else BRZ,c,.05,k)
    return k
def kapak_yuv(c,par=None):
    k=nes('ykok',None,c,None,par);torna('yk',[(-.22,RK-.08),(-.14,RK),(.14,RK),(.22,RK-.08)],DMR,c,k,n=96)
    for r,w,mt in((3.05,.13,BRZ),(1.05,.12,BRZ)):o=delikli('yh',cem(r+w)[::-1],[cem(r-w)],.14,mt,c,(0,0,.27),k)
    for q,n in((1.75,8),(2.5,14)):
        for i in range(n):a=2*PI*i/n;kut('yb',(.42,.62,.14),(q*math.cos(a),q*math.sin(a),.27),DMA if i%2 else BRZ,c,.05,k,(0,0,a))
    torna('yg',[(.2,.6),(.36,.55)],KIRM,c,k);return k
KKP,YKP=kapak_kare(KAREK),kapak_yuv(YUV);TUM+=[KKP,YKP]
for k in(KKP,YKP):k.rotation_mode='QUATERNION'
# --- sokak: kâğıt katmanlar ---
kut('kldr',(300,16,1.1),(0,30,-.05),KLDM,SOK,.12);kut('bord',(300,.9,1.3),(0,21.8,.0),BRZ,SOK,.12);kut('kldo',(300,16,1.1),(0,-38,-.05),KLDM,SOK,.12)
for x in range(-140,150,17):kut('cz',(9,.8,.05),(x,-13,.03),CZM,SOK,.01)
PR=[((.03,.17,.14),(.75,.42,.16)),((.05,.26,.2),(.9,.58,.24)),((.62,.24,.05),(.45,.62,.42)),((.78,.38,.1),(.62,.76,.52)),((.85,.52,.2),(.85,.86,.62))]
CAM=kagit('camk',(1.,.62,.2),(.55,.75,.7),1.4)
def bina(x,y,g,h,mt,k):
    D=[];nx=max(2,int(g/6));nz=int((h-9)/7)
    for i in range(nx):
        for j in range(nz):
            a=(i+.5)*g/nx-g/2;b=8+j*7
            if random.random()<.85:D.append([(a-1.3,b-1.8),(a-1.3,b+1.4),(a,b+2.3),(a+1.3,b+1.4),(a+1.3,b-1.8)])
    dis=[(-g/2,0),(g/2,0),(g/2,h),(g*.2,h),(g*.2,h+3),(0,h+6),(-g*.2,h+3),(-g*.2,h),(-g/2,h)] if k%3==0 else [(-g/2,0),(g/2,0),(g/2,h),(0,h+g*.35),(-g/2,h)] if k%3==1 else dort(g/2,h/2,0,h/2)
    o=delikli('bina',dis,D,1.1,mt,SOK,(x,y,0));o.rotation_euler=(PI/2,0,0);kut('bcam',(g-1,.2,h-2),(x,y+1.6,h/2),CAM,SOK,.02);kut('bark',(g+1.6,.6,h*.9),(x,y+2.6,h*.45),mt,SOK,.05)
MT=[kagit('kat%d'%i,*p) for i,p in enumerate(PR)]
for k,(y,h0,h1) in enumerate(((40,26,40),(58,40,62),(80,62,90),(106,88,124))):
    x=-130+k*7;i=0
    while x<130:g=random.uniform(18,28);bina(x,y,g,random.uniform(h0,h1),MT[k],i+k);x+=g+random.uniform(0,3);i+=1
torna('ay',[(0,17),(.6,17)],kagit('ay',(1.,.78,.4),(1.,.62,.2),1.1),SOK,None,(26,150,128),'Y',96);nes('gokk',ag('gokk',[(-400,170,-20),(400,170,-20),(400,170,400),(-400,170,400)],[(0,1,2,3)]),SOK,kagit('gokk',(.03,.13,.15),(.98,.72,.38),.5))
LSM=yanar('lsm',(1.,.62,.22),lambda t:14*(1-gun(t))+.3)
for x in(-46,20,84):
    cizgi('dirk',[(x,24.5,0),(x,24.5,34),(x,23,37.5),(x,19,38.5)],.42,EKL,SOK);torna('fnr',[(0,2.4),(1.4,1.2),(1.7,.4)],BRZ,SOK,None,(x,18.4,37));torna('amp',[(0,1.4),(.3,1.3)],LSM,SOK,None,(x,18.4,36.6))
LMB=[nokta(SOK,(x,17,34),15000,(1,.6,.25),1.6) for x in(-46,20,84)]
for i,x in enumerate((-22,52)): # kâğıt ağaç
    cizgi('gvd',[(x,26,0),(x+.6,26,9),(x-.4,26,16)],.7,BRZ,SOK)
    for j in range(4):o=torna('ypr',[(0,.4)]+[(q*1.,(5.6-.5*j)*math.sin(q*PI/6)) for q in range(1,6)]+[(6,.3)],MT[1+(j%2)] if False else MT[j%2],SOK,None,(x+random.uniform(-3,3),26+random.uniform(-2,2),13+j*3.6),n=14)
KNI=nes('koni',None,SOK,None,None,(7.6,3.4,0));torna('kn',[(0,1.7),(.35,1.7),(.36,1.2),(4.4,.3)],KIRM,SOK,KNI);[torna('kns',[(q,1.2-.205*q+.03),(q+.7,1.2-.205*(q+.7)+.03)],KRMM,SOK,KNI) for q in(1.3,2.7)]
# --- yağmur ---
YGM=isik('ygm',(.75,.9,.85),1.1);YG=[]
for i in range(260):o=cizgi('yg',[(0,0,0),(.12,0,1.9)],.028,YGM,SOK);YG.append((o,random.uniform(-26,26),random.uniform(-26,24),random.random()));TUM.append(o)
# --- ölçü çubukları ---
OLA=isik('ola',(1.,.75,.12),3.2);OLB=isik('olb',(.2,1.,.55),2.6)
def cubuk(ad,L,mt,c,yer,a,yazi_,yo,sz=1.15):
    k=nes(ad,None,c,None,None,yer,(0,0,a));kut('cb',(L,.2,.1),(0,0,0),mt,c,.02,k);[kut('cbu',(.2,.95,.1),(s*L/2,0,0),mt,c,.02,k) for s in(-1,1)];harf(yazi_,sz,(0,yo,0),mt,c,k,(0,0,0),.03) if yazi_ else None;return k
CBK=cubuk('kenar',6.,OLB,KAREK,(0,-5.3,.15),0,'KENAR',-1.3);CBC=cubuk('capraz',8.48,OLA,KAREK,(0,0,.22),PI/4,None,0);HCP=harf('ÇAPRAZ DAHA UZUN',1.15,(0,-8.6,.15),OLA,KAREK,None,(0,0,0),.03)
CBY=cubuk('cap',6.8,OLA,YUV,(0,0,.62),0,None,0);CBE=cubuk('cap2',6.8,OLB,YUV,(0,-5.6,.15),0,'HEP AYNI',-1.4)
# --- kesit kuyu (düşüş) ---
CX=400.;D2=[(-3.,0),(-3.,0)]
for i,(a,b,mt) in enumerate(((0,-.6,YOLM),(-.6,-1.3,BRZ),(-1.3,-2.6,KLDM),(-2.6,-12,MT[2]),(-12,-26,MT[1]),(-26,-70,MT[0]))):
    for s in(-1,1):
        g=20.;x1=3.45 if i==0 else 3.
        P=[(s*x1,a),(s*g,a)]+[(s*(g-q*2),b+.5*math.sin(q*1.3+i)) for q in range(int((g-x1)/2)+1)]+[(s*x1,b)];prizma('ktm',P if s>0 else P[::-1],8-i*.45,mt,KES_,None,(CX,4+i*.22-.0,0),pah=.05)
v=[(CX-3,8.2,-1.3),(CX+3,8.2,-1.3),(CX+3,8.2,-70),(CX-3,8.2,-70)];nes('karka',ag('karka',v,[(0,1,2,3)],[(0,0),(6,0),(6,69),(0,69)]),KES_,TUG)
for i in range(26):cizgi('basc',[(CX-1,8.1,-3-i*2.3),(CX-1,7.4,-3-i*2.3),(CX+1,7.4,-3-i*2.3),(CX+1,8.1,-3-i*2.3)],.14,DMA,KES_)
kut('ksu',(7,9,2),(CX,4,-46),yanar('ksu',(.05,.55,.45),lambda t:.9),KES_,.02);nes('kgok',ag('kgok',[(CX-90,40,-5),(CX+90,40,-5),(CX+90,40,90),(CX-90,40,90)],[(0,1,2,3)]),KES_,kagit('kgok',(.03,.15,.16),None,.5));KK2=kapak_kare(KES_);KK2.rotation_mode='QUATERNION';TUM.append(KK2)
for i in range(6):kut('uz',(9,.6,random.uniform(12,26)),(CX-24+i*9.4,30,8),MT[i%2],KES_,.04)
alan(KES_,(CX-16,-34,22),(CX,3,-8),17000,12,12,(1,.8,.56));alan(KES_,(CX+22,-26,-20),(CX,3,-16),9000,8,24,(.4,.85,.7));nokta(KES_,(CX,2,-40),2600,(.2,1,.8),1.5)
# --- manken ---
SEN=manken(SOK,TEN,EKL,(KRMM,KIRM));SENC=manken(KES_,TEN,EKL,(KRMM,KIRM))
def yuru(p,x0=0,y0=0,v=9.6):
    X=x0+v*p;H=Vector((X,y0,9.35+.22*math.cos(p*4*PI)));N_=H+Vector((.5,0,5.05));B=N_+Vector((.25,0,1.5));bl=[];dz=[];kl=[];om=[];dr=[];el=[]
    for i,s in enumerate((-1,1)): # sağ (y-) ve sol
        q=(p+.5*i)%1;st=q<.5;ax=lerp(2.4,-2.4,q/.5) if st else lerp(-2.4,2.4,ss(.5,1,q));az=.78+(0 if st else 1.7*math.sin(PI*(q-.5)/.5));K_=H+Vector((0,s*.95,-.2));A=Vector((X+ax,y0+s*.85,az));kl.append(K_);bl.append(A);dz.append(ik(K_,A,4.35,4.25,(1,0,.1)));w=.55*math.cos(2*PI*q);S=N_+Vector((-.05,s*1.95,-.55));D=S+Vector((-math.sin(w),s*.12,-math.cos(w)))*2.8;om.append(S);dr.append(D);el.append(D+Vector((math.sin(.75-w),0,-math.cos(.75-w)))*2.5)
    return dict(kalca=H,boyun=N_,bas=B,omuz=om,dirsek=dr,el=el,kalc=kl,diz=dz,bilek=bl,sag=(0,-1,0),burun=(1,0,0),ayakyuk=(0,0,1),basyuk=(.12,0,1))
def adim(u,b,hx=1.2): # u: ayak kapağa iner, b: kapak ayağın altında yatar
    H=Vector((lerp(-5.2,-1.6,u)+.4*b,0,9.35-.25*b));N_=H+Vector((.5-.9*b,0,5.05-.1*b));B=N_+Vector((.25-.5*b,0,1.5));A=[Vector((lerp(-6.5,hx,ss(0,1,u)),-.85,.95+2.4*math.sin(PI*min(1,u))-.42*b)),Vector((-5.4,.85,.78+.5*b))];kl=[H+Vector((0,s*.95,-.2)) for s in(-1,1)];dz=[ik(kl[i],A[i],4.35,4.25,(1,0,.1)) for i in(0,1)];om=[N_+Vector((-.05,s*1.95,-.55)) for s in(-1,1)];dr=[om[i]+Vector((-.5,(-1,1)[i]*(.4+2*b),-2.7+1.6*b)) for i in(0,1)];el=[dr[i]+Vector((1.6,(-1,1)[i]*(.2+1.4*b),-1.7+2.6*b)) for i in(0,1)]
    return dict(kalca=H,boyun=N_,bas=B,omuz=om,dirsek=dr,el=el,kalc=kl,diz=dz,bilek=A,sag=(0,-1,0),burun=(1,0,0),ayakyuk=(0,0,1),basyuk=(.1,0,1))
def dusus(x,y,zz,t):
    H=Vector((x,y,zz));N_=H+Vector((.3,0,5.1));B=N_+Vector((.1,0,1.5));w=math.sin(t*15);kl=[H+Vector((s*.0,s*.95,-.2)) for s in(-1,1)];bl=[H+Vector((1.1+.8*w*s,s*.9,-7.6)) for s in(-1,1)];dz=[ik(kl[i],bl[i],4.35,4.25,(1,0,.2)) for i in(0,1)];om=[N_+Vector((0,s*1.95,-.55)) for s in(-1,1)];dr=[om[i]+Vector((.5*w*(-1,1)[i],(-1,1)[i]*.5,2.7)) for i in(0,1)];el=[dr[i]+Vector((.7*w,(-1,1)[i]*.1,2.5)) for i in(0,1)]
    return dict(kalca=H,boyun=N_,bas=B,omuz=om,dirsek=dr,el=el,kalc=kl,diz=dz,bilek=bl,sag=(0,-1,0),burun=(.4,0,-1),ayakyuk=(1,0,.3),basyuk=(.1,0,1))
def qd(o,yaw,tilt): # tilt: 0 yatık, 90 dik; yaw: dikken duruş yönü
    q=Quaternion((0,0,1),yaw)@Quaternion((1,0,0),tilt)
    if o.rotation_quaternion.dot(q)<0:q.negate()
    o.rotation_quaternion=q
AL=nokta(SOK,(-9,-16,18),4200,(1,.72,.45),3);GL=alan(SOK,(-60,-70,90),(0,10,8),0,30,30,(1,.86,.62));DL=alan(SOK,(30,-50,40),(0,5,6),9000,30,20,(.4,.85,.8));TUM+=[AL]
# --- akış ---
KES=kesit([(0,'kanca'),(z('şu')-.05,'asagi'),(z('gece')-.05,'sokak'),(z('yerinden')-.05,'bas'),(z('kare',1)-.05,'kare'),(z('arkasından')-.05,'dus'),(z('ama')-.05,'yuv'),(z('çünkü')-.05,'ayni'),(z('kurtuldun')-.05,'oh'),(z('ertesi')-.05,'gun'),(z('kapağı')-.05,'yeni'),(z('sen',1)-.05,'son')])
KY=lambda a:.3+1.6*math.sin(a) # yuvarlak kapağın kenara dayandığı yükseklik
def kare_dus(t,a,b,c_,d_): # kalk, dön, çaprazla, düş
    u=ss(a,a+.7,t);y=ss(a+.45,b,t);g=ss(c_,d_,t);f=max(0,t-d_);return Vector((0,0,.25+lerp(0,5.4,u)-g*4.1-55*f*f-6*f)),PI/4*y,PI/2*ss(a+.25,b-.1,t)
def poz(t,sh):
    T=T0[0];guncelle(T);g=gun(T);kr_=sh in('kanca','asagi','kare','yeni','son','gun');kapali(*((KES_,) if sh=='dus' else (SOK,KAREK if kr_ else YUV)))
    BG.inputs[0].default_value=(.95,.8,.55,1) if g else (.12,.4,.42,1);BG.inputs[1].default_value=.75 if g else .3
    for l in LMB:l.data.energy=0 if g else 15000
    AL.data.energy=1500 if g else 4200;GL.data.energy=150000 if g else 0;DL.data.energy=9000 if not g else 16000
    for o,x,y,f in YG:
        o.hide_render=bool(g) or sh=='dus' or (x*x+y*y<16 and sh!='asagi');q=(f+t*2.1+.0)-math.floor(f+T*2.1);o.location=(x+q*-2.4+2.4,y,34-q*36 if sh not in('kanca','bas','kare','yuv','ayni') else 22-q*24)
    [setattr(o,'hide_render',sh in('kanca','asagi','kare','yuv','ayni','dus')) for o in SEN.hep];KNI.location=(7.6,3.4,0) if g else (0,0,-300)
    for k,v in((CBK,sh=='kare' and T>z('dönünce')),(CBC,sh=='kare' and z('dönünce')<T<z('geçer')+.2),(HCP,sh=='kare' and T>z('çaprazdan')-.05),(CBY,sh=='ayni'),(CBE,sh=='ayni')):goster(k,v)
    AL.location=(-9,-16,18)
    if sh=='kanca':
        p,y,a=kare_dus(t+.55,0,.75,.8,1.5);KKP.location=p;qd(KKP,y,a);u=t/1.8;bak((0,0,.8),lerp(27,22,u),lerp(-104,-92,u),lerp(33,44,u),42,.004)
    elif sh=='asagi':
        u=(t-z('şu')+.05);KKP.location=(0,0,-1.5-u*20-14*u*u+6.5);qd(KKP,PI/4,PI/2+.08*math.sin(u*3));zz=-7-u*15-7*u*u;bak((.2,.4,zz+20),20+.0,-90+u*14,-86,70,.001,8)
    elif sh=='sokak':p=(t-z('gece'))*.62;SEN(yuru(p,-17,0));qd(YKP,0,.0);YKP.location=(0,0,.12);YKP.rotation_quaternion=Quaternion((0,1,0),.07);u=(t-z('gece'))/1.8;bak((-4+u*2,4,lerp(17,14.5,u)),lerp(62,52,u),lerp(-100,-88,u),lerp(5,8,u),46,.003)
    elif sh=='bas':
        t1=z('kapağına');u=cl((t-t1+.75)/.85);b=ss(t1+.1,t1+.5,t);SEN(adim(u,b));a=.07-.36*b+.05*math.sin((t-t1)*20)*math.exp(-max(0,t-t1-.4)*4)*(t>t1+.4);YKP.location=(.15*b,0,.14+.42*b);YKP.rotation_mode='QUATERNION';YKP.rotation_quaternion=Quaternion((0,1,0),-a);w=(t-z('yerinden'))/2.6;s=.12*math.exp(-max(0,t-t1-.1)*5)*math.sin(t*50)*(t>t1+.1);bak((-1.+s,0,2.6+s),lerp(24,18,w),lerp(-70,-84,w),lerp(7,13,w),42,.006)
    elif sh=='kare':
        p,y,a=kare_dus(t,z('kare',1),z('dönünce')+.3,z('çaprazdan')+.25,z('düşer')-.12);KKP.location=p;qd(KKP,y,a);u=(t-z('kare',1))/3.7;bak((0,-1.4,1.6-.8*u),lerp(33,29,u),lerp(-104,-90,u),lerp(30,50,ss(.1,.8,u)),42,.004)
    elif sh=='dus':
        u=t-z('arkasından')+.1;KK2.location=(CX,3.6,-8-16*u-16*u*u);qd(KK2,PI/2+u,PI/2+u*2.4);zz=9.3-3*u-19*u*u;SENC(dusus(CX,3.6,zz,t));bak((CX,2,lerp(2,-13,ss(.1,1.5,u))),lerp(44,40,u),lerp(-97,-86,u),lerp(10,4,u),44,.003)
    elif sh=='yuv':
        a0,a1,a2,a3=z('ama'),z('döndü'),z('yan',1),z('düşmedi')+.12;k=ss(a0+.1,a0+1.,t);sp=2*PI*1.5*ss(a1-.1,a2+.25,t);an=PI/2*k-math.radians(48)*ss(a2-.05,a2+.35,t)*(1-ss(a2+.35,a2+.7,t))*1.-(PI/2)*ss(a3-.32,a3,t)*1.;an=max(0,an);yk=KY(an) if t>a0+1 else lerp(.25,KY(PI/2),k)+3.2*math.sin(PI*k);d=t-a3;an+=.07*math.exp(-max(0,d)*7)*abs(math.sin(d*26))*(d>0);YKP.location=(0,0,yk);qd(YKP,sp,an);u=(t-a0)/4.3;s=.12*math.exp(-max(0,d)*7)*math.sin(d*55)*(d>0);bak((s,-.6,1.4+s),lerp(28,23,u),lerp(-76,-100,u),lerp(24,38,u),42,.004)
    elif sh=='ayni':
        u=(t-z('çünkü'))/2.2;YKP.location=(0,0,.25);qd(YKP,0,0);CBY.rotation_euler=(0,0,-3.6*u*1.4);bak((0,-1.6,0),lerp(27,24,u),-90,lerp(66,76,u),42,.003)
    elif sh=='oh':u=(t-z('kurtuldun'))/1.1;YKP.location=(0,0,.25);qd(YKP,0,0);J=adim(1,0);SEN(yuru(.98+.0*u,-9.6,0));bak((0,0,11),lerp(44,40,u),lerp(-64,-72,u),4,42,.004)
    elif sh=='gun':p=(t-z('ertesi'))*.62;SEN(yuru(p,-20,0));KKP.location=(0,0,.25);qd(KKP,0,0);u=(t-z('ertesi'))/2.3;bak((-6+u*4,4,lerp(17,14.5,u)),lerp(62,54,u),lerp(-96,-84,u),lerp(6,8,u),46,.003)
    elif sh=='yeni':KKP.location=(0,0,.25);qd(KKP,0,0);SEN(yuru(.98,-22,0));w=ss(.1,1.3,t-z('kapağı'));u=(t-z('kapağı'))/2.6;bak((lerp(-6,0,w),0,lerp(10,.4,w)),lerp(34,20,w),lerp(-60,-84,u),lerp(6,48,w),44,.004)
    else:
        u=(t-z('sen',1))/2.8;KKP.location=(0,0,.25);qd(KKP,0,0);k=.55+.05*math.sin(t*3.2);J=adim(k,0);J['bilek'][0]=Vector((.4,-.85,3.1+.35*math.sin(t*3.2)));J['diz'][0]=ik(J['kalc'][0],J['bilek'][0],4.35,4.25,(1,0,.1));SEN(J);bak((-.6,0,2.8),lerp(24,20,u),lerp(-66,-80,u),lerp(10,18,u),42,.006)
grupla('karekapak',KKP);grupla('yuvkapak',YKP)
for c in(KAREK,YUV):
    for o in c.objects:
        if o.name.startswith('kuyu'):o['grup']='kuyu'
if __name__=='__main__':print('kare',SR_);basla(poz,KES,sure=SR_)
