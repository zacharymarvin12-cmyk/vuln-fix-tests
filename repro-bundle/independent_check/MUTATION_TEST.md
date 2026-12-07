# MUTATION_TEST.md — positive control for indep_number_check.py

242 printed decimals that the checker MATCHed on the real PAPER.md were perturbed (last digit +/-2 or +/-3; seed 20261122).
**Flagged 194/242 (80%): 94 MISMATCH + 100 UNMAPPABLE (no source); still MATCH (missed) 48.**

| original rule | MISMATCH | UNMAPPABLE | MATCH (missed) |
|---|---:|---:|---:|
| R3 triplet | 87 | 52 | 12 |
| R3+R7 triplet = stats.wilson(k, n) | 1 | 1 | 0 |
| R4 interval | 6 | 4 | 1 |
| R4+R7 interval = stats.wilson(k, n) | 0 | 0 | 1 |
| R5 row object field | 0 | 4 | 2 |
| R6 scalar | 0 | 39 | 32 |

Reading: structured rules (R3 triplets, R4 intervals, R5 rows) catch most perturbations; bare scalars (R6) are the weak spot,
because a perturbed 3-4 decimal value often equals some other leaf in the same JSON. A MATCH by R6 alone is weaker evidence than R3/R4/R5.
