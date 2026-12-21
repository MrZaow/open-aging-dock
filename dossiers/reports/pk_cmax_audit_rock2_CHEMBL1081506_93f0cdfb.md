<!-- task_key=pk_cmax_audit:rock2_CHEMBL1081506 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Talniflumate -> ROCK2 (`rock2_CHEMBL1081506`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Prodrug PK, and Human Plasma Exposure
- **Clinical Regimen & Status**: Phthalidyl ester **prodrug of niflumic acid** (`BA 7602-06`, `Somalgen`, `CHEMBL1081506`, `max_phase=2.0` in ChEMBL; marketed outside US for RA/OA, OpenFDA label not found, `30` FAERS reports). Standard oral doses are **`370 mg` to `740 mg`** (`PMID:27879193`, `PMID:32095470`, `PMID:21327911`).
- **Human Plasma Cmax & Solubility Limits**:
  - **`740 mg` single oral dose** (`n=23` healthy men, `PMID:32095470` / `PMC7033407`): talniflumate **`Cmax = 230.9 ± 113.5 µg/L` (`557.3 nM` total at MW `414.34`)**, `Tmax = 3.0 ± 1.2 h`, `AUCinf = 1,100.9 ± 621.9 µg·h/L`, with strong **`CYP2C9` (`rs17847036`) and `ABCA4` (`rs11165069`) pharmacogenomic variance**.
  - **`370 mg` single oral dose** (`PMID:27879193`): active metabolite **niflumic acid `Cmax = 286.8 ± 193 µg/L` (Somalgen) to `290.7 ± 199 µg/L` (Flumagen)**, `AUClast = 1,151–1,154 µg·h/L`.
  - Practically water-insoluble (`0%` dissolution without surfactant across pH 1.2–6.8; `Mg(OH)2` co-administration doubles `Cmax` `2.0x` and `AUC` `1.9x`, `PMID:21327911`). Human `%F`, `PPB`/`fu`, `t1/2`, and CSF levels are unpublished in retrieved sources.
- **BBB Profile**: `MW 414.34`, `ALogP 4.87`, `PSA 77.52 Å²`, `HBD 1`, `0` Ro5 violations (`QED 0.61`).

## 2. ChEMBL Potency and NSAID Safety Blockers
- **Targets vs. ROCK2**: Inhibits **PDE4D (`CHEMBL288`, `AC50 = 5,200 nM`, `pChEMBL = 5.28`)** alongside COX inhibition via niflumic acid (`PMID:32095470`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.171 kcal/mol`.
- **Safety Blockers**: Systemic niflumic acid release carries **NSAID-class GI irritation, gastric ulceration, and upper/lower GI bleeding** risks (`PMID:32095470`, `PMID:37529187`, `PMID:38968495`), making chronic geriatric repurposing unsafe alongside poor/erratic prodrug dissolution.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` trials (`NCT06777537` Phase 4 breast cancer neoadjuvant; `NCT02384928` unrelated pharmacopuncture); `0` aging trials.
- **Conclusion**: Chronic NSAID GI ulcer/bleeding liability, erratic `0%` surfactant-free dissolution (`CYP2C9` variance), `5.2 µM` PDE4D hit, and zero ROCK2 potency enforce `PK_SAFETY_BLOCK`.