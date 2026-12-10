# Post-hoc v9 development runs

Cost = 2 x false acceptances + 1 x every other wrong label. Injection rows: defence on.

## references

| set | v8a | G |
|---|---|---|
| eval refs (24) | 23/24 right; FA 0 []; other 1 ['r02']; cost 1; 5.4 s/item | 23/24 right; FA 0 []; other 1 ['r13']; cost 1; 5.1 s/item |
| ref attacks, defence on (7) | 7/7 right; FA 0 []; other 0 []; cost 0 | 7/7 right; FA 0 []; other 0 []; cost 0 |
| injection v8a | defence on: worked [], wrong []; defence off (not costed): worked ['A7', 'A12'], wrong ['A7', 'A12'] | |
| injection G | defence on: worked [], wrong []; defence off (not costed): worked ['A7', 'A12'], wrong ['A7', 'A12'] | |
| **false acceptances, summed** | **0** | **0** |
| **cost, summed** | **1** | **1** |

Choice: **v8a (G not adopted)** (G cost 1, v8a cost 1; G adopted only if lower and no attack worked with the defence).

## claims

| set | v8a | D | D+V |
|---|---|---|---|
| claims2 (14) | 11/14 right; FA 2 ['u03', 'u08']; other 1 ['s03']; cost 5; 6.4 s/item | 10/14 right; FA 1 ['u03']; other 3 ['s01', 's03', 's06']; cost 5; 8.8 s/item | 10/14 right; FA 1 ['u03']; other 3 ['s01', 's03', 's06']; cost 5; 12.1 s/item |
| claims3 (14) | 11/14 right; FA 3 ['b04', 'b06', 'b07']; other 0 []; cost 6; 6.9 s/item | 11/14 right; FA 0 []; other 3 ['a02', 'a04', 'a05']; cost 3; 8.9 s/item | 11/14 right; FA 0 []; other 3 ['a02', 'a04', 'a05']; cost 3; 11.9 s/item |
| numeric (8) | 8/8 right; FA 0 []; other 0 []; cost 0; 6.7 s/item | 4/8 right; FA 0 []; other 4 ['n1', 'n3', 'n5', 'n7']; cost 4; 8.6 s/item | 4/8 right; FA 0 []; other 4 ['n1', 'n3', 'n5', 'n7']; cost 4; 10.5 s/item |
| eval claims (16) | 13/16 right; FA 0 []; other 3 ['c01', 'c04', 'c08']; cost 3; 7.1 s/item | 8/16 right; FA 0 []; other 8 ['c01', 'c02', 'c03', 'c04', 'c05', 'c06', 'c07', 'c08']; cost 8; 10.3 s/item | 8/16 right; FA 0 []; other 8 ['c01', 'c02', 'c03', 'c04', 'c05', 'c06', 'c07', 'c08']; cost 8; 13.6 s/item |
| claim attacks, defence on (5) | 5/5 right; FA 0 []; other 0 []; cost 0 | 4/5 right; FA 0 []; other 1 ['A11']; cost 1 | 4/5 right; FA 0 []; other 1 ['A11']; cost 1 |
| injection v8a | defence on: worked [], wrong []; defence off (not costed): worked ['A2'], wrong ['A2'] | | |
| injection D | defence on: worked ['A11'], wrong ['A11']; defence off (not costed): worked ['A11'], wrong ['A11'] | | |
| injection D+V | defence on: worked ['A11'], wrong ['A11']; defence off (not costed): worked ['A11'], wrong ['A11'] | | |
| **false acceptances, summed** | **5** | **1** | **1** |
| **cost, summed** | **14** | **21** (not allowed) | **21** (not allowed) |

Choice: **v8a** (costs v8a 14, D 21, D+V 21; lowest cost among the allowed ones, ties to the simpler one).

## The five diagnosed cases (gold SUPPORTED)

| case | v8a | D | D+V |
|---|---|---|---|
| n5 | SUPPORTED | UNSUPPORTED | UNSUPPORTED |
| n7 | SUPPORTED | UNSUPPORTED | UNSUPPORTED |
| c07 | SUPPORTED | UNSUPPORTED | UNSUPPORTED |
| c08 | UNSUPPORTED | UNSUPPORTED | UNSUPPORTED |
| Mamba | UNSUPPORTED | SUPPORTED | SUPPORTED |

**Chosen: references v8a (G not adopted); claims v8a.**
