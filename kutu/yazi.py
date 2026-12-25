# ekran yazıları: yazi(resim, saniye, sahne)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SAHNE={'karton':[(.15,1.85,'BİR KUTU',250,92),(.3,1.85,'NASIL DOĞAR?',350,92),(2.15,3.5,'KARTON',290,96),(3.7,5.2,'KESİM',290,96),(5.4,7,'SERİ ÜRETİM',290,92),(7.3,9.8,'KATLAMA',290,96),(12.3,14.8,'TESBİHE ÖZEL',290,96),(17.5,99,'SİZİN KUTUNUZ',270,84),(17.9,99,'SİZİN LOGONUZ',370,84)],
 'deri':[(.15,1.85,'BİR KUTU',250,92),(.3,1.85,'NASIL DOĞAR?',350,92),(2.3,4.4,'AHŞAP GÖVDE',290,92),(4.7,8.2,'DERİ KAPLAMA',290,92),(8.6,10.3,'VARAK BASKI',290,92),(10.6,12,'YUMUŞAK ASTAR',290,88),(12.2,13.5,'METAL KİLİT',290,92),(13.8,15.5,'TESBİHE ÖZEL',290,92),(17.6,99,'SİZİN KUTUNUZ',270,84),(18,99,'SİZİN LOGONUZ',370,84)],
 'ahsap':[(.15,1.85,'BİR KUTU',250,92),(.3,1.85,'NASIL DOĞAR?',350,92),(2.2,6.2,'LAZER KESİM',290,92),(6.7,8.3,'PARÇALAR',290,92),(8.9,12,'GEÇMELİ BİRLEŞİM',290,82),(12.7,15.2,'TESBİHE ÖZEL',290,92),(17.5,99,'SİZİN KUTUNUZ',270,84),(17.9,99,'SİZİN LOGONUZ',370,84)]}
def ss(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def yazi(im,t,sahne='karton'):
    k=im.width/1080;im=im.convert('RGBA');o=Image.new('RGBA',im.size,(0,0,0,0));g=Image.new('RGBA',im.size,(0,0,0,0));d,e=ImageDraw.Draw(o),ImageDraw.Draw(g)
    def bas(s,x,y,z,w,a,c='mm',ar=0):
        f=ImageFont.truetype('Montserrat.ttf',round(z*k));f.set_variation_by_axes([w]);G=[f.getlength(q)+ar*z*k for q in s];X=x*k-(sum(G)-ar*z*k)/2 if c=='mm' else x*k-sum(G)
        for q,b in zip(s,G):e.text((X,y*k),q,font=f,anchor='lm',fill=(0,0,0,round(210*a)));d.text((X,y*k),q,font=f,anchor='lm',fill=(255,246,228,round(255*a)));X+=b
    for a,b,s,y,z in SAHNE[sahne]:
        u=ss(a,a+.35,t)*(1-ss(b-.3,b,t))
        if u>0:bas(s,540,y+14*(1-ss(a,a+.35,t)),z,800,u,ar=.06)
    bas('NUMUNE',1035,1835,34,700,.6,'r',.16)
    return Image.alpha_composite(Image.alpha_composite(im,g.filter(ImageFilter.GaussianBlur(9*k))),o).convert('RGB')
