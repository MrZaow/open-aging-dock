<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04571 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical Pharmacokinetics & Cmax Audit: Ursolic Acid (`BROAD_04571` / NLRP3)

## Executive Verdict: `PK_LOW_EXPOSURE`

Despite favorable computational binding against human NLRP3 (`Q96P20` / `CHEMBL1741208`; consensus `-9.587 kcal/mol`, MD `STABLE_BINDER`), **ursolic acid (UA)** fails translational free-concentration exposure criteria via oral dosing. Classified as a **BCS Class IV** compound with extreme lipophilicity (`XLogP 7.3`, `ALogP 7.09`), negligible aqueous solubility, active gut efflux (P-gp/BCRP), and extensive intestinal/hepatic first-pass metabolism (CYP3A4/CYP2C9, glucuronidation/sulfation), oral UA at **300 mg/day** yields a median human peak plasma concentration of only **2.7 ng/mL (5.91 nM total)**—corresponding to **~0.059 nM unbound** (`fu = 0.01`, assumed for a `logP > 7` carboxylic acid). Even with curcumin bioenhancement (`43.8 ng/mL` = `95.9 nM` total; `~0.96 nM` unbound), systemic free exposure remains **104×–10,400× below** plausible direct target `IC50` values (`0.1–10 µM`). Importantly, oral dosing itself is well tolerated (`PK_LOW_EXPOSURE`, **not** `PK_SAFETY_BLOCK`), whereas attempting to bridge the exposure gap via **IV nanoliposomes** encounters **dose-limiting hepatotoxicity and diarrhea** at `74–130 mg/m²` (MTD `98 mg/m²`, `PMID:23134084`).

---

## 1. Compound Identity, Regulatory Status & Physicochemistry

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **Preferred Name** | Ursolic acid (3β-hydroxy-urs-12-en-28-oic acid) | Task / PubChem |
| **Identifiers** | PubChem CID `64945` · `CHEMBL169` · CAS `77-52-1` · UNII `P3M2575F3F` · RxCUI `1426931` | PubChem / ChEMBL / FDA / RxNorm |
| **InChIKey** | `WCGUUGGRBIKTOS-GPOJBZKASA-N` | PubChem CID `64945` |
| **Formula / MW** | `C30H48O3` · `456.71 g/mol` (exact mass `456.3603`) | `CHEMBL169` / PubChem |
| **Lipophilicity / Polarity** | `XLogP = 7.3` · `ALogP = 7.09` · `TPSA = 57.53 Å²` · `HBD = 2` · `HBA = 2–3` · `RTB = 1` | PubChem / `CHEMBL169` |
| **Drug-Likeness** | 1 Lipinski violation (`LogP > 5`), `QED = 0.41`, `NP-likeness = 3.19`, `Charge = 0` | `CHEMBL169` |
| **Solubility** | Practically insoluble in water; soluble in methanol (1:88), ethanol (1:178), ether (1:140), 2% alcoholic NaOH | PubChem (Merck Index) |
| **Regulatory Status** | **Not FDA-approved** (openFDA `label`/`drugsfda`: HTTP 404; DailyMed: `0` SPLs). Investigational / dietary supplement (`max_phase = 2.0` in ChEMBL) | openFDA / DailyMed / `CHEMBL169` |
| **Target Verification** | Human NLRP3 (`Q96P20`, 1036 aa, EC `3.6.4.-`, `CHEMBL1741208`) — **0 direct bioactivities** recorded for `CHEMBL169` | UniProt / ChEMBL |

> **Regulatory note:** No FDA prescribing label or DailyMed SPL exists; EMA EPAR status was not independently queried via API, though UA is marketed globally as an unregulated botanical extract (apple peel/pomace, loquat leaf, rosemary, holy basil) rather than a licensed prescription drug.

---

## 2. Human & Preclinical Pharmacokinetic Parameter Table

| Parameter | Human Oral (Unboosted) | Human Oral (+ Curcumin) | Human IV Nanoliposome (MTD / Repeat) | Rat Preclinical Anchor | Primary Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Regimen / Form** | `300 mg/d` lipid-enhanced capsules × 14 d (n=6 men, med. age 69 y) | `300 mg/d` UA + `1,200 mg/d` CURC × 14 d (n=6) | `98 mg/m²` single 4-h IV (`MTD`); `74 mg/m²/d` × 14 d | `25 mg/kg` PO vs `0.5 mg/kg` IV; `10 mg/kg` PO extract | `PMID:39262660`; `PMID:21169069`; `PMID:23319864`; `PMID:27769622` |
| **Oral `%F`** | **Undetermined** (BCS IV; ultra-low expected, likely `<1%`) | Enhanced ~16× relative to UA alone (absolute `%F` ND) | 100% (IV reference) | **`F < 0.01%`** (`25 mg/kg` PO vs `0.5 mg/kg` IV) | `PMID:32926628`; `CHEMBL3864152` (`PMID:27769622`) |
| **Food Effect** | Uncharacterized in humans (clinical trials fasted or post-meal; lipid excipients used) | Lipid microsphere formulation | N/A (IV) | Lipid/phospholipid complexes ↑ `AUC0-24h` 4.1× (`212.1→878.0 µg·h/L`) | `PMID:31544585`; `NCT02337933`; `NCT02401113` |
| **`Cmax,total`** | Med. **`2.7 ng/mL` (`5.91 nM`)**; IQR `0.0–17.2 ng/mL` (`0–37.66 nM`) | Med. **`43.8 ng/mL` (`95.90 nM`)** (*p* = 0.03) | `98 mg/m²`: **`3,404.6 ± 748.8 ng/mL` (`7.45 µM`)** · `74 mg/m²` D1/D14: `1,589 ± 635` / `1,211 ± 204 ng/mL` | PO `25 mg/kg`: **`4.16 nM`** (`1.90 ng/mL`); IV `0.5 mg/kg`: `827.66 nM` · PO `10 mg/kg` extract: `1,100 ng/mL` (`2.41 µM`) | `PMID:39262660`; `PMID:21169069`/`23319864` (via `PMC8289884`); `PMID:27769622`; `PMID:21249342` |
| **`Tmax`** | Not reported in Day-14 spot sampling (`PMC11384084`) | Not reported | `4.0 ± 0.0 h` (`98 mg/m²`) · `3.00–3.63 h` (`74 mg/m²`) | `0.25 h` (`25 mg/kg` PO) · `0.42 ± 0.11 h` (`10 mg/kg` PO) | `PMID:21169069`; `PMID:23319864`; `PMID:27769622`; `PMID:21249342` |
| **`AUC`** | Not reported | Not reported | `98 mg/m²`: **`AUC0→∞ = 9,918.4 ± 1,215.2 ng·h/mL` (`21.72 µM·h`)** · `AUC0→t = 9,644.1 ± 1,193.2` | PO `25 mg/kg`: `0.6 ng·h/mL` vs IV `0.5 mg/kg`: `114.3 ng·h/mL` · PO `10 mg/kg`: `1,450 ng·h/mL` | `PMID:21169069` (via `PMC8289884`); `PMID:27769622`; `PMID:21249342` |
| **`t1/2` / CL / Vz** | Not reported in humans (oral) | Not reported | `t1/2 = 3.9 ± 2.1 h` (`98 mg/m²`), `4.00–4.58 h` (`74 mg/m²`, no D14 accumulation). Est. **`CL ≈ 17.1 L/h` (`285 mL/min`)**, **`Vz ≈ 96.2 L`** (1.73 m² BSA) | IV `t1/2 = 1.55 h`; PO `t1/2 = 0.3 h` (`25 mg/kg`) | `PMID:21169069`; `PMID:23319864`; `PMID:27769622` |
| **PPB / `fu`** | **No direct human equilibrium-dialysis `fu` retrieved** in labels/ChEMBL/PubMed. Assumed **`fu = 0.01`** (99% bound; sensitivity `0.001–0.02`) given `XLogP 7.3` + COOH motif & tight HSA docking (`PMID:36933777`) | Same | Same | Not retrieved | Structural / analog basis (`PMID:36933777`) |
| **Metabolism & Transporters** | CYP3A4 (`Km = 81.7 µg/mL` = `178.9 µM`) & CYP2C9 (`Km = 62.2 µg/mL` = `136.1 µM`) oxidation; glucuronidation/sulfation (C3-OH); minimal renal excretion. Substrate of **P-gp** (`MDR1`), **OATP1B1/1B3** | CURC inhibits HLM UA depletion (`73%` vs `47%` remaining at 40 min, 1:4 UA:CURC) & P-gp | Bypass gut first-pass; linear PK across `37–98 mg/m²` (*r* = 0.998–0.999) | ~40% HLM turnover in 20 min (+NADPH); piperine ↑ rat AUC `5.8×`–`10×` | `PMID:32628284`; `PMID:39262660`; `PMID:24072817`; `PMID:34751064`; `PMID:32926628` |
| **BBB / Tissue Distribution** | No human CSF/brain PK data. High hepatic, renal, splenic, cardiac uptake in rodents (OATP1B1/1B3-mediated); **low unformulated free CNS exposure expected** despite qualitative cerebellum detection in rats | N/A | N/A | Cerebellum detected at `10 mg/kg` PO (`LOD 4 ng/g`), but CNS efficacy studies largely require **intranasal/nanocarrier** delivery | `PMID:21249342`; `PMID:30119233`; `PMID:37100267`; `PMID:39425081` |

*Notes:* Classic oral OTC/clinical supplement regimens span **50.9 mg/d** (loquat extract, `NCT02401113`), **150 mg/d** (`NCT02337933`), **300 mg/d** (`PMID:39262660`), **400 mg/d** (`NCT05776862`, `PMID:32593524`), and **450 mg/d** (`PMID:34330458`). Conversion factor: `1 ng/mL = 1,000 / 456.71 = 2.1896 nM`. Oral human PK estimates derive from `PMID:39262660` Day-14 sampling (likely near-peak/steady-state rather than dense serial profiling), while `PMID:21169069`/`23319864` IV parameters are cross-verified from `PMC8289884`.

---

## 3. Free-Concentration Arithmetic & Target Engagement (`Cmax,u / IC50`)

Using `Cmax,u = Cmax,total × fu` with `MW = 456.71 g/mol` and base-case **assumed `fu = 0.01`** (with sensitivity across `fu = 0.001–0.02`):

| Regimen & Metric | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM) | `Cmax,u` at `fu=0.01` (`fu=0.001–0.02`) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| **Oral UA 300 mg/d** (median) | `2.7` | `5.91` | **`0.059 nM`** (`0.006–0.118 nM`) | **`0.00059`** | **`0.000059`** | **`0.0000059`** |
| **Oral UA 300 mg/d** (IQR Q3) | `17.2` | `37.66` | **`0.377 nM`** (`0.038–0.753 nM`) | `0.0038` | `0.00038` | `0.000038` |
| **Oral UA 300 mg/d + CURC 1.2 g/d** (med.) | `43.8` | `95.90` | **`0.959 nM`** (`0.096–1.92 nM`) | **`0.0096`** | **`0.00096`** | **`0.000096`** |
| **IV UANL 74 mg/m²** (Day 14) | `1,211.0` | `2,651.6` | **`26.5 nM`** (`2.65–53.0 nM`) | `0.265` | `0.0265` | `0.00265` |
| **IV UANL 74 mg/m²** (Day 1) | `1,589.0` | `3,479.2` | **`34.8 nM`** (`3.48–69.6 nM`) | `0.348` | `0.0348` | `0.00348` |
| **IV UANL 98 mg/m²** (single MTD) | `3,404.6` | `7,454.6` | **`74.5 nM`** (`7.45–149.1 nM`) | **`0.745`** | **`0.0745`** | **`0.00745`** |

### Critical Potency & Target-Engagement Interpretation
- **Deficit at oral dosing:** Base-case unbound peak exposure after oral 300 mg/d UA alone (`0.059 nM`) is **1,692× below `100 nM`**, **16,920× below `1 µM`**, and **169,205× below `10 µM`**. Even with curcumin co-administration (`0.959 nM`), free levels remain **104×–10,427× below** `0.1–10 µM`.
- **Even at IV MTD (hepatotoxic ceiling):** Single-dose IV UANL `98 mg/m²` reaches `Cmax,u = 74.5 nM` (0.75× of `100 nM` only transiently; `t1/2 = 3.9 h`), still **13.4× below `1 µM`** and **134× below `10 µM`**.
- **Indirect vs. direct NLRP3 pharmacology:** `CHEMBL169` has **zero** validated direct NLRP3 binding (`Kd`/`IC50`) records. Literature anti-inflammasome activity occurs at **low-to-mid µM** via **upstream/indirect mechanisms**: NF-κB/NLRP3 suppression at **`5 µM`** in chondrocytes (`PMID:32745911`), **DECR1 degradation** reducing NF-κB/NLRP3 in vascular calcification (`PMID:42034130`), **NOX4/ROS/NLRP3** modulation in MAFLD (`PMID:42834206`), **RIPK3/NLRP3** in periodontitis (`PMID:39729923`), and NF-κB inhibition in ischemic microglia (`PMID:40717974`). At oral human `Cmax,u < 1 nM`, direct stoichiometric NLRP3 inhibition is pharmacologically untenable (any observed oral metabolic/muscle effects likely reflect gut-microbiome modulation, local GI/hepatic exposure, or non-UA co-actives).

---

## 4. Safety, Off-Target/DDI Liability & BBB Assessment

- **Oral human safety (reassuring):** In `PMID:39262660` (2 wks, `300 mg/d` UA ± CURC), no grade 3/4 drug-related AEs occurred; mild GI complaints and minor Cr (`+0.06 mg/dL`, *p* = 0.04) / eGFR (`-4`, *p* = 0.03) shifts were seen in the combo arm (largest eGFR drop occurred in a subject with undetectable UA/CURC). ALT **fell** (`-3.5 U/L`, *p* = 0.01). Rodent oral toxicity is benign: acute `LD50 > 12,500 mg/kg` and 30-day male reproductive tox negative at `125–250 mg/kg/d` (`PMID:41422876`); 15-day developmental **NOAEL `> 1,000 mg/kg/d`** (`PMID:32649969`).
- **IV systemic toxicity ceiling (critical caveat):** In 63-subject Phase I escalation (`11–130 mg/m²`, `PMID:23134084`), **IV liposomal UA caused DLT of hepatotoxicity and diarrhea** at `74, 98, and 130 mg/m²` (MTD `98 mg/m²`). Repeat-dose IV UAL (`56–98 mg/m²/d` × 14 d, n=21; `PMID:25866811`) reported no ≥grade 3 AEs and 60% stable disease. `CHEMBL169` lists human non-cancer cytotoxicity `IC50/CC50` of `1.8 µM` (WI-38), `11.5–21.9 µM` (HSF, WS1, HELF, CEM-SS), and hERG = no curated data.
- **DDI / Enzyme-Transporter Liabilities:**
  - **UGT inhibition (highest intrinsic potency):** Competitive **UGT1A3** (`IC50 = 0.391 µM`, `Ki = 0.185 µM`) & **UGT1A4** (`IC50 = 2.651 µM`, `Ki = 1.334 µM`) (`PMID:27600106`).
  - **CYP & PXR modulation:** Intestinal/recombinant **CYP3A4** `IC50 < 10 µM` (`PMID:20717876`; `PMID:30467864`), moderate CYP2C19 inhibition; **hPXR agonism** (`EC50 = 10.77 µM`, inducing CYP3A4/UGT1A1/UGT1A3/ABCB1, `PMID:28288941`, `PMID:31611795`). Low systemic `Cmax,u` limits hepatic DDIs for oral UA, though **gut-wall CYP3A4/UGT1A3/P-gp/BCRP** interactions remain plausible.
  - **Transporters:** **OATP1B3** `IC50 = 2.3 µM` (FMTX, `PMID:20448812`) / `11.48 µM` (fluorescein, `CHEMBL3039007`/`PMID:23571415`); **OATP1B1** `IC50 = 12.5–15.85 µM`; **OATP2B1** `IC50 = 11.0 µM` & **OAT3** `IC50 = 18.9 µM` (`PMID:25026340`); BCRP/ABCG2 inhibitor (`PMID:23497885`).
- **BBB penetration:** Despite low `TPSA (57.5 Å²)`, high lipophilicity (`XLogP 7.3`), extreme protein binding, and P-gp efflux severely restrict unbound CNS entry. Preclinical neuroprotection (tMCAO, GBM, SAH) relies on high oral gavage, BBB disruption, or targeted nanoparticles/intranasal delivery (`PMID:30119233`, `PMID:37100267`, `PMID:39425081`). Unsuitable for CNS NLRP3 aging indications via standard oral dosing.

---

## 5. ClinicalTrials.gov Aging, Metabolic & PK Landscape

| NCT ID | Phase / Status | N | Indication & Regimen | Key Findings / Relevance |
| :--- | :--- | ---: | :--- | :--- |
| `NCT04421716` | Early Ph 1 · Completed | 18 | PK/safety (`UA 150 mg` × 2 = `300 mg/d` ± CURC `1,200 mg/d`, 2 wks) | Published (`PMID:39262660`): median UA `2.7` vs `43.8 ng/mL` w/ CURC; safe |
| `NCT02337933` | Ph 2 · Completed (results) | 24 | Metabolic syndrome (`150 mg/d` rosemary UA, 12 wks) | Matsuda `4.2±1.2` vs `2.6±1.4`; waist `83±9` vs `96±8 cm`; FG `4.7` vs `5.7 mmol/L` (`PMID:28598231`); **no PK** |
| `NCT02401113` | Ph 2/3 · Completed | 54 | Sarcopenia (`500 mg/d` loquat extract = `50.94 mg/d` UA, 12 wks) | **Negative** primary/muscle mass outcomes (`PMID:27999607`); subtherapeutic dose suspected |
| `NCT07562698` | N/A · Completed (2026) | 105 | Probable sarcopenia, older adults (apple phospholipid extract) | No posted results yet; aligns w/ Pomevita™ (`PMID:43176830`) |
| `NCT05776862` | Ph 2 · Completed (results) | 10 | Chronic SCI myopenia / IR (`400 mg/d` UA, 12 wks) | High variance (DXA `-183±2,643 g` vs `+1,434±1,885 g`); GI AEs; 1 serious UTI |
| `NCT03216876` | Ph 1 · **Withdrawn** | 0 | Primary sclerosing cholangitis (oral UA PK/safety) | Withdrawn: "Lack of feasibility" |
| `NCT04403568` | Early Ph 1 · **Withdrawn** | 0 | Prostate cancer (`UA + CURC`) | Withdrawn: zero enrollment |
| `NCT02702947` | Ph 4 · Completed | 160 | BPH (*Prunus domestica* extract, multi-constituent) | Not isolated UA; no results posted |

Additional non-CT.gov RCTs in active men (`400 mg/d` × 8 wks, `PMID:32593524`) and postmenopausal women (`450 mg/d` × 8 wks, `PMID:34330458`) were **negative** for primary muscle-mass and MetS endpoints, reinforcing the translational gap between preclinical efficacy and oral human exposure.

---

## 6. Final Translational Assessment & Recommendation

- **Verdict:** **`PK_LOW_EXPOSURE`** (confirmed by `>1,690×` oral unbound exposure deficit vs `100 nM` and `>16,900×` vs `1 µM`, BCS IV status, rat `F < 0.01%`, and absence of severe oral human toxicity).
- **Why not advance native oral UA for NLRP3?** Simply escalating oral dose fails solubility-limited absorption; bypassing the gut with IV nanoliposomes hits **hepatotoxicity DLT** at `74–130 mg/m²` while still failing to achieve `1 µM` unbound (`Cmax,u ≈ 75 nM` at MTD).
- **Forward engineering path (if scaffold pursued):** Medicinal chemistry optimization to lower `LogP` (`7.3 → 3–4`), eliminate UGT1A3/OATP liabilities, and gain **direct sub-10 nM NLRP3 biochemical potency** (`SPR/ATPase/BMDM IC50` confirmation before further computational docking), rather than repurposing raw ursolic acid supplements.

**Key Cited IDs:** `PMID:39262660` (`PMC11384084`), `PMID:21169069`, `PMID:23319864` (`PMC3540956`), `PMID:23134084`, `PMID:25866811` (`PMC4383362`), `PMID:27769622` (`CHEMBL3864152`), `PMID:21249342`, `PMID:31544585`, `PMID:32926628`, `PMID:34295253` (`PMC8289884`), `PMID:27600106`, `PMID:28288941`, `PMID:31611795`, `PMID:32628284`, `PMID:20448812`, `PMID:23571415` (`CHEMBL3039007`), `PMID:25026340`, `PMID:20717876`, `PMID:24072817`, `PMID:23497885`, `PMID:30467864`, `PMID:32649969`, `PMID:41422876`, `PMID:32745911`, `PMID:42034130`, `PMID:42834206`, `PMID:39729923`, `PMID:40717974`, `PMID:30119233`, `PMID:37100267`, `PMID:39425081`, `PMID:36933777`, `PMID:28598231`, `PMID:27999607`, `PMID:32593524`, `PMID:34330458`, `PMID:43176830`, `PMID:34751064`.