<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00277 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK Audit: Alpelisib (`nlrp3_BROAD_00277`)

**Verdict: `PK_SAFETY_BLOCK`**  
*Target:* NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`) | *Candidate:* **Alpelisib** (BYL719; `CHEMBL2396661`; `DB12015`; CAS `1217486-61-7`) | *Phase:* Launched (2019; `NDA212526` Piqray, `NDA215039`/`NDA218466` Vijoice) | *Consensus Score:* `-9.367 kcal/mol`

## 1. Executive Summary

Alpelisib is an oral α-selective class I PI3K inhibitor approved for *PIK3CA*-mutated HR+/HER2− breast cancer (**Piqray 300 mg PO QD fed**) and *PIK3CA*-related overgrowth spectrum (**Vijoice 250 mg QD fed** adults; **50 mg QD fed** pediatric initial dose). Under fed conditions, **oral bioavailability exceeds 99%** (model-estimated; ~68.7% fasted), plasma protein binding is **89% (`fu = 0.11`)**, and steady-state `Cmax,total` reaches **2,480 ng/mL (5,617.5 nM)** in the FDA SOLAR-1 popPK model (**2,900 ng/mL / 6,568.8 nM** NCA geomean, EMA/TGA). Thus, steady-state unbound peak **`Cmax,u` is 617.9 nM (0.618 µM)** to **722.6 nM (0.723 µM)**.

While `Cmax,u` clears a hypothetical **100 nM** threshold (6.2–7.2×), it falls below **1 µM** (0.62–0.72×) and >13× below **10 µM** (0.062–0.072×), and **zero direct NLRP3 bioactivity assays exist in ChEMBL** (`CHEMBL2396661`: 524 activities, 0 NLRP3). **Chronic NLRP3 repurposing is blocked by primary PI3Kα potency and severe safety liabilities (`PK_SAFETY_BLOCK`)**: biochemical **PI3Kα `IC50 = 5.0 nM`** (`CHEMBL4005`) is over-engaged **124×** at 300 mg QD (and **14–20×** even at 50 mg), causing severe hyperglycemia (**63.7%** all-grade / **36.6%** Grade 3–4 in SOLAR-1), fatal ketoacidosis/HHNKS, SCARs, pneumonitis, and colitis/diarrhea. Intact-BBB penetration is negligible. Crucially, under hyperglycemic conditions mimicking drug-induced dysglycemia, **100 nM alpelisib *activated* NLRP3/MyD88/IL-1β signaling** in human cardiomyocytes (`PMID: 42074235`).

## 2. Molecular Identity & Physicochemical Profile

| Property | Value | Source |
| :--- | :--- | :--- |
| **SMILES** | `Cc1nc(NC(=O)N2CCC[C@H]2C(N)=O)sc1-c1ccnc(C(C)(C)C(F)(F)F)c1` | `CHEMBL2396661` (verified match) |
| **InChIKey / Formula / MW** | `STUWGJZDJHPWGZ-LBPRGKRZSA-N` / `C19H22F3N5O2S` / **441.48 g/mol** | `CHEMBL2396661` |
| **ALogP / TPSA / HBD / HBA / RTB** | `3.84` / `101.21 Å²` / `2` / `5` / `4` (Ro5: `0`; QED: `0.75`) | `CHEMBL2396661` |
| **BCS Class / pKa / B:P** | **BCS II** (low solubility >pH 2, high perm.) / pKa **~3.3, ~9.4** / B:P **1.03** | EMA EPAR; FDA review |

## 3. Clinical Dosing & Human PK Parameter Table

| Parameter | Value / Clinical Profile | Source |
| :--- | :--- | :--- |
| **Approved Doses** | Piqray **300 mg QD fed**; Vijoice **250 mg QD fed** (adult), **50 mg QD fed** (ped. 2–<18 y; ↑125 mg if ≥6 y at 24 wk) | FDA `NDA212526`, `NDA215039`/`NDA218466` |
| **Linearity & Steady State** | Dose-proportional **30–450 mg QD fed**; SS in **3 d**; accum. **1.3–1.5×** | FDA labels |
| **Bioavailability (`%F`)** | **>99% fed**; **~68.7% fasted** (300 mg; PBPK ~70% fasted; >50% absorbed in `[14C]` AME) | EMA EPAR; `PMID: 33070288`; `PMID: 26254025` |
| **`Tmax` (median)** | **2.0–4.0 h** (fed); 2 h (`[14C]` AME) | FDA labels; `PMID: 26254025` |
| **Food Effect (300 mg tab)** | **HFHC** (985 kcal, 58.1 g fat): **AUC +73%, `Cmax` +84%**. **LFLC** (334 kcal, 8.7 g fat): **AUC +77%, `Cmax` +145%**. *50 mg granules:* no relevant LFLC effect. | FDA Piqray/Vijoice labels |
| **`Cmax,total` (300 mg QD ss)** | **2,480 ng/mL** (CV 23%, popPK) / **2,900 ng/mL** (NCA geomean) | FDA `NDA212526`; EMA EPAR |
| **`AUCtau` (300 mg QD ss)** | **33,224 ng·h/mL** (CV 21%, popPK) / **~30,700 ng·h/mL** (NCA) | FDA `NDA212526`; EMA EPAR |
| **50 mg PK** | SD: `Cmax` **277 ng/mL** (CV 24%), AUC **2,090 h·ng/mL** (24%); ped. 50 mg/d mean AUC **7,035 ng·h/mL** (CV **58%**) | FDA Vijoice; `PMID: 39854034` |
| **Protein Binding / `fu`** | **89%** (conc.-independent) → **`fu = 0.11`** | FDA labels |
| **`Cmax,u` (300 mg QD ss)** | **272.8 ng/mL = 617.9 nM (0.618 µM)** [popPK]; **319.0 ng/mL = 722.6 nM (0.723 µM)** [NCA] | Derived |
| **`Vss/F` / `CL/F` / `t1/2`** | **114 L** (CV 46–49%) / **9.2 L/h** (CV 21%) / **8–9 h** fed (13.7 h `[14C]` total rad.; 7.6 h at 400 mg Phase Ia) | FDA labels; `PMID: 26254025`; `PMID: 29401002` |
| **Metabolism** | Primary: **chemical + enzymatic amide hydrolysis** (esterases/amidases/BChE) → **BZG791 (M4)** (inactive, `IC50 > 10,000 nM` vs p110α/β/δ). Minor: **CYP3A4** (~12%), **UGT1A9** glucuronidation (~15% total glucuronides). | FDA labels; EMA EPAR; `PMID: 26254025` |
| **Excretion (400 mg `[14C]` SD)** | **95% recovery**: **81% feces** (36% parent, 32% BZG791), **14% urine** (2% parent, 7.1% BZG791); James et al.: 79.8% / 13.1% (94.5%) | FDA labels; `PMID: 26254025` |
| **Transporters & DDIs** | **Substrate:** BCRP (avoid BCRP inhibitors), BBB P-gp. **Inhibitor:** P-gp only. **Rifampin** + 300 mg QD: **`Cmax` −59%, AUC −74%** (`Cmax,u = 253 nM`). Ketoconazole pred. AUC ≤+37%. No clinical effect on midazolam, warfarin, repaglinide, omeprazole, bupropion, everolimus. Ranitidine (fasted): AUC −30%, `Cmax` −51%. | FDA labels; EMA EPAR |
| **Special Populations** | No clinically meaningful shift: age 21–87 y, sex, 37–181 kg, `CLcr` 30–<90 mL/min, Child-Pugh A–C (`NCT02624557`). `CLcr <30 mL/min`: unknown. | FDA labels |
| **BBB / CNS Penetration** | **Negligible** across intact BBB. `[14C]` QWBA showed no brain accumulation; active P-gp/BCRP efflux limits CNS entry. Human CSF/`Kp,uu,brain` unmeasured. Brain-met case response (`PMID: 32923889`) reflects disrupted tumor BBB. | EMA EPAR; `PMID: 39806603`; `PMID: 32923889` |

## 4. Free-Concentration Math & Target Engagement

$$C_{\max,u}\;[\text{nM}] = \frac{C_{\max,\text{total}}\;[\text{ng/mL}]}{441.48} \times 1000 \times 0.11$$
`Cavg,u,ss = (AUCtau / 24 h) / 441.48 × 1000 × 0.11`; mono-exponential trough est. (`t1/2 = 8.5 h`, `Δt = 21 h`): `Cmin,u,est = Cmax,u × 0.180`.

| Scenario | `Cmax,tot` (ng/mL / µM) | `Cmax,u` (nM / µM) | `Cavg,u` (nM) | `Cmin,u,est` (nM) | `/100 nM` | `/1 µM` | `/10 µM` | `/PI3Kα (5 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **300 mg QD ss (FDA popPK)** | 2,480 / 5.617 | **617.9 / 0.618** | 344.9 | 111.5 | **6.18×** | **0.62×** | **0.062×** | **123.6×** |
| **300 mg QD ss (NCA geomean)** | 2,900 / 6.569 | **722.6 / 0.723** | 318.7 | 130.4 | **7.23×** | **0.72×** | **0.072×** | **144.5×** |
| **250 mg QD ss (dose-prop.)** | 2,067 / 4.681 | **514.9 / 0.515** | 287.4 | 92.9 | **5.15×** | **0.52×** | **0.052×** | **103.0×** |
| **50 mg SD fed (FDA label)** | 277 / 0.627 | **69.0 / 0.069** | 21.7* | 12.5* | **0.69×** | **0.07×** | **0.007×** | **13.8×** |
| **50 mg QD ss (1.4× accum.)** | 388 / 0.878 | **96.6 / 0.097** | 30.4 | 17.4 | **0.97×** | **0.10×** | **0.010×** | **19.3×** |
| **300 mg QD + rifampin** | 1,017 / 2.303 | **253.3 / 0.253** | 89.7 | 45.7 | **2.53×** | **0.25×** | **0.025×** | **50.7×** |
| **Intact brain (`Kp,uu ≤0.1`†)** | — | **≤61.8 / 0.062** | ≤34.5 | ≤11.2 | **≤0.62×** | **≤0.06×** | **≤0.006×** | ≤12.4× |

*\*SD `AUC/24` proxy. †Illustrative efflux ceiling; unmeasured in human CSF.*

**Human Kinase Selectivity (`CHEMBL2396661` verified `IC50`s vs 300 mg `Cmax,u = 617.9 nM`):**
- **PI3Kα (`CHEMBL4005`):** med **5.0 nM** (n=25, range 1.7–200; `PMID: 24608574`) → **123.6×**
- **PI4Kβ (`CHEMBL3268`):** **39 nM** → **15.8×** | **PI3Kγ (`CHEMBL3267`):** med **250 nM** → **2.47×** | **PI3Kδ (`CHEMBL3130`):** med **290 nM** → **2.13×**
- **PI3Kβ (`CHEMBL3145`):** med **1,200 nM** → **0.51×** | **mTOR (`CHEMBL2842`):** **1,461–3,000 nM** (one >9,100) | **VPS34 (`CHEMBL1075165`):** **>9,100 nM**
- **NLRP3 (`CHEMBL1741208` / `Q96P20`):** **0 experimental entries.** Even a hypothetical 100 nM NLRP3 `IC50` faces a **≥20-fold inverted selectivity ratio** favoring PI3Kα.

## 5. NLRP3, Aging Literature & ClinicalTrials.gov

- **NLRP3 crosstalk (indirect only):** Oral alpelisib (5–10 mg/kg) lowered IL-1β/necroinflammation in acute mouse APAP liver injury (`PMID: 37608890`). Conversely, in human iPSC-cardiomyocytes under 25 mM glucose (mimicking alpelisib-induced dysglycemia), **100 nM alpelisib** (+ fulvestrant) **reduced viability, depolarized mitochondria, and activated NLRP3/MyD88/IL-1β/IL-18** (`PMID: 42074235`) — a direct cardio-inflammatory hazard.
- **Murine lifespan:** Dietary alpelisib (0.3 g/kg chow, 300 ppm; `PMID: 33503847` peak 3.6 µM vs 9.2 µM gavage, `t1/2` ~1.5 h) from middle age extended median/maximal lifespan (~10%, stronger in females) via **PI3Kα/IIS suppression** (not NLRP3), while causing **mild hyperglycemia and bone mass loss** (`PMID: 37118113`).
- **ClinicalTrials.gov (128 studies):** **0 trials** targeting aging, longevity, senescence, or NLRP3 (`NCT04729387` broad hit = ovarian cancer). Key trials: `NCT01219699` (Ph Ia, MTD 400 mg, `PMID: 29401002`), `NCT02437318` (SOLAR-1, n=572, `PMID: 31091374`), `NCT04300790` (METALLICA metformin prophylaxis, n=69, `PMID: 38681144`), `NCT04285723` (EPIK-P1, n=57, `PMID: 37634128`), `NCT04589650` (EPIK-P2, n=236), `NCT04980833` (EPIK-P3, n=41), `NCT06997588` (EPIK-P4, n=140), `NCT05577754` (SESAM MCAP, n=20, `PMID: 39806603`), `NCT07679269` (roll-over safety, n=51), `NCT05195892` (BE/food, n=33), `NCT03631953` (meningioma, n=32), `NCT06545682` (SELENA brain mets, n=50). Notably, **`NCT05733455`** (COMPLETED, n=23), **`NCT06354088`** (RECRUITING, n=32), and **`NCT07778524`** (ACT, RECRUITING, n=15) deploy alpelisib in **healthy/overweight volunteers specifically to *induce* insulin resistance**.

## 6. Safety Blockers & Final Verdict

1. **Metabolic DLT (FDA Warning 5.3):** SOLAR-1 (`NDA212526`, n=284): **63.7%** all-grade / **36.6%** Grade 3–4 hyperglycemia (10% serious; 29% dose reduction; 6% discontinuation); postmarketing **HHNKS and fatal ketoacidosis**. Disproportionality confirmed for ketoacidosis/acidosis (`PMID: 43185871`), glycemic AEs (`PMID: 43036430`), and 21 unlisted FAERS signals (`PMID: 38496864`). Lower-dose PROS (**EPIK-P1**, med. age 14 y, 79% >1 y): **12%** Gr 1–2 hyperglycemia, **16%** diarrhea, **16%** stomatitis, **12%** serious AEs, **5%** alopecia. Age ≥75 y, BMI ≥30, and prediabetes amplify risk.
2. **Non-metabolic Warnings (5.1–5.2, 5.4–5.6):** **SCARs** (SJS 0.4%, EM 1.1%, TEN, DRESS), anaphylaxis (0.7% Gr 3–4), pneumonitis/ILD, severe diarrhea/colitis (6.7% Gr 3, AKI risk), embryo-fetal toxicity. SOLAR-1 burden: **35% serious AEs**, **55% dose reductions**, **21% permanent Piqray-alone discontinuation** (+4.6% both).
3. **Verdict — `PK_SAFETY_BLOCK`:** Although peripheral `Cmax,u` (618–723 nM at 300 mg QD) clears 100 nM, chronic NLRP3 repurposing is **blocked by insurmountable on-target PI3Kα toxicity** (>120× over-engagement vs 5 nM `IC50`, driving hyperglycemia, fatal ketoacidosis, bone loss, and paradoxical hyperglycemic cardiomyocyte NLRP3 activation), negligible intact-BBB entry, and zero direct NLRP3 binding data. Direct biochemical/cellular NLRP3 assays (e.g., vs MCC950) are mandatory before considering any non-PI3Kα-active analog.