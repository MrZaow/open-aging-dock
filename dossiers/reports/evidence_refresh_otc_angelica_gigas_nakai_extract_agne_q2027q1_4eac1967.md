<!-- task_key=evidence_refresh:otc:angelica_gigas_nakai_extract_agne:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: Tier 3 CONFIRMED

A targeted 2024–2026 PubMed watch (plus live `esummary`/`efetch` verification) found **no newly published standalone oral human RCT, meta-analysis, or clinical safety alert** on *Angelica gigas* Nakai Extract (AGNE) that warrants changing the current Tier 3 classification.

#### 1. Baseline Evidence Still Anchor Tier 3
- **Standalone oral RCT (`32023922`, 2020, *Nutrients*)**: 12-week double-blind placebo-controlled trial (n=100; 50 AGNE 1 g/day vs 50 placebo; fasting TG 130–200 mg/dL) showing reductions in TG, VLDL-C, and TG/HDL-C ratio (p < 0.05) with no significant safety-parameter shifts.
- **Human PK & CYP baseline (`25695490`, 2015; `26394652`, 2015; `24026903`, 2013; `17620343`, 2007; `22771369`, 2012)**: Establishes single-dose decursin/decursinol angelate PK and hepatic CYP metabolism (including mechanism-based CYP2A6 inactivation by decursinol angelate), alongside toxicity characterization (`22791156`, 2012) and a translational review (`35876033`, 2022).

#### 2. Relevant 2024–2026 Standalone Additions (added to `new_pmids`)
- **Pre-fetched trial-launch report (`42534369`, 2026, *J Clin Transl Sci*)**: Case study of Penn State Cancer Institute's Sponsor Support Unit describing IND submission, safety oversight, and activation timelines (112 and 105 days) for **two NIH-funded early-phase trials of INM176**. This reflects active translational pipeline progress, not clinical efficacy or safety outcomes.
- **Updated PK & target review (`39779619`, 2025, *Pharm Res*)**: Reaffirms extensive human first-pass hepatic conversion (approximate Cmax ratio: decursin 1×, decursinol angelate ~10×, decursinol ~1000×), adds ROCK1/2 as targets of DA/DOH alongside AChE, AR/ER, GAD–GABA, GDH, MAO-A, and TRPV1 pathways, and notes a planned prostate cancer ADT-side-effect trial.
- **Preclinical liver-injury screening (`41794385`, 2026, *Food Chem Toxicol*)**: UHPLC + Random Walk with Restart network modeling validated in **HepG2 cells** flagged *A. gigas* (with five other herbs) for apoptosis/oxidative stress/inflammatory pathways, mitochondrial membrane potential loss, and increased ALT/AST release in vitro. This is strictly preclinical (by contrast, a 2024 mouse model reported hepatoprotection against ethanol-induced injury, `39334796`, and existing human trials showed no liver-safety signal), so it motivates continued LFT watchfulness rather than a downgrade.
- **Commercial supplement QC (`42420008`, 2026, *Shokuhin Eiseigaku Zasshi*)**: LC-MS/PDA profiling detected marker constituents (ferulic acid, nodakenin, decursin, decursinol angelate) plus **furocoumarins (psoralen, xanthotoxin, bergapten)** in a dietary supplement containing *A. gigas* root, relevant for phototoxicity and CYP-interaction vigilance.

#### 3. Confounded Multi-Herb Human Studies (not added to `new_pmids`)
Several 2024–2026 human trials included *A. gigas* within multi-botanical mixtures, precluding attribution to AGNE alone: **SHPro®** (*A. gigas* + *Astragalus membranaceus*; 12-week BPH/LUTS RCT, n=39 vs n=45, IPSS total p=0.0219, no severe AEs, `41184148`); **HemoHIM** (8-week healthy-adult safety RCT, n=96, 40 g/day, no clinically significant lab/vital/AE changes, `40730502`); **SH003** (8-week RCT, n=120 older adults, NK cytotoxicity significant only in per-protocol p=0.044, null in FAS p=0.112 and ITT p=0.131, `43034374`; Phase I + docetaxel safety trial, `40782124`); **EstroG-100 + GABA** (5-week menopause RCT, n=80, `40663563`); and **CAA** (8-week chronic fatigue RCT, n=80, `39399821`).

#### 4. Watchlist for Next 90-Day Cycle
Monitor readouts from the two NIH-funded INM176 early-phase trials (`42534369`), any human DILI/HILI case reports following the HepG2 screening flag (`41794385`), and any formal regulatory notices regarding furocoumarin content or novel-food status.

```json
{
  "new_pmids": [
    "42534369",
    "39779619",
    "41794385",
    "42420008"
  ]
}
```