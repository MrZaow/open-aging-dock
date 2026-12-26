<!-- task_key=red_team_audit:rock2_CHEMBL595573 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: MK-0557 (`CHEMBL595573`) for ROCK2 (`rock2`)

**Audit Verdict:** `DOWNGRADE_RISK` (halt additional GPU MD spend; gate only on wet-lab biochemical validation)

MK-0557 (`CHEMBL595573`, PubChem CID `11491176`, CAS `328232-95-7` / `935765-76-7`) is a discontinued Merck Phase 3 oral neuropeptide Y5 receptor (`NPY5R`) antagonist (`consensus_kcal = -10.434`, `STABLE_BINDER`, `2.137 Å`). Challenging the prior `UNCERTAIN_NEEDS_DATA` rating, MK-0557 carries substantial translational risk for ROCK2 repurposing due to a severe PK/exposure-potency gap, saturating primary CNS pharmacology at `1 mg/day`, an unvalidated non-kinase GPCR scaffold, and lack of approved/generic access.

---

### 1. PubMed & ChEMBL Novelty Check
- **Novelty confirmed, plausibility unverified:** EuropePMC queries found `45` total hits for `"MK-0557" OR "MK0557"` and only `1` co-mention with `(ROCK2 OR "Rho-associated")` (`PMID: 24105257`, a general anti-obesity review). No published study reports MK-0557 inhibiting ROCK2 or any kinase.
- **ChEMBL activity profile:** All `5` nanomolar records for `CHEMBL595573` are GPCR assays: potent `NPY5R` antagonism (`CHEMBL4561`: `IC50 = 1.259–1.3 nM`, `Ki = 1.6 nM`; `CHEMBL2548`: `IC50 = 2.1 nM`, `pChEMBL = 8.68–8.90`) and weak `D3` dopamine receptor binding (`CHEMBL234`: `Ki = 3566.15 nM`).
- **Scaffold red flag:** MK-0557 (`C22H19FN4O3`, MW `406.42`, `PSA = 86.11`, `alogp = 3.60`, `XLogP = 2.6`) is a spiro-lactone/aza-phthalide GPCR antagonist lacking a canonical kinase hinge-binding motif. Docking stability (`-10.434 kcal/mol`) without kinase assay backing is high false-positive risk.

---

### 2. Oral Bioavailability, Delivery & Human PK Gap
- **Oral delivery confirmed:** Although ChEMBL flags `oral: False` (reflecting unapproved status), Phase 2/3 trials administered MK-0557 as standard oral tablets (`1 mg/day` and `10 mg/day` qd; `PMID: 17011500`, `NCT00482430`). Specialized formulations (phytosome/liposomal/sublingual) are unnecessary for oral absorption.
- **Undisclosed PK parameters (critical data gap):** Exact human `%F`, first-pass metabolism (glucuronidation/sulfation), plasma protein binding (`fu`), and unbound plasma `Cmax,u` are **not publicly disclosed** in PubMed or ClinicalTrials.gov records.
- **PET target engagement:** Multiple-dose PET studies (`11C-MK-0233`, `PMID: 17011500`) established that `1 mg/day` oral MK-0557 achieves **`>90–100%` central brain NPY5R occupancy** at 24 h post-dose, confirming both oral absorption and strong BBB penetration.

---

### 3. Clinical PK / Dose Realism vs. ROCK2
- **Extreme dose-exposure ceiling:** Phase 3 obesity trials (`NCT00092859`, `NCT00092872`; `PMID: 17011500`, `PMID: 17426325`, `PMID: 17712121`) used **`1 mg/day`** (`~2.46 µmol/day`), and a 15-week Phase 2 schizophrenia trial (`NCT00482430`) used **`10 mg/day`**.
- **Unfavorable therapeutic window:** Because `1 mg/day` is calibrated to saturate a `1.3 nM` receptor (`NPY5R`), unbound systemic `Cmax,u` at `1–10 mg/day` is almost certainly low-nanomolar/sub-nanomolar. Unless MK-0557 inhibits `ROCK2` at **`IC50 < 10 nM`** (biochemically unproven), clinically tested doses cannot engage ROCK2, whereas higher doses lack human safety coverage and guarantee complete central NPY5R blockade.

---

### 4. Regimen & Safety Fit
- **Regimen classification:** **Conditional `CHRONIC_DAILY_CANDIDATE` at `1 mg/day` (for NPY5R), `DOWNGRADE_RISK` for ROCK2 repurposing.**
- **Clinical tolerability:** In 52-week Phase 3 trials (`N=1,661` in `PMID: 17011500`; `N=359` in `PMID: 17426325`) and a 24-week combination study (`N=497` in `PMID: 17712121`), `1 mg/day` MK-0557 was well tolerated with no serious drug-related adverse event clusters and no adverse shifts in blood pressure, lipids, fasting insulin, or leptin. Discontinuation was driven by insufficient weight-loss efficacy (`~1.6 kg` vs placebo), not hERG or DILI toxicity.
- **Residual liabilities:**
  1. **On-target primary pharmacology:** Complete (`>90–100%`) chronic hypothalamic `NPY5R` antagonism at `>=1 mg/day` is unavoidable in non-obese/aging users.
  2. **Missing off-target safety data:** No public `hERG` `IC50` or kinome-wide selectivity data (including `ROCK1` co-inhibition / hypotensive risk) exist for `CHEMBL595573`.

---

### 5. Lab & OTC Access
- **CAS:** `328232-95-7` / `935765-76-7`.
- **Vendors:** Available as a research-only chemical from specialty suppliers (Cayman Chemical, MedChemExpress, AdooQ Bioscience).
- **Clinical/OTC access:** **Not approved, not OTC, and not available as a cheap generic.**

---

### Recommendation
Do **not** allocate additional GPU MD compute to `rock2_CHEMBL595573`. Only reconsider if a low-cost wet-lab screen demonstrates **`ROCK2 IC50 < 10 nM`** alongside acceptable `ROCK1` selectivity, `hERG` margin (`IC50 > 10 µM`), and a viable exposure window relative to `NPY5R` (`IC50 ~ 1.3 nM`).