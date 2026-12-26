# Tier 1 Primary Audit: Alpelisib (`BROAD_00277`) vs. NLRP3 (`CHEMBL1741208`)

**Compound:** Alpelisib (BYL719, NVP-BYL719; Piqray / Vijoice) | **CAS:** `1217486-61-7` | **ChEMBL:** `CHEMBL2396661` (`max_phase = 4.0`, 1st FDA approval May 24, 2019)  
**Formula / MW:** `C19H22F3N5O2S` / `441.48 g/mol` | **SMILES:** `Cc1nc(NC(=O)N2CCC[C@H]2C(N)=O)sc1-c1ccnc(C(C)(C)C(F)(F)F)c1`  
**Physchem (ChEMBL):** ALogP `3.84` | TPSA `101.21 Å²` | HBD `2` | HBA `5` | RTB `4` | Ro5 violations `0` | QED `0.7528`  
**Docking Summary:** Consensus `-9.367 kcal/mol` (`conf1 = -9.493`, `conf2 = -9.240`; MD **not run**) | `max_tanimoto = 0.2283` | `9` contacts (`3` polar)  
**Audit Verdict:** **`REJECTED_CLINICAL_SAFETY`** | **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)

---

## 1. Executive Summary

Alpelisib is a launched, first-in-class, ATP-competitive **PI3Kα (p110α)-selective inhibitor** (`IC50 = 4.6–5.0 nM` biochemical; `74 nM` cellular) approved for *PIK3CA*-mutated HR+/HER2− breast cancer (**Piqray**, 300 mg QD, FDA May 24, 2019, `NDA 212526`) and *PIK3CA*-related overgrowth spectrum (**Vijoice**, 50–250 mg QD, accelerated approval April 5, 2022). Although it docks into the canonical **MCC950/CRID3 allosteric pocket** of human NLRP3 (`UniProt: Q96P20`; `PDB: 7ALV`), **this repurposing hypothesis fails on all three translational axes**:

1. **Paradoxical NLRP3 activation in human cells:** There are **0** ChEMBL bioactivity records and **0** ClinicalTrials.gov studies linking alpelisib directly to NLRP3. Critically, clinically relevant **100 nM alpelisib** (~0.16× `Cmax,u` at 300 mg QD) under hyperglycemic conditions **increases intracellular NLRP3, MyD88, IL-1β, IL-18, IL-6, TNF-α, and CCL2** in human iPSC-derived cardiomyocytes (`PMID:42074235`, `DOI:10.3390/ijms27083597`).
2. **Insurmountable selectivity inversion:** Any human dose reaching hypothetical NLRP3 binding (`Cmax,u = 103–618 nM` at 50–300 mg QD) exceeds PI3Kα biochemical `IC50` by **22–134×** and cellular `IC50` by **1.4–8.4×**, obliterating insulin-receptor PI3Kα signaling (hyperglycemia, DKA/HHNS) and engaging PI3Kγ/δ at 300 mg QD.
3. **Unacceptable clinical safety & access for aging/geroprotection:** Despite lacking a formal FDA boxed warning (`black_box_warning = 0`), alpelisib carries severe life-threatening Warnings and Precautions—Grade 3/4 hyperglycemia (`36.6%` in SOLAR-1, `PMID:31091374`), DKA/acidosis (`FAERS ROR 7.67`, `PMID:43185871`), SCARs (SJS/TEN/DRESS/EM), anaphylaxis, severe diarrhea/colitis (`6.7%` Gr3), pneumonitis/ILD, embryo-fetal toxicity, and **25.0% permanent AE discontinuation**—plus **bone mass loss** in chronic mouse longevity dosing (`PMID:37118113`) and brand-only specialty pricing (~$19,500–$38,000+/month, no generic, no OTC).

---

## 2. Literature Novelty & Aging/NLRP3 Evidence Audit

Multi-database verification (PubMed, EuropePMC, ChEMBL, ClinicalTrials.gov [`128` alpelisib trials total; **`0`** mentioning NLRP3]) clarifies three distinct bodies of evidence:

- **Direct NLRP3 binding:** **None reported.** ChEMBL holds `0` rows for `CHEMBL2396661` vs `CHEMBL1741208` (out of `383` alpelisib records and `1,334` NLRP3 `IC50` rows).
- **Direct human-cell pro-inflammasome liability (`PMID:42074235`, 2026, *Int J Mol Sci*, `PMC13116710`, `DOI:10.3390/ijms27083597`):** Human iPSC-CMs under hyperglycemia (25 mM glucose) treated with **alpelisib (100 nM)** ± fulvestrant (100 nM) suffered decreased viability, mitochondrial depolarization, lipid peroxidation (MDA/4-HNE), caspase-3 apoptosis, troponin I/H-FABP release, and **activation of NLRP3/MyD88 inflammasome signaling** with elevated IL-1β, IL-18, IL-6, TNF-α, and CCL2 (rescued by dapagliflozin 1 µM).
- **Indirect upstream anti-inflammatory effect (`PMID:37608890`, Shaker et al., 2023, *Front Pharmacol*, `DOI:10.3389/fphar.2023.1212771`; corrigendum `PMID:37745058`, `DOI:10.3389/fphar.2023.1281416`):** Oral alpelisib (5 and 10 mg/kg) 2 h before APAP overdose (500 mg/kg i.p.) in mice lowered serum TNF-α, IL-1β, IL-6, GM-CSF, and hepatic necroinflammation via upstream **PI3Kα/ERK/JNK/STAT3/GSK-3β/NF-κB** dampening of TLR4/9 sterile inflammation—**not** direct NLRP3 binding.
- **Longevity/aging paradox (`PMID:37118113`, Hedges et al., 2023, *Nat Aging*, `DOI:10.1038/s43587-022-00349-y`):** Dietary alpelisib (`300 mg/kg` chow from 12 months of age) extended median and maximal lifespan (~10%, stronger in females) and improved grip strength/balance in mice via IR/IGF1R–PI3K p110α suppression, **but caused bone mass loss and mild hyperglycemia**; authors explicitly cautioned against human translation. (Note: no NLRP3-specific mechanism was established.)

Relevant active/completed clinical trials contextualize toxicity management rather than NLRP3 targeting: `NCT02437318` (SOLAR-1 Ph3), `NCT01219699` (FIH Ph1a), `NCT04285723` (EPIK-P1 PROS), `NCT04300790` (Ph2 metformin to prevent alpelisib hyperglycemia, completed), `NCT04544189` (Ph2), `NCT05501886` (Ph3 gedatolisib comparator), `NCT05625087` (terminated), `NCT05472220` (withdrawn), and `NCT06739395` (recruiting).

---

## 3. ChEMBL Pharmacology, Target Selectivity & Structural Assessment

| Target (ChEMBL ID) | Assay / Readout | Potency (`nM`) | `Cmax,u` (300 mg QD, `618 nM`) / Potency | Source / Citation |
| :--- | :--- | :--- | :--- | :--- |
| **PI3Kα / p110α** (`CHEMBL4005`) | Recombinant KinaseGlo | `IC50 = 4.6` | **134.3×** | `CHEMBL3860068` (`PMID:27644332`) |
| **PI3Kα / p110α** (`CHEMBL4005`) | Biochemical luminescence | `IC50 = 5.0` | **123.6×** | `CHEMBL2396607` (`PMID:23726034`) |
| **PI3Kα / p110α** (`CHEMBL4005`) | Cellular pAkt-Ser473 (Rat1) | `IC50 = 74.0` | **8.35×** | `CHEMBL2396607` / `CHEMBL3608239` |
| **PI3Kγ / p110γ** (`CHEMBL3267`) | TR-FRET (PIP2:PS) | `IC50 = 250` | **2.47×** | `CHEMBL2396607` (`PMID:23726034`) |
| **PI3Kδ / p110δ** (`CHEMBL3130`) | TR-FRET / Cellular pAkt | `IC50 = 290` / `1,200` | **2.13×** / **0.51×** | `CHEMBL2396607` (`PMID:23726034`) |
| **PI3Kβ / p110β** (`CHEMBL3145`) | Biochem / Cellular pAkt | `IC50 = 1,200` / `2,200` | **0.51×** / **0.28×** | `CHEMBL2396607` (`PMID:23726034`) |
| **GAK** (`CHEMBL4355`) | Kinobeads competition | `Kd = 4,968` | **0.12×** | `CHEMBL3991601` (`PMID:29191878`) |
| **mTOR / ATR / DNA-PK / VPS34** | Biochemical panel | `IC50 > 9,100` | `<0.07×` | `CHEMBL2396607` (`PMID:23726034`) |
| **ATM / CYP3A4** | Cell / enzyme panel | `IC50 > 10,000` | `<0.06×` | `CHEMBL2396607` (`PMID:23726034`) |
| **hERG** (`CHEMBL240`) | In vitro patch-clamp | `IC50 = 9,400` | **Margin 15.2×** (EMA: `13.4×`) | EMA EPAR (Piqray) |
| **NLRP3** (`CHEMBL1741208`) | Experimental | **No data (0 rows)** | N/A | ChEMBL |
| **NLRP3** (`CHEMBL1741208`) | Raw Vina-like consensus (`-9.367 kcal/mol`) | Implied `Kd ≈ 136` (110–169)* | **4.54×** *(uncalibrated)* | Docking (`298.15 K`) |

*Reference NLRP3 inhibitors in ChEMBL:* CRID3/MCC950 (`CHEMBL3183703`, `IC50 = 5.0–8.1 nM`, human MDM/THP-1), dapansutrile (`CHEMBL3989943`, `max_phase 2.0`, `IC50 = 1,000 nM`), CY-09 (`CHEMBL488823`, `IC50 = 2,400 nM`, BMDM).  
*\*Empirical rigid-docking energies omit water reorganization, conformational entropy, and induced-fit penalties; actual `Kd` often differs by 1–2 orders of magnitude.*

**Structural/SAR commentary:** Reported contacts map cleanly onto the **NLRP3 NACHT–HD2–trLRR allosteric pocket** (`PDB: 7ALV`, `2.835 Å`; `UniProt: Q96P20`), including Walker A (`GLY226`, `ALA227`, `ALA228`; ATP motif `226–234`), `PRO352`, `PHE410`, `ILE411`, `PHE575`, `ARG578`, `MET661`, and `ASP662`. Alpelisib's **2-aminothiazole urea** can geometrically satisfy neutral H-bonds with `ALA228`/`ARG578` in rigid docking, explaining the favorable score, but it **lacks the acidic sulfonylurea anion** that anchors MCC950/CRID3 to `ARG578` (consistent with `max_tanimoto = 0.2283`). Critically, the **aminothiazole–pyridine hinge motif** directly locks into the PI3Kα ATP site (`PMID:23726034`, `PMID:24608574`, `PMID:38373112`), leaving zero selectivity margin over PI3Kα.

---

## 4. Human Oral Pharmacokinetics & Free-Concentration Analysis

| PK Parameter | Verified Human Value | Source / Notes |
| :--- | :--- | :--- |
| **Approved regimens (fed)** | **300 mg QD** (Piqray); **50–250 mg QD** (Vijoice) | FDA Piqray / Vijoice labels |
| **Oral bioavailability (`%F`)** | **Not experimentally determined IV in humans**; PBPK est. `~68.7%` fasted, `>99%` fed (300 mg) | `NDA 212526` / EMA EPAR / TGA; `[14C]` ADME `>50%` absorbed (`PMID:26254025`) |
| **Food effect** | High-fat meal: **AUC `1.7×`**, **`Cmax` `1.8×`** (must take with food) | FDA Piqray label (`Tmax = 2–4 h`) |
| **Acid-reducing agents** | Ranitidine lowers exposure (pH-dependent solubility) | EMA EPAR |
| **Plasma protein binding / `fu`** | **89% bound** (`fu = 0.11`, conc.-independent); B:P `~1.03` | FDA Piqray label |
| **Clearance (`CL/F`) & `Vd/F`** | `9.2 L/h` (`21% CV`); `Vd = 114 L` (fed) | FDA PopPK |
| **Elimination `t1/2`** | **`8–9 h`** (PopPK fed); `7.6 h` at 400 mg (`PMID:29401002`); `13.7 h` `[14C]` (`PMID:26254025`) | Steady state in `3 days`; accum. `1.3–1.5×` |
| **Metabolism & excretion** | Primary: **chemical/enzymatic amide hydrolysis → BZG791 (M4)** (inactive). Minor: **CYP3A4** oxidation & **UGT1A9** glucuronidation (~15% combined). Mass balance `94.5%`: **`81%` feces** (`36–38%` parent, `32–40%` M4), **`14%` urine** (`2%` parent, `7.1%` M4) | FDA label; `PMID:26254025` (400 mg `[14C]`, `n=4`) |
| **Transporters & DDI** | **P-gp & BCRP substrate**; weak/time-dep. CYP3A4 inh. & inducer of CYP2B6/2C9/3A4 in vitro; clinical DDI minor for midazolam/warfarin/everolimus, avoid strong CYP3A4 inducers & caution with **BCRP inhibitors** | FDA label; EMA EPAR |
| **CNS / BBB penetration** | **Poor** (P-gp/BCRP efflux restricts parent & BZG791; exact human `Kp,uu` not published in label) | Regulatory / `SOLAR-1` exclusion of active CNS mets |

**Dose-proportional steady-state free-concentration scaling** (FDA `300 mg QD fed`: `Cmax = 2,480 ng/mL`, `AUCss = 33,224 ng·h/mL`, `Cave = 1,384.3 ng/mL`; `fu = 0.11`, `MW = 441.48 g/mol`; approximately dose-proportional `30–450 mg`):

| Dose (QD fed) | `Cmax,total` (`ng/mL` / `µM`) | **`Cmax,u` (`nM`)** | `Cmax,u / PI3Kα (4.6 nM)` | `Cmax,u / Cell PI3Kα (74 nM)` | `Cmax,u / Docked Kd (136 nM)*` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **300 mg** (Piqray, measured) | `2,480` / `5.617` | **`617.9`** | **134.3×** | **8.35×** | `4.54×` |
| **250 mg** (Vijoice adult, scaled) | `2,067` / `4.681` | **`514.9`** | **111.9×** | **6.96×** | `3.79×` |
| **125 mg** (Vijoice peds, scaled) | `1,033` / `2.341` | **`257.5`** | **56.0×** | **3.48×** | `1.89×` |
| **50 mg** (Vijoice min, scaled) | `413` / `0.936` | **`103.0`** | **22.4×** | **1.39×** | `0.76×` |

*Note:* At 300 mg QD, **`Cave,u = 344.9 nM`** (`75×` PI3Kα biochem `IC50`). EMA EPAR cites a slightly higher `Cmax,u ≈ 702.2 nM` (yielding a `13.4×` hERG margin vs `IC50 = 9.4 µM`; FDA-scaled margin = `15.2×`). No reformulation (liposome/phytosome) can fix this liability because oral absorption is already high and the failure is **mechanistic PI3Kα on-target toxicity**, not bioavailability.

---

## 5. Clinical Safety, Pharmacovigilance & Regimen Fit

| Safety Domain | Verified Findings & Quantitative Rates | Citation / Regulatory Status |
| :--- | :--- | :--- |
| **Boxed Warning** | None (`black_box_warning = 0`) | FDA Piqray/Vijoice; ChEMBL |
| **Hyperglycemia / DKA / HHNS** | SOLAR-1: **`63.7%` all-grade, `36.6%` Gr3/4** (vs `0.7%` placebo); `6.3%` discont. Post-mkt FAERS acidosis/DKA: **`162` reports, ROR `7.67` (`6.52–8.96`)**. Broad glucose AEs: **`34.4%` of `7,717` reports** (vs `18.3%` capivasertib, ROR `2.336`). EPIK-P1 (PROS): `~12%` Gr1–2 | `PMID:31091374`; `PMID:43185871`; `PMID:43036430`; `PMID:37624421` |
| **Cutaneous (SCARs)** | Rash **`35.6%` all-grade, `9.9%` Gr3/4** (vs `0.3%` placebo). **SJS, TEN, EM, DRESS** warnings; contraindicated with prior SJS/TEN/EM | FDA label; `PMID:31091374` |
| **GI / Hepatic / Pancreatic** | Diarrhea **`57.7%` all-grade, `6.7%` Gr3** (dehydration/AKI risk); stomatitis `16%` (PROS); colitis warning. ALT/AST, lipase elevations & acute pancreatitis require monitoring | FDA label; `PMID:31091374`; `PMID:37624421` |
| **Pulmonary / Hypersensitivity** | **Pneumonitis / ILD** (permanent discont. if confirmed); severe hypersensitivity / anaphylaxis | FDA label (`Warnings & Precautions`) |
| **Cardiac (`hERG` / QTc)** | `hERG IC50 = 9.4 µM` (`13.4–15.2×` `Cmax,u`); **no clinically significant QTcF prolongation**. However, indirect cardiomyocyte injury/NLRP3 activation observed at `100 nM` in hyperglycemic hiPSC-CMs | EMA EPAR; `PMID:42074235` |
| **Bone / Metabolic Aging** | **Reduced bone mass** & mild hyperglycemia in chronic middle-aged mice (`300 mg/kg` diet) | `PMID:37118113` |
| **Repro / Carcinogenicity** | **Embryo-fetal toxicity** (contraception required). **Carcinogenicity NOT evaluated** (ICH S9 oncology waiver — critical gap for healthy aging!) | FDA Piqray label |
| **Discontinuations / Tolerability** | **`25.0%` permanent AE discontinuation** (SOLAR-1 vs `4.2%` placebo). Real-world PROS (`n=114`): AEs in `56.1%` | `PMID:31091374`; `PMID:42121892` |

**Regimen Classification: `REJECTED_CLINICAL_SAFETY`.** Unsuitable for chronic daily dosing (hyperglycemia/DKA, bone loss, SCARs, GI/hepatic monitoring, lack of carcinogenicity data) *and* unsuitable for intermittent pulse dosing (short `t1/2` of `8–9 h` prevents sustained NLRP3 coverage, whereas idiosyncratic SJS/DRESS/anaphylaxis and acute PI3Kα-driven insulin spikes persist at every bioactive pulse).

---

## 6. Commercial, Regulatory & Lab Access

- **CAS:** `1217486-61-7` | **Generic / OTC status:** **Prescription-only specialty drug; NO FDA-approved generic and NO OTC availability.**
- **Brand pricing (US retail/WAC):** **Piqray** `>$19,500` per 28-day supply; **Vijoice** `~$34,000–$38,000+` per month (unviable vs cheap generics or dedicated NLRP3 inhibitors).
- **Research reagents:** Available from **MedChemExpress (`HY-15244`)**, **Selleckchem (`S2814`)**, and **Sigma-Aldrich** (`AMBH303C46DC`) strictly for assay/counter-screen use.

---

## 7. Actionable Conclusion

Do **not** advance alpelisib (`BROAD_00277`) to MD, wet-lab NLRP3 repurposing, or geroprotection trials. If pursuing structural follow-up, only consider it as a **negative control** against PI3Kα-driven dysglycemia/inflammasome crosstalk, and prioritize direct, selective, non-kinase NLRP3 scaffolds (e.g., `CHEMBL3183703` / CRID3-like or `CHEMBL3989943` / dapansutrile analogs).