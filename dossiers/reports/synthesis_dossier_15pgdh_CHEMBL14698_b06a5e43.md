<!-- task_key=synthesis_dossier:15pgdh_CHEMBL14698 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Translational Wet-Lab & Synthesis Dossier: `15pgdh_CHEMBL14698`

## 1. Executive Summary & Go/No-Go Positioning
- **Candidate:** `CHEMBL14698` (`3-(benzylsulfanyl)-4-hydroxy-6-(2-methylphenyl)-2H-pyran-2-one`; PubChem `CID 54681279`; InChIKey `VENKRQMGDZPEIV-UHFFFAOYSA-N`)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / HPGD; `PDB: 2GDZ`)
- **In Silico Support:** Consensus docking score `-10.171 kcal/mol`, MD verdict `STABLE_BINDER`, mean MD RMSD `1.27 Å`.
- **Known Bioactivity / Clinical Status:** `0` clinical trials; `0` PubMed PK/safety records; `1` ChEMBL record — weak off-target inhibition of HIV-1 protease (`CHEMBL243`, `IC50 = 14,160.0 nM`, `pChEMBL = 4.85`, assay `CHEMBL763239`, document `CHEMBL1149949`, `DOI: 10.1016/0960-894X(96)00185-0`).
- **Translational Readiness:** Computationally attractive (`MW 324.40`, `QED 0.71`, `0` Lipinski Ro5 violations), but **sourcing and PK are unverified**. Although flagged `Catalog` in the queue, no CAS number or verified <= 1-week Tier-1 stock was confirmed; wet-lab entry requires an InChIKey aggregator check (or custom synthesis) followed by biochemical IC50/Ki validation against `SW033291` (`CHEMBL4061483`).

---

## 2. Deliverable 1 — CAS Verification & Commercial Sourcing (`<= 1 Week` Check)

### Verified Chemical Identifiers & Physicochemical Profile (ChEMBL / PubChem)
- **ChEMBL ID:** `CHEMBL14698`
- **PubChem CID:** `54681279` (UniChem cross-references: `src_id 15` = `6958994`, `src_id 31` = `50287042`)
- **Canonical SMILES:** `Cc1ccccc1-c1cc(O)c(SCc2ccccc2)c(=O)o1`
- **InChIKey:** `VENKRQMGDZPEIV-UHFFFAOYSA-N`
- **Formula / MW:** `C19H16O3S` / `324.40 g/mol`
- **Calculated Properties (ChEMBL):** `ALogP = 4.61`, `TPSA = 50.44 Å²`, `HBD = 1`, `HBA = 4`, `Rotatable bonds = 4`, `Aromatic rings = 3`, `QED = 0.71`, `Ro5 violations = 0`.

### CAS & Vendor Availability Assessment
- **CAS Registry Number:** **Not assigned / not publicly disclosed** in ChEMBL or open chemical registries for this exact *o*-tolyl derivative (note: PubChem PUG API returned `HTTP 429` during lookup; ChEMBL lists zero synonyms/CAS cross-references).
- **Tier-1 `<= 1 Week` Stock (MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich):** **No verified off-the-shelf catalog listing found** for `CHEMBL14698` / `CID 54681279`.
- **Actionable Procurement Plan:**
  1. **Immediate (Day 1):** Query compound aggregators (**MolPort**, **eMolecules**, **Enamine**, **ChemBridge**) directly by InChIKey `VENKRQMGDZPEIV-UHFFFAOYSA-N` and SMILES `Cc1ccccc1-c1cc(O)c(SCc2ccccc2)c(=O)o1` for screening-library cherry-picking (5–10 mg, typically 3–7 business days if in stock).
  2. **Fallback (Custom Synthesis, 2–4 weeks):** If no stock is available, commission 10–25 mg (`>= 95%` purity by LC-MS/1H-NMR) via standard 3-benzylsulfanyl-4-hydroxy-6-aryl-2H-pyran-2-one chemistry (see `DOI: 10.1016/0960-894X(96)00185-0`).

---

## 3. Deliverable 2 — Clinical PK/Dose & Unbound `Cmax` vs Target `IC50` Feasibility

- **Human PK & Clinical Data Gap:** `clinical_trials_count = 0`, `max_phase = null`, `pubmed_pk_safety = []`. Neither human `Cmax`, plasma protein binding (`fu`), half-life (`t1/2`), nor preclinical ADME/PK data exist for `CHEMBL14698`.
- **Developability & Lipophilicity Risks:**
  - `ALogP = 4.61` with `3` aromatic rings and `TPSA = 50.44 Å²` indicates moderate-to-high lipophilicity, predicting **low-to-moderate aqueous solubility** (`< 10–20 µM` risk in assay buffer without co-solvent) and **high plasma protein binding (`fu` likely `< 0.05`)**.
  - The 4-hydroxy-2H-pyran-2-one enol (`pKa` ~4–5) and 3-benzylsulfanyl linker present potential metabolic soft spots (S-oxidation to sulfoxide/sulfone, glucuronidation of the 4-OH, and benzylic/tolyl hydroxylation).
- **Target `IC50` Feasibility Envelope (Chronic vs. Pulse Regimen):**
  - Because `15-PGDH` inhibition elevates tissue `PGE2` to promote regeneration (`PMID: 26068857`), **pulse dosing** (intermittent exposure to achieve transient >80% target engagement without sustained systemic prostaglandin elevation) is strongly preferred over chronic continuous dosing for safety and PK feasibility.
  - **Go/No-Go Potency Threshold:** Assuming a realistic preclinical/translational unbound plasma fraction `fu ~ 0.01–0.05` and achievable total oral `Cmax ~ 1–5 µM` (unbound `Cmax,u ~ 10–250 nM`), `CHEMBL14698` must achieve a biochemical **`15-PGDH IC50 <= 100–300 nM`** (ideally `< 50 nM` to compete with benchmark `SW033291`) to justify progressing to mouse microsomal stability (`CLint`), kinetic solubility, and mouse PK.

---

## 4. Deliverable 3 — Biochemical `IC50` / `Ki` Wet-Lab Validation Protocol & Pitch

### Assay Principle
`15-PGDH` catalyzes the `NAD+`-dependent oxidation of prostaglandin E2 (`PGE2`) to 15-keto-`PGE2`, generating fluorescent `NADH` from non-fluorescent `NAD+`. Continuous kinetic fluorescence monitoring allows rapid `IC50` determination, mechanism-of-inhibition (`Ki`) profiling, and artifact filtering.

### Standardized 384-Well (or 96-Well) Assay Protocol
1. **Enzyme & Reagents:**
   - **Enzyme:** Recombinant human `15-PGDH` (e.g., GST-tagged or His-tagged human HPGD, validated against `PDB: 2GDZ` fold).
   - **Cofactor & Substrate:** `NAD+` (e.g., `1 mM` saturating or near-`Km`) and `PGE2` (`20 µM` for primary `IC50` screen; titrated across `2–50 µM` for `Ki` / competition mode).
   - **Assay Buffer:** `50 mM` Tris-HCl (pH `7.5`–`8.0`) + `1 mM` DTT + `0.01%` Tween-20 (detergent included to suppress colloidal aggregation given `ALogP = 4.61`).
   - **Reference Inhibitor:** **`SW033291` (`CHEMBL4061483`)** — commercially stocked at MedChemExpress/Cayman (`<= 1 week`), benchmark `IC50 ~ 1.6 nM` (fluorescence) / `~0.7 nM` (tritium-release), `Ki ~ 0.1 nM`, non-competitive vs. `PGE2` (`PMID: 26068857`, `PMC4481126`).
2. **Compound Preparation & Pre-Incubation:**
   - Prepare 10-point 3-fold serial dilutions of `CHEMBL14698` (`100 µM` top concentration down to `~5 nM`; final DMSO `<= 1.0%` v/v) and `SW033291` (`1 µM` down to `~0.05 nM`).
   - Pre-incubate `15-PGDH` + test compound in buffer for **10–15 min at room temperature** prior to reaction initiation (also test 0 min vs. 30 min pre-incubation to flag slow-binding or covalent behavior).
3. **Reaction & Readout:**
   - Initiate with `NAD+` + `PGE2` substrate mix.
   - Monitor `NADH` generation kinetically for 10–20 min on a plate reader: **`λex = 340 nm`**, **`λem = 445 nm`**.
   - Use initial linear reaction velocities (`RFU/min`) to compute `% inhibition` normalized to vehicle (`1%` DMSO, 0% inhibition) and no-enzyme blank (100% inhibition).
4. **Quality Control & `Ki` Determination:**
   - **Plate QC:** Require **`Z'-factor >= 0.5`** and signal-to-background `>= 3-fold`; verify `SW033291` `IC50` falls within `0.5–5 nM`.
   - **Mode of Inhibition (`Ki`):** For hits with `IC50 <= 1 µM`, run a `4 x 5` matrix varying `PGE2` and `NAD+` against 4 inhibitor concentrations around `IC50` to fit competitive, non-competitive, or mixed `Ki` models.

### Essential Counter-Screens & Artifact Controls
- **Optical Interference / Inner-Filter Control:** Test `CHEMBL14698` (`<= 100 µM`) with exogenous `NADH` (`5–20 µM`, no enzyme) at `340/445 nm` to rule out fluorescence quenching or autofluorescence of the conjugated pyran-2-one core.
- **Aggregation / Detergent Sensitivity Check:** Compare `IC50` at `0%` vs. `0.01%` Triton X-100 / Tween-20 (critical at `ALogP = 4.61`).
- **Redox / Thiol-Reactivity Control:** Run a `1 mM` DTT vs. `5 mM` glutathione/DTT shift check on the 3-benzylsulfanyl enol core.
- **Selectivity / Known Off-Target Counter-Screen:** Re-benchmark against **HIV-1 protease (`CHEMBL243`)** where `CHEMBL14698` has a reported `IC50 = 14.16 µM`, ensuring `> 100-fold` selectivity for `15-PGDH` (`IC50 < 140 nM`).

### Wet-Lab Validation Pitch
`CHEMBL14698` is a compact (`324.4 Da`), rule-of-5 compliant pyran-2-one (`QED 0.71`) with strong consensus docking (`-10.171 kcal/mol`) and stable MD dynamics (`1.27 Å` RMSD) in `15-PGDH`. A single 384-well `NADH`-fluorescence plate (`SW033291` positive control, `Z' >= 0.5`, detergent + NADH-quench counter-screens) resolves target potency and selectivity in 1 day once 5 mg of compound is procured via InChIKey aggregator search (`VENKRQMGDZPEIV-UHFFFAOYSA-N`).