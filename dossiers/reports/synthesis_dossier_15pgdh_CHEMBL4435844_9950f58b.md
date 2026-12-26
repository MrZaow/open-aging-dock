<!-- task_key=synthesis_dossier:15pgdh_CHEMBL4435844 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Translational Synthesis Dossier: `15pgdh_CHEMBL4435844`

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)  
**Candidate:** `CHEMBL4435844` (`PubChem CID: 155511477` | `BindingDB: BDBM50506881`)  
**InChIKey:** `HQTNGNNCVJXQRC-UHFFFAOYSA-N`  
**IUPAC:** `7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-3,4-dimethylchromen-2-one`  
**Canonical SMILES:** `Cc1c(C)c2ccc(OCCN3CCc4ccccc4C3)cc2oc1=O`  
**In Silico Profile:** Consensus Docking = `-10.518 kcal/mol` | MD Verdict = `STABLE_BINDER` | Mean MD RMSD = `1.692 Å`

---

## 1. Sourcing, CAS Verification & Catalog Reality Check

### Physicochemical & Identifier Summary
| Property | Verified Value (ChEMBL / PubChem) |
| :--- | :--- |
| **Molecular Formula / MW** | `C22H23NO3` / `349.43 Da` (`349.4`) |
| **Lipophilicity** | `XLogP = 3.7` (ChEMBL `ALogP = 3.85`) |
| **HBD / HBA / Rotatable Bonds** | `0` / `4` / `4` |
| **TPSA** | `38.8 Å²` (PubChem) / `42.68 Å²` (ChEMBL) |
| **Drug-likeness** | `0` Lipinski Ro5 violations, `QED = 0.67`, `26` heavy atoms |

### CAS & ≤1-Week Catalog Sourcing Assessment
- **CAS Status:** **No CAS Registry Number assigned** (`pubchem_cas: []`; no CAS cross-references in ChEMBL).
- **Commercial Catalog Status:** Despite the queue label `phase: "Catalog"`, PubChem PUG-View `Chemical Vendors` returned **Not Found (`404`)**, UniChem returned **Not Found (`404`)**, and no off-the-shelf listings exist at MedChemExpress, Selleckchem, Cayman Chemical, or Sigma-Aldrich for `CHEMBL4435844` / `HQTNGNNCVJXQRC-UHFFFAOYSA-N`.
- **Conclusion:** **≤1-week off-the-shelf catalog delivery is NOT feasible** for the exact target molecule.
- **Recommended Acquisition Path (2-Step Custom Synthesis, ~2–4 weeks):**
  - Literature origin: `PMID: 30384046` (`CHEMBL4325869`, Rullo et al., *Eur. J. Med. Chem.* 2019, 161:433–444, DOI: `10.1016/j.ejmech.2018.10.043`).
  - **Synthesis Route:**
    1. *O*-Alkylation of commercially available **7-hydroxy-3,4-dimethylcoumarin** with **1,2-dibromoethane** (or 1-bromo-2-chloroethane) using `K2CO3` in acetone/MeCN/DMF to yield the 7-(2-bromoethoxy)-3,4-dimethylchromen-2-one intermediate.
    2. *N*-Alkylation with commercially available **1,2,3,4-tetrahydroisoquinoline** (`K2CO3`/`KI`, MeCN or DMF) to afford `CHEMBL4435844`.
  - **Action Item:** Request a 10–20 mg custom synthesis quote (≥95% HPLC/LC-MS and 1H-NMR purity) from a building-block CRO (e.g., Enamine, WuXi AppTec, ChemBridge) using `HQTNGNNCVJXQRC-UHFFFAOYSA-N`. Simultaneously order the benchmark positive control **`SW033291` (`CHEMBL4061483`)**, which is available off-the-shelf (≤1 week) from Cayman/MCE/Selleckchem.

---

## 2. Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

### Preclinical & Clinical Data Audit
- **Clinical Trials & Human PK:** `0` registered clinical trials (`clinical_trials_count: 0`, `max_phase: null`, `first_approval: null`, `pubmed_pk_safety: []`). Zero human or animal PK data exist in public databases.
- **Verified Off-Target Bioactivity (`PMID: 30384046` / ChEMBL):**
  - **ABCB1 / P-gp (`CHEMBL4302`):** `IC50 = 15,000 nM` (`15 µM`, `pChEMBL = 4.82`, MDCK-MDR1 calcein-AM efflux).
  - **MRP1 (`CHEMBL3004`):** `IC50 > 100,000 nM` (`>100 µM`); P-gp/MRP1 selectivity ratio `> 7.0` (`CHEMBL612545`).

### Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility & Regimen Strategy
1. **Required Potency Window:** With `MW 349.4`, `XLogP 3.7`, `TPSA 38.8 Å²`, and a basic tertiary amine (`1,2,3,4-tetrahydroisoquinoline`) paired with a coumarin lactone, `CHEMBL4435844` is predicted to exhibit good passive permeability alongside moderate-to-high plasma protein binding (typical unbound fraction $f_u \approx 0.02\text{–}0.10$). Assuming oral mouse dosing (`10–30 mg/kg`) achieves total $C_{\max} \sim 1\text{–}5\ \mu\text{M}$ ($C_{\max,u} \sim 50\text{–}250\text{ nM}$ at $f_u = 0.05$), **biochemical 15-PGDH $\text{IC}_{50}$ must be $\le 100\text{–}300\text{ nM}$** to achieve meaningful unbound target engagement ($C_{\max,u} / \text{IC}_{50} \ge 1$).
2. **ABCB1 Selectivity Gate:** Because `CHEMBL4435844` inhibits ABCB1 at `15 µM`, biochemical 15-PGDH potency `< 1 µM` provides a `>15×` selectivity margin; any 15-PGDH $\text{IC}_{50} > 3\ \mu\text{M}$ would create an unacceptable DDI/transporter-inhibition overlap.
3. **Chronic vs. Pulse Regimen:** 15-PGDH inhibition drives tissue repair and regeneration across musculoskeletal aging, ischemic optic neuropathy, and neuroprotection (`PMID: 43176735`, `42748895`, `42398271`) via transient $\text{PGE}_2$ elevation. A **pulse / intermittent regimen** (transient $C_{\max,u} > \text{IC}_{50}$ for ~4–8 h/day, QD or intermittent dosing) is favored over continuous chronic trough suppression to minimize systemic $\text{PGE}_2$-driven inflammation/hyperalgesia risks and accommodates a shorter half-life ($t_{1/2} \sim 1\text{–}4\text{ h}$).
4. **Tier-1 ADME/Safety Gates (Post-$\text{IC}_{50}$):** Mouse/human liver microsome $CL_{\text{int}}$ (coumarin lactone & aliphatic linker oxidation/esterase liabilities), equilibrium dialysis $f_u$, kinetic solubility (pH 7.4), and **hERG patch-clamp** (mandatory flag due to tertiary amine + `XLogP 3.7` + low `TPSA 38.8 Å²`).

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Test Pitch

### Primary Biochemical Assay (NADH Kinetic Fluorescence)
- **Enzyme:** Recombinant human 15-PGDH (`1–5 nM` final, titrated for linear velocity over 15–30 min).
- **Substrate & Cofactor:** `20 µM` $\text{PGE}_2$ + saturating `0.5–1.0 mM` $\text{NAD}^+$ (vary $\text{PGE}_2$ `1–50 µM` for $K_i$ and mode-of-inhibition follow-up).
- **Buffer:** `50 mM Tris-HCl` (pH 7.5–8.0), `1–2 mM DTT`, `0.01% Tween-20` (anti-aggregation), `≤1% DMSO` final.
- **Format & Readout:** 384-well black low-binding plates; pre-incubate enzyme + compound (10-point, 3-fold serial dilution from `100 µM` down to `5 nM`, `n = 2–3`) for `10 min` at 25–37 °C; initiate with $\text{NAD}^+$ + $\text{PGE}_2$. Monitor NADH formation kinetically at **$\text{Ex} = 340\text{ nm} / \text{Em} = 445\text{ nm}$** over 10–30 min; calculate linear slope ($\Delta\text{RFU}/\text{min}$).
- **Controls & QC:**
  - **Reference Inhibitor:** **`SW033291`** (`CHEMBL4061483`; benchmark fluorescence $\text{IC}_{50} \approx 1.6\text{ nM}$, radiometric $\approx 0.7\text{ nM}$), 10-point curve from `1 µM`.
  - **Vehicle / Blank:** `1% DMSO` (0% inhibition) and no-enzyme / no-$\text{PGE}_2$ wells (100% inhibition).
  - **Pass Criteria:** $Z' \ge 0.6$ (target $\ge 0.7$), $\text{S/B} \ge 3$, Hill slope `0.8–1.5`.

### Critical Scaffold-Specific Counter-Screens (Coumarin Optical Warning)
1. **Coumarin Autofluorescence & Inner-Filter Control (Mandatory):** The **7-alkoxy-3,4-dimethylcoumarin** core absorbs at `320–350 nm` and emits near `390–450 nm`, overlapping directly with NADH ($\text{Ex } 340/\text{Em } 445\text{ nm}$). Run parallel compound + buffer + $\text{NAD}^+$ wells *without enzyme* to quantify static background saturation or inner-filter quenching.
2. **Orthogonal Non-UV Confirmation (Mandatory for Hits):** Re-test active compounds via **LC-MS/MS quantification of 15-keto-$\text{PGE}_2$** (or a red-shifted diaphorase/resazurin-coupled readout at $\text{Ex } 540/\text{Em } 590\text{ nm}$) to eliminate coumarin optical artifacts.
3. **Detergent / Aggregation Sensitivity:** Compare $\text{IC}_{50}$ in `0.001%` vs. `0.05%` Tween-20 / Triton X-100 to exclude colloidal aggregators.
4. **Cellular & Off-Target Follow-Up:** Cellular $\text{PGE}_2$ accumulation ELISA (e.g., A549 cells) + hERG + ABCB1 (`15 µM` re-confirmation) for compounds meeting the biochemical gate.

### Wet-Lab Test Pitch
`CHEMBL4435844` combines strong in silico target stability (`-10.518 kcal/mol`, MD RMSD `1.692 Å`) with clean Ro5 drug-likeness (`MW 349.4`, `QED 0.67`), making its novel tetrahydroisoquinoline–coumarin chemotype worth validating once custom-synthesized (2-step route, 10–20 mg). Running a focused 10-point biochemical titration against `SW033291` with **mandatory coumarin fluorescence blanks and LC-MS/red-shifted orthogonal confirmation** cleanly resolves whether potency reaches the **$\text{IC}_{50} \le 300\text{ nM}$** translational gate needed for pulse-dosed PK and Tier-8 ADME progression.