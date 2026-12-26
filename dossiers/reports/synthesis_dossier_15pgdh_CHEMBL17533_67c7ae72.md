<!-- task_key=synthesis_dossier:15pgdh_CHEMBL17533 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: CHEMBL17533 for 15-PGDH Inhibition

**Candidate:** `CHEMBL17533` (`15pgdh_CHEMBL17533`) | **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`HPGD`, `CHEMBL1293255`)  
**Computational Tier:** Consensus Docking `-10.133 kcal/mol` | MD Verdict: `STABLE_BINDER` (mean RMSD `2.99 Å`) | **Queue:** `tier_c_promising_followup`

---

## 1. Compound Identity, CAS Verification & Commercial Sourcing

| Property | Verified Value (PubChem / ChEMBL) |
| :--- | :--- |
| **ChEMBL ID / PubChem CID** | `CHEMBL17533` / `CID 14548135` |
| **CAS Registry Number** | **None assigned** (`pubchem_cas: []`; absent from PubChem RN/RegistryID xrefs) |
| **IUPAC Name** | `1,1,1-trifluoro-N-[3-(quinolin-2-ylmethylsulfanyl)phenyl]methanesulfonamide` |
| **Canonical SMILES** | `O=S(=O)(Nc1cccc(SCc2ccc3ccccc3n2)c1)C(F)(F)F` |
| **InChIKey** | `AGFZARUDZBXHDL-UHFFFAOYSA-N` |
| **Formula / MW** | `C17H13F3N2O2S2` / `398.43 g/mol` (`398.4` in PubChem) |
| **Physicochemical Profile** | `XLogP 4.4` (`ALogP 4.79`), `HBD 1`, `HBA 4` (ChEMBL), `RotB 5`, `PSA 59.06 Å²` (ChEMBL), `Ro5 violations: 0`, `QED 0.63` |

### Sourcing Assessment (`<= 1 week` delivery check)
- **Catalog Availability:** **Not available off-the-shelf (`<= 1 week` delivery is NOT feasible).** Cross-checks against UniChem (`AGFZARUDZBXHDL-UHFFFAOYSA-N` maps solely to ChEMBL `CHEMBL17533` and PubChem `14548135`) and PubChem xrefs/SIDs (`90317456` DiscoveryGate, `103181697` ChEMBL, `502352228` MolGenie) confirm **zero commercial vendor catalog listings** (no hits at MedChemExpress, Selleckchem, Cayman Chemical, Sigma-Aldrich, MolPort, Enamine, or ZINC).
- **Recommended Action:** Initiate a **2–4 week custom synthesis** (2–10 mg, >=95% HPLC/NMR purity) via a CRO (e.g., Enamine REAL/custom, WuXi, or ChemBridge): 2-step synthesis from commercial building blocks (**3-aminobenzenethiol** + **2-(chloromethyl)quinoline** S-alkylation, followed by **triflic anhydride** N-sulfonylation).
- **Immediate Parallel Control Sourcing (`<= 1 week`):** Procure the benchmark 15-PGDH inhibitor **`SW033291` (`CHEMBL4061483`)** off-the-shelf from MedChemExpress, Cayman Chemical, or Sigma-Aldrich to validate the assay before `CHEMBL17533` arrives.

---

## 2. Clinical PK, Unbound Cmax vs. IC50 & Regimen Feasibility

- **Clinical & Target-Activity Status:** `max_phase: null`, `clinical_trials_count: 0`, `chembl_total_nM_records: 0` (no biochemical `IC50`/`Ki` recorded for `CHEMBL17533` against 15-PGDH or any isolated enzyme).
- **Verified In Vivo Precedent (Musser et al., *J. Med. Chem.* 1989, PMID `2498516`, DOI `10.1021/jm00126a006`, ChEMBL doc `CHEMBL1124479`):**
  - `CHEMBL17533` was synthesized by Wyeth-Ayerst as a thioether analog in a leukotriene D4 (LTD4) antagonist series around the ether lead **Wy-48,252**.
  - Verified guinea pig functional data at `25 mg/kg`: `97.0%` inhibition of LTD4-induced bronchoconstriction perorally (`CHEMBL680881`), `85.0%` intraduodenally (`CHEMBL685980`), and `59.0%` inhibition of ovalbumin-induced bronchoconstriction perorally (`CHEMBL879035`).
- **Unbound `Cmax` vs. `IC50` Feasibility:**
  - **Quantitative ratio indeterminate:** Neither a biochemical 15-PGDH `IC50` nor quantitative PK parameters (`Cmax`, `AUC`, `t1/2`, `fu`) exist for `CHEMBL17533`. While `97%` peroral activity at `25 mg/kg` confirms meaningful GI absorption, `XLogP 4.4` (`ALogP 4.79`) combined with the acidic aryl-triflamide (`-NHSO2CF3`) strongly predicts high plasma protein binding (likely `fu < 0.05–0.10`), and the benzylic-like quinolin-2-ylmethyl thioether (`-S-CH2-`) is a metabolic soft spot for CYP/FMO S-oxidation.
  - **Translational Gate:** `CHEMBL17533` must clear a biochemical 15-PGDH `IC50 < 100 nM` (ideally `< 20 nM` to compensate for low predicted `fu`) plus mouse/human liver microsome stability (`t1/2 > 30 min`) and rapid equilibrium dialysis `fu` before committing to in vivo PK.
- **Regimen Assessment (Pulse vs. Chronic):** **Pulse / intermittent dosing** is strongly favored over chronic continuous dosing. Acute transient 15-PGDH blockade suffices to pulse `PGE2` for tissue/stem-cell regeneration, whereas chronic suppression risks sustained pro-inflammatory/pro-tumorigenic `PGE2` elevation and prolonged exposure to the scaffold's legacy CysLT1/eicosanoid off-targets.

---

## 3. Biochemical IC50/Ki Validation Protocol & Counter-Screen Pitch

### Primary Biochemical Assay (Human 15-PGDH, `CHEMBL1293255`)
- **Format:** 384-well black low-volume plate, homogeneous fluorometric kinetic/endpoint readout tracking `NAD+` reduction to **`NADH` (`Ex 340 nm / Em 445–485 nm`)**.
- **Buffer:** `50 mM Tris-HCl` (pH `7.5`), `0.01% Tween-20` (optional `1 mM EDTA`; final `DMSO <= 1.0%`).
- **Enzyme, Substrate & Cofactor:** Recombinant human 15-PGDH (`HPGD`) titrated into linear initial-velocity range, with **`PGE2`** and **`NAD+`** poised near `Km` so apparent `IC50` converts cleanly to `Ki` via Cheng–Prusoff (and followed by substrate-varied kinetic curves if tight-binding is observed).
- **Test Design:** 10-point, 3-fold serial dilution of `CHEMBL17533` (top `30 µM` down to `~1.5 nM`, `n = 3`), 15-min enzyme pre-incubation before `PGE2`/`NAD+` addition.
- **Reference Control & QC:** Parallel 10-point curve of **`SW033291` (`CHEMBL4061483`, `Ki ≈ 0.1 nM`)** as positive control, plus `DMSO` vehicle (100% activity) and no-enzyme / saturating `SW033291` (0% activity) wells. Require **`Z'-factor >= 0.50`** (published 15-PGDH qHTS NADH assays achieve **`Z' >= 0.86`**).

### Mandatory Orthogonal & Off-Target Counter-Screens
1. **COX-1 / COX-2 & 5-LOX Counter-Screen (Critical):** In Musser et al. (1989, PMID `2498516`), close sulfonamide analogs (Wy-48,252 / Wy-48,090) inhibited 5-LOX and COX at `0.23–11.9 µM`. Any COX inhibition suppresses `PGE2` biosynthesis and directly opposes 15-PGDH inhibition in cells. Profile `CHEMBL17533` at `1 µM` and `10 µM` against COX-1, COX-2, 5-LOX, and CysLT1.
2. **Cellular Target Engagement:** Measure extracellular/intracellular `PGE2` accumulation (ELISA or LC-MS/MS) in IL-1β-primed A549 or primary epithelial cells (`0.01–10 µM` `CHEMBL17533` vs. `SW033291`) to verify net `PGE2` elevation rather than COX-mediated depletion.
3. **Artifact / Colloidal Check:** Re-test `IC50` at `0.1% Tween-20` (and with/without `1 mM DTT` or `GSH`) to rule out non-specific aggregation or redox reactivity.