<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL21841 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: CHEMBL21841 (`nlrp3_CHEMBL21841`)

## 1. Candidate Identity & Development Status
- **Candidate ID:** `nlrp3_CHEMBL21841` (`CHEMBL21841`; PubChem `CID 9977253`)
- **Chemical Name:** 6-[3-fluoro-5-(4-hydroxy-tetrahydro-pyran-4-yl)-phenoxymethyl]-1-methyl-1H-quinolin-2-one
- **SMILES:** `Cn1c(=O)ccc2cc(COc3cc(F)cc(C4(O)CCOCC4)c3)ccc21`
- **Formula / MW:** `C22H22FNO4` / 383.42 g/mol (`XLogP = 2.4`, `ALogP = 3.25`, `PSA = 60.69` Å², `HBD = 1`, `HBA = 5`, `RotBonds = 4`, `Ro5 violations = 0`, `QED = 0.75`)
- **Development Phase:** `Catalog` (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`, no CAS registered in PubChem)
- **Target Context:** Candidate for **NLRP3** (`consensus_kcal = -9.599`, `md_verdict = STABLE_BINDER`).
- **Literature Origin:** `CHEMBL21841` corresponds to **compound 31b** (the 4-hydroxy-tetrahydropyran analog) reported by Lambert-van der Brempt et al., *J. Med. Chem.* 1994; 37(1):113–124 (`PMID: 8289184`, ChEMBL document `CHEMBL1127840`), synthesized during SAR optimization of the 4-methoxy-tetrahydropyran clinical candidate **ZD2138** (`CHEMBL20403` / ICI-D2138).

## 2. Human Dosing, Oral Bioavailability (%F), Cmax & BBB Penetration
No FDA/EMA prescribing information, human pharmacokinetic studies, or clinical dosing records exist for `CHEMBL21841` (`pubmed_pk_safety: []`, `pubmed_novelty: []`):
- **Human Oral / Clinical Regimen:** None / Not applicable (preclinical `Catalog` SAR compound; never approved or clinically dosed).
- **Oral Bioavailability (`%F`):** Unknown / Not determined in humans.
- **Plasma Protein Binding (`fu`) & Half-life (`t1/2`):** Unknown / Not determined in humans.
- **Peak Plasma `Cmax` (Total & Unbound):** Unknown / Not determined in humans (0 human PK records).
- **BBB Penetration:** Unknown / Not experimentally determined (physicochemical profile `MW 383.42`, `PSA 60.69` Å², `HBD 1`, `XLogP 2.4` is within general passive CNS-permeable property space, but no in vivo Kp,uu or human CSF data exist).
- **Scaffold Context:** The structurally distinct 4-methoxy analog **ZD2138** (`CHEMBL20403`) underwent limited early clinical pharmacodynamic testing (e.g., 350 mg single oral dose tracking ex vivo whole-blood LTB4 and urinary LTE4 suppression) before development was discontinued, with no regulatory approval and no quantitative human PK parameters transferable to the unapproved 4-hydroxy analog `CHEMBL21841`.

## 3. Unbound Cmax vs Target Potency & ClinicalTrials.gov Check
- **Verified Bioactivity:** ChEMBL contains 1 bioactivity record (`CHEMBL618007`) for `CHEMBL21841`: inhibition of human whole-blood 5-lipoxygenase (`CHEMBL215`, *Polyunsaturated fatty acid 5-lipoxygenase*), with `IC50 = 1,100.0 nM` (`1.1 uM`, `pChEMBL = 5.96`).
- **NLRP3 Potency & Exposure Comparison:** There are no experimental NLRP3 `IC50`/`Kd` measurements for `CHEMBL21841` in ChEMBL or PubMed. Because human unbound `Cmax` is unknown (`N/A`) and the molecule has no established human systemic exposure, `Cmax,u / IC50` cannot be demonstrated to reach therapeutic target engagement for NLRP3 (or even micromolar 5-LOX inhibition).
- **ClinicalTrials.gov Audit:** `0` trials found for `CHEMBL21841` (`clinical_trials_count = 0`; `0` trials for `ZD2138`) in aging, age-related disorders, or any indication.

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
`CHEMBL21841` is an unapproved preclinical `Catalog` SAR analog lacking any human clinical dosing, `%F`, `fu`, `Cmax`, or BBB measurements, with no ClinicalTrials.gov history and no verified NLRP3 bioactivity (`PK_LOW_EXPOSURE`). Advancing this scaffold would require preclinical DMPK/ADME profiling (solubility, microsomal stability, rodent PK/BBB Kp,uu) and direct NLRP3 biochemical/cellular IC50 validation before any clinical translation.