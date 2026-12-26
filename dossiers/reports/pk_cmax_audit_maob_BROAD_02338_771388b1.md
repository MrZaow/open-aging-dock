<!-- task_key=pk_cmax_audit:maob_BROAD_02338 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# PK & Target-Engagement Audit: JNJ-37822681 (MAO-B / `maob_BROAD_02338`)

**Verdict: `PK_SAFETY_BLOCK`** — Unbound human `Cmax,u` at clinical doses (`18.6–60.6 nM` at `10–30 mg BID`) falls below assumed `100 nM–10 uM` MAO-B potency, AND dose escalation is hard-blocked by potent on-target D2 antagonism (`Kd = 9.32 nM`, PET `EC50,u = 5.84–10.47 nM`), EPS/akathisia/hyperprolactinemia, zero cynomolgus tox margin, and direct MoA conflict with MAO-B inhibition.

## 1. Compound Identity & Regulatory Status

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Name / Code | JNJ-37822681 (`BROAD_02338`); *N*-[1-(3,4-difluorobenzyl)piperidin-4-yl]-6-(trifluoromethyl)pyridazin-3-amine | Task JSON; `PMID:22490380` |
| SMILES / InChIKey | `Fc1ccc(CN2CCC(Nc3ccc(C(F)(F)F)nn3)CC2)cc1F` / `UVUYWJWYRLJHEN-UHFFFAOYSA-N` | `CHEMBL3234237` |
| Registry IDs | `CHEMBL3234237`, CAS `935776-74-2`, `DB12579`, PubChem `16058752`, UNII `GJB2URS7NJ` (free base) / `7O420XPD11` (HCl), Wikidata `Q27279124` | ChEMBL; FDA GSRS; Wikidata |
| Formula / MW / Props | `C17H17F5N4`, **372.34 g/mol** (HCl: 408.80), ALogP `3.85`, TPSA `41.05 A²`, HBD `1`, HBA `4`, RTB `4`, Ro5 `0`, QED `0.83` | `CHEMBL3234237` |
| Primary Known MoA | Selective, fast-dissociating **dopamine D2 antagonist** (`DRD2`, `CHEMBL217`, `ENSG00000149295`); secondary Kv7.2–7.5 opener | OpenTargets; `PMID:22490380`; `PMID:40702669` |
| MAO-B Validation | Docking `-11.757 kcal/mol` (`STABLE_BINDER`); **0 ChEMBL bioactivities** at MAO-B (`CHEMBL2039`) or MAO-A (`CHEMBL1951`) | Task JSON; ChEMBL API |
| Approval / Label | **Discontinued Phase 2**; unapproved (**no FDA/EMA label or DailyMed monograph**; no OTC use) | ChEMBL `max_phase=2.0`; OpenTargets |

## 2. Human PK Parameters & Source Reconciliation

Quantitative human PK derives from Janssen's pooled NONMEM model (**Hoeben et al., PAGE 20 [2011] Abstr 2069**, *N*=378, 3 Ph1 + 2 Ph2 trials, 10 mg SD–80 mg/day), **Hoeben et al. 2013** (`PMID:23754735`), **Petersson et al. 2013** (`PMID:23392818`, `PMC3675734`), **Pilla Reddy et al. 2012** (`PMID:23835881`, `PMC3603470`), **Schmidt et al. 2012** (`PMID:22773165`), and **te Beek et al. 2012** (`PMID:21890591`, `PMID:22290934`).

| Parameter | Value / Estimate | Source / Notes |
| :--- | :--- | :--- |
| Clinical Oral Dose | Ph1 SAD: `0.5–20 mg`; Ph2a: `20–80 mg/d` QD/BID; Ph2b: **`10, 20, 30 mg BID`** (optimal: `10 mg BID`) | `NCT01812642`; `NCT00728195`; `PMID:22464973` |
| Absolute `%F` | **Not publicly disclosed** (no IV absolute bioavailability study published) | Literature/API gap |
| Relative `%F` / Food | Fasted `F1=1.00` (IIV 15.6%) vs **fed `F1=0.89`** (IIV 31.2%, **-11% AUC**, ΔOFV=-85); **`Ka`: `2.85` fasted vs `1.29 h⁻¹` fed** (-55%, ΔOFV=-219); `D1=0.796 h` | Hoeben 2011 Abstr 2069 |
| Linearity | SD `AUC` **dose-proportional** (`0.5–20 mg`); `Cmax` supra-proportional in FIH SAD | `PMID:21890591` |
| PK Model | 2-comp, zero-order release (`D1=0.796 h`) + transit comp, 1st-order `Ka` & elimination | Hoeben 2011; `PMID:23754735` |
| `CL/F` | **27.1 L/h** (M, SEE 3.84%, IIV 33.2%) / **24.0 L/h** (F, SEE 4.29%); cross-study: **25** (`PMC3603470`), **31.2 L/h** (`PMC3675734`) | Hoeben 2011*; `PMID:23835881`; `PMID:23392818` |
| `V/F` & `Q/F` | `Vc/F=280 L`, `Vp/F=605 L` (`Vss/F=885 L`), `Q/F=55.3 L/h` (`PMC3675734`: `381/604/45.6`) | Hoeben 2011; `PMID:23392818` |
| `t1/2` / `Tmax,ss` | Derived: **`t1/2,α=1.92 h`**, **`t1/2,β=28.3 h` (M) / `31.2 h` (F)** (SS in **4–5 d**); `Tmax,ss=1.83 h` fasted / `2.86 h` fed (obs. `~1.5–4 h`) | Solved from Hoeben 2011; `PMID:22773165` |
| Protein Binding (`fu`) | **`fu = 0.15`** (85% bound, 15% free); reported under *Preclinical data* in Table II alongside human scaling `fu` (risperidone `0.16`, remoxipride `0.19`, olanzapine `0.07`) | `PMID:23392818` (`PMC3675734`) |
| Observed Plasma | `10 mg BID` (*n*=12): **3.17–63.0 ng/mL** (`8.5–169.2 nM`). Ph2b `10–30 mg BID` (*n*=301): **8–178 ng/mL** (`21.5–478.1 nM`) | `PMID:22773165`; `PMC3603470` |
| CYP / UGT Metabolism | **Specific CYP/UGT isoforms & mass balance undisclosed.** `CrCl` (ΔOFV=-4), WT (-2), age (0) non-significant → mainly non-renal/hepatic clearance | Hoeben 2011; data gap |
| BBB / Brain Dist. | **Strong human BBB penetration (`[11C]raclopride` PET):** striatal D2 RO `9–19%` (`2 mg`) to `60–74%` (`20 mg` SD), `0–62%` (`10 mg BID`). Secondary rat `Kp` ~10–16; human `EC50,u ≈ Kd` implies **`Kp,uu ~1`** | `PMID:22290934`; `PMID:22773165`; `PMID:40562708` |

*\*Audit discrepancies:* (1) **Sex effect:** Hoeben 2011 poster table/text report `CL/F = 24.0` (F) vs `27.1 L/h` (M), i.e., **11.4% lower** in females (5–20% higher exposure), whereas `PMID:23754735` abstract writes *"11% higher in females"*; the verbatim poster table is used here. (2) **PET `EC50`:** SD putamen/striatal `EC50` = `14.5 ng/mL` (`te Beek 2012`), `18.5 ng/mL` (`PMID:22773165` abstract), or `15.8 ng/mL` (reanalyses `PMC10981403`/`PMC12202393`); RD steady-state `EC50 = 26.0 ng/mL` (D2 upregulation `U_RL,max=1.62`, `PMID:37944261`). Applying `fu=0.15` gives **`EC50,u = 5.84–7.45 nM` (SD)** and **`10.47 nM` (RD)** — matching D2 `Kd = 9.32 nM` (`PMID:30051456`).

## 3. Free-Concentration Math & Target-Engagement Ratios

Using `MW = 372.34 g/mol` and **`fu = 0.15`**: `C_total (nM) = (C_ng/mL / 372.34) × 1000`; `Cmax,u = Cmax,total × 0.15`. Steady-state values solved by RK4 from Hoeben 2011's exact NONMEM model (visually concordant with poster VPC medians at 10/20/30 mg BID; `AUC_tau` matched `F1×Dose/(CL/F)`).

| Regimen / Scenario | `AUC_0-24,ss` (ng·h/mL) | `Cmax,tot` ng/mL (`nM`) | `Cmin,u` (nM) | `Cavg,u` (nM) | **`Cmax,u` nM (`uM`)** | `/100 nM` | `/1 uM` | `/10 uM` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **10 mg BID**, M, fasted | 739.6 | 46.25 (`124.2`) | 8.83 | 12.42 | **18.63** (`0.0186`) | **0.186** | **0.0186** | **0.00186** |
| **10 mg BID**, M, fed | 658.2 | 36.82 (`98.9`) | 8.10 | 11.05 | **14.83** (`0.0148`) | **0.148** | **0.0148** | **0.00148** |
| **10 mg BID**, F, fasted | 834.6 | 50.17 (`134.7`) | 10.35 | 14.01 | **20.21** (`0.0202`) | **0.202** | **0.0202** | **0.00202** |
| **10 mg BID**, PET max obs. | — | 63.00 (`169.2`) | 1.28* | — | **25.38** (`0.0254`) | **0.254** | **0.0254** | **0.00254** |
| **20 mg QD**, M, fasted | 740.2 | 68.53 (`184.1`) | 7.37 | 12.42 | **27.61** (`0.0276`) | **0.276** | **0.0276** | **0.00276** |
| **20 mg BID**, M, fasted | 1,479.4 | 92.51 (`248.5`) | 17.67 | 24.83 | **37.27** (`0.0373`) | **0.373** | **0.0373** | **0.00373** |
| **30 mg BID**, M, fasted (max Ph2b) | 2,219.0 | 138.76 (`372.7`) | 26.50 | 37.25 | **55.90** (`0.0559`) | **0.559** | **0.0559** | **0.00559** |
| **30 mg BID**, F, fasted | 2,503.8 | 150.51 (`404.2`) | 31.05 | 42.03 | **60.63** (`0.0606`) | **0.606** | **0.0606** | **0.00606** |
| **Ph2b upper outlier** (`PMC3603470`) | — | 178.00 (`478.1`) | 3.22* | — | **71.71** (`0.0717`) | **0.717** | **0.0717** | **0.00717** |

*\*Lowest observed sample (`3.17` / `8 ng/mL`). Sensitivity at `10 mg BID` (M, fasted): `fu=0.05 → Cmax,u=6.21 nM`; `fu=0.20 → 24.84 nM`. Even at `fu=1.0` ceiling, `Cmax,total = 0.124–0.373 uM` (`<1 uM`).*

## 4. Safety, Off-Target Pharmacology & Translational Blockers

| Liability / Assay | Potency / Finding | `Cmax,u / Potency` (10–30 mg BID) | Impact |
| :--- | :--- | :--- | :--- |
| D2 Equilibrium `Kd` | **`9.32 nM`** (`kon=7.33×10⁵ M⁻¹s⁻¹`, `koff=9.54×10⁻³ s⁻¹`, `τ=105 s`) (`PMC6177617`) | **2.0×–6.0×** | `65–80%` striatal RO at `10 mg BID`; `>80%` at `20–30 mg BID` |
| D2 `[3H]raclopride` `Ki` | **`22.0 nM`** in vitro; **`1.85 nM`** in vivo free PRL AAI (`PMC3675734`) | **0.85×–2.5×** *(10–30× PRL)* | Hyperprolactinemia from `5 mg` SD (`PMID:21890591`) |
| D2L (`[3H]methylspiperone`) / D3 | `D2L Ki=158 nM` (pChEMBL `6.80`), `D3 Ki=1,159 nM` (`CHEMBL3232915`) | `0.12–0.35×` / `0.016–0.048×` | Selective vs D1/5-HT2A/5-HT2C/H1/α1 (`>1–5 uM`) |
| Kv7.2–7.5 Channels | Neuronal Kv7 opener, low-uM (retigabine pocket) (`PMID:40702669`, 2025) | `<0.05×` (~1–2 uM EC50) | Off-target ion-channel opening (lacks retigabine aniline toxicophore) |
| Clinical TEAEs (`NCT00728195`) | *N*=498 (60% completed): **insomnia 17%**, **akathisia 13%**, dose-related **EPS** (sharp rise `>80%` RO, `PMID:23835881`); low weight gain (`-0.3/+0.3/+0.8 kg` vs olanzapine `+2.7 kg`, `PMID:23926573`) | On-target tox at `10–30 mg BID` | Unacceptable CNS/motor burden in aging/healthy cohorts |
| Repeat-Dose Tox (`PMID:24105799`) | 9-mo **cynomolgus monkey**: severe EPS-like signs (abnormal posture/eye movements/hallucination-like behavior) at low exposure; **NO safety margin** (rat: mammary PRL changes only) | `<1×` NHP margin | Precludes chronic dose escalation |
| hERG / QTc | Primary human hERG IC50 not retrieved from ChEMBL/PubMed full text | Data gap | Unverified cardiac liability |

**Anti-dopaminergic paradox:** MAO-B inhibition aims to *increase/preserve* synaptic dopamine in brain aging/Parkinson's. JNJ-37822681 blocks postsynaptic D2 receptors at `5–50×` lower free concentrations (`EC50,u=5.8–10.5 nM`), risking drug-induced parkinsonism, hyperprolactinemia, and geriatric antipsychotic mortality class risks.

## 5. ClinicalTrials.gov Audit (Aging / Longevity)

Only **2** trials are registered (0 results posted on CT.gov; **0 aging/longevity/inflammation/PD/AD trials**):
- **`NCT00728195`** (`EudraCT:2007-007083-22`, `37822681SCH2002`): Ph2, COMPLETED (`2008-11`→`2010-02`), *N*=498, acute schizophrenia (18–65 y), `10/20/30 mg BID × 12 wk` vs olanzapine/placebo (`PMID:22464973`).
- **`NCT01812642`** (`EudraCT:2007-007669-20`, `37822681SCH2003`): Ph2, COMPLETED (`2008-07`→`2008-12`), *N*=33, stable schizophrenia (20–55 y), `20 mg QD` or `10 mg BID` titrated to `80 mg/day`.

## 6. Verdict & Action

**`PK_SAFETY_BLOCK`** — At `10–30 mg BID`, `Cmax,u = 18.6–60.6 nM` gives `Cmax,u/IC50` of `0.19–0.61` (`100 nM`), `0.019–0.061` (`1 uM`), and `0.0019–0.0061` (`10 uM`). Reaching `100 nM–1 uM` free exposure requires `~2–50×` higher dosing (`~60–1,000 mg BID`), causing `>90–99%` D2 blockade, severe EPS/akathisia, hyperprolactinemia, and zero monkey tox margin. **Do not advance for MAO-B** without recombinant MAO-B IC50 verification and scaffold redesign removing the basic benzylpiperidine D2 pharmacophore.

**Citations:** `CHEMBL3234237`, `CHEMBL217`, `CHEMBL234`, `CHEMBL2039`, `CHEMBL1951`, `CHEMBL3232915`, `CAS:935776-74-2`, `DB12579`, `UNII:GJB2URS7NJ`, `NCT00728195`, `NCT01812642`, `EudraCT:2007-007083-22`, `EudraCT:2007-007669-20`, Hoeben et al. *PAGE* 20 (2011) Abstr 2069, `PMID:21421319`, `PMID:21890591`, `PMID:22290934`, `PMID:22464973`, `PMID:22490380`, `PMID:22773165`, `PMID:22995972`, `PMID:23392818` (`PMC3675734`), `PMID:23754735`, `PMID:23835881` (`PMC3603470`), `PMID:23926573`, `PMID:24105799`, `PMID:30051456` (`PMC6177617`), `PMID:37944261` (`PMC10981403`), `PMID:40562708` (`PMC12202393`), `PMID:40702669`.