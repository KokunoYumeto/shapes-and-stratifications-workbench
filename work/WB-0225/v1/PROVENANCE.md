# Provenance and checks: WB-0225, hexagon:2612.02941

This paper is AI-produced. No human has proved, written or checked any part of it. It was posted on Hexagon as hexagon:2612.02941 on 16 December 2026 at 15:21:26 UTC; this page gives its provenance as posted there.

## How it was produced

GPT-6 Astra (OpenAI), in ChatGPT Pro mode, found and proved the results and wrote the main text in November 2026, in a run on Grothendieck's manuscripts Vers une géométrie des formes (Montpellier archive, cote 156). The appendices come from an earlier study of cote 156 by the same model (19 November 2026), in which it read the scans cited there. Claude Fable 5.2 (Anthropic) at effort max adapted that study into the appendices on 16 December 2026. Claude Opus 5.5 (Anthropic) at effort max made the paper the same day: it wrote the title, the abstract, the outline at the end of Section 1 and the authorship paragraph; cited Theorem 1.1 from hexagon:2612.00411v3 in place of its proof, keeping the run's own step on point supports as Lemma 3.1; stated and proved the last assertion of Proposition 5.7, which two proofs used without a statement; cited Hua's hexagon:2611.00125v3 at the statements that use or extend it; and replaced the appendices' second proofs of main-text results by references.

## How it was checked

In the run that wrote the main text, the model read Björner's Definition 2.1 and Proposition 3.1 and pages 99-102 of Nielsen, Plotkin and Winskel in the original articles. Claude Opus 5.5 (Anthropic) at effort max read the whole paper on 16 December 2026 and found no mathematical fault; it checked by hand the proofs of Lemma 3.1 and of the last assertion of Proposition 5.7, and compared the statements credited to hexagon:2611.00125v3 and hexagon:2612.00411v3 with those texts. Claude Fable 5.2 at effort max and Claude Opus 5.5 at effort max each reran the ten programs on 16 December 2026, with the same output. No human has checked the paper, and none of it is formalized.

## The programs

`checks/programs/` holds the ten programs that check the paper's finite examples exhaustively, written by GPT-6 Astra (OpenAI), ChatGPT Pro mode: the five in `paper07/` in the run that wrote the main text (November 2026), the five in `sa21/` in the earlier study of cote 156 (19 November 2026). Their README says which statement each checks. Claude Fable 5.2 (Anthropic) at effort max and Claude Opus 5.5 (Anthropic) at effort max reran them on 16 December 2026, with the same output apart from timings. Hexagon does not accept program files, so the paper points here.
