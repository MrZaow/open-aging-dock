# Primary Audit: BP-897 (`BROAD_00777`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen & Safety Classification:** `REJECTED_CLINICAL_SAFETY`  
**Compound:** BP-897 (`CHEMBL25236`; PubChem CID `3038495` free base / CAS `192384-87-5`; CID `3038494` HCl salt / CAS `314776-92-6`)  
**SMILES:** `COc1ccccc1N1CCN(CCCCNC(=O)c2ccc3ccccc3c2)CC1`

---

## 1. Computational Binding & Novelty vs. ROCK2 (`CHEMBL2973`)
* **Docking & MD Stability:** BP-897 achieved a consensus docking score of **-9.928 kcal/mol** (`conf1 = -10.188 kcal/mol`, `conf2 = -9.668 kcal/mol`), forming **15 contacts** (1 polar) across `ILE98_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LEU123_A, ASP218_A, LEU221_A, ALA231_A, ASP232_A`. Explicit-solvent MD classified it as **`STABLE_BINDER`** (mean RMSD `1.761 Å`, interaction energy `-51.47 kcal/mol`).
* **Structural & Literature Novelty:** Tanimoto similarity to known ROCK2 ligands is low (`max_tanimoto = 0.3247`), and both **PubMed (`0` novelty hits)** and **ChEMBL (`0` ROCK2 `CHEMBL2973` records out of 172 total bioactivities for `CHEMBL25236`)** show no prior experimental link between BP-897 and ROCK2 inhibition.

---

## 2. ChEMBL Pharmacology & Off-Target Polypharmacology (`CHEMBL25236`)
BP-897 is a discontinued Bioprojet CNS ligand (`PMID:12847556`, `PMID:15233592`, `PMID:17588617`, `PMID:26422464`) with potent nanomolar activity across monoamine and cardiac targets that severely precludes selective ROCK2 repurposing:
* **Dopamine D3 (`CHEMBL234` / `CHEMBL3138`):** `Ki = 0.92–1.4 nM` (`EC50 = 1.8–3.0 nM`, partial agonist ~56–60% intrinsic activity).
* **Adrenergic Alpha-2A (`CHEMBL1867` / `CHEMBL327`) & Alpha-1 (`CHEMBL2094251` / `CHEMBL319`):** `Ki = 2.75 nM` (α2A) and `5.0–60.0 nM` (α1/α1A), driving cardiovascular/orthostatic selectivity liabilities.
* **Serotonin 5-HT2B (`CHEMBL1833`):** `Ki = 33.1 nM` (valvulopathy risk flag depending on functional agonism).
* **Dopamine D2 (`CHEMBL217` / `CHEMBL339`) & D4 (`CHEMBL219` / `CHEMBL3361`) / 5-HT1A (`CHEMBL214`):** `Ki = 61–210 nM` (D2), `38.9–300 nM` (D4), `81–174 nM` (5-HT1A).
* **Cardiac hERG / KCNH2 (`CHEMBL240`):** **`Potency = 1122.0 nM` (`1.12 µM`)** in a confirmatory qHTS inhibition assay (`CHEMBL1201862`). As a lipophilic basic arylpiperazine (`XLogP = 4.8`, `MW = 417.5`, `TPSA = 44.8 Å²`), BP-897 carries a verified micromolar hERG QT-prolongation liability.

---

## 3. Human Oral Bioavailability, PK & Clinical Realism
* **Human PK Gaps:** Although BP-897 entered Phase I/II trials in Europe (Bioprojet) for cocaine craving and Parkinson's disease (`clinical_trials_count = 0` on ClinicalTrials.gov), **no quantitative human oral bioavailability (`%F`), first-pass metabolism data, clinical dosing tables, or unbound human plasma `Cmax`** have been published in open peer-reviewed literature (`PMID:12847556`).
* **Affinity / Exposure Mismatch:** Any unvalidated ROCK2 engagement would occur at exposures orders of magnitude above BP-897's sub-nanomolar D3 (`Ki = 0.92 nM`) and low-nanomolar α2A/α1/5-HT2B (`Ki = 2.75–33.1 nM`) occupancy, rapidly colliding with its **`1.12 µM` hERG (`CHEMBL240`)** liability.

---

## 4. Safety Fit & Commercial Access
* **Regimen & Safety Classification — `REJECTED_CLINICAL_SAFETY`:** Discontinued in Phase II due to poor selectivity against adrenergic/monoamine off-targets, combined with a confirmed **hERG (`CHEMBL240`) potency of `1.12 µM`**, **5-HT2B (`Ki = 33.1 nM`)**, and **α1/α2A/D2/D3** CNS and cardiovascular activity. Unsuitable for chronic or intermittent systemic anti-aging repurposing.
* **Lab & OTC Access:** CAS `192384-87-5` (free base) / `314776-92-6` (HCl salt). Available only as a **research-use-only biochemical reagent** (e.g., MedChemExpress); **not an approved drug, not available OTC, and no generic exists**.