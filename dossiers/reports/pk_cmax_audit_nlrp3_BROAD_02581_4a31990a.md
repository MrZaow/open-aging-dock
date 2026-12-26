<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02581 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Cmax Audit: Lufenuron (`nlrp3_BROAD_02581`)

**Verdict: `PK_SAFETY_BLOCK`** *(also fails exposure: `PK_LOW_EXPOSURE`)*
- **Compound:** Lufenuron (`BROAD_02581`, `CHEMBL1364906`, `CGA-184699`, `CAS 103055-07-8`, `CID 71777`, `ChEBI:39384`, `KEGG:D08150`, `ATCvet:QP53BC01`)
- **Target:** Human NLRP3 (`Q96P20`, `CHEMBL1741208`) | Consensus Docking: `-9.572 kcal/mol` (`md_verdict`: null)
- **Class:** Benzoylphenylurea chitin-synthesis inhibitor (IRAC 15); **veterinary-only ectoparasiticide / agricultural insecticide** (**no human ATC code**).

## 1. Identity, Regulatory Status & Physicochemistry

- **Stereochemistry mismatch:** Input SMILES encodes a single `[C@@H]` enantiomer, whereas commercial/regulatory lufenuron (`CAS 103055-07-8`) is an **equimolar `(RS)` racemate** (`C17H8Cl2F8N2O3`, `MW = 511.15 Da`, `InChIKey: PWPJGUXAGUPAHP-UHFFFAOYSA-N`; PPDB 420; `PMC7432566`).
- **Human FDA/EMA status:** **Not approved.** `openFDA drug/label` returns `404`. All 4 `openFDA NDC` listings (`62158-0004`, `69843-001`, `49187-0300`, `86055-0029`) are **20-25 kg bulk API powder drums**. DailyMed veterinary labels `SENTINEL FLAVOR TABS` (`NADA #141-084`, Rev. 08/23) and `SENTINEL SPECTRUM` (`NADA #141-333`, Rev. 08/23) state: *"Not for human use."*
- **EU/GB pesticide status:** EU approval under Reg. (EU) 1107/2009 **expired 31 Dec 2019** (no renewal; `EFSA J 2020;18(8):6228`, `PMID:32831948`, `PMC7432566`); **not approved** in GB. PPDB Report 420 (updated 2026-11-22) flags **HHP Type II** (aquatic toxicity, persistent, bioaccumulative; `BCF = 5,300 L/kg`).
- **ChEMBL phase anomaly:** `CHEMBL1364906` shows `max_phase = "2.0"`, yet `first_approval = null`, `oral = false`, and empty `drug_indications` / `mechanisms` / `atc_classifications`, with zero human ClinicalTrials.gov entries—do not treat as human clinical validation.
- **Physicochemistry:** `MW = 511.15 Da`, exp. `logP = 5.12` (PPDB A5; `ALogP = 6.11` ChEMBL; `MLOGP = 4.89` `PMC12844261`), **2 Ro5 violations**, `HBD = 2`, `HBA = 3`, `TPSA = 67.43 A^2`, `RTB = 5`, `QED = 0.48`, `pKa = 10.2` (neutral at pH 7.4). **Aqueous solubility (pH 7, 20 C, EU A5): `0.046 mg/L` (`46 ng/mL` = `90.0 nM`)**—below a `100 nM` target threshold.

## 2. Pharmacokinetic Parameter Table

*No human PK studies exist; values derive from FDA vet labels, EFSA/PPDB dossiers, and mammalian PK literature.*

| Parameter | Value | Species / Context | Source |
| :--- | :--- | :--- | :--- |
| Human oral/OTC dose | **None approved** | Off-label `"CCWS"` cap (`4x/d, 5d on/1d off`, mg unstated) | openFDA; FAERS `#10706572` |
| Vet oral dose | **10 mg/kg q1mo** *(max 50.7)*; **30 mg/kg q1mo** | Dog (`SENTINEL`, 46-460 mg); Cat (`Program`) | `NADA #141-084/#141-333`; `PMID:12049275` |
| Vet SC depot dose | **5 or 10 mg/kg SC** *(q6mo)* | Cat long-acting suspension | Franc 1997 via `PMC6492539` |
| Oral `%F` | **~40% abs.** (dog); **~70%** (est. mammal) | Dog tablet (~60% unabs. fecal); food matrix `<15%` | Novartis 2013/EFSA 2009 (`PMC6492539`); `PMID:19636704` |
| Food effect | **Mandatory positive** | *"Food is essential for adequate absorption"* | `NADA #141-084/#141-333` |
| `Tmax` | **~8 h** (PO); **8.2 wk** (SC) | Mammal oral (EFSA 2009); cat SC depot | `PMC6492539` (`PMID:31041897`) |
| `Cmax,tot` (SC) | **194.3 ng/mL (380 nM)** / **388.7 ng/mL (760 nM)** | Cat 5 / 10 mg/kg SC *(MEC >100 ng/mL 26 wk)* | Franc 1997 via `PMC6492539` |
| `Cmax,tot` (high PO) | **>130 ppb (254 nM)** wk 1; `<=60 ppb` wk 3 | Prairie dog **300 mg/kg PO** *(30x dog dose)* | `PMID:37486875` (2023) |
| Human `Cmax`/`AUC` | **N/A** *(EU ADI `0.015 mg/kg/d`)* | No human PK data | PPDB 420; `PMC7432566` |
| Protein binding `fu` | **Unmeasured** *(modeled `0.001-0.01`)* | Neutral, `logP 5.12`, `S_aq 90 nM` -> high binding | Literature gap |
| `t1/2` (body fat) | **15-50 days** | Blood-fat depot; salmon liver detectable **513 d** | UK VMD 2008 (`PMC6492539`); `PMID:37933190` |
| Metabolism / CYP | **~1% metabolized**; human CYP/UGT **N/A** | Minimal mammalian clearance; 99% parent | `PMC6492539`; PPDB 420 |
| Excretion | **Fecal, non-biliary** *(unchanged parent)* | 33% in 24 h; detectable at day 21 | EFSA 2009 (`PMC6492539`); PPDB 420 |
| Tissue / Milk | **Adipose/subcutis; Milk:blood ~60x** | Puppy blood **8-9x** dam; no dog skin-surface residue | `NADA #141-084/#141-333`; `PMID:10804842` |
| BBB / `Kp,uu,brain` | **Unmeasured** *(no `logBB`)* | `TPSA 67.4 A^2` neutral aids flux, but `MW 511`, fat sink & low `fu` suppress free CNS exposure | `PMID:41590591` (in silico context) |

## 3. Free-Concentration Math (`Cmax,u`) vs Target `IC50`

Using `MW = 511.15 g/mol`: `C [nM] = C [ng/mL] x 1000 / 511.15`, and **`Cmax,u = Cmax,total x fu`**.
- **Cat 10 mg/kg SC peak (`388.7 ng/mL`):** `388,700 / 511.15 = 760.44 nM` (`0.760 uM`).
  - `fu = 0.010 -> 7.60 nM`; `fu = 0.005 -> 3.80 nM`; `fu = 0.001 -> 0.76 nM`.
- **Prairie dog 300 mg/kg PO wk 1 (`130.0 ng/mL`):** `130,000 / 511.15 = 254.33 nM` (`0.254 uM`).
  - `fu = 0.010 -> 2.54 nM`; `fu = 0.005 -> 1.27 nM`; `fu = 0.001 -> 0.25 nM`.

| Benchmark | `fu` | `Cmax,u` (nM) | `Cmax,u/100 nM` | `Cmax,u/1 uM` | `Cmax,u/10 uM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Cat 10 mg/kg SC (`760.4 nM`) | `0.010` | `7.60` | **0.076** | **0.0076** | **0.00076** |
| Cat 10 mg/kg SC (`760.4 nM`) | `0.005` | `3.80` | **0.038** | **0.0038** | **0.00038** |
| Cat 10 mg/kg SC (`760.4 nM`) | `0.001` | `0.76` | **0.0076** | **0.00076** | **0.000076** |
| *Cat SC (impossible 0% bound)* | *`1.000`* | *`760.4`* | *`7.60`* | *`0.76`* | *`0.076`* |
| Prairie dog 300 mg/kg PO (`254.3 nM`) | `0.010` | `2.54` | **0.025** | **0.0025** | **0.00025** |
| Prairie dog 300 mg/kg PO (`254.3 nM`) | `0.001` | `0.25` | **0.0025** | **0.00025** | **0.000025** |
| Cat SC MEC 26 wk (`195.6 nM`) | `0.010` | `1.96` | **0.020** | **0.0020** | **0.00020** |

Even at megadose/depot animal exposure, plausible `Cmax,u` (`0.25-7.6 nM`) is **13x-400x below `100 nM`**, **130x-4,000x below `1 uM`**, and **1,300x-40,000x below `10 uM`**. Reaching `Cmax,u = 100 nM` at `fu = 0.01-0.001` demands `Cmax,total = 10-100 uM` (`5.1-51.1 ug/mL`), **111x-1,111x above aqueous solubility (`90 nM`)**.

## 4. ClinicalTrials.gov, Off-Label Claims & NLRP3 Evidence

- **ClinicalTrials.gov:** **`0` trials** for `lufenuron`, `CGA-184699`, `flufenoxuron`, or `novaluron` across all indications (aging, inflammation, oncology, infection). *(Only unrelated fly-control `NCT07272122` matched diflubenzuron.)*
- **Antifungal claim refuted:** Retrospective vet case series `PMID:11128542` (*JAVMA* 2000; 54-266 mg/kg) spurred unregulated human `"CCWS"` Candida use, yet controlled studies showed no standalone activity vs *M. canis* / dermatophytes (`PMID:12725307`, `PMID:15585010`, `PMID:16629723`, `PMID:18684653`), *Sporothrix brasiliensis* (`MIC >64 ug/mL`, `PMID:38050607`), or *Candida/Cryptococcus* (`GI >512 ug/mL`, `PMID:22850211`).
- **NLRP3 validation:** **`0` ChEMBL bioactivities** on human NLRP3 (`CHEMBL1741208`, `Q96P20`) or mouse Nlrp3 (`CHEMBL3779755`, `Q8R4B8`), and no PubMed evidence of inflammasome inhibition.

## 5. Safety, Toxicology, DDI & Pharmacovigilance

| Endpoint | Animal Dose | Human Equiv. (`70 kg`, FDA `km`) | Key Finding / Caveat | Source |
| :--- | :---: | :---: | :--- | :--- |
| EU ADI (dog, SF=100) | `0.015 mg/kg/d` | **`1.05 mg/d`** | Chronic safety cap; ARfD none | PPDB 420; `PMC7432566` |
| EU AOEL (dog, SF=100) | `0.010 mg/kg/d` | **`0.70 mg/d`** | Worker absorbed `<=0.17 ug/kg` | PPDB 420; `PMID:33837378` |
| Rat 2-yr NOAEL | `2.0 mg/kg/d` | `22.7 mg/d` *(HED `0.324`)* | Rat 90-d NOAEL `10 mg/kg/d` | PPDB 420 (EU A5) |
| Rat acute `LD50` | `>2,000 mg/kg` | N/A | Dermal `>2,000`; inhal. `>2.35 mg/L` | PPDB 420 (EU A5) |
| Pregnant rat PO | `0.4` & `0.8 mg/kg/d` | `4.54` & `9.08 mg/d` | Resorption `18.3%/51.8%`, post-implant loss `31.2%/62.8%`, skeletal defects, DNA damage *(`Match 5% EC` co-formulants caveat)* | `PMID:33177580` (`PMC7658361`) |
| Male rat PO | `1.6 mg/kg/d` | `18.2 mg/d` *(HED `0.259`)* | Sperm loss, testis degeneration, DNA damage | `PMID:36068645` (2022) |
| Beagle repro | `90x` mo (`3x` daily) | N/A | Gravid `6/9` vs `8/8` ctrl; lower pup wt; `60x` milk:blood | `NADA #141-084/#141-333` |

- **Regulatory hazard flags (PPDB EU A5):** **"Possible liver and thyroid toxicant"**, **skin sensitiser (`H317`)**, **respiratory irritant**, and **`H400`/`H410`** persistent aquatic hazard. *(Technical API is negative for carcinogenicity/mutagenicity/ED/AChE in EU dossier—contrasting with commercial-formulation rat studies above, *Allium cepa* genotoxicity `PMID:41706340`, and avian tox `PMID:39988040`, `PMID:40138283`.)*
- **Human FAERS `#10706572` (2015-01-09):** 70 yo, 77.11 kg US patient taking off-label `"CCWS (LUFENURON)"` (`2014-10-15` to `2014-12-29`) suffered a **life-threatening, hospitalization-requiring multi-organ event** (*liver disorder, renal disorder, respiratory distress, dyspnoea, SpO2 decreased, arrhythmia, hypertension, lung/GI disorder, headache, depression*). Spontaneous single report (unproven causality/purity), yet sharp translational red flag.
- **Vet ADEs (openFDA):** `39,985` reports (`36,856` dog, `1,149` cat; `10,140` serious), including `807` *Seizure NOS* and `671` *Ataxia* (confounded by co-formulated milbemycin oxime +/- praziquantel).
- **ChEMBL off-targets (`213` acts; `23` mammalian):** **Severe hepatic transporter DDI**: **`OATP1B1` (`CHEMBL3039488`, `102.8%` inh. at `10 uM`)** and **`OATP1B3` (`CHEMBL3039491`, `97.1%` inh. at `10 uM`)** (`PMID:23571415`). Weak/unconfirmed qHTS hits: TDP1+CPT `9.2 nM` vs `-CPT` `2.91 uM` (`CHEMBL2354254`/`CHEMBL2354221`), Tau FP `1.26 uM` vs ThT `22.4 uM` (`CHEMBL1614250`/`CHEMBL1614421`), ALOX15 `15.8 uM`, USP2a `12.6 uM`, USP1 `11.2 uM`, NRF2 `19.3 uM`; HDAC6 inactive.

## 6. Recommendation & Verified References

**STOP (`PK_SAFETY_BLOCK`).** Do not advance lufenuron (`BROAD_02581`) into NLRP3 aging/inflammation repurposing. It fails **both exposure** (`S_aq 90 nM`, `Cmax,u` 13-400x below `100 nM`, zero human PK) and **chronic safety** (vet-only pesticide expired in EU, `t1/2,fat` 15-50 d, `60x` milk transfer, ADI `0.015 mg/kg/d`, `OATP1B1/1B3` block, liver/thyroid/repro/FAERS risks).

**Refs:** `CHEMBL1364906`; `CHEMBL1741208` (`Q96P20`); `CAS 103055-07-8`; `CID 71777`; `ChEBI:39384`; `KEGG:D08150`; `ATCvet:QP53BC01`; FDA `NADA #141-084`/`#141-333`; FAERS `#10706572`; PPDB 420 (`sitem.herts.ac.uk/aeru/ppdb/en/Reports/420.htm`); `PMID:31041897` (`PMC6492539`); `PMID:32625251` (`PMC7010094`); `PMID:32831948` (`PMC7432566`); `PMID:10804842`; `PMID:37486875`; `PMID:19636704`; `PMID:33177580` (`PMC7658361`); `PMID:36068645`; `PMID:33837378`; `PMID:23571415`; `PMID:22850211`; `PMID:11128542`; `PMID:12725307`; `PMID:15585010`; `PMID:16629723`; `PMID:18684653`; `PMID:38050607`; `PMID:12049275`; `PMID:37933190`; `PMID:41590591` (`PMC12844261`); `PMID:39988040`; `PMID:40138283`; `PMID:41706340`.