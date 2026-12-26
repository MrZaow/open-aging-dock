<!-- task_key=deep_red_team:cd38_BROAD_04290:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Review: Tecovirimat (`BROAD_04290`) on CD38 (`CHEMBL4660`)

**Verdict:** `PATENT_BLOCK`  
**Regimen & Safety Classification:** `INTERMITTENT_PULSE_ONLY`  
**Candidate:** Tecovirimat (TPOXX / ST-246; PubChem CID `16124688`; ChEMBL `CHEMBL1257073` / `CHEMBL5315121` monohydrate; CAS `869572-92-9`, `816458-31-8`)  
**In Silico Profile:** Consensus docking `-10.576 kcal/mol`; MD verdict `STABLE_BINDER`

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior Art
- **Active Orange Book Patents (SIGA Technologies Inc.):** Commercial FTO is blocked across the drug substance, solubilized formulations, and polymorphic forms until **2031–2032**:
  - **U.S. Patent No. `7,737,168`** (drug substance / composition of matter): expires **March 23, 2031** (subject to PTE considerations).
  - **U.S. Patent Nos. `9,233,097`, `9,907,859`, `10,576,165`** (liquid / cyclodextrin formulations): expire **August 2, 2031**.
  - **U.S. Patent No. `11,890,270`** (polymorphic forms and methods): expires **August 8, 2032**.
- **Regulatory Exclusivities:** NCE exclusivity for oral capsules (`NDA 208627`, approved July 13, 2018) expired **July 13, 2023**, and Orphan Drug Exclusivity (ODE for smallpox) ran through **July 13, 2025**. However, expiration of FDA exclusivities does not clear active composition-of-matter (`US 7,737,168`) or polymorph (`US 11,890,270`) barriers.
- **PubMed Novelty:** `pubmed_novelty` returned `[]`, and literature search confirms **no published evidence** of tecovirimat inhibiting or modulating CD38 (`CHEMBL4660`), ADP-ribosyl cyclase, NAD+ metabolism, or cellular senescence. Its established target is exclusively the orthopoxvirus envelope protein VP37 (`F13L` gene product). (References to CD38 in mpox papers reflect T-cell activation phenotyping, not direct drug binding.)

---

## 2. ChEMBL Bioactivity & Close-Analog Selectivity (>= 0.70 Tanimoto)
- **Zero Target Precedent:** Across **535** ChEMBL bioactivities for `CHEMBL1257073` (plus `CHEMBL485653` and `CHEMBL221054`), there are **zero recorded assays against human CD38 (`CHEMBL4660`)**. Known activity is tightly concentrated on orthopoxviruses (Vaccinia `CHEMBL613493` IC50 `10 nM`, EC50 `50–100 nM`; Monkeypox `CHEMBL613120` EC50 `23–70 nM`; Ectromelia Moscow `CHEMBL612728` EC50 `70 nM`; Camelpox `CHEMBL613332` EC50 `70 nM`; Cowpox `CHEMBL612672` EC50 `480 nM`) with minimal mammalian cytotoxicity (HFF `CHEMBL614071` CC50 `100,000 nM`; Vero `CHEMBL391` CC50 `1,276,000 nM`).
- **Close-Analog Off-Target Liabilities (`>= 0.70` Tanimoto):**
  - **Orthopoxvirus scaffold analogs** (`CHEMBL375768` [75%], `CHEMBL376645` [74.4%], `CHEMBL220610` [74.4%], `CHEMBL220150` [72.7%], `CHEMBL219690` [72.7%]): selective antiviral activity (`EC50 10–7,700 nM`, ADMET `CC50 92,000–100,000 nM`), no human enzyme profiling.
  - **HTS tricyclic imide/hydrazide analogs** (`71.1–74.4%` Tanimoto): `CHEMBL1707970` exhibits potent **`5.6 nM` activity on DNA repair nuclease/redox regulator APEX1 (`CHEMBL5619`)**, alongside weak micromolar hits on GLP1R (`15.8 uM`), Nrf2 (`20.6 uM`), PTH1R (`22.4 uM`), ATAD5 (`29.1 uM`), and POLI (`89.1 uM`). `CHEMBL1716233` hits ATAD5 (`4.1 uM`) and PTH1R (`35.5 uM`); `CHEMBL1543236` hits HepG2 (`4.5 uM`), SMAD3 (`5.6 uM`), GNAS (`7.1 uM`), ATXN2 (`11.2 uM`), TDP1 (`25.9 uM`), SMN1 (`31.6 uM`), and ALDH1A1 (`39.8 uM`).
- **Required Counter-Screens:** Before any hit-to-lead progression, biochemical **CD38 NADase / ADP-ribosyl cyclase IC50** validation and an **APEX1 (`CHEMBL5619`) + DNA-repair off-target panel** are mandatory.

---

## 3. Oral Bioavailability, Clinical PK & Dose Realism
- **Absorption & Food Dependency:** Tecovirimat (MW `376.3`, XLogP `2.6`, 1 rotatable bond) has low aqueous solubility. Per the FDA label (`NDA 208627`), taking oral capsules within 30 minutes of a moderate-to-high fat meal (~600 kcal, 25 g fat) increases `AUC0-24hr` by **~39%** versus fasting. Standard oral delivery works *only* with food; specialized phytosome/liposomal delivery is not required for fed dosing, while IV `NDA 214518` uses hydroxypropyl-beta-cyclodextrin solubilization.
- **Human Clinical PK (600 mg BID, fed steady-state):**
  - **Mean total Cmax:** **~2,159 ng/mL** (`~5.74 uM`; CV ~32–34%), `Tmax` `4–6 h`, `t1/2` `~20 h` (`19–21 h`), `Vz/F` `~1,030 L`, `CL/F` `~31 L/h`.
  - **Plasma Protein Binding:** **77%–82%** ($f_u \approx 0.18\text{–}0.23$).
  - **Estimated Unbound Cmax:** **~1.03–1.32 uM** (`~388–497 ng/mL`).
  - **Metabolism & Excretion:** Amide bond hydrolysis and **UGT1A1 / UGT1A4** glucuronidation; ~73% urinary (mostly metabolites), ~23% fecal (mostly unchanged).
- **PK vs. Predicted Affinity:** An unbound Cmax of `~1.0–1.3 uM` would cover the theoretical sub-nanomolar/nanomolar affinity implied by `-10.576 kcal/mol` *if* biochemical CD38 binding holds—but zero empirical CD38 potency exists, and 600 mg BID with fatty meals is a heavy regimen for an unproven off-target mechanism.

---

## 4. Safety, AMES / hERG / DILI & Regimen Fit
- **Genotoxicity (AMES):** **Negative.** Non-genotoxic in bacterial reverse mutation (Ames), mouse lymphoma `L5178Y/TK+/-`, and in vivo mouse micronucleus assays.
- **Carcinogenicity:** **Not conducted** (significant barrier for chronic geroscience administration).
- **hERG / QT:** **Clean.** Thorough QT studies in the FDA label confirm no clinically relevant QT prolongation at therapeutic exposures.
- **DILI:** **Low risk.** No prominent hepatotoxicity or DILI warning on the FDA label.
- **Drug-Drug Interactions & Duration Limits:** Weak inhibitor of **CYP2C8** and **CYP2C19** and weak inducer of **CYP3A4**; co-administration with **repaglinide** caused mild-to-moderate hypoglycemia in **10/30** healthy subjects. Clinical dosing is authorized for **14 days** (with 28-day Phase 3 PK/safety in `NCT04971109`; `NCT02474589` and `NCT04392739` also completed). Preclinical animal studies noted CNS toxicity (seizures) only at supratherapeutic exposures far above 600 mg BID.
- **Regimen Fit (`INTERMITTENT_PULSE_ONLY`):** Clean short-term human safety supports at most intermittent/pulse testing (`14–28 days`), **not** `CHRONIC_DAILY_CANDIDATE`, due to missing carcinogenicity data, absence of chronic >28-day human safety, meal-fat dependency, and CYP2C8/2C19/3A4 DDI risks in older adults.

---

## 5. Lab & Commercial / OTC Access
- **CAS:** `869572-92-9` (anhydrous), `816458-31-8` (monohydrate).
- **Research Vendors:** Commercially available for in vitro/biochemical validation only (e.g., Sigma-Aldrich `SML3863`, MedChemExpress `HY-14805`, Cayman Chemical).
- **Clinical / OTC Status:** **Rx-only**, restricted largely to specialized clinical/public-health stockpile channels (SIGA TPOXX). **Not OTC and no low-cost generic** is available prior to 2031–2032 patent expiry.