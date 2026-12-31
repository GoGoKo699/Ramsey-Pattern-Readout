"""Enumerate coupled vote histories for fixed illustrative axis errors."""
from itertools import product
from math import prod,log1p,exp
c=.6
for j in [20,40,60,80]:
    n=2**j
    m,L=round(n**.45),round(n**.7)
    p=c/n**.5
    e=[1/L,2/L,1/n]
    # Per site each report is correct in both experiments, wrong only in
    # the imperfect experiment, or wrong even with exact axes.
    loss=extra=0
    for outcomes in product([0,1,2],repeat=3):
        weight=prod((1-p-e[i],e[i],p)[x] for i,x in enumerate(outcomes))
        ideal=outcomes.count(2)>=2
        actual=outcomes.count(0)<=1
        loss+=weight*ideal
        extra+=weight*(actual and not ideal)
    assert abs(loss/(3*p*p-2*p**3)-1)<1e-12
    assert extra<=2*p*sum(e)+sum(e[i]*e[k] for i in range(3) for k in range(i))
    probability=exp((n-m-L)*log1p(-loss-extra))
    print(j,'bulk success',round(probability,8),'extra failures bound',round(n*extra,8))
assert abs(probability-exp(-3*c*c))<.0001
