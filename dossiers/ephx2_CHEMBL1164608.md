# Primary Audit Dossier: Fluazuron (`CHEMBL1164608`) × Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Verdict & Regimen Fit Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`).
- **Rationale:** Despite strong *in silico* docking and molecular dynamics stability at the `EPHX2` (`UniProt P34913`) active site, **Fluazuron (`CAS 86811-58-7`) is a veterinary benzoylphenylurea pesticide / ectoparasiticide**, not a human clinical drug. It has zero human clinical trials, no established human oral bioavailability (`%F`) or unbound plasma `Cmax`, severe lipophilic bioaccumulation (`XLogP 6.1`, ~78-day plasma half-life in cattle), chronic mammalian **uterine toxicity** (`NOEL 4.3 mg/kg/day`), and a low dietary Acceptable Daily Intake (`0–0.04 mg/kg/day`).

---

## 2. Target Novelty & *In Silico* Binding (`EPHX2` / `CHEMBL2409`)
- **Target:** Human Bifunctional epoxide hydrolase 2 (`EPHX2` / sEH; `CHEMBL2409`; `UniProt P34913`).
- **PubMed Novelty:** **100% novel** in literature (`pubmed_novelty = 0` records linking Fluazuron to `EPHX2`, sEH, or aging).
- **Computational Profile:**
  - Consensus docking score: **`-12.186 kcal/mol`** (`conf1 = -12.003 kcal/mol`, `conf2 = -12.368 kcal/mol`), `14` contacts (`9` polar) with `max_tanimoto = 0.2597` and `QED = 0.3996`.
  - Contacting pocket residues include catalytic/core sEH triad and lining residues: `ASP335_A`, `TRP336_A`, `MET339_A`, `THR360_A`, `GLN384_A`, `LEU408_A`, `SER412_A`, `MET419_A`, `ASP496_A`, `LEU499_A`.
  - MD simulation: **`STABLE_BINDER`** (`mean RMSD = 1.715 Å`, `MD interaction energy = -31.5 kcal/mol`).
  - *Structural note:* The acylurea (`-C(=O)-NH-C(=O)-NH-`) linker in Fluazuron structurally resembles classic 1,3-disubstituted urea sEH pharmacophores, explaining the strong pocket complementarity; however, this does not overcome the compound's non-drug toxicology.

---

## 3. ChEMBL Pharmacology & Known Off-Targets (`CHEMBL1164608`)
- **ChEMBL Development Flag Anomaly:** Although ChEMBL37 lists `max_phase = 2.0`, Fluazuron has `first_approval = null`, `oral = false`, `parenteral = false`, `topical = false`, `indication_class = null`, `0` annotated mechanisms, `0` drug indications, and **`0` human clinical trials** on ClinicalTrials.gov. Its `max_phase` entry does not represent an active or completed human clinical medicine.
- **Measured ChEMBL Bioactivities (`14` records, all micromolar/weak):**
  - `CHEMBL364` (*Plasmodium falciparum*): Potency `8492.1 nM` (~8.5 uM)
  - `CHEMBL1293278` (Geminin): Potency `8414.4 nM` and `23715.0 nM` (8.4–23.7 uM)
  - `CHEMBL612545` (Unchecked): `IC50 = 10000.0–20000.0 nM` (including `10620.5 nM`, `pChEMBL = 4.97`; `11814.4 nM`, `pChEMBL = 4.93`) and Potency `35481.3 nM`
- **Primary Mechanism (Veterinary):** Chitin synthesis inhibitor (benzoylphenylurea insect/acarine growth regulator) used exclusively to disrupt molting in cattle ticks (*Rhipicephalus microplus*; `PMID:39260103`, `PMID:40543358`, `PMID:43037786`) and tested in experimental baits (`PMID:41011754`). Mammals lack chitin biosynthesis.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax vs. Affinity
- **Physicochemical Liabilities:** `MW = 506.21 Da` (`C20H10Cl2F5N3O3`), `XLogP = 6.1` (`ALogP = 6.44`), `PSA = 80.32 Å²`, `HBD = 2`, `HBA = 4`, `4` rotatable bonds, **2 Lipinski Ro5 violations** (`MW > 500`, `LogP > 5`).
- **Human Oral `%F` & Unbound `Cmax`:** **Unknown / unestablished in humans** (no human PK trials exist).
- **Animal PK & Bioaccumulation Risk:** In veterinary cattle studies (EMA/CVMP & JECFA evaluations; `PMID:39260103`, `PMID:40543358`), Fluazuron is highly lipophilic, sequesters predominantly into **adipose tissue**, undergoes limited biotransformation (~1/3 to polar metabolites), shows negligible renal clearance (~1% over several weeks; primarily biliary/fecal excretion), and exhibits an extreme plasma terminal **half-life of ~78 days** in steers due to slow release from fat depots.
- **Exposure vs. Affinity Assessment:** Because no safe human therapeutic dose or unbound plasma `Cmax` exists—and systemic dosing would cause prolonged adipose bioaccumulation—a therapeutic `Cmax,u / Kd` margin cannot be established safely.

---

## 5. Clinical Safety, Toxicology & Non-Drug Status
- **Non-Drug / Pesticide Status:** Fluazuron is a **veterinary antiparasitic/pesticide**, prohibited in milk-producing animals (EMA) and regulated solely via dietary Maximum Residue Limits (MRLs: `7000 ug/kg` fat, `500 ug/kg` liver/kidney, `200 ug/kg` muscle).
- **Mammalian Chronic Toxicity:** In 2-year mouse feeding studies evaluated by JECFA (48th Meeting) and EMA/CVMP, the pivotal toxicological endpoint was **uterine pathology** (increased inflammatory polyps and luminal dilatation) with `NOEL = 4.3 mg/kg bw/day`. Applying a 100-fold safety factor yielded a human dietary **ADI of `0–0.04 mg/kg bw/day`** (JECFA; `~2.4 mg/day` max for a 60 kg adult) / **`0.043 mg/kg bw/day`** (EMA).
- **Genotoxicity, Carcinogenicity & Developmental Hazards:** Negative in standard genotoxicity/carcinogenicity bioassays, but benzoylurea pesticides—including Fluazuron—raise environmental/developmental concerns such as **zebrafish embryotoxicity** (`PMID:42626850`). Human hERG, DILI, and clinical cytotoxicity profiles remain untested.

---

## 6. CAS Verification & Commercial / OTC Availability
- **CAS Number:** Verified **`86811-58-7`** (`PubChem CID 65651`).
- **Commercial Availability:** Available commercially **only** as veterinary pour-on/ectoparasiticide formulations (e.g., Acatak for beef cattle) and analytical/chemical reference standards. **No human pharmaceutical, prescription, or OTC supplement formulation exists.**