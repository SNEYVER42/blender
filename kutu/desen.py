# kutu baskıları (kendi çizimimiz): python3 desen.py → {siyah,beyaz}_{kapak,alt}.png + _altin maskeleri. 1 cm = P piksel
import math,random
from PIL import Image,ImageDraw,ImageFont
P=150
KAPAK=(25.3,4.7,1.7);ALT=(25.0,4.4,2.6)
def boy(k):L,W,H=k;return L+2*H,W+2*H
def tuval(k,z):a,b=boy(k);return Image.new('RGB',(round(a*P),round(b*P)),z),Image.new('L',(round(a*P),round(b*P)),0)
def yildiz(d,w,h,s,k,c):
    # sekiz kollu yıldız ve haç örgüsü (geleneksel geometrik motif)
    s*=P;cx,cy=w/2,h/2
    for i in range(-int(w/s)-1,int(w/s)+2):
        for j in range(-int(h/s)-1,int(h/s)+2):
            x,y=cx+i*s,cy+j*s;r=s/2
            p=[]
            for n in range(16):
                q=r if n%2==0 else r*math.cos(math.pi/4)/math.cos(math.pi/8)
                a=n*math.pi/8;p.append((x+q*math.cos(a),y+q*math.sin(a)))
            d.line(p+[p[0]],fill=c,width=k,joint='curve')
            q=r*.45;p=[(x+(q if n%2==0 else q*.77)*math.cos(n*math.pi/8),y+(q if n%2==0 else q*.77)*math.sin(n*math.pi/8)) for n in range(16)]
            d.line(p+[p[0]],fill=c,width=max(2,k*2//3),joint='curve')
def sarmasik(d,w,h,c,tohum):
    r=random.Random(tohum);N=[]
    for _ in range(9000):
        x,y,b=r.uniform(0,w),r.uniform(0,h),r.uniform(.42,.8)*P
        if all((x-a)**2+(y-e)**2>((b+f)*.8)**2 for a,e,f in N):N.append((x,y,b))
    for x,y,b in N:
        t0=r.uniform(0,6.28);yon=r.choice((-1,1));o=None
        for i in range(90):
            u=i/89;a=t0+yon*u*7.4;q=b*(1-u)**.8+b*.07;pt=(x+q*math.cos(a),y+q*math.sin(a));k=b*.085*(.35+math.sin(u*3.0)*.9)
            d.ellipse([pt[0]-k,pt[1]-k,pt[0]+k,pt[1]+k],fill=c)
        k=b*.13;d.ellipse([x-k,y-k,x+k,y+k],fill=c)
        for n in range(3):
            a=t0+yon*(.5+n*1.15);q=b*(1-(.5+n*1.15)/7.4)**.8;px,py=x+q*math.cos(a),y+q*math.sin(a);e=a+yon*.9;l=b*(.5-n*.07);g=l*.27
            ux,uy=math.cos(e),math.sin(e);d.polygon([(px+ux*l*s+(-uy)*g*math.sin(s*math.pi)*i,py+uy*l*s+ux*g*math.sin(s*math.pi)*i) for i,S in((1,range(0,11)),(-1,range(10,-1,-1))) for s in[v/10 for v in S]],fill=c)
def yap(ad):
    siyah=ad=='siyah';zem=(17,17,19) if siyah else (240,235,224);mur=(52,44,40)
    for par,k in(('kapak',KAPAK),('alt',ALT)):
        im,al=tuval(k,zem);w,h=im.size;L,W,H=[v*P for v in k];d,m=ImageDraw.Draw(im),ImageDraw.Draw(al)
        if siyah:yildiz(m,w,h,1.175,9,255)
        else:sarmasik(d,w,h,mur,5 if par=='kapak' else 8)
        if par=='kapak': # üstte sade plaka + çift çerçeve + logo yeri
            pw,ph=15.2*P,W*.74;x0,y0,x1,y1=w/2-pw/2,h/2-ph/2,w/2+pw/2,h/2+ph/2;q=.42*P
            sek=lambda e:[(x0-e+q,y0-e),(x1+e-q,y0-e),(x1+e,y0-e+q),(x1+e,y1+e-q),(x1+e-q,y1+e),(x0-e+q,y1+e),(x0-e,y1+e-q),(x0-e,y0-e+q)]
            m.polygon(sek(.1*P),fill=0);d.polygon(sek(.1*P),fill=zem if siyah else (34,30,29))
            for e,kl in((.1*P,13),(-.1*P,6)):p=sek(e);m.line(p+[p[0],p[1]],fill=255,width=kl,joint='curve')
            f=ImageFont.truetype('Montserrat.ttf',round(1.75*P));f.set_variation_by_axes([700]);T='LOGONUZ';ar=.33*P;g=[f.getlength(t) for t in T];x=w/2-(sum(g)+ar*(len(T)-1))/2
            for t,b in zip(T,g):m.text((x,h/2),t,font=f,fill=255,anchor='lm');x+=b+ar
        im.save(f'{ad}_{par}.png');al.save(f'{ad}_{par}_altin.png')
if __name__=='__main__':
    for a in('siyah','beyaz'):yap(a)
    S=Image.new('RGB',(1500,900),(120,120,120))
    for i,a in enumerate(('siyah','beyaz')):
        for j,p in enumerate(('kapak','alt')):
            im=Image.open(f'{a}_{p}.png');im.paste((214,164,70),mask=Image.open(f'{a}_{p}_altin.png'));im.thumbnail((740,440));S.paste(im,(5+j*750,5+i*450))
    S.save('desen.jpg')
