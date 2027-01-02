<!-- task_key=evidence_refresh:otc:heat_killed_lactococcus_lactis_plasma_lc_plasma:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed checks through early January 2027 confirm that **Tier 3** remains appropriate for **Heat-Killed *Lactococcus lactis* Plasma (LC-Plasma / JCM 5805)**. No new human aging, immunosenescence, healthspan, or longevity randomized controlled trials (RCTs) and no safety alerts, withdrawals, or retractions emerged beyond the existing record set.

### 1. Existing 2025–2026 Clinical Anchors (Already Indexed)
All three pivotal recent clinical publications are already present in `current_pmids`:
- **PMID 41280892** (*Front Immunol*, 2025; UMIN000054706): Individual participant data (IPD) meta-analysis of 8 RCTs (7 IPD + 1 final report). pDC activation markers were maintained vs placebo (n = 619; CD86 SMD = 0.37, 95% CI 0.17 to 0.57; HLA-DR SMD = 0.47, 95% CI 0.21 to 0.73), with modest reductions in cumulative 28-day cough (n = 555; MD = -0.69 days, 95% CI -1.24 to -0.14) and feverishness (MD = -0.26 days, 95% CI -0.52 to -0.0038). Three authors are Kirin Holdings employees.
- **PMID 41138036** (*Infect Dis Ther*, Dec 2025; PLATEAU, jRCTs071210097): Multicenter double-blind RCT in 100 mild COVID-19 patients (Omicron BA.1, 14 days). **Primary endpoint** (total score of 8 subjective symptoms) showed no between-group difference. Secondary findings favored LC-Plasma for earlier SARS-CoV-2 viral load drop on day 4 (p < 0.001), pDC increase on day 8 (p = 0.0498), and absence of smell/taste disturbances on day 13 (p = 0.030). Mild adverse events (diarrhea, cough-variant asthma, urticaria) occurred in 3 patients (5.9%) in the LC-Plasma group. Kirin-funded/affiliated.
- **PMID 42188850** (*Trop Med Infect Dis*, May 2026): Double-blind, placebo-controlled RCT in Vietnamese healthcare-associated adults (4 weeks). Reduced cumulative days of fever and fatigue, accompanied by increased ISG/MxA expression in PBMCs. Kirin-funded (one Kirin author).

### 2. Newly Verified 2024–2026 Mechanistic & Ex Vivo Additions (`new_pmids`)
Four peer-reviewed studies not in `current_pmids` strengthen mechanistic specificity without altering human clinical tiering:
- **PMID 42964843** (*iScience*, Nov 2026): Identifies BDCA2-dependent phagocytosis as the C-type lectin receptor pathway mediating strain-specific uptake and TLR9-dependent IFN-α induction in human pDCs. All authors employed by Kirin Holdings; patent applications filed.
- **PMID 41373723** (*Int J Mol Sci*, Nov 2025): Supernatant from LC-Plasma-stimulated human PBMCs dose-dependently inhibited H1N1 (A549) and SARS-CoV-2 (Huh-7) replication via MxA/ISG induction. Kirin-funded; one Kirin author.
- **PMID 41156721** (*Microorganisms*, Sep 2025): Comparative assay of five commercial heat-killed postbiotics; only LC-Plasma was actively phagocytosed by pDCs and induced measurable IFN-α (73.8 ± 2.5 pg/mL) at the recommended daily dose. Authors declared no conflicts of interest.
- **PMID 39597693** (*Microorganisms*, Nov 2024): LC-Plasma-stimulated human PBMCs inhibited dengue, chikungunya, and Zika virus replication in Huh-7 cells via IFN-α/ISG signaling. Kirin-funded.

### 3. Additional Context & Safety Review
- **Safety / Regulatory**: No active safety alerts, bans, or regulatory warnings were found for LC-Plasma / JCM 5805 in 2024–2026 web or PubMed searches. A Dec 2024 corrigendum (**PMID 39490382**, *Clin Immunol*) updated the 2013 foundational JCM 5805 paper.
- **Uncited older records noted (not added to 2024–2026 `new_pmids`)**: **PMID 34960061** (*Nutrients*, Dec 2021; n = 320 dengue-like symptoms RCT, Kirin-funded), **PMID 33803200** (*Microorganisms*, Mar 2021; n = 70 skin microbiome RCT, Kirin-employed authors), and **PMID 29964182** (*Exp Gerontol*, Oct 2018; mouse immunosenescence alongside indexed **PMID 29605632**).

### 4. Rationale for Retaining Tier 3
Direct lifespan/senescence evidence remains preclinical (murine), the largest symptomatic COVID-19 RCT (PLATEAU) missed its primary endpoint, cold-symptom reductions are modest, and most clinical and mechanistic literature carries Kirin Holdings funding or authorship. Tier 3 accurately reflects supportive, strain-specific innate immune evidence with limited aging-endpoint validation and strong sponsor concentration.

```json
{
  "new_pmids": [
    "42964843",
    "41373723",
    "41156721",
    "39597693"
  ]
}
```