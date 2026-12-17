"""Exercise the verifier, including exact dimensionality and complex coordinates."""
from copy import deepcopy
from verify import check
if not __debug__:raise ValueError("enable assertions")
E=[[280,0,0,0,-32,-35,0],[0,50,0,0,0,-232,-253]]
L=[[0,0,1,0,0,0,0],[0,0,0,1,0,0,0]]
U=[[1,0,0,0,0,0,0],[0,1,0,0,0,0,0]]
Z=[[0,0,280,0,-32,35,0],[0,0,0,50,0,232,-253]]
W=[[4,0,4,0,35,0,0],[25,928,-25,-928,0,200,0],[0,253,0,253,0,0,50]]
w=[232,-160,232,-160,-1,0,33]

def data(conv):
    return dict(frames=[[conv(x) for x in F] for F in [E,L,U,Z,W]],
                caps=[[20648,1000000] for _ in range(5)],test=conv(w))
base=data(lambda v:v+[0]*7)
tested=0
def bad(obj,n,msg):
    global tested
    try:check(obj,n)
    except ValueError as e:assert msg in str(e),str(e)
    else:raise AssertionError("accepted bad input")
    tested+=1
value=check(base,7)
assert value=="875643996654056924897/42153063701995944335466"
phased=data(lambda v:[(4 if i%2 else 3)*x for i,x in enumerate(v)]+
                      [(3 if i%2 else -4)*x for i,x in enumerate(v)])
assert check(phased,7)==value
for obj in [base,phased]:
    bad(obj,6,"integer parts")
for i in range(5):
    obj=deepcopy(base)
    obj["caps"][i]=[1,10000]
    bad(obj,7,"score cap")
    obj=deepcopy(base)
    obj['frames'][i].append(obj['frames'][i][0])
    bad(obj,7,"dependent")
obj=deepcopy(base)
obj['frames'][4][1][2]*=-1
bad(obj,7,'orthogonal')
obj=deepcopy(base)
obj['caps'][1]=[1,4]
bad(obj,7,'crossing')
bad(dict(base,test=[0]*14),7,"zero")
bad(dict(base,test=[True]+[0]*13),7,"integer parts")
cyclic=dict(frames=[[[int(i==j) for i in range(12)]] for j in range(5)],
            caps=[[1,4]]*5,test=[1]+[0]*11)
bad(cyclic,6,"nonpositive")
print("two 7D positives (one complex),",tested,"negative checks")
