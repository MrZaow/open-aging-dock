## Target & Candidate Overview
- **Target**: `hsd11b1` (11-beta-hydroxysteroid dehydrogenase 1, `CHEMBL4235`).
- **Candidate**: `BROAD_01547` — **Dydrogesterone**, `CHEMBL1200853`, PubChem CID `9051`, CAS `152-62-5`, Launched (`max_phase = 4.0`, oral).
- **Docking Summary**: Ensemble Vina `-10.995 kcal/mol`, `max_tanimoto=0.2024`, QED `0.7142`, 14 contacts / 1 polar contact.

## Oral Bioavailability, PK Realism & Safety Audit
- **ChEMBL / PubMed**: `Progesterone receptor AC50 = 9.6 nM`, `AR AC50 = 120 nM` (lacks GR/estrogenic agonism); `0 / 1,382` active PubChem assays; `0` PubMed HSD11B1 hits.
- **Oral Bioavailability & First-Pass Reality**: Absolute oral `%F` is **~28%** due to extensive first-pass reduction to active metabolite **20alpha-dihydrodydrogesterone (DHD)**: parent `Cmax` is only **2.9–3.6 ng/mL** (`~9.3–11.5 nM` total) vs DHD `Cmax ~ 77–88 ng/mL` (`~245–280 nM` total). At **`>90%` PPB (`fu < 0.10`)**, **parent unbound `Cmax,u` is `< 1.2 nM`** (vs `PR AC50 = 9.6 nM`)!
- **Safety Considerations**: Lower VTE risk than medroxyprogesterone, but progestogen class carries **intracranial meningioma** association (PMID `38537944`) and endocrine/progestogenic effects.

## Regimen Classification & Verdict
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** / **`UNCERTAIN_NEEDS_DATA`** — requires OpenMM MD and biochemical `11beta-HSD1` IC50 on **both parent dydrogesterone and major metabolite DHD** (`Cmax,u < 1.2 nM` for parent makes direct parent engagement unlikely).