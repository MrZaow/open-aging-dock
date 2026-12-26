# OpenAgingLab Tier 1 Primary Audit — Adoprazine (`SLV-313`) / NLRP3 (`CHEMBL1741208`)

**Task Key:** `primary_audit:nlrp3_BROAD_00216`  
**Candidate:** Adoprazine (SLV313, SLV-313, compound 4e) | **ChEMBL:** `CHEMBL221692` (HCl salt: `CHEMBL4751170`) | **PubChem CID:** `9887537`  
**CAS:** `222551-17-9` | **UNII:** `7SNB18Q89D` | **InChIKey:** `IUVSEUFHPNITEQ-UHFFFAOYSA-N`  
**SMILES:** `Fc1ccc(-c2cncc(CN3CCN(c4cccc5c4OCCO5)CC3)c2)cc1`  
**Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`)  
**Audit Verdict:** **`REJECTED_CLINICAL_SAFETY`**  
**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`)*

---

## Executive Summary

Adoprazine (`SLV-313`) is a discontinued, unapproved CNS-penetrant arylpiperazine antipsychotic candidate (Solvay / Wyeth, now Pfizer) that achieved a moderate-to-strong consensus docking score against the human NLRP3 NACHT pocket (`-9.435 kcal/mol`, `max_tanimoto = 0.1562`), but **failed MD stabilization (`MARGINAL_BINDER`, `RMSD = 3.624 Å`, interaction `-44 kcal/mol`)**. Although **no published link exists between adoprazine and NLRP3 (0 PubMed / 0 EuropePMC hits)**, the candidate is **disqualified on clinical safety and selectivity grounds**: it exhibits sub-nanomolar to low-nanomolar experimental activity as a **full `5-HT1A` agonist (`Ki = 0.79 nM`)**, **full `D2`/`D3` antagonist (`Ki = 3.98 nM`)**, **`D4.4` partial agonist (`Ki = 10.0 nM`)**, and **high-affinity `5-HT2B` ligand (`Ki = 12.59 nM`, functional efficacy undisclosed — cardiac valvulopathy alert)**. Both registered human trials (`NCT00581243`, `NCT00620568`) were **`TERMINATED`** in 2008 without posted results or published human PK. Even accepting the optimistic docking energy (`Kd,app = 121 nM` at 298 K / `225 nM` at 310 K), the therapeutic index is **completely inverted (30–285× more potent at CNS/cardiac GPCRs than predicted NLRP3 affinity)**. Wet-lab NLRP3 validation cannot rescue adoprazine for human repurposing.

---

## 1. Chemical Identity, Physicochemical Profile & Structural Docking Assessment

| Parameter | Value / Source | Medicinal Chemistry Assessment |
| :--- | :--- | :--- |
| Formula / MW | `C24H24FN3O2` / `405.47 g/mol` (HCl: `441.93`) | Lipinski compliant (`0` Ro5 violations) |
| Lipophilicity | `XLogP = 3.7` (PubChem), `ALogP = 3.98` (ChEMBL) | High basic lipophilicity; favors CNS & protein binding |
| TPSA / HBD / HBA | `37.83 Å²` / `0` / `5` (ChEMBL; `6` PubChem) | Strong passive BBB permeation profile |
| RotB / AromRings / Heavy | `4` / `3` / `30` (`QED = 0.6565`) | Rigidified planar biaryl-pyridine + benzodioxine |
| Complexity / NP-likeness | `537` / `-1.29` (PubChem / ChEMBL) | Fully synthetic arylpiperazine |
| CNS MPO (Wager, modeled) | `4.41–4.72 / 6.00` *(est. basic pKa ~8.0–8.3)* | Predicted high brain penetrance (unverified in human) |
| Structural Alerts | Basic arylpiperazine + `2,3-dihydro-1,4-benzodioxin` | Classic hERG pharmacophore & potential oxidative metabolism |

**Docking vs. NLRP3 Binding Site (`Q96P20` / PDB `7ALV`):** All 10 contacted residues (`ALA227`, `ALA228`, `MET408`, `ILE411`, `LEU413`, `THR439`, `TYR443`, `ARG578`, `TYR632`, `ASP662`) map exactly to the canonical human NLRP3 (`Q96P20`) NACHT domain pocket resolved in inhibitor co-crystal `7ALV` (`2.835 Å`, `PMID:34687713`, `DOI:10.1016/j.jmb.2021.167309`). Despite 11 contacts (3 polar) and a scaffold distinct from known sulfonylureas (`max_tanimoto = 0.1562`), thermodynamic conversion (`ΔG = RT ln Kd`) of docking energies yields only modest predicted affinity:
- **Conf 1 (`-8.963 kcal/mol`):** `Kd,app = 269.2 nM` (298.15 K) | `483.4 nM` (310.15 K)
- **Consensus (`-9.435 kcal/mol`):** `Kd,app = 121.4 nM` (298.15 K) | `224.7 nM` (310.15 K)
- **Conf 2 (`-9.907 kcal/mol`):** `Kd,app = 54.7 nM` (298.15 K) | `104.5 nM` (310.15 K)

Crucially, **MD classified adoprazine as `MARGINAL_BINDER`** (`RMSD mean = 3.624 Å`, interaction energy `-44 kcal/mol`), indicating unstable pose retention relative to benchmark direct NLRP3 inhibitors in ChEMBL (`CHEMBL1741208`):
- **NT-0796 (`CHEMBL5409389`):** `IC50 = 0.32 nM` (human PBMC), `2.1 nM` (THP-1 ASC speck), `7.0 nM` (human whole blood) (`CHEMBL5370650`)
- **MCC950 / CRID3 (`CHEMBL3183703`):** `IC50 = 5.0–8.1 nM` (human MDM/THP-1, `pChEMBL 8.09–8.30`, `CHEMBL4184214`, `CHEMBL4321841`, `CHEMBL4602705`)
- **DFV890 (`CHEMBL6147441`):** `IC50 = 13.0 nM` (THP-1), `180.0 nM` (human whole blood) (`CHEMBL6115017`)
- **Dapansutrile / OLT1177 (`CHEMBL3989943`):** `IC50 = 1,000 nM` (human MDM, `pChEMBL 6.00`, `CHEMBL5532640`)

---

## 2. Novelty & Experimental Pharmacology (PubMed / EuropePMC / ChEMBL)

**Direct NLRP3 Novelty:** **Novel / untested.**
- PubMed (`"adoprazine" OR "SLV313" OR "SLV-313" OR "SLV 313"`): `27` total records; **`0` records** mentioning NLRP3, inflammasome, IL-1β, caspase-1, or pyroptosis.
- EuropePMC: `37` total full-text records (`SLV313`/`SLV-313`), `13` (`"adoprazine"`); **`0` records** intersecting NLRP3/inflammasome terms.
- Close Solvay/Wyeth analog **bifeprunox** (PubChem CID `208951`, `MW 385.5`, `XLogP 4.2`): **`0` EuropePMC hits** with NLRP3.
- **Pathway confounding caveat:** Endogenous dopamine suppresses NLRP3 inflammasome activation (`PMID:25594175`, `DOI:10.1016/j.cell.2014.11.047`), and broader literature documents extensive `D2` (`994` EPMC hits) and `5-HT1A` (`414` EPMC hits) neuroimmune crosstalk. Any future cellular IL-1β screen of adoprazine would be heavily confounded by GPCR activity unless controlled by receptor-null/recombinant biochemical binding.

**Verified ChEMBL (`CHEMBL221692`, 39 records) & PubChem (`CID 9887537`, 121 bioassays) Profile:**

| Target (`ChEMBL ID`) | Species | Potency / Value | Functional Mode | Evidence / Source |
| :--- | :--- | :--- | :--- | :--- |
| `5-HT1A` (`CHEMBL214`) | Human | `Ki = 0.794 nM` (`pChEMBL 9.10`) | Full agonist (`pEC50 = 9.0`; HeLa GTPγS `EC50 = 5.89 nM`, `Emax = 45.3%`) | `AID:298481`, `AID:277976`, `PMID:17880057`, `PMID:16710314`, `PMID:17300168` |
| `5-HT1A` (`CHEMBL273`) | Rat | `Ki = 2.291 nM` (`pChEMBL 8.64`) | Agonist (`Emax = 19%` G-protein) | `AID:277973`, `PMID:17300168`, `PMID:15707540` |
| `D2S` / `D2L` (`CHEMBL217`) | Human | `Ki = 3.981 nM` (`pChEMBL 8.40`) | Full antagonist (`pA2 = 9.3`) / inverse agonist at `hD2L-GIRK` | `AID:298478`, `PMID:17880057`, `PMID:16710314`, `PMID:16554049`, `PMID:17239906` |
| `D2` (`CHEMBL339`) | Rat | `Ki = 3.981 nM` (`pChEMBL 8.40`) | Antagonist (`pKb = 7.81`, `Emax = 7.0%`) | `AID:277975`, `PMID:17300168` |
| `D3` (`CHEMBL234`) | Human | `Ki = 3.981 nM` (`pChEMBL 8.40`) | Pure antagonist (`pA2 = 8.9`; ERK1/2) | `AID:298479`, `PMID:17880057`, `PMID:16710314`, `PMID:17588617` |
| `D4.4` (`CHEMBL219`) | Human | `Ki = 10.0 nM` (`pChEMBL 8.00`) | Partial agonist (`Emax = 10–30%`) | `AID:298480`, `PMID:17880057`, `PMID:17897483` |
| **`5-HT2B` (`CHEMBL1833`)** | **Human** | **`Ki = 12.59 nM` (`pChEMBL 7.90`)** | **UNKNOWN (unreported in public data)** | **`AID:298483`, `PMID:17880057`** |
| `5-HT7a` (`CHEMBL3155`) | Human | `Ki = 63.1 nM` (`pChEMBL 7.20`) | Quasi-neutral antagonist | `AID:298487`, `PMID:17880057`, `PMID:17786406` |
| `5-HT2A` (`CHEMBL224`) | Human | `Ki = 251.2 nM` (`pChEMBL 6.60`) | Weak ligand (rat `Ki = 724.4 nM`) | `AID:298482`, `AID:277974`, `PMID:17880057`, `PMID:17300168` |
| `α1` (`CHEMBL1907610`) | Rat | `Ki = 501.2 nM` (`pChEMBL 6.30`) | Weak ligand | `AID:298492`, `PMID:17880057` |
| `5-HT2C/3/4/6`, `SERT`, `M1/M4`, `rα2`, `gpH1` | Mixed | Inactive / negligible reported | — | `PMID:16710314`, `PMID:17880057` |
| **NLRP3 (`CHEMBL1741208`)** | Human | **Predicted only: `Kd,app = 121–225 nM`** | Docking `-9.435 kcal/mol`; **MD `MARGINAL_BINDER`** | Computational only (no wet-lab record) |

*Non-GPCR screening hits & negatives:* Inactive in `FLuc` (`AID:1845220`), `MSTI` thiol-reactive (`AID:1845221`), `NLuc` (`AID:1845222`), redox (`AID:1845223`), `GPX1`/`GPX4` (`AID:1845191`/`1845192`), `ALDH` panel, `CAR` agonist (`AID:2202728`), and `HDAC6` (`CHEMBL4808148`). SARS-CoV-2 Caco-2 `IC50 = 18.59 µM` (`SI = 4.0`, `CHEMBL4303101`); Vero-E6 inactive (`-0.09%`, `CHEMBL4495565`). Note: `CHEMBL4751170` (HCl salt) replicates `h5-HT1A Ki = 0.794 nM` and `hD2S Ki = 3.981 nM`.

---

## 3. Clinical Development Status & Human Oral PK / Free-Concentration Analysis

**Clinical Discrepancy Flag:** Although ChEMBL lists `max_phase = 2`, **ClinicalTrials.gov lists only two `TERMINATED` Phase 1 studies** (and OpenFDA returns `404` — no approved label):
- **`NCT00581243`** (Wyeth / Pfizer; start `2008-01-01`, actual primary completion `2008-05-01`, `n = 32` actual): Randomized triple-masked MAD of oral **SLV-313 sustained-release (SR) tablets `2 mg`, `5 mg`, `10 mg` (fixed) + titration arm**, **QD × 14 days**, schizophrenia/schizoaffective disorder. Status: **`TERMINATED`** (`whyStopped: None`, no results posted).
- **`NCT00620568`** (Wyeth / Pfizer; start `2008-02`, actual completion `2008-03`, `n = 32` est.): Companion 14-day oral SLV-313 SR MAD study. Status: **`TERMINATED`** (`whyStopped: None`, no results posted).

**Oral Bioavailability & Human PK Data Gaps:**
- **Human `%F`, `Cmax`, `AUC`, `t1/2`, `fu`, `Vd`, `CL`, glucuronidation/sulfation:** **UNPUBLISHED.** No peer-reviewed human PK dataset was found in PubMed, EuropePMC, or ClinicalTrials.gov. Use of a **sustained-release (SR)** formulation at `2–10 mg QD` implies rapid absorption/short `t1/2` or peak-concentration tolerability limits (e.g., `5-HT1A`-mediated nausea/hypothermia/orthostasis or `D2` effects) — unconfirmed without Wyeth's internal IB.
- **Preclinical oral & CNS proof-of-exposure (qualitative):** Oral SLV-313 blocked apomorphine-induced emesis in dogs (`PMID:18773888`) and avoided catalepsy up to `60 mg/kg p.o.` in rats (`PMID:16710314`). Systemic mouse striatal `D2` occupancy `ID50 = 0.78 mg/kg` (`PMID:16947046`); rat i.p. methylphenidate normalization `ED50 = 1.4 mg/kg`, lower-lip retraction `0.32 mg/kg`, flat-body posture `1.7 mg/kg`, catalepsy `>40 mg/kg` (`PMID:17300168`). **P-gp substrate screens negative** (`AID:1346986`/`1346987`, `PMID:31515284`).

**Free-Concentration Sensitivity Analysis (`1 ng/mL = 2.466 nM` at `MW = 405.47`):**  
Assuming typical plasma protein binding for a basic lipophilic arylpiperazine (`XLogP = 3.7`, modeled **`fu = 0.02`**, sensitivity `0.01–0.05`) across realistic `2–10 mg` SR exposure bounds (`Cmax,total = 1–100 ng/mL`):

| Scenario (`Cmax,total`) | Modeled `Cmax,u` (`fu = 0.02`; range `0.01–0.05`) | `h5-HT1A` Occ. (`Ki = 0.79 nM`) | `hD2S/D3` Occ. (`Ki = 3.98 nM`) | `h5-HT2B` Occ. (`Ki = 12.6 nM`) | Pred. NLRP3 Occ. (`Kd = 121 nM`) | Ratio `Cmax,u / MCC950 (8 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1 ng/mL` (`2.5 nM`) | `0.05 nM` (`0.02–0.12 nM`) | `6%` (`3–13%`) | `1%` (`1–3%`) | `0.4%` (`0–1%`) | `0.04%` | `0.006×` |
| `10 ng/mL` (`24.7 nM`) | `0.49 nM` (`0.25–1.23 nM`) | `38%` (`24–61%`) | `11%` (`6–24%`) | `4%` (`2–9%`) | `0.4%` | `0.06×` |
| `50 ng/mL` (`123.3 nM`) | `2.47 nM` (`1.23–6.17 nM`) | `76%` (`61–89%`) | `38%` (`24–61%`) | `16%` (`9–33%`) | `2.0%` | `0.31×` |
| `100 ng/mL` (`246.6 nM`) | `4.93 nM` (`2.47–12.33 nM`) | `86%` (`76–94%`) | `55%` (`38–76%`) | `28%` (`16–49%`) | `3.9%` | `0.62×` |
| **Hypothetical NLRP3 `Kd`** | **`121.4 nM`** *(needed for 50% occ.)* | **`99.3%`** | **`96.8%`** | **`90.6%`** | `50%` | `15.2×` |

**Interpretation:** Reversing the selectivity gap is impossible. At any tolerable CNS exposure (`Cmax,u ≤ 5 nM`), NLRP3 occupancy is negligible (`≤4%` even ignoring the MD instability penalty). Pushing `Cmax,u` to `121–225 nM` would completely saturate `5-HT1A`, `D2`, `D3`, `D4.4`, and `5-HT2B` (`>90%`).

---

## 4. Safety, Toxicology & Regimen Suitability Matrix

| Safety Domain | Verified Evidence / Assay | Severity | Clinical Impact for Aging Repurposing |
| :--- | :--- | :--- | :--- |
| **CNS `D2`/`D3` Blockade** | `hD2S/D3 Ki = 3.98 nM`, full antagonist/inverse agonist (`PMID:16710314`, `PMID:17239906`) | **CRITICAL** | EPS, tardive dyskinesia, sedation, hyperprolactinemia risk chronically |
| **`5-HT1A` Full Agonism** | `h5-HT1A Ki = 0.79 nM`, `pEC50 = 9.0` (`PMID:16710314`); rat LLR `ED50 = 0.32 mg/kg` | **HIGH** | Nausea, dizziness, hypothermia, serotonin-syndrome symptoms |
| **`5-HT2B` Cardiotoxicity** | `h5-HT2B Ki = 12.59 nM` (`AID:298483`, `PMID:17880057`); agonist/antagonist **undisclosed** | **HIGH (Red Flag)** | Chronic `5-HT2B` agonism causes **valvular heart disease / PAH** (`PMID:42209433`) |
| **CYP Inhibition / DDI** | qHTS active: `CYP3A4 4.77 µM` (`AID:1645841`), `CYP2D6 9.52 µM` (`AID:1645840`), `CYP3A7 9.52 µM` (`AID:1963596`), `CYP2C9 10.68 µM` (`AID:1645842`); `CYP3A7` stability active (`AID:2282659`) | **MODERATE** | Low DDI risk at nM CNS exposure; problematic if escalated to µM |
| **hERG / QTc Prolongation** | **No experimental IC50 found**; basic lipophilic arylpiperazine chemotype (`XLogP 3.7`) | **UNKNOWN / ALERT** | Mandatory ICH S7B liability prior to any human dosing |
| **Cytotoxicity / Genotox** | Caco-2 `CC50 = 75.9 µM` (`AID:1409600`); NCGC `AID:1296008` inactive/inconclusive; MV4-11 naive inconclusive `0.0103 µM` vs resistant `11.58 µM` (`AID:1963823`/`1963824`); Ames/DILI **missing** | **LOW–UNCERTAIN** | Not broadly cytotoxic (`>19,000×` vs `D2 Ki`), but `MV4-11` & GLP tox unresolved |
| **Regulatory / Black-Box** | Unapproved; OpenFDA 404; ChEMBL `black_box_warning = 0` *(reflects non-approval, not safety)*; 2 terminated Phase 1 trials | **HIGH** | No clinical safety label or post-marketing exposure |

**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**. Neither chronic daily dosing (unacceptable `D2`/`D3`, `5-HT1A`, and unresolved `5-HT2B` valvulopathy liabilities) nor intermittent pulse dosing (zero PK/NLRP3 window, acute CNS/cardiac risk) is viable for geroprotection.

---

## 5. Commercial Access, IP & Strategic Recommendation

- **CAS / Access:** **`222551-17-9`**, available exclusively as an unapproved research chemical from **44 PubChem chemical vendors** (including MedChemExpress MCE, Adooq BioScience, CymitQuimica, AstaTech Inc., eMolecules, Mcule, Chem-Space, AKos). **Not OTC, not marketed, no generic supply.**
- **Patents:** `225` patent identifiers cross-referenced in PubChem (e.g., `EP-0908458-B1`, `WO-2007025177-A2`, `US-20070049576-A1`).
- **Recommendation:** **Deprioritize immediately.** Do not advance adoprazine (`BROAD_00216`) to NLRP3 repurposing or animal efficacy studies. Direct screening resources toward non-CNS-active, chemically tractable NLRP3 scaffolds with verified sub-10 nM NACHT binding stability (e.g., `NT-0796`, `DFV890`, or `MCC950` bioisosteres).