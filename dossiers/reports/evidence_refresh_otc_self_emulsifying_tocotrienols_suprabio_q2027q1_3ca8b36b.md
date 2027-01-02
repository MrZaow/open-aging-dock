<!-- task_key=evidence_refresh:otc:self_emulsifying_tocotrienols_suprabio:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 2)

Although the pre-fetch returned no 2024–2026 records, live NCBI PubMed E-utilities and ClinicalTrials.gov v2 checks identified **4 high-relevance 2025–2026 publications** directly evaluating Tocovid SupraBio / tocotrienol-rich vitamin E (plus several supporting TRF/tocotrienol trials). The net balance **confirms Tier 2**: no upgrade to Tier 1 (two 2026 SupraBio RCTs missed their primary clinical/MRI endpoints, and hard longevity/mortality outcomes remain absent) and no downgrade to Tier 3 (a 2026 meta-analysis strengthens diabetic neuropathy nerve-conduction evidence, a 2025 Tocovid RA RCT is positive, and safety across 12–24 months remains clean).

### 1. New Primary Evidence (`new_pmids`)

- **PMID 43072617** (*Clin Nutr ESPEN*, Dec 2026; 76:105259; `NCT04704063`, confirmed via ClinicalTrials.gov v2 as **Tocovid SupraBio** 200 mg twice daily vs placebo): Multicenter double-blind RCT in Malaysia (n=170 adults with noncirrhotic MASLD; mean age 46 ± 11 y; 60% male; 12 months). **Missed primary endpoint**: ≥30% relative MRI-PDFF reduction occurred in 20/89 (22.5%) vs 11/81 (13.6%) (RR 1.30; 95% CI 0.95–1.77; P=0.134). Exploratory mean PDFF fell modestly vs placebo (−3.05%; 95% CI −5.40% to −0.18%; P=0.036). Metabolic markers and adverse events were similar between groups. Qualifies the earlier 2013 ultrasound-based NAFLD trial (`24373555`).
- **PMID 42005919** (*EClinicalMedicine*, Apr 2026; 94:103853; `NCT04658823` / `EudraCT 2019-002867-23`, confirmed via ClinicalTrials.gov v2 as **HOV-12020 / Tocovid SupraBio**, 1 softgel twice daily vs placebo): Double-blind Bayesian RCT in n=51 genetically confirmed CADASIL patients (median age 58 y; 47% male; 24 months). **Met predefined futility criteria**: treatment failure (stroke, disability progression, or cognitive decline) occurred in 68.0% vs 61.5%, with no secondary or exploratory MRI differences. Well tolerated with no excess adverse events. Contrasts with the 2014 *Stroke* WML trial (`24699052`), indicating no benefit in advanced monogenic small vessel disease.
- **PMID 41528693** (*Hormones (Athens)*, Jun 2026; 25:463–473; PROSPERO `CRD420250653145`): PRISMA systematic review and meta-analysis of 5 RCTs (n=660) of oral tocotrienol-rich vitamin E in diabetic peripheral neuropathy. Improved sural sensory NCV (+1.77 m/s; 95% CI 0.80–2.74), median sensory NCV (+1.53 m/s; 95% CI 0.44–2.63), and tibial motor NCV (+1.47 m/s; 95% CI 0.36–2.58), with unchanged nerve-action-potential amplitudes and HbA1c (MD −0.06%; −0.18 to 0.06) and comparable adverse-event rates. Consolidates `34836025`.
- **PMID 40553171** (*Eur J Nutr*, Jun 2025; 64:227): 6-month double-blind RCT (n=50 active moderate-to-severe rheumatoid arthritis patients on cDMARDs) using **Tocovid** 400 mg/day TRF vs palm olein placebo. Significantly lowered DAS28, joint stiffness, edema, discomfort, and knee pain; well tolerated with no reported side effects.

### 2. Supporting 2024–2026 Context (Non-SupraBio / Unspecified TRF)

- `38916919` (*Nutr Rev*, Feb 2025): Systematic review of 30 palm TRF RCTs (n=2,646 through Dec 2022) supporting anti-inflammatory/lipid-peroxidation effects while noting formulation/dose heterogeneity.
- `42579941` (*Nutr Res*, Sep 2026): Double-blind RCT (n=150 healthy adults, TRF 50–400 mg/day × 2 months) showing higher anti-influenza antibody titers and Th1 IFN-γ response.
- `39840146` (*J Nutr Metab*, 2025; `NCT04900532`): Small CKD RCT (n=33 completed, TRF 300 mg/day × 3 months) showing lower LDL/total cholesterol in HD and lower CRP in non-dialysis CKD.
- `40969603` (*Front Nutr*, 2025): 12-week rice tocotrienols RCT (TheraPrimE, 100 mg/day, n=91) with modest memory/sleep gains but a higher CRP rise in the active arm (p=0.039); no serious adverse reactions.
- `39160468` (*BMC Pediatr*, Aug 2024): Small pediatric NAFLD RCT (n=29, 50 mg TRF/day × 6 months); improved AST/DNA damage/cytokines, while steatosis dropped in placebo rather than TRF.

### 3. Safety & Editorial Note

Across PubMed 2024–2026 queries, **no hepatotoxicity, bleeding, or clinical toxicity alerts** emerged; 12–24 month SupraBio RCTs reported placebo-like tolerability. (Web search returned HTTP 429, so external FDA/EFSA portals were not separately queried.) On the next editorial copy pass, temper strong NAFLD-remission (`24373555`) or cerebrovascular/WML (`24699052`) framing with `43072617` and `42005919`, and cite `41528693` for DPN nerve-conduction gains.

```json
{
  "new_pmids": [
    "43072617",
    "42005919",
    "41528693",
    "40553171"
  ]
}
```