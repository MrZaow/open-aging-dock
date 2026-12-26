# Primary Audit: Ifenprodil (`CHEMBL305187`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Novelty
* **Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; `CHEMBL1293255`, UniProt `P15428`), a prostaglandin-degrading gerozyme implicated in muscle stem cell and tissue regeneration (`PMID:33426889` unrelated stereoisomer; 15-PGDH aging biology reviewed in Palla et al.).
* **Compound Identity:** **Ifenprodil** (`CHEMBL305187`, PubChem `CID 3689`, CAS `23210-56-2` free base / `136172-79-7` tartrate; `MW 325.4`, `XLogP 3.9`, `QED 0.8793`, `max_tanimoto 0.1772`). Prescription drug marketed as **Cerocral / Vadilex** (ATC `C04AX28`, approved outside the US) and investigated as **NP-120** (Algernon Pharmaceuticals); **not OTC**.
* **PubMed & ChEMBL Novelty:** **Novel computational hypothesis (unvalidated).** PubMed returns **0 publications** linking ifenprodil to `15-PGDH` or `HPGD`, and ChEMBL holds **0 bioactivity records** for `CHEMBL305187` against `CHEMBL1293255`.
* **Docking & Molecular Dynamics:** Strong consensus docking (`-10.329 kcal/mol`; `conf1: -10.405`, `conf2: -10.253 kcal/mol`) across `16` contacts (`NAD302_A`, `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `PHE185_A`), but only **`1` polar contact** and **`MARGINAL_BINDER`** MD stability (`md_rmsd_mean_A = 3.195 Å`, `md_interaction_kcal = -47.44 kcal/mol`), indicating pose drift in the active site.

---

## 2. Pharmacology & Off-Target Liability (`219` ChEMBL nM Records)
Ifenprodil is a promiscuous CNS/vasoactive polypharmacology agent whose known nanomolar targets would dominate systemic exposure:
* **EBP (`CHEMBL5525`, 3-beta-hydroxysteroid-Delta(8),Delta(7)-isomerase):** `Ki = 2.71 nM` (`pChEMBL 8.57`), `4.7 nM`, `19.8 nM`.
* **Sigma-1 Receptor (`CHEMBL287` / `CHEMBL3602`):** `IC50 = 3.9 nM` (`pChEMBL 8.41`), `Ki = 4.9 nM` (`pChEMBL 8.31`).
* **Adrenergic Alpha-1 (`CHEMBL1907610`):** `IC50 = 100.0–110.0 nM` (`pChEMBL 6.96–7.00`) — vasodilatory/orthostatic hypotension risk.
* **GluN2B-NMDA Receptor (`CHEMBL1907608`):** `IC50 = 263.0 nM` (`pChEMBL 6.58`); literature GluN1/GluN2B `IC50 = 110–340 nM`, `Ki ≈ 10 nM` (`PMID:21677647`, `PMID:26912815`, `PMID:11554553`) — sedation/CNS modulation.
* **Serotonergic / Histaminergic:** `5-HT1A` (`CHEMBL3737`, `IC50 = 238.0 nM`), `5-HT2A` (`CHEMBL3446`, `IC50 = 610.0 nM`), `H1` (`CHEMBL231`, `IC50 = 1000.0 nM`).
* **hERG / Cardiac K+ Channels (`CHEMBL240`):** `IC50 = 100.0 nM` (`CHEMBL1671772`, `PMID:21185626`) and `AC50 = 670.0 nM` in the Novartis Secondary Pharmacology Database (`CHEMBL5291721`, `PMID:37468498`), corroborated by cardiac inwardly rectifying K+ channel inhibition (`PMID:17460149`).

---

## 3. Human PK, Oral Bioavailability & Exposure Mismatch
* **Clinical Oral Dosing:** Standard cerebral vasodilator regimen is `20 mg` TID (`60 mg/day`); repurposing trials (`NP-120`: `NCT04318704` IPF, `NCT04382924` COVID-19, `NCT01896388` PTSD, `NCT06330077` MS) evaluate oral dosing around `60–120 mg/day`.
* **Absorption & First-Pass Metabolism:** Poor oral bioavailability (**`%F ≈ 5%`**) driven by rapid first-pass phase II **glucuronidation** of its phenolic hydroxyl group (`Tmax ~ 20–60 min`, short plasma `t1/2 ≈ 1–4.3 h`).
* **Plasma Protein Binding & Unbound Cmax vs. Affinity:** Substantial PPB (`~68–80%`, `fu ≈ 0.24–0.32`). At `20–60 mg` oral doses with `~5%` bioavailability, systemic unbound Cmax lies in the low-nanomolar range—already engaging EBP (`2.7 nM`) and Sigma-1 (`3.9 nM`), while leaving no clean therapeutic window to drive high occupancy of an unvalidated, MD-marginal 15-PGDH site without encroaching on alpha-1 (`100 nM`), GluN2B (`263 nM`), and hERG (`100–670 nM`) thresholds.

---

## 4. Clinical Safety & Regimen Classification
* **Regulatory Safety:** Approved prescription drug in France/Japan (`black_box_warning = 0`, `withdrawn = False`) and tolerated in Phase 2 `NP-120` trials (`NCT04318704`, `NCT04382924`).
* **Cardiovascular & CNS Liabilities:** Sub-micromolar hERG (`100–670 nM`) and alpha-1 (`100 nM`) blockade pose QT prolongation and hypotensive risks if doses are escalated to overcome `5%` oral bioavailability.
* **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (unsuitable as a `CHRONIC_DAILY_CANDIDATE` for systemic 15-PGDH geroprotection due to polypharmacology, `5%` oral `%F`, and hERG/alpha-1/GluN2B liabilities; would transition to **`REJECTED_CLINICAL_SAFETY`** if micromolar 15-PGDH IC50 requires dose escalation).

---

## 5. Required Verification Before Advancement
1. **Biochemical Assay:** Measure human recombinant `15-PGDH` (`P15428`) enzymatic `IC50` (must be `< 50 nM` to justify further interest).
2. **Quantitative Human PK & Cardiac Margin:** Verify unbound `Cmax` at `20 mg` TID / `NP-120` Phase 2 doses and confirm QTc margin relative to `hERG` `IC50 = 100–670 nM`.