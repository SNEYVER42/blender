# tünel açma makinesi: kafa → yer altı kesiti → kabuk açılır, içi görünür → beton halka → pistonlar iter. x: ilerleme yönü, kesit yüzü y=0
from ortak import *
from mathutils import noise
import random;random.seed(7)
RM=10.;KUT.hide_render=STU.hide_render=True;sc.view_settings.exposure=.15;cy.transparent_max_bounces=12;cd.clip_end=1500
V0=[] # (düğüm, işlev): her karede değişen malzeme değerleri
def deger(n,f):v=n('Value').outputs[0];V0.append((v,f));return v
def X(t):return 2.*min(t,10)+2*max(0,t-14)
# ===== malzeme =====
def boya(ad,renk,rg=.42,kir=.5,acik=None,ic_renk=None): # boyalı sac: çizik, toz, çamur. acik: kesit penceresi
    n=N(ad);o=n('TexCoord').outputs['Object'];g=n.gur(.55,9,o);c=n.gur(5.,8,n('Mapping',{'Vector':o,'Scale':(.25,1.4,1.4)}).outputs[0]);m=n.ara(g,.62-.25*kir,.8-.2*kir,0,1);p=n.ara(c,.66,.7,0,1)
    if ic_renk:q=n('SeparateXYZ',{0:o});renk=n.mix(n.mt('LESS_THAN',n.mt('SQRT',n.mt('ADD',n.mt('POWER',q.outputs[1],2.),n.mt('POWER',q.outputs[2],2.))),9.7),renk,ic_renk)
    k=n.mix(n.mt('MULTIPLY',m,.85),n.mix(n.mt('MULTIPLY',p,.7),renk,(.16,.15,.14)),(.17,.115,.07));r=dict(Base_Color=k,Metallic=n.mt('MULTIPLY',p,.8),Roughness=n('MapRange',{0:m,1:0.,2:1.,3:rg,4:.88}).outputs[0],Normal=n.kab(n.mt('ADD',n.mt('MULTIPLY',g,.5),n.gur(9.,6,o)),.18,.06))
    if acik:
        q=n('SeparateXYZ',{0:o});ic=n.mt('MULTIPLY',n.mt('LESS_THAN',q.outputs[1],-3.2),n.mt('MULTIPLY',n.mt('LESS_THAN',q.outputs[0],-4.6),n.mt('GREATER_THAN',q.outputs[0],-26.)));ic=n.mt('MULTIPLY',ic,n.mt('LESS_THAN',q.outputs[0],deger(n,acik)));r['Alpha']=n.mt('SUBTRACT',1.,ic)
    return n.bag(**r)
wip=lambda t:lerp(-27,-4,ss(9.,10.2,t)) if t<15.6 else lerp(-4,-27,ss(15.8,16.6,t))
KAB=boya('kabuk',(.62,.6,.54),.4,.45,wip,(.07,.1,.12));KSR=boya('kafasari',(.78,.3,.02),.4,.75);MAV=boya('motormavi',(.02,.13,.36),.35,.15);TUR=boya('turuncu',(.75,.2,.02),.38,.15);GRI=boya('gri',(.2,.21,.22),.45,.35);CLK=celik('asinmis',(.42,.41,.4),.36)
def beton(ad):
    n=N(ad);g=n.gur(.5,9);v=n('TexVoronoi',{'Vector':n('TexCoord').outputs['Object'],'Scale':1.7}).outputs[0];return n.bag(Base_Color=n.mix(n.ara(g,.3,.7,0,1),(.33,.325,.31),(.5,.49,.465)),Roughness=.85,Normal=n.kab(n.mt('SUBTRACT',n.gur(12,8),n.ara(v,0,.07,.7,0)),.35,.04))
BET=beton('beton')
def zemin(ad,delik): # katmanlar: üst toprak, kil, çakıllı kum, kaya. delik: kafanın geçtiği yer saydam
    n=N(ad);P=n('NewGeometry').outputs['Position'];s=n('SeparateXYZ',{0:P});x,y,z=s.outputs;b=n.gur(.045,5,P);g=n.gur(.4,10,P);ince=n.gur(4.5,8,P);zz=n.mt('ADD',z,n.mt('MULTIPLY',n.mt('SUBTRACT',b,.5),13.))
    ort=n('Mapping',{'Vector':P,'Scale':(.03,.03,.8)}).outputs[0];ser=n.gur(1.,5,ort)
    kil=n.mix(n.ara(ser,.35,.65,0,1),(.2,.095,.042),(.33,.18,.088));kum=n.mix(n.ara(g,.3,.7,0,1),(.3,.22,.135),(.46,.36,.235));ust=n.mix(n.ara(g,.3,.7,0,1),(.045,.028,.016),(.1,.062,.034))
    kaya=n.mix(n.ara(ser,.3,.7,0,1),(.11,.108,.11),(.27,.262,.255));w=n('VectorMath',{0:P,1:n('VectorMath',{0:n('TexNoise',{'Vector':P,'Scale':.35,'Detail':4.}).outputs[1],1:(2.5,2.5,2.5)},operation='MULTIPLY').outputs[0]},operation='ADD').outputs[0]
    ct=n('TexVoronoi',{'Vector':w,'Scale':.13},feature='DISTANCE_TO_EDGE').outputs[0];ck=n.mt('MULTIPLY',n.ara(ct,0,.016,1,0),n.ara(n.gur(.09,4,P),.42,.58,0,1));kaya=n.mix(n.mt('MULTIPLY',ck,.9),kaya,(.03,.028,.027))
    kt=n.ara(zz,-13,-11.6,1,0);renk=n.mix(kt,n.mix(n.ara(zz,2.,3.2,0,1),kum,n.mix(n.ara(zz,19.5,20.5,0,1),kil,ust)),kaya);renk=n.mix(n.ara(ince,.3,.75,.28,0),renk,(.03,.02,.013))
    h=n.mt('SUBTRACT',n.mt('ADD',n.mt('MULTIPLY',g,1.3),n.mt('MULTIPLY',ince,.5)),n.mt('MULTIPLY',n.mt('MULTIPLY',ck,kt),1.1));r=dict(Base_Color=renk,Roughness=n('MapRange',{0:kt,1:0.,2:1.,3:.95,4:.72}).outputs[0],Specular_IOR_Level=.25,Normal=n.kab(h,.75,.55))
    if delik:
        kn=n.mt('MULTIPLY',n.mt('SUBTRACT',n.gur(.9,4,P),.5),1.6);ic=n.mt('MULTIPLY',n.mt('LESS_THAN',n.mt('ABSOLUTE',n.mt('ADD',z,n.mt('MULTIPLY',kn,.35))),RM+.35),n.mt('LESS_THAN',n.mt('ADD',x,kn),deger(n,lambda t:X(t)-.2)));r['Alpha']=n.mt('SUBTRACT',1.,ic)
    return n.bag(**r)
TOP,TOI=zemin('toprak',True),zemin('toprakic',False)
# ===== yer altı =====
def izg(ad,xs,zs,f,mt):
    a,b=len(xs),len(zs);v=[f(x,z) for x in xs for z in zs];return nes(ad,ag(ad,v,[(i*b+j,(i+1)*b+j,(i+1)*b+j+1,i*b+j+1) for i in range(a-1) for j in range(b-1)],duzgun=True),FRM,mt)
YUST=26.
izg('yuz',np.arange(-110,150,.7),np.r_[np.arange(-75,YUST,.7),YUST],lambda x,z:(x,1.1*noise.fractal(Vector((x*.11,3,z*.11)),1,2,5)*(0 if z>=YUST else 1)-.15,z),TOP)
a=np.linspace(-PI/2,PI/2,40);izg('oyuk',np.arange(-110,150,1.5),range(40),lambda x,j:(x,(RM+.45+.25*noise.noise(Vector((x*.4,j*.3,0))))*math.cos(a[j]),(RM+.45)*math.sin(a[j])),TOI)
# yer üstü
def yer_(ad,y0,y1,z,mt):return nes(ad,ag(ad,[(-140,y0,z),(180,y0,z),(180,y1,z),(-140,y1,z)],[(0,1,2,3)]),FRM,mt)
CIM=duz('cim',(.075,.13,.03),.9,doku=(3,1.,.5));ASF=duz('asfalt',(.055,.055,.058),.85,doku=(8,.5,.06));KLD=duz('kaldirim',(.36,.35,.33),.85,doku=(2,.2,.05));BZ=duz('cizgi',(.75,.74,.7),.7)
yer_('cim',-.1,300,YUST,CIM);kut('yol',(320,22,.3),(20,24,YUST+.02),ASF,FRM,.02);[kut('kld',(320,4,.9),(20,y,YUST+.2),KLD,FRM,.1) for y in(11,37)];dizi(kut('serit',(4,.45,.04),(-120,24,YUST+.2),BZ,FRM,.01),34,(8.5,0,0))
def cam_(ad,renk): # bina: tuğla dizisinden pencere
    n=N(ad);o=n('TexCoord').outputs['Object'];q=n('SeparateXYZ',{0:o});v=n('CombineXYZ',{0:n.mt('ADD',q.outputs[0],n.mt('MULTIPLY',q.outputs[1],1.)),1:q.outputs[2]}).outputs[0];b=n('TexBrick',{'Vector':v,'Color1':(0.,0.,0.),'Color2':(1.,1.,1.),'Mortar':(.5,.5,.5),'Scale':1.,'Mortar Size':.95,'Mortar Smooth':0.,'Bias':0.,'Brick Width':4.2,'Row Height':5.2},offset=0.);w=n.mt('SUBTRACT',1.,b.outputs[1]);y=n.mt('MULTIPLY',w,n.mt('GREATER_THAN',b.outputs[0],.62))
    return n.bag(Base_Color=n.mix(w,renk,(.03,.04,.05)),Roughness=n('MapRange',{0:w,1:0.,2:1.,3:.85,4:.12}).outputs[0],Emission_Color=(1.,.62,.26),Emission_Strength=n.mt('MULTIPLY',y,1.7))
for i,(x,g,h,c) in enumerate(((-92,30,44,(.4,.3,.22)),(-58,28,34,(.45,.41,.34)),(-26,30,52,(.34,.2,.15)),(8,30,38,(.46,.42,.36)),(42,30,48,(.3,.32,.33)),(76,30,33,(.44,.3,.21)),(110,30,46,(.42,.39,.33)))):kut('bina',(g,22,h),(x,54,YUST+h/2),cam_('b%d'%i,c),FRM,.3);kut('cati',(g+1.4,23.4,1.2),(x,54,YUST+h+.5),KLD,FRM,.15)
LMB=isik('lamba',(1.,.68,.34),40.)
for x in(-62,-14,34,82):
    sil('direk',.28,17,(x,10,YUST+8.5),SYH,FRM,'Z',20);kut('kol',(.3,5,.3),(x,12.3,YUST+17),SYH,FRM,.05);kut('fener',(1.,2.4,.35),(x,14.6,YUST+16.8),LMB,FRM,.1);l=bpy.data.lights.new('sl','POINT');l.energy=9000;l.color=(1.,.66,.34);l.shadow_soft_size=.8;o=bpy.data.objects.new('sl',l);FRM.objects.link(o);o.location=(x,14.6,YUST+15.8)
def kaya_(ad,r,mt,yas=0.,seed=0,c=FRM):
    import bmesh;b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=3,radius=1.);s=Vector((seed*7.3,seed*3.1,seed*1.7))
    for v in b.verts:
        n=noise.fractal(v.co*1.1+s,1,2,3);d=Vector((round((v.co.x+n*.3)*2.2)/2.2,round((v.co.y+n*.3)*2.2)/2.2,round((v.co.z+n*.3)*2.2)/2.2));v.co=(v.co.lerp(d,.35))*(1+.42*n);v.co.z*=1-yas
    me=bpy.data.meshes.new(ad);b.to_mesh(me);b.free();me.materials.append(mt);return me
YAP=duz('yaprak',(.05,.11,.025),.85,doku=(2.2,1.,.6));GOV=duz('govde_',(.09,.055,.03),.9)
for i,x in enumerate((-78,-38,10,58,100)):
    sil('agac',.55,8,(x,6.6,YUST+4),GOV,FRM,'Z',16)
    for j in range(6):o=nes('yap',kaya_('y%d'%(j%3),1,YAP,0,j+3),FRM,None,None,(x+2.4*math.cos(j*2.4),6.6+1.8*math.sin(j*2.4),YUST+9.5+1.5*(j%3)));o.scale=(3.3-.25*(j%3),)*3
TASM=[duz('tas%d'%i,c,.8,doku=(2.5,.6,.2)) for i,c in enumerate(((.34,.31,.27),(.2,.185,.17),(.42,.37,.3)))];TASK=[kaya_('tk%d'%i,1,TASM[i%3],.15*(i%2),i) for i in range(9)]
TAS=[]
for i in range(620): # yüze gömülü taşlar; kafa geçince görünmez olur
    x,z=random.uniform(-100,140),random.uniform(-62,17);r=random.choice((.25,.35,.35,.5,.6,.9,1.3)) if z>-13 else random.uniform(.3,.8);o=nes('tas',TASK[i%9],FRM,None,None,(x,.25*r,z),(random.uniform(0,6),random.uniform(0,6),random.uniform(0,6)));o.scale=(r,r*.8,r);TAS.append((o,x-r*.7,abs(z)-r*.6<RM+.3))
cizgi('boru',[(-110,.4,19.2),(150,.4,19.2)],1.15,duz('su',(.02,.13,.24),.45,doku=(2.,.1,.05)),FRM);[sil('flans',1.6,.9,(x,.4,19.2),GRI,FRM) for x in range(-104,150,24)]
kok_=GOV
for i in range(26): # kökler
    x=random.uniform(-90,120);p=[(x,-.1,YUST-.4)]
    for k in range(7):p.append((p[-1][0]+random.uniform(-1.1,1.1),-.15+random.uniform(-.25,.1),p[-1][2]-random.uniform(.5,1.2)))
    cizgi('kok',yol(p,60)[0],random.uniform(.05,.13),GOV,FRM)
# ===== makine =====
M=nes('makine',None,MAK);TUM.append(M)
def boruk(ad,r0,r1,x0,x1,mt,a0=0.,a1=2*PI,n=128,ust=None,c=MAK,pah=.06): # kalın halka dilimi; açı: 0=-y (kamera), pi/2=yukarı
    tam=a1-a0>2*PI-1e-6;m=n if tam else n+1;v=[];f=[]
    for i in range(m):
        t=a0+(a1-a0)*i/n;y,z=-math.cos(t),math.sin(t)
        v+=[(x0,y*r1,z*r1),(x1,y*r1,z*r1),(x1,y*r0,z*r0),(x0,y*r0,z*r0)]
    for i in range(n):
        j=(i+1)%m
        for k in range(4):f.append((4*i+k,4*j+k,4*j+(k+1)%4,4*i+(k+1)%4))
    if not tam:f+=[(3,2,1,0),(4*n,4*n+1,4*n+2,4*n+3)]
    me=ag(ad,v,f,duzgun=True);me.validate();o=nes(ad,me,c,mt,ust);b=o.modifiers.new('p','BEVEL');b.width=pah;b.segments=2;b.limit_method='ANGLE';b.harden_normals=True;return o
for x0,x1,r in((-14.4,-3.2,RM),(-27,-14.6,RM-.12)):boruk('kabuk',r-.4,r,x0,x1,KAB,ust=M)
for x,r in((-3.5,.12),(-14.5,.14),(-26.6,.1)):boruk('kusak',RM-.38,RM+r,x-.35,x+.35,KAB,ust=M)
SV=[]
for x in(-4.6,-13.3,-15.8,-25.4): # perçin sırası
    for i in range(40):t=2*PI*i/40;SV.append((x,-math.cos(t)*(RM-.04 if x>-14 else RM-.16),math.sin(t)*(RM-.04 if x>-14 else RM-.16),t))
for x,y,z,t in SV:
    if not(y<-3 and -26<x<-4.5):o=sil('per',.2,.3,(x,y,z),KROM,MAK,'X',6,M);o.rotation_euler=(-t,0,PI/2) if False else Vector((0,y,z)).to_track_quat('X','Z').to_euler()
# kesici kafa
K=nes('kafa',None,MAK,None,M);TUM.append(K)
sil('tabak',RM-.55,1.6,(-2.2,0,0),SYH,MAK,'X',96,K);boruk('jant',RM-1.05,RM+.18,-2.9,-.55,KSR,ust=K,pah=.18);sil('gobek',2.5,2.2,(-1.1,0,0),KSR,MAK,'X',8,K);sil('gobek2',1.5,.9,(.25,0,0),CLK,MAK,'X',8,K)
def kesici(r,t,e):
    d=nes('kd',None,MAK,None,K,(0,-math.cos(t)*r,math.sin(t)*r),(0,0,0));d.rotation_mode='QUATERNION';d.rotation_quaternion=Matrix(((1,0,0),(0,math.cos(t+PI),math.sin(t+PI)),(0,-math.sin(t+PI),math.cos(t+PI)))).to_quaternion();kut('yuva',(1.5,1.15,2.1),(-.62,0,0),GRI,MAK,.12,d);dk=sil('disk',1.02,.34,(.02,0,0),CLK,MAK,'Y',48,d);dk.modifiers['p'].width=.13;sil('mil',.42,.95,(.05,0,0),KROM,MAK,'Y',24,d);return dk
DISK=[]
for i in range(8):
    t=2*PI*i/8+.2;u=nes('kolk',None,MAK,None,K);u.rotation_euler=(-t,0,0)
    kut('kol',(1.7,7.,2.3),(-1.35,-5.8,0),KSR,MAK,.16,u)
    for j in range(7): # iki kenarda kazıyıcı dişler
        for s in(-1,1):kut('dis',(1.25,.62,.62),(-.55,-3.2-j*.95,s*1.32),CLK,MAK,.09,u,(0,s*.42,0))
    for r in((3.7,6.3,8.7) if i%2 else(4.9,7.6)):DISK.append((kesici(r,t,0),r))
    q=2*PI*(i+.5)/8+.2;p=nes('panelk',None,MAK,None,K);p.rotation_euler=(-q,0,0);kut('panel',(.7,2.6,3.6),(-1.5,-7.4,0),KSR,MAK,.14,p);[kut('dis2',(1.,.6,.5),(-.75,-8.4,z),CLK,MAK,.08,p,(0,0,.4)) for z in(-1.3,-.45,.45,1.3)]
for i in range(20):t=2*PI*i/20;w=nes('jd',None,MAK,None,K);w.rotation_euler=(-t,0,0);kut('kenar',(1.3,.5,.8),(-.75,-RM-.02,0),CLK,MAK,.08,w,(0,0,-.35))
# iç: perde, ana tahrik, motorlar
sil('perde',RM-.45,.8,(-4.9,0,0),GRI,MAK,'X',96,M);boruk('yatak',2.9,4.7,-6.6,-5.3,CLK,ust=M);DS=nes('disli',None,MAK,None,M);TUM.append(DS);boruk('tac',3.5,4.25,-7.9,-6.65,CLK,ust=DS)
for i in range(30):t=2*PI*i/30;w=nes('dk',None,MAK,None,DS);w.rotation_euler=(-t,0,0);kut('ds',(1.2,.62,.5),(-7.27,-4.4,0),CLK,MAK,.07,w)
for i in range(9):
    t=2*PI*(i+.5)/9
    if abs(t-3*PI/2)<.45:continue # vidalı konveyörün yeri
    y,z=-math.cos(t)*3.04,math.sin(t)*3.04;sil('motor',.92,3.6,(-10.3,y,z),MAV,MAK,'X',40,M);sil('kapak',.76,.7,(-12.4,y,z),SYH,MAK,'X',32,M);[sil('kanat',1.02,.14,(-9.2-k*.5,y,z),MAV,MAK,'X',40,M) for k in range(5)];kut('kutucuk',(1.2,.7,.7),(-10.2,y,z+1.1),SYH,MAK,.08,M)
# itme silindirleri
JK=[]
for i in range(14):
    t=2*PI*(i+.5)/14;y,z=-math.cos(t)*8.55,math.sin(t)*8.55;sil('kovan',.72,6.4,(-16.4,y,z),TUR,MAK,'X',40,M);sil('bas',.86,.6,(-13.1,y,z),SYH,MAK,'X',40,M);sil('bilezik',.84,.5,(-19.4,y,z),SYH,MAK,'X',40,M);p=nes('piston',None,MAK,None,M,(0,y,z));sil('rod',.44,7.,(3.6,0,0),KROM,MAK,'X',32,p);w=sil('pabuc',.88,.45,(.02,0,0),CLK,MAK,'X',32,p);JK.append(p);TUM.append(p)
boruk('govde_ic',8.9,RM-.45,-13.6,-12.9,GRI,ust=M)
# vidalı konveyör: önden açık boru, içinde dönen helis
VA,VB=Vector((-5.7,0,-7.4)),Vector((-28.5,0,-1.));vd=VB-VA;VL=vd.length;VK=nes('vk',None,MAK,None,M,VA);VK.rotation_mode='QUATERNION';VK.rotation_quaternion=vd.to_track_quat('X','Z')
boruk('oluk',1.5,1.72,.3,VL,TUR,1.15,2*PI-1.15,48,VK);[boruk('klp',1.45,1.95,x-.2,x+.2,GRI,1.1,2*PI-1.1,40,VK) for x in(1.,9.5,14.5,19,VL-.4)]
v=[];f=[];m=520;HV=nes('hv',None,MAK,None,VK);TUM.append(HV)
for i in range(m):
    t=2*PI*i/26;x=.4+(VL-.8)*i/(m-1)
    for s in(-.09,.09):v+=[(x+s,.3*math.cos(t),.3*math.sin(t)),(x+s,1.38*math.cos(t),1.38*math.sin(t))]
for i in range(m-1):a,b=4*i,4*i+4;f+=[(a,b,b+1,a+1),(a+2,a+3,b+3,b+2),(a+1,b+1,b+3,a+3)]
nes('helis',ag('helis',v,f,duzgun=True),MAK,CLK,HV);sil('hmil',.32,VL-.4,(VL/2,0,0),CLK,MAK,'X',24,HV);HAD=(VL-.8)/((m-1)/26)
HAM=[];HTM=duz('hafriyat',(.17,.1,.055),.95,doku=(3,.8,.2));HTK=[kaya_('ht%d'%i,1,HTM,.1,20+i) for i in range(4)]
for i in range(56):o=nes('ham',HTK[i%4],MAK,None,VK);o.scale=(random.uniform(.34,.55),)*3;HAM.append((o,i/56,random.uniform(-.5,.5),random.uniform(-.75,-.3)));TUM.append(o)
# bant ve taşıma
kut('bantg',(60,3.2,.5),(-58.5,0,-3.9),GRI,MAK,.08,M);kut('bant',(60,2.7,.16),(-58.5,0,-3.54),LAS,MAK,.05,M);[kut('bay',(.4,.4,3.8),(-30-i*9,s*1.4,-6.05),GRI,MAK,.05,M) for i in range(6) for s in(-1,1)]
BH=[]
for i in range(70):o=nes('bh',HTK[i%4],MAK,None,M);o.scale=(random.uniform(.35,.8),)*3;BH.append((o,i/70,random.uniform(-.75,.75)));TUM.append(o)
kut('platform',(9.,5.5,.3),(-33.5,0,-7.9),GRI,MAK,.05,M)
for i,(y,z) in enumerate(((3.4,6.9),(4.1,6.5),(4.7,6.))):cizgi('kablo',[(-27.2,y,z),(-90,y,z)],.2,(SYH,MVK,TUR)[i],MAK).parent=M
# beton halkalar: önü açık (kesit), dünya koordinatında durur
A0,A1=1.02,2*PI-.92;SG=5;DA=(A1-A0)/SG;R0,R1=8.2,9.42
HAL=[]
for k in range(-22,8):
    G=nes('halka',None,FRM,None,None,(5.*k,0,0))
    for s in range(SG):o=boruk('sg%d'%s,R0,R1,-4.93,-.03,BET,A0+DA*s+.006,A0+DA*(s+1)-.006,24,G,FRM,.09);HAL.append((o,k,s)) if k==0 else None
    if k%2:o=kut('tl',(2.2,.35,.35),(-2.5,5.1,5.9),isik('tl%d'%k,(1.,.86,.66),26.),FRM,.08,G)
    G['k']=k
HG=[o for o in FRM.objects if o.name.startswith('halka')];TUM+=[o for o,_,_ in HAL]
KOL=nes('erek',None,MAK,None,M,(-25.9,0,0));TUM.append(KOL);boruk('eryatak',5.2,6.4,-26.4,-25.4,TUR,ust=M);KT=kut('kolu',(1.,1.6,1.6),(0,0,0),TUR,MAK,.12,KOL);TUM.append(KT);KP2=kut('tutma',(5.4,2.2,.5),(0,0,0),SYH,MAK,.12,KOL);TUM.append(KP2)
for x,y,z,e in((-9,-1.5,8.2,800),(-17,-2,6.6,1200),(-24,-1,5.5,1000),(-20,-4,-6.2,500)):l=bpy.data.lights.new('il','POINT');l.energy=e;l.color=(1.,.9,.76);l.shadow_soft_size=.7;o=bpy.data.objects.new('il',l);MAK.objects.link(o);o.parent=M;o.location=(x,y,z)
# kopan parçalar
PAR=[]
for i in range(230):
    r=random.choice((.1,.14,.2,.2,.3,.42));o=nes('par',(TASK+HTK)[i%13],FRM);o.scale=(r,)*3;PAR.append((o,random.random(),random.uniform(.9,1.7),random.Random(i)));TUM.append(o)
# ışık
def gok():
    n=N('gok');z=n('SeparateXYZ',{0:n('NewGeometry').outputs['Position']}).outputs[2];return n.bag(Base_Color=(0.,0.,0.),Specular_IOR_Level=0.,Emission_Color=n.mix(n.ara(z,30,150,0,1),(.95,.5,.24),(.1,.2,.42)),Emission_Strength=.45)
nes('gok',ag('gok',[(-500,200,-20),(500,200,-20),(500,200,340),(-500,200,340)],[(0,1,2,3)]),FRM,gok())
AN=alan(FRM,(-60,-95,80),(0,0,0),170000,30,30,(1.,.86,.7));DL=alan(FRM,(90,-70,20),(0,0,-4),36000,40,50,(.68,.82,1.));TK=alan(FRM,(0,-60,-50),(0,0,-10),9000,90,20,(1,.9,.78));ALT_=alan(FRM,(0,60,120),(0,20,YUST),120000,120,30,(1.,.7,.45));TUM+=[AN,DL,TK,ALT_]
KES=[(0,4.2,'on'),(4.2,9.,'kesit'),(9.,13.9,'ic'),(13.9,16.7,'itme'),(16.7,21,'son')]
DN=1.35 # kafa hızı
def seg(o,s,t): # yeni halkanın dilimi: alttan alınır, döner, yerine oturur
    a=10.75+s*.5+.25*(s==4);u=ss(a,a+.42,t);v=ss(a+.34,a+.72,t);orta=A0+DA*(s+.5);bas=3*PI/2;w=lerp(bas-orta,0,u);ic=lerp(-1.9,0,v);w-=ic*.12
    y,z=-math.cos(orta)*ic,math.sin(orta)*ic;o.rotation_euler=(-w,0,0);c,q=math.cos(-w),math.sin(-w);o.location=(0,y*c-z*q,y*q+z*c);return a,u,v,orta+w,ic
def poz(t,sh):
    x=X(t);T=T0[0];M.location=(x,0,0);K.rotation_euler=(t*DN,0,0);DS.rotation_euler=(t*DN,0,0)
    for v,f in V0:v.default_value=f(T)
    for o,xs,ic in TAS:o.hide_render=ic and xs<X(T)+.4
    for G in HG:goster(G,5.*G['k']-X(T)<=-19.9 if not(G['k']==0) else X(T)>=20)
    yeni=x-0. # yeni halka (k=0) önü dünyada x=0
    ac=None
    for o,k,s in HAL:
        a,u,v,w,ic=seg(o,s,t);o.hide_render=T<a-.02 or X(T)<20
        if a<=t:ac=(w,ic,s)
    p=-25. if t<10.05 else lerp(-25,-19.95,ss(10.05,10.7,t)) if t<14 else max(-25.,-19.95-(x-20));[setattr(q,'location',(p+.25,q.location.y,q.location.z)) for q in JK]
    if ac is None or t>13.75:w,r=3*PI/2,6.3
    else:w,r=ac[0],R0+ac[1]
    if ac and ac[2]==4 and t>13.75:b=ss(13.75,14.2,t);w=lerp(A0+DA*4.5,3*PI/2,b);r=lerp(R0,6.3,ss(13.75,13.95,t))
    KOL.rotation_euler=(-w+PI/2,0,0) if False else (PI/2-w,0,0);KT.location=(0,0,r-.9);KP2.location=(2.9,0,r-.32)
    fz=-t*4.2;HV.rotation_euler=(fz,0,0);il=t*4.2/(2*PI)*HAD
    for o,f0,yy,zz in HAM:
        c0=math.floor(f0+T*4.2/(2*PI)*HAD/(VL-1));q=f0+il/(VL-1)-c0;o.location=(.5+q*(VL-1),yy,zz);o.rotation_euler=(q*30,q*21,0)
    for o,f0,yy in BH:
        c0=math.floor(f0+T*5/58);q=f0+t*5/58-c0;o.location=(-29-q*58,yy,-3.2);o.rotation_euler=(f0*50,f0*31,0)
    dur=10.<T<14.05
    for i,(o,f0,om,rr) in enumerate(PAR):
        c=math.floor(T/om+f0);td=t-(c-f0)*om;Tb=max(0,(c-f0)*om);r=random.Random(i*977+c);z0=r.uniform(-9.6,9.6);d=2*z0/10;b=X(Tb)+r.uniform(-.2,1.2);vy=-r.uniform(1.5,9);vz=r.uniform(-1,6);vx=r.uniform(-1,5);o.location=(b+vx*td,-.5-r.uniform(0,.8)+vy*td,z0+vz*td-19*td*td);k=r.uniform(3,14);o.rotation_euler=(td*k,td*k*.7,c);o.hide_render=10.<Tb<14.02
    AN.location=(x-60,-95,80);DL.location=(x+90,-70,20);TK.location=(x,-60,-50);ALT_.location=(x,60,120)
    if sh=='on':u=ss(-1,5.2,t);bak((x-1.5,-1.5,lerp(1.,.5,u)),lerp(37,54,u),lerp(-33,-52,u),lerp(6,13,u),40,.009,4)
    elif sh=='kesit':u=(t-4.2)/4.8;bak((x-lerp(9,13,u),0,lerp(6,5,u)),lerp(118,100,u),lerp(-80,-92,u),lerp(9,7,u),42,.004)
    elif sh=='ic':u=(t-9)/4.9;bak((x-lerp(14.5,19,ss(.25,1,u)),-1,lerp(.5,0,u)),lerp(74,55,u),lerp(-90,-103,u),lerp(8,12,u),40,.005,3)
    elif sh=='itme':u=(t-13.9)/2.8;bak((x-19,-3,lerp(-1,1.,u)),lerp(47,54,u),lerp(-122,-108,u),lerp(15,10,u),40,.007,3)
    else:u=(t-16.7)/3.3;bak((x-lerp(4,7,u),0,lerp(2,8,u)),lerp(66,124,ss(-.2,1.1,u)),lerp(-46,-60,u),lerp(6,11,u),42,.005)
grupla('kafa',K);grupla('disli',DS);grupla('vida',HV);grupla('kol',KOL);grupla('jak',*JK)
for o in MAK.objects:
    a=o.name.split('.')[0]
    if a in('motor','kapak','kutucuk'):o['grup']='motor'
    elif a in('kovan','bas','bilezik'):o['grup']='kovan'
    elif a=='oluk':o['grup']='oluk'
    elif a=='perde':o['grup']='perde'
for o,_,s in HAL:o['grup']='yeni%d'%s
basla(poz,lambda t:next(a for x,y,a in KES if x<=t<y),[('jak','kovan'),('vida','oluk'),('kol','oluk'),('kol','vida')]+[('kol','yeni%d'%s) for s in range(5)])
