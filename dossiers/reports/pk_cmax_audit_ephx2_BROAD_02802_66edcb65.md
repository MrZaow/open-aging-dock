<!-- task_key=pk_cmax_audit:ephx2_BROAD_02802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: MK-0557 (`ephx2_BROAD_02802`)

- **Candidate**: MK-0557 (`BROAD_02802`, PubChem `CID 11491176`, `CHEMBL595573`, CAS `328232-95-7` / `935765-76-7`, MW `406.4 g/mol`, XLogP `2.6`, LogD7.4 `3.2`)
- **Primary Mechanism**: Selective non-peptide Neuropeptide Y Y5 receptor (NPY5R) antagonist (`Ki = 1.6 nM`, `IC50 = 1.26–1.3 nM` on human NPY5R; >7,500-fold selectivity; `CHEMBL595573`, `PMID: 17011500`, `PMID: 19720539`)
- **Repurposing Target Audited**: Soluble epoxide hydrolase (`sEH / EPHX2`), docking `consensus_kcal = -11.51 kcal/mol` (`STABLE_EXPLICIT`)
- **Audit Verdict**: **`PK_LOW_EXPOSURE`**

---

### 1. Human Dosing Regimen, Oral Bioavailability (`%F`), and PK Parameters

| Parameter | Verified Finding | Source / Notes |
| :--- | :--- | :--- |
| **Clinical Status** | Discontinued in Phase 3 (lack of clinically meaningful weight loss; never FDA/EMA approved) | `PMID: 17011500`, `PMID: 17426325` |
| **Human Oral Dosing** | **1 mg/day PO QD** (Phase 3 chronic, 24–52+ weeks); Phase 2 dose-ranging **0.2–25 mg/day**; **10 mg/day PO QD** x 15 weeks in schizophrenia cognition | `PMID: 17011500`, `PMID: 17426325`, `PMID: 17712121`, `NCT00482430` |
| **Human Oral `%F`** | **Not publicly disclosed** (orally active small molecule; Merck did not publish absolute human `%F`) | `PMID: 17011500`, `PMID: 19720539` |
| **Human `Cmax` (total & unbound), `fu`, `t1/2`** | **Not publicly disclosed** in FDA/EMA labels or indexed PubMed records; 24 h PET occupancy supports QD dosing | `PMID: 17011500`, `PMID: 35744852` |
| **BBB / CNS Penetration** | **High BBB penetrant**. Low P-gp efflux in LLC-PK1 (`B→A / A→B = 1.05, 1.74`). Human `[11C]MK-0233` PET showed ~98% central NPY5R occupancy at 1.25 mg PO (plateau >1 mg/day) | `CHEMBL595573`, `PMID: 19720539`, `PMID: 17011500`, `PMID: 35744852` |
| **Preclinical PK Benchmarks** | **Rat (`10 mg/kg PO`, 2 h)**: total plasma `1.59 µM`, brain `2.15 nmol/g` (brain/plasma `~1.35`), **CSF `0.152 µM`** (CSF/plasma `~0.096`, consistent with ~10% `fu`). **Mouse**: ex vivo brain NPY5R occupancy at plasma `10–20 ng/mL` (`~24.6–49.2 nM` total) | `CHEMBL595573`, `PMID: 19720539` |

---

### 2. Unbound Exposure vs. Predicted EPHX2 Potency

- **No experimental EPHX2 bioassay data**: `CHEMBL595573` contains only NPY5R, hepatocyte/microsome, LLC-PK1, and rodent PK assays; no biochemical `IC50`/`Ki` against human EPHX2 is reported.
- **Implied potency vs. exposure mismatch**: While `consensus_kcal = -11.51 kcal/mol` corresponds mathematically to an idealized single-digit nanomolar `Kd` (~4–8 nM at 298–310 K), empirical docking scores typically overestimate experimental binding potency by 1–3 orders of magnitude (~50 nM–1 µM realistic `IC50` range if genuinely active).
- **Human unbound `Cmax` anchor**: MK-0557's Phase 3 dose (`1 mg/day`) was specifically titrated to saturate human NPY5R (`Ki = 1.6 nM`), where rodent PK/occupancy benchmarks (`10–20 ng/mL` = `25–49 nM` total plasma; rat CSF/plasma `~0.096`) indicate **low single-digit nanomolar unbound exposure (~2–5 nM)**. Unless EPHX2 biochemical `IC50` is ≤10 nM, the chronic 1 mg/day regimen provides insufficient unbound coverage (`Cmax,u / IC50 < 1`). Higher oral doses (`10–25 mg/day`) were tested only up to 15 weeks (`NCT00482430`) and still lack published human `Cmax`/`fu` data.

---

### 3. ClinicalTrials.gov Safety & Aging / Age-Related Evaluation

| NCT ID | Phase / Status | Condition & Dose | Age Range | Relevance to Aging |
| :--- | :--- | :--- | :--- | :--- |
| `NCT00092859` | Phase 3, `COMPLETED` | Obesity (2-year, 1 mg/day context) | ≥18 yrs (no upper cap) | Metabolic/obesity only; not aging-specific |
| `NCT00092872` | Phase 3, `COMPLETED` | Obesity (1-year, 1 mg/day) | 18–65 yrs | Adult metabolic; excludes >65 yrs |
| `NCT00533598` | Phase 2, `COMPLETED` | Obesity | 21–65 yrs | Adult metabolic; excludes >65 yrs |
| `NCT00533481` | Phase 2, `COMPLETED` | Obesity (+ sibutramine/orlistat, 1 mg/day) | 18–65 yrs | Adult metabolic; well tolerated (`PMID: 17712121`) |
| `NCT00482430` | Phase 2, `COMPLETED` | Schizophrenia cognitive impairment (`10 mg QD` x 15 wk) | 21–55 yrs | CNS cognition (non-geriatric) |

**Safety Note**: MK-0557 1 mg/day showed a favorable safety/tolerability profile across large 52-week trials (`n = 1,661` in `PMID: 17011500`; `n = 359` in `PMID: 17426325`; `n = 497` in `PMID: 17712121`) with no serious drug-related AEs reported in abstracts.

---

### 4. Verdict & Next-Step Recommendation

- **Verdict**: **`PK_LOW_EXPOSURE`** — Safety is not the blocker, and BBB penetration is well-established, but human `%F`, `Cmax`, and `fu` are undisclosed and the validated chronic dose (`1 mg/day`) targets a `1.6 nM` GPCR with estimated low-nM unbound exposure.
- **Required Validation / Workaround**: (1) Measure experimental human recombinant `EPHX2` `IC50`; (2) if `IC50` is >10 nM, assess dose escalation toward `10–25 mg/day` (already clinically explored short-term in `NCT00482430` / `PMID: 17011500`) alongside human plasma `Cmax`/`fu` characterization.