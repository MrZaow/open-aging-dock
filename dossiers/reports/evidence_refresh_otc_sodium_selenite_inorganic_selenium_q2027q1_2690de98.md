<!-- task_key=evidence_refresh:otc:sodium_selenite_inorganic_selenium:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Scope & Verification Note
Pre-fetched PubMed results returned HTTP 429, so both the 6 existing atlas PMIDs (`29376219`, `23440843`, `17620655`, `19066370`, `21591944`, `34091241`) and 2024–2026 candidates were queried and verified live via NCBI PubMed E-utilities (`esearch`, `esummary`, `efetch`).

### Verdict Rationale — Tier 3 CONFIRMED
Existing Tier 3 positioning for **Sodium Selenite (inorganic selenium, OTC)** remains accurate. No 2024–2026 human RCT or meta-analysis supports upgrading selenite for longevity, mortality, cancer prevention, or cardiovascular prevention in selenium-replete adults, nor has a regulatory recall or ban emerged that warrants downgrading below Tier 3 (repletion of deficiency and mild Graves' orbitopathy, `21591944`, remain narrow niche uses). Existing upper limits remain unchanged (EFSA adult UL 255 µg/day, 2023; NIH adult UL 400 µg/day), while new studies strengthen caution around ≥200 µg/day chronic or high-dose inorganic exposure.

### Key Newly Verified Inorganic-Selenium Evidence (`new_pmids`)
- **Lipid dose-response meta-analysis (`40243093`, Urbano et al., *Nutr Rev*, Mar 2026):** Across 27 RCTs (PROSPERO CRD42022380432), selenium ≥200 µg/day lowered HDL and LDL cholesterol and raised triglycerides; end-of-trial blood Se >~150 µg/L tracked higher triglycerides/LDL and lower HDL. Notably, **inorganic selenium showed stronger adverse associations than organic selenium**, with U-shaped curves overall (benefits restricted to lowest baseline intake; harms more pronounced in healthy adults, >3 months, and Europeans >300 µg/day).
- **Cardiac / aortic surgery (`41816463`, Catena et al., *J Thorac Dis*, Feb 2026):** Post hoc subgroup of SUSTAIN-CSX (n=287; IV sodium selenite 2,000 µg induction + 2,000 µg post-op + 1,000 µg/day up to 10 days vs placebo). 30-day mortality was unchanged (2.8% vs 3.5%; P=0.73), and clinically relevant postoperative atrial fibrillation (POAF) was higher with selenite (18.1% vs 10.5%; P=0.03). Exploratory IV setting, not OTC dosing, but consistent with null benefit and potential high-dose risk.
- **Sepsis phenotypes (`40229841`, Radke et al., *J Intensive Care*, Apr 2025):** Secondary analysis of SISPCT (n=1,089, IV sodium selenite) across 4 SENECA phenotypes found no robust mortality or outcome benefit in any phenotype.
- **Hashimoto thyroiditis (`40898469`, Zhang et al., *Medicine*, Aug 2025):** Meta-analysis of 21 RCTs (n=1,610) found selenium lowered TPOAb (3 mo SMD −0.46, P=.001; 6 mo SMD −0.80, P=.008), TgAb (3 mo only, SMD −0.46, P=.007), and TSH (6 mo SMD −0.18, P=.03), concluding selenomethionine outperformed NaSe (sodium selenite) and Se-yeast.

### Additional Contextual 2025–2026 Literature (Not Added to `new_pmids`)
- **SELECT post-intervention follow-up (`42581651`, Vinceti et al., *Am J Epidemiol*, Dec 2026):** 34,887 men, 341,697 person-years; small-case excess risks for Hodgkin lymphoma, multiple myeloma, and ALS (lower melanoma/colorectal cancer). Note: tested **L-selenomethionine** (organic, 200 µg/day), not sodium selenite—supports general caution against unneeded chronic 200 µg/day dosing without equating salts.
- **GRASS Graves' hyperthyroidism RCT (`41384622`, *Eur Thyroid J*, Jan 2026):** n=430, 200 µg/day Se for 24–30 mo; null on non-remission (54.6% vs 53.3%, OR 1.0, P=0.98) and ThyPRO QoL (salt form unspecified in abstract; distinct from mild orbitopathy in `21591944`).
- **Oncology & PK (`41630017`, *BMC Med*, Feb 2026; `42589275`, *Int J Mol Sci*, Jul 2026):** IV selenite pilot (n=68) missed its primary CIPN endpoint (secondary grade ≥2 motor benefit pre-cycles 3–4). Phase Ib PK (n=9) confirmed far lower plasma Se accumulation with selenite (3.90 µM) than selenomethionine (27.2 µM) at 8 weeks, consistent with `34091241`.
- **Metabolic & observational (`42958331`, *Nutr J*, Aug 2026; `40690813`, *Redox Biol*, Sep 2025):** Pooled selenium RCTs (52 arms, n=10,916) showed modest insulin-sensitivity/redox shifts with no FPG or HbA1c effect; 20-cohort biomarker meta-analysis (all-cause RR 0.87/SD) cannot establish supplementation causality. Dual nutrient/oxidant pharmacology is reviewed in `43098088` (*J Trace Elem Med Biol*, Dec 2026).

### Conclusion
Maintain **Tier 3** and append the 4 inorganic-relevant verified PMIDs (`40243093`, `41816463`, `40229841`, `40898469`). Repletion only for documented deficiency or clinician-guided thyroid orbitopathy; avoid chronic supraphysiologic OTC dosing.

```json
{
  "new_pmids": [
    "40243093",
    "41816463",
    "40229841",
    "40898469"
  ]
}
```