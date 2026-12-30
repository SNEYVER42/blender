# SON ON DAKİKA: tükenmez kalemin ucu. Masa kümesinde 1 birim = 1 mm, sınıf kümesinde 10 cm, uç kesitinde bilye yarıçapı 3
from parca import *
random.seed(4);z=soz('kalem');SR_=int(z.son*30)
SNF,MAS,UC_=[set_(a) for a in('sinif','masa','uc')]
sc.view_settings.exposure=.1;BG=W.node_tree.nodes['Background'];BG.inputs[0].default_value=(.9,.75,.55,1);BG.inputs[1].default_value=.3
KGT=duz('kgt',(.86,.83,.75),.85,doku=(.35,.12,.05));KGI=duz('kgi',(.55,.52,.46),.9);MRK=duz('mrk',(.012,.035,.34),.25,Coat_Weight=.5);BSK=duz('bsk',(.05,.05,.06),.7);CZL=duz('czl',(.45,.55,.62),.8);TEN=duz('ten',(.8,.33,.1),.42,Coat_Weight=.3);EKL=duz('ekl',(.05,.055,.08),.45);OGR=duz('ogr',(.05,.32,.36),.42,Coat_Weight=.3);BYZ=duz('byz',(.85,.85,.8),.4);SRI=duz('sri',(.9,.55,.05),.38,Coat_Weight=.4);KRZ=duz('krz',(.7,.04,.03),.36,Coat_Weight=.4);YSL=duz('ysl',(.05,.45,.16),.4,Coat_Weight=.3);CLK=celik('clk',(.66,.67,.7),.2)
n=N('ahsap');P_=n('TexCoord').outputs['Object'];g=n.gur(1.,7,n('Mapping',{'Vector':P_,'Scale':(.004,.05,.05)}).outputs[0]);AHS=n.bag(Base_Color=n.mix(n.ara(g,.3,.7,0,1),(.24,.1,.035),(.46,.23,.09)),Roughness=.42,Coat_Weight=.35,Normal=n.kab(g,.15,.3))
n=N('ahs2');P_=n('TexCoord').outputs['Object'];g=n.gur(1.,7,n('Mapping',{'Vector':P_,'Scale':(.4,4,4)}).outputs[0]);AH2=n.bag(Base_Color=n.mix(n.ara(g,.3,.7,0,1),(.26,.11,.04),(.5,.25,.1)),Roughness=.45)
# ===== sınıf =====
DVR=duz('dvr',(.42,.5,.4),.85);THT=duz('tht',(.025,.12,.08),.8);ZEM=duz('zem',(.3,.2,.12),.5)
kut('duv',(120,1,46),(0,40,23),DVR,SNF,.05);kut('zmn',(160,120,1),(0,0,-.5),ZEM,SNF,.05);kut('thtc',(46,.6,17),(-2,39.3,20),AH2,SNF,.2);kut('tht',(44,.7,15),(-2,39.1,20),THT,SNF,.05);harf('SINAV',6,(-2,38.6,21.5),BYZ,SNF);harf('SESSİZLİK',2.2,(-2,38.6,16.4),BYZ,SNF)
def sira(x,y):
    kut('sm',(11,6.4,.5),(x,y,7.4),AH2,SNF,.12);kut('sg',(10,5.6,1.5),(x,y,6.4),AH2,SNF,.1);[sil('sa',.24,7.2,(x+a*5,y+b*2.6,3.6),CLK,SNF,'Z',14) for a in(-1,1) for b in(-1,1)];kut('sr',(5.4,4.6,.45),(x,y-7.2,4.6),AH2,SNF,.15);kut('srt',(5.2,.4,3.2),(x,y-9.4,8.4),AH2,SNF,.15);[sil('ss',.2,4.5,(x+a*2.3,y-7.2+b*1.9,2.3),CLK,SNF,'Z',12) for a in(-1,1) for b in(-1,1)];kut('kg',(2.1,2.9,.05),(x,y-.6,7.68),KGT,SNF,.01)
for x in(-19,0,19):
    for y in(0,19):sira(x,y)
SA=nes('saat',None,SNF,None,None,(17,38.6,33));torna('sk',[(-.8,5.2),(0,5.2),(.35,4.7)],KRZ,SNF,SA,(0,0,0),'Y',80).rotation_euler=(PI/2,0,0);torna('sy',[(0,4.6),(.42,4.6)],BYZ,SNF,SA,n=80).rotation_euler=(PI/2,0,0)
for i in range(12):
    a=2*PI*i/12;o=kut('sc',(.3,.12,.9 if i%3 else 1.3),(3.9*math.sin(a),-.5,3.9*math.cos(a)),BSK,SNF,.02,SA,(0,a,0))
AKR=nes('akr',None,SNF,None,SA,(0,-.6,0));kut('ak1',(.4,.12,2.7),(0,0,1.1),BSK,SNF,.03,AKR);YEL=nes('yel',None,SNF,None,SA,(0,-.75,0));kut('yl1',(.3,.12,3.9),(0,0,1.6),BSK,SNF,.03,YEL);SAN=nes('san',None,SNF,None,SA,(0,-.9,0));kut('sn1',(.1,.1,5),(0,0,1.4),KRZ,SNF,.01,SAN);torna('sg_',[(0,.35),(.3,.3)],KRZ,SNF,SA,(0,-1.,0),n=24).rotation_euler=(PI/2,0,0);TUM+=[AKR,YEL,SAN]
SEN=manken(SNF,TEN,EKL,(BYZ,KRZ));DIG=[manken(SNF,m,EKL,(BYZ,KRZ)) for m in(OGR,YSL)]
def otur(x,y,t,e=0.,sal=1.): # sırada yazan öğrenci, yüzü +y'ye
    H=Vector((x,y-7.,6.));N_=H+Vector((0,1.5+.8*e,4.8-.3*e));B=N_+Vector((0,.75+.3*e,1.25));om=[N_+Vector((s*1.95,-.1,-.55)) for s in(1,-1)];el=[Vector((x+1.1+.18*math.sin(t*9)*sal,y-1.5+.1*math.sin(t*13)*sal,8.25)),Vector((x-1.7,y-1.7,8.15))];dr=[ik(om[i],el[i],2.9,2.75,((1,-1)[i],-.3,-.6)) for i in(0,1)];kl=[H+Vector((s*.95,.2,-.2)) for s in(1,-1)];bl=[Vector((x+s*1.1,y-2.6,.8)) for s in(1,-1)];dz=[ik(kl[i],bl[i],4.3,4.1,(0,1,.6)) for i in(0,1)]
    return dict(kalca=H,boyun=N_,bas=B,omuz=om,dirsek=dr,el=el,kalc=kl,diz=dz,bilek=bl,sag=(1,0,0),burun=(0,1,0),basyuk=(0,.55+.2*e,1))
alan(SNF,(-30,-26,44),(0,0,6),26000,16,16,(1,.86,.66));alan(SNF,(34,-30,22),(0,6,10),9000,14,24,(.6,.8,1));nokta(SNF,(8,26,36),6000,(1,.9,.7),2)
# ===== masa üstü =====
nes('mst',ag('mst',[(-1500,-1500,-1.2),(1500,-1500,-1.2),(1500,1500,-1.2),(-1500,1500,-1.2)],[(0,1,2,3)]),MAS,AHS);kut('kag',(210,297,.3),(0,0,-.15),KGT,MAS,.05);[kut('kag2',(210,297,.3),(3+i*2,-4-i*2,-.5-.32*i),KGT,MAS,.05,None,(0,0,-.02*(i+1))) for i in range(2)]
dz=(0,0,0)
def yaz3(s,b,x,y,mt=BSK):o=harf(s,b,(x,y,.03),mt,MAS,None,dz,.01);o.data.align_x='LEFT';return o
yaz3('AD SOYAD:',9,-92,122);kut('adc',(120,.7,.05),(32,117,.03),BSK,MAS,.005);yaz3('PUAN',6,62,134);[kut('pn',a,(p[0],p[1],.03),BSK,MAS,.005) for a,p in(((26,.6,.05),(84,142)),((26,.6,.05),(84,126)))]
yaz3('SORU 9',8,-92,92);yaz3('Uzun bir hikâyeyi kısaca anlat.',7,-92,80);yaz3('SORU 10',8,-92,8);yaz3('Son sözün nedir?',7,-92,-4)
for y in(66,54,42,30,-20,-34,-48,-62,-76,-90):kut('stl',(184,.35,.04),(0,y,.02),CZL,MAS,.004)
def el_yazi(x0,y0,L,seed,h=5.):
    r=random.Random(seed);P=[];x=x0
    while x<x0+L:
        w=r.uniform(14,30);x1=min(x+w,x0+L);k=int((x1-x)/3.1)+1;a=r.uniform(0,6)
        for i in range(k*18):
            u=i/18;q=int(u);tp=r.random() if i%18==0 else tp;b=(1.75 if tp<.2 else .55+.35*(tp>.6));y=.5*h*b*(1-math.cos(2*PI*u))*(1 if tp<.88 else -.8);P.append((x+u*3.3+(.95 if tp<.75 else .25)*math.sin(2*PI*u)+.32*y,y0+1.2+y,.1))
        P+=[(x1+1.5,y0+1.2,.1 if False else .1)];x=x1+5
    return P
def cizik(ad,P,mt,r=.42):
    o=cizgi(ad,P,r,mt,MAS);o.data.bevel_resolution=1;o.scale=(1,1,.35);o.data.bevel_factor_mapping_end='SPLINE';return o
KUR=el_yazi(-88,-20,62,1);KRO=cizik('kuru',KUR,KGI,.3);ZG=[(52+i*.22+ (0 if False else 0),-72+(15 if i%2 else 0)+random.uniform(-1.5,1.5),.1) for i in range(0,64)];ZGP=yol(ZG,900)[0];ZG1=cizik('zg1',ZGP[:430],KGI,.3);ZG2=cizik('zg2',ZGP[420:],MRK,.5)
SAT=[el_yazi(-88,y,L,i+5) for i,(y,L) in enumerate(((66,170),(54,176),(42,160),(30,96),(-20,168),(-34,174),(-48,166)))];SRO=[cizik('sat',P,MRK) for P in SAT];SNP=el_yazi(-88,-62,92,31);SNO=cizik('sonsat',SNP,MRK);ADP=el_yazi(-24,117,46,51,6);ADO=cizik('adk',ADP,KGI,.32)
def kalem(c,gvd,L=138):
    k=nes('kalem',None,c);k.rotation_mode='QUATERNION';torna('kb',[(.0,.12),(.1,.34),(.3,.38),(.45,.36)],CLK,c,k,n=24);torna('kc',[(.35,.46),(2.,.8),(2.2,1.15),(9,1.9),(9.4,2.5),(14,3.2)],CLK,c,k,n=40);torna('kgr',[(14,3.3)]+[(15+i*2.6+d,4.1-(.35 if d>1.7 else 0)) for i in range(11) for d in(0,1.6,1.8,2.4)]+[(44,4.1)],LAS,c,k,n=40);torna('kgv',[(44,4.3),(45,4.6),(L-22,4.6),(L-20,4.3),(L-14,3.6)],gvd,c,k,n=48);torna('kbs',[(L-14,2.6),(L-3,2.6),(L-1.5,2.)],CLK,c,k,n=32);kut('kkl',(1.6,2.2,38),(5.9,0,L-42),CLK,c,.5,k);kut('kk2',(3,2.2,2.4),(4.9,0,L-24),CLK,c,.4,k);return k
AX=Vector((.40,-.46,.79)).normalized();QK=AX.to_track_quat('Z','Y');KAL=kalem(MAS,SRI);KAL.rotation_quaternion=QK;TUM.append(KAL)
def el_kur(c,mt,parm,avuc,kol): # parm: her parmak için 3 nokta + yarıçap
    R=nes('el',None,c);TUM.append(R)
    def cap(a,b,r0,r1):
        d=(Vector(b)-Vector(a)).length;o=torna('elk',[(-r0*math.cos(q),max(.05,r0*math.sin(q))) for q in np.linspace(.1,PI/2,7)]+[(d+r1*math.sin(q),max(.05,r1*math.cos(q))) for q in np.linspace(0,PI/2-.1,7)],mt,c,R,n=28);o.rotation_mode='QUATERNION';o.location=a;o.rotation_quaternion=(Vector(b)-Vector(a)).to_track_quat('Z','Y')
    for a,b,d,r in parm:
        cap(a,b,r,r*.93);cap(b,d,r*.9,r*.72)
        for p,q in((a,1.14),(b,1.06)):o=torna('elb',[(-r*q*math.cos(w),max(.05,r*q*math.sin(w))) for w in np.linspace(0,PI,14)],EKL,c,R,p,n=28)
    p,s,yn=avuc;o=torna('elav',[(-math.cos(w),max(.01,math.sin(w))) for w in np.linspace(0,PI,20)],mt,c,R,p,n=36);o.scale=s;o.rotation_euler=yn;cap(kol[0],kol[1],kol[2],kol[3]);return R
GR=AX*34;v3=lambda x,y,zz:tuple(GR+Vector((x,y,zz)))
EL=el_kur(MAS,TEN,[(v3(33,0,17),v3(13,13,17),v3(1,7,1),7.2),(v3(17,-30,-5),v3(1,-20,3),v3(-5,-7,2),7.8),(v3(38,-6,6),v3(17,11,-1),v3(5,7,-11),7.),(v3(41,-15,-1),v3(22,3,-14),v3(26,-9,-20),6.6),(v3(43,-25,-7),v3(28,-10,-19),v3(33,-21,-21),5.8)],(v3(38,-24,1),(19,25,12),(.2,-.25,.75)),(v3(58,-46,2),v3(190,-190,12),15,24))
KB=[(v3(0,0,0))]
OEL=el_kur(MAS,OGR,[((40,34,30),(20,18,27),(0,1.5,7.),7.6),((22,46,22),(8,34,16),(14,22,14),8),((50,30,26),(38,14,16),(50,20,10),7.2),((58,38,22),(48,20,12),(58,27,8),7),((64,47,18),(56,31,10),(65,37,8),6.2)],((56,56,26),(20,26,12),(.1,-.2,-.6)),((72,76,30),(210,230,60),15,24))
YP=[]
for i,(x,y,a,m) in enumerate(((40,-215,.35,KRZ),(-10,-232,-.2,YSL),(70,-250,.8,OGR),(-62,-222,2.6,BYZ),(8,-268,.1,SRI),(-40,-262,1.9,KRZ),(110,-218,-.7,YSL))):
    k=kalem(MAS,m);k.location=(x-60*math.cos(a),y-60*math.sin(a),3.6+(i%2)*.0);k.rotation_quaternion=Vector((math.cos(a),math.sin(a),.008)).to_track_quat('Z','Y');YP.append(k)
alan(MAS,(-300,260,420),(0,0,0),3300000,150,150,(1,.86,.66));alan(MAS,(420,-60,260),(0,0,0),1000000,120,260,(.62,.8,1))
# ===== uç kesiti =====
RB=3.;PAP=nes('pap',None,UC_);TUM.append(PAP);n=N('lif');P_=n('TexCoord').outputs['Object'];g=n.gur(1.,9,n('Mapping',{'Vector':P_,'Scale':(.25,1.1,1.)}).outputs[0]);g2=n.gur(2.4,8,P_);LIF=n.bag(Base_Color=n.mix(n.ara(g,.3,.7,0,1),(.66,.6,.5),(.88,.84,.76)),Roughness=.95,Normal=n.kab(n.mt('ADD',g,g2),.9,.35))
nes('lifz',ag('lifz',[(-600,-300,0),(600,-300,0),(600,300,0),(-600,300,0)],[(0,1,2,3)]),UC_,LIF,PAP)
for i in range(420):
    x,y=random.uniform(-150,80),random.uniform(-16,60);a=random.uniform(0,PI);l=random.uniform(.8,2.6);cizgi('tel',[(x,y,.02),(x+l*.5*math.cos(a),y+l*.5*math.sin(a),random.uniform(.1,.5)),(x+l*math.cos(a+.3),y+l*math.sin(a+.3),.0)],random.uniform(.03,.06),KGT,UC_).parent=PAP
def halka_(ad,P,mt,c,n=96): # kapalı kesitli dönel parça
    m=len(P);v=[(r*math.cos(2*PI*i/n+.02),r*math.sin(2*PI*i/n+.02),x) for i in range(n) for x,r in P];o=nes(ad,ag(ad,v,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)]),c,mt);b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
KSM=duz('ksm',(.9,.6,.22),.4,doku=(3,.1,.02));ic_=[(RB-3.12*math.cos(a),3.12*math.sin(a)) for a in np.linspace(1.24,2.55,16)]
HZ=halka_('yuva',[(1.75,3.3),(9,5.6),(16,7.4),(17,9.2),(44,14),(44,1.7),(8.2,1.7),(7.2,1.75)]+ic_[::-1],CLK,UC_);oy(HZ,kut('kk',(60,40,120),(0,-20,20),None,UC_,.001))
HZ.data.materials.clear();[HZ.data.materials.append(m) for m in(CLK,KSM)]
for p in HZ.data.polygons:p.material_index=1 if abs(p.center.y)<.01 and abs(p.normal.y)>.99 else 0
MU=torna('mur',[(7.,.6),(7.5,1.66),(44,1.66)],MRK,UC_,n=64);oy(MU,kut('kk',(60,40,120),(0,-20,20),None,UC_,.001));MU.data.materials.clear();MU.data.materials.append(MRK)
n=N('top');P_=n('TexCoord').outputs['Object'];g=n.gur(.75,5,P_);kp=n('MapRange',{0:g,1:deger(n,lambda t:KAP(t)),2:deger(n,lambda t:KAP(t)-.09),3:0.,4:1.}).outputs[0];TOPM=n.bag(Base_Color=n.mix(kp,(.78,.79,.82),(.012,.035,.36)),Metallic=n.mt('SUBTRACT',1.,kp),Roughness=.16,Coat_Weight=.6)
def KAP(t):
    if t<z('dönerse'):return .42
    if t<z('dönmezse'):return .42+.5*ss(z('dönerse'),z('dönerse')+.9,t)
    if t<z('döndü')+.05:return .4
    return .4+.5*ss(z('döndü')+.05,z('döndü')+.7,t)
TOP=torna('top_',[(-RB*math.cos(a),max(.01,RB*math.sin(a))) for a in np.linspace(0,PI,48)],TOPM,UC_,None,(0,0,RB),n=80);TUM.append(TOP);IZ=kut('iz',(1,2.5,.1),(0,0,.03),MRK,UC_,.02)
KRM_=duz('krm',(.05,.028,.05),.95,doku=(3,1.,.2));KR=[]
def tas_(i):
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=2,radius=1.);r=random.Random(i)
    for v in b.verts:v.co*=1+r.uniform(-.28,.28)
    me=bpy.data.meshes.new('tas');b.to_mesh(me);b.free();me.materials.append(KRM_);return me
TS=[tas_(i) for i in range(6)]
for i in range(46):
    a=random.choice((random.uniform(-.25,.35),random.uniform(PI-.35,PI+.25),random.uniform(0,PI)));r=random.uniform(2.95,3.45);p=Vector((r*math.cos(a),r*math.sin(a),random.uniform(1.0,1.95)));o=nes('kbk',TS[i%6],UC_,None,None,p,(random.uniform(0,6),)*3);o.scale=(random.uniform(.24,.5),)*3;TUM.append(o);KR.append((o,p,random.Random(i)))
OKK=isik('okk',(1.,.12,.05),3);OKY=isik('oky',(.1,1.,.4),2.4);OKA=nes('oka',None,UC_);TUM.append(OKA);prizma('ok1',[(-.7,7),(.7,7),(.7,2.4),(1.9,2.4),(0,0),(-1.9,2.4),(-.7,2.4)],.6,OKK,UC_,OKA,(0,-7,12));OKD=nes('okd',None,UC_,None,None,(0,-3.8,RB));TUM.append(OKD);a_=np.linspace(-.2,3.6,40);cizgi('ok2',[(4.*math.cos(a),0,4.*math.sin(a)) for a in a_],.24,OKY,UC_).parent=OKD;e=a_[-1];prizma('ok3',[(4.*math.cos(e)-.95*math.cos(e),4.*math.sin(e)-.95*math.sin(e)),(4.*math.cos(e)+.95*math.cos(e),4.*math.sin(e)+.95*math.sin(e)),(4.*math.cos(e+.38),4.*math.sin(e+.38))],.5,OKY,UC_,OKD)
nes('ufon',ag('ufon',[(-300,150,-60),(300,150,-60),(300,150,240),(-300,150,240)],[(0,1,2,3)]),UC_,duz('ufon',(.55,.3,.12),.9))
alan(UC_,(-26,-34,34),(0,0,5),15000,12,12,(1,.88,.7));alan(UC_,(34,-22,12),(0,0,5),7000,8,28,(.6,.8,1));alan(UC_,(-10,60,50),(0,0,4),16000,40,20,(1,.8,.55))
# ===== akış =====
KES=kesit([(0,'sinif'),(z('son')-.05,'saat'),(z('kalemin')-.05,'kuru'),(z('bastırıyorsun')-.05,'bas'),(z('ucuna')-.05,'dal'),(z('orada')-.05,'u1'),(z('dönerse')-.05,'u2'),(z('kurumuş')-.05,'u3'),(z('bastırmak')-.05,'u4'),(z('kenara')-.05,'kar'),(z('döndü')-.05,'u5'),(z('yazıyor')-.05,'kar2'),(z('son',1)-.05,'bitir'),(z('öğretmen')-.05,'ogr'),(z('kalem')-.05,'ad'),(z('seninki')-.05,'son')])
def uzer(P,u):
    P=np.asarray(P);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=cl(u)*s[-1];return Vector([float(np.interp(q,s,P[:,k])) for k in range(3)])
KRI=(z('hızlı')-.15,z('döndü')-.05,z('yazıyor')-.05,z('son',1)-.35) # karalama zamanı
def kars(t):return .47*cl((t-KRI[0])/(KRI[1]-KRI[0])) if t<KRI[1] else .47+.53*cl((t-KRI[2])/(KRI[3]-KRI[2]))
def bev(o,u):o.data.bevel_factor_end=cl(u,.0001);o.hide_render=u<=.001
def elde(p,yuk=0.):KAL.location=p+Vector((0,0,.08+yuk));KAL.rotation_quaternion=QK;EL.location=KAL.location
def poz(t,sh):
    T=T0[0];guncelle(T);u_=sh[0]=='u' and sh[1:].isdigit();kapali(SNF if sh in('sinif','saat') else UC_ if u_ else MAS)
    if sh in('sinif','saat'):
        SEN(otur(0,0,t,.25));DIG[0](otur(19,19,t+3));DIG[1](otur(-19,19,t+7));s=math.floor(t*2)/2+min(1,(t*2%1)/.16)/2;SAN.rotation_euler=(0,s*.35+.4,0);YEL.rotation_euler=(0,-PI/3+t*.02,0);AKR.rotation_euler=(0,-PI/36-2*PI/12*1,0)
        if sh=='sinif':u=t/1.8;bak((4.4,6,lerp(15.5,16,u)),lerp(56,46,ss(-.2,1.2,u)),lerp(-108,-99,u),lerp(12,8,u),44,.003,4)
        else:u=(t-z('son'))/1.6;bak((17,38,33),lerp(30,20,ss(0,1,u)),lerp(-100,-88,u),lerp(-14,-6,u),42,.006)
        return
    if not u_:
        for o in SRO[:4]:bev(o,1)
        for i,o in enumerate(SRO[4:]):bev(o,1 if sh in('bitir','ogr','ad','son') else 0)
        bev(SNO,0);bev(KRO,0);bev(ADO,0);k=kars(T);bev(ZG1,k/.4778 if k<.4778 else 1);bev(ZG2,(k-.4667)/.5333 if k>.468 else 0)
        [setattr(o,'hide_render',True) for o in OEL.children];[setattr(o,'hide_render',False) for o in EL.children];[goster(k_,sh=='son') for k_ in YP]
    if sh in('kuru','bas','dal'):
        a=z('kalemin');q=.62*(t-a)/1.35 if sh=='kuru' else .62;b=0
        if sh!='kuru':q=.62+.25*max(0,min(t,z('ucuna'))-z('bastırıyorsun'))/2.;b=abs(math.sin((t-z('bastırıyorsun'))*6))*.5 if sh=='bas' else 0
        bev(KRO,.62*(T-a)/1.35 if sh=='kuru' else .62+.25*max(0,min(T,z('ucuna'))-z('bastırıyorsun'))/2.);p=uzer(KUR,q);elde(p,-.0);KAL.rotation_quaternion=(AX+Vector((.02*b,-.06*b,0))).to_track_quat('Z','Y')
        if sh=='kuru':u=(t-a)/1.35;bak((p.x+4,p.y+4,8),lerp(185,150,u),lerp(-128,-116,u),lerp(40,34,u),42,.006,8)
        elif sh=='bas':u=(t-z('bastırıyorsun'))/2.;s=.5*b*math.sin(t*70);bak((p.x+3+s,p.y+2,6+s),lerp(125,98,u),lerp(-150,-136,u),lerp(20,26,u),42,.008,4)
        else:u=(t-z('ucuna')+.05)/1.1;bak((p.x,p.y,lerp(5,.9,ss(0,.8,u))),lerp(95,9,ss(0,1,u)),lerp(-136,-112,u),lerp(26,10,u),42,.02)
    elif sh in('kar','kar2'):
        k=kars(t);p=uzer(ZGP,k);elde(p);u=(t-z('kenara'))/2. if sh=='kar' else (t-z('yazıyor'))/1.;bak((57,-65,6),lerp(165,135,u) if sh=='kar' else lerp(125,105,u),lerp(-140,-126,u) if sh=='kar' else lerp(-120,-128,u),lerp(44,36,u) if sh=='kar' else lerp(40,50,u),42,.005,6)
    elif sh=='bitir':
        u=cl((t-z('son',1))/1.15);bev(SNO,cl((T-z('son',1))/1.15));p=uzer(SNP,u);y=ss(.95,1.35,t-z('son',1));elde(p+Vector((30*y,-10*y,0)),55*y);w=(t-z('son',1))/1.6;bak((lerp(-20,0,w),lerp(-46,-10,w),2),lerp(260,430,ss(.1,1,w)),lerp(-112,-94,w),lerp(46,66,w),42,.003,4)
    elif sh=='ogr':
        [setattr(o,'hide_render',True) for o in EL.children];goster(KAL,False);bev(SNO,1);[setattr(o,'hide_render',False) for o in OEL.children];a=z('öğretmen');g=ss(a+.5,a+1.5,t);v=z('adın');tk=3.2*abs(math.sin((t-v)*7.5))*(t>v)*(t<v+.85);OEL.location=Vector((120,150,60)).lerp(Vector((-6,120,-6.4)),g)+Vector((0,0,tk));u=(t-a)/2.9;bak((lerp(10,-32,ss(.1,.6,u)),lerp(40,116,ss(.1,.6,u)),3),lerp(420,250,ss(.1,.7,u)),lerp(-96,-84,u),lerp(66,52,u),42,.004,4)
    elif sh=='ad':
        goster(KAL,True);bev(SNO,1);a=z('kalem');q=cl((t-a)/1.35);bev(ADO,cl((T-a)/1.35));p=uzer(ADP,q);elde(p);u=(t-a)/1.6;bak((p.x*.4-22,118,5),lerp(215,180,u),lerp(-124,-114,u),lerp(42,34,u),42,.006,6)
    elif sh=='son':
        goster(KAL,True);bev(SNO,1);bev(ADO,1);[setattr(o,'hide_render',True) for o in EL.children];a=z('seninki');q=ss(a-.1,a+1.15,t);yn=.62;KAL.location=Vector((lerp(-20,2,q),lerp(-150,-196,q),4.7+30*(1-ss(a-.1,a+.3,t))));k0=Vector((math.cos(yn),math.sin(yn)*-1*0+.12,.008)).to_track_quat('Z','Y');KAL.rotation_quaternion=k0@Quaternion((0,0,1),-9*q);u=(t-a)/2.4;bak((22,-222,4),lerp(330,270,u),lerp(-104,-90,u),lerp(40,58,u),42,.004,4)
    if u_:
        a1,a2=z('dönerse'),z('dönmezse');v=9.
        def s_(t): # kâğıdın kayması
            if sh=='u1':return 0
            if sh=='u2':return v*max(0,t-a1)
            if sh=='u3':return 2.2*math.sin((t-z('kurumuş'))*2)
            if sh=='u4':return 0
            return 11*max(0,t-z('döndü')-.12)
        S_=s_(t);PAP.location=(S_,0,0);dn=S_ if sh=='u5' else v*(min(t,a2)-a1)*(t>a1) if sh=='u2' else 0;tt=.05*math.sin(t*46)*(sh=='u4')*(t>z('döndürmen'));TOP.rotation_euler=(0,dn/RB+tt,0)
        L=(v*(min(T,a2)-a1) if sh=='u2' else 11*max(0,T-z('döndü')-.12) if sh=='u5' else 0);B0=v*max(0,T-a2) if sh=='u2' else 0;IZ.hide_render=L<.05;IZ.scale=(max(L,.01),1,1);IZ.location=(B0+L/2,0,.03)
        kb=sh in('u3','u4','u5')
        for i,(o,p,r) in enumerate(KR):
            r=random.Random(i);d=t-z('döndü')-.05-r.uniform(0,.12) if sh=='u5' else -1;g=ss(z('kurumuş')+.1+i*.016,z('kurumuş')+.5+i*.016,T) if sh=='u3' else 1.;o.hide_render=not kb or g<.03;b=.24+.26*((i*37%10)/10);o.scale=(b*max(g,.03),)*3
            if d>0:w=Vector((p.x,p.y-1.2,0)).normalized()*r.uniform(8,24);o.location=p+Vector((w.x*d,w.y*d-5*d,r.uniform(6,20)*d-45*d*d));o.location.z=max(o.location.z,.25);o.rotation_euler=(d*r.uniform(-12,12),d*9,i)
            else:o.location=p+Vector((tt*.6,0,0));o.rotation_euler=(i,i*.7,i*.3)
        dw=z('döndürmen');goster(OKA,sh=='u4' and T<dw-.08);goster(OKD,(sh=='u4' and T>=dw-.05) or sh=='u5');OKA.location=(4.6,0,-1.6*abs(math.sin(t*6)));OKD.rotation_euler=(0,(t-dw)*(1.2 if sh=='u4' else 5),0)
        if sh=='u1':u=(t-z('orada'))/2.;bak((0,0,lerp(9,4.2,ss(0,.8,u))),lerp(52,25,ss(0,.9,u)),lerp(-62,-82,u),lerp(16,9,u),40,.008,1)
        elif sh=='u2':u=(t-a1)/3.2;bak((1.2,0,4.),lerp(25,29,u),lerp(-100,-116,u),lerp(12,18,u),40,.007,2)
        elif sh=='u3':u=(t-z('kurumuş'))/2.;bak((lerp(-1.6,-2.4,u),0,2.8),lerp(17,12.5,u),lerp(-74,-88,u),lerp(6,12,u),40,.012,1.5)
        elif sh=='u4':u=(t-z('bastırmak'))/2.9;bak((.8,0,5.4),lerp(34,30,u),lerp(-96,-82,u),lerp(10,14,u),40,.006,2)
        else:u=(t-z('döndü'))/.85;bak((1.,0,4),lerp(22,27,u),lerp(-92,-112,u),lerp(8,15,u),40,.007,2)
grupla('yuva',HZ);grupla('top',TOP)
if __name__=='__main__':print('kare',SR_);basla(poz,KES,sure=SR_)
