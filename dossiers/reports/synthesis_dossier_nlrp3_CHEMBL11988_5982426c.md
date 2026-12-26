<!-- task_key=synthesis_dossier:nlrp3_CHEMBL11988 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis & Wet-Lab Dossier: `nlrp3_CHEMBL11988`

## 1. Compound Identity & Catalog Sourcing (`<= 1 Week` Feasibility)

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Candidate / ChEMBL ID** | `CHEMBL11988` | ChEMBL API |
| **PubChem CID / BindingDB** | `10994144` / `BDBM50474012` (`50474012`) | PubChem / UniChem |
| **Nikkaji Registry ID** | `J1.723.000J` | PubChem XRefs |
| **InChIKey** | `DCDFECYBRFGHIX-UHFFFAOYSA-N` | PubChem Properties |
| **IUPAC Name** | `1-cyclohexyl-3-[2,2-dimethyl-4-(2-oxo-1-pyridinyl)chromen-6-yl]sulfonylurea` | PubChem Properties |
| **Canonical SMILES** | `CC1(C)C=C(n2ccccc2=O)c2cc(S(=O)(=O)NC(=O)NC3CCCCC3)ccc2O1` | Task / ChEMBL |
| **Formula / MW / XLogP / TPSA** | `C23H27N3O5S` / `457.55` g/mol / `3.5` (ALogP `3.23`) / `113` Å² (ChEMBL PSA `106.50` Å²) | PubChem / ChEMBL |
| **Rule-of-5 / QED / HBD / HBA / RotB** | `0` violations / `0.73` / `2` / `5` (ChEMBL `6`) / `4` | PubChem / ChEMBL |
| **CAS Registry Number** | **Not assigned / not listed** in PubChem PUG-View or ChEMBL | PubChem / ChEMBL |

### Vendor Availability Assessment
- **Off-the-shelf (`<= 1 week`) status: NOT AVAILABLE.** Despite the `Catalog` queue tag, PubChem PUG-View (`Chemical Vendors` 404), PubChem XRefs, and UniChem (`src_id` 1, 22, 31 only: ChEMBL, PubChem, BindingDB) show **zero active listings** in ZINC, Enamine, MolPort, Sigma-Aldrich, MedChemExpress, Selleckchem, or Cayman Chemical.
- **Identity disambiguation warning:** Do **not** order **Bimakalim** (CAS `117545-11-6`, 6-cyano-2,2-dimethyl-4-(2-oxopyridin-1(2H)-yl)-2H-1-benzopyran) by mistake; `CHEMBL11988` replaces the 6-cyano group with a 6-(N-(cyclohexylcarbamoyl)sulfamoyl) moiety (`Salamon et al., J. Med. Chem. 2002;45(5):1086-1097`, PMID `11855989`, `CHEMBL1135733`).
- **Actionable sourcing plan:**
  1. Request a **custom synthesis quote** (2–4 weeks typical lead time, 10–25 mg at >=95% LC-MS/NMR purity) from Enamine, WuXi, or ChemBridge using InChIKey `DCDFECYBRFGHIX-UHFFFAOYSA-N` (2–3 step route from the 6-chlorosulfonyl-2,2-dimethyl-4-(2-oxopyridin-1(2H)-yl)-2H-chromene intermediate and cyclohexylamine/cyclohexyl isocyanate, or amination + cyclohexyl isocyanate coupling).
  2. In parallel, order **MCC950** (catalog, <=1 week) as the gold-standard NLRP3 control.

---

## 2. Clinical PK, Dose & Unbound $C_{\max}$ vs $\text{IC}_{50}$ Feasibility

- **Clinical & Literature Status:** `max_phase: null` (ChEMBL), `0` ClinicalTrials.gov records, `0` PubMed PK/safety entries. `CHEMBL11988` is an unadvanced preclinical tool compound from a single medicinal chemistry series (`CHEMBL1135733`, PMID `11855989`).
- **Known Off-Target Activity:** ChEMBL records binding to **ATP-binding cassette sub-family C member 9 (`ABCC9` / SUR2)** with **`pKD = 5.25`** (`KD ≈ 5.62 µM`) in rat tissue membranes (class of K_ATP-channel openers / vasodilators).
- **Feasibility Assessment (Chronic vs. Pulse Regimen):**
  - Because human and rodent PK ($C_{\max}$, $t_{1/2}$, $F\%$, $f_{u,p}$) are unknown, **unbound $C_{\max} / \text{IC}_{50}$ cannot yet be calculated**.
  - **Physicochemical & PK alerts:** The arylsulfonylurea group (typically acidic, $pK_a \approx 4\text{–}5$) combined with `XLogP = 3.5` and `PSA = 106.5–113 Å²` predicts moderate passive permeability, likely **high plasma protein binding** ($f_{u,p} < 0.05$), and strong CYP/renal clearance sensitivity.
  - **Selectivity gate for dosing regimen:** In silico docking (`consensus_kcal = -9.845`) and MD (`STABLE_BINDER`, `md_rmsd_mean_A = 1.407 Å`) support stable NLRP3 binding, but **chronic dosing is not justified** unless biochemical NLRP3 $\text{IC}_{50} \le 100\text{ nM}$ (providing $\ge 50\text{-fold}$ margin below the `~5.6 µM` `ABCC9`/K_ATP vasodilation and potential `ABCC8`/SUR1 hypoglycemia liabilities). If NLRP3 potency is micromolar or selectivity is $<30\times$, either evaluate **intermittent/pulse dosing** or **scaffold-hop** off the 4-pyridonechromene K_ATP-opener core.
  - **Pre-PK go/no-go:** Measure mouse/human microsomal $CL_{int}$, plasma $f_{u,p}$ (RED assay), and kinetic solubility in pH 7.4 PBS before any *in vivo* dosing.

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Wet-Lab Validation Protocol & Test Pitch

### Pitch vs. Reference Inhibitor
`CHEMBL11988` carries an **arylsulfonylurea warhead** (shared by NLRP3 inhibitors like MCC950 and glyburide) fused to a rigid 2,2-dimethylchromene-2-pyridone core (`consensus_kcal = -9.845`, `MD RMSD = 1.407 Å`). Head-to-head testing against **MCC950** will determine whether this novel chemotype inhibits intrinsic NLRP3 NACHT ATPase activity with sub-micromolar potency and whether it retains activity without unacceptable `ABCC9`/K_ATP cross-reactivity.

### Assay 1: Primary Biochemical NLRP3 ATPase $\text{IC}_{50}$ (ADP-Glo™ Luminescence, 384-Well)
- **Enzyme:** Purified recombinant human **NLRP3** (e.g., MBP-NLRP3 or NACHT domain construct), `1.0–1.5 ng/µL` final.
- **Assay Buffer:** `20 mM Tris-HCl (pH 7.5)`, `50 mM NaCl`, `5 mM MgCl2`, `1 mM DTT`, `0.01%–0.1% Tween-20` (prevents aggregation/wall adhesion).
- **Substrate:** Ultra-pure **ATP** at `10–25 µM` (near $K_m$).
- **Reference Inhibitor (Positive Control):** **MCC950**, 10-point 3-fold dilution (`10 µM` to `0.1 nM`; expected benchmark $\text{IC}_{50} \approx 10\text{–}30\text{ nM}$).
- **Test Compound (`CHEMBL11988`):** 10-point 3-fold dilution (`50 µM` to `2.5 nM`, `1%` final DMSO max).
- **Workflow (`4 µL` reaction):**
  1. Dispense `2 µL` recombinant NLRP3 in buffer into white, low-volume 384-well plates.
  2. Add compound/MCC950/DMSO; **pre-incubate 15–30 min** at RT or 37 °C.
  3. Add `2 µL` ATP (`25 µM` final); incubate **30–45 min at 37 °C**.
  4. Add `4 µL` **ADP-Glo Reagent** (40–60 min, RT) to stop reaction and deplete residual ATP.
  5. Add `8 µL` **Kinase Detection Reagent** (30–60 min, RT) and read luminescence (`0.2–1.0 s/well`).
- **Controls & QC ($Z'$):**
  - *Max signal (0% inhibition):* NLRP3 + ATP + `1%` DMSO.
  - *Min signal (100% inhibition):* No-enzyme buffer control or `10 µM` MCC950.
  - *Acceptance criterion:* **$Z' \ge 0.7$** (reject plate if $Z' < 0.5$) and MCC950 $\text{IC}_{50}$ within `5–50 nM`.

### Assay 2: $K_i$ / Mechanism & Orthogonal Validation
- **$K_i$ / ATP-Competition Mode:** Repeat ADP-Glo $\text{IC}_{50}$ at `0.5×`, `1×`, `2×`, and `5×` ATP $K_m$ (or Cheng-Prusoff $K_i$ if competitive; non-shifting $\text{IC}_{50}$ indicates MCC950-like allosteric Walker-motif lock). Confirm direct target engagement by **SPR or NanoDSF** on purified NLRP3 NACHT domain.

### Assay 3: Mandatory Counter-Screens
1. **Luciferase / ADP-Glo Interference:** No enzyme + `5 µM` ADP + `CHEMBL11988` (`50 µM` dose-response) to exclude false-positive luminescence quenching.
2. **Cellular NLRP3 Inflammasome Inhibition:** LPS-primed + nigericin-stimulated human **THP-1** macrophages (or mouse BMDMs) measuring **IL-1β secretion** (ELISA/HTRF) and **LDH release** (viability/pyroptosis) vs. MCC950.
3. **K_ATP Channel (`ABCC9`/SUR2 & `ABCC8`/SUR1) Selectivity:** Radioligand displacement or patch-clamp counter-screen (`10 µM` and 8-point $\text{IC}_{50}$) to quantify the safety margin relative to the reported `ABCC9` `pKD = 5.25` (`~5.6 µM`).