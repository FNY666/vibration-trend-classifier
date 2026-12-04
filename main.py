import os,json,statistics
def W(t,v):
 q=statistics.median(v)/3;T=[a for a,b in zip(t,v) if q<b];V=[b for a,b in zip(t,v) if q<b];m=len(V)
 if m<15 or T[-1]-T[0]<14:return'insufficient_data',None
 if sum(V[-max(1,m//3):])/max(1,m//3)<0.95*statistics.median(V[:max(1,m//3)])and max(V[:max(1,2*m//3)])<=1.3*statistics.median(V[:max(1,m//3)]):return'no_change',None
 D=[statistics.median(V[max(0,i-2):i+3])for i in range(m)];g=sum(D)/m;s=0;k=next((i+1 for i in range(m)if (s:=max(0,s+D[i]-g))>g*1.3),0)
 if not k:
  if min(V[-2:])>=1.2*statistics.median(V[:-2])and T[-1]-T[-2]<7:return'insufficient_data',None
  return'no_change',None
 z=statistics.median(D[:max(1,k//3)]);j=k
 while j and V[j-1]>z*1.1:j-=1
 c=sum(D[i]>D[i-1] for i in range(j+1,m-4))>.62*(m-j-5)
 if c:j-=1
 if j<6 or m-j<7 or T[-1]-T[j]<14:return'insufficient_data',None
 return 'spike_recovery'if statistics.median(D[j:])<0.8*D[j] else'sustained_rise'if c else'step_stable',T[j]
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');d=json.load(open(i+'/'+os.listdir(i)[0]));l,x=W(*d.values());json.dump(dict(label=l,onset_time=x),open(o+'/'+os.listdir(i)[0][:-2]+'out','w'))
