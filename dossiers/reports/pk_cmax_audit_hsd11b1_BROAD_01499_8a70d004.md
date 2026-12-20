<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01499 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Dolasetron -> 11β-HSD1 (`hsd11b1_BROAD_01499`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Rapid Prodrug-Like Conversion, and Human Plasma PK
- **Clinical Dosing Regimen**: `100–200 mg` orally (`PMID:9257083`, `PMID:19205754`, `PMID:24141698`) or `1.8 mg/kg` / `150 mg` IV (`PMID:1467456`, `PMID:9505984`) for chemotherapy-induced or postoperative nausea and vomiting (OpenFDA exact `dolasetron` query returned not found).
- **Negligible Parent Systemic Exposure**: Dolasetron acts essentially as a short-lived precursor rapidly reduced by carbonyl reductase to its active alcohol metabolite **hydrodolasetron** (`MDL 74156`, `PMID:9257083`, `PMID:8818990`):
  - **Oral (`50–400 mg`, `PMID:8453023`)**: **Plasma concentrations of parent dolasetron were low and sporadic**, with negligible unchanged urinary excretion, **preventing pharmacokinetic calculation for parent dolasetron**. Hydrodolasetron peaked at median `Tmax = 1.00 h` with `t1/2 = 7.80 h` and `22.2%` urinary recovery (`CLr = 2.56 mL/min/kg`).
  - **IV (`0.6–5 mg/kg`, `PMID:1467456`; `0.3–1.2 mg/kg`, `PMID:7787130`)**: Parent dolasetron disappeared extremely rapidly from plasma (measurable only `2–4 h` or `<1 h`, `<1%` in urine); hydrodolasetron `AUC` exceeded parent `AUC` by **`11.9-fold`** (`Tmax = 0.625 h`, `t1/2 = 7.56 h`, `31.0%` urinary excretion). In dog (`PMID:8818990`), parent `%F` was `7%` (`t1/2 = 0.1 h`) vs `~100%` for reduced dolasetron.
- **Protein Binding & BBB**: Quantitative human `Cmax` (parent/metabolite), `%F`, `fu`, and human CSF concentrations were not quantitatively reported in retrieved EuropePMC abstracts (`MW 324.38`, `ALogP 2.52`, `PSA 62.40 Å²`, central 5-HT3 antiemetic action noted in `PMID:22427733`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2368925`)**: Phase `4`, `oral=true`, `parenteral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `1997`, `MW 324.38`, `ALogP 2.52`, `PSA 62.40`, `0` Ro5 violations, `QED 0.86`.
- **Targets vs. 11β-HSD1**: Parent dolasetron shows modest `5-HT3A` potency (`AC50 = 950 nM` in ChEMBL; `Ki = 20.0 nM`, `IC50 = 3.8 nM` vs hydrodolasetron `Ki = 0.44 nM`, `IC50 = 0.1 nM` in `PMID:1397053`), weak `KCNH2` (`hERG`) activity (`IC50 = 5,950–12,023 nM`, `pChEMBL = 4.92–5.22`), and `MAO-A`/`COX-1` `AC50 = 30,000 nM`. Zero `HSD11B1` bioactivity in ChEMBL (`88` records); docking `-10.465 kcal/mol` (`STABLE_BINDER`, `RMSD 2.606 Å`).
- **Safety**: Antiemetic-class QT prolongation concerns have been evaluated in FDA spontaneous reporting (`PMID:24790242`, `PMID:18843085`, `PMID:42748473`), though adjusted perioperative QTc change in `1,429` treated vs `1,022` control patients was neutral (`-0.1 ms`, `P = 0.97`, `PMID:24388024`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `14` total trials (`NCT03805945`, `NCT01636947`, `NCT00020657`), `1` in aging search (`NCT04817189`), all antiemetic; zero `HSD11B1` studies.
- **Conclusion**: Oral dosing produces low, sporadic, unquantifiable parent dolasetron plasma levels due to near-complete conversion to hydrodolasetron, preventing intact-parent engagement of `11β-HSD1` (`PK_LOW_EXPOSURE`).