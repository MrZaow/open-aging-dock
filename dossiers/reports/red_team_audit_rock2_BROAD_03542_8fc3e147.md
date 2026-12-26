<!-- task_key=red_team_audit:rock2_BROAD_03542 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: Pranlukast (`BROAD_03542`) vs. ROCK2

**Verdict:** `DOWNGRADE_RISK` (Challenging prior `UNCERTAIN_NEEDS_DATA` before committing GPU MD compute)  
**Candidate:** Pranlukast (`CHEMBL21333`, PubChem `CID 4887`, CAS `103177-37-3`)  
**Target:** Rho-associated protein kinase 2 (`ROCK2`) | **Docking:** `-9.928 kcal/mol` (`md_verdict: null`)

---

## 1. Challenge to Prior Verdict & Rationale
The prior audit (`UNCERTAIN_NEEDS_DATA`) flagged the absence of `ROCK2` kinase `IC50` and selectivity data. A deeper pharmacokinetic, off-target, and literature audit warrants downgrading this candidate to **`DOWNGRADE_RISK`** rather than spending GPU MD compute: **unbound clinical plasma exposure (`Cmax,u < 13.3 nM`) is severely constrained by poor aqueous solubility and `>99%` plasma protein binding**, while primary **CysLT1R antagonism (`IC50 = 0.044 nM`)** dominates pharmacology by orders of magnitude.

---

## 2. PubMed Novelty & Target Overlap
* **Direct ROCK2 Novelty:** A targeted PubMed E-utilities search (`pranlukast AND (ROCK2 OR ROCK1 OR "Rho-associated" OR "Rho kinase" OR RhoA)`) returned **0 publications**, and the pre-fetched `pubmed_novelty` query was empty (`[]`). ChEMBL (`CHEMBL21333`, 264 total bioactivity records) likewise contains **zero ROCK1/ROCK2 kinase assays**.
* **Indirect / Pleiotropic Literature:** Downstream signaling overlap between cysteinyl leukotrienes and RhoA/ROCK in airway smooth muscle contraction/fibrosis is indirect via CysLT1R. Non-canonical binding/repurposing reports exist for human Raf1 kinase inhibitory protein (RKIP, **PMID `27146207`**) and $\alpha6\beta1$ integrin signaling (**PMID `42697433`**), but **no experimental ROCK2 kinase inhibition** is established.

---

## 3. Oral Bioavailability, Delivery & Clinical PK Realism
* **Physicochemical & Absorption Limits:** MW `481.5 g/mol`, `XLogP 4.2` (`alogp 4.63`), `PSA 123.00 Å²`, `9` rotatable bonds (`CHEMBL21333`; `bbw=0` / poor CNS penetration). Pranlukast exhibits very poor aqueous solubility and solubility/permeation-limited oral absorption with significant bile-micelle food effects (**PMID `41087674`**) and less-than-dose-proportional exposure above `450 mg/day`. Post-meal urinary absorption recovery is estimated at `≥12.5%`, explaining extensive formulation research (phospholipid complexes, **PMID `26307829`**; surfactant/homogenization, **PMID `26150699`**).
* **Plasma `Cmax` vs. Free Exposure:** After a standard clinical single oral dose of **`225 mg`** (approved regimen: `225 mg` BID = `450 mg/day`), mean total plasma `Cmax` in healthy adults is **`642.3 ± 151.0 ng/mL`** (`Tmax 2–4 h`, up to `6 h`; higher exposure with evening dosing), corresponding to **`~1.33 µM`** total plasma concentration.
* **Unbound `Cmax,u` Gap:** Pranlukast is **`>99%` plasma protein bound** (primarily albumin), yielding a maximum unbound plasma concentration **`Cmax,u < 13.3 nM`** (likely single-digit nanomolar).
  * Against primary **CysLT1R** (`IC50 = 0.044 nM`, `Ki = 0.8 nM`, `CHEMBL21333`), `Cmax,u` achieves `16–300×` target coverage.
  * Against **ROCK2**, an unvalidated docking score of `-9.928 kcal/mol` without a canonical kinase hinge-binding motif is highly unlikely to translate to a biochemical `IC50 < 13 nM`. Any typical off-target kinase potency (`0.5–10 µM`) would be **40–750× above human unbound `Cmax,u`**.

---

## 4. Regimen & Safety Fit
* **Safety Classification:** **`CHRONIC_DAILY_CANDIDATE`** at approved asthma/allergic rhinitis doses (`Onon`, `225 mg` BID; 5 ClinicalTrials.gov records including `NCT00127647`, `NCT01539304`, `NCT00410735`, `NCT07231861`, `NCT03826485`), **not** a cytotoxic/hERG/DILI reject.
* **Hepatic & Class Safety:** ChEMBL records show `0%` acute/cytolytic/cholestatic hepatotoxicity alerts (`0` hERG liability noted). Unlike zafirlukast, pranlukast has a relatively favorable hepatic profile (GI discomfort and headache are most common; LTRA class carries post-marketing neuropsychiatric and ADR surveillance considerations, **PMID `42745939`**).
* **Repurposing & Off-Target Liabilities:**
  1. **On-target CysLT1R ceiling:** Complete CysLT1R blockade occurs far below any putative ROCK2 exposure.
  2. **Folate transporter inhibition:** Newly reported inhibition of `SLC19A1` and `SLC46A1` folic acid/antifolate transport (**PMID `42716456`**, 2026) poses a chronic metabolic/drug-interaction concern if escalated.
  3. **Transporter/nuclear receptor off-targets (`CHEMBL21333`):** `ABCC4/MRP4` (`IC50 = 2,700 nM`), `BSEP` (`IC50 = 2,970 nM`), `CysLT2` (`IC50 = 3,000–3,620 nM`), and `FXR` (`EC50 = 15,000 nM`).

---

## 5. Lab & OTC Access
* **Identifiers:** CAS **`103177-37-3`** (`CID 4887`, `CHEMBL21333`).
* **Availability:** **Not OTC**; prescription-only generic/brand (`Onon`) approved in Japan and South Korea (not US FDA-approved). Readily purchasable as a standard research reagent from biochemical vendors for wet-lab validation.

---

## Recommendation
**Do not allocate GPU MD compute** unless a low-cost biochemical `ROCK2` (and `ROCK1` counter-screen) enzyme assay demonstrates **`IC50 < 20 nM`**. Even then, poor solubility, `>99%` protein binding (`Cmax,u < 13.3 nM`), `PSA 123 Å²` (`bbw=0`), and `0.044 nM` CysLT1R dominance make systemic oral repurposing unviable without a lipid/phospholipid formulation (**PMID `26307829`**) or structural redesign.