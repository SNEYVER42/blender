# karton kutu: tabaka → kesim → katlama → tesbih → kapak. tip: siyah | beyaz
from ortak import *
from desen import KAPAK,ALT,boy
def baski(par):
    n=N('baski_'+par);a=n('TexImage',interpolation='Cubic');a.image=res(f'{TIP}_{par}.png');g=n('TexImage',interpolation='Cubic');g.image=res(f'{TIP}_{par}_altin.png',True)
    lif=n.gur(55,5);k=n.ara(g.outputs[0],.35,.65,0,1);h=n.mt('ADD',n.mt('MULTIPLY',lif,.16),n.mt('MULTIPLY',k,.5))
    return n.bag(Base_Color=n.mix(k,a.outputs[0],(.93,.58,.2)),Metallic=k,Roughness=n.mix(k,(.5,)*3,(.2,)*3),Specular_IOR_Level=.22,Normal=n.kab(h,.35,.02,invert=False))
MB={'kapak':baski('kapak'),'alt':baski('alt')};KRT=duz('karton',(.74,.7,.62),.75,doku=(30,.2,.02));IC=duz('ic',(.012,.012,.014) if SY else (.8,.77,.7),.6)
KEN=duz('kenar',(.02,.019,.02) if SY else (.7,.67,.6),.7);KAD=kadife('kadife',(.012,.012,.016) if SY else (.02,.02,.024));CEL=celik('celik',(.6,.61,.63),.24);KROM=celik('krom',(.8,.81,.83),.09);GOV=duz('govde',(.045,.075,.095),.35,doku=(60,.12,.01),Coat_Weight=.4,Coat_Roughness=.15);KOY=duz('koyu',(.02,.021,.023),.5);LAS=duz('lastik',(.018,.018,.019),.6);SUN=duz('sunger',(.75,.2,.04),.8,doku=(18,.5,.05));SAR=duz('sari',(.85,.5,.02),.4)
n=N('bant');v=n('TexCoord').outputs['Object'];BANT=n.bag(Base_Color=(.012,.05,.042),Roughness=.55,Normal=n.kab(n('TexChecker',{'Vector':v,'Scale':3.}).outputs[1],.12,.02))
# --- katlanan karton: dış yüz -z, iç yüz +z; duvarlar +z'ye katlanır ---
TW=1.5
def anahat(k):
    L,W,H=k;x,y=L/2,W/2;return[(-x,-y-H),(x,-y-H),(x+TW,-y-H+.35),(x+TW,-y-.18),(x,-y-.04),(x+H,-y+.03),(x+H,y-.03),(x,y+.04),(x+TW,y+.18),(x+TW,y+H-.35),(x,y+H),(-x,y+H),(-x-TW,y+H-.35),(-x-TW,y+.18),(-x,y+.04),(-x-H,y-.03),(-x-H,-y+.03),(-x,-y-.04),(-x-TW,-y-.18),(-x-TW,-y-H+.35)]
class Karton:
    def __init__(s,par,k):
        s.k=k;L,W,H=k;A,B=boy(k);x,y=L/2,W/2;s.kok=nes(par,None,KUT);mt=(MB[par],IC,KEN)
        def yuz(ad,P,ust,yer): # P: açık karton düzleminde köşeler (saat yönü tersi)
            n=len(P);v=[(a-yer[0],b-yer[1],0) for a,b in P]+[(a-yer[0],b-yer[1],-TH) for a,b in P];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
            uv=[(a/A+.5,.5-b/B) for a,b in P]*2;me=ag(par+ad,v,f,uv,[1,0]+[2]*n);[me.materials.append(m) for m in mt];return me
        def men(ust,P0,P1,yer): # kıvrım yerindeki yuvarlak sırt
            a,b=Vector((*P0,0)),Vector((*P1,0));d=(b-a).normalized();q=Vector((-d.y,d.x,0));v=[];uv=[];f=[];m=14
            for p in(a,b):
                for i in range(m):t=2*PI*i/m;c=p+(q*math.cos(t)+Vector((0,0,1))*math.sin(t))*TH;v.append((c.x-yer[0],c.y-yer[1],c.z));uv.append((p.x/A+.5,.5-p.y/B))
            f=[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)];me=ag(par+'men',v,f,uv,[0 if i>=m/2 else 1 for i in range(m)],True);[me.materials.append(o) for o in mt];return nes(par+'men',me,KUT,None,ust)
        s.taban=nes(par+'taban',yuz('t',[(-x,-y),(x,-y),(x,y),(-x,y)],None,(0,0)),KUT,None,s.kok);s.u,s.b,s.d=[],[],[]
        for i in(-1,1):
            Y=i*y;P=[(-x,Y),(x,Y),(x,Y+i*H),(-x,Y+i*H)];P=P if i>0 else P[::-1];o=nes(par+'uz',yuz('u',P,None,(0,Y)),KUT,None,s.kok,(0,Y,0));s.u.append((o,i*PI/2));men(s.kok,(-x,Y),(x,Y),(0,0))
            for j in(-1,1):
                X=j*(x-TH*1.5);P=[(X,Y+i*.1),(X+j*TW,Y+i*.25),(X+j*TW,Y+i*(H-.35)),(X,Y+i*(H-.04))];P=P if i*j>0 else P[::-1];q=nes(par+'dil',yuz('d',P,None,(X,Y)),KUT,None,o,(X,0,0));s.d.append((q,-j*PI/2))
        for j in(-1,1):
            X=j*x;P=[(X,-y),(X+j*H,-y+.03),(X+j*H,y-.03),(X,y)];P=P if j>0 else P[::-1];o=nes(par+'kisa',yuz('k',P,None,(X,0)),KUT,None,s.kok,(X,0,0));s.b.append((o,-j*PI/2));men(s.kok,(X,-y),(X,y),(0,0))
        TUM.extend([s.kok]+[o for o,_ in s.u+s.b+s.d])
    def kat(s,u1,u2,d,b1,b2):
        for (o,a),u in zip(s.u,(u1,u2)):o.rotation_euler=(a*u,0,0)
        for o,a in s.d:o.rotation_euler=(0,a*d,0)
        for (o,a),u in zip(s.b,(b1,b2)):o.rotation_euler=(0,a*u,0)
KP,AL=Karton('kapak',KAPAK),Karton('alt',ALT)
YTK=kut('yatak',(ALT[0]-.35,ALT[1]-.35,.55),(0,0,.3),KAD,KUT,.16);TUM.append(YTK)
# --- makine: +y'den gelir, kameraya (-y) doğru çıkar ---
TY,TXA=(33.5,20.6),(0,0);YK,YA=4.7,-4.9 # tabakada kapak ve alt parçanın yeri
def iki(par,k,yy):return[(x,-y+yy) for x,y in anahat(k)]
def duzlem(ad,dis,del_,kal,mt,c,uv=False):
    k=bpy.data.curves.new(ad,'CURVE');k.dimensions='2D';k.fill_mode='BOTH';k.extrude=kal/2;k.materials.append(mt)
    for P in[dis]+del_:s=k.splines.new('POLY');s.points.add(len(P)-1);s.points.foreach_set('co',np.c_[np.array(P),np.zeros(len(P)),np.ones(len(P))].ravel());s.use_cyclic_u=True
    return nes(ad,k,c)
a,b=TY[0]/2,TY[1]/2;DIS=[(-a,-b),(a,-b),(a,b),(-a,b)];AN=[iki('kapak',KAPAK,YK),iki('alt',ALT,YA)]
FAZ=duzlem('fazlalik',DIS,AN,TH,KRT,MAK);TAB=nes('tabaka',None,MAK)
kut('tb',(TY[0],TY[1],TH),(0,0,-TH/2),KRT,MAK,.004,TAB)
for par,k,yy in(('kapak',KAPAK,YK),('alt',ALT,YA)): # basılmamış tabakada yalnız baskı görünür
    P=anahat(k);A,B=boy(k);me=ag('bs'+par,[(x,-y+yy,.004) for x,y in P],[tuple(range(len(P)))[::-1]],[(x/A+.5,.5-y/B) for x,y in P]);nes('bs',me,MAK,MB[par],TAB)
TUM+=[FAZ,TAB]
kut('masa',(40,24,5),(0,0,-2.62),CEL,MAK,.25);kut('kaide',(43,27,30),(0,0,-20.2),GOV,MAK,.8)
PL=nes('plaka',None,MAK);TUM.append(PL);kut('pl',(40,24,3.4),(0,0,3.6),CEL,MAK,.25,PL);kut('pl2',(41.5,25,4.5),(0,0,7.6),GOV,MAK,.6,PL);kut('kalip',(37,22.4,.9),(0,0,1.5),duz('kontra',(.42,.25,.11),.55,doku=(8,.2,.03)),MAK,.05,PL)
for A in AN: # kesim bıçağı + sünger
    k=bpy.data.curves.new('bicak','CURVE');k.dimensions='2D';k.fill_mode='NONE';k.extrude=.55;k.materials.append(KROM);s=k.splines.new('POLY');s.points.add(len(A)-1);s.points.foreach_set('co',np.c_[np.array(A),np.zeros(len(A)),np.ones(len(A))].ravel());s.use_cyclic_u=True;nes('bicak',k,MAK,None,PL,(0,0,.56))
for yy,k in((YK,KAPAK),(YA,ALT)):
    for x in np.arange(-10,11,5):kut('sun',(3.2,k[1]*.55,.75),(float(x),yy,.72),SUN,MAK,.12,PL)
for x in(-19.2,19.2):
    for y in(-10.6,10.6):sil('kolon',1.05,34,(x,y,8),KROM,MAK,'Z')
kut('ust',(45,27,7),(0,0,25),GOV,MAK,.8)
for x in(-22.6,22.6):kut('yan',(2.6,20,48),(x,3,3),GOV,MAK,.5)
for x in(-23.95,23.95):
    for z in(-6,4,14):sil('civ',.7,.5,(x,-3,z),KROM,MAK)
MER=[]
for z,r,mt,yon in((2.03,2.,LAS,1),(-2.08,2.,KROM,-1)):
    for y in(17.5,24.5):o=sil('merdane',r,37,(0,y,z),mt,MAK);MER.append((o,yon/r));sil('mil',.7,45,(0,y,z),KROM,MAK);TUM.append(o)
for y in(17.5,24.5):
    for x in(-19.6,19.6):kut('yatk',(1.6,3.6,8.6),(x,y,0),SAR if x<0 else GOV,MAK,.3)
kut('giris',(37,40,1),(0,48,-.6),CEL,MAK,.2);kut('bnt',(37.5,70,.5),(0,-48.2,-.34),BANT,MAK,.1);sil('bs1',1.4,37.5,(0,-13.6,-1.5),KROM,MAK)
for x in(-19.6,19.6):kut('ray',(1.4,70,3.2),(x,-48.2,-.5),CEL,MAK,.25)
kut('zemin',(400,400,1),(0,0,-36),duz('zem',(.05,.052,.055),.3,doku=(1.5,.1,.1)),MAK);kut('duvar',(400,1,200),(0,95,40),duz('dv',(.03,.036,.042),.8),MAK)
fon((.33,.25,.18) if SY else (.085,.135,.13))
alan(MAK,(-40,-40,46),(0,-6,0),52000,20,30,(1,.93,.84));alan(MAK,(46,-30,24),(0,0,2),24000,8,34,(.72,.87,1));alan(MAK,(0,40,40),(0,10,0),30000,40,6,(1,.85,.65))
for x in(-34,34):alan(MAK,(x,80,30),(0,0,0),30000,3,46,(.6,.82,1))
KESIT=[(0,2,'yakin'),(2,3.4,'giris'),(3.4,5,'makine'),(5,7,'bant'),(7,20,'kur')]
kes=lambda t:next(a for x,y,a in KESIT if x<=t<y or y==20)
HK=boy(KAPAK);kz=ALT[2]+.09
K_KUR=ari((7,0,1,8,86,-46,30,41),(10.6,0,2,7,74,-36,33,41),(12,0,2.5,3,60,-34,38,40),(14.6,0,1,2,52,-31,45,39),(16.4,0,.5,2.6,56,-35,31,39),(18.2,0,0,2,56,-40,39,38),(20,0,0,2,55,-42,45,38))
def otur(kapali):
    AL.kat(1,1,1,1,1);AL.kok.location=(0,0,TH);AL.kok.rotation_euler=(0,0,0);KP.kat(1,1,1,1,1);KP.kok.location=(0,0,kz+TH);KP.kok.rotation_euler=(PI,0,0);YTK.location=(0,0,TH+.3)
def poz(t,sh):
    for o in(FAZ,TAB):o.hide_render=True
    AL.kok.rotation_euler=(PI,0,0);KP.kok.rotation_euler=(PI,0,0);gor=lambda c,v:setattr(c,'hide_render',not v)
    gor(MAK,sh in('giris','makine','bant'));gor(STU,sh in('yakin','kur'));gor(KUT,True);ic=sh=='kur';YTK.hide_render=not ic
    for o in[IPL,IPK]+[o for o,_,_ in YAT]:o.hide_render=not(ic and t>11.9)
    SUP.location=(0,0,14)
    if sh=='yakin':
        otur(1);u=t/2;bak((10.2-1.6*u,-1.9,2.1),15.5-1.2*u,-38-7*u,21,33,.02);kart((0,0,0,0,-42,21));SUP.location=(lerp(19,4,ss(.05,1.95,t)),-3,9);SUP.rotation_euler=(-.25,0,0)
    elif sh in('giris','makine'):
        y=42-31*(t-2)/1.4 if t<3.4 else lerp(3,0,ss(3.2,3.6,t));kp=lerp(9.5,0,ss(3.5,4.15,t))+9.5*ss(4.3,5.2,t);PL.location=(0,0,kp);once=t<4.22
        for o,h in MER:o.rotation_euler=(-(33-y)*h,0,0)
        TAB.location=(0,y,0);TAB.hide_render=not once;FAZ.location=(0,0,-TH/2);FAZ.hide_render=once
        for P,yy in((KP,YK),(AL,YA)):P.kok.location=(0,yy,-TH);P.kat(0,0,0,0,0)
        for o in KUT.objects:
            if o.type=='MESH' and o.name.startswith(('kapak','alt')):o.hide_render=once
        a=(t-2)/1.4;b=(t-3.4)/1.6;bak((1,22,1.5),lerp(60,54,a),lerp(52,58,a),lerp(25,22,a),40,.012,4) if sh=='giris' else bak((0,-3,3.5),lerp(88,78,b),lerp(-119,-113,b),lerp(17,20,b),42,.008,8)
    elif sh=='bant':
        y=lerp(-13,-40,(t-5)/2);PL.location=(0,0,9.5);r=ss(5.35,6.9,t);FAZ.hide_render=False;FAZ.location=(0,lerp(y,-13,ss(5,5.9,t)),-TH/2+.02+r*5);FAZ.rotation_euler=(-.12*r,0,0)
        for P,yy in((KP,YK),(AL,YA)):P.kok.location=(0,y+yy,-TH);P.kat(0,0,0,0,0)
        b=(t-5)/2;bak((0,y*.8-3,1),lerp(82,74,b),lerp(-62,-55,b),lerp(33,38,b),41,.008)
    else:
        # iki parça havada döner ve katlanır; alt parça masaya, kapak arkaya
        d=ss(7.1,8.5,t);iner=ss(10.6,11.8,t);sal=1-ss(10.4,11.8,t)
        AL.kok.location=(0,lerp(-4.2,0,ss(9.4,11.8,t)),lerp(lerp(6.6,7.2,d),TH,iner)+.18*math.sin(t*1.7)*sal);AL.kok.rotation_euler=(PI*(1-d)+.05*math.sin(t*1.3)*sal,.05*math.sin(t*1.1+1)*sal,.06*math.sin(t*.8)*sal)
        AL.kat(ss(8.3,9.1,t),ss(8.55,9.35,t),ss(9.05,9.7,t),ss(9.6,10.3,t),ss(9.75,10.45,t))
        KP.kat(ss(8.6,9.4,t),ss(8.85,9.65,t),ss(9.35,10,t),ss(9.9,10.6,t),ss(10.05,10.75,t))
        g=ss(14.7,16,t);ini=ss(15.7,17,t);aca=1-ss(14.9,16.4,t);yer=ss(10.7,12.1,t)
        KP.kok.location=(0,lerp(lerp(5.8,8.6,yer),0,g),lerp(lerp(lerp(10.5,11.2,d),4.6,yer)+3.4*math.sin(PI*ss(14.7,17,t))*.9,kz+TH,ini)+.18*math.sin(t*1.5+2)*(1-ss(14.8,16.4,t)));KP.kok.rotation_euler=(PI+.45*yer*aca+.05*math.sin(t*1.2+2)*sal,.04*math.sin(t+.5)*sal,0)
        YTK.location=(0,0,TH+.3+13*(1-ss(11.7,12.9,t)));YTK.hide_render=t<11.65
        tesbih(TH+.02+17*(1-ss(12.4,14.5,t)),1-ss(12.9,14.7,t),t)
        SUP.location=(lerp(-26,26,ss(17.6,19.8,t)),-3,11);SUP.rotation_euler=(-.2,0,0);k=K_KUR(t);bak(k[:3],*k[3:],.009);kart(k)
basla(poz,kes)
