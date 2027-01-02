<!-- task_key=evidence_refresh:otc:acetylated_and_butyrylated_high_amylose_maize_st:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3)

Live NCBI PubMed (`esearch.fcgi` / `esummary.fcgi` / `efetch.fcgi`) and regulatory web checks conducted through January 2027 confirm that **Tier 3** remains appropriate for Acetylated & Butyrylated High-Amylose Maize Starch (HAMSAB). No completed pivotal human RCTs upgrade efficacy beyond early-phase/mixed clinical evidence, and no FDA, EFSA, or clinical-trial safety alerts downgrade the profile. (Note: the pre-fetched PubMed recent query returned HTTP 429; live searches resolved this gap directly.)

### Status of Existing Core Evidence (`current_pmids`)
- **Hypertension (strongest human signal):** The sole completed Phase II double-blind placebo-controlled crossover RCT (PMID 39196205; `Nat Cardiovasc Res`, Jan 2023; ACTRN12619000916145; n=20, 40 g/day HAMSAB vs placebo for 3 weeks, 3-week washout) reported a clinically relevant reduction in 24-h ambulatory systolic BP without adverse effects, alongside higher acetate/butyrate and SCFA-producing microbiota.
- **Type 1 diabetes (early/pilot):** Alongside PMID 35045871 (`Microbiome`, 2022), the peer-reviewed youth pilot (PMID 39467812; `Diabetes Obes Metab`, Feb 2025; no PubMed abstract) corresponds to medRxiv preprint PMID 38798462 (Jun 2024; n=7 completers, 4-week crossover; safe, increased *Bifidobacterium*/*Faecalibacterium* and plasma hippurate, no stool SCFA change).
- **Exercise & gut barrier (mixed/null performance):** PMID 42581384 (`J Physiol`, Sep 2026; n=12 active men, 7-day HAMS-A/B vs LAMS crossover) raised fecal/serum SCFAs, lowered intestinal barrier damage/permeability markers, and nudged steady-state RER (+0.02, p<0.001), but showed no difference in glucose turnover, muscle glycogen depletion (p=0.613), or 5 km time-trial performance (p=0.816).
- **Colorectal polyposis (analog HAMSB, null ITT):** PMID 40947861 (`Cancer Prev Res (Phila)`, Nov 2025; n=72 randomized, 49 completed, 40 g/day HAMSB vs LAMS crossover in FAP) failed its primary ITT endpoint for global (FC 0.90, 95% CI 0.77–1.06, p=0.218) and small polyps (FC 0.88, 95% CI 0.71–1.10, p=0.267), with only borderline per-protocol/tattoo-one trends (p=0.051 and p=0.074).

### Newly Verified PubMed Additions (`new_pmids`)
- **PMID 42894232 (`Trials`, Jul 2026; ACTRN12625000557437):** GRAINS-BP double-blind randomized crossover placebo-controlled trial *protocol* (target n=29 untreated hypertension ≥140/90 mmHg; twice-daily HAMSA/B shake, 14-day arms, 20-day washout; primary outcome: muscle sympathetic nerve activity; secondary: 24-h BP, microbiome, SCFAs, barrier integrity). No outcome data yet; watch for results to test replication of PMID 39196205.
- **PMID 40804708 (`Clin Exp Allergy`, Nov 2025; ACTRN12617000914369):** OPIA RCT testing butyrylated-only analog HAMSB as adjunct to peanut OIT (n=65 children aged 10–16 y; 12 mo). Null superiority outcome: sustained unresponsiveness after ≥6-wk cessation was 73% (19/26) vs 69% (18/26) (OR 1.21, 95% CI 0.36–4.0, p=0.76) vs 0% (0/13) control. Tolerability matched placebo (GI AEs 73% in both OIT arms; anaphylaxis 15%, 4/26 each).
- **PMID 41305603 (`Nutrients`, Nov 2025; PROSPERO CRD420251157250):** Systematic review and integrative Bayesian meta-analysis (14 studies: 7 observational, 7 RCTs) reporting inverse CRC associations for total SCFAs (OR 0.78, 95% CrI 0.65–0.92) and butyrate (OR 0.63, 95% CrI 0.51–0.77), and larger fecal butyrate gains with HAMSB vs traditional fiber (MD 4.2 vs 2.8 mmol/L). Interpret cautiously given analog/mixed-design scope and null FAP ITT data (PMID 40947861).
- **PMID 41366428 (`J Neuroinflammation`, Dec 2025):** Preclinical mouse TBI study (15% HAMSAB diet, 6 months) reporting attenuated long-term neurologic impairment; mechanistic only, consistent with NOD mouse islet data (PMID 38213620, `iScience`, Jan 2024).

### Safety & Regulatory Watch
Web scans identified no FDA or EFSA safety alerts, recalls, or serious adverse event warnings specific to HAMSAB. Recent reviews (PMID 39023856, `Crit Rev Food Sci Nutr`, 2025; PMID 38304546, `Front Nutr`, 2024) reiterate food-grade acetylated-starch safety background and targeted colonic SCFA delivery. Human tolerability remains favorable across RCTs, supporting retention at **Tier 3** pending completed GRAINS-BP results.

```json
{
  "new_pmids": [
    "42894232",
    "40804708",
    "41305603",
    "41366428"
  ]
}
```