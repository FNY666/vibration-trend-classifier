import os,json
from statistics import median
def W(t,v):
 q=median(v)/3
 T=[a for a,b in zip(t,v) if q<b];V=[b for a,b in zip(t,v) if q<b];m=len(V)
 if m<15 or T[-1]-T[0]<14:return'insufficient_data',None
 D=[median(V[max(0,i-2):i+3])for i in range(m)]
 g=sum(D)/m;s=0
 k=next((i+1 for i in range(m)if (s:=max(0,s+D[i]-g))>g*1.3),0)
 if not k:
  n=next((n for n in range(2,6)if min(V[m-n:])>=1.2*median(V[:m-n])),0)
  if n and T[-1]-T[m-n]<7:return'insufficient_data',None
  return'no_change',None
 z=median(D[:k//3]);j=k
 while j and V[j-1]>z*1.1:j-=1
 if j<6 or m-j<7 or T[-1]-T[j]<14:return'insufficient_data',None
 c=sum(D[i]>D[i-1] for i in range(j+1,m-5))>.62*(m-j-6)
 if c:j-=1
 return('spike_recovery'if median(D[j:])<0.8*D[j] else'sustained_rise'if c else'step_stable',T[j])
i=os.environ['MAKEFUN_INPUT_DIR'];o=os.environ['MAKEFUN_OUTPUT_DIR'];d=json.load(open(i+'/'+os.listdir(i)[0]));l,x=W(*d.values());json.dump(dict(label=l,onset_time=x),open(o+'/'+os.listdir(i)[0][:-2]+'out','w'))
