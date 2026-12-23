<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04733 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: YM-201636 (`BROAD_04733`) -> NLRP3 (`nlrp3_BROAD_04733`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Physicochemistry, and Human PK Gaps
- **Identity & Regulatory**: Preclinical pyridofuropyrimidine PIKfyve probe (`CHEMBL2178735` via InChIKey `YBPIBGNBHHGLEB-UHFFFAOYSA-N`, PubChem `CID 9956222`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps**: **Zero human `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist in EuropePMC, and high polar surface area (`MW 467.49`, `ALogP 3.50`, **`PSA = 132.29 Å²`**, `0` Ro5 violations, `QED 0.41`) disfavors passive BBB penetration.

## 2. ChEMBL Bioactivity and Endolysosomal Safety Blockers
- **On/Off-Target Potency (`CHEMBL2178735`, `1,133` activities)**: **Zero `NLRP3` bioactivity** in ChEMBL (docking `-10.005 kcal/mol`, `md_verdict: STABLE_BINDER`, `RMSD = 1.238 Å`). Ultra-potent **PIKfyve (`1-phosphatidylinositol 3-phosphate 5-kinase`)** inhibitor (**`IC50 = 0.82 nM`**, `pChEMBL = 9.09`, `PMID:36111834`; **`IC50 = 33.0 nM`**, `pChEMBL = 7.48`, `PMID:18188180`), plus `PI3Kα` (`p110α`, `IC50 = 3,300 nM`) and `NIH3T3` (`EC50 = 400 nM`, `PMID:18188180`).
- **Lysosomal Toxicity & LRRK2 Blocker (`PMID:18188180`, `42681571`, `42994990`, `42064211`)**: `YM-201636` induces **swollen, poorly acidified late-endosomal/lysosomal vacuoles** (`PMID:18188180`/`PMC2246419`) and impairs phagolysosomal host defense (`PMID:42064211`); `PMID:42681571` (`PMC13534755`, 2026) highlights a **narrow therapeutic window due to profound lysosomal dysfunction**, while `PMID:42994990` shows PIKfyve inhibition triggers **Parkinson's-linked LRRK2 hyperactivation**.

## 3. Audit Conclusion
- `0.82–33 nM` PIKfyve-driven endolysosomal vacuolation/dysfunction, LRRK2 hyperactivation, and zero human PK mandate `PK_SAFETY_BLOCK`.