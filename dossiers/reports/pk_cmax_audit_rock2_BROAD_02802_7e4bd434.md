<!-- task_key=pk_cmax_audit:rock2_BROAD_02802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: MK-0557 (`BROAD_02802`) for ROCK2

**Candidate ID:** `rock2_BROAD_02802` | **Compound:** MK-0557 (`CHEMBL595573`, PubChem CID `11491176`, CAS `328232-95-7` / `935765-76-7`)  
**Target:** Rho-associated protein kinase 2 (`ROCK2`) | **Docking/MD:** `-10.076 kcal/mol` (`MARGINAL_BINDER`)  
**Verdict:** `PK_LOW_EXPOSURE`

---

## 1. Dosing Regimen & Oral Bioavailability (`%F`)

* **Regulatory Status:** MK-0557 is a discontinued Merck Research Laboratories investigational small-molecule **neuropeptide Y Y5 receptor (NPY5R) antagonist** (`IC50 = 1.3 nM`, `CHEMBL1152582` / PMID `19720539`; `Ki = 1.6 nM`, `CHEMBL2016500` / PMID `22445286`). It has **no FDA or EMA label** because development was halted after Phase 3 trials failed to show clinically meaningful weight loss (PMID `17011500`, `17426325`, `17712121`).
* **Clinical Dosing Regimen:**
  * **Phase 3 / Pivotal Dose:** **1 mg/day oral QD** (selected from a 12-week Phase 2 dose-ranging trial testing **0.2, 1, 5, and 25 mg/day PO QD**, PMID `17011500`; tested for 52 weeks in `NCT00092859` and `NCT00092872`, and 24 weeks in `NCT00533481`).
  * **Upper Phase 2 Dose:** **10 mg/day oral QD** for 15 weeks in cognitive impairment associated with schizophrenia (`NCT00482430`) and up to **25 mg/day oral QD** for 12 weeks in obesity (PMID `17011500`).
* **Oral Bioavailability (`%F`):** Exact human absolute `%F` is **proprietary and unpublished** in open-access literature. Orally active pharmacology is confirmed by human dose-ranging/PET studies (PMID `17011500`), low rat hepatocyte clearance (`CL = 9.0 mL/min/kg`), and rat oral pharmacodynamics (`MED = 1–3 mg/kg PO`, achieving `1.59 µM` total plasma at 2 h after `10 mg/kg PO`; `CHEMBL1152582` / PMID `19720539`).

---

## 2. Human Plasma `Cmax`, Unbound Exposure (`fu`), `t1/2`, and BBB Penetration

Exact human `Cmax`, plasma protein binding (`fu`), and terminal `t1/2` values remain **unpublished** in open-access Merck clinical reports. Quantitative exposure bounds are anchored by human PET receptor occupancy and preclinical ADME data (`CHEMBL1152582`, PMID `19720539`, `17011500`, `35744852`):

| Parameter | Value / Evidence | Source |
| :--- | :--- | :--- |
| **Human total `Cmax` & `t1/2`** | Unpublished (supports QD dosing; steady-state central occupancy) | PMID `17011500` |
| **Human `fu` (plasma)** | Unpublished (rat CSF/plasma ratio ≈ `0.096` at 2 h post-10 mg/kg PO) | `CHEMBL1152582` |
| **Human Brain PET Occupancy** | Near-complete (~98%) NPY5R occupancy around **1–1.25 mg/day PO** | PMID `17011500`, `35744852` |
| **Mouse Brain Occupancy Threshold** | Ex vivo Y5 occupancy at **10–20 ng/mL** total plasma (**24.6–49.2 nM**, MW `406.42`) | `CHEMBL1152582` |
| **Rat PK (10 mg/kg PO, 2 h)** | Plasma = **1.59 µM** (`1,590 nM`); Brain = **2.15 nmol/g** (`Kp ≈ 1.35`); CSF = **0.152 µM** (`152 nM`) | `CHEMBL1152582` / PMID `19720539` |
| **BBB / P-gp Efflux (LLC-PK1-MDR1)** | B→A / A→B ratio = **1.05** (human MDR1), **1.74** (mouse MDR1a); **non-substrate** | `CHEMBL1152582` / PMID `19720539` |

**Inferred Human Unbound `Cmax`:** Because 1 mg/day PO (~0.014 mg/kg) saturates brain NPY5R (`Ki = 1.6 nM`) and mouse occupancy occurs at `24.6–49.2 nM` total plasma, unbound human plasma `Cmax` at the chronic `1 mg/day` Phase 3 dose is inferred to be in the **low nanomolar range (~2–15 nM)**—and remains **sub-micromolar** even at the 10–25 mg/day Phase 2 upper doses.

---

## 3. Target Potency (`ROCK2`) Comparison & ClinicalTrials.gov Audit

* **Target Potency Comparison:**
  * MK-0557 (`CHEMBL595573`) is a highly selective NPY5R antagonist (`IC50 = 1.259–1.3 nM`, `Ki = 1.6 nM`; weak secondary `D3` `Ki = 3,566.15 nM` in EUbOPEN PDSP `CHEMBL5442175`).
  * **Zero experimental ROCK2 biochemical activity** is reported for MK-0557 in ChEMBL (`153` records) or PubMed. Given its `MARGINAL_BINDER` MD verdict (`-10.076 kcal/mol`) and non-kinase spiro-lactone scaffold, any unverified off-target ROCK2 potency would plausibly lie in the micromolar range (`≥ 1–10 µM`).
  * Thus, inferred human unbound `Cmax` at `1 mg/day` (low nanomolar) sits **>100-fold below** plausible micromolar off-target ROCK2 inhibition, while on-target central NPY5R blockade is already near-saturated (`~98%`) at `1 mg/day`.
* **ClinicalTrials.gov Audit (5 completed trials, 0 aging/ROCK2 trials):**
  * `NCT00092859` (Phase 3, n=1,500, obesity, 2-year)
  * `NCT00092872` (Phase 3, n=359, obesity weight-regain, 1-year; PMID `17426325`)
  * `NCT00533481` (Phase 2, n=497, obesity + sibutramine/orlistat; PMID `17712121`)
  * `NCT00533598` (Phase 2, obesity)
  * `NCT00482430` (Phase 2, n=50, schizophrenia cognitive impairment, `10 mg QD` x 15 weeks)
  * Although MK-0557 was well tolerated over 52 weeks (`1 mg/day`) without serious drug-related adverse events, **no trials evaluate aging, longevity, or ROCK2-related endpoints**.

---

## 4. Conclusion (`PK_LOW_EXPOSURE`)

MK-0557 (`BROAD_02802`) exhibits favorable BBB permeability (`Kp ≈ 1.35`, MDR1 efflux `1.05`) and good safety at `1 mg/day`, but fails the Tier 10 `pk_cmax_audit` for `ROCK2` (`PK_LOW_EXPOSURE`): human `%F`, `fu`, `t1/2`, and `Cmax` remain proprietary/unpublished, clinical dosing (`1 mg/day` Phase 3) yields only low-nanomolar unbound exposure tuned for `1.3–1.6 nM` NPY5R antagonism, and there is no experimental ROCK2 potency to support engagement at clinically validated exposures.