# çizilen kareleri yazılarla birleştirir: deneme → tek görsel, tam → video
# is.json'da eski=[<çizim no>,..] (sonraki öncekini ezer), aralik=[[ilk,son],..]: yalnız o kareler yeniden çizilir, kalanı eski çizimden alınır
import json,glob,os,subprocess,time
from multiprocessing import Pool
from PIL import Image
from yazi import yazi
J=json.load(open('is.json'));os.makedirs('cikti',exist_ok=True)
def bir(a):
    f,o,ad,boy=a;i=int(os.path.basename(f)[:4]);im=Image.open(f).convert('RGB');yazi(im.resize(boy,Image.LANCZOS),i/30,ad).save(f'{o}/{i:04d}.png')
if __name__=='__main__':
    for n,j in enumerate(J):
        if 'eski' in j: # eski çizim sürüyorsa bitmesini bekle
          for r in j['eski']:
            while subprocess.run(['gh','api',f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{r}",'-q','.status'],check=True,capture_output=True,text=True).stdout.strip()!='completed':time.sleep(30)
            subprocess.run(['gh','run','download',str(r),'-R',os.environ['GITHUB_REPOSITORY'],'-p','k-*','-D',f'eski{n}/{r}'],check=True)
        F=sorted({os.path.basename(f):f for f in [f for r in j.get('eski',[]) for f in glob.glob(f'eski{n}/{r}/*/*.png')]+glob.glob(f'par/k-{n}-*/*.png')}.values(),key=os.path.basename);ad=f"{j['sahne']}_{j['tip']}";tam=j['kare']=='tam';o=f'yz{n}';os.makedirs(o,exist_ok=True)
        ist=set(range(j.get('sure',600))) if tam else {int(x) for x in j['kare'].split(',')};var={int(os.path.basename(f)[:4]) for f in F};assert ist<=var,f'{ad} eksik kare: {sorted(ist-var)[:20]}'
        Pool().map(bir,[(f,o,j['sahne'],(1440,2560) if tam else (540,960)) for f in F]);G=sorted(glob.glob(o+'/*.png'))
        if tam:subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',o+'/%04d.png','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-crf','16','-maxrate','15M','-bufsize','30M','-preset','slow','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',f'cikti/{ad}.mp4'],check=True)
        if tam and os.path.exists(f"ses/{j['sahne']}.mp3"): # seslendirme (0,15 sn gecikmeli) + efektler
            sn=j['sure']/30;subprocess.run(['python3','efekt.py',j['sahne'],str(sn),'fon.wav'],check=True);os.rename(f'cikti/{ad}.mp4','sessiz.mp4')
            subprocess.run(['ffmpeg','-y','-loglevel','error','-i','sessiz.mp4','-i',f"ses/{j['sahne']}.mp3",'-i','fon.wav','-filter_complex','[1:a]aresample=48000,adelay=150:all=1,volume=1.8,apad,asplit[v][k];[2:a]volume=0.5,pan=stereo|c0=c0|c1=c0[f];[f][k]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[d];[v]pan=stereo|c0=c0|c1=c0[w];[w][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(sn),'-movflags','+faststart',f'cikti/{ad}.mp4'],check=True)
        else:
            s=min(5,len(G));S=Image.new('RGB',(540*s,960*-(-len(G)//s)))
            for i,g in enumerate(G):S.paste(Image.open(g),(i%s*540,i//s*960))
            S.save(f'cikti/{ad}_deneme.jpg',quality=92)
