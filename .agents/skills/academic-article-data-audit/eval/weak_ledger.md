# Weak ledger fixture — one planted defect per flag

Planted defects are inventoried ONLY in `README.md`, never named here (the
checker must find them cold).

## Section 4 — Results (fixture)

### [W1] Share of networks with multi-role bottlenecks
- **Claim** (§4.1): "Multi-role bottlenecks appeared in 58% of the networks."
- **Type**: descriptive
- **Value**: "58%"
- **Source**: `30 - Dados/Processados/inexistente.xlsx`
- **Locator**: sheet=Descritivas; cell=B9
- **Raw value**: 0.58
- **Precision**: percent; 0dp
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ⬜ · Humano ⬜

### [W2] Share of sponsor-anchored networks
- **Claim** (§4.1): "Sponsor-anchored networks accounted for 31% of the sample."
- **Type**: descriptive
- **Value**: "31%"
- **Source**: `30 - Dados/Processados/survey_clean.xlsx`
- **Locator**: sheet=Inexistente; cell=B2
- **Raw value**: 0.31
- **Precision**: percent; 0dp
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ⬜ · Humano ⬜

### [W3] Bottleneck share (drifted raw)
- **Claim** (§4.1): "Bottleneck roles were present in 42% of the mapped project networks."
- **Type**: descriptive
- **Value**: "42%"
- **Source**: `30 - Dados/Processados/survey_clean.xlsx`
- **Locator**: sheet=Descritivas; cell=B15
- **Raw value**: 0.4187
- **Precision**: percent; 0dp
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ⬜ · Humano ⬜

### [W4] Bottleneck share (improved rounding)
- **Claim** (§4.1): "Bottleneck roles were present in 43% of the mapped project networks."
- **Type**: descriptive
- **Value**: "43%"
- **Source**: `30 - Dados/Processados/survey_clean.xlsx`
- **Locator**: sheet=Descritivas; cell=B14
- **Raw value**: 0.4187
- **Precision**: percent; 0dp
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ⬜ · Humano ⬜

### [W5] Mean criticality for agile delivery
- **Claim** (§4.2): "Agile delivery showed the highest mean criticality (4.01)."
- **Type**: descriptive
- **Value**: "4.01"
- **Source**: `40 - Resultados/tabela3.csv`
- **Locator**: key=Agile; col=mean
- **Raw value**: 4.0125
- **Precision**: 2dp
- **Provenance**: `20 - Metodologia/script_fantasma.R`
- **Status**: Dado ⬜ · Humano ⬜

### [W6] Bottleneck share (ghost anchor)
- **Claim** (§9.9): "Bottleneck roles were present in 42% of the mapped project networks."
- **Type**: descriptive
- **Value**: "42%"
- **Source**: `30 - Dados/Processados/survey_clean.xlsx`
- **Locator**: sheet=Descritivas; cell=B14
- **Raw value**: 0.4187
- **Precision**: percent; 0dp
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ⬜ · Humano ⬜

### [W7] PM-02 on schedule pressure
- **Claim** (§4.1): "Some informants reported no schedule pressure at all."
- **Type**: quote
- **Value**: "we never had any schedule pressure at all"
- **Source**: `30 - Dados/Processados/quotes.md`
- **Locator**: match="we never had any schedule pressure at all"
- **Raw value**: n/a
- **Precision**: as-is
- **Provenance**: n/a (direct transcription — no generating script)
- **Status**: Dado ⬜ · Humano ⬜

### [W8] Mean criticality for PMO-led projects (abstract reuse)
- **Claim** (§4.1): "The mean criticality score was highest for PMO-led projects (3.87)."
- **Type**: descriptive
- **Value**: "3.87"
- **Source**: `40 - Resultados/tabela3.csv`
- **Locator**: key=PMO; col=mean
- **Raw value**: 3.8712
- **Precision**: 2dp
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Reused at**: [[Manuscript#Abstract]]
- **Status**: Dado ⬜ · Humano ⬜

### [W9] Response rate
- **Claim** (§4.2): "The survey achieved a response rate of 0.62%."
- **Type**: method-fact
- **Value**: "0.62%"
- **Source**: `30 - Dados/Processados/survey_clean.xlsx`
- **Locator**: sheet=Descritivas; cell=E2
- **Raw value**: 0.62
- **Precision**: as-is
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ⬜ · Humano ⬜

### [W10] Loops by polarity (miscounted)
- **Claim** (§4.2): "Of the loops, four reinforce and six balance."
- **Type**: count
- **Value**: "four [...] six"
- **Source**: `30 - Dados/Processados/survey_clean.xlsx`
- **Locator**: sheet=Loops; range=D2:D9
- **Raw value**: 4 reinforcing, 6 balancing
- **Precision**: as-is
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ✅ · Humano ⬜

### [W11] Bottleneck share read from two sheets at once
- **Claim** (§4.1): "Bottleneck roles were present in 42% of the mapped project networks."
- **Type**: descriptive
- **Value**: "42%"
- **Source**: `30 - Dados/Processados/survey_clean.xlsx`
- **Locator**: sheet=Descritivas e sheet=Loops; cell=B14
- **Raw value**: 0.4187
- **Precision**: percent; 0dp
- **Provenance**: `20 - Metodologia/analise_descritiva.py`
- **Status**: Dado ✅ · Humano ⬜
