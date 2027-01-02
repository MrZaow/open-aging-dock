<!-- task_key=evidence_refresh:otc:scutellaria_acacia_extract_up446:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day PubMed & Regulatory Watch — Scutellaria & Acacia Extract (UP446)

**Scope:** Live NCBI PubMed `esearch` / `esummary` / `efetch` queries (`2024/01/01`–`2027/12/31`) covering `UP446`, `UP326`, `Univestin`, `Flavocoxid`, `Limbrel`, `Scutellaria baicalensis` + `Acacia catechu`, and `baicalin` + `catechin` clinical/safety records, plus web checks for FDA/EFSA safety alerts and clinical trials (2024–2026).

#### 1. Broad 2024–2026 PubMed Yield (3 records total)
- **PMID 39701593 (2025 Aug, *Nutr Neurosci*, ISRCTN16548309) — Already indexed:** Double-blind, placebo-controlled RCT (`N = 85`, 26 males / 59 females, age 43 ± 8 yrs, 4 weeks) testing UP326 (240 mg *S. baicalensis* stem extract + 51 mg *A. catechu* heartwood extract) vs placebo. Significant time effects appeared across cognitive tests (p < 0.001) and energy/fatigue (p = 0.023), with **no between-group differences** vs placebo; BDNF, CRP, and health/safety biomarkers showed no significant differences, and no adverse events were reported. Confirms acceptable short-term tolerability alongside null cognitive efficacy.
- **PMID 39339746 (2024 Sep 18, *Nutrients*) — New (preclinical only):** Mouse study of oral UP446 (100 and 200 mg/kg) in D-galactose-induced immunosenescence (CD-1 mice, quadrivalent flu vaccine challenge) and cyclophosphamide-induced immunosuppression. Reported improved NK/T-cell markers, higher glutathione peroxidase, thymus preservation, reduced NF-κB, and increased serum IgA/IgG. Mechanistically aligned with the indexed human vaccine RCT (PMID 36413261), but animal data do not alter the clinical evidence tier.
- **PMID 43229687 (2026 Dec 22, *Br J Pharmacol*, doi: 10.1111/bph.70808) — New (retraction notice):** Formal retraction of **PMID 19681869** (*Br J Pharmacol* 2009 Aug;157(8):1410-8), an in vitro rat peritoneal macrophage study (*"Flavocoxid, a dual inhibitor of cyclooxygenase and 5-lipoxygenase, blunts pro-inflammatory phenotype activation in endotoxin-stimulated macrophages"*). PubMed XML did not include the retraction reason text. Importantly, PMID 19681869 is **not** in `current_pmids`, and no human RCT or clinical safety paper was retracted. Note: if future atlas copy discusses dual COX-2/5-LOX macrophage mechanisms, avoid citing PMID 19681869.

#### 2. Additional Clinical & Safety Searches
- A targeted query for `baicalin` + `catechin` human trials, meta-analyses, retraction notices, or hepatotoxicity (2024–2027) returned **0** records.
- No new FDA or EFSA safety alerts or approvals were identified for UP446, flavocoxid, or Limbrel in 2024–2026. The historical FDA 2017–2018 enforcement action against Limbrel (drug-induced liver injury, hypersensitivity pneumonitis, pancreatitis; unapproved new drug status) remains the governing regulatory context.

#### 3. Tier 3 Confirmation Rationale
The existing human clinical base in `current_pmids` remains unchanged: small, mostly short-duration RCTs showing modest symptomatic OA support (PMID 24611484, 1-wk vs naproxen, `N = 79`; PMID 19857081, 12-wk safety RCT, `N = 59`; PMID 20972845, post-hoc subset of `N = 220`), one small vaccine-response RCT (PMID 36413261, `N = 50`), and one null cognitive RCT (PMID 39701593, `N = 85`), balanced against DILIN liver-injury cases (PMID 22711078, 4 women aged 57–68 yrs), observational MarketScan comparative safety data (PMID 32305527: 3,337 flavocoxid vs 6,674 NSAID users; hospitalized liver injury aHR 1.16, 95% CI 0.23–6.01; GI bleed aHR 0.49, 95% CI 0.18–1.68), and baicalin PK/interaction constraints (PMID 30209794).

**Verdict: `CONFIRMED` at Tier 3.** Record `new_pmids` `["43229687", "39339746"]` for audit completeness.

```json
{
  "new_pmids": [
    "43229687",
    "39339746"
  ]
}
```