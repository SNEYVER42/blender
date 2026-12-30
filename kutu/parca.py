# konuşmalı kısa filmlerin ortak parçaları: söz zamanı, kesme işlemi, döner gövde, yazı, çekim listesi
from ortak import *
import bmesh,random
G=.15 # ses görüntüden bu kadar sonra başlar (topla.py ile aynı)
for c in(MAK,STU,KUT):c.hide_render=True
TUM.clear();TUM.append(cam);cd.clip_end=2000;sc.view_settings.exposure=.1;V0=[]
def soz(ad): # z('kelime',n): n. geçişin başladığı an
    W_=[(w['text'].strip('".,:!?').lower().replace('i̇','i'),w['start']+G) for w in json.load(open(f'ses/{ad}.json')) if w.get('type')=='word']
    def z(k,n=0):return[s for w,s in W_ if w==k][n]
    z.son=W_[-1][1]+1.3;return z
def deger(n,f):v=n('Value').outputs[0];V0.append((v,f));return v
def guncelle(t):
    for v,f in V0:v.default_value=f(t)
def yanar(ad,renk,f): # gücü zamanla değişen ışıklı malzeme
    n=N(ad);return n.bag(Base_Color=tuple(c*.25 for c in renk),Emission_Color=renk,Emission_Strength=deger(n,f),Roughness=.4)
def pisir(o):
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me
    if 'custom_normal' in me.attributes:me.attributes.remove(me.attributes['custom_normal'])
    return o
def yumusat(o,a=.5):o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.data.set_sharp_from_angle(angle=a);return o
def oy(o,*K,op='DIFFERENCE'):
    if o.modifiers:pisir(o)
    for k in K:m=o.modifiers.new('b','BOOLEAN');m.object=k;m.operation=op;m.solver='EXACT'
    pisir(o);[bpy.data.objects.remove(k) for k in K];return yumusat(o,.4)
def torna(ad,P,mt,c=FRM,ust=None,yer=(0,0,0),eks='Z',n=48): # döner gövde, P=(eksende,yarıçap)
    v=[(r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n),x) for x,r in P for i in range(n)];m=len(P);f=[(a*n+i,a*n+(i+1)%n,a*n+n+(i+1)%n,a*n+n+i) for a in range(m-1) for i in range(n)]+[tuple(range(n))[::-1],tuple(range((m-1)*n,m*n))]
    o=nes(ad,ag(ad,v,f),c,mt,ust,yer,{'Z':(0,0,0),'X':(0,PI/2,0),'Y':(-PI/2,0,0)}[eks]);return yumusat(o,.5)
def prizma(ad,P,kal,mt,c=FRM,ust=None,yer=(0,0,0),don=(0,0,0),pah=.04): # xz düzleminde çokgen, y kalınlığı
    n=len(P);me=ag(ad,[(x,-kal/2,z) for x,z in P]+[(x,kal/2,z) for x,z in P],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)])
    b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();o=nes(ad,me,c,mt,ust,yer,don)
    if pah:m=o.modifiers.new('p','BEVEL');m.width=pah;m.segments=2;m.limit_method='ANGLE';m.angle_limit=.6;m.harden_normals=True
    return o if pah else yumusat(o,.4)
FNT=bpy.data.fonts.load(os.path.abspath('Montserrat.ttf'))
def harf(s,boy_,yer,mt,c=FRM,ust=None,don=(PI/2,0,0),kal=.02): # 3B yazı; varsayılan yön: -y'den okunur
    k=bpy.data.curves.new('harf','FONT');k.body=s;k.font=FNT;k.size=boy_;k.extrude=kal;k.offset=boy_*.012;k.align_x='CENTER';k.align_y='CENTER';k.materials.append(mt);return nes('harf',k,c,None,ust,yer,don)
def halat(ad,r,mt,c=FRM,n=16,ust=None): # noktaları her karede verilen eğri
    o=cizgi(ad,[(0,0,i) for i in range(n)],r,mt,c);o.parent=ust;return o
def bukul(o,P):o.data.splines[0].points.foreach_set('co',np.c_[np.asarray(P,float),np.ones(len(P))].ravel());o.data.update_tag()
def nokta(c,p,g,renk,r=.5,ust=None):
    l=bpy.data.lights.new('n','POINT');l.energy=g;l.color=renk;l.shadow_soft_size=r;o=bpy.data.objects.new('n',l);c.objects.link(o);o.location=p;o.parent=ust;return o
def kapali(*C): # yalnız verilen kümeler görünür
    for c in SET:c.hide_render=c not in C
SET=[]
def set_(ad):c=kume(ad);SET.append(c);return c
def kesit(L): # L=[(başlangıç, ad)..] → kes(t)
    return lambda t:[a for s,a in L if t>=s][-1] if t>=L[0][0] else L[0][1]
# --- çarpışma testi mankeni: eklem noktalarından kurulur ---
def uzat(o,p,q): # z ekseni boyunca birim parça p→q
    p,q=Vector(p),Vector(q);d=q-p;o.rotation_mode='QUATERNION';o.location=p;y=d.to_track_quat('Z','Y')
    if o.rotation_quaternion.dot(y)<0:y.negate()
    o.rotation_quaternion=y;o.scale=(1,1,d.length)
def manken(c,ten,eklem,isaret):
    K={};uzuv=dict(kol=(.52,.44),onkol=(.44,.33),bacak=(.8,.6),baldir=(.6,.4),boyun=(.42,.4))
    def cap(ad,a,b):
        P=[(max(0,.02),a*.55)]+[(.02+.1*math.sin(x),a*(.55+.45*math.sin(x))) for x in(.5,1.,1.5)]+[(.5,(a+b)/2*1.06)]+[(.9+.08*(1-math.cos(x)),b*(.5+.5*math.cos(x))) for x in(.2,.8,1.3)];return torna(ad,P,ten,c,n=28)
    for ad,n_ in(('kol',2),('onkol',2),('bacak',2),('baldir',2),('boyun',1)):K[ad]=[cap('mk_'+ad,*uzuv[ad]) for _ in range(n_)]
    def kure(ad,s,mt):
        me=bpy.data.meshes.new(ad);b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=24,radius=1.);b.to_mesh(me);b.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=nes(ad,me,c,mt);o.scale=s;return o
    K['ek']=[kure('mk_ek',(r,)*3,eklem) for r in(.6,.6,.48,.48,.78,.78,.64,.64)];K['el']=[kure('mk_el',(.34,.52,.62),eklem) for _ in(0,1)];K['ayak']=[kure('mk_ayak',(.5,1.15,.42),eklem) for _ in(0,1)]
    K['govde']=kure('mk_govde',(1.75,1.25,3.),ten);K['gogus']=kure('mk_gogus',(1.95,1.3,1.6),ten);K['kalca']=kure('mk_kalca',(1.7,1.35,1.2),ten);K['bas']=kure('mk_bas',(1.02,1.22,1.4),ten)
    K['isr']=[]
    for s in(-1,1): # baş yanında hedef işareti
        for i,(r,mt) in enumerate(((.5,isaret[0]),(.36,isaret[1]),(.18,isaret[0]))):o=sil('mk_isr',r,.05,(s*(.97+.02*i),0,.05),mt,c,'X',32,K['bas']);o.matrix_parent_inverse=Matrix();K['isr'].append(o)
    hep=[o for v in K.values() for o in(v if isinstance(v,list) else [v])];TUM.extend(hep)
    def yon(o,p,sag,yuk): # sag: karakterin sağ ekseni, yuk: yukarı ekseni
        z_=Vector(yuk).normalized();x_=(Vector(sag)-z_*Vector(sag).dot(z_)).normalized();o.rotation_mode='QUATERNION';q=Matrix((x_,z_.cross(x_),z_)).transposed().to_quaternion()
        if o.rotation_quaternion.dot(q)<0:q.negate()
        o.rotation_quaternion=q;o.location=p
    def koy(J): # J: kalca, boyun, bas, omuz/dirsek/el/kalc/diz/bilek [2], sag (vektör)
        v=lambda k:Vector(J[k]);sag=Vector(J['sag']);up=(v('boyun')-v('kalca'));m=v('kalca').lerp(v('boyun'),.5)
        yon(K['govde'],m,sag,up);yon(K['gogus'],v('kalca').lerp(v('boyun'),.72),sag,up);yon(K['kalca'],J['kalca'],sag,up);yon(K['bas'],J['bas'],sag,J.get('basyuk',v('bas')-v('boyun')));uzat(K['boyun'][0],J['boyun'],J['bas'])
        for i in(0,1):
            uzat(K['kol'][i],J['omuz'][i],J['dirsek'][i]);uzat(K['onkol'][i],J['dirsek'][i],J['el'][i]);uzat(K['bacak'][i],J['kalc'][i],J['diz'][i]);uzat(K['baldir'][i],J['diz'][i],J['bilek'][i])
            for k,n_ in(('omuz',0),('dirsek',2),('kalc',4),('diz',6)):K['ek'][n_+i].location=J[k][i]
            d=Vector(J['el'][i])-Vector(J['dirsek'][i]);yon(K['el'][i],Vector(J['el'][i])+d.normalized()*.35,sag,d);yon(K['ayak'][i],Vector(J['bilek'][i])+Vector(J.get('burun',(0,0,0)))*.55+Vector((0,0,-.25)),sag,J.get('ayakyuk',(0,0,1)))
    koy.hep=hep;return koy
def ik(a,b,l1,l2,yon): # iki parçalı uzvun orta eklemi
    a,b=Vector(a),Vector(b);d=b-a;L=min(d.length,(l1+l2)*.999);u=d.normalized();x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x));n=Vector(yon);n=(n-u*n.dot(u)).normalized();return a+u*x+n*h
def serit_(ad,mt,c,n,w): # kemer şeridi; noktalar her karede verilir
    me=ag(ad,[(0,0,i*.1+j*.01) for i in range(n) for j in(0,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],[(j,i/(n-1)) for i in range(n) for j in(0,1)],duzgun=True);o=nes(ad,me,c,mt);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.07;m.offset=0
    def koy(P,yan): # yan: genişlik yönü (tek ya da nokta başına)
        P=np.asarray(P,float);Y=np.broadcast_to(np.asarray(yan,float),P.shape);Y=Y/np.linalg.norm(Y,axis=1,keepdims=True);V=np.empty((2*len(P),3));V[::2]=P-Y*w/2;V[1::2]=P+Y*w/2;me.vertices.foreach_set('co',V.ravel());me.update()
    koy.o=o;return koy
