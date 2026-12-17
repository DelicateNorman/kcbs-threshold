"""Exact noncommuting matrix identity in the compressed comparison."""
from sympy import Matrix as M,eye,I,Rational as R,zeros
if not __debug__:raise ValueError("enable assertions")
e,l,h=eye(6)[:,:2],eye(6)[:,2:4],eye(6)[:,4:]
def star(A):return A.conjugate().T
def proj(A):return A*(star(A)*A).inv()*star(A)
def test(A,B,t):
    U=e-h*star(A)
    W=l-h*star(B)
    Y=e*A+l*B+h
    g=star(A)*A
    k=star(B)*B
    D=eye(2)+g+k
    L=1+t
    T=(eye(2)+(t*eye(2)+L*g).inv()+(t*eye(2)+L*k).inv()).inv()
    H=(t+1)*eye(6)+h*star(h)-proj(U)-proj(W)
    assert (star(Y)*H.inv()*Y-(t*L*D-t*eye(2)+T)/(t*L**2)).expand()==zeros(2)
    return (g*k-k*g).expand()!=zeros(2)
nc=0
for t in [R(1,1000),R(11,113),R(1,4)]:
    for a in [0,1,2,I]:
        for b in [0,1,1+I]:
            nc+=test(M([[a,I],[2*a,1]]),M([[1,b],[I,0]]),t)
print("36 exact inverse comparisons,",nc,"noncommuting")
assert nc>20
