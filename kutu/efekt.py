# telifsiz efekt ve fon sesi (kodla sentez): python3 efekt.py <sahne> <süre> <çıktı.wav>
import numpy as np,sys
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;s,D,cik=sys.argv[1],float(sys.argv[2]),sys.argv[3];NN=int(D*SR);x=np.zeros(NN);r=np.random.default_rng(4);PI2=2*np.pi
T=lambda d:np.arange(int(d*SR))/SR
def f(a,lo=None,hi=None):
    if hi:a=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),a)
    if lo:a=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),a)
    return a
def ekle(t,a,g):
    i=int(t*SR)
    if 0<=i<NN:a=a[:NN-i];x[i:i+len(a)]+=a*g
nr=lambda a:a/(abs(a).max()+1e-9)
gur=lambda d:r.standard_normal(int(d*SR))
def vur(t,h=55,d=1.2,g=.5):u=T(d);ekle(t,np.sin(PI2*(h*u+h*.16*(1-np.exp(-u*18))))*np.exp(-u*4.5),g)
def hus(t,d=.8,g=.2,lo=300,hi=3500):u=T(d)/d;ekle(t,nr(f(gur(d),lo,hi))*np.sin(np.pi*u)**2,g)
def metal(t,h=900,d=.7,g=.2):u=T(d);ekle(t,nr(sum(np.sin(PI2*h*k*u+k)*np.exp(-u*(6+3*k)) for k in(1,1.51,2.27,2.98,4.1))),g)
def tik(t,g=.15,h=2600):u=T(.05);ekle(t,(np.sin(PI2*h*u)+.6*gur(.05))*np.exp(-u*120),g)
def surtme(t,d,g=.2,lo=900,hi=6000):u=T(d);ekle(t,nr(f(gur(d),lo,hi)*(.6+.4*np.sin(PI2*31*u)))*np.minimum(1,u/.05)*np.minimum(1,(d-u)/.2),g)
def fon(H,g,hiz=.13):u=T(D);ekle(0,sum(np.sin(PI2*h*u+k)+.5*np.sin(PI2*h*1.005*u) for k,h in enumerate(H))*(.75+.25*np.sin(PI2*hiz*u))*np.minimum(1,u/.8)*np.minimum(1,(D-u)/.8)/len(H),g)
def kalp(a,b,ar=.9,g=.3):
    t=a
    while t<b:vur(t,48,.4,g);vur(t+.22,42,.35,g*.7);t+=ar
def ruzgar(a,b,g):u=T(b-a);ekle(a,nr(f(gur(b-a),150,900))*np.minimum(1,u/1.5)*np.minimum(1,(b-a-u)/.25)*(.4+.6*u/(b-a)),g)
exec(open('efekt_'+s+'.txt').read())
u=T(D)[:NN];x*=np.minimum(1,u/.05)*np.minimum(1,(D-u)/.4);wavfile.write(cik,SR,np.int16(np.tanh(x*1.2)*26000))
