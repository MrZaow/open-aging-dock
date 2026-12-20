<!-- task_key=pk_cmax_audit:rock2_CHEMBL1243298 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Quilostigmine -> ROCK2 (`rock2_CHEMBL1243298`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, PK Variability, and Low CSF Entry
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 2 physostigmine carbamate analog (`NXX-066`, `HP-290`; `CHEMBL1243298`, `max_phase=2.0`, `oral=false`, OpenFDA `not_found_or_404`, `0` CT.gov studies). Evaluated orally in healthy volunteers (`≤64 mg` single dose; `≤60 mg QD` x7d) and in a randomized double-blind inpatient bridging MTD study in Alzheimer's patients (`20–80 mg BID` x7d, `PMID:10210264`).
- **Human & Preclinical PK (`PMID:10210264`, `PMID:11165084`)**:
  - Human plasma concentrations exhibited **wide interindividual variability across all dose panels** (`20–80 mg BID`), and whole-blood AChE inhibition correlated with `Cmax` and dose (`PMID:10210264`), but **numerical human `Cmax`, `%F`, `fu`, and `t1/2` were not printed**.
  - In rats (`3 µmol/kg`, `PMID:11165084`), nasal `%F` was `100 ± 30%` (`Tmax 1.5 min`), plasma elimination was rapid (matching IV), and **CSF concentrations were low** after both IV and nasal dosing (`MW 377.49`, `ALogP 3.61`, `PSA 36.02 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1243298`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.76`.
- **Irreversible AChE & BSEP Potency vs. ROCK2**: **Irreversible, non-competitive Acetylcholinesterase (`CHEMBL220`) inhibitor (`IC50 = 148.0 nM`, `pChEMBL = 6.83`; `PMID:10193909`)** and **Bile salt export pump (`BSEP`, `CHEMBL6020`) inhibitor (`IC50 < 10,000 nM`)**. Zero `ROCK2` bioactivity (`2` ChEMBL records; docking `-10.229 kcal/mol`).
- **Safety Blockers**: In `PMID:10210264`, the **MTD was `70 mg BID`**, because **`4/6` (`66.7%`) AD patients at `80 mg BID` discontinued prematurely due to nausea/vomiting**, plus dizziness, headache, asthenia, and gastric symptoms. In rats (`PMID:10193909`), `NXX-066` produced sustained tremor (`ED50 = 35 µmol/kg` IP) and cortical ACh surges `>4 h`.

## 3. Audit Conclusion
- Irreversible `148 nM` AChE inhibition causing `66.7%` cholinergic GI discontinuation at `80 mg BID`, BSEP inhibition (`<10 µM`), and low CSF uptake enforce `PK_SAFETY_BLOCK`.