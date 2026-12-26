<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02799 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Cmax/IC50 Audit: Mizolastine vs NLRP3 (`nlrp3_BROAD_02799`)

## 1. Executive Summary & Verdict

**Verdict: `PK_LOW_EXPOSURE`** *(plus a hard hERG/QT & CNS-sedation **dose-escalation ceiling**)*

Mizolastine (`CHEMBL94454`; CAS `108612-45-9`; UNII `244O1F90NA`; `SL 85.0324`; ATC `R06AX25`) is a second-generation histamine H1 receptor (`HRH1`, UniProt `P35367`) antagonist approved in EU/UK/Asia since 1998 at **10 mg PO once daily** (MR/ER tablet), **not** US FDA-approved (0 DailyMed SPLs; OpenFDA 404). Despite favorable NLRP3 (`Q96P20`) docking (`-9.596 kcal/mol`), **no experimental NLRP3/inflammasome potency data exist** in PubMed or ChEMBL, and human free peak plasma concentration (**`Cmax,u = 9.6–14.1 nM`**) lies **7–10× below 100 nM**, **71–104× below 1 µM**, and **711–1,042× below 10 µM**. While `Cmax,u` saturates peripheral HRH1 (`Ki = 2.7 nM`, 78–84% occupancy), **BBB entry is negligible** (rat brain:plasma = `0.0`), and **updosing cannot rescue exposure**: hERG patch-clamp margin (`IC50 = 350–441 nM`) collapses from borderline `24.9–45.9×` (10 mg) to `6.2–7.8×` (40 mg), alongside severe sedation ≥20 mg.

---

## 2. Compound Identity & Regulatory Profile

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Candidate / Target | `nlrp3_BROAD_02799` → NLRP3 (`Q96P20`) | Task JSON; UniProt |
| INN / Brands / Code | Mizolastine; *Mizollen*, *Mizolen*, *Mistamine*; `SL 85.0324` | KEGG `D01117`; ChEBI `31857` |
| IDs | `CHEMBL94454` · CAS `108612-45-9` · UNII `244O1F90NA` · KEGG `D01117` · ChEBI `31857` · RxCUI `153886` | ChEMBL; KEGG; GSRS; RxNav |
| InChIKey / Formula | `PVLJETXTTWAYEW-UHFFFAOYSA-N` · `C24H25FN6O` | ChEMBL `CHEMBL94454` |
| MW (free base) | `432.50 g/mol` (exact `432.2074`) | ChEMBL; KEGG `D01117` |
| Physchem | `aLogP=3.41`, `LogD=1.96`, `TPSA=70.05 Å²`, `HBD=1`, `HBA=6`, `RTB=5`, `Ro5=0`, `QED=0.52` | ChEMBL; `PMID:19110341` |
| Tautomer Check | Task SMILES (`nc(=O)cc[nH]1`) & ChEMBL SMILES (`nccc(=O)[nH]1`) are 1H/3H-pyrimidin-4-one tautomers of the same drug | Structural check |
| Regulatory Status | Approved 1998 (EU/UK/Asia); **non-FDA** (0 DailyMed SPLs); no black-box warning; not withdrawn; *PubChem REST HTTP 429 (no CID cited)* | ChEMBL; DailyMed; AEMPS `61658` |
| Licensed Regimen | **10 mg PO QD** MR tablet (adults, elderly, ≥12 y); allergic rhinoconjunctivitis & urticaria | AEMPS SmPC `61658` §4.1–4.2 |

---

## 3. Clinical Pharmacokinetics Table (10 mg PO QD)

| PK Parameter | Value | Basis / Condition | Source |
| :--- | :--- | :--- | :--- |
| Oral Dose | **10 mg PO QD** (MR/ER) | Adults, elderly, ≥12 y | SmPC `61658` §4.2; RxCUI `153886` |
| Bioavailability (`%F`) | **65%** (`50–65%`) | Absolute, 10 mg tablet | SmPC `61658` §5.2; `PMID:11510627`; `PMID:15312146` |
| `Tmax` | **1.5 h** mean (`0.8–1.0 h` HV) | Zero-order abs (`Tabs=1.13 h`) | SmPC `61658` §5.2; `PMID:8803528`; `PMID:9408856` |
| Food Effect | **None clinically significant** | Fasting vs fed HV | SmPC `61658` §5.2; Dutch FK |
| Linearity / SS | Linear (`1–75 mg`); SS day **2–3**, no accumulation | Repeated 10 mg QD | `PMID:1354949`; `PMID:11510627`; `PMID:15312146` |
| `Cmax,total` (measured) | **`380 ng/mL`** (`878.6 nM` / `0.879 µM`) | 10 mg PO, `n=10` males, HPLC | `PMID:8803528` |
| `Cmax,total` (lower ref.) | **`~259.5 ng/mL`** (`~600 nM` / `0.60 µM`) | `6 µM ≈ 10× Cmax` (10 mg PO) | `PMID:11060489` |
| PPB / `fu` | **98.4%** (albumin) → **`fu = 0.016`** (1.6%) | EU SmPC (`>98%` review) | SmPC `61658` §5.2; `PMID:11510627` |
| **`Cmax,u` (unbound)** | **`4.15–6.08 ng/mL` = `9.6–14.1 nM`** | `Cmax,total × 0.016` | Derived from above |
| `AUC0–∞ / 0–24,ss` *(est.)* | `1,327–1,661 ng·h/mL` (`3.07–3.84 µM·h`); free `21.2–26.6 ng·h/mL` (`49.1–61.4 nM·h`) | From `Dose·F/CL` & `Dose/(CL/F)` | Derived (`PMID:9408856`, `PMID:11510627`) |
| `Cavg,ss` *(est.)* | `55.3–69.2 ng/mL` total; **`2.04–2.56 nM` free** | `AUC0–24,ss / 24 h × 0.016` | Derived (not raw mean) |
| `Vd` / `CL` | `Vd = 1.0–1.4 L/kg` (`89.6 L` IV); IV `CL = 4.9 L/h`; PO `CL/F = 6.02 L/h` | Young HV (`Vc/F=0.28 L/kg` peds) | `PMID:9408856`; `PMID:11510627`; `PMID:11468942` |
| `t1/2β` | **13.0 h** (`7.3–17.1 h`; `12.9 h` IV) | Healthy volunteers | SmPC `61658` §5.2; `PMID:11510627`; `PMID:9408856` |
| Primary Metabolism | **Hepatic glucuronidation** (UGT) + sulfation; inactive metabolites | `UGT1A1*6` NS (`n=24`) | SmPC `61658` §5.2; `PMID:11510627`; `PMID:29702735` |
| Secondary Metabolism | **CYP3A4 hydroxylation** (~35% hepatic CL) | `CYP3A5*3` NS; weak CYP inh. | `PMID:10209701`; `PMID:10597902`; `PMID:29702735` |
| Excretion (`14C`) | **84–95% feces**, **8–15% urine** | Human mass balance | `PMID:15312146` |
| Blister Fluid `Cmax` | **`21.8 ng/mL`** (`50.4 nM`, `5.7%` plasma; `Tmax=10 h`) | Suction blister (epidermis ND) | `PMID:8803528` |
| Special Populations | Cirrhosis: **+50% AUC**; Renal: `t1/2β` **+47%** (non-dialyzable); Elderly: PK ~young HV | Contraindicated in severe hepatic | SmPC `61658` §4.3/4.9/5.2; `PMID:11510627`; `PMID:8056991` |

*PK/PD cross-check:* At `HRH1 Ki = 2.7 nM` (`CHEMBL231`, `PMID:19553115`), free occupancy is **78.0–83.9%** at `Cmax,u` (`9.6–14.1 nM`) and **~48.7%** at `Cavg,ss,u` (`2.56 nM`), matching clinical 80% wheal suppression at 4 h and 24-h duration (SmPC §5.1.3; indirect-response plasma `IC50`: flare `21.1 ng/mL` [48.8 nM / `0.78 nM` free], wheal `43.9 ng/mL` [101.5 nM / `1.62 nM` free], `PMID:11180025`).

---

## 4. Free-Concentration Math & Target-Engagement Ratios

With **`MW = 432.50 g/mol`** and **`fu = 1 − 0.984 = 0.016`**:
- `10 mg PO` (`PMID:8803528`): `380 ng/mL = 878.6 nM` → **`Cmax,u = 380 × 0.016 = 6.08 ng/mL = 14.06 nM` (`0.0141 µM`)**
- `10 mg PO` (`PMID:11060489` ref): `259.5 ng/mL = 600.0 nM` → **`Cmax,u = 4.15 ng/mL = 9.60 nM` (`0.0096 µM`)**
- `15–20 mg eq` (ketoconazole/erythromycin DDI, ~2× max, SmPC §5.2): `760 ng/mL = 1,757 nM` → **`Cmax,u ≈ 28.12 nM`**
- `40 mg PO` (4× linear updose, `PMID:10336575`): `1,520 ng/mL = 3,514 nM` → **`Cmax,u ≈ 56.23 nM`**

| Scenario | `Cmax,u` (nM) | vs **100 nM** *(Occ%)* | vs **1 µM** *(Occ%)* | vs **10 µM** *(Occ%)* | vs `HRH1` 2.7 nM | `hERG` Margin (vs 350 nM) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **10 mg PO (lower ref.)** | **9.60** | **0.096** *(8.8%)* | **0.0096** *(0.95%)* | **0.00096** *(0.10%)* | 3.56× | **36.5×** *(45.9× vs 441 nM)* |
| **10 mg PO (`PMID:8803528`)** | **14.06** | **0.141** *(12.3%)* | **0.0141** *(1.39%)* | **0.00141** *(0.14%)* | 5.21× | **24.9×** *(31.4× vs 441 nM)* |
| 15–20 mg eq (CYP3A4 DDI) | 28.12 | 0.281 *(21.9%)* | 0.0281 *(2.74%)* | 0.00281 *(0.28%)* | 10.4× | **12.4×** *(15.7× vs 441 nM)* |
| 40 mg PO (4× updose) | 56.23 | 0.562 *(36.0%)* | 0.0562 *(5.32%)* | 0.00562 *(0.56%)* | 20.8× | **6.2×** *(7.8× vs 441 nM)* |

*Note:* Equilibrium `Occ = Cmax,u/(Cmax,u + IC50)`. Reaching 50% peak engagement of a **1 µM** target requires **~711–1,042 mg/day** (71–104× therapeutic). Against mizolastine's known non-H1R activity—**5-LOX/LTC4** (`IC50 = 3.85 µM` basophils, `3.92 µM` mast cells, `1.86 µM` fMLP, `PMID:14987304`; `0.1–10 µM` nasal polyps, `PMID:12359006`; `10 µM` UVB fibroblasts, `PMID:16402861`)—`Cmax,u` is **274–401× below `3.85 µM`**. Reductions of skin leukotrienes at 10 mg QD × 5 d (`PMID:16757158`) and rat AA edema/TNBS colitis at `0.3–3 mg/kg` (`PMID:9541729`; `PMID:9541730`) therefore likely reflect indirect/H1/NF-κB/tissue mechanisms (`PMID:18498541`) rather than free-plasma 5-LOX saturation.

---

## 5. BBB Penetration, hERG/QT Safety & DDIs

- **BBB / CNS Entry:** Minimal at 10 mg. Rat IV biodistribution (1 mg/kg, 2 h; `CHEMBL1154013`, `PMID:19553115`): **brain `0.0 ng/g`**, **plasma `6.3 ng/g`**, **B:P = `0.0`** (`55.6 ng` with triprolidine, implicating efflux/transport; cf. `ABCB1`, `PMID:22347894`, though `ABCB1 C3435T` did not shift plasma PK, `PMID:29702735`). No human PET H1-occupancy study exists (0 PubMed hits). At 10 mg/day, driving/memory/psychomotor tests remain intact in young & elderly adults (`PMID:7867678`, `PMID:7875184`, `PMID:8056991`, `PMID:10444231`; rat EEG `PMID:8587704`), though transient somnolence occurs (~7%, `PMID:18020585`). **At 20–45 mg**, driving/cognition deteriorate markedly (40 mg ≈ BAC 0.8 mg/mL ethanol, `PMID:7867678`). **Unsuitable for CNS NLRP3.**
- **hERG / QT Ceiling:** `KCNH2` (`Q12809`, `CHEMBL240`) patch-clamp `IC50`: **HEK293 `350 ± 76 nM`** (`PMID:11082114`), **`441 nM`** (`PMID:19553115`); CHO `436.5 nM` (`PMID:18448342`); *Xenopus* `3.4 µM` with fast off-rate (`τ = 72.4 s` vs `1,361 s` astemizole, `PMID:11082114`); `[3H]dofetilide Ki = 7.26 µM` (`PMID:19553115`). Clinical trials show no QTc prolongation up to 75 mg SD / 40 mg QD × 7 d (`PMID:10336575`, `PMID:10444239`) or 12 months (`PMID:10972091`), and NMAs confirm benign 10 mg safety (`PMID:31519068`, `PMID:37088368`, `PMID:42662818`). Still, SmPC §4.3/4.4 **contraindicates** cardiac disease, arrhythmia history, QT prolongation, hypokalemia, bradycardia, Class I/III antiarrhythmics, significant hepatic impairment, macrolides, and systemic azoles—key risks in older cohorts (`PMID:20455340`, `PMID:10209701`).
- **DDIs & Off-Targets:** Ketoconazole & erythromycin raise exposure to 15–20 mg eq (**contraindicated**, SmPC §4.5/5.2). Weak in vitro CYP inhibition (`CYP3A4 IC50 > 5 µM`, `CYP2D6 Ki > 20 µM`, `CHEMBL1154013`; `~100 µM`, `PMID:10597902`). No clinical anticholinergic action (`PMID:1360807`; `CHRM1 Ki > 10 µM`, `PMID:19553115`; anomalous `CHRM1 AC50 = 11 nM` alongside `HRH1 > 30 µM` in `CHEMBL5291721`/`PMID:37468498` flagged as assay discrepancy). Minor hits: `PDE3A AC50 = 6.1 µM`, `PDE4D AC50 = 13.0 µM`.

---

## 6. ClinicalTrials.gov & Aging/NLRP3 Landscape

- **ClinicalTrials.gov (`n=1`):** **`NCT01928316`** — *Bioequivalence of Domestic vs Imported Mizolastine Tablets in Healthy Volunteers* (Phase 1, `COMPLETED`, `n=24`, Xian-Janssen, June 2009; no posted results). Same single hit across `mizollen`, `mistamine`, `SL 85.0324`.
- **EUCTR:** `2007-007657-31` (registry index hit; details unretrieved).
- **Aging / NLRP3:** **0 trials**; **0 PubMed hits** for direct NLRP3/inflammasome/pyroptosis/caspase-1/IL-1β inhibition. Aging-adjacent data cover elderly psychomotor safety (`PMID:8056991`), UVB photoaging fibroblasts (`PMID:11683039`, `PMID:16402861`), and geriatric allergic rhinitis (`PMID:40126300`).

---

## 7. Translational Recommendation

Do **not** advance oral systemic mizolastine for NLRP3 repurposing (`PK_LOW_EXPOSURE`). Licensed 10 mg PO QD yields **`Cmax,u = 9.6–14.1 nM`**—far below 100 nM–10 µM potency—with negligible BBB penetration and a hard **hERG/QT + sedation escalation block**. Revisit only if direct wet-lab NLRP3 `IC50 ≤ 10 nM` is proven for a peripheral, non-cardiac cohort, or via topical delivery (`PMID:41269204`).