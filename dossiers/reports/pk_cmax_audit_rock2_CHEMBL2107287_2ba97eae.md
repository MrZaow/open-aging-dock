<!-- task_key=pk_cmax_audit:rock2_CHEMBL2107287 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Flumeridone -> ROCK2 (`rock2_CHEMBL2107287`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Evidence and PK Audit Across Live APIs
- **Regulatory & Clinical Trial Status**: **OpenFDA returned 404** (`not_found_or_404` for `FLUMERIDONE` and `R-45,486`). **ClinicalTrials.gov v2 returned `0` trials**, and **EuropePMC returned `0` publications** across `"flumeridone"`, `"R-45486"`, `"R45486"`, and `"R 45486"`.
- **Human Dose, %F, Cmax, fu, and BBB**: **Completely unverified / absent** across all four queried databases. No human clinical dose, route (`oral=false`, `parenteral=false`, `topical=false` in ChEMBL), plasma `Cmax`, `%F`, `fu`, `t1/2`, or CSF/BBB measurements exist in public APIs.

## 2. ChEMBL Properties and Bioactivity
- **ChEMBL (`CHEMBL2107287`)**: Annotated as `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `MW = 443.91`, `ALogP = 3.49`, `PSA = 78.82 Å²`, `HBA = 5`, `HBD = 2`, `0` Ro5 violations, `QED = 0.50`.
- **Targets vs. ROCK2**: Zero mechanism-of-action entries, zero drug warnings, zero `hERG` records, and zero `ROCK2` bioactivity. The only `2` ChEMBL records (`CHEMBL4651402`, 2021) are negative high-throughput Vero-6 SARS-CoV-2 cytotoxicity screen entries (`IC50 > 19,952.6 nM` / `> 20,000 nM`). Docking score `-10.273 kcal/mol` (`md_verdict: null`) is unsupported by experimental PK or target potency.

## 3. Audit Conclusion
- Total absence of human clinical PK (`Cmax`, `%F`, `fu`, dose), `0` NCT trials, `0` EuropePMC articles, and `0` FDA records dictates `PK_LOW_EXPOSURE`.