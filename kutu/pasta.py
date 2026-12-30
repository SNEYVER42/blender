# ÜÇ KESİK: bir pasta, sekiz dilim. Pasta kümesinde 1 birim = 1 cm, sofra kümesinde 10 cm. Parlak oyuncak mutfak
from parca import *
random.seed(6);z=soz('pasta');SR_=int(z.son*30)
SOF,PAS_=[set_(a) for a in('sofra','pasta')]
sc.view_settings.exposure=.05;BG=W.node_tree.nodes['Background'];BG.inputs[0].default_value=(1.,.78,.74,1);BG.inputs[1].default_value=.5
par=lambda ad,r,rg=.28:duz(ad,r,rg,doku=(20,.03,.01),Coat_Weight=.7,Coat_Roughness=.08)
PMB=par('pmb',(.85,.22,.32));TRK=par('trk',(.05,.5,.52));SRI=par('sri',(.95,.6,.06));MOR=par('mor',(.3,.12,.5));YSL=par('ysl',(.2,.55,.16));MVI=par('mvi',(.06,.25,.72));TUR=par('tur',(.92,.3,.05));KRZ=par('krz',(.75,.03,.04));BYZ=par('byz',(.9,.88,.84));KYU=par('kyu',(.05,.05,.075));FN1=duz('fn1',(.93,.5,.45),.8);FN2=par('fn2',(.35,.72,.7),.4);CLK=celik('clk',(.8,.81,.84),.1)
def kek(ad,a,b): # gözenekli kek
    n=N(ad);P=n('TexCoord').outputs['Object'];v=n('TexVoronoi',{'Vector':P,'Scale':1.5}).outputs[0];v2=n('TexVoronoi',{'Vector':P,'Scale':3.7}).outputs[0];g=n.gur(1.2,6,P);h=n.mt('ADD',n.ara(v,0,.32,0,1),n.mt('MULTIPLY',n.ara(v2,0,.3,0,1),.5));return n.bag(Base_Color=n.mix(n.ara(h,.2,1.2,0,1),b,n.mix(g,a,tuple(min(1,c*1.2) for c in a))),Roughness=.95,Subsurface_Weight=.15,Subsurface_Radius=(.4,.2,.1),Normal=n.kab(h,.8,.12))
KEK=kek('kek',(.8,.5,.2),(.42,.2,.06));KEK2=kek('kek2',(.34,.15,.06),(.12,.045,.02));KRM=duz('krm',(.95,.42,.5),.3,doku=(1.2,.12,.1),Coat_Weight=.5,Subsurface_Weight=.25,Subsurface_Radius=(.6,.3,.25));KRB=duz('krb',(.95,.9,.82),.35,doku=(2,.1,.06),Coat_Weight=.35,Subsurface_Weight=.3,Subsurface_Radius=(.5,.4,.3));RCL=duz('rcl',(.55,.02,.04),.15,doku=(3,.2,.05),Coat_Weight=1.)
# ===== pasta parçaları =====
R_,ZM,ZU=12.,4.4,8.8
def kirp(P,a,b,c): # a x + b y <= c yarım düzlemi
    o=[];n=len(P)
    for i in range(n):
        p,q=P[i],P[(i+1)%n];d,e=a*p[0]+b*p[1]-c,a*q[0]+b*q[1]-c
        if d<=0:o.append(p)
        if d*e<0:k=d/(d-e);o.append((p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k))
    return o
DAI=lambda r:[(r*math.cos(2*PI*(i+.37)/120),r*math.sin(2*PI*(i+.37)/120)) for i in range(120)]
def blok(P,a,b,mt,ust,pah=.12):
    n=len(P);o=nes('blok',ag('blok',[(x,y,a) for x,y in P]+[(x,y,b) for x,y in P],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]),PAS_,mt,ust);m=o.modifiers.new('p','BEVEL');m.width=pah;m.segments=3;m.limit_method='ANGLE';m.angle_limit=.5;m.harden_normals=True;yumusat(o,.5);return o
def icte(P,x,y):
    s=False;n=len(P)
    for i in range(n):
        (a,b),(c,d)=P[i],P[(i+1)%n]
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:s=not s
    return s
SUS=[(9.3*math.cos(PI/8+i*PI/4+.2*(i%2)-.1),9.3*math.sin(PI/8+i*PI/4+.2*(i%2)-.1)) for i in range(8)]
def parca_(ad,kes,alt=True,ust=True): # kes: yarım düzlemler
    k=nes(ad,None,PAS_);f=lambda r:_k(DAI(r),kes);P=f(R_);PK=f(R_+.35)
    if alt:blok(P,0,1.9,KEK2,k);blok(f(R_-.05),1.92,2.4,RCL,k,.08);blok(P,2.42,ZM-.02,KEK,k)
    if ust:
        blok(P,ZM+.02,6.2,KEK2,k);blok(f(R_-.05),6.22,6.7,KRB,k,.1);blok(P,6.72,ZU,KEK,k);blok(PK,ZU+.02,ZU+1.1,KRM,k,.3)
        for i in range(30): # akan krema
            a=2*PI*i/30+.05;x,y=(R_+.1)*math.cos(a),(R_+.1)*math.sin(a)
            if icte(f(R_+.3),x*.99,y*.99) and all(abs(q[0]*x+q[1]*y-q[2])>.95 for q in kes):L=1.1+1.5*abs(math.sin(i*2.3));torna('ak',[(-L-.5,.05),(-L-.42,.42),(-L,.72),(-L+.5,.66),(0,.82),(.5,.75)],KRM,PAS_,k,(x,y,ZU+.2),n=20)
        for x,y in SUS:
            if icte(P,x,y) and all(abs(q[0]*x+q[1]*y-q[2])>1.5 for q in kes):
                for j in range(4):o=torna('ros',[(0,1.75-.4*j),(.35,1.8-.42*j),(.6,1.35-.36*j)],KRB,PAS_,k,(x,y,ZU+1.05+j*.45),n=10);o.rotation_euler=(0,0,j*.35)
                torna('vis',[(-math.cos(w)*.95,max(.02,.95*math.sin(w))) for w in np.linspace(0,PI,18)],KRZ,PAS_,k,(x,y,ZU+3.4),n=32);cizgi('sap',[(x,y,ZU+4.2),(x+.25,y,ZU+5.2),(x+.8,y+.1,ZU+6)],.09,YSL,PAS_).parent=k
    TUM.append(k);return k
def _k(P,K):
    for a,b,c in K:P=kirp(P,a,b,c)
    return [p for i,p in enumerate(P) if math.dist(p,P[i-1])>.12]
CEY=[(1,1),(-1,1),(-1,-1),(1,-1)];Q4=[[(-sx,0,0),(0,-sy,0)] for sx,sy in CEY]
UST=[parca_('ust%d'%i,q,False,True) for i,q in enumerate(Q4)];ALT=[parca_('alt%d'%i,q,True,False) for i,q in enumerate(Q4)]
TUMP=parca_('tum',[]);YAR=[parca_('yar%d'%i,[(0,-q,0)]) for i,q in enumerate((1,-1))]
l=(.7071,.7071,3.6);YEDI=[];NO7=[]
for sx,sy in CEY:
    for w in(1,-1):
        K_=[(-sx,0,0),(0,-sy,0),(w*l[0],w*l[1],w*l[2])];P=_k(DAI(R_),K_)
        if len(P)>2:c=np.mean(P,0);YEDI.append((parca_('y%d'%len(YEDI),K_),c))
print('yedi parca',len(YEDI));assert len(YEDI)==7
SYI=isik('syi',(1.,.95,.6),2.2)
for i,(k,c) in enumerate(YEDI):o=harf(str(i+1),3.6 if i!=99 else 2,(c[0],c[1],ZU+1.2),KYU,PAS_,k,(0,0,0),.12);NO7.append(o)
for k,c in YEDI: # süs numarayı kapatmasın
    for o in k.children:
        if o.name.startswith(('ros','vis','sap')):bpy.data.objects.remove(o)
# tabak, masa, bıçak
STD=nes('stand',None,PAS_);torna('st',[(-5.6,7),(-5.2,7.2),(-4.6,3),(-2,1.8),(-1.,3),(-.7,14.5),(-.35,16.4),(-.1,16.5),(-.08,15.8),(-.35,14.8),(-.36,.1)],BYZ,PAS_,STD,n=96)
nes('mas',ag('mas',[(-400,-400,-5.6),(400,-400,-5.6),(400,400,-5.6),(-400,400,-5.6)],[(0,1,2,3)]),PAS_,FN2);nes('fon2',ag('fon2',[(-400,120,-60),(400,120,-60),(400,120,300),(-400,120,300)],[(0,1,2,3)]),PAS_,FN1)
BOK=[isik('bok%d'%i,c,2.5) for i,c in enumerate(((1.,.8,.4),(1.,.45,.5),(.5,.9,1.)))]
for i in range(26):torna('bk',[(-1,.1),(0,random.uniform(2,4.5)),(1,.1)],BOK[i%3],PAS_,None,(random.uniform(-110,110),random.uniform(95,116),random.uniform(-2,110)),'Y',24)
BIC=nes('bicak',None,PAS_);TUM.append(BIC);BIC.rotation_mode='QUATERNION';prizma('bcg',[(-15,.0),(12,0),(14.5,.7),(15.6,2.2),(15.,3.4),(-15,4.2)],.22,CLK,PAS_,BIC,pah=.09);kut('bcs',(11,1.5,2.7),(-20.6,0,2.8),KRZ,PAS_,.6,BIC);[sil('bcp',.35,1.6,(-20.6+q,0,2.8),CLK,PAS_,'Y',20,BIC) for q in(-3.4,0,3.4)];kut('bcy',(1.2,1.8,3.3),(-15.2,0,2.6),CLK,PAS_,.2,BIC)
TBK=nes('tabak',None,PAS_);TUM.append(TBK);torna('tb',[(-.5,5),(-.4,5.4),(.0,9),(.55,11),(.75,11),(.3,9),(.02,6.2),(.0,.1)],BYZ,PAS_,TBK,n=80);torna('tbh',[(.42,9.9),(.62,10.6)],TRK,PAS_,TBK,n=80)
CIZ=[kut('cizk',a,p,isik('cz%d'%i,(1.,.9,.3),2.5),PAS_,.03) for i,(a,p) in enumerate((((26,.16,.1),(0,0,ZU+1.25)),((.16,26,.1),(0,0,ZU+1.26))))];C3=kut('cizk3',(24,.16,.1),(l[0]*l[2],l[1]*l[2],ZU+1.27),isik('cz3',(1.,.12,.08),4),PAS_,.03,None,(0,0,-PI/4))
alan(PAS_,(-40,-50,60),(0,0,5),42000,24,24,(1,.92,.82));alan(PAS_,(56,-30,24),(0,0,6),14000,14,50,(.75,.88,1));alan(PAS_,(10,60,50),(0,0,8),30000,50,16,(1,.8,.75))
# ===== sofra =====
torna('ms',[(6.9,10),(7.05,10.4),(7.35,10.4),(7.45,10.1)],BYZ,SOF,n=120);torna('mo',[(3.9,10.55),(4.1,10.62),(7.3,10.5),(7.5,10.2),(7.52,.1)],PMB,SOF,n=120);torna('mb',[(0,4),(.4,4),(.9,1.2),(6.9,1.)],BYZ,SOF,n=48)
nes('zz',ag('zz',[(-150,-150,0),(150,-150,0),(150,150,0),(-150,150,0)],[(0,1,2,3)]),SOF,FN2);nes('df',ag('df',[(-150,36,-2),(150,36,-2),(150,36,90),(-150,36,90)],[(0,1,2,3)]),SOF,FN1)
RENK=[PMB,TRK,SRI,YSL,MVI,TUR,KRZ,BYZ,MOR]
for i in range(15): # bayrak süsü
    x=-24+i*3.4;y=33;zz=30-3.*math.cos((x)/9.);prizma('byr',[(-1.3,0),(1.3,0),(0,-2.9)],.12,RENK[i%8],SOF,None,(x,y,zz),pah=.03)
cizgi('ipb',[(-26+i*1.3,33,30.1-3.*math.cos((-26+i*1.3)/9.)) for i in range(41)],.1,BYZ,SOF)
for i,(x,y,zz) in enumerate(((-17,26,24),(-13,29,30),(16,27,26),(12.4,30,31),(20,29,20),(-21,30,18))):torna('bln',[(-3.4*math.cos(w)+(.5*math.cos(w) if w<1 else 0),max(.05,2.7*math.sin(w))) for w in np.linspace(.05,PI-.05,26)],RENK[(i*3)%7],SOF,None,(x,y,zz),n=40);cizgi('bip',[(x,y,zz-3),(x+.4,y,zz-9),(x-.3,y,zz-16)],.06,BYZ,SOF)
MP=nes('mpasta',None,SOF,None,None,(0,0,7.9));torna('mst',[(-.38,.9),(-.3,.4),(-.1,1.6),(0,1.75)],BYZ,SOF,MP);torna('m1',[(0,1.25),(.88,1.25)],KEK,SOF,MP);torna('m2',[(.88,1.32),(1.,1.32),(1.08,1.2)],KRM,SOF,MP);[torna('m3',[(-math.cos(w)*.17,max(.01,.17*math.sin(w))) for w in np.linspace(0,PI,10)],KRZ,SOF,MP,(.95*math.cos(a),.95*math.sin(a),1.22),n=18) for a in np.linspace(0,2*PI,8,False)]
MIS=[];ACI=[math.radians(112.5-45*i) for i in range(8)] # 0: kaynana
for i in range(8):
    MIS.append(manken(SOF,(MOR,TRK,SRI,YSL,PMB,TUR,MVI,KRZ)[i],KYU,(BYZ,KRZ)));a=ACI[i];x,y=11.6*math.cos(a),11.6*math.sin(a);torna('tbr',[(0,1.6),(.3,1.6),(.5,.35),(4.3,.35),(4.4,1.75),(4.9,1.8),(5.,1.5)],RENK[(i+3)%8],SOF,None,(x,y,0),n=40);torna('tbk',[(0,.75),(.04,1.25),(.12,1.3),(.06,.9),(.05,.02)],BYZ,SOF,None,(7.7*math.cos(a),7.7*math.sin(a),7.54),n=48)
KB=next(o for o in MIS[0].hep if o.name.startswith('mk_bas')) # kaynana: topuz, gözlük, inci
def tak(o):o.parent=KB;o.matrix_parent_inverse=Matrix();return o
SAC=duz('sac_',(.55,.55,.6),.45,doku=(5,.3,.05));kr_=lambda r:[(-math.cos(w)*r,max(.01,r*math.sin(w))) for w in np.linspace(0,PI,20)]
o=torna('tpz',kr_(.62),SAC,SOF,None,n=30);tak(o);o.location=(0,-.45,1.05);o=torna('sch',[(-math.cos(w)*1.07,max(.01,1.07*math.sin(w))) for w in np.linspace(1.75,PI,16)],SAC,SOF,None,n=40);tak(o);o.location=(0,-.14,.06);o.rotation_euler=(.45,0,0)
for s in(-1,1):o=cizgi('gzl',[(s*.42+.32*math.cos(a),1.03,.16+.32*math.sin(a)/1.1) for a in np.linspace(0,2*PI,28,False)],.055,SRI,SOF,True);tak(o);o=torna('goz',kr_(.12),KYU,SOF,None,n=20);tak(o);o.location=(s*.4,.93,.14)
o=cizgi('gzk',[(-.1,1.07,.2),(.1,1.07,.2)],.05,SRI,SOF);tak(o);KAS=[]
for s in(-1,1):o=kut('kas',(.5,.12,.11),(s*.42,.93,.62),SAC,SOF,.04);tak(o);KAS.append((o,s))
INC=[torna('inc',kr_(.17),BYZ,SOF,n=16) for _ in range(13)];TUM+=INC
def misafir(i,t,al=0.,one=0.,yan=0.):
    a=ACI[i];c_,s_=math.cos(a),math.sin(a);D=lambda p:Vector(((11.6-p[1])*c_-p[0]*s_,(11.6-p[1])*s_+p[0]*c_,p[2])) # yerel: x sağ, y masaya doğru
    f=i*1.7;sal=.09*math.sin(t*2.2+f);H=(0,0,6.);N_=(sal*.5,.35+one,11.1-.25*one);B=(sal+yan,.6+one*1.5,12.55-.3*one);k=al*(.5+.5*math.sin(t*17+f));om=[(s*1.95+sal*.4,.25+one,10.6) for s in(1,-1)]
    if al:el=[(s*(.32+.75*k),2.7,10.4+.2*math.sin(t*3+f)) for s in(1,-1)]
    elif i==0:el=[(-1.15,2.05+one*.4,9.0),(1.2,1.95+one*.4,8.75)] # kollar kavuşuk
    else:el=[(1.7,3.1,8.05),(-1.7,3.1,8.05)]
    pr=[ik(om[q],el[q],2.9,2.75,((1,-1)[q]*.9,-.2,-.7)) for q in(0,1)];kl=[(s*.95,.2,5.8) for s in(1,-1)];bl=[(s*1.1,3.4,1.2) for s in(1,-1)];dz_=[ik(kl[q],bl[q],4.3,4.1,(0,1,.7)) for q in(0,1)];L=lambda M_:[D(p) for p in M_];up=D((yan*.6,.12+one*.5,1.))-D((0,0,0))
    return dict(kalca=D(H),boyun=D(N_),bas=D(B),omuz=L(om),dirsek=L(pr),el=L(el),kalc=L(kl),diz=L(dz_),bilek=L(bl),sag=D((1,0,0))-D((0,0,0)),burun=D((0,1,0))-D((0,0,0)),basyuk=up),D
SPR=nes('sontabak',None,SOF);TUM.append(SPR);torna('s1',[(0,.75),(.04,1.25),(.12,1.3),(.06,.9),(.05,.02)],BYZ,SOF,SPR,n=48)
pk=[(0,0)]+[(1.35*math.cos(q),1.35*math.sin(q)) for q in np.linspace(0,PI/2,16)];pk=[(x-.55,y-.55) for x,y in pk]
def dlm(a,b,mt):n=len(pk);o=nes('dlm',ag('dlm',[(x,y,a) for x,y in pk]+[(x,y,b) for x,y in pk],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]),SOF,mt,SPR);return o
dlm(.07,.27,KEK2);dlm(.272,.315,RCL);dlm(.317,.52,KEK)
KNF=[]
for i in range(170):o=kut('knf',(.42,.03,.26),(0,0,0),RENK[i%8],SOF,.005);KNF.append((o,random.uniform(-15,15),random.uniform(-13,15),random.random(),random.uniform(3,9)));TUM.append(o)
alan(SOF,(-30,-40,48),(0,0,8),30000,18,18,(1,.92,.8));alan(SOF,(40,-26,20),(0,0,8),10000,12,36,(.75,.88,1));nokta(SOF,(0,10,34),7000,(1,.8,.7),3);LKN=nokta(SOF,(0,3,14),700,(1,.9,.8),1.2)
# ===== akış =====
KES=kesit([(0,'mis'),(z('tek')-.05,'hero'),(z('üç')-.05,'bic'),(z('dördüncüde')-.05,'dag'),(z('kaynanan')-.05,'kay1'),(z('bir')-.05,'k1'),(z('iki',1)-.05,'k2'),(z('üçüncüyü')-.05,'k3'),(z('biri')-.05,'ac'),(z('bıçağı')-.05,'yan'),(z('pastayı')-.05,'orta'),(z('dört',1)-.05,'ayir'),(z('herkes')-.05,'alkis'),(z('sonra')-.05,'fark'),(z('son')-.05,'tabak'),(z('sen')-.05,'kay2')])
qx=Quaternion((1,0,0),0)
def bic(p,q):
    BIC.location=p
    if BIC.rotation_quaternion.dot(q)<0:q.negate()
    BIC.rotation_quaternion=q
QA=Quaternion((0,0,1),0.);QB=Quaternion((0,0,1),PI/2)
def ceyrek(gx,gy,yuk=0.,ax=0.,ay=0.,ga=0.,gu=0.): # g: üst katın ayrılması, a: alt katın
    for i,(sx,sy) in enumerate(CEY):UST[i].location=(sx*(gx+gu),sy*(gy+gu),yuk);UST[i].rotation_euler=(0,0,0);ALT[i].location=(sx*(ax+gx+ga),sy*(ay+gy+ga),0);ALT[i].rotation_euler=(0,0,0)
def poz(t,sh):
    T=T0[0];guncelle(T);sof=sh in('mis','kay1','ac','alkis','tabak','kay2');kapali(SOF if sof else PAS_)
    if sof:
        for i in range(8):
            kk=i==0;yan=0;one=0
            if kk:one=.5*ss(z('kaynanan'),z('kaynanan')+.8,t) if sh=='kay1' else .25+.45*ss(z('son'),z('son')+1.5,t) if sh in('tabak','kay2') else 0;yan=.38*ss(z('sen')+.1,z('sen')+.7,t) if sh=='kay2' else 0
            if sh=='ac' and i==4:one=.9
            J,D=misafir(i,t,1. if sh=='alkis' and not kk else 0,one,yan);MIS[i](J)
            if kk:
                for j,o in enumerate(INC):q=lerp(-1.25,1.25,j/12);o.location=D((1.02*math.sin(q),.42+one+.95*math.cos(q),10.85-.42*math.cos(q)-.1*one))
        for o,s in KAS:o.rotation_euler=(0,-s*(.3 if s<0 or sh!='kay2' else -.25),0);o.location=(s*.42,.93,.62-(.1 if sh=='kay2' else 0)+(.16*ss(z('sen')+.2,z('sen')+.6,t) if sh=='kay2' and s>0 else 0))
        goster(MP,sh not in('ac','tabak','kay2'));a=ACI[0];d=ss(z('tabak')-.1,z('kaldı')+.1,t) if sh in('tabak','kay2') else 0;goster(SPR,sh in('tabak','kay2'));r=lerp(-1.,7.7,d);SPR.location=(r*math.cos(a),r*math.sin(a),7.56);SPR.rotation_euler=(0,0,a+2.36+PI*(1-d))
        for o,x,y,f,v in KNF:o.hide_render=sh!='alkis';q=f*26-9*max(0,t-z('herkes'))+8;o.location=(x+math.sin(t*3+f*9),y,q+2);o.rotation_euler=(t*v,t*v*.7+f*6,f*6)
        if sh=='mis':u=t/1.2;bak((0,1,8.4),lerp(46,40,u),lerp(-104,-92,u),lerp(30,26,u),46,.004,2)
        elif sh=='alkis':u=(t-z('herkes'))/1.6;bak((0,2,9),lerp(37,42,u),lerp(-74,-88,u),lerp(20,26,u),46,.004,2)
        elif sh=='ac':u=(t-z('biri'))/1.3;b=ACI[4];h=Vector((9.6*math.cos(b),9.6*math.sin(b),9.3));bak(h,lerp(17,13,u),math.degrees(b)+180+lerp(22,8,u),lerp(16,22,u),44,.006,1)
        else:
            b=math.degrees(a)+180
            if sh=='kay1':u=(t-z('kaynanan'))/1.6;bak((10.7*math.cos(a),10.7*math.sin(a),11.4),lerp(17,9.5,ss(0,1,u)),b+lerp(26,6,u),lerp(6,1,u),42,.008,.6)
            elif sh=='tabak':u=(t-z('son'))/2.9;w=ss(.45,.95,u);bak((lerp(7.4,9.4,w)*math.cos(a),lerp(7.4,9.4,w)*math.sin(a),lerp(7.8,10.,w)),lerp(9,15,w),b+lerp(-34,-12,u),lerp(32,12,w),44,.009,.5)
            else:u=(t-z('sen'))/2.;w=.42*ss(z('sen')+.1,z('sen')+.7,t);bak((10.6*math.cos(a)-w*math.sin(a),10.6*math.sin(a)+w*math.cos(a),lerp(11.6,12.1,u)),lerp(11,7.2,ss(0,1,u)),b+lerp(-10,2,u),lerp(4,0,u),42,.01,.6)
        return
    y7=sh=='k3' and T>=z('en')-.12;tm=sh in('hero','bic') or (sh=='dag' and T<z('dağılıyor')-.35) or (sh=='k1' and T<z('kesik',1)+.2);yr=(sh=='k1' and not tm) or (sh=='k2' and T<z('kesik',2)+.2);[goster(k,y7) for k,_ in YEDI];[goster(k,not(y7 or tm or yr)) for k in UST+ALT];goster(TUMP,tm);[goster(k,yr) for k in YAR]
    if sh=='k3' and not y7:[setattr(o,'hide_render',True) for k in UST for o in k.children if o.name.startswith(('ros','vis','sap'))]
    TUMP.location=(.05*math.sin(t*40)*ss(z('dördüncüde')+.3,z('dağılıyor')-.35,t) if sh=='dag' else 0,0,0);goster(TBK,False);goster(BIC,sh in('bic','k1','k2','k3','yan','orta'));[setattr(o,'hide_render',True) for o in CIZ+[C3]];goster(STD,True)
    if sh=='hero':ceyrek(0,0);u=(t-z('tek'))/1.;bak((0,0,5),lerp(62,50,u),lerp(-120,-98,u),lerp(24,16,u),40,.006,8)
    elif sh=='bic':ceyrek(0,0);u=(t-z('üç'))/1.8;bic((lerp(18,1,ss(0,.6,u)),0,lerp(30,15.5,ss(0,.7,u))),Quaternion((0,1,0),lerp(.9,0,ss(0,.7,u)))@Quaternion((1,0,0),.5*math.sin(u*7)*(1-u)));bak((0,0,10),lerp(66,58,u),lerp(-66,-84,u),lerp(8,14,u),44,.005,6)
    elif sh=='dag':
        a=z('dağılıyor')-.35;d=max(0,t-a);u=(t-z('dördüncüde'))/2.;tt=.05*math.sin(t*40)*(t<a)*ss(z('dördüncüde')+.3,a,t);ceyrek(tt,0)
        if d>0:
            for i,(sx,sy) in enumerate(CEY):
                r=1-math.exp(-d*2.6);yk=9.*d-34*d*d;k=min(d,1.1);ka=min(1,d*1.7);UST[i].location=(sx*r*(6.5+i*.8),sy*r*(6+(i%2))-r*1.5,max(yk*.7,lerp(0,-2.4+.8*(i%2),ka)));UST[i].rotation_euler=(-sy*(.5+.16*i)*ka,sx*(.62-.08*i)*ka,.35*sx*r);ALT[i].location=(sx*r*6.,sy*r*6,-min(1.6*d*d*6,.0));ALT[i].rotation_euler=(-sy*.16*min(1,d*2.4),sx*.16*min(1,d*2.4),.2*r*sx);ALT[i].location.z=.9*min(1,d*2.4)
        bak((0,-2,3),lerp(62,76,u),lerp(-100,-88,u),lerp(20,30,u),44,.004,4)
    elif sh=='k1':
        a=z('kesik',1);c_=ss(a-.25,a+.3,t);g=ss(z('iki')-.05,z('iki')+.4,t);YAR[0].location=(0,1.5*g,0);YAR[1].location=(0,-1.5*g,0);bic((2.5*math.sin(t*16)*(0<c_<1),0,lerp(16,.2,c_)+22*ss(z('iki')-.1,z('iki')+.35,t)),QA);u=(t-z('bir'))/1.8;bak((0,0,5),lerp(62,56,u),lerp(-62,-74,u),lerp(30,46,u),42,.004,4)
    elif sh=='k2':
        a=z('kesik',2);c_=ss(a-.25,a+.3,t);g=ss(z('dört')-.05,z('dört')+.4,t);ceyrek(1.5*g,1.5);YAR[0].location=(0,1.5,0);YAR[1].location=(0,-1.5,0);bic((0,2.5*math.sin(t*16)*(0<c_<1),lerp(16,.2,c_)+22*ss(z('dört')-.1,z('dört')+.35,t)),QB);u=(t-z('iki',1))/1.8;bak((0,0,5),lerp(58,54,u),lerp(-120,-104,u),lerp(40,56,u),42,.004,4)
    elif sh=='k3':
        a=z('atarsan');c_=ss(a-.3,a+.25,t);g=ss(z('en')-.05,z('en')+.5,t)
        for k,c in YEDI:k.location=(c[0]*.2*g+np.sign(c[0])*.0,c[1]*.2*g,0)
        for i,o in enumerate(NO7):o.hide_render=T<z('en')+.1+i*.11
        e_=ss(z('en')-.15,z('en')+.3,t);bic((l[0]*l[2]+1.8*math.sin(t*16)*(0<c_<1)*.7+34*e_,l[1]*l[2]-1.8*math.sin(t*16)*(0<c_<1)*.7+34*e_,lerp(17,.2,c_)+12*math.sin(PI/2*min(1,e_*2))),Quaternion((0,0,1),-PI/4));w=ss(.0,.55,(t-z('üçüncüyü'))/2.9);u=(t-z('üçüncüyü'))/2.9;bak((0,0,6),lerp(60,56,u),lerp(-96,-90,w),lerp(48,80,w),42,.003,3)
    elif sh=='yan':ceyrek(0,0);u=(t-z('bıçağı'))/1.7;w=ss(z('yan')-.1,z('yatırıyorsun')+.35,t);bic(Vector((lerp(0,19,w),lerp(0,2,w),lerp(17,ZM+.0,w))),QA.slerp(Quaternion((0,0,1),PI/2)@Quaternion((1,0,0),PI/2),w));bak((lerp(2,8,w),0,lerp(10,5,w)),lerp(62,54,u),lerp(-90,-66,u),lerp(16,10,u),44,.005,5)
    elif sh=='orta':
        a=z('ortadan');c_=ss(a-.1,z('kesiyorsun')+.45,t);ceyrek(0,0,.26*ss(.12,.3,c_));bic(Vector((lerp(19,-22,c_),2+2*math.sin(t*15)*(0<c_<1),ZM+.12)),Quaternion((0,0,1),PI/2)@Quaternion((1,0,0),PI/2));u=(t-z('pastayı'))/1.8;bak((0,0,5),lerp(50,42,u),lerp(-72,-98,u),lerp(9,5,u),42,.006,8)
    elif sh=='ayir':
        a=z('dört',1);y=ss(a-.05,a+.7,t);g=ss(z('altta')-.1,z('altta')+.4,t);h=ss(z('dört',2)-.1,z('üstte')+.2,t);p=1+.0*t;ceyrek(0,0,lerp(.26,11.5,y),0,0,1.7*g,1.9*h);u=(t-a)/2.9;s=.25*math.exp(-max(0,t-z('sekiz'))*5)*math.sin((t-z('sekiz'))*40)*(t>z('sekiz'));bak((s,0,9.5+s),lerp(62,76,ss(0,.8,u)),lerp(-116,-76,u),lerp(10,18,u),44,.003,4)
    elif sh=='fark':
        u=(t-z('sonra'))/3.6;w=ss(z('fark'),z('alttaki')+.3,t);ceyrek(0,0,11.5,0,0,1.7,1.9)
        bak((3.4,-3,lerp(20.5,3.4,w)),lerp(44,33,ss(0,1,u)),lerp(-58,-76,u),lerp(20,24,w),42,.007,6)
if __name__=='__main__':print('kare',SR_);basla(poz,KES,sure=SR_)
