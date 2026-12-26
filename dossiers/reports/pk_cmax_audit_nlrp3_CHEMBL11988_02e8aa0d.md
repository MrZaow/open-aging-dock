<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL11988 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL11988` (`nlrp3_CHEMBL11988`)

**Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3)  
**Candidate:** `CHEMBL11988` (PubChem CID: `10994144`; BindingDB: `BDBM50474012`; InChIKey: `DCDFECYBRFGHIX-UHFFFAOYSA-N`)  
**IUPAC:** `1-cyclohexyl-3-[2,2-dimethyl-4-(2-oxo-1-pyridinyl)chromen-6-yl]sulfonylurea`  
**SMILES:** `CC1(C)C=C(n2ccccc2=O)c2cc(S(=O)(=O)NC(=O)NC3CCCCC3)ccc2O1`  
**Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Regulatory Status, Dosing Regimen & Oral Bioavailability (`%F`)

* **Regulatory & Development Phase:** Preclinical research compound only. ChEMBL records `max_phase: null`, `pref_name: null`, `first_approval: null`, `oral: false`, `parenteral: false`, `topical: false`, and `black_box_warning: 0`.
* **FDA / EMA Labels:** None exist.
* **Human Oral / Clinical Dosing Regimen:** **None established (N/A).**
* **Human Oral Bioavailability (`%F`):** **Unknown / Not measured in humans (N/A).** No human or preclinical ADME/PK publications were found in PubMed or EuropePMC (`pubmed_pk_safety: []`; EuropePMC query for `DCDFECYBRFGHIX-UHFFFAOYSA-N`, `CHEMBL11988`, and `BDBM50474012` returned `0` hits).

---

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), Half-Life & BBB Penetration

| PK / Physicochemical Parameter | Value | Source / Basis |
| :--- | :--- | :--- |
| **Human Total `Cmax`** | Not determined (N/A) | No human PK studies or labels |
| **Human Unbound `Cmax` (`Cmax,u`)** | Not determined (N/A) | No human PK studies or labels |
| **Plasma Protein Binding (`fu`)** | Not determined (N/A) | No experimental `fu`; sulfonylurea motif typically binds plasma albumin (inferred) |
| **Elimination Half-Life (`t1/2`)** | Not determined (N/A) | No human or animal PK reported |
| **Human BBB Penetration (`Kp,uu`)** | Not determined; **low predicted** (inferred) | TPSA `106.50 Å²`, HBD `2`, HBA `6`, MW `457.55`, XLogP `3.5` (ChEMBL/PubChem) |

* **Physicochemical & BBB Assessment:** Although `CHEMBL11988` satisfies Lipinski's Rule of 5 (`0` violations; QED `0.73`; 4 rotatable bonds), its polar surface area (`TPSA = 106.50 Å²`) exceeds typical CNS-penetrant thresholds (`<90 Å²`), and the acidic sulfonylurea group (`-SO2NHCONH-`) is generally ionized at physiological pH, disfavoring passive blood-brain barrier diffusion (inferred from structure and ChEMBL properties).

---

## 3. Target Potency vs. Exposure & ClinicalTrials.gov Check

* **NLRP3 Potency & In Silico Context:** Pre-fetched ChEMBL/PubMed queries show **0** experimental bioactivity records against NLRP3 (`chembl_total_nM_records: 0`). Computational docking gave a consensus score of `-9.845 kcal/mol` (`STABLE_BINDER`), which remains experimentally unvalidated.
* **Known Experimental Pharmacology (Off-Target):** In ChEMBL (`CHEMBL1135733`, Salamon et al., *J Med Chem* 2002; PMID `11855989`, DOI `10.1021/jm010999g`), `CHEMBL11988` was synthesized as a 6-sulfonylchromene **K(ATP)-channel opener** (4-pyridonechromene hybrid of bimakalim). Its only ChEMBL bioactivity record (`CHEMBL883640`) is binding to rat sulfonylurea receptor 2A (`ABCC9` / SUR2A, `CHEMBL3244`) in purified heart myocyte membranes with **`pKD = 5.25` (Kd ≈ `5.62 µM` = `5,623 nM`)**; SUR2B testing (`CHEMBL808828`) is marked `NT` (not tested). As noted in PMID `11855989`, chromene K(ATP)-channel openers exhibit potent vasodilatory activity in rat aorta/trachea with potential tachycardia liabilities.
* **Exposure vs. Potency Gap:** With **0 nM** verified human plasma exposure (`Cmax,u` unmeasured) and no human safety/tolerability data, unbound exposure cannot be confirmed to reach plausible NLRP3-inhibitory concentrations without triggering K(ATP)/SUR2-mediated vascular effects.
* **ClinicalTrials.gov Check:** **0** trials (`clinical_trials_count: 0` in pre-fetched evidence; confirmed `0` studies via ClinicalTrials.gov API v2 searches for `CHEMBL11988` and `sulfonylchromene`).

---

## 4. Conclusion

**Verdict: `PK_LOW_EXPOSURE`** — `CHEMBL11988` (CID `10994144`) is an unapproved, non-clinical 6-sulfonylchromene K(ATP)/SUR2A ligand (`max_phase: null`) with zero human PK data, zero clinical trials, no verified oral bioavailability or unbound human `Cmax`, unfavorable CNS/BBB physicochemical properties (TPSA `106.50 Å²`, acidic sulfonylurea), and no experimental NLRP3 validation. Advancing this scaffold would require de novo NLRP3 biochemical/cellular IC50 confirmation, selectivity profiling against SUR2A/K(ATP) channels, and preclinical ADME/PK characterization.