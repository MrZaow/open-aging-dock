<!-- task_key=supplement_red_team:n_3_docosapentaenoic_acid_n_3_dpa_purified | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `APPROVE` (Tier 4)

**Candidate:** `n_3_docosapentaenoic_acid_n_3_dpa_purified` (`n-3 Docosapentaenoic Acid (n-3 DPA, purified)`)  
**Proposed Tier:** 4 — **Confirmed.** Purified n-3 DPA has only tiny, ultra-short-term (single meal to 7-day) human biomarker/pharmacokinetic crossover studies and zero clinical health or aging endpoint trials.

---

### 1. Live PubMed Verification (8/8 Staged PMIDs Valid)

Every staged PMID was independently verified via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` abstracts. **No hallucinated or mismatched PMIDs were found.**

| PMID | Source / Date | Verification Result |
| :--- | :--- | :--- |
| `41956323` | *Am J Clin Nutr* (2026 Jun) | **Accurate.** 28-d crossover (n=12, 19–34 y, fish oil containing 0.2 g/d n-3 DPA); plasma n-3 DPA half-life **6.4 ± 5.3 d** (turnover 6.0 ± 2.9 nmol/mL/d). |
| `27461565` | *FASEB J* (2016 Nov) | **Mostly accurate (minor omission).** 7-d double-blind crossover (pure n-3 DPA vs EPA vs olive oil); DPA raised RvD5n-3DPA and MaR-1, plus **19,20-dihydroxy-DPA** and n-6-derived **15-keto-PGE2** (omitted in staged summary). |
| `23433939` | *Prostaglandins Leukot Essent Fatty Acids* (2013 Apr) | **Accurate.** Double-blind crossover test meal in healthy women; pure DPA reduced postprandial chylomicronemia vs EPA/olive oil, entered chylomicron TAGs, with very limited conversion to DHA and no 5-h EPA rise. |
| `33315722` | *Curr Opin Clin Nutr Metab Care* (2021 Mar 1) | **Accurate.** Review notes only two human studies with pure n-3 DPA at **1–2 g/day**, increasing blood lipid fractions within **3–4 days**. |
| `30716358` | *Biochimie* (2019 Apr) | **Valid.** Review of n-3 DPA metabolism, lipid mediators, and pharmacology; included in `pmids`/`refs` but not cited inline. |
| `20655949` | *Prog Lipid Res* (2011 Jan) | **Valid, slightly dated.** Early review describing limited DHA conversion and retroconversion to EPA (predominantly preclinical/in vitro as of 2011). |
| `26247967` | *Nutrients* (2015 Aug 4) | **Valid, mixed oil only.** Cross-sectional/EPA+DHA fish oil & ethyl ester dose-response (not purified n-3 DPA). **Missing from `refs` array.** |
| `31829100` | *Circ Res* (2020 Jan 3) | **Valid, mixed oil only.** Enriched marine oil SPM study (NCT03347006; not purified n-3 DPA). **Missing from `refs` array.** |

---

### 2. Missed Human RCTs Found on PubMed (Recommended Additions)

1. **`PMID 22729967`** (*Eur J Nutr*, 2013 Apr): Double-blind randomized crossover, n=10 women, **8 g total pure n-3 DPA or EPA over 7 days** (~1.14 g/d) vs olive oil. Raised DPA in plasma PL (2-fold) and TAG (2.3-fold, day 4), **and retroconverted to EPA** in TAG (3.1-fold, day 4) and CE (2.0-fold, day 7), plus DHA in TAG (3.1-fold, day 4); RBC PL DPA unchanged.
2. **`PMID 31740197`** (*Prostaglandins Leukot Essent Fatty Acids*, 2020 Jul): Double-blind crossover, n=12 healthy women, **1 g/d pure EPA, DPA, or DHA for 6 days** vs olive oil. DPA raised both DPA and **EPA in RBC PL** over 6 d and CE EPA at day 6, plus plasma S1P (P=0.025) and 15-deoxy-Δ12,14-prostaglandin A1 (P=0.034).
3. **Note on `PMID 28391875`** (*J Clin Lipidol*, 2017 Jan–Feb): 14-day open-label crossover (n=42, TG 200–400 mg/dL) with **MAT9001 (EPA+DPA mix)** vs EPA-EE lowered TG (−33.2% vs −10.5%). Do **not** cite as purified n-3 DPA efficacy.

---

### 3. Safety, EFSA/NIH Limits & LiverTox Audit (Replacing Unverified Placeholders)

- **EFSA:** Insufficient data to establish a formal Tolerable Upper Intake Level (UL) for EPA, DHA, or DPA (individually or combined). Long-term supplemental **EPA+DHA combined up to ~5 g/day** raises no safety concerns in adults (EPA alone up to 1.8 g/d; DHA alone up to ~1 g/d). **No separate safe supplemental intake is established for purified n-3 DPA alone.**
- **NIH ODS / IOM / FDA:** IOM set **no UL** for EPA, DHA, or DPA (only AI for ALA). FDA advises **≤ 3 g/day combined EPA+DHA** (≤ 2 g/day from supplements); AHA advises clinician oversight > 3 g/day.
- **Bleeding risk:** Large omega-3 meta-analyses show no significant increase in overall/major bleeding at standard doses (even with antithrombotics), while high-dose purified EPA (4 g/d) shows a modest (~0.6% absolute) rise in minor bleeding. For **pure n-3 DPA**, antiplatelet potency is primarily preclinical (`20655949`), warranting precautionary discussion with anticoagulants/antiplatelets or surgery.
- **NCBI LiverTox (`Omega-3 Fatty Acids`):** Likelihood Score **E** (*unlikely cause of clinically apparent liver injury*); no standalone purified n-3 DPA monograph exists.

---

### 4. Framing Check & Required Pre-Publish Copy Fixes

Framing is **properly conservative** with zero efficacy hype or prescriptive dosing. Before pushing live, apply these targeted edits:
1. Replace `"(mémoire, non vérifié)"` / `"(memory, not verified)"` in `safety_fr`/`safety_en` with the verified EFSA, NIH/IOM/FDA, bleeding, and LiverTox (Score E) findings above.
2. Update `pk_liver_fr`/`pk_liver_en`: retroconversion of n-3 DPA to EPA is now documented **in humans** (`PMID 22729967`, `PMID 31740197`), not only in animals.
3. Add `15-keto-PGE2` (n-6-derived) and `19,20-dihydroxy-DPA` when summarizing `PMID 27461565` so lipid mediator shifts are reported without pro-resolving cherry-picking.
4. Add `PMID 26247967` and `PMID 31829100` to `refs` (or remove them from `pmids` if restricting strictly to purified n-3 DPA), noting they used mixed marine oils.