<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4436056 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL4436056` (Target: NLRP3)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `nlrp3_CHEMBL4436056` (`CHEMBL4436056`; PubChem CID `155511578`; InChIKey `POCTUQSAEGYQQP-UHFFFAOYSA-N`)
- **IUPAC Name:** `4-[3-(1-benzamidoethyl)-6,6-dimethyl-4-oxo-5,7-dihydroindazol-1-yl]benzamide`
- **Molecular Formula / Weight:** $\text{C}_{25}\text{H}_{26}\text{N}_4\text{O}_3$ / `430.51 Da` (PubChem MW `430.5`)
- **Development Phase:** `Catalog` (ChEMBL `max_phase: null`, `pref_name: null`, no assigned CAS number, `withdrawn_flag: false`)
- **Primary Literature Origin:** Single medicinal chemistry report — ChEMBL document `CHEMBL4316641`, **PMID `30996769`** (DOI `10.1021/acsmedchemlett.8b00511`, *ACS Med. Chem. Lett.*, 2019: *"Synthesis and Anti-HIV Profile of a Novel Tetrahydroindazolylbenzamide Derivative Obtained by Oxazolone Chemistry"*). Eight citing articles indexed in EuropePMC address synthetic chemistry or unrelated scaffolds; none report PK or NLRP3 follow-up on `CHEMBL4436056`.

## 2. Human Dosing & Clinical Pharmacokinetics
No FDA/EMA drug labels, human PK studies, or animal ADME/PK publications exist for `CHEMBL4436056`.

| PK Parameter | Verified Value | Source / Notes |
| :--- | :--- | :--- |
| **Typical Human Oral / Clinical Dose** | **N/A (not dosed in humans)** | Preclinical catalog compound (`max_phase: null`) |
| **Oral Bioavailability (`%F`)** | **N/A (unknown)** | No human or animal PK data in PubMed/ChEMBL |
| **Plasma Protein Binding (`fu`)** | **N/A (unknown)** | No experimental PPB reported |
| **Peak Plasma `Cmax` (Total)** | **N/A (0 nM in humans)** | No clinical administration |
| **Peak Plasma `Cmax` (Unbound)** | **N/A (0 nM in humans)** | Cannot be derived without dose, `%F`, and `fu` |
| **Terminal Half-Life (`t1/2`)** | **N/A (unknown)** | No PK profiling reported |
| **BBB Penetration** | **N/A (unmeasured)** | `TPSA = 107.08 Å²`, `HBD = 2`, `HBA = 5` (ChEMBL) / `4` (PubChem), `XLogP = 2.9` (`ALogP = 3.62`), `RotBonds = 5`, `num_ro5_violations = 0`, `QED = 0.64`. Ro5-compliant for potential oral absorption, but `TPSA > 90 Å²` suggests modest/uncertain passive CNS penetration without experimental `Kp,uu`. |

## 3. Potency vs. Unbound Exposure & ClinicalTrials.gov Check
- **NLRP3 Target Potency:** No experimental NLRP3 $IC_{50}$ or $EC_{50}$ is recorded in ChEMBL or PubMed; target candidacy is based strictly on computational docking/MD (`consensus_kcal = -9.639`, `md_verdict = STABLE_BINDER`).
- **Known ChEMBL Bioactivity (`PMID 30996769`):**
  - Anti-HIV-1 activity in human MT4 cells (`CHEMBL613758`): $EC_{50} = 2,770\text{ nM}$ (`2.77 µM`, `pChEMBL = 5.56`; late reverse transcription inhibition in HeLaP4 assays).
  - MT4 cytotoxicity (`CHEMBL388`): $CC_{50} = 118,700\text{ nM}$ (`118.7 µM`; reported selectivity index `SI = 68`).
- **Exposure-Potency Gap:** Because `CHEMBL4436056` has never entered clinical development, unbound human $C_{\max}$ is **N/A (0 nM)** and provides zero systemic or CNS target coverage against any plausible nanomolar/micromolar NLRP3 $IC_{50}$ (or its `2,770 nM` cellular antiviral $EC_{50}$).
- **ClinicalTrials.gov Audit:** **0 trials** found for `CHEMBL4436056`, `tetrahydroindazolylbenzamide`, or `dihydroindazol` (no aging or age-related clinical trials).

## 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL4436056` is an unformulated preclinical screening molecule with **no established human dose, unknown `%F`, and zero human plasma exposure (`unbound Cmax = N/A`)**, as well as no clinical safety flags (`withdrawn_flag: false`, `MT4 CC50 = 118.7 µM`). Experimental NLRP3 validation, microsomal/hepatocyte clearance, PPB (`fu`), and rodent PK (`%F`, $C_{\max}$, $K_{p,\text{uu}}$) would be required before assessing human translational reachability.