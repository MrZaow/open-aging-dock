<!-- task_key=pk_cmax_audit:ephx2_CHEMBL3674570 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK / Cmax Audit: Edicotinib (`CHEMBL3674570`) vs. sEH / EPHX2

**Verdict: `PK_LOW_EXPOSURE`** *(with hard secondary **DO-NOT-ESCALATE / inverted-selectivity & safety gate** for chronic aging repurposing)*

---

## 1. Executive Summary

Edicotinib (`JNJ-40346527`, `PRV-6527`, `CAS 1142363-52-7`) is an **unapproved, Phase 2 investigational oral CSF-1R (c-FMS) tyrosine kinase inhibitor**—no FDA, EMA, DailyMed, or Drugs@FDA prescribing label exists. Although computational docking flags it as a strong EPHX2/sEH binder (`consensus = -11.226 kcal/mol`, `STABLE_BINDER`), **zero experimental EPHX2 (`CHEMBL2409`, UniProt `P34913`) bioactivity records exist** in ChEMBL or PubChem BioAssay.

At the highest peer-reviewed human steady-state PK regimen (**100 mg PO BID**, `n = 25` RA patients, Week 8; Genovese et al., 2015, `PMID:26233509`), edicotinib reaches a **mean `Cmax,total` of 347 ± 109 ng/mL (`751.7 ± 236.1 nM`, `0.752 µM`)** and **`Cmin,total` of 167 ± 89.1 ng/mL (`361.8 nM`)**, with major active monooxygenated metabolite **M7** exceeding parent at trough (`229 ± 116 ng/mL`; `M7:P = 1.41`). Per the **Janssen Investigator's Brochure (4th ed.)** reproduced in the publicly posted `NCT03557970` protocol (`Prot_SAP_000.pdf`, p. 25), human radiolabeled PPB studies have not been performed, and **`14C-JNJ-40346527` is ≥99% plasma-protein bound (`fu ≤ 0.01`) across all animal species tested**. Applying this conservative upper bound (`fu = 0.01`) yields **`Cmax,u ≤ 7.52 nM` (`0.0075 µM`)** at 100 mg BID, or linearly projected **`≤ 11.28 nM`** (150 mg BID RP2D) and **`≤ 22.55 nM`** (300 mg BID AD/MCI trial dose). These unbound peaks fall **4.4× to 13.3× below `100 nM`**, **44× to 133× below `1 µM`**, and **443× to 1,330× below `10 µM`**. Attempting to push exposure higher is blocked by both an **absorption plateau at 600 mg QD** (`PMID:25628399`) and **severe selectivity inversion** against primary target **CSF-1R (`IC50 = 2.9–3.2 nM`)**, **c-KIT (`IC50 = 20 nM`)**, and **FLT3 (`IC50 = 190 nM`)**, plus hepatic enzyme elevations (`ALT >3× ULN` in 6.3% at 100 mg BID) and preclinical multi-organ toxicity.

---

## 2. Compound & Target Identity

| Property / Identifier | Verified Value | Source |
| :--- | :--- | :--- |
| Name / Aliases | Edicotinib (USAN/INN); `JNJ-40346527`; `PRV-6527`; `JNJ-527` | PubChem / GSRS / CT.gov |
| ChEMBL / PubChem / DrugBank | `CHEMBL3674570` / `CID 25230468` / `DB12504` | ChEMBL / PubChem |
| CAS / UNII / InChIKey | `1142363-52-7` / `3NU609VYNF` / `BNVPFDRNGHMRJS-UHFFFAOYSA-N` | PubChem |
| Formula / MW | `C27H35N5O2` / `461.61 Da` (free base); `498.06 Da` (HCl salt) | ChEMBL / `NCT03557970` Prot p. 38 |
| Physicochemistry | `XLogP3 = 4.3` (PubChem), `ALogP = 5.97` (ChEMBL), `TPSA = 103.69 Å²`, `HBD = 2`, `HBA = 5`, `RB = 4`, `Ro5 viol. = 1`, `QED = 0.58` | PubChem / ChEMBL |
| Clinical Max Phase / Regulatory | Phase 2 investigational; **not FDA/EMA approved** (0 DailyMed / openFDA labels) | DailyMed / openFDA / CT.gov |
| Intended Target (Audit) | Soluble epoxide hydrolase (`EPHX2` / sEH), UniProt `P34913` (555 aa), `CHEMBL2409` (`3,544` known IC50 records; **0 for edicotinib**) | ChEMBL / UniProt |
| Primary Known Pharmacology | `CSF-1R` (`CHEMBL1844`/`5570`): `IC50 = 2.9–3.2 nM` (biochem.), `18.6 nM` (N13 microglia pCSF1R); `c-KIT` (`CHEMBL1936`): `20 nM`; `FLT3` (`CHEMBL1974`): `190 nM` | ChEMBL / `PMID:31504240` |
| Key Patents | `US8497376B2`, `US9611259B2`, `US10071991B2`, `US10800764B2`, `US7662837`, `US7645755` | PubChem / `PMID:31710624` |

*SMILES:* `CC1(C)CC=C(c2nc(C3CC(C)(C)OC(C)(C)C3)ccc2NC(=O)c2nc(C#N)c[nH]2)CC1`

---

## 3. Dosing Regimens, Solubility & Oral Bioavailability (`%F`)

- **Regulatory label:** None (`DailyMed`, `openFDA`, and `Drugs@FDA` return 0 entries for `edicotinib`).
- **Clinical formulation:** Hard gelatin opaque capsules (size 00) containing **50 mg or 150 mg free-base eq.** (as HCl salt, `NCT03557970` Prot p. 38–39).
- **Aqueous solubility:** Very slightly soluble in `0.1 N HCl` / `0.1 N NaOH`; **practically insoluble** in water, buffers `pH 2–10`, simulated intestinal fluid, and 20% HP-β-cyclodextrin (`Prot_SAP_000.pdf`, p. 39)—consistent with BCS Class II/IV-like absorption limitations.
- **Oral bioavailability (`%F`):** **Unpublished** in humans and not reported in open-access literature or the quoted IB excerpts. Note that ChEMBL `oral = False` simply reflects absence of an approved oral label, not lack of oral absorption (all clinical studies use PO dosing).
- **Food effect:** **No impact of food on PK characteristics** per Janssen IB 4th ed. (`NCT01054014` 150 mg fasted vs. fed crossover; `Prot_SAP_000.pdf`, p. 24).
- **Clinical dosing regimens evaluated:** `10–1,000 mg` single dose & `50–750 mg` QD × 14 d (`NCT01054014`); **`100 mg PO BID` (200 mg/d)** × 12 wk in RA (`NCT01597739`); `150, 300, 450, 600 mg QD` & **`150 mg PO BID` (300 mg/d RP2D)** in cHL (`NCT01572519`), prostate cancer (`NCT03177460`), and AML (`NCT03557970`); **`300 mg PO BID` (600 mg/d)** in AD/MCI (`NCT04121208`). Exposure was near dose-proportional from **150 to 450 mg QD**, **plateauing at 600 mg QD** (`PMID:25628399`), likely reflecting dissolution-limited absorption.

---

## 4. Human & Translational Pharmacokinetic Parameters

| Parameter | Value / Status | Dosing / Species / Notes | Source |
| :--- | :--- | :--- | :--- |
| Oral Bioavailability (`%F`) | **Unpublished** | Orally absorbed; plateaued at `600 mg QD` | `PMID:25628399` |
| Food Effect | **None** | `150 mg` SD fasted vs. fed (`NCT01054014`) | `NCT03557970` Prot p. 24 |
| `Tmax` (human ss) | **`2.0 h`** median (range `0.0–4.0 h`) | `100 mg PO BID`, Week 8 (`n = 25` RA); rapid PO absorption (`1–3.3 h` preclinical) | `PMID:26233509`; IB 4th ed. |
| **`Cmax,total`** (measured ss) | **`347 ± 109 ng/mL` (`751.7 ± 236.1 nM`; `0.752 µM`)** | `100 mg PO BID`, Week 8 (`n = 25` RA; parent) | `PMID:26233509` Table 3 |
| **`Cmin,total`** (parent ss) | **`167 ± 89.1 ng/mL` (`361.8 ± 193.0 nM`)** | `100 mg PO BID`, Week 8 (`n = 25` RA; peak/trough `2.08×`) | `PMID:26233509` Table 3 |
| Active Metabolite `M7` `Cmin` | **`229 ± 116 ng/mL` (`~479.5 nM`*)** | `M7:P = 1.41 ± 0.374`; `<2-fold` more potent on CSF-1R | `PMID:26233509`; IB p. 25 |
| Active Metabolite `M2` `Cmin` | **`71.1 ± 53.7 ng/mL` (`~148.9 nM`*)** | `M2:P = 0.407 ± 0.285`; minor CYP3A4 product | `PMID:26233509`; IB p. 25 |
| Sum `P + M7 + M2` `Cmin` | **`468 ± 231 ng/mL` (`~990 nM`*)** | Correlated with elevated plasma CSF-1 | `PMID:26233509` Table 3 |
| `AUC` (reported) | **Not numerically reported** | Dose-proportional `AUC` (QD & BID); rough trapezoidal `AUC0–12h,ss` est. `~2,975 ng·h/mL` (`6.45 µM·h`)† | IB p. 24; calc. from `PMID:26233509` |
| Plasma Protein Binding (`fu`) | **Human unpublished; animal `≥99%` bound (`fu ≤ 0.01`)** | `14C-JNJ-40346527` across all tested species; partitioned into RBCs | `NCT03557970` Prot p. 23, 25 |
| **`Cmax,u`** (100 mg BID, parent) | **`≤ 7.52 nM` (`0.0075 µM`)** | `751.72 nM × 0.01` (upper bound); `3.76 nM` if `fu=0.005`; `1.50 nM` if `fu=0.002` | Computed |
| Elimination `t1/2` (human) | **`~140 h` terminal (IB); `~60 h` apparent (unpub. IB cited 2023)** | Preclinical `7 h` (rat) to `32 h` (dog); steady state by `~21 d` (IB) / Wk 4 (RA) | `Prot_SAP_000.pdf` p. 24; `PMID:36948506` |
| Primary Metabolism | **CYP2C8/CYP2C19 → M7** (major human); **CYP3A4 → M2** & carboxymetabolites | Minor CYP2C8/2C9 monooxygenation (preclinical); excreted primarily in **feces** | `NCT03557970` Prot p. 23–25 |
| Clinical / In Vitro DDI | Weak clinical CYP3A4 inhibitor (**midazolam AUC `+65%`**) | Reversible CYP3A4/CYP2C8 inh. (weak 2B6/2C9/2C19/2D6); **P-gp inhibitor (not substrate)** | `NCT03557970` Prot p. 25, 39 |
| BBB / Brain Penetration | **Mouse `Kp = 0.65`** (range `0.5–1.0`); **human CSF unpublished** | Mouse `EC50,plasma = 196 ng/mL (424.6 nM)`, `EC50,brain = 69 ng/g (149.5 nM)`; not P-gp substrate | `PMID:31504240` |

*\*Estimated using monooxygenated `MW = 477.61 Da` (`+16 Da`). †Derived non-compartmental approximation from `Cmin(0h)=167`, `Cmax(2h)=347`, `Cmin(12h)=167 ng/mL` (linear-up/log-down); biphasic terminal `t1/2` (`60–140 h`) accounts for flat steady-state profile (`Cmax/Cmin = 2.08×`).*

---

## 5. Free-Concentration Arithmetic & Target-Engagement Matrix

Using `MW = 461.61 Da` (free base): `Cmax,total (nM) = (Cmax,ng/mL / 461.61) × 1,000`, and **`Cmax,u = Cmax,total × fu`**. Because human `fu` is unpublished, `fu = 0.01` (`99.0%` bound, animal upper bound) serves as the **optimistic ceiling**, alongside `fu = 0.005` (`99.5%`) and `0.002` (`99.8%`) sensitivity cases. Note that 150 mg and 300 mg BID are **linear dose-proportional projections** from Genovese et al. (2015) `100 mg BID` measured data (subject to ceiling risk given the 600 mg QD absorption plateau).

| Regimen (PO BID) | `Cmax,total` | `fu` | `Cmax,u` (nM) | `Cmax,u / 3.2 nM` (CSF-1R) | `Cmax,u / 20 nM` (c-KIT) | **`Cmax,u / 100 nM`** | `Cmax,u / 190 nM` (FLT3) | **`Cmax,u / 1 µM`** | **`Cmax,u / 10 µM`** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **100 mg** *(meas., `PMID:26233509`)* | `347 ng/mL` (`751.7 nM`) | `0.010` | **`7.52`** | `2.35×` | `0.38×` | **`0.075×`** | `0.040×` | **`0.0075×`** | **`0.00075×`** |
| 100 mg *(sensitivity)* | `751.7 nM` | `0.005` | `3.76` | `1.17×` | `0.19×` | `0.038×` | `0.020×` | `0.0038×` | `0.00038×` |
| 100 mg *(sensitivity)* | `751.7 nM` | `0.002` | `1.50` | `0.47×` | `0.075×` | `0.015×` | `0.0079×` | `0.0015×` | `0.00015×` |
| **150 mg** *(1.5× linear proj., RP2D)* | `520.5 ng/mL` (`1,127.6 nM`) | `0.010` | **`11.28`** | `3.52×` | `0.56×` | **`0.113×`** | `0.059×` | **`0.0113×`** | **`0.00113×`** |
| **300 mg** *(3.0× linear proj., AD/MCI)* | `1,041 ng/mL` (`2,255.2 nM`) | `0.010` | **`22.55`** | `7.05×` | `1.13×` | **`0.226×`** | `0.119×` | **`0.0226×`** | **`0.00226×`** |

**Internal cross-validation & metabolite check:**
- In ME7-prion mice (`PMID:31504240`), `EC50,plasma` for microglial proliferation inhibition is `196 ng/mL` (`424.6 nM` total → **`≤ 4.25 nM` free at `fu ≤ 0.01`**), and rat ex vivo blood `pCSF-1R IC50 = 20–21 ng/mL` (`43–45 nM` total, IB p. 23)—confirming **low-nM free CSF-1R engagement** aligns tightly with clinical PD (`>80%` pCSF-1R inhibition 4 h postdose, `PMID:25628399`; elevated plasma CSF-1 & reduced CD16+ monocytes, `PMID:26233509`).
- Even summing parent `Cmax` (`752 nM`) plus steady-state `M7` (`~479 nM`) and `M2` (`~149 nM`) troughs (`~1,380 nM` total active species at 100 mg BID) yields **`≤ 13.8 nM` unbound** (assuming identical `fu ≤ 0.01`)—still **>7× below `100 nM`**, and **>72× below `1 µM`**.
- **Fractional occupancy** (`C/(C + IC50)`) at 100 mg BID (`Cmax,u ≤ 7.52 nM`): **≤ 7.0%** at `100 nM` IC50, **≤ 0.75%** at `1 µM`, and **≤ 0.075%** at `10 µM`.
- **CNS EPHX2 caution:** Mouse `Kp,total = 0.65` (`PMID:31504240`), but high lipophilicity (`ALogP = 5.97`) typically lowers `fu,brain`; human CSF PK from `NCT04121208` was never generated (`n = 2`, terminated). Thus CNS free exposure (`Cu,brain`) is expected to be equal to or below plasma `Cmax,u` (`≤ 7.5–22.6 nM`).

---

## 6. ClinicalTrials.gov (`7 NCTs`) & EU CTR (`4 EudraCTs`) Landscape

| NCT ID / EudraCT | Phase / Status | `n` | Indication (*Aging Relevance*) | Regimen & Key Outcome |
| :--- | :--- | :---: | :--- | :--- |
| `NCT04121208` / `2018-004149-17` | Ph1 / **TERMINATED** | 2 | **Alzheimer's disease / MCI** *(direct aging)* | `300 mg PO BID` vs. placebo; CSF biomarker/PK study (Oxford); terminated Feb 2022 (COVID-19 delay, drug expired) |
| `NCT01597739` / `2011-004529-28` | Ph2a / COMPLETED | 96 | **Rheumatoid arthritis** *(inflammaging)* | `100 mg PO BID` × 12 wk; **failed primary endpoint** (DAS28-CRP `1.15 vs 1.42`, `p = 0.30`); `PMID:26233509` |
| `NCT03854305` / `2017-003017-25` | Ph2a / COMPLETED | 93 | Crohn's disease *(chronic inflammation)* | `PRV-6527` PO BID × 12 wk (Provention Bio); completed Aug 2019; no FDA progression (`PMC10272781`) |
| `NCT01054014` | Ph1 / COMPLETED | 120 | Healthy volunteers (FIH / food effect) | `10–1,000 mg` SD, `50–750 mg` QD × 14 d, `150 mg` fed/fasted; basis for IB 4th ed. PK |
| `NCT01572519` / `2011-005795-42` | Ph1/2 / COMPLETED | 21 | Relapsed/refractory Hodgkin lymphoma | `150–600 mg QD` & `150 mg BID`; 1 CR (5%), 11 SD; plateau at `600 mg QD`; `PMID:25628399` |
| `NCT03177460` | Ph1 / COMPLETED | 33 | Localized high-risk prostate cancer | `150 mg BID` × 4 wk pre-RP (`n = 10` Arm B); halted early—no TME CSF-1R+ depletion; `PMID:36948506` |
| `NCT03557970` | Ph2 / **TERMINATED** | 3 | R/R AML *(posted protocol & results)* | `150 mg BID` continuous; terminated for low accrual; 1 SAE (catheter infection) |

*Note:* Preclinical aging-relevant studies show neuroprotection in ME7-prion/P301S tauopathy (`PMID:31504240`, `PMID:37032328`) and MMP-13/IL-6 inhibition in human OA chondrocytes (`PMID:39485774`), but **zero clinical aging or EPHX2 trials exist**.

---

## 7. Selectivity Inversion, Safety & Translational Risk

Even if EPHX2 inhibition were confirmed in vitro, edicotinib faces a **severe chronic-geroprotection liability**:
- **Clinical hepatic & lab elevations (Kupffer-cell clearance + class risk):** At `100 mg BID × 12 wk` (`PMID:26233509`, `n = 63`), mean increases were **`CK +138%`**, **`LDH +48%`**, **`AST +33%`**, **`ALT +24%`**, with **`4/63 (6.3%) ALT >3× ULN`** (vs. `0%` placebo; no bilirubin rise). At `150 mg BID × 4 wk` (`PMID:36948506`, `n = 10`), TRAEs included **`AST increased 40%`**, `WBC decreased 20%`, `anemia 20%`, `creatinine increased 20%`, `hyperglycemia 20%`, `ALT 10%`, `Alk phos 10%`, and `20%` TOX events (incl. Grade 2 lymphopenia `>14 d`).
- **Oncology Grade 3/4 AEs (`NCT03557970` Prot p. 65; `PMID:25628399`):** Common AEs (`≥20%`): pyrexia (`52.4%`), nausea (`33.3%`), headache (`33.3%`), vomiting (`28.6%`), anemia (`23.8%`). **Grade 3 AEs in `7/21 (33%)`**: anemia, lymphopenia, **abnormal hepatic function**, **increased lipase**, peripheral edema, hypoalbuminemia, gastric obstruction; plus 1 Grade 4 dyspnea.
- **Preclinical chronic toxicity & cytotoxicity:** IB 4th ed. Table 1 (3-mo rat `10 mg/kg`, 9-mo dog `25 mg/kg`) flags bone marrow hypocellularity, **AST/ALT elevations**, **bilateral testicular degeneration**, **renal nephropathy/glomerular thickening**, **vascular fibrinoid necrosis**, and femoral epiphyseal thickening. In vitro **HepG2 cytotoxicity `IC50 = 2.8 µM`** (`CHEMBL395`, `AID 1962016`), **ABCG2 inhibition** (`PMID:39405897`), **weak CYP3A4 & P-gp inhibition**, and **120-day contraception** requirement (`t1/2 ~60–140 h`).
- **Class hepatotoxicity context:** Pexidartinib (PLX3397), the only FDA-approved CSF-1R TKI, carries a **boxed warning for serious/fatal hepatotoxicity and vanishing bile duct syndrome** (openFDA label); although edicotinib lacked bilirubin elevation in `n = 178` patients, chronic lifelong dosing in healthy aging populations carries unacceptable innate-immune (monocyte/macrophage/microglia depletion) and c-KIT (`20 nM`) risks.

---

## 8. Verdict Rationale & Recommended Next Steps

**Primary Verdict: `PK_LOW_EXPOSURE`.** At validated steady-state human oral dosing (`100 mg BID`, `Cmax,u ≤ 7.52 nM` at `fu ≤ 0.01`), free exposure is **13× below `100 nM`**, **133× below `1 µM`**, and **1,330× below `10 µM`**—failing to support chronic target engagement against any plausible weak-to-moderate EPHX2 off-target (`IC50 ≥ 100 nM`). Linear extrapolation to `150–300 mg BID` still leaves `Cmax,u ≤ 11.3–22.6 nM`, and oral exposure **plateaus at `600 mg QD`**. Moreover, **dose escalation is doubly blocked** by inverted selectivity against CSF-1R (`3.2 nM`) / c-KIT (`20 nM`) and hepatic/hematologic safety liabilities.

**Only viable path to reopen:** (1) Run a cell-free human sEH (`P34913`) enzymatic `IC50` assay (kill criterion: deprioritize immediately if `IC50 > 1 nM`, since anything weaker lacks a safety window vs. CSF-1R `3.2 nM`); (2) simultaneously measure **human equilibrium-dialysis `fu,plasma`** and **`fu,brain`**. Otherwise, **deprioritize `ephx2_CHEMBL3674570`** in favor of selective, non-kinase sEH inhibitors.

---

## 9. Verified References

- `PMID:26233509` — Genovese MC et al. *J Rheumatol* 2015;42(10):1752–1760 (`DOI:10.3899/jrheum.141580`).
- `PMID:25628399` — von Tresckow B et al. *Clin Cancer Res* 2015;21(8):1843–1850 (`DOI:10.1158/1078-0432.ccr-14-1845`).
- `PMID:31504240` (`PMC6794948`) — Mancuso R et al. *Brain* 2019;142(10):3243–3264 (`DOI:10.1093/brain/awz241`).
- `PMID:36948506` (`PMC10040066`) — Siddiqui BA et al. *J Immunother Cancer* 2023;11(3):e006262 (`DOI:10.1136/jitc-2022-006262`).
- `PMID:31710624` (`PMC6844469`) — Manthey CL et al. *PLoS One* 2019;14(11):e0223918 (`DOI:10.1371/journal.pone.0223918`).
- `PMID:28716061` (`PMC5514481`) — Cannarile MA et al. *J Immunother Cancer* 2017;5(1):53 (`DOI:10.1186/s40425-017-0257-y`).
- `PMID:37032328` (`PMC10084680`) — Vicente-Rodríguez M et al. *J Neuroinflammation* 2023;20(1):92 (`DOI:10.1186/s12974-023-02769-y`).
- `PMID:37332353` (`PMC10272781`) — AD neuroinflammation clinical trials review. *Front Pharmacol* 2023 (`DOI:10.3389/fphar.2023.1196413`).
- `PMID:39485774` (`PMC11530018`) — Coryell PR et al. *PLoS One* 2024;19(11):e0308647 (`DOI:10.1371/journal.pone.0308647`).
- `PMID:39405897` — Li YC et al. *Biomed Pharmacother* 2024;180:117554 (`DOI:10.1016/j.biopha.2024.117554`).
- `PMID:29293000` — El-Gamal MI et al. *J Med Chem* 2018;61(13):5450–5466 (`DOI:10.1021/acs.jmedchem.7b00873`).
- `NCT03557970` `Prot_SAP_000.pdf` (quoting *JNJ-40346527 IB 4th ed.*); `NCT01054014`, `NCT01572519`, `NCT01597739`, `NCT03177460`, `NCT03854305`, `NCT04121208`; EudraCT `2011-004529-28`, `2011-005795-42`, `2017-003017-25`, `2018-004149-17`.
- ChEMBL: `CHEMBL3674570`, `CHEMBL2409` (`P34913`), `CHEMBL1844`, `CHEMBL5570`, `CHEMBL1936`, `CHEMBL1974`, `CHEMBL395`, `CHEMBL5303711`; PubChem: `CID 25230468`, `AID 1962016`; openFDA label (`pexidartinib` boxed warning).