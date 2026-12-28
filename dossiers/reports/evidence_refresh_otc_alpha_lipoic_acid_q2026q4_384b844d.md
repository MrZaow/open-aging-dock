<!-- task_key=evidence_refresh:otc:alpha_lipoic_acid:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Refresh — Alpha-Lipoic Acid (R-ALA / ALA), Q4 2026

**Verdict: CONFIRMED (Tier 2).** Because the pre-fetched PubMed query returned HTTP 429, 2024–2026 randomized trials, meta-analyses, and safety records were retrieved and verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`. Existing anchor **PMID 37630823** (Hsieh et al., *Nutrients*, 2023; 10 RCTs, n = 1,242) reported oral ALA improvements in diabetic sensorimotor polyneuropathy (DPN) Total Symptom Score (TSS), NDS, and global satisfaction without nerve conduction gains. Recent 2026 literature reinforces Tier 2 (supportive human evidence in symptomatic neuropathy and modest metabolic modulation, no proven geroprotection) while highlighting negative specialty trials and safety signals worth tracking.

#### 1. Cardiometabolic & Neuropathy Evidence (2026)
- **Cardiometabolic dose-response meta-analysis (PMID 41077538; Mohammadi et al., *Nutr Metab Cardiovasc Dis*, Feb 2026; 63 RCTs through May 2025, PROSPERO CRD420251038360):** Modest but statistically significant reductions versus control in fasting glucose (−5.28 mg/dL, p < 0.001), HbA1c (−0.40%, p = 0.003), HOMA-IR (−0.74, p = 0.001), fasting insulin (−1.70 mU/mL, p = 0.004), body weight (−0.64 kg, p = 0.002), BMI (−0.27 kg/m², p = 0.002), fat mass (−1.42 kg, p = 0.012), waist circumference (−1.10 cm, p < 0.001), total cholesterol (−3.91 mg/dL, p = 0.026), and triglycerides (−2.90 mg/dL, p = 0.014). No significant effect on LDL-C, HDL-C, or blood pressure.
- **Diabetic polyneuropathy meta-analysis (PMID 41619689; Salinas et al., *Diabetes Metab Syndr*, Feb 2026; 15 studies included, 12 analyzed):** 19 of 23 outcomes favored ALA, notably TSS paresthesia (SMD −1.04; 95% CI −1.24 to −0.84), TSS numbness (SMD −0.23; 95% CI −0.44 to −0.01), and HPAL pain score (SMD −1.00; 95% CI −1.15 to −0.85), particularly at 600 mg/day. No significant changes in HbA1c, nitric oxide, sural sensory nerve action potential, or peroneal motor nerve conduction velocity.
- **Route-of-administration network meta-analysis (PMID 42643396; Shen et al., *Front Neurol*, 2026; 9 RCTs):** IV ALA ranked optimal for rapid TSS/NIS relief, whereas oral ALA remained the sole intervention with homogeneous evidence (I² = 0%, SUCRA 97.4%) for distal NIS-LL; apparent sequential superiority was flagged as a high-bias artifact under CINeMA.
- **Combination pain trial (PMID 42056717; Oh et al., *Diabetes Obes Metab*, Jul 2026; OPTIMUM Phase IV open-label RCT, n = 151, 12 wk, NCT04846673):** Pregabalin 150 mg/day monotherapy was non-inferior to pregabalin + ALA 480 mg/day on VAS pain (LSM diff 3.46 mm; 95% CI −4.94 to 11.87). Exploratory cluster analysis favored combination therapy only in shorter-duration DPN (LSM diff 14.79 mm, p = 0.0055).

#### 2. Negative / Null Trials Outside Core Indications
- **Progressive multiple sclerosis Phase 2 RCT (PMID 41397213; Spain et al., *Neurology*, Jan 2026; 24-mo double-blind, NCT03161028; 1,200 mg/day oral LA n = 54 vs placebo n = 61):** Missed primary Timed 25-Foot Walk endpoint (−0.39 vs −0.30 ft/s; diff −0.08, 95% CI −0.33 to 0.17) and had higher discontinuation (37% vs 17%). Whole-brain and deep gray matter volume appeared stable versus decline on placebo, though total T2 lesion volume rose more in LA participants.
- **NAFLD meta-analysis (PMID 41917882; Li et al., *BMC Endocr Disord*, Mar 2026; 7 RCTs, n = 414):** No significant improvements in liver enzymes, lipids, glycemic indices, adipocytokines, or obesity measures across overall or subgroup analyses.

#### 3. Safety & Regulatory Watch
- **Insulin autoimmune syndrome (IAS / Hirata disease) (PMID 43200105; Chen et al., *Diabetol Metab Syndr*, Dec 2026):** Pooled analysis of 66 published case reports (predominantly middle-aged/elderly women; Japan and China highest). Onset usually occurred 1 week to 1 month post-initiation; roughly half exhibited insulin >1,000 µU/mL with sweating, palpitation, and tremor. Withdrawal was foundational (± glucocorticoids), with good prognosis in most cases. Consistent with EFSA's prior Article 8(2) Regulation (EC) No 1925/2006 opinion linking supplemental ALA to IAS in genetically susceptible (HLA-DRB1) individuals without an established safe threshold; EU Annex III deliberations remain unresolved without an enacted ban.
- **Proteinuria at 1,200 mg/day:** The progressive MS RCT (PMID 41397213) reported increased treatment-related proteinuria, prompting quarterly lab monitoring—a dosing safety nuance to monitor in future high-dose reviews.

#### 4. Conclusion
Evidence in 2026 remains aligned with **Tier 2**: modest cardiometabolic and symptomatic DPN support, null results in NAFLD and MS mobility, and manageable but real immune-hypoglycemia (IAS) and high-dose proteinuria monitoring flags. No tier change warranted; add PMIDs `41077538`, `41619689`, `41397213`, and `43200105` to the record.

```json
{
  "new_pmids": [
    "41077538",
    "41619689",
    "41397213",
    "43200105"
  ]
}
```