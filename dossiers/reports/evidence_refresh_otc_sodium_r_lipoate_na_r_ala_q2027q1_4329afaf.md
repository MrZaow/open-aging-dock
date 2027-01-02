<!-- task_key=evidence_refresh:otc:sodium_r_lipoate_na_r_ala:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch — Sodium R-Lipoate (Na-R-ALA) (`q2027q1`)

**Verdict: `CONFIRMED` (Tier 3 retained).** Because the pre-fetch encountered NCBI HTTP 429, live rate-limited queries were executed via NCBI Entrez `esearch.fcgi`/`esummary.fcgi`/`efetch.fcgi` on 2027-01-02 (plus regulatory check for EFSA/FDA/Health Canada alerts).

#### 1. Isomer-Specific Evidence (Na-R-ALA / R-Lipoic Acid)
- **Zero new human RCTs (2024–2026):** All 15 PubMed records matching `R-lipoic acid`, `sodium R-lipoate`, `Na-R-ALA`, or `R-lipoate` (Jan 2024–Jan 2027) were preclinical/animal models (including `41880086`, already indexed), enzymatic synthesis, nanoparticle/topical formulations, or a 2020 cellular-model correction notice. Human clinical evidence therefore remains anchored to racemic R/S alpha-lipoic acid (ALA) extrapolated via the existing Na-R-ALA pharmacokinetic study (`18069903`).

#### 2. Key 2026 Racemic ALA Human Evidence (4 newly added PMIDs)
- **Cardiometabolic dose-response meta-analysis — PMID `41077538`** (*Nutr Metab Cardiovasc Dis*, Feb 2026; 63 RCTs through May 2025; PROSPERO CRD420251038360): Modest statistically significant reductions in HOMA-IR (WMD −0.74, 95% CI −1.17 to −0.31; p=0.001), fasting glucose (−5.28 mg/dL; p<0.001), HbA1c (−0.40%; p=0.003), fasting insulin (−1.70 mU/mL; p=0.004), fat mass (−1.42 kg; p=0.012), body weight (−0.64 kg; p=0.002), waist circumference (−1.10 cm; p<0.001), BMI (−0.27 kg/m²; p=0.002), total cholesterol (−3.91 mg/dL; p=0.026), and triglycerides (−2.90 mg/dL; p=0.014). No significant effect on LDL-C, HDL-C, or blood pressure.
- **Progressive MS Phase 2 RCT (negative primary outcome + renal signal) — PMID `41397213`** (*Neurology*, Jan 2026; NCT03161028; 24-mo double-blind RCT, oral LA 1,200 mg/day; analyzed n=54 LA vs 61 placebo, mean age 59.1±8.5 y): Did **not** slow Timed 25-Foot Walk decline (−0.39 vs −0.30 ft/sec; diff −0.08, −0.33 to 0.17). Discontinuation was higher with LA (37% vs 17%). Although whole-brain and deep gray matter volumes appeared stable alongside increased T2 lesion volume, **treatment-related proteinuria** required increasing lab monitoring to every 3 months.
- **DPN Bayesian network meta-analysis — PMID `42643396`** (*Front Neurol*, 2026; 9 RCTs, 600–1,800 mg/day, 3–208 wk): Sensitivity exclusion of high-bias trials removed sequential ALA superiority. IV ALA ranked optimal for acute TSS/NIS; oral ALA remained the sole homogeneous evidence for NIS-LL (I²=0%, SUCRA 97.4%). Consistent with existing Cochrane caution (`38205823`: 6-mo TSS MD −0.16, 95% CI −0.83 to 0.51; moderate certainty), benefits are primarily symptomatic/stage-dependent. Supporting 2026 DPN trials also note symptom relief without nerve conduction/HbA1c gains (`41619689`, 15 studies) and non-inferiority of pregabalin monotherapy vs combination with ALA 480 mg/d (`42056717`, OPTIMUM, n=151).
- **NAFLD meta-analysis (null) — PMID `41917882`** (*BMC Endocr Disord*, Mar 2026; 7 RCTs, n=414): No significant benefit on liver enzymes, lipids, glycemic indices, adipocytokines, or obesity measures across subgroups.

#### 3. Safety & Regulatory Check
- **Insulin Autoimmune Syndrome (IAS / Hirata disease):** No new 2025–2026 FDA/EFSA ban was identified. The foundational EFSA opinion (`34122657`, *EFSA J* 2021;19(6):e06577) stands: ALA likely raises IAS risk in susceptible HLA-DR4 carriers with no established safe threshold dose. The indexed Dec 2026 pooled analysis (`43200105`, 66 cases) and a Sep 2026 narrative review (`42662728`, *Metabol Open*) reinforce vigilance for spontaneous hyperinsulinemic hypoglycemia.
- **High-dose renal note for next editorial cycle:** Consider noting proteinuria monitoring observed at 1,200 mg/day over 24 months in `41397213` during the next routine copy review; overall clinical evidence does not justify changing Tier 3.

```json
{
  "new_pmids": [
    "41077538",
    "41397213",
    "42643396",
    "41917882"
  ]
}
```