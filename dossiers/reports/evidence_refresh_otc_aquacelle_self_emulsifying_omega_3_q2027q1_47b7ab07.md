<!-- task_key=evidence_refresh:otc:aquacelle_self_emulsifying_omega_3:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Watch Summary (Q1 2027)

**Verdict: `CONFIRMED` — Tier 2 remains accurate.**

A live NCBI PubMed audit (`AquaCelle`, self-emulsifying/micellar omega-3 delivery, and 2025–2026 omega-3 safety/cardiovascular meta-analyses) identified **no newly published AquaCelle-specific human RCTs** since the foundational acute pharmacokinetic study already indexed in `current_pmids`.

### 1. AquaCelle-Specific Evidence Check
- **PubMed all-time (`AquaCelle`, n = 2):** Both indexed records are already in `current_pmids`:
  - **PMID 31637467** (*Eur J Nutr*, 2020 Sep): Randomized, double-blind, single-dose PK study (680 mg oil: 272 mg EPA EE + 204 mg DHA EE) in healthy adults under low-fat conditions; instant emulsification (~43 μm mean diameter), **3.7-fold higher Cmax** and **7.1-fold higher AUC0–24h** for total omega-3 (EPA + DHA) vs. unformulated EE control.
  - **PMID 39770120** (*Molecules*, 2024 Dec): In vitro digestion comparison of three ARA/DHA delivery systems for preterm infant formulations (enzymatic glycerolysis product vs. Formulaid + AquaCelle + pasteurized donor human milk vs. Enfamil). Not an adult clinical or longevity trial.
- **Registry pipeline:** ClinicalTrials.gov lists **NCT07791797** (*Supplementation Absorption Comparison*, sponsor: RDC Clinical Pty Ltd; **RECRUITING**, started 2026-08-31, estimated primary completion 2027-09, estimated n = 160). Worth flagging for the late-2027 / 2028 refresh cycle; no results are available yet.

### 2. New Supporting Peer-Reviewed Evidence (`new_pmids`)
Four newly verified publications strengthen safety stratification, dosing nuance, and formulation context without altering Tier 2:
- **PMID 42517224** (*Circ Arrhythm Electrophysiol*, 2026 Aug; 19(8)): Updated meta-analysis of **35 RCTs (37 data sets; n = 114,592; ≥500 mg/d EPA/DHA, ≥12 months, age ≥50)**. Confirms the previously flagged dose-dependent atrial fibrillation (AF) risk is **restricted to high-CV-risk patients taking >1,500 mg/d** (pooled OR 1.43, 95% CI 1.14–1.79; absolute risk difference 0.8%, 0.40%–1.1%). No statistically significant AF increase was observed in high-risk low-dose (OR 1.07), low-risk low-dose (OR 1.06), or low-risk high-dose (OR 1.03) strata. For high-bioavailability SEDDS formulations, clinicians and consumers should account for effective systemic exposure rather than assuming nominal mg parity guarantees exemption at high intakes.
- **PMID 41568426** (*Crit Rev Food Sci Nutr*, 2026; 66(20)): Meta-analysis of 96 clinical trials (published pre-Feb 2025) showing ratio- and dose-dependent effects: EPA:DHA dosing ratios <1.0 yielded greater reductions in CRP, TNF-α, and IL-6, whereas ratios ≥1.0 more strongly elevated the blood EPA:DHA ratio and lowered arachidonic acid; 1–3 g/d EPA+DHA gave the most consistent inflammatory-marker reductions.
- **PMID 40263835** (*Food Res Int*, 2025 May; 208): Comprehensive review evaluating how formulation design (including self-emulsifying systems, micro-/nano-emulsions, and microencapsulation) governs oral n-3 PUFA bioavailability and highlights the need for systematic simulated-GI and PK validation.
- **PMID 38786742** (*Metabolites*, 2024 May 7; 14(5)): Small randomized cross-over human PK trial (n = 12 healthy adults) of a non-AquaCelle micellar omega-3 formulation (374 mg vs. 600 mg standard/enteric softgels), reporting up to 11× higher incremental AUC0–24 (p ≤ 0.0001) and ~20% serum triglyceride reduction over 120 h—corroborating class-level bioavailability gains while underscoring that long-term outcome RCTs remain absent for enhanced-delivery brands.

*(Additional context reviewed but excluded from the 4-PMID cap: **PMID 42144851**, Pharmacol Res Perspect 2026 Jun, 25 RCTs, n = 25,578, neutral MACE p = 0.396 and AF/POAF p = 0.187 with moderate-dose combined EPA+DHA, limited by a Dec 2021 search cutoff.)*

### 3. Regulatory & Tier Rationale
- No new regulatory recall or safety ban affects OTC AquaCelle® omega-3 supplements; EMA PRAC label updates for AF as a common adverse reaction specifically target high-dose prescription omega-3 ethyl esters, consistent with EFSA's longstanding 5 g/d supplemental safety ceiling preceding modern AF trial data.
- **Why Tier 2 is retained:** Bioavailability enhancement is demonstrated in one short-term human PK RCT (PMID 31637467), but AquaCelle still lacks multi-month/multi-year clinical endpoint RCTs (omega-3 index normalization, lipids, or CV/aging outcomes) needed to upgrade to Tier 1. Revisit upon completion of NCT07791797 (est. Sep 2027).

```json
{
  "new_pmids": [
    "42517224",
    "41568426",
    "40263835",
    "38786742"
  ]
}
```