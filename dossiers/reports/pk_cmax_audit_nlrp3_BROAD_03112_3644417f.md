<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03112 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: NVP-BEZ235 -> NLRP3 (`nlrp3_BROAD_03112`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Dosing, and Human Exposure
- **Regulatory & Clinical Status**: Unapproved investigational agent (`CHEMBL1879463`, **no OpenFDA label**). Tested in oncology as `BEZ235`/`dactolisib` at **`300 mg` oral BID** sachet MTD (`NCT00620594`, PMID:25707361; `1,000 mg QD` / `400 mg BID` in Japanese Phase 1 `NCT01195376`, PMID:30446785; `200 mg BID` + abiraterone failed with DLTs in `5/18` patients, PMID:28282611) and in older adults (≥65 y) as **`RTB101` `10 mg` oral QD** for 16 weeks (`NCT03373903`, PMID:33977284).
- **Bioavailability (%F) & Plasma Exposure**: Oral bioavailability in humans is **quite low** with high inter-individual variability and GI-limiting absorption (`NCT01508104`, PMID:28357727). Quantitative human `Cmax` (`ng/mL`) and `fu` were not disclosed in retrieved clinical abstracts (validated human plasma assay range `1–1,000 ng/mL` = `2.1–2,130 nM` at MW `469.55`, PMID:22727754).
- **BBB / CSF Penetration**: Crosses the BBB in mice (`25 mg/kg` i.p., PMID:29685176; `20 mg/kg/day` oral reduced brain p-tau and TNF-α/IL-1β/IL-6 in P301S mice, PMID:40712456; `ALogP 5.89`, `PSA 76.50 Å²`), though human CSF PK is absent.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1879463`)**: Phase `3`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 469.55`, `ALogP 5.89`, `PSA 76.50`, `1` Ro5 violation, `QED 0.32`.
- **Known Targets vs. NLRP3**: Ultra-potent pan-class I **PI3K/mTOR** inhibitor (`771` potent ChEMBL records; cellular `IC50 = 5.6–15 nM`) and **ATR** kinase inhibitor (`IC50 = 21 nM`, PMID:29685176). Zero `NLRP3` (`CHEMBL1741208`/`CHEMBL3627556`) binding in ChEMBL (only indirect pathway probe use, PMID:43011045); docking `-11.14 kcal/mol` (`STABLE_BINDER 1.154 Å`).
- **Clinical Toxicity & Efficacy Failures**:
  1. **Oncology DLTs**: Grade 3 mucositis/stomatitis, diarrhea, hyperglycemia, dehydration, thrombocytopenia, and hepatic dysfunction halted development (`300 mg BID`, PMID:25707361, PMID:28282611, PMID:30446785).
  2. **Geriatric Phase 3 Failure**: `RTB101` `10 mg QD` (`n=1,024`) failed its Phase 3 primary respiratory illness endpoint (`26% vs 25%`, `OR 1.07`, `p=0.65`, PMID:33977284; `NCT04139915` withdrawn).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `26` total trials (`5` aging/geriatric `RTB101`, e.g., `NCT03373903`, `NCT04668352`, `NCT04139915`); zero `NLRP3` trials.
- **Conclusion**: Severe PI3K/mTOR/ATR dose-limiting toxicities, low oral bioavailability, and Phase 3 failure enforce `PK_SAFETY_BLOCK`.