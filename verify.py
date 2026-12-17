"""Strict rational counterexamples. CLI accepts exactly dimension six."""
import json
from pathlib import Path
import sys
from sympy import Matrix, Rational, eye, zeros

def require(ok,why):
    if not ok:raise ValueError(why)
def vector(x,n):
    require(type(x) is list and len(x)==2*n and all(type(a) is int for a in x),
            "expected concatenated real and imaginary integer parts")
    return x
def five(x):
    require(type(x) is list and len(x)==5,"need five physical sites")
    return x
def realify(F,n):
    require(type(F) is list and 0<len(F)<=n,"invalid frame size")
    W=Matrix([vector(x,n) for x in F])
    return W.col_join((-W[:,n:]).row_join(W[:,:n]))
def fraction(x):
    require(type(x) is list and len(x)==2 and all(type(i) is int and i>0 for i in x),
            "expected positive rational pair")
    return Rational(*x)
def check(obj,n):
    require(type(obj) is dict and set(obj)=={"frames","test","caps"},"invalid fields")
    frames=[realify(f,n) for f in five(obj["frames"])]
    w=Matrix(vector(obj["test"],n))
    require(w.dot(w)>0,"zero vector")
    cap=list(map(fraction,five(obj["caps"])))
    for i,F in enumerate(frames):
        require(F*frames[(i+1)%5].T==zeros(F.rows,frames[(i+1)%5].rows),
                "adjacent ranges not orthogonal")
    P=[]
    for F in frames:
        G=F*F.T
        require(G.det(method="domain-ge")>0,"dependent frame")
        P.append(F.T*G.inv(method="DM")*F)
    for i,X in enumerate(P):
        Y=P[(i+2)%5]
        H=cap[i]*eye(2*n)+(X*Y-Y*X)**2
        for j in range(1,2*n+1):
            require(H[:j,:j].det(method="domain-ge")>0,"unverified squared score cap")

    v=w.dot(sum(P,zeros(2*n))*w)/w.dot(w)-2
    require(v>0,"nonpositive test excess")
    require(all(v*v>cap[i]*cap[i-1] for i in range(5)),"crossing comparison failed")
    return str(v)

def unique(pairs):
    data=dict(pairs)
    require(len(data)==len(pairs),"duplicate field")
    return data

if __name__=="__main__":
    try:
        if len(sys.argv)!=2:raise ValueError('usage: python3 -B verify.py witness.json')
        obj=json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=unique)
        val=check(obj,6)
    except (ValueError,TypeError,OSError) as error:
        print(json.dumps(dict(accepted=False,reason=str(error))))
        sys.exit(1)
    print(json.dumps(dict(accepted=True,dimension=6,rayleigh_excess=val)))
