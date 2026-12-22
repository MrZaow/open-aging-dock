# Primary Audit Dossier: BMS-984923 (`CHEMBL4571075`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`CHRONIC_DAILY_CANDIDATE`** *(conditionally, based on clean 28-day Phase 1 BID oral tolerability and non-cytotoxic profile; requires experimental ROCK2 biochemical validation and MD stability verification prior to repurposing)*
- **Candidate:** **BMS-984923** (also known as **ALX-001**), `CHEMBL4571075`, PubChem `CID:69084898`, CAS `1375752-78-5`
- **Target:** Rho-associated protein kinase 2 (**ROCK2**), `CHEMBL2973`, UniProt `O75116` (`ROCK2_HUMAN`, EC `2.7.11.39`)
- **Docking & Novelty Metrics:** Consensus score `-10.534 kcal/mol` (`conf1: -10.535`, `conf2: -10.532`), `max_tanimoto = 0.2317`, `QED = 0.6637`, `12` total contacts (`3` polar) at `ALA102_A, ARG100_A, ASP232_A, GLY101_A, GLY104_A, LEU123_A, LEU221_A, LYS121_A, MET169_A, PHE103_A`. Molecular dynamics (`md_verdict`, `md_rmsd_mean_A`, `md_interaction_kcal`) are `null` (not yet executed).

---

## 2. Target Aging Biology & PubMed Novelty
- **ROCK2 in Aging & Senescence:** ROCK2 (`O75116`) is implicated in cellular senescence morphology and SASP secretion (`PMID:40960571`), fibrotic renal cellular senescence (`PMID:41839244`), and senescence escape/NLRP3 regulation (`PMID:41033616`).
- **Literature Novelty Against ROCK2:** PubMed queries for `(BMS-984923 OR ALX-001) AND ROCK2` returned **0 publications**, confirming complete novelty (`max_tanimoto = 0.2317` vs. known ROCK2 ligands).
- **Existing BMS-984923 Literature:** All indexed studies focus on CNS neurodegeneration via **mGluR5** modulation—specifically blocking pathological Aβ oligomer / PrP^C signaling while sparing physiological glutamate signaling (`PMID:28683325`), reversing C1q-mediated synapse loss (`PMID:35648810`), rescuing aging-dependent brain connectivity loss in AD mice (`PMID:38260465`), and *in silico* Aβ aggregation modeling (`PMID:42093397`).

---

## 3. Pharmacology, Known Targets & Off-Target Risk
- **Primary Mechanism of Action:** BMS-984923 is a potent, selective **silent allosteric modulator (SAM)** of human metabotropic glutamate receptor 5 (**mGluR5**, UniProt `P41594`):
  - **Binding Affinity:** `Ki = 0.6 nM` (`0.0006 uM`) in `[3H]-MPEPy` displacement at human mGluR5A (`PubChem AID:1637150`, `PMID:27496211`).
  - **Functional Selectivity:** Minimal orthosteric agonism or positive allosteric modulation (`EC50 > 3 uM` in FLIPR Ca2+ assays; `PubChem AID:1637147`, `AID:1637148`).
- **ChEMBL & Structural Assessment:** Live ChEMBL REST endpoints (`CHEMBL4571075`) timed out / returned HTTP 500 during both pre-fetch and audit verification, leaving full ChEMBL kinase selectivity panels unverified. Structurally (`O=C1N[C@H](c2cncc(C#Cc3ccccc3)c2)[C@@H](c2ccccc2Cl)O1`), the oxazolidinone-diarylethyne chemotype engages ROCK2 hinge/P-loop/DFG residues (`MET169_A`, `LYS121_A`, `ASP232_A`) in docking, but **zero experimental `IC50`/`Ki` data exist for ROCK2** (or any kinase). Because BMS-984923 is already a picomolar-to-subnanomolar mGluR5 ligand (`Ki = 0.6 nM`), any clinical dosing intended for ROCK2 would inevitably saturate brain mGluR5 first.

---

## 4. Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Physicochemical Profile:** MW `374.8 g/mol`, `XLogP = 4.4`, `4` rotatable bonds (`CID:69084898`), `QED = 0.6637`.
- **Oral Bioavailability (%F) & BBB Penetration:** Preclinical oral bioavailability is **`50–90%`** with linear dose-exposure relationships and high CNS penetrance (brain-to-plasma ratio `~0.96–2.0`). Absolute human `%F`, terminal `t1/2`, and exact unbound plasma fraction (`fu`) are not publicly disclosed in peer-reviewed reports.
- **Human Clinical Dosing & Plasma Exposure:** Evaluated across 5 Phase 1 trials:
  - `NCT04805983` (Completed Phase 1 SAD, `10–200 mg` in healthy older adults)
  - `NCT05804383` (Completed Phase 1b 28-day MAD, `50, 100, 150 mg BID` in healthy older adults & AD patients)
  - `NCT05817643` (Food-effect Phase 1), `NCT06309147` (Parkinson's safety Phase 1), and `NCT06632990` (Active DDI probe study)
- **Cmax / Occupancy vs. Predicted Affinity:** Human `[18F]FPEB` PET modeling established plasma mGluR5 receptor occupancy `IC50 ~ 33.9 ng/mL` (`~90.4 nM` total) and `IC80 ~ 135.7 ng/mL` (`~362 nM` total). Dosing at `50 mg BID` achieved `2x IC80` coverage (`~271 ng/mL` / `~724 nM` total) and `100 mg BID` `Ctrough` achieved `6x IC80` coverage (`~814 ng/mL` / `~2.17 uM` total). Given `XLogP = 4.4`, substantial plasma protein binding is expected (consistent with `Ki = 0.6 nM` mGluR5 potency vs. `~90 nM` total plasma `IC50`, implying `fu` on the order of ~`1%` and low-nanomolar unbound concentrations). Thus, even if `-10.534 kcal/mol` translates to low-nM ROCK2 affinity, **unbound human plasma `Cmax` is unverified** and may fall short if ROCK2 `IC50` is >`50–100 nM`.

---

## 5. Clinical Safety, Toxicology & Commercial Status
- **Cardiovascular / hERG:** GLP hERG `IC50 = 1.14 uM` (~`1,900-fold` above efficacious free exposure for mGluR5). Non-human primate telemetry up to `200 mg/kg` showed no QT prolongation or CV/respiratory/CNS toxicity.
- **DDI / CYP:** Preclinical CYP inhibition `IC50` values sit well above therapeutic exposures; human CYP probe interaction study `NCT06632990` is ongoing (`ACTIVE_NOT_RECRUITING`).
- **Clinical Tolerability:** Across Phase 1 SAD (`NCT04805983`) and 28-day MAD (`NCT05804383`, up to `150 mg BID`), BMS-984923 was safe and well-tolerated in older adults with mostly mild AEs (transient oral sensations at higher SAD doses), no SAEs, and no psychiatric/cognitive impairment typical of mGluR5 NAMs. Long-term (>28-day) human safety, carcinogenicity, and chronic ROCK2-pathway hypotensive risks remain untested.
- **CAS & Commercial/OTC Availability:** CAS `1375752-78-5` is verified (`PubChem`). **Not FDA-approved, not OTC, and not a dietary supplement**—it is an investigational Phase 1 asset (Allyx Therapeutics / BMS) available only as a laboratory research chemical.

---

## 6. Key Gaps Blocking Advancement
1. **Experimental ROCK2 Activity:** No biochemical `IC50`/`Ki` or kinase-panel selectivity data (ChEMBL API unavailable; zero PubMed kinase assays).
2. **Molecular Dynamics:** `md_verdict` is `null`; MD simulation is needed to test pose stability against `MET169_A`/`LYS121_A`/`ASP232_A`.
3. **Human PK Granularity:** Undisclosed human `%F`, `fu`, `Cmax`, and `t1/2` preclude quantitative free-exposure margin calculation against ROCK2.