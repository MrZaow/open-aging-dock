<!-- task_key=pk_cmax_audit:rock2_CHEMBL4594250 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Netarsudil -> ROCK2 (`rock2_CHEMBL4594250`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Soft-Drug Clearance, and Human Plasma Exposure
- **Clinical Dosing Regimen**: Approved solely as `0.02%` ophthalmic solution (`Rhopressa`), `1 drop` in affected eye(s) once daily in the evening (PMID:34283471, PMID:29199013, OpenFDA). No oral or systemic human formulation exists (`oral=false`, `topical=true`).
- **Soft-Drug Esterase Metabolism & Systemic Cmax**: Designed as a soft-drug hydrolyzed rapidly by ocular and plasma esterases to its active metabolite `netarsudil-M1` (`AR-13503`) (PMID:28609185, OpenFDA). In `18` healthy volunteers dosed bilaterally once daily for 8 days (OpenFDA / `NCT01997879`), **all plasma netarsudil concentrations were below LLOQ (`<0.100 ng/mL` = `<0.22 nM` at MW `453.54`)** on Day 1 and Day 8, and only `1` subject had a single detectable `AR-13503` level (`0.11 ng/mL`) at 8 h on Day 8. Human `%F` and plasma protein binding `%` are uncharacterized for systemic administration.
- **BBB Penetration**: Preclinical mouse i.p. administration demonstrates brain permeability and tau/ptau181 reduction (`PMID:42123112`), but clinical ophthalmic dosing yields negligible systemic (`<0.22 nM`) and therefore negligible human CNS exposure.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL4594250`)**: Phase `4`, `oral=false`, `topical=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2017`, `MW 453.54`, `ALogP 4.89`, `PSA 94.31`, `0` Ro5 violations, `QED 0.39`.
- **Potent Target Activity**: Directly inhibits human **ROCK2** (`Ki = 1.0–4.2 nM`, `pChEMBL = 8.38–9.00`; `IC50 = 8.0–11.2 nM`, `pChEMBL = 7.95–8.10`) and **ROCK1** (`Ki = 1.0 nM`, `IC50 = 5.5–32.6 nM`) plus NET (PMID:28609185).
- **Safety**: Systemic tolerability is unestablished; ocular adverse events are frequent, including conjunctival hyperemia (`50–53%` QD in ROCKET-1/2, PMID:29199013), cornea verticillata (`41.2%` with `30.5%` ocular AE discontinuation at 12 months, PMID:42928887), reticular epithelial edema (PMID:41438161, PMID:35854963), conjunctival fragility/inflammation (PMID:41675443, PMID:41068449), and in vitro corneal epithelial cytotoxicity at `≥1% v/v` (PMID:41580559).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `47` total trials (`3` in aging search: `NCT07325240`, `NCT04057053`, `NCT07074782`; PK/safety `NCT01997879`), all ophthalmic/glaucoma/corneal; zero systemic or non-ocular aging trials.
- **Conclusion**: Despite `1 nM` ROCK2 potency, topical ophthalmic soft-drug design and esterase clearance restrict systemic `Cmax` below `0.22 nM` (`PK_LOW_EXPOSURE`).