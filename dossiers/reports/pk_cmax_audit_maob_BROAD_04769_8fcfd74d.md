<!-- task_key=pk_cmax_audit:maob_BROAD_04769 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK / Cmax Audit — ZK-811752 (`maob_BROAD_04769`)

**Candidate:** `ZK-811752` (`BX471` / `BX-471` / `BAY 86-5047`) | **Target:** Monoamine oxidase B (`MAO-B`, `CHEMBL2039`, UniProt `P27338`) | **Computational Input:** `consensus_kcal = -11.299`, `md_verdict = STABLE_BINDER` | **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Executive Summary

`ZK-811752` (universally developed and published as **BX471** / **BAY 86-5047** by Berlex Biosciences / Schering AG / Bayer) is a **discontinued Phase 2 non-peptide CCR1 antagonist**, *not* an approved drug (zero FDA/EMA labels or DailyMed SPLs). Its verified Phase 2 oral dosing regimen in endometriosis (`NCT00185341`) was **600 mg (2 × 300 mg tablets) orally three times daily (1,800 mg/day) for 12 weeks**.

Critically, **exact human peak plasma `Cmax`, `AUC`, absolute oral bioavailability (`%F`), `Vd`, `CL`, and food effect are NOT publicly disclosed** in open regulatory filings, ChEMBL, or open-access literature (Bayer discontinued the program after negative Phase 2 efficacy trials in MS and endometriosis; `PMC2766484` full text is publisher-restricted / abstract-only in NCBI E-utilities). However, **three verified human PK/ADME anchors** exist in public databases:
1. **Human elimination `t1/2` = 2.3 h** (`CHEMBL2176887` / `PMID:22931505` / PubChem `AID 707899`).
2. **Human plasma protein binding (`PPB`) = 97.95%** (`fu,p = 0.0205`, equilibrium dialysis; `CHEMBL3301361` / `AID 1159389`).
3. **Human liver microsome (`HLM`) turnover:** `CL = 16.0 mL/min/kg` (`CHEMBL1147927` / `PMID:17383873`) and `CLint = 21.0 mL/min/g` (`21 µL/min/mg`; `CHEMBL3301361` / `AID 1159394`).

Because `t1/2 = 2.3 h` forces TID dosing (`τ/t1/2 = 3.48`, `Cmin/Cmax = 0.164`) and high PPB cuts unbound exposure **49-fold**, first-principles 1-compartment steady-state modeling at **600 mg PO TID** (across realistic `F = 23–60%` and `CL = 8.9–16 mL/min/kg`) yields **`Cmax,u ≈ 20.2–102.7 nM`** and **`Cmin,u ≈ 3.3–16.9 nM`** (worst-case rat-like `F = 2%`: **`Cmax,u = 1.8 nM`**). Plasma unbound exposure fails to reach `1 µM` or `10 µM` even transiently at peak (`0.02–0.10×` and `0.002–0.010×`), and cannot chronically sustain `100 nM` (`Cmin,u/100 nM = 0.03–0.17×`). Combined with **borderline BBB properties** (`TPSA = 87.9 Å²`, urea `HBD = 2`, inconclusive P-gp), a **reversible non-covalent scaffold** (no MAO-B warhead), and **zero experimental MAO-B bioactivity data**, the translational verdict is **`PK_LOW_EXPOSURE`**.

---

## 2. Compound Identity, Salt Reconciliation & On-Target vs. MAO-B Data

| Field | HCl Salt (Query Entry) | Free Base (Active Moiety) | Source |
| :--- | :--- | :--- | :--- |
| Primary Names | `ZK-811752`, `BX471`, `BAY 86-5047` | `BX-471 free base` (`BX-741` typo syn.) | PubChem / CT.gov |
| CAS / UNII | `288262-96-4` / `L350B5LO1J` | `217645-70-0` / `76K17ZG4ZN` | PubChem |
| PubChem CID | `5311124` | `512282` | PubChem PUG REST |
| ChEMBL ID | `CHEMBL535607` (max phase 2) | `CHEMBL232656` (parent, max phase 2) | ChEMBL v3x |
| Formula / MW | `C21H25Cl2FN4O3` / `471.35 g/mol` (PubChem `471.3`) | `C21H24ClFN4O3` / `434.90 g/mol` | PubChem / Calc. |
| Salt-to-Free Factor | `434.90 / 471.35 = 0.9227` (`600 mg HCl = 553.6 mg free base`) | `1.000` | Stoichiometry |
| InChIKey | — | `XQYASZNUFDVMFH-CQSZACIVSA-N` | PubChem |
| Physicochemistry | — | `LogP = 2.1` (meas., `CHEMBL2176887`); `XLogP = 2.5`; `ALogP = 3.08`; `TPSA = 87.9 Å²`; `HBD = 2`; `HBA = 4–5`; `RotB = 6`; `QED = 0.73`; `Ro5 = 0` | PubChem / ChEMBL |
| Origin / Patent | Berlex / Schering AG (Bayer); `WO-09856771` | Reversible 4-fluorobenzylpiperazine aryloxyacetamide-urea | `PMID:12137405` |

* **Primary Pharmacology (Human CCR1, `CHEMBL2413`):** Potent competitive/allosteric antagonist: binding `Ki = 1.0–5.5 nM` (`PMID:10748002`, `CHEMBL2176887`), `Kd = 1.0 nM` (`PMID:22931505`); THP-1 chemotaxis `IC50 = 1.1–1.5 nM` (`CHEMBL4371017`, `CHEMBL1140942`), THP-1 Ca²⁺ flux `IC50 = 0.4 nM` (`CHEMBL1141202`), CCL3 binding `31 nM` (`CHEMBL1147927`), CHO-K1 `40 nM` (`CHEMBL1141202`). **Species shift:** rat CCR1 `Kd = 121 nM` (`IC50 = 59–550 nM`); mouse CCR1 `Kd = 200 nM` (`IC50 = 615–1,500 nM`).
* **Off-Target Selectivity & MAO-B Gap:** >10,000-fold selective over 28 GPCRs (`PMID:10748002`). Weak PRESTO-Tango hits in ChEMBL/PubChem: `GPR35` (`IC50 = 1.07 µM`, `AID 2039489`), `GPR65` (`2.37 µM`, `AID 2039490`), `FPR3` (`3.84 µM`, `AID 2039486`). **Direct MAO-B (`CHEMBL2039` / `P27338`) records: ZERO** across ChEMBL (all 1,977 activities on `CHEMBL232656` + 9 on `CHEMBL535607`), PubChem BioAssay (211 assays on CID `512282` + 9 on `5311124`), and PubMed/EuropePMC. Note that `ZK-811752` lacks any irreversible MAO-B warhead (propargylamine/hydrazine), so reversible binding kinetics govern target occupancy.

---

## 3. Clinical Dosing, Regulatory Status & Trial Landscape

OpenFDA (`/drug/label.json`: HTTP 404) and DailyMed (`total_elements: 0` for `BX471` and `ZK811752`) confirm **no approved prescribing label**. EUCTR search for `2004-000630-37` returned no public adult Phase 1 protocol summaries.

| Trial / Study | Registration | Population / N | Oral Regimen & Duration | Outcome & Safety |
| :--- | :--- | :--- | :--- | :--- |
| Phase 2 Endometriosis (EAPP) | `NCT00185341` / EudraCT `2004-000630-37` (Bayer `91399`) | Women 18–45 yr; `N = 110` (`COMPLETED` Feb 2007) | **`600 mg (2 × 300 mg tablets) PO TID` = `1,800 mg/day` × 12 wk** | **Failed efficacy** (VAS `p = 0.45`, analgesics `p = 0.82`); **well tolerated**, no major safety signals (`PMID:28168715`) |
| Phase 2 RRMS | Not on CT.gov (Schering AG) | RRMS patients; `N = 105` | Oral BX471 × 16 wk (exact dose not in abstract) | **Failed primary MRI endpoint**; well tolerated (`PMID:17130431`). Sub-study (`n = 34`): no ICAM-1/3 change (`PMID:20086017`) |
| ICH E14 Thorough QT (TQT) | `PMC2766484` (Bayer Schering) | Healthy volunteers; `N = 74` (3-way crossover) | Therapeutic oral doses (exact dose paywalled) | **Negative TQT:** `QTcF +2.93 ms` (95% CI `1.00, 4.86`), `QTcB +3.30 ms` (`0.85, 5.74`) vs. positive control `+10.26 ms` (`PMID:19740402`) |
| Aging / Longevity / PD / AD | CT.gov query (0 hits for BX471) | — | None | **0 clinical trials** in aging, longevity, AD, or PD. Preclinical aging/CNS models exist (see Section 6) |

*Class PD Context:* Clinical CCR1 trials (including BX471) consistently highlighted that blocking leukocyte chemotaxis requires **≥90% trough receptor occupancy** continuously (`PMID:21451509`, Dairaghi et al. 2011; `PMID:21747955`, Lebre et al. 2011). Also, `PMID:37479520` (`PMC10364147`, 2023) re-used `PMID:28168715` only as a historical placebo-control case study.

---

## 4. Pharmacokinetic & ADME Parameter Table (Human vs. Preclinical)

| Parameter | Human (Verified / In Vitro) | Preclinical (Species-Dependent) | Source / Status |
| :--- | :--- | :--- | :--- |
| Standard oral clinical dose | **`600 mg PO TID` (`1,800 mg/day`)** | Mouse: `3–50 mg/kg` IP/SC; rat: `0.5 µmol/kg` IV | `NCT00185341`; `PMID:38673922`, `37903056` |
| Oral bioavailability (`%F`) | **Not disclosed** (first-pass cap `F_h ≤ 23%` *if* HLM `CL = 16` is blood `CLh`) | **Dog: `60%`** (`ND` in Brown 2007); **Monkey: `ND`**; **Rat: `2.0%`** vs. **`100%`** | `PMID:10748002`, `17383873`, `16198561` |
| Elimination half-life (`t1/2`) | **`2.3 h`** | Dog `4.0 h`; Monkey `0.8 h`; Rat `0.7 h` (Brown) / `1.9 h` (Revesz) | `CHEMBL2176887` (`PMID:22931505`); `CHEMBL1147927`, `1141202` |
| Plasma protein binding (`PPB`) / `fu` | **`97.95%` bound / `fu,p = 0.0205` (`2.05%`)** | Not reported | `CHEMBL3301361` (AstraZeneca, `AID 1159389`) |
| Clearance (`CL` / `CLint`) | HLM **`16.0 mL/min/kg`**; HLM **`CLint = 21.0 µL/min/mg`** (`21.0 mL/min/g`) | IV `CL` (mL/min/kg): Dog `1.7`, Monkey `8.9`, Rat `33.0` | `CHEMBL1147927` (`PMID:17383873`); `CHEMBL3301361` |
| `Vdss` | **Not disclosed** (implied `1.77–3.19 L/kg` at `CL = 8.9–16`, `t1/2 = 2.3 h`) | Dog `0.6 L/kg`; Monkey `0.6 L/kg`; Rat `1.7 L/kg` (also `0.5 L/kg` cited) | `CHEMBL1147927`; `PMC12109411` |
| Peak plasma `Cmax` (total / unbound) | **Not disclosed** (modeled bracket below) | Rat PO: `400 nM` (`174 ng/mL` free-base eq.) | `CHEMBL1141202` (`PMID:16198561`) |
| `AUC` | **Not disclosed** (modeled `AUC0–8` below) | Rat PO: `139 ng·h/mL` | `CHEMBL1141202` (`PMID:16198561`) |
| Food effect | **Not disclosed** (no stipulation in CT.gov) | Not reported | `NCT00185341` |
| Major metabolic pathways (CYP/UGT) | Human mass-balance / UGT **not disclosed**. Cell-based CYP qHTS: **CYP3A4 Inactive** (`AID 1645841`), **CYP2D6 Inconclusive** (`21.32 µM`, `AID 1645840`), **CYP2C9 Active** (`4.77 µM`, `AID 1645842`), **CYP3A7 Active** (`7.08 µM`, `AID 1963596`; stability Inactive `AID 2282659`) | High RLM `62`, MLM `42`, DLM `28 mL/min/kg` turnover | PubChem CID `512282` qHTS; `CHEMBL1147927` |
| BBB / CSF / `Kp,uu,brain` | **Not disclosed**. Borderline CNS descriptors (`TPSA 87.9 Å²`, urea `HBD 2`, `MW 434.9`, `LogP 2.1`); **P-gp Inconclusive** (`AID 1346986/1346987`, `3.26 µM`) | No measured brain/plasma ratio found | PubChem / ChEMBL |

> **Important Literature Caveat:** Secondary papers (e.g., `PMC13696989`, `PMC11050472`) routinely describe BX471 as having *"excellent oral bioavailability"*—that claim traces back exclusively to **dog `%F = 60%`** (`PMID:10748002`), *not* human oral bioavailability. Rat `%F` varies 50-fold (`2%` vs. `100%`) across studies, underscoring sensitivity to dose/formulation and first-pass metabolism.

---

## 5. Free-Concentration Arithmetic & Target-Engagement Ratios (Modeled Sensitivity Bracket)

Because measured human `Cmax` is unpublished, steady-state plasma concentrations for **`600 mg PO TID` (`τ = 8 h`)** are modeled via standard 1-compartment oral kinetics (`t1/2 = 2.3 h` → `ke = 0.3014 h⁻¹`, assumed rapid IR absorption `ka = 1.5 h⁻¹` → `tmax = 1.34 h`, `Rac = 1.099`, `τ/t1/2 = 3.48`, `Cmin/Cmax = 0.164`, `Cmax/Cavg = 1.81`). Unbound exposure uses verified human **`fu,p = 1 − 0.9795 = 0.0205`** (`Cmax,u = Cmax,total × 0.0205`, `MW = 434.90 g/mol`):

*Formula Check (Base-Mid):* `770 ng/mL ÷ 434.90 g/mol × 1,000 = 1,771 nM (1.77 µM)` → `1,771 nM × 0.0205 = 36.3 nM` unbound peak.

| Modeled Scenario (`600 mg TID`, `70 kg`) | Implied `Vd` (L/kg) | `AUC0–8` (µg·h/mL) | `Cmax,tot` (ng/mL) | `Cmax,tot` (µM) | **`Cmax,u` (nM)** | `Cmin,u` (nM) | `Cmax,u / IC50` (`100 nM` / `1 µM` / `10 µM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Worst-case (rat `F=2%`, HLM `CL=16`, `553.6 mg` fb) | `3.19` | `0.16` | `37` | `0.09` | **`1.8`** | `0.3` | `0.02×` / `0.002×` / `0.0002×` |
| Base-low (`Fh=23%`, HLM `CL=16`, `553.6 mg` fb) | `3.19` | `1.89` | `428` | `0.99` | **`20.2`** | `3.3` | `0.20×` / `0.020×` / `0.0020×` |
| Base-mid (`F=23%`, monkey `CL=8.9`, `553.6 mg` fb) | `1.77` | `3.41` | `770` | `1.77` | **`36.3`** | `6.0` | `0.36×` / `0.036×` / `0.0036×` |
| Dog-like `F` / high `CL` (`F=60%`, `CL=16`, `553.6 mg` fb) | `3.19` | `4.94` | `1,118` | `2.57` | **`52.7`** | `8.7` | `0.53×` / `0.053×` / `0.0053×` |
| Dog-like `F` / monkey `CL` (`F=60%`, `CL=8.9`, `600 mg` fb) | `1.77` | `9.63` | `2,178` | `5.01` | **`102.7`** | `16.9` | `1.03×` / `0.103×` / `0.0103×` |
| *Unlikely upper bound* (`F=60%`, dog `CL=1.7`, `600 mg` fb)* | `0.34`* | `50.42` | `11,402` | `26.22` | **`537.5`** | `88.4` | `5.37×` / `0.537×` / `0.0537×` |

*\*Physiologically implausible: implied `Vd = 0.34 L/kg` is smaller than dog/monkey `Vdss = 0.6 L/kg` and total body water; furthermore `Cmax,tot = 26.2 µM` would exceed in vitro HepG2 cytotoxicity (`4.8 µM`) and CYP2C9 inhibition (`4.77 µM`).*

**Cross-check vs. CCR1 PD:** Across the plausible bracket (`CL = 8.9–16 mL/min/kg`, `F = 23–60%`), trough **`Cmin,u = 3.3–16.9 nM`** only marginally covers CCR1 `Ki = 1–5.5 nM` (below the `≥9× Ki` threshold for ≥90% continuous RO in higher-CL/lower-F scenarios), explaining both the extreme `1,800 mg/day TID` regimen and the Phase 2 clinical efficacy failures. **Note on AZ HLM Scaling:** Scaling AstraZeneca `CLint = 21 µL/min/mg` directly (`21 × 45 × 20 / 1,000 = 18.9 mL/min/kg`) with `fu,p = 0.0205` (no `fu,mic` correction) gives a well-stirred `CLh = 0.38 mL/min/kg`, which conflicts with the observed `t1/2 = 2.3 h` unless `Vd` were `<0.1 L/kg` or extra-hepatic/non-microsomal clearance dominates—confirming direct human PK measurement is indispensable.

---

## 6. CNS / BBB, Aging Biology & Safety Audit

* **BBB & CNS Translation:** Although BX471 improved outcomes in aged-mouse meningeal lymphatic dysfunction (`PMID:42065919`, 2026), MPTP Parkinson's mice (`PMID:38673922`, 10–30 mg/kg IP), retinal degeneration (`PMID:37903056`, 50 mg/kg SC q12h), and rat EAE (`PMID:10748002`), **none of these prove parenchymal unbound brain exposure**, because peripheral/meningeal CCR1⁺ leukocyte recruitment and MPTP-disrupted BBB operate outside an intact BBB. Targeting mitochondrial **MAO-B (`P27338`)** requires true parenchymal `Cbrain,u`. With `TPSA = 87.9 Å²`, a strongly H-bonding urea moiety (`HBD = 2`), `MW = 434.9 Da`, `PPB = 97.95%`, and inconclusive P-gp status (`AID 1346986/1346987`), `Kp,uu,brain` is likely **< 0.5**—driving free brain concentrations below plasma `Cmax,u`.
* **Safety Profile:** Human clinical safety is **reassuring** (well tolerated over 12–16 weeks at up to `1,800 mg/day`; negative ICH E14 TQT `QTcF +2.93 ms`). Preclinical/in vitro liabilities warrant monitoring: (a) 6-week murine liver fibrosis mortality at `50 mg/kg SC` 1–2×/day (`3` BX471 vs. `1` vehicle in BALB/c; `5` BX471 deaths in cholestatic `Abcb4-/-` mice; `PMID:34337167` / `PMC8313839`), (b) HepG2 cytotoxicity `IC50 = 4.8 µM` (`AID 1962016`), MV4-11 viability `0.82–0.93 µM` (`AID 1963823/1963824`), cytotoxicity counterscreen `2.51 µM` (`AID 1645845`), and CYP2C9 `4.77 µM` (`AID 1645842`). Note that at plausible *unbound* plasma concentrations (`20–103 nM`), safety margins vs. HepG2/CYP2C9 are ~`47–240×`, though hepatic accumulation (`Abcb4-/-` sensitivity) remains a caveat for chronic dosing.

---

## 7. Verdict & Experimental Next Steps

**Verdict: `PK_LOW_EXPOSURE`**

* **Rationale:** (1) No approved label or published human `Cmax`/`%F`; (2) short human `t1/2 = 2.3 h` and high `PPB = 97.95%` (`fu,p = 0.0205`) constrain plausible `600 mg TID` unbound plasma exposure to `Cmax,u ≈ 20–103 nM` / `Cmin,u ≈ 3.3–17 nM` (worst-case `1.8 nM`), falling far short of `1 µM` (`0.02–0.10×`) and `10 µM` (`0.002–0.010×`) and unable to sustain `100 nM` chronically; (3) borderline BBB/urea TPSA/HBD + inconclusive P-gp further erode CNS free exposure for MAO-B; (4) reversible scaffold with zero measured MAO-B inhibition.
* *Upgrade Condition:* Reclassify to `PK_PULSE_ONLY` **only** if experimental biochemical MAO-B `IC50 ≤ 100 nM` **and** measured `Kp,uu,brain ≥ 0.5–1.0` with human `Cmax,total ≥ 5 µM` (`~2,175 ng/mL`). Otherwise, deprioritize `ZK-811752` as a direct MAO-B repurposing candidate (its true aging opportunity lies in peripheral/meningeal **CCR1** blockade per `PMID:42065919`, not MAO-B).

---

## 8. Verified References

* `NCT00185341` (EudraCT `2004-000630-37`, Bayer `91399`) — Phase 2 endometriosis, `600 mg PO TID × 12 wk`.
* `PMID:28168715` — Trummer D et al., *Acta Obstet Gynecol Scand* 2017;96(6):694–701 (`DOI:10.1111/aogs.13105`).
* `PMID:17130431` — Zipp F et al., *Neurology* 2006;67(10):1880–1883 (`DOI:10.1212/01.wnl.0000244420.68037.86`).
* `PMID:20086017` — Reuss R et al., *Mult Scler* 2010;16(3):366–369.
* `PMID:19740402` (`PMC2766484`) — Vandemeulebroecke M et al., *Br J Clin Pharmacol* 2009;68(3):435–446.
* `PMID:10748002` — Liang M et al., *J Biol Chem* 2000;275(25):19000–19008.
* `PMID:12137405` — Elices MJ, *Curr Opin Investig Drugs* 2002;3(6):865–869.
* `PMID:17383873` (`CHEMBL1147927`) — Brown MF et al., *Bioorg Med Chem Lett* 2007;17(11):3109–3112.
* `PMID:16198561` (`CHEMBL1141202`) — Revesz L et al., *Bioorg Med Chem Lett* 2005;15(23):5160–5164.
* `PMID:22931505` (`CHEMBL2176887`, `AID 707899`) — Pease J & Horuk R, *J Med Chem* 2012;55(22):9363–9392.
* `CHEMBL3301361` (`DOI:10.6019/CHEMBL3301361`, `AID 1159389`, `AID 1159394`) — AstraZeneca human PPB & HLM CLint.
* `PMID:21451509` — Dairaghi DJ et al., *Clin Pharmacol Ther* 2011;89:726–734.
* `PMID:21747955` (`PMC3128605`) — Lebre MC et al., *PLoS One* 2011;6(7):e21772.
* `PMID:34337167` (`PMC8313839`) — *Biochem Biophys Rep* 2021 (liver fibrosis mortality).
* `PMID:37479520` (`PMC10364147`) — *BMJ Open* 2023 (historical placebo re-evaluation).
* `PMID:42065919` — Yuan Y et al., *Aging Dis* 2026 (`DOI:10.14336/ad.2026.0132`).
* `PMID:38673922` (`PMC11050472`) — Repici A et al., *Int J Mol Sci* 2024;25(8):4337.
* `PMID:37903056` (`PMC10615370`) — *eLife* 2023 (retinal degeneration).
* `PMID:42928994` (`PMC13696989`) — Hasan A et al., *Pharmacol Res Perspect* 2026;14(6):e70332.
* `PMID:40427068` (`PMC12109411`) — *Biomedicines* 2025 (hemorrhagic shock rat model).
* PubChem CID `512282` qHTS: `AID 1645840`, `1645841`, `1645842`, `1963596`, `2282659`, `1346986`, `1346987`, `1962016`, `1645845`, `1963823`, `1963824`, `2039486`, `2039489`, `2039490`.