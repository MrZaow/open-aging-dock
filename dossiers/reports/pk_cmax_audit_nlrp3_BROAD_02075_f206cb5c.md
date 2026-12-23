<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02075 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GW-788388 -> NLRP3 (`nlrp3_BROAD_02075`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical `ALK5`/`TGFBR2` inhibitor (`max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or CNS/BBB PK data** are published. In rodents, `GW-788388` displays improved oral activity over `SB431542` (`PMID:16570917`, `PMID:18075500`), suppressing hepatic `COL1A1` at `1 mg/kg BID` p.o. and renal fibrosis at `10 mg/kg QD` p.o. in rats, and cardiac fibrosis at `3–5 mg/kg/day` in mice (`PMID:31365537`, `PMID:28339646`) or `50 mg/kg/day` in post-MI rats (`PMID:20154262`). Quantitative `%F`, `Cmax`, and `fu` were not disclosed in retrieved abstracts. `MW 425.49`, `ALogP 4.11`, `PSA 92.79 A^2`, `HBD 2` (`PSA > 90`) disfavor CNS entry.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL202887`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.50`, `0` hERG records.
- **Targets vs. NLRP3**: Potent **TGF-beta type I receptor (`ALK5`/`TGFBR1`, `CHEMBL4439`) inhibitor** (`IC50 = 18.0 nM` biochemical; `93.0 nM` HepG2 TGF-beta reporter; `446.0 nM` HEK293), also inhibiting `TGFBR2` (`PMID:18075500`) and `p38-alpha` (`MAPK14`, `IC50 = 7,280 nM`). Zero experimental `NLRP3` bioactivity (`7` potent ChEMBL records); docking `-9.8 kcal/mol` (`STABLE_BINDER`, `2.335 A` RMSD).
- **Safety / Toxicology**: In 4+ day rat toxicology studies (`PMID:17366323`), `GW-788388` induced **physeal dysplasia, subphyseal hyperostosis, and chondrocyte hypertrophy** at doses above antifibrotic levels; systemic `ALK5` inhibition also carries class valvulopathy/cardiovascular toxicity risks (`PMID:23000686`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Absence of human PK (`Cmax`/`%F`/`fu`), `18 nM` `ALK5` saturation, `PSA 92.79 A^2`, and rat physeal toxicity preclude systemic escalation for unvalidated `NLRP3` (`PK_LOW_EXPOSURE`).