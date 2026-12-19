<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01547 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Dydrogesterone -> 11β-HSD1 (`hsd11b1_BROAD_01547`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral `10 mg` BID or TID (`20–30 mg/day`; PMID:42077438, PMID:42226298, PMID:28333318), `10 mg/day` cyclic in menopausal HRT (PMID:7890010), or `20–30 mg` sustained-release QD (PMID:39569237).
- **Bioavailability (%F) & Clearance**: Rapidly cleared orally with extensive conversion to `20α-dihydrodydrogesterone (DHD)` (PMID:38110714). Qualitative high oral absorption is noted (PMID:39569237), though exact `%F` and human plasma protein binding `%` were not quantitatively reported in retrieved EuropePMC abstracts.
- **Human Plasma Cmax (PMID:38110714, LC-MS/MS crossover PK at `10 mg TID`)**:
  - Single dose: parent dydrogesterone `Cmax = 2.9 ng/mL` (`9.28 nM` at MW `312.45 g/mol`, `Tmax = 1.5 h`); active metabolite DHD `Cmax = 77 ng/mL` (`Tmax = 1.6 h`).
  - Day 8 steady state: parent dydrogesterone `Cmax = 3.6 ng/mL` (`11.5 nM`), DHD `Cmax = 88 ng/mL` (`~280 nM`). Given high steroid protein binding (expected `fu < 0.1`), unbound parent `Cmax` is `<1–2 nM`.
- **BBB Penetration**: Physicochemically lipophilic (`ALogP 4.50`, `PSA 34.14 Å²`, `HBD 0`), consistent with passive CNS access (neuroendocrine context in PMID:43088375), though direct human CSF PK was not identified.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1200853`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `1982`, `MW 312.45`, `ALogP 4.50`, `PSA 34.14`, `0` Ro5 violations, `QED 0.71`.
- **Known Targets vs. 11β-HSD1**: Potent **Progesterone receptor** (`CHEMBL208`) agonist (`AC50 = 9.6 nM`, `pChEMBL = 8.02`) and **Androgen receptor** ligand (`AC50 = 120 nM`, `pChEMBL = 6.92`). Zero experimental bioactivity against `HSD11B1` in ChEMBL (`57` total records); in silico docking `-10.995 kcal/mol` (`MARGINAL_BINDER`).
- **Safety**: Combined estrogen-dydrogesterone HRT carries class-wide venous thromboembolism risk (`OR 1.73` for combined oral HRT, PMID:30626577) and elevated lobular breast cancer risk (`RR 1.7` in E3N, PMID:18323549; overall `RR 1.16` in PMID:17333341).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `112` total trials (`NCT03675139`, `NCT00193674`, `NCT03436303`), `25` in aging/menopause queries (`NCT05135013`), all reproductive/HRT-focused with zero `HSD11B1` or geroprotection endpoints.
- **Conclusion**: Steady-state parent `Cmax` (`11.5 nM` total, `<1–2 nM` unbound) is far below plausible concentrations needed to engage an unvalidated `MARGINAL_BINDER` off-target (`HSD11B1`), while fully saturating `PR` (`9.6 nM`).