<!-- task_key=evidence_refresh:otc:gastrodia_elata_standardized_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh: *Gastrodia elata* Standardized Extract (Tianma) — OTC

**Verdict: `CONFIRMED` (Tier 3 unchanged)**  
Live NCBI PubMed verification (E-utilities `esearch`, `esummary`, `efetch`) through early January 2027 confirms that **no new prospectively registered, large-scale oral *Gastrodia elata* monotherapy RCTs** for healthy aging/cognition and **no new human hepatotoxicity, DILI, or regulatory safety alerts** have been indexed since the current Tier 3 baseline. Note: web search was temporarily rate-limited (HTTP 429), so non-PubMed agency press releases (e.g., FDA/EFSA) could not be independently cross-checked in this run.

---

#### 1. Baseline Anchor Check (`current_pmids`)
- **PMID `42943254`** (Oct 2026, *Pharmaceuticals (Basel)*): 12-week double-blind RCT of oral *G. elata* extract in adults with subjective memory complaints (n=80 randomized, 76 FAS: 36 active, 40 placebo). Small primary-outcome gain on MoCA-K (+0.72 ± 1.34 vs +0.13 ± 1.07, p=0.034), exploratory gains in delayed recall, K-MMSE, and BDNF; no serious adverse events. Crucially, it was **retrospectively registered** (CRIS KCT0011966, May 12, 2026) and authors characterize findings as preliminary.
- **PMID `40069830`** (Mar 2025, *Crit Care*): Double-blind RCT (n=160 randomized, 155 mITT) of **IV gastrodin** (600 mg twice daily, POD 0–6) post-CABG. Reduced postoperative delirium (19.5% vs 35.9%, RR 0.54, 95% CI 0.32–0.93, p=0.022) and improved discharge (SHR 1.20, p=0.049), without reducing in-hospital POCD (4.0% vs 2.9%); AEs 9.1% (7/77) vs 14.1% (11/78), none drug-related. Hospital parenteral route limits direct OTC extrapolation.
- Older anchor reviews/safety (`36090869`, `32629695`, `34581069`, `43189725`, `32278877`, `26471288`) remain consistent with Tier 3.

---

#### 2. Assessment of Pre-Fetched PubMed Items (2024–2026)
- **PMID `42502270`** (2026, *Neuropsychiatr Dis Treat*): Integrative review/data mining of 31 multi-herb TCM studies for antipsychotic-induced EPS. *G. elata* appears among frequently prescribed herbs alongside *Uncaria rhynchophylla*, *Angelica sinensis*, and *Paeonia lactiflora*. Preliminary, low-certainty, geographically concentrated, multi-herb evidence; does not shift Tier 3.
- **PMID `42401141`** (Dec 2026, *Spectrochim Acta A*) & **PMID `38268760`** (2023, *Front Chem*): Analytical chemistry authentication papers (porcini mushrooms FTIR and *Bletilla striata* decoction pieces). Irrelevant to clinical efficacy/safety; excluded from `new_pmids`.

---

#### 3. Newly Verified Relevant PubMed Additions (`new_pmids`)
- **PMID `42913182`** (Nov–Dec 2026, *Am J Otolaryngol*): Single-center **open-label** RCT (n=100, 4 weeks) of gastrodin acupoint injection (GAI) plus conventional therapy vs conventional therapy alone for SNHL with vertigo. Adjusted differences: PTA −9.58 dB (95% CI −12.55 to −6.61), DHI −13.57 (95% CI −17.52 to −9.63); AEs 10/50 vs 9/50, no SAEs. No sham injection and multi-component background care preclude isolating gastrodin's oral OTC effect.
- **PMID `42569406`** (2026, *Front Neurol*): Bayesian network meta-analysis (46 RCTs, n=9,928, 20 interventions) for cardiac-surgery cognitive outcomes. Gastrodin ranked among the lowest SUCRA values (most favorable) for POD (with intranasal insulin, cognitive training) and POCD (with esketamine, dexmedetomidine)—reinforcing the acute perioperative IV signal rather than chronic oral aging use.
- **PMID `43017677`** (Nov 2026, *Ann Med Surg (Lond)*): Meta-analysis (34 RCTs, n=3,049) of adjunctive **Tianma Gouteng decoctions** in Parkinson's disease reporting symptomatic and biomarker improvements with fewer AEs, but **generally low GRADE certainty** and multi-herb confounding.
- **PMID `43034617`** (Dec 2026, *Integr Med Res*): Open-label crossover PK interaction trial (n=14 healthy volunteers, KCT0008735). Multi-herb Banhabaekchulcheonmatang (BBCT, containing *G. elata*/Tianma) reduced atorvastatin 40 mg Cmax by 24% (AUC unaffected) and 2-OH atorvastatin Cmax/AUClast/AUCinf by 30.2%/14.9%/14.8%. Supports cautious monitoring with concomitant statins, though non-specific to monotherapy.

Additional verified context not added to `new_pmids` (4-ID cap): `39461388` (Jan 2025, *J Ethnopharmacol* — BBCT/HRHDT lowered edoxaban 60 mg Cmax 18.5%–28.1% with unaffected AUC and equivalent aPTT/PT PD), `40083108` (May 2025, *Phytother Res* — stroke plant-extract NMA, 48 RCTs/n=6,599; St. John's Wort, berberine, and ginsenosides led rankings, not gastrodin), and `43005312` (2026, *Front Aging Neurosci* — preclinical anti-inflammatory review).

---

#### 4. Safety Summary & Tier Rationale
No human hepatotoxicity, DILI, or serious adverse event signals were retrieved in PubMed (2024–2027). Minor PK herb-drug interaction signals from Tianma-containing multi-herb formulas (`43034617`, `39461388`) merit standard medication-review caution without triggering a safety downgrade. Evidence remains mixed, predominantly parenteral/perioperative or multi-herb/low-certainty; **Tier 3 is confirmed.**

```json
{
  "new_pmids": [
    "42913182",
    "42569406",
    "43017677",
    "43034617"
  ]
}
```