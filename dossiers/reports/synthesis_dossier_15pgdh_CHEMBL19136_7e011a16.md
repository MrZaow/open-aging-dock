<!-- task_key=synthesis_dossier:15pgdh_CHEMBL19136 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: `CHEMBL19136` (`15-PGDH`)

**Candidate:** `CHEMBL19136` (PubChem `CID 9948863`, InChIKey `XFZHNLAPVOHWLM-UHFFFAOYSA-N`)  
**Target:** Human 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, `CHEMBL1293255`)  
**In Silico Profile:** Consensus docking `-10.362 kcal/mol`, MD verdict `STABLE_BINDER` (`mean RMSD = 1.493 Å`)  
**Physicochemical Profile:** `C18H15N5O`, `MW 317.35` (`317.3` in PubChem), `XLogP 3.2` (`alogp 2.92`), `PSA 76.58 Å²`, `HBD 1`, `HBA 5`, `5` rotatable bonds, `0` Ro5 violations, `QED 0.61`  
**SMILES:** `c1ccc2nc(COc3ccc(Cc4nnn[nH]4)cc3)ccc2c1`

---

## 1. CAS Verification & Commercial Vendor Sourcing (`<= 1 week` Gate)

| Field | Verified Status | Evidence / Action |
| :--- | :--- | :--- |
| **CAS Registry Number** | **Not assigned / unverified** | `pubchem_cas: []`; PubChem `RN` xrefs empty; ChEMBL `pref_name: null`. |
| **Catalog Shelf Stock (`<= 1 wk`)** | **Not confirmed** | PubChem PUG-View `Chemical Vendors` returned `404 (PUGVIEW.NotFound)`. Not listed in standard <=1 week catalog stock at MedChemExpress, Selleckchem, Cayman, or Sigma-Aldrich. |
| **Exact Synonyms / Registry IDs** | Verified | `2-[4-(1H-tetrazol-5-ylmethyl)-phenoxymethyl]-quinoline`, `5-[4-(2-quinolylmethyloxy)benzyl]tetrazole`, `SCHEMBL10543991`, `BDBM50013533`, `J271.771I`. |
| **Critical Analog Trap** | **Do NOT confuse with RG-12525** | Vendor searches often surface **RG-12525** (`CAS 120128-20-3`, PubChem `CID 129044`, `C25H21N5O2`, `MW 423.5`), a larger phenylmethoxy-expanded analog. Procurement must match exact InChIKey `XFZHNLAPVOHWLM-UHFFFAOYSA-N`. |

### Sourcing Plan
1. **Immediate Catalog Check (1–2 days):** Query building-block/on-demand networks (Enamine REAL, eMolecules, Fluorochem, Ambeed) strictly by InChIKey `XFZHNLAPVOHWLM-UHFFFAOYSA-N` (`C18H15N5O`).
2. **Custom Synthesis Fallback (2–4 weeks, ~5–10 mg):** If no shelf sample exists, `CHEMBL19136` is a straightforward 2-step synthesis from commercial precursors (patent/literature precedent: `US4839369`, `US4874769`, `EP0200101A2`; `PMID 2157009`, DOI `10.1021/jm00166a016`):
   - *Step 1:* O-alkylation of 4-hydroxyphenylacetonitrile with 2-(chloromethyl)quinoline to yield `4-(2-quinolylmethyloxy)phenylacetonitrile`.
   - *Step 2:* `[3+2]` cycloaddition with `NaN3` and `NH4Cl` in dry DMF (~140 °C; reported mp ~173–175 °C). Require >=95% HPLC purity, `1H-NMR`, and `LC-MS` (`[M+H]+ = 318.1`) QC.
3. **Reference Control Procurement (`<= 1 week`):** Order **SW033291** from MedChemExpress (`HY-16968`) or Cayman Chemical (`<= 1 week` delivery) for immediate assay calibration.

---

## 2. Clinical PK/Dose & Unbound `Cmax` vs `IC50` Feasibility

- **Clinical & PK Data Availability:** `clinical_trials_count = 0`, `max_phase = null`. No human clinical dosing, oral bioavailability (`F`), clearance, or plasma protein binding (`fu`) data exist for `CHEMBL19136`.
- **Verified Pharmacology & Off-Target Liability:** ChEMBL records only 2 quantitative nM entries (`CHEMBL1124743`, *J Med Chem* 1990, `PMID 2157009`) plus guinea pig functional assays (`CHEMBL1124940`, *J Med Chem* 1990, `PMID 2104935`):
  - **Cysteinyl leukotriene receptor 1 (`CHEMBL5645`):** `Ki = 275.0 nM` (`pChEMBL = 6.56`)
  - **Cysteinyl leukotriene receptor (`CHEMBL2094254`):** `IC50 = 1000.0 nM` (`pChEMBL = 6.00`)
  - **Guinea pig (`Cavia porcellus`) ileum inhibition:** `76–90%` (`CHEMBL1124940`)
- **Unbound `Cmax` vs `IC50` Feasibility Assessment:**
  - Because `15-PGDH IC50` and `fu` are currently unmeasured, the therapeutic exposure margin (`Cmax,u / IC50`) is **unvalidated**.
  - **ADME Risk:** The weakly acidic tetrazole (`pKa ~4–5`, anionic at pH 7.4) combined with a planar quinoline-phenoxy core (`XLogP 3.2`) is characteristic of high plasma protein binding (`fu` often `< 0.05` in leukotriene-antagonist acids/tetrazoles), which can restrict unbound `Cmax` despite good Ro5 compliance.
  - **Chronic vs. Pulse Regimen:** **Pulse / intermittent dosing** is strongly preferred over chronic daily blockade for translational `15-PGDH` inhibition:
    1. Continuous systemic `15-PGDH` suppression chronically elevates `PGE2`, carrying on-target GI/proliferative risks.
    2. To avoid confounding **CysLT1 antagonism** (`Ki = 275 nM`) at pharmacologically active unbound `Cmax`, `CHEMBL19136` requires a biochemical `15-PGDH IC50 <= 50 nM` (ideally `<= 10 nM`, providing `>= 5–25x` selectivity) before advancing to microsomal stability, `fu` equilibrium dialysis, and single-dose mouse pulse PK.

---

## 3. Biochemical `IC50` / `Ki` Assay Protocol & Wet-Lab Pitch

### Assay Setup (96/384-Well Kinetic Format)
- **Enzyme:** Recombinant human `15-PGDH` (`CHEMBL1293255`), `5–10 nM` final active concentration.
- **Cofactor & Substrate:** Freshly prepared `NAD+` (`250 µM`) and Prostaglandin E2 (`PGE2`, `10–20 µM` for primary `IC50`; `1.25–40 µM` matrix for `Ki` and mechanism of inhibition).
- **Buffer & Vehicle:** Physiological Tris or phosphate buffer (pH 7.4–7.5) supplemented with reducing agent (`DTT`). Prepare `CHEMBL19136` as a 10-point, 3-fold serial dilution in DMSO (`100 µM` top down to `~5 nM`, `<= 1%` final DMSO v/v).
- **Procedure:** Pre-incubate `15-PGDH` + `NAD+` + `CHEMBL19136` (or DMSO vehicle / `SW033291` control) for `10–15 min` at room temperature, then initiate catalysis with `PGE2` and track initial linear velocity (`Vi / V0`) via continuous `NADH` absorbance (`340 nm`) or `NADH` fluorescence (confirming positive `PGE2` oxidation to `15-keto-PGE2` by orthogonal `LC-MS/MS` for active hits).
- **Reference Control & QC:** **SW033291** (`IC50 ~ 1.1–1.5 nM`, non-competitive `Ki_app ~ 0.1 nM` via Morrison tight-binding fit). Require assay `Z'-factor >= 0.5` (literature 15-PGDH HTS benchmark `~0.86`).

### Data Fitting & Essential Counter-Screens
- **Curve Fitting:** 4-parameter logistic fit for `IC50`; if `IC50` approaches `[E]` (`< 20 nM`), fit fractional velocity to the **Morrison tight-binding equation** for true `Ki_app`.
- **Counter-Screens:**
  1. **Quinoline Optical/Aggregation Controls:** Compound + `NADH` no-enzyme blank (to rule out quinoline fluorescence quenching/autofluorescence at 340 nm) and `+/- 0.01% Triton X-100` detergent shift test.
  2. **Selectivity Panel:** `Carbonyl reductase [NADPH] 1` (`CBR1`, `CHEMBL5586`) and **CysLT1 (`CHEMBL5645`)** functional/radioligand check (benchmarking against its known `275 nM` CysLT1 Ki).

### Wet-Lab Test Pitch
`CHEMBL19136` offers a clean, low-MW (`317.35`), Ro5-compliant (`QED 0.61`) quinoline-tetrazole starting point with strong consensus binding (`-10.362 kcal/mol`) and MD stability (`1.493 Å` RMSD) on `15-PGDH`. Because it has no verified CAS or <=1 week shelf stock and carries a legacy `275 nM` CysLT1 liability, we recommend a **gated 2-step plan**: synthesize `5–10 mg` via the established 2-step azide cycloaddition and run a single 10-point biochemical `15-PGDH` `IC50` + detergent/optical counter-screen head-to-head against `SW033291`. Advance to `fu`, hepatocyte clearance, and pulse PK **only** if `15-PGDH IC50 <= 50 nM`.