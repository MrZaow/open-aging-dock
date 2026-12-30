<!-- task_key=evidence_refresh:otc:antrodia_cinnamomea_mycelium:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 retained)

Live NCBI PubMed surveillance covering 2024–2026 across *Antrodia cinnamomea*, *Antrodia camphorata*, *Taiwanofungus camphoratus*, antroquinonol, LEAC-102, Hocena, Antromax, Niuchangchih, and GKB202 identified **no new human randomized controlled trials, Phase II/III readouts, human meta-analyses, or clinical hepatotoxicity/adverse-event alerts**. No urgent FDA or EFSA safety alerts, recalls, or bans were found. Accordingly, the existing **Tier 3** classification remains accurate.

### Baseline Human Evidence (Unchanged)
Existing human data in `current_pmids` remain small, preliminary, and heterogeneously formulated:
- **PMID 32657670** (*J Am Coll Nutr*, 2021): 6-month double-blind RCT in 28 NASH patients (3×420 mg/day mycelium vs starch placebo) reporting lower SteatoTest (0.66 to 0.49, p<0.029), ActiTest (0.46 to 0.30, p<0.029), and TNF-α, with no reported adverse events.
- **PMID 36476310** (*J Diet Suppl*, 2023): 12-week double-blind RCT in 44 subhealth Japanese adults (250 mg/day extract vs placebo) with **null primary per-protocol ALT/AST outcomes** overall; exploratory subgroup ALT improvement appeared only in regular drinkers (>2×/week).
- **PMID 35512765** (*J Am Nutr Assoc*, 2023): First-in-human Phase I dose-escalation trial of botanical extract LEAC-102 (n=18, 597.6–2988 mg/day for 1 month; MTD 2988 mg/day, one urticaria event), normal biochemistry, and exploratory dose-dependent increases in NK, NKT, and dendritic cells.

### New 2024–2026 Evidence Verified via PubMed
- **Pre-fetched (already in `current_pmids`) — PMID 42587981** (*Foods*, 2026 Aug 3): Solid-state fermented *A. cinnamomea* mycelium on red quinoa/barley (RQBACM) was negative in Ames, CHO-K1 chromosomal aberration, and mouse micronucleus assays (up to 5000 mg/kg). In the 90-day Sprague-Dawley rat study, NOAEL was **3000 mg/kg/day** (slight body-weight reduction in high-dose males; no adverse hematology, biochemistry, urinalysis, organ-weight, or histopathology findings).
- **New — PMID 42243879** (*BMC Complement Med Ther*, 2026 Jun 4): GLP-compliant 13-week oral toxicity study of *A. camphorata* mycelium powder in Sprague-Dawley rats (0, 500, 1000, 2000 mg/kg/day with 4-week recovery). NOAEL was **2000 mg/kg/day** in both sexes with no adverse systemic toxicity. Dose-dependent liver and adrenal weight increases accompanied by hepatocellular and adrenal cortical hypertrophy fully reversed in males and trended toward recovery in females — a minor adaptive/preclinical monitoring note rather than a clinical alert.
- **New — PMID 40563294** (*Antioxidants (Basel)*, 2025 May 30): Preclinical network meta-analysis in standardized mouse and rat models (INPLASY202540040) comparing extract classes and doses. High/medium-dose triterpenoids produced the largest reductions in ALT (MD −42.37, 95% CI −54.19 to −30.54), AST (MD −50.18, 95% CI −73.31 to −27.05), MDA (high-dose MD −19.05, 95% CI −24.00 to −14.09), and TNF-α (high-dose MD −88.75, 95% CI −119.68 to −57.82; medium-dose MD −89.27, 95% CI −125.51 to −53.02). Preclinical only; does not upgrade human evidence tier.
- **New — PMID 38987829** (*Fungal Biol Biotechnol*, 2024 Jul 10): Narrative review synthesizing cultivation, bioactives, therapeutic mechanisms, and prior clinical trials of *Taiwanofungus camphoratus*, *Inonotus obliquus*, and *Tropicoporus linteus*.

### Literature Hygiene & Regulatory Context
- **Retraction/Corrigenda (preclinical only; excluded from `new_pmids`)**: PMID **42389675** (2026, *Evid Based Complement Alternat Med*) retracts a 2015 rat wound-healing study (DOI: 10.1155/2015/317693). PMIDs **40717008** (2026 Feb 28) and **40701911** (2026 Feb 10) are *J Ethnopharmacol* corrigenda to a 2022 preclinical NAFLD paper. None affect human clinical trials in `current_pmids`.
- **Regulatory watch**: EFSA novel-food dossier evaluations/modifications for *A. camphorata* freeze-dried mycelia powder remain active in the EU framework without new urgent safety warnings; confirmatory, well-powered human RCTs are still absent, justifying retention at Tier 3.

```json
{
  "new_pmids": [
    "42243879",
    "40563294",
    "38987829"
  ]
}
```