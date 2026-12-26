# Primary Audit: Edaglitazone (`BROAD_01565`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (Discontinued Phase 2 thiazolidinedione PPARγ agonist; preclinical carcinogenicity & TZD class safety liabilities; no verified ROCK2 biochemical activity or unbound human Cmax).

---

## 1. Compound & Target Profile
- **Compound:** Edaglitazone (`BROAD_01565`; `CHEMBL3990804` [parent, max phase 2.0], `CHEMBL3989761` [sodium salt]; PubChem CID `9825701`; CAS `213411-83-7`, `892128-36-8`, `892128-35-7`; synonyms `BM 13.1258`, `RO 205-2349`, `R483`).
- **Physicochemical Properties:** `MW = 464.6 g/mol`, `XLogP = 5.5` (Ro5 lipophilicity violation), `7` rotatable bonds, `QED = 0.3954`.
- **Aging Target:** Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, UniProt `O75116`).
- **In Silico Docking & MD Summary:** Consensus score `-9.913 kcal/mol` (`-9.671` / `-10.155 kcal/mol`), `max_tanimoto = 0.198`, `17` contacts (`1` polar) across `ILE98_A, ARG100_A, GLY101_A, GLY104_A, ALA119_A, LEU123_A, GLU170_A, LEU221_A, ALA231_A, ASP232_A`. MD classified as `STABLE_BINDER` (`RMSD = 1.277 Å`, interaction energy `-31.78 kcal/mol`).

---

## 2. Literature Novelty & ChEMBL Pharmacology
- **PubMed / EuropePMC Novelty:** **High structural/target novelty.** Queries across EuropePMC/PubMed for `edaglitazone`, `BM 13.1258`, `RO 205-2349`, and `R483` combined with `ROCK2` or `Rho-associated` returned **0 true hits** (5 hits matched unrelated `R483` protein residue mentions). Edaglitazone is not published as a ROCK2 inhibitor or modulator.
- **ChEMBL Bioactivity (`CHEMBL3990804`):** Only 6 negative/low-activity screening records exist in ChEMBL: `HDAC6` (`CHEMBL1865`, `-23.79%` and `-4.87%` inhibition), `SARS-CoV-2` (`CHEMBL4303835`, `-4.18%` and `0.6%` at `10 uM`), and `Replicase polyprotein 1ab` (`CHEMBL4523582`, `16.47%` at `20 uM`). No `IC50` or `Ki` against ROCK2 (`CHEMBL2973`) is reported in ChEMBL or PubChem.
- **Known Primary Pharmacology & Off-Targets:** Edaglitazone is a potent, selective thiazolidinedione (TZD) **PPARγ** agonist (`AID 1346800`, `NP_619725`; `PMID:22489042`) with reported **PPARα** activity (`AID 1346733`, `NP_001001928`; `PMID:22489042`). It is >100-fold more potent than ciglitazone at PPARγ and exhibits potent antiplatelet activity via intraplatelet cAMP elevation at low concentrations (`PMID:28757415`). Any putative ROCK2 repurposing is severely confounded by dominant systemic PPARγ agonism.

---

## 3. Oral Bioavailability, Clinical PK & Dose Realism
- **Clinical Dosing & Oral Activity:** Edaglitazone is orally active and reached Phase 2 for type 2 diabetes (`NCT00057304`: `n = 190`, `RO 205-2349` at `2 mg QD` and `5 mg QD` for 16 weeks). Multiple-dose PK was also evaluated at `20 mg QD` in 58 healthy subjects and `12 mg QD` in 93 T2DM patients (`PMID:20549497`).
- **Metabolism & Pharmacogenomics:** Cleared primarily via **CYP2C19** (`PMID:20549497`). Homozygous poor metabolizers (`CYP2C19*2/*2`, `*2/*3`, `*3/*3`) showed a `3.9`-fold higher `AUC(0-24)` (95% CI: `2.7–5.7`) in healthy subjects and `2.0`-fold higher `AUC(0-24)` (95% CI: `1.5–2.6`) in T2DM patients compared with extensive metabolizers, while T2DM patients had `1.2`- to `2.4`-fold higher dose-normalized exposure than healthy volunteers.
- **Bioavailability (`%F`) & Unbound `Cmax` vs. Predicted Affinity:** Exact absolute human `%F` and unbound plasma `Cmax` (`nM`) from Roche's Phase 1/2 trials (`NCT00057304`, `PMID:20549497`) are proprietary/unpublished in open literature. Given low clinical doses (`2–12 mg/day`), high lipophilicity (`XLogP = 5.5`), and absence of any measured ROCK2 biochemical `IC50`/`Ki`, free plasma exposure sufficient for ROCK2 inhibition is unverified and unlikely to be achieved without saturating PPARγ.

---

## 4. Clinical Safety, Discontinuation & Regimen Assessment
- **Development Discontinuation:** Hoffmann-La Roche discontinued R483/edaglitazone development across all Phase 1 and Phase 2 programs around April 2006. Discontinuation was driven by **preclinical long-term rodent carcinogenicity findings** alongside TZD class-wide safety liabilities (fluid retention, edema, weight gain, hemodilution, and congestive heart failure risks associated with full PPARγ agonists), compounded by potent antiplatelet effects (`PMID:28757415`) and steep CYP2C19 genotype-dependent exposure variability (`PMID:20549497`).
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** — Unsuitable for chronic daily or intermittent geroprotective repurposing due to Phase 2 discontinuation over preclinical carcinogenicity concerns, TZD class cardiovascular/fluid-retention toxicity, and overwhelming PPARγ off-target pharmacology.

---

## 5. Lab & OTC Access
- **CAS:** `213411-83-7` (free acid/parent), `892128-36-8`, `892128-35-7`.
- **Availability:** Available only as a specialty research chemical (e.g., Cayman Chemical, MedKoo, R&D Systems, InvivoChem). **Not** FDA/EMA-approved, **not** available OTC, and **not** a cheap generic.