<!-- task_key=red_team_audit:ephx2_BROAD_02802 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

### Red-Team Verdict: `NEEDS_COUNTER_SCREEN`

**Candidate:** MK-0557 (`BROAD_02802`, `CHEMBL595573`, PubChem CID `11491176`, CAS `328232-95-7` / `935765-76-7`)  
**Target:** Soluble epoxide hydrolase (`sEH / EPHX2`)  
**Prior Assessment:** `PROMISING_NOVEL` (Boltz-2 `77.8%`, `ipTM 0.9805`, consensus `-11.51 kcal/mol`, `3x2 ns` explicit-water MD `STABLE_EXPLICIT` with mean RMSD `2.477 ± 0.443 Å`, `TYR383 95.7%` / `TYR466 60.7%` / `ASP335 37.3%`, MM-GBSA `-40.05 kcal/mol`).

---

### 1. PubMed & ChEMBL Novelty Audit (Pass — Genuinely Novel)
- **Zero sEH/EPHX2 overlap:** PubMed pre-fetch (`pubmed_novelty: []`), EuropePMC, and ChEMBL bioactivity records for `CHEMBL595573` contain **no published link** between MK-0557 and `EPHX2` / soluble epoxide hydrolase inhibition or modulation.
- **Structural caveat:** MK-0557 is a spiro-azaisobenzofuranone cyclohexanecarboxamide (`MW 406.4`, `XLogP 2.6`, `LogD7.4 3.2`, `3` rotatable bonds) rather than a canonical `N,N'`-disubstituted urea sEH inhibitor. While its secondary amide could engage the catalytic triad (`TYR383`/`TYR466`/`ASP335`), computational stability across `3x2 ns` MD does not substitute for biochemical target validation.

---

### 2. Oral Bioavailability, Delivery & Human PK/Dose Realism (Critical Gap)
- **Preclinical oral PK & CNS penetration:** In `PMID:19720539` (`CHEMBL1152582`), MK-0557 (`21j`) showed good metabolic stability (rat hepatocyte `CL = 9.0 mL/min/kg`), low P-gp efflux in LLC-PK1 (`ratio 1.05–1.74`), and oral CNS exposure in rats (`10 mg/kg PO` at 2 h: plasma `1.59 µM`, brain `2.15 nmol/g`, CSF `0.152 µM`). No specialized liposomal/phytosome/sublingual formulation is required for oral absorption.
- **Missing human quantitative PK (`%F`, `Cmax,u`, `PPB`):** Exact human absolute oral bioavailability (`%F`), plasma protein binding, and unbound `Cmax` are **not publicly reported** in `PMID:17011500` or ClinicalTrials.gov (`NCT00092859`, `NCT00092872`, `NCT00482430` all have `hasResults = False`).
- **Low-dose clinical ceiling (`1 mg/day`) vs. sEH potency risk:** Phase 2/3 trials (`PMID:17011500`, `PMID:17426325`, `PMID:17712121`) tested **only `1 mg/day` orally**, selected via PET occupancy (~`98%` central NPY5R occupancy around `1–1.25 mg`) because MK-0557 is ultrapotent on human `NPY5R` (`CHEMBL4561`: `Ki = 1.6 nM`, `IC50 = 1.259–1.3 nM` in `PMID:19720539`, `PMID:20951033`, `PMID:22445286`). At `1 mg/day` for a `406.4 Da` molecule, unbound human plasma `Cmax` is expected to be in the **low-nanomolar range**. Unless MK-0557 inhibits recombinant human `EPHX2` with **single-digit to low-nanomolar potency (`IC50 ≤ 10–50 nM`)**, `1 mg/day` will likely fail to achieve meaningful peripheral sEH occupancy, and higher doses lack 52-week human safety validation.

---

### 3. Regimen, Primary Pharmacology & Safety Fit
- **Regimen Classification:** **`CHRONIC_DAILY_CANDIDATE`** (at `1 mg/day`).
- **Clinical safety & discontinuation reason:** Across large 24- to 52-week obesity trials (`PMID:17011500` `n=1,661`; `PMID:17426325` `n=359` randomized; `PMID:17712121` `n=497`), MK-0557 was generally well tolerated without black-box toxicity or safety-driven termination; Merck discontinued development due to **lack of clinically meaningful weight-loss efficacy** (`1.6 kg` difference vs. placebo over 52 weeks, `p=0.014`). EUbOPEN Incucyte screens (`CHEMBL4689842`) also showed no overt cytotoxicity in HEK-293T, U2OS, or human fibroblasts.
- **On-target & off-target liabilities:**
  1. **Obligate `NPY5R` co-blockade:** Any dose reaching systemic exposure will saturate central `NPY5R` (~98% occupancy at `1 mg/day`), creating potential appetite, metabolic, or neuroendocrine confounding in aging cohorts.
  2. **Secondary off-target (`DRD3`):** EUbOPEN PDSP screening (`CHEMBL5442175` / `CHEMBL5442219`) measured `73.22%` inhibition at `10 µM` (`Ki = 3566.15 nM`) on dopamine `D3` receptor (`DRD3`), low risk at `1 mg/day` but relevant if dose escalation were ever attempted.
  3. **Unpublished AE/QTc granularity:** ClinicalTrials.gov Phase 3 (`NCT00092859`, `NCT00092872`) and Phase 2 schizophrenia (`NCT00482430`) studies have no posted summary adverse-event tables (`hasResults = False`).

---

### 4. Lab & OTC Access
- **CAS:** `328232-95-7` (primary) and `935765-76-7` (verified on PubChem CID `11491176`).
- **OTC / Generic status:** **Not OTC and not an approved generic** (shelved Phase 3 investigational compound).
- **Commercial lab sourcing:** Readily in-stock for biochemical screening via **Cayman Chemical**, **MedChemExpress** (`HY-15411`), **Sigma-Aldrich** marketplace, **Ambeed**, and **ChemScene**.

---

### 5. Recommended Gate Before Further GPU MD Compute
1. **Pause additional GPU MD runs** until wet-lab biochemical potency is established.
2. **Primary assay:** Recombinant human `sEH / EPHX2` enzymatic `IC50` (and selectivity vs. `NPY5R Ki = 1.6 nM`). Advance to deeper MD/PK modeling **only if `EPHX2 IC50` is ≤50 nM** (plausibly achievable near `1 mg/day` human exposure) or if a non-CNS-penetrant/NPY5R-sparing analog series is pursued.