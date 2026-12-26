# Primary Scientific Audit: LABUXTINIB (`CHEMBL3962292`) vs 15-PGDH (`CHEMBL1293255`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (strictly provisional; unsuitable as a `CHRONIC_DAILY_CANDIDATE` due to potent `20–58 nM` c-KIT inhibition, ~40 h half-life, and dose-dependent hemoglobin/neutrophil reductions observed in Phase 1).
- **Rationale:** Labuxtinib (also known as `THB335`) is an investigational oral Type II c-KIT tyrosine kinase inhibitor currently in Phase 2 for chronic spontaneous urticaria (`NCT07766499`), not an approved or OTC agent. Although it displays a structurally novel scaffold relative to known 15-PGDH inhibitors (`max_tanimoto = 0.2135`) and stable in silico binding (`-10.817 kcal/mol`, MD RMSD `1.402 Å`), there is **zero experimental validation** against 15-PGDH (`UniProt: P15428`) and **undisclosed human Cmax / %F**, preventing verification of a therapeutic window below its nanomolar c-KIT myelosuppressive liability.

---

## 2. Target Validation & PubMed Novelty
- **Aging Target (`CHEMBL1293255`, `UniProt: P15428`):** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH) is a validated pro-aging "gerozyme" degrading PGE2; pharmacological inhibition (e.g., SW033291) ameliorates age-related heart failure (`PMID: 39952309`) and protects the blood-brain barrier in Alzheimer's disease and TBI models (`PMID: 40397680`).
- **Literature Novelty:** PubMed queries return **0 publications** linking Labuxtinib or `THB335` to `15-PGDH` or `HPGD`. The sole indexed PubMed paper on Labuxtinib (`PMID: 42636923`) characterizes it via SPR, LiP-MS, and MD exclusively as a **Type II c-KIT kinase inhibitor** targeting the inactive kinase conformation. Thus, 15-PGDH repurposing is computationally novel but experimentally unconfirmed.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Verified Bioactivity (`CHEMBL3962292`):** ChEMBL contains 4 quantitative `nM` records, all targeting **Mast/stem cell growth factor receptor Kit (`CHEMBL1936`)** in SCF-dependent cell proliferation assays:
  - `IC50 = 20.0 nM` (`pChEMBL = 7.70`)
  - `IC50 = 58.0 nM` (`pChEMBL = 7.24`)
- **Off-Target Risk:** Because `IC50` for c-KIT is `20–58 nM` (with literature/vendor assays reporting wild-type c-KIT potency near `~5 nM` and PDGFR activity), any systemic exposure in the mid-nanomolar to micromolar range will cause potent on-target KIT blockade and mast-cell depletion.

---

## 4. Human Oral Bioavailability, PK & Exposure vs Affinity
- **Physicochemical & ChEMBL Metadata:** `CID: 71280305`, MW `377.4 g/mol`, XLogP `3.8`, 4 rotatable bonds, QED `0.5851`. Note that ChEMBL metadata flags `oral: False` (incomplete curation), whereas ClinicalTrials.gov records confirm **oral capsule/tablet dosing** (`NCT06425861`, `NCT07766499`).
- **Clinical PK/PD (`NCT06425861`):** In a completed Phase 1 SAD/MAD trial in healthy volunteers (SAD `21, 41, 82, 164, 205 mg`; 14-day QD MAD and `100 mg` capsule cohort), THB335 exhibited high preclinical oral bioavailability, a mild positive food effect, dose-proportional exposure, and a long human elimination half-life of **~40 hours** supporting once-daily dosing. Dose-dependent serum tryptase reductions reached **13% to 84–85%**, confirming robust systemic c-KIT engagement in humans.
- **PK Gap:** Quantitative human plasma **Cmax** (`nM`/`µM`), absolute oral **%F**, and unbound fraction (**fu**) are **not publicly disclosed** in ClinicalTrials.gov or peer-reviewed literature, nor is any `IC50` or `Ki` known for 15-PGDH (`CHEMBL1293255`). Consequently, unbound human Cmax vs 15-PGDH affinity cannot be established.

---

## 5. Clinical Safety, DILI History & Commercial Availability
- **Class DILI History:** The earlier-generation clinical candidate from Third Harmonic Bio's KIT series, **THB001**, was **terminated in Phase 1** (`NCT05510843`) due to *"moderate drug induced liver injury in two subjects enrolled in the first dose cohort"* attributed to reactive metabolite formation.
- **THB335 Safety Profile (`NCT06425861`):** Labuxtinib (`THB335`) was structurally redesigned to eliminate this reactive-metabolite DILI risk; in Phase 1 SAD/MAD, transient asymptomatic transaminase elevations occurred but were judged **unrelated to THB335**, enabling advancement to Phase 2 (`NCT07766499`). However, THB335 produced clear **on-target KIT toxicities**, including **dose-dependent reductions in hemoglobin and neutrophil counts (hematologic/myelosuppressive signal)** and **transient hair color changes / hair thinning**, which limit chronic daily use in healthy aging populations—especially given the `~40 h` half-life that prevents rapid drug washout even under intermittent dosing.
- **CAS & Commercial Availability:** Verified **CAS `1426449-01-5`** (PubChem `CID: 71280305`; UNII `QNX4G754W6`). **Not FDA/EMA-approved and not OTC**; available solely as an investigational clinical asset (`THB335`, Calixis Inc.) or research-grade chemical (e.g., MedChemExpress `HY-156619`).

---

## 6. Recommended Next Steps
1. Run an in vitro human recombinant **15-PGDH (`UniProt: P15428`)** enzymatic `IC50`/`Ki` assay alongside a counter-screen against c-KIT (`CHEMBL1936`, `IC50 = 20–58 nM`) to determine whether 15-PGDH selectivity (`IC50 << 20 nM`) exists.
2. Obtain human Phase 1 unbound `Cmax` and `%F` from `NCT06425861` disclosures to evaluate whether sub-myelosuppressive microdosing is feasible; otherwise deprioritize in favor of non-kinase 15-PGDH scaffolds.