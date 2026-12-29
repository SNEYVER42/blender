# pimli kilit: yanlış anahtar dönmez → kesit → pimler → doğru anahtar → açılır. Tek kesintisiz çekim, 30 sn (900 kare)
# x: pimlerin yönü, z: anahtarın yönü, kesit yüzü y=0 (kamera -y'de). Kesme çizgisi x=KX
from ortak import *
for c in(MAK,STU,KUT):c.hide_render=True
TUM.clear();TUM.append(cam);sc.view_settings.exposure=.1;W.node_tree.nodes['Background'].inputs[1].default_value=.35;cd.clip_end=400
XC,RG=-1.6,2.3;KX=XC+RG;PZ=[1.6+1.5*i for i in range(5)];UC=8.9;BEK=-2.4;SL=1.5;YS=5.8
DOG=(-1.2,-1.7,-1.3,-2.,-1.5);YAN=(-.8,-2.05,-.78,-2.,-1.);PL=[KX-e for e in DOG];BLK=[abs(a-b)>.01 for a,b in zip(DOG,YAN)]
V0=[]
def deger(n,f):v=n('Value').outputs[0];V0.append((v,f));return v
# --- malzeme ---
GVD=duz('gvd',(.8,.42,.025),.3,doku=(60,.05,.01),Coat_Weight=.7,Coat_Roughness=.08);KST=duz('kst',(.7,.66,.58),.5,doku=(30,.12,.01));PIR=celik('pir',(.78,.5,.16),.24);PIRK=celik('pirk',(.88,.62,.25),.3);OYK=duz('oyk',(.17,.165,.16),.6);PLK=[duz('plk%d'%i,c,.35,Coat_Weight=.4) for i,c in enumerate(((.62,.025,.02),(.02,.4,.1)))]
def pimm(i,ust):
    n=N('pim%d%d'%(i,ust));k=deger(n,lambda t:BLK[i]*ss(11.5+.25*i,11.8+.25*i,t)*(1-ss(14.1,14.5,t)));y=deger(n,lambda t:ss(18+.4*i,18.3+.4*i,t)*(1-ss(22.5,23.,t)));p=deger(n,lambda t:.5*ss(7+.3*i,7.15+.3*i,t)*(1-ss(7.2+.3*i,7.6+.3*i,t)))
    r=n.mix(y,n.mix(k,(.75,.77,.8) if ust else (.03,.27,.75),(.9,.02,.01)),(.03,.75,.12))
    return n.bag(Base_Color=r,Metallic=n.mt('MULTIPLY',n.mt('SUBTRACT',1.,n.mt('ADD',k,y)),.9 if ust else .35),Roughness=.25,Emission_Color=r,Emission_Strength=n.mt('ADD',n.mt('MULTIPLY',n.mt('ADD',k,y),.3),p))
# --- kesme işlemleri ---
def pisir(o):
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me
def oy(o,*K,op='DIFFERENCE',sil_=True):
    for k in K:m=o.modifiers.new('b','BOOLEAN');m.object=k;m.operation=op;m.solver='EXACT'
    pisir(o)
    if sil_:[bpy.data.objects.remove(k) for k in K]
    return o
def yuzey(o,dis,kes,ic,disf): # yüzleri malzemeye ayır: kesit yüzü, oyuk içi, dış
    o.modifiers.new('u','TRIANGULATE');pisir(o);me=o.data;me.materials.clear();[me.materials.append(m) for m in(dis,kes,ic)]
    for p in me.polygons:p.material_index=1 if abs(p.center.y)<.004 and abs(p.normal.y)>.99 else 0 if disf(p) else 2;p.use_smooth=p.material_index!=1
    me.set_sharp_from_angle(angle=.33);return o
ck=lambda b,y:kut('ck',b,y,None,FRM,.001)
cs=lambda r,L,y,e:sil('cs',r,L,y,None,FRM,e,48)
def temiz(o):o.modifiers.clear();return o
def oyuklar():
    K=[cs(1.02,13.4,(-5.4,0,1.6+6.7),'Z'),cs(1.02,6.1,(5.4,0,8.9+3.05),'Z'),cs(2.15,1.4,(XC,0,10.3),'Z'),cs(.46,5.4,(2.2,0,10.3),'X')]+[cs(.54,5.4,(YS-2.7,0,z),'X') for z in PZ]
    return[temiz(k) for k in K+[cs(RG+.04,9.3,(XC,0,4.42),'Z')]]
def govde(on):
    P=[(sx*(7.6-1.8)+1.8*math.cos(a),7.25+sz*(7.25-1.8)+1.8*math.sin(a)) for sx,sz,a0 in((1,1,0),(-1,1,PI/2),(-1,-1,PI),(1,-1,1.5*PI)) for a in np.linspace(a0,a0+PI/2,12)];n=len(P)
    o=nes('govde',ag('g',[(x,-3.1,z) for x,z in P]+[(x,3.1,z) for x,z in P],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]),FRM);me=o.data
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    m=o.modifiers.new('p','BEVEL');m.width=.45;m.segments=5;m.limit_method='ANGLE';m.angle_limit=.9;pisir(o)
    [oy(o,k) for k in oyuklar()];oy(o,ck((40,20,60),(0,10 if on else -10,7)))
    def dis(p):x,y,z=p.center;a,b=abs(x)-5.8,abs(z-7.25)-5.45;return abs(y)>2.6 or math.hypot(max(a,0),max(b,0))+min(max(a,b),0)>1.76
    return yuzey(o,GVD,KST,OYK,dis)
def gobek(on): # yerel eksen: dönme ekseni x=0
    o=temiz(cs(RG,8.97,(0,0,4.485),'Z'));o.data.transform(Matrix.Rotation(PI/48,4,'Z')@o.matrix_basis);o.matrix_basis=Matrix();o.name='gobek'
    oy(o,ck((3.,.62,30),(-3.55-XC+1.5,0,4)))
    for z in PZ:oy(o,temiz(cs(.54,3.6,(-2.2-XC+1.8,0,z),'X')))
    oy(o,ck((40,20,60),(0,10 if on else -10,7)))
    return yuzey(o,PIR,PIRK,PIR,lambda p:True)
def torna(ad,P,mt,ust=None,n=40): # x ekseni çevresinde dönel gövde: P=(x,yarıçap)
    v=[(x,r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n)) for x,r in P for i in range(n)];m=len(P);f=[(a*n+i,a*n+(i+1)%n,a*n+n+(i+1)%n,a*n+n+i) for a in range(m-1) for i in range(n)]+[tuple(range(n))[::-1],tuple(range((m-1)*n,m*n))]
    me=ag(ad,v,f,duzgun=True);me.set_sharp_from_angle(angle=.5);return nes(ad,me,FRM,mt,ust)
# --- anahtar profili: s = uçtan uzaklık ---
def ken(E,s):
    if s<0 or s>9.05:return -9. if s<0 else -.7
    return min([-.7,-2.9+1.9*s]+[e+max(0,abs(s-(UC-z))-.22) for e,z in zip(E,PZ)])
UU=np.linspace(-.5,.5,41)
def uc(E,dz,i):return max([BEK]+[ken(E,UC+dz-PZ[i]-u)-.9*abs(u) for u in UU]) # pim ucunun değdiği yer
def anahtar(E,plk):
    S_=np.arange(0,9.06,.04);P=[(-3.1,UC),(-3.4,UC-.3),(-3.4,-.15),(-4.1,-.15),(-4.1,-1.),(-2.9,-1.6),(-2.9,-3.),(-.3,-3.),(-.3,-1.6),(.6,-1.),(.6,-.15)]+[(ken(E,s),UC-s) for s in S_[::-1]];n=len(P);k=nes('ankok',None,FRM,None,GOB)
    o=nes('anahtar',ag('an',[(x-XC,-.21,z) for x,z in P]+[(x-XC,.21,z) for x,z in P],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]),FRM,KROM,k)
    import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free()
    oy(o,ck((.3,.16,12),(-3.-XC,-.21,3.2)));o.modifiers.new('u','TRIANGULATE');pisir(o);m=o.modifiers.new('p','BEVEL');m.width=.035;m.segments=2;m.limit_method='ANGLE';m.harden_normals=True
    b=temiz(cs(3.1,1.05,(0,0,-5.),'Y'));m=b.modifiers.new('p','BEVEL');m.width=.3;m.segments=5;m.limit_method='ANGLE';pisir(b);oy(b,temiz(cs(.75,3,(0,0,-6.7),'Y')));b.data.polygons.foreach_set('use_smooth',[True]*len(b.data.polygons));b.data.set_sharp_from_angle(angle=.7);b.data.materials.clear();b.data.materials.append(plk);b.name='bas';b.parent=k
    TUM.append(k);return k
# --- parçalar ---
ARK=govde(False);ON=nes('onkok',None,FRM);ONG=govde(True);ONG.parent=ON;ONG.data.attributes.remove(ONG.data.attributes['custom_normal']);ONG.data.set_sharp_from_angle(angle=.33) # kesme işleminden kalan bozuk yüzey yönleri köşeyi karartıyordu
GOB=nes('gobkok',None,FRM,None,None,(XC,0,0));G2=gobek(False);G2.parent=GOB;GON=nes('gobon',None,FRM,None,ON,(XC,0,0));G3=gobek(True);G3.parent=GON
for x in(-6.3,6.3):
    for z in(1.3,13.2):sil('percin',.42,.3,(x,-3.14,z),KROM,FRM,'Y',32,ON)
A1,A2=anahtar(YAN,PLK[0]),anahtar(DOG,PLK[1]);PIM=[];SUR=[];YAY=[]
for i,z in enumerate(PZ):
    L=PL[i];PIM.append(torna('pim',[(0,.04),(.41,.46),(.47,.5),(L-.05,.5),(L-.01,.46)],pimm(i,0),GOB));SUR.append(torna('surucu',[(.01,.46),(.05,.5),(.45,.5),(.53,.4),(.97,.4),(1.05,.5),(SL-.05,.5),(SL,.46)],pimm(i,1)));P=[]
    for a in np.linspace(0,1,260):P.append((a,.36*math.cos(a*2*PI*8),.36*math.sin(a*2*PI*8)))
    v=[];f=[]
    for a in range(260): # yay: x yönünde ölçeklenir, tel kesiti ince
        for b in range(8):q=2*PI*b/8;c=P[a];r=.36+.06*math.cos(q);w=c[0]*2*PI*8;v.append((c[0]+.018*math.sin(q),r*math.cos(w),r*math.sin(w)))
    f=[(a*8+b,a*8+(b+1)%8,a*8+8+(b+1)%8,a*8+8+b) for a in range(259) for b in range(8)];YAY.append(nes('yay',ag('yay',v,f,duzgun=True),FRM,KROM))
TUM+=[ON,GOB,GON]+PIM+SUR+YAY
sil('sap',.5,1.,(0,0,9.4),PIR,FRM,'Z',32,GOB)
CA,CB=1.9,.9;KAM=nes('kam',ag('kam',[(CA*math.cos(a),CB*math.sin(a),z) for z in(9.85,10.75) for a in np.linspace(0,2*PI,64,False)],[tuple(range(64))[::-1],tuple(range(64,128))]+[(i,(i+1)%64,64+(i+1)%64,64+i) for i in range(64)]),FRM,PIR,GOB);m=KAM.modifiers.new('p','BEVEL');m.width=.06;m.segments=3;m.limit_method='ANGLE'
DIL=sil('dil',.4,4.68,(0,0,10.3),CEL,FRM,'X',40);TUM.append(DIL)
hz=17.3;HP_=[(0,0,z) for z in np.linspace(2.,hz,12)]+[(5.4-5.4*math.cos(a),0,hz+5.4*math.sin(a)) for a in np.linspace(0,PI,48)[1:]]+[(10.8,0,z) for z in np.linspace(hz,9.2,10)[1:]]
KOP=cizgi('kopru',HP_,.95,KROM,FRM);KOP.data.bevel_resolution=10;me=bpy.data.meshes.new_from_object(KOP.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(KOP);KOP=nes('kopru',me,FRM);oy(KOP,ck((.62+.6,3,1.2),(10.8-.95+.01,0,10.3)));KOP.data.materials.clear();KOP.data.materials.append(KROM);KOP.data.polygons.foreach_set('use_smooth',[True]*len(KOP.data.polygons));KOP.data.set_sharp_from_angle(angle=.6);TUM.append(KOP)
CZ=[kut('cz%d'%i,(.07,.03,8.4),(KX,-.66,4.9),isik('cz%d'%i,c,5.),FRM,.005) for i,c in enumerate(((1.,.05,.03),(.05,1.,.2)))]
# --- arka duvar, ışık ---
n=N('duvar');nes('duvar',ag('duvar',[(-300,11,-300),(300,11,-300),(300,11,300),(-300,11,300)],[(0,1,2,3)]),FRM,n.bag(Base_Color=(.025,.13,.155),Roughness=.8))
alan(FRM,(-32,-42,46),(0,0,8),34000,16,16,(1,.94,.86));alan(FRM,(42,-34,16),(0,0,8),9000,14,40,(.8,.9,1));alan(FRM,(-44,-14,2),(0,0,8),7000,8,44,(1,.9,.8));alan(FRM,(0,-70,-22),(0,0,6),5000,50,12,(.9,.95,1))
# --- zaman ---
def d1(t):return lerp(-7,0,ss(-.4,.9,t)) if t<4 else lerp(0,-24,ss(5.3,6.7,t)) if t<8 else lerp(-24,0,ss(8.9,11.2,t)) if t<13 else lerp(0,-24,ss(14.2,15.,t))
def d2(t):return lerp(-24,0,ss(15.05,17.7,t)) if t<25 else lerp(0,-24,ss(28.1,29.5,t))
def don(t): # göbek açısı (derece)
    z=sum(ss(a,a+.2,t)*(1-ss(b-.2,b,t))*math.sin((t-a)*13) for a,b in((1.1,2.8),(12.9,14.)))
    return math.radians(1.3*z-90*ss(22.7,24.,t)*(1-ss(27.4,28.05,t)))
KM=ari((0,.0,8,68,-58,9),(2.8,0,8,66,-70,8),(4.8,.3,7.5,64,-88,5),(6.6,1,5.6,44,-84,6),(8.8,1,5.4,42,-92,5),(10.6,.6,3.6,50,-94,4),(12.6,.9,5,37,-88,5),(14.2,.9,5,38,-86,5),(15.6,.6,3.4,52,-90,4),(17.6,.6,4,48,-94,5),(20.8,1,5.2,33,-88,5),(22.4,.6,5.4,44,-84,6),(24,0,9.6,72,-82,8),(26.4,0,10.4,80,-76,8),(28.2,0,8.4,72,-86,6),(30,0,8.4,70,-90,5))
def poz(t,sh):
    T=T0[0];[setattr(v,'default_value',f(T)) for v,f in V0]
    a=don(t);GOB.rotation_euler=GON.rotation_euler=(0,0,a);A1.location=(0,0,d1(t));A2.location=(0,0,d2(t));goster(A1,T<15.03);goster(A2,T>=15.03)
    ON.location=(34*ss(3.9,5.2,t),-7*ss(3.1,4.2,t),0);goster(ON,T<5.25)
    for i,z in enumerate(PZ):
        x=max(uc(YAN,d1(t),i) if t<15.03 else BEK,uc(DOG,d2(t),i) if t>15.03 else BEK)+.02;PIM[i].location=(x-XC,0,z);s=x+PL[i]+.005;SUR[i].location=(s,0,z);YAY[i].location=(s+SL+.03,0,z);YAY[i].scale=(YS-s-SL-.06,1,1)
    DIL.location=(XC+math.hypot(CA*math.cos(a),CB*math.sin(a))+.02+2.34,0,10.3)
    KOP.location=(-5.4,0,5.9*ss(24.05,24.5,t)*(1-ss(27.,27.3,t)));KOP.rotation_euler=(0,0,-.95*ss(24.6,25.5,t)*(1-ss(26.3,26.95,t)))
    CZ[0].hide_render=not 11.3<T<14.3;CZ[1].hide_render=not 17.8<T<22.7
    hx,hz_,uz,az,yk=KM(t);bak((hx,0,hz_),uz,az,yk,30,.008,2)
for g,K in dict(govde=[ARK],on=[ONG],gobek=[G2,KAM],gobon=[G3],yanlis=[A1],dogru=[A2],kopru=[KOP],dil=[DIL]).items():grupla(g,*K)
for i in range(5):PIM[i]['grup']='pim%d'%i;SUR[i]['grup']='surucu%d'%i
if __name__=='__main__':
    for E in(YAN,DOG):print('profil',[round(uc(E,0,i),2) for i in range(5)]);assert all(abs(uc(E,0,i)-E[i])<.02 for i in range(5))
    basla(poz,muaf=[('govde','on'),('gobek','gobon'),('on','gobek'),('govde','gobon')],sure=900) # muaf: aynı düzlemde değen kesit yüzleri
