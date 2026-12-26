<!-- task_key=synthesis_dossier:15pgdh_CHEMBL18546 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis & Wet-Lab Dossier: `15pgdh_CHEMBL18546`

## 1. Candidate Identity & Computational Profile
- **Candidate / Target:** `CHEMBL18546` (`15pgdh_CHEMBL18546`) against **15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)**
- **PubChem CID:** `13163170` | **InChIKey:** `DZOOMZBMCVCDDF-UHFFFAOYSA-N`
- **IUPAC Name:** `2-oxo-N-phenyl-1H-quinoline-3-carboxamide`
- **SMILES (Task / Lactim):** `O=C(Nc1ccccc1)c1cc2ccccc2nc1O`
- **SMILES (PubChem / Keto tautomer):** `C1=CC=C(C=C1)NC(=O)C2=CC3=CC=CC=C3NC2=O`
- **Physicochemical Properties (PubChem):** MW `264.28 g/mol`, XLogP `2.4`, TPSA `58.2 Å²`, HBD `2`, HBA `2`, Rotatable Bonds `2` (Lipinski/Veber compliant, fragment-like lead scaffold)
- **In Silico Docking & MD Summary:** Consensus docking `-9.872 kcal/mol`; MD verdict **`STABLE_BINDER`** (`md_rmsd_mean_A = 1.261 Å`)

---

## 2. CAS Verification & Commercial Sourcing (<= 1 Week Gate)
- **CAS Status:** **Unassigned / Not Verified in Public Registries.** `pubchem_cas` is empty (`[]`), PubChem PUG-View `Chemical Vendors` returns `404 (PUGVIEW.NotFound)`, NCI/CADD Chemical Identifier Resolver returns `404` for CAS lookup, and ChEMBL `CHEMBL18546` carries no `pref_name`, `molecule_synonyms`, or `cross_references`.
- **Cross-Database Mapping (UniChem):** Mapped only to ChEMBL (`CHEMBL18546`), PubChem (`CID 13163170`), and SureChEMBL (`30395353`, `6168742`). No verified off-the-shelf catalog SKU or <= 1 week in-stock listing was found at MedChemExpress, Selleckchem, Cayman Chemical, or Sigma-Aldrich.
- **Sourcing Recommendation:**
  1. **Aggregator check first:** Query `DZOOMZBMCVCDDF-UHFFFAOYSA-N` directly in **MolPort**, **eMolecules**, or **EnamineStore** to verify whether a screening-library vial (1–10 mg) is stocked for <= 1 week dispatch.
  2. **Fallback 1-step synthesis (2–4 weeks):** If unstocked, order custom/on-demand synthesis via straightforward amide coupling of **2-oxo-1,2-dihydroquinoline-3-carboxylic acid** with **aniline** (HATU/EDC or SOCl₂), which is a single-step literature route (des-hydroxy/N-demethylated linomide analogue reported in *Bioorg. Med. Chem. Lett.* 2003, 13(6):1187–1189; `PMID 12643940`, `CHEMBL1136663`).

---

## 3. Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility
- **Clinical & PK Data Availability:** **None (`clinical_trials_count = 0`, `max_phase = null`, `pubmed_pk_safety = []`).** No human or animal PK, oral bioavailability ($F$), clearance, plasma protein binding ($f_{u,p}$), or unbound $C_{\max}$ data exist for `CHEMBL18546`.
- **Existing Bioactivity Baseline (ChEMBL):** Only 1 source paper (`CHEMBL1136663`, `PMID 12643940`) reports phenotypic anti-angiogenic/cellular testing:
  - **HUVEC proliferation:** `IC50 = 22260.0 nM` (`22.26 µM`, `pchembl_value = 4.65`, assay `CHEMBL691555`)
  - **PC-3 prostate cancer cells:** `IC50 > 100000.0 nM` (`> 100 µM`, assay `CHEMBL764512`)
  - **CAM angiogenesis:** `ED50 > 100.0 µg/embryo` (assay `CHEMBL661573`)
- **Feasibility Assessment (Chronic vs. Pulse Regimen):**
  - Because **no biochemical 15-PGDH $\text{IC}_{50}$** and **no PK/$f_{u,p}$ data** exist yet, unbound $C_{\max} / \text{IC}_{50}$ coverage cannot be computed prior to wet-lab validation.
  - **Translational target benchmark:** For a pulse regenerative regimen (short-term transient 15-PGDH inhibition to elevate local $\text{PGE}_2$ without chronic pathway suppression), biochemical 15-PGDH $\text{IC}_{50}$ should be `< 100 nM` (ideally low-nM) with `> 100-fold` window over the observed `22.26 µM` HUVEC antiproliferative cytotoxicity.

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch
- **Assay Format:** 384-well low-volume fluorescence kinetic/endpoint assay monitoring recombinant human **15-PGDH** oxidation of **$\text{PGE}_2$** to 15-keto-$\text{PGE}_2$ coupled to **$\text{NAD}^+$ -> $\text{NADH}$** reduction (direct NADH fluorescence Ex 340 nm / Em 460 nm, or diaphorase/resazurin coupled readout if optical interference occurs).
- **Reagents & Buffer:**
  - **Enzyme:** Recombinant human 15-PGDH (low nM/pM titrated to linear initial velocity; ensure $[E] \ll K_i$ or apply Morrison tight-binding fit).
  - **Substrate & Cofactor:** $\text{PGE}_2$ (~7 µM, near $K_m$) + $\text{NAD}^+$ (saturating / near-$K_m$ in Tris-HCl or potassium phosphate pH 7.4–7.5, supplemented with DTT to protect catalytic cysteines and `0.01%` Tween-20 or Triton X-100 to suppress colloidal aggregation; final DMSO `<= 1%`).
  - **Dose-Response:** 10-point 3-fold dilution series of `CHEMBL18546` (`100 µM` down to `5 nM`, technical triplicates).
- **Reference Control & QC:**
  - **Positive Reference Inhibitor:** **SW033291** (tight-binding 15-PGDH inhibitor, reported $K_i \approx 0.1\text{ nM}$, analyzed via Morrison equation) and/or **ML-148** (assay kit control).
  - **Assay QC:** Plate **Z'-factor >= 0.7** (acceptable >= 0.5) using uninhibited enzyme+substrate ($\mu_{c+}$) vs. enzyme-free blank or saturating SW033291 ($\mu_{c-}$).
- **Essential Counter-Screens & Go/No-Go Pitch:**
  1. **Quinolinone optical-interference blank:** Compound + NADH + buffer (no enzyme) to rule out fluorescence quenching/autofluorescence at 340/460 nm (if present, switch to LC-MS/MS `15-keto-PGE2` readout).
  2. **Detergent sensitivity (+/- 0.01% Triton X-100):** Rule out non-specific colloidal aggregation.
  3. **Selectivity & Cytotoxicity:** Counter-screen against an unrelated $\text{NAD}^+$-dependent dehydrogenase (e.g., GAPDH/LDH) and confirm `15-PGDH IC50 << 22.26 µM` (HUVEC baseline). **Go gate:** $\text{IC}_{50} < 1\text{ µM}$ (`Z' >= 0.7`) advances to SAR optimization & hepatocyte/PPB ADME; $\text{IC}_{50} > 10\text{ µM}$ triggers deprioritization.