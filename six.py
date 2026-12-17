"""Independent spectral comparisons for the 2x2 reduction. Numerical only."""
from numpy.linalg import qr,eigvalsh,norm,solve
import numpy as np
rng=np.random.default_rng(6184)
if not __debug__:raise ValueError("enable assertions")
I=np.eye(2)
zero=np.zeros_like(I)
def star(A):return A.conj().T
def rand(n,k):return rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
def frame(X):return qr(X)[0]
def score(vals):return np.sqrt(max(0.,np.max(vals*(1-vals))))
def compression(J,X,D):
    a=star(J)@X@J
    b=star(J)@D@J
    R=solve(np.linalg.cholesky(b),np.eye(len(b)))
    return score(eigvalsh(R@a@star(R)))
def test(A,B,J):
    # Form six-dimensional projections in physical order.
    e,l,h=np.split(np.eye(6),3,axis=1)
    Y=e@A+l@B+h
    frames=[e,l,frame(e-h@star(A)),frame(Y@J),frame(l-h@star(B))]
    P=[F@star(F) for F in frames]
    assert max(norm(X@P[i-4]) for i,X in enumerate(P))<1e-11
    V=eigvalsh(sum(P))[-1]-2
    s=np.array([norm(X@P[i-3]-P[i-3]@X,2) for i,X in enumerate(P)])
    m=max(s*np.roll(s,1))
    g=star(A)@A;h=star(B)@B
    G=I+g;K=I+h;D=I+g+h
    sv=[score(eigvalsh(solve(G,I))),
        score(np.linalg.eigvals(solve(G,g)@solve(K,h)).real),
        score(eigvalsh(solve(K,I))),compression(J,h,D),compression(J,g,D)]
    assert max(abs(s[[0,2,4,1,3]]-sv))<3e-8

    def cut(t,sign=1):
        L=1+t
        R=solve(I+solve(t*I+L*g,I)+solve(t*I+L*h,I),I)
        return eigvalsh(star(J)@(t*I+sign*t*t*L*D-R)@J)[0]
    if V>1e-8:assert abs(cut(V))<3e-10
    for t in [m,.001,.02,.2,.3,max(V*.99,0),V*1.01]:
        if t>1e-9 and abs(V-t)>1e-9:assert (V<t)==(cut(t)>0)
    return V>1e-8,V>1e-8 and cut(V*1.01,-1)<0
for r in [2,1]:
    results=[]
    for k in range(300):
        A,B=(rand(2,2)*np.exp(rng.uniform(-2,2)) for _ in range(2))
        J=I if r==2 else frame(rand(2,1))
        if k%3==0:A,B,J=A.real,B.real,J.real
        if k%5==0:B[:,0]=0
        if k%10==0:A[:]=0
        results.append(test(A,B,J))
    results.append(test(zero,zero,I[:,:r]))
    results.append(test(I,I,I[:,:r]))
    print("rank",r,len(results),"pairs; positive and wrong sign detected",np.sum(results,axis=0))
    assert np.sum(results,axis=0)[1]>100
