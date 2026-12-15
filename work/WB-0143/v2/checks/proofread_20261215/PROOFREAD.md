# Proofread of E_IVA_PL_COMPARISON_v2rw: the next version of hexagon:2612.00406

Text: a6ee96d4b970545f98be00da6046bf7ae9da478976e1028e77b42cc6e443c8b4
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Precise reading by Claude Opus 5.5 (Anthropic) at effort max, in place of Gemini's: main's answer (b) of 15 Dec 2026, 21:19 UTC
(Gemini has had no compute since 11 Dec; the rule of 14 Dec lets the second reading go ahead without it). Gemini's rewrite was read line
by line against the posted version 1, as GEMINI_in_049 asks: every step of every proof checked, the finite controls rerun, the cited
statements opened in the sources, every problem listed with its line and fix, the authorship measured by a diff. Then the whole
proofread against WHAT_MATHEMATICIANS_CARE_ABOUT.md. The reading began at 22:17 UTC and ended at 22:38 UTC on 15 Dec 2026, with a
break from 22:26 to 22:33 UTC for the commit of hexagon:2612.00265v2.

## Who made the rewrite (found at 23:15 UTC, before the commit)
"Gemini's rewrite" below is the text of the audit run AUDITS_2 (GPT-6 Astra (OpenAI), ChatGPT Pro mode, 9-10 Dec 2026; final of 10 Dec
13:51 UTC, items/CJ_047/AUDITS_2_20261209_CJ047_v2.tex), staged by Gemini 4 Neon (Google) at extra high effort on 10 Dec. Gemini's
staged text keeps 98.9% of the run's words; its own changes were the authorship section in place of the supplement paragraph and the
place of May's reference. The run's records (FINDINGS.tsv, checkpoint 23) show it found the slip in Mnev's Lemma 11. The authorship
paragraph and the metadata were corrected to say so before the commit.

## How it was read
Gemini's rewrite (198 lines, 10 pages) against version 1 (187 lines, 10 pages), with a sentence diff and a word diff. Gemini changed the
title and the abstract; rewrote the opening of Section 1 (the Additif motivation and a sentence on earlier unpublished work removed);
added page locators for Shiota, Mnev, May and Rourke-Sanderson; put a short account before the proofs of Proposition 3.1, Lemmas 4.1,
5.1 and 6.1 and Proposition 7.1; added a footnote on Mnev's Lemma 11; renamed Section 8 and replaced its opening on the quadratic
approximation bound by one sentence; and replaced the closing tests and production notes by two sentences on scope and an authorship
paragraph. Every statement and every proof is version 1's except the sentences under "Problems". Line numbers below are those of the
final upload TeX (199 lines); "rewrite line" means Gemini's paper.tex.

## What was checked, by section and line
- Title and abstract (21-23), checked by hand against Theorem 1.1 (28-30) and Example 8.1 (166-182).
- Section 1 (24-34).
  - Grothendieck's Additif (25, 193): cited by archive cote and sheets as in version 1 and in hexagon:2612.00413; the manuscript was not
    opened (not checked).
  - The companion paper hexagon:2612.00405v1 (25, 31, 192): source opened (its TeX). Theorem 1.1 (Lipschitz resolution), Theorem 1.4 (a
    based semialgebraic family over the real field whose graph family no homeomorphism of the parameter square makes Hausdorff-Lipschitz;
    a noninjective Lipschitz map does), Theorem 3.1 (marked factorization), Theorem 4.1 (finite-join resolution) and Corollary 8.3
    (coefficient extension of definable homeomorphism groups is a weak equivalence); the numbering checked against its sections.
  - Theorem 1.1 (28-30): checked by hand against its proof (157-161).
  - Shiota (33): source opened (arXiv:1002.1508v3, 17 Feb 2010): Theorem 2.1 on p. 5 (definably homeomorphic compact polyhedra with
    marked subpolyhedra are PL homeomorphic); Theorem 2.2 on pp. 6-7 ((1) a definable function made PL by a definable homeomorphism from a
    polyhedron, given compact definable subsets made polyhedra; (2) for a triangulated X, Y = X and a definable isotopy from the identity
    preserving P); Section 1 with Lemmas 1.1-1.2 on pp. 1-5.
  - Mnev (33): source opened (arXiv:0708.4039v3, 16 Sep 2007; its PDF pages are its printed pages): Propositions 4 and 5 on pp. 21-22;
    Lemma 3 on p. 23, its proof (a parametric Alexander trick) on pp. 24-27; Lemma 8 on pp. 67-68; Section 12 on pp. 84-86; Proposition
    57 on pp. 89-90.
- Section 2 (35-38): read against the proofs; it describes them correctly.
- Section 3 (40-59), Proposition 3.1, checked by hand.
  - The triangulated chain M -> N over L.
  - The finite configuration (affine independence, faces, carriers, coverage, agreeing vertices) and its transfer to F by quantifier
    elimination.
  - h' = v h u^{-1} from the vertex correspondences.
  - u_0, v_0 over the identity, preserving the fixed cells and agreeing on the pointwise marks and on Z x dP.
  - The coning of a boundary map of a convex product cell: its cone segments project to (1-t)b_sigma + tp, and the map and its inverse
    are PL by starring. The order of extension makes u_s and v_s agree where required.
  - The conjugation by a path from beta to the identity; injectivity by imposing the F-PL boundary in the formula.
  - Not checked (sources not on disk): May's Theorem 17.1 and Proposition 17.4 with pp. 67-69, and Rourke-Sanderson's Theorems
    2.14-2.15 with pp. 17-19. The facts used are standard: simplicial groups are Kan, their homotopy groups are computed by based
    simplices with fillings, and the chain subdivision theorem holds.
- Section 4 (61-84), Lemma 4.1, checked by hand.
  - The clock T: continuous at d' = 3, maps [0,d'] onto [0,1], slopes between 1/D and 1, 1-Lipschitz in the maximum norm.
  - The variation estimates 2dmL delta and 2dmDL delta, and the bound (1+2dmD)L.
  - T(3,3t) = t on fixed faces.
  - The join estimate a(1+sup|z|) delta, dividing by t_i >= 1/a, and the graph distance (1+K) delta.
  - The use of the companion's Theorems 1.1, 3.1 and 4.1.
- Section 5 (86-101), Lemma 5.1, checked by hand: the reflection double; the Lebesgue number and threshold argument that merges touching
  balls; the recursion for the buffers M_j; the transfer from the reals through the real algebraic numbers to R.
- Section 6 (103-139), Lemma 6.1, checked by hand.
  - The Hudson functions f^{av+i} and their values at the block endpoints.
  - The footnote: Mnev's p. 86 opened. There h_j(v_i) = 1 for i < j, so h_V = 1 - lambda_V, and the last jump of each block is
    (lambda_{V-1} + lambda_V)/M, supported in two stars. The inclusive prefix gives increments lambda_i/m.
  - R at q = 0 and q = T_u, its values in I and the spatial Lipschitz bound c. A(u,s) strictly increasing from 0 to T_u, with A(0,s) = s
    and A(1,s) = D_0 s.
  - The contraction constant cL < 1. A definable continuous contraction of a closed bounded cube over R has a unique fixed point, found by
    minimizing ||T(t) - t||.
  - The explicit inverse, bijectivity and joint PL dependence; u = 0 gives V.
  - The bands at u = 1: on 2j <= q <= 2j+1 the first function is min{f^{j+1}, max(f^j, q-2j)}; it is constant on the plateaus.
  - The subdivision at the band endpoints divided by D_0; |S_sigma| <= k, and S_tau is contained in S_sigma on faces.
  - H_q H_p^{-1} fixes the complement of the open balls and preserves each ball and its marked sectors. H_p^{-1}(C) does not depend on
    p, which gives the product cells D_C x sigma.
- Section 7 (141-155), Proposition 7.1, checked by hand.
  - Shiota's Theorem 2.2(1)-(2) on the double (p. 6) and Theorem 2.1 (p. 5) for the source cells.
  - The coning on product cells (the Alexander trick, as in Mnev's Lemma 3).
  - The map G between convex balls with a common barycentre, jointly PL by starred subdivisions; the collar.
- Proof of Theorem 1.1 (157-161), checked by hand.
  - Based representatives through Lemma 4.1 and the straight homotopy from g to the identity.
  - Injectivity through Proposition 3.1 and the filling part of Proposition 7.1.
  - Coefficient extension by two-out-of-three in the commuting square.
- Section 8 (163-187), Example 8.1, checked by hand.
  - F_p = x + ab x(1-x)/2 has derivative at least 1/2.
  - b = 1 at the points q_w: 12v >= 4/3, 12(1-u) >= 4 and 12(u-v) >= 1 for w in [1/3, 2/3]. The region b = 1 is convex.
  - N+1 points in N triangles: two share a triangle, with abscissae at least 1/(3N) apart. At their midpoint
    v - u^2 = e/2 + (w-z)^2/4 >= e/2 + 1/(36N^2) > e, so a = 1 there, while a = 1/2 at q_w.
  - At x = 1/2 the two maps differ by 1/16. The family is nullhomotopic relative to dP.
  - Script rerun: verify_pl_grid.py (SHA-256 cb70631e..., unchanged from version 1's records). It prints exactly the recorded
    expected.txt: 246 rational chords with separation 1/16, 2,565 terminal roof samples, 225 grid cells, 841 face inclusions, 9 clock
    samples and two controls. Its roof function and trapezoid helper are the paper's R and T.
- Authorship (188-189) and bibliography (191-198): every entry is cited and every citation has an entry (script); the locators were
  compared with the sources opened above.

## Problems found, with line and fix
1. Title (audit run): "Definable and PL concordance groups are weakly equivalent over real closed fields" did not say concordances of
   what: now "... of compact PL manifolds ...".
2. Abstract (rewrite 22).
   - "Over an o-minimal real closed field" is now "an o-minimal expansion of a real closed field".
   - A sentence on the method is removed: it is not a result.
   - The "based contractible" family is now "nullhomotopic", which is what Example 8.1 proves.
   - The definition of a family of concordances and the coefficient extension are stated, so that the abstract gives Theorem 1.1 whole.
3. Rewrite 25: the cut of the Additif motivation dropped the source of the question the paper answers. Restored from version 1 with an
   entry for the manuscript (final 25, 193). The sentence on our earlier unpublished treatment stays out, since no reader can consult it.
4. Rewrite 25: "no parameter homeomorphism regularizes the graph family" left "regularizes" undefined. It now gives the companion's
   statement: no homeomorphism of the parameter square makes the graph family Hausdorff-Lipschitz. "Our proof therefore allows a
   homotopy of the parameter map" now says what the proof does: it precomposes with a selfmap of the parameter cube that fixes its
   boundary but need not be injective (Lemma 4.1).
5. Rewrite 31: version 1's remark that the semialgebraic coefficient extension also follows from the companion's Corollary 8.3 had been
   cut. It tells the reader where the two papers overlap: restored (final 31), with Corollary 8.3 among the locators of the entry.
6. Rewrite 33: Mnev's Propositions 4-5 and Lemma 3 at "pp. 20-27": Proposition 4 is on p. 21, so now pp. 21-27.
7. Rewrite 167: "contractible relative to dP" is now "nullhomotopic relative to dP", the term for a family of maps.
8. Rewrite 104: the footnote on Mnev's Lemma 11 is correct (checked on p. 86). A label is added so that the authorship paragraph can
   point to it.
9. Mnev's entry: the journal (Zapiski Nauchnykh Seminarov POMI 344, 2007), which version 1 gave, is restored beside the arXiv version.
10. Authorship (rewrite 188).
   - It credited only GPT-6 Astra and did not say where the program is. Rewritten: who found, proved, wrote, revised and checked what;
     the program and where it is; no human check; nothing formalized; CC0.
   - The author line and the metadata's AI systems now include Claude Opus 5.5 and Gemini 4 Neon; the date is "December 2026".
No problem was found in any statement or proof.

## Cuts kept (version 1 holds them)
- The abstract's sentences on the method and on production.
- The sentence on our earlier unpublished treatment of the Additif.
- Section 8's opening on the companion's quadratic approximation bound (its Proposition 8.2, 1/(8m^2)): Example 8.1 stands on its own.
- The description of the finite tests of the band formula: the authorship paragraph names the program, and its README describes the tests.
- The production notes and the record-index sentence.

## Authorship of the text, measured by a word diff of the body
- The final body has 5,874 words.
- 86.8% are version 1's, by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
- 9.3% are new in the audit run's revision, by GPT-6 Astra (OpenAI), ChatGPT Pro mode (Gemini's staging changed only the authorship
  section and the place of one reference): the accounts of the proofs, the locators, the
  footnote, the new opening of Section 8 and the sentences on scope.
- 3.9% are new in this reading, by Claude Opus 5.5 at effort max: the title, the abstract, the authorship paragraph, and the restored and
  corrected sentences.
- The final text keeps 90.8% of version 1's 5,618 words.

## Against WHAT_MATHEMATICIANS_CARE_ABOUT.md
1. Something they want to know: PL and definable concordance groups of a compact PL manifold agree up to weak equivalence over every
   o-minimal expansion of a real closed field, and do not change under extension of the field. A linear mesh of the original
   parameters cannot give the proof over a non-Archimedean field.
2. Said first, in their terms: the title states Theorem 1.1, and the abstract states it with its hypotheses and what the example shows.
3. True and checkably so: as recorded above; the paper says where the program is.
4. As short as the result allows: 10 pages, as in version 1.
5. Written for a first reading: Section 2 is an overview, and each main proof opens with a short account of it.
6. Credit and honesty.
   - Credited at their places: Grothendieck's Additif, Shiota, Mnev (with Hudson's construction), May, Rourke-Sanderson and the
     companion paper.
   - The AI systems stand in the author line.
   - One sentence says that no human has checked the paper.

## Build

pdflatex, 10 pages (posted version: 10); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the text of Gemini's rewrite (GEMINI_REWRITES/CJ47_DEFINABLE_PL_CONCORDANCE_v2/paper.tex) has 10 hunks, all intended; against the posted version, 21. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.
