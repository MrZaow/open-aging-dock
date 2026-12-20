<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_03319 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Perfluorodecalin -> 11β-HSD1 (`hsd11b1_BROAD_03319`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Formulation, Route, and Systemic Human Exposure
- **Clinical Use & Regulatory Status**: Perfluorodecalin (`PERFLUNAFENE`, `CHEMBL1371129`) has **no US FDA drug label** (`OpenFDA` returned `404`) and is **`oral=false`, `parenteral=false`, `topical=false`** in ChEMBL (`max_phase=2.0`). Clinically used as an **intraoperative vitreoretinal tamponade** (`NCT01959568`, `NCT06063005`, PMID:15492629, PMID:41948107), topical dermatologic/ocular oxygen aid (PMID:23255145, PMID:36450767), historical IV **Fluosol-DA** emulsion (`20 mL/kg` IV, PMID:7034658), or experimental intrarectal enteral ventilation (`PMID:41118773`).
- **%F, Cmax, Protein Binding, & Clearance**: Zero human oral dosing, `%F`, plasma `Cmax`, or plasma protein binding `%` exist in EuropePMC or ClinicalTrials.gov. Perfluorochemicals are biologically inert and non-biotransformable, eliminated by pulmonary exhalation and skin transpiration (PMID:8795104), with prolonged reticuloendothelial/macrophage uptake in liver and spleen (PMID:1126445, PMID:24353148).
- **BBB / CNS Penetration**: `MW 462.07`, `ALogP 5.51`, **`PSA = 0.00 Å²`, `HBA = 0`, `HBD = 0`** (`1` Ro5 violation). Extreme hydrophobicity, zero H-bonding capacity, and lack of oral formulation preclude dissolved unbound systemic or CSF exposure.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1371129`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `first_approval=null`, `QED 0.42`.
- **Target Potency Gap**: **Zero** curated mechanisms and **zero** experimental bioactivities across all of ChEMBL (`0` `pChEMBL` values; `0` `HSD11B1` `CHEMBL4235` hits). The `-12.713 kcal/mol` docking score (`STABLE_BINDER`, `1.444 Å`) reflects non-specific hydrophobic/fluorophilic packing in the lipophilic `HSD11B1` cavity.
- **Safety Notes**: Fluosol-DA (`25%`) markedly inhibited human neutrophil chemotaxis (`to 25%`) and phagocytosis (`to 50%`) in vitro (PMID:6087518); residual intraocular perfluorodecalin triggers chronic CD68+ macrophage-mediated inflammation (PMID:11421015).

## 3. ClinicalTrials.gov & Audit Conclusion
- Only `4` trials (`NCT06063005`, `NCT01959568`, `NCT00592280` terminated, `NCT03668665` withdrawn), none oral or `HSD11B1`-related. Complete absence of oral absorption, human plasma `Cmax`, and experimental bioactivity makes perfluorodecalin an undruggable `PK_LOW_EXPOSURE` docking artifact.