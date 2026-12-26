<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02660 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 10 Clinical PK & Cmax Audit — Masitinib (`nlrp3_BROAD_02660`)

**Verdict: `PK_SAFETY_BLOCK`** *(secondary finding: sub-target unbound exposure at `IC50 >= 1 uM` and paradoxical myeloid NLRP3 activation risk)*

---

## 1. Compound Identity, Regulatory Status & Physicochemistry

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Candidate / Target | `nlrp3_BROAD_02660` / Human NLRP3 (`UniProt:Q96P20`, `NLRP3_HUMAN`, 1036 aa) | Task JSON; UniProt |
| INN / Code | Masitinib (`AB1010`); salt: masitinib mesylate | ChEMBL; EMA |
| SMILES | `Cc1ccc(NC(=O)c2ccc(CN3CCN(C)CC3)cc2)cc1Nc1nc(-c2cccnc2)cs1` | Task JSON; `CHEMBL1908391` |
| Database IDs | `CHEMBL1908391` (free base), `CHEMBL5315058` (mesylate); PubChem `CID:10074640` / `CAS:790299-79-5` (free base), `CID:25024769` / `CAS:1048007-93-7` (mesylate) | ChEMBL; PubChem |
| Formula / MW | `C28H30N6OS` / `498.64 g/mol` (PubChem; ChEMBL `498.66 Da`); mesylate `594.75–594.76 g/mol` | PubChem; ChEMBL |
| Physchem (`CHEMBL1908391`) | `ALogP = 5.26` (1 Ro5 violation), `TPSA = 73.39 Å²`, `HBD = 2`, `HBA = 7`, `RB = 7`, `QED = 0.36`, BCS Class IV (pH-dependent solubility) | ChEMBL; EMA EPAR |
| Consensus Dock Score | `-9.505 kcal/mol` (`nlrp3`, computational; no experimental direct NLRP3 binding assay confirmed) | Task JSON |
| **Regulatory Reality Check** | **NOT approved for human use by FDA or EMA.** Pipeline tag `"Launched"` reflects *veterinary* approval only: **Masivet** (EMA, canine mast cell tumors) and **Kinavet-CA1** (FDA conditional approval, expired/halted **Dec 15, 2015**). | EMA; Federal Register |

**Five Consecutive EMA/CHMP Human Refusals:**
1. **Masican** (GIST) — refused 2014 (initial Nov 2013, re-exam Mar 2014)
2. **Masiviera** (pancreatic cancer) — refused 2014 (initial Jan 2014, re-exam May 2014)
3. **Masipro** (systemic mastocytosis, `EMEA/H/C/004159`) — refused 2017 (May/Sep 2017; EC decision Dec 2017)
4. **Alsitek** (ALS) — refused 2018
5. **Masitinib AB Science** (ALS, `EMEA/H/C/005897/0000`) — refused June 2024; confirmed on re-examination **Oct 17, 2024** (GCP/data reliability, unconfirmed efficacy, and severe safety/benefit-risk concerns).

No human FDA/DailyMed prescribing label exists.

---

## 2. Human Clinical Dosing Regimens & ADME / Pharmacokinetic Table

Clinical human dosing uses oral mesylate tablets (100/200 mg strengths), typically weight-adjusted: **3.0–4.5 mg/kg/day** (BID; ~210–315 mg/day for a 70 kg adult) in AD, ALS, and MS; **4.5–6.0 mg/kg/day** in mastocytosis/asthma; and **9–12 mg/kg/day** in oncology (`PMID:19541476`, phase 1 solid tumors 0.7–17.2 mg/kg/day, chronic recommended dose 12 mg/kg/day).

| PK Parameter | Verified Value / Range | Conditions / Notes | Source |
| :--- | :--- | :--- | :--- |
| Oral bioavailability (`%F`) | **Human absolute `%F` not established** in EMA dossiers | Rat/dog preclinical `%F ≈ 65–85%`; human capsule-to-tablet bioequivalence shown | EMA EPAR (`EMEA/H/C/005897`) |
| `tmax` | `1.5–5.0 h` | Relatively slow oral absorption; steady state by Day 4–5 | EMA EPAR |
| Food effect (high-fat meal) | `Cmax +19%`, `AUC_0-inf +23%` | Modest increase; regulators viewed as clinically minor | EMA EPAR |
| Plasma protein binding / `fu` | **~93% bound (`fu = 0.07`)**; 93–94% range across reports | Albumin (~91%), AAG (~74%), γ-globulin (~46%); active metabolite **AB3280** >90% bound. *(Note: secondary snippet citing `fu ~2.1%` evaluated in sensitivity below.)* | EMA `EMEA/H/C/005897` (PR6592-1-CC2099) |
| **200 mg single dose** | `Cmax = 238.8 ng/mL` (`478.9 nM`), `AUC_0-t = 2,557 ng·h/mL` | Healthy volunteers (AB03001); implied `CL/F = 78.2 L/h` | EMA EPAR |
| **200 mg repeated (SS)** | `Cmax = 264.5 ng/mL` (`530.4 nM`), `AUC_0-t = 3,179 ng·h/mL` | Healthy volunteers (AB1010-PIHV03003); implied `CL/F = 62.9 L/h`, `Cavg,u,24h = 18.6 nM` | EMA EPAR |
| **400 mg single dose** | `Cmax = 711.1 ng/mL` (`1,426.1 nM`), `AUC_0-t = 8,244 ng·h/mL` | Healthy volunteers (AB03001); implied `CL/F = 48.5 L/h` | EMA EPAR |
| **400 mg repeated (SS)** | `Cmax = 764.3 ng/mL` (`1,532.8 nM`), `AUC_0-t = 10,000 ng·h/mL` | Healthy volunteers (AB1010-PIHV03003); implied `CL/F = 40.0 L/h`, `AUC_u = 1,403.8 nM·h`, `Cavg,u,24h = 58.5 nM` | EMA EPAR |
| Accumulation & linearity | `~1.5–2.3×` AUC accumulation; **greater-than-proportional** 200→400 mg | `Cmax` rises `2.89×` and `AUC` rises `3.15×` for 2× dose (`CL/F` drops, suggesting metabolic saturation) | EMA EPAR; arithmetic check |
| High-dose oncology range | Total `Cmax ≈ 1,000–1,300 ng/mL` (`2.01–2.61 uM`) | Typical ~400–800 mg/d / 6–12 mg/kg/d ceiling; unachievable safely in healthy aging | EMA EPAR |
| Terminal `t1/2` | **13–17 h** (parent; up to 19 h reported); **15–38 h** (AB3280) | Supports QD/BID dosing | EMA EPAR |
| `Vd/F` & `CL/F` | High `Vd/F` (extensive tissue distribution); `CL/F ≈ 40–84 L/h` | Derived `40.0–78.2 L/h` matches published `42–84 L/h` | EMA EPAR; PubMed |
| Primary metabolism | **CYP3A4** (major), **CYP2C8** (major bioactivation); minor **CYP3A5, CYP2D6, FMO3, UGT** | Major active metabolite **AB3280** (*N*-desmethyl masitinib / M485); **4 reactive iminium cyano adducts** (`MCN510/524/526/538`) | `PMID:36048877`; EMA EPAR |
| Human mass balance (`14C-AB1010`) | **~59% feces, ~10% urine (~69% total recovery)** | `NCT05200169` (200 mg oral solution, n=4). Incomplete recovery linked to **covalent metabolite binding to plasma proteins (albumin)** & prolonged radioactivity `t1/2` | `NCT05200169`; EMA EPAR |
| Transporters & DDI | **Itraconazole** raises `AUC_0-inf` **+43%**; **BCRP** inhibitor (`IC50 = 0.7 uM`), **P-gp** substrate/inhibitor, weak **OATP1B1/1B3** inhibitor; **hOCT1/hOCT2/hMATE1** interaction | Competitive **CYP2C9** (`Ki = 1.0 uM`) & **CYP3A** (`Ki = 1.3 uM`); static models predict DDI with (S)-warfarin & apixaban/rivaroxaban (`AUCR 1.22–1.53`) | EMA `EMEA/H/C/005897`; `PMID:36430667`; `PMID:39218046` |
| BBB / CNS distribution | **Human CSF/brain PK NOT reported.** Rat (30 mg/kg PO): total brain `Cmax = 223.5 ng/mL` (`448.2 nM`) | Note `HED = 30 × (6/37) = 4.86 mg/kg/d` (~341 mg/d). `ALogP 5.26` + P-gp efflux imply low `fu,brain` (unbound brain `Cmax,u,brain` likely << 448 nM; e.g., ~31 nM if `fu,brain ≈ 0.07`). | bioRxiv (`DOI:10.64898/2026.07.02.735783` context); EMA |

---

## 3. Unbound Exposure Arithmetic (`Cmax,u`) & Target-Engagement Ratios

Using free-base **`MW = 498.64 g/mol`** (using ChEMBL `498.66` yields identical `nM` to 0.01%):
- `Cmax,total (nM) = [Cmax,total (ng/mL) / 498.64] × 1000`
- `Cmax,u (nM) = Cmax,total (nM) × fu`

| Human / Preclinical Scenario | Total `Cmax` (ng/mL / nM) | `fu` | `Cmax,u` (ng/mL) | `Cmax,u` (nM / uM) | `Cmax,u / 100 nM` | `Cmax,u / 1 uM` | `Cmax,u / 10 uM` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 200 mg SD (AB03001) | 238.8 / 478.9 | 0.07 | 16.72 | **33.5 nM** (0.0335 uM) | 0.34× | 0.034× | 0.0034× |
| 200 mg SS (PIHV03003) | 264.5 / 530.4 | 0.07 | 18.52 | **37.1 nM** (0.0371 uM) | 0.37× | 0.037× | 0.0037× |
| 400 mg SD (AB03001) | 711.1 / 1,426.1 | 0.07 | 49.78 | **99.8 nM** (0.0998 uM) | 1.00× | 0.100× | 0.0100× |
| **400 mg SS (PIHV03003)** | **764.3 / 1,532.8** | **0.07** | **53.50** | **107.3 nM (0.1073 uM)** | **1.07×** | **0.107×** | **0.0107×** |
| 400 mg SS (sensitivity: 94% bound) | 764.3 / 1,532.8 | 0.06 | 45.86 | **92.0 nM** (0.0920 uM) | 0.92× | 0.092× | 0.0092× |
| 400 mg SS + high-fat meal (+19%) | 909.5 / 1,824.0 | 0.07 | 63.67 | **127.7 nM** (0.1277 uM) | 1.28× | 0.128× | 0.0128× |
| 400 mg SS (conservative `fu = 0.021`) | 764.3 / 1,532.8 | 0.021 | 16.05 | **32.2 nM** (0.0322 uM) | 0.32× | 0.032× | 0.0032× |
| Oncology upper bound (1,000 ng/mL) | 1,000 / 2,005.5 | 0.07 | 70.00 | **140.4 nM** (0.1404 uM) | 1.40× | 0.140× | 0.0140× |
| Oncology upper bound (1,300 ng/mL) | 1,300 / 2,607.1 | 0.07 | 91.00 | **182.5 nM** (0.1825 uM) | 1.82× | 0.182× | 0.0182× |
| Rat total brain (30 mg/kg PO) | 223.5 / 448.2 | *(0.07)*¹ | *(15.65)* | *(~31.4 nM)* | *(0.31×)* | *(0.031×)* | *(0.0031×)* |

¹*Illustrative only assuming `fu,brain ≈ fu,p = 0.07`; actual human and rat `fu,brain` are unmeasured.*

**Exposure Math Takeaway:** Even at `400 mg SS`, peak unbound plasma `Cmax,u` (`107.3 nM`) and average 24 h free exposure (`Cavg,u,24h = 58.5 nM`) only reach **~1.07× peak / 0.59× average** of a hypothetical `100 nM` target, **0.107×** of `1 uM`, and **0.011×** of `10 uM`. Reaching `Cmax,u = 1 uM` (`50%` occupancy at `IC50 = 1 uM`) would require **`Cmax,total = 7,123 ng/mL` (`14.3 uM`)** — **9.3-fold above** `400 mg SS` — which is strictly prohibited by systemic toxicity.

---

## 4. Target-Pharmacology Paradox: Real Kinome vs. NLRP3

- **Zero Direct NLRP3 Inhibition Data in ChEMBL:** Across 792 ChEMBL bioactivities fetched for `CHEMBL1908391`, **0 entries** report direct NLRP3, ASC, caspase-1, or IL-1β inhibition. Masitinib's confirmed potency is against tyrosine kinases:
  - **KIT** (`CHEMBL1936`): `Kd = 8.1 nM` (ChEMBL `CHEMBL1908390`); WT enzymatic `IC50 = 200 ± 40 nM`, cellular `150 ± 80 nM` (`PMID:19789626`) → `400 mg SS` `Cmax,u / KIT IC50 = 0.54×` (`13.2×` vs `Kd`).
  - **CSF-1R**: `IC50 ≈ 90 ± 35 nM` (EMA EPAR / literature) → `400 mg SS` `Cmax,u / CSF-1R IC50 = 1.19×`.
  - **LYN** (`CHEMBL3905`): `Kd = 61 nM` (`LynB IC50 ≈ 510 nM`, `PMID:19789626`); **PDGFR-α/β**: `IC50 = 540 / 800 nM`; **Lck** `Kd = 31 nM`; **Fyn** `Kd = 140 nM`; **ABL1** `Kd = 140 nM`.
- **Direct NLRP3 ACTIVATION Hazard (`PMID:36649377`, *Sci Signal* 2023):** Independent of kinase inhibition, masitinib causes **lysosomal swelling/damage**, cathepsin release, membrane destabilization, cell lysis, and K⁺ efflux in primary human PBMCs and mouse BMDCs, **activating the NLRP3 inflammasome** and IL-1β secretion (*note*: tested at high in vitro concentrations ~60–80 uM, >500× above `Cmax,u`; however, basic-amine cationic lysosomal trapping can accumulate drugs substantially inside lysosomes).
- **Indirect Downstream Attenuation (`PMID:40505885`, *Neurosci Lett* 2025):** At `60 mg/kg/d` PO in acrolein-induced sAD mice (`HED = 4.86 mg/kg/d ≈ 341 mg/d`), masitinib suppressed neuroinflammation and NF-κB/NLRP3/caspase-1 signaling indirectly (likely secondary to mast-cell/microglial kinase blockade). Conversely, in `APPswe/PSEN1dE9` AD mice (`PMID:32623401`), masitinib rescued synapses *without* reducing amyloid-β or neuroinflammation.

---

## 5. Safety Blockers & ClinicalTrials.gov Aging/Inflammation Landscape

### Critical Safety Liabilities (Disqualifying for Chronic Geroprotection)
1. **June 2021 Global Clinical Hold (Ischemic Heart Disease):** AB Science halted enrollment across major trials (`AB15003`, `AB19001`, `AB20001`) with ANSM and global regulators after an **ischemic heart disease (IHD)** signal emerged in controlled unblinded trials.
2. **Neurodegenerative RCT Meta-Analysis (`PMID:38627298`, Hamad & Amer 2024; 5 RCTs in AD/MS/ALS):** Higher **any-grade AEs** (`RR = 1.12`, 95% CI 1.07–1.17, `P < 0.01`; 3 mg/kg/d `RR = 1.13`, 4.5 mg/kg/d `RR = 1.11`), and significantly elevated **severe AEs, non-fatal serious AEs, dose reductions, and permanent discontinuations (all `P ≤ 0.01`)**. Same conclusion flagged in scoping review `PMID:38105307`.
3. **Reactive-Metabolite Hepatotoxicity & Covalent Binding:** `CYP3A4` and `CYP2C8` oxidize masitinib to 4 reactive iminium intermediates (`MCN510/524/526/538`; `PMID:36048877`), linked to cytolytic hepatitis / DILI and consistent with incomplete mass-balance recovery (~69%, `NCT05200169`) from covalent plasma protein binding.
4. **Hematologic & Cutaneous Toxicities:** Dose-limiting **severe neutropenia / agranulocytosis risk**, **hypoalbuminemia**, and **SCARs** (maculopapular rash, SJS/DRESS exclusion criteria & patient safety cards; `PMID:36849969`, EMA EPAR).
5. **Clinically Relevant DDI Burden:** CYP3A4 victim (`+43%` AUC w/ itraconazole), competitive CYP2C9/CYP3A inhibitor (`PMID:39218046`), strong BCRP inhibitor (`IC50 = 0.7 uM`), P-gp substrate/inhibitor, and hOCT1/2/hMATE1 interactions (`PMID:36430667`).

### Selected ClinicalTrials.gov Trials (38 Total Masitinib Studies Verified)

| NCT ID | Indication (Age/Inflammation/PK) | Phase | Status | n | Key Takeaway |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `NCT05200169` | Healthy Volunteers (`14C-AB1010` mass balance) | Early 1 | Completed | 4 | 200 mg oral solution; ~69% recovery (59% feces / 10% urine) |
| `NCT01872598` | Alzheimer's Disease (AB09004) | 3 | Completed | 721 | `PMID:36849969`: ADAS-cog Δ `-2.15` (`p<0.001`) at 4.5 mg/kg/d; 6.0 mg/kg/d inconclusive; rash, neutropenia, hypoalbuminemia |
| `NCT05564169` | Mild Alzheimer's Disease | 3 | Not yet recruiting | 600 | Confirmatory 4.5 mg/kg/d + SoC study |
| `NCT00976118` | Mild–Moderate Alzheimer's Disease | 2 | Completed | 34 | Exploratory early AD signal |
| `NCT02588677` | ALS (AB10015) | 2/3 | Completed | 394 | `PMID:31280619`, `PMID:34457038`; basis for EMA 2024 refusal (`EMEA/H/C/005897`) |
| `NCT03127267` | ALS (AB19001 confirmatory) | 3 | Recruiting | 495 | 4.5 & 6.0 mg/kg/d + riluzole |
| `NCT07174492` | ALS + SoC (est. start 2026) | 3 | Not yet recruiting | 412 | Latest confirmatory ALS design |
| `NCT01433497` | Progressive MS (PPMS/nSPMS) | 3 | Completed | 656 | Innate-immune modulation (c-KIT/CSF-1R) |
| `NCT05441488` | Progressive MS | 3 | **Suspended** | 800 | Study suspended (may restart) |
| `NCT00814073` / `NCT04333108` | Indolent Systemic Mastocytosis | 3 | Completed / Unknown | 135 / 140 | `PMID:28069279`; EMA refused Masipro (2017) |
| `NCT01449162` / `NCT03771040` | Severe / Eosinophilic Asthma | 3 | Completed | 420 / 347 | Chronic mast-cell inflammation trials |
| `NCT01410695` | Refractory Rheumatoid Arthritis | 2/3 | **Terminated** | 324 | Autoimmune/inflammation discontinuation |
| `NCT00789633` / `NCT01694277` | Pancreatic Cancer / GIST | 3 | Completed | 353 / 258 | `PMID:25858497`; EMA refused Masiviera & Masican (2014) |
| `NCT04622865` / `NCT05449444` | COVID-19 (+isoquercetin) / MCAS | 2 | Unknown | 200 / 72 | Antiviral (`PMID:34285133`) & mast-cell studies |

*(No dedicated longevity/healthy-aging prevention trials exist; `PMID:42796561` reviews masitinib alongside direct NLRP3 inhibitors like MCC950/selnoflast/dapansutrile in AD NANT therapeutics.)*

---

## 6. Final Verdict Rationale: **`PK_SAFETY_BLOCK`**

Masitinib cannot be advanced as a chronic NLRP3-targeting geroprotector. Unlike a purely low-exposure hit where dose optimization or formulation could close the PK gap, **dose escalation is strictly blocked by human safety liabilities** — five EMA human refusals, a 2021 global IHD clinical hold, significantly elevated severe/non-fatal serious AEs and discontinuations in neurodegenerative RCTs (`P ≤ 0.01`), CYP3A4/2C8 reactive-metabolite hepatotoxicity with covalent protein binding, SCARs, and neutropenia/agranulocytosis risk. Compounding this safety block, `Cmax,u` (`37.1–107.3 nM` at 200–400 mg SS, `fu = 0.07`) is ~`9.3×` below a `1 uM` direct `IC50`, direct NLRP3 inhibition is unverified in ChEMBL, and masitinib paradoxically **activates** NLRP3 in primary myeloid cells via lysosomal damage (`PMID:36649377`). Deprioritize in favor of bona fide selective NLRP3 inhibitors (e.g., dapansutrile/selnoflast class) with validated direct target engagement and benign chronic safety margins.