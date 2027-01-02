<!-- task_key=evidence_refresh:otc:micellar_grapevine_shoot_stilbenes:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Refresh Scope & Search Recovery
Because the pre-fetched PubMed feed returned `HTTP Error 429`, targeted live NCBI E-utilities queries (`esearch`, `esummary`, `efetch`) were run covering 2024–2027 literature on grapevine-shoot/cane extracts (`Vineatrol`, `Vitis vinifera` shoot/cane, ε-viniferin, oligostilbenes), micellar resveratrol formulations, human RCTs/meta-analyses, and hepatic/CYP/safety signals. All 8 existing PMIDs in `current_pmids` were re-verified via `esummary.fcgi`.

### 1. Formulation-Specific Evidence (Micellar Grapevine-Shoot Stilbenes)
- **Zero new human PK or efficacy trials (2019–2027):** No RCT, crossover PK trial, or repeat-dose safety study evaluated micellar grapevine-shoot extract (`Vineatrol30` or similar *trans*-resveratrol/*trans*-ε-viniferin micelles) beyond **PMID 29534330** (2018, *Mol Nutr Food Res*; n = 12 healthy volunteers, single 500 mg dose showing 5.0× AUC and 10.6× Cmax for *trans*-resveratrol vs. native powder, while *trans*-ε-viniferin remained undetectable in plasma).
- Recent vine-shoot/viniferin publications remain technological or preclinical (e.g., viniferin derivatives review **PMID 41317193**, 2026; in vitro grape-cane cancer cells **PMID 43025766**, 2027 Jan; Pluronic F127/P123 micellar resveratrol given i.p. in healthy rats **PMID 42513213**, 2026 Jul).

### 2. Indirect Resveratrol Human RCT Syntheses (Proxy Evidence Only)
While unformulated oral resveratrol is a broader proxy rather than a micellar grapevine-shoot extract, several 2025–2027 syntheses refine the clinical backdrop:
- **Umbrella review (PMID 41987155, 2026 Apr, *Nutr J*; Sun JN et al.):** 45 systematic reviews (129 associations, 68 outcomes; AMSTAR moderate–high). Four GRADE **high-certainty** associations favored modest surrogate improvements: waist circumference (`MD = -0.80 cm`, 95% CI -1.40 to -0.20), total cholesterol in overweight adults (`MD = -0.19 mmol/L`, 95% CI -0.32 to -0.06), and DBP (`-3.55 mmHg`, -5.18 to -1.93) and SBP (`-7.97 mmHg`, -10.63 to -5.31) in T2DM. Hard clinical endpoints and human longevity outcomes remain unproven.
- **Human SIRT1 meta-analysis (PMID 40158656, 2025 Sep, *J Acad Nutr Diet*; Mansouri F et al.):** 11 RCTs showed **no significant overall effect** on SIRT1 gene expression (4 RCTs; `SMD = 0.05`, P = 0.73), protein expression (5 RCTs; `SMD = 0.3`, P = 0.18), or serum levels (3 RCTs; `MD = -0.04`, P = 0.7); only subgroup/duration-dependent signals (<12 weeks, blood tissue) reached significance.
- **Apolipoproteins (PMID 42471257, 2027 Jan, *Nutr Metab Cardiovasc Dis*; Simental-Mendía LE et al.):** 7 RCTs found **no significant effect** on apoB (`WMD = 2.11 mg/dL`, p = 0.26) or apoA-I (`WMD = -1.43 mg/dL`, p = 0.46).
- **Consistent with existing PMID 42891800** (2026 Nov, *Inflammopharmacology*): 25 RCTs yielded a modest CRP reduction (`SMD = -0.18`, p = 0.0202, TSA crossed) but null/inconclusive IL-6, TNF-α, MDA, SOD, CAT, and TAC, with no dose-response relationship. Additional context: renal meta-analysis in T2DM (**PMID 41878257**, 2026; 12 RCTs, n = 636) was null for BUN/creatinine with modest uric acid lowering (`-0.42 mg/dL`, P = 0.0005), and a small 2-month RCT (**PMID 41359054**, 2025; n = 32) reported insulin-sensitivity, muscle AMPK/PGC-1α/SDH, and gut-microbiota shifts.

### 3. Safety & Pharmacokinetic Watch
- No new human hepatotoxicity case series or regulatory safety alert specifically involving micellar grapevine-shoot stilbenes was identified in PubMed (2024–2027).
- **Preclinical caution (PMID 42101279, 2026 Dec, *J Appl Toxicol*; Hamad NS et al.):** Subacute oral resveratrol (5–30 mg/kg every 72 h × 7 doses, 10% DMSO vehicle) in healthy female rats produced dose-dependent hepato-renal histopathology and FDR-significant AST elevation (`q = 0.0445`) overlapping the hepatic NF-κB p65 suppression range (20–30 mg/kg, `q = 0.049`). Although animal/vehicle-limited, this narrow therapeutic window underscores conservative dosing and liver/drug-interaction vigilance (aligning with **PMID 20716633** and **PMID 35594715**) for bioavailability-amplifying micellar formulations.

### Verdict Rationale
**CONFIRMED at Tier 3.** No formulation-specific human clinical evidence justifies upgrading, and no new human safety signal warrants downgrading. The indirect resveratrol proxy literature reinforces modest cardiometabolic surrogate effects alongside null SIRT1 and apoB/apoA-I results.

```json
{
  "new_pmids": [
    "41987155",
    "40158656",
    "42471257",
    "42101279"
  ]
}
```