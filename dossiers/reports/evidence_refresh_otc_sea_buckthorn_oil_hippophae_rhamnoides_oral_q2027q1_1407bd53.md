<!-- task_key=evidence_refresh:otc:sea_buckthorn_oil_hippophae_rhamnoides_oral:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Verdict: CONFIRMED (Tier 3)

**Scope & search notes:** Because the pre-fetched NCBI request returned HTTP 429, live sweeps were executed directly against NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`, covering 2023–Jan 2027) and Europe PMC (2022–Jan 2027). Direct web search was unavailable (HTTP 429 quota), so non-indexed FDA/EFSA pages were not separately scraped; no regulatory or clinical safety alerts appeared in PubMed/Europe PMC.

#### 1. Baseline Evidence (Current PMIDs — Verified)
- **Metabolic syndrome meta-analysis:** PMID `36043374` (*Phytother Res*, 2022; 15 RCTs) showed reduced triglycerides, total cholesterol, and LDL-C and increased HDL-C (mainly in dyslipidemic subgroups), with no effect on blood glucose, blood pressure, or BMI and high heterogeneity.
- **Vaginal atrophy:** PMID `25104582` (*Maturitas*, 2014 RCT) evaluated oral sea buckthorn oil in postmenopausal women.
- **Dry eye:** PMID `20554904` (*J Nutr*, 2010 RCT) and PMID `21832964` (*Cornea*, 2011 RCT) evaluated oral sea buckthorn oil on tear film osmolarity, symptoms, and fatty acids.
- **Omega-7 pharmacokinetics:** PMID `32140719` (*J Nutr*, 2020 crossover dose-escalation RCT) tested trans-palmitoleic acid-enriched sea buckthorn oil in healthy adults.

#### 2. New 2024–2026 Evidence (Supporting Tier 3)
- **Commercial product variability (PMID `42459804`, *Front Nutr*, 2026):** GC-FID analysis showed commercial sea buckthorn oil supplements had the widest omega-7 variability of tested sources—ranging from 25.5–35.5% palmitoleic acid (32.1–46.8% total omega-7) in berry/pulp oils down to 0.2–8.3% (0.2–11.1% total omega-7) in seed/blended products. Supports OTC standardization caveats rather than a tier change.
- **Isolated omega-7 comparator (PMID `40456315`, *Am J Clin Nutr*, 2025 Nov):** Double-blind RCT in 123 adults (hs-CRP >= 2 mg/L) taking 500 or 1000 mg/day **marine-source** cis-palmitoleic acid (not sea buckthorn oil) for 12 weeks found no significant changes in hs-CRP or secondary/exploratory inflammatory, glycemic, or lipid endpoints vs. placebo.
- **Cardiometabolic synthesis:** Structured narrative review PMID `42796992` (*Nutrients*, 2026 Sep) noted human trials of sea buckthorn berries, puree, juice, and oils show generally small or inconsistent effects on lipids, glycemia, blood pressure, and platelet activity. Separately, a Europe PMC-indexed *Trends in Food Science & Technology* (Feb 2026; PROSPERO `CRD420251079273`, not indexed in PubMed during this check) meta-analysis of 12 RCTs (n = 901; pooled berries, purees, powders, extracts, and oils, 4–12 weeks) reported no significant pooled effects on TC, LDL-C, HDL-C, TG, SBP, or BMI, reinforcing caution against over-interpreting `36043374`.
- **Dermatology / other formulations (non-oral oil or non-oil):**
  - PMID `42075548` (*Medicina*, 2026 Apr): PRISMA systematic review (26 studies) of sea buckthorn extracts/oils in rosacea-relevant skin repair concluded evidence is mostly preclinical, with limited clinical data.
  - PMID `41829976` (*Nutrients*, 2026 Feb): RCT (n = 90, 500 mg/day, 28 days) of a hydroethanolic *H. rhamnoides* fruit extract (non-oil) improved chronic idiopathic constipation with no reported adverse events.
  - PMID `40133564` (*Sci Rep*, 2025 Mar; n = 368) evaluated *topical vaginal* compound sea-buckthorn oil suppositories prior to colposcopy; PMID `42167615` (*Eur J Pharm Biopharm*, 2026 Aug) examined *ocular nano-emulsion eye drops* in preclinical models—neither alters oral OTC efficacy claims.

#### 3. Safety Review
- No 2024–2026 PubMed reports of human hepatotoxicity/DILI, severe bleeding, anaphylaxis, or warfarin interactions were identified (2023–2026 hits were predominantly preclinical hepatoprotection/food science or reviews such as PMID `42073276`).
- Historical context remains unchanged: benign yellow skin discoloration at high intake (PMID `22759730`, 2012 case report), rodent acute/subchronic toxicity data (PMID `28986179`, 2017), and *in vitro* seed-fraction antiplatelet inhibition (PMID `41097151`, 2025) supporting routine theoretical caution with anticoagulants/antiplatelets. Note: non-clinical CYP3A rat paper PMID `32915856` (2020) carries a Retracted Publication flag.

#### 4. Conclusion
Existing **Tier 3** classification remains accurate. No oral sea buckthorn oil RCT warrants upgrading to Tier 2 or downgrading to Tier 4. Four verified PubMed records are recommended for incremental linkage (`42459804`, `40456315`, `42796992`, `42075548`).

```json
{
  "new_pmids": [
    "42459804",
    "40456315",
    "42796992",
    "42075548"
  ]
}
```