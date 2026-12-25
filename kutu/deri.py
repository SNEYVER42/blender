# deri kaplama ahşap kutu: ahşap gövde birleşir → deri sarılır → astar → metal kilit → tesbih → kapak
from ortak import *
from desen import DERI
L,W,HL=DERI;H=3.;T=.35
MSK=[] # altın varağın görünürlüğü: baskıdan önce 0
def deri(ad,maske=None):
    n=N(ad);v=n('TexCoord').outputs['Object'];ince=n('TexVoronoi',{'Vector':v,'Scale':9.},feature='DISTANCE_TO_EDGE').outputs[0];iri=n.gur(1.1,6)
    renk=n.mix(n.ara(iri,.32,.7,0,1),(.085,.03,.012),(.2,.078,.03));por=n.ara(ince,0,.16,0,1);renk=n.mix(por,(.05,.017,.008),renk);h=n.mt('ADD',n.mt('MULTIPLY',por,.55),n.mt('MULTIPLY',n.gur(30,4),.25))
    k=dict(Base_Color=renk,Roughness=n.ara(n.gur(5,4),.3,.7,.34,.5),Specular_IOR_Level=.45)
    if maske:
        g=n('TexImage',interpolation='Cubic');g.image=res(maske,True);MSK.append(n('Value').outputs[0]);m=n.mt('MULTIPLY',n.ara(g.outputs[0],.35,.65,0,1),MSK[0]);k|=dict(Base_Color=n.mix(m,renk,(.93,.6,.22)),Metallic=m,Roughness=n.mix(m,(.42,)*3,(.22,)*3));h=n.mt('SUBTRACT',h,n.mt('MULTIPLY',m,.9))
    return n.bag(Normal=n.kab(h,.4,.035),**k)
def odun(ad,a,b):
    n=N(ad);v=n('Mapping',{'Vector':n('TexCoord').outputs['Object'],'Scale':(.22,2.6,2.6)}).outputs[0];g=n('TexNoise',{'Vector':v,'Scale':2.2,'Detail':8.,'Distortion':.6}).outputs[0];return n.bag(Base_Color=n.mix(n.ara(g,.35,.66,0,1),a,b),Roughness=.6,Normal=n.kab(g,.12,.02))
DR0,DRK=deri('deri'),deri('deri_logo','deri_kapak_altin.png');ODN=odun('odun',(.36,.2,.09),(.62,.42,.23));SUE=kadife('suet',(.5,.37,.23));PIR=celik('pirinc',(.95,.66,.25),.16);DKS=duz('dikis',(.5,.33,.16),.7);KEN=duz('kenar',(.09,.035,.015),.7)
GOV=nes('govde',None,KUT);LID=nes('lid',None,KUT);TUM+=[GOV,LID]
l,w=L-4.5*TH,W-1.2*TH # ahşap, derinin içine oturur
def govde(ust,h,ky,alt): # alt: tabanı z=0'da; kapak: tavanı z=h'de
    zt=T/2 if alt else h-T/2;zd=(h+T)/2 if alt else (h-T)/2;R=[]
    for b,p,y in(((l,w,T),(0,ky,zt),(0,0,-3 if alt else 4.5)),((l,T,h-T),(0,ky-w/2+T/2,zd),(0,-5,0) if alt else (0,0,-4)),((l,T,h-T),(0,ky+w/2-T/2,zd),(0,0,5.5) if alt else (0,5,0)),((T,w-2*T,h-T),(-l/2+T/2,ky,zd),(-5,0,0)),((T,w-2*T,h-T),(l/2-T/2,ky,zd),(5,0,0))):
        o=kut('odun',b,p,ODN,KUT,.04,ust);R.append((o,Vector(p),Vector(y)));TUM.append(o)
    return R
P1,P2=govde(GOV,H,0,True),govde(LID,HL,-W/2,False)
DA=Karton('altderi',(L,W,H),(DR0,DR0,KEN),GOV);DK=Karton('kapakderi',(L,W,HL),(DRK,DR0,KEN),LID)
def dudak(K,h,d=.36): # kenardan içeri kıvrılan deri payı
    R=[]
    for (o,_),i in zip(K.u,(-1,1)):
        x=L/2-.02;P=[(-x,0,0),(x,0,0),(x-.4,i*d,0),(-x+.4,i*d,0)];q=nes('dudak',ag('du',P,[(0,1,2,3)]),KUT,DR0,o,(0,i*h,0));R.append((q,0,i*PI/2))
    for (o,_),j in zip(K.b,(-1,1)):
        y=W/2-.05;P=[(0,-y,0),(j*d,-y+.4,0),(j*d,y-.4,0),(0,y,0)];q=nes('dudak',ag('du',P,[(0,1,2,3)]),KUT,DR0,o,(j*h,0,0));R.append((q,1,-j*PI/2))
    for q,_,_ in R:m=q.modifiers.new('s','SOLIDIFY');m.thickness=TH;m.offset=0
    TUM.extend(q for q,_,_ in R);return R
U1,U2=dudak(DA,H),dudak(DK,HL)
def kivir(R,u):
    for q,e,a in R:q.rotation_euler=(a*u,0,0) if e==0 else (0,a*u,0)
def dikis(): # kapağın üst kenarı boyunca
    v=[];f=[]
    def tek(x,y,dx,dy):
        b=len(v)
        for s in np.linspace(-1,1,7):
            r=.045*math.sqrt(max(.02,1-s*s));c=(x+dx*s*.17,y+dy*s*.17)
            for k in range(8):a=2*PI*k/8;v.append((c[0]-dy*r*math.cos(a),c[1]+dx*r*math.cos(a),r*math.sin(a)))
        for i in range(6):
            for k in range(8):f.append((b+i*8+k,b+i*8+(k+1)%8,b+(i+1)*8+(k+1)%8,b+(i+1)*8+k))
    X,Y=L/2-.38,W/2-.38
    for x in np.arange(-X+.3,X-.1,.5):tek(x,-Y,1,0);tek(x,Y,1,0)
    for y in np.arange(-Y+.3,Y-.1,.5):tek(-X,y,0,1);tek(X,y,0,1)
    return nes('dikis',ag('dikis',v,f,duzgun=True),KUT,DKS,LID)
DIK=dikis();TUM.append(DIK)
AST=nes('astar',None,KUT,None,GOV);iL,iW=l-2*T-.12,w-2*T-.12;TUM.append(AST);kut('as',(iL,iW,1.1),(0,0,.55),SUE,KUT,.2,AST)
for b,p in(((iL,.09,1.35),(0,-iW/2+.03,1.55)),((iL,.09,1.35),(0,iW/2-.03,1.55)),((.09,iW,1.35),(-iL/2+.03,0,1.55)),((.09,iW,1.35),(iL/2-.03,0,1.55))):kut('ay',b,p,SUE,KUT,.03,AST)
AS2=nes('astar2',None,KUT,None,LID);TUM.append(AS2);kut('a2',(iL,iW,.7),(0,-W/2,HL-T-.38),SUE,KUT,.18,AS2)
for a in(-1,1):
    for b in(-1,1):
        x,y,z=a*(iL/2-.05),-W/2+b*(iW/2-.05),HL-T-.76;q=nes('kose',ag('ko',[(x,y,z),(x-a*1.3,y,z),(x,y-b*1.3,z)],[(0,1,2)]),KUT,PIR,AS2);m=q.modifiers.new('s','SOLIDIFY');m.thickness=.07
# pirinç: menteşeler ve mandal
def vida(ust,x,y,z):sil('vida',.11,.09,(x,y,z),PIR,KUT,'Y',20,ust)
MEN=[]
for x in(-8.5,8.5):
    e=nes('men',None,KUT,None,GOV);MEN.append(e);TUM.append(e);sil('mil',.17,2.4,(x,W/2+TH+.19,H+.05),PIR,KUT,'X',24,e);kut('yap',(2.4,.07,.8),(x,W/2+TH+.04,H-.45),PIR,KUT,.03,e)
    for d in(-.75,.75):vida(e,x+d,W/2+TH+.09,H-.5)
YF=-W/2-TH-.05;MN=nes('mandal',None,KUT,None,GOV);MU=nes('mandal2',None,KUT,None,LID);KOL=nes('kol',None,KUT,None,MN,(0,YF-.12,H-.72));TUM+=[MN,MU,KOL]
kut('m1',(2.5,.1,1.05),(0,YF,H-.75),PIR,KUT,.04,MN);kut('m2',(2.5,.1,.85),(0,YF-W/2,.62),PIR,KUT,.04,MU);kut('kanca',(.7,.34,.2),(0,YF-W/2-.17,.72),PIR,KUT,.05,MU)
for d in(-.98,.98):vida(MN,d,YF-.07,H-.75);vida(MU,d,YF-W/2-.07,.62)
sil('km',.13,1.15,(0,0,0),PIR,KUT,'X',24,KOL);kut('ku',(1.18,.14,.42),(0,-.07,1.68),PIR,KUT,.05,KOL)
for d in(-.5,.5):kut('kk',(.18,.12,1.6),(d,-.06,.74),PIR,KUT,.04,KOL)
fon((.115,.15,.125));K=ari((2,0,2,5,82,-52,30,41),(5,0,3,5,80,-44,32,41),(8.8,0,3,5,78,-36,35,41),(11.2,0,2,4,74,-40,36,41),(13.2,0,1.5,3.6,66,-46,34,40),(15.2,0,0,2.2,60,-42,44,40),(17.2,0,0,2.6,69,-50,32,39),(20,0,0,2.4,70,-44,43,38))
# ===== altın varak baskı presi: ısıtılmış pirinç klişe, folyoyu deriye basar =====
VAR=celik('varak',(1.,.7,.26),.13);GR=duz('grimak',(.1,.12,.13),.42,doku=(80,.08,.01));ZK=HL+TH
kut('tezgah',(70,30,3),(0,0,-1.56),CEL,MAK,.2);kut('govde',(76,40,30),(0,2,-18.2),GR,MAK,.8);kut('arka',(76,8,62),(0,23,8),GR,MAK,1.)
for y in(-1,1):kut('mastar',(24,1.2,.9),(0,y*(W/2+.95),.4),ALU,MAK,.08);[sil('mv',.42,.4,(x,y*(W/2+.95),1.),KROM,MAK,'Z',6) for x in(-8,8)]
for x in(-1,1):
    sil('sutun',1.5,50,(x*24,4,24),KROM,MAK,'Z');kut('taban2',(6,6,1.6),(x*24,4,.7),SYH,MAK,.25);[sil('cv',.45,.5,(x*24+a,4+b,1.7),KROM,MAK,'Z',6) for a in(-2.2,2.2) for b in(-2.2,2.2)]
BAS=nes('bas',None,MAK);TUM.append(BAS);kut('b1',(56,11,6),(0,4,10.2),GR,MAK,.5,BAS);kut('b2',(23,5.6,1.5),(0,0,6.4),SYH,MAK,.15,BAS);kut('b3',(22.4,6,2.6),(0,0,4.3),CEL,MAK,.12,BAS);kut('b4',(21,5.4,.7),(0,0,2.6),ALU,MAK,.05,BAS);kut('klise',(15.4,4.2,1.6),(0,0,1.45),PIR,MAK,.04,BAS)
for x in(-9,-3,3,9):sil('v',.32,.3,(x,-3.1,4.3),KROM,MAK,'Y',6,BAS)
FO=nes('folyo',ag('folyo',[(x,y,z) for x,z in((-15.6,11.5),(-13.3,1.),(-12.9,.55),(12.9,.55),(13.3,1.),(15.6,11.5)) for y in(-2.5,2.5)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(5)],duzgun=False),MAK,VAR,BAS)
for x in(-1,1):
    sil('burc',2.3,7.4,(x*24,4,10.2),KROM,MAK,'Z',48,BAS);sil('folyomil',.42,7.6,(x*12.9,0,1.),KROM,MAK,'Y',32,BAS);sil('rulo',2.2,5.2,(x*17.8,0,11.5),VAR,MAK,'Y',64,BAS);sil('rulomil',.6,8.6,(x*17.8,0,11.5),SYH,MAK,'Y',24,BAS)
    kut('kolcuk',(.9,.7,9.4),(x*12.9,-3.6,5.2),ALU,MAK,.1,BAS);kut('kolyat',(6.6,.7,1.5),(x*15.6,-3.6,10.4),ALU,MAK,.1,BAS)
kut('ustkopru',(60,13,8),(0,4,50),GR,MAK,.6);sil('piston',2.4,40,(0,4,33),KROM,MAK,'Z',48,BAS)
PN=nes('panel',None,MAK,None,BAS,(0,-1.8,10.3));kut('pn',(9.4,.7,3.7),(0,0,0),SYH,MAK,.2,PN);yz=bpy.data.curves.new('derece','FONT');yz.body='135°C';yz.size=2.5;yz.align_x='CENTER';yz.align_y='CENTER';yz.materials.append(isik('kirmiziled',(1.,.07,.02),7.));nes('derece',yz,MAK,None,PN,(0,-.38,0),(PI/2,0,0))
alan(MAK,(-11,18.6,19),(0,0,2),5200,26,12,(1,.95,.86));alan(MAK,(-44,-46,40),(0,0,3),52000,22,30,(1,.95,.87));alan(MAK,(44,-26,30),(0,0,4),21000,10,34,(.82,.92,1));alan(MAK,(0,-60,16),(0,0,3),9000,40,6,(1,.93,.8));alan(MAK,(0,-8,62),(0,0,0),22000,40,16,(1,.97,.93))
MO=TH+.19 # menteşe mili kapağın arkasında
ACIK=-1.86
ZH=lambda t:float(np.interp(t,(0,8.4,10.4,11.6,13.5,15.2,20),(0,9.15,9.15,10.5,13.1,15,20))) # baskı sahnesine yer açan zaman haritası
def poz(t,sh):
    son=sh=='yakin';T_=20 if son else ZH(t);bs=sh=='baski'
    for c,v in((MAK,bs),(STU,not bs)):c.hide_render=not v
    for o in KUT.objects:o.hide_render=False
    MSK[0].default_value=float(son or T0[0]>=9.3)
    def gz(ad,v):
        for o in KUT.objects:
            if o.type=='MESH' and o.name.startswith(ad):o.hide_render=not v
    tg=not son and 12.9<T_<17.4
    for o in[IPL,IPK]+[o for o,_,_ in YAT]:o.hide_render=not tg
    sal=1-ss(9.6,11.4,T_)
    GOV.location=(0,0,TH+4.*(1-ss(8.6,10.,T_))+.15*math.sin(T_*1.5)*sal);GOV.rotation_euler=(.03*math.sin(T_*1.1)*sal,.03*math.sin(T_*.9+1)*sal,0)
    b=ss(10.7,12.1,T_);kp=ss(15.4,17.,T_);s0=Vector((0,W/2+14.1,5.2+.18*math.sin(T_*1.3+2)));aci=lerp(lerp(.16,ACIK,b),0,kp);s1=Vector((0,W/2+MO*(1-math.cos(aci)),H+.14-MO*math.sin(aci)))+Vector(GOV.location);LID.location=s0.lerp(s1,b)+Vector((0,0,2.5*math.sin(PI*b)));LID.rotation_euler=(aci,0,0)
    for R,g in((P1,0),(P2,.5)):
        for n,(o,p,d) in enumerate(R):u=ss(1.7+g+n*.28,2.9+g+n*.28,T_);o.location=p+d*(1-u)
    for Kx,U,g,yn in((DA,U1,0,-1),(DK,U2,.35,1)):
        u=ss(4.7+g,5.9+g,T_);z0=0 if yn<0 else HL;Kx.kok.location=(-62*(1-ss(4.55,5.5,T_)),0,-2.4*(1-ss(5.3,5.95,T_))) if yn<0 else (0,-W/2,z0+44*(1-u));Kx.kok.rotation_euler=(0 if yn<0 else PI,0,0)
        Kx.kat(ss(6+g,6.9+g,T_),ss(6.2+g,7.1+g,T_),ss(6.8+g,7.4+g,T_),ss(7.2+g,8+g,T_),ss(7.35+g,8.15+g,T_));kivir(U,ss(7.9+g,8.7+g,T_)*.985)
    gz('altderi',T_>4.5);gz('kapakderi',T_>4.5);gz('dudak',T_>4.5);DIK.hide_render=T_<8.5;DIK.location=(0,-W/2,HL+TH-.07+.09*ss(8.55,9.1,T_))
    u=ss(9.2,10.5,T_);AST.location=(0,0,T+13*(1-u));gz('as',T_>9.14);gz('ay',T_>9.14)
    gz('a2',T_>9.14);gz('kose',T_>9.14) # kapak astarı baskı çekiminde takılmış olur, kapak açılınca görünür
    u=ss(9.7,10.7,T_)
    for e,i in zip(MEN,(-1,1)):e.location=(i*48*(1-u),0,0)
    gz('mil',T_>9.14);gz('yap',T_>9.14);u=ss(12.,13.3,T_);MN.location=(0,-46*(1-u),1.5*(1-u));MU.location=(0,-43*(1-u),-13*(1-u))
    for a in('m1','m2','kanca','km','kk','ku','vida'):gz(a,T_>(9.14 if a=='vida' else 11.95))
    goster(MN,T_>11.95);goster(MU,T_>11.95)
    KOL.rotation_euler=(lerp(2.35,0,ss(17.05,17.65,T_)),0,0)
    if tg:tesbih(TH+T+1.1-.62+46*(1-ss(13,15.1,T_)),1-ss(13.6,15.25,T_),T_)
    if bs:
        goster(GOV,False);LID.location=(0,W/2,.0);LID.rotation_euler=(0,0,0);BAS.location=(0,0,lerp(8.2,ZK-.42,ss(8.55,9.15,t))+(8.2-ZK+.42)*ss(9.5,10.3,t))
        u=(t-8.4)/2;bak((lerp(1.5,-.5,u),0,lerp(6,2.4,ss(0,1,u))),lerp(62,50,u),lerp(-74,-60,u),lerp(13,37,ss(.45,1,u)),40,.008)
    elif son:u=t/2;k=(1.5-2.2*u,-W/2,3.1,17.5-1.5*u,-68+9*u,19,34);bak(k[:3],*k[3:],.02);kart((0,0,0,0,-64,19));SUP.location=(lerp(-16,14,ss(.05,1.95,t)),-9,8);SUP.rotation_euler=(-.7,0,0)
    else:k=K(T_);bak(k[:3],*k[3:],.009);kart(k);SUP.location=(lerp(-28,28,ss(17.7,19.8,t)),-3,12);SUP.rotation_euler=(-.2,0,0)
for A,R in(('a',P1),('k',P2)):[grupla(A+str(i),o) for i,(o,_,_) in enumerate(R)]
grupla('altderi',DA.kok);grupla('kapakderi',DK.kok,DIK);grupla('astar',AST);grupla('astar2',AS2);grupla('mentese',*MEN);grupla('mandal',MN);grupla('mandal2',MU);grupla('tesbih',*[o for o,_,_ in YAT]);grupla('pres',BAS)
grupla('tezgah',*[o for o in MAK.objects if o.name.split('.')[0] in('tezgah','mastar','mv','arka')])
basla(poz,lambda t:'yakin' if t<2 else 'baski' if 8.4<=t<10.4 else 'kur',[('altderi',x) for x in('a0','a1','a2','a3','a4','mandal','mentese')]+[('mandal','mandal2')]+[('kapakderi',x) for x in('k0','k1','k2','k3','k4','mandal2')])
