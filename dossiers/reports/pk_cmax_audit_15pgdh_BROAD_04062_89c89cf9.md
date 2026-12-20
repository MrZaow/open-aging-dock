<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04062 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Solcitinib (`CHEMBL3301606`, `GSK2586184`, `GLPG0778`; MW `389.46 g/mol`, `max_phase = 2.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is a discontinued oral **JAK1-selective inhibitor** (`IC50 = 6.6–9.8 nM`; `JAK2 = 67–300 nM`, `TYK2 = 219 nM`, `JAK3 = 408–539 nM`; `OpenFDA 404`). Phase 2 trials administered **50–400 mg BID PO with food** (`NCT01782664` psoriasis, `NCT01777256` SLE, `NCT02000453` UC), and Phase 1 explored up to `800 mg` (`NCT01687309`). Quantitative human oral `%F` is unpublished in retrieved EuropePMC, PubMed, or CT.gov records.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative human plasma `Cmax` (`ng/mL`/`nM`), `t1/2`, or `%` PPB (`fu`) metrics were published from completed Phase 1/2 PK studies (`NCT01278108`, `NCT01336244`, `NCT01687309`, `NCT01953835`). ChEMBL lists **zero 15-PGDH bioactivity** (`-10.006 kcal/mol` docking, `STABLE_BINDER`, `1.039 A` RMSD), leaving unbound target exposure uncharacterized.

### BBB Penetration & Tissue Distribution
With `MW = 389.46`, `ALogP = 3.23`, and `PSA = 79.60 A^2` (`HBD = 1`), no human CSF or brain PK data exist, and clinical development focused strictly on peripheral autoimmune tissues.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **7 trials** (**1 aging query** `NCT01777256`, **0 senescence**). **`NCT01777256`** (Phase 2 SLE; `PMID:27055521`) was halted early due to futility AND **elevated liver enzymes (DILI) in `6/50` treated patients (`12%`), including `1` confirmed and `1` suspected case of DRESS syndrome** (drug reaction with eosinophilia and systemic symptoms). This DILI/DRESS signal triggered **immediate dosing cessation** and premature termination of the ulcerative colitis trial `NCT02000453` (`PMID:28790099`, `PMID:28158411`), which also cited a statin DDI finding from `NCT01953835`; psoriasis Phase 2b `NCT01782664` (`PMID:26785220`) likewise closed development (`14/51` AEs at 400 mg BID).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Clinical **drug-induced liver injury (`12%`) and confirmed/suspected DRESS syndrome** forcing program-wide termination (`PMID:27055521`, `PMID:28790099`), compounded by statin DDI liability and unpublished PK, completely block repurposing.