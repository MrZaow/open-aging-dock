<!-- task_key=synthesis_dossier:15pgdh_CHEMBL17818 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab & Synthesis Dossier: `15pgdh_CHEMBL17818`

## 1. Candidate Summary & Prioritization Basis
- **Candidate ID:** `15pgdh_CHEMBL17818` (`CHEMBL17818`, PubChem CID `13912279`, SureChEMBL `SCHEMBL10751084`)
- **Chemical Name:** *N*-[3-(naphthalen-2-ylmethoxy)phenyl]ethanesulfonamide (`Ethanesulfonic acid [3-(naphthalen-2-ylmethoxy)-phenyl]-amide`)
- **SMILES:** `CCS(=O)(=O)Nc1cccc(OCc2ccc3ccccc3c2)c1`
- **InChIKey:** `JJXHXICQNSSQHO-UHFFFAOYSA-N`
- **Formula / MW:** `C19H19NO3S` / `341.43 g/mol`
- **Physicochemical Profile:** `ALogP = 4.18` (PubChem `XLogP = 4`), `TPSA = 55.40 Å²`, `HBD = 1`, `HBA = 3`, `Rotatable bonds = 6`, `Aromatic rings = 3`, `Ro5 violations = 0`, `QED = 0.73`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **In Silico Support:** Consensus docking score `-9.832 kcal/mol`; MD verdict `STABLE_BINDER` with mean ligand RMSD `1.044 Å`.

---

## 2. CAS Verification & Commercial Sourcing Assessment (≤ 1-Week Target)

### Verification Status
- **CAS Registry Number:** **Not verified / unindexed.** Direct queries of PubChem PUG-View (`CAS` heading returned `404`), PubChem RegistryID/RN cross-references for CID `13912279`, and ChEMBL `cross_references` (`[]`) show **no assigned CAS number**.
- **Catalog Stock Availability (≤ 1-Week Delivery Gap):** Despite the `Catalog` queue label, **no off-the-shelf commercial catalog listing was verified** on PubChem (`Chemical Vendors` returned `404`; `SourceName` entries are patent/database aggregators only: ChEMBL, SureChEMBL, ChemSpider, DiscoveryGate, PATENTSCOPE, Google Patents, IBM, MolGenie) or via UniChem (`404`) and web search (absent from standard stocked MedChemExpress, Selleckchem, Cayman, or Sigma-Aldrich catalogs).

### Actionable Sourcing Path
1. **Immediate Structure-Based Inventory Check (Day 1–2):** Search `JJXHXICQNSSQHO-UHFFFAOYSA-N` / SMILES across compound-pooling brokers (**MolPort**, **Mcule**) and **Enamine** screening/make-on-demand libraries to confirm whether unindexed screening stock exists for ≤ 1-week dispatch.
2. **Custom Synthesis Fallback (2–4 Weeks Lead Time):** If no pooled stock is available, commission a 10–25 mg batch (≥ 95% purity by LC-MS/¹H-NMR) via a rapid custom synthesis CRO (e.g., Enamine, WuXi, or regional med-chem vendor). The scaffold is synthetically straightforward in **2 steps** from commodity reagents:
   - *Route:* O-alkylation of 3-nitrophenol with 2-(bromomethyl)naphthalene, nitro reduction to 3-(naphthalen-2-ylmethoxy)aniline, and sulfonylation with ethanesulfonyl chloride (or direct sulfonylation of 3-aminophenol followed by selective O-alkylation).

---

## 3. Clinical PK / Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

### Current Evidence Gap
- **Clinical Trials:** `0` trials on ClinicalTrials.gov; ChEMBL `max_phase = null`.
- **Biochemical & PK Records:** `0` nM-scale ChEMBL bioactivity records; `0` human or preclinical PK parameters ($F\%$, $t_{1/2}$, $CL$, $V_d$, plasma protein binding $f_u$, or $C_{\max}$).
- **Sole Literature Activity Record:** One historical entry (`CHEMBL1124479`, *J Med Chem* 1989; assay `CHEMBL680880`; target `CHEMBL2094254` Cysteinyl leukotriene receptor) reporting **42.0% inhibition** of leukotriene D4-induced bronchoconstriction in guinea pig after **50 mg/kg intraduodenal (i.d.)** dosing.

### Translational Feasibility & Regimen Assessment
- **$C_{\max,u} / \text{IC}_{50}$ Ratio:** **Currently indeterminable** because both biochemical 15-PGDH $\text{IC}_{50}$ and unbound systemic exposure ($C_{\max,u}$) are unmeasured.
- **ADME Risk Flags from Structure:**
  - *Permeability vs. Solubility/PPB:* Low TPSA (`55.40 Å²`) and `0` Ro5 violations support passive oral/cellular permeability, whereas elevated lipophilicity (`ALogP = 4.18`) combined with the 2-naphthylmethoxy moiety and weakly acidic sulfonamide NH predicts **high plasma protein binding** (likely low $f_u$), **kinetic solubility limits**, and potential **CYP-mediated oxidative O-dealkylation** at the benzylic-like `Ar-CH2-O-Ar` ether.
  - *Off-Target Liability:* Demonstrated in vivo anti-LTD4 activity at 50 mg/kg i.d. indicates probable **CysLT1 receptor** engagement or leukotriene-pathway cross-reactivity.
- **Chronic vs. Pulse Regimen Strategy:** For 15-PGDH inhibition in tissue regeneration/aging indications, a **pulse (intermittent) regimen**—targeting transient unbound plasma/tissue coverage ($C_{\max,u} \ge 3\text{--}10 \times \text{IC}_{50}$) rather than continuous 24/7 target saturation—is preferred to limit mechanism-based $\text{PGE}_2$ liabilities (inflammation, pain sensitization, pro-proliferative signaling) and minimize cumulative off-target CysLT exposure.
- **Go/No-Go Quantitative Gate:** Advance to mouse single-dose PK + $f_u$ determination only if biochemical 15-PGDH $\text{IC}_{50} < 100\text{ nM}$ (or $< 500\text{ nM}$ as a tractable hit-to-lead starting point) with acceptable microsomal stability ($t_{1/2} > 30\text{ min}$) and kinetic solubility ($\ge 10\text{--}50\ \mu\text{M}$).

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Validation Pitch

### Assay Setup (384-Well Kinetic NADH Fluorescence Format)
- **Enzyme:** Recombinant human 15-PGDH (`HPGD`, NAD⁺-dependent), fixed at the lowest concentration yielding linear initial velocity and robust signal window (typically `1–5 nM`; reduce further if Morrison tight-binding behavior is observed).
- **Substrates / Cofactor:** Prostaglandin $\text{E}_2$ ($\text{PGE}_2$) + $\text{NAD}^+$ cofactor (monitoring oxidation of $\text{PGE}_2$ to 15-keto-$\text{PGE}_2$ coupled to $\text{NAD}^+$ → $\text{NADH}$ reduction).
- **Assay Buffer:** `50 mM Tris-HCl (pH 7.5)`, `0.01% Tween-20` (essential to suppress hydrophobic aggregation for `ALogP 4.18`), final DMSO `≤ 0.5–1.0% v/v`.
- **Detection Readout:** Continuous kinetic fluorescence of $\text{NADH}$ formation at **$\text{Ex/Em} = 340\text{ nm} / 485\text{ nm}$** (initial linear slope over 10–30 min, 384-well black low-volume plates).
- **Reference Control Inhibitor:** **SW033291** (validated non-competitive 15-PGDH inhibitor with respect to $\text{PGE}_2$; tight-binding $K_{i,\text{app}} \approx 0.10\text{ nM}$, assay-dependent $\text{IC}_{50} \approx 0.1\text{--}1.5\text{ nM}$).
- **Plate Layout & QC:**
  - `CHEMBL17818`: 10-point, 3-fold serial dilution in triplicate (top concentration `50–100 µM`, subject to kinetic solubility check).
  - Controls: DMSO vehicle (`0%` inhibition) and saturating `SW033291` (`1 µM`, `100%` inhibition) or no-enzyme blank.
  - **Acceptance Criteria:** Plate **$Z' \ge 0.7$**, control CV `< 10%`, and `SW033291` $\text{IC}_{50}$ within 2-fold of historical laboratory benchmark.

### Mechanistic $K_i$ & Mandatory Counter-Screens
1. **Optical / Redox Interference Check:** Incubate `CHEMBL17818` dose-response with exogenous `NADH` in assay buffer without enzyme to rule out fluorescence quenching or inner-filter artifacts at `340/485 nm`.
2. **Aggregation Sensitivity Test:** Re-run $\text{IC}_{50}$ at `0.01%` vs. `0.1%` Tween-20; a >3-fold potency loss at higher detergent flags colloidal aggregation.
3. **Mechanism of Inhibition ($K_i$):** For confirmed hits ($\text{IC}_{50} < 1\ \mu\text{M}$), perform a 2D kinetic matrix varying $[\text{PGE}_2]$ and $[\text{NAD}^+]$ across 5 concentrations of `CHEMBL17818` to determine true $K_i$ and competitive vs. non-competitive mode (using Morrison tight-binding fit if $\text{IC}_{50} < 10 \times [E]$).
4. **Selectivity & Historical Off-Target Counter-Screen:**
   - **CysLT1 receptor assay** (radioligand binding or $\text{Ca}^{2+}$ flux) to quantify the 1989 anti-LTD4 off-target window relative to 15-PGDH.
   - **Related SDR dehydrogenase counter-screen** (e.g., carbonyl reductase / 17β-HSD) to verify target selectivity before advancing to cellular $\text{PGE}_2$ accumulation ELISA/LC-MS assays.