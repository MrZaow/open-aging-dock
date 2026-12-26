<!-- task_key=red_team_audit:nlrp3_BROAD_02802 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: MK-0557 (`nlrp3_BROAD_02802`) vs NLRP3 (`CHEMBL1741208`)

**Verdict: `NEEDS_COUNTER_SCREEN`** *(upgrades `UNCERTAIN_NEEDS_DATA` with verified ChEMBL PK/CSF, EUbOPEN off-target data, human PET RO math, pharmacophore mismatch, and IRAK4/C5aR1 confounders)*

## 1. Challenge to Prior Verdict & Key Corrections

`prior_reason` noted 0 NLRP3 PubMed hits and missing human `%F`/`Cmax,u`/NLRP3 `IC50` data. Multi-source verification refines this without revealing a clinical-safety or PK kill-shot:
- **Added strengths:** Rodent ADME/CSF PK (`CHEMBL1152582`, `PMID:19720539`), rat DIO unbound-brain ratio (`CHEMBL2016500`, `PMID:22445286`), 44-target PDSP + 13-target PRESTO-Tango panels, expired IP (`WO2001014376`), and human `[11C]MK-0233` PET engagement (`>=90%` NPY5R RO at 24 h on 1 mg QD; `PMID:17011500`).
- **New red-team risks:** (1) Neutral spiro-lactone lacks `MCC950`'s anionic sulfonylurea warhead (`HBD=1`, `max_tanimoto=0.1698`); (2) **IRAK4** ML/MD hit (`PMID:42793211`) and **C5aR1** antagonism (49.5% @ 10 uM, `CHEMBL5209801`) confound LPS-primed IL-1beta assays; (3) NPY5R (`Ki=1.6 nM`) saturates at `Cu,brain ~12-14 nM`, creating a tight ceiling for chronic dosing.

## 2. Compound Identity & Benchmark Comparison

| Property | MK-0557 (`CHEMBL595573`) | MCC950 (`CHEMBL3183703`) |
| :--- | :--- | :--- |
| IDs | CAS `328232-95-7`; CID `11491176`; `DB12168`; UNII `HVE36P8422` | `CP-456773` / `CRID3` |
| Formula / MW | `C22H19FN4O3` / `406.42` Da (30 HA) | `C20H24N2O5S` / `404.49` Da (28 HA) |
| ALogP / LogD7.4 | `3.60` / `3.2` (`CHEMBL1152582`) | `2.99` / acidic |
| TPSA / HBD / HBA | `86.11 A^2` / `1` / `6` | `108.64 A^2` / `3` / `5` |
| RotB / QED / Ro5 | `3` / `0.67` / 0 viol. | `4` / `0.73` / 0 viol. |
| Charge (pH 7.4) | **0 (neutral)** | **-1 (sulfonylurea anion)** |
| Target / Potency | NPY5R `CHEMBL4561` (`IC50 1.3 nM`, `Ki 1.6 nM`); **NLRP3: ND** | NLRP3 `CHEMBL1741208` (`Q96P20`): **`5-8 nM`** IL-1b `IC50` (`CHEMBL4184214`, `PMID:29338910`) |

**Stereo QC:** Input SMILES (`[C@]2... [C@@H]`) vs ChEMBL (`[C@]2... [C@H]`, InChIKey `RMYZIRFUCOMQRH-CAJLXGCNSA-N`). Confirm certified `trans` isomer by LC-MS/NMR before assay.

## 3. Novelty & Patent / FTO Status

- **ChEMBL (`CHEMBL1741208`, UniProt `Q96P20`):** 0 entries for `CHEMBL595573` (139 target records at `pChEMBL>=8`).
- **PubMed / EuropePMC:** 0 direct PubMed NLRP3 hits. EuropePMC returned 45 MK-0557 records and 3 co-occurrences with NLRP3 terms: `PMID:42793211` (`DOI:10.3390/cimb48090855`, 2026) computationally nominates `DB12168` (MK-0557) as a **putative IRAK4 inhibitor** (TLR/IL-1R Signal-1 priming upstream of NLRP3; unvalidated experimentally); `PMID:43061288` (2026) and `PMID:35552683` (2022) are incidental review mentions.
- **IP / FTO:** Banyu's primary patent **`WO2001014376`** (pub. 2001-03-01; JP priorities 1999-08-20, 2000-05-10) is **expired** past its 20-yr term, with no FDA approval or Orange Book exclusivity. Clean composition-of-matter FTO; method-of-use IP potentially fileable if NLRP3 potency passes gate.

## 4. Structural Audit of NLRP3 Docking & MD

Contact residues (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, MET661_A, PHE575_A, THR439_A, TYR443_A`) define the **canonical MCC950 NACHT allosteric pocket** (`PDB 7ALV` X-ray 2.84 A, 2021; `PDB 7PZC` cryo-EM 3.9 A, 2022; `PDB 8WSM` X-ray 2.7 A, 2023; `PDB 8RI2` X-ray 2.8 A, 2024).

- **False-positive risk (`-10.189 kcal/mol`, MD `RMSD 0.907 A`, `-37.42 kcal/mol`):** Nanomolar ligands anchor an anionic sulfonylurea/acylsulfamide oxygen pair to `ARG578` and the Walker A `ALA227/ALA228` NH dipole. MK-0557 has only neutral acceptors (`HBD=1`). Rigid packing of its spiro-furo[3,4-c]pyridine + 1-(2-fluorophenyl)pyrazole into `ILE411/TYR443/PHE575/LEU628/MET661` (3 RotB) can inflate empirical docking/MM-GBSA and suppress short-MD RMSD while hiding `ARG578` desolvation penalties.
- **Chemical alert:** The aza-phthalide **spiro-gamma-lactone** resists rat hepatocyte clearance, but non-enzymatic ring opening should be checked by LC-MS in pH 7.4 assay buffers (and consider gut-microbiota stability screening, cf. `PMID:40181149`, unverified specifically for MK-0557).
- **Counter-point:** Matched MW/volume (406 vs 404 Da) and non-sulfonylurea precedent (`PDB 8WSM`) justify testing rather than blind rejection.

## 5. Quantitative PK & Free-Concentration Math

Human `%F`, `Cmax`, `AUC`, `t1/2`, and `fu,p` remain **unpublished** (0/5 CT.gov trials post results). Preclinical PK plus human PET RO bound unbound exposure:

| Matrix / Species | Dose | Exposure / Metric | Interpretation | Source |
| :--- | :--- | :--- | :--- | :--- |
| Rat hepatocytes | In vitro | `CL=9.0 mL/min/kg` | Low hepatic extraction (~13-16% QH) | `CHEMBL1152582` |
| LLC-PK1 MDR1 | In vitro, 3 h | B->A/A->B `1.05` (h), `1.74` (m) | No active P-gp efflux (`Kp,uu~1`) | `CHEMBL1152582` |
| Rat plasma / brain / CSF | 10 mg/kg PO, 2 h | Plasma `1.59 uM` (`646.2 ng/mL`); brain `2.15 nmol/g`; **CSF `0.152 uM`** | `Kp,brain=1.35`; `C_CSF/Cp=0.0956` -> est. `fu,p ~9.6%` | `CHEMBL1152582` |
| Rat DIO steady-state | 5 mg/kg BID | `Cu,brain / Ki(hNPY5R) = 20.0` | **`Cu,brain ~32 nM`** (`Ki=1.6 nM`) | `CHEMBL2016500` |
| Mouse ex vivo Y5 RO | PO | Plasma `10-20 ng/mL` (`24.6-49.2 nM`) | Active ~`2.4-4.7 nM` unbound (est.) | `CHEMBL1152582` |
| **Human `[11C]MK-0233` PET** | **1 mg QD (24 h)** | **`>=90%` brain NPY5R RO** | `Cu,brain,24h >= 11.7-14.4 nM` | `PMID:17011500` |
| Human linear extrap.* | 10 mg QD (`NCT00482430`) | Est. trough `Cu,brain ~117-144 nM`* | *Assumes dose-proportional PK | Extrapolated |

**Langmuir floor (`Ki = 1.3-1.6 nM`):** `RO = Cu,brain / (Cu,brain + Ki) >= 0.90 => Cu,brain >= 9*Ki = 11.7–14.4 nM` (if `fu,p ~0.096`, total plasma trough ~`122-150 nM`, `50-61 ng/mL` — unverified).

| Hypothetical NLRP3 `IC50,u` | Ratio @ 1 mg Trough (`14.4 nM`) | Ratio @ 10 mg Trough* (`144 nM`) | Ratio @ Rat CSF (`152 nM`) | Feasibility |
| :--- | :--- | :--- | :--- | :--- |
| **10 nM** (MCC950-like) | **1.44x** | **14.4x** | **15.2x** | Viable @ 1 mg QD |
| **100 nM** | 0.14x | **1.44x** | **1.52x** | Needs >=10 mg QD |
| **1 uM** | **0.014x** | 0.144x | 0.152x | Unachievable w/o >50-100 mg |
| **10 uM** | 0.0014x | 0.014x | 0.015x | Dead (DRD3/C5aR1 first) |

## 6. Off-Target Selectivity & Clinical Safety

- **Primary & GPCR panels:** `>7,500x` selective over Y1/Y2/Y4/mY6 (vendor data). PDSP 44-target panel (`CHEMBL5442219`/`5442175`, 10 uM): clean on 43/44 (`<25%` inhib: HTR2A 22.2%, HTR2B 17.5%, DRD2 10.1%, HRH1 7.8%, muscarinic/adrenergic/opioid/SERT/DAT/NET/SIGMAR1); sole hit **`DRD3` (`CHEMBL234`) `Ki=3,566.15 nM`** (`248x` margin vs 1 mg trough; `24.8x` vs 10 mg). PRESTO-Tango (`CHEMBL5209801`, 10 uM): clean 12/13; **`C5AR1` (`CHEMBL2373`) 49.53% inhib** (single plate; agonist 33% max). DNA glycosylases (`CHEMBL5665443`): clean (10 targets).
- **HTS QC flags:** ER-phagy (`CHEMBL5724696`, `PMID:37558952`) shows a flat **114.2-114.5%** spike across **0.5, 2, 10 uM solely at 60 h** (general autophagy `-12.6%` to `+13.3%`) — probable batch/plate artifact. Incucyte HEK-293T (`CHEMBL4689842`) had DMSO control `GR=0.0` at 24 h (uninformative; measure LDH/CellTiter-Glo directly).
- **5 completed trials (`hasResults=false`):** `NCT00092859` (Ph3, N=1,500, 2 yr), `NCT00092872` (Ph3, N=359, 1 yr post-VLCD; `PMID:17426325`: +1.5 vs +3.1 kg regain, p=0.014), `NCT00533481` (Ph2, N=497, 24 wk; `PMID:17712121`), `NCT00533598` (Ph2, 0.2-25 mg, `PMID:17011500`), `NCT00482430` (Ph2, N=50, schizophrenia, 10 mg, unpublished).
- **Chronic vs pulse safety / BBB:** Ph3 trials show **good 1-2 yr tolerability at 1 mg QD**, no ALT/AST/DILI, QTc, or rimonabant-like psychiatric signal; 0 ChEMBL drug warnings. Secondary vendor profile cites clean hERG `<=1 uM`, though primary patch-clamp `IC50` is unindexed. **On-target caveat:** NPY5R antagonism blocks endogenous anticonvulsant/bone-regulatory NPY tone; 100% CNS saturation (via `Kp,brain=1.35`, MDR1 ER `1.05`) helps CNS neuroinflammation *if* NLRP3 is nM, but raises theoretical seizure-threshold/skeletal cautions in chronic elderly dosing (pulse dosing safer if potent).

## 7. Formulation / Delivery

Not PK/permeability-limited: `LogD7.4 3.2`, `TPSA 86.1 A^2`, low hepatocyte CL (`9.0`), MDR1 ER `1.05` support standard oral IR dosing (`1-10 mg QD`). If peripheral-only NLRP3 blockade is desired to spare CNS NPY5R, med-chem polarity tuning (`TPSA >100 A^2`) outperforms formulation workarounds.

## 8. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| NLRP3 potency | 0 ChEMBL bioactivities; 0 PubMed NLRP3 hits | **HIGH** | `CHEMBL1741208`, PubMed |
| Pharmacophore mismatch | Neutral (`HBD=1`) lacks `MCC950` anionic `ARG578` anchor | **HIGH** | `PDB 7ALV/7PZC/8WSM`; Tanimoto `0.17` |
| Assay confounders | Putative **IRAK4** hit + **C5aR1** 49.5% inhib @ 10 uM | **MED-HIGH** | `PMID:42793211`; `CHEMBL5209801` |
| Human PK gap | `%F`/`Cmax,u`/`t1/2`/`fu,p` unpublished; 1 mg est. `12-14 nM` | **MED-HIGH** | `PMID:17011500`; CT.gov `hasResults=false` |
| On-target NPY5R | `Ki 1.6 nM` -> >90% CNS RO @ 1 mg; seizure/bone caution | **MEDIUM** | `CHEMBL4561`; `PMID:17011500` |
| Stability / HTS QC | Spiro-lactone hydrolysis check; 60 h ER-phagy artifact | **MEDIUM** | Structure; `CHEMBL5724696` |
| Off-target / hERG | Clean 43/44 PDSP (`DRD3 Ki 3.57 uM`); hERG/CYP unindexed | **LOW-MED** | `CHEMBL5442175`; vendor summary |
| Clinical safety | 1-2 yr clean (N>2,400 @ 1 mg QD); 0 ChEMBL warnings | **LOW** | `NCT00092859/872`; `PMID:17011500` |
| Patent / FTO | `WO2001014376` expired; no FDA exclusivity | **LOW** | JP priorities 1999-08-20 / 2000-05-10 |

## 9. Decisive Counter-Screen & Go/No-Go Gate

1. **QC (Day 1):** Confirm certified `trans` MK-0557 (`CAS 328232-95-7`) identity & 24 h pH 7.4 spiro-lactone stability (LC-MS).
2. **Cell-free NLRP3 (Primary Gate):** Recombinant NACHT **SPR/BLI + DSF + ATPase** (0.1-30 uM) vs **MCC950** (`5-8 nM` control). **Kill if `Kd`/`IC50 > 1 uM`.**
3. **Orthogonal Cell Assay:** LPS-primed hMDMs/PBMCs +/- nigericin (`IL-1beta`) + **CellTiter-Glo/LDH** + parallel **TNF-alpha/IL-6** (separates Signal-2 from Signal-1 priming) + **AIM2/NLRC4** selectivity controls.
4. **Confounder Counter-Screens:** **IRAK4** kinase `IC50` (`PMID:42793211`) and **C5aR1** antagonism dose-response (`CHEMBL5209801`).
5. **Hard Decision Rule:** **GO** only if direct NLRP3 `Kd`/`IC50 <= 150 nM`, `>10x` selective vs IRAK4/AIM2/NLRC4, viability `>90%`, lactone stable; then measure `fu,p`, CYP3A4/2D6/2C9 TDI, GLP hERG, and human SAD/MAD PK >=10 mg. **NO-GO** if `IC50 > 1 uM`, priming-driven, or hydrolysis artifact.