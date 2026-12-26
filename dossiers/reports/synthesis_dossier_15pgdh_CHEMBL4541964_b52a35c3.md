<!-- task_key=synthesis_dossier:15pgdh_CHEMBL4541964 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis Dossier: Zatolmilast (`CHEMBL4541964`) for 15-PGDH (`15pgdh`)

## 1. Candidate Summary & Computational Rationale
- **Candidate**: **Zatolmilast** (**BPN14770**) — `CHEMBL4541964` | PubChem CID: `90111638` | CAS: **`1606974-33-7`**
- **Structure**: `O=C(O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1` (MW `405.8 g/mol`, XLogP `5.4`, 5 rotatable bonds)
- **Target**: **15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)** (`15pgdh`)
- **In Silico Prioritization**: Docking consensus **`-10.36 kcal/mol`**; MD verdict **`STABLE_BINDER`** (mean ligand RMSD **`1.787 Å`**).
- **Clinical Maturity & Novelty**: **Phase 3** clinical asset (`NCT05367960`, `NCT05358886`, `NCT05163808` in Fragile X syndrome; Phase 2 `NCT06717438` in PPP2R5D; Phase 1 `NCT07011992` DDI with rosuvastatin). Literature novelty search (`pubmed_novelty`) shows **0 prior publications** linking Zatolmilast to 15-PGDH, making this a high-value repurposing hypothesis that requires direct biochemical validation against its primary known pharmacology (allosteric **PDE4D** inhibition).

---

## 2. Commercial Sourcing & Stock Preparation (<= 1 Week Delivery)
Zatolmilast is commercially available off-the-shelf from multiple rapid-fulfillment life science vendors (typical 1–5 business day shipping):

| Vendor | Catalog No. | Verified Identifier | Notes |
| :--- | :--- | :--- | :--- |
| **MedChemExpress (MCE)** | **`HY-117571`** | CAS `1606974-33-7` | Research-grade powder / DMSO stock options |
| **Selleckchem** | **`S6844`** | CAS `1606974-33-7` | Standard 1–5 day US/EU delivery |
| **Cayman Chemical** | **`34075`** | CAS `1606974-33-7` | Standard catalog availability |

- **Control Reference Inhibitor**: Order **SW033291** (tight-binding 15-PGDH reference inhibitor, $K_i^{\text{app}} \approx 0.1\text{ nM}$) alongside Zatolmilast.
- **Formulation / Solubility**: ChEMBL aqueous kinetic solubility in **pH 7.4 PBS** is **`95,000 nM` (`95 µM`)** after 1 h. Prepare a `10 mM` master stock in `100%` DMSO and keep assay top concentrations `<= 30 µM` (`<= 1%` final DMSO) with `0.01% Tween-20` to prevent colloidal aggregation.

---

## 3. Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

### Observed PK, Exposure & ADMET Profile
- **Human Clinical Dosing & PK**: Linear single-dose PK up to `100 mg` PO; Phase 2/3 trials evaluate **`25 mg` BID** oral capsules (`NCT05358886`, `NCT05367960`, `NCT05163808`). Protocol projections (BPN14770-CNS-203) indicate ~`60 ng/mL` (`~148 nM` total) average plasma concentration at `10 mg` oral dosing, and a single `50 mg` dose achieves ~`40%` PDE4D occupancy. Published clinical biomarker work (`PMID 39488698`, `PMID 38946987`) links serum BPN14770 levels to auditory N1 ERP response.
- **Preclinical PK & BBB Penetration (ChEMBL)**: High oral bioavailability (`F = 82%` in C57Bl6 mouse; `80%` in rat and dog), mouse $t_{1/2} = 10.0\text{ h}$, brain-to-plasma ratio **`0.45`**, and high liver microsomal stability (`88%` remaining at 30 min across human, dog, mouse, and rat). Mouse $C_{\max}$ reaches **`377.03 nM`** (`0.3 mg/kg` PO) and **`28,265.16 nM`** (`3–10 mg/kg` PO).
- **Plasma Protein Binding (PPB)**: Very high across species — **`99.5%`** bound ($f_u \approx \mathbf{0.005}$) in human, dog, rat, and mouse plasma.
- **Safety / Off-Target Margins (ChEMBL)**: Clean hERG (`IC50 > 10,000 nM`), clean CYP panel (`CYP3A4 IC50 = 15,000 nM`, `CYP2C19 = 43,000 nM`, `CYP2C9 > 51,000 nM`, `CYP2D6 > 100,000 nM`), non-mutagenic in bacteria, and non-emetic up to `30 mg/kg` PO in ferrets and `50 mg/kg` PO in cynomolgus monkeys.
- **Primary Known Target Potency**: Allosteric inhibition of phosphorylated **PDE4D3 S54D** (`IC50 = 7.4 nM`) and **PDE4D7 S129D** (`IC50 = 7.8 nM`), with weaker activity on **PDE4D2** (`127 nM`), non-phosphorylated **PDE4D7 WT** (`1,018 nM`), and **PDE4B1 S133D** (`2,013 nM`).

### Unbound $C_{\max}$ vs. Target $\text{IC}_{50}$ Feasibility & Regimen Strategy
- Applying $f_u = 0.005$ to projected human plasma concentrations (`~148 nM` at `10 mg`, scaling linearly to ~`370–740 nM` at `25–50 mg`), estimated human **unbound $C_{\max,u}$ is `~0.74–3.7 nM`** (whereas high-dose mouse `3–10 mg/kg` PO reaches `~141 nM` unbound).
- **Translational Potency Window**:
  - **Ideal (`IC50 <= 10 nM`)**: Matches PDE4D potency (`7.4–7.8 nM`); directly engageable at clinical `25 mg` BID exposures.
  - **Moderate (`IC50 = 10–100 nM`)**: Partial/transient engagement possible via higher acute dosing or local tissue accumulation, though full clinical translation would likely favor **pulse dosing** or SAR to lower PPB (`< 99%`).
  - **Unfeasible (`IC50 > 1 µM`)**: Unbound human plasma exposure cannot engage 15-PGDH in vivo.
- **Chronic vs. Pulse Regimen**: Although chronic `25 mg` BID dosing is clinically well-tolerated in Fragile X extension studies (`NCT05367960`), dual chronic cAMP elevation (PDE4D) + $\text{PGE}_2$ elevation (15-PGDH) could amplify pro-inflammatory or hyperalgesic $\text{PGE}_2$ signaling. For aging/tissue-regeneration endpoints, a **pulse regimen** (intermittent dosing leveraging `F ~ 80%` and $t_{1/2} \approx 10\text{ h}$) is recommended over continuous BID dosing unless low-dose chronic synergy is confirmed.

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Wet-Lab Validation Protocol & Pitch

### Primary Assay: Recombinant Human 15-PGDH Oxidoreductase Assay
1. **Enzyme & Reagents**: Recombinant human full-length **15-PGDH** (`5 nM` final), **$\text{PGE}_2$** (`25 µM` final), and **$\text{NAD}^+$** (`150 µM` final).
2. **Assay Buffer**: `50 mM Tris-HCl` (pH `7.5`) + `0.01% Tween-20` (detergent required to rule out colloidal aggregation of lipophilic XLogP `5.4` compounds).
3. **Format & Dose-Response**: 384-well black low-volume plate (`20–30 µL` reaction, `1%` final DMSO). Run Zatolmilast in a 10–12 point, 3-fold serial dilution (`30 µM` top down to `~0.15–0.5 nM`) in triplicate.
4. **Incubation & Readout**: Pre-incubate 15-PGDH + compound for `15 min` at `25 °C`; initiate reaction with $\text{PGE}_2$ + $\text{NAD}^+$, incubate `15 min` at `25 °C`, and measure NADH fluorescence at **`Ex/Em = 340 nm / 485 nm`**.
5. **Controls & QC**:
   - **Positive Control**: **SW033291** (titrated `2,500 nM` down to `0.15 nM`; expected $K_i^{\text{app}} \approx 0.1\text{ nM}$); `100 nM–1 µM` SW033291 defines `100%` inhibition, `1%` DMSO defines `0%` inhibition.
   - **Acceptance Criteria**: **$Z'\text{-factor} \ge 0.70$** (benchmark `~0.86`), enzyme-free compound fluorescence/quenching check at `340/485 nm`, and Hill slope `0.8–1.3`.

### Mechanistic $K_i$ & Counter-Screen Plan
- **Mode-of-Inhibition / $K_i$**: If primary $\text{IC}_{50} \le 1\ \mu\text{M}$, measure $\text{IC}_{50}$ shifts across `5–50 µM` $\text{PGE}_2$ and `25–300 µM` $\text{NAD}^+$ (Cheng-Prusoff / Morrison tight-binding fit) plus 100-fold jump-dilution reversibility.
- **Selectivity Counter-Screen**: Run parallel **human PDE4D7 (S129D) / PDE4D3 (S54D)** inhibition curves (expected Zatolmilast $\text{IC}_{50} \approx 7.4\text{–}7.8\text{ nM}$) to quantify the `15-PGDH / PDE4D` selectivity index, followed by a cellular $\text{PGE}_2$ accumulation ELISA (serum-free vs. `10%` FBS to test `99.5%` PPB shift).

### Wet-Lab Go/No-Go Pitch
- **GO**: 15-PGDH $\text{IC}_{50} \le 100\text{ nM}$ (highest priority if $\le 20\text{ nM}$) with clean reversibility and $Z' \ge 0.70$ → advance to cellular $\text{PGE}_2$ assay and pulse-dosing PK/PD testing.
- **SAR FOLLOW-UP**: $\text{IC}_{50} = 100\text{ nM–}1\ \mu\text{M}$ → confirmed hit for medicinal chemistry to reduce PPB (`99.5%`) and dial out PDE4D activity.
- **NO-GO**: $\text{IC}_{50} > 1\ \mu\text{M}$ → deprioritize for 15-PGDH repurposing due to insufficient unbound clinical exposure.