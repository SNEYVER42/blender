# ekran yazıları: yazi(resim, saniye, sahne). ses/<sahne>.json varsa tek kelime altyazı ve A/B kartı da basılır
import json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SAHNE={'ip':[(-1,2.7,'İP KOPTU!',260,120),(15.75,18.1,'HIZ SINIRI AŞILDI',260,84),(18.3,20.9,'SON ŞANS: FREN',260,92),(21.05,22.8,'DURDUN',260,120)],
 'kilit':[(-1,2.9,'NEDEN DÖNMÜYOR?',250,78),(3.3,5.4,'KİLİDİ KESELİM',250,92),(6.7,8.9,'5 KÜÇÜK PİM',250,96),(7.4,8.9,'HER BİRİ İKİ PARÇA',350,72),(9.3,11.2,'YANLIŞ ANAHTAR',250,88),(11.5,14.2,'PİMLER ARAYA GİRDİ',250,74),(12.8,14.2,'KİLİT DÖNMEZ',350,84),(15.4,17.6,'DOĞRU ANAHTAR',250,88),(18.1,21.6,'HEPSİ AYNI ÇİZGİDE',250,76),(22.5,24.1,'ARTIK DÖNER',250,92),(24.4,26.6,'AÇILDI',250,104),(28.2,99,'ANAHTAR ÇIKINCA',250,80),(28.6,99,'YİNE KİLİTLİ',350,92)],
 'tunel':[(.2,3.9,'YERİN ALTINDA',250,92),(.4,3.9,'BU NE YAPIYOR?',350,92),(4.6,8.7,'TÜNEL AÇIYOR',250,96),(9.3,10.6,'İÇİNDE NE VAR?',250,92),(10.9,13.7,'BETON HALKA DÖŞÜYOR',250,72),(14.1,16.5,'PİSTONLAR İTİYOR',250,84),(17.1,99,'VE İLERLİYOR',250,96)],
 'karton':[(.15,1.85,'BİR KUTU',250,92),(.3,1.85,'NASIL DOĞAR?',350,92),(2.15,3.5,'KARTON',290,96),(3.7,5.2,'KESİM',290,96),(5.4,7,'SERİ ÜRETİM',290,92),(7.3,9.8,'KATLAMA',290,96),(12.3,14.8,'TESBİHE ÖZEL',290,96),(17.5,99,'SİZİN KUTUNUZ',270,84),(17.9,99,'SİZİN LOGONUZ',370,84)],
 'deri':[(.15,1.85,'BİR KUTU',250,92),(.3,1.85,'NASIL DOĞAR?',350,92),(2.3,4.4,'AHŞAP GÖVDE',290,92),(4.7,8.2,'DERİ KAPLAMA',290,92),(8.6,10.3,'VARAK BASKI',290,92),(10.6,12,'YUMUŞAK ASTAR',290,88),(12.2,13.5,'METAL KİLİT',290,92),(13.8,15.5,'TESBİHE ÖZEL',290,92),(17.6,99,'SİZİN KUTUNUZ',270,84),(18,99,'SİZİN LOGONUZ',370,84)],
 'ahsap':[(.15,1.85,'BİR KUTU',250,92),(.3,1.85,'NASIL DOĞAR?',350,92),(2.2,6.2,'LAZER KESİM',290,92),(6.7,8.3,'PARÇALAR',290,92),(8.9,12,'GEÇMELİ BİRLEŞİM',290,82),(12.7,15.2,'TESBİHE ÖZEL',290,92),(17.5,99,'SİZİN KUTUNUZ',270,84),(17.9,99,'SİZİN LOGONUZ',370,84)]}
AB={'ip':('ARALIKTAN ÇIK','ALARMA BAS')}
SARI={'ip':'koptu kopuyor dokuz kilitlendi durdun yaşıyorsun sığarsın korumaz'}
BUY=lambda w:w.strip('".,:').replace('i','İ').replace('ı','I').upper()
def kelimeler(ad):
    if not hasattr(kelimeler,ad):
        W=[(w['text'],w['start']+.15,w['end']+.15) for w in json.load(open(f'ses/{ad}.json')) if w.get('type')=='word'];setattr(kelimeler,ad,W)
    return getattr(kelimeler,ad)
def ss(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def kutu_(w,h,c,a):y=Image.new('RGBA',(w,h),(0,0,0,0));ImageDraw.Draw(y).rounded_rectangle((0,0,w-1,h-1),h//4,fill=(*c,min(255,a)));return y
def damga(im): # ortada büyük çapraz NUMUNE
    k=im.width/1080;f=ImageFont.truetype('Montserrat.ttf',round(270*k));f.set_variation_by_axes([800]);w=round(1500*k);y=Image.new('L',(w,w),0);d=ImageDraw.Draw(y);ar=14*k;G=[f.getlength(q) for q in 'NUMUNE'];x=(w-sum(G)-ar*5)/2
    for q,b in zip('NUMUNE',G):d.text((x,w/2),q,font=f,anchor='lm',fill=255);x+=b+ar
    m=Image.new('L',im.size,0);y=y.rotate(52,Image.BICUBIC);m.paste(y,((im.width-w)//2,(im.height-w)//2))
    for z,a,c in((m.filter(ImageFilter.GaussianBlur(10*k)),.18,(0,0,0)),(m,.45,(225,12,18))):im.paste(c,(0,0),z.point(lambda v:round(v*a)))
    return im
def yazi(im,t,sahne='karton'):
    k=im.width/1080;im=im.convert('RGBA');im=damga(im) if sahne in('karton','deri','ahsap') else im;o=Image.new('RGBA',im.size,(0,0,0,0));g=Image.new('RGBA',im.size,(0,0,0,0));d,e=ImageDraw.Draw(o),ImageDraw.Draw(g)
    def bas(s,x,y,z,w,a,c='mm',ar=0,renk=(255,246,228)):
        f=ImageFont.truetype('Montserrat.ttf',round(z*k));f.set_variation_by_axes([w]);G=[f.getlength(q)+ar*z*k for q in s];X=x*k-(sum(G)-ar*z*k)/2 if c=='mm' else x*k-sum(G)
        for q,b in zip(s,G):e.text((X,y*k),q,font=f,anchor='lm',fill=(0,0,0,round(210*a)));d.text((X,y*k),q,font=f,anchor='lm',fill=(*renk,round(255*a)));X+=b
    for a,b,s,y,z in SAHNE[sahne]:
        u=ss(a,a+.35,t)*(1-ss(b-.3,b,t))
        if u>0:bas(s,540,y+14*(1-ss(a,a+.35,t)),z,800,u,ar=.06)
    if os.path.exists(f'ses/{sahne}.json'):
        W=kelimeler(sahne);A,B,Y=[next(b for w,b,_ in W if w==q) for q in('A:','B:','Yorumlara')]
        for i,(w,b,e_) in enumerate(W):
            if b<=t<min(W[i+1][1] if i+1<len(W) else 1e9,e_+.35) and b<A:
                sr=w.strip('".,:!?').lower() in SARI[sahne].split();p=1+.12*(1-ss(b,b+.12,t));bas(BUY(w),540,1340,(104 if sr else 92)*p,800,1,ar=.02,renk=(255,210,40) if sr else (255,255,255))
        for q,(z0,z1,yy,rk) in enumerate(((A,B,1190,(30,150,95)),(B,Y,1360,(205,60,45)))):
            u=ss(z0-.05,z0+.25,t)
            if u>0:
                yk=1 if z0<=t<z1 or t>=Y else .55;x0=80-60*(1-u);o.alpha_composite(kutu_(round(920*k),round(140*k),rk,round(240*u*yk+15*u)),(round(x0*k),round((yy-70)*k)));bas('AB'[q],x0+76,yy,104,800,u,ar=0);bas(AB[sahne][q],x0+520,yy,66,800,u,ar=.01)
        u=ss(Y,Y+.25,t)
        if u>0:bas('YORUMLARA YAZ',540,1040,80,800,u,ar=.04,renk=(255,210,40))
    return Image.alpha_composite(Image.alpha_composite(im,g.filter(ImageFilter.GaussianBlur(9*k))),o).convert('RGB')
