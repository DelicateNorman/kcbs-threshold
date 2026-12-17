"""Exact interval test for 0 < s <= 1/20 via nonnegative polynomial coefficients."""
from sympy import Matrix,eye,diag,Rational as R,Symbol,Poly,cancel
if not __debug__:raise ValueError("enable assertions")
x=Symbol("x")
s=1/(20+x)
a=s*(R(6,11)-R(13,50)*s)
b=R(7,11)*s
c=1/s
d=c+R(2,5)
A=Matrix([[a,b,0],[0,c,d]])
B=A*diag(1,-1,1)
G=eye(2)+A*A.T
H=eye(3)+A.T*A+B.T*B
F=G.inv().applyfunc(cancel)
J=H.inv().applyfunc(cancel)
def positive(expr):
    p,q=cancel(expr).as_numer_denom()
    vals=[]
    for z in (p,q):
        f=Poly(z,x)
        assert f.nth(0)>0 and all(a>=0 for a in f.all_coeffs())
        vals.append(f.degree())
    return tuple(vals)

w=Matrix([1,-R(7,11)])
h=Matrix([0,0,b])
u=w-A*h
v=h+(A.T+B.T)*w
num=2*w.dot(w)+2*u.dot(F*u)+v.dot(J*v)
den=2*w.dot(w)+h.dot(h)
cap=s**2/2-s**3/5
print("test vector",positive(num-(2+cap+s**3/100)*den))
for label,Y in [('EU',F),('UW',A*J*A.T),('EZ',F*A*B.T)]:
    Y=Y.applyfunc(cancel)
    if label=='EZ': Y=(Y*Y).applyfunc(cancel)
    # Eigenvalues of Y are the two squared principal cosines.
    t=cancel(Y.trace()); p=cancel(Y.det())
    q=cancel(t-t**2+2*p)
    print(label,positive(2*cap-q),positive(cap**2-cap*q+p*(1-t+p)))
