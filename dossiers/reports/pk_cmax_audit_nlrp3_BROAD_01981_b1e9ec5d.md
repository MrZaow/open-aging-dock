<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01981 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GNF-5837 (`BROAD_01981`) -> NLRP3 (`nlrp3_BROAD_01981`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Physicochemistry, and Human PK Gaps
- **Identity & Regulatory**: Preclinical oxindole pan-TRK inhibitor (`CHEMBL2037226` via InChIKey `YYDUWLSETXNJJT-MTJSOVHGSA-N`, PubChem `CID 59397065`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials** (initial generic `COMPOUND 22` hits were unrelated).
- **Human PK Gaps & Ro5 Violations**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist in EuropePMC. Exhibits **two Lipinski Ro5 violations**—**`MW = 535.50`**, **`ALogP = 7.36`**, `PSA 98.05 Å²`, **`QED = 0.14`**—predicting poor aqueous solubility, high nonspecific binding, and limited unbound systemic/CNS exposure despite rodent oral tumor/bladder pharmacology (`PMID:24900443`, `38804836`).

## 2. ChEMBL Bioactivity and Safety Context
- **On/Off-Target Potency (`CHEMBL2037226`, `939` activities)**: **Zero `NLRP3` bioactivity** in ChEMBL (docking `-11.471 kcal/mol`, `md_verdict: null`). Potently inhibits **TRKC** (`IC50 = 7.0 nM`, `pChEMBL = 8.15`), **TRKA** (`IC50 = 8.0 nM`, `PMID:24900443`), and **TRKB** (`IC50 = 9.0–12.0 nM`), plus **PDGFRβ** (`870 nM`), **c-KIT** (`910 nM`), **JAK2/MAPK9** (`2,900 nM`), and **ALK** (`3,400 nM`), with no ChEMBL hERG record. Pan-TRK blockade (`7–12 nM`) also carries known neurotrophic/sensory adverse-effect liabilities.

## 3. Audit Conclusion
- Preclinical probe with zero human PK, `2` Ro5 violations (`ALogP 7.36`, `QED 0.14`), and zero `NLRP3` activity (`PK_LOW_EXPOSURE`).