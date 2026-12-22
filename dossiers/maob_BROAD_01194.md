# Primary Audit: CM-4620 (`maob_BROAD_01194`) vs. Monoamine Oxidase B (`CHEMBL2039`)

## 1. Compound Identity & Commercial Availability
* **Name / Synonyms:** CM-4620, Zegocractin (INN), Auxora (IV lipid nanoemulsion), CM128.
* **Identifiers:** CAS **`1713240-67-5`** | PubChem CID **`122507647`** | ChEMBL **`CHEMBL4753998`**.
* **Physicochemical Profile:** MW `421.76 g/mol`, XLogP `4.3` (ChEMBL ALogP `4.82`), PSA `73.34 Å²`, HBD `1`, HBA `5`, Rotatable Bonds `3`, QED `0.66` (`0` Ro5 violations).
* **Commercial / OTC Status:** **Investigational Phase 2 drug (CalciMedica); not FDA-approved and not available OTC.** Available strictly as a laboratory research reagent (e.g., MedChemExpress, SelleckChem) or in hospital clinical trials as IV Auxora.

---

## 2. Target Novelty & Structural Rationale (MAO-B)
* **Target:** Human Monoamine oxidase B (MAO-B), ChEMBL **`CHEMBL2039`**, UniProt **`P27338`**.
* **In Silico Docking & MD:** Consensus docking **`-11.876 kcal/mol`** (`-11.89` / `-11.862 kcal/mol`), **`STABLE_BINDER`** (`md_rmsd_mean_A = 1.217 Å`, `md_interaction_kcal = -33.67 kcal/mol`), contacting **`FAD600_A`** and key active/entrance-cavity residues (`CYS172_A`, `GLN206_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE103_A`, `PHE168_A`, `PHE343_A`). `max_tanimoto = 0.2078` indicates a scaffold structurally distinct from known MAO-B inhibitors.
* **Literature & Assay Novelty:** **High novelty (unvalidated experimentally).** Searches of ChEMBL (`CHEMBL4753998`) and EuropePMC/PubMed show **zero experimental MAO-B biochemical assays (`IC50`/`Ki`)** and **no prior publications** linking CM-4620 to MAO-B (`P27338`), Parkinson's disease, or aging/geroprotection.

---

## 3. Known Pharmacology & Off-Target Profile
* **Primary Clinical Mechanism:** Selective **ORAI1 / STIM1** store-operated calcium entry (CRAC) channel inhibitor:
  * **ORAI1/STIM1 (`CHEMBL3832644`):** `IC50 = 119.0 nM` (`CHEMBL4831556`).
  * **ORAI2/STIM1 (`CHEMBL4888450`):** `IC50 = 895.0 nM` (~7.5-fold selectivity over ORAI2).
  * **Human T-cell Ca²⁺ influx (`CHEMBL612545`):** Inhibits CD4⁺/CD8⁺ T-cell Ca²⁺ influx at `1 µM` (`CHEMBL5316366`; `PMID: 41690207`).
* **Clinical Indications Tested:** Acute hyperinflammatory critical-care trials (Phase 1/2): acute pancreatitis with SIRS (`NCT03709342`, `NCT04681066`, `PMID: 33795633`, `PMID: 41938843`), asparaginase-induced pancreatitis (`NCT04195347`), severe COVID-19 pneumonia (`NCT04661540` terminated, `NCT05171920` withdrawn, `PMID: 32795330`, `PMID: 35395943`), and acute kidney injury (`PMID: 40489964`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability (%F) & Unbound Cmax
* **Formulation & Route Barrier:** Clinical Auxora is administered exclusively as an **intravenous (IV) lipid nanoemulsion** (`0.5`, `1.0`, or `2.0 mg/kg` infused over 4 h once daily for 3–5 days; `PMID: 41938843`, `PMID: 40489964`).
* **Oral %F & First-Pass Metabolism:** **No human oral bioavailability (`%F`) or oral PK data are published** for CM-4620. Its high lipophilicity (XLogP `4.3` / ALogP `4.82`) necessitated IV nanoemulsion delivery in acute care, while separate oral pipeline analogs were pursued for chronic inflammation.
* **Unbound Plasma/Brain Cmax vs. Affinity:** Human unbound plasma $C_{\max}$, plasma protein binding ($f_u$), and CNS/BBB penetration are **undisclosed/unverified** in public trials and open-access literature. Consequently, it cannot be confirmed that realistic non-IV dosing achieves unbound CNS concentrations sufficient to engage MAO-B, nor that any MAO-B engagement would avoid potent peripheral ORAI1 inhibition (`IC50 = 119 nM`).

---

## 5. Clinical Safety & Regimen Fit Assessment
* **Acute Clinical Safety:** Short-term (3–5 day) inpatient IV dosing (`0.5–2.0 mg/kg/day`) in Phase 2 randomized trials (`PMID: 33795633`, `PMID: 35395943`, `PMID: 41938843`) was generally well tolerated, with SAEs tracking underlying critical illness rather than overt acute DILI or cardiotoxicity. Developer regulatory disclosures report `<10%` hERG inhibition at `10 µM`.
* **In Vitro & Chronic Safety Liabilities:**
  * ChEMBL Incucyte viability screens (`CHEMBL5303304`) show negative growth rates at higher concentrations in HEK-293T, U2OS, and human fibroblasts, alongside `69.36%` pyknosed nuclei in one HEK-293T multiplex assay (`CHEMBL5724801`).
  * **On-Target Immunosuppression Risk:** Because CRAC/ORAI1 signaling is essential for adaptive immunity (`PMID: 42025270`, `PMID: 41690207`; human `ORAI1`/`STIM1` null mutations cause severe immunodeficiency), **chronic systemic exposure poses a substantive infection and immunosuppression hazard** that has never been evaluated in long-term human trials.
* **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (unsuitable as a `CHRONIC_DAILY_CANDIDATE` without an oral formulation, human `%F`/unbound $C_{\max}$ data, chronic toxicology, and separation of MAO-B vs. ORAI1 activity).

---

## 6. Audit Verdict & Required De-risking Experiments
* **Verdict:** **`UNCERTAIN_NEEDS_DATA`**
* **Key Gaps to Resolve:**
  1. Measure biochemical human MAO-B (`P27338`) and MAO-A `IC50`/`Ki` (validate `-11.876 kcal/mol` docking score and confirm selectivity over `ORAI1` `IC50 = 119 nM`).
  2. Determine oral bioavailability (`%F`), unbound plasma $C_{\max}$ ($f_u$), and brain-to-plasma ratio ($K_{p,uu}$).
  3. Assess chronic dosing safety margin given ORAI1-mediated T-cell suppression.