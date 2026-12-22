<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01195 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CMPD-1 / MK2a Inhibitor (`BROAD_01195`) -> 15-PGDH (`15pgdh_BROAD_01195`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Chemical Identity, Clinical Status, and Human PK Gaps
- **Identity & Regulatory**: Exact SMILES/InChIKey (`ODYAQBDIXCVKAE-UHFFFAOYSA-N`) maps to PubChem `CID 11382492` (**MK2a Inhibitor** / `CMPD1`) and ChEMBL `CHEMBL235658` (`max_phase=null`, `oral=false`, `MW 349.41`, `ALogP 5.16`, `PSA 49.33 Å²`, `1` Ro5 violation, `QED 0.60`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials** for `"MK2a inhibitor"` (raw hits under generic `CMPD1` were unrelated Danicamtiv records).
- **Human PK Gaps**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist in EuropePMC.

## 2. ChEMBL Bioactivity and Cytotoxic / Senescence Blockers
- **On/Off-Target Potency (`CHEMBL235658`, `497` activities)**: **Zero `15-PGDH` bioactivity** in ChEMBL (docking `-10.532 kcal/mol`, `md_verdict: null`). Primary ChEMBL potencies are **MAPKAPK2 (MK2)** (`Ki = 330 nM`, `pChEMBL = 6.48`, `PMID:17964780`) and **p38α / MAPK14** (`IC50 = 330 nM`, `pChEMBL = 6.48`, `PMID:28280261`).
- **Cytotoxicity & Senescence Induction (`PMID:34101463`, `40439108`, `17964780`)**: ChEMBL records sub-micromolar cytotoxicity against human glioma lines **`A172` (`EC50 = 600 nM`)** and **`U-251` (`EC50 = 600 nM`, `pChEMBL = 6.22`, `PMID:34101463`)**, consistent with `PMID:40439108` (`PMC12122001`), which demonstrates that *"CMPD1 rapidly induces microtubule depolymerization"* in cancer cells. Moreover, `PMID:17964780` showed that this MK2 inhibitor **induced a stress-induced cellular senescence phenotype** in hTERT-immortalized Werner syndrome dermal fibroblasts rather than rescuing growth.

## 3. Audit Conclusion
- Preclinical tool lacking human PK, paired with `600 nM` microtubule-depolymerizing cytotoxicity and stress-induced senescence (`PMID:17964780`, `34101463`, `40439108`), mandates `PK_SAFETY_BLOCK`.