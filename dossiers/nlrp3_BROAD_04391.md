# Tier 1 Primary Audit: Tiplaxtinin (`BROAD_04391`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** (conditional on experimental validation; **not** a `CHRONIC_DAILY_CANDIDATE` due to undisclosed human PK/safety data, high lipophilicity `XLogP = 5.8`, and mechanism-based profibrinolytic bleeding liability via PAI-1 inhibition at micromolar exposure).
- **Target Novelty:** High structural and literature novelty. Pre-fetched and live PubMed queries for `(tiplaxtinin OR PAI-039) AND (NLRP3 OR inflammasome)` returned **0 publications**, and `max_tanimoto = 0.1918` indicates low similarity to known NLRP3 ligands.

---

## 2. Compound Identity & Commercial Status
- **Name / Synonyms:** Tiplaxtinin, PAI-039, `TIPLASININ` (`CHEMBL325441`, PubChem CID `6450819`, BroadHub `BROAD_04391`)
- **CAS Number (Verified):** `393105-53-8`
- **Commercial / OTC Availability:** Available exclusively as a **preclinical research chemical** from laboratory vendors (e.g., Selleckchem, MedChemExpress, Cayman Chemical). It is **not** an FDA/EMA-approved drug and has **no OTC or dietary supplement status**. Clinical development (reported as `Phase 1` in queue / `max_phase = 2.0` in ChEMBL; originally advanced by Wyeth/Pfizer) was **discontinued**, with `0` registered trials on ClinicalTrials.gov.
- **Physicochemical Properties:** MW `439.39 g/mol` (`C24H16F3NO4`), `XLogP = 5.8` (`ALogP = 5.52`, 1 Lipinski Ro5 violation), `PSA = 68.53 Å²`, `HBA = 4`, `HBD = 1`, `RotatableBondCount = 6`, `QED = 0.3172`.

---

## 3. Computational Binding & MD Evidence (`NLRP3`, `CHEMBL1741208`)
- **Docking Consensus:** `-9.698 kcal/mol` (`conf1 = -9.938 kcal/mol`, `conf2 = -9.459 kcal/mol`).
- **Binding Pocket & Contacts:** `15` total contacts and `3` polar interactions engaging canonical NLRP3 NACHT pocket residues: `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, PHE410_A, PHE575_A`.
- **Molecular Dynamics:** `STABLE_BINDER` (`md_rmsd_mean_A = 0.865 Å`, `md_interaction_kcal = -29.48 kcal/mol`).

---

## 4. ChEMBL Pharmacology, PK & Unbound Cmax Assessment
- **Primary Known Target (PAI-1 / SERPINE1):**
  - Human PAI-1 (`CHEMBL3475`): `IC50 = 2,700 nM` (`2.7 uM`; `PMID:15214776`).
  - Rodent PAI-1 (`CHEMBL2155`): `Kd = 480 nM` and `5,000 nM`.
  - No direct NLRP3 (`CHEMBL1741208`), hERG, or CYP off-target bioactivities are cataloged in ChEMBL (`CHEMBL325441`).
- **Oral Bioavailability (%F) & Preclinical PK:**
  - Orally bioavailable in rat and canine thrombosis models (`1–30 mg/kg` PO; `PMID:15214776`, `PMID:15860572`, `PMID:18624980`) and tested in murine radiation-induced intestinal injury (`PMID:19480973`).
  - ChEMBL rat PK (`CHEMBL376`): `T1/2 = 2.95 hr`, `AUC = 2,450 ng·hr/mL`, total plasma `Cmax = 523.45 nM` to `11,265.62 nM` across oral dosing paradigms.
- **Human PK / Unbound Cmax Gap:**
  - **Missing Human Data:** Exact human oral `%F`, clinical dosing regimens, human plasma `Cmax`, and human plasma protein binding (`fu`) from Phase 1/2 evaluations were never publicly disclosed (`clinical_trials_count = 0`).
  - **Exposure vs. Affinity Risk:** Given the lipophilic indole-oxoacetic acid scaffold (`XLogP = 5.8`), high plasma protein binding is expected, which would substantially depress unbound plasma `Cmax` relative to total `Cmax` and limit free intracellular exposure needed to engage cytosolic NLRP3. Conversely, achieving micromolar free levels would engage PAI-1 (`IC50 = 2.7 uM`).

---

## 5. Safety & Toxicology Assessment
- **Preclinical Safety:** Early rodent/canine pharmacology (`PMID:15214776`, `PMID:18624980`, `PMID:15860572`) reported favorable acute tolerability and antithrombotic efficacy without prolonging baseline bleeding time in short-term models.
- **Translational Liabilities:**
  1. **Profibrinolytic / Bleeding Risk:** Chronic systemic PAI-1 blockade enhances tPA/uPA-driven fibrinolysis, creating a mechanism-based bleeding hazard incompatible with unmonitored chronic daily aging regimens (`CHRONIC_DAILY_CANDIDATE` excluded).
  2. **Unpublished Human Safety & High Lipophilicity:** Discontinued clinical development with absent public human Phase 1/2 safety data, combined with `XLogP = 5.8` (Ro5 violation) and unscreened hERG/DILI profiles, leaves chronic human tolerability unverified.

---

## 6. Recommended Next Steps
1. **Biochemical & Cellular Validation:** Measure direct NLRP3 ATPase/binding (`SPR`/`DSF`) and IL-1β inhibition in LPS+nigericin-stimulated human macrophages (confirming `IC50` independence from PAI-1 via `SERPINE1`-knockout or comparator controls).
2. **ADME/Safety Profiling:** Determine human `fu` (plasma protein binding), Caco-2 permeability, hERG `IC50`, and hepatocyte DILI flags before considering analog optimization to decouple NLRP3 affinity from PAI-1 (`IC50 = 2.7 uM`).