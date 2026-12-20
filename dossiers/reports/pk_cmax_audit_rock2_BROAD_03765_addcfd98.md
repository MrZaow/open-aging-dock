<!-- task_key=pk_cmax_audit:rock2_BROAD_03765 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Risperidone -> ROCK2 (`rock2_BROAD_03765`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `2–8 mg/day` orally (target `4–8 mg/day`, max `16 mg/day` in schizophrenia; `0.5 mg BID` starting in elderly/renal/hepatic impairment, OpenFDA).
- **Bioavailability (%F) & Active Moiety**: Absolute oral bioavailability is **`70%`** (`CV 25%`, tablet `94%` vs solution, no food effect, `Tmax = 1 h`, `t1/2 = 3 h` in CYP2D6 EMs / `20 h` in PMs; active metabolite `9-hydroxyrisperidone` `t1/2 = 21–30 h`, OpenFDA).
- **Total & Unbound Plasma Cmax**: At `4 mg` single oral dose (`PMID:17381666`, `PMID:29404931`), parent **`Cmax = 32.4–36.7 ng/mL` (`78.9–89.4 nM` at MW `410.49`)**; steady-state active moiety (`risperidone + 9-OH-risperidone`) averages `~38.6 ng/mL` (`~92 nM`, PMID:40854788; `7–13 ng/mL` at `2–3 mg` maintenance, PMID:43010320). Plasma protein binding is **`90%`** for parent (`fu = 0.10`; `77%` for 9-OH-risperidone, OpenFDA) -> **unbound parent `Cmax ~7.9–8.9 nM`** (`~10–25 nM` unbound active moiety).
- **BBB / CSF Penetration**: `ALogP 3.59`, `PSA 64.16 Å²`, `HBD 0`; however, both risperidone and paliperidone are **P-gp substrates** exhibiting `4–5.4-fold` regional BBB efflux asymmetry (highest efflux in cerebellum, PMID:26809840; blood-brain/CSF distributional impairment, PMID:15502010; large-animal CSF tracks unbound brain levels, PMID:22899853).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL85`)**: Phase `4`, `oral=true`, `parenteral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `1993`, `MW 410.49`, `ALogP 3.59`, `PSA 64.16`, `0` Ro5 violations, `QED 0.66`.
- **Known Targets vs. ROCK2**: Sub-nanomolar **5-HT2A (`CHEMBL224`)** (`Ki = 0.16 nM`, `pChEMBL = 9.80`), **D2 (`CHEMBL217`)** (`Ki = 0.44 nM`), **α1-adrenergic (`CHEMBL2094251`)** (`Ki = 0.69 nM`), and **5-HT7 (`CHEMBL3223`)** (`Ki = 1.4 nM`) antagonist. Zero `ROCK2` (`CHEMBL2973`) bioactivity across `1,723` ChEMBL records (rat brain study showed RhoA activation rather than inhibition, PMID:27302765); docking `-10.441 kcal/mol` (`md=None`).
- **Safety Blockers**: FDA **Boxed Warning** for **increased mortality in elderly patients with dementia-related psychosis** (OpenFDA), plus extrapyramidal symptoms/dystonia, neuroleptic malignant syndrome (PMID:36072922), hyperprolactinemia (`57.7%`, PMID:29112001), and NAFLD/metabolic syndrome (PMID:33302598).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `607` total trials (`64` in elderly/dementia/psychiatric cohorts); zero `ROCK2` endpoints.
- **Conclusion**: FDA Boxed Warning for geriatric mortality, severe D2/5-HT2A/α1 neuro-metabolic toxicity, P-gp brain efflux, and `~8–9 nM` unbound parent `Cmax` dictate `PK_SAFETY_BLOCK`.