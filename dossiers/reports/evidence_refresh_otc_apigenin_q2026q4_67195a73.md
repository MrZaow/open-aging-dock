<!-- task_key=evidence_refresh:otc:apigenin:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed screening (re-run directly via `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` after the pre-fetch hit HTTP 429) verified all 8 existing PMIDs and retrieved 30 PubMed records (2024–2026) matching apigenin with clinical trial, RCT, systematic review, or meta-analysis tags, plus a broader human-MeSH screen (204 records). No newly published isolated-apigenin human RCT establishes longevity, CD38/NAD+ modulation, or sleep efficacy, and no official FDA or EFSA hepatotoxicity or clinical safety alert was identified. Tier 3 therefore remains accurate.

### Existing Benchmark Context
- **Multi-compound stress/sleep RCT (`PMID 42829807`, *J Int Soc Sports Nutr*, Dec 2026 — already in `current_pmids`)**: Double-blind, placebo-controlled trial in 103 healthy physically active adults randomized for 2 weeks (+ 1-week baseline, 1-week washout) to morning adaptogens (ashwagandha + *Rhodiola rosea*), evening sleep stack (2 g magnesium L-threonate, 200 mg L-theanine, **50 mg apigenin**), both, or placebo. Improvements in weekly perceived stress (p = 0.034), positive affect (p = 0.003), PROMIS sleep-related impairment (p = 0.032), objective WASO (p = 0.047), and PSQI vs AMPM (p < 0.001) were reported in the **morning adaptogen** arm rather than the evening apigenin-containing arm. This does not support upgrading isolated apigenin for sleep.
- **Core prior PMIDs verified live**: Human ADME (`35452808`, 2022), PK/drug interactions (`27766890`, 2017), CD38 inhibition preclinical paper (`23172919`, 2013), sleep/aging review (`38476603`, 2024), and chamomile extract trials for GAD (`19593179`, 2009; `27912875`, 2016) and chronic primary insomnia (`21939549`, 2011).

### Newly Verified 2025–2026 PubMed Evidence (Added to `new_pmids`)
1. **Chamomile Menopause Symptom RCT (`PMID 39836709`, *Menopause*, Apr 2025)**: Triple-blind RCT in 80 postmenopausal women (aged 47–62, Babol City Health Center, Iran) given 100 mg *Matricaria chamomilla* capsules standardized to 1.2% apigenin four times daily (400 mg/day extract; ~4.8 mg/day apigenin) vs placebo for 12 weeks. Total Australian Menopause Association symptom score improved vs placebo (−10.36; 95% CI −13.84 to −6.92; P < 0.001), along with vasomotor (−2.25), psychological (−3.74), locomotor (−2.70), and urological (−1.89) subscores. Two participants in the chamomile group withdrew due to mild side effects (mouth sores, skin spots, itching).
2. **Chamomile Menopause QOL Report (`PMID 41761999`, *J Integr Complement Med*, Sep 2026)**: Appears to report the Menopause-Specific Quality of Life (MENQOL) outcomes from the same 80-participant, 12-week, 400 mg/day (1.2% apigenin) Iranian triple-blind cohort rather than an independent replicate. Vasomotor domain improved (mean difference −0.82; 95% CI −1.25 to −0.39; p ≤ 0.001), whereas psychological, physical, sexual, and overall QOL scores did not significantly differ vs placebo. Same two mild-AE withdrawals (mouth sores, skin spots) were reported.
3. **NHANES Biological Aging Association (`PMID 42119652`, *Exp Gerontol*, Jul 2026)**: Cross-sectional analysis of 8,125 U.S. NHANES participants (2007–2010, 2017–2018) using XGBoost + SHAP to predict accelerated biological aging (KDM AUC 0.931; PhenoAge AUC 0.906). Dietary apigenin ranked among the top five inverse-associated redox-modulating antioxidants (with daidzein, magnesium, zinc, and vitamin E). Authors explicitly note this cross-sectional design reflects non-causal predictive associations.
4. **Preclinical Sepsis Systematic Review (`PMID 41803677`, *Biomarkers*, May 2026)**: Synthesized 30 *in vivo* and *in vitro* studies showing modulation of ROCK/RhoA/NF-κB, PPARγ/miR-21, and KEAP1/Nrf2 pathways, M2 macrophage polarization, and lower IL-6/TNF-α/IL-1β; explicitly concludes human clinical trials are still required. (Other 2024–2025 systematic reviews/meta-analyses — e.g., Alzheimer's *in vivo* `39665306`, brain inflammation `39126572`, colorectal adenocarcinoma `39254067`, lung inflammation `37851868` — remain preclinical.)

### Safety & Regulatory Watch
- No FDA or EFSA hepatotoxicity warnings or systemic clinical safety alerts for apigenin were found for 2024–2026.
- Mild mucosal/cutaneous events (mouth sores, skin spots, itching) caused two withdrawals in the chamomile arm of the 12-week extract RCT (`39836709`/`41761999`), warranting continued botanical sensitivity caution rather than a tier change.

### Conclusion
All new human efficacy evidence remains confounded by whole botanical extracts (chamomile) or multi-compound stacks (`42829807`), and observational aging findings (`42119652`) are non-causal. Maintain **Tier 3** pending dedicated randomized trials of isolated apigenin measuring clinical sleep or CD38/NAD+ endpoints.

```json
{
  "new_pmids": [
    "39836709",
    "41761999",
    "42119652",
    "41803677"
  ]
}
```