<!-- task_key=pk_cmax_audit:rock2_CHEMBL4297486 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: RX-518 -> ROCK2 (`rock2_CHEMBL4297486`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Regimen & Status**: Investigational oral third-generation irreversible EGFR tyrosine kinase inhibitor (`CK-101`, `olafertinib`, `CHEMBL4297486`, `max_phase=2.0`). Evaluated in `1` Phase 1/2 NSCLC/solid-tumor trial (`NCT02926768`, `N=136`, completed, `hasResults=False`) with **escalating daily oral dosing in 21-day cycles** (`Phase 1` DLT escalation; `Phase 2` daily dosing). Note: OpenFDA text search for `"RX-518"` returned a false-positive nitrofurantoin label match; no approved OpenFDA label exists for olafertinib.
- **Human PK & Physicochemical Gaps**: Quantitative human `Cmax` (total/unbound), `%F`, `t1/2`, `PPB`/`fu`, and CSF penetration are **unpublished** in EuropePMC and ClinicalTrials.gov. Exceeds Ro5 MW threshold (`MW 530.58`, `1` Ro5 violation, `ALogP 4.56`, `PSA 93.62 Å²`, `HBD 3`, `QED 0.29`).

## 2. Covalent Reactivity, Kinome Off-Targets, and Safety Blockers
- **Targets vs. ROCK2**: Contains a **reactive acrylamide Michael acceptor** (`C=CC(=O)Nc...`) designed for irreversible covalent kinase inactivation, with ChEMBL-verified inhibition of **FGFR1 (`CHEMBL3650`), FGFR2 (`CHEMBL4142`), and VEGFR2 (`CHEMBL279`) at `IC50 = 300.0 nM` (`pChEMBL = 6.52`)** (`CHEMBL5726142`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.233 kcal/mol`.
- **Safety Blockers**: Irreversible covalent EGFR/FGFR/VEGFR multi-kinase inhibition carries oncology DLT liabilities—third-generation EGFR-TKIs cause **diarrhea (`36.3%`), rash (`30.2%`), thrombocytopenia, neutropenia, and pulmonary embolism** (`PMID:39781356`), compounded by `300 nM` VEGFR2/FGFR vascular/mucosal toxicity.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` NSCLC trial (`NCT02926768`; `0` aging trials).
- **Conclusion**: Irreversible covalent EGFR warhead, `300 nM` FGFR1/2/VEGFR2 cross-inhibition, unpublished human PK, and zero ROCK2 potency enforce `PK_SAFETY_BLOCK`.