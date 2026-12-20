<!-- task_key=pk_cmax_audit:rock2_CHEMBL2106689 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Glisindamide -> ROCK2 (`rock2_CHEMBL2106689`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical Development**: Discontinued legacy Phase 2 **acyl-amino-alkyl-sulfonylurea** hypoglycemic agent (`CHEMBL2106689`, CAS `71010-45-2`, `max_phase=2.0`). **OpenFDA returned not found**, **ClinicalTrials.gov returned `0` trials**, and **EuropePMC returned `0` hits** for `"glisindamide" OR "71010-45-2"`.
- **Human PK Gaps**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `fu`/protein binding, `t1/2`, or CSF/BBB PK** data exist in any queried public API (`MW 484.58`, `ALogP 2.92`, **`PSA = 124.68 Å²`**, `HBD = 3`, `QED 0.58`). High polar surface area (`124.7 Å²` with `3` H-bond donors and an acidic sulfonylurea) strongly disfavors passive BBB penetration.

## 2. ChEMBL Properties and Class Safety Notes
- **ChEMBL (`CHEMBL2106689`)**: `max_phase=2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations. **Zero mechanism, indication, drug-warning, or bioactivity records** exist in ChEMBL (zero `ROCK2` data; docking `-10.261 kcal/mol`, `md_verdict: null`).
- **Class Context**: Structurally related to second-generation sulfonylurea secretagogues (pancreatic β-cell `SUR1`/`KATP` channel blockers; distinct from the non-sulfonylurea meglitinide analog `HB 699`, `PMID:11139449`, `PMID:2506069`), carrying intrinsic hypoglycemia risk in non-diabetic individuals if systemic levels are achieved.

## 3. Audit Conclusion
- Complete absence of published human PK (`Cmax`, `%F`, `fu`, `t1/2`), `0` clinical trials, `0` EuropePMC literature, high `PSA 124.7 Å²`, and zero ROCK2 potency mandate `PK_LOW_EXPOSURE`.