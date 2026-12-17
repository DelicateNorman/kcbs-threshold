# Verifying a strict counterexample

[verify.py](verify.py) is a proposed checker for **yes** answers in dimension six, not a checker for proofs of impossibility. Run with Python 3.12 and SymPy 1.14:

~~~sh
python3 -B verify.py witness.json
~~~

Use exactly these keys in the JSON object:

* **frames** is a list of five lists in physical order. Each inner list contains one to six independent complex vectors spanning the projected range. Encode a vector by twelve integers: six real parts followed by six imaginary parts. For instance the vector $(1,i,0,0,0,0)$ is represented by $[1,0,0,0,0,0,0,1,0,0,0,0]$. Independent scaling of the vectors is immaterial.
* **test** is a nonzero complex vector in the same integer format.
* **caps** lists five strict upper bounds $b_i$ for the **squared** scores $T_i^2$, each a pair of positive integers giving numerator and denominator. Here $T_i$ uses physical sites $i,i+2$.

Replace each list of complex vectors by real rows for the listed vectors and their multiples by $i$. For the resulting row matrix $F$, test independence and use the projection $F^\top(FF^\top)^{-1}F$. This is the realification of the complex projection; it preserves operator norms, products and real quadratic forms. Check orthogonality at physical neighbors and check positive definiteness of
$$
 b_i I+[P_i,P_{i+2}]^2
$$
by all leading principal minors. For test vector $w$ require $v=w^\top(\sum_iP_i)w/(w^\top w)-2>0$ and $v^2>b_i b_{i+1}$ at every $i$. Acceptance proves $V>M$. No floating-point numbers are used.

A rejected file does not imply $V\le M$ for the tuple. If any strict counterexample exists, the [graph parametrization](six.md) and continuity allow a strict one with Gaussian rational coordinate matrices and a Gaussian rational line representative when needed. Working in orthonormal coordinates adapted to $E,L,H$, one can then clear denominators in each column and use a rational approximation to the top vector and slightly enlarged rational caps. A zero site cannot yield a strict violation. This is a density argument, not a bound on file size or running time. Exact arithmetic or parsing of very large files may require different software.

[controls.py](controls.py) exercises the same function in dimension seven on the fixed certificate and on a complex change of basis. It also checks that dimension six rejects these data, and that false bounds, dependent frames, a bad sign, a non-strict comparison and malformed inputs fail. No six-dimensional positive witness is known to us.
