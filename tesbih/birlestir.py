import glob,os
from multiprocessing import Pool
from PIL import Image
from yazi import yazi
def is_(f):
    i=int(os.path.basename(f)[:4]);yazi(Image.open(f).convert('RGB').resize((1440,2560),Image.LANCZOS),i/30).save(f'out/{i:04d}.png')
if __name__=='__main__':
    F=sorted(glob.glob('bl/*.png'));eksik=sorted(set(range(360))-{int(os.path.basename(f)[:4]) for f in F});assert not eksik,f'eksik kare: {eksik}'
    os.makedirs('out',exist_ok=True);Pool().map(is_,F)
