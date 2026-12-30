"""Check detector comparison and all flat words on a small torus."""
from math import comb, sqrt
from itertools import product
from fractions import Fraction as F

for m in range(1,16,2):
    for z in (F(0),F(1,10),F(1,3)):
        p, q = (1+z)/2, (1-z)/2
        derivative = sum(comb(m,k)*(k*p**(k-1)*q**(m-k) -
                         ((m-k)*p**k*q**(m-k-1) if k<m else 0))
                         for k in range(m//2+1,m+1))
        assert derivative == m*comb(m-1,m//2)*(p*q)**(m//2)
        fail = sum(comb(m,k)*p**k*q**(m-k) for k in range(m//2+1))
        assert fail >= (1-z*z)**m/4

L=3
for label in [0,1]:
    for bits in product([0,1],repeat=L*L-1):
        a = (0,)+bits
        def at(x,y):
            return a[x%L+L*(y%L)]
        def h(x,y):
            return at(x,y)^at(x+1,y)^(label if x%L==L-1 else 0)
        def v(x,y):
            return at(x,y)^at(x,y+1)
        for x,y in product(range(L),repeat=2):
            assert h(x,y)^v(x+1,y)^h(x,y+1)^v(x,y) == 0
            assert h(0,y)^h(1,y)^h(2,y) == label
            assert v(x,0)^v(x,1)^v(x,2) == 0
print("PASS majority slope, strip error bound and 512 flat words")
