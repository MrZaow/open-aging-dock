<!-- task_key=evidence_refresh:otc:dual_sage_extract_cognivia:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary — Dual-Sage Extract (Cognivia)

**Verdict: CONFIRMED (retain Tier 2, OTC)**  
Watch cycle: `evidence_refresh:otc:dual_sage_extract_cognivia:q2027q1`

#### 1. Screening of Pre-Fetched PubMed Batch (2024–2026)
All 8 pre-fetched records (`43266521`, `43266505`, `43266494`, `43266455`, `43266448`, `43266315`, `43266306`, `43266305`) are off-topic hits (colorectal cancer HIPEC, pandan leaf antibacterial activity, melanoma methylation, *Hericium erinaceus*, pediatric avatrombopag, NICU venous access, *Polygonum*, and fruit processing by-products) with no relevance to *Salvia officinalis*, *Salvia lavandulifolia* (*lavandulaefolia*), or Cognivia.

#### 2. Targeted Live PubMed Audit (NCBI `esearch`/`esummary`/`efetch`)
- **Existing baseline verified (8/8 PMIDs):** Core dual-sage Cognivia human RCT evidence remains anchored by `33466627` (*Nutrients*, 2021; n = 94 healthy adults aged 30–60 y, 600 mg/day, acute 120/240 min and 29-day chronic working-memory/accuracy outcomes) and `34926550` (*Front Nutr*, 2021; n = 26 athletes, acute randomized crossover trial during fatiguing cycling), alongside broader *Salvia* trials/reviews (`12605619`, `18350281`, `20937617`, `24836739`), thujone toxicology (`23201408`), and rosmarinic acid human pharmacokinetics (`33285594`).
- **No new Cognivia-specific human RCTs (2022–2026):** Searches for `Cognivia` and co-administered *Salvia officinalis* + *Salvia lavandulifolia*/*lavandulaefolia* identified no new randomized human trials published after 2021. (Hits `38988035` for SAGE-718/dalzanemdor and `38742376` for the SAGE-AF study are unrelated acronym collisions and were excluded.)
- **Newly verified efficacy syntheses (added to `new_pmids`):**
  - `42100836` (*Acta Neuropsychiatr*, 2026 May 8; Kaczmarek-Kryszak et al.): Systematic review of 48 human studies (27 in Cohen's *d* effect-size analysis) evaluating herbal treatments in Alzheimer's disease and dementia. Identifies *Salvia officinalis* among four botanicals with significant short-term symptomatic improvements, while cautioning that very small sample sizes, high risk of bias, and short durations (often 3–6 months) prevent claims of equivalence to donepezil or disease modification.
  - `35960461` (*Metab Brain Dis*, 2023 Jan; Ahmad et al.): Systematic review of RCTs for natural remedies in Alzheimer's disease (literature searched through Nov 30, 2021), reporting positive effects for *Salvia officinalis* alongside other botanicals.
- **Unindexed foundational dual-sage mechanism study (added to `new_pmids`):**
  - `32549250` (*Nutrients*, 2020 Jun 15; Dinel et al.): Two-week mouse study comparing *S. officinalis* aqueous extract, *S. lavandulaefolia*-encapsulated essential oil, and their mix (Cognivia™). Only the dual-sage combination improved Morris water maze markers after chronic dosing, with increased brain CaM kinase II protein expression. (Preclinical and pre-2024; included strictly for formulation-specific completeness.)

#### 3. Safety & Regulatory Watch (2024–2026)
No new human oral hepatotoxicity cases, seizure alerts, or supplement withdrawals were identified for Cognivia or low-thujone *Salvia* oral extracts. Related non-supplement regulatory assessments were reviewed for signal detection:
- **EFSA FEEDAP animal-feed opinions:** `39463783` (*EFSA J*, 2024 Oct; *S. officinalis* ssp. *lavandulifolia* essential oil, safe up to 14 mg/kg complete feed; skin/eye irritant and dermal/respiratory sensitizer for users), `39703936` (*EFSA J*, 2024 Dec; *S. officinalis* essential oil), and `40741369` (*EFSA J*, 2025 Jul; *S. officinalis* leaf tincture, estragole not detected).
- **Cosmetic safety assessment:** `41761900` (*Int J Toxicol*, 2026 Feb) flagged terpene sensitization potential and recommended GMP control of impurities; 6 leaf/oil ingredients were considered safe when formulated to be non-sensitizing and 6 had insufficient data for cosmetics.

These assessments do not represent new human oral safety alerts for Cognivia and remain consistent with existing thujone/essential-oil precautions (`23201408`).

#### 4. Tier Rationale
Retain **Tier 2 (`CONFIRMED`)**. Upgrading to Tier 1 is unsupported because no new independent Cognivia-specific human RCTs have appeared since 2021 and the 2026 *Salvia officinalis* dementia systematic review (`42100836`) emphasizes small samples and high bias risk. Downgrading is unwarranted given the absence of new oral safety signals or null replication trials.

```json
{
  "new_pmids": [
    "42100836",
    "35960461",
    "32549250"
  ]
}
```