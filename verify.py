"""Pure Python verifier for the lattice certificates. No search tables, no external modules.
Usage: python3 verify.py lattices/*.json
Only the entries G, T, H, Gram, s, r are used.
"""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

def tr(a):
    return list(map(list,zip(*a,strict=True)))

def times(a,b):
    cols=tr(b)
    return [[sum(i*j for i,j in zip(v,w,strict=True)) for w in cols] for v in a]

def scale(n,a):
    return [[n*x for x in v] for v in a]

def eye(n):
    return [[int(i==j) for i in range(n)] for j in range(n)]

def plus(a,b):
    return [[i+j for i,j in zip(v,w,strict=True)] for v,w in zip(a,b,strict=True)]

def block(mats):
    n=sum(map(len,mats))
    out=[]
    for a in mats:
        k=len(out)
        out.extend([0]*k+v+[0]*(n-k-len(v)) for v in a)
    return out

def det(a,positive=False):
    a=[v[:] for v in a]
    n=len(a)
    sign=d=1
    for i in range(n):
        if not a[i][i]:
            assert not positive
            j=next(j for j in range(i+1,n) if a[j][i])
            a[i],a[j]=a[j],a[i]
            sign=-sign
        p=a[i][i]
        if positive:
            assert p>0
        for j in range(i+1,n):
            for k in range(i+1,n):
                a[j][k],z=divmod(p*a[j][k]-a[j][i]*a[i][k],d)
                assert not z
        d=p
    return sign*d

def short(g):
    # Rational LDL^t. Descend from coordinate 7 to coordinate 0.
    a=[list(map(Q,v)) for v in g]
    n=len(g)
    for i in range(n):
        assert a[i][i]>0
        for j in range(i+1,n):
            c=a[j][i]/a[i][i]
            for k in range(i+1,n):
                a[j][k]-=c*a[i][k]
            a[j][i]=c
    v=[0]*n
    def rec(i,b):
        if i<0:
            u=tuple(v)
            norm=sum(u[j]*g[j][k]*u[k] for j in range(n) for k in range(n))
            assert norm==4-b
            if norm:
                yield norm,u
            return
        t=sum((v[j]*a[j][i] for j in range(i+1,n)),Q(0))
        p,q=t.numerator,t.denominator
        r=isqrt(int(b*q*q/a[i][i]))
        for w in range(-((r+p)//q),(r-p)//q+1):
            v[i]=w
            yield from rec(i-1,b-a[i][i]*(w+t)**2)
    yield from rec(n-1,Q(4))

def packed(v):
    # Two bit planes. Addition is coordinatewise modulo 3.
    a=b=0
    for i,z in enumerate(v):
        if z%3==1:
            a|=1<<i
        if z%3==2:
            b|=1<<i
    return a,b

def add(u,v):
    a,b=u
    c,d=v
    e=~(a|b)
    f=~(c|d)
    return (a&f)|(c&e)|(b&d),(b&f)|(d&e)|(a&c)

def sums(lists):
    s={(0,0)}
    for t in lists:
        s={add(v,w) for v in s for w in t}
    return s

# Exponents of T by which s and r act on the six E8 components.
ACTIONS=[((1,1,2,2,0,0),(1,2,0,0,2,2)),  # 181-0, 212-0, 235-0, 426-2
         ((1,1,1,1,1,1),(0,0,1,1,2,2))]  # L*

def verify(path):
    obj=json.loads(Path(path).read_text())
    g,t,h,L,s,r=[obj[k] for k in ('G','T','H','Gram','s','r')]
    for a,n in [(g,8),(t,8),(h,48),(L,48),(s,48),(r,48)]:
        assert len(a)==n and all(len(v)==n and all(type(x)==int for x in v) for v in a)
    for a in [g,L]:
        assert a==tr(a) and all(a[i][i]%2==0 for i in range(len(a)))
        assert det(a,True)==1
    assert abs(det(h))==3**24
    assert min(L[i][i] for i in range(48))==6
    assert times(times(t,g),tr(t))==g and plus(times(t,t),t)==scale(-1,eye(8))
    G=block([g]*6)
    H=times(h,G)
    assert times(H,tr(h))==scale(3,L)
    power=[eye(8),t,times(t,t)]
    assert any(times(s,h)==times(h,block([power[i] for i in a])) and
               times(r,h)==times(h,block([power[i] for i in b])) for a,b in ACTIONS)
    # The text file must hold the same Gram matrix.
    text=Path(path).resolve().parent.parent/'gram'/(Path(path).stem+'.txt')
    assert [list(map(int,v.split())) for v in text.read_text().splitlines()]==L
    theta=plus(eye(8),scale(2,t))
    assert times(theta,theta)==scale(-3,eye(8))
    # 3 times the entire unscaled ambient lattice belongs to the numerator
    # because L is self-dual. Compute the actual image of H under theta mod 3.
    U={(0,0)}
    for v in times(h,block([theta]*6)):
        w=packed(v)
        if w not in U:
            U.update([add(y,z) for y in U for z in [w,w[::-1]]])
            assert len(U)<=6561
    assert len(U)==6561
    data=list(short(g))
    assert Counter(n for n,v in data)=={2:240,4:2160}
    lab=[packed(v) for v in times([list(v) for n,v in data],theta)]
    assert (0,0) not in lab
    small=[]
    seen=set()
    for j in range(6):
        # For an unscaled integer vector w, membership iff H G w^t=0 mod 3.
        cols=tr(H)[8*j:8*j+8]
        table=defaultdict(list)
        for (n,v),z in zip(data,lab,strict=True):
            y=packed(times([v],cols)[0])
            assert y!=(0,0)
            table[z,n].append(y)
        small.append(table)
        # Zero top and norm 6: exactly theta times the roots.
        lines={packed(v) for v in times(times([v for n,v in data if n==2],theta),cols)}
        assert (0,0) not in lines and seen.isdisjoint(lines)
        seen.update(lines)
    # With zero top a single slot of norm 12 could also occur. It is impossible
    # since the projection of H mod 3 onto that slot has full rank.
    for j in range(6):
        assert len(sums([[(0,0),v,v[::-1]] for v in
                         (packed(w[8*j:8*j+8]) for w in h)]))==3**8
    count=Counter()
    trials=0
    for a,b in U-{(0,0)}:
        z=[((a>>i)&255,(b>>i)&255) for i in range(0,48,8)]
        support=[j for j in range(6) if z[j]!=(0,0)]
        count[len(support)]+=1
        assert len(support) in (5,6)
        for k in (support if len(support)==5 else [-1]):
            many=[small[j][z[j],4 if j==k else 2] for j in support]
            assert all(len(m)==(27 if j==k else 3) for j,m in zip(support,many,strict=True))
            many.sort(key=len,reverse=True)
            left=sums(many[:2] if k!=-1 else many[:3])
            right=sums(many[2:] if k!=-1 else many[3:])
            assert all(w[::-1] not in left for w in right)
            trials+=2187 if k!=-1 else 729
    assert count=={5:480,6:6080} and trials==9681120
    print(Path(path).name,'det=1 even positive min=6 C3^2 support',dict(sorted(count.items())),
          'short tuples',trials,'collisions=0')

if __name__=='__main__':
    for path in sys.argv[1:] or sorted((Path(__file__).resolve().parent/'lattices').glob('*.json')):
        verify(path)
