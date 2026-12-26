<!-- task_key=synthesis_dossier:ephx2_CHEMBL117669 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab & Synthesis Dossier: `ephx2_CHEMBL117669`

## 1. Candidate Identity & Verified Chemical Sourcing
- **Candidate ID / ChEMBL ID:** `ephx2_CHEMBL117669` / `CHEMBL117669`
- **Cross-References:** PubChem CID `44343631`; BindingDB `BDBM50148364`; InChIKey `LVOGMNHMHJMCPC-AATRIKPKSA-N`
- **IUPAC Name:** `2-[(E)-4-[4-[[3-(trifluoromethyl)phenyl]methoxy]phenyl]but-3-en-2-yl]-1,2,4-oxadiazolidine-3,5-dione`
- **Canonical SMILES:** `CC(/C=C/c1ccc(OCc2cccc(C(F)(F)F)c2)cc1)n1oc(=O)[nH]c1=O`
- **Physicochemical Profile (ChEMBL / PubChem):** Formula `C20H17F3N2O4`; MW `406.36` g/mol (`406.4`); ALogP `4.00` (XLogP `4.6`); TPSA `77.23` Å²; HBD `1`; HBA `5`; Rotatable Bonds `6`; Lipinski Ro5 violations `0`; QED `0.67`; ChEMBL `chirality: -1` (racemic/unspecified stereocenter at the allylic methine).
- **CAS & <= 1-Week Commercial Vendor Audit:**
  - **CAS Registry Number:** **Not assigned / not indexed** in PubChem (`pubchem_cas: []`) or ChEMBL (`cross_references: []`).
  - **Catalog Availability:** PubChem CID `44343631` contains **no `Chemical Vendors` section**, and InChIKey/name searches across MedChemExpress, Selleckchem, Cayman Chemical, and Sigma-Aldrich returned **no off-the-shelf catalog listings**.
  - **Sourcing Recommendation:** Despite the queue tag `phase: "Catalog"`, `CHEMBL117669` is **not commercially stocked for <= 1-week delivery**. Acquisition requires **custom synthesis** (~3–6 weeks lead time, following the Wyeth oxadiazolidinedione route in Gopalsamy et al., *Bioorg. Med. Chem. Lett.* 2004, 14(13), 3477–3480; `PMID: 15177456`, DOI `10.1016/j.bmcl.2004.04.058`, `CHEMBL1147467`), paired with chiral SFC/HPLC resolution if enantiopure material is needed after primary racemate validation.

---

## 2. Clinical PK, Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility
- **Development Status & Prior Bioactivity:** `CHEMBL117669` is an **untested preclinical tool/literature compound** (`max_phase: null`, `availability_type: -1` in ChEMBL, `clinical_trials_count: 0`, zero PubMed PK/safety records). Its sole ChEMBL bioactivity record (`CHEMBL812494`, `PMID: 15177456`) reports `IC50 = 5,800 nM` (`5.8 µM`, `pChEMBL = 5.24`) against human tissue-type plasminogen activator (`CHEMBL1873`) from a PAI-1 inhibitor series. **No experimental EPHX2/sEH $\text{IC}_{50}$, plasma protein binding ($f_{u,p}$), or in vivo PK / $C_{\max}$ data exist.**
- **Translational Potency & Exposure Benchmarks:**
  - **Docking vs. Stability Gap:** Virtual docking yielded a strong consensus score (`-11.181 kcal/mol`), but molecular dynamics validation is uncompleted (`md_verdict: null`, `md_rmsd_mean_A: null`).
  - **Clinical sEH Reference Bar:** Validated clinical sEH inhibitors achieve sub-nanomolar to low-nanomolar potency and high sustained unbound coverage:
    - **GSK2256294:** Recombinant human sEH $\text{IC}_{50} \approx 27\text{ pM}$ (`0.027 nM`; cellular $\text{IC}_{50} \approx 0.66\text{ nM}$), human elimination $t_{1/2} = 25\text{–}43\text{ h}$, achieving ~99.8% target inhibition at a 20 mg QD oral dose.
    - **EC5026:** Human sEH $\text{IC}_{50} \approx 19\text{ nM}$ (assay-dependent), advanced through Phase 1a/1b SAD/MAD trials.
    - **AUDA (tool reference):** Human sEH $\text{IC}_{50} \approx 12\text{–}69\text{ nM}$.
- **PK Liability & Regimen Assessment (Chronic vs. Pulse):**
  - **Free-Fraction Risk:** With `ALogP = 4.00` (`XLogP = 4.6`) and an acidic 1,2,4-oxadiazolidine-3,5-dione ring, `CHEMBL117669` is expected to exhibit high plasma protein binding (low $f_{u,p}$), requiring potent sub-100 nM intrinsic $\text{IC}_{50}$ to maintain unbound $C_{\max} > \text{IC}_{50,u}$ at feasible oral doses.
  - **Chemical/Metabolic Watchouts:** Potential CYP oxidation at the allylic methyl/alkene and benzylic ether, plus hydrolytic ring opening of the oxadiazolidinedione.
  - **Regimen Decision:** Chronic once-daily dosing is standard for sEH biology (to sustain endogenous EpFA/EET levels), but **no dosing regimen can be justified yet** until wet-lab human sEH $\text{IC}_{50}$, microsomal $t_{1/2}$, and $f_{u,p}$ are measured. If potency is weak (`IC50 > 500 nM`) or off-target PAI-1/tPA activity (`5.8 µM`) overlaps, scaffold morphing (replacing the oxadiazolidinedione with a classic sEH urea/amide pharmacophore) should precede any in vivo study.

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Wet-Lab Validation Protocol
### Assay Design (C-terminal Epoxide Hydrolase Activity)
- **Enzyme:** Recombinant human soluble epoxide hydrolase (hsEH / EPHX2).
- **Substrate:** **PHOME** (`(3-phenyl-oxiranyl)-acetic acid cyano-(6-methoxy-naphthalen-2-yl)-methyl ester`); epoxide hydrolysis triggers intramolecular cyclization and cyanohydrin decomposition to fluorescent 6-methoxy-2-naphthaldehyde.
- **Buffer & Format:** 96- or 384-well black plates (Cayman Chemical sEH Inhibitor Screening Assay Kit format); Bis-Tris HCl or sodium phosphate buffer (pH 7.0–7.4) with `0.1 mg/mL` BSA and `<= 1%` final DMSO.
- **Dose-Response Setup:** 10-point, 3-fold serial dilution of `CHEMBL117669` (`100 µM` down to `~5 nM`; repeat at `10 µM`–`0.5 nM` if tight-binding is observed), pre-incubated with hsEH for 10–15 min before PHOME addition; fluorescence read at **Ex `330 nm` / Em `465 nm`**.
- **Reference Inhibitors & QC:**
  - **Positive Control:** **AUDA** (`300 nM` for 100% inhibition window; expected $\text{IC}_{50} \approx 12\text{–}69\text{ nM}$) plus kit control inhibitor (benchmark $\text{IC}_{50} \approx 3.9\text{ nM}$) and **TPPU** or **GSK2256294** (`IC50 ≈ 0.027 nM`) as the translational potency benchmark.
  - **Z'-Factor Benchmark:** Cayman PHOME assay achieves **`Z' = 0.88`** (32 replicates vehicle vs. 300 nM AUDA); require `Z' >= 0.50` per plate.
- **$K_i$ & Mechanism Confirmation (if $\text{IC}_{50} \le 1\ \mu\text{M}$):**
  - Measure apparent $\text{IC}_{50}$ across 3 PHOME concentrations (`0.5x`, `1x`, `4x` $K_m$) to derive $K_i$ (Cheng-Prusoff / Morrison tight-binding fit) and run a 100-fold jump-dilution reversibility check.
- **Essential Counter-Screens & Go/No-Go Gate:**
  1. **Detergent Aggregation Check:** Compare $\text{IC}_{50}$ +/- `0.01% Triton X-100` (critical at `XLogP 4.6`) plus compound-only fluorescence/quenching blanks at `330/465 nm`.
  2. **Fibrinolytic Off-Target Check:** Human tPA (`CHEMBL1873`, prior `IC50 = 5.8 µM`) and PAI-1 panel to verify selectivity.
  3. **Gate:** Advance to MD stability (`md_verdict`), chiral resolution, and Tier-1 ADME (`solubility`, `HLM/MLM`, `PPB`) only if hsEH $\text{IC}_{50} < 1\ \mu\text{M}$ (target `< 100 nM`), detergent-insensitive, and `>= 10x` selective over tPA/PAI-1.