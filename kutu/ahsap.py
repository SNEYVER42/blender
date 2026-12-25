# lazer kesim ahşap kutu: lazer kontrplağı keser → parçalar levhadan çıkar → geçmeli birleşir → tesbih → kapak
from ortak import *
from desen import AHS
L,W=AHS;HB,T=4.,.4
# ===== kontrplak: yüzeyde huş damarı, kesilen kenarda yanık =====
def kontr(ad,uv,iz=None): # damar levha koordinatından gelir: parça ve kalan levha aynı deseni taşır
    n=N(ad);tc=n('TexCoord');v=tc.outputs['UV' if uv else 'Object'];p=n('Mapping',{'Vector':v,'Scale':(.09,1.15,1.)}).outputs[0]
    g=n('TexNoise',{'Vector':p,'Scale':1.5,'Detail':9.,'Distortion':.9}).outputs[0];i=n('TexNoise',{'Vector':n('Mapping',{'Vector':v,'Scale':(.5,14.,1.)}).outputs[0],'Scale':2.,'Detail':4.}).outputs[0]
    c=n.mix(n.ara(g,.32,.68,0,1),(.5,.33,.175),(.74,.56,.355));c=n.mix(n.mt('MULTIPLY',n.ara(i,.52,.75,0,1),.3),c,(.36,.21,.1));h=n.mt('MULTIPLY',i,.4);rg=.58
    if iz:
        o=n('SeparateXYZ',{0:tc.outputs['Object']});q=n('CombineXYZ',{0:n.ara(o.outputs[0],-L/2,L/2,0,1),1:n.ara(o.outputs[1],-W/2,W/2,0,1)}).outputs[0]
        t=n('TexImage',{'Vector':q},interpolation='Cubic');t.image=res(iz,True);m=t.outputs[0];c=n.mix(m,c,n.mix(n.ara(g,.3,.7,0,1),(.035,.015,.007),(.085,.036,.014)));h=n.mt('SUBTRACT',h,n.mt('MULTIPLY',m,1.6))
    return n.bag(Base_Color=c,Roughness=rg,Specular_IOR_Level=.3,Normal=n.kab(h,.45,.03))
n=N('yanik');o=n('SeparateXYZ',{0:n('TexCoord').outputs['Object']}).outputs[2];kt=n.mt('SINE',n.mt('MULTIPLY',o,31.));YAN=n.bag(Base_Color=n.mix(n.ara(n.gur(2.2,5),.3,.72,0,1),n.mix(n.ara(kt,-.3,.3,0,1),(.05,.02,.009),(.1,.043,.018)),(.21,.105,.045)),Roughness=.72,Normal=n.kab(n.gur(16,4),.3,.02))
YUZ,KPY,LVH=kontr('yuz',True),kontr('kapakyuz',True,'ahsap_kapak_iz.png'),kontr('levha',False);KRF=duz('kerf',(.03,.012,.005),.85)
# ===== parmak geçme: her kenar n dişe bölünür, cek=0 çift dişler / cek=1 tek dişler T kadar içeride =====
def der(e,i):return 0. if e is None or i%2!=e[1] else T
def cevre(a,b,E): # E: alt, sağ, üst, sol kenar → (diş sayısı, içeride kalan) ya da None
    P=[];K=[((-a/2,-b/2),(1,0),(0,1),a),((a/2,-b/2),(0,1),(-1,0),b),((a/2,b/2),(-1,0),(0,-1),a),((-a/2,b/2),(0,-1),(1,0),b)]
    for k,((x,y),d,c,u) in enumerate(K):
        e=E[k];m=e[0] if e else 1;on,so=E[k-1],E[(k+1)%4];bas=der(on,(on[0] if on else 1)-1);son=der(so,0)
        for i in range(m):
            s0=bas if i==0 else i*u/m;s1=u-son if i==m-1 else (i+1)*u/m;h=der(e,i)
            for s in((s0,s1) if i==0 or der(e,i-1)!=h else (s1,)):P.append((x+d[0]*s+c[0]*h,y+d[1]*s+c[1]*h))
    Q=[]
    for p in P:
        if not Q or math.dist(p,Q[-1])>1e-4:Q.append(p)
    return Q[:-1] if math.dist(Q[0],Q[-1])<1e-4 else Q
NX,NY,NZ=13,5,5
SEK={'on':(L,HB,[(NX,1),(NZ,1),None,(NZ,1)],(0,-10.5)),'arka':(L,HB,[(NX,1),(NZ,1),None,(NZ,1)],(0,-5.2)),'taban':(L,W,[(NX,0),(NY,0),(NX,0),(NY,0)],(0,1.)),
 'sag':(W,HB,[(NY,1),(NZ,0),None,(NZ,0)],(6.5,-15.8)),'sol':(W,HB,[(NY,1),(NZ,0),None,(NZ,0)],(-6.5,-15.8)),'kapak':(L,W,[None]*4,(0,14.6)),'ic':(L-2*T-.16,W-2*T-.16,[None]*4,(0,7.8))}
def alan2(P):return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1])))/2
CEV={k:cevre(*v[:3]) for k,v in SEK.items()}
# birleşince boşluk ya da çakışma kalmasın: dişli beş parçanın hacmi = kutu kabuğu
assert abs(sum(alan2(CEV[k]) for k in('on','arka','taban','sag','sol'))*T-(L*W*HB-(L-2*T)*(W-2*T)*(HB-T)))<1e-3
PR={}
for k,(a,b,_,(cx,cy)) in SEK.items():
    P=CEV[k];m=len(P);v=[(x,y,T/2) for x,y in P]+[(x,y,-T/2) for x,y in P];me=ag(k,v,[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(i,i+m,(i+1)%m+m,(i+1)%m) for i in range(m)],[(x+cx,y+cy) for x,y in P]*2,[0,0]+[1]*m)
    me.materials.append(KPY if k=='kapak' else YUZ);me.materials.append(YAN);o=nes(k,me,KUT);o.rotation_mode='QUATERNION';PR[k]=o;TUM.append(o)
Mq=lambda *K:Matrix(K).transposed().to_quaternion()
YON={'on':Mq((1,0,0),(0,0,1),(0,-1,0)),'arka':Mq((-1,0,0),(0,0,1),(0,1,0)),'sag':Mq((0,1,0),(0,0,1),(1,0,0)),'sol':Mq((0,-1,0),(0,0,1),(-1,0,0)),'taban':Quaternion(),'kapak':Quaternion(),'ic':Quaternion()}
Z0=.02;YER={'on':(0,-W/2+T/2,HB/2),'arka':(0,W/2-T/2,HB/2),'sag':(L/2-T/2,0,HB/2),'sol':(-L/2+T/2,0,HB/2),'taban':(0,0,T/2)}
ACI={'on':((0,-6.5,0),9.9),'arka':((0,0,8.5),9.5),'sag':((5.5,0,0),10.4),'sol':((-5.5,0,0),10.7),'taban':((0,0,0),0)}
PED=kut('ped',(L-2*T-.2,W-2*T-.2,.5),(0,0,0),kadife('kadife',(.32,.04,.03)),KUT,.12);TUM.append(PED)
# ===== CO2 lazer makinesi =====
LAC=duz('lacivert',(.018,.05,.16),.36,doku=(70,.07,.01),Coat_Weight=.4,Coat_Roughness=.15);ELK=celik('eloksal',(.05,.2,.75),.24);SAYD=N('hortum').bag(Base_Color=(.85,.88,.9),Roughness=.3,Transmission_Weight=.55,IOR=1.35);AMB=N('akrilik').bag(Base_Color=(1.,.42,.03),Roughness=.04,Transmission_Weight=1.,IOR=1.1)
SX,SY2=33,41;delikli('levha',dort(SX/2,SY2/2,0,-.4),[[(x+SEK[k][3][0],y+SEK[k][3][1]) for x,y in CEV[k]] for k in SEK],T,LVH,MAK,(0,0,-T/2))
dizi(kut('izgara',(.12,52,1.6),(-27,0,-T-.82),CEL,MAK,.02),37,(1.5,0,0));dizi(kut('izgara2',(56,.12,1.2),(0,-25,-T-1.05),SYH,MAK,.02),11,(0,5,0));kut('dip',(60,56,1),(0,0,-9),SYH,MAK)
for s in(-1,1):
    kut('yan',(7,66,16),(s*34.5,0,-3),LAC,MAK,.8);kut('yanserit',(1.,66,.5),(s*31.6,0,5.2),SAR,MAK,.1);kut('ray',(1.6,58,1.6),(s*29.3,0,3.4),ALU,MAK,.12);kut('raykizak',(.7,58,.5),(s*29.3,0,4.4),KROM,MAK,.08);kut('kayisy',(.12,58,.9),(s*28.2,0,3.4),LAS,MAK,.02)
kut('onkasa',(76,7,16),(0,-32.5,-3),LAC,MAK,.8);kut('onserit',(62,.6,.5),(0,-29.2,5.2),SAR,MAK,.1);kut('arkakasa',(76,7,40),(0,34.5,9),LAC,MAK,.8);kut('pencere',(46,.5,13),(0,30.7,16),AMB,MAK,.1);kut('pencerecer',(49,.3,16),(0,30.95,16),SYH,MAK,.2)
for x in(-19,-9.5,0,9.5,19):sil('v',.45,.4,(x,-32.5,5.2),KROM,MAK,'Z',6)
for i,mt in enumerate((KIR,SYH,SAR)):sil('dugme',1.1,1.2,(34.5,-16+i*4,5.6),mt,MAK,'Z',32)
GNT=nes('kopru',None,MAK);TUM.append(GNT);kut('kiris',(60,3.4,4.4),(0,5,6.6),SYH,MAK,.2,GNT);kut('kirisray',(57,.5,1.1),(0,3.05,7.4),KROM,MAK,.08,GNT);kut('kayis',(57,.14,.85),(0,2.75,5.5),LAS,MAK,.02,GNT);dizi(kut('dis',(.16,.12,.85),(-28.3,2.64,5.5),LAS,MAK,.02,GNT),142,(.4,0,0))
for s in(-1,1):kut('araba',(4.4,7,2.2),(s*29.3,4.2,5.6),ALU,MAK,.2,GNT);sil('kasnak',1.,1.1,(s*28.6,2.4,5.5),KROM,MAK,'Z',32,GNT)
KF=nes('kafa',None,MAK,None,GNT);TUM.append(KF);kut('sirt',(5.2,.8,6),(0,2.1,6.6),ALU,MAK,.15,KF);kut('govde',(3.6,3,4.6),(0,.2,7.),ELK,MAK,.3,KF);sil('tup',1.15,3.6,(0,0,3.6),KROM,MAK,'Z',48,KF);sil('bilezik',1.4,.7,(0,0,3.9),ELK,MAK,'Z',48,KF)
v=[];f=[];m=48
for r,z in((1.05,1.9),(1.05,1.5),(.28,.42),(.2,.36)):v+=[(r*math.cos(2*PI*i/m),r*math.sin(2*PI*i/m),z) for i in range(m)]
f=[(j*m+(i+1)%m,j*m+i,(j+1)*m+i,(j+1)*m+(i+1)%m) for j in range(3) for i in range(m)]+[tuple(range(4*m-1,3*m-1,-1))];nes('meme',ag('meme',v,f,duzgun=True),MAK,PIRN:=celik('pirinc',(.95,.66,.25),.16),KF)
for x in(-1.2,1.2):
    for z in(5.5,8.5):sil('vk',.28,.25,(x,-1.38,z),KROM,MAK,'Y',6,KF)
kut('lens',(2.2,.2,1.2),(0,-1.35,7.),SYH,MAK,.05,KF)
hr=cizgi('hortum',yol([(1.1,-.1,3.),(2.4,-.2,3.2),(3.2,.2,5.5),(3.,1.2,9.5),(1.6,3.,12.5),(-2.5,4.6,13.2),(-6.,5.,11.),(-6.6,5.,9.)],140)[0],.27,SAYD,MAK);hr.parent=KF
ISN=isik('isin',(.55,.75,1.),160.);IS=nes('isinkok',None,MAK,None,KF);sil('isin',.035,.45,(0,0,.18),ISN,MAK,'Z',12,IS)
bm=sil('nokta',.1,.05,(0,0,.02),isik('nokta',(.85,.92,1.),420.),MAK,'Z',20,IS);pl=bpy.data.lights.new('nl','POINT');pl.energy=900;pl.color=(.6,.78,1.);pl.shadow_soft_size=.12;PLO=bpy.data.objects.new('nl',pl);MAK.objects.link(PLO);PLO.parent=IS;PLO.location=(0,0,.25)
KVM=isik('kivilcim',(1.,.55,.15),60.);KV=[kut('kv',(.022,.022,.13),(0,0,0),KVM,MAK,.005) for _ in range(14)];TUM+=KV
def yolboy(P):P=np.array(P+P[:1]);return P,np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
KS={}
for k,(a,b,_,c) in SEK.items(): # kesik izi
    P=[(x+c[0],y+c[1],.004) for x,y in CEV[k]];KS[k]=cizgi('iz',P+P[:1],.034,KRF,MAK)
YP,YS=yolboy([(x+SEK['on'][3][0],y+SEK['on'][3][1]) for x,y in CEV['on']]);SON=YS[-1]
kes_s=lambda t:float(np.interp(t,(2,4.2,6.1),(4,23,SON)))
nk=lambda s:(float(np.interp(s,YS,YP[:,0])),float(np.interp(s,YS,YP[:,1])))
alan(MAK,(-46,-40,52),(0,-6,0),52000,22,30,(1,.96,.9));alan(MAK,(50,-10,44),(0,0,0),26000,14,36,(.84,.92,1));alan(MAK,(0,26,46),(0,4,0),17000,44,8,(1,.97,.92));alan(MAK,(-20,-26,14),(0,-10,0),2600,14,3,(1,.95,.86))
fon((.17,.2,.2));K=ari((8.5,0,1.5,3.6,74,-54,30,41),(11.2,0,1.5,3,68,-44,33,40),(12.6,0,2,2.6,66,-40,38,40),(15,0,1.8,2,62,-36,44,40),(17,0,0,2.4,66,-46,33,39),(20,0,0,2.2,67,-42,44,38))
def poz(t,sh):
    lz=sh in('lazer','levha')
    for c,v in((MAK,lz),(STU,not lz)):c.hide_render=not v
    for o in KUT.objects:o.hide_render=False
    ic=sh=='kur' and 12.4<t;PED.hide_render=lz or(sh=='kur' and t<11.55)
    for o in[IPL,IPK]+[o for o,_,_ in YAT]:o.hide_render=not(ic and t<17.3)
    if lz:
        s=kes_s(t);x,y=nk(s);ac=T0[0]<6.1;g=ss(6.15,6.9,t);GNT.location=(0,lerp(y,23,g),0);KF.location=(lerp(x,20,g),0,0);goster(IS,ac);PLO.hide_render=not ac;pl.energy=900*(.8+.2*math.sin(T0[0]*97))
        KS['on'].data.bevel_factor_end=s/SON;KS['on'].data.bevel_factor_mapping_end='SPLINE'
        for i,o in enumerate(KV):
            f=(t*3.1+i*.618)%1;a=i*2.4+math.floor(t*3.1+i*.618)*1.7;r=.15+f*(1.1+.6*math.sin(i*5));vz=1.9*f-2.3*f*f;o.location=(x+r*math.cos(a),y+r*math.sin(a),max(.03,vz));o.rotation_euler=(-math.sin(a)*(.4+f*2),math.cos(a)*(.4+f*2),0);o.hide_render=not ac or vz<.03
        for i,k in enumerate(('sag','sol','on','arka','taban','ic','kapak')):
            c=SEK[k][3];u=ss(6.7+i*.13,8.2+i*.13,t);o=PR[k];o.location=(*c,-T/2+u*(15-i*1.3));o.rotation_quaternion=Quaternion()
        if sh=='lazer':u=(t-2)/2.2;bak((x+.4,y+.5,1.1),lerp(17,21,u),lerp(-70,-56,u),lerp(24,31,u),40,.016)
        else:u=(t-4.2)/4.3;bak((0,lerp(-6.5,-2.5,ss(0,1,u)),lerp(1,4,u)),lerp(62,80,ss(0,.8,u)),lerp(-68,-80,u),lerp(42,50,u),40,.006)
        return
    son=sh=='yakin' or t>17
    for k,y in YER.items():
        d,b=ACI[k];u=1. if son else ss(b,b+1.1,t);o=PR[k];o.rotation_quaternion=YON[k];o.location=Vector(y)+Vector(d)*(1-u)+Vector((0,0,Z0))
    PED.location=(0,0,Z0+T+.26+11*(1-(1. if son else ss(11.6,12.6,t))))
    g=1. if son else ss(15,16.2,t);ini=1. if son else ss(15.9,17,t);yk=0 if son else 3.6*math.sin(PI*ss(15,17,t));y=lerp(10,0,g);z=lerp(4.6+.15*math.sin(t*1.4),HB+T/2,ini)+yk+Z0;ya=0. if son else .2*(1-ss(15.2,16.4,t))
    q=Euler((ya,0,0)).to_quaternion();PR['kapak'].location=(0,y,z);v=1. if son else ss(11.,12.1,t);PR['kapak'].rotation_quaternion=q;PR['ic'].rotation_quaternion=q;PR['ic'].location=Vector((0,y,z))+q@Vector((0,0,-T-3.4*(1-v)))
    if ic:tesbih(Z0+T+.51-.62+15*(1-ss(12.7,14.6,t)),1-ss(13.1,14.8,t),t)
    if sh=='yakin':u=t/2;bak((9.6-1.8*u,-W/2+.4,2.2),17-1.3*u,-36-8*u,24,33,.02);kart((0,0,0,0,-40,24));SUP.location=(lerp(19,3,ss(.05,1.95,t)),-6,9);SUP.rotation_euler=(-.4,0,0)
    else:k=K(t);bak(k[:3],*k[3:],.009);kart(k);SUP.location=(lerp(-26,26,ss(17.4,19.6,t)),-3,11);SUP.rotation_euler=(-.2,0,0)
for k,o in PR.items():grupla(k,o)
grupla('ped',PED);grupla('tesbih',*[o for o,_,_ in YAT]);grupla('kafa',GNT)
KESIT=[(0,2,'yakin'),(2,4.2,'lazer'),(4.2,8.5,'levha'),(8.5,21,'kur')]
basla(poz,lambda t:next(a for x,y,a in KESIT if x<=t<y),[('kapak','ic')])
