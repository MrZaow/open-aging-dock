# Tier 1 Primary Audit: LY-2940094 (`CHEMBL3304244`) on Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Verdict
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit**: `CHRONIC_DAILY_CANDIDATE` *(clinical safety/PK support 40 mg once-daily oral dosing for 8 weeks, though investigational non-OTC status and severe primary-target NOPR confounding require wet-lab EPHX2 validation before repurposing)*
- **Compound**: **LY-2940094** (synonym: **BTRX-246040**), `CHEMBL3304244`, PubChem `CID: 52914971`, CAS `1307245-86-8` (MW `481.0` g/mol, `XLogP = 3.1`, `4` rotatable bonds, `QED = 0.5995`).
- **Target**: Human bifunctional/soluble epoxide hydrolase (**sEH / EPHX2**), `CHEMBL2409`, UniProt `P34913` (`HYES_HUMAN`).

---

## 2. Target Novelty & Structural Docking Assessment
- **Literature Novelty**: A PubMed search for `(LY2940094 OR BTRX-246040 OR nociceptin) AND ("epoxide hydrolase" OR EPHX2 OR sEH)` returned **0 publications** (`PMID` count = 0 across 16 total `LY2940094` papers). ChEMBL contains **0 nM activity records** linking `CHEMBL3304244` to `CHEMBL2409`. Thus, EPHX2 inhibition by LY-2940094 is an entirely novel repurposing hypothesis.
- **Structural Scaffold & Binding Mode**:
  - `max_tanimoto = 0.1515` relative to known EPHX2 ligands, indicating a distinct thienospiro-piperidine-pyrazole-pyridinemethanol chemotype unrelated to canonical urea/amide sEH transition-state mimetics.
  - Consensus docking affinity is strong (**`-11.143 kcal/mol`**; `conf1 = -11.486 kcal/mol`, `conf2 = -10.800 kcal/mol`) with `12` total contacts and `8` polar contacts.
  - Docked residues (`ASP335_A`, `TYR383_A`, `PHE387_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, `ASP496_A`, `PHE497_A`, `LEU499_A`, `TRP525_A`) map directly into the verified C-terminal epoxide hydrolase catalytic pocket of UniProt `P34913` (catalytic nucleophile `ASP335` and substrate/oxyanion-stabilizing `TYR383`).
  - **Gap**: Molecular dynamics validation has not yet been performed (`md_verdict = null`).

---

## 3. Known Pharmacology & Off-Target Risk (ChEMBL / PubMed)
- **Primary Clinical Mechanism**: `CHEMBL3304244` is a Phase 2 potent, selective, centrally penetrant **nociceptin/orphanin FQ peptide (NOP / OPRL1) receptor antagonist** (`CHEMBL2014`; `PMID:26659925`, `PMID:28097008`, `PMID:31937563`), showing high selectivity over classical mu/delta/kappa opioid receptors.
- **NOPR-Independent Off-Target Precedent**: Recent work (`PMID:39004556`, 2024) demonstrated that LY-2940094 promotes oligodendrocyte differentiation and remyelination via an **NOPR-independent** mechanism (modulating `ID4` and `Myrf`), confirming that LY-2940094 engages non-NOP biological targets at pharmacologically relevant exposures.
- **Potency Sink / Selectivity Constraint**: In human `[11C]NOP-1A` PET studies (`PMID:27353045`), LY-2940094 achieves 50% central NOP receptor occupancy at a total plasma `EC50` of **`2.94–3.46 ng/mL` (`6.1–7.2 nM`)**, and `40 mg` QD sustains `>80%` brain NOP occupancy. Consequently, any EPHX2-directed dose in humans will co-induce near-complete central NOP blockade unless LY-2940094 exhibits sub-nanomolar/low-nanomolar EPHX2 `IC50` allowing sub-therapeutic dosing.

---

## 4. Human Pharmacokinetics, Bioavailability & Exposure vs. Target Engagement
- **Oral Absorption & Clinical PK (`PMID:27353045`)**: Orally bioavailable in humans with rapid, dose-proportional systemic exposure (`Tmax = 2–6 h` after a `1–2 h` absorption lag) over `4–40 mg` single oral doses.
- **Human Plasma Cmax & Trough (`MW = 481.0` g/mol)**:
  - At `4–40 mg` PO, mean peak plasma concentrations (`Cmax`) are **`7.93–102 ng/mL`** (**`16.5–212 nM` total**).
  - At `24 h` post-dose, plasma levels are **`1.17–14.1 ng/mL`** (**`2.4–29.3 nM` total**), supporting once-daily dosing.
- **PK Gaps**: Exact human absolute oral bioavailability (`%F`) and human plasma protein binding (`fu`) are not disclosed in indexed ChEMBL or PubMed records (`XLogP = 3.1` lipophilic amine implies substantial plasma protein binding, likely placing unbound `Cmax` at `40 mg` in the ~`2–20 nM` range if `fu ~ 0.01–0.10`). Without an experimental EPHX2 `IC50`/`Ki` and measured `fu`, target coverage cannot be confirmed.

---

## 5. Clinical Safety & Commercial Availability
- **Clinical Trial History (ClinicalTrials.gov)**: Five registered studies—four completed (`NCT01404091` Phase 1 PET RO; `NCT01263236` Phase 1 MDD; `NCT01724112` Phase 2 MDD; `NCT01798303` Phase 2 Alcohol Dependence) and one withdrawn (`NCT06786637` Phase 2 Stress/MDD).
- **Human Safety & Tolerability**:
  - In healthy subjects (`4–40 mg`, `PMID:27353045`) and an 8-week Phase 2 RCT in 88 alcohol-dependent patients (`40 mg/day` PO vs. placebo, `PMID:27435979`), LY-2940094 was well tolerated with **no serious adverse events (SAEs)** and **no clinically significant laboratory or vital-sign abnormalities** (gamma-glutamyl transferase decreased vs. placebo).
  - Treatment-emergent adverse events (`>=5%`) in `PMID:27435979` were **insomnia, vomiting, and anxiety**.
  - Preclinical safety profiling (`PMID:28097008`) showed no cognitive, locomotor, or rotarod motor impairment. No DILI, black-box warning, or carcinogenic flags are reported, though specific hERG `IC50` values are not publicly itemized in ChEMBL/PubMed.
- **Availability**: CAS `1307245-86-8` is an **investigational Phase 2 drug** (not FDA/EMA-approved, not OTC), commercially available only as a laboratory research reagent (e.g., MedChemExpress, ProbeChem).

---

## 6. Recommended Next Tier Actions
1. **Biochemical validation**: Measure human recombinant EPHX2 (`P34913`) `IC50` / `Ki` (e.g., PHOME/t-DPPO fluorometric hydrolase assay) to determine whether affinity is `< 20 nM` (compatible with `40 mg` plasma `Cmax` `212 nM` total).
2. **MD simulation**: Run explicit-solvent MD on the docked `EPHX2` (`P34913`) catalytic pocket pose (`ASP335`/`TYR383`/`ASP496`) to verify ligand stability (`md_rmsd_mean_A`).
3. **PK/Selectivity deconvolution**: Obtain human `fu` and evaluate whether EPHX2 engagement is achievable below the `6–7 nM` plasma `EC50` for central NOPR (`CHEMBL2014`) blockade.