<!-- task_key=evidence_refresh:otc:algal_oil_dha_schizochytrium_type_microalgal_dha:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Watch Outcome: CONFIRMED (Tier 3)

The 90-day PubMed watch (`2024–2026`) supports maintaining **Algal Oil DHA (*Schizochytrium*-type microalgal DHA)** at **Tier 3**. Pre-fetched results hit HTTP 429, so baseline PMIDs (`22113870`, `18589030`, `25123060`, `41096614`, `20434961`, `21045096`, `20933569`) and candidate 2024–2026 publications were verified directly via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`. Overall evidence still fits Tier 3: reliable bioavailability and triglyceride lowering alongside favorable tolerability for characterized strains, but null or mixed hard aging and dementia-prevention endpoints.

### Newly Verified PubMed Evidence (2024–2026)

- **PreventE4 Phase IIa DB-RCT (`PMID 42315445`, *EBioMedicine* 2026 Jul, Epub 2026 Jun 18; `NCT03613844`)**: 365 non-demented older adults (55–80 y, baseline dietary DHA <200 mg/day, ≥1 dementia risk factor; 47% *APOE* ε4 carriers) received 2 g/day DHA (five 400 mg capsules/day; reported as algal triglyceride DHA-S in trial baseline publications, though the `PMC13347776` body text omits the source strain) vs corn/soy oil placebo for 24 months. Primary endpoint was met: 6-month CSF DHA/AA ratio increased vs placebo (`0.17` [95% CI `0.15–0.18`] vs `-0.02` [95% CI `-0.04` to `-0.0004`]; difference `0.19` [95% CI `0.16–0.21`]; `p < 0.0001`), independent of *APOE* ε4 status (interaction `p = 0.71`). Over 24 months (38% dropout, mainly COVID-19), no treatment differences were seen in brain volumes or cognition. Adverse events were comparable, with no treatment-attributed serious adverse events.
- **DHA-WIN Phase II DB-RCT (`PMID 40490846`, *Int J Cancer* 2025 Oct 1)**: 49 breast cancer patients receiving 18 weeks of neoadjuvant chemotherapy were randomized to 4.4 g/day oral algae triacylglycerol DHA vs corn/soy placebo. Erythrocyte and plasma phospholipid DHA doubled at weeks 9 and 15 (`p`-interaction `< 0.001`) with no intervention-related adverse effects. Primary outcome (Ki-67 reduction) was null (`p = 0.38`), and secondary clinical outcomes were non-significant.
- **EFSA NDA Panel — *Schizochytrium* sp. A2 (`PMID 42125558`, *EFSA J* 2026 May)**: Negative/insufficient-data opinion for an oil (~40% DHA) proposed for infant/follow-on formula and adult food supplements (up to 3 g DHA/day, excluding pregnant/lactating women). Because species taxonomy could not be resolved, QPS status did not apply, and no strain-specific toxicological studies were submitted; safety could **not** be established. This is a strain-identity gap rather than evidence of toxicity in approved strains.
- **EFSA NDA Panel — *Schizochytrium limacinum* ATCC-20889 (`PMID 39844827`, *EFSA J* 2025 Jan)**: Positive safety opinion for a 40–43% DHA triglyceride oil in infant and follow-on formula (20–50 mg/100 kcal), supported by QPS status (production purposes only) and absence of viable cells and marine biotoxins.
- **Additional verified opinion (`PMID 39449762`, *EFSA J* 2024 Oct; not added to `new_pmids` to keep cap at 4)**: Extension of use of *S. limacinum* FCC-3204 oil in protein products (max 1 g DHA/100 g) deemed safe; 95th-percentile adolescent intake estimated at `6.3 mg DHA/kg bw/day`.

### Regulatory Context & Tier Rationale

- Under **Commission Implementing Regulation (EU) 2025/2245** (7 Nov 2025), the EU increased maximum DHA in food supplements from characterized *Schizochytrium* sp. (`ATCC PTA-9695`) oil to `1 g DHA/day` for ages >3 years (including pregnant and lactating women; <3 years remains capped at `250 mg/day`).
- **Why Tier 3 remains accurate**: Existing bioavailability (`PMID 41096614`, `18589030`) and lipid-lowering data (`PMID 22113870`, `25123060`, noting LDL-C elevation risk) hold. PreventE4 reinforces brain DHA target engagement without establishing cognitive or structural protection, consistent with the mixed earlier cognitive corpus (`PMID 20434961` vs `21045096`). Future copy edits should note strain verification/QPS status when discussing *Schizochytrium* sourcing. No class-wide safety alert was identified.

```json
{
  "new_pmids": [
    "42315445",
    "40490846",
    "42125558",
    "39844827"
  ]
}
```