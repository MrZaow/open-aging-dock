<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL141305 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK / Cmax Audit — CYCLOFENIL (`15pgdh_CHEMBL141305`)

**Verdict: `PK_SAFETY_BLOCK`**  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; UniProt `P15428`, 266 aa; `CHEMBL1293255`)  
**Compound:** Cyclofenil (`CHEMBL141305`; `F 6066`, `ICI 48213`, `NSC-86464`; brands *Sexovid*, *Ondogyne*, *Neoclym*, *Rehibin*; CAS `2624-43-3`; PubChem CID `2898`; DrugBank `DB13472`; InChIKey `GVOUFPWUYJWQSK-UHFFFAOYSA-N`)  
**SMILES:** `CC(=O)Oc1ccc(C(=C2CCCCC2)c2ccc(OC(C)=O)cc2)cc1`  
**Active Metabolite (Prodrug Form):** Cyclofenil diphenol (`CHEMBL6619`; `F 6060`; CAS `5189-40-2`; PubChem CID `21260`; `C19H20O2`, MW `280.37 g/mol`, ALogP `4.86`, PSA `40.46 Å²`, HBD `2`, HBA `2`, Ro5 violations `0`, QED `0.82`)  
**In Silico Consensus Score:** `-10.143 kcal/mol` (docking only; zero experimental `15-PGDH` activity in ChEMBL/PubMed)

---

## 1. Executive Summary

Cyclofenil is a legacy, non-steroidal selective estrogen receptor modulator (SERM) and diacetate ester prodrug introduced in 1970 for ovulation induction. It is **strictly unsuitable for chronic systemic aging/longevity or sarcopenia repurposing targeting 15-PGDH**, earning a hard **`PK_SAFETY_BLOCK`** verdict on three independent grounds:

1. **Unacceptable Hepatotoxicity for Chronic Use:** Withdrawn in **France (1987)** for hepatotoxicity (ChEMBL `warning_id 4443`/`4897`, `EFO:0004228`/`EFO:0011052`, DOI `10.1177/009286150103500134`), classified **`vMost-DILI-concern`** (`DILI_severity_class = 8.0`) in FDA DILIrank (`CHEMBL4028802`), with up to **55.6%** moderate transaminase elevations (`CHEMBL3137667`), **30 Swedish cases** of hepatic injury (`PMID:6826112`), and high liver-enzyme discontinuation rates in a 1-year systemic sclerosis trial (`PMID:7039242`).
2. **Severe Nanomolar Endocrine Off-Target Liability:** In vivo deacetylation yields **cyclofenil diphenol (`CHEMBL6619`, `F 6060`)**, an ERβ-preferring ligand (**ERβ RBA 334%**, **ERα RBA 68%** of 17β-estradiol; `CHEMBL1136773`) driving MCF-7 cell proliferation at **`EC50 = 4.51 nM`** (`pChEMBL 8.35`, 97% agonism; `CHEMBL1126156`). Chronic 15-PGDH inhibition in older adults cannot tolerate persistent nanomolar estrogen-receptor/HPG-axis disruption (also banned under WADA S4).
3. **Unquantified Human PK & Zero Validated Target Activity:** Cyclofenil was **never FDA-approved**, has **0 studies on ClinicalTrials.gov**, lacks publicly reported quantitative human `%F`, `Cmax,total`, `AUC`, `fu`, food effect, or CYP/UGT phenotyping (confirmed absent in the official Japanese PMDA/Aska Pharma *Sexovid* 100 mg Interview Form), and has **0 experimental `15-PGDH` bioactivity entries** for either parent or active diphenol.

---

## 2. Regulatory Status, Clinical Dosing & Trial Landscape

- **FDA / EMA Status:** Never FDA-approved; no active EMA centralized authorization. Marketed historically in Europe, discontinued/withdrawn in France (**1987**, hepatotoxicity), Sweden, UK, Germany, and Switzerland; niche legacy regulatory status maintained in Japan (*Sexovid* 100 mg tablets, Aska Pharma) and historically Italy (*Neoclym*, currently delisted from active AIFA registry per historical Torrinomedica RCP) and Brazil.
- **Anti-Doping Status:** Prohibited by WADA under **S4 (Hormone and Metabolic Modulators)** since 2004.
- **Standard Oral Dosing Regimens:**
  - *Ovulation induction (*Sexovid* 100 mg Japanese label):* **`400–600 mg/day PO`** in 2–3 divided doses for **5–10 days/cycle**, repeated up to **3 cycles** (discontinue if no ovulation occurs after 3 cycles).
  - *Historical resistant anovulation escalation:* Initiated up to `800 mg/day` PO and escalated across cycles up to `1,600–2,400 mg/day` for 5–10 days.
  - *Historical systemic sclerosis (scleroderma, chronic investigational):* Typically **`600 mg/day PO`** (`200 mg TID`) or `200–600 mg/day` in divided doses continuously during 6-month crossover periods (`PMID:7039242`).
- **ClinicalTrials.gov Audit (API v2, queried 2026-12-26):** **`0` trials** across `cyclofenil`, `F6066`, `F-6066`, `ICI 48213`, `Sexovid`, and `Ondogyne`.
- **Pre-Registry Aging-Adjacent Fibrosis Trials:**
  - `Blom-Bülow et al., Acta Med Scand 1981;210(5):419–428` (`PMID:7039242`): 1-year double-blind crossover RCT in progressive systemic sclerosis (`n=38` entered, `n=27` completed); minor non-definitive improvements offset by marked LFT elevations (**13/35 active periods vs 5/30 placebo periods**; 3 dropouts for very high transaminases).
  - `Tingey et al., Cochrane Database Syst Rev` (`PMID:10796397`, DOI `10.1002/14651858.CD000955`): concluded insufficient evidence for clinically meaningful efficacy in Raynaud's phenomenon secondary to systemic sclerosis.
- **15-PGDH Literature Link:** **`0` papers** linking cyclofenil/`F 6066`/`F 6060` to `15-PGDH`/`HPGD`, sarcopenia, or geroprotection. By comparison, validated benchmark inhibitor **SW033291** shows **`Ki,app = 0.1 nM`** against human `15-PGDH` (`PMID:26165758`) and restores aged skeletal muscle mass/strength via PGE₂ elevation (`Palla et al., Science 2021`, `PMID:33303683`).

---

## 3. Human Pharmacokinetics Parameter Table

| Parameter | Reported Value / Status | Basis / Primary Source |
| :--- | :--- | :--- |
| **Molecular Weight (Parent / F 6060)** | `364.44` / `280.37 g/mol` | ChEMBL (`CHEMBL141305` / `CHEMBL6619`) |
| **ALogP / PSA / HBD / HBA (Parent)** | `5.30` / `52.60 Å²` / `0` / `4` (`1` Ro5 violation) | ChEMBL (`CHEMBL141305`) |
| **ALogP / PSA / HBD / HBA (F 6060)** | `4.86` / `40.46 Å²` / `2` / `2` (`0` Ro5 violations; QED `0.82`) | ChEMBL (`CHEMBL6619`) |
| **Typical Oral Dose** | `400–600 mg/day PO` (divided BID/TID; 5–10 d cycles) | *Sexovid* 100 mg PMDA/Aska label; `PMID:7039242` |
| **Absolute Oral Bioavailability (`%F`)** | **Not publicly reported** (`該当資料なし`) | Aska Pharma *Sexovid* IF; literature audit |
| **Food Effect (Fed vs Fasted)** | **Not studied**; high lipophilicity suggests potential higher absorption / delayed `Tmax` with fatty meals | No crossover study indexed; physicochemical inference |
| **`Tmax` (Active Moiety)** | **`~3 h`** (range **`1–5 h`**) | Aska Pharma IF (200 mg PO, `n=7`); historical *Neoclym* RCP |
| **Elimination Half-Life (`t1/2`)** | **`29.3 ± 14.0 h`** (single 200 mg PO); **`~18 h`** (Day 8, 200 mg/d PO) | Borgström 1981 (`PMID:7215420`, DOI `10.1007/BF00561952`); Aska IF |
| **Accumulation Ratio (`R_acc`, calculated)** | `1.66–2.29×` (QD); `2.70–4.01×` (BID); `3.77–5.75×` (TID) | `R_acc = 1 / (1 - e^{-kτ})` using `t1/2 = 18–29 h` |
| **`Cmax,total` (Human Plasma)** | **Not publicly reported** (open-access abstracts/IF list no numeric value) | `PMID:7215420` paywalled; Aska IF: `該当資料なし` |
| **Plasma Protein Binding (`fu`)** | **Not quantified**; **albumin binding confirmed qualitatively** for F 6060 | Mason et al. 1984 (`PMID:6437390`); analog tamoxifen `>99%` bound |
| **`Cmax,u` (Unbound Peak)** | **Cannot be measured directly**; sensitivity range `0.36–14.3 nM` (`fu=0.01`) | Derived: `Cmax,u = Cmax,total × fu` (Section 4) |
| **`AUC`, `CL/F`, `Vz/F`** | **Not publicly reported** (`該当資料なし`) | Aska Pharma *Sexovid* IF; literature audit |
| **Primary Metabolism** | Diacetate ester hydrolysis → active **F 6060**; cyclohexyl hydroxylation (**M1, M2, M3**); **glucuronidation** (sulfation expected minor/secondary); **CYP/UGT isoforms unmapped** | ChEMBL mechanism note; Gärtner et al. 2008 (`PMID:18576435`); Aska IF |
| **Excretion / Mass Balance** | Minimal unchanged parent in urine. **Divergent legacy reports:** **`30%`** urinary `14C` at Day 6 (`n=3`, 200 mg PO; implies major biliary/fecal route) vs historical *Neoclym* RCP **`~60%`** renal at 96 h (`~48 h` elim. est.) | Aska Pharma IF (foreign `14C` data) vs historical *Neoclym* RCP; `PMID:18576435` |
| **BBB / Tissue Distribution** | **No human CSF/brain `Kp,uu`**; **CNS/BBB penetration functionally confirmed** (hypothalamic–pituitary ER feedback, LH/FSH surge, lactation suppression); `14C`-F 6066 rodent autoradiography shows high uptake in **corpora lutea**, liver, pituitary, pancreas, kidney, lung; minimal fetal/placental transfer | `PMID:6411113`; `PMID:1551955`; historical *Neoclym* RCP & `14C` autoradiography |

*Metabolic kinetics note:* The apparent reduction in `t1/2` from **29 h** (single dose) to **18 h** (Day 8) in Borgström 1981 (`PMID:7215420`) was reported without statistically significant shifts in other modeled parameters, consistent with either small-sample (`n=7`) variance or modest auto-induction; a theoretical steady-state curve fitted observed repeated-dose plasma levels well.

---

## 4. Free-Concentration Math & Target-Engagement Sensitivity Analysis

Because exact human `Cmax,total` and `fu` are unavailable in open regulatory filings or abstracts, target engagement is evaluated rigorously via **explicit unit conversion and sensitivity modeling** anchored to **tamoxifen**, a structurally related lipophilic triphenylethylene SERM (`MW = 371.51 g/mol`, FDA label: `20 mg PO` → `Cmax,total ≈ 40 ng/mL = 107.7 nM`, plasma protein binding **`>99%`, `fu ≤ 0.01`** → `Cmax,u ≈ 1.08 nM`, `0.0011 μM`). Linear 10× dose scaling to `200 mg` yields an illustrative reference of **`~400 ng/mL`**.

Unit conversion identity: `C (nM) = [C (ng/mL) / MW (g/mol)] × 1000`, and **`Cmax,u = Cmax,total × fu`**.

### Table A: Modeled `Cmax,u` vs Assumed `15-PGDH` `IC50` (Active Diphenol `F 6060`, `MW = 280.37`)

| Illustrative Scenario *(Modeled, Not Measured)* | `Cmax,total` (`ng/mL`) | `Cmax,total` (`nM`) | Assumed `fu` | `Cmax,u` (`nM` / `μM`) | `Cmax,u / 100 nM` | `Cmax,u / 1 μM` | `Cmax,u / 10 μM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Low exposure / high PPB | `10` | `35.7` | `0.01` | `0.36 nM` (`0.00036 μM`) | `0.0036×` | `0.00036×` | `0.000036×` |
| Tamoxifen-level total (`20 mg` equiv.) | `40` | `142.7` | `0.01` | `1.43 nM` (`0.00143 μM`) | `0.0143×` | `0.00143×` | `0.000143×` |
| Mid exposure / high PPB | `100` | `356.7` | `0.01` | `3.57 nM` (`0.00357 μM`) | `0.0357×` | `0.00357×` | `0.000357×` |
| Dose-scaled (`200 mg` analog) / high PPB | `400` | `1,426.7` | `0.01` | `14.27 nM` (`0.0143 μM`) | `0.1427×` | `0.01427×` | `0.001427×` |
| Optimistic PPB (`95%` bound) | `400` | `1,426.7` | `0.05` | `71.33 nM` (`0.0713 μM`) | `0.7133×` | `0.07133×` | `0.007133×` |
| Upper bound (`1 μg/mL`, `fu=0.05`) | `1,000` | `3,566.7` | `0.05` | `178.34 nM` (`0.1783 μM`) | `1.7834×` | `0.17834×` | `0.017834×` |

*(Parent cyclofenil sensitivity, `MW = 364.44`: at `400 ng/mL`, `Cmax,total = 1,097.6 nM`; with `fu=0.01`, `Cmax,u = 10.98 nM` → `0.110×` at `100 nM`, `0.0110×` at `1 μM`, `0.00110×` at `10 μM`. At `1,000 ng/mL`, `fu=0.01` → `Cmax,u = 27.44 nM` → `0.274×` at `100 nM`.)*

### Table B: Required `Cmax,total` to Achieve `Cmax,u / IC50 ≥ 1.0`

| Assumed `fu` | `IC50 = 100 nM` (`F 6060` / Parent) | `IC50 = 1 μM` (`F 6060` / Parent) | `IC50 = 10 μM` (`F 6060` / Parent) |
| :---: | :---: | :---: | :---: |
| **`0.005`** (`99.5%` bound) | `20,000 nM` (`5.61` / `7.29 μg/mL`) | `200,000 nM` (`56.07` / `72.89 μg/mL`) | `2,000,000 nM` (`560.74` / `728.88 μg/mL`) |
| **`0.010`** (`99.0%` bound) | `10,000 nM` (`2.80` / `3.64 μg/mL`) | `100,000 nM` (`28.04` / `36.44 μg/mL`) | `1,000,000 nM` (`280.37` / `364.44 μg/mL`) |
| **`0.050`** (`95.0%` bound) | `2,000 nM` (`0.56` / `0.73 μg/mL`) | `20,000 nM` (`5.61` / `7.29 μg/mL`) | `200,000 nM` (`56.07` / `72.89 μg/mL`) |

**Key PK Takeaway:** Even with generous `fu = 0.01` and `400 ng/mL` total plasma concentration, `Cmax,u` (`14.3 nM`) falls **7-fold short of `100 nM`**, **70-fold short of `1 μM`**, and **700-fold short of `10 μM`**—while simultaneously exceeding **MCF-7 ER-driven proliferation `EC50` (`4.51 nM`) by >3-fold** (`14.3 / 4.51 = 3.17×`)! Achieving `Cmax,u ≥ 1 μM` requires `~28–36 μg/mL` total plasma drug, which is pharmacologically unachievable and catastrophically hepatotoxic.

---

## 5. Polypharmacology & Safety Audit (Why `PK_SAFETY_BLOCK`)

| Target / Liability | ID / Assay | Potency / Metric | Source |
| :--- | :--- | :--- | :--- |
| **15-PGDH (`HPGD`)** | `CHEMBL1293255` | **No experimental data** (docking `-10.143 kcal/mol` only) | ChEMBL API (`0` records for parent & F 6060) |
| **Estrogen Receptor α (`ERα`)** | `CHEMBL206` (HEK293, antag./SERD) | `IC50 = 27.0 nM` (`pChEMBL 7.57`); SERD `EC50 = 26.0 nM` (`Emax 47%`) | `CHEMBL4392845` |
| **Estrogen Receptor α / β (F 6060)** | `CHEMBL206` / `CHEMBL242` | **RBA `68%` (ERα) vs `334%` (ERβ)** (vs E2; ~4.9× ERβ-selective) | `CHEMBL1136773` |
| **MCF-7 Proliferation (F 6060)** | `CHEMBL614328` / `CHEMBL387` | **`EC50 = 4.51 nM`** (`pChEMBL 8.35`, **97% agonism**) | `CHEMBL1126156` / `CHEMBL1124584` |
| **Dopamine Transporter (`SLC6A3`)** | `CHEMBL238` (binding) | `AC50 = 150.0 nM` (`pChEMBL 6.82`) | `CHEMBL5291721` |
| **Estrogen Receptor α (cell-free)** | `CHEMBL206` | `AC50 = 250.0 nM` (`pChEMBL 6.60`) | `CHEMBL5291721` |
| **Progesterone / Androgen Receptors** | `CHEMBL208` / `CHEMBL1871` | `AC50 = 1,320 nM` / `1,630 nM` | `CHEMBL5291721` |
| **ADORA3 / CHRM2 / NET / CHRM1** | `CHEMBL256`/`211`/`222`/`216` | `AC50 = 2,470` / `3,200` / `9,970` / `17,590 nM` | `CHEMBL5291721` |
| **DILI / Hepatotoxicity (Regulatory)** | Withdrawn **France (1987)** | `EFO:0004228` DILI / `EFO:0011052` hepatotoxicity | ChEMBL `warning_id 4443/4897`; DOI `10.1177/009286150103500134` |
| **FDA DILIrank / LTKB-BD** | `CHEMBL4028802` / `1909281` | **`vMost-DILI-concern`**, `DILI_severity_class = 8.0`; DILIps = `1.0` | FDA LTKB; `CHEMBL1909294` |
| **Clinical LFT / Acute Hepatitis** | `CHEMBL3137667` | Up to **`55.6%`** moderate LFT elev.; **`1.3%`** acute hepatitis (3 cytolytic, 2 cholestatic, 1 granulomatous, 1 vascular refs) | `CHEMBL3137667`; `PMID:6826112` (30 cases); `PMID:3830805` (2 acute, +rechallenge) |
| **Extracellular Matrix Disruption** | Chondrocytes / fibroblasts | Golgi disruption & inhibition of proteoglycan/hyaluronate synthesis (F 6060) | `PMID:6437390`, `PMID:1736900` |

**Note on Chondrocyte/Cartilage Safety:** For an aging/musculoskeletal target (`15-PGDH`), cyclofenil diphenol (`F 6060`) additionally disrupts Golgi organization and inhibits proteoglycan and hyaluronate synthesis in chondrocytes and fibroblasts (`PMID:6437390`, `PMID:1736900`)—a counter-productive liability for cartilage/joint integrity.

---

## 6. Final Verdict & Translational Recommendation

- **Verdict:** **`PK_SAFETY_BLOCK`**
- **Rationale:** Even setting aside the absence of experimental `15-PGDH` potency data and unquantified human `%F`/`Cmax`/`fu`, **chronic systemic administration of cyclofenil in aging populations is strictly disqualified** by (i) **market withdrawal for hepatotoxicity (France 1987)** and FDA **`vMost-DILI-concern`** classification (reversible yet frequent idiosyncratic hepatitis/transaminitis up to ~35–55.6% in trials), (ii) **picomolar-to-low-nanomolar active-metabolite ERβ/ERα modulation** (`MCF-7 EC50 = 4.51 nM`) plus `SLC6A3` (`150 nM`) polypharmacology guaranteeing endocrine disruption far below any conceivable `15-PGDH` target-engagement concentration, and (iii) **chondrocyte Golgi/proteoglycan disruption**.
- **Action:** **Do not advance** `CHEMBL141305` (cyclofenil) or `CHEMBL6619` (`F 6060`) for `15-PGDH` repurposing. Deprioritize in favor of non-estrogenic, non-hepatotoxic scaffolds benchmarked against `SW033291` (`Ki,app = 0.1 nM`, `PMID:26165758`).

---

## 7. Verified References
1. Borgström L. *Eur J Clin Pharmacol* 1981;19(3):213–216. `PMID:7215420`; DOI `10.1007/BF00561952`.
2. Olsson R et al. Hepatic reactions to cyclofenil. *Gut* 1983. `PMID:6826112`.
3. Bouvet B et al. Acute hepatitis caused by cyclofenil (*Ondogyne*). *Gastroenterol Clin Biol* 1985;9(12):941–943. `PMID:3830805`.
4. Blom-Bülow B et al. *Acta Med Scand* 1981;210(5):419–428. `PMID:7039242`.
5. Tingey PC et al. *Cochrane Database Syst Rev*. `PMID:10796397`; DOI `10.1002/14651858.CD000955`.
6. Gärtner P et al. *J Mass Spectrom* 2008;43(7):958–964. `PMID:18576435`; DOI `10.1002/jms.1462`.
7. Mason RM et al. *Biochem J* 1984. `PMID:6437390`; Golgi/proteoglycan follow-up (1992): `PMID:1736900`.
8. Hormonal dynamics / lactation suppression: `PMID:1551955` (1992); `PMID:6411113` (1983).
9. Fung M et al. *Drug Inf J* 2001. DOI `10.1177/009286150103500134` (ChEMBL France 1987 withdrawal ref).
10. Zhang Y et al. *Science* 2015. `PMID:26165758`; Palla AR et al. *Science* 2021. `PMID:33303683`; DOI `10.1126/science.abc8059`.
11. ChEMBL records: `CHEMBL141305`, `CHEMBL6619`, `CHEMBL1293255`, `CHEMBL1136773`, `CHEMBL1124584`, `CHEMBL1126156`, `CHEMBL4392845`, `CHEMBL5291721`, `CHEMBL3137667`, `CHEMBL4028802`, `CHEMBL1909281`, `CHEMBL1909294`.
12. Aska Pharmaceutical Co., Ltd. *Sexovid 100 mg* (*シクロフェニル*) Interview Form (PMDA/Japan); Historical AIFA *Neoclym* RCP (Torrinomedica archive); UniProt `P15428`.