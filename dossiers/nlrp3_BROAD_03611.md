# Tier 1 Primary Audit Dossier — PRT062607 (`BROAD_03611`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen & Safety Classification:** Conditional **`INTERMITTENT_PULSE_ONLY`** (NOT a **`CHRONIC_DAILY_CANDIDATE`** for aging/NLRP3; approaches **`REJECTED_CLINICAL_SAFETY`** if escalated toward putative direct NLRP3 exposures or dosed chronically without de-risking mitophagy, cytotoxicity, and immune-suppression liabilities).
- **Bottom Line:** PRT062607 (P505-15, BIIB057) is an **investigational, potent, ATP-competitive SYK inhibitor** (`IC50 = 1.0 nM`; `CHEMBL2177736` / `CHEMBL3545138`) with **zero experimental evidence of direct NLRP3 binding** (`0` records vs. `CHEMBL1741208` / UniProt `Q96P20`). Although docking places 9/10 contacts inside the canonical `7ALV` (`PMID:34687713`) NACHT pocket (`consensus_kcal = -9.315 kcal/mol`, `md_verdict = STABLE_BINDER`, `md_interaction_kcal = -22.24 kcal/mol`), the scaffold lacks the anionic sulfonylurea anchor of MCC950/RM5, and cellular NLRP3 readouts are thoroughly confounded by 1 nM SYK inhibition upstream of ASC phosphorylation (`PMID:24185614`). Phase 1 human oral dosing (up to 400 mg single / 110 mg QD × 10 d; `PMID:27406873`) was well tolerated with no SAEs or ECG trends, but Biogen withdrew Phase 2 RA study `NCT01652937` at `n = 0`. Poor BBB penetration (`Kp = 0.08`), unmeasured human `%F`/ADME/chronic toxicity, long half-life (`65–75 h`), hERG (`8.6–10 µM`), HepG2 cytotoxicity (`3.3 µM`), bone-marrow suppression (`5.85 µM`), and **human PINK1 mitophagy-kinase inhibition (`0.5–3 µM`, `PMID:38565869`)** preclude direct chronic anti-aging repurposing.

---

## 2. Compound Identity, Physicochemistry & Structural Novelty

| Attribute | Verified Value | Source / Identifier |
| :--- | :--- | :--- |
| Primary names | PRT062607, P505-15, BIIB057, PRT-2607, UNC10302682A | PubChem / ChEMBL / `PMID:35434254` |
| Free base IDs | CID `44462758`, CAS `1370261-96-3` (alt. `1194954-52-3`), `CHEMBL2177736`, UNII `K9C42672RH`, NSC `776786` | PubChem / ChEMBL |
| Clinical / salt IDs | Clinical record `CHEMBL3545138` (`phase 1.0`); HCl salt CID `56948527`, CAS `1370261-97-4`, `CHEMBL5306334` (MW `429.92`); acetate salt CID `56948400` (`C21H27N9O3`, MW `453.5`) | PubChem / ChEMBL / `PMID:22040680` |
| InChIKey (free base) | `TXGKRVFSSHPBAJ-JKSUJKDBSA-N` | PubChem / ChEMBL |
| Formula / MW | `C19H23N9O` / `393.45 Da` (free base) | ChEMBL `CHEMBL2177736` |
| Stereochemistry / PDB | `cis-(1R,2S)-2-aminocyclohexyl` diamino-pyrimidine-5-carboxamide; PDB ligand **`3YT`** (`4RX9` SYK, `5UT2` JAK2 JH2, `8UCT` TcPINK1, `8X5K` SYK) | RCSB PDB / `PMID:38565869` |
| Physchem descriptors | `ALogP 1.58` (ChEMBL), `XLogP 2.2` (PubChem), `TPSA 149.66 Å²`, `HBD 4`, `HBA 9` (ChEMBL) / `8` (PubChem), `RTB 6`, `Ro5 = 0`, `QED 0.4929` | ChEMBL / PubChem |
| NLRP3 structural novelty | `max_tanimoto = 0.1889` vs. known NLRP3 ligands; distinct basic hinge-binding kinase chemotype vs. anionic diarylsulfonylureas (e.g., MCC950 `CHEMBL5399888`, THP-1 `IC50 = 8.1 nM`) | Task JSON / ChEMBL |

**Docking vs. Co-Crystal Pocket Audit (`7ALV`, `PMID:34687713`):** In the 2.835 Å human NLRP3 NACHT crystal structure bound to sulfonylurea `RM5` (`C20H27ClN2O5S`, an MCC950/CRID3 analog), 20 Chain A residues lie within `4.5 Å` of `RM5`. **9 of 10** docked PRT062607 contacts (`ALA227, ALA228, ARG578, GLU629, ILE411, MET408, MET661, PHE575, THR439`) overlap directly with this canonical allosteric pocket (Walker A `ALA227/228` + HD1/HD2/NBD cleft), and `ASP662` abuts `MET661`. Crucially, however, `RM5`/MCC950 anchors `ARG578` and the Walker A dipole via an **acidic sulfonylurea**, whereas PRT062607 carries a **basic primary amine** (protonated at pH 7.4) with **no anionic warhead**, reducing confidence in the raw docking score (`consensus = -9.315 kcal/mol`, Boltzmann `Kd ≈ 149 nM` at 298 K / `273 nM` at 310 K; typical `±2 kcal/mol` error spans `~5 nM–8 µM`). *Note:* `conf1 = -9.046`, `conf2 = -9.584 kcal/mol`, MD `RMSD = 2.621 Å` (13 contacts, 3 polar).

---

## 3. Literature Novelty & Direct-vs.-Indirect NLRP3 Modulation
- **Direct NLRP3 engagement (`CHEMBL1741208`):** **None.** `0` bioactivity entries in ChEMBL across `CHEMBL2177736`, `CHEMBL5306334`, and `CHEMBL3545138`. EuropePMC queries (`PRT062607` / `P505-15` / `BIIB057` + `NLRP3` + `binding`/`ATPase`/`NACHT`/`SPR`/`CETSA`/`MCC950`) yielded **0 direct-binding papers** (`0` hits paired with `MCC950`).
- **Indirect pathway confounding (EXTENSIVE):** SYK is a well-established **upstream regulator of NLRP3/ASC inflammasome activation**. Hara et al. (*Nat Immunol* 2013; `PMID:24185614`) proved SYK/JNK signaling is required for **ASC Tyr144 phosphorylation** and ASC speck assembly in NLRP3 and AIM2 inflammasomes (without disrupting NLRP3–ASC binding). Consistent with upstream SYK modulation, EuropePMC returns 18–29 papers co-mentioning PRT062607/P505-15 with NLRP3/inflammasome/IL-1β, including sepsis-induced cardiac dysfunction/MOF (`PMID:39559354`, 15 mg/kg i.p. in CLP mice), liver fibrosis (`PMID:37506139`), IgG/FcγRI neuropathic pain (`PMID:36727833`), DC β-glucan IL-1β (`PMID:31509298`, 10 µM), and microglia-mediated neuronal loss (`PMID:37009452`, 10 µM). **Implication:** Cellular IL-1β/pyroptosis suppression cannot prove direct NLRP3 binding unless reproduced in `SYK`-KO cells or purified NLRP3 ATPase/SPR assays.
- **Alzheimer's / aging note:** In the TREAT-AD Informer Set (`PMID:35434254` / `PMC9005681`), P505-15 reduced p-tau and t-tau in human iPSC-derived neurons (no p-tau:t-tau ratio change) and did not alter Aβ40/Aβ42.

---

## 4. ChEMBL Pharmacology, Selectivity & Off-Target Profile

| Target / Assay | ChEMBL / PDB / Ref | Potency / Result | Ratio vs. SYK (1 nM) | Aging / Safety Relevance |
| :--- | :--- | :--- | :--- | :--- |
| **SYK** (biochemical) | `CHEMBL2599`, `4RX9`, `PMID:23151054` | `IC50 = 1.0–13 nM` (1 nM Millipore/33P) | `1×` | Primary target; full BCR/FcR suppression |
| **SYK** (human whole blood) | `PMID:27406873`, `PMID:24726806` | CD63 `205 nM`; CD69 `324 nM`; CD14+ pSLP76 `952 nM` | `205–952×` | Total plasma PD potency |
| **NLRP3** (direct) | `CHEMBL1741208` | **No data** (docking est. `~149–273 nM`) | Unverified | Unvalidated; MCC950 ref `8.1 nM` |
| **ZAP-70** / **MLK1 (MAP3K9)** | `CHEMBL2803` / `CHEMBL2872` | `IC50 = 60–68 nM` (Jurkat `1.8 µM`) / `60 nM` | `60×` | T-cell / infection risk; JNK-axis overlap |
| **FGR** / **PKCα** / **YES** | `CHEMBL4454` / `299` / `2073` | `IC50 = 81 nM` / `90 nM` / `123 nM` | `81–123×` | Src-family & PKC polypharmacology |
| **FLT3** / **PAK5** / **LYN** | `CHEMBL1974` / `4524` / `3905` | `IC50 = 139 nM` / `166 nM` / `199–238 nM` | `139–238×` | Hematopoietic / signaling off-targets |
| **SRC** / **LCK** / **JAK2** | `CHEMBL267` / `258` / `2971`, `5UT2` | `IC50 = 244 nM` / `300 nM` / `1,750 nM` | `244–1,750×` | JAK2 JH2 pseudokinase binder (`5UT2`) |
| **PINK1** (human & TcPINK1) | `8UCT`, `PMID:38565869` | **`IC50 = 0.5–3.0 µM`** (HeLa / DA neurons) | `500–3,000×` | **Anti-longevity:** impairs mitophagy/Parkin; PD risk |
| **FAM134B/C ER-phagy** | `CHEMBL5724696` (HCl) | **18.4–34.0% suppression @ 1 µM** (U2OS) | — | **Anti-longevity:** blunts selective ER-phagy |
| **GPCR / Monoamine transporters** | `PMID:35434254` (`PMC9005681`) | `Ki`: NET `1.0`, H1 `1.2`, 5-HT3 `1.9`, DAT `2.1`, σ2 `3.0`, 5-HT1D `3.3`, α1A `5.1`, 5-HT2A/2C `7.2 µM` | `1,000–7,200×` | Scaffold-specific (absent in entospletinib) |
| **hERG (KCNH2)** | `CHEMBL240`, `PMID:23350847`, `24726806`, `25633741` | `IC50 = 8.6 µM` (Q-patch), `9.1 µM`, `10 µM` manual (`42%` @ 10, `72%` @ 30 µM) | `8,600–10,000×` | QT risk if escalated / PPB underestimated |
| **CYP3A4** | `CHEMBL340`, `PMID:23350847` | `IC50 > 25 µM` | `>25,000×` | Low direct CYP3A4 inhibition; other CYPs unverified |
| **HepG2 / Mouse BM / Myeloma** | `CHEMBL5303711` / `3414433` / `5715952` | HepG2 **`3.3 µM`**; BM **`5.85 µM`**; myeloma `2.3–3.6 µM` | `2,300–5,850×` | Cytotoxicity/myelosuppression risk; Ramos `223 nM` |
| **EUbOPEN IncuCyte** | `CHEMBL5724709` | Growth rate: HEK293T `-0.46/-0.18`; U2OS `-0.30/0.09`; fibroblast `0.61/1.0` | — | Cytostatic/cytotoxic signal in dividing cells |

---

## 5. Human Oral PK, Delivery Limits & Free-Concentration Math
Human first-in-human SAD (3–400 mg oral suspension, `n = 6` active/cohort ≥30 mg) and MAD (11–110 mg QD gelatin capsules × 10 d, `n = 6` active/cohort) data are published in `PMID:27406873` (`PMC5248591`):

- **ADME & Delivery Gaps:** Human **absolute oral bioavailability (`%F`) is NOT reported**; no mass-balance, CYP/UGT/SULT phenotyping, or clinical DDI data exist. Aqueous solubility is poor (`<1.0 µg/mL` free base, lyophilized assay, `CHEMBL2176924`/`CHEMBL2346624`), favoring salt formulations (acetate/HCl). **Efflux discrepancy:** `PMC5248591` notes supra-dose-proportional PK up to ~100–110 mg attributed to *saturable P-gp gut efflux* (dose-proportional ≥200 mg), whereas `CHEMBL2346624` (`PMID:23350847`) records Caco-2 `ER = 0.4`. Human liver microsomal `CLint = 3.0 mL/(min·kg)` (low; rat `10.0`). Renal excretion is minor (`fe0–24 = 3.3–6.3%`, `CLr = 0.2 mL/(min·kg)` ≈ GFR × `fu`), implying predominantly **non-renal/hepatic-biliary clearance**.
- **Human Plasma Protein Binding (`fu`) Range:** Portola clinical paper reports **`93.5%` bound (`fu = 0.065`, `PMC5248591`)**; AstraZeneca equilibrium dialysis reports `91.82%` human/rat (`fu = 0.0818`, `CHEMBL3301361`; guinea pig `89.91%`); JMC 2013 reports **`98.6%` (`fu = 0.014`, `CHEMBL2346624`)**. This **5.8-fold span** directly governs exposure-margin estimates.
- **Poor CNS/BBB Penetration (`PMID:35434254` / `PMC9005681`):** Mouse **brain:plasma ratio at 1 h (10 mg/kg IV) = `0.08`**; CNS MPO `2.5`; StarDrop `LogBB −0.7396`; ADMET Predictor `LogBB −0.237` (consistent with `TPSA = 149.66 Å²`, `HBD = 4`, and putative P-gp efflux). *Auditor unit caveat:* Table 2 of `PMC9005681` lists mouse IV 3 mg/kg `t1/2 = 1.64 h`, `CL = 49.7 mL/min/kg`, `Vss = 6.26 L/kg`, `Cmax = "595 µM"`, `AUClast = "831 h·µM"` — mass-balance (`Dose/CL = 1,006 ng·h/mL`) indicates those units are likely **ng/mL and h·ng/mL** (`~1.51 µM` and `2.11 µM·h`).

| Human Oral Regimen (`PMID:27406873`) | `Cmax,tot` (ng/mL; nM) | `AUC` (ng·h/mL) | `t1/2` (h) / `tmax` (h) | `Cmax,u` (nM) at `fu=0.065` *(range `0.014–0.082`)* | Margin `hERG (8.6 µM) / Cmax,u` | Margin `HepG2 (3.3 µM) / Cmax,u` | `Cmax,u / SYK (1 nM)` | `Cmax,u / Docking Kd (149–273 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **66 mg QD (MAD D10)** | `317; 806` | `4,630` (`0–24`) | `61.3` / `4.0` | **`52.4`** *(11.3–65.9)* | `164×` | `63×` | **`52×`** | `0.19–0.35×` |
| **110 mg QD (MAD D10)** | `557; 1,416` (`Cavg 899`) | `8,487` (`0–24`, `5.4×` accum.) | `75.3` / `3.0` | **`92.0`** *(19.8–115.8; `Cavg,u 58.4`)* | `93.5×` *(tot `6.1×`)* | `35.9×` *(tot `2.3×`)* | **`92×`** | `0.34–0.62×` |
| **400 mg Single (SAD)** | `996; 2,531` | `22,300` (`last`) | `65.1` / `4.0` | **`164.5`** *(35.4–207.1)* | `52.3×` *(tot `3.4×`)* | `20.1×` *(tot `1.3×`)* | **`165×`** | `0.60–1.10×` |
| **215–251 mg QD (proj. CD69 IC90)** | `1,188–1,422; 3,019–3,614` | `18,196–21,771` | ~`65–75` | **`196–235`** | **`36.6–43.8×`** | **`14.0–16.8×`** | **`196–235×`** | `0.72–1.58×` |

At **110 mg QD**, unbound exposure (`92 nM`) achieves `≥1×` biochemical `IC50` for **SYK (`92×`), ZAP70 (`1.5×`), MLK1 (`1.5×`), FGR (`1.1×`), and PKCα (`1.0×`)**. Estimated free brain exposure (`Kp × Cmax,u`, assuming `fu,brain ≤ fu,p`) is **`≤7.4 nM`** (total brain `~113 nM`) — insufficient for direct CNS NLRP3 inhibition.

---

## 6. Clinical Safety, Trials & Regimen Fit
- **Clinical Trials:** `NCT01652937` (Biogen, oral `BIIB057`, Phase 2 RA + DMARDs, first posted `2012-07-19`, last updated `2013-09-12`) was **`WITHDRAWN` with `0` enrolled subjects** (no `whyStopped` reason posted). Thus, **zero patient efficacy or >10-day human safety data exist**.
- **Phase 1 Safety (`PMID:27406873`):** No SAEs, no AE-driven withdrawals, and **no consistent trends in safety labs (hematology/chemistry/liver), vital signs, or 12-lead ECGs**. SAD TEAEs occurred in 17/42 (40%) active vs. 2/12 (17%) placebo (36/39 mild; 3 moderate: dizziness, headache, musculoskeletal pain). MAD TEAEs occurred in 13/24 (54.2%) active (96 AEs, 74% drug-related; 93% of 110 mg AEs clustered in 2 subjects) vs. 7/8 (87.5%) placebo (19 AEs), mainly mild **GI symptoms (nausea, diarrhea, abdominal discomfort), headache, dizziness, hyperhidrosis, fatigue, and decreased appetite**.
- **Class & Preclinical Toxicity Flags:** Unbound hERG margins (`37–94×` at `fu=0.065`) clear the ICH S7B `30×` heuristic, **but** total `Cmax/hERG` is only `3.4–6.1×` (no thorough QT study run). HepG2 (`3.3 µM`), bone marrow (`5.85 µM`), and **PINK1 inhibition (`0.5–3 µM` total — directly inside 110 mg `Cmax,tot = 1.42 µM` and 400 mg `2.53 µM`)** are major chronic-use concerns, compounded by ER-phagy suppression (`18–34% @ 1 µM`). Chronic SYK/ZAP70 inhibition elevates serious-infection risk (note dual SYK/ZAP70 inhibitor MK-8457 failed in RA due to serious infections, cited in `PMC5248591`), and a separate selective SYK scaffold caused GLP liver findings in rat/dog (`PMID:25633741`). Long `t1/2 = 65–75 h` prevents crisp intermittent washout (`>14 days` for 5 half-lives).

---

## 7. Lab, Regulatory & Commercial Availability
- **Regulatory/OTC Status:** **Not FDA/EMA approved; NOT OTC; NO generic available.** Remains an investigational/tool compound (no drug label or boxed warning exists).
- **Commercial Lab Access:** Widely available from research suppliers as the HCl salt (`CAS 1370261-97-4`; e.g., Selleckchem `S8032`, verified in `PMID:36727833`; MedChemExpress `HY-15322A` synonym on PubChem CID `44462758`, `HY-15323` cited in `PMID:37009452`) and free base (`CAS 1370261-96-3`). Confirmed active PubChem Chemical Vendors flag (`true`).

---

## 8. Prioritized Experimental De-Risking Plan
1. **Direct NLRP3 Biophysical Validation:** Run SPR/DSF and purified NLRP3 ATPase assays (±MCC950 `CHEMBL5399888` control, `8.1 nM`); fail if `Kd/IC50 > 1 µM` or non-specific aggregation occurs.
2. **Pathway-Deconfounded Cellular Assay:** Test IL-1β/ASC-speck/LDH inhibition in WT vs. `SYK-KO` THP-1/BMDMs and nigericin-only (SYK-low) activation; require retained potency in `SYK-KO` cells.
3. **Human ADME & Efflux Resolution:** Reconcile Caco-2 `ER = 0.4` (`PMID:23350847`) vs. P-gp efflux (`PMID:27406873`) in MDCK-MDR1/BCRP; determine human hepatocyte stability, full CYP/UGT/SULT panel, and equilibrium-dialysis `fu` across labs.
4. **Chronic Anti-Aging Safety Panel:** Measure unbound PINK1/mitophagy (`pUb`/Parkin) and ER-phagy `IC50`, human primary hepatocyte DILI/GSH trapping, and GLP-grade hERG/QT risk.
5. **Medicinal Chemistry Pivot (if direct hit confirmed):** Replace hinge-binding aminopyrimidine/diaminocyclohexyl pharmacophore to **eliminate `1 nM` SYK, `PINK1`, and `hERG`**, reduce `TPSA` (<90 Å²) / `HBD` (≤2) for BBB exposure, and introduce an acidic `ARG578`-engaging motif if targeting the `7ALV` cleft.