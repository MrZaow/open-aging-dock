# Tier 1 Primary Audit: Brimarafenib (CHEMBL5800160) vs. Soluble Epoxide Hydrolase (EPHX2 / sEH)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent geroprotective pulse dosing)

---

## 1. Target & Computational Docking Assessment
- **Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, `UniProt:P34913` — Bifunctional epoxide hydrolase 2).
- **Ligand:** **Brimarafenib** (`BGB-3245`, `CHEMBL5800160`, `PubChem CID:117807031`, `CAS 1643326-82-2`), MW `482.4 g/mol`, `XLogP = 2.6`, `4` rotatable bonds, `QED = 0.4836`.
- **In Silico Affinity & Stability:** Consensus docking score `-14.022 kcal/mol` (`conf1 = -14.174 kcal/mol`, `conf2 = -13.87 kcal/mol`) with `13` total contacts (`7` polar) involving catalytic/pocket residues `ASP335_A`, `TRP336_A`, `MET339_A`, `PHE267_A`, `THR360_A`, `GLN384_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, and `LEU499_A`. Molecular dynamics confirms `STABLE_BINDER` (`md_rmsd_mean_A = 0.942 Å`, `md_interaction_kcal = -55.84 kcal/mol`).
- **Structural Hypothesis:** Brimarafenib contains a disubstituted urea linker (`-NH-C(=O)-NH-`) bearing a `2,4,5-trifluorophenyl` substituent, a motif structurally compatible with EPHX2 catalytic-pocket hydrogen bonding (`ASP335_A`/`GLN384_A`), while remaining chemically distinct from curated EPHX2 inhibitors (`max_tanimoto = 0.2308`).

## 2. PubMed Novelty & ChEMBL Pharmacology
- **PubMed Novelty:** `pubmed_novelty: []` (0 PubMed records linking brimarafenib/`BGB-3245` to `EPHX2`/`sEH`). No experimental biochemical `IC50` or `Ki` against `CHEMBL2409` is reported in ChEMBL or peer-reviewed literature.
- **Known On-Target Pharmacology (ChEMBL):** `CHEMBL5800160` (`max_phase = 2.0`) has 2 curated nanomolar bioactivity records, both demonstrating potent MAPK/RAF kinase inhibition:
  - `CHEMBL1906` (RAF proto-oncogene serine/threonine-protein kinase / RAF1): `IC50 = 190.0 nM` (`pchembl_value = 6.72`).
  - `CHEMBL5145` (Serine/threonine-protein kinase B-raf / BRAF): `IC50 = 1200.0 nM` (`pchembl_value = 5.92`).
- **Selectivity Liability:** Any systemic exposure approaching sub-micromolar concentrations engages RAF1 (`IC50 = 190.0 nM`), causing systemic MAPK pathway suppression rather than selective sEH modulation.

## 3. Pharmacokinetics, Dosing & Commercial Status
- **Clinical Dosing & PK:** Evaluated orally in Phase 1a/1b (`NCT04249843`, AACR 2023 Abstract `CT031`) across `5–60 mg QD`, with MTD/RP2D established at `40 mg QD`. Median `Tmax` is `~2 h` with dose-proportional `Cmax` and `AUC0-8h` and a long terminal half-life supporting once-daily dosing.
- **PK Data Gaps:** `pubmed_pk_safety: []`. Quantitative human oral bioavailability (`%F`), plasma protein binding (`fu`), and absolute unbound human plasma `Cmax` (in `nM`/`uM`) are not publicly disclosed in indexed peer-reviewed publications or ChEMBL (`oral: False` metadata flag in ChEMBL despite oral clinical formulation), preventing rigorous unbound `Cmax / Ki` exposure-margin calculation.
- **CAS & Commercial Availability:** `CAS 1643326-82-2` is verified (`PubChem CID:117807031`). Brimarafenib is an **unapproved investigational oncology drug** available strictly as a research chemical (e.g., Selleckchem), with **no FDA/EMA approval and no OTC availability**.

## 4. Clinical Safety & Trial Termination Audit
- **All 3 Registered Trials Terminated:**
  - `NCT04249843` (Phase 1 monotherapy, MapKure, LLC): `TERMINATED` ("terminated by the sponsor for reasons unrelated to safety").
  - `NCT05580770` (Phase 1/2 + mirdametinib, SpringWorks Therapeutics, Inc.): `TERMINATED` (**"Lack of tolerability of BGB-3245 (Brimarafenib) when given in combination with Mirdametinib"**).
  - `NCT06194877` (Phase 1 + panitumumab, MapKure, LLC): `TERMINATED` ("Funding terminated due to business reasons").
- **Observed Toxicities:** Although ChEMBL lists `black_box_warning = 0` and `withdrawn_flag = False` (as an unapproved agent), Phase 1 dose-escalation identified dose-limiting toxicities (DLTs) at `10 mg`, `40 mg`, and `60 mg` QD and treatment-emergent adverse events including **rash, pyrexia, thrombocytopenia, and ALT elevations (hepatotoxicity signal)**, with `~12%` of patients requiring dose interruptions or reductions. No peer-reviewed hERG or carcinogenicity studies are published.

## 5. Audit Conclusion
Despite strong predicted binding (`-14.022 kcal/mol`, `0.942 Å` MD RMSD) and urea-scaffold plausibility for `EPHX2` (`UniProt:P34913`), **brimarafenib (`CHEMBL5800160`) is rejected (`REJECTED_CLINICAL_SAFETY`)**. Its potent primary RAF1 kinase inhibition (`IC50 = 190.0 nM`), Phase 1 DLTs (ALT elevations, thrombocytopenia, rash, pyrexia), undisclosed human `%F`/unbound `Cmax`, lack of regulatory approval, and complete termination of all clinical trials (`NCT04249843`, `NCT05580770` for lack of tolerability, `NCT06194877`) preclude safe repurposing for aging/sEH modulation.