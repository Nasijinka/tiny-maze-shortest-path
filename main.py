from os import getenv,listdir
I,O=[getenv(f'MAKEFUN_{x}_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
f=listdir(I)[0];t=iter(open(I+'/'+f).read().split()[1:]);o=''
for r in t:
 w=int(next(t))+1;g='#'.join(next(t)for _ in' '*int(r))+'#'*w
 s,e=map(g.index,'SE');v=q={s};d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-w,x+w)if g[y]!='#'}-v;v|=q;d+=1
 o+=f"{d*(e in q)or-1}\n"
open(O+'/'+f[:-2]+'out','w').write(o)