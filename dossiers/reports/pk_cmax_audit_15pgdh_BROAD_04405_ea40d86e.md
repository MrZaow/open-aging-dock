<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04405 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Toceranib (`CHEMBL13608`, `SU11654`, Palladia; MW `396.47 g/mol`, `max_phase = 2.0`, `oral = False` in ChEMBL, `black_box_warning = 0`, `withdrawn_flag = False`) is a sunitinib-like indolinone multi-receptor tyrosine kinase inhibitor **licensed strictly for veterinary oncology** (canine mast cell tumors; `PMID:23331696`, `PMID:20444041`). It has **no human FDA label** (OpenFDA 404) and **zero human clinical PK studies**. In beagle dogs (`PMID:20444041`), standard oral dosing is **3.25 mg/kg every other day** (or `2.5–2.75 mg/kg` EOD clinically; `PMID:28799187`, `PMID:33944682`) with canine oral bioavailability **`%F = 76.9%`**, unaffected by food, and 92% fecal excretion via enterohepatic recirculation (`PMID:20444040`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
No human `Cmax` or `fu` exists. In dogs receiving a single oral `3.25 mg/kg` dose (`PMID:20444041`), mean plasma **`Cmax` ranged from `68.6 to 112 ng/mL`** (`Tmax = 5.3–9.3 h`, `t1/2 = 31 h`, `CL = 1.45 L/kg/h`, `Vd = 29.7 L/kg`). At `MW = 396.47 g/mol`, canine total `Cmax` equals **173–283 nM**. Canine plasma protein binding is **90.8–92.8%** (`fu = 0.072–0.092`; `PMID:20444040`), giving a **canine unbound `Cmax` of only 12.5–26.0 nM**. While this covers primary RTK targets in ChEMBL—**PDGFR-beta (`CHEMBL1913`, `IC50 = 1.0 nM`, `pChEMBL = 9.00`)**, **PDGFR (`CHEMBL2096980`, `IC50 = 100 nM`)**, and **VEGFR2 (`CHEMBL279`, `IC50 = 60 nM`, `pChEMBL = 7.22`)**—`12.5–26.0 nM` unbound exposure cannot engage an unvalidated **`MARGINAL_BINDER`** (`-9.791 kcal/mol`, `3.226 A` MD RMSD) on human 15-PGDH (0 ChEMBL records).

### BBB Penetration & Tissue Distribution
With `MW = 396.47 Da`, `ALogP = 3.09`, and `PSA = 77.23 A^2`, `[14C]`-toceranib in dogs distributed mainly to bile, liver, lymph nodes, colon, adrenals, bone marrow, kidney, lung, and skin (`PMID:20444040`), with no verified human or canine CNS/CSF PK data.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov returns `1` false-positive hit (`NCT04995276`, *"PostmenopausAL heaLth And DIseAse (PALLADIA) Study"*, an observational menopause acronym unrelated to toceranib), confirming **0 human interventional trials**. Veterinary oncology cohorts document **GI toxicity in 54% of dogs** (diarrhea, hyporexia; `PMID:31069932`, `PMID:38622074`), **dose-limiting neutropenia** (`PMID:28799187`), and **thyroid function interference** (`PMID:37498128`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Toceranib lacks human approval, human clinical trials, and human PK data; even at veterinary MTD (`3.25 mg/kg`), unbound `Cmax` (`12.5–26.0 nM`) is restricted to `1–60 nM` RTK inhibition and cannot engage `MARGINAL_BINDER` 15-PGDH.