<!-- task_key=pk_cmax_audit:rock2_CHEMBL4114766 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Atuzabrutinib (PRN473 / SAR444727) -> ROCK2 (`rock2_CHEMBL4114766`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Route of Administration, and Human Plasma Exposure
- **Clinical Regimen & Route**: Investigated clinically solely as a **topical `5%` gel** applied twice daily in mild-to-moderate atopic dermatitis (Phase 2a `NCT04992546`, `N=39` randomized split-lesion 14d then open-label Days 15–42; `OpenFDA` not found; `ChEMBL oral=false`, `parenteral=false`).
- **Human Systemic Exposure (`NCT04992546` Results)**:
  - **Plasma `Cmax` of SAR444727 was `0 ng/mL`** across all sampled visits: Day 1 at 4 h post-dose (`n=36`, value `0`, SD `0.096 ng/mL`), Day 15 at 1 h post-dose (`n=31`, value `0`, SD `0.152 ng/mL`), and Day 43 at 12 h post-dose (`n=35`, value `0`, SD `0.035 ng/mL`), confirming **negligible systemic absorption** from topical administration.
  - No human oral clinical trials exist (`PMID:31899567` tested oral `~15 mg/kg` only in dogs; `PMID:38968150` tested `80 mg/kg` oral gavage only in mice). Human `%F`, `t1/2`, and plasma protein binding (`fu`) are unpublished.
- **Physicochemical & BBB Limits**: **`MW = 539.62`**, **`ALogP = 5.67`**, **`PSA = 122.95 Å²`**, `HBA = 8`, `HBD = 1` (**`2` Ro5 violations**, **`QED = 0.26`**) strongly disfavor both oral absorption and passive BBB penetration; no human CSF PK exists.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4114766`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `69` activity records.
- **Primary Kinase Targets vs. ROCK2**: Reversible covalent inhibitor of **BTK (`IC50 = 1.8 nM`, `pChEMBL = 8.74`, `CHEMBL5251`)**, **BMX (`1.8 nM`)**, **TEC (`1.9 nM`)**, **BLK (`2.2 nM`)**, **TXK (`3.4 nM`)**, and **ERBB4 (`22.0 nM`)** (`EGFR 368 nM`, `ITK 303 nM`). Zero experimental `ROCK2` bioactivity in ChEMBL (docking `-10.503 kcal/mol`); `KCNH2` (`hERG`) has only an unquantified `%` inhibition record.
- **Clinical Efficacy & Safety**: Topical atuzabrutinib showed **no exploratory efficacy benefit over vehicle** (`PMID:40335015`, `PMID:42942140`), with `0` SAEs and `0` deaths in `NCT04992546` (`7/39` DB TEAEs, `12/38` OL TEAEs).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` total trial (`NCT04992546`), `0` aging trials.
- **Conclusion**: Topical-only clinical development yielding `~0 ng/mL` human systemic `Cmax`, `2` Ro5 violations (`PSA 122.95 Å²`), and zero ROCK2 data establish `PK_LOW_EXPOSURE`.