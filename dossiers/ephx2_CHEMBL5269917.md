# Primary Audit: Segigratinib (`CHEMBL5269917`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (disqualified from both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens).
- **Summary Rationale:** Although segigratinib exhibits strong *in silico* docking (`-12.049 kcal/mol`) and stable MD binding (`1.221 Å` RMSD) to human sEH (`UniProt:P34913`), it is an unapproved Phase 2 oncology kinase inhibitor with sub-nanomolar to low-nanomolar potency against **FGFR1–3** (`IC50 = 0.5–3.6 nM`) and **CSF1R** (`IC50 = 3.8 nM`), precluding any viable therapeutic window for geroprotective sEH inhibition.

---

## 2. Compound Identity, CAS & Commercial Availability
- **Compound:** Segigratinib (investigational codes: `3D185`, `HH185`)
- **Identifiers:** `CHEMBL5269917` | `PubChem CID:118893637` | `CAS:1882873-93-9`
- **Physicochemical Profile:** Formula `C27H28Cl2N6O3`, MW `555.47 Da` (PubChem `555.5`), `XLogP = 4.9` (`ALogP = 5.39`), `PSA = 104.40 Å²`, HBA `7`, HBD `3`, rotatable bonds `6`, `2` Lipinski Ro5 violations, `QED = 0.2932`.
- **Availability & Regulatory Status:** **Not FDA/EMA-approved and not available OTC or as a supplement.** Available solely as a research-grade reagent (e.g., MedChemExpress, Adooq) and in oncology clinical trials (`max_phase = 2` in ChEMBL; `NCT04221204` Phase 1 completed; `NCT05039892` Phase 2 in *FGFR2*-altered cholangiocarcinoma, status `NOT_YET_RECRUITING`).

---

## 3. PubMed / Literature Novelty vs. `EPHX2`
- **Target:** Human Soluble Epoxide Hydrolase (`EPHX2`, `CHEMBL2409`, `UniProt:P34913` / `HYES_HUMAN`).
- **Novelty Check:** NCBI E-utilities returned `HTTP 500` during both pre-fetch and direct verification; fallback querying via **EuropePMC** yielded **25** publications referencing segigratinib / `3D185` / `HH185` / `1882873-93-9` and **0** co-mentions with `EPHX2`, `soluble epoxide hydrolase`, or `sEH`.
- **Tanimoto & Structural Novelty:** Maximum Tanimoto similarity to known sEH ligands is `0.1778`, indicating the *in silico* hit is computationally novel. However, novelty is offset by severe off-target kinase pharmacology.

---

## 4. Computational Binding vs. Known ChEMBL Pharmacology
- **Docking & MD (`EPHX2` / `CHEMBL2409`):**
  - Consensus docking score: `-12.049 kcal/mol` (`conf1 = -11.357 kcal/mol`, `conf2 = -12.74 kcal/mol`).
  - Contacts: `13` total (`4` polar) engaging active-site/pocket residues including catalytic triad aspartate `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, `MET503_A`, `PHE267_A`, `PHE381_A`, `PHE497_A`.
  - MD simulation: `STABLE_BINDER` (`mean RMSD = 1.221 Å`, interaction energy `-46.76 kcal/mol`).
- **Known On-Target Antineoplastic Activity (`CHEMBL5269917`, 13 ChEMBL nM records):**
  - **FGFR1 (`CHEMBL3650`):** `IC50 = 0.5 nM` (`pChEMBL = 9.30`)
  - **FGFR2 (`CHEMBL4142`):** `IC50 = 1.3 nM` (`pChEMBL = 8.89`)
  - **FGFR3 (`CHEMBL2742`):** `IC50 = 3.6 nM` (`pChEMBL = 8.44`)
  - **CSF1R / M-CSFR (`CHEMBL1844`):** `IC50 = 3.8 nM` (`pChEMBL = 8.42`)
  - **FGFR4 (`CHEMBL3973`):** `IC50 = 51.4 nM` (`pChEMBL = 7.29`)
- **Mechanistic Evidence:** Preclinical data (`PMID:31438996` / `PMC6704710`) establish `3D185` as a potent dual FGFR1/2/3 and CSF1R inhibitor that suppresses tumor cell viability, macrophage survival, and M2-like polarization in cancer models.

---

## 5. Human PK, Oral Bioavailability (`%F`), and Unbound `Cmax` vs. Affinity
- **Oral Administration & Dosing:** In Phase 1 study `NCT04221204` (subjects with advanced solid tumors, `COMPLETED`, `hasResults = False`), `3D185` was administered orally in escalating cohorts of **50, 100, 150, 200, 250, and 300 mg QD** (28-day cycles after a 7-day single-dose PK lead-in). Note that ChEMBL marks `oral: False` because no approved oral drug product exists.
- **PK Data Gap:** Exact human oral bioavailability (`%F`), plasma protein binding (`fu`), and unbound `Cmax` values are not publicly disclosed in peer-reviewed literature (`pubmed_pk_safety: []`; `NCT04221204` results unpublished). Given `MW = 555.47 Da`, `ALogP = 5.39`, and `2` Ro5 violations, oral absorption and high plasma protein binding are expected, with likely significant CYP-mediated hepatic first-pass metabolism typical of lipophilic small-molecule TKIs.
- **Window Failure:** Even without published unbound `Cmax`, achieving free concentrations capable of inhibiting `EPHX2` would inevitably exceed the `0.5–3.8 nM` `IC50` thresholds of FGFR1–3 and CSF1R, producing full kinase target engagement before meaningful sEH modulation.

---

## 6. Clinical Safety & Toxicology Assessment
- **Cytotoxicity & Antineoplastic Class Toxicity:** As a potent dual FGFR1/2/3 + CSF1R kinase inhibitor (`PMID:31438996`), segigratinib carries high clinical risk incompatible with longevity repurposing:
  - **On-target FGFR1–3 toxicities:** Hyperphosphatemia (via impaired renal phosphate excretion, explicitly monitored/excluded with ectopic mineralization criteria in `NCT05039892`), soft-tissue/ectopic calcification, mucosal/stomatitis injury, nail/skin toxicity, and ocular/retinal toxicities characteristic of selective FGFR inhibitors.
  - **On-target CSF1R toxicity:** Macrophage depletion and immune-microenvironment remodeling (`IC50 = 3.8 nM`), risking impaired tissue repair, hepatotoxicity/transaminase elevation, and immune dysregulation during chronic exposure.
- **Conclusion:** Segigratinib (`CHEMBL5269917`) fails clinical safety criteria for `EPHX2` repurposing and is **rejected** (`REJECTED_CLINICAL_SAFETY`).