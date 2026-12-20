<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03022 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Nilotinib -> NLRP3 (`nlrp3_BROAD_03022`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen (OpenFDA `nilotinib`)**: `300 mg` orally BID (newly diagnosed Ph+ CML-CP) or `400 mg` BID (resistant/intolerant CML); `150–300 mg QD` evaluated in Parkinson's and DLB trials (PMID:33315105, PMID:40565990).
- **Bioavailability (%F) & Food Effect**: Relative `%F` of capsules is **`~50%`** vs acidic oral solution (`Tmax = 3 h`, `t1/2 = 17 h`, `3.8-fold` BID accumulation; OpenFDA). Poor pH-dependent BCS II/IV solubility (`53%` lower `Ctrough` after gastrectomy; sensitive to acid suppressants, PMID:42609756, PMID:42713051), while a high-fat meal increases `AUC` by **`82%`** (OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**: Steady-state mean (`%CV`) **`Cmax = 1,540 ng/mL` (`2.91 µM` at MW `529.53`)** at `300 mg BID` and **`2,260 ng/mL` (`4.27 µM`)** at `400 mg BID`. Serum protein binding is **`~98%`** (`fu = 0.02`), yielding **unbound steady-state plasma `Cmax = 58–85 nM`**.
- **BBB / CSF Penetration**: Very poor CNS penetration (**`<0.3%` in CSF**, PMID:42747624; P-gp substrate, OpenFDA). In a 6-month PD RCT (`150–300 mg QD`, PMID:33315105), nilotinib worsened `MDS-UPDRS-3 ON` motor scores at `300 mg` and raised amylase/lipase, though a 6-month DLB trial (`200 mg QD`, PMID:40565990) showed CSF biomarker changes.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL255863`)**: Phase `4` (first approved `2007`), `oral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, `MW 529.53`, `ALogP 6.36`, `PSA 97.62`, `2` Ro5 violations, `QED 0.27`.
- **Targets vs. NLRP3**: Potent inhibitor of **DDR1 (`Kd = 1.1 nM`)**, **CA2 (`Ki = 4.1 nM`)**, **ABL1 (`Kd = 4.9 nM`)**, **DDR2 (`IC50 = 5.2 nM`)**, and **BCR-ABL (`IC50 = 20 nM`)** (`pChEMBL 7.70–8.96`). **Zero direct `NLRP3` biochemical activity** in ChEMBL (`3,128` records); docking `-10.566 kcal/mol` (`STABLE_BINDER`, RMSD `1.59 Å`). Indirect suppression of microglial NLRP3/pyroptosis via NF-κB/aggrephagy was reported in murine cells (PMID:42685373).
- **Safety Blockers (OpenFDA + EPMC)**: **FDA Black Box Warning** for **QT prolongation and sudden deaths** (requiring baseline/Day-7 ECGs and electrolyte correction). Additional severe risks: **cardiac and arterial vascular occlusive events** (`ACS HR 3.5` vs imatinib, PMID:43053278; retinal/cerebral artery thrombosis and carotid stenosis, PMID:41700861, PMID:41473461, PMID:42477610; SREBP2 endothelial ER stress, PMID:43113592), **myelosuppression, pancreatitis, and hepatotoxicity** (PMID:39134127).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `232` total trials (`NCT04449549`, `NCT01043874`), `22` aging/CML trials (`NCT05456191`); zero `NLRP3` trials.
- **Conclusion**: OpenFDA Black Box Warning for QT prolongation/sudden death, severe arterial occlusive vasculopathy, myelosuppression/hepatotoxicity, and `<0.3%` CSF penetration enforce `PK_SAFETY_BLOCK`.