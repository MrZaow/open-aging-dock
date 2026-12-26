<!-- task_key=pk_cmax_audit:ephx2_BROAD_03891 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 `pk_cmax_audit`: Sarafloxacin (`BROAD_03891`) vs. `EPHX2` (sEH)

| Field | Value |
| :--- | :--- |
| **Candidate / Task** | `ephx2_BROAD_03891` / `pk_cmax_audit:ephx2_BROAD_03891` |
| **Target** | Soluble epoxide hydrolase (`EPHX2`, UniProt `P34913`, `HYES_HUMAN`, 555 aa; `CHEMBL2409`, 141 PDBs) |
| **Compound & IDs** | Sarafloxacin (`A-56620`, `ABBOTT-57135`); `CHEMBL37858` (base), `CHEMBL542157` (HCl); `DB11491`; CAS `98105-99-8` / `91296-87-6` (HCl) |
| **Structure / Props** | `O=C(O)c1cn(-c2ccc(F)cc2)c2cc(N3CCNCC3)c(F)cc2c1=O` (`XBHBWNFJWIASRO-UHFFFAOYSA-N`); MW `385.37 g/mol`; ALogP `2.38`, PSA `74.57 Å²`, HBD `2`, HBA `5`, RTB `3`, QED `0.72` |
| **Ionization / LogD** | `pKa1 = 6.02`, `pKa2 = 8.59`, `cLogP = 3.66`, `logD7.4 = -1.18` (zwitterion at pH 7.4; `CHEMBL1128492`) |
| **Score / Phase / Verdict** | Consensus `-11.09 kcal/mol`; tag `"Launched"` (vet only); `CHEMBL37858` `max_phase = 2.0`, `oral = false`; **`PK_SAFETY_BLOCK`** *(secondary `PK_LOW_EXPOSURE` at IC50 >= 1 uM & CNS)* |

---

## 1. Executive Verdict & Regulatory Status

Despite the `"Launched"` tag, **sarafloxacin is NOT human-approved** in the US or EU (`openFDA` Drugs@FDA/label queries return `404` — no matching records; `CHEMBL37858` lists `max_phase = 2.0`, zero human indications). It is an aryl-fluoroquinolone (N-1 4-fluorophenyl, C-6 F, C-7 piperazinyl; N-desmethyl analog of difloxacin, `A-56619`) developed by Abbott Laboratories (PMID:3935046; PMID:3087274).

- **US Withdrawal:** Approved for poultry in 1995 and **voluntarily withdrawn April 30, 2001** (`66 FR 21282`, doc `01-10069`; `66 FR 21400`, doc `01-10067`) over FDA concerns regarding fluoroquinolone-resistant *Campylobacter* (PMID:11266291; PMID:21976606).
- **JECFA / EMA:** Evaluated by JECFA (50th meeting, 1998; **WHO Food Additives Series 41, Monograph 919**, `v041je06.htm`), setting a **microbiological ADI of `0–0.3 µg/kg bw/day`** (`21 µg/day`, 70 kg). EMA/CVMP issued veterinary MRL reports (`EMEA/MRL/160/96-FINAL`, `EMEA/MRL/349/98-FINAL`), not human approvals.
- **Verdict Rationale (`PK_SAFETY_BLOCK`):** Chronic geroprotective dosing is barred by FDA fluoroquinolone class boxed warnings amplified in elderly adults (aortic aneurysm/dissection, permanent neuropathy, tendinopathy, mitochondrial/CNS toxicity), `4,762–38,095×` excess over the JECFA ADI, *in vitro* genotoxicity (+S9), extreme ocular melanin accumulation (`113×` plasma), `<4×` to `<1×` margin vs. dog 90-day NOEL (`5 mg/kg/d`), and **zero measured `EPHX2` potency** while picomolar non-antibiotic clinical sEH inhibitors (`EC5026`, `GSK2256294`) exist.

---

## 2. Human Oral Dosing, Pharmacokinetics & ADME

No FDA/EMA human label exists. Human PK derives from JECFA-reviewed Phase I studies (`Granneman, 1985c`, `PPRd/85/213`, `n = 22` healthy males aged 20–39 y; single oral `100–800 mg`, `n = 5–6/group`) and 7-day safety trials (`Tolman, 1986, 1988`: `100–200 mg` BID or `100 mg` q6h).

### Table 1. Human & Key Preclinical PK Parameters

| Parameter | Value / Range | Source & Notes |
| :--- | :--- | :--- |
| **Approved human dose** | **None** (Ph1: 100–800 mg SD; 100–200 mg BID / 100 mg q6h × 7 d) | openFDA `404`; JECFA FAS 41 (`Granneman 1985c`; `Tolman 1986/1988`) |
| **Oral absorption / `%F`** | **27–34%** (100 mg) -> **11–13%** (800 mg); ~3× drop in dose-norm AUC (saturable) | JECFA FAS 41; IV-referenced human `%F` NR |
| **Preclinical `%F`** | Rat `12%` (20 mg/kg; `~4%` at 1000 mg/kg); mouse `34–48%`; rabbit `16%`; dog `58–73%` | JECFA FAS 41 (`Patterson 1985`, `Merits & Bopp 1985a/b`, `Granneman 1985b`) |
| **Food / chelation effect** | **Human food-effect NR.** Class 3-carboxyl-4-keto chelates Ca²⁺/Mg²⁺/Al³⁺/Fe²⁺ | No human label; expected divalent-cation drop |
| **`Tmax` (PO, human)** | **1.5–4 h** (biphasic; terminal phase from ~12 h) | JECFA FAS 41 (`Granneman 1985c`) |
| **`Cmax,total` (100–800 mg)** | `140` / `180` / `240` / `350 ng/mL` = **`363.3–908.2 nM`** | JECFA FAS 41; MW `385.37 g/mol` |
| **Dose-norm `AUC`** | `860` (100), `570` (200), `410` (400), `350 ng·h/mL per mg/kg` (800 mg) | JECFA FAS 41 (`Granneman 1985c`) |
| **Est. `AUC_inf` (mean)** | `~1,136` / `~1,655` / `~2,236` / `~3,603 ng·h/mL` (**`2.95–9.35 µM·h`**) | Derived: `AUC_norm × (Cmax / Cmax_norm)` |
| **Terminal `t1/2` (human)** | **9 h** (100/200 mg), **10 h** (400 mg), **11 h** (800 mg); `R_ac ~1.77×` q12h / `1.23×` q24h | JECFA FAS 41 (`Granneman 1985c`) |
| **Renal clearance (`CL_R`)** | **260–290 mL/min** (active secretion; vs. difloxacin `4.1–5.6 mL/min`) | JECFA FAS 41; PMID:3800345 |
| **Urinary recovery** | Parent `19/14/10/7%`; total `24%` (100 mg) -> `10%` (800 mg) | JECFA FAS 41 (`Granneman 1985c`) |
| **Plasma protein binding** | **Human PPB unpublished.** Surrogate Muscovy duck mean **`39.3%`** (`24.5–56.1%`) | PMID:28183350 (`fu = 0.607`; range `0.439–0.755`) |
| **Metabolism (CYP / UGT)** | Piperazine oxidation -> `3'-oxo-sarafloxacin` (~15% urine, ND plasma), ethylenediamine quinolone (AUC ~6% parent), aminoquinolone (<7% urine). Parent 75–80% of urinary recovery. Quantitative human CYP/UGT phenotyping NR. | JECFA FAS 41; glucuronide major in dog/mouse bile |
| **BBB / CSF / Tissues** | Dog (5–125 mg/kg/d × 1 mo): **`CSF:plasma = 0.20`**. Dog 10 mg/kg 14C: brain `0.4/0.7/0.3` vs plasma `3/3/0.4 µg eq/g` (**`0.13–0.23`** at 2–6 h); liver `14`, kidney `16`, lung `6`, bile `454`, **retina/uvea `15/43/45 µg eq/g`** (`113×` plasma, 24 h) | JECFA FAS 41, Tables 2–3 (`Granneman 1985a`; `Bopp 1985b`) |
| **Comparator: Difloxacin** | 200–600 mg PO human: `Cmax 2.17–6.12 µg/mL` (`5.4–15.3 µM`), `t1/2 = 25.7 h`, `Tmax = 4 h`; minor N-desmethyl/sarafloxacin urine | PMID:3800345; PMID:21108984 |

*Note:* Zwitterionic `logD7.4 = -1.18` limits passive BBB diffusion, aligning with dog `CSF:plasma = 0.20`. Human `fu` is unavailable; Muscovy duck `fu = 0.607` (PMID:28183350) is explicitly flagged as a non-human surrogate with bounds `0.439–0.755`.

---

## 3. Free Concentration Math & `EPHX2` Target-Engagement Audit

Using free-base MW `385.37 g/mol`: `Cmax,tot [nM] = (Cmax [ng/mL] / 385.37) × 1000`; `Cmax,u = Cmax,tot × fu`.

### Table 2. Unbound Plasma & CNS Exposure vs. Assumed `EPHX2` IC50

| Dose (mg) | `Cmax,tot` (ng/mL / nM) | `Cmax,u` (`fu=0.607`) [`0.439–0.755`] | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` | Est. CSF (`0.20×`)¹ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **100** | `140` / `363.3 nM` | **`220.5 nM`** [`159.5–274.3`] | `2.21×` [`1.59–2.74`] | `0.221×` [`0.159–0.274`] | `0.022×` | `44.1 nM` (`72.7` tot) |
| **200** | `180` / `467.1 nM` | **`283.5 nM`** [`205.0–352.6`] | `2.84×` | `0.284×` | `0.028×` | `56.7 nM` (`93.4` tot) |
| **400** | `240` / `622.8 nM` | **`378.0 nM`** [`273.4–470.2`] | `3.78×` | `0.378×` | `0.038×` | `75.6 nM` (`124.6` tot) |
| **800** | `350` / `908.2 nM` | **`551.3 nM`** [`398.7–685.7`] | `5.51×` [`3.99–6.86`] | `0.551×` [`0.399–0.686`] | `0.055×` | `110.3 nM` (`181.6` tot) |

¹*Dog `CSF:plasma = 0.20` × human `Cmax,u` (or × `Cmax,tot`). Projected `Cavg,u,ss` (70 kg): `161 nM` (100 mg q12h), `308 nM` (400 mg q12h), `263 nM` (800 mg QD).*

1. **No Measured `EPHX2` Potency:** ChEMBL holds `373` activities for `CHEMBL37858` (bacterial MICs: *E. coli* `0.05`, *S. aureus* `0.2`, *S. typhimurium* `0.03 µg/mL`) and **`0` records against `CHEMBL2409` (`EPHX2`)**. Docking (`-11.09 kcal/mol`) is unvalidated, whereas clinical sEH inhibitors achieve picomolar potency (`GSK2256294` `IC50 = 27 pM`; `EC5026` `Ki < 50 pM`).
2. **Sub-Micromolar Ceiling:** An 8× dose escalation (`100 -> 800 mg`) yields only **2.5× higher `Cmax,u`** (`221 -> 551 nM`), remaining **`< 0.56×` of `1 µM`** and **`< 0.06×` of `10 µM`**; CNS exposure (`44–110 nM`) falls `9–23×` below `1 µM`.
3. **No Antimicrobial-Free Window:** At `100 mg`, `Cmax,tot = 363 nM` already exceeds *E. coli* `MIC50` (`<80 nM`) by `>4.5×` and *Peptostreptococcus* `MIC50` (`324 nM`), ensuring chronic microbiota selection pressure.

---

## 4. Safety, Toxicology & Chronic Aging Blockers

| Domain | Evidence / Margin vs. `100–800 mg/d` | Citation |
| :--- | :--- | :--- |
| **Regulatory status** | Never human-approved; US poultry NADAs withdrawn 2001 (AMR) | `66 FR 21282`, `66 FR 21400` |
| **Aortic aneurysm / dissection** | FDA FQ warning (2018); cohort **HR `1.66`** (`1.12–2.46`); meta-analysis (53.65M pts) AA **HR `1.84`** (`1.10–2.48`) | PMID:29519881; PMID:36468763 |
| **Peripheral neuropathy** | Disabling, permanent FQ class risk; UK THIN cohort (`1.34M` adults) | PMID:31034074; PMID:25150290 |
| **Tendon / Mitochondrial** | Rupture risk amplified >60 y; neuropsychiatric/mitochondrial toxicity | PMID:12766835; PMID:26955658 |
| **Human Ph1 CNS AEs** | Asthenia (`20%`), dizziness (`15%`), anxiety, nervousness, somnolence | JECFA FAS 41 (`Tolman 1986/1988`) |
| **Microbiome / AMR (`ADI`)** | ADI `0–0.3 µg/kg/d` (`21 µg/d`, 70 kg); `100–800 mg/d` = **`4,762–38,095×` ADI**; `70–89%` unabsorbed | JECFA FAS 41 §4; PMID:11266291 |
| **Dog 90-d NOEL** | **`5 mg/kg/d`** (`350 mg/d`, 70 kg; ↓ globulin); `800 mg/d` = **`2.3×` ABOVE NOEL**; `100 mg/d` = `3.5×` below | JECFA FAS 41 (`Kimura & Tekeli 1985b`) |
| **Genotoxicity** | **Pos. *in vitro*:** CHO/HGPRT (+S9), rat UDS, CHO CA (+S9). **Neg. *in vivo*:** UDS, mouse MN (`<=8000 mg/kg`), 78/104-wk carc. | JECFA FAS 41, Table 7 |
| **Organ / Ocular / Phototox** | Dog arthropathy (`125–300 mg/kg/d`, NOEL `50`); rat tubular nephropathy (52-wk NOEL `61`); **retina/uvea `45 µg eq/g` (24 h, `113×` plasma)**; FQ phototox | JECFA FAS 41, Table 3 & §2.2 |
| **Catalase inhibition** | Static quenching & inhibition of catalase (`CAT`)—counterproductive in aging | PMID:23871971 |

---

## 5. ClinicalTrials.gov & Translational Recommendation

- **Sarafloxacin / `A-56620`:** **`0` ClinicalTrials.gov studies.**
- **Validated Non-Antibiotic `EPHX2` Comparators:**
  - **`GSK2256294`** (`IC50 = 27 pM`, `t1/2 = 25–43 h`, `99.8%` sEH inhibition at 20 mg QD, PMID:26620151): `NCT01762774` (Ph1 healthy/obese smokers), `NCT02006537` (Ph1 **young & elderly**), `NCT02262689` (Ph1), `NCT03318783` (Ph1/2 SAH), `NCT03486223` (Ph2 insulin resistance).
  - **`EC5026` / `BPN-19186`** (`Ki < 50 pM`, `t1/2 = 41.8–59.5 h` QD, +66% `Cmax` fed, PMID:39300734; PMID:33550801): `NCT04228302` (SAD), `NCT04908995` (food effect), `NCT06089837` (MAD), `NCT06438471` (Ph1 SCI pain, recruiting), **`NCT07142044` (Ph1/2 Parkinson's STEP Study, recruiting)**, `NCT07694544` (Ph1 CKD, recruiting).
  - **Other sEH/EPHX2 trials:** `NCT00847899` (Ph2 HTN/IGT), `NCT00654966` (Ph2 HF), `NCT02743468` (lung inflammation), `NCT05575713` (depression).

**Recommendation:** Assign **`PK_SAFETY_BLOCK`** and drop `ephx2_BROAD_03891`. Redirect medicinal-chemistry/repurposing effort to non-antibiotic, picomolar `EPHX2` scaffolds (`EC5026` / `GSK2256294` chemotypes).