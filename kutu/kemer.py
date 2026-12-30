# YARIM SANİYE: emniyet kemeri. 1 birim = 10 cm. ileri = -x, sürücü y=0, kamera -y'de
from parca import *
random.seed(5);z=soz('kemer');SR_=int(z.son*30)
ARA,YOL,MAKR,TAM=[set_(a) for a in('araba','yol','makara','tampon')]
sc.view_settings.exposure=.15;W.node_tree.nodes['Background'].inputs[0].default_value=(.12,.16,.35,1);W.node_tree.nodes['Background'].inputs[1].default_value=.35
TEN=duz('ten',(.82,.5,.08),.42,Coat_Weight=.4);EKL=duz('ekl',(.035,.037,.045),.45);BYZ=duz('byz',(.85,.85,.82),.4);KLT=duz('klt',(.06,.07,.1),.75,doku=(6,.3,.03));DKS=duz('dks',(.05,.3,.36),.6);PLS=duz('pls',(.03,.032,.04),.5);SAC=duz('sac',(.03,.2,.42),.28,Coat_Weight=.9,Coat_Roughness=.05);KRZ=duz('krz',(.65,.03,.025),.35,Coat_Weight=.4);SRI=duz('sri',(.88,.52,.03),.36,Coat_Weight=.4);CLK=celik('clk',(.62,.63,.65),.24);CKM=celik('ckm',(.42,.43,.46),.38)
KES=kesit([(0,'pov'),(z('frene')-.05,'pedal'),(z('vücudun')-.05,'firla'),(z('kemerinin')-.05,'mak1'),(z('bilye',1)-.05,'mak2'),(z('pil')-.05,'mak3'),(z('seni')-.05,'tut'),(z('kamyona')-.05,'karis'),(z('arkana')-.05,'arka'),(z('kemeri')-.05,'bos'),(z('bilye',3)-.05,'mak3'),(z('sen')-.05,'tak')])
def orgu(ad,renk): # dokuma kemer, boyuna dikiş
    n=N(ad);uv=n('SeparateXYZ',{0:n('TexCoord').outputs['UV']});w=n.mt('SINE',n.mt('MULTIPLY',uv.outputs[1],900.));x=n.mt('ABSOLUTE',n.mt('SUBTRACT',uv.outputs[0],.5));k=n.mt('GREATER_THAN',x,.36);return n.bag(Base_Color=n.mix(k,renk,tuple(c*2.2 for c in renk)),Roughness=.6,Normal=n.kab(w,.25,.02))
ORG=orgu('orgu',(.16,.165,.18))
# --- yol ve kamyon ---
n=N('asf');P_=n('NewGeometry').outputs['Position'];g=n.gur(.05,6,P_);ASF=n.bag(Base_Color=(.018,.02,.026),Roughness=n.ara(g,.42,.6,.12,.55),Normal=n.kab(n.gur(3.,6,P_),.25,.05))
nes('yolz',ag('yolz',[(-1500,-160,0),(400,-160,0),(400,160,0),(-1500,160,0)],[(0,1,2,3)]),YOL,ASF);CZG=duz('czg',(.75,.75,.72),.5)
for y in(-13,22):dizi(kut('cz',(18,.9,.06),(300,y,.04),CZG,YOL,.01),40,(-42,0,0))
LS=isik('ls',(1.,.72,.4),30);PEM=isik('pem',(1.,.1,.45),7);CYN=isik('cyn',(.08,.7,1.),7);SPN=isik('spn',(1.,.75,.42),2.2)
for i in range(16):
    for y in(-40,48):
        x=120-i*70;sil('dir',.5,62,(x,y,31),PLS,YOL,'Z',16);kut('kl',(1,14,.8),(x,y+(6 if y<0 else -6),62),PLS,YOL,.1);kut('fn',(2,6,.6),(x,y+(12 if y<0 else -12),61.4),LS,YOL,.1)
for i in range(22):
    for s in(-1,1):
        x=60-i*48;h=random.uniform(60,150);y=s*random.uniform(92,110);kut('bn',(44,40,h),(x,y,h/2),PLS,YOL,.3)
        for a in range(5):
            for b in range(int(h/14)):
                if random.random()<.42:kut('pn',(5,.4,7),(x-17+a*8.4,y-s*20.2,8+b*14),SPN,YOL,.02)
        if random.random()<.6:kut('tb',(random.uniform(14,30),.8,random.uniform(4,8)),(x,y-s*21,random.uniform(12,24)),random.choice((PEM,CYN)),YOL,.3)
KM=nes('kamyon',None,YOL);TUM.append(KM);FRN=isik('frn',(1.,.02,.01),26)
kut('kasa',(70,25,27),(-35,0,21.5),BYZ,YOL,.3,KM)
for s in(-1,1):
    kut('kapi',(.5,11.8,25),(.2,s*6.1,21.5),DKS,YOL,.12,KM);[sil('cub',.3,25,(.75,s*q,21.5),CLK,YOL,'Z',16,KM) for q in(2,8.6)];kut('kol',(.8,3,.6),(.9,s*3.6,14),CLK,YOL,.1,KM)
    [kut('frn',(.5,3.2,1.5),(.5,s*8.6,q),FRN,YOL,.15,KM) for q in(5.8,)];kut('frs',(.5,1.6,1.),(.4,s*11.3,33.6),FRN,YOL,.1,KM);torna('tek',[(-1.8,3.6),(-1.5,4.8),(1.5,4.8),(1.8,3.6)],LAS,YOL,KM,(-9,s*9.6,4.8),'Y');torna('jnt',[(-1.85,2.6),(1.85,2.6)],CKM,YOL,KM,(-9,s*9.6,4.8),'Y')
kut('tmp',(1.6,24,1.8),(.2,0,3.4),CKM,YOL,.2,KM);[kut('sr',(.12,2.3,1.),(1.06,-11+q*2.45,3.4),KRZ if q%2 else BYZ,YOL,.02,KM) for q in range(10)];kut('plk',(.2,5.2,1.2),(.6,0,5.9),BYZ,YOL,.05,KM);harf('34 RND 12',1.05,(.75,0,5.9),SYH,YOL,KM,(PI/2,0,PI/2),.01)
LFR=nokta(YOL,(5,0,8),9000,(1,.05,.03),4,KM)
# --- araba içi ---
def koltuk(x,y,c=ARA,arka=False):
    w=5. if not arka else 13.4;kut('otr',(5.4,w,1.7),(x-.4,y,4.9),KLT,c,.6);kut('otr2',(4.4,w*.55,.5),(x-.4,y,5.7),DKS,c,.24);r=(0,.24,0);kut('srt',(1.6,w,7.6),(x+3.2,y,9.),KLT,c,.65,None,r);kut('srt2',(.5,w*.55,6),(x+2.42,y,9.1),DKS,c,.24,None,r)
    for q in((0,) if not arka else(-3.6,3.6)):kut('bsl',(1.1,2.7,1.9),(x+4.35,y+q,14.1),KLT,c,.45,None,r);[sil('bcb',.12,1.6,(x+4.1,y+q+s*.7,12.9),KROM,c,'Z',12) for s in(-1,1)]
koltuk(0,0);koltuk(0,7.6);koltuk(10.6,3.8,ARA,True)
kut('taban',(30,16.4,.7),(2,3.8,2.6),PLS,ARA,.1);kut('hali',(24,15.6,.12),(4,3.8,3.02),KLT,ARA,.02);kut('esk',(26,.8,1.8),(3,-4.1,3.2),SAC,ARA,.25)
kut('tvn',(15,15.4,.5),(5.2,3.8,17.9),PLS,ARA,.2);kut('tvn2',(15.6,16,.3),(5.2,3.8,18.3),SAC,ARA,.12);DR=[]
def dir_(a,b,r=.42):DR.append(cizgi('dirk',[a,b],r,SAC,ARA))
for y in(-4.1,11.7):dir_((-2.6,y,17.9),(-9.6,y,11.2));dir_((4.6,y,17.9),(5.,y,3.4));dir_((12.7,y,17.9),(16.4,y,11.))
kut('gsl',(5.4,16,3.2),(-9.6,3.8,9.6),PLS,ARA,.7);kut('gsl2',(4.4,15.6,.5),(-9.8,3.8,11.35),KLT,ARA,.2);kut('ekrn',(.3,4.4,2.4),(-6.8,4.3,10.9),SYH,ARA,.12);kut('ekr2',(.1,4.1,2.1),(-6.64,4.3,10.9),isik('e2',(.1,.45,.8),.8),ARA,.05)
kut('gst',(.4,4.2,1.7),(-7.15,0,10.7),SYH,ARA,.3);GSI=[isik('gs0',(1.,.4,.12),2.5),isik('gs1',(.3,.8,1.),2.)]
for i,q in enumerate((-1.02,1.02)):
    torna('gsf',[(0,.8),(.05,.8)],SYH,ARA,None,(-6.98,q,10.7),'X');cizgi('gsh',[(-6.9,q+.74*math.cos(a),10.7+.74*math.sin(a)) for a in np.linspace(-.6,PI+.6,40)],.025,GSI[i],ARA)
    for a in np.linspace(-.5,PI+.5,9):cizgi('gst_',[(-6.9,q+.56*math.cos(a),10.7+.56*math.sin(a)),(-6.9,q+.68*math.cos(a),10.7+.68*math.sin(a))],.022,GSI[i],ARA)
    a=2.6-i*1.3;cizgi('gsi',[(-6.88,q,10.7),(-6.88,q+.55*math.cos(a),10.7+.55*math.sin(a))],.035,GSI[1-i],ARA)
DV=nes('direksiyon',None,ARA,None,None,(-4.9,0,9.3),(0,.42,0));tk=np.linspace(0,2*PI,64,False);cizgi('smt',np.c_[0*tk,1.95*np.cos(tk),1.95*np.sin(tk)],.2,PLS,ARA,True).parent=DV;kut('gbk',(.5,1.5,1.2),(-.1,0,-.1),PLS,ARA,.25,DV)
for a in(0,PI,-PI/2):cizgi('klc',[(0,.5*math.cos(a),.5*math.sin(a)-.1),(0,1.85*math.cos(a),1.85*math.sin(a))],.2,CKM,ARA).parent=DV
sil('mil',.35,3,(-6.2,0,8.7),PLS,ARA,'X');kut('ayn',(.4,3.4,1.1),(-3.6,3.6,16.6),PLS,ARA,.25);kut('ayn2',(.06,3.1,.85),(-3.38,3.6,16.6),KROM,ARA,.1);kut('orta',(9,2.2,2.2),(-1.5,3.8,4.6),PLS,ARA,.4)
PD=nes('pedal',None,ARA,None,None,(-7.4,.5,7.4));TUM.append(PD);kut('pkol',(.35,.4,3.6),(0,0,-1.8),CKM,ARA,.1,PD);kut('plev',(.4,1.7,1.3),(.15,0,-3.7),LAS,ARA,.14,PD);[kut('pr',(.12,1.5,.12),(.38,0,-3.7+q),CLK,ARA,.03,PD) for q in(-.4,-.13,.13,.4)]
PG=nes('gaz',None,ARA,None,None,(-7.5,2.4,7.));kut('gkol',(.3,.35,3),(0,0,-1.5),CKM,ARA,.1,PG);kut('glev',(.35,.8,2.2),(.12,0,-3.),LAS,ARA,.12,PG)
SUR=manken(ARA,TEN,EKL,(SRI,SYH));ARK=manken(ARA,TEN,EKL,(SRI,SYH))
def oturus(e,fren): # e: öne eğilme (0 dik, 1 savrulmuş)
    H=Vector((-.2-.5*e,0,6.6));a=lerp(.2,-.62,e);N_=H+Vector((math.sin(a),0,math.cos(a)))*5.1;ba=lerp(.1,-1.0,e);B=N_+Vector((math.sin(ba),0,math.cos(ba)))*1.55;S=[N_+Vector((-.1,s*1.95,-.55)) for s in(-1,1)];E_=[Vector((-4.75,s*1.95,9.7)) for s in(-1,1)];D_=[ik(S[i],E_[i],2.9,2.75,(.2,(-1,1)[i]*.9,-1)) for i in(0,1)]
    K_=[H+Vector((-.3,s*.95,0)) for s in(-1,1)];fz=lerp(0,.75,fren);BL=[Vector((-6.2,-1.15,3.75)),Vector((-6.1-fz,.6,4.15))];Z_=[ik(K_[i],BL[i],4.3,4.1,(-.35,0,1)) for i in(0,1)]
    return dict(kalca=H,boyun=N_,bas=B,omuz=S,dirsek=D_,el=E_,kalc=K_,diz=Z_,bilek=BL,sag=(0,1,0),burun=(-1,0,.12),ayakyuk=(.25,0,1),basyuk=(math.sin(ba*.8),0,math.cos(ba*.8)))
KMR=serit_('kemer',ORG,ARA,60,.62);KMK=serit_('kemerk',ORG,ARA,30,.62)
def govde_nok(H,N_,u,yy,c=1.42):
    p=H.lerp(N_,u);ax=(N_-H).normalized();on=Vector((-ax.z,0,ax.x));w=math.sqrt(max(.05,1-(yy/2.35)**2));return p+on*(c*w)+Vector((0,yy,0))
def kemer_tak(J):
    H,N_=J['kalca'],J['boyun'];A=Vector((4.3,-3.5,14.2));Q=[A];Q.append(govde_nok(H,N_,1.02,-1.5,.35)+Vector((0,0,.55)));Q+=[govde_nok(H,N_,lerp(.93,.08,u),lerp(-1.3,1.55,u),1.54) for u in np.linspace(0,1,7)];Q.append(Vector((H.x+.5,2.35,5.5)));P,s=yol([tuple(q) for q in Q],600);u=np.linspace(0,s[-1],60);P=np.stack([np.interp(u,s,P[:,k]) for k in range(3)],1)
    t_=np.gradient(P,axis=0);on=np.array([-1.,0,.25]);yan=np.cross(t_,np.broadcast_to(on,t_.shape));yan[:4]=yan[4];KMR(P,yan)
    R_=[(H.x+.6,-2.35,5.4)]+[tuple(H+Vector((-1.5*math.cos(b)-.12,-1.9*math.sin(b),.35))) for b in np.linspace(1.25,-1.25,9)]+[(H.x+.5,2.35,5.5)];P,s=yol(R_,300);u=np.linspace(0,s[-1],30);P=np.stack([np.interp(u,s,P[:,k]) for k in range(3)],1);KMK(P,(.25,0,1))
kut('toka',(.9,.45,1.3),(.35,2.4,5.2),SYH,ARA,.12);kut('tokk',(.6,.47,.4),(.35,2.4,5.75),KRZ,ARA,.08);kut('ustk',(.5,.4,1.2),(4.4,-3.6,14.3),PLS,ARA,.15);sil('mkk',.5,.9,(4.8,-3.7,4.4),PLS,ARA,'Y')
# arka yolcu yerde, kemeri boşta
YER=dict(kalca=(5.3,8.,4.5),boyun=(5.,4.9,5.9),bas=(4.8,3.5,6.9),omuz=[(6.1,4.9,6.4),(3.9,5.2,6.1)],dirsek=[(6.6,3.6,4.9),(3.4,5.6,4.2)],el=[(5.9,2.2,4.1),(4.6,3.6,3.9)],kalc=[(6.1,8.2,4.7),(4.5,8.2,4.7)],diz=[(6.2,10.6,7.4),(4.6,10.3,8.)],bilek=[(6.1,9.6,3.9),(4.4,10.8,4.)],sag=(-1,0,.1),burun=(0,.3,.9),ayakyuk=(0,-.8,.5))
BKM=serit_('boskemer',ORG,ARA,40,.62);DIL=nes('dil',None,ARA);TUM.append(DIL);kut('dl1',(.18,1.15,.9),(0,0,-.3),PLS,ARA,.08,DIL);dl=delikli('dl2',[(-.32,-1.4),(.32,-1.4),(.36,-.6),(-.36,-.6)],[dort(.18,.13,0,-1.12)],.1,CLK,ARA,ust=DIL);dl.rotation_euler=(PI/2,0,PI/2)
TKB=Vector((9.9,.2,6.2));kut('tkb',(.62,1.1,1.5),(9.9,.2,5.55),SYH,ARA,.14);kut('tkk',(.64,.75,.42),(9.75,.2,6.12),KRZ,ARA,.08);
for y in(3.8,7.4):kut('tkb',(.62,1.1,1.5),(9.9,y,5.55),SYH,ARA,.14);kut('tkk',(.64,.75,.42),(9.75,y,6.12),KRZ,ARA,.08)
LIC=nokta(ARA,(4.5,3.8,17),2200,(1,.9,.75),1.4);LMV=nokta(ARA,(-8,-9,15),2600,(.25,.45,1),2.5);LPM=nokta(ARA,(12,-12,14),2300,(1,.2,.5),2.5);LPD=nokta(ARA,(-5.5,-5.5,7.5),500,(.9,.85,1.),.8);LKR=nokta(ARA,(-14,0,13),1500,(1,.06,.04),3)
ARK_=kut('ardu',(140,1,90),(0,60,20),duz('ardu',(.012,.018,.045),.9),ARA,.1);AKI=[]
for i in range(26):o=kut('aki',(random.uniform(4,9),.5,random.uniform(.8,2.4)),(0,58,0),random.choice((PEM,CYN,SPN)),ARA,.2);AKI.append((o,random.uniform(0,130),random.uniform(4,34)));TUM.append(o)
# --- makara kesiti ---
MX=500.;M=nes('mak',None,MAKR,None,None,(MX,0,0));DSN=12;Rd,Rk=3.6,2.95;TL=z('takılıyor')+.28
SP=nes('spool',None,MAKR,None,M);TUM.append(SP);torna('gbk',[(-1.2,1.),(2.4,1.)],CKM,MAKR,SP,eks='Y');torna('sarg',[(-.75,2.55),(1.75,2.55)],ORG,MAKR,SP,eks='Y',n=80);[torna('yanak',[(q-.12,3.05),(q+.12,3.05)],SRI,MAKR,SP,eks='Y',n=80) for q in(-.95,1.95)]
Pd=[]
for i in range(DSN):
    a=2*PI*i/DSN;Pd+=[(Rk*math.cos(a),Rk*math.sin(a)),(Rd*math.cos(a+.03),Rd*math.sin(a+.03)),(Rd*math.cos(a+.13),Rd*math.sin(a+.13))]
o=prizma('disl',Pd,.55,CLK,MAKR,SP,(0,-1.62,0),pah=.03);sil('mrk',.8,.3,(0,-1.95,0),KRZ,MAKR,'Y',6,SP);[sil('mrd',.28,.2,(1.9*math.cos(a),-1.95,1.9*math.sin(a)),SYH,MAKR,'Y',24,SP) for a in np.linspace(0,2*PI,6,False)]
kut('govt',(8.6,.4,13.4),(0,2.6,-2.6),CKM,MAKR,.12,M);[kut('govy',(.4,4.6,2.2),(s*4.3,.4,q),CKM,MAKR,.12,M) for s in(-1,1) for q in(3.4,-7.8)];kut('govu',(8.6,4.6,.4),(0,.4,4.7),CKM,MAKR,.1,M) if False else None
for x in(-3.5,3.5):sil('cvt',.4,.5,(x,2.3,3.2),KROM,MAKR,'Y',6,M)
MKM=serit_('mkem',ORG,MAKR,30,2.3);MKM([(MX-2.6,.5,u) for u in np.linspace(0,30,30)],(0,1,0))
CV=torna('canak',[(-2.6,2.6),(-1.9,2.6),(-.55,2.6)],PLS,MAKR,M,(0,-1.6,-6.6),n=64);EG=.9/1.3;Rb=.9;cb=Rb/math.cos(math.atan(EG)) # koni yarım açısı bilye yolundan
ic=torna('ic',[(-7.0-6.6*0-cb-.0+.0,.02),(1.,(8.+cb)/EG)],None,MAKR,None,(MX,-1.6,0),n=64) # koni oyuk: bilye merkezi (0,-7)'de duvara değer
oy(CV,ic,kut('kk',(8,6,8),(MX,-4.6-.0,-8),None,MAKR,.001));CV.data.materials.clear();CV.data.materials.append(DKS)
BL=torna('bilye',[(-Rb*math.cos(a),max(.01,Rb*math.sin(a))) for a in np.linspace(0,PI,30)],KROM,MAKR,M,n=60);TUM.append(BL);kut('blt',(.14,.4,.14),(0,0,Rb-.03),SRI,MAKR,.03,BL)
PV=Vector((3.2,-1.6,-6.1));LV=nes('kolm',None,MAKR,None,M,PV);TUM.append(LV);prizma('lev',[(.35,0),(-4.9,0),(-4.9,.32),(-4.05,.34),(-4.2,1.2),(-4.42,1.92),(-4.62,1.2),(-4.75,.5),(-4.9,.5)][:2]+[(-4.9,.34),(-4.72,.34),(-4.62,1.3),(-4.42,1.92),(-4.3,1.3),(-4.1,.34),(.35,.34)],.7,KRZ,MAKR,LV);sil('pvt',.36,1.1,(0,0,.17),KROM,MAKR,'Y',24,LV);kut('pvb',(.5,3.6,.8),(3.2,.7,-6.),CKM,MAKR,.1,M)
nes('mfon',ag('mfon',[(MX-80,9,-80),(MX+80,9,-80),(MX+80,9,80),(MX-80,9,80)],[(0,1,2,3)]),MAKR,duz('mfon',(.05,.02,.12),.8))
alan(MAKR,(MX-20,-26,22),(MX,0,-3),11000,9,9,(1,.9,.8));alan(MAKR,(MX+24,-16,-4),(MX,0,-3),7000,6,24,(1,.25,.6));alan(MAKR,(MX-26,-8,-10),(MX,0,-3),4500,6,20,(.2,.6,1))
def bilye(u): # 0 dipte, 1 önde yukarıda
    C_=Vector((-1.3*u,-1.6,-7.+.9*u));d=math.hypot(PV.x-C_.x,C_.z-PV.z);return C_,math.atan2(C_.z-PV.z,PV.x-C_.x)+math.asin(Rb/d)
AE=-PI/2-math.atan2(1.22,1)*0 # kilit açısı: diş yüzü tırnağın ucunda
tip=Vector((3.2-4.42,0,-6.1+1.92+.88));ta=math.atan2(tip.z,tip.x)
def makara(t,kilit=False):
    u=ss(z('kayıyor')-.1,z('kayıyor')+.55,t)*.45+.55*ss(TL-.4,TL,t) if not kilit else 1.;C_,f=bilye(u);BL.location=C_;BL.rotation_euler=(0,-1.3*u/Rb*1.2,0);LV.rotation_euler=(0,f,0)
    w=2.6 if t<z('bilye',1) else 1.1;q=0 if kilit or t>TL else (TL-t)*1.1+max(0,z('bilye',1)-t)*1.5;SP.rotation_euler=(0,-(ta-.05)+q,0) # y ekseninde dönüş: xz açısı -a
# --- tampon arası ---
TX=1000.;Tm=lambda x,y,q:(TX+x,y,q)
kut('tkap',(22,17,5),Tm(14.5,0,8.4),SAC,TAM,1.2);kut('tkap2',(20,14.6,1.6),Tm(15.5,0,11.1),SAC,TAM,.7);prizma('tcam',[(TX+23,11.),(TX+31,17.6),(TX+46,17.6),(TX+46,11.)],14.6,SYH,TAM,pah=.5);kut('ttav',(15,14.8,.6),Tm(39,0,17.8),SAC,TAM,.25);kut('tgov',(24,17,7),Tm(36.5,0,8),SAC,TAM,1.);kut('ttmp',(3,17.6,3.4),Tm(3.4,0,5.2),SAC,TAM,1.);kut('izg',(.5,8,1.5),Tm(3.0,0,8.2),SYH,TAM,.2);[kut('izb',(.5,7.8,.14),Tm(2.8,0,7.7+q*.34),KROM,TAM,.04) for q in range(4)];kut('hav',(.6,9,1.2),Tm(1.9,0,4.6),SYH,TAM,.2)
FAR=isik('far',(1.,.95,.85),14)
for s in(-1,1):kut('farc',(1.4,3.6,1.5),Tm(3.8,s*6.2,8.5),SYH,TAM,.5);kut('far',(.4,3.,1.),Tm(3.0,s*6.2,8.5),FAR,TAM,.35);torna('tk',[(-1.3,2.4),(-1.1,3.3),(1.1,3.3),(1.3,2.4)],LAS,TAM,None,Tm(11,s*7.8,3.3),'Y');torna('tj',[(-1.36,2.1),(1.36,2.1)],CLK,TAM,None,Tm(11,s*7.8,3.3),'Y')
kut('kmt',(1.6,26,2.2),Tm(-.8,0,5.4),CKM,TAM,.2);[kut('kms',(.1,2.4,1.2),Tm(.04,-11.4+q*2.52,5.4),KRZ if q%2 else BYZ,TAM,.02) for q in range(10)];kut('kmk',(24,26,30),Tm(-14.5,0,22.6),DKS,TAM,.4);[kut('kmf',(.5,4,1.6),Tm(-2.3,s*9.4,8.3) if False else Tm(-2.2,s*9.4,9.),FRN,TAM,.15) for s in(-1,1)]
nes('tyol',ag('tyol',[(TX-300,-200,0),(TX+300,-200,0),(TX+300,200,0),(TX-300,200,0)],[(0,1,2,3)]),TAM,ASF);OLC=isik('olc',(1.,.8,.1),6)
OL=nes('olcu',None,TAM,None,None,Tm(.95,-9.9,9.4));kut('o1',(1.75,.12,.12),(0,0,0),OLC,TAM,.02,OL);[kut('o2',(.12,.12,1.2),(s*.88,0,0),OLC,TAM,.02,OL) for s in(-1,1)];harf('1 KARIŞ',1.05,(.1,0,1.3),OLC,TAM,OL)
for i in range(12):kut('tb',(random.uniform(8,20),1,random.uniform(3,6)),Tm(random.uniform(-90,90),random.uniform(90,130),random.uniform(6,60)),random.choice((PEM,CYN,SPN)),TAM,.3)
alan(TAM,Tm(-6,-40,34),Tm(0,0,6),16000,16,12,(.6,.75,1));alan(TAM,Tm(34,-20,20),Tm(4,0,8),9000,8,20,(1,.35,.6));nokta(TAM,Tm(1.2,0,9),1300,(1,.1,.05),1)
# --- akış ---
KX_=ari((-1,-230,0),(0,-196,0),(z('senin'),-98,0),(z('var'),-80,0),(z('frene'),-76,0))
ds=lambda t,a,h,g:g*math.exp(-max(0,t-a)*5)*math.sin((t-a)*h)*(t>a)
def poz(t,sh):
    T=T0[0];ic_=sh in('pedal','firla','tut','arka','bos','tak');kapali(*((ARA,YOL) if sh=='pov' else (ARA,) if ic_ else (MAKR,) if sh.startswith('mak') else (TAM,)));ARK_.hide_render=sh=='pov'
    for o,x0,h in AKI:o.hide_render=sh in('pov','arka','bos','tak');o.location=(((x0+(t*90 if sh!='tut' else 20)))%130-65,58,h)
    MAN=sh in('firla','tut','pedal','pov');[setattr(o,'hide_render',not(MAN if sh!='pov' else False)) for o in SUR.hep];[setattr(o,'hide_render',sh!='arka') for o in ARK.hep]
    if sh=='pov':[setattr(o,'hide_render',not o.name.startswith(('mk_kol','mk_onkol','mk_el'))) for o in SUR.hep]
    KM.location=(float(KX_(min(t,z('frene')+.3))[0]),0,0) if sh=='pov' else (-300,0,0);LFR.data.energy=9000 if sh=='pov' else 0
    a0=z('vücudun');e=0. if sh in('pov','pedal') else .55*ss(a0,a0+1.3,t) if sh=='firla' else .55+ds(t,z('seni'),9,.12)*.4 if sh=='tut' else .1
    fr=0 if sh=='pov' else ss(z('frene')+.12,z('frene')+.42,t);J=oturus(e,fr);SUR(J);ARK(YER);KMR.o.hide_render=KMK.o.hide_render=sh in('pov','arka','bos','tak');kemer_tak(J);PD.rotation_euler=(0,.2*fr,0)
    ts=ss(z('takıyor')-.1,z('takıyor')+.35,t) if sh=='tak' else 0;sl=.22*math.sin(t*2.6);U_=Vector((13.,-2.7,15.4));D0=Vector((11.6+sl*.4,-2.5+sl,9.6));D1=TKB+Vector((0,0,1.3));d_=D0.lerp(D1,ts);d_=d_+Vector((-1.6*math.sin(PI*ts),0,1.2*math.sin(PI*ts)));k=ss(z('takıyor')+.33,z('takıyor')+.5,t) if sh=='tak' else 0;d_=d_-Vector((0,0,.72*k));DIL.location=d_;DIL.rotation_euler=(-sl*.12*(1-ts),0,0)
    m=Vector((12.4-1.2*ts,-2.7+.6*ts,11.5));P,s=yol([tuple(U_),tuple(U_.lerp(d_,.35)+Vector((.2,-.05,-.3))),tuple(U_.lerp(d_,.7)+Vector((.1,0,-.2))),tuple(d_+Vector((0,0,.1)))],240);u=np.linspace(0,s[-1],40);BKM(np.stack([np.interp(u,s,P[:,q]) for q in range(3)],1),(.12,1,0))
    LIC.data.energy=2600 if sh in('arka','bos','tak') else 500 if sh!='pov' else 60;LKR.data.energy=1500 if sh!='pov' else 2600;LMV.data.energy=2600 if sh!='pov' else 120;LPM.data.energy=2300 if sh!='pov' else 60
    if sh=='pov':q=.12*ss(z('senin'),z('var'),t);bak((-30,.4,11.6),lerp(31.2,30.2,ss(0,3.4,t)),-.6+.25*math.sin(t*9),lerp(2.6,2.,t/3.4),62,.0006,22)
    elif sh=='pedal':u=(t-z('frene'))/1.1;s=ds(t,z('frene')+.4,50,.08);bak((-6.7+s,.4,4.7+s),lerp(11.5,9.6,u),lerp(-72,-80,u),9,42,.01,.4)
    elif sh=='firla':u=(t-a0)/1.7;s=.06*math.sin(t*60);bak((-1.8+s,.3,9.4+s),lerp(26,22,u),lerp(-104,-118,u),lerp(6,10,u),46,.006)
    elif sh=='tut':u=(t-z('seni'))/1.5;bak((-1.6,.2,10.4),lerp(17,14.5,u),lerp(-126,-134,u),10,46,.008,1)
    elif sh=='mak1':makara(t);u=(t-z('kemerinin'))/3.8;bak((MX+lerp(0,-.3,ss(.2,1,u)),-1,lerp(-1.6,-5.4,ss(.25,1,u))),lerp(34,20,ss(0,1,u)),lerp(-68,-84,u),lerp(16,8,u),38,.008,1.5)
    elif sh=='mak2':makara(t);u=(t-z('bilye',1))/5;e_=ds(t,TL,55,.1);bak((MX-.7+e_,-1.5,lerp(-5.4,-3.9,ss(.1,.6,u))+e_),lerp(16,21,ss(.45,1,u)),lerp(-98,-86,u),lerp(4,7,u),38,.009,.6)
    elif sh=='mak3':makara(t,True);u=((t-z('pil'))/2.1) if t<z('seni') else (t-z('bilye',3))/1.9+.3;bak((MX-.3,-1,-2.6),lerp(27,23,u),lerp(-66,-104,u),lerp(14,5,u),38,.007,1.5)
    elif sh=='karis':u=(t-z('kamyona'))/2;bak((TX+3.6-1.6*u,-4,7.2),lerp(40,28,ss(0,1,u)),lerp(-56,-68,u),lerp(24,15,u),42,.004,3)
    elif sh=='arka':u=(t-z('arkana'))/2.6;w=ss(0,.42,u);k=Vector((lerp(.2,2.3,w),3.8,lerp(12.6,14.3,w)));h=Vector((10.,3.8,9.)).lerp(Vector((5.3,5.1,5.4)),w);r=k-h;bak(h,r.length*lerp(1.02,.96,u),math.degrees(math.atan2(r.y,r.x)),math.degrees(math.asin(r.z/r.length)),66,.003)
    elif sh=='bos':u=(t-z('kemeri'))/1.6;bak((11.7,-2.4,10.4),lerp(9.5,7.,u),lerp(-150,-164,u),8,42,.014)
    elif sh=='tak':u=(t-z('sen'))/2.4;bak((lerp(11.3,10.4,u),lerp(-1.4,-.4,u),lerp(9.4,7.6,u)),lerp(6.6,5.6,u),lerp(-172,-164,u),lerp(8,18,u),62,.009)
for g_,K in dict(spool=[SP],kol=[LV],bilye=[BL],canak=[CV]).items():grupla(g_,*K)
if __name__=='__main__':print('kare',SR_,'tirnak-dis',round(math.degrees(ta),1));basla(poz,KES,sure=SR_)
