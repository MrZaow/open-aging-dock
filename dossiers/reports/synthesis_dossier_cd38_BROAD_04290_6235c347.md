<!-- task_key=synthesis_dossier:cd38_BROAD_04290 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis & Validation Dossier: Tecovirimat (`cd38_BROAD_04290`)

## 1. Candidate & Target Summary
- **Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (**CD38**; reference crystal structures: PDB `1YH3`, `3DZK`)
- **Candidate:** **Tecovirimat** (`BROAD_04290`, ST-246, TPOXX), FDA-approved orthopoxvirus VP37 inhibitor (`Phase: Launched`)
- **PubChem CID:** `16124688` | **MW:** `376.3 g/mol` | **XLogP:** `2.6` | **Rotatable Bonds:** `1`
- **SMILES:** `O=C(NN1C(=O)[C@@H]2[C@@H]3C=C[C@@H]([C@H]4C[C@@H]34)[C@@H]2C1=O)c1ccc(C(F)(F)F)cc1`
- **In Silico Prior:** Consensus docking `-10.576 kcal/mol`; MD verdict `STABLE_BINDER` (`md_rmsd_mean_A = 2.275 Å`). Note: `pubmed_novelty` returned `0` hits linking tecovirimat to CD38, establishing a novel repurposing hypothesis requiring direct biochemical confirmation.

---

## 2. Verified CAS & Commercial Vendor Sourcing (<= 1 Week Delivery)
Tecovirimat is an off-the-shelf small molecule stocked by standard biochemical vendors without custom synthesis:

| Parameter | Verified Details |
| :--- | :--- |
| **Primary CAS RN** | **`869572-92-9`** (anhydrous free form; verified via CAS Common Chemistry / PubChem CID `16124688`) |
| **Alternative / Salt CAS** | `816458-31-8` (early/stereochemical registry entry); `1162664-19-8` (monohydrate) |
| **MedChemExpress (MCE)** | Cat# **`HY-14805`** (anhydrous, CAS `869572-92-9`); `HY-14805A` (monohydrate, CAS `1162664-19-8`) |
| **Selleckchem** | Cat# **`S3380`** |
| **Sigma-Aldrich / MilliporeSigma** | Cat# **`SML3863`** (CAS `869572-92-9`) |

**Procurement & Stock QC Action:**
- Order `5–10 mg` of anhydrous `869572-92-9` (e.g., MCE `HY-14805` or Selleckchem `S3380`) for <= 1 week delivery.
- Verify Certificate of Analysis (purity `≥ 98%` by HPLC/LC-MS) and confirm anhydrous molecular weight (`376.3 g/mol`) prior to preparing `10 mM` master stocks in anhydrous DMSO (aliquot and store at `-20 °C` / `-80 °C`).

---

## 3. Clinical PK/Dose & Unbound Cmax vs. IC50 Feasibility
Human clinical PK parameters are well characterized from the FDA label for **TPOXX (tecovirimat)** and Phase 3/4 trials (`NCT02474589`, `NCT04971109`, `NCT04392739`; clinical meta-analysis PMID `42848952`):

- **Approved Adult Oral Regimen:** `600 mg` BID taken within 30 minutes after a moderate-to-high fat meal (food-dependent absorption; standard antiviral course `14 days`, with `28-day` oral safety/PK evaluated in Phase 3 `NCT04971109`).
- **Steady-State Total Exposure (600 mg BID fed):**
  - `Cmax`: **`2,106 ng/mL`** (CV `33%`) = **`5.60 µM`** (using MW `376.3 g/mol`)
  - `AUC0–24h`: **`28,791 hr·ng/mL`** (CV `35%`)
  - Terminal `t1/2`: **`19–21 h`** (`19.3–20 h`)
- **Human Plasma Protein Binding (PPB):** **`77.3%–82.2%`** (`fu = 0.178–0.227`).
- **Estimated Unbound Peak Concentration (`Cmax,u`):** **`1.00–1.27 µM`** (`~1.1 µM`).

### Translational Feasibility & Regimen Verdict
- **Target Potency Gate:** Because systemic `Cmax,u` at the maximum approved `600 mg BID` dose is `~1.0–1.27 µM`, tecovirimat requires a biochemical CD38 **`IC50 ≤ 0.5–1.0 µM`** (ideally `≤ 300 nM`) to achieve `Cmax,u / IC50 ≥ 1–3×` in vivo. If biochemical `IC50` exceeds `2–5 µM`, systemic oral repurposing is exposure-limited without formulation/dose escalation or medicinal chemistry optimization.
- **Chronic vs. Pulse Regimen:** Continuous multi-month daily dosing lacks long-term human safety data beyond the `28-day` `NCT04971109` window. For geroprotective CD38 inhibition (NAD+ preservation), prioritize a **pulse regimen** (e.g., `7–14 days` on / `2–4 weeks` off, paired with fed-state administration) rather than chronic continuous dosing, contingent on sub-micromolar CD38 potency and cellular NAD+ elevation.

---

## 4. Biochemical IC50 / Ki Assay Protocol & Wet-Lab Validation Pitch

### Assay Architecture (384-Well Kinetic Fluorometric Format)
- **Enzyme:** Recombinant human CD38 extracellular domain (aa 44–300, His-tagged), `1–10 nM` final concentration (titrated to ensure linear initial velocity over `15–30 min`).
- **Primary Substrate (Hydrolase / NADase):** **`ε-NAD`** (`1,N6-etheno-NAD+`, `20–200 µM`, set at `~1× Km`) -> converted to fluorescent `ε-ADPR` (**Ex `300 nm` / Em `410 nm`**).
- **Orthogonal Substrate (Cyclase):** **`NGD+`** (nicotinamide guanine dinucleotide, `20–200 µM`) -> converted to fluorescent `cGDPR` (**Ex `300 nm` / Em `410 nm`**) to confirm dual-activity inhibition.
- **Assay Buffer:** `25–50 mM` Tris-HCl or Sodium Phosphate (`pH 7.4`), `0.1% BSA`, `0.01% Triton X-100` (prevents enzyme adsorption and suppresses colloidal aggregators), final DMSO `1.0% v/v` across all wells.
- **Positive Control Inhibitors:**
  - **78c** (selective small-molecule CD38 inhibitor, low-nM control; `10-point` curve from `1 µM`).
  - **Apigenin** (standard flavonoid CD38 reference, low-µM benchmark).

### Step-by-Step Execution (`20 µL` Reaction in Black Low-Volume 384-Well Plate)
1. **Compound Dispensing (`5 µL`):** Prepare a `10-point, 3-fold` serial dilution of tecovirimat (`100 µM` top final concentration down to `~5 nM`, matched at `1%` final DMSO) alongside `78c` control, vehicle (`1% DMSO`, 100% activity), and no-enzyme blanks (`0%` activity).
2. **Enzyme Addition & Pre-Incubation (`5 µL`):** Add recombinant hCD38 working stock (`2×` final), spin briefly, and pre-incubate **`15 min` at `25 °C`** to capture slow/tight-binding equilibration.
3. **Reaction Initiation (`10 µL`):** Add `ε-NAD` (or `NGD+` in parallel plate) to initiate catalysis.
4. **Kinetic Readout:** Measure fluorescence every `30–60 s` for `20–30 min` at `25 °C` (`Ex 300 nm / Em 410 nm`). Calculate initial linear velocity (`ΔRFU/min`), normalize to vehicle/blank controls, and fit `IC50` via 4-parameter logistic regression.
5. **Ki & Mechanism Follow-Up (if `IC50 ≤ 5 µM`):** Run a `5 × 5` substrate-inhibitor matrix (`0.25×, 0.5×, 1×, 2×, 4× Km` of `ε-NAD`) to derive `Ki` and distinguish competitive vs. mixed/non-competitive binding.

### Quality Control & Counter-Screens
- **Assay QC Gate:** Compute `Z'-factor` from plate vehicle (`n ≥ 16`) vs. blank/saturated `78c` (`n ≥ 16`); accept only runs with **`Z'-factor ≥ 0.5`** (target `≥ 0.7`) and `%CV < 10%`.
- **Optical Interference Check:** Incubate tecovirimat (`100 µM`) with `ε-ADPR` product / `ε-NAD` without enzyme at `300/410 nm` to rule out compound autofluorescence or inner-filter quenching.
- **Aggregation Counter-Screen:** Compare `IC50` with vs. without `0.01% Triton X-100`; a `>3-fold` potency loss in detergent flags non-specific colloidal aggregation.
- **Selectivity & Cellular Progression Gate:** If `IC50 ≤ 1.0 µM` (matching human `Cmax,u`), counter-screen against an orthogonal NAD+-consuming enzyme (e.g., PARP1/SARM1) and advance to cellular `NAD+/NADH` rescue in CD38-high human macrophages/PBMCs.