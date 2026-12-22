<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02051 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GSK9027 -> NLRP3 (`nlrp3_BROAD_02051`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Preclinical PK, 2 Ro5 Violations, and Unbound Exposure Ceiling
- **Clinical Status**: Strictly preclinical 5-arylindazole tool (`CHEMBL1086484`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Mouse PK (`PMID:20469868`)**: **Zero human PK (`%F`, `Cmax`, `fu`, `t1/2`, BBB)** data exist. Physicochemistry fails 2 Lipinski Ro5 rules (**`MW 525.53`**, **`ALogP 6.79`**, `PSA 63.99 A^2`, `HBD 1`, **`QED 0.25`**). Quantitative mouse oral PK (`0.1, 1, 10, 100 mg/kg PO`; ChEMBL `PMID:20469868`) demonstrates **extreme plasma protein binding (~99.8% bound)**: total plasma levels spanned `2.5x` (`0.1 mg/kg`) to `1,210x` (`100 mg/kg`) GR `IC50` (`~25 nM` to `12.1 uM`), yet **unbound plasma concentrations (`Fu`) were capped at `0.05 nM` (`0.1 mg/kg`), `0.58 nM` (`1 mg/kg`), `5.46 nM` (`10 mg/kg`), and `24.2 nM` (`100 mg/kg`, `2.4x IC50`)**, yielding `0%`, `44%`, and `57%` inhibition of IL-1-induced IL-6 release in mice.

## 2. ChEMBL Potency and Glucocorticoid Receptor Liabilities
- **Primary Target (`6` potent ChEMBL records)**: Potent nonsteroidal **Glucocorticoid Receptor (`GR`/`NR3C1`, `CHEMBL2034`) agonist** (`NF-kB` transrepression `IC50 = 10.0 nM`, `pChEMBL = 8.00`; `MMTV` transactivation `EC50 = 19.95 nM`, `pChEMBL = 7.70`; `PMID:20469868`). Zero experimental `NLRP3` bioactivity; docking `-10.134 kcal/mol` (`STABLE_BINDER`, `1.639 A`).
- **Safety Profile**: Unlike dissociated SEGRAs, `GSK9027` (`compound 23a`) exhibited a **profile similar to classical steroidal GR agonists** (`PMID:20469868`, `PMID:25598440`), implying systemic steroid risks (glucose intolerance, muscle wasting, osteoporosis, skin thinning, immunosuppression) at active `~10–24 nM` unbound exposure.

## 3. Audit Rationale
- **Conclusion**: Absent human PK, `2` Ro5 violations (`MW 525.5`, `ALogP 6.79`), `~99.8%` protein binding restricting `100 mg/kg PO` mouse unbound exposure to `24.2 nM` (`PMID:20469868`), and `10 nM` classical GR agonism establish `PK_LOW_EXPOSURE`.