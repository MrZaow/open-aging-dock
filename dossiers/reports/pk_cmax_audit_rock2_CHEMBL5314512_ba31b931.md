<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314512 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Civorebrutinib -> ROCK2 (`rock2_CHEMBL5314512`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Regulatory & Registry Status**: `CIVOREBRUTINIB` (`WS-413`, `NCI-C203032`, `CHEMBL5314512`, PubChem CID `132162130`) is an unapproved investigational BTK inhibitor (`INN PL129`) annotated as `max_phase=2.0` for `neoplasm` in ChEMBL (`oral=false`, `parenteral=false`, `first_approval=None`).
- **OpenFDA & ClinicalTrials.gov**: OpenFDA returned `not_found_or_404`. ClinicalTrials.gov queries for `CIVOREBRUTINIB`, `WS-413`, and PubChem code synonyms returned **`0` studies**.
- **Human PK Parameters (%F, Cmax, fu, BBB)**: EuropePMC searches for `"civorebrutinib"`, `"WS-413"`, and CAS `2155853-43-1` yielded **zero compound-specific PK, dosing, or clinical studies** (only `1` general multiple sclerosis review `PMID:42814369`). Thus, **human dose, `%F`, total & unbound `Cmax`, `fu`, `t1/2`, and CSF concentrations are completely unquantified**. Furthermore, high topological polar surface area (**`PSA 136.08 Å²`**, `HBD 2`, `HBA 8`, `MW 463.93`, `ALogP 3.72`) disfavors passive BBB penetration.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5314512`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.55`.
- **Targets vs. ROCK2**: ChEMBL has **`0` bioactivity records, `0` annotated mechanisms, `0` drug warnings, and `0` ROCK2 potency measurements** (docking `-10.26 kcal/mol`, `md_verdict: null`).

## 3. Audit Conclusion
- Complete absence of published human dosing, plasma `Cmax`, `%F`, `fu`, clinical trial data, and experimental ROCK2 potency establishes `PK_LOW_EXPOSURE`.