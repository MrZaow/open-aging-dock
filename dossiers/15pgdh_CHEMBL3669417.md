# Primary Scientific Audit: BI-187004 (`CHEMBL3669417`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification**: **`INTERMITTENT_PULSE_ONLY`** (unsuitable for unmonitored chronic daily dosing due to systemic 11β-HSD1-mediated HPA-axis activation, dose-dependent heart rate elevation, and lack of >28-day safety data).
- **Target**: Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, `UniProt:P15428`).
- **Candidate**: BI-187004 (VTP-34072; `CHEMBL3669417`; `CID:67223373`; `CAS:1303515-32-3`), a discontinued Boehringer Ingelheim Phase 2 oral `11β-HSD1` inhibitor.

---

## 2. Novelty & Structural Rationale (15-PGDH)
- **PubMed / EuropePMC Novelty**: **0 hits** linking `"BI 187004"` or `"VTP-34072"` with `"15-PGDH"`, `"HPGD"`, or `"prostaglandin"`. Repurposing BI-187004 for 15-PGDH inhibition is literature-novel.
- **Computational Binding & Similarity**:
  - Consensus docking score: **`-9.97 kcal/mol`** (Conf1 `-10.379 kcal/mol`, Conf2 `-9.561 kcal/mol`), `16` contacts (`2` polar) across `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A` (direct cofactor proximity).
  - Molecular dynamics: **`STABLE_BINDER`** (`mean RMSD = 1.542 Å`, `MD interaction energy = -22.63 kcal/mol`).
  - Chemical novelty: `max_tanimoto = 0.2529` vs. known 15-PGDH inhibitors; `QED = 0.7367`, MW `342.40 g/mol`, `ALogP = 3.38`, `PSA = 72.78 Å²`, `0` Lipinski violations.
- **Mechanistic Plausibility**: Both `15-PGDH` (`UniProt:P15428`) and `11β-HSD1` (`CHEMBL4235`) belong to the NAD(P)-dependent Short-Chain Dehydrogenase/Reductase (SDR) superfamily, providing a structural rationale for BI-187004 binding near `NAD302_A`. However, direct biochemical `IC50`/`Ki` against `CHEMBL1293255` has **never been experimentally tested**.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary Target Potency (`CHEMBL4235`)**: BI-187004 is a potent, selective `11β-HSD1` inhibitor with **`IC50 = 26.0 nM`** in HTRF assays (`CHEMBL3638823`, `CHEMBL3886210`, `CHEMBL5726245`; ~`31 nM` in vendor reports). No other ChEMBL target bioactivities are recorded.
- **Selectivity / On-Target Endocrine Risk**: Because `11β-HSD1` `IC50 = 26 nM`, clinically relevant plasma concentrations achieve **>85% adipose and near-complete hepatic `11β-HSD1` inhibition** even at `10–20 mg` (`PMID:34391480`, `PMID:36478142`), triggering compensatory **hypothalamic-pituitary-adrenal (HPA) axis activation** (elevated ACTH and total urinary corticosteroids). Unless BI-187004 inhibits `15-PGDH` at single-digit nanomolar potency, `11β-HSD1` blockade is an unavoidable pharmacological off-target effect.

---

## 4. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
- **Oral Absorption & Clearance (`PMID:34391480`, `PMID:38652112`)**:
  - Rapid oral absorption (`tmax = 1.0–2.25 h` across `2.5–360 mg` single doses); Phase 1 tablet vs. oral solution / food-effect bioavailability studied (`NCT02161432`), though **absolute oral `%F` is unpublished**.
  - Low apparent oral clearance (`CL/F = 4.21–6.44 L/h` over `5–360 mg`) and minimal renal excretion (`fe,0-72h = 3.00–4.93%`), indicating low hepatic extraction and primarily metabolic clearance.
  - Terminal `t1/2` is `13.4–33.5 h` after single doses (`PMID:34391480`) and longer upon multi-dosing (steady state reached by day 7 in 28-day dosing, `PMID:36478142`). Exhibits nonlinear **target-mediated drug disposition (TMDD)** at low doses (`<80 mg`) due to saturable hepatic `11β-HSD1` binding (`Bmax ~ 8,000 nmol`, `kon = 0.102 nM^-1 h^-1`, `koff = 0.11 h^-1`; `PMID:38652112`).
- **Observed Human Plasma `Cmax` (`PMID:34391480`, single oral doses)**:
  - `10 mg`: `502 nM` (`0.502 µM`)
  - `20 mg`: `1,030 nM` (`1.03 µM`)
  - `40 mg`: `2,210 nM` (`2.21 µM`)
  - `80 mg`: `2,460 nM` (`2.46 µM`)
  - `160 mg`: `8,310 nM` (`8.31 µM`)
  - `240 mg`: `7,120 nM` (`7.12 µM`)
  - `360 mg`: `13,400 nM` (`13.4 µM`)
- **Unbound Exposure vs. Affinity**: Exact human plasma `fu` is not published in accessed papers, but adipose tissue (AT) microdialysis/biopsy measurements (`PMID:34391480`) show `AT C10h` of `38.1 nM` (at `20 mg`), `128 nM` (at `80 mg`), `653 nM` (at `240 mg`), and `857 nM` (at `360 mg`), demonstrating mid-nanomolar to sub-micromolar free tissue concentrations. This overlaps plausible sub-µM `15-PGDH` binding suggested by `-9.97 kcal/mol` docking, but leaves zero therapeutic window below `11β-HSD1` saturation (`26 nM`).

---

## 5. Clinical Safety, Trials & Commercial Status
- **Clinical Trials**: 6 completed Phase 1/2 studies (`NCT01587417`, `NCT02109679`, `NCT02150824`, `NCT02161432`, `NCT02254148`, `NCT02305901`) in healthy volunteers and overweight/obese T2DM patients.
- **Safety Profile (`PMID:34391480`, `PMID:36343645`, `PMID:36478142`)**:
  - **Positives**: No acute DILI, cytotoxicity, or clinically relevant ECG/QTc abnormalities in single-dose studies (`PMID:34391480`); generally well tolerated over 14–28 days (drug-related AEs `22.6–24.4%` in Phase 2, mainly headache, diarrhea, dizziness, flushing).
  - **Liabilities**: In the 28-day Phase 2 trial (`NCT02150824`, `PMID:36478142`), BI-187004 caused a **dose-dependent increase in heart rate** from baseline (`+1.8 ± 8.2 bpm` at `20 mg`, `+2.3 ± 8.3 bpm` at `80 mg`, **`+8.5 ± 6.4 bpm`** at `240 mg` vs. `+0.3 ± 6.9 bpm` placebo), **statistically significant increases in weighted mean daily glucose** (`p < 0.05` at `80` and `240 mg`), and HPA-axis activation. It failed to improve T2DM/weight endpoints. No >28-day chronic toxicology or hERG `IC50` data are published.
- **CAS & Availability**: `CAS:1303515-32-3` is verified; **not FDA/EMA-approved or OTC** (discontinued Phase 2 asset, available only as a research reagent from Cayman Chemical / MedChemExpress).

---

## 6. Next Experimental Gates
1. Measure biochemical `IC50`/`Ki` against recombinant human `15-PGDH` (`UniProt:P15428`) vs. `11β-HSD1` (`26 nM`) to determine selectivity.
2. Measure human plasma `fu` and test pulsed (`INTERMITTENT_PULSE_ONLY`) dosing windows for `PGE2` elevation without sustained HPA-axis or heart-rate drift.