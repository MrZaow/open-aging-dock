## Executive Summary & Regimen Fit

- **Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(evaluated against `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` — unsuitable for both chronic daily longevity use and intermittent pulse repurposing)*.
- **Compound:** Acalabrutinib (ACP-196; Calquence; `CHEMBL3707348`; PubChem CID `71226662`; CAS `1420477-60-6`; MW `465.5` g/mol; XLogP `3`; 4 rotatable bonds).
- **Target:** Rho-associated protein kinase 2 (`ROCK2`; `CHEMBL2973`; UniProt `O75116`).
- **Dual Failure Mode:** (1) **Direct target falsification**—acalabrutinib shows **0% inhibition (100.0% remaining activity) of human ROCK2 at 1 uM** in ChEMBL ATP-competition profiling (`CHEMBL5685388` / `CHEMBL5678815`; `PMID:27903679`), concordant with the marginal MD stability (`md_verdict: MARGINAL_BINDER`, mean ligand RMSD `3.584 A`, interaction energy `-33.25 kcal/mol`); (2) **Severe oncology-grade toxicity** incompatible with preventive geroscience in healthy humans.

---

## 1. Identity, CAS & Commercial Availability

- **CAS Number:** `1420477-60-6` (verified via PubChem and FDA/NIH records; free base `CHEMBL3707348`, maleate salt `CHEMBL4594293`).
- **Regulatory & OTC Status:** FDA-approved **prescription-only** antineoplastic kinase inhibitor (Calquence) indicated for mantle cell lymphoma (MCL), chronic lymphocytic leukemia (CLL), and small lymphocytic lymphoma (SLL), e.g., `NCT02112526`, `NCT05057494`, `NCT05517265`, `NCT06441097`. **No over-the-counter (OTC) or nutraceutical availability.**

---

## 2. Target Novelty & Pharmacology (ChEMBL & PubMed)

- **ROCK2 (`CHEMBL2973`, UniProt `O75116`) Experimental Activity:** In `CHEMBL5678815` (`PMID:27903679`, *Clin Cancer Res* 2017; assay `CHEMBL5685388`), acalabrutinib at `1 uM` (`1,000 nM`) yielded `100.0%` remaining ROCK2 activity (no binding/inhibition), contradicting the in silico consensus docking score (`-10.034 kcal/mol`, `conf1: -10.571`, `conf2: -9.496`, `max_tanimoto: 0.211`).
- **PubMed Novelty:** PubMed queries yield `1` review hit for `acalabrutinib AND (ROCK2 OR ROCK1)` (`PMID:33513356`, general FDA-approved kinase inhibitor overview with no acalabrutinib-ROCK2 mechanistic link) and `8` hits for `acalabrutinib AND (aging OR senescence OR longevity)` (focused on CLL in older patients or BTK-class effects such as `PMID:38542207`, `PMID:36183125`, `PMID:34809665`).
- **Primary On-Target & Kinome Off-Targets (`CHEMBL3707348`):** Acalabrutinib is a covalent irreversible inhibitor of Bruton's tyrosine kinase (`BTK`, `CHEMBL5251`, Cys481):
  - `BTK` (`CHEMBL5251`): `IC50` = `3.0–5.1 nM` (recombinant), `Kd` = `21 nM`, human whole-blood CD19+ B-cell `IC50` = `198 nM`.
  - Select off-targets with covalent Cys conservation: `TEC` (`CHEMBL4246`, `Kd` = `14 nM`, `IC50` = `29 nM`), `ERBB4` (`CHEMBL3009`, `IC50` = `16 nM`, `Kd` = `140 nM`), `BMX` (`CHEMBL3834`, `IC50` = `46 nM`, `Kd` = `610 nM`), `TXK` (`CHEMBL4367`, `IC50` = `368 nM`), whereas `EGFR` (`CHEMBL203`, `IC50` = `1,000–3,513 nM`, `Kd` = `5,600 nM`), `ITK` (`CHEMBL2959`, `Kd` = `10,000 nM`), and `JAK3` (`CHEMBL2148`, `Kd` = `10,000 nM`) are largely spared.

---

## 3. Human Oral PK & Unbound Cmax vs. Affinity

Per the FDA prescribing information for Calquence (`100 mg` oral twice daily in B-cell malignancy patients):
- **Oral Bioavailability (`%F`):** `25%` geometric mean absolute bioavailability (`Tmax` ~`0.5 h`).
- **Half-Life (`t1/2`):** `1.4 h` for parent acalabrutinib (`6.4 h` for active metabolite ACP-5862).
- **Total & Unbound `Cmax`:** Geometric mean total `Cmax` = `563 ng/mL` (~`1.21 uM` at MW `465.5` g/mol; ACP-5862 `Cmax` = `451 ng/mL`). With `97.5%` plasma protein binding (unbound fraction `fu = 0.025`; ACP-5862 `98.6%` bound), **unbound plasma `Cmax,u` is ~`14.1 ng/mL` (~`30.2 nM`)**.
- **Exposure-Activity Gap:** Clinical unbound `Cmax,u` (~`30.2 nM`) completely saturates covalent `BTK` (`IC50` `3.0–5.1 nM`) but is **~33-fold below `1 uM` (`1,000 nM`)**, where acalabrutinib already exhibited **0% ROCK2 inhibition**. Thus, clinically achievable unbound plasma concentrations cannot engage `ROCK2`.

---

## 4. Clinical Safety & Toxicology Assessment

- **hERG (`CHEMBL240`):** `AC50 > 30,000 nM` (`>30 uM`; `CHEMBL5291721`, `PMID:37468498`), indicating low direct hERG channel liability.
- **FDA Warnings & Precautions (Prohibitive for Preventive/Longevity Use):**
  1. **Hemorrhage:** Fatal and serious bleeding events (GI, intracranial, hematuria), even without thrombocytopenia; exacerbated by antiplatelets/anticoagulants.
  2. **Serious & Opportunistic Infections:** Fatal bacterial, viral, and fungal infections driven by potent B-cell/BTK immunosuppression.
  3. **Hepatotoxicity / DILI:** Severe, life-threatening, and potentially fatal drug-induced liver injury (DILI) requiring baseline and serial liver enzyme/bilirubin monitoring and permanent discontinuation if confirmed.
  4. **Grade 3–4 Cytopenias:** Neutropenia, thrombocytopenia, and anemia requiring regular CBC monitoring.
  5. **Cardiac Arrhythmias:** Atrial fibrillation, atrial flutter, and ventricular arrhythmias.
  6. **Second Primary Malignancies:** Increased incidence of skin cancers and other solid tumors.

**Conclusion:** Reject acalabrutinib for `ROCK2` aging repurposing (`REJECTED_CLINICAL_SAFETY`) due to both proven inactivity against human `ROCK2` (`0%` inhibition at `1 uM`), sub-micromolar unbound plasma `Cmax` (~`30.2 nM`), potent immunosuppressive `BTK` engagement, and severe clinical toxicities (fatal hemorrhage, opportunistic infections, DILI, cytopenias, arrhythmias, and secondary malignancies).