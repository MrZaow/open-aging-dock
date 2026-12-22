<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03702 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Rebastinib (`BROAD_03702` / `DCC-2036`) -> NLRP3 (`nlrp3_BROAD_03702`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status, Dosing, and Human Plasma PK
- **Identity & Regulatory**: Third-generation switch-control tyrosine kinase inhibitor (`CHEMBL1738757`, `max_phase=2.0`; tosylate salt `CHEMBL2107833`; PubChem `CID 25066467`). **OpenFDA returned not found**.
- **ClinicalTrials.gov (`4` trials)**: Phase 1 CML/AML `NCT00827138` (`COMPLETED`, `n=57`, `PMID:27927766`/`PMC5394958`), plus **three terminated solid-tumor combination trials** (`NCT02824575` Phase 1 `n=28`, `NCT03601897` Phase 1/2 `n=177`, `NCT03717415` Phase 1/2 `n=70`; stopped because *"Development program terminated"*).
- **Human PK (`PMID:27927766` / `PMC5394958`)**: Tablet oral bioavailability was `3–4-fold` higher than powder-in-capsule, with `Tmax = 1–1.5 h` and biphasic terminal **`t1/2 = 12–15 h`** (trough `10–20%` of `Cmax`, less-than-dose-proportional). At the **`150 mg BID` MTD**, mean plasma concentration from `1–4 h` postdose was **`~200 ng/mL` (`~360 nM` total)**, but **human plasma protein binding = `99.65%` (`fu = 0.0035`)**, limiting **free circulating concentration to `~1.3 nM`**. Quantitative `%F` and human CSF/BBB PK were not reported (`MW 553.60`, `ALogP 6.05`, `PSA 123.06 Å²`, `2` Ro5 violations, `QED 0.24`).

## 2. ChEMBL Bioactivity and Clinical Safety Blockers
- **On/Off-Target Potency (`CHEMBL1738757`, `1,420` activities)**: **Zero `NLRP3` bioactivity** in ChEMBL (docking `-10.41 kcal/mol`, `md_verdict: MARGINAL_BINDER`, `RMSD = 3.528 Å`). Potently inhibits **Yes1** (`IC50 = 1.5 nM`, `PMID:23787099`), **FLT3/TrkA** (`IC50 = 5.5 nM`, `PMID:35033885`), **FGFR2** (`5.5 nM`), **TIE2** (`6.0 nM`), **LCK** (`6.3 nM`), **MAP3K7** (`6.3 nM`), **Mer** (`7.6 nM`, `PMID:21481795`), **RIPK1** (`6.49 nM`, `PMID:38199165`), and **CDK17** (`Kd = 7.0 nM`, `PMID:29191878`).
- **Clinical Toxicity (`PMID:27927766`, `39531537`, `NCT03601897`)**: Phase 1 DLTs were **dysarthria, muscle weakness, and peripheral neuropathy**, with musculoskeletal/neuropathy AESIs rising to `54%` in the highest `Cmax` tertile. Phase Ib (`50–100 mg BID` + taxane/eribulin, `PMID:39531537`) reported anemia (`85%`), fatigue (`78%`), leukopenia (`67%`), ALT elevation (`59%`), neutropenia (`52%`), myalgia/weakness, and elevated intraocular pressure (`100 mg`), while `NCT03601897` recorded serious cardiac events (acute MI, unstable angina, AFib, ischaemic cardiomyopathy, pericardial effusion).

## 3. Audit Conclusion
- Severe multi-kinase neuro/musculoskeletal/hematologic/cardiac toxicities, `99.65%` PPB (`~1.3 nM` free at MTD), program termination, and zero NLRP3 data mandate `PK_SAFETY_BLOCK`.