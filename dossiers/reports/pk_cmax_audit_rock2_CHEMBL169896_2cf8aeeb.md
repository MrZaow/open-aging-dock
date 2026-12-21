<!-- task_key=pk_cmax_audit:rock2_CHEMBL169896 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: OSI-7904 (1843U89 / GW1843 / OSI-7904L) -> ROCK2 (`rock2_CHEMBL169896`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Intravenous-only chemotherapy (`ChEMBL oral=false`, `OpenFDA` not found). Unencapsulated `1843U89` was dosed IV over 2 min daily x5 days q21d at `2 mg/m²/day` (without folic acid) or `5 mg/m²/day` (with folic acid; `PMID:11448903`). Liposomal `OSI-7904L` was dosed as a 30-min IV infusion every 21 days at `12 mg/m²` RP2D (`PMID:16061865`, `PMID:16880795`, `PMID:17364234`) or `7.5–9 mg/m²` in chemo combinations (`PMID:17520255`, `PMID:19047127`).
- **Bioavailability (%F) & Clearance**: Zero oral formulation (`PSA = 152.69 Å²`, `HBD = 4`, dicarboxylic acid folate analog; `1` Ro5 violation, `QED = 0.27`). In Phase I (`PMID:11448903`), Day 1 `1843U89` showed dose-independent `CL = 47.1 ± 21.7 mL/min/m²`, terminal **`t1/2 = 7.72 ± 4.09 h`**, and `Vss = 16.7 ± 8.8 L/m²`. Quantitative human `Cmax`, `%F`, and `fu` were not printed in retrieved abstracts.
- **BBB Penetration**: Extremely poor passive BBB penetration expected (`PSA 152.69 Å²`, diacid charge, `MW 500.51`); no human CNS PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL169896`)**: Phase `2.0`, `black_box_warning=0`, `withdrawn_flag=false`, **`3` structural alerts** (`Polycyclic aromatic hydrocarbon [Dundee]`, `Long aliphatic chain [MLSMR]`, `poly(azo(phenanthrene)) [MLSMR]`).
- **Primary Target vs. ROCK2**: Picomolar noncompetitive **Thymidylate synthase (TS) inhibitor (`Ki = 0.09 nM`, `pChEMBL = 10.05`, `CHEMBL1952`)** with `0.2–0.8 nM` human cancer cell cytotoxicity (`MCF7`/`SW480`/`MOLT-4`). Zero `ROCK2` or `hERG` bioactivity (`23` records).
- **Safety Blockers**: Severe cytotoxic antimetabolite toxicity including **fatal neutropenic sepsis** at `15 mg/m²` monotherapy (`PMID:16061865`) and `12 mg/m²` + cisplatin (`PMID:19047127`), Grade 3/4 neutropenia (`14%`), thrombocytopenia (`4%`), tachyarrhythmia, stomatitis (`14%`), diarrhea (`8%`), and Grade 3/4 skin/hand-foot toxicity (`22%`, `PMID:16880795`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` completed Phase 1/2 oncology trials (`NCT00116909`, `NCT00073502`, `NCT00088270`, `NCT00116896`, `NCT00081237`), `0` aging trials.
- **Conclusion**: IV-only cytotoxic `0.09 nM` TS antifolate with fatal neutropenic sepsis, `PSA 152.69 Å²`, and `3` structural alerts enforces `PK_SAFETY_BLOCK`.