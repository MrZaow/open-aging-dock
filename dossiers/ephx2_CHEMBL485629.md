# Primary Audit: MK-0873 (`CHEMBL485629`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `sEH`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(unsuitable as a `CHRONIC_DAILY_CANDIDATE` in its current unselective form due to potent `5.1 nM` pan-PDE4 inhibition and dose-dependent GI toxicity, pending enzymatic `EPHX2` `IC50`/`Ki` validation and human PK disclosure)*.

## 2. Target & Structural Docking Summary
- **Target:** Soluble epoxide hydrolase (`EPHX2` / `sEH`, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`).
- **Candidate:** **MK-0873** (`CHEMBL485629`, PubChem CID `9919680`, CAS `500355-52-2`), a 1-phenyl-1,8-naphthyridin-4-one-3-carboxamide (`MW 422.4`, `XLogP 2.5`, 5 rotatable bonds, `QED 0.3117`).
- **Docking & Novelty:** Consensus score `-11.101 kcal/mol` (`conf1: -11.135`, `conf2: -11.068 kcal/mol`), 12 contacts (3 polar) engaging canonical sEH hydrolase pocket residues (`ASP335_A`, `TYR383_A`, `GLN384_A`, `PHE267_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, `PHE497_A`, `LEU499_A`, `TRP525_A`). Structural similarity to known sEH actives is low (`max_tanimoto = 0.2159`). MD validation is pending (`md_verdict: null`).

## 3. PubMed Novelty & Repurposing Context
- **EPHX2 Novelty:** PubMed queries return **0** prior publications (`pubmed_novelty: []`) linking MK-0873 to `EPHX2` or `sEH`, confirming genuine target-repurposing novelty.
- **Literature Footprint:** MK-0873 was optimized by Merck as a selective PDE4 inhibitor (`PMID:18835163`) and tested clinically in COPD, rheumatoid arthritis, and psoriasis (`PMID:18321743`, `PMID:25691117`). A recent proof-of-concept paper (`PMID:42719222`, 2026) explored repurposing MK-0873 for hTERT, unrelated to `EPHX2`.

## 4. ChEMBL Pharmacology & Off-Target Liability
MK-0873 exhibits potent primary pharmacology against **PDE4** (`CHEMBL2093863`), creating a major selectivity risk for any systemic sEH repurposing:
- **PDE4A (`CHEMBL254`):** `IC50 = 5.1 nM` (`pChEMBL 8.29`, `CHEMBL1799977`) and `6.7 nM` (`pChEMBL 8.17`, `CHEMBL1142499`).
- **PDE4B (`CHEMBL275`) & PDE4D (`CHEMBL288`):** `IC50 = 5.1 nM` (`pChEMBL 8.29`).
- **Whole Blood TNF-alpha Inhibition:** Human `IC50 = 180–190 nM` (`CHEMBL613416`, `CHEMBL2093863`; `IC80 ~200 nM` per `PMID:25691117`), rat `IC50 = 64.0 nM` (`CHEMBL612545`), squirrel monkey `IC50 = 23.0 nM` (`CHEMBL613397`).
- **Cardiac / CYP Off-Targets:** Minimized **hERG / KCNH2** (`CHEMBL240`) affinity (`IC50 = 65,700 nM` / `65.7 uM`, `pChEMBL 4.18`, `PMID:18835163`) and weak **CYP2C9** (`CHEMBL3397`) inhibition (`IC50 = 40,000–41,000 nM`, `pChEMBL 4.39–4.40`). No CYP1A2/theophylline interaction was observed in humans (`PMID:18321743`).

## 5. Human PK, Oral Bioavailability & Exposure Margin
- **Preclinical Oral `%F` & CNS Penetration (`CHEMBL1142499`, `CHEMBL1799977`):** Oral bioavailability was `98%` in rat (`t1/2 = 2.0 hr`), `100%` in dog (`t1/2 = 2.0 hr`), and `38%` in squirrel monkey (`t1/2 = 5.0 hr`). Rat brain-to-plasma partitioning was low (`5.8%`; plasma `Cp = 258 nM`, brain `15 nM`).
- **Human Clinical Dosing & Missing `Cmax`:** Oral clinical doses tested were `0.75 mg`, `1.25 mg`, and `2.5 mg` daily (`NCT00132730`; `2.5 mg` x 6 days in `PMID:18321743`). However, **human oral `%F`, plasma `Cmax`, and unbound fraction (`fu`) are undisclosed** in public records. In topical 2% cream studies (`PMID:25691117`), skin biopsy concentrations reached `6.5–25.1 uM` while plasma levels remained mostly below the limit of quantification.
- **Exposure vs. Affinity Gap:** Without published human unbound `Cmax` or an experimentally measured `EPHX2` `IC50`/`Ki`, target engagement at `EPHX2` cannot be established—whereas pan-PDE4 inhibition (`IC50 = 5.1 nM`) is guaranteed to dominate systemic pharmacology at clinical exposures.

## 6. Clinical Safety, Discontinuation & Commercial Status
- **Clinical Trials:** Four Merck trials reached Phase 1/2: `NCT00132730` (Phase 2 COPD, n=604, **TERMINATED**), `NCT00132769` (Phase 2 rheumatoid arthritis, n=106, COMPLETED), `NCT01235728` (Phase 1 plaque psoriasis 2% cream, n=24, COMPLETED), and `NCT01140061` (Phase 1 topical patch/cream, n=42, COMPLETED).
- **Safety Findings:** In `NCT00132730`, oral MK-0873 showed dose-dependent PDE4-class GI intolerance: **diarrhoea** in `20/153` (13.1%) at `2.5 mg` vs. `3/153` (2.0%) on placebo, and **nausea** in `9/153` (5.9%) at `2.5 mg` vs. `3/153` (2.0%) on placebo. In `NCT00132769`, diarrhoea occurred in `6/53` (11.3%) vs. `4/53` (7.5%) placebo. Serious AEs in `NCT00132730` base study were `10/150` (`0.75 mg`), `11/148` (`1.25 mg`), `10/153` (`2.5 mg`) vs. `6/153` (placebo), with isolated cardiovascular SAEs in an elderly COPD cohort. Preclinically, emesis in squirrel monkeys occurred at `Cmax = 5,100 nM` (`220x` monkey blood `IC50`) and rat conditioned taste aversion occurred at `1.0 mg/kg` (`Cp = 258 nM`).
- **CAS & Commercial Availability:** Verified CAS `500355-52-2`. MK-0873 was **discontinued** by Merck, has no FDA/EMA approval or OTC status, and is available **only as a research reagent** (e.g., MedChemExpress, InvivoChem).

## 7. Next Experimental Steps
1. Run `EPHX2` (`P34913`) enzymatic `IC50`/`Ki` assay and 100 ns MD simulation (`md_verdict`).
2. Confirm whether `EPHX2` potency is `< 5 nM` (to outcompete `PDE4A/B/D`); otherwise treat MK-0873 strictly as a non-viable systemic sEH lead or SAR starting point requiring PDE4 counter-screening.