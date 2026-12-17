# Can the KCBS measurement-order inequality fail in dimension six?

### Field

Quantum foundations — contextuality, sequential measurements and dimension witnesses

### Statement

For orthogonal projections $P_i=P_i^*=P_i^2$ on $\mathbb C^6$, $i\in\mathbb Z/5\mathbb Z$, assume $P_iP_{i+1}=0$. Ranks may differ. Use the operator norm and put
$$
 V=\lambda_{\max}\left(\sum_i P_i\right)-2,\qquad
 T_i=\|[P_i,P_{i+2}]\|,\qquad M=\max_i T_i T_{i+1}.
$$
Can $V>M$? Give a certified example, or prove $V\le M$ for every such tuple, including $M=0$. Here $T_i T_{i+1}$ pairs **crossing diagonals**. A general algorithm for approximating an optimum without determining which side of this strict test holds does not answer it.

This is the six-dimensional case of the lower-dimensional question in [2, §4, item 3], distinct from the optimal universal coefficient in item 4. With the accompanying bounds it determines whether the smallest dimension of a counterexample is six or seven.

### Best known result

Wu [1, v2, 14 December 2026] proves the rank-one qutrit comparison and conjectures the unrestricted inequality. The latter is false. A note by yinghuochong [2, 27 November 2026] gives a dimension-ten counterexample and explicitly raises dimensions four through nine. Ma [3, 6 December 2026] proves the rank-one result in all dimensions and the arbitrary-rank result through dimension four.

In [4] we submitted a proof through dimension five and for any two rank-one sites. Removing joint eigenvectors leaves only two possible six-dimensional profiles for a violation: $(2,2,2,2,2)$ and $(1,2,2,2,2)$ up to rotation. In the present materials we give, for review:

* A seven-dimensional example of ranks $(2,2,2,2,3)$ with $V>0.0207729$ and $M<0.020648$, so $V>1.006 M$. Two commuting extensions give a nine-dimensional example with all ranks three.
* A rationally parametrized seven-dimensional family with $M<s^2/2-s^3/5$ and $V-M>s^3/100$ for every $0<s\le1/20$.
* A reduction of the six-dimensional question to two inequalities on two-by-two positive matrices, retaining the complex line parameter in the mixed-rank case.

We found no resolution in dimension six as of 17 December 2026 UTC. The seven-dimensional example has mixed ranks and does not settle the all-rank-two case in dimension seven.

### Why it matters

Each score is the largest change in the joint outcome distribution, in total variation, when two binary Lüders measurements are reversed and the outcomes put in the same order [1, Theorem 1]. A violation of $V\le M$ requires a minimum Hilbert-space dimension. [PC-90247](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90247) instead asks for the optimal coefficient across all dimensions. Arbitrary-precision characterizations [4,5] of that coefficient do not decide this threshold, especially since ratio one is already attained by the symmetric qutrit embedded in six dimensions.


### How an answer can be checked

A positive answer can be verified from exact complex frames, a test vector giving a strictly positive Rayleigh excess and certified upper bounds for the five squared scores. Our proposed checker uses integer real and imaginary coordinates and rational caps. A negative answer needs a proof for all admissible tuples. A finite algebraic certificate could use the two-by-two reduction, but must cover both profiles and justify all boundary cases. Floating-point searches do not suffice.

### Sources

1. Shengjun Wu, [Measurement-order dependence bounds uncertainty, contextuality, entanglement detection, steering, and Bell nonlocality](https://arxiv.org/pdf/2611.24604v2), Theorems 1, 11 and Conjecture 2.
2. yinghuochong, [A Rank-3 Counterexample in Dimension 10 to the Pentagon Measurement-Order Contextuality Conjecture](https://github.com/kadeee0711/research-notes/blob/be8054fc7e0cb858f7eae83d0d854ee9229ac65c/quantum-information/2026-11-wu-kcbs-pentagon-counterexample/main.pdf), Theorem 1 and §4, item 3, p. 6 ([explicit dimension question](https://github.com/kadeee0711/research-notes/blob/77fcd29f1d828c2723c74c76f684234bbe2f7f6b/quantum-information/2026-11-wu-kcbs-pentagon-counterexample/main.tex#L253)). This note cites Wu v1.
3. Max Ma, [Commutator bounds for the KCBS pentagon in finite dimension](https://github.com/giugame/kcbs-pentagon-commutator-bound/blob/d1f1ec09959988cb5891472cf7ea39c4bbcc7708/paper/main.pdf), Lemma 1, Theorems A–C and §7.
4. Xinglang Zhang and Zhiqing Cui, [#2533](https://github.com/OpenRSI-Foundation/physics-commons/issues/2533), [proof](https://github.com/DelicateNorman/pc-90247/blob/50f995fa4f04a9ac368a0e24568148f836ac48f0/proof.pdf), pp. 7–8 and 12 for the two-ray result. Related [proposal #2448](https://github.com/OpenRSI-Foundation/physics-commons/issues/2448).
5. Denis Titov, [#2538](https://github.com/OpenRSI-Foundation/physics-commons/issues/2538), [proof](https://github.com/DTitovAI/physics-commons-research/blob/8365612166b9c94ab75af2d95e01679254f8facd/pc-90247-pentagon/proof.md), for comparison with the dimension-free problem.
