<!-- task_key=pk_cmax_audit:maob_BROAD_00479 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Exposure Audit: Aticaprant (`maob_BROAD_00479`)

**Verdict: `PK_LOW_EXPOSURE`**

---

## 1. Executive Summary & Target-Context Correction

**Aticaprant** (`CHEMBL1921847`; aliases: **JNJ-67953964**, **CERC-501**, **LY2456302**, Opra Kappa) is an investigational, orally active, selective **κ-opioid receptor (KOR; `OPRK1`, UniProt `P41145`, `CHEMBL237`) antagonist**, *not* a validated monoamine oxidase B (**MAO-B; UniProt `P27338`, `CHEMBL2039`**) inhibitor. Although the task metadata lists `phase: "Phase 2"`, aticaprant actually advanced to **Phase 3** (`max_phase = 3.0` in ChEMBL) in Janssen's VENTURA adjunctive major depressive disorder (MDD) program before sponsor termination in **March 2025** due to **insufficient efficacy**, not safety (`NCT05518149`, `NCT06514742`, `NCT06635135`). It is **not FDA-approved** (openFDA Drugs@FDA: HTTP 404; DailyMed SPLs: `0` entries; EUCTR query: `0` legacy EudraCT records).

At the clinical regimen of **10 mg PO once daily (QD)**, steady-state total peak plasma concentration is **`Cmax,total = 34.3 ± 11.1 ng/mL` (`82.0 nM`)** with trough `C0h = 9.48 ± 4.83 ng/mL` (`22.7 nM`) (`NCT03559192`). While this readily saturates high-affinity KOR (`Ki = 0.60–0.95 nM`), **zero bioactivity records exist for aticaprant against human MAO-B (`CHEMBL2039`)**. Crucially, even under the *physically impossible* ceiling `fu = 1.0`, `Cmax,total` (`82.0 nM`) does not reach `100 nM`, and under realistic plasma protein binding (`fu = 0.006` rat surrogate to `0.10`), unbound `Cmax,u` is **`0.49–8.20 nM`**, failing to engage putative MAO-B potencies of `100 nM`, `1 μM`, or `10 μM` by **12× to >20,000×**.

---

## 2. Compound Identity & Physicochemical Profile

| Property | Value | Source |
| :--- | :--- | :--- |
| INN / Aliases | Aticaprant / JNJ-67953964 / CERC-501 / LY2456302 / Opra Kappa | ChEMBL, CT.gov, `PMID:28857070` |
| ChEMBL ID / Max Phase | `CHEMBL1921847` / Phase 3 (`3.0`, unapproved; openFDA 404, DailyMed `0`) | ChEMBL, openFDA, DailyMed |
| Canonical SMILES | `Cc1cc(C)cc([C@@H]2CCCN2Cc2ccc(Oc3ccc(C(N)=O)cc3F)cc2)c1` | `CHEMBL1921847` |
| InChIKey | `ZHPMYDSXGRRERG-DEOSSOPVSA-N` | `CHEMBL1921847` |
| Formula / Exact MW | `C26H27FN2O2` / **`418.51 Da`** (`1 ng/mL = 2.3894 nM`) | `CHEMBL1921847` |
| ALogP / TPSA / QED | `5.67` / `55.56 Å²` / `0.56` | `CHEMBL1921847` |
| HBD / HBA / RTB / Ro5 viol. | `1` / `3` / `6` / `1` (ALogP > 5) | `CHEMBL1921847` |
| Primary Target | KOR (`OPRK1`, `P41145`, `CHEMBL237`): `Ki = 0.597–0.949 nM`, `Kb = 0.813 nM` | ChEMBL, `PMID:24071566` |
| Off-Target Opioid Selectivity | MOR (`P35372`, `CHEMBL233`): `Ki = 16.4–22.7 nM` (21–30×); DOR (`P41143`, `CHEMBL236`): `Ki = 122–166 nM` (135–194×) | ChEMBL, `PMID:25637376` |
| Repurposing Target (MAO-B) | MAO-B (`P27338`, `CHEMBL2039`): **`0` records** in ChEMBL (consensus `-11.792 kcal/mol`, `STABLE_BINDER` in silico only) | ChEMBL query |
| MAO-A / Other | MAO-A (`P21397`, `CHEMBL2095205`): no recorded potency; SARS-CoV-2 (`CHEMBL4303835`): `IC50 > 20,000 nM` | ChEMBL query |

*Data-hygiene note:* PubChem REST returned HTTP 429 during this audit, so CAS/CID identifiers are intentionally omitted rather than inferred. One legacy ChEMBL bioactivity cluster lists inverted `Kb` values (`264 nM` KOR / `2.12 nM` DOR), inconsistent with the primary displacement/functional assays (`0.597–0.949 nM` KOR) and in vivo PET/pupillometry data. High lipophilicity (`ALogP = 5.67`) and aromatic-ring density (3 rings) explain both extensive tissue distribution (`Vss/F ≈ 1,000–1,320 L`) and susceptibility to false-positive hydrophobic cavity docking scores against MAO-B.

---

## 3. Clinical Dosing, Oral Bioavailability (`%F`), ADME & DDI

* **Standard Clinical Regimen:** **10 mg PO QD** (capsules or tablets) across Phase 2 (`NCT03559192`, `NCT02218736`) and Phase 3 (`NCT05455684`, `NCT05550532`, `NCT05518149`, `NCT06514742`, `NCT06635135`). Addiction/exploratory trials evaluated **15 mg QD × 8 d** (`NCT02641028`, `PMID:31240842`), **10–20 mg QD** (`NCT01913535`, `PMID:33125454`), and **25 mg QD × 28 d** (`NCT04185051`). Phase 1 SAD/MAD covered **2–60 mg SD** and **2, 10, 35 mg QD** (`PMID:24619932`, `PMID:25637376`).
* **Oral Bioavailability (`%F`) — Critical Species Distinction:** Many secondary reviews and vendor sheets cite `%F = 25%` as if it were human. Primary verification against `PMID:24071566` and ChEMBL (`CHEMBL4251556`, `CHEMBL5360528`) confirms **`F = 25.0–25.4%` was measured in male Sprague-Dawley rats at `10 mg/kg PO`** (vs `1 mg/kg IV`, `CL = 89.3 mL/min/kg`). **Absolute human `%F` (IV/PO crossover) is not publicly disclosed** in peer-reviewed or regulatory sources retrieved here.
* **Absorption, Dose Proportionality & Accumulation:** Rapid oral absorption in humans (`tmax = 1.50–2.42 h`, range `1.33–4.00 h`). Approximately dose-proportional exposure across `2–60 mg SD`: a `6×` dose increase (`10 → 60 mg`) raises `Cmax` **`4.67×`** (`27.6 → 129 ng/mL`) and `AUC(0-∞)` **`4.97×`** (`348 → 1,730 ng·h/mL`). Steady state is reached in **6–8 days** of QD dosing (`PMID:24619932`). At `10 mg QD` Week 6 (`NCT03559192`), `AUC(0-24h) = 378 ng·h/mL` closely matches single-dose `AUC(0-∞) = 348 ng·h/mL` (time-independent, linear PK), with modest `Cmax` accumulation (`1.24×`) and a `3.62×` peak-to-trough ratio (`34.3 / 9.48 ng/mL`), indicating **biphasic disposition** (effective 24-h decay shorter than the low-amplitude `30–40 h` terminal phase).
* **Food Effect:** High-fat fed vs fasted clinical evaluations were registered in Dutch registry archives (`onderzoekmetmensen.nl`), but **numeric `Cmax`/`AUC` fed-to-fasted ratios are not publicly disclosed**.
* **Metabolism, Mass Balance & CYP/UGT Pathways:** Human `[¹⁴C]`-aticaprant ADME/mass-balance was completed in `NCT05197062` (`n = 8`, protocol `67953964MDD1002`), quantifying unchanged parent and **metabolite M3** across plasma, duodenal fluid, and urine, though **numeric radioactivity recoveries and UGT contributions are not yet published**. Clinical DDI protocols restrict strong **CYP3A4 inhibitors/inducers** (e.g., dedicated itraconazole/rifampin DDI protocol entries), implicating **hepatic CYP3A4-mediated clearance**; numeric fold-change ratios remain proprietary. Co-administration with ethanol (`PMID:24619932`) or fentanyl (`PMID:25637376`, `CL/F` `27.1–43.8` vs `27.1–44.6 L/h`) produced no clinically meaningful PK/cognitive-motor interaction.
* **Plasma Protein Binding (`fu,p`):** **Measured human `fu,p` is not publicly disclosed** in the primary peer-reviewed articles retrieved. Preclinical equilibrium dialysis summaries (1 μM) cite **rat `fu,p = 0.006` (99.4% bound)**, **mouse `fu,p = 0.003` (99.7% bound)**, and **rat `fu,brain = 0.003`**; these are used strictly as unverified preclinical surrogates alongside a full `fu` sensitivity sweep (`0.006–1.0`) below.

---

## 4. Quantitative Human & Preclinical PK Parameter Table

| Species / Regimen (n) | `Cmax` total (ng/mL / nM) | `tmax` (h) | `AUC` (ng·h/mL) | `t1/2` (h) | `CL/F` (L/h) | `Vss/F` (L) | `%F` / Source |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Human 2 mg SD** (n=6) | `4.20` (CV 25%) / `10.0 nM` | `1.50` (1.50–4.00) | `45.6` (0-∞) | `21.3` (62%) | `43.9` | `1,070` | N/D / `PMID:25637376` |
| **Human 4 mg SD** (n=8) | `11.6` (CV 26%) / `27.7 nM` | `2.01` (1.50–3.00) | `139` (0-∞) | `32.3` (42%) | `28.7` | `1,020` | N/D / `PMID:25637376` |
| **Human 10 mg SD** (n=7) | **`27.6`** (CV 26%) / **`65.9 nM`** | **`1.50`** (1.50–3.00) | **`348`** (0-∞) | **`38.5`** (22%) | **`28.7`** | **`1,160`** | N/D / `PMID:25637376` |
| **Human 25 mg SD** (n=7) | `72.2` (CV 33%) / `172.5 nM` | `2.00` (1.33–3.00) | `924` (0-∞) | `34.1` (32%) | `27.1` | `977` | N/D / `PMID:25637376` |
| **Human 60 mg SD** (n=7) | **`129`** (CV 28%) / **`308.2 nM`** | `2.42` (1.50–3.08) | `1,730` (0-∞) | `35.1` (27%) | `34.8` | `1,320` | N/D / `PMID:25637376` |
| **Human 10 mg QD Wk1 (Day 29)** | `32.7 ± 10.9` / `78.1 nM` | N/R | `361 ± 156` (0-24h) | N/R | N/R | N/R | `C0h = 8.62` / `NCT03559192` |
| **Human 10 mg QD Wk3 (Day 43)** | `33.5 ± 11.1` / `80.0 nM` | N/R | `377 ± 164` (0-24h) | N/R | N/R | N/R | `C0h = 9.40` / `NCT03559192` |
| **Human 10 mg QD Wk6 (Day 64)** | **`34.3 ± 11.1`** / **`82.0 nM`** | N/R | **`378 ± 163`** (0-24h) | `30–40`* | `26.5`** | N/R | `C0h = 9.48` / `NCT03559192` |
| **Human 10 mg SD + fentanyl** (n=10) | `23.4` (CV 27%) / `55.9 nM` | `2.02` | `268` (0-∞) | `22.5` (39%) | `37.4` | `904` | N/D / `PMID:25637376` |
| **Rat 1 mg/kg IV** | `798.1 nM` (`334 ng/mL`) | `0.0` | `186` | `1.8–2.0` | `89.3 mL/min/kg` | N/R | Ref. / `CHEMBL4251556` |
| **Rat 10 mg/kg PO** | `227 nM` (`95.0 ng/mL`) | `1.0–2.0` | `466` | `3.8` | N/A | N/R | **`25.0–25.4%`** / `PMID:24071566` |

*Notes:* Human `SD` values are geometric means (CV%) from `PMC4368892` Table 1 (LC-MS/MS LLOQ `0.20 ng/mL`); `NCT03559192` values are arithmetic means ± SD. `AUCss` at Wk1/3/6 in `NCT03559192` = `380 / 380 / 379 ng·h/mL`. *Terminal `t1/2` reported as `30–40 h` in `PMID:24619932` (ChEMBL secondary entry `CHEMBL5360528` lists `21.0 h`, matching the `2 mg` cohort `21.3 h`). **Derived `Dose/AUC(0-24h) = 10,000 / 378 = 26.5 L/h`. Verify `10 mg SD` consistency: `0.693 × 1,590 (Vz/F) / 28.7 = 38.4 h` (observed `38.5 h`).

---

## 5. Unbound Concentration Math (`Cmax,u`) & Target-Engagement Ratios

Conversion (`MW = 418.51 Da`): **`Cmax,total (nM) = Cmax,total (ng/mL) × 1000 / 418.51 = Cmax (ng/mL) × 2.3894`**.
Free concentration: **`Cmax,u = Cmax,total × fu,p`**.

| Regimen (`Cmax,total`) | Assumed `fu,p` | `Cmax,u` (nM / μM) | `Cmax,u / 100 nM` | `Cmax,u / 1 μM` | `Cmax,u / 10 μM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **10 mg QD Wk6** (`82.0 nM`) | `0.006` (rat PPB 99.4% surrogate) | **`0.492 nM`** / `0.00049 μM` | **`0.0049`** | **`0.00049`** | **`0.000049`** |
| **10 mg QD Wk6** (`82.0 nM`) | `0.01` (99% bound) | `0.820 nM` / `0.00082 μM` | `0.0082` | `0.00082` | `0.000082` |
| **10 mg QD Wk6** (`82.0 nM`) | `0.02` (98% bound) | `1.639 nM` / `0.00164 μM` | `0.0164` | `0.00164` | `0.000164` |
| **10 mg QD Wk6** (`82.0 nM`) | `0.05` (95% bound) | `4.098 nM` / `0.00410 μM` | `0.0410` | `0.00410` | `0.000410` |
| **10 mg QD Wk6** (`82.0 nM`) | `0.10` (90% bound) | `8.196 nM` / `0.00820 μM` | `0.0820` | `0.00820` | `0.000820` |
| **10 mg QD Wk6** (`82.0 nM`) | `1.00` (impossible upper bound) | `82.0 nM` / `0.0820 μM` | `0.820` | `0.0820` | `0.00820` |
| **10 mg SD healthy** (`65.9 nM`) | `0.006` / `0.10` | `0.396` / `6.595 nM` | `0.0040` / `0.066` | `0.00040` / `0.0066` | `0.00004` / `0.00066` |
| **25 mg SD healthy** (`172.5 nM`) | `0.006` / `0.10` | `1.035` / `17.25 nM` | `0.0104` / `0.173` | `0.00104` / `0.0173` | `0.00010` / `0.00173` |
| **60 mg SD healthy** (`308.2 nM`) | `0.006` / `0.10` | `1.849` / `30.82 nM` | `0.0185` / `0.308` | `0.00185` / `0.0308` | `0.00018` / `0.00308` |
| **60 mg SD healthy** (`308.2 nM`) | `1.00` (impossible upper bound) | `308.2 nM` / `0.308 μM` | `3.08` | `0.308` | `0.0308` |

**Interpretation:** Across every plausible human `fu,p` (`0.006–0.10`) at **10 mg QD**, unbound exposure fails to reach `100 nM` (`Cmax,u / IC50 = 0.0049–0.082`), `1 μM` (`0.00049–0.0082`), and `10 μM` (`0.000049–0.00082`). Even at **60 mg SD** (6× clinical dose, losing opioid selectivity), `Cmax,u` reaches only `1.85–30.8 nM` (`≤0.31×` of `100 nM`). Only if experimental human MAO-B `Ki` were **sub-nanomolar to ~1 nM** (comparable to KOR) would `10 mg QD` sustain pharmacologically relevant exposure.

---

## 6. BBB Penetration, Human PET Target Engagement & `fu` Discrepancy Analysis

* **Human PET (`PMID:26628406`, `NCT01232439`, n=13):** Using the KOR antagonist radiotracer `[¹¹C]LY2795050` after single oral doses `0.5–25 mg`, aticaprant dose-dependently crossed the BBB and nearly saturated central KOR at **10 mg, 2.5 h post-dose**. PK–RO modeling gave **`rmax = 93%`** and **plasma `IC50 = 0.58–0.65 ng/mL` (`1.39–1.55 nM`)** (or `0.83 ng/mL` / `1.98 nM` fixing `rmax = 100%`). Note: the PubMed abstract reports *plasma* concentration (not unbound); applying midpoint `0.615 ng/mL` predicts **`91.0%` RO** at 10 mg SD `Cmax` (`27.6 ng/mL`), **`91.4%` RO** at 10 mg QD Wk6 `Cmax` (`34.3 ng/mL`), and **`87.3%` RO** at 24-h trough `C0h` (`9.48 ng/mL`), consistent with the systematic review range `73–94%` (`PMID:39019223`).
* **Mechanistic PK/RO Discrepancy (Translational Caution):** Human PET `IC50,total = 1.39–1.55 nM` lies within `~2×` of in vitro human KOR `Ki = 0.60–0.95 nM`. If human `fu,p` truly equaled the rat surrogate (`0.006`) under passive equilibrium (`Kp,uu = 1`), unbound brain concentration at `1.47 nM` total plasma would be only `0.0088 nM` (~90× below `Ki`), which cannot achieve 50% occupancy. Either (i) **human `fu,p` is substantially higher than rat `0.006`**, (ii) **`Naganawa 2016` reported free-adjusted plasma concentrations in the full text**, (iii) **`Kp,uu,brain >> 1`**, or (iv) slow-offset/pseudo-irreversible tissue retention elevates apparent PET occupancy relative to concurrent venous plasma. Direct measurement of **human `fu,p`, `fu,brain`, and CSF/plasma `Kp,uu`** is therefore essential before relying on free-drug extrapolations for MAO-B.

---

## 7. Safety Profile & ClinicalTrials.gov Audit (17 Trials; Aging Relevance)

* **Key Safety Findings (No Safety Block at 10 mg QD):** Well-tolerated across >1,800 MDD patients and healthy volunteers; **no deaths attributable to drug mechanism or QT prolongation** (`NCT05518149` mean ΔQT/ECG `−1.4 ± 13.29 ms`). Most frequent TEAEs are **pruritus** (`11.5–12.3%` vs `2.3–4.0%` placebo in Phase 3; `8.3%` in 52-wk OL `NCT05518149`), **diarrhoea** (`5.5–7.8%` vs `3.1–4.0%`), **headache** (`11.8%` vs `7.1%` in Ph2; `7.0%` OL), and **nasopharyngitis** (`6.0%` OL). In `NCT05518149` (`n = 870`, 1-yr OL), SAEs occurred in `29/870` (`3.3%`; 1 death, cause not flagged as drug-related). Dedicated thorough QT (`NCT05387759`, n=60) and 28-day gastric mucosal biopsy safety (`NCT04185051`, 25 mg QD, n=76) studies completed without posted safety signals.
* **Dose-Escalation Ceiling (Opioid Selectivity Loss):** Translational pupillometry (`PMID:25637376`) demonstrated minimal-to-no human MOR blockade (fentanyl-induced miosis) at `4–10 mg`, but dose-dependent **MOR antagonism at `25–60 mg`**. Escalating dose to chase weak off-target MAO-B affinity (`≥100 nM`) is therefore pharmacologically confounded by MOR/DOR blockade.
* **ClinicalTrials.gov Landscape (All 17 Identified Studies):** **Zero dedicated aging, longevity, Alzheimer's, or Parkinson's trials exist** (literature hits such as `PMID:42410083` are general reviews of depression in neurodegeneration). However, Phase 3 MDD trials explicitly enrolled older adults aged **65–74 years**: `NCT05518149` (`117/870 = 13.4%`), `NCT05455684` (`86/511 = 16.8%`), and `NCT05550532` (`48/440 = 10.9%`).

| NCT ID | Phase | Status | N / Age Range | Regimen / Key Result |
| :--- | :---: | :---: | :---: | :--- |
| `NCT05455684` | Ph3 | Completed | 513 / 18–74 y (86: 65–74 y) | 10 mg QD; ΔMADRS `-0.9` vs pbo (`p = 0.467`); pruritus `12.3%` vs `2.3%` |
| `NCT05550532` | Ph3 | Completed | 505 / 18–74 y (48: 65–74 y) | 10 mg QD; ΔMADRS `-0.5` vs pbo (`p = 0.670`); pruritus `11.5%` vs `4.0%` |
| `NCT05518149` | Ph3 | Terminated* | 871 / 18–74 y (117: ≥65 y) | 52-wk OL 10 mg QD; SAEs `29/870` (`3.3%`), 1 death; ΔQT `-1.4 ms` |
| `NCT06514742` | Ph3 | Terminated* | 101 / 18–64 y | 10 mg QD; Day 43 MADRS `-8.1` vs `-9.6` pbo (insufficient efficacy) |
| `NCT06635135` | Ph3 | Terminated* | 47 / 18–64 y | Relapse prevention; early stop (insufficient efficacy) |
| `NCT03559192` | Ph2a | Completed | 181 / 18–64 y | 10 mg QD (`PMID:38649428`); Wk6 `Cmax 34.3 ng/mL`, `AUC 378 ng·h/mL` |
| `NCT02218736` | Ph2a | Completed | 163 / 21–65 y | FAST-MAS 10 mg QD × 8 wk (`PMID:32231295`); positive fMRI ventral striatum |
| `NCT02641028` | Ph2 | Completed | Adults / 21–60 y | Smoking model, 15 mg QD × 8 d (`PMID:31240842`); negative behavioral endpoint |
| `NCT02800928` | Ph2 | Completed | 17 / 21–60 y | Stress-precipitated smoking lapse; 0 SAEs |
| `NCT01913535` | Ph2 | Terminated | 8 / Adults | TRD 10/20 mg (`PMID:33125454`); slow enrollment |
| `NCT05197062` | Ph1 | Completed | 8 / 18–55 y | `[¹⁴C]`-aticaprant mass balance & metabolite **M3** (no posted numbers) |
| `NCT04791332` | Ph1 | Completed | 30 / 20–55 y | Japanese healthy males SD/MAD PK (no posted numbers) |
| `NCT05387759` | Ph1 | Completed | 60 / 18–55 y | Thorough QT vs moxifloxacin (no posted numbers) |
| `NCT04185051` | Ph1 | Completed | 76 / 18–60 y | Gastric mucosal biopsies, 25 mg QD × 28 d (no posted numbers) |
| `NCT01232439` | Ph1 | Completed | 13 / 18–65 y | `[¹¹C]LY2795050` PET RO (`PMID:26628406`) |
| `NCT07615426` | Ph1 | Recruiting | 64 est. / 18–60 y | Adjunctive aticaprant in schizophrenia |
| `NCT02218775` | Ph1 | Withdrawn | 0 rand. | FASTMAS funding ended |

*Terminated following Janssen's March 2025 decision citing insufficient efficacy (not safety).*

---

## 8. Final Verdict & Gating Recommendations

* **Verdict: `PK_LOW_EXPOSURE`** (not `PK_SAFETY_BLOCK`, because 10 mg QD is well-tolerated; not `PK_PULSE_ONLY`, because even peak `Cmax,u` of `0.49–8.20 nM` — and total `Cmax` of `82.0 nM` — never reaches `100 nM`, `1 μM`, or `10 μM`).
* **Mandatory De-Risking Gates Before Any MAO-B Repurposing:**
  1. Biochemical `IC50`/`Ki` assay vs recombinant human **MAO-B (`P27338`)** and **MAO-A (`P21397`)** (target gate: `IC50 ≤ 1 nM` for `10 mg QD` viability).
  2. Experimental determination of **human plasma `fu,p`**, **CYP3A4 DDI magnitude**, and **brain `Kp,uu`** to resolve the `PMID:26628406` plasma `IC50` vs rat `fu,p = 0.006` discrepancy.
  3. Confirm no interference with **KOR/MOR** signaling at any projected effective MAO-B dose.

---

## 9. Verified References

* `PMID:24071566` — Rorick-Kehn LM et al. (2014), *Neuropharmacology* 77:131–144 (`DOI:10.1016/j.neuropharm.2013.09.021`).
* `PMID:24619932` — Lowe SL et al. (2014), *J Clin Pharmacol* 54:968–978 (`DOI:10.1002/jcph.286`).
* `PMID:25637376` (`PMC4368892`) — Rorick-Kehn LM et al. (2014), *Int J Neuropsychopharmacol* 18:pyu036 (`DOI:10.1093/ijnp/pyu036`).
* `PMID:26628406` (`PMC4727157`) — Naganawa M et al. (2016), *J Pharmacol Exp Ther* 356:260–266 (`DOI:10.1124/jpet.115.229278`).
* `PMID:28857070` (`PMC5809790`) — Reed B et al. (2018), *Neuropsychopharmacology* 43:739–750 (`DOI:10.1038/npp.2017.205`).
* `PMID:31240842` (`PMC9148540`) — Jones JD et al. (2020), *Addict Biol* 25:e12799 (`DOI:10.1111/adb.12799`).
* `PMID:32231295` (`PMC9949770`) — Krystal AD et al. (2020), *Nat Med* 26:760–768 (`DOI:10.1038/s41591-020-0806-7`).
* `PMID:33125454` — Fava M et al. (2020), *Ann Clin Psychiatry* 32:18–26 (`DOI:10.12788/acp.0003`).
* `PMID:38649428` (`PMC11251157`) — Schmidt ME et al. (2024), *Neuropsychopharmacology* 49:1437–1447 (`DOI:10.1038/s41386-024-01862-x`).
* `PMID:38682267` — Hampsey E et al. (2024), *Expert Opin Emerg Drugs* 29:193–204 (`DOI:10.1080/14728214.2024.2345645`).
* `PMID:39019223` — Wong S et al. (2024), *J Affect Disord* 362:816–827 (`DOI:10.1016/j.jad.2024.07.030`).
* `PMID:29107424` — Helal MA et al. (2017), *Eur J Med Chem* 141:632–647 (`DOI:10.1016/j.ejmech.2017.10.012`).
* `PMID:36179400` — Khan MIH et al. (2022), *Eur J Med Chem* 243:114785 (`DOI:10.1016/j.ejmech.2022.114785`).
* `PMID:42410083` — Costello H et al. (2026), *Mol Psychiatry* 31:6603–6621 (`DOI:10.1038/s41380-026-03728-8`).
* Database records: `CHEMBL1921847`, `CHEMBL2039`, `CHEMBL2095205`, `CHEMBL237`, `CHEMBL233`, `CHEMBL236`, `CHEMBL4251556`, `CHEMBL5360528`, `CHEMBL4303835`; UniProt `P27338`, `P21397`, `P41145`, `P35372`, `P41143`.