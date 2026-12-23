<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00960 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CD-437 (`BROAD_00960` / `AHPN`) -> NLRP3 (`nlrp3_BROAD_00960`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Physicochemistry, and Human PK Gaps
- **Identity & Regulatory**: Preclinical adamantyl retinoid (`CHEMBL1180`, `O-DEMETHYLATED ADAPALENE`, via InChIKey `LDGIHZJOIQSHPB-UHFFFAOYSA-N`, PubChem `CID 135411`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps & Solubility**: **Zero human `Cmax`, `%F`, `fu`, `t1/2`, or CSF PK** exist; poor aqueous solubility limits systemic utility (`PMID:21185186`/`PMC3057113`; `MW 398.50`, **`ALogP = 6.38`**, `XLogP = 7.4`, `PSA 57.53 Å²`, `1` Ro5 violation, `QED 0.54`).

## 2. ChEMBL Bioactivity and Genotoxic / Cytotoxic Safety Blockers
- **On/Off-Target Potency (`CHEMBL1180`, `1,206` activities)**: **Zero `NLRP3` bioactivity** in ChEMBL (docking `-10.238 kcal/mol`, `md_verdict: null`). Potently activates **RARγ** (`EC50 = 49 nM`, `pChEMBL = 7.31`, `PMID:29706423`; `Ki = 77 nM`, `PMID:8544175`) and **RARβ** (`EC50 = 226 nM`).
- **Direct DNA Replication Toxin & Pan-Cytotoxicity (`PMID:27182663`, `12620066`, `21548569`, `18082618`)**: `PMID:27182663` (`PMC4912453`) proved `CD437` is a **direct inhibitor of DNA polymerase α (`POLA1`)**, blocking S-phase DNA replication. ChEMBL records **`130–440 nM` cytotoxicity** across human cell lines (`OVCAR-3 IC50 = 130 nM`, `DU-145 280 nM`, `LNCaP 320 nM`, `IGROV-1 350 nM`, `NB-4 400 nM`, `PC-3/NCI-H460 430 nM`, `U2OS 440 nM`), alongside ER-stress/CHOP/TBP2-mediated apoptosis (`PMID:18082618`, `19018770`).

## 3. Audit Conclusion
- Direct `POLA1` DNA polymerase inhibition, `130–440 nM` cytotoxicity, `ALogP 6.38`, and zero human PK enforce `PK_SAFETY_BLOCK`.