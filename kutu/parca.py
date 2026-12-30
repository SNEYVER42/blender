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
