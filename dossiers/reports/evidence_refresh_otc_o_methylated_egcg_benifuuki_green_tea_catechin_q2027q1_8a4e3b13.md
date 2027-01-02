<!-- task_key=evidence_refresh:otc:o_methylated_egcg_benifuuki_green_tea_catechin:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: CONFIRMED (Tier 3 — No Tier Change)

Because the pre-fetched 2024–2026 PubMed payload failed with HTTP 429, live verification was performed directly against NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, `efetch.fcgi`, and PMC XML for `PMC13822041`) covering 2024–2027 records for Benifuuki, EGCG3''Me / O-methylated EGCG, and class-level green tea catechin safety. Existing core references (`24561771`, `28680384`, `30029523`, `19003003`, `24088254`, `32625874`, `32892374`, `39748104`) were confirmed via `esummary.fcgi`.

#### 1. Compound-Specific Human Evidence (Benifuuki / O-Methylated EGCG)
- **No new standalone human RCTs** evaluating Benifuuki green tea or isolated O-methylated EGCG (EGCG3''Me) were indexed in PubMed during 2024–2026. Recent Benifuuki/EGCG3''Me primary articles are non-clinical (e.g., enzymatic O-methyltransferase mutagenesis `41253104`, plant multi-omics `40389844`, and *Camellia* metabolite profiling `40276233`).
- **New systematic review & network meta-analysis — PMID `43114303`** (Fan R et al., *BMC Complement Med Ther*, Sep 2026; doi:10.1186/s12906-026-05571-4; `PMC13822041`; PROSPERO CRD420251052539): Evaluated 24 plant-derived active substances across 27 RCTs (1,681 participants; search through March 2025) for allergic rhinitis. The sole Benifuuki trial included is the already-indexed Masuda et al. 2014 RCT (`24561771`; n=26 treatment vs 25 control; outcomes TNSS, VAS, EOS). Benifuuki was not among the top-ranked interventions reported in the abstract conclusions (Tomato Extract for TNSS, *Glycyrrhiza glabra* for SNOT-22, Spirulina for VAS/QoL, Fermented Red Ginseng for IgE, *Flos Magnoliae* volatile oil for EOS, and Phlai for IL-5).

#### 2. Class-Level Safety, Pharmacokinetics & Regulatory Context
- **Fasting exposure vs. hepatotoxicity — PMID `43027674`** (Sümer A et al., *Int J Mol Sci*, Oct 2026; doi:10.3390/ijms27219420): Structured narrative review separating human-demonstrated evidence from preclinical inference. Two small randomized within-subject comparisons show concentrated catechin/EGCG preparations taken after an overnight fast yield higher peak plasma concentrations and systemic exposure than fed dosing. High-dose, long-term extracts raise serum aminotransferases in a susceptible minority, and hepatic events cluster among catechin-rich bolus preparations rather than brewed tea; clinically apparent liver injury (`HLA-B*35:01`-associated, already captured by `32892374`) is idiosyncratic rather than purely dose-determined. Fasting itself is framed as an exposure modifier, not an independently established cause of clinical hepatotoxicity in humans.
- **Ongoing HILI surveillance — PMID `39136211`** (Halegoua-DeMarzio D et al., *Liver Int*, Mar 2025): Notes herbal and dietary supplements account for 20% of DILI cases in DILIN, with green tea extract remaining among major implicated agents.
- **Clinical synthesis — PMID `40807299`** (Ferrari E et al., *Molecules*, Jul 2025): Synthesizes 17 recent clinical studies on green tea extracts/EGCG across toxicity/detoxification, drug PK, cognition, inflammation, and obesity/metabolism, underscoring genotyping for catechin-metabolizing enzymes when interpreting liver injury biomarkers and checking drug–catechin interactions (already captured for PK perpetrator effects by `39748104`, showing 18–99% decreases in systemic drug exposure in 72% of clinical analyses).
- **Additional screened records (not added to `new_pmids`)**: `39857788` (2025 obesity/NAFLD EGCG review), `42359071` (2026 digestive disease meta-analysis limited to 63 animal studies / 738 animals), and `30000907` (LactMed *Green Tea* entry with 2025 contribution date; no oral GTE breastfeeding studies).

#### 3. Regulatory & Tier Assessment
Existing EFSA (`32625874`; supplement EGCG >=800 mg/day liver transaminase concern), Health Canada/USP food-dosing warnings, `HLA-B*35:01` idiosyncratic injury framing (`32892374`), and drug-interaction cautions (`39748104`) remain aligned with 2025–2026 reviews. No regulatory ban or landmark positive Benifuuki RCT warrants revising **Tier 3**; adding PMIDs `43114303`, `43027674`, `39136211`, and `40807299` keeps the bibliography current.

```json
{
  "new_pmids": [
    "43114303",
    "43027674",
    "39136211",
    "40807299"
  ]
}
```