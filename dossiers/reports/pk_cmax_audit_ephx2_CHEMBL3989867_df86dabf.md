<!-- task_key=pk_cmax_audit:ephx2_CHEMBL3989867 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

## Tier 10 PK & Cmax Audit: Bictegravir Sodium (`CHEMBL3989867`) vs. Soluble Epoxide Hydrolase (`EPHX2` / sEH)

### 1. Executive Verdict: `PK_REACHABLE_CHRONIC`
Bictegravir (`BIC`, `50 mg` oral once daily in Biktarvy) achieves steady-state **unbound plasma `Cmax,u ≈ 34.2 nM`** (`0.034 µM`) and **unbound `Ctrough,u ≈ 14.5 nM`**, with quantifiable **BBB/CSF unbound penetration (`~5.52 nM`)** and a terminal half-life of **`17.3 h`**. Against the docking/MD-derived potency anchor (`consensus_kcal = -11.281 kcal/mol`, `STABLE_BINDER`, theoretical $K_d \approx 5.3\text{ nM}$ at 298 K), chronic once-daily oral dosing reaches ~6.5× peak and ~2.7× trough free exposure. Two critical translational caveats apply: (i) zero experimental `EPHX2` bioactivity data exist (`chembl_total_nM_records = 0`), and a typical +2–3 kcal/mol docking overestimate would shift true $\text{IC}_{50}$ above `Cmax,u`; (ii) bictegravir is only marketed as a triple fixed-dose combination (FDC) with emtricitabine (`FTC`) and tenofovir alafenamide (`TAF`), requiring single-agent reformulation for non-HIV aging repurposing.

---

### 2. Human Clinical Dosing & Pharmacokinetics (FDA Label, EMA EPAR & PubMed)

| PK Parameter | Value (Bictegravir 50 mg QD) | Source / Notes |
| :--- | :--- | :--- |
| **Molecular Weight** | `449.38 g/mol` (free acid); `471.36 g/mol` (Na salt) | `50 mg` BIC = `52.5 mg` bictegravir sodium (FDA Biktarvy label) |
| **Clinical Regimen** | `50 mg` oral once daily (with or without food) | Biktarvy (`50 mg BIC / 200 mg FTC / 25 mg TAF`) |
| **Oral Bioavailability (`%F`)** | Absolute IV `%F` not determined in humans; **estimated `>61%`** | EMA EPAR (mass-balance/ADME); `Tmax = 2.0–4.0 h`; high-fat meal AUC ratio `1.24`, Cmax ratio `1.13` |
| **Total Steady-State `Cmax`** | **`6.15 µg/mL`** (CV `22.9%`) = **`13,685 nM`** (`13.69 µM`) | FDA Biktarvy label Table 5 (HIV-infected adults) |
| **Total Steady-State `Ctrough`** | **`2.61 µg/mL`** (CV `35.2%`) = **`5,808 nM`** (`5.81 µM`) | FDA Biktarvy label Table 5 |
| **Plasma Protein Binding / `fu`** | **`>99%`** bound (FDA); **`~99.75%`** bound (**`fu ≈ 0.0025`**) | FDA label; EMA/PMDA/NIH PK data (albumin & AAG) |
| **Unbound Plasma `Cmax,u`** | **`~34.2 nM`** (`~15.4 ng/mL`; `<137 nM` at `fu < 0.01`) | Calculated from `13,685 nM × 0.0025` |
| **Unbound Plasma `Ctrough,u`** | **`~14.5 nM`** (`~6.5 ng/mL`) | Calculated from `5,808 nM × 0.0025` |
| **Elimination Half-Life (`t1/2`)** | **`17.3 h`** (IQR `14.8–20.7 h`) | FDA label; CYP3A & UGT1A1 metabolism; `60.3%` feces / `35%` urine |
| **BBB / CSF Penetration** | CSF total **`6.9 ng/mL`** (`15.4 nM`); CSF unbound **`2.48 ng/mL`** (**`5.52 nM`**) | PMID `31784745` (`n = 15`, median plasma total `1837.1 ng/mL`); also PMID `34508640`, `32199329` |

---

### 3. Potency vs. Unbound Exposure & Target Validation (`EPHX2`)

* **Docking/MD Potency Comparison:** `consensus_kcal = -11.281 kcal/mol` (`STABLE_BINDER`) corresponds thermodynamically ($\Delta G = RT \ln K_d$, $RT \approx 0.592\text{ kcal/mol}$) to a theoretical $K_d \approx 5.3\text{ nM}$.
  * **Margin at uncalibrated $K_d$ (`5.3 nM`):** `Cmax,u / Kd ≈ 6.5×`; `Ctrough,u / Kd ≈ 2.7×`; `CSF unbound / Kd ≈ 1.0×`. Note that in HIV-1 MT-4 cells, bictegravir's antiviral `EC50` is `2.4 nM` (FDA label), proving that `~34 nM` unbound plasma exposure effectively drives low-nanomolar target engagement in vivo.
  * **Sensitivity to Docking Overestimation:** Scoring functions frequently overestimate affinity by `+2 to +4 kcal/mol`. A `+2.5 kcal/mol` error shifts true $K_d$ to `~360 nM`, which would exceed `Cmax,u` by >10-fold and downgrade the candidate to `PK_LOW_EXPOSURE`. Direct biochemical `EPHX2` $\text{IC}_{50}$ measurement is mandatory (`chembl_total_nM_records = 0`, `pubmed_novelty = []`).

---

### 4. ClinicalTrials.gov, Aging Relevance & Safety Assessment

* **Pre-fetched ClinicalTrials.gov (`clinical_trials_count = 5`) & PubMed:** Reviewed trials (`NCT05457530` [WITHDRAWN, Ph3], `NCT04734652` [COMPLETED, Ph2], `NCT03299049` [ACTIVE_NOT_RECRUITING, Ph3], `NCT04442737` [COMPLETED, Ph4], `NCT05719441` [RECRUITING, Ph2]) and PubMed PK/safety hits (`38032036`, `43050916`, `43012514`, `42968481`) all evaluate antiretroviral HIV regimens rather than `EPHX2` or aging/longevity endpoints. While `EPHX2` inhibition is linked in literature to mitigating age-related vascular/ER stress, no clinical or preclinical link exists between bictegravir and `EPHX2`.
* **Safety & Repurposing Constraints:** Chronic bictegravir `50 mg` QD is well tolerated in long-term HIV care, though Biktarvy carries an FDA Boxed Warning for **post-treatment acute exacerbation of hepatitis B** (attributable to `FTC`/`TAF` discontinuation in HIV/HBV-coinfected patients), plus `TAF`/`FTC`-associated renal monitoring and `BIC` inhibition of OCT2/MATE1 (increasing metformin AUC by `1.39×` and benignly raising serum creatinine). Repurposing for aging/sEH would require **single-agent bictegravir** development outside the Biktarvy FDC and wet-lab confirmation that `EPHX2` $\text{IC}_{50} \lesssim 30\text{ nM}$.