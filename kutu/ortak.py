# ortak sahne araçları: malzeme, nesne, tesbih, stüdyo, kamera, çizim. Sahneler `from ortak import *` ile kullanır.
# python3 <sahne>.py <tip> <kare,kare..|parça/toplam> [ölçek%] [örnek] → bl/0000.png   600 kare, 30 kare/sn, 1 birim = 1 cm
import bpy,json,sys,os,math,time,numpy as np
from mathutils import Matrix,Vector,Euler,Quaternion
from desen import boy
TIP,KR=sys.argv[1],sys.argv[2];OL=int(sys.argv[3]) if len(sys.argv)>3 else 40;OR=int(sys.argv[4]) if len(sys.argv)>4 else 32
SY=TIP=='siyah';PI=math.pi;TH=.055
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';R.resolution_x,R.resolution_y=1440,2560;R.resolution_percentage=OL;R.fps=30
cy=sc.cycles;cy.device='CPU';cy.samples=OR;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;cy.diffuse_bounces=2;cy.glossy_bounces=4;cy.transmission_bounces=4;cy.adaptive_threshold=.03;cy.sample_clamp_indirect=4;cy.caustics_reflective=cy.caustics_refractive=False
R.use_persistent_data=False;R.use_motion_blur=True;R.motion_blur_shutter=.4;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(a,b,t):x=cl((t-a)/(b-a));return x*x*x*(x*(6*x-15)+10)
lerp=lambda a,b,u:a+(b-a)*u
# --- malzeme ---
class N:
    def __init__(s,ad):
        s.m=bpy.data.materials.new(ad);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=next(x for x in s.t.nodes if x.type=='BSDF_PRINCIPLED')
    def __call__(s,tip,g={},**o):
        n=s.t.nodes.new('ShaderNode'+tip)
        for k,v in o.items():setattr(n,k,v)
        for k,v in g.items():s.koy(n,k,v)
        return n
    def koy(s,n,k,v):
        if hasattr(v,'is_output'):s.t.links.new(v,n.inputs[k])
        else:n.inputs[k].default_value=(*v,1) if isinstance(v,tuple) and len(n.inputs[k].default_value)==4 else v
    def bag(s,**k):
        for a,v in k.items():s.koy(s.b,a.replace('_',' '),v)
        return s.m
    def mt(s,op,a,b=0.):return s('Math',{0:a,1:b},operation=op).outputs[0]
    def gur(s,o,d=4.,v=None,**k):return s('TexNoise',{'Vector':v or s('TexCoord').outputs['Object'],'Scale':o,'Detail':d}).outputs[0]
    def mix(s,f,a,b):
        n=s('Mix',data_type='RGBA')
        for i,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'is_output'):s.t.links.new(v,n.inputs[i])
            else:n.inputs[i].default_value=v if i==0 else(*v,1)
        return n.outputs[2]
    def ara(s,f,a,b,c,d):return s('MapRange',{0:f,1:a,2:b,3:c,4:d}).outputs[0]
    def kab(s,h,g,m,**k):return s('Bump',{'Height':h,'Strength':g,'Distance':m},**k).outputs[0]
def res(p,veri=False):
    im=bpy.data.images.load(os.path.abspath(p),check_existing=True)
    if veri:im.colorspace_settings.name='Non-Color'
    return im
def duz(ad,renk,rg=.5,met=0.,doku=(40,.15,.02),**k):
    n=N(ad);return n.bag(Base_Color=renk,Roughness=rg,Metallic=met,Normal=n.kab(n.gur(doku[0],5),doku[1],doku[2]),**k)
def kadife(ad,renk):
    n=N(ad);return n.bag(Base_Color=n.mix(n.ara(n.gur(3,6),.35,.65,0,1),tuple(c*.7 for c in renk),renk),Roughness=.95,Sheen_Weight=.8,Sheen_Roughness=.35,Specular_IOR_Level=.1,Normal=n.kab(n.gur(90,3),.5,.03))
def celik(ad,renk,rg):
    n=N(ad);v=n('Mapping',{'Vector':n('TexCoord').outputs['Object'],'Scale':(.6,14,14)}).outputs[0];g=n.gur(2.,5,v)
    return n.bag(Base_Color=renk,Metallic=1.,Roughness=n.ara(g,.3,.7,rg*.75,rg*1.35),Normal=n.kab(g,.06,.02))
KREM=duz('krem',(.66,.63,.54),.38,doku=(70,.06,.01),Coat_Weight=.35,Coat_Roughness=.18);ALU=celik('alu',(.72,.73,.74),.34);CEL=celik('celik',(.6,.61,.63),.24);KROM=celik('krom',(.8,.81,.83),.09);SYH=duz('syh',(.018,.018,.02),.42,doku=(90,.1,.01));LAS=duz('lastik',(.022,.022,.023),.65,doku=(60,.3,.02));MVK=duz('mavikayis',(.015,.13,.5),.5);BYK=duz('beyazkayis',(.7,.7,.68),.5);SAR=duz('sari',(.85,.5,.02),.4);KIR=duz('kirmizi',(.6,.02,.015),.35);SUN=duz('sunger',(.75,.2,.04),.8,doku=(18,.5,.05));KONT=duz('kontra',(.42,.25,.11),.55,doku=(8,.2,.03))
def isik(ad,renk,g):
    n=N(ad);n.bag(Base_Color=(0.,0.,0.),Emission_Color=renk,Emission_Strength=g);return n.m
# --- kümeler ---
def kume(ad):c=bpy.data.collections.new(ad);sc.collection.children.link(c);return c
MAK,STU,KUT,FRM=[kume(a) for a in('makine','studyo','kutu','form')]
TUM=[]
def nes(ad,me,c,mt=None,ust=None,yer=(0,0,0),don=(0,0,0)):
    o=bpy.data.objects.new(ad,me);c.objects.link(o);o.location=yer;o.rotation_euler=don;o.parent=ust
    if mt and me:me.materials.append(mt)
    return o
def ag(ad,v,f,uv=None,mi=None,duzgun=False):
    me=bpy.data.meshes.new(ad);me.from_pydata(v,[],f);me.update()
    if uv:
        l=me.uv_layers.new(name='UVMap')
        for i,lp in enumerate(me.loops):l.data[i].uv=uv[lp.vertex_index]
    if mi:me.polygons.foreach_set('material_index',mi)
    if duzgun:me.polygons.foreach_set('use_smooth',[True]*len(f))
    return me
def kut(ad,boyut,yer,mt,c,pah=.08,ust=None,don=(0,0,0)):
    x,y,z=[b/2 for b in boyut];v=[(a*x,b*y,e*z) for a in(-1,1) for b in(-1,1) for e in(-1,1)];o=nes(ad,ag(ad,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]),c,mt,ust,yer,don)
    m=o.modifiers.new('p','BEVEL');m.width=pah;m.segments=3;m.harden_normals=True;o.data.polygons.foreach_set('use_smooth',[True]*6);return o
def sil(ad,r,boyx,yer,mt,c,eks='X',n=64,ust=None):
    v=[];f=[]
    for i in range(n):a=2*PI*i/n;v+=[(-boyx/2,r*math.cos(a),r*math.sin(a)),(boyx/2,r*math.cos(a),r*math.sin(a))]
    for i in range(n):j=(i+1)%n;f.append((2*i,2*j,2*j+1,2*i+1))
    f+=[tuple(2*i for i in range(n))[::-1],tuple(2*i+1 for i in range(n))]
    o=nes(ad,ag(ad,v,f,duzgun=True),c,mt,ust,yer,{'X':(0,0,0),'Z':(0,PI/2,0),'Y':(0,0,PI/2)}[eks]);m=o.modifiers.new('p','BEVEL');m.width=.08;m.segments=3;m.limit_method='ANGLE';m.harden_normals=True;return o
def dizi(o,adet,adim): # aynı parçadan sıra
    m=o.modifiers.new('d','ARRAY');m.count=adet;m.use_relative_offset=False;m.use_constant_offset=True;m.constant_offset_displace=adim;return o
def delikli(ad,dis,del_,kal,mt,c,yer=(0,0,0),ust=None): # delikli levha
    k=bpy.data.curves.new(ad,'CURVE');k.dimensions='2D';k.fill_mode='BOTH';k.extrude=kal/2;k.materials.append(mt)
    for P in[dis]+del_:s=k.splines.new('POLY');s.points.add(len(P)-1);s.points.foreach_set('co',np.c_[np.array(P),np.zeros(len(P)),np.ones(len(P))].ravel());s.use_cyclic_u=True
    return nes(ad,k,c,None,ust,yer)
def dort(a,b,x=0,y=0):return[(x-a,y-b),(x+a,y-b),(x+a,y+b),(x-a,y+b)]
def cizgi(ad,P,r,mt,c,kapali=False):
    k=bpy.data.curves.new(ad,'CURVE');k.dimensions='3D';s=k.splines.new('POLY');s.points.add(len(P)-1);s.points.foreach_set('co',np.c_[np.array(P,float),np.ones(len(P))].ravel());s.use_cyclic_u=kapali;k.bevel_depth=r;k.bevel_resolution=4;k.use_fill_caps=True;k.materials.append(mt);return nes(ad,k,c)
n=N('kehribar');ob=n('ObjectInfo').outputs['Random'];kay=n('CombineXYZ',{0:n.mt('MULTIPLY',ob,61.),1:n.mt('MULTIPLY',ob,17.)}).outputs[0];v=n('VectorMath',{0:n('TexCoord').outputs['Object'],1:kay},operation='ADD').outputs[0]
KEH=n.bag(Base_Color=n.mix(n.ara(n('TexNoise',{'Vector':v,'Scale':1.6,'Detail':5.,'Distortion':1.8}).outputs[0],.35,.68,0,1),(.72,.25,.012),(.95,.56,.07)),Roughness=.22,Subsurface_Weight=.55,Subsurface_Radius=(.5,.22,.05),Subsurface_Scale=.5,Coat_Weight=1.,Coat_Roughness=.03)
n=N('gumus');ao=n('AmbientOcclusion',{'Distance':.1},samples=6).outputs['AO'];GUM=n.bag(Base_Color=n.mix(n.ara(ao,.4,.95,0,1),(.05,.045,.04),(.78,.75,.7)),Metallic=1.,Roughness=.27,Normal=n.kab(n.gur(26,4),.25,.02));IPM=duz('ip',(.5,.13,.02),.8)
# --- tesbih: dünkü modelin parçaları, imzasız kehribar + gümüş ---
S=json.load(open('sahne.json'));K0=.8;YAT=[]
def tparca(i,mt):
    q=S['mesh'][i];v=(np.array(q['pos']).reshape(-1,3)*K0).tolist();f=np.array(q['ix']).reshape(-1,3).tolist();key='t%d'%(i if i>32 else 0);me=bpy.data.meshes.get(key+mt.name)
    if not me:me=ag(key+mt.name,v,f,duzgun=True);me.materials.append(mt);me.validate()
    o=nes('tes',me,KUT);o.rotation_mode='QUATERNION';return o
def yol(P,n=1200):
    P=np.array(P,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(P)-2):
        for u in np.linspace(0,1,n//(len(P)-3),endpoint=False):a,b,c,d=P[i-1:i+3];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o.append(P[-2]);o=np.array(o);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];return o,s
def halka(X):return yol([(-4.6,.95),(-3.4,1.32),(-1,1.45),(3,1.36),(7,1.45),(X-2.2,1.5),(X-.5,1.42),(X,.78),(X-.5,.14),(X-2.2,.1),(7,.5),(3,.42),(-1,.52),(-3.4,.55),(-4.6,.95)])
AD=1.315*K0;DR=.2*K0;LL=33*AD+2*DR+2*.5
lo,hi=6,14
for _ in range(40):
    m=(lo+hi)/2
    if halka(m)[1][-1]<LL:lo=m
    else:hi=m
HP,HS=halka(lo);print('halka ucu x',round(lo,2),'boy',round(HS[-1],2),LL)
def at(P,Q,s):
    f=lambda x:np.array([np.interp(x,Q,P[:,k]) for k in(0,1)]);p=f(s);d=f(s+.05)-f(s-.05);return p,d/np.linalg.norm(d)
gr={}
for i,q in enumerate(S['mesh']):gr.setdefault(q['k'],[]).append(i)
def ekle(k,p,d,mt=None):
    for i in gr[k]:
        t=S['mesh'][i]['tip'];o=tparca(i,mt or(KEH if t in('kuka','imza') else GUM));YAT.append((o,p.copy(),math.atan2(d[1],d[0])))
s=.5
for i in range(33):
    ekle(i,*at(HP,HS,s+AD/2));s+=AD
    if i in(4,27):ekle(33 if i==4 else 34,*at(HP,HS,s+DR/2));s+=DR
IU=np.array([-4.6,.95]);iy=np.array([-.985,-.17]);iy/=np.linalg.norm(iy)
ekle(45,IU+iy*.72*K0,-iy);ekle(35,IU+iy*1.36*K0,-iy);ekle(36,IU+iy*4.6*K0,iy);e0=IU+iy*5.95*K0
KPt,KQ=yol([e0,e0+iy*.7,(-10.9,-.35),(-10.6,-1.05),(-9.2,-1.2),(-7.2,-1.02),(-5.6,-1.12)],600);kl=KQ[-1]
for k,u in((37,.36),(38,.52),(39,.68),(40,.86)):ekle(k,*at(KPt,KQ,kl*u))
eu,ed=at(KPt,KQ,kl-.06)
for k,e,y in((41,1.38,-1),(42,1.72,1),(43,2.6,1),(44,3.42,1)):ekle(k,eu+ed*e*K0,ed*y)
xs=np.array([p for _,p,_ in YAT]);print('tesbih sınırı',xs.min(0).round(2),xs.max(0).round(2));ORX=(xs[:,0].min()+xs[:,0].max())/2
TUM.extend(o for o,_,_ in YAT);IPL=cizgi('ip',np.c_[HP,np.zeros(len(HP))],.035,IPM,KUT);IPK=cizgi('ip2',np.c_[KPt,np.zeros(len(KPt))],.05,GUM,KUT)
YZ=.62+.36 # habbe merkezinin yatak üstü yüksekliği
def tesbih(z,dal,t,x0=0,y0=0):
    zz=lambda x:YZ+z+dal*(math.sin(x*.32+t*1.1)*.9+math.sin(x*.11-1+t*.7)*1.1)
    for o,p,a in YAT:
        eg=(zz(p[0]+.05)-zz(p[0]-.05))/.1*math.cos(a);o.location=(p[0]-ORX+x0,p[1]-.12+y0,zz(p[0]));q=Vector((math.cos(a),math.sin(a),eg)).normalized().to_track_quat('Y','Z')
        if o.rotation_quaternion.dot(q)<0:q.negate()
        o.rotation_quaternion=q
    for c,P in((IPL,HP),(IPK,KPt)):c.data.splines[0].points.foreach_set('co',np.c_[P[:,0]-ORX+x0,P[:,1]-.12+y0,[zz(x) for x in P[:,0]],np.ones(len(P))].ravel());c.data.update_tag()
# --- katlanan karton: dış yüz -z, iç yüz +z; duvarlar +z'ye katlanır ---
TW=1.5
def anahat(k):
    L,W,H=k;x,y=L/2,W/2;return[(-x,-y-H),(x,-y-H),(x+TW,-y-H+.35),(x+TW,-y-.18),(x,-y-.04),(x+H,-y+.03),(x+H,y-.03),(x,y+.04),(x+TW,y+.18),(x+TW,y+H-.35),(x,y+H),(-x,y+H),(-x-TW,y+H-.35),(-x-TW,y+.18),(-x,y+.04),(-x-H,y-.03),(-x-H,-y+.03),(-x,-y-.04),(-x-TW,-y-.18),(-x-TW,-y-H+.35)]
class Karton:
    def __init__(s,par,k,mt,ust=None):
        s.k=k;L,W,H=k;A,B=boy(k);x,y=L/2,W/2;s.kok=nes(par,None,KUT,None,ust)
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
# --- stüdyo, ışık, kamera ---
def fon(r):
    P=[(-60,0)]+[(40+18*math.sin(a),18-18*math.cos(a)) for a in np.linspace(0,PI/2,16)]+[(58,120)];v=[];f=[]
    for y,z in P:v+=[(-160,y,z),(160,y,z)]
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)];n=N('fon');g=n.gur(.35,8);return nes('fon',ag('fon',v,f,duzgun=True),STU,n.bag(Base_Color=n.mix(n.ara(g,.3,.7,0,1),tuple(c*.86 for c in r),r),Roughness=.62,Normal=n.kab(n.gur(14,6),.12,.03)))
def alan(c,p,h,g,b,by,renk):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=b;l.size_y=by;l.energy=g;l.color=renk;o=bpy.data.objects.new('a',l);c.objects.link(o);o.matrix_world=Matrix.LocRotScale(p,(Vector(h)-Vector(p)).to_track_quat('-Z','Y'),None);return o
alan(STU,(-30,-6,38),(0,0,2),26000,14,24,(1,.92,.82));alan(STU,(34,-22,20),(0,0,2),5200,16,16,(.82,.91,1));alan(STU,(10,34,26),(0,0,3),4000,26,5,(1,.95,.88))
SUP=alan(STU,(0,0,14),(0,0,0),2600,2.2,16,(1,.96,.9));TUM.append(SUP)
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.55,.58,.62,1);W.node_tree.nodes['Background'].inputs[1].default_value=.13
cd=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',cd);sc.collection.objects.link(cam);sc.camera=cam;cam.rotation_mode='QUATERNION';cd.sensor_fit='VERTICAL';cd.dof.use_dof=True;cd.clip_end=600;TUM.append(cam)
def bak(h,uz,az,yk,fov,ac=.012,net=0.):
    h=Vector(h);a,e=math.radians(az),math.radians(yk);cam.location=h+Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*uz;cam.rotation_quaternion=(h-cam.location).to_track_quat('-Z','Y');cd.angle=math.radians(fov);cd.dof.focus_distance=uz-net;cd.dof.aperture_fstop=cd.lens/1000/(uz*ac)
def ari(*K): # yumuşak kamera: (t, değerler) anahtarları arasında akış
    def f(t):
        T=[k[0] for k in K];V=np.array([k[1:] for k in K],float);return np.array([np.interp(t,T,V[:,j]) for j in range(V.shape[1])])
    def g(t):return sum(f(t+d)*w for d,w in zip(np.linspace(-.6,.6,13),GA))
    return g
GA=np.exp(-(np.linspace(-.6,.6,13)/.28)**2/2);GA/=GA.sum()
KRTI=alan(STU,(0,40,30),(0,0,2),7500,46,20,(1,.95,.88));TUM.append(KRTI);KRTI.visible_diffuse=False if hasattr(KRTI,'visible_diffuse') else None
def kart(k): # kameranın karşısındaki yansıtıcı: altın baskı her açıda parlasın
    a,e=math.radians(k[4]+180),math.radians(k[5]+4);h=Vector((0,0,2));p=h+Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*62;KRTI.location=p;KRTI.rotation_euler=(h-p).to_track_quat('-Z','Y').to_euler()
T0=[0.] # çizilen karenin anı
def ciz(i,cik,poz,kes):
    t=i/30;sh=kes(t);T0[0]=t
    for o in TUM:o.animation_data_clear()
    for d in(-1,1,0):
        poz(t+d/30,sh)
        for o in TUM:o.keyframe_insert('location',frame=i+d);o.keyframe_insert('rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler',frame=i+d)
    sc.frame_set(i);cy.seed=i;R.filepath=os.path.abspath(f'{cik}/{i:04d}.png');z=time.time();bpy.ops.render.render(write_still=True);print('KARE',i,round(time.time()-z,1),flush=True)
def goster(k,v): # nesneyi bütün alt parçalarıyla göster/gizle
    k.hide_render=not v
    for c in k.children:goster(c,v)
def tara(poz,kes,muaf,sure=600): # her karede birbirine giren parçaları bulur; temas sayılmaz (0,06 cm pay)
    from mathutils.bvhtree import BVHTree
    kac={}
    for i in range(0,sure,3):
        t=i/30;T0[0]=t;poz(t,kes(t));bpy.context.view_layer.update();G=[]
        for o in bpy.data.objects:
            if o.type!='MESH' or o.hide_render or any(c.hide_render for c in o.users_collection) or not o.get('grup'):continue
            V=[o.matrix_world@v.co for v in o.data.vertices];c=sum(V,Vector())/len(V);nr=[(o.matrix_world.to_3x3()@v.normal) for v in o.data.vertices];V=[v-n*.06 for v,n in zip(V,nr)];lo=Vector([min(v[k] for v in V) for k in range(3)]);hi=Vector([max(v[k] for v in V) for k in range(3)])
            G.append((o,o['grup'],lo,hi,BVHTree.FromPolygons(V,[p.vertices[:] for p in o.data.polygons])))
        for a in range(len(G)):
            for b in range(a+1,len(G)):
                A,B=G[a],G[b]
                if A[1]==B[1] or frozenset((A[1],B[1])) in muaf:continue
                if all(A[2][k]<B[3][k] and B[2][k]<A[3][k] for k in range(3)) and A[4].overlap(B[4]):kac.setdefault((A[1],B[1]),[]).append(round(t,1))
    for k,v in kac.items():print('IC ICE',*k,sorted(set(v))[:12],flush=True)
    print('TARAMA BITTI',len(kac),'cift',flush=True)
def grupla(ad,*K):
    for k in K:
        if k.type=='MESH':k['grup']=ad
        grupla(ad,*k.children)
def basla(poz,kes=lambda t:None,muaf=(),sure=600):
    if KR=='tara':return tara(poz,kes,{frozenset(m) for m in muaf},sure)
    if '/' in KR:a,b=map(int,KR.split('/'));LK=range(a,sure,b)
    else:LK=[int(x) for x in KR.split(',')]
    cik=os.environ.get('CIK','bl');os.makedirs(cik,exist_ok=True);R.image_settings.file_format='PNG'
    for i in LK:ciz(i,cik,poz,kes)
