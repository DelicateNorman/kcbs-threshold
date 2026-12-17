"""Check the fixed seven-dimensional example by rational projection matrices."""
import sympy as S
if not __debug__:raise ValueError("enable assertions")

def frames():
    A=S.Matrix([[S.Rational(4,35),S.Rational(1,8),0],
                [0,S.Rational(116,25),S.Rational(253,50)]])
    B=A*S.diag(1,-1,1)
    I=S.eye(7)
    e,l,h=I[:,:2],I[:,2:4],I[:,4:]
    return [e-h*A.T,l,e,l-h*B.T,e*A+l*B+h]

def verify(data,w,cap,goal):
    n=len(w)
    p=[a*(a.T*a).inv()*a.T for a in data]
    assert sum(p,S.zeros(n)).rank()==n
    for i,X in enumerate(p):
        assert X==X.T==X**2 and X*p[(i+1)%5]==S.zeros(n)
        Y=p[(i+2)%5]
        H=cap*S.eye(n)+(X*Y-Y*X)**2
        assert all(H[:j,:j].det(method='domain-ge')>0 for j in range(1,n+1))
    u=w.dot(sum(p,S.zeros(n))*w)/w.dot(w)-2
    assert u>goal*cap and u>S.Rational('.0207729')
    print(n,[a.cols for a in data],'excess at least',u,'ratio >',goal)

if __name__=="__main__":
    w=S.Matrix([232,-160,232,-160,-1,0,33])
    data=frames()
    for r in range(3):
        if r:
            data=[X.col_join(S.zeros(1,X.cols)) for X in data]
            for i in (r-1,r+1):
                data[i]=data[i].row_join(S.eye(7+r)[:,6+r])
            w=w.col_join(S.zeros(1,1))
        verify(data,w,S.Rational('.020648'),S.Rational('1.006'))
