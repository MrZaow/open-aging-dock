<!-- task_key=synthesis_dossier:nlrp3_BROAD_02316 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis Dossier: ITI214 (`nlrp3_BROAD_02316`)

**Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`)  
**Candidate:** `ITI214` / `ITI-214` / **Lenrispodun** (`BROAD_02316`)  
**In Silico Profile:** Consensus Docking = `-10.89 kcal/mol` | MD Verdict = `STABLE_BINDER` (`RMSD mean = 0.876 Å`)  
**Clinical Maturity:** Phase 1 / Phase 2 (`NCT03489772`, `NCT01900522`, `NCT03387215`, `NCT03257046`, `NCT05766813`)

---

## 1. Chemical Identity & Commercial Sourcing (<= 1 Week Delivery)

| Field | Verified Value |
| :--- | :--- |
| **Primary Name / INN** | ITI-214 / ITI214 / Lenrispodun |
| **Verified CAS Number** | `1642303-38-5` (phosphate salt form) |
| **PubChem CID** | `72704434` (phosphate salt; MW `605.6 g/mol`; `RotatableBondCount: 5`) |
| **Free-Base SMILES** | `CN1C(=O)c2c(nn(Cc3ccc(-c4cccc(F)n4)cc3)c2Nc2ccccc2)N2C1=N[C@@H]1CCC[C@@H]12` |
| **Salt SMILES (CID 72704434)** | `CN1C(=O)C2=C(N(N=C2N3C1=N[C@H]4[C@@H]3CCC4)CC5=CC=C(C=C5)C6=NC(=CC=C6)F)NC7=CC=CC=C7.OP(=O)(O)O` |

**Verified Commercial Catalog Availability (Standard 1–5 Business Day Stock Dispatch):**
- **MedChemExpress (MCE):** Cat. No. `HY-12501A` (ITI-214 / lenrispodun phosphate, CAS `1642303-38-5`) and Cat. No. `HY-12501` (free base). *Recommendation: order `HY-12501A` for improved aqueous solubility in biochemical buffer prep, or `HY-12501` for DMSO-only stock consistency with the docked free-base SMILES.*
- **Selleckchem:** Cat. No. `E7587` (ITI-214 / lenrispodun).
- **Cayman Chemical:** Cat. No. `30376` (ITI214).

---

## 2. Clinical PK, Dose Exposure & Unbound `Cmax` vs. `IC50` Feasibility

### Known Pharmacology & Clinical Trial Landscape
ITI-214 is an orally bioavailable, CNS-penetrant, ultra-potent selective **PDE1 inhibitor** (`PDE1A Ki = 33 pM`, `PDE1B Ki = 380 pM`, `PDE1C Ki = 35 pM`, overall `PDE1 Ki ~ 58 pM`; >1,000-fold selective vs. `PDE4D Ki ~ 33 nM`). Five clinical studies confirm human safety and target engagement across CNS and cardiovascular cohorts:
- `NCT03489772` (Phase 1, COMPLETED): Healthy volunteers CNS engagement.
- `NCT01900522` (Phase 1, TERMINATED): MAD in healthy adults and stable schizophrenia.
- `NCT03387215` (Phase 1/2, COMPLETED): Safety/tolerability in heart failure (HFrEF).
- `NCT03257046` (Phase 1/2, COMPLETED): PK/PD in Parkinson's disease.
- `NCT05766813` (Phase 2, COMPLETED): Lenrispodun adjunctive therapy in Parkinson's disease motor fluctuations.

### PK & Exposure Feasibility Analysis
- **Human Clinical PK (Heart Failure Study ITI-214-104 & Phase 1/2a):** Oral dosing evaluated across `10 mg`, `30 mg`, and `90 mg`. Absorption is rapid (`Tmax = 0.75–1.1 h`), with a long terminal elimination half-life (`t1/2 ~ 22 h`), sustaining measurable exposure over multi-day windows and supporting **once-daily (QD) chronic** or intermittent dosing.
- **Preclinical PK Benchmark:** In mice dosed at `10 mg/kg` PO, plasma `Cmax` reached `~490 ng/mL` (`~965 nM` free-base equivalent) and brain `Cmax` reached `~287 ng/mL` (~58% brain-to-plasma ratio).
- **Evidence Gap (Unbound `Cmax,u` & Direct NLRP3 `IC50`):** Human unbound plasma fraction (`fu,p`), exact human `Cmax` at `10–90 mg`, and direct biochemical `IC50`/`Ki` against purified NLRP3 were not retrieved in public summaries.
- **Chronic vs. Pulse Regimen Verdict:**
  - **Chronic QD Regimen:** Feasible **only if** wet-lab direct NLRP3 `IC50 / Ki <= 200 nM`, ensuring systemic free drug (`Cmax,u`) remains well below concentrations that trigger off-target PDE4D inhibition (`Ki ~ 33 nM` free) or unacceptable vasodilatory/inodilator effects at high doses.
  - **Pulse Regimen:** If direct NLRP3 `IC50` falls in the `0.5–5 µM` range, chronic systemic exposure would be poorly selective over PDE1/PDE4D; transient high-dose pulse exposure (`>= 90 mg`) could still be modeled only after establishing human `Cmax,u` and therapeutic index.
  - **Critical Confounder:** Elevation of intracellular cAMP/cGMP via picomolar PDE1 inhibition (`33–380 pM`) independently suppresses NLRP3 inflammasome activation in macrophages/microglia. Therefore, cellular IL-1beta assays alone cannot prove direct NLRP3 binding (`-10.89 kcal/mol` NACHT docking hypothesis).

---

## 3. Biochemical `IC50`/`Ki` Wet-Lab Validation Protocol & Test Pitch

### Pitch & Objective
Test whether `ITI-214` directly inhibits **recombinant NLRP3 ATPase activity** and binds the **NACHT domain** (`MD RMSD = 0.876 Å`), decoupling direct target engagement from indirect `pM` PDE1/cAMP signaling.

### Primary Assay: Cell-Free NLRP3 NACHT ATPase (ADP-Glo Luminescence)
- **Enzyme:** Recombinant human full-length or MBP-NLRP3 NACHT-domain (`25–50 nM`).
- **Substrate & Buffer:** `100–250 µM` ultra-pure ATP in `25–50 mM HEPES (pH 7.5)`, `100 mM NaCl`, `10 mM MgCl2`, `1 mM DTT`, `0.01% Tween-20` (or Brij-35), `0.1 mg/mL BSA`, `1% final DMSO`.
- **Dose-Response:** 10-point, 3-fold serial dilution (`100 µM` down to `5.1 nM`, `n = 3` technical replicates), 30 min enzyme pre-incubation at 25 °C followed by 60 min ATPase reaction at 30 °C, quenched with ADP-Glo reagent.
- **Reference Inhibitor & Controls:** **MCC950 (CRID3)** (`10-point curve` + `10 µM` positive control for 100% inhibition); `1% DMSO` vehicle (0% inhibition); no-enzyme blank.
- **QC Acceptance Criteria:** Plate **`Z'-factor >= 0.5`** (target `>= 0.7`), signal-to-background `>= 3`, reference MCC950 `IC50` within historical range, and `Hill slope ~ 1.0`.

### Orthogonal Confirmation & Counter-Screens
1. **Direct Biophysical Binding (SPR or NanoDSF):** Immobilized/label-free recombinant NLRP3 NACHT (+/- `100 µM` ADP/ATP) to measure direct `Kd` and verify reversible binding vs. MCC950.
2. **Aggregation & Mechanism Counter-Screen:** Repeat ATPase curve at `0.1% Triton X-100` (rule out colloidal aggregation) and at `1 mM ATP` vs. `100 µM ATP` to calculate `Ki` via Cheng-Prusoff / determine allosteric vs. ATP-competitive mode.
3. **Cellular Specificity & Deconvolution (THP-1 / Human PBMCs):** LPS priming + Nigericin activation measuring `IL-1beta` (ELISA/HTRF) and cytotoxicity (`LDH`), comparing `ITI-214` against **MCC950** with/without a **PKA inhibitor (H-89)** to separate direct NLRP3 inhibition from PDE1-cAMP elevation, plus an **AIM2 (`poly(dA:dT)`) / NLRC4** counter-screen to confirm NLRP3 selectivity.

### Go / No-Go Decision Gate
- **GO:** Cell-free NLRP3 ATPase `IC50 <= 1 µM` (priority `<= 200 nM` for chronic clinical translation) confirmed by SPR/NanoDSF `Kd`, `Z' >= 0.5`, detergent-resistant, and NLRP3-selective over AIM2/NLRC4.
- **NO-GO (Direct NLRP3 Repurposing):** Cell-free `IC50 > 10 µM`, confirming that any anti-inflammatory phenotype is purely indirect via picomolar PDE1 inhibition.