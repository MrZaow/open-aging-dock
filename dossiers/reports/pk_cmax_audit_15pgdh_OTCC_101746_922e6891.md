<!-- task_key=pk_cmax_audit:15pgdh_OTCC_101746 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 PK Cmax Audit: Sesamolin (`15pgdh_OTCC_101746`)

### 1. Compound & Target Summary
- **Candidate**: Sesamolin (`OTCC_101746` | PubChem CID: `101746` | ChEMBL: `CHEMBL2059646` | CAS: `526-07-8`)
- **Structure / Physicochemistry**: $\text{C}_{20}\text{H}_{18}\text{O}_7$, MW `370.36–370.4 g/mol`, XLogP `3` (ALogP `2.88`), TPSA `64.61 Å²`, HBD `0`, HBA `7`, Rotatable Bonds `3`, Lipinski Ro5 violations `0`, QED `0.82`.
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`), consensus docking `-9.756 kcal/mol` (`md_verdict: null`).

---

### 2. Oral Dosing Regimen, Bioavailability (`%F`), and ADME
- **Regulatory Status & OTC/Dietary Dosing**: Sesamolin has **no FDA or EMA drug label**. Human exposure occurs via sesame seeds/oil/tahini (e.g., `50 g/day` tahini in clinical trials) or OTC sesame lignan extracts (commonly standardized to sesamin/episesamin at `50 mg/day` in `PMID:24014208` or `74–112 mg/day` in `NCT05678439`). **No human clinical PK study has evaluated isolated pure sesamolin (`PMID:34641392`).**
- **Oral Bioavailability (`%F`)**: **Uncharacterized in humans; low (`<25%` absorbed) in rodents.** In rats fed 1% dietary sesamolin for 2 weeks (`PMID:9614163`), **~75% of ingested sesamolin was excreted unmetabolized in feces**, none was detected in urine, and absorbed fraction was rapidly converted into **sesamol and sesamolinol** excreted primarily as **sulfate and glucuronide conjugates**. Plasma concentrations of sesamolin and its metabolites were lower than in liver or kidney (`PMID:9614163`). Poor aqueous solubility is explicitly cited as a major barrier to in vivo and clinical efficacy (`PMID:34641392`).

---

### 3. Human Plasma `Cmax` (Total & Unbound), Half-Life, and BBB Penetration
- **Sesamolin Human `Cmax` & `t1/2`**: Direct human plasma `Cmax`, `AUC`, `fu`, and `t1/2` for isolated sesamolin are **not reported** in PubMed/EuropePMC (`PMID:34641392`).
- **Class Analog Benchmark (Sesamin / Episesamin)**:
  - In a 28-day healthy-volunteer multiple-dose PK trial (`PMID:24014208`, `50 mg/day` sesamin/episesamin 1:1), sesamin and episesamin peaked at `Tmax = 5.0 h`, reaching steady state by Day 7 with no accumulation; the primary catechol metabolite SC-1 had `t1/2 = 2.4 h` and episesamin `t1/2 = 7.1 h`.
  - Literature human plasma `Cmax` values for parent sesamin after `50 mg` sesame lignans or `50 g` sesame seeds are low (**~8–100 nM total**), with circulating species dominated by phase II conjugates rather than unconjugated parent lignan.
- **Unbound `Cmax` Estimate**: Human plasma protein binding (`fu`) for sesamolin has **not been experimentally determined**. Given `XLogP = 3.0`, high lipophilicity, and low total plasma exposure inferred from `<25%` rat absorption and class benchmarks (~8–100 nM total for sesamin), unbound human `Cmax` of parent sesamolin at dietary/OTC doses is inferred to be **low-nanomolar to sub-nanomolar (`<1–10 nM`)**.
- **BBB Penetration**: Physicochemical descriptors (`MW 370.4`, `TPSA 64.61 Å²`, `HBD 0`, `XLogP 3`) fall within classical CNS-permeable limits, and preclinical rodent/cellular neuroprotection models demonstrate CNS pharmacodynamic effects (`PMID:23674992`, `PMID:13130514`, `PMID:15308287`). However, quantitative human CSF/brain `Kp,uu` is unmeasured.

---

### 4. Target Potency Comparison & ClinicalTrials.gov Review
- **15-PGDH Potency Gap**: Neither ChEMBL (`CHEMBL2059646`, 9 weak/unchecked bioactivity records including an unchecked `IC50 = 200,000 nM`) nor PubMed reports an experimentally validated `IC50`/`Kd` of sesamolin against 15-PGDH. Even if docking (`-9.756 kcal/mol`) translated into moderate micromolar or high-nanomolar inhibition (e.g., `0.5–10 µM`), inferred unbound human plasma exposure (`<1–10 nM`) falls **100- to 1,000-fold short** of achieving chronic target coverage.
- **ClinicalTrials.gov**:
  - **Sesamolin trials (`2` total, both COMPLETED, Phase NA, dietary tahini)**:
    - `NCT05396079`: *Effect of Tahini in Oxidative Stress and Endothelial Function in Diabetes* (`50 g` tahini).
    - `NCT04608747`: *Tahini, Antioxidant Status and Endothelial Function* (`50 g` tahini in 20 healthy males).
  - **Aging / Antioxidant Analog Trials (Sesamin)**:
    - `NCT01752868` (COMPLETED): *Can Fish Oil and Phytochemical Supplements Mimic Anti-Aging Effects of Calorie Restriction?* (multi-ingredient supplement including sesamin).
    - `NCT05678439` (COMPLETED): *Effects of Sesamin on Sleep Quality and Antioxidative Status* (`37–56 mg` sesamin × 2/day).
  - None evaluate purified sesamolin PK or 15-PGDH / prostaglandin $\text{E}_2$ target engagement.

---

### 5. Verdict: `PK_LOW_EXPOSURE`
Sesamolin exhibits poor aqueous solubility, `<25%` oral absorption in rats (`~75%` fecal excretion, `PMID:9614163`), extensive first-pass conversion to sesamol/sesamolinol conjugates, no verified human PK dataset for isolated sesamolin (`PMID:34641392`), and class-analog total human plasma `Cmax` (`~8–100 nM` for sesamin) that translates to sub-nanomolar/low-nanomolar unbound exposure. Without validated 15-PGDH biochemical potency or bioavailability-enhanced formulation (e.g., lipidic nanoemulsion/SNEDDS) plus human PK confirmation, systemic/CNS 15-PGDH engagement cannot be reached via OTC dosing.