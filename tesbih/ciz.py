# python3 ciz.py <kare,kare..|parça/toplam> [ölçek%] [örnek]  → bl/0000.png  (Cycles, gerçek ışık hesabı)
import bpy,json,sys,os,math,numpy as np
from mathutils import Matrix,Vector
KR,OL,OR=sys.argv[1],int((sys.argv+['50'])[2] if len(sys.argv)>2 else 50),int(sys.argv[3]) if len(sys.argv)>3 else 48
S=json.load(open('sahne.json'));A=json.load(open('anim2.json'));bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
R=sc.render;R.engine='CYCLES';R.resolution_x,R.resolution_y=1440,2560;R.resolution_percentage=OL;R.fps=30;cy=sc.cycles;cy.device='CPU';cy.samples=OR;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;cy.diffuse_bounces=2;cy.glossy_bounces=4;cy.adaptive_threshold=.03;cy.sample_clamp_indirect=4;cy.caustics_reflective=cy.caustics_refractive=False
R.use_persistent_data=True;R.use_motion_blur=True;R.motion_blur_shutter=.45;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.55
def mat(ad):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;b=next(x for x in n if x.type=='BSDF_PRINCIPLED');return m,m.node_tree,b
class N:
    def __init__(s,t):s.t=t
    def __call__(s,tip,giris={},**o):
        n=s.t.nodes.new('ShaderNode'+tip)
        for k,v in o.items():setattr(n,k,v)
        for k,v in giris.items():
            if hasattr(v,'is_output'):s.t.links.new(v,n.inputs[k])
            else:n.inputs[k].default_value=v
        return n
    def mt(s,op,a,b=0.):return s('Math',{0:a,1:b},operation=op).outputs[0]
    def ramp(s,f,L):
        n=s('ValToRGB',{0:f});e=n.color_ramp.elements
        while len(e)<len(L):e.new(.5)
        for q,(p,c) in zip(e,L):q.position=p;q.color=(*c,1)
        return n.outputs[0]
    def mix(s,f,a,b,tip='MIX'):
        n=s('Mix',data_type='RGBA',blend_type=tip)
        for i,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'is_output'):s.t.links.new(v,n.inputs[i])
            else:n.inputs[i].default_value=v if i==0 else(*v,1)
        return n.outputs[2]
def bag(t,b,**k):
    for a,v in k.items():
        a=a.replace('_',' ')
        if hasattr(v,'is_output'):t.links.new(v,b.inputs[a])
        else:b.inputs[a].default_value=(*v,1) if isinstance(v,tuple) else v
def kuka(imza=False):
    m,t,b=mat('imza' if imza else 'kuka');n=N(t);ob=n('ObjectInfo').outputs['Random'];tc=n('TexCoord').outputs['Object']
    kay=n('CombineXYZ',{0:n.mt('MULTIPLY',ob,71.),1:n.mt('MULTIPLY',ob,37.),2:n.mt('MULTIPLY',ob,53.)}).outputs[0]
    # lifler tanenin boyuna (y) uzanır, hafif dalgalı
    dal=n('TexNoise',{'Vector':n('VectorMath',{0:tc,1:kay},operation='ADD').outputs[0],'Scale':1.7,'Detail':2.}).outputs['Color']
    v=n('VectorMath',{0:n('VectorMath',{0:tc,1:n('VectorMath',{0:dal,3:.16},operation='SCALE').outputs[0]},operation='ADD').outputs[0],1:kay},operation='ADD').outputs[0]
    lif=lambda sx,sy,d,r=.6:n('TexNoise',{'Vector':n('Mapping',{'Vector':v,'Scale':(sx,sy,sx)}).outputs[0],'Scale':1.,'Detail':d,'Roughness':r}).outputs[0]
    ton=n.mt('ADD',lif(5,.9,5),n.mt('MULTIPLY',n.mt('SUBTRACT',ob,.5),.26));zem=n.ramp(ton,[(.3,(.012,.0045,.0018)),(.47,(.046,.018,.005)),(.6,(.115,.05,.012)),(.76,(.21,.1,.024))])
    ince=n.ramp(lif(34,1.5,3),[(.4,(.35,.35,.35)),(.6,(1,1,1))]);zem=n.mix(.75,zem,ince,'MULTIPLY')
    # sırça: yalnız tanenin bir yanında yoğunlaşan altın damarlar
    yer=n.ramp(lif(1.9,.55,1),[(.5,(0,0,0)),(.63,(1,1,1))]);dmr=n.ramp(lif(26,.8,2,.5),[(.56,(0,0,0)),(.64,(1,1,1))]);sir=n.mt('MULTIPLY',n.mt('MULTIPLY',yer,dmr),.85)
    renk=n.mix(sir,zem,(.52,.29,.085));bag(t,b,Roughness=.42,Specular_IOR_Level=.35,Coat_Weight=1.,Coat_IOR=1.52)
    # cilada gözle zor seçilen dalga ve ince çizikler
    cz=n('TexNoise',{'Vector':tc,'Scale':9.,'Detail':3.}).outputs[0];bag(t,b,Coat_Roughness=n('MapRange',{0:n('TexNoise',{'Vector':tc,'Scale':38.,'Detail':6.}).outputs[0],1:.35,2:.75,3:.015,4:.085}).outputs[0],Coat_Normal=n('Bump',{'Height':cz,'Strength':.025,'Distance':.05}).outputs[0])
    if imza:
        im=n('TexImage',interpolation='Cubic');im.image=bpy.data.images.load(os.path.abspath('maske.png'));im.image.colorspace_settings.name='Non-Color';ms=n('MapRange',{0:im.outputs[0],1:.3,2:.7}).outputs[0]
        renk=n.mix(ms,renk,(.95,.62,.16));bag(t,b,Metallic=ms,Roughness=n('MapRange',{0:ms,3:.42,4:.24}).outputs[0],Coat_Weight=n('MapRange',{0:ms,3:1.,4:.25}).outputs[0],Normal=n('Bump',{'Height':im.outputs[0],'Strength':.5,'Distance':.02},invert=True).outputs[0])
    bag(t,b,Base_Color=renk);return m
def oyma(koyu=False):
    m,t,b=mat('koyu' if koyu else 'oyma');n=N(t);tc=n('TexCoord').outputs['Object'];uv=n('SeparateXYZ',{0:n('UVMap').outputs[0]});u,y=uv.outputs[0],uv.outputs[1]
    gr=n('TexNoise',{'Vector':n('Mapping',{'Vector':tc,'Scale':(16,2.2,16)}).outputs[0],'Scale':1.,'Detail':6.}).outputs[0]
    # yaprak damarı: her dilimde orta çizgiden iki yana inen bıçak izleri
    orta=n.mt('ABSOLUTE',n.mt('SUBTRACT',n.mt('FRACT',n.mt('ADD',u,.5)),.5));boz=n.mt('MULTIPLY',n('TexNoise',{'Vector':tc,'Scale':7.}).outputs[0],.09)
    iz=n.mt('SINE',n.mt('MULTIPLY',n.mt('ADD',n.mt('ADD',y,n.mt('MULTIPLY',orta,.34)),boz),68.));cizgi=n('MapRange',{0:orta,1:0.,2:.05}).outputs[0]
    yk=n.mt('ADD',n.mt('MULTIPLY',iz,.0 if koyu else .5),n.mt('ADD',n.mt('MULTIPLY',cizgi,.0 if koyu else .8),n.mt('MULTIPLY',gr,.5)))
    ao=n('AmbientOcclusion',{'Distance':.13},samples=6).outputs['AO'];kir=n('MapRange',{0:ao,1:.35,2:.95,3:.2,4:1.}).outputs[0]
    renk=n.ramp(gr,[(.3,(.026,.0105,.005)),(.7,(.095,.042,.018) if not koyu else (.15,.066,.022))]);bag(t,b,Base_Color=n.mix(1.,renk,n('CombineColor',{0:kir,1:kir,2:kir}).outputs[0],'MULTIPLY'),Roughness=.34 if not koyu else .28,Specular_IOR_Level=.45,Coat_Weight=.35 if not koyu else .9,Coat_Roughness=.16 if not koyu else .06,Normal=n('Bump',{'Height':yk,'Strength':.55 if not koyu else .12,'Distance':.022}).outputs[0]);return m
MT={'kuka':kuka(),'imza':kuka(True),'oyma':oyma(),'koyu':oyma(True)}
rg=np.random.default_rng(4);OB=[]
for i,q in enumerate(S['mesh']):
    v=np.array(q['pos']).reshape(-1,3);f=np.array(q['ix']).reshape(-1,3);uv=np.array(q['uv']).reshape(-1,2)
    if q['tip']=='oyma':v[:,[0,2]]*=(1+.035*np.sin(v[:,1]*9+np.arctan2(v[:,0],v[:,2])*3+i)+.02*np.sin(np.arctan2(v[:,0],v[:,2])*5+i))[:,None] # el işi düzensizliği
    if q['tip']=='kuka':v*=1+rg.normal(0,.012,3)
    me=bpy.data.meshes.new(str(i));me.from_pydata(v.tolist(),[],f.tolist());ul=me.uv_layers.new(name='UVMap');ul.data.foreach_set('uv',uv[f.ravel()].ravel());me.polygons.foreach_set('use_smooth',[True]*len(f))
    me.validate();me.update();o=bpy.data.objects.new(str(i),me);sc.collection.objects.link(o);me.materials.append(MT[q['tip']]);o.rotation_mode='QUATERNION';OB.append(o)
# ip ve kordon
mi,t,b=mat('ip');n=N(t);bag(t,b,Base_Color=(.035,.014,.007),Roughness=.75,Sheen_Weight=.5,Normal=n('Bump',{'Height':n('TexNoise',{'Vector':n('TexCoord').outputs['Object'],'Scale':60.}).outputs[0],'Strength':.6,'Distance':.02}).outputs[0])
def egri(P,r):
    c=bpy.data.curves.new('ip','CURVE');c.dimensions='3D';s=c.splines.new('POLY');s.points.add(len(P)-1);s.points.foreach_set('co',np.c_[np.array(P),np.ones(len(P))].ravel());c.bevel_depth=r;c.bevel_resolution=4;c.use_fill_caps=True;c.bevel_factor_mapping_end='SPLINE';c.materials.append(mi);o=bpy.data.objects.new('ip',c);sc.collection.objects.link(o);return o
IP=egri(S['ip'],.03);KO=[egri(k,.043) for k in S['kor']]
# gri kadife fon
bpy.ops.mesh.primitive_plane_add(size=120,location=(0,4,-3.6));w=bpy.context.object;m,t,b=mat('kadife');n=N(t);tc=n('TexCoord').outputs['Object']
ez=n('TexNoise',{'Vector':tc,'Scale':1.5,'Detail':8.,'Roughness':.7,'Distortion':.25}).outputs[0];tuy=n('TexNoise',{'Vector':n('Mapping',{'Vector':tc,'Scale':(9,3.2,1)}).outputs[0],'Scale':1.4,'Detail':8.,'Roughness':.75}).outputs[0]
bag(t,b,Base_Color=n.ramp(n.mt('ADD',n.mt('MULTIPLY',ez,.62),n.mt('MULTIPLY',tuy,.38)),[(.34,(.36,.355,.35)),(.5,(.46,.455,.45)),(.66,(.6,.595,.585))]),Roughness=.85,Sheen_Weight=.6,Sheen_Roughness=.35,Normal=n('Bump',{'Height':n.mt('ADD',ez,n.mt('MULTIPLY',tuy,.6)),'Strength':.4,'Distance':.07}).outputs[0]);w.data.materials.append(m)
# ışık: büyük yumuşak pencere + dolgu + kameradaki halka ışık (gerçek videodaki halka yansıma)
def alan(p,h,g,b,c,sekil='RECTANGLE',by=None):
    l=bpy.data.lights.new('a','AREA');l.shape=sekil;l.size=b;l.size_y=by or b;l.energy=g;l.color=c;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);d=Vector(h)-Vector(p);o.matrix_world=Matrix.LocRotScale(p,d.to_track_quat('-Z','Y'),None);return o
alan((-15,24,19),(0,4,0),8200,5,(1,.93,.84),by=8);alan((17,3,15),(0,4,0),800,9,(.84,.92,1));alan((3,-16,13),(0,2,0),500,10,(1,.9,.8))
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.5,.52,.55,1);bg.inputs[1].default_value=.16
cd=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',cd);sc.collection.objects.link(cam);sc.camera=cam;cam.rotation_mode='QUATERNION';cd.sensor_fit='VERTICAL';cd.dof.use_dof=True;cd.clip_end=300
bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.085,major_segments=64);hl=bpy.context.object;hl.parent=cam;m=bpy.data.materials.new('h');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=9;nt.links.new(e.outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]);hl.data.materials.append(m);hl.visible_camera=False;hl.visible_diffuse=False
mm=lambda a:Matrix(np.array(a).reshape(4,4).T.tolist())
def ayar(i,f):
    a=A[min(i,360)]
    for o,x in zip(OB,a['m']):
        l,q,_=mm(x).decompose()
        if f>-9 and o.get('q'):
            e=o['q']
            if sum(u*v for u,v in zip(e,q))<0:q=-q
        o['q']=list(q);o.location=l;o.rotation_quaternion=q;o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
    l,q,_=mm(a['cam']).decompose();cam.location=l;cam.rotation_quaternion=q;cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_quaternion',frame=f)
    cd.angle=math.radians(a['fov']);G=mm(a['G'])
    for o,k in[(IP,a['ip'])]+[(k,a['kor']) for k in KO]:o.matrix_world=G;o.data.bevel_factor_end=max(k,0.);o.hide_render=k<=.001
    u=max(4,l.z-.35);cd.dof.focus_distance=u;cd.dof.aperture_fstop=cd.lens/1000/(u*.013) # açıklık uzaklıkla orantılı
    s=u*.2;hl.scale=(s,s,s);hl.location=(0,0,.3)
if '/' in KR:a,b=map(int,KR.split('/'));L=range(a,360,b)
else:L=[int(x) for x in KR.split(',')]
os.makedirs('bl',exist_ok=True);R.image_settings.file_format='PNG'
import time
for i in L:
    for o in OB+[cam]:o.animation_data_clear()
    ayar(max(0,i-1),i-1);ayar(i+1,i+1);ayar(i,i);sc.frame_set(i);cy.seed=i;R.filepath=os.path.abspath(f'bl/{i:04d}.png');z=time.time();bpy.ops.render.render(write_still=True);print('KARE',i,round(time.time()-z,1),flush=True)
