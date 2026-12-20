<!-- task_key=pk_cmax_audit:rock2_CHEMBL3967849 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tinlarebant (LBS-008 / BPN-14967) -> ROCK2 (`rock2_CHEMBL3967849`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral tablet **`5 mg` once daily** in Phase 3 Stargardt disease (`NCT05244304`, `NCT06388083`) and Geographic Atrophy (`NCT05949593`); `5 mg` and `10 mg` single doses in healthy volunteers aged 50–85 (`NCT05667688`), `10–50 mg` in `NCT04005807`, and `25–400 mg` SAD / `10 mg` MAD in `NCT03735810` (`OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: In a healthy adult `5 mg` DDI/food-effect trial (`PMID:41545331`), CYP3A inhibition (itraconazole) raised tinlarebant `Cmax` `1.29×` and `AUCinf` `2.42×`, while strong CYP3A induction (rifampin) reduced `Cmax` to `0.53×` and `AUCinf` to `0.19×`; food (`1.08–1.22×`) and omeprazole (`1.16×`/`1.03×`) had minimal impact.
- **PK Data Gaps**: Quantitative human plasma `Cmax` (`ng/mL`), `t1/2`, absolute `%F`, and human plasma protein binding (`fu`) were not reported in retrieved EuropePMC abstracts or ClinicalTrials.gov records.
- **BBB Penetration**: Physicochemically moderate (`MW 456.42`, `ALogP 3.63`, `PSA 69.30 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.70`), but no human brain/CSF concentrations are published.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3967849`)**: Phase `3.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` structural alerts.
- **Primary Target vs. ROCK2**: Tight-binding **Retinol-binding protein 4 (RBP4) antagonist (`IC50 = 2.824 nM`, `pChEMBL = 8.55`, `CHEMBL3100`)**; competitively displaces retinol from holo-RBP4 (`IC50 = 8.75 ± 0.38 nM`, `PMID:42810809`) and blocks RBP4–transthyretin complexation, reducing mouse plasma RBP4 up to `93%`. Zero `ROCK2` or `hERG` bioactivity in ChEMBL (`108` records).
- **Safety**: Well tolerated in single-dose healthy adult DDI studies (`PMID:41545331`), though chronic RBP4/retinol-transport depletion carries class visual-cycle risks such as nyctalopia (`PMID:40280538`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `7` trials (`NCT06388083`, `NCT05244304`, `NCT05949593`, `NCT05667688`), `2` in aging-broad queries (`NCT05667688` aged 50–85, `NCT05266014`).
- **Conclusion**: Low `5 mg QD` clinical dosing, unpublished human `Cmax`/`%F`/`fu`, and `2.82 nM` RBP4 primary-target saturation prevent achieving unvalidated ROCK2 engagement (`PK_LOW_EXPOSURE`).