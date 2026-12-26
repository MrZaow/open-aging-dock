<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03613 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK & Translational Audit: Prulifloxacin (`BROAD_03613`) vs. NLRP3

**Task:** `pk_cmax_audit:nlrp3_BROAD_03613` | **Target:** NLRP3 (`UniProt:Q96P20`, `CHEMBL1741208`) | **Docking:** `-9.45 kcal/mol` (`STABLE_BINDER`) | **Verdict:** **`PK_SAFETY_BLOCK`**

## 1. Executive Summary & Critical Prodrug Finding

Prulifloxacin (`CHEMBL422648`, `CAS 123447-62-1`, `DB11892`, `UNII:J42298IESW`, `KEGG:D01144`, `ATC:J01MA17`, MW `461.47`) is an oral, prescription-only **thiazeto-quinoline fluoroquinolone (FQ) prodrug** (DNA gyrase `CHEMBL2311224` / topoisomerase IV `CHEMBL2363076` inhibitor). It is **not FDA-approved** (OpenFDA label 404; `PMID:40261681`), but approved in Japan (*Sword*, `KEGG:D01144`) and several European countries (e.g., Italy, *Unidrox*, `PMID:25038794`).

Two decisive blockers govern translation:
1. **Prodrug & Stereochemistry Mismatch (`%F_intact ≈ 0%`):** Its medoxomil promoiety is rapidly hydrolyzed in gut mucosa, portal blood, and liver by **paraoxonase-1 (`PON1`) and esterases** (`PMID:9105546`, `PMID:9531524`, `PMID:40261681`). **Intact prulifloxacin is undetectable systemically**; the active circulating species is **ulifloxacin** (`CHEMBL345937`, `NM394`/`AF3013`, `CAS 112984-60-8`, MW `349.39`). Moreover, the input SMILES encodes a single enantiomer (`[C@@H](C)S2`), whereas clinical prulifloxacin (`PWNMXPDKBYZCOO-UHFFFAOYSA-N`) is **racemic `(±)`** (`PMID:9105546`). Thus, docking `-9.45 kcal/mol` on `BROAD_03613` does not represent the circulating drug.
2. **Chronic Safety Block (`PK_SAFETY_BLOCK`):** Although **ulifloxacin** attains low-µM unbound plasma levels (`Cmax,u,ss = 3.09 µM`, `Cavg,u,ss = 0.645 µM`), chronic systemic FQ dosing for aging/NLRP3 inflammaging is **precluded** by EMA/FDA **disabling, potentially irreversible class toxicities** (tendon, peripheral nerve, CNS, aortic), **geriatric vulnerability**, **prulifloxacin ototoxicity signal**, **microbiome damage**, and **AMR selection** (`EMA/668915/2018`, `EMA/175398/2019`, `PMID:36986665`, `PMID:20409341`).

## 2. Dosing, Bioavailability (`%F`), Metabolism & Human PK

**Standard Adult Oral Regimen (Rx-only; no OTC):** EU/Italy **600 mg QD** (`600 × 349.39/461.47 = 454.27 mg` ulifloxacin eq): single dose for uncomplicated lower UTI, or up to **10 d** for complicated UTI, AECB, and ABRS (`PMID:30151791`, `PMID:15456336`). CBP trials used **21–28 d** (`PMID:25038794`, `NCT03201796`). **Severe renal impairment (`eGFR < 30 mL/min`):** reduce to **300 mg QD** (`227.14 mg` ulifloxacin eq; `PMID:30151791`).

| PK / ADME Parameter | Value (Ulifloxacin Unless Noted) | Notes / Conditions | Source |
| :--- | :--- | :--- | :--- |
| **Physicochem** | Pruli: `MW 461.47`, `aLogP 2.64`, `TPSA 109.1 Å²`; Uli: `MW 349.39`, `aLogP 1.87`, `TPSA 74.6 Å²` | Pruli `LogD7.4 = 0.47` (AZ `CHEMBL3301361`) | `CHEMBL422648`, `CHEMBL345937` |
| **Oral `%F`** | Intact pruli: **`≈0%`**. Uli: **no IV human data**; urine recovery **`30.6–46.0%`** (48 h) + `7%` metabolites (**`~38–53%`** lower bound); SS 24 h `Fe = 21.2 ± 7.8%` | Human feces (400 mg SD, 72 h): `52.9%` NM394 + `4.2%` NM441; biliary output lifts true `fa > Fe` | `PMID:9105546`, `PMID:7983237`, `PMID:30151791` |
| **Food / Milk** | **Food:** no AUC/`Cmax` change, minor `Tmax` delay (2024 review: clinically minor vs fasting SmPC). **Milk:** `AUC ↓32%`, `Cmax ↓30%` (n=6) | Separate antacids/Fe `3 h` before or `2 h` after | `PMID:7983237`, `PMID:38807006` (`PMC11222276`), `PMC2692114` |
| **`Cmax,total` SD** | `600 mg`: mean **`1.561 ± 0.635 µg/mL`** (`4.47 µM`); GM `1.384 µg/mL` (`3.96 µM`, CV `66.8%`) | Fasted, n=8 normal renal; Blasi 2007 cites `2.0 mg/L`. JP SD: `100/200/400 mg` → `0.68/1.09/1.88 µg/mL` | `PMID:30151791` (`PMC6131124`), `PMID:7983237`, `PMID:18044063` |
| **`Cmax,ss,total`** | `600 mg QD ×7 d`: mean **`1.960 ± 0.992 µg/mL`** (`5.61 µM`); GM `1.652 µg/mL` (`4.73 µM`, CV `75%`) | n=17 normal renal; SS by day 3–4; negligible accumulation | `PMID:30151791`, `PMID:7983237` |
| **Protein Binding / `fu`** | In vivo **`~45%` bound (`fu ≈ 0.55`)**; in vitro `41–59%` (`fu 0.41–0.59`, `0.1–10 µg/mL`) | Consistent across human, monkey, dog, rat | `PMID:30151791`, `PMID:9105546` |
| **`Cmax,u` (`fu 0.55`)** | SD 600 mg: **`2.46 µM` (`2,457 nM`)**; SS: **`3.09 µM` (`3,085 nM`)** | Sensitivity (`fu 0.41–0.59`): SD `1.83–2.64 µM`; SS `2.30–3.31 µM` | Derived (`PMID:30151791`) |
| **`AUC`, `Tmax`, `t1/2`** | SD: `AUC∞ 8.038 ± 2.664 µg·h/mL`, `Tmax 1.25 h`, `t1/2 9.21 h`. SS: `AUCτ,ss 9.829 ± 4.418 µg·h/mL`, `Tmax 1.00 h`, `t1/2,ss 9.65 h` | `Cavg,ss = 0.410 µg/mL` (`1.17 µM` total; **`0.645 µM` free**); est. 24 h `Cmin,u,ss ≈ 0.59 µM` | `PMID:30151791` |
| **`CL/F`, `CL_ren`, `Vd/F`** | SD `CL/F 56.5 L/h`; SS `CL/F 46.2 L/h`; **`CL_ren,ss 9.79 L/h` (`163 mL/min`, GM `171 mL/min`)**; `Vd/F ≈ 644–751 L` | Net tubular secretion (`CL_ren > fu×GFR 55–66 mL/min`). *Note: Blasi 2007 `170 mL·min⁻¹·kg` is a unit typo for `~170 mL/min` total.* | Derived (`PMID:30151791`, `PMC2692114`) |
| **Severe RI (`eGFR<30`)** | SD 600 mg: `AUC∞` GM **`2.671×`** (`p=0.0045`), `t1/2 14.6 h`. SS 300 mg QD: `Cmax,ss 1.554 µg/mL` (`Cmax,u 2.45 µM`), `t1/2 17.2 h`, `Fe 7.6%` | Mild/mod RI (`eGFR 30–80`): `1.23–1.74×` AUC (NS) | `PMID:30151791` |
| **Metabolism & Transporters** | **PON1/esterase** cleavage (`r=0.653`, `p<0.005`, n=67; 2× spread vs 9× PON1 activity). Negligible CYP; minor **acyl glucuronide** (biliary **MRP2**). **P-gp** substrate. Pruli **hOCT1** `Ki=136 µM` | AZ HLM `CLint 15.49 mL·min⁻¹·g⁻¹` (`CHEMBL3301361`). **Theophylline:** `+15%` AUC/`t1/2`, `-15%` CL | `PMID:9531524`, `PMID:15618759`, `PMID:9105548`, `PMID:23545524`, `PMC2692114` |
| **BBB & Tissues** | **Brain:** `Kp << 1` (rat), raised by cyclosporin A & `mdr1a/1b-/-` (**P-gp efflux**). **No human CSF PK.** **Lung/plasma:** `6.9×` (AUC `6.3×`). **Prostate:** `3.8–7.1×` (SD), `3.9–9.5×` (3 d). **Sinus AUC:** `2.4–3.0×`. **PMNs:** `12.3×` | Gynecol. tissue `1.5–3×`; saliva `~20%` plasma; aqueous humor (500 mg BID) `78 ng/mL` (`0.223 µM` total; `0.123 µM` free) | `PMID:15618759`, `PMID:16372826`, `PMID:19067472`, `PMID:22546721`, `PMID:17963428`, `PMID:8851603`, `PMID:18339505` |

## 3. Free-Concentration Math & NLRP3 Engagement Ratios

Using `MW_ulifloxacin = 349.39` (`1 µg/mL = 2.8621 µM`) and `fu = 0.55` (`fu 0.41–0.59` sensitivity):
- **600 mg SD (mean):** `1.561 × 2.8621 = 4.468 µM` total → `Cmax,u = 4.468 × 0.55 = 2.457 µM` (`1.832–2.636 µM`).
- **600 mg QD SS (mean):** `1.960 × 2.8621 = 5.610 µM` total → **`Cmax,u,ss = 5.610 × 0.55 = 3.085 µM`** (`2.300–3.310 µM`); GM `2.601 µM`.
- **SS average / trough:** `Cavg,u,ss = (9.829/24) × 2.8621 × 0.55 = 0.645 µM`; 1-comp est. `Cmin,u,ss ≈ 0.592 µM` (`t1/2 = 9.65 h`, 23 h decay).
- **Intact prulifloxacin (`BROAD_03613`, `MW 461.47`):** Below typical `~10 ng/mL` LLOQ (`<0.022 µM` total; `<0.012 µM` free) → **`≈0 nM`**.

| Scenario | Free (`µM`) | `IC50 100 nM` | `IC50 1 µM` | `IC50 10 µM` | Note |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Intact prulifloxacin | `<0.012` (≈0) | `<0.12×` | `<0.012×` | `<0.001×` | Pre-systemic cleavage |
| Uli `Cmax,u` SD (600 mg) | `2.46` | `24.6×` | `2.46×` | `0.25×` | Transient peak |
| **Uli `Cmax,u,ss` (600 mg QD)** | **`3.09`** | **`30.9×`** | **`3.09×`** | **`0.31×`** | Sub-saturating at `10 µM` |
| **Uli `Cavg,u,ss` (600 mg QD)** | **`0.645`** | `6.45×` | `0.64×` | `0.064×` | Below `1 µM` average |
| Severe RI `Cmax,u,ss` (300 mg) | `2.45` | `24.5×` | `2.45×` | `0.25×` | Matches normal 600 mg |
| Aqueous humor (500 mg BID) | `0.123` | `1.23×` | `0.12×` | `0.012×` | Low ocular exposure |
| Lung homog. ×6.9 | `21.3`* | `213×`* | `21.3×`* | `2.13×`* | *Includes PMN trapping |
| Brain / CNS (`Kp << 1`) | N/A | Low | `<<1×` | `<<0.1×` | P-gp efflux-limited |

**Target Evidence Gap:** **Zero** NLRP3 (`CHEMBL1741208`) bioactivity records exist for `CHEMBL422648` or `CHEMBL345937`. Benchmark NLRP3 inhibitors act at sub-nM/nM (e.g., **NT-0796** `CHEMBL5409389`, `IC50 = 0.32 nM` human PBMCs; **MCC950**, `PMID:25686105`). Prulifloxacin only showed non-specific PMN IL-8/IL-1β/TNF-α/IL-6 mRNA modulation (`PMID:15013040`). Notably, intact prulifloxacin competitively inhibits recombinant **PON1** (HDL antioxidant/longevity enzyme) at **`Ki ≈ 1 µM`** (`PMID:40784488`), though systemic intact exposure is negligible.

## 4. ClinicalTrials.gov Audit (Aging/NLRP3 = 0 of 8 Trials)

| NCT ID | Condition | Phase / Status | N / Ages | Regimen (Longest = 28 d) |
| :--- | :--- | :--- | :--- | :--- |
| `NCT01710488` | COPD Exacerbation | P4 / COMPLETED | 258 / ≥60 yr | 600 mg QD ×7–10 d vs levofloxacin |
| `NCT03201796` | Chronic Bact. Prostatitis | P2 / COMPLETED | 168 / 18–50 yr | 600 mg QD ×**28 d** vs levofloxacin |
| `NCT02130713` | Chronic Bact. Prostatitis | P4 / COMPLETED | 210 / 19–54 yr | 600 mg QD ×21 d ± nutraceutical (`PMID:25038794`) |
| `NCT02439632` | Acute Lower UTI | P3 / COMPLETED | 216 / 18–65 yr | vs levofloxacin 250 mg ×3 d |
| `NCT02157571` | AECB | P3 / UNKNOWN | 360 / 18–70 yr | 600 mg SD vs levofloxacin |
| `NCT01231737` | UTI Prophylaxis | P2 / UNKNOWN | 96 / 18–75 yr | 1 tab/wk ×12 wk vs fosfomycin |
| `NCT00392574` | Traveler's Diarrhea | P3 / COMPLETED | 282 / ≥18 yr | vs placebo |
| `NCT00448422` | Acute Gastroenteritis | P3 / COMPLETED | 268 / ≥18 yr | Tablet vs placebo |

## 5. Safety, Geriatric Risk & Verdict Rationale (`PK_SAFETY_BLOCK`)

- **Regulatory Blocks:** **EMA (`EMA/668915/2018`, `EMA/175398/2019`) explicitly restricts prulifloxacin** for disabling, potentially permanent tendon, muscle, joint, peripheral-nerve, and CNS ADRs (`PMC10056716`, `PMID:39833604`). **FDA systemic FQ Boxed Warnings** (2008–2018) encompass tendinopathy/rupture, myasthenia gravis exacerbation, peripheral neuropathy, CNS/mental health, hypoglycemia, and aortic aneurysm/dissection (`PMC10056716`, `PMID:34583637`). EMA Nov 2020 DHPC flagged heart valve regurgitation, though a 2026 Swedish cohort (`n=794,588`, `PMID:41667182`) found `HR 0.70` (95% CI `0.43–1.11`).
- **Aging-Specific Hazards:** Elevated risk in older adults for **Achilles tendon rupture** (levofloxacin `aOR 1.66` at ≥65 yr, `PMID:43030548`; amplified by steroids/renal disease), **aortic dissection/aneurysm** (meta-analysis `OR 2.38`/`1.98`, `PMID:34040146`), **FQ-associated encephalopathy/delirium** (`PMID:43081470`), and **ototoxicity** (significant adjusted ROR for prulifloxacin, Italian SRS, `PMID:31649536`).
- **Off-Target / Genotoxicity:** Minimal hERG block (`12.3%` at `335 µM`, `>108×` `Cmax,u,ss`; `PMID:14512100`; negative rabbit TdP, `PMID:15018156`); ChEMBL `AC50 > 30 µM` across `KCNH2`, rat `Gabra1`, NMDA, and monoamine targets (`CHEMBL5291721`, prodrug). Positive CHL/IU chromosomal aberrations (NM441/NM394), but negative human lymphocytes (`5–320 µg/mL`), Ames, and mouse micronucleus (`PMID:8709165`).
- **AMR & Microbiome:** Chronic broad-spectrum dosing disrupts gut flora (*C. albicans* overgrowth, *C. difficile*; `PMID:42654769`, `PMID:31026286`) and selects resistant *E. coli*/*Klebsiella* at `Cmax` (prulifloxacin up to **`10⁻⁵`** vs levofloxacin/ciprofloxacin `<10⁻¹¹`; `PMID:20409341`).

**Verdict — `PK_SAFETY_BLOCK`:** Ulifloxacin reaches `3.09 µM` peak free plasma (`Cavg,u,ss 0.645 µM`), yet prulifloxacin fails chronic aging translation on **safety, antimicrobial stewardship, regulatory restriction, and prodrug mismatch** (intact `BROAD_03613` ≈`0%` systemic; zero NLRP3 potency data). Deprioritize from repurposing; consider only non-antibacterial scaffold-hopping if ulifloxacin (`CHEMBL345937`) independently shows potent biochemical NLRP3 inhibition.