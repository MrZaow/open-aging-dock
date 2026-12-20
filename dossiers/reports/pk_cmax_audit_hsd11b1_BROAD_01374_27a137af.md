<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01374 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Dehydroepiandrosterone-Sulfate (DHEA-S) -> 11β-HSD1 (`hsd11b1_BROAD_01374`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Formulation Status, and Human Plasma/CSF Exposure
- **Regulatory & Dosing Status**: `DHEA-S` (`CHEMBL259898`, prasterone sulfuric acid) has **`max_phase=-1.0`, `oral=false`, `first_approval=null`** in ChEMBL and **no FDA-approved drug label** (`OpenFDA 404`). Only unconjugated prasterone (`DHEA`) is FDA-approved as a `6.5 mg` intravaginal suppository (`Intrarosa`, `NCT04982692`, PMID:42998568, PMID:39338348); oral `DHEA` (`50–200 mg/day` OTC/investigational, PMID:32026412, PMID:25604900, PMID:34312190) serves as an indirect precursor.
- **Human Serum & CSF Concentrations**: Endogenous male plasma DHEA-S averages `2.75 ± 2.80 mg/L` (`7.46 µM` at MW `368.50`, PMID:12589391); oral `DHEA 100 mg BID` raises serum DHEA-S from `71 ± 23` to `725 ± 295 µg/dL` (`1.93 to 19.7 µM`, PMID:32026412). However, as an anionic hydrophilic sulfate conjugate (`PSA 80.67 Å²`), circulating DHEA-S is tightly albumin-bound and undergoes minimal intact oral absorption or CNS entry.
- **BBB / CSF Exclusion**: In `80` women aged `17–71` (PMID:10585175), **human CSF DHEA-S was undetectable (`<1 ng/mL` = `<2.7 nM` RIA limit)** despite micromolar serum concentrations.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL259898`)**: `MW 368.50`, `ALogP 3.71`, `PSA 80.67`, `0` Ro5 violations, `QED 0.59`, `black_box_warning=0`, `withdrawn_flag=false`.
- **Targets vs. 11β-HSD1**: Only `1` bioactivity record in ChEMBL (`ABCC4/MRP4 IC50 = 3,000 nM`, `pChEMBL = 5.52`); **zero experimental `HSD11B1` activity** (docking `-10.669 kcal/mol`, `STABLE_BINDER`, `RMSD 2.263 Å`). Physiologically acts as an intracrine sex-steroid reservoir and neurosteroid modulator of `GABA-A`, `NMDA`, and `sigma-1` receptors (PMID:40943486, PMID:41485982).
- **Safety / Efficacy**: Postmenopausal RCTs of oral DHEA show no consistent benefit on bone, mood, cognition, or CV risk, while lowering HDL-C (PMID:21478748, PMID:42998568); excess DHEA-S drives androgenic acne/hirsutism (PMID:7825645).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `140` total (`37` aging/endocrine/PCOS queries: `NCT00005246`, `NCT00948857`, `NCT04982692`); zero `HSD11B1` inhibition trials.
- **Conclusion**: Lack of an approved oral DHEA-S drug (`oral=false`), BBB/CSF exclusion (`<2.7 nM`), heavy albumin binding, and zero experimental `HSD11B1` potency establish `PK_LOW_EXPOSURE`.