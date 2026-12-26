<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04389 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK & Cmax Audit: Tipifarnib (`nlrp3_BROAD_04389`)

**Verdict: `PK_SAFETY_BLOCK`** *(dual barrier: dose-limiting oncology toxicity blocks chronic dosing/escalation, and unbound human `Cmax` of **11.2–19.5 nM** falls 5–90× below typical 0.1–1 µM repurposing potencies)*

## 1. Identity, Regulatory Status & Target Context

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Name / IDs** | Tipifarnib (`R115777`, `Zarnestra`, `NSC760444`); CID `159324`; CAS `192185-72-1`; `CHEMBL289228`; `DB04960`; UNII `MAT637500A`; `CHEBI:141969`; KEGG `D03720` | PubChem / ChEMBL |
| **PhysChem** | `C27H22Cl2N4O`, MW **489.41 g/mol**; InChIKey `PLHJCIYEEKOWNM-HHHXNRCGSA-N`; diprotic base (`pKa1=6.1`, `pKa2=3.3`); BCS Class 2; `XLogP=4.1` (`LogP=4.41` IB, `ALogP=5.50`); `TPSA=64.2 Å²`; `HBD=1`, `RTB=4`; sol. `0.812 µg/mL`; Caco-2 `Papp=13.3×10⁻⁶ cm/s` | PubChem; ChEMBL; `PMID:38807307` |
| **Primary MoA** | FTase (`CHEMBL2094108`/`CHEMBL2095178`) inhibitor: **IC50 = 0.57–0.90 nM** (`0.86 nM` lamin B; `7.9 nM` K-RasB); GGTase-I IC50 = `1.1–10 µM` (`>1,200×` selectivity) | ChEMBL; `PMID:11196150` |
| **Target Audit** | NLRP3 (`Q96P20`, `NLRP3_HUMAN`, 1036 aa); docking `-9.748 kcal/mol` (`STABLE_BINDER`). **0 bioactivities** in ChEMBL (`CHEMBL1741208`, `CHEMBL6195683`) | UniProt / ChEMBL |
| **Regulatory** | **Phase 3, NOT FDA/EMA-approved.** OpenFDA `/drugsfda` & `/label` return `404` (updated 2026-10-28); PubChem cites **FDA Not Approvable Letter (June 2005)**. *(Review `PMID:42210414` mentions "approval" in HNSCC, uncorroborated by OpenFDA or `NCT03719690`.)* | OpenFDA; PubChem |

## 2. Human Dosing, ADME & Pharmacokinetic Parameters

No FDA/EMA prescribing label exists. Parameters integrate the 2024 Simcyp PBPK paper using Kura/Janssen clinical data (`PMID:38807307`, `PMC11330181`, DOI `10.1002/psp4.13165`), popPK (`n=1,083`, `PMID:16842381`, `PMC1885079`), Phase I/II trials, and ChEMBL ADME.

| Parameter | Human Value | Notes / Condition | Source |
| :--- | :--- | :--- | :--- |
| **Dosing** | **600 mg PO BID w/ food**, D1–7 & D15–21 q28d (HNSCC); **300 mg PO BID** D1–21 q28d (solid/lymphoma/GBM); **600 mg BID** D1–21 (AML Ph3); **1,200 mg BID** wk-on/wk-off MTD (AML) | Healthy volunteers limited to **50–300 mg SD** due to hematologic AE risk | `NCT03719690`; `PMID:33750196`; `PMID:19470696`; `PMID:21625235`; `PMID:38807307` |
| **Oral `%F`** | **34.0 ± 10.0%** (IV 25 mg vs PO 50 mg, `BEL-5`; PBPK `36.4 ± 9.9%`); **26.7%** popPK (solution/capsule/tablet equal, `25–1,300 mg`) | `fa=0.92 ± 0.09` (near-complete absorption; high first-pass limits `%F`) | `PMID:38807307`; `PMID:16842381` |
| **Tmax / Linearity** | `0.5–4 h` (Zujewski), `1–5 h` (Punt); linear `100–1,400 mg` BID; SS in `2–3 d`; low acc. (`1.17–1.20×` D5/D1) | High inter-patient PK variability | `PMID:10673536`; `PMID:11290865`; `PMID:21625235` |
| **Food Effect** | High-fat meal ↑AUC **`1.26–1.34×`**, ↑Cmax `1.14–1.39×` (`50–100 mg`, `BEL-4`); PBPK `600 mg`: AUC `1.48×` (`3,879→5,754 ng·h/mL`), Cmax `1.23×` (`879→1,078 ng/mL`) | Negligible with oral solution | `PMID:38807307` |
| **ARA Effect** | `50 mg` obs: ranitidine AUC `0.77×`, omeprazole `0.89×`. `600 mg` PBPK (D/S `790` at pH 6): ranitidine AUC `0.42×`/Cmax `0.36×` (`441 ng/mL`); omeprazole AUC `0.58×`/Cmax `0.53×` (`644 ng/mL`) | Stagger PPI/H2RA dosing | `PMID:38807307` |
| **PPB (`fu`) / B:P** | **99.22–99.38% HSA-bound.** **`fu=0.0078`** (healthy); **`fu=0.0062`** (cancer, `BEL-15`); ChEMBL `0.0066` (`CHEMBL1136429`). **`B:P=0.74`** | Used directly for `Cmax,u` math | `PMID:38807307`; ChEMBL |
| **Vss / CL / `t1/2`** | `Vss=126 L` (`1.54 L/kg`); `Vc=54.6 L/70 kg`. `CL_IV=35 L/h` (healthy) vs **`21.9 L/h`** (cancer; `~1.88×` higher `AUCτ/dose`). `CL_R=0` (`<0.1%` urine unchanged). Biphasic **`t1/2 ~5 h / 16 h`** (ChEMBL `16.0 h`, `CHEMBL1152782`; pediatric `4.7 h`; `MRT=Vss/CL` `3.6–4.9 h`) | Low D5 accumulation confirms short effective `t1/2` (~2.5–3.4 h) | `PMID:38807307`; `PMID:16842381`; `PMID:10673536`; `PMID:20860038` |
| **Metabolism** | **UGT1A4 (`fm=60.5%`)** + **CYP3A4 (`fm=36.4%`)**. `[¹⁴C]` mass balance (`50 mg`, `BEL-13`): **`~80%` feces** (`CHEMBL2040745`; `~30%` oxidative metabolites, `6%` unchanged), `~10%` urine (glucuronide). Plasma glucuronide ≫ parent; no CYP2D6 effect | Hepatic elimination dominant | `PMID:38807307`; `PMID:16988200`; `PMID:16544144` |
| **DDIs / Organs** | **Victim (`KO-TIP-014`):** itraconazole AUC **`2.14×`**/Cmax **`1.82×`**; rifampicin AUC **`0.15×`**/Cmax **`0.22×`**; EIAEDs halve AUC (`PMID:16170172`). **Perpetrator:** CYP `Ki=0.35–2.90 µM` (CYP3A4 `1.05 µM`; IC50 `1.7–4.06 µM`), weak (`GMR<1.32`). **HI (PBPK `600 mg` BID D5):** mild `1.64×`, mod `2.67×`, **severe `5.14×` AUC** (`fu→0.016`). **RI:** `1.01–1.32×` | Verified against `R115777-NED-3` | `PMID:38807307`; `PMID:16170172`; ChEMBL |
| **BBB / CNS** | **No human CSF, Kp, or `Kp,uu,brain` reported** in `PMC11330181` or PubMed PK abstracts. `TPSA=64.2 Å²` allows diffusion, but `ABCB1` `1236C>T` ↑AUC (`5,303 vs 3,619 ng·h/mL`, `p=0.047`) and MRP1 is inhibited (`PMID:28258008`). Ataxia/confusion at `1,200 mg` BID signals partial CNS entry; GBM trials had poor efficacy (`16.7%` 6-mo PFS non-EIAED; `0%` preradiation responses) | Unquantified CNS free fraction | `PMID:15122075`; `PMID:11369625`; `PMID:16877733`; `PMID:18725460` |

## 3. Free-Concentration Math & Target-Engagement Ratios

Exact arithmetic (`MW = 489.41 g/mol`): `Cmax,total [nM] = (Cmax [ng/mL] / 489.41) × 1,000`; `Cmax,u [nM] = Cmax,total [nM] × fu` (`0.0078` healthy; `0.0062` cancer).

| Regimen & Source | Total `Cmax` (`ng/mL` / `µM`) | `fu` | `Cmax,u` (`nM`) | `/ FTase` (`0.86 nM`) | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `50 mg` SD fasted (obs, `BEL-4`, `PMID:38807307`) | `110` / `0.22` | `0.0078` | **1.75** | `2.0×` | `0.018×` | `0.0018×` | `0.00018×` |
| `100 mg` SD fasted (obs, `BEL-4`, `PMID:38807307`) | `260` / `0.53` | `0.0078` | **4.14** | `4.8×` | `0.041×` | `0.0041×` | `0.00041×` |
| `300 mg` BID SS (obs, `PMID:11290865`) | `881±393` / `1.80` | `0.0062` | **11.16** | **13.0×** | **0.112×** | **0.0112×** | **0.00112×** |
| `600 mg` SD fasted (PBPK, `PMID:38807307`) | `879` / `1.80` | `0.0078` | **14.01** | `16.3×` | `0.140×` | `0.0140×` | `0.00140×` |
| `600 mg` SD high-fat fed (PBPK, `PMID:38807307`) | `1,078` / `2.20` | `0.0078` | **17.18** | **20.0×** | **0.172×** | **0.0172×** | **0.00172×** |
| `600 mg` SD fed ctrl (PBPK ARA tbl, `PMID:38807307`) | `1,223` / `2.50` | `0.0078` | **19.49** | **22.7×** | **0.195×** | **0.0195×** | **0.00195×` |
| `600 mg` SD fed + omeprazole (PBPK) | `644` / `1.32` | `0.0078` | **10.26** | `11.9×` | `0.103×` | `0.0103×` | `0.00103×` |
| `600 mg` SD fasted + itraconazole (`1.82×`) | `1,600` / `3.27` | `0.0078` | **25.50** | `29.7×` | `0.255×` | `0.0255×` | `0.00255×` |
| `1,200 mg` BID D1 med (obs, `PMID:21625235`) | `906` / `1.85` | `0.0062` | **11.48** | `13.3×` | `0.115×` | `0.0115×` | `0.00115×` |
| `1,200 mg` BID D5 MTD (obs, `PMID:21625235`) | `1,210` / `2.47` | `0.0062` | **15.33** | **17.8×** | **0.153×** | **0.0153×** | **0.00153×** |
| `1,200 mg` BID D5 `Cmin` (obs, `PMID:21625235`) | `166` / `0.34` | `0.0062` | **2.10** | **2.4×** | `0.021×` | `0.0021×` | `0.00021×` |
| `1,400 mg` BID D1 supra-MTD (`PMID:21625235`) | `3,920` / `8.01` | `0.0062` | **49.66** | `57.7×` | `0.497×` | `0.0497×` | `0.00497×` |

- **Exposure gap:** Tolerated doses achieve `Cmax,u = 11.2–19.5 nM` — **5.1–9.0× below `100 nM`**, **51.3–89.6× below `1 µM`**, and **>500× below `10 µM`**. Reaching `Cmax,u/IC50 ≥ 1` requires direct NLRP3 **`IC50 ≤ 11–19 nM`**. Even supra-MTD `1,400 mg` BID (`49.7 nM`, DLT hypotension/renal) misses `100 nM` by `2×`.
- **FTase selectivity wall:** Clinical `Cmax,u` already exceeds FTase `IC50` (`0.86 nM`) by **13.0–22.7×** (`Cmin,u/IC50 = 2.4×`), inhibiting PBMC FTase `>75%` even at `100 mg` BID (`PMID:18223226`). Reaching `0.1–1 µM` free NLRP3 exposure would inflict **~116–1,160× FTase over-engagement**.

## 4. ClinicalTrials.gov, Aging/Inflammation & Safety Block

- **CT.gov (`92` studies; `0` aging/longevity/NLRP3/neurodegeneration/autoimmune trials):** The 7 keyword hits are elderly AML/MDS (`NCT00093990`, `NCT00027872`, `NCT00602771`, `NCT00112853`, `NCT02845232`, `NCT00510939`) and pediatric NF1 (`NCT00021541`). All Phase 3 trials missed primary endpoints: `NCT00005648` (PDAC, `n=688`, `PMID:15084616`), `NCT00093990` (AML vs BSC, `n=457`, OS 107 vs 109 d, HR `1.02`, `p=0.843`, `PMID:19470696`), and `NCT00093470` (E2902 AML maintenance, `PMID:34773794`). `NCT03719690` (`AIM-HN`, `n=296`, `mHRAS` HNSCC) yielded IRF ORR **`20.0%`** (95% CI `10.0–33.7%`), vs `55%` in `NCT02383927` (`RUN-HN`, `PMID:33750196`). Other notable trials: `NCT04997902` (`KURRENT-HN`, `PMID:41851057`), `NCT02464228` (PTCL), `NCT02779777` (MDS, terminated), `NCT04284774` (Pediatric MATCH), `NCT06540963` (neuroblastoma).
- **Inflammation/progeria:** Suppresses LPS-induced IL-1β/IL-6/TNF-α/NF-κB via TLR4/IκB-α independent of Ras (`PMID:16352705`), lowers IL-1β in MKD monocytes (`PMID:21430599`, `PMID:24073415`), and mitigates HGPS vascular disease in mice (`PMID:18838683`, `PMID:16186497`). However, direct NLRP3 binding is unvalidated, and **lonafarnib** (not tipifarnib) is approved for human progeria.
- **Chronic safety block:**
  - **Continuous vs intermittent `300 mg` BID (`PMID:12829668`):** G3–4 neutropenia **`43% vs 14%`** (`p=0.016`), G3–4 thrombocytopenia **`26% vs 3%`** (`p=0.013`), G2–3 neurotoxicity **`37% vs 3%`** (`p=0.0004`). Continuous `300 mg` BID caused G3 neurotoxicity at wk 8 (`PMID:12039935`); `600 mg` BID required dose reduction/stop in `41%` (`PMID:15051776`).
  - **Intermittent `AIM-HN` (`NCT03719690`, `n=59`):** SAEs **`47.5%`** (pneumonia 9, anemia 4, febrile neutropenia 3, sepsis 3, AKI 2); other AEs **`94.9%`** (anemia `49.2%`, neutropenia `33.9%`, leukopenia `22.0%`, thrombocytopenia `18.6%`, creatinine ↑`16.9%`).
  - **Exposure-toxicity (`PMID:17378913`, `n=673`):** AUC drives G≥3 neutropenia (`OR 1.69 [1.47–1.95]`) and thrombocytopenia (`OR 1.41 [1.21–1.63]`), plus creatinine (`1.18`), peripheral neuropathy (`1.10`), and CNS toxicity (`1.05`).
  - **Renal & CV:** Biopsy-proven ATN/AIN AKI (`PMID:33872582`), G5 hepatorenal failure (`400 mg` BID, `PMID:21625235`), and **terminated CV/ECG safety trial `NCT04865159` (`n=6`)**.

## 5. Verdict

**`PK_SAFETY_BLOCK`.** Do **not** advance tipifarnib for chronic aging or NLRP3 indications: it is unapproved, poorly tolerated chronically (myelosuppression, neurotoxicity, AKI), lacks human BBB/CSF PK data, and achieves only **`11.2–19.5 nM` unbound `Cmax`** (`fu=0.0062–0.0078`) while already exceeding FTase `IC50` (`0.86 nM`) by `13–23×`. Only medicinal-chemistry analogs eliminating FTase potency (`>1,000×` selectivity shift) while hitting NLRP3 `IC50 < 10 nM` with clean hematologic/CNS safety would merit translation.