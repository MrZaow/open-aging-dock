<!-- task_key=evidence_refresh:otc:collagen_tripeptide_tilapia_derived:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Decision: Tier 2 CONFIRMED (OTC)

NCBI PubMed review (2024–2027) confirms that **Collagen Tripeptide (Tilapia-Derived)** remains accurately placed at **Tier 2**. Recent randomized controlled trials and systematic reviews reinforce modest, time-dependent benefits for skin hydration/elasticity and mild knee osteoarthritis (OA) symptoms alongside a favorable tolerability profile, while methodological limitations and outlier sensitivity in recent meta-analyses preclude upgrading to Tier 1.

### Newly Added High-Signal Evidence (`new_pmids`)

- **PMID 41788055** (Apr 2026, *J Med Food*; RCT + human PK): Fish-skin-derived low-molecular-weight collagen peptide (LMWCP) enriched in Gly-Pro-Hyp (GPH). Oral intake yielded ~54-fold higher GPH AUC0–2h (3388 ± 1084 ng·h/mL) vs. general collagen. In 114 women (20–50 yrs, 1,000 mg/day × 24 wks), LMWCP improved thigh cellulite severity, dermal-subcutaneous border length, skin roughness, and elasticity (weeks 12 & 24), plus hair shaft diameter (week 24), vs. placebo. No competing financial interests declared. Species (tilapia) not specified in abstract.
- **PMID 40977985** (2025, *Front Nutr*; double-blind RCT, `KCT0005507`): 80 adults (40–75 yrs, KL grade I–II knee OA) received 3,000 mg/day LMCP vs. placebo for 180 days. Significant improvements occurred in WOMAC pain (-1.90 ± 4.14 vs. 0.61 ± 3.97; p=0.006), physical function (p=0.035), and total score (p=0.028), with no joint space width or inflammatory marker change and zero adverse events. Industry-affiliated co-authors (NEWTREE, EVERSPRING); source species not specified in abstract. Commentary: PMID 41356813.
- **PMID 40935395** (Sep 2025, *J Microbiol Biotechnol*; double-blind RCT): 70 healthy adults took 1,650 mg/day CPNS (74.25 mg Gly-Pro) vs. placebo for 8 wks plus 2-wk washout, improving wrinkles, elasticity (R2/R5/R7), hydration, dermal density, and pore metrics with no adverse events reported. Standardized to Gly-Pro rather than explicitly tilapia GPH.
- **PMID 42116558** (2026, *Protein Pept Lett*; in vitro): GPHyp reduced cell death and IL-8 mRNA in glyceraldehyde-stressed HepG2 cells, scavenged glyceraldehyde, and inhibited toxic AGE (TAGE) formation and lysozyme crosslinking more strongly than constituent amino acids/metabolites, offering mechanistic support alongside existing human vascular data (PMID 27725401).

### Context Supporting Tier 2 (Not Tier 1)

Tracked meta-analysis **PMID 43047141** (Jul 2026, *J Cosmet Dermatol*; 35 RCTs, n=2,534) supports modest >=12-week benefits for hydration (SMD 0.44), elasticity (SMD 0.62), and TEWL (SMD -0.39), but multilevel/sensitivity analyses showed wrinkle, roughness, and dermal density improvements were statistical artifacts driven by high-leverage outliers and heterogeneity. Recent syntheses concur: **PMID 42342959** (Sep 2026, *Eur J Clin Nutr*; 25 RCTs) rated most trials high risk of bias; **PMID 41924746** (2026, *Front Med*; 19 RCTs, n=1,341) found inconsistent elasticity/density effects; and **PMID 39212129** (Jan 2025, *Clin Exp Rheumatol*; 11 RCTs, n=870) showed knee OA pain/function gains with high heterogeneity (I²=75–88%). **PMID 41918155** (Apr 2026, `NCT06771388`, n=75) is already tracked in `current_pmids`.

### Other Screened Records (Excluded from `new_pmids`)

- **PMID 42624827** (Nov 2026, *Int J Stem Cells*): 24-wk hair-damage RCT (LMWCP GT, 3 g/day; Geltech collaboration; no treatment-related AEs).
- **PMID 41231146** (Dec 2025, *J Cachexia Sarcopenia Muscle*): Muscle-wasting scoping review (126 studies, 87 peptides; sex bias and reporting gaps).
- **PMID 40388878** (Dec 2025, *Talanta*): LC-MS/MS profiling of 25 commercial products (analytical QC only).
- **PMID 39099592** (2024, *Front Med*): Retrospective intra-articular HMWHA+CTP injection (n=29; non-oral, non-RCT).

### Safety & Regulatory Watch

A PubMed query (2024–2027) for anaphylaxis, hepatotoxicity, nephrotoxicity, or case reports returned **0** hits; new RCTs (PMID 40935395, 40977985, 42624827) reported zero or no treatment-related adverse events. Fish-allergen caution remains covered by tracked PMID 32389794. Limitation: web search for FDA/EFSA notices failed with HTTP 429 quota exhaustion, so external regulatory screening was restricted to NCBI PubMed E-utilities.

```json
{
  "new_pmids": [
    "41788055",
    "40977985",
    "40935395",
    "42116558"
  ]
}
```