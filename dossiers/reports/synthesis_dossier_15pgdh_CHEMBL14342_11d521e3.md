<!-- task_key=synthesis_dossier:15pgdh_CHEMBL14342 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: `CHEMBL14342` (15-PGDH)

## Executive Summary & Computational Rationale
- **Candidate**: `CHEMBL14342` (PubChem `CID 54720011`, `BDBM50287008`, InChIKey `GGCDFMJEDCGRMB-UHFFFAOYSA-N`)
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `15pgdh`)
- **In Silico Profile**: Consensus docking score **-10.306 kcal/mol**; MD verdict **`STABLE_BINDER`** (`md_rmsd_mean_A = 1.896 Å`).
- **Physicochemical Profile** (ChEMBL / PubChem): Formula `C20H16O5S`, MW `368.41 g/mol`, `cLogP` `3.7` (PubChem XLogP) / `4.08` (ChEMBL ALogP), `TPSA 68.90 Å²`, `HBD 1`, `HBA 6`, `4` rotatable bonds, `0` Lipinski Ro5 violations, `QED 0.70`.
- **Canonical SMILES**: `O=c1cc(-c2ccccc2)oc(O)c1SCc1ccc2c(c1)OCCO2` (PubChem tautomer `CID 54720011`: `C1COC2=C(O1)C=CC(=C2)CSC3=C(C=C(OC3=O)C4=CC=CC=C4)O`).

---

## 1. CAS Verification & Commercial Vendor Sourcing (<= 1 Week Gate)

| Item | Status | Verified Details |
| :--- | :--- | :--- |
| **Candidate CAS Number** | **Not found / Unassigned** | `pubchem_cas: []`; ChEMBL `cross_references: []`; no CAS indexed under `CHEMBL14342`, `BDBM50287008`, or `GGCDFMJEDCGRMB-UHFFFAOYSA-N`. |
| **Candidate Off-the-Shelf Catalog (<= 1 wk)** | **GAP — Not commercially verified** | PubChem `CID 54720011` returned `404 PUGVIEW.NotFound` for `Chemical Vendors` (InChIKey lookup also maps to `CID 462865`, which returned `404` on PUG-REST synonyms/vendors). No catalog listing found at MedChemExpress, Selleckchem, Cayman, or Sigma-Aldrich. |
| **Reference Inhibitor (`SW033291`)** | **READY (<= 1 wk)** | **CAS `459147-39-8`** (*R*-enantiomer: `1714961-54-2`; `C21H20N2OS3`, MW `412.59`). Stocked at **MedChemExpress** (`HY-16968`), **Selleckchem** (`S7900`, EU/Belgium & US hubs with expedited courier), and **Cayman Chemical** (`18040`). |

### Sourcing Gap & Actionable Path for `CHEMBL14342`
Despite its `Catalog` queue tag, `CHEMBL14342` originates from a 1996 medicinal chemistry publication (*Bioorg. Med. Chem. Lett.* 1996, DOI `10.1016/0960-894X(96)00185-0`, ChEMBL doc `CHEMBL1149949`) and lacks verified off-the-shelf vendor stock in PubChem (`SIDs: 614796, 53503231, 103177294, 104128579, 109735236, 502349483`).
1. **Screening-Library Structure Query**: Submit InChIKey `GGCDFMJEDCGRMB-UHFFFAOYSA-N` and both pyrone tautomers to Enamine, ChemBridge, Specs, and MolPort to verify whether physical plated sample exists; note that on-demand synthesis typically requires **3–6 weeks**, failing the `<= 1 week` gate.
2. **Modular Synthesis Fallback**: 3-(Substituted-benzylthio)-4-hydroxy-6-phenyl-2H-pyran-2-ones can be prepared in 1–2 steps from commercial 4-hydroxy-6-phenyl-2H-pyran-2-one and 6-(halomethyl)-2,3-dihydro-1,4-benzodioxine if screening stock is unavailable.

---

## 2. Clinical PK/Dose & Unbound `Cmax` vs `IC50` Feasibility

- **Clinical & Literature Record**: `clinical_trials_count: 0`; `pubmed_novelty: []`; `pubmed_pk_safety: []`; ChEMBL `max_phase: null`.
- **Known Bioactivity (`chembl_total_nM_records = 1`)**: Only one reported measurement—in vitro inhibition of **HIV-1 protease** (`CHEMBL243`, assay `CHEMBL763239`) with **`IC50 = 3,420 nM`** (`pChEMBL = 5.47`).
- **Unbound `Cmax` vs `15-PGDH IC50` Feasibility**: **Cannot be quantitatively established yet** because neither experimental 15-PGDH `IC50`/`Ki` nor preclinical/clinical PK (`Cmax`, `fu,p`, `t1/2`, oral bioavailability `F`) exist for `CHEMBL14342`.
- **Translational PK/Safety Risks**:
  - **Plasma Protein Binding & Metabolism**: The combination of a lipophilic benzodioxan-phenyl scaffold (`cLogP 3.7–4.08`) with an ionizable 4-hydroxy-2-pyrone enol is expected to yield high albumin binding (low unbound fraction `fu`) and potential glucuronidation (UGT) or sulfoxidation at the benzylic thioether (`-S-CH2-`).
  - **Target/Off-Target Selectivity**: The known `3.42 µM` HIV-1 protease activity flags the 4-hydroxy-2-pyrone core as a promiscuous H-bonding scaffold; biochemical `15-PGDH IC50` must reach **`<= 100–500 nM`** to provide a meaningful potency window over non-specific protease/dehydrogenase binding.
  - **Regimen Recommendation (Pulse vs Chronic)**: For 15-PGDH inhibition, a **pulse/intermittent dosing regimen** (analogous to preclinical `SW033291` tissue-regeneration schedules) is strongly favored over chronic continuous inhibition to limit sustained systemic `PGE2` elevation liabilities once potency and hepatocyte clearance are measured.

---

## 3. Biochemical `IC50`/`Ki` Wet-Lab Protocol & Test Pitch

### Wet-Lab Pitch
Validate `CHEMBL14342` head-to-head against reference 15-PGDH inhibitor **`SW033291`** (PMID `26068857`: apparent `Ki ≈ 0.1 nM`, tight-binding `IC50 ≈ 1.5 nM` at ~3 nM enzyme, non-competitive vs `PGE2`, A549 cellular `PGE2` `EC50 ≈ 75 nM`) in a 384-well NAD+-coupled NADH fluorescence assay, paired with UV-quenching, detergent-aggregation, and thiol-reactivity counter-screens.

### Assay Conditions
- **Enzyme**: Recombinant human 15-PGDH (`~3 nM` final; active-site concentration calibrated via `SW033291` titration).
- **Substrate & Cofactor**: `PGE2` (`10–20 µM` for primary `IC50`; `0.5–40 µM` matrix for `Ki` and mode-of-inhibition follow-up) + `NAD+` (`0.5–1.0 mM`).
- **Assay Buffer**: Neutral Tris-HCl (`50 mM`, pH `7.4–8.0`), reducing agent (`1–2 mM` DTT or TCEP), and `0.01%` Tween-20 or Triton X-100 (to suppress colloidal aggregation).
- **Readout**: Real-time kinetic fluorescence of `NADH` formation (`Ex 340 nm / Em 485 nm`, initial velocity slope over linear phase).
- **Compound Titration**: 10-point, 3-fold serial dilution of `CHEMBL14342` (`50 µM` or `100 µM` top concentration down to `~2.5 nM`, final DMSO `<= 0.5–1.0% v/v`, `n = 3` replicates/point).
- **Controls & QC Gate**:
  - **Positive Control**: `SW033291` (`HY-16968` / `S7900` / `18040`), 10-point curve from `1 µM` to `0.05 nM` (expected `IC50 ~ 1.5 nM`).
  - **Max/Min Controls**: Matched DMSO vehicle (`100%` activity) vs `1 µM` `SW033291` or no-enzyme blank (`0%` activity).
  - **Acceptance Criteria**: Plate **`Z'-factor >= 0.5`** (target `>= 0.7`) and signal-to-background `>= 3`.

### Mandatory Counter-Screens & Progression Gate
1. **Optical Interference Check**: Incubate `CHEMBL14342` (`<= 50 µM`) with exogenous `NADH` (no enzyme) at `340/485 nm` to exclude inner-filter/quenching artifacts from the 6-phenyl-2-pyrone chromophore.
2. **Aggregation Sensitivity**: Compare `IC50` with vs without `0.01%` Triton X-100 (`> 3-fold` shift indicates colloidal artifact).
3. **Thiol / Time-Dependence Check**: Pre-incubate `0 vs 30 min` with and without `2 mM` GSH/DTT to test for benzylic thioether reactivity.
4. **Go/No-Go to Cellular Assay**: Advance only if biochemical `15-PGDH IC50 <= 500 nM` and interference-free; follow up with **A549 cellular `PGE2` stabilization** (ELISA/LC-MS, benchmarked vs `SW033291` `EC50 ≈ 75 nM`) before mouse PK (`IV/PO`, `fu,p`).