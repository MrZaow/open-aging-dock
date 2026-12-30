<!-- task_key=evidence_refresh:otc:ferrous_bisglycinate_chelate:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Verdict: CONFIRMED (Tier 2)

A live NCBI PubMed refresh (2024–2026) and regulatory scan confirm that **Tier 2** remains accurate for **Ferrous Bisglycinate Chelate** as a targeted oral iron option for iron deficiency and low ferritin—not for unmonitored use in iron-replete adults.

#### Pre-fetched Baseline Check
- **PMID 40190969** (*Cureus*, 2025 Mar; already in `current_pmids`): Double-blind crossover trial (n = 17, 11 mg iron) comparing glycoprotein matrix-bound iron, ferrous bisglycinate chelate (Ferrochel), and ferrous fumarate. Ferrous bisglycinate did not differ significantly from ferrous fumarate in serum iron concentration or baseline change, tempering claims of universal acute absorption superiority.
- **PMID 38868106** (*EFSA J*, 2024 Jun; already in `current_pmids`): EFSA could not derive a formal UL, establishing a **safe level of intake of 40 mg/day total iron** for adults (including pregnant and lactating women) based on a black-stool threshold (20–25 mg/day supplemental + 15 mg/day background).

#### Key New Evidence Added (`new_pmids`, verified via PubMed `esummary`/`efetch`)
1. **PMID 40819648** — Karregat JHM et al., *Lancet Haematol* 2025 Sep;12(9):e694–e704 (epub 2025 Aug 14): **FORTE double-blind, placebo-controlled RCT** in **830** Dutch whole-blood donors (ferritin ≤ 30 μg/L) randomized to ferrous bisglycinate 0, 30, or 60 mg elemental iron, daily or alternate-day for 56 days. Day-56 iron deficiency (< 15 μg/L) fell from 55/108 (51%) daily placebo and 58/119 (49%) alternate-day placebo to 11/107 (10%) 30 mg daily, 8/112 (7%) 30 mg alternate-day, 1/114 (1%) 60 mg daily, and 4/110 (4%) 60 mg alternate-day (abstract-reported ORs vs daily placebo: 0.60–0.65 for iron deficiency; 0.75–0.80 for low Hb). Only 2 adverse events were reported (1 possibly related migraine increase; 1 unrelated death). Strongly reinforces Tier 2 efficacy in low-ferritin adults.
2. **PMID 41883305** — *J Matern Fetal Neonatal Med* 2026 Dec;39(1):2649296 (epub 2026 Mar 26): **Retraction Notice** for Abbas AM et al. 2019 (PMID **29843553**, *J Matern Fetal Neonatal Med* 32(24):4139–4145), a pregnancy RCT comparing ferrous bisglycinate vs ferrous glycine sulfate. PubMed citation linking confirms the existing 2023 *Nutr Rev* meta-analysis (**PMID 36728680**) cites 29843553. Because the retraction notice has no abstract on PubMed, the underlying reason is not inferred; this warrants tracking for sensitivity analysis on the pregnancy subgroup, though Tier 2 remains well supported by independent RCTs (40819648, 24152889, 35276810, 39582678).
3. **PMID 39582678** — Milman NT & Bergholt T, *J Pregnancy* 2024;2024:1716798 (epub 2024 Nov 15): Two randomized double-blind pregnancy prophylaxis trials (Gentofte n = 404, Naestved n = 78). At equipotent doses, ferrous bisglycinate 25 mg/day yielded the most favorable GI profile and lower black stools (8%) vs ferrous fumarate 40 mg/day (22%) and ferrous sulfate 50 mg/day (31%), with no GI-related discontinuations.
4. **PMID 39931586** — Sugimori N et al., *Cureus* 2025 Jan;17(1):e77251 (epub 2025 Jan 10): Case report of **secondary iron overload** (elevated ferritin/TSAT; MRI-confirmed hepatic, splenic, and marrow iron accumulation in the daughter) in a mother and daughter after prolonged OTC amino acid chelated iron (Ferrochel) use, requiring cessation and ~2 years of phlebotomy. High-value clinical reminder that good GI tolerability does not eliminate overload risk without periodic ferritin monitoring (> 1 year).

#### Additional 2024–2026 Context (outside 4-PMID cap)
- **PMID 41082982** (*J Nutr* 2025 Dec): Secondary RCT analysis (n = 144 Cambodian women, 12 weeks) — 18 mg ferrous bisglycinate vs 60 mg sulfate vs placebo did not increase stool *cfb* (Group B *Streptococcus* colonization marker).
- **PMID 42699946** (*Indian J Community Med* 2026 Aug): Network meta-analysis of 17 Indian pregnancy RCTs (N = 2,228; does not cite retracted 29843553) ranking ferrous bisglycinate above ferrous sulfate orally, while parenteral iron sucrose remained faster for Hb correction.
- **PMID 38545733** (*PM R* 2024 Apr): Prospective cohort (n = 33 female athletes, 8 weeks) — daily vs 3×/week bisglycinate both raised ferritin (+12.88 vs +5.17 μg/L; between-group p = 0.17) with less nausea (p = 0.04) and constipation (p = 0.002) on 3×/week dosing.

#### Regulatory / Safety Check
No new FDA or EFSA safety alert or boxed warning targeting oral ferrous bisglycinate was identified (recent FDA hypophosphatemia warnings pertain to IV ferric carboxymaltose, not oral chelates). EFSA 2024 (PMID 38868106) remains the applicable European intake benchmark.

```json
{
  "new_pmids": [
    "40819648",
    "41883305",
    "39582678",
    "39931586"
  ]
}
```