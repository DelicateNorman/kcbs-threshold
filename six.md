# A two-by-two formulation of the remaining question

Use chord order $(E,U,W,L,Z)=(P_0,P_2,P_4,P_1,P_3)$. Projections two steps apart have zero product. The five successive commutator scores are paired **two** steps apart to form $M$. We reduce the existence of a counterexample in dimension six to two tests with $2\times2$ matrices. The reduction does not decide the tests.

By the [rank reduction](boundary.md), choose $E,U,W,L$ of rank two and $Z$ of rank one or two. Write the ambient space as the orthogonal sum of the ranges of $E,L$ and a two-space $H$. We use $I$ of the size specified by the relevant space.

## Parameters

For any two maps $A:H\to\operatorname{ran}E$ and $B:H\to\operatorname{ran}L$, put
$$
 C=\begin{pmatrix} A\\0\\I\end{pmatrix},\quad
 F=\begin{pmatrix}0\\B\\I\end{pmatrix},\quad
 Y=\begin{pmatrix}A\\B\\I\end{pmatrix}.
$$
Take $U$ to be the orthogonal complement of $\operatorname{ran}C$ **within** $\operatorname{ran}E\oplus H$ and $W$ the analogous complement of $\operatorname{ran}F$ within $\operatorname{ran}L\oplus H$, identifying spaces with their projections. Thus their frames are $(I,0,-A^*)^\top$ and $(0,I,-B^*)^\top$ in block-column notation. They have zero intersection, and their joint orthogonal complement is exactly $\operatorname{ran}Y$. Choose $Z$ with range $Y\mathcal D$, where $\mathcal D=H$ or a complex line in $H$.

These examples suffice for strict violation. In a six-dimensional core $U,W$ have zero intersection. One can approximate their planes by such graph planes: for each plane, add $\delta I$ to the $2\times2$ block of a basis matrix in its respective endpoint space, avoiding the finitely many roots of the determinant. The combined four columns stay independent for sufficiently small $\delta$, so the projection onto their common orthogonal complement varies continuously by the frame Gram formula. Project a basis of the original $Z$ onto this complement. Independence persists and the new $Z$ converges to the original one. Strict inequalities persist by continuity.

## Scores

Put
$$
 g=A^*A,\quad h=B^*B,\quad G=I+g,\quad K=I+h,\quad D=I+g+h.
$$
For each edge take the largest $\mu(1-\mu)$ over the list below as the **squared** score; $\mu$ denotes an eigenvalue. The eigenvalues are squared principal cosines.

| Edge | Matrix for $\mu$ |
|:---|:---|
| $E,U$ | $G^{-1}$ |
| $U,W$ | $(gG^{-1})(hK^{-1})$ |
| $W,L$ | $K^{-1}$ |
| $L,Z$ | compression of $h$ relative to $D$ on $\mathcal D$ |
| $Z,E$ | compression of $g$ relative to $D$ on $\mathcal D$ |

Here compression of $h$ relative to $D$ means the generalized eigenvalues of $(J^*hJ,J^*DJ)$ for a basis matrix $J$ of $\mathcal D$. The endpoint formulas follow by normalizing the displayed frames. For the middle edge, the two compressions to $H$ are $I-G^{-1}$ and $I-K^{-1}$. Only this space contributes to the overlap, so the squared singular values follow by cycling the product, including zero eigenvalues. For $Z$ use $Y^*Y=D$. The conversion to scores is [the two-projection formula](boundary.md).


## Sign test

For $t>0$ and $\ell=1+t$ define
$$
 R(t)=\left(I+(tI+\ell g)^{-1}+(tI+\ell h)^{-1}\right)^{-1}.
$$
Then
$$
 V\le t\quad\Longleftrightarrow\quad
 J^*\big(tI+t^2\ell D-R(t)\big)J\succeq0. \tag{1}
$$
For the remaining question take $t=M$ if positive. When $M=0$ one can instead require (1) for all $t>0$, or use the dimension-independent comparison in [the earlier solution](boundary.md).

Indeed let $Q$ and $P$ project onto the columns of $C$ and $F$. We have $S-2I=Z-Q-P$ with $S$ the sum of the five projections. By conjugating with $(tI+Q+P)^{-1/2}$, $Z\preceq tI+Q+P$ is equivalent to
$$
 J^*Y^*(tI+Q+P)^{-1}YJ\preceq J^*DJ
$$
by the norm test on an orthonormal frame of $Z$. With $N=[C,F]$ set
$$
 T=\begin{pmatrix}\ell G&I\\I&\ell K\end{pmatrix}.
$$
Since $Q+P=N\operatorname{diag}(G^{-1},K^{-1})N^*$ and $C^*F=I$, the inverse above equals $(I-NT^{-1}N^*)/t$ by multiplication.


Now $B_0=[I,I]$ satisfies $B_0 T^{-1}B_0^*=I-R(t)$ by applying the same inverse formula to
$T=\operatorname{diag}(\ell G-I,\ell K-I)+B_0^*B_0$. Thus
$$
 \ell^2 Y^*NT^{-1}N^*Y
 =B_0(T-I)T^{-1}(T-I)B_0^*
 =\ell(G+K)-I-R(t)
$$
since $Y^*N=[G,K]$. Substituting gives (1).

Every pair $g,h\succeq0$ occurs by taking square roots. Simultaneous unitary conjugation lets us diagonalize $g$ and make $h$ real by one phase adjustment. In the full-plane test no further complex data are needed. In the line test we must still allow complex $J$. For any real symmetric $B_1$, a unit line vector $z=x+i y$ gives $z^*B_1 z=\operatorname{tr}(B_1(xx^\top+yy^\top))$. Every real positive semidefinite matrix of trace one in dimension two occurs this way by spectral decomposition. This gives a real disk of parameters; its boundary alone would restrict the line to real directions.
