<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04294 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tegobuvir -> NLRP3 (`nlrp3_BROAD_04294`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 2 direct-acting antiviral (`GS-9190`, `CHEMBL1957287`, `max_phase=2.0`, OpenFDA not found). Dosed orally at **`30 mg` twice daily** in combination with ledipasvir/vedroprevir/ribavirin in Phase II genotype 1 HCV (`NCT01371578`, `PMID:24501005`) and tested in Phase 1b monotherapy (`PMID:27004425`, rapid `58%` Y448H viral resistance by Day 8).
- **PK & Physicochemical Liabilities**: **Quantitative human plasma `Cmax`, oral `%F`, `fu`/protein binding, `t1/2`, and BBB/CSF penetration were NOT reported** in retrieved EuropePMC abstracts (`oral=false` metadata flag in ChEMBL despite clinical oral dosing). Physicochemically, tegobuvir violates two Lipinski rules (**`MW 517.41`**, **`ALogP 6.73`**, `2` Ro5 violations, `PSA 56.49 Å²`, `HBD 0`, **`QED 0.25`**), indicating very poor aqueous solubility and expected high nonspecific plasma protein binding.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1957287`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 517.41`, `ALogP 6.73`, `PSA 56.49`, `2` Ro5 violations, `QED 0.25`.
- **Targets vs. NLRP3**: Potent HCV **NS5B RNA-directed RNA polymerase (`CHEMBL4296320`) inhibitor** (`EC50 = 0.7–2.91 nM`, `pChEMBL = 8.54–9.15`; `<16 nM` GT1 in `PMID:22543048`). Zero experimental `NLRP3` bioactivity in ChEMBL (`15` records) or EuropePMC; docking `-10.709 kcal/mol` (`STABLE_BINDER`, `RMSD 1.422 Å`).
- **Safety Blockers (hERG Cardiotoxicity)**: Across only `3` potent activities in ChEMBL, tegobuvir demonstrates **sub-micromolar human `KCNH2` (`hERG`) potassium channel inhibition (`IC50 = 794.33 nM`, `pChEMBL = 6.10`)**. Given unquantified human free `Cmax`, `2` Ro5 violations (`ALogP 6.73`), and discontinued Phase 2 status, unmitigated hERG/QTc proarrhythmic risk blocks chronic geroprotective repurposing.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `10` total HCV trials (`NCT01371578`, `NCT01457768`, `NCT01353248`), `1` in aging search (`NCT01072695`, 28-day Phase 2 HCV study); zero NLRP3 or longevity studies.
- **Conclusion**: Sub-micromolar `KCNH2` (`hERG`) blockade (`IC50 = 794.3 nM`), severe lipophilicity (`ALogP 6.73`, `QED 0.25`), missing human `Cmax`/`%F`/`fu` PK, and discontinued Phase 2 status enforce `PK_SAFETY_BLOCK`.