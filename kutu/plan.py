# is.json → GitHub iş matrisi
import json,os
J=json.load(open('is.json'));M=[]
for n,j in enumerate(J):
    tam=j['kare']=='tam'
    if 'aralik' in j:L=[str(i) for a,b in j['aralik'] for i in range(a,b+1)];tam=False;k=min(20,len(L))
    else:L=None if tam else j['kare'].split(',');k=j.get('makine',20) if tam else min(len(L),8)
    for p in range(k):M.append(dict(n=n,p=p,sahne=j['sahne'],tip=j['tip'],kare=f'{p}/{k}' if tam else ','.join(L[p::k]),olcek=j.get('olcek',75 if j['kare']=='tam' else 45),ornek=j.get('ornek',40)))
print('m='+json.dumps(M))
