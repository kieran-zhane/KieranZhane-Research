
### Whole certified space  (360 cells)

| | value | winning cell |
|---|---|---|
| band F **minimum** | 1.273 (0.644 to 2.519, p = 0.49), n = 62,331, 500 events | N=1, outcome=open_insolvency, SIC-missing=True, intensity=False, interaction=False, vintage FE=lodgement_year, concentration key=pc_primary_number |
| band F maximum | 2.133 (1.420 to 3.206, p = 0.00027), n = 145,567, 1,108 events | N=5, outcome=open_insolvency, SIC-missing=False, intensity=True, interaction=False, vintage FE=none, concentration key=reg_addr_key |
| band A minimum | 0.165 (0.044 to 0.613, p = 0.0071), n = 69,659, 459 events | N=1, outcome=open_insolvency_strict, SIC-missing=True, intensity=True, interaction=True, vintage FE=transaction_type, concentration key=reg_addr_key |
| band A **maximum** | 0.726 (0.379 to 1.389, p = 0.33), n = 128,895, 887 events | N=4, outcome=open_insolvency, SIC-missing=False, intensity=True, interaction=False, vintage FE=transaction_type, concentration key=pc_primary_number |

- band F interval covers 1.0 in **153 of 360** cells
- band A interval covers 1.0 in **125 of 360** cells
- band F point estimate below the published 1.380 interval floor in **5 of 360** cells
- band F below the lowest published robustness value 1.906 (Table 13 M1r) in **259 of 360** cells
- band A above the highest published robustness value 0.574 (Table 13 M5) in **55 of 360** cells

### Holding the published cut N = 5 fixed  (72 cells)

| | value | winning cell |
|---|---|---|
| band F **minimum** | 1.811 (1.148 to 2.858, p = 0.011), n = 140,343, 1,051 events | N=5, outcome=open_insolvency_strict, SIC-missing=True, intensity=False, interaction=False, vintage FE=lodgement_year, concentration key=pc_primary_number |
| band F maximum | 2.133 (1.420 to 3.206, p = 0.00027), n = 145,567, 1,108 events | N=5, outcome=open_insolvency, SIC-missing=False, intensity=True, interaction=False, vintage FE=none, concentration key=reg_addr_key |
| band A minimum | 0.358 (0.193 to 0.665, p = 0.0012), n = 150,018, 1,247 events | N=5, outcome=open_insolvency_strict, SIC-missing=True, intensity=False, interaction=False, vintage FE=none, concentration key=reg_addr_key |
| band A **maximum** | 0.714 (0.379 to 1.347, p = 0.3), n = 136,648, 941 events | N=5, outcome=open_insolvency, SIC-missing=False, intensity=True, interaction=False, vintage FE=transaction_type, concentration key=pc_primary_number |

- band F interval covers 1.0 in **0 of 72** cells
- band A interval covers 1.0 in **28 of 72** cells
- band F point estimate below the published 1.380 interval floor in **0 of 72** cells
- band F below the lowest published robustness value 1.906 (Table 13 M1r) in **9 of 72** cells
- band A above the highest published robustness value 0.574 (Table 13 M5) in **19 of 72** cells

### One-at-a-time star through the published cell  (11 cells)

| | value | winning cell |
|---|---|---|
| band F **minimum** | 1.566 (0.950 to 2.583, p = 0.079), n = 108,996, 913 events | N=2, outcome=open_insolvency, SIC-missing=True, intensity=False, interaction=False, vintage FE=none, concentration key=reg_addr_key |
| band F maximum | 2.133 (1.420 to 3.206, p = 0.00027), n = 145,567, 1,108 events | N=5, outcome=open_insolvency, SIC-missing=True, intensity=True, interaction=False, vintage FE=none, concentration key=reg_addr_key |
| band A minimum | 0.358 (0.193 to 0.665, p = 0.0012), n = 150,018, 1,247 events | N=5, outcome=open_insolvency_strict, SIC-missing=True, intensity=False, interaction=False, vintage FE=none, concentration key=reg_addr_key |
| band A **maximum** | 0.574 (0.329 to 1.000, p = 0.05), n = 145,567, 1,108 events | N=5, outcome=open_insolvency, SIC-missing=True, intensity=True, interaction=False, vintage FE=none, concentration key=reg_addr_key |

- band F interval covers 1.0 in **2 of 11** cells
- band A interval covers 1.0 in **1 of 11** cells
- band F point estimate below the published 1.380 interval floor in **0 of 11** cells
- band F below the lowest published robustness value 1.906 (Table 13 M1r) in **5 of 11** cells
- band A above the highest published robustness value 0.574 (Table 13 M5) in **0 of 11** cells

### Marginal band F range by dimension, over the whole space

| dimension | level | cells | min | median | max |
|---|---|---:|---:|---:|---:|
| N | 1 | 72 | 1.273 | 1.604 | 2.046 |
| N | 2 | 72 | 1.327 | 1.639 | 1.787 |
| N | 3 | 72 | 1.435 | 1.629 | 1.840 |
| N | 4 | 72 | 1.657 | 1.901 | 2.028 |
| N | 5 | 72 | 1.811 | 1.986 | 2.133 |
| outcome | open_insolvency | 180 | 1.273 | 1.757 | 2.133 |
| outcome | open_insolvency_strict | 180 | 1.316 | 1.721 | 2.102 |
| SIC-missing | False | 180 | 1.403 | 1.752 | 2.133 |
| SIC-missing | True | 180 | 1.273 | 1.721 | 2.133 |
| intensity | False | 120 | 1.273 | 1.657 | 2.042 |
| intensity | True | 240 | 1.403 | 1.772 | 2.133 |
| interaction | False | 240 | 1.273 | 1.751 | 2.133 |
| interaction | True | 120 | 1.403 | 1.721 | 2.066 |
| vintage FE | lodgement_year | 120 | 1.273 | 1.643 | 2.038 |
| vintage FE | none | 120 | 1.406 | 1.787 | 2.133 |
| vintage FE | transaction_type | 120 | 1.401 | 1.737 | 2.112 |
| concentration key | pc_primary_number | 180 | 1.273 | 1.721 | 2.036 |
| concentration key | reg_addr_key | 180 | 1.372 | 1.740 | 2.133 |

BASE CELL: band F 2.034 (1.380 to 2.999, p = 0.00034), n = 150,018, 1,332 events; band A 0.466 (0.271 to 0.799, p = 0.0055), n = 150,018, 1,332 events
