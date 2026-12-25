# karton kutu: kesim hattı → bantta akış → kurma kalıbı → tesbih → kapak. tip: siyah | beyaz
from ortak import *
from desen import KAPAK,ALT,boy
def baski(par):
    n=N('baski_'+par);a=n('TexImage',interpolation='Cubic');a.image=res(f'{TIP}_{par}.png');g=n('TexImage',interpolation='Cubic');g.image=res(f'{TIP}_{par}_altin.png',True)
    lif=n.gur(55,5);k=n.ara(g.outputs[0],.35,.65,0,1);h=n.mt('ADD',n.mt('MULTIPLY',lif,.16),n.mt('MULTIPLY',k,.5))
    return n.bag(Base_Color=n.mix(k,a.outputs[0],(.93,.58,.2)),Metallic=k,Roughness=n.mix(k,(.5,)*3,(.2,)*3),Specular_IOR_Level=.22,Normal=n.kab(h,.35,.02,invert=False))
MB={'kapak':baski('kapak'),'alt':baski('alt')};KRT=duz('karton',(.74,.71,.64),.75,doku=(30,.2,.02));IC=duz('ic',(.012,.012,.014) if SY else (.8,.77,.7),.6)
KEN=duz('kenar',(.02,.019,.02) if SY else (.7,.67,.6),.7);KAD=kadife('kadife',(.012,.012,.016) if SY else (.02,.02,.024))
KP,AL=[Karton(p,k,(MB[p],IC,KEN)) for p,k in(('kapak',KAPAK),('alt',ALT))]
YTK=kut('yatak',(ALT[0]-.35,ALT[1]-.35,.55),(0,0,.3),KAD,KUT,.16);TUM.append(YTK)
# ===== kesim hattı: tabaka +y'den gelir, kameraya (-y) akar =====
TY=(33.5,20.6);YK,YA=4.7,-4.9;a,b=TY[0]/2,TY[1]/2
def tabaka():
    e=nes('tabaka',None,MAK);kut('tb',(TY[0],TY[1],TH),(0,0,-TH/2),KRT,MAK,.004,e)
    for par,k,yy in(('kapak',KAPAK,YK),('alt',ALT,YA)):
        P=anahat(k);A,B=boy(k);nes('bs',ag('bs'+par,[(x,-y+yy,.004) for x,y in P],[tuple(range(len(P)))[::-1]],[(x/A+.5,.5-y/B) for x,y in P]),MAK,MB[par],e)
    sil('tutucu',.42,36.5,(0,-b-.35,.25),KROM,MAK,'X',24,e)
    for x in np.linspace(-15,15,9):kut('cene',(1.5,1.5,.5),(float(x),-b+.1,.42),SYH,MAK,.08,e)
    TUM.append(e);return e
TB=[tabaka() for _ in range(3)]
def yassi(par,k): # kesilmiş, düz karton
    P=[(x,-y) for x,y in anahat(k)][::-1];A,B=boy(k);n=len(P);v=[(x,y,TH) for x,y in P]+[(x,y,0) for x,y in P];me=ag('ya'+par,v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],[(x/A+.5,.5+y/B) for x,y in P]*2,[0,1]+[2]*n)
    for m in(MB[par],IC,KRT):me.materials.append(m)
    return me
YS=[yassi('kapak',KAPAK),yassi('alt',ALT)];AKIS=[nes('akis',YS[i%2],MAK) for i in range(30)];TUM+=AKIS
AN=[[(x,-y+YK) for x,y in anahat(KAPAK)],[(x,-y+YA) for x,y in anahat(ALT)]]
KES_=nes('kesik',None,MAK);TUM.append(KES_);delikli('faz',dort(a,b),AN,TH,KRT,MAK,(0,0,-TH/2),KES_)
for me,yy in zip(YS,(YK,YA)):nes('kp',me,MAK,None,KES_,(0,yy,-TH))
sil('tutucu',.42,36.5,(0,-b-.35,.25),KROM,MAK,'X',24,KES_)
# gövde: krem sac kabin, kapaklar, vidalar
for s in(-1,1):
    kut('kabin',(13,58,62),(s*28.2,20,-1),KREM,MAK,1.1)
    for y in(4,23,40):
        kut('kapi',(.5,15.5,34),(s*34.8,y,-6),KREM,MAK,.35);kut('kulp',(.9,.7,6),(s*35.4,y-5.5,0),SYH,MAK,.25)
    kut('onkapi',(9.4,.5,30),(s*28.2,-9.2,-6),KREM,MAK,.35);kut('kulp',(.7,.9,5),(s*25,-9.7,0),SYH,MAK,.25);kut('uyari',(2.6,.12,2.3),(s*29,-9.5,15),SAR,MAK,.05)
    for x in(-3.8,3.8):
        for z in(-19,7):sil('v',.35,.3,(s*28.2+x,-9.5,z),KROM,MAK,'Y',6)
    kut('ray',(1.1,64,2.6),(s*20.6,20,1.6),ALU,MAK,.15);dizi(kut('zincir',(.55,.9,.75),(s*19.4,-10,.35),CEL,MAK,.18),46,(0,1.35,0))
    for y in(-10.6,10.6):sil('kolon',1.15,34,(s*18.6,y,8),KROM,MAK,'Z')
    kut('ustray',(2.2,40,2.2),(s*20.6,-32,-1.1),ALU,MAK,.15);kut('ayak',(2.6,2.6,34),(s*20.6,-48,-19),ALU,MAK,.2)
kut('ust',(70,31,17),(0,8,37),KREM,MAK,1.2);kut('ustserit',(70.2,.4,1.6),(0,-7.6,31),SYH,MAK,.05);kut('alt2',(46,58,26),(0,20,-22),SYH,MAK,.5);kut('masa',(38,23.5,5),(0,0,-2.62),CEL,MAK,.25)
PL=nes('plaka',None,MAK);TUM.append(PL);kut('pl',(36,23.5,3.2),(0,0,3.6),CEL,MAK,.25,PL);kut('pl2',(35,22,4),(0,0,7.2),SYH,MAK,.4,PL);kut('kalip',(34.8,22.4,.9),(0,0,1.55),KONT,MAK,.05,PL)
for x in(-12,-4,4,12):sil('cv',.75,.6,(x,-11.1,7.4),KROM,MAK,'Y',6,PL);kut('kelepce',(2.2,1.2,1.4),(x,-11.6,3.7),SYH,MAK,.15,PL)
for A in AN:
    k=bpy.data.curves.new('bicak','CURVE');k.dimensions='2D';k.fill_mode='NONE';k.extrude=.55;k.materials.append(KROM);s=k.splines.new('POLY');s.points.add(len(A)-1);s.points.foreach_set('co',np.c_[np.array(A),np.zeros(len(A)),np.ones(len(A))].ravel());s.use_cyclic_u=True;nes('bicak',k,MAK,None,PL,(0,0,.6))
for yy,k in((YK,KAPAK),(YA,ALT)):
    for x in np.arange(-10,11,5):kut('sun',(3.2,k[1]*.55,.75),(float(x),yy,.78),SUN,MAK,.12,PL)
# giriş masası: kayışlar, miller, baskı tekerleri, mastarlar
kut('gmasa',(38,56,1),(0,76.5,-1.4),ALU,MAK,.15)
for i,x in enumerate((-14,-8.4,-2.8,2.8,8.4,14)):kut('kayis',(1.7,60,.5),(x,48,-.42),MVK if i%2 else BYK,MAK,.12)
TEK=[]
for y,z,rr in((52,2.05,2.),(61,2.05,2.)):
    sil('mil',.55,40,(0,y,z),KROM,MAK)
    for x in(-14,-8.4,-2.8,2.8,8.4,14):o=sil('teker',rr,1.5,(x,y,z),LAS,MAK);sil('gobek',.95,1.7,(x,y,z),ALU,MAK);TEK.append((o,rr));TUM.append(o)
    for s in(-1,1):kut('yatak2',(1.8,3.4,5),(s*18.9,y,1.6),ALU,MAK,.25);sil('kol',.9,1.6,(s*18.9,y,5),SYH,MAK,'Z',10)
MER=[]
for z,mt,yn in((1.95,KROM,1),(-2.,KROM,-1)):o=sil('merdane',1.9,37,(0,45,z),mt,MAK);MER.append((o,yn/1.9));TUM.append(o)
for s in(-1,1):
    for y in(56.5,70):sil('mastar',.5,9,(s*17.4,y,3.6),KROM,MAK,'Z');sil('topuz',1.1,1.5,(s*17.4,y,8),SYH,MAK,'Z',12)
    sil('uzunmil',.45,34,(s*11.2,66,6.2),KROM,MAK,'Y')
sil('capraz',.45,36,(0,70,6.2),KROM,MAK);sil('capraz',.45,36,(0,56.5,6.2),KROM,MAK)
# ekran ve ikaz lambası
E_=nes('ekran',None,MAK,None,None,(24,53,22),(-.25,0,-.55+PI));kut('ek',(12,1.6,8.4),(0,0,0),SYH,MAK,.4,E_);kut('cam',(10.4,.1,6.8),(0,-.85,0),isik('cam',(.03,.07,.13),1.2),MAK,.05,E_);sil('askı',.8,14,(0,.8,-9),ALU,MAK,'Z',20,E_)
for i,(h,c) in enumerate(((3.2,(.05,.4,1.)),(4.6,(.05,.4,1.)),(2.4,(1.,.08,.05)),(4.,(.1,.8,.9)),(3.6,(.1,.8,.9)))):kut('cub',(1.1,.1,h),(-3.6+i*1.8,-.92,-2.6+h/2),isik('c%d'%i,c,4.),MAK,.02,E_)
for i,c in enumerate(((.05,.9,.15),(1.,.6,.03),(1.,.05,.03))):sil('lamba',1.1,2.2,(30,0,48+i*2.4),isik('l%d'%i,c,5. if i==0 else .5),MAK,'Z',24)
# çıkış bandı
kut('bant',(38,62,.8),(0,-44.5,-.55),LAS,MAK,.3);BT=[]
for y in(-13.2,-75):sil('bm',1.5,38,(0,y,-1.6),SYH,MAK)
for y,z in((-13.8,5.2),(-19.5,6.4)):
    sil('cm',.6,41,(0,y,z),KROM,MAK)
    for s in(-1,1):kut('cmy',(1.4,2.4,z+2.5),(s*20.6,y,z/2),ALU,MAK,.2)
for x in(-13,-6.5,0,6.5,13):kut('kulak',(1.2,8,.12),(x,-16.6,4.3),CEL,MAK,.03,None,(.42,0,0))
CIKIS=[o for o in MAK.objects if o.name.split('.')[0] in('cm','cmy','kulak')] # kesim yakın planında önü kapatmasın
kut('zemin',(500,500,1),(0,0,-37),duz('zem',(.2,.2,.19),.45,doku=(1.5,.12,.1)),MAK);kut('duvar',(500,1,220),(0,-150,60),duz('dv1',(.42,.42,.4),.8),MAK);kut('duvar',(500,1,220),(0,170,60),duz('dv2',(.42,.42,.4),.8),MAK)
for x in(-60,0,60):kut('pencere',(34,.4,46),(x,168.5,60),isik('pn%d'%x,(.8,.9,1.),5.),MAK,.1)
# ===== kurma kalıbı: piston kartonu çerçeveden aşağı iter, duvarlar kendiliğinden kalkar =====
YF={'alt':-7.6,'kapak':6.6};G_=.42;DEL=[dort(k[0]/2+G_,k[1]/2+G_,0,YF[p]) for p,k in(('alt',ALT),('kapak',KAPAK))]
delikli('tabla',dort(24,17),DEL,1.4,ALU,FRM,(0,0,-.76));kut('fgovde',(50,36,1),(0,0,-16),SYH,FRM,.2);PIS={}
for s in(-1,1):kut('fyan',(3,36,34),(s*25.8,0,-17.5),KREM,FRM,.6);kut('fon2',(48,2.2,32),(0,s*18.4,-17.5),KREM,FRM,.6)
for p,k in(('alt',ALT),('kapak',KAPAK)):
    y0=YF[p];X,Y=k[0]/2+G_,k[1]/2+G_
    for s in(-1,1):
        sil('form',.32,k[0]-.6,(0,y0+s*(Y+.02),-.4),KROM,FRM,'X');sil('form',.32,k[1]-.6,(s*(X+.02),y0,-.4),KROM,FRM,'Y')
        kut('mesnet',(3.4,3,1.3),(s*(X+6.6),y0,.66),SYH,FRM,.18);sil('mv',.5,.5,(s*(X+6.6)-.8,y0,1.5),KROM,FRM,'Z',6);sil('mv',.5,.5,(s*(X+6.6)+.8,y0,1.5),KROM,FRM,'Z',6)
    e=nes('piston',None,FRM,None,None,(0,y0,0));PIS[p]=e;TUM.append(e);kut('blok',(k[0]-.5,k[1]-.5,3.2),(0,0,1.62),ALU,FRM,.12,e);kut('blok2',(k[0]-4,k[1]*.6,1.4),(0,0,3.9),SYH,FRM,.12,e);sil('kol2',.7,30,(0,0,19.5),KROM,FRM,'Z',32,e)
    for x in(-7,7):sil('kilavuz',.45,30,(x,0,19.5),KROM,FRM,'Z',24,e)
    for x in(-10,-3.4,3.4,10):sil('civata',.36,.35,(x,-k[1]*.0,4.7),KROM,FRM,'Z',6,e)
    kut('kopru',(44,4.2,3.4),(0,y0,20),ALU,FRM,.2);sil('silindir',2.1,12,(0,y0,28),ALU,FRM,'Z',40);kut('sbas',(5,5,1.4),(0,y0,22.5),SYH,FRM,.2);kut('sbas',(5,5,1.4),(0,y0,34),SYH,FRM,.2)
    for x in(-7,7):sil('burc',1.,4.4,(x,y0,20),KROM,FRM,'Z',32)
    cizgi('hortum',[(2.6,y0-1.5,24+.0),(5,y0-2.5,24.5),(8,y0-2.6,27),(10,y0-1,32),(10.5,y0,42)],.32,MVK,FRM);cizgi('hortum',[(2.6,y0-1.5,33),(5,y0-2.5,33.2),(8.5,y0-2,35),(9.4,y0,42)],.32,SYH,FRM)
    for s in(-1,1):kut('dikme',(2.6,3.4,24),(s*21.4,y0,9.4),SYH,FRM,.3)
    kut('sensor',(1.2,1.2,2.4),(X+3.2,y0-2.2,1.25),SYH,FRM,.12);kut('led',(.3,.1,.3),(X+3.2,y0-2.85,1.9),isik('led'+p,(.1,1.,.15),12.),FRM,.02)
kut('fzemin',(400,400,1),(0,0,-60),duz('fz',(.16,.16,.155),.5),FRM);kut('fduvar',(400,1,200),(0,120,30),duz('fd',(.34,.35,.34),.8),FRM)
# ===== stüdyo ve ışık =====
fon((.33,.25,.18) if SY else (.085,.135,.13))
alan(MAK,(-50,-46,60),(0,-6,0),66000,26,36,(1,.96,.9));alan(MAK,(56,-20,46),(0,10,0),42000,12,40,(.85,.93,1));alan(MAK,(0,64,58),(0,40,0),52000,50,10,(1,.97,.92));alan(MAK,(0,-40,64),(0,-40,0),42000,30,40,(.95,.98,1));alan(MAK,(-14,-24,16),(0,0,2),5200,16,3,(1,.97,.92))
alan(FRM,(-40,-40,52),(0,0,0),42000,20,30,(1,.95,.88));alan(FRM,(46,-24,34),(0,0,0),17000,8,34,(.82,.92,1));alan(FRM,(0,50,46),(0,0,4),20000,40,8,(1,.97,.92))
KESIT=[(0,2,'yakin'),(2,3.6,'giris'),(3.6,5.3,'makine'),(5.3,7.1,'bant'),(7.1,9.9,'form'),(9.9,20,'kur')];kes=lambda t:next(a for x,y,a in KESIT if x<=t<y or y==20);kz=ALT[2]+.09
K_KUR=ari((9.9,0,2,6.5,76,-40,33,41),(11.8,0,2.5,3.4,62,-34,38,40),(14.6,0,1.6,2,60,-31,45,39),(16.4,0,.5,2.6,56,-35,31,39),(18.2,0,0,2,56,-40,39,38),(20,0,0,2,60,-42,45,38))
def form(par,k,Kx,g,t): # piston ve kartonun konumu
    H=k[2];D=H+.7;ini=ss(7.45+g,8.25+g,t);cik=ss(8.4+g,9.3+g,t);zp=lerp(8.5,-D,ini) if t<8.4+g else lerp(-D,8.8,cik)
    d=max(0.,-zp) if t<8.4+g else D;PIS[par].location=(0,YF[par],zp);u=math.atan2(d,G_)/(PI/2) if d>0 else 0.
    kald=min(-D+(8.8+D)*ss(8.55+g,9.6+g,t),.12) if t>8.4+g else -d
    Kx.kok.location=(0,YF[par],kald);Kx.kok.rotation_euler=(0,0,0);Kx.kat(u,u,cl(u*1.6-.6)*.97,u*.985,u*.985)
def poz(t,sh):
    for o in KUT.objects:o.hide_render=False
    for c,v in((MAK,sh in('giris','makine','bant')),(STU,sh in('yakin','kur')),(FRM,sh=='form'),(KUT,sh in('yakin','kur','form'))):c.hide_render=not v
    ic=sh=='kur';YTK.hide_render=not(ic and t>11.65)
    for o in[IPL,IPK]+[o for o,_,_ in YAT]:o.hide_render=not(ic and t>11.9)
    SUP.location=(0,0,14)
    for o in AKIS:o.hide_render=sh!='bant'
    goster(E_,sh!='makine')
    for o in CIKIS:o.hide_render=sh=='makine'
    goster(KES_,sh=='makine' and T0[0]>=4.62)
    if sh=='yakin':
        AL.kat(1,1,1,1,1);AL.kok.location=(0,0,TH);AL.kok.rotation_euler=(0,0,0);KP.kat(1,1,1,1,1);KP.kok.location=(0,0,kz+TH);KP.kok.rotation_euler=(PI,0,0)
        u=t/2;bak((10.2-1.6*u,-1.9,2.1),15.5-1.2*u,-38-7*u,21,33,.02);kart((0,0,0,0,-42,21));SUP.location=(lerp(19,4,ss(.05,1.95,t)),-3,9);SUP.rotation_euler=(-.25,0,0)
    elif sh=='giris':
        for i,e in enumerate(TB):e.location=(0,58+i*27-(t-2)*21,0);goster(e,True)
        for o,h in TEK:o.rotation_euler=((t-2)*21/h,0,0)
        for o,h in MER:o.rotation_euler=((t-2)*21*h,0,0)
        PL.location=(0,0,9.5);u=(t-2)/1.6;bak((lerp(-2,2,u),lerp(57,53,u),2),lerp(56,50,u),lerp(118,110,u),lerp(31,27,u),42,.012,3)
    elif sh=='makine':
        y=lerp(26,0,ss(3.35,4.,t));kp=lerp(9.5,0,ss(3.95,4.5,t))+9.5*ss(4.66,5.2,t);PL.location=(0,0,kp);TB[0].location=(0,y,0);goster(TB[0],T0[0]<4.62);goster(TB[1],False);goster(TB[2],False);KES_.location=(0,0,0)
        u=(t-3.6)/1.7;bak((lerp(2,0,u),-7,lerp(6.5,3.5,ss(.55,1,u))),lerp(58,50,u),lerp(-111,-101,u),lerp(13,30,ss(.5,1,u)),40,.007,3)
    elif sh=='bant':
        for e in TB:goster(e,False)
        PL.location=(0,0,9.5);q=(t-5.3)*15
        for i,o in enumerate(AKIS):y=-9+i*7.4-q-46;o.hide_render=y>12;o.location=(.25*math.sin(i*2.3),y,.09);o.rotation_euler=(-.012,0,.012*math.sin(i*1.7))
        u=(t-5.3)/1.8;bak((lerp(1,-1,u),lerp(-30,-34,u),1),lerp(72,64,u),lerp(-66,-58,u),lerp(34,40,u),42,.009)
    elif sh=='form':
        form('alt',ALT,AL,0,t);form('kapak',KAPAK,KP,.35,t);u=(t-7.1)/2.8;bak((lerp(1,-1,u),-1,lerp(3.4,2,u)),lerp(78,68,u),lerp(-66,-54,u),lerp(33,40,u),42,.008)
    else:
        iner=ss(10.3,11.5,t);sal=1-ss(10.1,11.5,t);AL.kat(1,1,1,1,1);KP.kat(1,1,1,1,1)
        AL.kok.location=(0,0,lerp(6.,TH,iner)+.18*math.sin(t*1.7)*sal);AL.kok.rotation_euler=(.05*math.sin(t*1.3)*sal,.05*math.sin(t*1.1+1)*sal,.06*math.sin(t*.8)*sal)
        g=ss(14.7,16,t);ini=ss(15.7,17,t);aca=1-ss(14.9,16.4,t);yer=ss(10.2,11.7,t)
        KP.kok.location=(0,lerp(lerp(7.4,9.4,yer),0,g),lerp(lerp(9.5,4.6,yer)+3.4*math.sin(PI*ss(14.7,17,t))*.9,kz+TH,ini)+.18*math.sin(t*1.5+2)*(1-ss(14.8,16.4,t)));KP.kok.rotation_euler=(PI+.45*yer*aca+.05*math.sin(t*1.2+2)*sal,.04*math.sin(t+.5)*sal,0)
        YTK.location=(0,0,TH+.3+13*(1-ss(11.7,12.9,t)));tesbih(TH+.02+17*(1-ss(12.4,14.5,t)),1-ss(12.9,14.7,t),t)
        SUP.location=(lerp(-26,26,ss(17.6,19.8,t)),-3,11);SUP.rotation_euler=(-.2,0,0);k=K_KUR(t);bak(k[:3],*k[3:],.009);kart(k)
grupla('alt',AL.kok);grupla('kapak',KP.kok);grupla('yatak',YTK);grupla('tesbih',*[o for o,_,_ in YAT]);grupla('piston',*PIS.values());grupla('plaka',PL);grupla('tabaka',*TB)
basla(poz,kes,muaf=[('yatak','alt')])
