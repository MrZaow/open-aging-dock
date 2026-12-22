# Primary Audit Dossier: Aderamastat (`CHEMBL5314499`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Audit Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional — contingent on wet-lab ROCK2 IC50/Ki validation and chronic toxicology >12 days)*
- **Candidate:** Aderamastat (`FP-025`, `FP-003`; `CHEMBL5314499`; PubChem `CID 67177374`; CAS `877176-23-3`)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt:O75116`)

Aderamastat is a clinical-stage (Phase 2) oral small-molecule **MMP-12 inhibitor** developed by Foresee Pharmaceuticals (`PMID:33331980`, `PMID:36094742`) that shows a strong *in silico* consensus docking score against ROCK2 (`-10.062 kcal/mol`; `max_tanimoto = 0.1735`). Although short-term human safety up to `400 mg BID` for 12 days is favorable (`NCT03858686`), there is **zero experimental evidence** of ROCK2 binding or kinase inhibition (`0` ChEMBL bioactivity records), no MD validation (`md_verdict: null`), and missing quantitative unbound plasma `Cmax` and absolute `%F` data in public records.

---

## 2. Docking, Structural Novelty & Target Plausibility
- **Docking Metrics:** Consensus `-10.062 kcal/mol` (`conf1: -10.366 kcal/mol`, `conf2: -9.758 kcal/mol`), `17` contacts (`4` polar) involving `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `ALA119_A`, `GLU140_A`, `GLU170_A`, and `ASP232_A`.
- **Physicochemical Profile:** Formula `C21H18N2O4S`, MW `394.45 g/mol`, XLogP `3.7` (ChEMBL ALogP `4.20`), PSA `80.57` A^2, HBD `2`, HBA `5`, `6` rotatable bonds, `0` Lipinski Rule-of-5 violations, QED `0.6127`.
- **Novelty vs. Known ROCK2 Inhibitors:** `max_tanimoto = 0.1735` indicates high structural novelty relative to canonical ROCK2 scaffolds.
- **Mechanistic Caveat:** Aderamastat contains an imidazolidine-2,4-dione (hydantoin) zinc-binding warhead engineered for catalytic zinc chelation in **MMP-12**, rather than a classical ATP-competitive kinase hinge-binding motif. Biochemical `ROCK2` (`UniProt:O75116`) `IC50`/`Ki` and kinome-wide selectivity profiling are mandatory before advancing this hit.

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **PubMed/EuropePMC Novelty:** `0` publications link Aderamastat (`FP-025`) to **ROCK2** or directly to lifespan/aging intervention trials. Interestingly, its native target **MMP-12** has independent links to age-related vascular/fibrotic pathology, including cerebral small-vessel disease (`PMID:41735646`) and macrophage-driven cardiac fibrosis (`PMID:42523188`).
- **ChEMBL Pharmacology & Known Off-Targets:** `CHEMBL5314499` has `0` quantitative `nM` bioactivity records and `0` annotated mechanisms in ChEMBL (`max_phase: 2.0`). Literature characterizes it as a non-hydroxamate selective **MMP-12** inhibitor with ~90-fold selectivity over MMP-2 and 200–300-fold selectivity over MMP-1, -3, -7, -8, -9, -13, and -14 (`PMID:36094742`, `PMC10087922`). Kinase off-target and hERG IC50 data are not publicly indexed.

---

## 4. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
- **Human PK (`PMID:33331980`, `NCT02238834`, `NCT03304964`; LC-MS/MS assay `PMID:39111068`):**
  - **Formulation dependence:** Neat API-in-Capsule (`50–800 mg` SAD) yielded low systemic exposure, whereas an amorphous solid dispersion (**ASD-in-Capsule**) improved oral exposure dose-dependently (`100`, `200`, `400 mg BID` MAD for 8 days).
  - **Half-life & Accumulation:** Elimination `t1/2` is **6–8 h** (`6 h` SAD; `8 h` MAD) with ~**1.7-fold** accumulation upon BID dosing. Food delayed `Tmax` without altering total exposure/bioavailability.
- **Unresolved PK/PD Margin:** Absolute oral `%F`, unbound plasma `Cmax` (`fu * Cmax`), and experimental ROCK2 `IC50`/`Ki` are **unreported** in public open-access sources (full numerical PK tables in `PMID:33331980` are paywalled). Therefore, whether clinical `400 mg BID` achieves free plasma concentrations matching putative nM/uM ROCK2 engagement cannot yet be verified.

---

## 5. Clinical Safety & Commercial Status
- **Clinical Trial Safety:**
  - `NCT02238834` (Phase 1 SAD) & `NCT03304964` (Phase 1 MAD, 8 days, total n=96 in `PMID:33331980`): Well tolerated; 1 AE in 800 mg API-in-Capsule SAD and 7 AEs across MAD cohorts.
  - `NCT03858686` (Phase 2a crossover in mild allergic asthma, `400 mg BID` x 12 days): **0/23 deaths** and **0/23 serious adverse events** on FP-025 (vs. 0/26 on placebo). Mild/moderate AEs (16/23 vs. 12/26 placebo) included headache (5 vs. 8), nasopharyngitis (5 vs. 2), dyspnea (3 vs. 2), fatigue (3 vs. 0), and nausea (3 vs. 0).
  - `NCT04750278` (Phase 2/3 severe COVID-19 ARDS, `100` or `300 mg BID`): Terminated early due to slow recruitment; SAEs and mortality were balanced with placebo (deaths: 9/30 at 300 mg BID, 10/29 at 100 mg BID, 10/31 placebo), reflecting underlying critical illness.
- **Chronic & Organ Safety Gaps:** No black-box warnings or acute DILI signals observed in <=12-day studies, but **chronic (>12 days) dosing safety, hERG liability, and long-term carcinogenicity/endocrine toxicology** remain unpublished. This restricts any prospective repurposing concept to **`INTERMITTENT_PULSE_ONLY`** pending chronic safety and ROCK2 hemodynamic (hypotension) evaluation.
- **CAS & Availability:** CAS `877176-23-3` is verified; **not OTC or clinically approved**—sold strictly for **Research Use Only (RUO)** by chemical suppliers (e.g., MedChemExpress, APExBIO).

---

## 6. Recommended Next Verification Steps
1. Run an enzymatic **ROCK2 (`UniProt:O75116`) kinase assay (`IC50`/`Ki`)** + broad kinome & hERG panel (`CHEMBL5314499` / CAS `877176-23-3`).
2. Perform **MD simulation** on the docked ROCK2 complex to verify binding-pose stability (resolving `md_verdict: null`).
3. Retrieve full `PMID:33331980` human `Cmax`/`AUC` tables and measure plasma protein binding (`fu`) to compute `fu * Cmax / ROCK2 IC50`.