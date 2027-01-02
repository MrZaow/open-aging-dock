<!-- task_key=evidence_refresh:otc:potassium_citrate:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (Q1 2027 Watch — PubMed 2024–2026)

**Verdict: CONFIRMED at Tier 3** (`potassium_citrate`, OTC alkalinizing organic acid salt).

Targeted PubMed E-utilities searches (`esearch`, `esummary`, `efetch`) plus review of the pre-fetched 2024–2026 records found **no new human fracture-endpoint RCT, DXA bone-density meta-analysis, mortality/longevity trial, or major systemic toxicity withdrawal** warranting a tier change. Note: web search was unavailable (HTTP 429 quota), so regulatory context reflects PubMed-indexed pharmacovigilance (`PMID 42047843`) rather than live agency recall feeds.

### Comparison Against Existing Evidence (`current_pmids`)

- **Bone / aging endpoints (unchanged):** Existing entries cover older BMD/balance RCTs (`PMID 23162100`, `22991267`, `30213095`) and the already-indexed 2026 GRADE meta-analysis/TSA (`PMID 42423994`; 5 RCTs, n = 401 postmenopausal women), which showed a selective reduction in urinary NTX at 1 month (MD −4.05 nmol BCE/mmol Cr; 95% CI −8.05 to −0.05; p = 0.0474) but no significant effects on CTX (3/6 mo) or P1NP (3/6/12 mo), with TSA inconclusive. No newer human bone RCT superseded it. A preclinical LG/J mouse study reporting less age-associated intervertebral disc calcification with oral K3Citrate (`PMID 39930949`, *Aging Cell* 2025) does not affect human tiering.
- **Nephrolithiasis prevention (confirmed):** Complementing `PMID 27915395` (post-SWL RR 0.21) and `PMID 30036516` (CaPhos brushite caveat), the new 2026 narrative review `PMID 42559619` (*Urol Ann*, pre-fetched) frames pivotal recurrent calcium stone RCTs (KCit or K-Mg-citrate) as reducing 3-year recurrence from ~60–80% to 10–30% (ARR ~50%, **NNT ≈ 2**), strongest in calcium oxalate, limited in CaPhos/brushite, and first-line for uric acid/cystine alkalinization. Supporting context: `PMID 42901875` (*BJU Int* 2026, RR ≈ 0.25), `PMID 42682660` (*Clin Kidney J* 2026, magnesium does not supersede potassium citrate), and `PMID 42542789` (*Res Rep Urol* 2026, EUROCYS 2024 preliminary data: only 16.3% achieved target urinary pH).
- **Small / adjunctive 2026 trials (non-tier-changing):**
  - `PMID 42729157` (*Transl Androl Urol* Aug 2026, pre-fetched): n = 8 hypocitraturic crossover (1-week arms: KCit 15 mEq/d vs Crystal Light lemonade vs combination); non-significant differences across citrate (P = 0.8), volume (P = 0.5), pH (P = 0.6), and CaPhos SS (P > 0.9).
  - `PMID 42378339` (*J Urol* Nov 2026, URINE Trial, n = 56): empiric vs selective indapamide + potassium citrate strategy showed no difference in 8-week CaOx or CaPhos supersaturation.
  - `PMID 42439043` (*Magnes Res* Jul 2026, n = 110 single-arm observational): combination Mg-taurate/K-citrate (121 mg Mg / 180 mg K) plus lifestyle counseling lowered ABPM (−11/−8 mmHg), confounded by co-intervention and lack of control arm.

### Newly Verified Safety & Pharmacovigilance Signals (2026)

1. **`PMID 41288308` (Wouda et al., *Nephrol Dial Transplant*, Jan 2026 — RCT):** Direct follow-up to `PMID 37382933`. Acute oral 40 mmol KCl vs K-citrate vs placebo ± 6 weeks lisinopril (10 mg/d) in 18 healthy adults and 9 non-diabetic CKD G3b–G4 patients. Unlike healthy controls (+13 mmol higher urinary Na at 2 h, 95% CI 4–22; P = 0.006 for K-cit), CKD patients lacked potassium-induced natriuresis and experienced higher plasma potassium increases independent of lisinopril.
2. **`PMID 41423090` (Lee et al., *Urology*, Apr 2026 — VHA cohort):** Cox time-varying analysis in urinary stone patients found potassium citrate associated with **hyperkalemia (HR 1.44; 95% CI 1.23–1.69)**, supporting periodic electrolyte monitoring (lower absolute risk than thiazide hypokalemia, 17.3% 2-year predicted probability).
3. **`PMID 42047843` (Ergül et al., *Urolithiasis*, Apr 2026 — FDA FAERS 2014–2025):** First disproportionality analysis (408 unique reports). Signals primarily reflected formulation/administration and GI issues (tablet residue in stool, abnormal solubility, dysphagia, throat irritation, foreign body sensation) rather than novel systemic toxicity; FAERS cannot estimate absolute incidence.

### Excluded Pre-Fetched Records

- `PMID 43201851` and `PMID 42609281`: *H. pylori* bismuth quadruple-therapy trials (bismuth potassium citrate, not alkalinizing K-citrate).
- `PMID 42550246`: rodent *Rhus coriaria* extract model.

### Conclusion

Keep **Tier 3** unchanged. Add `41288308`, `41423090`, `42047843`, and `42559619` as newly verified PMIDs capturing CKD hyperkalemia risk, real-world lab monitoring, FAERS tolerability signals, and calcium-stone NNT quantification.

```json
{
  "new_pmids": [
    "41288308",
    "41423090",
    "42047843",
    "42559619"
  ]
}
```