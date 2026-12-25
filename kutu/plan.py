# is.json → GitHub iş matrisi
import json,os
J=json.load(open('is.json'));M=[]
for n,j in enumerate(J):
    tam=j['kare']=='tam';k=j.get('makine',20) if tam else len(j['kare'].split(','))
    k=k if tam else min(k,8);L=None if tam else j['kare'].split(',')
    for p in range(k):M.append(dict(n=n,p=p,sahne=j['sahne'],tip=j['tip'],kare=f'{p}/{k}' if tam else ','.join(L[p::k]),olcek=j.get('olcek',75 if tam else 45),ornek=j.get('ornek',40)))
print('m='+json.dumps(M))
