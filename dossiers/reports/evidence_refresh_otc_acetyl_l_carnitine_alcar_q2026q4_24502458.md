<!-- task_key=evidence_refresh:otc:acetyl_l_carnitine_alcar:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary — Acetyl-L-Carnitine (ALCAR), Q4 2026

**Verdict: CONFIRMED (Tier 2 retained).** No new large-scale human RCT with aging, cognitive-incidence, or mortality endpoints, and no new regulatory safety alert on pure ALCAR emerged during the 2025–2026 PubMed watch. Newly indexed literature reinforces the existing Tier 2 profile (modest, condition-specific symptomatic evidence balanced by major pharmacokinetic and TMAO liabilities already captured in `current_pmids`).

#### 1. Key New Human Evidence (Not in `current_pmids`)
- **Mood disorders — PMID `42261369`** (Kumar et al., *Neuropsychiatr Dis Treat*, 2026; `doi:10.2147/NDT.S586506`): Systematic review (n=15 studies: 14 RCTs, 1 open-label) and meta-analysis (n=10) in major depressive disorder (MDD) and bipolar disorder (BD), totaling 809 adults (392 ALC, 417 comparator). Reports significant reduction in depressive symptoms vs placebo, comparable efficacy to standard antidepressants with fewer adverse effects, and enhanced subgroup signals in older adults and treatment-resistant depression. Because sample size and study pool largely overlap the baseline Veronese et al. 2018 meta-analysis (PMID `29076953`; 12 RCTs, n=791; SMD = -1.10, 95% CI -1.65 to -0.56 vs placebo) and authors still call for large longitudinal trials, this strengthens consistency without justifying an upgrade to Tier 1.
- **Chemotherapy-induced peripheral neuropathy (CIPN) — PMID `39952863`** (Jesus Palma et al., *Pain Manag Nurs*, 2025 Jun; `doi:10.1016/j.pmn.2025.01.007`): PRISMA systematic review of 17 RCTs (RoB 2) assessing 15 agents. Concludes ALC yields **inconsistent results** in CIPN, underscoring the need for larger RCTs rather than routine recommendation.
- **Mendelian randomization (pain & cognition) — PMID `42804423`** (Chiu et al., *Eur J Pain*, 2026 Oct; `doi:10.1002/ejp.70407`) & **PMID `40607651`** (Luan et al., *Brain Behav*, 2025 Jul; `doi:10.1002/brb3.70646`): Bidirectional MR (`42804423`, GWAS n=6,128–1,028,947) found no statistically significant causal association between ALC (or L-carnitine) and spinal pain in either direction. Two-sample MR (`40607651`) noted a borderline inverse link between lower genetically predicted ALC and adverse neurocognitive effects (β = -0.02, 95% CI -0.04 to 0, p = 0.04), but **no evidence of association with dementia or brain structure**.
- **Lower-tier / adjunctive studies (reviewed, not promoted to `new_pmids`)**: Uncontrolled retrospective add-on fibromyalgia cohorts — PMID `40299412` (*Biomedicines*, 2025 Mar; n=137 analyzed, VAS 75.9→51.9 and FIQ-R 75.1→53.5, 16.7% mild AEs such as insomnia, shivering, headache, nausea; no PSQI change) and PMID `43030320` (*Nutrients*, 2026 Nov; n=150, multicomponent PEA+ALC+Boswellia+B6+E, high attrition so ALC cannot be isolated). PMID `42253799` (*Gen Psychiatr*, 2026 Jun) broadly reviews 122 mitochondrial-nutraceutical studies in psychiatry without isolating ALC-specific effects.

#### 2. Preclinical & Off-Target Pre-Fetched Records Excluded
- `42376093` (*Open Vet J*, 2026 Mar): Rat model of gemcitabine neurotoxicity (preclinical only).
- `42212264` (heat stroke review), `42142608` (*Epimedium koreanum* renal injury), `41977442` (zebrafish NAC/arsenic), and `41934842` (zebrafish sulfamethoxazole): off-target or non-human.

#### 3. Safety, Pharmacokinetics & Regulatory Check
- The primary metabolic caveat remains the **already-tracked 2025 RCT** (PMID `41243468`, Krims-Davis et al., *Mol Nutr Food Res*, 2025 Dec; `doi:10.1002/mnfr.70316`): oral 0.5–1.5 g ALC showed a 7.7-fold lower ΔAUC than L-carnitine and ~90% conversion of both supplements to TMAO (plasma up to ~50 µM).
- No new 2025–2026 FDA/EFSA safety alert specifically targeting pharmaceutical-grade/pure ALCAR was identified; advisories focus on unregistered or illegally marketed multi-ingredient supplement blends making unauthorized claims.

#### 4. Recommendation
Retain **Tier 2** and append verified PMIDs `42261369`, `42804423`, `40607651`, and `39952863` to the evidence record. Re-evaluate only if adequately powered long-term RCTs in depression, cognition, or neuropathy include cardiovascular/TMAO safety endpoints.

```json
{
  "new_pmids": [
    "42261369",
    "42804423",
    "40607651",
    "39952863"
  ]
}
```