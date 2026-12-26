# Primary Audit: XL647 (Tesevatinib / KD019) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Fit Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective dosing).
- **Summary Rationale:** XL647 (`CHEMBL3544983`) is an unapproved, promiscuous oncology receptor tyrosine kinase (RTK) inhibitor with dose-limiting **QTc prolongation, grade 3 pneumonitis, and grade 3 diarrhea** (`PMID:30030583`), and it was **already experimentally proven inactive against human ROCK2** (`Kd > 30,000 nM`) in proteome-wide Kinobeads profiling (`PMID:29191878`).

---

## 2. Compound Identity & Commercial / Regulatory Status
- **Identifiers:** XL647 / Tesevatinib / KD019 / EXEL-7647; `CHEMBL3544983` (base, max clinical phase 3), `CHEMBL3544982` (tosylate); PubChem CID `10458325`; CAS `781613-23-8` (base), `651031-01-5`.
- **Physicochemical Properties:** MW `491.4` g/mol, `XLogP 5.8`, `6` rotatable bonds, QED `0.4406`.
- **Commercial & Regulatory Status:** **Not FDA-approved and not OTC.** Available strictly as a chemical research probe or investigational clinical agent. Phase 3 NSCLC trial `NCT01487174` was `TERMINATED` (Kadmon business decision due to slow enrollment); Phase 1/2 trials in NSCLC (`NCT00522145`, `NCT02616393`), solid tumors (`NCT00086528`), and ADPKD (`NCT01559363`) are `COMPLETED`.

---

## 3. Target Novelty & Experimental ROCK2 Activity Check
- **In Silico Screen:** Consensus docking `-10.049 kcal/mol` (`conf1 = -10.104`, `conf2 = -9.993 kcal/mol`), `16` contacts (`1` polar; `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `GLY104_A`, `GLU105_A`, `ALA119_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`), MD `STABLE_BINDER` (`RMSD = 1.255 A`, `-36.57 kcal/mol`), `max_tanimoto = 0.1939`.
- **PubMed Novelty:** `0` publications link XL647/tesevatinib to ROCK2, aging, senescence, or longevity.
- **Direct Experimental Refutation in ChEMBL:** In Klaeger et al. (*Science* 2017, `CHEMBL3991601`, `PMID:29191878`, Kinobeads assay `CHEMBL3991871`, activity `17936214`), tesevatinib (`CHEMBL3544983`) was directly tested against human **ROCK2 (`CHEMBL2973`, UniProt `O75116`)** and scored **Inactive (`Kd > 30,000 nM` / `>30 uM`)**. The predicted `-10.049 kcal/mol` binding is a false positive driven by generic 4-anilinoquinazoline hinge-binding and high lipophilicity (`XLogP 5.8`).

---

## 4. ChEMBL Pharmacology & Potent Off-Targets
XL647 strongly inhibits multiple proliferative, angiogenic, and survival kinases at single- to double-digit nanomolar concentrations—several orders of magnitude below its inactive ROCK2 threshold (`>30,000 nM`):
- **EGFR (`CHEMBL203`):** `IC50 = 0.3 nM` (`PMID:30973735`), `Kd = 38.0 nM` (`PMID:29191878`)
- **MAPKAPK3 (`CHEMBL4670`):** `Kd = 2.0 nM` (`PMID:29191878`)
- **Ephrin receptors:** **EPHA1 (`CHEMBL5810`)** `Kd = 8.0 nM`, **EPHA7 (`CHEMBL4602`)** `Kd = 22.0 nM`, **EPHB4 (`CHEMBL5147`)** `Kd = 37.0 nM` (`IC50 < 50 nM`), **EPHA2 (`CHEMBL2068`)** `IC50 < 50 nM` (`Kd = 501.0 nM`)
- **RIPK2 (`CHEMBL5014`):** `Kd = 33.0 nM`; **RET (`CHEMBL2041`):** `Kd = 64.0 nM`; **DDR1 (`CHEMBL5319`):** `Kd = 73.0 nM`
- **VEGFR2/KDR (`CHEMBL279`) & ErbB2/HER2 (`CHEMBL1824`):** `IC50 < 50.0 nM`; **VEGFR1 (`CHEMBL1868`):** `IC50 = 50.0 nM`
- **BCR (`CHEMBL5146`):** `Kd = 113.0 nM`; **PTK6 (`CHEMBL4601`):** `Kd = 172.0 nM`; **LCK (`CHEMBL258`):** `Kd = 207.0 nM`; **RIPK3 (`CHEMBL1795199`):** `Kd = 366.0 nM`

---

## 5. Human Oral PK vs. Target Affinity Margin
- **Oral PK & Accumulation:** Orally absorbed (`Tmax ~4-9 h`), with a very long elimination half-life (`t1/2 ~50-70 h`) causing ~4-5x steady-state accumulation (`PMID:30030583`, `PMID:22722787`). Quantitative human absolute oral `%F` is not publicly reported in trial summaries; preclinical rat plasma unbound fraction (`fu,plasma`) is `2.5%-3.39%` (~97% protein bound).
- **Clinical Human `Cmax` (`NCT01559363` ADPKD cohorts & oncology MTD):**
  - `100 mg QD`: Day 1 `Cmax = 27.5 ng/mL` (`56.0 nM` total) -> steady-state `Cmax = 116 ng/mL` (`236.1 nM` total; estimated `Cmax,u ~ 7.1 nM` assuming `fu ~ 0.03`).
  - `150 mg QD`: Day 1 `Cmax = 44.3 ng/mL` (`90.2 nM` total) -> steady-state `Cmax = 205 ng/mL` (`417.2 nM` total; estimated `Cmax,u ~ 12.5 nM`).
  - Oncology MTD (`300 mg QD` continuous or `350 mg` 5d on/9d off; `PMID:30030583`, `PMID:22722787`): projected `Cmax ~ 552 ng/mL` (`~1,123 nM` total; estimated `Cmax,u ~ 34 nM`).
- **Exposure-Affinity Gap:** Even at toxic oncology MTD exposure, unbound `Cmax,u` (`~34 nM`) is **~900-fold below** the experimental ROCK2 `Kd > 30,000 nM`, while completely saturating `EGFR`, `VEGFR2`, `HER2`, `EPHB4`, and `MAPKAPK3`.

---

## 6. Clinical Safety Assessment
- **Cardiac / QTc Liability:** Although ChEMBL lacks a standalone hERG (`CHEMBL240`) IC50 entry, clinical ECG/concentration-QTc modeling confirms **concentration-dependent QTc(F) prolongation**, with **grade 3 QTc prolongation** reported as a dose-limiting toxicity (`PMID:30030583`).
- **Pulmonary, GI, and Systemic Toxicities:** Continuous oncology MTD (`300 mg QD`) was capped by **grade 3 pneumonitis** (`1/6` patients), alongside common drug-related **diarrhea (up to grade 3), acneiform rash, nausea, fatigue, dysgeusia**, and transaminase elevations (`PMID:30030583`, `PMID:22722787`). In chronic ADPKD dosing (`NCT01559363`, `50-150 mg QD`), 100% of enrolled patients experienced TEAEs (`24/24`, `8/8`, `5/5` in Phase 1b cohorts), with serious adverse events occurring even at `50 mg QD` (`1/24` and `1/8`).
- **Conclusion:** Dual failure—experimentally inactive at ROCK2 (`Kd > 30 uM`) and burdened by severe multi-kinase toxicity (QTc prolongation, pneumonitis, diarrhea). Immediate rejection warranted.