<!-- task_key=evidence_refresh:otc:polydextrose_litesse_soluble_fibre:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) and regulatory verification were completed because the pre-fetched PubMed feed hit HTTP 429. All 6 existing PMIDs (`30791557`, `30029461`, `37321430`, `39494600`, `42489745`, `43172510`) remain valid and un-retracted, and no 2024–2026 evidence justifies changing **Tier 3**.

### 90-Day / 2024–2026 Adult Clinical Watch
- **Already indexed DISC 2x2 factorial RCT outputs (healthy adults, 50 days, 12 g/d Litesse Ultra polydextrose [PDX] and/or resistant starch [RS]):**
  - **PMID 39494600 (Dec 2024, *Br J Nutr*):** n = 58 paired samples; null on stool alpha/beta diversity, genus relative abundance, and faecal/plasma/urinary microbial metabolites (some enterotype transitions under DMM clustering).
  - **PMID 42489745 (Jul 2026, *Eur J Nutr*):** Plasma n = 74, faeces n = 50; unlike RS, PDX did not alter plasma bile acid (BA) concentrations or total faecal BAs, but increased faecal primary BA proportion (p = 0.012) and reduced secondary BA transformation ratios (p < 0.05).
  - **PMID 43172510 (Dec 2026, *Clin Nutr ESPEN*):** Secondary analysis (~12 g/d for 50 days); no effect on plasma 7α-hydroxy-4-cholesten-3-one (C4; p > 0.05), BA pool hydrophobicity (Heuman index; p > 0.05), or plasma FGF19 (p > 0.05), indicating no impact on total primary BA biosynthesis.
- **No additional adult human RCTs or adult meta-analyses** were found in 2024–2026 beyond the indexed DISC reports. Other 2025–2026 clinical entries involve **infant-formula** blends (e.g., PDX + GOS ± lactulose in *BMC Pediatr* 2026, PMID 41527066; infant-growth GRADE SR/MA in *Nutr Res* 2025, PMID 40215676) or preclinical models (mouse *Klebsiella pneumoniae*, rat periodontitis, DSS colitis, loperamide constipation), which are outside adult OTC aging/metabolic indications and therefore excluded from `new_pmids`.

### Existing Adult Constipation RCTs (Already Indexed)
- **PMID 30029461 (2018, *Nutrients*):** n = 128 chronic constipation, 8–12 g/d PDX for 4 wk; primary outcome (transit time at 2 wk) was null, with no stool frequency/consistency change; 8 g/d improved PAC-SYM rectal (2 wk p = 0.041; 4 wk p = 0.049) and stool (4 wk p = 0.029) scores.
- **PMID 30791557 (2019, *Nutrients*):** n = 192 Rome III functional constipation, 4/8/12 g/d for 2 wk; baseline cohort was insufficiently constipated (CTT 42 h, 8.7 BMF/wk), though 12 g/d increased bowel movements and improved secondary inventory outcomes at Day 15 vs baseline with no serious adverse events.
- **PMID 37321430 (2023, *J Ren Nutr*):** n = 28 enrolled (25 completed) hemodialysis patients, 12 g/d for 2 mo; improved PAC-SYM faecal domain (p = 0.004) and PAC-QoL concerns (p = 0.02); null on biochemical/inflammatory markers; no adverse effects.

### Newly Added Adult Systematic Reviews & Meta-Analyses (`new_pmids`)
Four verified adult human reviews absent from `current_pmids` reinforce the Tier 3 rating:
- **PMID 33767108 (2021, *Am J Gastroenterol*, Rao SSC et al.):** OTC chronic-constipation SR (≥4-wk RCTs, 2004–2020; 41 included); graded polydextrose **Grade I (insufficient evidence)** vs Grade A (PEG, senna) and Grade B (psyllium).
- **PMID 30621363 (2019, *Foods*, Salleh SN et al.):** Soluble-fiber energy intake SR/MA in healthy adults; PDX pooled Cohen's d = -0.36 (smaller than guar gum -0.90, β-glucan -0.44, alginate -0.42); 25 g liquid dose reduced energy intake (p = 0.01); high risk of bias noted.
- **PMID 25510531 (2015, *Appetite*, Ibarra A et al.):** PRISMA SR/MA; mid-morning PDX reduced ad libitum lunch EI (6 studies, SMD = 0.35, p < 0.01, I² = 0) with no pooled rest-of-day or total daily EI effect (3 studies; linear regression daily slope -0.35%/g/d, p < 0.05).
- **PMID 26784221 (2016, *Nutrients*, Ibarra A et al.):** PRISMA SR/MA of appetite VAS iAUC (7 studies); modest reduction only in satiation Desire to Eat (SMD = 0.24, I² < 0.01, p = 0.018), no other significant subjective appetite outcomes.

### Safety & Regulatory Status
No FDA or EFSA safety alerts or ingredient recalls were identified for polydextrose (E 1200) in 2024–2026. EFSA's additive re-evaluation confirmed no safety concern for reported food uses, while prior EU Article 13(5) health-claim submissions for normal defecation were not substantiated. Adult RCTs report good tolerability without serious adverse events.

### Recommendation
Keep **Tier 3** unchanged and append the 4 verified adult systematic reviews/meta-analyses (`33767108`, `30621363`, `25510531`, `26784221`) to `pmids`.

```json
{
  "new_pmids": [
    "33767108",
    "30621363",
    "25510531",
    "26784221"
  ]
}
```