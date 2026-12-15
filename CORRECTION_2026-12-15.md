# Correction notice, 15 December 2026

Added after publication. No original V7 file was changed except for a link in the README and the checksum list. The original release is commit [`43917e7`](https://github.com/cainstudio/cain42-superorganism-v7-recursive-evolution/tree/43917e74e9b19324658a56cd8811360d27253a24).

**The published count of primary tests passed (9 of 18) is too high. Recomputed from V7's own raw rows under its frozen design, it is 4 of 18.**

| Domain | Published | Corrected | Still passing |
|---|---|---|---|
| Strings | 2/6 | 2/6 | H1, H3 |
| Bit vectors | 5/6 | **1/6** | H1 |
| Graphs | 2/6 | **1/6** | H1 |

1. The permutation test used solve rates rounded to six decimals, so exact ties were missed and p-values came out too small. For bit vectors H3, H5 and H6 the Holm-corrected p is 0.078, not 0.049.
2. H2 and H6 were passed without statistical significance. The frozen design lists Holm correction for all six tests. The exemption is in an analysis file saved after the freeze.

Also: handwritten inverses, given about the same total operations, beat G4 on strings (+0.060) and bit vectors (+0.063). On graphs the difference (+0.028) is not significant. The scripts contain a private folder path, so they do not run from a clone without editing.

**Unaffected:** all 504 rows and 18,144 evaluations are present and consistent, and the finding that G4 and G5 plateaued stands.

This was an internal audit with separate code, not an outside review. Evidence and code: [audit repository](https://github.com/cainstudio/cain42-superorganism-v6-v7-audit-2026-12-15).

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · Independent external scientific replications: 0
