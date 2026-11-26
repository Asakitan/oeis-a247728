"""Exact cross-checks for the analytic counting proof."""
from itertools import product
def count(n, length):
    def valid(w):
        return all(a+b != c+d and a+c != b+d and a+d != b+c
                   for a,b,c,d in zip(w,w[1:],w[2:],w[3:]))
    return sum(map(valid, product(range(n+1),repeat=length)))

def add(*ps):
    out=[0]*max(map(len,ps))
    for p in ps:
        for i,c in enumerate(p):
            out[i]+=c
    return out

def mul(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            out[i+j]+=a*b
    return out

def scale(p,x):
    return [x*c for c in p]

def power(p,k):
    out=[1]
    for _ in range(k):
        out=mul(out,p)
    return out

def numerator():
    l,r=[1,-1],[1,1]
    # T=1+z d/dz sends sum (n+1)^k z^n to sum (n+1)^(k+1) z^n.
    base,pk=[0],[1]
    for k,c in enumerate([0,2,-7,8,-4,1]):
        base=add(base,scale(mul(pk,power(l,5-k)),c))
        pk=add(mul(pk,[1,k]),mul([0,1,-1],[i*v for i,v in enumerate(pk) if i]))
    return add(mul(base,power(r,2)),mul([0,0,12],mul(power(l,3),r)),
               mul([0,0,0,24],mul(power(l,2),r)),mul([0,0,0,0,12],power(l,2)))

def quasi(n):
    num=2*n**5+2*n**4+9*n**3+3*n**2+(3-3*n if n%2 else 0)
    assert num%2==0
    return num//2

if __name__=="__main__":
    got=numerator()
    assert got[:7]==[0,8,58,128,160,80,46] and not any(got[7:]),got
    for n in range(12):
        assert count(n,5)==quasi(n),n
    print("A247728: exact GF identity; 6 count checks for each parity passed.")
