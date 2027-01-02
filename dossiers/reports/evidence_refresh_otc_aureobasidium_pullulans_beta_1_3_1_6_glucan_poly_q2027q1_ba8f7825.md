<!-- task_key=evidence_refresh:otc:aureobasidium_pullulans_beta_1_3_1_6_glucan_poly:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 90-Day Living-Evidence Refresh (Q1 2027) — Verdict: CONFIRMED (Tier 3)

**Scope reviewed:** NCBI PubMed `esearch`/`esummary`/`efetch` coverage for 2024–2027 covering *Aureobasidium pullulans* beta-1,3-1,6-glucan, Polycan (SM-2001), AFO-202 (Nichi BRITE), and N-163 (Neu REFIX), plus targeted FDA/EFSA safety-alert screening.

#### 1. Baseline & Pre-Fetched Evidence Check
All 8 existing `current_pmids` (`37350091`, `31341505`, `30002717`, `33876798`, `23477624`, `37637272`, `41768489`, `32038771`) were verified via `esummary.fcgi`. The sole pre-fetched 2024–2026 record, **PMID 41768489** (2025, *BMJ Nutr Prev Health*; CTRI/2021/05/033346; n=27 DMD patients: control n=9, N-163 n=18; gut microbiota shifts favoring *Roseburia* and *Faecalibacterium prausnitzii* with reduced enterobacteria and *Alistipes*), is **already included** in `current_pmids` and therefore excluded from `new_pmids`.

#### 2. Newly Verified 2024–2026 PubMed Additions (`new_pmids`)
- **PMID 40383031** (Sep 2025, *Nutrition* — RCT, small surgical cohort): Thirty patients undergoing subtotal stomach-preserving pancreaticoduodenectomy (SSPPD) for pancreatic, bile duct, or duodenal malignancies were randomized to placebo (n=15) or AFO-202 *A. pullulans* beta-glucan (Nichi BRITE, 250 mg in 3 divided doses/day from day −1 to postoperative day 21; n=15). Among 22 completers, the active group showed increases in BG-IgA (+109.09%), CD209 (+54.68%, P=0.034), and SAA (+800.70%, P=0.050), decreased CA 19-9 (−5.86 U/mL, P<0.001), larger CD44 drop (−35.51% vs −14.05%), numerically longer disease-free survival (16.1 vs 12.4 months), and lower recurrence (50% vs 71.4%) for pancreatic cancers, with perioperative safety noted. Small sample size, 27% attrition, and specialized oncology setting limit generalizability to healthy aging.
- **PMID 40092217** (2025, *Glob Adv Integr Med Health* — open-label RCT): Forty RT-PCR-positive COVID-19 patients received standard care (n=22) or standard care plus combined AFO-202 and N-163 beta-1,3-1,6-glucans for 15 days (n=18). Only day-7 IL-6 differed significantly from controls (P=0.03); day-15 IL-6 (P=0.30), CRP (day 7 P=0.98; day 15 P=0.52), ferritin (P=0.98), and D-dimer (P=0.56) were non-significant between groups.
- **PMID 39139941** (Aug 2024, *Food Sci Nutr* — preclinical): Oral Polycan (*A. pullulans* SM-2001, 250 and 500 mg/kg, weeks 9–12) in high-fat-diet obese C57BL/6 mice upregulated tight-junction genes (*ZO-1*, occludin, claudin-3), raised SCFAs, reduced gut-derived toxic metabolites (phenol, p-cresol, skatole), and modulated microbiota composition.
- **PMID 40021828** (Feb 2025, *Sci Rep* — preclinical): Oral Neu REFIX beta-1,3-1,6-glucan in *mdx* mice enhanced dystrophin, IGF-1, CD44, and MYH3 expression in plasma and skeletal muscles including diaphragm (mechanistic counterpart to DMD trial `41768489`).

#### 3. Additional Verified Context & Safety Screening
- **Other 2024–2026 preclinical hits (not added to `new_pmids`):** Canine Polycan microbiome/metabolomics in beagles (**PMID 41957655**, Apr 2026, *J Anim Sci Biotechnol*) and murine/in vitro intratumoral PPTEE-glycan adjuvant study (**PMID 39091181**, Sep 2024, *Biomol Ther (Seoul)*; erratum **PMID 39725478**, Jan 2025).
- **EFSA context (PMID 40078887, Mar 2025, *EFSA J*):** Re-evaluation of **pullulan (E 1204)** — a distinct *alpha*-glucan food additive, not beta-1,3-1,6-glucan — confirmed non-GM *A. pullulans* fermentation raises no safety concern, no genotoxicity concern, and no need for a numerical ADI (mild GI symptoms may occur at ≥10 g/day pullulan).
- **Safety alerts:** No FDA or EFSA safety alerts, recalls, or novel human toxicity signals for Polycan or *A. pullulans* beta-1,3-1,6-glucans were identified in 2024–2026.

#### 4. Tier Decision
**Tier 3 remains warranted (`CONFIRMED`).** New human data (`40383031`, `40092217`) are small, single-center, disease-specific, and largely exploratory or null on key intergroup comparisons, with no new large independently replicated aging RCT or meta-analysis justifying promotion to Tier 2, and no adverse safety signal requiring downgrade.

```json
{
  "new_pmids": [
    "40383031",
    "40092217",
    "39139941",
    "40021828"
  ]
}
```