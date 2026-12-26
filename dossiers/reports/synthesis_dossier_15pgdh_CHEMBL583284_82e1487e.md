<!-- task_key=synthesis_dossier:15pgdh_CHEMBL583284 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab & Synthesis Dossier: `15pgdh_CHEMBL583284`

## 1. Candidate Identity & Critical Structural Verification
* **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
* **Candidate ID:** `CHEMBL583284` | **PubChem CID:** `24178187` | **BindingDB:** `BDBM50299543` | **MLSMR:** `MLS-0202011.0001`
* **IUPAC Name:** 5-fluoro-2-methoxy-*N*-quinolin-3-ylbenzenesulfonamide
* **Canonical SMILES:** `COc1ccc(F)cc1S(=O)(=O)Nc1cnc2ccccc2c1`
* **InChIKey:** `OTPRETHMSRRHTI-UHFFFAOYSA-N` | **Formula:** `C16H13FN2O3S` | **MW:** `332.36 g/mol`
* **Computational Prioritization:** Consensus docking `-9.776 kcal/mol`; MD verdict `STABLE_BINDER` (`RMSD mean = 1.072 Å`).

> [!WARNING]
> **PubChem Depositor Naming Trap:** PubChem `CID 24178187` displays the depositor record title/synonym *"5-Chloro-2-methoxy-N-(quinolin-3-yl)benzenesulfonamide"* (from `MLS-0202011.0001`), which conflicts with the actual chemical graph (`C16H13FN2O3S`, `5-fluoro-...`). When sourcing or registering lots, match strictly on **InChIKey `OTPRETHMSRRHTI-UHFFFAOYSA-N`** / SMILES and confirm `[M+H]+ = 333.07` (and `19F` NMR) by QC rather than ordering by the erroneous chloro-synonym.

---

## 2. CAS & Commercial Vendor Sourcing Assessment
* **CAS Registry Number:** **No verified CAS number** is listed in PubChem (`CID 24178187`) or ChEMBL (`CHEMBL583284`, `cross_references: []`).
* **Off-the-Shelf Vendor Status (<= 1 week delivery):** **Not confirmed as an off-the-shelf catalog SKU.** PubChem PUG-View returned no `Chemical Vendors` section (`HTTP 404`), and only 6 database/screening-library SIDs are registered (`SID 48410182` Burnham CCG `MLS-0202011.0001`, `SID 87225203` Thomson Pharma `03120999`, `SID 96159678` DiscoveryGate `24178187`, `SID 103700712` ChEMBL `CHEMBL583284`, `SID 104141072` BindingDB `50299543`, `SID 502340110`).
* **Recommended Acquisition Path:**
  1. **Screening-library cherry-pick (fastest, 3–7 days if stocked):** Query Enamine REAL/Store, ChemBridge, Vitas-M, or NIH/Burnham MLSMR (`MLS-0202011.0001`) by exact InChIKey `OTPRETHMSRRHTI-UHFFFAOYSA-N`.
  2. **1-Step Custom Synthesis (1–2 weeks):** If no pre-plated vial is stocked, prepare via standard sulfonamide coupling of **5-fluoro-2-methoxybenzenesulfonyl chloride** + **3-aminoquinoline** (pyridine/DCM or DIPEA/THF, RT, followed by reverse-phase HPLC purification to >= 95% purity).
* **Reference Inhibitor Sourcing (<= 1 week delivery):** **SW033291** (`CID 3337839`, **CAS `459147-39-8`**, `CHEMBL4061483`) is commercially in stock for immediate delivery from MedChemExpress (`HY-16968`), Selleckchem (`S7900`), Cayman Chemical, and Sigma-Aldrich.

---

## 3. Clinical PK/Dose & Unbound `Cmax` vs `IC50` Feasibility
* **Clinical & Literature Precedent:** `0` registered clinical trials (`clinical_trials_count = 0`); `0` PubMed novelty or PK/safety records (`pubmed_novelty = []`, `pubmed_pk_safety = []`). No prior 15-PGDH activity is reported in ChEMBL.
* **Existing ChEMBL Bioactivity:** Only `3` historical MLSMR confirmatory records exist, all inactive (`IC50 > 10,000 nM`) against `TNAP` (`CHEMBL5979`, assays `CHEMBL1054557` / `CHEMBL1738510`) and `GAPDH` (`CHEMBL2284`, assay `CHEMBL1614063`), indicating no non-specific inhibition of these abundant enzymes up to `10 µM`.
* **Physicochemical & ADME Profile (ChEMBL / PubChem):**
  * `MW = 332.36`, `XLogP = 2.8` (`ALogP = 3.18`), `TPSA = 76.7 Å²` (`PSA = 68.29 Å²`), `HBD = 1`, `HBA = 4` (ChEMBL) / `6` (PubChem), `Rotatable Bonds = 4`, `0` Lipinski violations, `QED = 0.80`.
  * **Key PK Liabilities to Flag:** Arylsulfonamides (`pKa` ~7–8.5 on the sulfonamide NH) and moderate lipophilicity (`LogP ~2.8–3.2`) frequently exhibit high plasma protein binding (`fu,p ~ 0.01–0.05`), CYP-mediated *O*-demethylation of the `2-methoxy` substituent, and quinoline N-oxidation/aldehyde oxidase susceptibility.
* **Feasibility Thresholds (`Cmax,u` vs Target `IC50`, Pulse vs Chronic):**
  * Without experimental `IC50` or PK, feasibility must be gated against benchmark 15-PGDH pharmacology (`SW033291`: `Ki ~ 0.1 nM`, biochemical `IC50 ~ 0.7–1.6 nM`).
  * Assuming a realistic oral exposure (`Cmax,total ~ 1–5 µM` at `10–30 mg/kg` in mouse) and conservative `fu,p = 0.02`, predicted unbound `Cmax,u` would be `20–100 nM`. To achieve `>= 3x IC50` (`IC90` target coverage) in vivo, `CHEMBL583284` must achieve **biochemical `IC50 <= 30 nM`** (ideal `< 10 nM`). If `IC50` exceeds `200 nM`, systemic unbound coverage would require untenable dosing unless `fu,p > 0.10`.
  * **Regimen Strategy (Pulse > Chronic):** Because 15-PGDH blockade elevates tissue `PGE2`—promoting stem-cell/tissue regeneration acutely but risking chronic inflammatory hyperalgesia or GI polyp/tumor promotion if sustained indefinitely—**intermittent/pulse dosing** (transient `Cmax,u > 3x IC50` for 4–8 h, e.g., QD/QOD short cycles) is strongly preferred over continuous 24/7 trough coverage (`Cmin,u > IC50`).

---

## 4. Biochemical `IC50` / `Ki` Assay Protocol & Wet-Lab Pitch
### 4.1 Primary Kinetic Fluorescence Assay (384-Well HTS/DRC Format)
* **Principle:** Direct kinetic measurement of `NADH` generated during 15-PGDH-catalyzed oxidation of `PGE2` to `15-keto-PGE2`.
* **Reagents & Buffer:**
  * **Buffer:** `50 mM Tris-HCl` (pH 7.5), `0.01% Tween-20` (detergent to suppress compound aggregation), `1 mM DTT` (or `0.5 mM TCEP`), `<= 1% final DMSO`.
  * **Enzyme:** Recombinant human `15-PGDH` (`5–10 nM` final, titrated to maintain linear initial velocity over 3–5 min).
  * **Cofactor & Substrate:** `NAD+` (`0.5–1.0 mM`, saturating) and `PGE2` (`10–20 µM`, near `Km` for competitive/mixed `Ki` sensitivity).
* **Assay Procedure:**
  1. Dispense `CHEMBL583284` and positive control **SW033291** (`CAS 459147-39-8`) in 10-point, 3-fold serial dilutions (e.g., `10 µM` top for `CHEMBL583284`; `100 nM` top for `SW033291`).
  2. Pre-incubate enzyme + compound + `NAD+` for `15 min` at room temperature (`25 °C`) to detect time-dependent/slow-off binding.
  3. Initiate reaction by adding `PGE2` and immediately read `NADH` fluorescence kinetically every `30 s` for `3–5 min` at **`Ex 340 nm / Em 485 nm`** (or `445–485 nm`).
* **Plate QC & Fitting:**
  * High control = DMSO + enzyme + `NAD+` + `PGE2`; Low control = `100 nM SW033291` (or no-enzyme blank).
  * **Acceptance Criterion:** **`Z'-factor >= 0.5`** (target `0.65–0.85`) and `SW033291` **`IC50 = 0.7–1.6 nM`** (`Ki ~ 0.1 nM` via Morrison/Cheng-Prusoff fit across `3` `[PGE2]` levels if `IC50 < 100 nM`).

### 4.2 Counter-Screens & Orthogonal Confirmation (Go/No-Go Gating)
1. **Optical/Fluorescence Interference Counter-Screen:** Spike `CHEMBL583284` (`0.1–10 µM`) into pre-formed `NADH` (`10 µM`) in buffer without enzyme to rule out inner-filter quenching or quinoline autofluorescence at `340/485 nm`.
2. **Orthogonal LC-MS/MS Assay:** Confirm top hits (`IC50 <= 100 nM`) by quantifying `15-keto-PGE2` formation directly via LC-MS/MS (eliminating optical artifacts).
3. **Selectivity & Early ADME Gate:** Verify `> 100x` selectivity over `COX-1`/`COX-2` and related short-chain dehydrogenases (`11beta-HSD1`), plus `pH 7.4` kinetic solubility, mouse/human liver microsome `t1/2`, and plasma protein binding (`fu,p`) prior to in vivo PK.

### 4.3 Wet-Lab Pitch
`CHEMBL583284` is a clean, low-MW (`332.4`), Ro5-compliant (`QED 0.80`) quinoline-3-sulfonamide scaffold with strong consensus docking (`-9.776 kcal/mol`), tight MD stability (`1.072 Å`), and zero prior 15-PGDH annotation—making it an attractive novel chemotype. Because it lacks an off-the-shelf CAS/vendor catalog entry (and carries a misleading PubChem *chloro* synonym), the lowest-cost validation sprint is a **1-step sulfonamide synthesis (~1–2 weeks)** followed immediately by a **384-well NADH fluorescence DRC against SW033291 (`CAS 459147-39-8`)** with an `LC-MS/MS` orthogonal check, advancing to microsome/`fu,p` profiling only if `IC50 <= 50 nM`.