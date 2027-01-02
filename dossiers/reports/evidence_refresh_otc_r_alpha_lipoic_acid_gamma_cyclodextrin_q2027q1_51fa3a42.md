<!-- task_key=evidence_refresh:otc:r_alpha_lipoic_acid_gamma_cyclodextrin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Watch — R-Alpha-Lipoic Acid / γ-Cyclodextrin (Tier 3, OTC)

**Search Note:** Because the automated pre-fetch encountered NCBI `HTTP Error 429: Too Many Requests`, live NCBI PubMed E-utilities searches (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) were executed with rate-limiting backoff covering 2024–2027 publications on cyclodextrin-complexed α-lipoic acid (ALA), R-ALA human trials, randomized trials/meta-analyses, NELL1 membranous nephropathy, insulin autoimmune syndrome (IAS), and aging/mortality endpoints. All 8 `current_pmids` were re-verified alongside candidate new records.

#### 1. Formulation & Longevity Evidence Gap
- **R-ALA / γ-Cyclodextrin specifically:** No new 2024–2027 human pharmacokinetic or clinical trials testing the R-ALA/γ-cyclodextrin complex were identified. The closest 2026 formulation study (`PMID:42514861`, *Pharmaceutics*) evaluated hydroxypropyl-β-cyclodextrin (HPβCD) inclusion complexes purely in vitro/in silico (near-complete dissolution within 5 min vs ~66% free ALA at pH 7.4; 88–90% stability retention at 6 months, 40 °C/75% RH vs 36% free ALA), providing no new human bioavailability proof for γ-CD.
- **Longevity / hard aging endpoints:** Zero 2024–2027 RCTs or meta-analyses evaluated ALA for mortality, healthspan, lifespan, or frailty.

#### 2. New Human Clinical & Meta-Analytic Evidence (2026, general ALA)
- **Cardiometabolic risk factors (`PMID:41077538`, Feb 2026, *Nutr Metab Cardiovasc Dis*, 63 RCTs through May 2025):** Dose-response meta-analysis showed modest, statistically significant reductions in HOMA-IR (WMD -0.74, 95% CI -1.17 to -0.31), fasting glucose (-5.28 mg/dL), HbA1c (-0.40%), fasting insulin (-1.70 mU/mL), body weight (-0.64 kg), fat mass (-1.42 kg), waist circumference (-1.10 cm), BMI (-0.27 kg/m²), total cholesterol (-3.91 mg/dL), and triglycerides (-2.90 mg/dL), with **no substantial effect** on LDL-C, HDL-C, or blood pressure. This refines but aligns with the existing 2025 *BMJ Open* overweight/obesity meta-analysis (`PMID:40180416`).
- **NAFLD null synthesis (`PMID:41917882`, Mar 2026, *BMC Endocr Disord*, 7 RCTs, n = 414):** No significant improvement over placebo in liver enzymes, lipids, glycemic indices, adipocytokines, or obesity measures overall or in subgroup/sensitivity analyses.
- **Diabetic peripheral neuropathy (`PMID:42643396`, 2026, *Front Neurol*, Bayesian NMA of 9 RCTs, 600–1,800 mg/d):** CINeMA/sensitivity analyses exposed severe within-study bias behind apparent superiority of sequential ALA; IV ALA ranked best for acute TSS/NIS relief, whereas oral ALA retained support for distal lower-limb impairment (NIS-LL, I² = 0%, SUCRA 97.4%). Consistent with tempered expectations from the Cochrane review (`PMID:38205823`). Corroborating phase IV data (`PMID:42056717`, Jul 2026, OPTIMUM, n = 151, 480 mg/d ALA) showed pregabalin monotherapy (150 mg/d) was non-inferior to pregabalin + ALA for painful DPN (LSM difference 3.46 mm, 95% CI -4.94 to 11.87).
- **Previously captured landmark trial:** The 24-month Phase 2 progressive MS RCT (`PMID:41397213`, Jan 2026, *Neurology*, NCT03161028, 1,200 mg/d LA) is already cited; it missed its walking-speed endpoint and reported higher discontinuation (37% vs 17%) and more proteinuria.

#### 3. Safety Watch Update
- **Insulin autoimmune syndrome (`PMID:43200105`, Dec 2026, *Diabetol Metab Syndr*):** Pooled analysis of 66 published ALA-induced IAS cases—predominantly middle-aged/elderly females, mainly from Asia (Japan, China)—with typical onset 1 week to 1 month and ~half showing insulin >1,000 µU/mL. Discontinuation is the cornerstone of management and prognosis is generally favorable. Supported by a 2026 clinical review highlighting HLA-DRB1*04:06/04:03/04:04 susceptibility (`PMID:42662728`). These quantify rather than overturn the already-cited EFSA opinion (`PMID:34122657`).
- **NELL1 membranous nephropathy (`PMID:42388959`, Jun 2026, *Cureus*):** Single case (56-year-old female, 600 mg/d ALA for 3 months) with complete resolution of proteinuria 5 months after stopping ALA without immunosuppression, echoing the already-cited multicenter series (`PMID:38707817`).

#### 4. Verdict
**CONFIRMED (Tier 3):** Existing classification and safety cautions remain well calibrated. Modest cardiometabolic signals are balanced by null NAFLD and MS walking outcomes, lack of hard longevity data, no new human γ-CD trial evidence, and known rare immune-mediated adverse events (IAS, NELL1-MN). Four newly verified PMIDs (`41077538`, `41917882`, `42643396`, `43200105`) are appended for reference freshness.

```json
{
  "new_pmids": [
    "41077538",
    "41917882",
    "42643396",
    "43200105"
  ]
}
```