import os,json
from statistics import*
def W(t,v):
 q=median(v)/3
 T=[a for a,b in zip(t,v) if q<b];V=[b for a,b in zip(t,v) if q<b];m=len(V)
 if m<15 or 14>T[-1]-T[0]:return'insufficient_data',None
 D=[median(V[max(0,i-2):i+3])for i in range(m)]
 g=sum(D)/m;s=0
 k=next((i+1 for i in range(m)if (s:=max(0,s+D[i]-g))>1.3*g),0)
 if not k:
  E=[i for i in range(m-5,m)if V[i]>1.2*median(V[:m-5])]
  n=len(E)
  if 1<n<6 and E[0]==m-n and T[-1]-T[m-n]<7:return'insufficient_data',None
  return'no_change',None
 z=median(D[:k]);j=k
 while j and z*1.1<D[j-1]:j-=1
 if j<6 or m-j<7 or 14>T[-1]-T[j]:return'insufficient_data',None
 a=D[j];e=median(D[-5:]);d=median(D[j:m-5])
 return('spike_recovery'if e<.8*a else'sustained_rise'if e>1.2*a and e>1.05*d else'step_stable',T[j])
i=os.environ['MAKEFUN_INPUT_DIR'];o=os.environ['MAKEFUN_OUTPUT_DIR']
f=os.listdir(i)[0];d=json.load(open(i+'/'+f))
l,x=W(*d.values())
json.dump(dict(label=l,onset_time=x),open(o+'/'+f[:-2]+'out','w'))
