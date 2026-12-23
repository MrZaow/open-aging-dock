<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02211 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: IKK-16 (`BROAD_02211`) -> NLRP3 (`nlrp3_BROAD_02211`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Physicochemistry, and Human PK Gaps
- **Identity & Regulatory**: Preclinical 2-benzamido-pyrimidine probe (`CHEMBL200027` via InChIKey `BWZJBXAPRCVCKQ-UHFFFAOYSA-N`, PubChem `CID 9549298`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps**: **Zero human `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist in EuropePMC (`MW 483.64`, **`ALogP = 5.80`**, `PSA 61.36 Å²`, `1` Ro5 violation, `QED 0.39`).

## 2. ChEMBL Bioactivity and Cellular / Pathway Safety Blockers
- **On/Off-Target Potency (`CHEMBL200027`, `77` activities)**: **Zero `NLRP3` bioactivity** in ChEMBL (docking `-10.479 kcal/mol`, `md_verdict: null`). Potently inhibits **PKCζ** (`EC50 = 3.0 nM`, `pChEMBL = 8.52`, `PMID:23566515`), **IKKβ** (`IC50 = 40 nM`, `pChEMBL = 7.40`, `PMID:16236504`), **IKK complex** (`IC50 = 70 nM`), **IKKα** (`IC50 = 200 nM`), and *P. falciparum* `GSK3` (`570 nM`).
- **Paraptotic Vacuolization & NF-κB Blocker (`PMID:43003821`, `42633139`)**: `PMID:43003821` (`PMC13748669`, 2026) directly demonstrates that **`IKK16` induces extensive cytoplasmic vacuolization leading to paraptotic cell death** in cancer cell lines, while chronic systemic `IKKα/β` (`40–200 nM`) and `PKCζ` (`3 nM`) inhibition disrupts innate immune defense and epithelial/neuronal survival (`PMID:42633139`).

## 3. Audit Conclusion
- Paraptotic vacuolization toxicity (`PMID:43003821`), `3–40 nM` `PKCζ/IKKβ` suppression, `ALogP 5.80`, and zero human PK enforce `PK_SAFETY_BLOCK`.