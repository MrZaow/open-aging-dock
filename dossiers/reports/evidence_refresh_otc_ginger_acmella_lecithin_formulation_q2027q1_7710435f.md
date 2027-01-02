<!-- task_key=evidence_refresh:otc:ginger_acmella_lecithin_formulation:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Because the pre-fetched PubMed feed returned HTTP 429, live NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`) and Europe PMC queries were executed on 2027-01-02 for 2024–2026 publications targeting `"Mitidol"`, *Acmella oleracea* + *Zingiber officinale*, lecithin/phytosome formulations, knee/joint pain RCTs, and safety/hepatotoxicity/bleeding alerts.

**Key finding:** No new human randomized controlled trials (RCTs), head-to-head trials, or clinical safety alerts directly testing the oral food-grade lecithin formulation of *Zingiber officinale* + *Acmella oleracea* (Mitidol) were published in 2024–2026. The human clinical evidence for the specific oral formulation therefore still rests on the two baseline pilot studies:
- **PMID 32368129** (Rondanelli et al., 2020, *J Pain Res*): single-arm pretest-posttest pilot study (*n*=50, moderate knee OA, 4 weeks, 2 tablets/day) showing within-group reductions in WOMAC, VAS pain, CRP, and ESR without reported side effects (no placebo arm).
- **PMID 35733629** (Poli et al., 2022, *Evid Based Complement Alternat Med*): open-label pilot (*n*=48, chronic pain on medical cannabis, 90 days) combining Mitidol with CoQ10 phytosome (Ubiqsome) and B vitamins (B1, B6, B12), limiting attribution to ginger–Acmella alone.

Accordingly, **Tier 3 remains warranted** and no tier upgrade or core-verdict rewrite is justified.

### Newly Verified 2024–2026 Evidence (Indirect / Contextual)

Four verified PubMed records not in `current_pmids` are flagged in `new_pmids`:
- **PMID 40650269** (Abdul Malik et al., 2025 Jul, *Int J Mol Sci*): PRISMA systematic review (11 studies) of *Acmella* genus plants in musculoskeletal disorders; full-text indexing in Europe PMC references Mitidol and the ginger–*Acmella* lecithin formulation. Concludes *A. oleracea* and *A. uliginosa* have potential in osteoarthritis, while further research is required to establish efficacy, optimal dosing, and safety.
- **PMID 41819387** (Magnano et al., 2026 Apr, *Int J Pharm*): Direct two-botanical formulation study using lipophilic *A. oleracea* and *Z. officinale* extracts in a topical cream (*ex vivo* human skin Franz diffusion cells). Co-administration with *A. oleracea* enhanced [6]-gingerol permeation with no histological alterations; relevant for delivery synergy, though **not** oral lecithin clinical evidence.
- **PMID 40806131** (Zhang et al., 2025 Aug, *Nutrients*): PRISMA Bayesian network meta-analysis (39 RCTs / 42 studies, *n*=4,599) of seven supplements vs placebo in knee OA (searched through Dec 2024). Single-agent ginger showed benefit in some outcomes with no excess adverse events vs placebo, whereas *Boswellia* ranked highest for pain and stiffness.
- **PMID 42448806** (Keyßer et al., 2026 Oct, *Z Rheumatol*): German Society for Rheumatology (DGRh) phytotherapy consensus statement covering 13 medicinal plants including ginger. None can be recommended for inflammatory joint diseases; for degenerative joint disease, rheumatologists need not advise against patient-initiated ginger alongside an appropriate treatment plan.

Additional verified background RCTs/reviews (not added to the 4-ID cap): steamed ginger extract GGE03 RCT (*n*=100, 12 weeks, mild knee OA; **PMID 39212491**, 2024) and fermented supercritical ginger extract RCT (*n*=30, 58 days, 125 mg/day; **PMID 40732990**, 2025) reported symptomatic improvements without new safety signals. A comprehensive *A. oleracea* review (**PMID 41752454**, 2026, *Molecules*) also added no new oral Mitidol RCT.

### Safety Watch

No human hepatotoxicity reports, recalls, or regulatory alerts (FDA/EFSA) were identified for the ginger–*Acmella* lecithin formulation in 2024–2026 PubMed searches. One **preclinical mechanistic flag** merits monitoring: **PMID 41512386** (2026 Feb, *Phytomedicine*) reported ginger-derived compounds inhibiting vitamin K-dependent gamma-carboxylation *in vitro* with in vivo validation in mice, reinforcing standard caution when combining concentrated ginger extracts with anticoagulant therapy.

### Next Trigger for Tier Reassessment

A double-blind, placebo-controlled RCT (ideally *n* >= 60–100, >= 8–12 weeks) testing standalone oral ginger–*Acmella* lecithin formulation (without CoQ10/B-vitamin co-interventions) with standardized WOMAC/VAS endpoints and safety labs would be required to reconsider Tier 3.

```json
{
  "new_pmids": [
    "40650269",
    "41819387",
    "40806131",
    "42448806"
  ]
}
```