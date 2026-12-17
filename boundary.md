# A strict violation in dimension seven

Use physical cyclic order and the notation of the [question](question.md). All projection examples below are real, hence valid over the complex numbers. Write $e,l,h$ for the inclusions of the three consecutive summands of $\mathbb R^7=\mathbb R^2\oplus\mathbb R^2\oplus\mathbb R^3$. For parameters $a,b,c,d$ let
$$
 A=\begin{pmatrix}a&b&0\\0&c&d\end{pmatrix},\qquad
 B=A\operatorname{diag}(1,-1,1).
$$
The five projections in physical order are onto the columns of the following frames:
$$
 X_0=e-hA^\top,\quad X_1=l,\quad X_2=e,\quad
 X_3=l-hB^\top,\quad X_4=eA+lB+h.
$$
All have full column rank by their identity blocks. Products $X_i^\top X_{i+1}$ vanish, including $X_3^\top X_4=B-B$ and $X_4^\top X_0=A^\top-A^\top$. The joint span is seven-dimensional since it contains $e,l$ and the columns of $X_4$. Chord order is $X_0,X_2,X_4,X_1,X_3$.

## One small certificate

Take
$$
 (a,b,c,d)=(4/35,1/8,116/25,253/50),\qquad
 w=(232,-160,232,-160,-1,0,33)^\top.
$$
For $P_i=X_i(X_i^\top X_i)^{-1}X_i^\top$ and $S=\sum_i P_i$ the Rayleigh excess is
$$
 \frac{w^\top S w}{w^\top w}-2=
 \frac{875643996654056924897}{42153063701995944335466}>0.0207729.
$$

With $b_0=0.020648$, all leading principal minors of
$$
 b_0 I_7+[P_i,P_{i+2}]^2,\qquad i=0,\ldots,4
$$
are positive. [seven.py](seven.py) verifies these 35 signs and the quotient with rational arithmetic. The commutators are skew-adjoint, so $T_i^2<b_0$. Therefore
$$
 V>1.006\,M .
$$
The scores are nonzero, for instance the squared cosines for $X_0,X_2$ are strictly between zero and one by positive definiteness of $AA^\top$. [interpolate.py](interpolate.py) checks the example separately via integer frames and traces, using the same test as for the [family](family.md).

Adjoin a common unit direction for sites 0 and 2, all other sites zero there, then a different common direction for 1 and 3. This yields physical ranks $(3,2,3,2,3)$ in dimension eight and $(3,3,3,3,3)$ in dimension nine. Each direct summand has sum two and zero commutators. Both $V$ and $M$ are unchanged. The script verifies the enlarged matrices directly as well. No irreducibility claim is made for these extensions.

## Two-projection formula

For two projections $P,Q$ take a frame isometry $U$ for $P$. In the range/kernel splitting for $P$, write the first row of $Q$ as $(C,F)$ where $C=U^* Q U$. The only nonzero blocks of the commutator can be $F,-F^*$, and $FF^*=C-C^2$. The squared score is therefore the maximum $\mu(1-\mu)$ over the squared principal cosines $\mu$, i.e. the eigenvalues of $C$. Extra zeros make no difference. See Ma, Lemma 1 in [the sources](question.md).


## Rank reduction

We use our [earlier proof of the bound for two rays](https://github.com/DelicateNorman/pc-90247/blob/50f995fa4f04a9ac368a0e24568148f836ac48f0/exclusions.md), submitted in [#2533](https://github.com/OpenRSI-Foundation/physics-commons/issues/2533), including its [cut estimate](https://github.com/DelicateNorman/pc-90247/blob/50f995fa4f04a9ac368a0e24568148f836ac48f0/channel.md) and [first case](https://github.com/DelicateNorman/pc-90247/blob/50f995fa4f04a9ac368a0e24568148f836ac48f0/five.md). This earlier work is under review. The following explains the consequences needed here.

Remove all common eigenvectors as in Ma's Theorem B. On such lines the projections commute and at most two are occupied. The orthogonal complement reduces the projections, and any positive excess must persist there with unchanged scores. No rank can vanish in this remaining core, since deleting a vertex leaves two pairs of orthogonal neighbors with sum at most $2I$. The ranges of any two physical distance-two projections have zero intersection in the core: otherwise a common vector would be killed by the other three, hence a common eigenvector. Both ranges are in the kernel of the intervening site. Thus core ranks obey $r_i+r_{i+1}+r_{i+2}\le n$ for core dimension $n$.

If $n\le5$, each consecutive triple must contain a rank-one site and there are at least two such sites. The two-ray bound applies. For $n=6$ in a violation, there can be at most one ray. Every consecutive triple avoiding that site must consist of three twos. This leaves only $(2,2,2,2,2)$ and $(1,2,2,2,2)$ up to rotation. See the [two-by-two tests](six.md) for the unresolved cases.


## Short verification of the two-ray input

For clarity, here is an independent reading route through the part of [4] just invoked, using the four-vertex comparison of Ma, Lemma 2. If a chord has zero overlap, the Gram operator in orthonormal range frames is $I+H$ with $H$ supported on a path. Alternating signs conjugate $H$ to $-H$, so positivity gives $H\le I$ and $V\le0$. The Gram is the product of the synthesis map's adjoint and the map; its positive spectrum is that of $S$. In general conjugation by the two fifth-root phases $\exp(\pm4\pi i j/5)$ on the chord sites $j$, followed by averaging, gives $I+\cos(4\pi/5)H\succeq0$. Thus $V\le\sqrt5-2$.

Suppose $v=V>0$. With at least two rank-one vertices, choose the smallest amplitude $b$ among edges incident on these rays (amplitude means the norm of the product). On each ray the two incident squared amplitudes sum to at most one because the opposite endpoints are orthogonal. Hence all these amplitudes lie between $b$ and $\sqrt{1-b^2}$. There are at least three such edges and at least two cross. Their scores are $x\sqrt{1-x^2}$ at amplitude $x$, so $M\ge b^2(1-b^2)$. For $b\ge(\sqrt5-1)/2$ we already have $M\ge\sqrt5-2$, since $b\le1/\sqrt2$. Otherwise $M\ge b^2/(1+b)$.


Use chord order $L,U,W,R,Z$ with $UW$ on the chosen edge; here letters are projections. Write the Gram minus identity in the groups $(L,R),(U,W),Z$ as
$$
 H=\begin{pmatrix}0&X&Y\\ X^*&J&0\\Y^*&0&0\end{pmatrix},
 \quad X=\operatorname{diag}(L|_{\operatorname{ran}U},R|_{\operatorname{ran}W}),
 \qquad J=\begin{pmatrix}0&bp q^*\\ bq p^*&0\end{pmatrix},
$$
where $p,q$ are unit vectors, since the middle edge has a ray endpoint. Let $\ell=1+v$, $D=(1-b^2)(\ell^2-b^2)$. Eliminate the middle and last pivots of $I+H$ and $\ell I-H$. The former Schur complement is positive semidefinite; the latter is positive semidefinite and singular. Subtract the former from $\ell$ times the latter. The resulting matrix
$$
 (\ell^2-1)I+X\big((I+J)^{-1}-\ell(\ell I-J)^{-1}\big)X^*
$$
cannot be positive definite. On multiplying by $D/(\ell+1)$ it is $vD I$ away from the two directions $Lp,Rq$ in their separate summands. In these normalized directions direct inversion gives
$$
 \begin{pmatrix}v(D+b^2\alpha^2)&-m(\ell-b^2)\\-m(\ell-b^2)&v(D+b^2\gamma^2)\end{pmatrix},
 \qquad \alpha=\|Lp\|,\quad\gamma=\|Rq\|,\quad m=b\alpha\gamma.
$$


A missing direction would give a positive definite difference. Hence the determinant is nonpositive and
$$
 v(D+bm)\le v\sqrt{(D+b^2\alpha^2)(D+b^2\gamma^2)}\le m(\ell-b^2).
$$
Subtracting $vbm$ and dividing by $(1-b)(\ell+b)$ gives $v(1-b^2+(1+b)v)\le m$. But $m=\|LUWR\|=\|[L,U][W,R]\|\le M$ by the two-step zeros and the crossing rule. If $v>M\ge b^2/(1+b)$ this is impossible, completing the comparison.
