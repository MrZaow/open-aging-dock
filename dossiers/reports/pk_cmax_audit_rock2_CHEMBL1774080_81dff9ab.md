<!-- task_key=pk_cmax_audit:rock2_CHEMBL1774080 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PF-00217830 -> ROCK2 (`rock2_CHEMBL1774080`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Discontinuation, and PK Gaps
- **Clinical Regimen & Status**: Discontinued investigational oral antipsychotic (`PF-217830`, `NPBN`, `CHEMBL1774080`, `max_phase=2.0`, OpenFDA label not found). Tested in `1` completed Phase 2 schizophrenia trial (`NCT00580125`, `N=164`, `hasResults=False`) at **`2 mg`, `5 mg`, and `15 mg` PO QD for 21 days**.
- **Human PK Gaps & Discontinuation**: Quantitative human `Cmax` (total/unbound), `%F`, `PPB`/`fu`, and `t1/2` are **unpublished** in EuropePMC and ClinicalTrials.gov. Literature explicitly reports that **PF-217830 was discontinued due to non-optimal PK properties or insufficient therapeutic efficacy** (`PMID:24164194`).
- **BBB Profile**: Lipophilic CNS scaffold (`MW 430.55`, `ALogP 4.10`, `PSA 57.70 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.57`) designed for central D2/5-HT occupancy (`PMID:21353774`).

## 2. ChEMBL Potency and Reactive-Metabolite Safety Blockers
- **Targets vs. ROCK2**: Sub-nanomolar antagonist/partial agonist at **5-HT2A (`CHEMBL224`, `Ki = 0.14 nM`, `pChEMBL = 9.85`)**, **D2 dopamine receptor (`CHEMBL217`, `Ki = 0.81 nM`, `pChEMBL = 9.09`)**, and **5-HT1A (`CHEMBL214`, `Ki = 3.7 nM`, `pChEMBL = 8.43`)** (`PMID:21353774`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.401 kcal/mol`.
- **Metabolic Bioactivation & Safety Blockers**: Rat disposition (`30 mg/kg`, `96–98%` fecal recovery, `PMID:21383524`) revealed extensive hepatic CYP oxidation of the naphthalene ring via **epoxidation and naphthoquinone formation yielding reactive glutathione (GSH) adducts** alongside N-dearylation, posing idiosyncratic DILI/reactive-metabolite risks on top of `0.14–0.81 nM` CNS monoamine blockade.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` Phase 2 schizophrenia trial (`NCT00580125`; `0` aging trials).
- **Conclusion**: Sub-nanomolar `5-HT2A`/`D2` CNS pharmacology, reactive epoxide/naphthoquinone bioactivation, discontinuation for suboptimal PK/efficacy, and unpublished human PK mandate `PK_SAFETY_BLOCK`.