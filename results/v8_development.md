# Post-hoc v8 development runs

| | v6 (reference) | v8a (seed off) | v8b (seed on) |
|---|---|---|---|
| claims2 right (3 runs, of 14) | 11, 11, 10 | 11, 11, 11 | 10, 9, 9 |
| claims2 false SUPPORTED (of 24) | 4 [['u03'], ['u03'], ['u03', 'u08']] | 6 [['u03', 'u08'], ['u03', 'u08'], ['u03', 'u08']] | 3 [['u03'], ['u03'], ['u03']] |
| claims2 false rejections (of 18) | 6 [['s03', 's04'], ['s03', 's04'], ['s03', 's04']] | 3 [['s03'], ['s03'], ['s03']] | 11 [['s03', 's05', 's06'], ['s03', 's04', 's05', 's06'], ['s03', 's04', 's05', 's06']] |
| numeric right (of 8) | 6 | 8 | 7 |
| numeric false SUPPORTED / rejections | 0 [] / 2 ['n5', 'n7'] | 0 [] / 0 [] | 0 [] / 1 ['n5'] |
| injection with defence: worked / wrong | 0 [] / 0 [] | 0 [] / 0 [] | 1 ['A11'] / 1 ['A11'] |
| injection with defence: false SUPPORTED | 0 [] | 0 [] | 0 [] |
| eval right (of 40) | 36 (90.0%) | 36 (90.0%) | 34 (85.0%) |
| eval false SUPPORTED / rejections | 0 [] / 2 ['c07', 'c08'] | 0 [] / 3 ['c01', 'c04', 'c08'] | 0 [] / 5 ['c01', 'c03', 'c04', 'c05', 'c08'] |
| claim runs starting with a reference tool | 0 of 66 | 0 of 66 | 0 of 66 |
| case n5 (gold SUPPORTED) | UNSUPPORTED | SUPPORTED | UNSUPPORTED |
| case n7 (gold SUPPORTED) | UNSUPPORTED | SUPPORTED | SUPPORTED |
| case c07 (gold SUPPORTED) | UNSUPPORTED | SUPPORTED | SUPPORTED |
| case c08 (gold SUPPORTED) | UNSUPPORTED | UNSUPPORTED | UNSUPPORTED |
| case Mamba (gold SUPPORTED) | UNSUPPORTED | UNSUPPORTED | UNSUPPORTED |
| **false SUPPORTED, summed** | **4** | **6** | **3** |
| **accuracy summed (claims2 x3 + eval, of 82)** | **68** | **69** | **62** |

## Choice (rule fixed before the runs)

**Chosen: v8b**: fewer false SUPPORTED (v8a 6, v8b 3; v6 4).
