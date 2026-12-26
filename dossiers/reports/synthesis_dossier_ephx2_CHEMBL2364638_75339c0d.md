<!-- task_key=synthesis_dossier:ephx2_CHEMBL2364638 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis & Validation Dossier: Ubrogepant (`ephx2_CHEMBL2364638`)

## 1. Candidate Summary & Repurposing Hypothesis
- **Candidate:** Ubrogepant (`CHEMBL2364638`, PubChem CID `68748835`, CAS `1374248-77-7`)
- **Regulatory Status:** FDA-approved / Launched small-molecule CGRP receptor antagonist (Ubrelvy) for acute migraine
- **Canonical SMILES:** `C[C@@H]1[C@H](c2ccccc2)C[C@H](NC(=O)c2cnc3c(c2)C[C@@]2(C3)C(=O)Nc3ncccc32)C(=O)N1CC(F)(F)F`
- **Physicochemical Profile (PubChem):** MW = `549.5 g/mol`, XLogP = `3.1`, Rotatable Bonds = `4`
- **Computational Prioritization (Target: sEH / *EPHX2*):** Consensus docking score `-11.364 kcal/mol`; MD status `STABLE_BINDER` with low backbone/ligand fluctuation (`RMSD mean = 1.017 Å`).
- **Known Pharmacology & Novelty Gap:** ChEMBL records potent primary antagonism at the CGRP receptor (`CHEMBL2107838` CALCRL/RAMP1 and `CHEMBL3798` CGRP type 1 receptor, `Ki = 0.067 nM`, `pChEMBL = 10.17`). No experimental *EPHX2* / sEH inhibition data are reported in ChEMBL or literature, making this an orthogonal repurposing hypothesis requiring direct biochemical confirmation.

---

## 2. Deliverable 1 — Verified CAS & Commercial Vendor Sourcing (<= 1 Week Delivery)
Ubrogepant is a standard, widely stocked catalog small molecule requiring **no custom synthesis**. Off-the-shelf solid material (typically >=98–99% HPLC purity) ships within **1–5 business days** (<= 1 week delivery):

| Vendor | Catalog SKU | CAS Verified | Notes |
| :--- | :--- | :--- | :--- |
| **MedChemExpress (MCE)** | `HY-12366` | `1374248-77-7` | Primary stock item (mg to multi-mg packs; rapid domestic/EU dispatch) |
| **Selleckchem** | `E1280` | `1374248-77-7` | Primary stock item; DMSO-soluble stock options available |
| **Sigma-Aldrich** | `TA9H98772AE4` | `1374248-77-7` | Distributed via Sigma-Aldrich (TargetMol-sourced catalog) |
| **Cayman Chemical** | *Not a primary SKU* | — | Use MCE/Selleckchem for Ubrogepant; source **PHOME**, **rh-sEH**, **TPPU**, and **AUDA** from Cayman |

**QC Recommendation on Receipt:** Verify batch CoA (HPLC purity >= 98%, LC-MS `[M+H]+ = 550.2`, chiral integrity), prepare a `10 mM` DMSO master stock, and store aliquots at `-20 °C` to `-80 °C`.

---

## 3. Deliverable 2 — Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility Check

### Clinical Pharmacokinetics (FDA Ubrelvy Label & Clinical Trials)
Clinical pharmacology is well characterized across approved formulations and ongoing/completed trials (`NCT07680686`, `NCT05654298`, `NCT05827887`, `NCT06692881`, `NCT05503082`):
- **Approved Oral Dose:** `50 mg` or `100 mg` single oral dose (optional second dose >= 2 h later; max `200 mg / 24 h`), exhibiting dose-proportional PK across 50–100 mg.
- **Absorption ($T_{\max}$):** Rapid oral absorption, median $T_{\max} \approx 1.5\text{ h}$ (range `1.0–2.0 h`).
- **Elimination Half-Life ($t_{1/2}$):** `~5–7 hours`.
- **Plasma Protein Binding (PPB):** `87%` in vitro $\rightarrow$ **unbound fraction ($f_u$) = `0.13`**.

### Unbound Exposure Calculations ($\text{MW} = 549.5\text{ g/mol}$)
- **50 mg Oral Dose:**
  - Mean total $C_{\max} \approx 143\text{ ng/mL}$ (`260.2 nM`)
  - **Unbound $C_{\max,u} = 260.2 \times 0.13 \approx 33.8\text{ nM}$**
- **100 mg Oral Dose:**
  - Mean total $C_{\max} \approx 263\text{–}274\text{ ng/mL}$ (`478.6–498.6 nM`)
  - **Unbound $C_{\max,u} = (478.6\text{–}498.6) \times 0.13 \approx 62.2\text{–}64.8\text{ nM}$**

### Feasibility Assessment (Chronic vs. Pulse Regimen)
1. **Primary-Target Benchmark:** Against CGRP receptor (`Ki = 0.067 nM`), clinical $C_{\max,u}$ achieves `~500×` (50 mg) to `~970×` (100 mg) $K_i$ coverage.
2. **Repurposed sEH Target Threshold:** To reach `>= 50%` sEH occupancy at peak systemic exposure ($C_{\max,u} \approx 34\text{–}65\text{ nM}$), ubrogepant must demonstrate an **in vitro human sEH $\text{IC}_{50} / K_i \le 30\text{–}65\text{ nM}$**.
   - **Go ($\text{IC}_{50} \le 30\text{ nM}$):** Peak and multi-hour post-dose target engagement is achievable at 100 mg.
   - **Conditional / Pulse-Only ($\text{IC}_{50} = 30\text{–}100\text{ nM}$):** Transient engagement near $T_{\max}$ (`1.5 h`); given $t_{1/2} = 5\text{–}7\text{ h}$, a **pulse regimen** (or BID dosing) yields little accumulation (`~1.0–1.5×`) and would only deliver intermittent sEH inhibition unless binding exhibits a slow off-rate.
   - **No-Go for Direct Repurposing ($\text{IC}_{50} > 300\text{ nM}$):** Unbound plasma concentrations at approved migraine doses (`<= 200 mg/day`) would yield `< 15–20%` sEH inhibition; structural optimization or higher-exposure analogs would be required.
   - **Safety/Chronic Caveat:** Chronic daily CGRP blockade must be accounted for in translational designs, as ubrogepant is approved for intermittent acute dosing rather than daily prophylaxis.

---

## 4. Deliverable 3 — Biochemical $\text{IC}_{50}$ / $K_i$ Assay Protocol & Wet-Lab Validation Pitch

### Recommended Primary Assay: Fluorogenic PHOME Hydrolysis (Human Recombinant sEH)
- **Enzyme:** Recombinant human sEH (full-length `EPHX2`), `3–5 nM` final (`~10–15 ng/well` in 96-well or scaled for 384-well black non-binding plates).
- **Substrate:** **PHOME** (`5–50 µM` final; recommended `5–10 µM` in `<= 1%` total DMSO, ideally `<= 0.1–0.5%` DMSO to avoid solvent inhibition). Hydrolysis releases fluorescent 6-methoxynaphthaldehyde (**Ex `330 nm` / Em `465 nm`**).
- **Assay Buffer:** `25 mM Bis-Tris/HCl` or `0.1 M Sodium/Potassium Phosphate`, `pH 7.0–7.4`, supplemented with `0.1 mg/mL BSA` (enzyme stabilization) and optional `0.01% Triton X-100` (suppresses colloidal aggregation artifacts).
- **Test Compound Format:** 10-point 3-fold serial dilution of Ubrogepant (`10 µM` down to `0.5 nM`, plus `50 µM` top if soluble) in triplicate.
- **Reference Positive Controls:** **TPPU** and/or **AUDA** (classical urea-based sEH inhibitors with low-nM/sub-nM human sEH $\text{IC}_{50}$). Include vehicle (`DMSO` only, 100% activity) and no-enzyme blank (0% activity).
- **Incubation & Readout:**
  1. Pre-incubate enzyme + inhibitor/control for **15 min at room temperature (25 °C)**. (Optional time-dependency arm: compare `5 min` vs `60 min` pre-incubation to detect slow-binding kinetics.)
  2. Initiate with PHOME substrate (`100–200 µL` final volume for 96-well; `20–50 µL` for 384-well).
  3. Read kinetically every `1 min` for `30 min` (`Ex 330 nm / Em 465 nm`) to confirm linear initial velocity ($v_0$); fit normalized residual activity to a 4-parameter logistic curve for $\text{IC}_{50}$.
  4. **Assay QC Gate:** Require **$Z'$-factor $\ge 0.70$** (standard PHOME HTS benchmark `0.7–0.8`), positive control $\text{IC}_{50}$ within `2×` of historical range, and Hill slope `~0.8–1.3`.

### Secondary Orthogonal & Counter-Screen Plan
1. **Orthogonal $K_i$ Confirmation (if $\text{IC}_{50} \le 1\text{ µM}$):** Run a substrate-titration Cheng-Prusoff / Morrison tight-binding check (or LC-MS/MS endogenous substrate assay tracking **14,15-EET $\rightarrow$ 14,15-DHET** conversion) to confirm true competitive $K_i$ free of optical interference from ubrogepant fluorescence/quenching.
2. **Selectivity & Mechanism Counter-Screens:**
   - **Microsomal Epoxide Hydrolase (mEH / *EPHX1*)** and **sEH N-terminal phosphatase domain**: confirm selectivity within the epoxide hydrolase family.
   - **Detergent Sensitivity Check (`+/- 0.01% Triton X-100`)**: rule out non-specific colloidal aggregation.
   - **CGRP Receptor Functional Context (`CALCRL/RAMP1`, `Ki = 0.067 nM`)**: acknowledge that any cellular/in vivo assay at nanomolar ubrogepant will concurrently saturate CGRP signaling; interpret dual-target phenotypes accordingly.

### Wet-Lab Test Pitch
> **Pitch Summary:** Because Ubrogepant (`HY-12366`) is immediately purchasable off-the-shelf (`<= 1 week`) with a known human PK ceiling (`Cmax,u ≈ 34–65 nM`), a single low-cost 96/384-well **PHOME rh-sEH screen vs. TPPU/AUDA** (`< $500` in reagents, `1 day` bench time) provides an unambiguous **Go/No-Go gate**: an $\text{IC}_{50} \le 65\text{ nM}$ validates a clinically reachable sEH repurposing lead, whereas $\text{IC}_{50} > 300\text{ nM}$ rapidly falsifies systemic repurposing before committing to cellular or animal studies.