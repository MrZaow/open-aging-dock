<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02833 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ML193 (`ML-193`) -> NLRP3 (`nlrp3_BROAD_02833`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Liabilities, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical MLPCN probe (`CHEMBL1310336`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK & BBB/Absorption Barriers**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF PK** exist in EuropePMC or ClinicalTrials.gov. Preclinical rodent CNS studies consistently relied on **intracerebroventricular (`ICV`), intra-striatal, or intra-PAG microinjection** (`0.1–5 µg/rat`, `PMID:25620584`, `PMID:25972448`, `PMID:32967746`) rather than oral systemic dosing.
- **Physicochemical Liabilities**: Violates two Lipinski rules—**`MW 527.61`**, **`ALogP = 5.57`**, **`PSA = 127.08 Å²`**, `HBA = 7`, `HBD = 2`, **`2` Ro5 violations**, **`QED = 0.30`**—high polar surface area (`127.1 Å²`) plus `MW > 500` and `ALogP > 5` strongly impair oral absorption and passive BBB permeation.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL1310336`)**: `67` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `NLRP3` bioactivity** (docking `-9.666 kcal/mol`, `STABLE_BINDER`, `RMSD 1.7 Å`) and zero `hERG` records.
- **Verified Potencies**: Selective **GPR55 antagonist** (`CHEMBL1075322`, **`IC50 = 136.0 nM`**, `pChEMBL = 6.87`, PubChem confirmatory assay; U2OS β-arrestin `IC50 = 220.0 nM`, `pChEMBL = 6.66`, `PMID:26916440`; `PMID:24274581`), with >10-fold selectivity over `DUSP3` (`IC50 = 2,730 nM`), `SHP2/PTPN11` (`2,950 nM`), `MCL1` (`4,014 nM`), `Menin-MLL` (`10,000 nM`), `LMNA`/`RORγ` (`12,589 nM`), `Caspase-6` (`14,670 nM`), and `CB1` (`24,600 nM`).
- **Safety Notes**: ICV ML193 (`0.1–1 µg/rat`) induced anxiety-like behavior and locomotor impairment (`PMID:25620584`), and GPR55 antagonism impaired mouse oocyte maturation (`PMID:31212770`).

## 3. Audit Conclusion
- Preclinical `136 nM` GPR55 probe with `2` Ro5 violations (`MW 527.6`, `PSA 127.1 Å²`, `ALogP 5.57`, `QED 0.30`), zero human PK, and zero `NLRP3` bioactivity (`PK_LOW_EXPOSURE`).