<!-- task_key=evidence_refresh:otc:e_coli_targeting_bacteriophage_cocktail:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Summary (90-Day Refresh — January 2027)

- **Scope:** OTC *E. coli*-targeting bacteriophage cocktails (e.g., PreforPro; LH01/LL5/T4D/LL12 lytic cocktail)
- **Current Tier:** **3** → **CONFIRMED**
- **Reason:** No new human RCTs of OTC dietary-supplement *E. coli* phage cocktails and no FDA/EFSA safety alerts were identified for 2024–2026. The registered PreforPro urinary/vaginal trial (`NCT05590195`) remains without peer-reviewed published results. All landmark human trials newly published in 2024–2026 evaluate **investigational Rx CRISPR-Cas-engineered** phage cocktails, and their findings reinforce Tier 3 rather than warranting an upgrade or downgrade.

### Existing Evidence Base (Verified via PubMed `esummary`)

- **OTC Human RCTs:** PHAGE (`30897686`, `30157383`, 2019) and PHAGE-2 (`32824480`, 2020) support short-term tolerability and targeted gut modulation alongside *B. lactis* BL04.
- **Foundational Oral Safety & Reviews:** Bangladesh oral *E. coli* phage safety trials (`23102968`, 2012; `27750388`, 2017), PK/bioavailability review (`30887551`, 2019), AMR review (`37879316`, 2024), and the FAO/WHO–EFSA-methodology food-chain risk profile (`40647009`, Jun 2025), which flags theoretical horizontal gene transfer (AMR genes) and bacterial resistance while noting limited evidence of direct human health risk.

### Newly Verified 2024–2026 PubMed Evidence

1. **SNIPR001 Phase 1 RCT — PMID `41785880` (Apr 2026, *The Lancet Microbe*; `NCT05277350`)**
   - Randomized, double-blind, placebo-controlled, first-in-human dose-escalation study of an oral 4-phage CRISPR-Cas-armed cocktail targeting gut *E. coli* in 36 healthy adults (10⁸, 10¹⁰, or 10¹² PFU vs placebo BID × 7 days; follow-up to day 187).
   - **Safety & Microbiome:** Only mild/moderate AEs; no grade 3–4 AEs or SAEs in active groups; AE incidence not higher than placebo (p = 0.94). Recovered in stool dose-dependently, negligible plasma/urine detection (1 sample each), cleared by 6 months, and no significant commensal microbiota disruption (Bray-Curtis, p > 0.05, FDR-corrected).
   - **Efficacy Signal:** Largest stool *E. coli* drop at day 14 (78%; −0.65 log₁₀, SE 0.64 at 10¹² PFU BID) was **not statistically significant** (p = 0.811, FDR-corrected).

2. **LBP-EC01 Phase 2 Part 1 (ELIMINATE) — PMID `39134085` (Dec 2024, *The Lancet Infectious Diseases*; `NCT05488340`)**
   - Randomized, open-label, uncontrolled trial of a 6-phage CRISPR-Cas3-enhanced cocktail (intraurethral + IV) co-administered with oral TMP-SMX in 39 women with uncomplicated *E. coli* UTI.
   - **Tolerability Note:** Initial cohorts (n = 8) were halted after a non-serious systemic-exposure tolerability signal. Across 39 safety participants, 44 AEs occurred in 18 (46%) with no SAEs; 4 patients given 1×10¹¹ PFU IV experienced non-serious tachycardia and afebrile chills after the second IV dose (distinct from oral OTC dosing). All 16 PD-evaluable patients achieved urine *E. coli* reduction and symptom resolution by day 10 (uncontrolled, with antibiotic). Part 2 double-blind RCT is ongoing.

3. **UTI Phage Therapy Systematic Review — PMID `40435529` (Jun 2026, *Expert Rev Anti Infect Ther*)**
   - Synthesized 12 studies (n = 89, largely MDR/XDR UTIs). Generally well tolerated with heterogeneous efficacy; highlights dosing uncertainties and need for larger RCTs.

4. **Human Colon Model Study — PMID `42165805` (May 2026, *Microb Genom*)**
   - *In vitro* simulated human colon model (3 healthy donors) using commercial oral Intesti phage cocktail showed lower *E. coli* abundance versus control, transient virome shifts, and minimal native microbiota disruption.

### Additional Checked Context (Not Added to Core `new_pmids`)

- `41966334` (Jun 2026, *J Hosp Infect*): MDRO gut-decolonization RCT meta-analysis (14 RCTs; no phage RCTs eligible) states bacteriophages remain an emerging strategy requiring well-powered RCTs.
- `40314011` (Mar 2025, *Curr Urol*): Non-randomized observational comparative cystitis study (n = 178 analyzed) using multi-target Sextaphage.
- `42698865` (Dec 2026, *Toxicol Rep*): Negative GLP genotoxicity battery (OECD TG 490/487/475) and 90-day rat NOAEL of 2.0×10⁹ PFU/kg BW/day for an animal-feed phage blend.

### Regulatory & Safety Watch

- **FDA / EFSA:** No new OTC bacteriophage safety alerts, recalls, or EFSA bans identified during 2024–2026. The theoretical concerns flagged in `40647009` (HGT/resistance) and route-specific IV reactions in `39134085` warrant continued monitoring without altering the Tier 3 OTC classification.

### Tier Verdict

**CONFIRMED — Tier 3.** Append `41785880`, `39134085`, `40435529`, and `42165805` as newly verified supporting citations; revisit tier upon publication of `NCT05590195` (PreforPro), ELIMINATE Part 2, or SNIPR001 Phase 1b/2a results.

```json
{
  "new_pmids": [
    "41785880",
    "39134085",
    "40435529",
    "42165805"
  ]
}
```