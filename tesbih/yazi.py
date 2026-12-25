# ekran yazıları (saniyeye göre) kareye basılır: yazi(resim, t)
from PIL import Image,ImageDraw,ImageFont
K,B=(44,24,12),(92,62,38)
def ss(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def yazi(im,t):
    k=im.width/1080;L=[]
    a=ss(.15,.5,t)*(1-ss(1.9,2.2,t));L+=[('33 TANE, TEK İP',540,300,84,900,K,a)]
    a=ss(8.35,8.7,t)*(1-ss(9.8,10.1,t));L+=[('SIRÇALI',526,590,82,900,K,a),('KUKA',526,680,82,900,K,a),('13-9 mm · 33 habbe',526,765,38,700,B,a)]
    a=ss(10.8,11.2,t);L+=[('Ahmet Bozkurt Savanç',540,1500,74,900,K,a),('usta imzası',540,1588,44,800,K,a)]
    im=im.convert('RGBA')
    for s,x,y,z,w,c,a in L:
        if a<=0:continue
        f=ImageFont.truetype('Montserrat.ttf',round(z*k));f.set_variation_by_axes([w]);o=Image.new('RGBA',im.size,(*c,0));d=ImageDraw.Draw(o)
        d.text((x*k,y*k),s,font=f,anchor='mm',fill=(*c,round(255*a)),stroke_width=round(z*k*.09),stroke_fill=(236,230,220,round(215*a)));d.text((x*k,y*k),s,font=f,anchor='mm',fill=(*c,round(255*a)));im=Image.alpha_composite(im,o)
    return im.convert('RGB')
if __name__=='__main__':
    L=[yazi(Image.open(f'bl/{i:04d}.png'),i/30) for i in(24,88,130,280,351)];el=Image.open('el.png').convert('RGB');w,h=L[0].size
    el=el.resize((round(el.width*h/el.height),h));x=(el.width-w)//2;L.append(el.crop((x if x>0 else 0,0,(x if x>0 else 0)+w,h)))
    S=Image.new('RGB',(w*3,h*2));[S.paste(m,(i%3*w,i//3*h)) for i,m in enumerate(L)];S.save('Tesbih_Deneme_Kareleri_v2.jpg',quality=93)
