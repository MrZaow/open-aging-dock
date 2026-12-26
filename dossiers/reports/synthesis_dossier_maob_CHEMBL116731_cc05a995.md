<!-- task_key=synthesis_dossier:maob_CHEMBL116731 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis & Wet-Lab Dossier: `CHEMBL116731` (MAO-B)

## 1. Compound Identity & Verified Physicochemical Profile
- **Candidate / ChEMBL ID:** `CHEMBL116731`
- **PubChem Identifiers:** CID `633102` (SID `103340884`)
- **InChIKey:** `MTAUAWKHMHWPLS-UHFFFAOYSA-N` (stereocenter-unspecified / racemic at C3)
- **Canonical SMILES:** `O=C1CC(c2ccc(C(F)(F)F)cc2)Cc2nc3ccc(F)cc3c(O)c21`
- **IUPAC / Depositor Names:** `7-fluoro-3-[4-(trifluoromethyl)phenyl]-2,3,4,10-tetrahydroacridine-1,9-dione` (keto-enol tautomer of `7-fluoro-9-hydroxy-3-[4-(trifluoromethyl)phenyl]-3,4-dihydroacridin-1(2H)-one`); depositor synonym `7-Fluoro-3,4-dihydro-3-[4-[trifluoromethyl]phenyl]-1,9(2H,10H)-acridinedione`
- **Formula & MW:** `C20H13F4NO2`, `375.3 g/mol`
- **PubChem Computed Descriptors:** `XLogP = 3.3`, `TPSA = 46.2 Å²`, `HBD = 1`, `HBA = 7`, `Rotatable Bonds = 1`
- **Computational Screen (`tier_c_promising_followup`):** Consensus docking score `-12.748 kcal/mol` on human Monoamine Oxidase B (MAO-B, `CHEMBL2039`); MD validation not yet run (`md_verdict: null`, `md_rmsd_mean_A: null`).

---

## 2. CAS Verification & Commercial Sourcing (<= 1 Week Delivery Assessment)
- **CAS Registry Number:** **None verified.** PubChem PUG-View for CID `633102` has no `CAS` section and no `Chemical Vendors` section.
- **Commercial Catalog Status (<= 1 Week Delivery):** **Not confirmed for <= 1 week off-the-shelf delivery.** Although flagged `phase: "Catalog"` in the screening queue, no active catalog listing from MedChemExpress, Selleckchem, Cayman Chemical, or Sigma-Aldrich is indexed in PubChem for `CHEMBL116731` / CID `633102` / `MTAUAWKHMHWPLS-UHFFFAOYSA-N`.
- **Origin & Sourcing Mitigation:**
  - The PubChem record originates from ChEMBL deposition of legacy antimalarial screening literature (**PMID `1404226`**).
  - **Immediate Procurement Steps:** (1) Query aggregator/building-block portals (e.g., Enamine, MolPort, ChemSpace) by exact InChIKey `MTAUAWKHMHWPLS-UHFFFAOYSA-N` and SMILES to verify if any screening-deck vial is on-shelf (5–7 business days); (2) if unavailable off-the-shelf, commission a custom 10–25 mg racemic synthesis (estimated 2–4 weeks via condensation of a 5-fluoro-substituted anthranilic/isatin precursor with 5-[4-(trifluoromethyl)phenyl]cyclohexane-1,3-dione, followed by LC-MS/NMR QC >= 95% purity).

---

## 3. Clinical PK/Dose & Unbound `Cmax` vs `IC50` Feasibility Check
- **Preclinical / Clinical Data Status:**
  - **Clinical Trials:** `0` registered clinical trials (`clinical_trials_count: 0`).
  - **PubChem BioAssays (3 total, all PMID `1404226`):** Subcutaneous dosing in *Plasmodium berghei*-infected mice (*Mus musculus*) at `640 mg/kg` (`AID 135286`), `160 mg/kg` (`AID 140695`), and `40 mg/kg` (`AID 140698`), all with `Unspecified` activity outcome in PubChem.
  - **MAO-B Bioactivity & Human PK Gap:** No experimental human MAO-B `IC50`/`Ki`, unbound plasma fraction (`fu,p`), human/mouse `Cmax`, half-life (`t1/2`), or brain `Kp,uu` data exist in public records.
- **Feasibility & Regimen Assessment (Chronic vs Pulse):**
  - **Quantitative PK/PD Gate:** Because neither unbound `Cmax` nor biochemical `IC50` is established, an unbound `Cmax / IC50` coverage ratio cannot be computed a priori.
  - **CNS Physicochemical Readiness:** `MW 375.3`, `XLogP 3.3`, `TPSA 46.2 Å²`, `HBD 1`, and `1` rotatable bond fall within favorable CNS MPO / passive BBB permeability space (`TPSA < 60 Å²`, `MW < 400`).
  - **Regimen Hypothesis:** Unlike irreversible propargylamine MAO-B inhibitors (selegiline, rasagiline) whose PD duration tracks *de novo* enzyme resynthesis (~30–40 days in human brain), `CHEMBL116731` lacks a reactive covalent warhead and is expected to behave as a **reversible non-covalent inhibitor**. Therefore, if validated at sub-micromolar potency, a **chronic daily dosing regimen** (maintaining `Cu,brain >= IC50` over the dosing interval) would be required rather than intermittent pulse dosing.
  - **Pre-In Vivo ADME Gate:** Measure kinetic solubility (PBS pH 7.4, 1% DMSO), mouse/human liver microsome `CLint`, plasma protein binding (`fu,p`), and MDCK-MDR1 efflux ratio before any *in vivo* PK study, given potential low aqueous solubility of fluorinated tricyclic acridinediones.

---

## 4. Biochemical `IC50`/`Ki` Assay Protocol & Wet-Lab Validation Pitch

### Assay Setup (384-Well Format)
- **Enzyme:** Recombinant human MAO-B (microsomal / baculovirus-expressed; target `CHEMBL2039`, UniProt `P27338`), titrated to linear initial velocity (typically 5–15 µg/mL total membrane protein or 10–25 nM active enzyme).
- **Assay Buffer:** `50 mM` potassium phosphate (`pH 7.4`), `0.02%` Triton X-100 or Pluronic F-127 (suppresses colloid aggregation), final `1.0% (v/v)` DMSO.
- **Primary Readout & Substrate:**
  - **Primary (Direct Fluorometric — Preferred to Avoid HRP Coupling Artifacts):** **Kynuramine** at ~`Km` (`20–30 µM` for MAO-B), detecting 4-hydroxyquinoline product (`Ex 310 nm / Em 380 nm` after NaOH stop or continuous kinetic read).
  - **Orthogonal Confirmation:** **Amplex Red / HRP** coupled `H2O2` assay (`Ex 535 nm / Em 590 nm`) using MAO-B-selective substrate **benzylamine** (`50 µM`, near `Km`).
- **Dose-Response & Reversibility:**
  - 10-point, 3-fold serial dilution of `CHEMBL116731` (`30 µM` or max soluble concentration down to `1.5 nM`), technical triplicates (`n = 3` per concentration).
  - **Time-Dependence & Jump Dilution:** Compare `0 min` vs `30 min` pre-incubation at `37 °C` before substrate addition; follow up hits (`IC50 < 1 µM`) with 100× jump-dilution after 30 min pre-incubation at `10× IC50` to confirm reversible binding.
  - **Mechanistic `Ki` Matrix:** 6 inhibitor concentrations × 4 substrate concentrations (`0.25×` to `4× Km`) fitted globally to competitive, non-competitive, and mixed inhibition models.

### Controls, QC Thresholds & Reference Inhibitors
- **Reversible MAO-B Reference:** **Safinamide** (expected `IC50 ~0.08–0.10 µM`).
- **Irreversible MAO-B Reference (Time-Dependence Control):** **Selegiline** (`L-deprenyl`) or **rasagiline**.
- **Plate QC:** Vehicle (`1% DMSO`, 0% inhibition) vs saturating `10 µM` safinamide (100% inhibition); accept plate only if **`Z'-factor >= 0.70`** (hard floor `>= 0.50`) and control `CV < 10%`.

### Essential Counter-Screens
1. **Human MAO-A Selectivity:** Parallel kynuramine or serotonin-Amplex Red assay on recombinant human MAO-A with **clorgyline** (irreversible) and **moclobemide** (reversible) controls; require **>= 100-fold MAO-B/MAO-A selectivity** to mitigate tyramine pressor liability.
2. **Chromophore / Assay Interference Control:** Enzyme-free `1 µM H2O2` + Amplex Red/HRP spike and intrinsic fluorescence check at `Ex 310/Em 380 nm` and `Ex 535/Em 590 nm` across the compound dilution series.
3. **Aggregation & Solubility Check:** Dynamic light scattering (DLS) or `100 µM` turbidimetric kinetic solubility in assay buffer (`1% DMSO`) to rule out non-specific colloidal inhibition.

### Go / No-Go Wet-Lab Decision Gate
- **Proceed to Hit-to-Lead / PK:** Reversible human MAO-B `IC50 <= 500 nM`, `>= 50–100×` selectivity over MAO-A, clean enzyme-free interference control, and kinetic solubility `>= 10 µM` at `pH 7.4`.
- **Deprioritize:** `IC50 > 5 µM`, flat/steep Hill slope (`> 2.0`) driven by aggregation, or inability to source/synthesize within project timeline.