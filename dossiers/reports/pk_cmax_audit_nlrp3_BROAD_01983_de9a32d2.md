<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01983 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GNTI (5'-Guanidinonaltrindole) -> NLRP3 (`nlrp3_BROAD_01983`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Polarity, and PK Gaps
- **Identity & Status**: Preclinical morphinan-guanidine kappa-opioid receptor (`KOR`) antagonist (`BROAD_01983`, `5'-guanidinonaltrindole`, PubChem `CID 9826034`, `VLNHDKDBGWXJEE-GYHUNEDQSA-N`, CAS `219655-56-8`, `CHEMBL485832`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Permeability & Preclinical PK**: Highly polar guanidinium (`PSA 130.62 Å²`, `HBD 6`, `1` Ro5 violation, `QED 0.26`) restricts passive oral/BBB transport. In rats (`30 mg/kg SC`, `PMID:33997152`), `5'-GNTI` showed slow CNS entry (inactive at `30 min` when plasma exceeded brain; active at `24 h` once brain exceeded plasma) and persisted for **`4–14 days`**.
- **Human PK Gaps**: Zero human `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF PK exists.

## 2. ChEMBL Properties, Potency, and Safety Considerations
- **ChEMBL (`CHEMBL485832`)**: `MW 471.56`, `ALogP 2.88`, `97` bioactivities (`28` with `pChEMBL`), `0` `hERG` hits.
- **Primary Targets vs. NLRP3**: Zero `NLRP3` bioactivity (`-9.911 kcal/mol`, `STABLE_BINDER`, `0.984 Å` RMSD). Picomolar **`KOR` antagonist (`human Kd = 0.0398 nM`, `PMID:12825951`; `Ki = 0.15 nM`, `PMID:21621410`; rat `KOR Ki = 0.03–0.18 nM`, `PMID:9836606`, `PMID:11300867`, `PMID:11405645`)** and rat `MOR` mutant `Ki = 0.09 nM`.
- **Translational Safety Flags**: `PMID:36795782` warns that delayed, ultra-prolonged `KOR` antagonists (`nor-BNI`, `JDTic`, `GNTI`) pose **"serious safety concerns"** in humans due to irreversible-like DDI/side-effect windows. SC `GNTI` also evokes acute frenzied scratching/pruritus (`PMID:24503508`, `PMID:26318102`, `PMID:23878596`) and alters diuresis (`PMID:42307639`).

## 3. Conclusion
- Polar guanidinium permeability liabilities (`PSA 130.62 Å²`, `HBD 6`), absent human PK, `0.04 nM` persistent `KOR` blockade, and zero `NLRP3` evidence enforce `PK_LOW_EXPOSURE`.