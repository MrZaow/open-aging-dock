<!-- task_key=evidence_refresh:otc:alpha_linolenic_acid_ala_rich_oil_supplement:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: Tier 3 — CONFIRMED

**Refresh scope & pre-fetch note:** Because the pre-fetched recent PubMed query returned HTTP 429 (leaving only 6 broad hits, of which only PMID 43103710 is directly relevant to human ALA biology), live rate-limited NCBI PubMed `esearch`, `esummary`, and `efetch` queries covering 2024–2026 were executed alongside web checks for FDA/EFSA regulatory updates. All 8 `current_pmids` were also verified via `esummary.fcgi`. No new landmark hard-endpoint RCT or regulatory safety alert warrants upgrading or downgrading Tier 3.

### New Human Evidence (2024–2026)

1. **Lipid profile (SR & dose-response meta-analysis of RCTs):**
   - **PMID 42920971** (*Avicenna J Phytomed*, 2026; 36 RCTs, n = 1,959): Flaxseed oil reduced triglycerides (WMD: -8.04 mg/dL; 95% CI: -15.63 to -0.45; p = 0.038), with larger effects in trials <12 weeks (-16.86 mg/dL; p = 0.005) and obese adults (-18.29 mg/dL; p = 0.03), and increased HDL-C when baseline HDL-C ≤40 mg/dL (+1.35 mg/dL; p = 0.01). Overall TC (-1.15 mg/dL; p = 0.62), LDL-C (+1.01 mg/dL; p = 0.41), and HDL-C (+0.1 mg/dL; p = 0.88) were null, with non-linear dose-response signals for FO/ALA on LDL-C (p = 0.039) and TC (p = 0.027). Consistent with existing lipid review PMID 32643951.

2. **Vascular & endothelial biomarkers (meta-analyses and RCTs):**
   - **PMID 41493572** (*J Am Nutr Assoc*, 2026; 20 RCTs, n = 1,208): Omega-3 supplementation (0.3–4.7 g/day) had no significant effect on PWV; AIx improved overall, and FMD gains were larger for marine EPA/DHA than for ALA.
   - **PMID 42899341** (*Food Funct*, 2026; network MA, 48 RCTs, n = 2,719): In CVD/hypertension, no intervention reached significance for AIx (ALA was among the largest numerical improvements).
   - **PMID 42601880** (*Front Nutr*, 2026; n = 120 healthy Japanese adults with cold sensitivity, 1.27 or 2.03 g/day ALA for 12 wk): Improved post-cold skin surface temperature (low dose p = 0.014; high dose p = 0.061). Overall FMD was null (p = 0.128 / 0.412), with nominal improvement only in the baseline FMD <6% subgroup (p = 0.038 / 0.043). High-dose ALA raised serum EPA (p = 0.013) and DPA (p = 0.035).
   - **PMID 40754213** (*J Nutr*, 2025; n = 120 middle-aged Japanese females, 0.97–2.13 g/d ALA, 12 wk): Null on primary TEWL and fatigue; exploratory baPWV fell across ALA groups (p = 0.008–0.068). Post hoc analysis (**PMID 41788682**, *Front Nutr*, 2026) linked serum ALA—not intake—to lower baPWV (p = 0.027; β = -2.45).
   - **PMID 42132779** (*Food Funct*, 2026; 4.8 g/d perilla oil, 8 wk, healthy smokers): Prolonged collagen-induced ADP-closure time (p = 0.045), reduced TNF-α (p = 0.027) and TBX21 (p = 0.022) mRNA, and raised plasma EPA (p = 0.019).

3. **Clinical & genetic context (confirming existing caveats):**
   - **PMID 43103710** (*J Nutr*, 2026; 7 European cohorts, n = 7,037): FADS1 rs174561 C allele associated with higher circulating ALA (β = 0.059; 95% CI: 0.031, 0.087) and LA (β = 0.038) and lower GLA (β = -0.130) plus downstream AA, EPA, and DHA proportions. Reinforced by **PMID 40958088** (*Lipids*, 2026; 45 studies), showing high-ALA vegetarian/vegan diets still exhibit reduced EPA/DHA status.
   - **PMID 38726572** (*Ther Apher Dial*, 2024; hemodialysis): Lower TG (-85.78 mg/dL) and CRP (-2.66 mg/L) with extreme heterogeneity (I² >92%), echoing CKD review PMID 35341608.
   - **PMID 38992480** (*Complement Ther Med*, 2024; 64 flaxseed trials mixing whole seed, lignans, and oil) showed modest weight/BMI/WC reductions (-0.63 kg / -0.24 kg/m² / -1.43 cm), while noting purity testing in only 3 trials and no heavy-metal reporting. **PMID 42529699** (*J Nutr Metab*, 2026; n = 104 elderly T2DM) reduced hs-CRP (-0.98 μg/mL) but is confounded by co-administered high-dose vitamin D3.

### Safety & Regulatory Watch

No new FDA or EFSA safety alerts or restrictions on ALA or flaxseed oil were identified. EFSA's authorized cholesterol-maintenance claim (2 g/day ALA) remains unchanged, and historical prostate-cancer hypotheses remain unconfirmed (consistent with Alpha Omega PSA data, PMID 24349086).

### Conclusion

No new hard-endpoint mortality/cardiovascular RCT alters the balance of evidence relative to PMID 20929341 and PMID 34645650. Updated 2024–2026 human data reinforce a modest cardiometabolic/vascular surrogate profile limited by interindividual FADS1 conversion—confirming **Tier 3**. Suggested additions (`new_pmids`): `42920971`, `41493572`, `42601880`, `43103710`.

```json
{
  "new_pmids": [
    "42920971",
    "41493572",
    "42601880",
    "43103710"
  ]
}
```