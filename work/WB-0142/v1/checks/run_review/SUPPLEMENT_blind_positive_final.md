# Independent mathematical review of the block parametrization theorem

**3 December 2026 (UTC).** I received the family-of-compact-sets formulation and then the editor's exact block-parametrization statement. I derived the finite determinant witness argument, the one-variable bound for exceptional fibres, and the closure argument from these statements. I did not read project manuscripts, generated research, or earlier audit records. After deriving the construction, I checked the published Pila–Wilkie parametrization theorem, including its ground-field hypothesis. The following is the independent result at the end of that review.

## Statement and conclusion

Let \(M\) be an o-minimal expansion of an arbitrary real closed field. Let \(P\subset [0,1]^k\) be nonempty and definably compact. Suppose \(F:P\times[0,1]^n\to[0,1]^r\) is jointly continuous and definable, and each \(F(p,\cdot)\) is \(K_0\)-Lipschitz in the maximum norm, for a common \(K_0\in M_{\ge 0}\). There are finitely many continuous definable maps \(\phi_j:[0,1]^D\to P\) covering \(P\) whose Lipschitz constants are bounded by an ordinary integer \(C_\phi\). The maps \((z,x)\mapsto F(\phi_j(z),x)\) have Lipschitz constant at most \(C(1+K_0)\) for an ordinary integer \(C\). With integer labels and the maximum product metric, these assertions also hold across charts. One may take \(D=\dim P\), or \(D=\max(1,\dim P)\) if positive dimension is preferred.

## Independent proof

Partition \(P\) into finitely many \(C^1\) cells. Each positive-dimensional cell is the image of a coordinate graph map \(\sigma:U\to P\) over an open cell \(U\subset(0,1)^d\) after selecting the free coordinates. A free coordinate has values strictly between 0 and 1. Point cells admit constant charts. Treat each remaining cell independently. Put
\[
G(u,x)=(u,F(\sigma(u),x)).
\]
This map is bounded by the unit cube and has spatial Lipschitz bound \(K_0\). Choose a definable dense open subset \(\Omega\subset U\times(0,1)^n\) where \(G\) is \(C^1\). For \(n=0\), use the singleton convention. By the fibre dimension theorem, for \(u\) outside a lower-dimensional subset, \(\Omega_u\) is dense in the spatial open cube.

For each \(u\), consider the collection \(A(u)\) of the rows of \(D_uG(u,x)\) as \(x\) ranges over \(\Omega_u\). I claim that \(A(u)\) is bounded in \(M^d\) outside a lower-dimensional definable set. This intermediate bound may depend on \(u\) and may exceed every ordinary integer.

If the claim failed, by finiteness of coordinates and definability there would be a box of parameters on which one fixed partial derivative \(\partial_iG_j(u,\cdot)\) is unbounded in absolute value on each regular fibre. Fix the other coordinates and let the \(i\)-th coordinate \(s\) vary through an interval \(I\) of length \(L>0\). For every \(B>0\), definable choice provides \(\xi(s,B)\in\Omega_{u(s)}\) where \(\lvert\partial_iG_j(u(s),\xi(s,B))\rvert>B\). Write \(h(s,B)=G_j(u(s),\xi(s,B))\). For fixed \(B\), the functions \(h,\xi\) of \(s\) are differentiable away from finitely many points. The chain rule there gives
\[
B<|\partial_s h|+K_0\|\partial_s\xi\|_\infty .
\]
The inequality uses the operator norm of the spatial differential, bounded by the slice Lipschitz constant. Thus at least one of the \(n+1\) bounded scalar functions \(h,\xi_1,\ldots,\xi_n\) has derivative \(>B/(1+K_0)\) or \(<-B/(1+K_0)\). By o-minimal uniform finiteness, the sum of the numbers of interval components of these \(2(n+1)\) definable derivative loci is bounded by one integer \(N\), uniformly in \(B\). The loci cover \(I\) up to finitely many exceptional points. One component therefore has length at least \(L/N\). On its interior the mean value theorem, using the fixed sign of the derivative and the range \([0,1]\), gives \(B L\le N(1+K_0)\). Taking a larger field element \(B\) contradicts this bound. This proves the claim.

Restrict to the definable dense set \(Q\subset U\) where the regular spatial fibre is dense and the collection \(A(u)\) is bounded. For \(u\in Q\) it contains all the coordinate rows of \(M^d\), because the first outputs of \(G\) are \(u\). Thus the supremum \(\Delta(u)\) of the absolute determinants of \(d\)-tuples of its rows exists in \(M\) and is at least 1. Choose definably a tuple \(a_1,\ldots,a_d\) whose absolute determinant exceeds \(\Delta(u)/2\), and a spatial witness \(\xi_\ell(u)\in\Omega_u\) and an output index for each row. Expressing any \(a\in A(u)\) in this basis by Cramer's rule gives
\[
|a v|\le 2d\max_{\ell}|a_\ell v| \qquad(v\in M^d).
\]
Each Cramer numerator is the determinant of another tuple of admissible rows. Neither smoothness of the choices nor an attained supremum is needed.

Apply Pila–Wilkie, Theorem 2.3, with differentiability order 1, to the bounded graph over \(Q\) of
\[
u\longmapsto \bigl(\sigma(u),\;(\xi_\ell(u),G(u,\xi_\ell(u)))_{\ell=1}^d\bigr).
\]
Include the base coordinate \(u\) as part of the graph. It is contained in a standard unit cube, and its dimension is \(d\). The theorem covers it by finitely many definable \(C^1\) maps of the open \(d\)-cube whose coordinate partials have a common bound \(H\ge1\) in the ordinary integers. Write a graph chart as \((b,\phi,(q_\ell,h_\ell)_\ell)\). In particular \(\phi=\sigma\circ b\), \(q_\ell=\xi_\ell\circ b\), and \(h_\ell=G(b,q_\ell)\).

For each parameter direction \(e_m\), apply the chain rule to the last identity at a chart point \(z\). Evaluating the component associated to row \(a_\ell\) at \(b(z)\) yields
\[
|a_\ell\,\partial_m b|\le H+K_0H .
\]
All components of the vector \(h_\ell\) are in the chart, so any change of the chosen output index is harmless. For \(x\in\Omega_{b(z)}\) the determinant estimate consequently bounds every component of \(\partial_m[G(b(z),x)]\) by \(2dH(1+K_0)\). The spatial partials are bounded by \(K_0\). The set of such \((z,x)\) is open and dense. Openness follows from continuity of \(b\), and every product box meets the set because the spatial fibre of \(\Omega\) is dense at *every* \(b(z)\in Q\). This argument permits rank-deficient graph charts.

Here is the passage from regular derivatives to the global bound. For a continuous definable function on an open cube with coordinate derivatives bounded by \(T\) on a dense open definable subset, a generic line parallel to any specified coordinate axis meets the exceptional set in finitely many points, by the fibre dimension theorem. Apply the one-variable mean value theorem on each complementary interval, and use continuity at the finitely many endpoints. The resulting \(T\)-Lipschitz bound along that line extends by continuity to all parallel lines, varying the transverse coordinates through their dense generic set. Telescope along coordinate segments. In \(m\) variables the resulting maximum-norm bound is \(mT\). The one-dimensional case uses the same interval argument directly. Thus \((z,x)\mapsto F(\phi(z),x)\) has a bound \(2d(d+n)H(1+K_0)\) on the open product, and \(\phi\) has bound \(dH\).

Each coordinate of \(\phi\) extends definably and with the same bound to the closed cube. For example, take the limit along the segment from a boundary point to the centre and use the interior Lipschitz inequality for uniqueness, continuity and preservation of the bound. Such bounded one-variable definable limits exist in \(M\). Closedness of \(P\) puts the image in \(P\); continuity of \(F\) then extends the joint estimate to the closed product. The extended chart images are definably compact and hence closed. Their finite union contains \(\sigma(Q)\), so contains \(\sigma(U)\) by density and continuity. Repeating over the finitely many cells, taking maxima of the ordinary constants, and inserting unused input coordinates for smaller cells gives the assertion. Different integer labels have distance at least 1 while the output cubes have diameter at most 1, which supplies the bound between labels.

For the compact-set consequence in the unit spatial cube, take \(F(p,x)=\operatorname{dist}_\infty(x,K_p)\). Nonempty definably compact fibres give definable minima. The distance function is 1-Lipschitz in \(x\), and its variation in \(p\) is bounded by Hausdorff distance, giving joint continuity. Conversely the supremum norm of the difference of two distance functions equals Hausdorff distance, by testing points of the two fibres. This identifies the promised chartwise Hausdorff estimate. More general bounded coordinate boxes can first be mapped to the unit cube by an affine normalization; the original unscaled coordinates need not have standard integer bounds over a non-Archimedean field.

## Scope and source

The reasoning establishes qualitative existence for each given family with the stated normalization. It uses no prescribed chart on a closed subset and supplies no relative extension theorem. The derivative bound \(C(1+K_0)\) retains the original field-valued spatial bound when \(K_0\) is infinite. No external human reviewed this derivation.

The published finite-dimensional input is J. Pila and A. J. Wilkie, *The rational points of a definable set*, Duke Mathematical Journal **133** (2006), 591–616, §2, Definitions 2.1 and 2.2 and Theorem 2.3, pp. 598–599. Its ground field in §§2–5 is explicitly an arbitrary o-minimal real closed field, and its strong bounds are ordinary-integer bounds. Its proof of Lemma 4.3 also uses a derivative witness in a single parameter direction. [Paper, §2](https://www.math.ens.psl.eu/~zchatzid/papiers/o-min-21/Pila-WIlkie.pdf#page=8).
