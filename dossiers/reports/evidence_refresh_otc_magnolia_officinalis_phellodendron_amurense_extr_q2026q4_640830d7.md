<!-- task_key=evidence_refresh:otc:magnolia_officinalis_phellodendron_amurense_extr:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Decision: Tier 3 Confirmed

A targeted NCBI PubMed watch (2024–2026, verified through `esearch`/`esummary`/`efetch`) and regulatory scan identified **no new human randomized controlled trials (RCTs), no dedicated meta-analyses, and no FDA/EFSA safety alerts or recalls** for the proprietary *Magnolia officinalis* + *Phellodendron amurense* combination (Relora). Existing evidence remains limited to three small pilot/short-term human trials published between 2006 and 2013, supporting retention of **Tier 3** (preliminary/modest evidence).

### Baseline Human Evidence (Unchanged)
- **Talbott et al., 2013 (`PMID 23924268`, *J Int Soc Sports Nutr*)**: 4-week study of Relora vs placebo in 56 moderately stressed adults (35 men, 21 women). Reported lower salivary cortisol exposure (-18%, p<0.05) and improved mood indices vs placebo (Overall Stress -11%, Tension -13%, Depression -20%, Anger -42%, Fatigue -31%, Confusion -27%, Global Mood State +11%, Vigor +18%; all p<0.05). Note: PubMed indexes this record as `Journal Article` rather than `Randomized Controlled Trial`.
- **Kalman et al., 2008 (`PMID 18426577`, *Nutr J*)**: 6-week double-blind placebo-controlled pilot RCT (250 mg TID) in overweight (BMI 25–34.9) premenopausal women aged 20–50 who stress-eat (ITT n=40, completers n=26). Reduced transitory anxiety (Spielberger STATE), but showed no significant differences vs placebo on TRAIT anxiety, salivary cortisol/amylase, sleep quality/latency, appetite, or body morphology. No significant adverse events.
- **Garrison & Chambliss, 2006 (`PMID 16454147`, *Altern Ther Health Med*)**: 6-week double-blind placebo-controlled pilot RCT (250 mg TID) in the same setting and inclusion profile (n=28 completers; higher placebo attrition). Placebo gained 1.5 kg (p<0.01) vs no significant change with extract (p=0.89); gainers (>=1 kg) were 75% control vs 37% treatment (p<0.04). Average cortisol trended nonsignificantly (p<0.15; evening cortisol group x time p=0.06).

Note: ClinicalTrials.gov `NCT02734251` (InterHealth Nutraceuticals, crossover stress-challenge trial of Relora) is listed as completed, with no corresponding PubMed-indexed peer-reviewed RCT retrieved.

### Newly Flagged Watch Evidence (2024–2026)
None of the items below justify a tier change, as none test standardized Relora clinically, but three verified PMIDs sharpen safety/pharmacokinetic context:
1. **Doping / Tested-Athlete Precaution — `PMID 40751788` (2025 Sep, *J Nat Med*)**: Analytical screening of 128 Kampo extract products newly confirmed **higenamine** (WADA-prohibited beta-2 agonist since 2017) and **coclaurine** in *Magnolia* bark, and **coclaurine** in *Phellodendron* bark; coclaurine was metabolized to higenamine in mice and human liver microsomes. Because these findings come from crude Kampo extracts—not standardized Relora capsules—they do not establish contamination of commercial Relora, but warrant batch-verified, anti-doping-tested sourcing for competitive athletes.
2. **Warfarin PK Interaction — `PMID 38465436` (2024, *Curr Drug Metab*)**: Targeted review of herb-warfarin interactions reporting that *Phellodendron amurense* competes with warfarin for plasma protein binding, increasing free warfarin levels and augmenting antithrombotic effect.
3. **Preclinical Update — `PMID 38955265` (2024 Aug, *Ageing Res Rev*)**: Systematic review of preclinical (*in vivo*/*in vitro*) studies on *M. officinalis* neolignans (honokiol, magnolol, 4-O-methylhonokiol, obovatol) in Alzheimer's disease models; concludes human PK, safety, and clinical efficacy remain unproven.

### Safety & Regulatory Check
- No FDA or EFSA recalls or safety alerts specific to Relora (2024–2026) were found.
- No PubMed-indexed oral hepatotoxicity or nephrotoxicity case reports for Relora (2024–2026) were identified. Cosmetic *M. officinalis* bark extract has rare topical contact dermatitis case reports (excluded from `new_pmids` as non-oral).
- Broader PubMed text matching returned one unrelated RNA bioinformatics hit (`41667401`), excluded.

### Recommendation
Maintain **Tier 3** and monitor for publication of `NCT02734251` or independent, adequately powered RCTs. In future copy updates, consider retaining athlete/higenamine and warfarin-interaction cautions.

```json
{
  "new_pmids": [
    "40751788",
    "38465436",
    "38955265"
  ]
}
```