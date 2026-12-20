<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01334 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Danazol -> 11β-HSD1 (`hsd11b1_BROAD_01334`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `200–800 mg/day` orally in divided doses (`100–400 mg BID`; `400 mg BID` in TRG telomere trial `NCT03710356`, PMID:41953763, OpenFDA).
- **Bioavailability (%F) & Clearance**: BCS Class II poorly water-soluble steroid (`PMID:39111581`) with extensive presystemic metabolism (`CL/F = 710 ± 216 L/h`, `t1/2 = 9.44 ± 2.74 h` after `400 mg` fasted oral dose, PMID:1801964); absolute `%F` and exact human `fu` were not quantified in OpenFDA or retrieved abstracts.
- **Human Plasma Exposure**: Following `200 mg QID` (`9` doses) in women (`PMID:3335273`), mean serum danazol at 3 h post-dose was **`96 ng/mL` (`284 nM` at MW `337.46`)** (ovarian follicular fluid `71 ng/mL`, `73%` of serum). High affinity for **SHBG** (`Kd = 6.31 nM`, ChEMBL) and plasma proteins restricts unbound exposure to the low-nanomolar range.
- **BBB / CSF Penetration**: Lipophilic (`ALogP 4.22`, `PSA 46.26 Å²`, `HBD 1`), consistent with passive CNS access (weak DIIH association, PMID:31741184), though human CSF PK is unquantified.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1479`)**: Phase `4`, `oral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `1976`, `MW 337.46`, `ALogP 4.22`, `PSA 46.26`, `0` Ro5 violations, `QED 0.72`.
- **Known Targets vs. 11β-HSD1**: Potent **SHBG (`CHEMBL3305`)** ligand (`Kd = 6.31 nM`, `pChEMBL = 8.20`), **AR (`CHEMBL3072`)** agonist (`Ki = 7.99 nM`), **CYP2J2 (`CHEMBL3491`)** inhibitor (`IC50 = 12 nM`), and **PR (`CHEMBL208`)** agonist (`AC50 = 19 nM`). Zero `HSD11B1` (`CHEMBL4235`) experimental bioactivity across `2,500` ChEMBL records; docking `-10.552 kcal/mol` (`STABLE_BINDER 1.89 Å`).
- **Safety & DDI Blockers**: FDA **Black Box Warnings** (OpenFDA & ChEMBL) for **peliosis hepatis and benign hepatic adenoma** (potentially fatal intra-abdominal hemorrhage), **thromboembolism and fatal strokes** (sagittal sinus thrombosis), **in utero androgenic teratogenicity**, neurotoxicity, and carcinogenicity. Also causes irreversible CYP3A inactivation (PMID:37640546, PMID:8877250), acute pancreatitis (PMID:41943531), and progressive cirrhosis in telomere biology disorder (PMID:42725010).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `45` total trials (`7` aging/telomere, e.g., `NCT01441037`, `NCT04058678`); in IPF (`n=50`, PMID:37753281), danazol failed to slow FVC decline (`p=0.46`) with `78%` dropout by 1 year.
- **Conclusion**: Multiple life-threatening FDA Black Box Warnings, high-dose endocrine disruption, and unvalidated `HSD11B1` potency enforce `PK_SAFETY_BLOCK`.