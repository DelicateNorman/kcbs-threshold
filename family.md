# A violation approaching the commuting limit

In the [seven-dimensional frames](boundary.md) set, for $0<s\le 1/20$,
$$
 a=s(6/11-13s/50),\quad b=7s/11,\quad c=1/s,\quad d=1/s+2/5 .
$$
Define $m=s^2/2-s^3/5$. We prove $T_i^2<m$ for every $i$ and
$$
 V>m+s^3/100,\qquad V-M>s^3/100 .
$$
In particular, all scores can be arbitrarily small. The family is not intended to optimize the universal ratio. The frames also give a limiting commuting tuple: rescale the second columns of $X_0,X_3$ and the second and third columns of $X_4$ by $s$ before taking the limit. Each limiting frame still has full rank and each limiting projection is diagonal in the original basis.

## Two-dimensional tests

Put $G=I+AA^\top$, $H=I+A^\top A+B^\top B$ and $F=G^{-1}$. Swapping the first two coordinate pairs and negating the central coordinate of the last triple interchanges the two sides of the construction. For chord pairs $(0,2),(2,4),(0,3)$ the squared principal cosines are respectively the eigenvalues of
$$
 F,\qquad A H^{-1} A^\top,\qquad (F A B^\top)^2 .
$$
Indeed the first two follow by projecting to site 2. For the last, the two frame Grams are $G$ and their cross Gram $AB^\top$ is symmetric. The normalized cross Gram is thus symmetric and similar to $F A B^\top$. These pairs and their reflections cover all five scores.

For any displayed two-by-two matrix with trace $t$ and determinant $p$, the two values $\mu(1-\mu)$ have sum $q=t-t^2+2p$ and product $p(1-t+p)$. Thus check
$$
 2m-q>0,\qquad m^2-mq+p(1-t+p)>0 .
$$
For the Rayleigh quotient take $w=(v,v,h_0)$ with $v=(1,-7/11)^\top$ and $h_0=(0,0,b)^\top$. Then
$$
 w^\top S w=2v^\top v+2(v-Ah_0)^\top F(v-Ah_0)
 +\big(h_0+(A+B)^\top v\big)^\top H^{-1}\big(h_0+(A+B)^\top v\big).
$$
Check that this exceeds $(2+m+s^3/100)w^\top w$.

Substitute $s=1/(20+x)$, so $x\ge0$. The seven tests now have rational functions with numerator and denominator having nonnegative coefficients and positive constant terms after cancellation. [family.py](family.py) verifies this exactly and prints the degrees. No root sampling is required.

## Independent integer certificate

[interpolate.py](interpolate.py) does not use the two-dimensional tests or the reflection symmetry. It uses integer polynomial frames with **rows** spanning the same ranges, scaling individual vectors by positive factors. The test vector is scaled by $11(20+x)$. At each site, write the projection as $N_i/d_i$ using the adjugate and determinant of its row Gram. The denominators are strictly positive by the identity blocks of the original frames and the positive scalings. The entries of the row frames have degree at most two, so the determinant and all entries of $N_i$ have degree at most $4r_i$ where $r_i$ is the rank.


The first test clears denominators in the Rayleigh comparison. For a chord set $C=[N_i,N_{i+2}]$, $K=CC^\top$, $m=n/b_0$ where $b_0=100(20+x)^3$, and $Q=n(d_i d_{i+2})^2$. Write $T=\operatorname{tr}K$. The nonzero eigenvalues of $K$ come in pairs, and there are at most two pairs since one endpoint has rank two. Padding with zeros, the two scores before normalization are each counted twice. Thus the two tests for this chord are
$$
 4Q-b_0 T>0,\qquad
 8Q^2-4Q b_0 T+b_0^2(T^2-2\operatorname{tr}(K^2))>0 .
$$
They are the sum and product tests for the two gaps, scaled by two and eight.

The Rayleigh polynomial has degree at most $4\sum r_i+2+3=49$. Each chord uses at most five frame rows in total, so $\deg C\le20$ and $\deg K\le40$. Both tests have degree at most 86. For each of the eleven polynomials the script recovers its ordinary coefficients multiplied by $86!$ from the values at $0,\ldots,86$ via Newton differences. All coefficients are nonnegative and the constant terms positive. Two extra evaluations are checked independently of the fit. This finite interpolation is exact by the degree bounds.
