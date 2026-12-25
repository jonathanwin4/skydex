import numpy as np
def inverse(t,a,d):
 B=np.array([[t['b'],t['c']],[t['e'],t['f']]])
 y,x=np.linalg.solve(B,np.array([(a-t['a']+180)%360-180,d-t['d']]))
 xi=x
 for _ in range(4):
  xx=x-sum(t['dCol'+str(m)]*xi**m for m in range(4))
  yy=y-sum(t['dRow'+str(m)]*xi**m for m in range(4))
  xi=xx
 return xx-.5,yy-.5
def extract(t,n,c,b,f):
 row=t[(c-1)*5+'riuzg'.index(b)+1].data
 return row[row['field']==f][0]
