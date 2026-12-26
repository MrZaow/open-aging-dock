<!-- task_key=synthesis_dossier:ephx2_BROAD_02802 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis Dossier: MK-0557 (`ephx2_BROAD_02802`)

**Candidate:** MK-0557 (`BROAD_02802`) | **Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`)  
**In Silico Profile:** Consensus score `-11.51 kcal/mol` | MD verdict `STABLE_EXPLICIT` (mean RMSD `2.477 Å`)  
**Canonical / Isomeric SMILES:** `O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21`  

---

## 1. Verified Chemical Identity & Commercial Sourcing (<= 1 Week Delivery)

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Primary CAS** | `328232-95-7` | PubChem / Cayman Chemical |
| **Alternate CAS** | `935765-76-7` | PubChem |
| **PubChem CID** | `11491176` | PubChem |
| **PhysChem (PubChem)** | MW `406.4` g/mol, XLogP `2.6`, Rotatable Bonds `3` | PubChem |
| **MedChemExpress (MCE)** | Cat. No. `HY-15411` (in-stock research reagent) | MedChemExpress |
| **Cayman Chemical** | Stocked catalog item (`CAS 328232-95-7`, research grade) | Cayman Chemical |

**Procurement Recommendation:** Order **5–10 mg** of MK-0557 (`CAS 328232-95-7`, MCE `HY-15411` or Cayman Chemical) as dry powder for standard <= 1-week US/EU courier delivery. Prepare a **10 mM DMSO stock** (1 mg in 246 µL anhydrous DMSO; store aliquoted at -20 °C) and confirm purity/identity by LC-MS prior to biochemical testing.

---

## 2. Clinical PK, Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

- **Clinical Heritage:** MK-0557 is an orally bioavailable, CNS-penetrant, selective **neuropeptide Y5 receptor (NPY5R) antagonist** developed by Merck & Co. (`PMID: 17979781`). It completed five Phase 2/3 trials (`NCT00092859` [2-year Phase 3], `NCT00092872` [1-year Phase 3], `NCT00533598`, `NCT00533481`, `NCT00482430`) and was discontinued due to insufficient clinical weight-loss efficacy rather than acute toxicity.
- **Clinical Dosing & Primary Target Potency:** Phase 3 obesity maintenance trials dosed MK-0557 orally at **1 mg/day QD** (2.46 µmol total daily dose). At its primary target, MK-0557 exhibits $K_i \approx 1.3\text{--}1.6\text{ nM}$ at human NPY5R (>7,500-fold selectivity over related receptors).
- **Unbound $C_{\max}$ ($C_{\max,u}$) Gap & Feasibility Assessment:**
  - Exact human $C_{\max}$, AUC, terminal $t_{1/2}$, and plasma protein binding ($f_{u,p}$) values remain proprietary/unpublished in public literature.
  - **Exposure Constraint (Chronic vs. Pulse):** Because 1 mg/day is a very low molar oral dose, systemic unbound exposure ($C_{\max,u}$) at the historical Phase 3 dose is expected to be in the low-nanomolar range—sufficient to engage NPY5R ($K_i \approx 1.3\text{--}1.6\text{ nM}$), but unlikely to cover a weak micromolar off-target.
  - **Go/No-Go Threshold for Repurposing:**
    - **Chronic regimen feasibility:** Requires sEH $\text{IC}_{50} \le 10\text{--}50\text{ nM}$ (matching or approaching unbound $C_{\max,u}$ at 1 mg/day, or requiring dose-escalation above 1 mg/day if human PK/safety margin permits). Note that chronic dosing will concurrently block NPY5R (`Ki ~1.3-1.6 nM`).
    - **Pulse / higher-dose regimen:** If sEH $\text{IC}_{50}$ falls in the `50–500 nM` range, intermittent/higher-dose repurposing or structure-activity optimization (dialing out NPY5R affinity while preserving the spiro-isobenzofuranone/azaisobenzofuranone core binding mode in the sEH hydrolase pocket) will be required.

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch

### A. Tier 1 Primary Biochemical Screen: sEH Fluorogenic Hydrolysis (PHOME)
- **Enzyme:** Recombinant human soluble epoxide hydrolase (`HsEH`, C-terminal epoxide hydrolase domain; optionally run `MsEH` in parallel for mouse translation).
- **Substrate:** **PHOME** [(3-phenyloxiranyl)acetic acid cyano(6-methoxynaphthalen-2-yl)methyl ester] at **50 µM** final concentration.
- **Assay Buffer:** `25–50 mM Tris-HCl`, `pH 7.4`, supplemented with `0.1 mg/mL BSA` (prevents enzyme adsorption), final `DMSO <= 1%` (v/v) across all wells.
- **Concentration Range:** 10-point, 3-fold serial dilution of MK-0557 from **10 µM down to 0.5 nM** (optionally add a `30–100 µM` top point if soluble at 1% DMSO), tested in technical triplicates in 96- or 384-well black flat-bottom plates.
- **Reaction & Readout:**
  1. Pre-incubate `HsEH` + MK-0557 (or reference control / DMSO vehicle) in assay buffer for **5–10 min at 37 °C** (or room temperature, matched across runs).
  2. Initiate hydrolysis by adding PHOME (`50 µM`) and monitor formation of fluorescent **6-methoxy-2-naphthaldehyde** kinetically or at endpoint (**Ex 330 nm / Em 465 nm**).
  3. Fit normalized % inhibition (`100%` = reference inhibitor saturating control; `0%` = DMSO vehicle) to a 4-parameter logistic curve to obtain $\text{IC}_{50}$.
- **Positive-Control Reference Inhibitors:**
  - **TPPU** (benchmark literature human sEH $\text{IC}_{50} \approx 3.7\text{ nM}$)
  - **GSK2256294** (ultra-potent clinical benchmark, human sEH $\text{IC}_{50} \approx 27\text{ pM}$)
  - **AUDA** (classical urea reference, $\text{IC}_{50} \approx 18\text{--}69\text{ nM}$)
- **QC Acceptance Criteria:** Assay plate **$Z'$-factor >= 0.5** (target `>= 0.7`), coefficient of variation `CV < 10%` on vehicle/positive controls, Hill slope `0.7–1.5`, and reference control (`TPPU` or `GSK2256294`) $\text{IC}_{50}$ within 2-fold of historical/literature benchmark. Include a **no-enzyme substrate-only + MK-0557 control** to rule out compound autofluorescence or fluorescence quenching at 330/465 nm.

### B. Tier 2 Orthogonal Confirmation & Primary-Target Counter-Screen
1. **Orthogonal Physiological Substrate Assay (Trigger: PHOME $\text{IC}_{50} < 1\text{ }\mu\text{M}$):**
   - Measure inhibition of **14,15-EET** hydrolysis to **14,15-DHET** by LC-MS/MS in the same Tris/BSA buffer to eliminate fluorogenic substrate artifacts and determine true $K_i$ / tight-binding reversibility (varying substrate concentration and pre-incubation time: 0 vs. 30 min).
2. **Primary-Target Counter-Screen (NPY5R):**
   - Run human **NPY5R** binding or cAMP functional assay side-by-side (`expected Ki ~1.3-1.6 nM`) to quantify the exact **sEH / NPY5R selectivity index**.
3. **Rapid Translational PK Check (if sEH $\text{IC}_{50} \le 100\text{ nM}$):**
   - Measure equilibrium dialysis **human & mouse plasma protein binding ($f_{u,p}$)** and mouse oral PK (1 mg/kg vs. 10 mg/kg) to establish the unbound $C_{\max,u} / \text{IC}_{50}$ ratio before committing to in vivo aging/inflammation models.

### C. Wet-Lab Pitch Summary
MK-0557 offers an immediate, low-cost (`<$300` reagent outlay, <= 1-week delivery via MCE `HY-15411` or Cayman `CAS 328232-95-7`) repurposing test of a Phase 3 human-safe scaffold (`-11.51 kcal/mol`, `STABLE_EXPLICIT` MD `2.477 Å`) lacking a canonical urea warhead. A single 384-well PHOME plate against `TPPU` / `GSK2256294` gives an unambiguous biochemical go/no-go within 1 week; sub-50 nM potency triggers 14,15-EET LC-MS $K_i$ and $f_{u,p}$ profiling to bridge the unpublished human 1 mg/day $C_{\max,u}$ gap.