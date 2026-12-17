"""Standard-library independent certificate: integer row frames in physical order."""
from itertools import permutations
from math import prod,factorial
if not __debug__:raise ValueError("enable assertions")

def T(A):return list(map(list,zip(*A)))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mul(A,B):return [[dot(x,y) for y in T(B)] for x in A]
def det(A):
    n=len(A)
    return sum(prod(A[i][p[i]] for i in range(n))*
               (-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               for p in permutations(range(n)))
def projection(A):
    G=mul(A,T(A))
    d=det(G)
    assert d>0
    # Gram symmetric, hence the cofactor matrix is itself symmetric.
    H=[[(-1)**(i+j)*det([r[:j]+r[j+1:] for r in G[:i]+G[i+1:]])
        for j in range(len(G))] for i in range(len(G))]
    return mul(T(A),mul(H,A)),d
def trace(A):return sum(A[i][i] for i in range(len(A)))
def coords(p):
    a=300*p-143 # (6/11)*550*p - (13/50)*550
    E=[[550*p*p,0,0,0,-a,-350*p,0],[0,5,0,0,0,-5*p,-5*p-2]]
    L=[[0,0,1,0,0,0,0],[0,0,0,1,0,0,0]]
    U=[[1,0,0,0,0,0,0],[0,1,0,0,0,0,0]]
    Z=[[0,0,550*p*p,0,-a,350*p,0],[0,0,0,5,0,5*p,-5*p-2]]

    W=[[a,0,a,0,550*p*p,0,0],[7,11*p*p,-7,-11*p*p,0,11*p,0],
       [0,5*p+2,0,5*p+2,0,0,5]]
    w=[11*p,-7*p,11*p,-7*p,0,0,7]
    return [E,L,U,Z,W],w

def checks(A,w,cn,cd,extra):
    P=list(map(projection,A))
    D=prod(d for _,d in P)
    n=dot(w,w)
    R=0
    for i,(X,d) in enumerate(P):
        assert not any(any(r) for r in mul(A[i],T(A[i-4])))
        R+=dot(w,[dot(r,w) for r in X])*(D//d)
    yield R*cd-D*n*(2*cd+cn+extra)
    for i,(X,d) in enumerate(P):
        Y,e=P[i-3]
        V=mul(X,Y)
        C=[[V[r][j]-V[j][r] for j in range(7)] for r in range(7)]
        K=mul(C,T(C))
        # The two squared singular scores appear twice each, plus zeros.
        # Scale the two gaps to the cap by cd*(d*e)^2.
        q=cn*(d*e)**2
        H=trace(K)
        yield 4*q-cd*H
        yield 8*q*q-4*q*cd*H+cd**2*(H*H-2*trace(mul(K,K)))

def values(x):
    p=20+x
    return list(checks(*coords(p),50*p-20,100*p**3,1))


def coefficients(vals):
    # Newton forward differences. Return ordinary coefficients scaled by N!.
    N=len(vals)-1
    out=[0]*(N+1)
    p=[1]
    for k in range(N+1):
        j=vals[0]*(factorial(N)//factorial(k))
        for i,x in enumerate(p):out[i]+=j*x
        p=[a-k*b for a,b in zip([0]+p,p+[0])]
        vals=[b-a for a,b in zip(vals,vals[1:])]
    return out

if __name__=='__main__':
    # Degree <= 86; two extra values for error detection.
    data=list(map(values,range(89)))
    degrees=[]
    for column in zip(*data):
        f=coefficients(column[:87])
        assert f[0]>0 and min(f)>=0
        for x in [87,88]:assert sum(a*x**j for j,a in enumerate(f))==factorial(86)*column[x]
        degrees.append(max(i for i,c in enumerate(f) if c))
    print('11 positive polynomials, degrees',degrees)
    A,w=coords(20)
    # A claim with twice the leading coefficient fails at least one check.
    assert min(checks(A,w,100*20-20,100*20**3,1))<0
    # Bad sign in a seed row must break cyclic orthogonality.
    A[-1][1][2]*=-1
    try:list(checks(A,w,50*20-20,100*20**3,1))
    except AssertionError:pass
    else:raise AssertionError('bad sign accepted')
    print('two negative controls passed')


    E=[[280,0,0,0,-32,-35,0],[0,50,0,0,0,-232,-253]]
    Z=[[0,0,280,0,-32,35,0],[0,0,0,50,0,232,-253]]
    W=[[4,0,4,0,35,0,0],[25,928,-25,-928,0,200,0],[0,253,0,253,0,0,50]]
    fixed=[E,A[1],A[2],Z,W]
    w=[232,-160,232,-160,-1,0,33]
    assert min(checks(fixed,w,206480,10**7,1249))>0
    print('fixed example by unnormalized integer commutators passed')
