<!-- task_key=pk_cmax_audit:rock2_BROAD_03442 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical PK Audit: Piketoprofen (`BROAD_03442`) vs. ROCK2

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Compound & Target Identity
- **Candidate:** Piketoprofen (`BROAD_03442`; PubChem CID `68801`; CAS `60576-13-8`; ChEMBL `CHEMBL2106966`)
- **Structure / Class:** 2-arylpropionic acid NSAID derivative (4-picolineamide of ketoprofen); MW `344.4 g/mol`, XLogP `4.2`, Rotatable Bonds `5`.
- **Target & Computational Prior:** Rho-associated protein kinase 2 (`ROCK2`), consensus docking `-9.89 kcal/mol` (`STABLE_BINDER`).

## 2. Clinical Formulation, Dosing & Oral Bioavailability (`%F`)
- **Route & Regimen:** Piketoprofen (ATC `M02AA28`, e.g., Spanish AEMPS-approved *Calmatel*, reg. `55909` / `FT_55909.html`) is formulated and marketed **exclusively as a topical/cutaneous NSAID** (cream, gel, and `33.28 mg/ml` cutaneous spray).
  - *Cream / Gel:* `1.5–2 g` applied topically 3–4 times daily for up to **7 days maximum**.
  - *Cutaneous spray:* 1–2 actuations applied 3 times daily for up to **7 days maximum**.
- **Oral Bioavailability (`%F`):** **Not applicable / unestablished in humans.** No approved oral product exists (`CHEMBL2106966` lists `oral: False`), and no human oral PK studies were identified. Topical percutaneous absorption into systemic circulation is minimal (preclinical rabbit percutaneous studies indexed in `PMID: 3487466`).

## 3. Human Plasma PK, Unbound `Cmax`, & BBB Penetration
| PK Parameter | Observed / Derived Value | Source / Basis |
| :--- | :--- | :--- |
| **Total Plasma `Cmax`** | **`< 0.01 µg/mL` (`< 10 ng/mL`, `< 29.0 nM`)** | AEMPS Ficha Técnica (`FT_55909.html`, Sec. 5.2; vs. `> 1 µg/g` local subcutaneous tissue) |
| **Plasma Protein Binding (`fu`)** | **Unmeasured** (est. `~0.01`, ~99% bound by ketoprofen analogy) | Ketoprofen arylpropionic scaffold & high lipophilicity (`XLogP 4.2`) |
| **Unbound Plasma `Cmax`** | **`< 0.29 nM` (`< 0.00029 µM`)** *(at `fu = 0.01`; `< 29 nM` even if `fu = 1`)* | Calculated from total `< 29.0 nM` (`MW 344.4`) |
| **Systemic `t1/2`** | **Not reported in humans** | Systemic levels fall below quantification / minimal systemic uptake |
| **BBB Penetration** | **Negligible / uncharacterized** | Topical administration yields sub-nanomolar systemic free drug; no CNS PK data |

## 4. Target Potency Comparison & ClinicalTrials.gov Check
- **Experimental ROCK2 Activity:** **None reported.** ChEMBL (`CHEMBL2106966`) contains 7 bioactivity records for piketoprofen (SARS-CoV-2, replicase polyprotein 1ab, and HDAC6 single-concentration screens showing 0.09%–39.14% inhibition) and **zero ROCK2 `IC50`/`Ki` measurements**.
- **Exposure vs. Potency Gap:** Even if piketoprofen achieved a hypothetical biochemical `IC50` of `100 nM` on ROCK2 (consistent with strong docking scores), clinical topical unbound `Cmax` (`< 0.29 nM`) is **>340-fold below** target potency—and total `Cmax` (`< 29 nM`) remains sub-therapeutic for systemic kinase inhibition. Only local subcutaneous tissue (`> 1 µg/g`, `> 2.9 µM` total) sees high exposure.
- **ClinicalTrials.gov:** **0 studies** registered for `piketoprofen` (verified via ClinicalTrials.gov API v2); no aging, age-related, or ROCK2 clinical trials exist.
- **Safety Notes:** Approved topical duration is capped at 7 days due to local allergic/photoallergic contact dermatitis and cross-reactivity with ketoprofen; systemic chronic oral repurposing has no human oral PK or toxicology baseline and carries class-wide NSAID GI/renal/CV risks.

## 5. Conclusion
Piketoprofen is a topical-only NSAID yielding minimal systemic plasma exposure (`< 29 nM` total, `< 0.29 nM` estimated unbound) with no established human oral bioavailability, no experimental ROCK2 potency data, and zero registered clinical trials. Classified as **`PK_LOW_EXPOSURE`**.