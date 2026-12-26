<!-- task_key=pk_cmax_audit:nnmt_NNMT_W1_01 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `NNMT_W1_01`

**Candidate ID:** `nnmt_NNMT_W1_01`  
**Target:** Nicotinamide N-methyltransferase (`NNMT`)  
**SMILES:** `Cc1[nH]c2cc(Cl)ccc2c1C(=O)N` (6-chloro-2-methyl-1H-indole-3-carboxamide)  
**Development Phase:** `AI Design` (`consensus_kcal = -8.832`, `md_verdict = null`)  
**Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Human Dosing, Bioavailability (`%F`), and Regulatory Status
- **FDA/EMA Label & Registry Check:** `NNMT_W1_01` is an uncharacterized *de novo* AI-designed small molecule (`C10H9ClN2O`, calculated MW `~208.65 Da`, calculated TPSA `~58.9 Å²`).
- **Database Verification:**
  - **PubChem:** Not registered (`PUGREST.NotFound` / `CID 0` on SMILES lookup).
  - **ChEMBL:** `0` structural matches at `≥70%` 2D similarity.
  - **PubMed & ClinicalTrials.gov:** `0` compound-specific publications or clinical trials.
- **Human Oral/OTC/Clinical Regimen:** **None** (no human or preclinical dosing regimen exists).
- **Oral Bioavailability (`%F`):** **Unknown / Not experimentally determined**.

---

## 2. Human Plasma `Cmax` (Total & Unbound), `fu`, Half-Life, and BBB Penetration
Because `NNMT_W1_01` has never entered preclinical PK profiling or human clinical trials:
- **Total Human `Cmax`:** **Not available (`0 nM` documented human exposure)**.
- **Fraction Unbound (`fu`) & Unbound `Cmax`:** **Unknown / Not experimentally determined**.
- **Half-life (`t1/2`):** **Unknown**.
- **BBB Penetration (`Kp,uu`):** **Unknown**. Its low MW (`~208.65 Da`) and moderate TPSA (`~58.9 Å²`, 1 HBA, 2 donor NH/NH2 groups) fall within general passive CNS-permeability space (`TPSA < 90 Å²`), but brain exposure and efflux remain unmeasured.

### Closest Structural & Target-Class Benchmarks (Context Only)
- **Structural Analog (`≥85%` PubChem 2D similarity):** **EX-527 / Selisistat** (PubChem `CID 5113032`, `C13H13ClN2O`, MW `248.71 Da`, `XLogP 2.5`, `TPSA 58.9 Å²`), a 6-chloro-tetrahydrocarbazole-1-carboxamide. In a first-in-human healthy-volunteer trial (`PMID 25223836`, single oral `5–600 mg`; `100–300 mg` QD × 7 days), selisistat showed rapid oral absorption (`Tmax 1–4 h`), dose-proportional `Cmax`/`AUC` from `5–300 mg` (supra-proportional at `600 mg`), biphasic `t1/2` of `1.6–6.1 h`, and `<0.02%` unchanged renal excretion (absolute `%F` not quantified in the report). *Important off-target flag:* EX-527 is a potent **SIRT1 inhibitor**, meaning an unscreened 6-chloroindole-3-carboxamide like `NNMT_W1_01` requires counter-screening against SIRT1 before any longevity evaluation.
- **Target-Class Preclinical PK (NNMT carboxamide scaffolds):** Prototype small-molecule carboxamide/nicotinamide NNMT inhibitors (e.g., 6-methoxynicotinamide / JBSNF-000088 series) typically show rapid rodent absorption (`Tmax ~0.5 h`), moderate oral `%F` (`~30–40%`), and short plasma `t1/2` (`~0.4–0.5 h`), while newer bisubstrate/azaindoline NNMT inhibitors remain preclinical (`PMID 41982718`, `PMID 40221009`).

---

## 3. Potency vs. Unbound Exposure & ClinicalTrials.gov Check
- **Potency vs. Unbound `Cmax`:** No biochemical `IC50` or `Ki` against human NNMT has been measured for `NNMT_W1_01` (only *in silico* docking `consensus_kcal = -8.832`). With **no documented human PK or unbound `Cmax`**, systemic target coverage cannot be established.
- **ClinicalTrials.gov (`NNMT` / `selisistat`):**
  - Querying `NNMT` returns no interventional NNMT-inhibitor aging trials; returned studies are non-NNMT-inhibitor/observational or unrelated (`NCT04052464` COMPLETED endometrial gene-expression study; `NCT01144169` TERMINATED hydroxychloroquine RCC study).
  - Querying `selisistat` returned `NCT04184323` (WITHDRAWN, SIRT-1 antagonism for endometrial receptivity).

---

## 4. Conclusion
**Verdict: `PK_LOW_EXPOSURE`** — `NNMT_W1_01` is an uncharacterized AI-designed chemical entity with zero documented human dosing, unknown `%F` and `fu`, zero verified human `Cmax`, and no measured NNMT `IC50`. Preclinical ADME/PK, NNMT enzymatic `IC50`, and SIRT1 off-target selectivity profiling are required before human exposure can be assessed.