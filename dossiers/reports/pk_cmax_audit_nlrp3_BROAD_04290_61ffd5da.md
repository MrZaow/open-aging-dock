<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04290 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Clinical PK Audit: Tecovirimat (`BROAD_04290`) for NLRP3

## 1. Compound & Target Overview
- **Candidate**: Tecovirimat (TPOXX; `BROAD_04290`, PubChem CID `16124688`, CAS `869572-92-9` / `816458-31-8`)
- **Physicochemical Properties**: MW `376.3 g/mol`, `XLogP = 2.6`, `1` rotatable bond
- **Approved Indication**: Smallpox / orthopoxvirus antiviral (VP37 envelope protein inhibitor); **Launched**
- **Target**: `NLRP3` (NACHT, LRR and PYD domains-containing protein 3), consensus docking score `-9.43 kcal/mol` (`md_verdict: null`)

## 2. Human Dosing & Pharmacokinetics (FDA TPOXX Label & EMA EPAR)
- **Standard Oral Regimen**: `600 mg` every 12 h (BID) for `14 days` (adults `40 to <120 kg`; `600 mg` TID if `≥120 kg`), administered within 30 min of a moderate/high-fat meal (`~600 kcal`, `~25 g` fat).
- **Oral Bioavailability (`%F`)**: Absolute human `%F` has **not been determined**. Cross-study comparison of FDA label steady-state oral (`600 mg` BID fed: `AUC0-24hr = 29,816 hr·ng/mL`, `CL/F = 31 L/hr`) vs. IV (`200 mg` BID: `AUC0-24hr = 39,405 hr·ng/mL`, `CL = 13 L/hr`) implies `~25–42%` apparent human oral bioavailability. Preclinical `%F` is `~45%` (mice), `~15%` (rabbits), and `~50%` (NHPs). Food increases oral `AUC24hr` by `~39%` relative to fasting.
- **Peak Plasma Concentration (`Cmax`) & Trough (`Ctrough`)**:
  - **Total steady-state `Cmax`** (`600 mg` BID fed, `<120 kg`, FDA label `n=46`, CV `32%`): **`2,159 ng/mL`** = **`5,737 nM` (`5.74 µM`)** (healthy volunteer literature/EMA pools report `2,106–2,209 ng/mL`).
  - **Plasma Protein Binding**: `77–82%` bound → unbound fraction **`fu = 0.18–0.23`** (midpoint `0.205`).
  - **Unbound `Cmax`**: **`1,033–1,320 nM` (`1.03–1.32 µM`)** (midpoint **`1,176 nM` / `1.18 µM`**).
  - **Steady-state `Ctrough` (`Ctau`)**: `845 ng/mL` (`2,246 nM` total) → **`404–517 nM` (`0.40–0.52 µM`) unbound**.
- **Absorption, Half-Life & Elimination**: Median `Tmax = 6 h` (range `2–24 h`); terminal `t1/2 = 19 h` (CV `29%`) oral (`21 h` IV); steady state achieved by Day `4–6`. Metabolized by amide hydrolysis and glucuronidation (`UGT1A1`, `UGT1A4`); excreted `73%` in urine (metabolites) and `23%` in feces.
- **BBB / CNS Penetration**: Crosses the BBB in preclinical species (EMA EPAR reports measurable brain tissue and CSF levels in monkeys dosed at `300 mg/kg/day`, mean CSF `~143 ng/mL`), consistent with favorable passive permeability (`MW 376.3`, `XLogP 2.6`, `1` rotatable bond), though human CSF/brain `Kp,uu` is unquantified.

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Potency vs. Unbound Exposure**: No published experimental `IC50`/`Ki` exists linking tecovirimat to `NLRP3` inflammasome inhibition. Assuming the `-9.43 kcal/mol` consensus docking score translates to sub-micromolar to low-micromolar potency (`~0.1–1 µM`), human steady-state unbound `Cmax` (`1.03–1.32 µM`) and `Ctrough` (`0.40–0.52 µM`) at `600 mg` BID fed would cover that predicted range across the dosing interval.
- **ClinicalTrials.gov Audit**: None of the registered tecovirimat trials evaluate aging, longevity, or `NLRP3`/inflammaging; all target orthopoxviruses (smallpox/mpox/vaccinia) or healthy-volunteer PK/safety, including `28-day` oral PK/safety (`NCT04971109`, `NCT04957485`), `21-day` escalating PK (`NCT00431951`), `>120 kg` PK (`NCT04392739`), and Phase 3/4 efficacy/safety (`NCT02474589`, `NCT05597735`, `NCT05559099`, `NCT06156566`, `NCT05534984`, `NCT06442501`). In the FDA Phase 3 healthy adult trial (`n=359`, ages `18–79`, `10%` aged `≥65 years`), age did not significantly alter PK.

## 4. Safety & Chronic Feasibility Assessment
- **Short-Term Human Tolerability (14–28 days)**: Well tolerated; most frequent AEs (`≥2%`) are headache, nausea, abdominal pain, and vomiting. Negative in hERG (`≤30 µM`) with no clinically relevant QTc prolongation; non-genotoxic. Co-administration with repaglinide can cause mild-to-moderate hypoglycemia.
- **Chronic Repurposing Constraints**:
  1. **No chronic (>28-day) human safety or carcinogenicity studies**: Approved strictly for `14-day` acute antiviral therapy (longest human trials are `28 days`).
  2. **Narrow nonclinical CNS safety margin**: Dog repeat-dose toxicology showed non-adverse tremors at `100 mg/kg` (`~1×` human `Cmax`) and tonic-clonic convulsions in one dog at `300 mg/kg` (`~4×` human `Cmax`); male mouse testicular toxicity occurred at `24×` human AUC.

## 5. Verdict: `PK_PULSE_ONLY`
Tecovirimat achieves `~1.03–1.32 µM` unbound `Cmax` (`0.40–0.52 µM` unbound `Ctrough`) with a `19 h` half-life on `600 mg` BID fed dosing, putting putative sub-µM `NLRP3` potency well within clinical PK reach. However, unvalidated `NLRP3` pharmacology, restriction to `14–28 day` dosing, absence of carcinogenicity/chronic human safety data, and a `1×–4×` `Cmax` preclinical CNS tremor/seizure margin limit feasibility to short-course or pulsed evaluation rather than chronic daily geroprotective dosing.