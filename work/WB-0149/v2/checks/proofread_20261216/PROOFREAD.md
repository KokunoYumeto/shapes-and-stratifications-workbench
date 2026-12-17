# Proofread of E_IVA_COLLARS_v2rw: the next version of hexagon:2612.00413

Text: 0b908e63a49f51988a31936e7347b26bfd1a35612a3dde958e27e14212217798
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-16
Verdict: matches

Precise reading by Claude Opus 5.5 (Anthropic) at effort max, in place of Gemini's: main's answer (b) of 15 Dec 2026, 21:19 UTC, and
QUEUE_20261215.md 21:48 UTC (Gemini's rewrite as the base text, fork 1's line-by-line reading in place of Gemini's precise re-reading,
then its whole reading, the gate and main's reading of what is new). Gemini has had no compute since 11 Dec; the rule of 14 Dec lets the
second reading go ahead without it. The rewrite was read line by line against the posted version 1 (a sentence diff and a word diff),
each step of each proof followed by hand against the cited statements, the sources on disk opened, the finite controls rerun, every
problem listed with its line and fix, the authorship measured by a word diff; then the whole proofread against
WHAT_MATHEMATICIANS_CARE_ABOUT.md. The reading was done on 16 Dec 2026 between about 01:20 and 01:45 UTC, between the steps of the Tome
II.A posting.

## Who made the rewrite
"Gemini's rewrite" is the text of the audit run AUDITS_2 (GPT-6 Astra (OpenAI), ChatGPT Pro mode, 9-10 Dec 2026; final of 10 Dec 13:51
UTC, items/CJ_058/AUDITS_2_20261209_CJ058_v2.tex), staged by Gemini 4 Neon (Google) at extra high effort on 10 Dec. Gemini's staged text
keeps 96.7% of the run's words. Gemini's own changes: the authorship section in place of the run's "Computational supplement"
paragraph and its CC0 footnote, a citation of the Additif's entry, and the bibliography's form (sorted, no bold volumes, the author
version of Waldhausen-Jahren-Rognes). The run's records (RESULT_DISPOSITIONS.tsv, READER_REVIEW.md) give the reason for each cut; its
separate reviewer agreed with them.

## How it was read
Gemini's rewrite (245 lines, 12 pages) against version 1 (287 lines, 15 pages), with a sentence diff and a word diff. The rewrite:
- replaced the abstract and the production paragraph;
- added a sentence crediting Waldhausen, Jahren and Rognes with the parametrized form of Lashof's collar argument (Section 2);
- put a short account before the proofs of Proposition 5.1, Lemma 6.1, Theorem 6.2, Theorem 7.1 and Proposition 7.2;
- did not repeat Proposition 5.3 (a tube presentation in the 3-sphere whose fibre over one point must have positive dimension, for
  part III of the Additif), Section 6 (the mapping cylinder of a definable scalar function, the square-collapse example and the marked
  bundle equivalence) and Corollary 8.3 (the countable presentation of the stable component group by integral two-cycles); version 1
  keeps them;
- renumbered the sections from 6 on.
Every other statement and every other proof is version 1's, word for word. Line numbers below are those of Gemini's paper.tex.

## What was checked, by section and line
- Title and abstract, checked against Theorems 1.1 (33-41), 1.2 (43-47), 6.2 (124-126), 7.1 (155-161) and Proposition 7.2 (203-205).
- Section 1 (27-46).
  - Grothendieck's Additif (28; entry Gro): cited by archive cote and sheets as in version 1; the manuscript was not opened (not
    checked).
  - The definitions of strict collars, of the simplicial sets E and U and of the concordance group G (30-32): read; they are what the
    proofs use.
  - Courte-Porcelli (39): source opened (arXiv:2506.06110, PDF pp. 31-35): Section 6.2 "Tori" (n >= 6), (6.12) the stable group
    (Z/2)[t_1^{+-1}, ..., t_n^{+-1}]/(Z/2)[1] on p. 34, Lemma 6.16 (smooth and topological agree) and Lemma 6.17 (stabilization an
    isomorphism) on p. 34, both from Hatcher's Theorem 3.1.
  - The intrinsic outer face of the torus cone (46): local homology of B x (0,1].
- Section 2 (48-49): Armstrong opened (Comment. Math. Helv. 45, 1970): Theorem 2 on p. 123, its proof on pp. 123-124, "pointed out to me
  by Professor R. K. Lashof". Waldhausen-Jahren-Rognes opened (author version): on p. 8, just before Definition 1.1.3, they note that
  Armstrong's argument extends word for word to parametrized families of TOP collars and, with PL isotopies, of PL collars.
- Section 3 (51-77), Theorem 1.1, checked by hand.
  - lambda_s(r) = min{r + as, (1+r)/2}: lambda_s(1) = 1, lambda_s(0) = as, increasing, image [as, 1]; the inverse
    max{v - as, 2v - 1} checked on both pieces (the switch at r = 1 - 2as); lambda_0 = id; jointly PL in (r, s).
  - Q_s pastes along depth one with the identity; its image omits exactly the depths [0, as).
  - D_s(d): the seam value e(b, as) = Q_s(d(b, 0)); the two images meet only there; the inverses paste; the collar interior is open on
    both sides of the seam; the extension to t = 2 uses the extension of d; D_0(d) = d and D_1(d) is the fixed subcollar e(b, at),
    itself strict.
  - Over simplices: a p-simplex of E x Delta[1] gives s affine in the parameter, so D is a simplicial homotopy from the identity to a
    constant, in both conventions.
  - The free action of G on E (extension past the outer face by the upper-face map), U = E/G degreewise, the action bisimplicial set
    (translation groupoids with unique arrows; E contractible) and |U| ~ BG by realizing in either direction.
  - The torus formula (75-77): Courte-Porcelli as above. Shiota opened (arXiv:1002.1508v3): Theorem 2.1 (the o-minimal Hauptvermutung
    with marked subpolyhedra) on p. 5; Theorem 2.2 on pp. 6-7 and its Complement on p. 7 (uniqueness of definable triangulations up to
    a definable isotopy ending in a PL map); Lemma 1.2 on p. 3 and Lemma 3.3 on p. 37 (extension of the field). The locator said
    "Theorem 2.1 with complement": the Complement belongs to Theorem 2.2 (problem 3). Burghelea-Lashof (Theorems 6.1-6.2): not on
    disk, not checked.
- Section 4 (79-86), Theorem 1.2, checked by hand: the dilation conjugates h_s agree with the identity at radius s; displacement at most
  the diameter of the subcone (the Alexander trick, uniform on finite families); h = k C(a) splits off Homeo_def(B); evaluation at the
  upper end splits the cylinder group as G x Homeo_def(B); restriction to the base is an equivalence on the cone, so the homotopy fibre
  of collapse is G. The fibre-preserving automorphisms (b, h_b(t)) contract by linear interpolation, so the torus class (1,0,...,0) is
  not of that form.
- Section 5 (88-106).
  - Proposition 5.1, checked by hand step by step: the quotient metric (an isometric action; equal images give one orbit); the
    tautological family closed and proper; complete regularity; Chapman-Ferry (opened as the page image of p. 605: Proposition 7.1, a completely
    regular map onto a locally finite-dimensional space whose point-inverses have locally contractible homeomorphism groups is a locally
    trivial bundle) and Edwards-Kirby (Corollary 1.1: Homeo(M) of a compact manifold is locally contractible; opened) give the bundle; trivial over
    disks, hence a Serre fibration. The ambient group is contractible by coning; Chernavskii's small extension and covering isotopy
    theorems (not on disk, not checked) give open orbits and the fibration; the stabilizer splits as P_TOP(B) times a contractible
    kernel; so the face component has type BP_TOP(B). The rational representative and the transfer argument for semialgebraic fillings
    (Hardt's triviality theorem: not on disk, not checked) read and found sound.
  - Example 5.2, checked by hand: C_s is a PL disk (three rectangles meeting along intervals; a cone in the topological sense, not
    star-shaped about the origin); Hausdorff distances at most 2s; the points (0,2) and (0,2+s) both on the boundary and tending to p;
    one boundary arc between them passes (1,2), the other (-1,2+s), both at distance >= 1 from p, against the ball of radius 1/2.
- Section 6 (108-146).
  - Lemma 6.1, checked by hand: surjectivity; U = Y minus phi(L - O); the open neighbourhood of y missing the compact image; the slice
    height delta; O' inside phi^{-1}U inside O; the nullhomotopy through the convex half of the chart; the definable retraction from a
    full subcomplex. Lacher opened (Pacific J. Math. 35): Theorem 2.2 (UV properties) and Corollary 2.4 (for ENRs, cell-like if and only
    if LC^infinity, the mapping-cylinder condition). Siebenmann's Section 1: not on disk, not checked.
  - Theorem 6.2, checked by hand: q is proper and cell-like, also on the boundary; Siebenmann's Theorem A (not on disk, not checked)
    gives h; h preserves both ends; R(h) = (a^{-1} x id)h is within 2 eta of q; the retraction R onto G; local contractibility (Edwards-
    Kirby, opened) gives rho; the component assignment is well defined and locally constant (injectivity); the path built from g_j with
    d(g_j, q) < min{eps_j, delta_1/4, ..., delta_j/4}, the increments delta_j-small, continuity at time 0 (surjectivity); composition
    gives the monoid structure; the transfer for semialgebraic paths.
  - Corollary 6.3, checked by hand: finite definably contractible fibres are points; the continuous definable bijection of closed
    bounded sets is a homeomorphism; f_t(x) = tx + (1-t)max(0, 2x-1) fixes 0 and 1, is strictly increasing for t > 0 and collapses
    [0, 1/2] at t = 0.
- Section 7 (148-215).
  - Theorem 7.1, checked by hand: Igusa's sequence (Igusa arXiv:2112.08293, opened: Theorem 3.1 on p. 6, dim M >= 6, Wh_3 -> Wh_1^+
    -> pi_0 C(M) -> Wh_2 -> 0; Section 4.2 on p. 8: the signed invariant (-1)^k lambda_0 commutes with positive suspension); the five
    lemma for stabilization; the cofibre sequence Wh^Diff(*) smash Z_+ -> Wh^Diff(Z) -> Wh^PL(Z) (WJR Definitions 1.3.2 and 1.3.4,
    opened) and the vanishing of Wh^Diff(*) through degree two, so pi_2 Wh^Diff = pi_2 Wh^PL; Jahren's sequence (Geom. Dedicata 148,
    opened: Corollary 2.7, Igusa's exact sequence, functorial) and invariance under three-connected maps by the five lemma; Hatcher
    (Proc. Sympos. Pure Math. 32, opened: Theorem 3.1 and the paragraph after it on Pedersen's reduction to a neighbourhood of the
    three-skeleton; Corollary 5.2: a k-connected map gives a (k-2)-connected map of concordance spaces); the three-handle stage N
    (three-connected, pi_0 and pi_1 of its boundary equal to its own since n - 3 >= 3), smoothable since the obstructions lie in the
    groups of smoothings of spheres of dimension at most two; the disjunction bound inf(2r-3, r+k-2, r+2) = 0 at r = 2, k = 0 (Galvin-
    Nonino's Theorem 3.3, opened); the square s_M ext_j = pi_2 Wh^PL(j) s_N and the conclusion that ext_j and s_M are isomorphisms.
    Kirby-Siebenmann, Rourke-Sanderson, Burghelea-Lashof and Igusa 1984: not on disk, not checked.
  - The remark on Galvin-Nonino (192-201): their text opened (arXiv:2506.11905v1, pp. 16-18). Theorem 3.4 (TOP, n >= 6) allows
    r <= n - 4, or r <= n - 3 when n > 5 and pi_i(dV) -> pi_i(V) is an isomorphism for i = 0, 1; the proof of Lemma 3.2 takes r = 3 in
    V = X x J^2, n = 6; for closed connected X the boundary X x S^1 maps by pi_1 X x Z -> pi_1 X, which is not injective. So the remark is
    right; their own Remark 3.7 records that r = 2 gives only surjectivity. Their Lemma 2.13 (p. 13) has the two squares. Galvin and
    Nonino were told of the point on 4 December 2026 (SENT_LOG rows 45-46). The TOP repair (three-handle stage smoothed since TOP/O is
    2-connected and the first obstruction lies in degree four) checked.
  - Proposition 7.2, checked by hand: the lift of the first obstruction, the realization of the marked-lens classes in dimension five
    (Hatcher-Wagoner, not on disk, not checked; the framing parity through pi_1 SO(2) -> pi_1 O), the suspension compatibility (Igusa's
    Section 4.2, opened), the lift of y, the smoothing of PL five-manifolds (PL/O 6-connected), and the comparison of the two bends on
    TOP components.
- The finite controls: the run's reproduce.py (SHA-256 d43ee28d...) with the two inherited programs of version 1, rerun from a copy:
  output equal to expected.json (strip interfaces 196, inverse pairs 4,753, ordered pairs 4,704, the repaired image 3/2 at the branch
  point, 40 escaping hairpin arcs, 900 ordered pairs and 16 collapsed points of the bottom-circle map, 2 framing endpoints).
- Authorship (217-218) and bibliography (220-244): every entry is cited and every citation has an entry (script); the locators were
  compared with the sources opened above.

## Problems found, with line and fix
1. Title (audit run): "Unparametrized collars form concordance classifying spaces" is a label rather than a sentence a reader can take
   in at once. Now: "The space of unparametrized collars of a boundary is the classifying space of its concordance group".
2. Abstract (24).
   - "over an o-minimal real closed field" is now "an o-minimal expansion of a real closed field".
   - "An explicit strip insertion contracts the parametrized collars ..." described the method; it now states the result (the space of
     collars with product coordinates is contractible).
   - "Collapsing the marked bottom of a cylinder has the same concordance group as its homotopy fibre" was garbled; it now says what
     Theorem 1.2 proves, with its hypotheses (a closed PL manifold, the ends marked, definable automorphisms).
   - "For a closed real manifold" is now "a closed connected topological manifold", and "this group" (ambiguous) is now named.
   - "A compact-open model of outer faces and a Hausdorff-convergent counterexample specify the necessary family topology" said nothing
     a reader can check; removed from the abstract (the comments name Proposition 5.1 and Example 5.2).
3. Line 76: "Theorem 2.1 with complement" in Shiota is now "Theorems 2.1 and 2.2 with the Complement to Theorem 2.2": the Complement
   follows Theorem 2.2 (p. 7). Version 1 had the same locator.
4. Lines 44 and 82: "fixing its actual base" is now "fixing its base pointwise", which is what the proof uses ("If h fixes the base
   pointwise") and what the next sentence ("With the base preserved setwise") contrasts with; "the identity on the actual base" is now
   "the identity on its base".
5. Line 162: the reduction to a neighbourhood of the three-skeleton is credited to Pedersen without an entry; Pedersen's announcement
   (Bull. Amer. Math. Soc. 80, 1974, 658-660, as Hatcher cites it) is now cited.
6. Line 28: the Additif was located twice (inline and in its entry); now \cite[parts I--II]{Gro}.
7. Authorship (217-218): it credited only GPT-6 Astra and Gemini's proofreading, and did not say where the finite controls are.
   Rewritten: who found, proved, wrote, revised, proofread and checked what; where the controls are; no human check; nothing
   formalized; CC0. The author line and the metadata's AI systems now include Claude Opus 5.5 and Gemini 4 Neon; the date is "December
   2026".
No problem was found in any statement or proof.

## Cuts kept (version 1 holds them)
- Proposition 5.3: a tube presentation about a disk with a whisker in the 3-sphere whose bottom fibre over the centre has positive
  dimension, against the dimension condition of part III of the Additif. It is independent of the collar theorems and their proofs. It
  answers a separate question of the Additif; readers who want it have version 1.
- Section 6 of version 1: the mapping cylinder of a definable scalar function (Delfs-Knebusch construct such neighbourhoods; version 1
  adds a prescribed function), the square-collapse example and the marked bundle equivalence. The collar theorem assumes a collar and
  does not use them.
- Corollary 8.3: a countable presentation of the stable component group by integral two-cycles in two telescopes. It is a formal
  consequence of group completion and Hurewicz, gives no way to decide equality, and nothing in the paper uses it.
- The abstract's sentences on the Additif and on production; the "Scope and method" paragraph (its limits are stated where they apply:
  the joint parametrization in the definition of U and Example 5.2, the stabilization kernel in dimension five at the end of
  Proposition 7.2).

## Authorship of the text, measured by a word diff of the body
- The final body (abstract to the end of the authorship paragraph) has 6,142 words.
- 91.2% are version 1's, by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
- 4.5% are new in the audit run's revision, by GPT-6 Astra (OpenAI), ChatGPT Pro mode: the accounts of the proofs, the sentence on
  Waldhausen-Jahren-Rognes and the run's abstract words that remain.
- 0.5% are new in Gemini 4 Neon's staging (the opening of the authorship paragraph).
- 3.8% are new in this reading, by Claude Opus 5.5 at effort max: the title, the abstract, the authorship paragraph and the corrected
  locators and words.
- The final text keeps 74.9% of version 1's 7,474 words; the rest is the three side topics left in version 1, the abstract and the
  closing paragraph.

## Against WHAT_MATHEMATICIANS_CARE_ABOUT.md
1. Something they want to know: forgetting the coordinates of collars costs exactly the concordance group of the boundary (Theorem 1.1),
   in families over any o-minimal expansion of a real closed field and for jointly PL families; for tori of dimension at least six this
   is the classical infinite sum of copies of F_2. Theorem 7.1 identifies the PL concordance component group with pi_2 Wh^PL from
   dimension six, for nonsmoothable manifolds too, and its remark repairs a step in the proof of a published lemma (Galvin-Nonino).
2. Said first, in their terms: the title states Theorem 1.1; the abstract states the five main results with their hypotheses.
3. True and checkably so: as recorded above; the cited statements that could be opened were opened; the paper says where the finite
   controls are.
4. As short as the result allows: 12 pages; three side topics of version 1 are left there.
5. Written for a first reading: Section 2 is an overview, and the longer proofs open with a short account.
6. Credit and honesty.
   - Credited at their places: Grothendieck's Additif, Lashof and Armstrong, Waldhausen-Jahren-Rognes, Hatcher-Wagoner as recorded by
     Courte and Porcelli, Hatcher, Pedersen, Igusa, Jahren, Burghelea-Lashof(-Rothenberg), Galvin-Nonino, Siebenmann, Lacher,
     Chernavskii, Edwards-Kirby, Chapman-Ferry, Hardt, Shiota, Kirby-Siebenmann, Rourke-Sanderson and Cerf.
   - The AI systems stand in the author line.
   - One sentence says that no human has checked the paper.

## Build

pdflatex, 12 pages (posted version: 15); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the text of Gemini's rewrite (GEMINI_REWRITES/CJ58_UNPARAMETRIZED_COLLARS_v2/paper.tex) has 9 hunks, all intended; against the posted version, 22. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.
