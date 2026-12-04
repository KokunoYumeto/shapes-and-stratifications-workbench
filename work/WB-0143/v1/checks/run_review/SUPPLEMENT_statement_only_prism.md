# Independent statement-only review of the concordance comparison

3 December 2026

**Partial result.** The comparison is a weak equivalence for a PL ball over every o-minimal real closed field. For every compact real PL manifold of dimension at least five, it is split injective on homotopy groups for every o-minimal expansion of the real field. I have neither a full proof nor a counterexample for the stated generality. I worked from the theorem statement and published mathematics, independently of the project's manuscripts and proof notes.

Write \(X=B\times I\), \(A=B\times\{0\}\cup\partial B\times I\), and \(C_{\rm PL},C_{\rm def}\) for the two simplicial groups. A simplex over \(P=\Delta^k\) is a self-homeomorphism of \(P\times X\) over \(P\) restricting to the identity on \(P\times A\). PL means PL on the entire product. The usual equivalence test for simplicial groups uses based simplices whose faces are all the identity, along with fillings one parameter dimension higher.

## The ball case in every degree

Choose PL coordinates \(B=[-1,1]^d\) and put \(c=(0,1)\in X\), in the relative interior of the top face. Let \(h(u,x)=(u,h_u(x))\) be a jointly PL or definable simplex over \(P=\Delta^k\), with all faces the identity when \(k>0\). Realize \(\Delta^{k+1}=CP\) with points \(q=(tu,t)\), \(u\in P,\ 0<t\leq1\), and with vertex \(q=0\). For \(D_t(x)=c+t(x-c)\), define a family \(H\) over the cone by

\[
H_q(x)=
\begin{cases}
D_t\,h_u\,D_t^{-1}(x),&x\in D_t(X),\ t>0,\\
x,&x\notin D_t(X)\text{ or }t=0 .
\end{cases}
\]

For \(0<t<1\) the interface of the smaller cylinder with its complement in \(X\) lies in \(D_t(A)\), where the two formulas agree. At \(t=1\), any limit of points coming from the outer region also lies on \(A\). Both the map and its inverse are continuous at the cone vertex because their displacements are bounded by \(t\,\operatorname{diam}(X)\). The same formula using \(h_u^{-1}\) gives the inverse. The original fixed set \(A\) is fixed throughout. All formulas are definable over the original field.

For PL input, restrict to the inner region and view the graph in the coordinates \((q,x,H_q(x))\). It is the cone with vertex \((0,c,c)\) on the graph at \(t=1\). It is therefore a finite polyhedron. The outer identity region and its closure are polyhedral as well, since the inequalities defining \(D_t(X)\) are linear in \(x,t\). Their union with the inner graph is the graph of a jointly PL homeomorphism. Scaling the parameter in the cone coordinate \(q=(tu,t)\) is essential to this verification.

At \(t=1\) we recover \(h\). Each face coned off from \(\partial P\) is the identity. For \(k=0\) the cone gives a path to the identity, and for \(k>0\) it gives the simplicial filling of the indicated cycle. Thus both simplicial groups are weakly contractible for a PL ball, with no restriction on \(k\) or the field.

## An all-degree injection over the real field

Let \(R=\mathbb R\) and \(\dim B\geq5\). Forgetting definability gives natural maps

\[
C_{\rm PL}(B)\xrightarrow{i} C_{\rm def}(B)\xrightarrow{j}
\operatorname{Sing} C_{\rm TOP}(B).
\]

Here the topological group has the compact-open topology. Compactness of \(X\) identifies jointly continuous level families over a simplex with singular simplices in that group. The composite is the classical PL-to-TOP concordance comparison. It induces an isomorphism on \(\pi_k\) in every degree. For a disconnected \(B\), a concordance preserves each component because it fixes its bottom, and one takes the finite product of the componentwise comparisons.

Consequently \((j_*i_*)^{-1}j_*\) is a left inverse to \(i_*\) on each \(\pi_k\), including the group of components. Surjectivity of \(i_*\) is equivalent here to the vanishing of \(\ker j_*\). The classical comparison supplies no definable representative for a topological null-homotopy of a definable cycle. The argument also needs an ordinary real topological manifold, so it supplies no arbitrary-field transfer.

The primary theorem is D. Burghelea and R. Lashof, *The homotopy type of the space of diffeomorphisms. II*, Trans. Amer. Math. Soc. **196** (1974), 37–50, §6, Theorem 6.2, p. 41, with proof on pp. 42–43. The opening of §6 specifies exactly the fixed bottom and vertical boundary. A. Hatcher, *Concordance spaces, higher simple-homotopy theory, and applications*, Proc. Sympos. Pure Math. **32**, Part 1 (1978), §1, p. 4, opening two paragraphs, states the dimension bound \(\dim B\ge5\) and explains the PL corner-bending identification of the two boundary conventions. His introductory paragraph on p. 3 specifies the simplicial PL model and the singular compact-open TOP model. [Burghelea–Lashof](https://doi.org/10.1090/S0002-9947-74-99951-6) · [Hatcher, pp. 3–4](https://pi.math.cornell.edu/~hatcher/Papers/ConcordanceSpaces.pdf)

## The unresolved step for a general fiber

One sufficient relative statement is the following. For every \(k\) and every definable family over \(\Delta^k\) whose restriction to \(\partial\Delta^k\times X\) is jointly PL, construct a definable deformation, through homeomorphisms over \(\Delta^k\) fixing \(A\) fiberwise, to a jointly PL family with the given boundary data held fixed. Applied to a based representative and then to a definable filling of a PL representative, it gives surjectivity and injectivity, respectively.

Shiota's o-minimal Hauptvermutung applies to compact polyhedra over the stated fields. Applied to the total prism, a comparison of polyhedra does not by itself keep the parameter projection fixed. Even a deformation preserving every face block setwise can move parameters in its interior. For instance, \((x,t)\mapsto (x,t+\tfrac12x(1-x)t(1-t))\) is a semialgebraic homeomorphism of the unit square fixing its boundary, with the second coordinate depending on \(x\). The example illustrates the missing implication and gives no counterexample to the comparison. [M. Shiota, *O-minimal Hauptvermutung for polyhedra I*, Invent. Math. **196** (2014), 163–232, Theorem 1.1](https://doi.org/10.1007/s00222-013-0467-y)

Mnëv's fragmentation theorem concerns families already PL on the total space. Applying that theorem to a definable family would require a new argument giving a definable deformation to its hypotheses, or a proof of a definable version with relative boundary control. The ball contraction above fills a family once its support is controlled in such a ball. It gives no decomposition or coherent choices of support for a general family. I did not obtain the required relative deformation in arbitrary parameter dimension. [N. Mnëv, *Combinatorial fiber bundles and fragmentation of a fiberwise PL homeomorphism*, J. Math. Sci. **147** (2007), 7155–7217](https://doi.org/10.1007/s10958-007-0537-z)
