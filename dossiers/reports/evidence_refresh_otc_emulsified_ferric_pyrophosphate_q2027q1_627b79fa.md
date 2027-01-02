<!-- task_key=evidence_refresh:otc:emulsified_ferric_pyrophosphate:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## 90-Day Living-Evidence Refresh — Emulsified Ferric Pyrophosphate (OTC)

**Verdict: CONFIRMED (Tier 3 retained)**

A live NCBI PubMed search covering 2024–2026 (19 matching records across emulsified, microsomal, microencapsulated, micronized, liposomal, SunActive, Lipofer, and sucrosomial ferric pyrophosphate formulations; verified via `esummary.fcgi` and `efetch.fcgi`) plus targeted regulatory/safety checks found **no evidence requiring a tier revision**. Existing `current_pmids` already include the key pregnancy RCT (`41224959`, *Sci Rep* Nov 2025: EMFP/SunActive Fe 27 mg vs ferrous ascorbate 100 mg for 4 weeks), the pediatric RCT (`40685246`, *Clin Exp Pediatr* Aug 2025: n=192, liposomal SunActive vs iron polymaltose), and the EFSA tolerable upper intake level opinion for iron (`38868106`, *EFSA J* Jun 2024).

### Newly Verified 2026 PubMed Evidence (Added to `new_pmids`)

- **PMID `42927507` (Valerii MC et al., *Eur J Nutr* 2026 Oct 25;65(8)):** Parallel-group, active-controlled RCT in 66 iron-deficient women (18–50 y, serum ferritin <30 ng/mL, 42 days). Micronized, dispersible ferric pyrophosphate (21 mg elemental iron every 48 h + daily gut microbiota modulator) was compared with daily sucrosomial ferric pyrophosphate (30 mg elemental iron/day). Serum ferritin rose significantly in both arms (p<0.001) with no between-group difference; serum iron, transferrin, TSAT, and TIBC improved comparably while Hb stayed stable. Both regimens produced only mild transient GI events and no clinically relevant inflammatory marker shifts.
- **PMID `41604507` (Almajali B et al., *Artif Cells Nanomed Biotechnol* 2026 Dec;54(1):150–158; epub Jan 2026):** Described in the abstract as an open-label, single-arm Phase IV trial (though PubMed also tags `Randomized Controlled Trial`) in 60 adults (18–60 y) with moderate iron-deficiency anemia given daily micronized encapsulated/coated ferric pyrophosphate (MEFP) for 12 weeks. Hb, MCV, MCHC, ferritin, TSAT, PCV, and RBC rose significantly from baseline, with minimal adverse events and no hepatic or renal toxicity signals.
- **PMID `42261729` (Swiatkowska-Freund M et al., *Ginekol Pol* 2026;97(6):437–444; epub Jun 2026):** Three-month observational study in 119 adults (19–70 y) with iron deficiency supplemented with micronized and emulsified ferric pyrophosphate. Serum iron increased in 39/63 women (61.9%, p<0.001), ferritin increased in 38/66 (57.6%, p<0.001), and total deficiency symptom score fell in 103/108 (95.4%). Overall 83.2% rated tolerability good or very good with no hospitalizations or deaths, yet 41/108 (38%) still reported some discomfort—useful context tempering zero-AE claims from small short-duration trials such as `41224959`.
- **PMID `42304016` (Svensson LK et al., *Sci Rep* 2026 Jun 16;16(1); NCT02242188):** Double-blind, placebo-controlled RCT (n=221 randomized; 133 completed CBCL at 3 y) of low-dose micronized microencapsulated ferric pyrophosphate (7, 10, or 15 mg/day, ~1 mg/kg) from 4–9 months in healthy non-anemic breastfed infants. Pre-specified secondary analysis found lower CBCL externalizing T-scores (45.6 [8.5] vs 48.6 [8.9], adjusted p=0.006) and aggressive behavior scores (adjusted p=0.0329) at 3 years; authors advise cautious interpretation pending replication.

### Additional Context & Safety Screening

- **Supporting literature not prioritized in `new_pmids`:** An earlier single-arm pregnancy study (`38681420`, *Cureus* Mar 2024, n=27, 30 mg SunActive Fe) and a pediatric narrative review (`41562673`, *Hematol Rep* Jan 2026) align with existing positioning, as do food-fortification salt trials using encapsulated ferric pyrophosphate plus EDTA (`40610127`, `42092442`).
- **Regulatory/safety alerts (2024–2026):** No FDA or EFSA recalls, safety alerts, or new oral upper-limit restrictions were identified specifically for ferric pyrophosphate. (FDA hypophosphatemia warnings apply to IV ferric carboxymaltose, not oral ferric pyrophosphate.)
- **Rationale for Tier 3:** New trials remain focused on iron-deficiency repletion and tolerability rather than hard healthspan or longevity endpoints in iron-replete adults, and formulation heterogeneity (emulsified/microsomal vs encapsulated/dispersible/sucrosomial) plus the 38% observational discomfort rate argue against upgrading beyond Tier 3.

```json
{
  "new_pmids": [
    "42927507",
    "41604507",
    "42261729",
    "42304016"
  ]
}
```