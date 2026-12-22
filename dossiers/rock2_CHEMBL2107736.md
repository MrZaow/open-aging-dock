# Tier 1 Primary Scientific Audit: Beminafil (`CHEMBL2107736`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional conservative assignment; no confirmed clinical toxicity disqualifier, but chronic daily use is unsupported due to missing public human PK, unknown unbound `Cmax`, undisclosed Phase 2 outcomes, and primary PDE5 vasodilatory pharmacology)*
- **Target:** Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, `UniProt: O75116`)
- **Candidate:** Beminafil (`CHEMBL2107736`, PubChem `CID 9826522`, CAS `566906-50-1`, developmental code `EMD 221829` / ethanolamine salt)

Beminafil is a Phase 2 (`max_phase: 2.0`), unapproved (`first_approval: null`) Merck KGaA selective phosphodiesterase type 5 (PDE5A) inhibitor that scores favorably in consensus docking against ROCK2 (`-10.145 kcal/mol`) with low structural similarity to known ROCK2 ligands (`max_tanimoto: 0.3034`). However, public biochemical, pharmacokinetic, and clinical safety data are almost completely absent: ChEMBL contains **0 nM activity records** (`0` recorded mechanisms), PubMed returns **0 PMIDs** for beminafil/`EMD 221829`/`566906-50-1`, and ClinicalTrials.gov lists **0 studies**. Without biochemical ROCK2 `IC50`/`Ki` validation or human `%F`/`Cmax` data, target engagement at achievable clinical exposure cannot be established.

---

## 2. Docking & Structural Novelty Assessment
- **Consensus Docking Score:** `-10.145 kcal/mol` (`conf1_kcal: -10.211`, `conf2_kcal: -10.078`)
- **Interaction Profile:** `12` total contacts, `2` polar contacts involving ROCK2 (`UniProt: O75116`) ATP-binding/hinge and P-loop residues: `ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LYS121_A, MET169_A, LEU221_A, ASP232_A`.
- **MD Simulation Status:** `md_verdict: null` (`md_rmsd_mean_A: null`, `md_interaction_kcal: null`) — pose stability remains unverified by molecular dynamics.
- **Structural Novelty:** `max_tanimoto: 0.3034` against known ROCK2 actives, confirming a novel benzothieno[2,3-d]pyrimidine carboxylic acid scaffold relative to canonical ROCK2 inhibitors in ChEMBL (e.g., fasudil `CHEMBL38380`, ROCK2 `IC50 = 1900.0 nM`; Y-27632 `CHEMBL559147`, ROCK2 `IC50 = 700.0 nM`).
- **PubMed Novelty vs. Aging / ROCK2:** `0` PubMed citations linking beminafil (`EMD 221829`, `566906-50-1`) to ROCK2, senescence, or longevity.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Known Pharmacology:** WHO INN and patent literature identify beminafil (`EMD 221829`) as a selective **PDE5 (PDE5A)** inhibitor developed for vasodilation / smooth muscle relaxation (cardiovascular, erectile dysfunction, and pulmonary indications).
- **ChEMBL Bioactivity Records (`CHEMBL2107736`):**
  - `chembl_total_nM_records: 0`; `mechanisms: 0`.
  - Only **1** bioassay record exists in ChEMBL (`CHEMBL5441143`, document `CHEMBL5441142`, PubChem AID `2039313`): an organism-based phenotypic screen on *Schistosoma mansoni* (`CHEMBL612893`) schistosomula tested at `10 uM`, where beminafil was **Inactive / Not active**.
- **Off-Target & Kinase Selectivity Gap:** No public `IC50`, `Ki`, or `Kd` values exist for ROCK2 (`CHEMBL2973`), ROCK1, PDE5, hERG, or off-target kinase panels.

---

## 4. Human Oral Bioavailability (%F), PK & Exposure vs. Predicted Affinity
- **Physicochemical Properties (`CID 9826522` / `CHEMBL2107736`):**
  - Formula: `C25H24ClN3O3S` | MW: `482.01 g/mol`
  - Lipophilicity: `XLogP: 6.1` (PubChem) / `ALogP: 6.48` (ChEMBL; 1 Lipinski Ro5 violation)
  - `PSA: 84.34 Å²` | `HBD: 2` | `HBA: 6` | `RotatableBondCount: 6` | `Aromatic rings: 4` | `QED: 0.3277`
  - Contains a *trans*-cyclohexanecarboxylic acid moiety (formulated as an ethanolamine salt in `EMD 221829` to improve solubility/oral absorption).
- **Bioavailability (`%F`), First-Pass Metabolism & Unbound `Cmax`:**
  - **Unverified / Proprietary:** Despite reaching Phase 2 (`max_phase: 2.0`), **no human PK parameters (`%F`, oral dose, `Tmax`, `t1/2`, plasma protein binding `fu`, or total/unbound `Cmax`)** are published in PubMed, ClinicalTrials.gov (`0` studies), or ChEMBL (`dosed_ingredient: false`).
  - **Exposure Risk:** High lipophilicity (`ALogP = 6.48`) combined with a carboxylic acid group typically drives extensive plasma protein binding (`low fu`) and potential OATP/UGT/CYP hepatic clearance, meaning unbound plasma `Cmax` could be substantially lower than total plasma concentrations and insufficient to engage ROCK2 (`UniProt: O75116`) even if low-µM/sub-µM affinity were confirmed.

---

## 5. Clinical Safety, Commercial Status & Regimen Classification
- **Safety Flags:** `black_box_warning: 0` in ChEMBL. No published DILI, carcinogenicity, hERG inhibition, endocrine toxicity, or cytotoxicity data exist in PubMed/ChEMBL. It is a pharmaceutical INN candidate (`UNII: R3IOR5299G`, `CHEBI:752830`, `DTXSID60870367`), not an industrial/non-drug chemical.
- **Unresolved Safety Risks:** Phase 2 discontinuation/non-progression reasons and Phase 1/2 adverse event datasets remain unpublished. Primary PDE5 inhibition carries vasodilatory/hypotensive liabilities (especially with nitrates), and `ALogP > 6` with `4` aromatic rings warrants hERG and hepatotoxicity counter-screening before chronic dosing.
- **CAS & Commercial/OTC Availability:** CAS `566906-50-1` verified (`PubChem CID 9826522`). **Not approved and not available OTC** (`first_approval: null`, no ATC classification); accessible only as a research chemical (`EMD 221829`).
- **Regimen Fit Justification:** Classified provisionally as `INTERMITTENT_PULSE_ONLY` rather than `CHRONIC_DAILY_CANDIDATE` (because chronic daily safety, hERG/DILI clearance, and unbound PK are completely undocumented) and not `REJECTED_CLINICAL_SAFETY` (no confirmed toxic/black-box/industrial disqualifier).

---

## 6. Recommended Next Validation Steps
1. Run molecular dynamics (`MD`) on the `CHEMBL2107736`–`CHEMBL2973` (`UniProt: O75116`) complex to test pose stability around `LYS121_A`, `MET169_A`, and `ASP232_A`.
2. Measure biochemical `IC50`/`Ki` against recombinant human ROCK2 (`UniProt: O75116`), ROCK1, and PDE5A, plus a hERG/kinase selectivity panel.
3. Obtain in vitro hepatocyte clearance, Caco-2 permeability, and plasma protein binding (`fu`) to model achievable unbound `Cmax` vs. measured ROCK2 `IC50`.