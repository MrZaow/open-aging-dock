<!-- task_key=evidence_refresh:otc:enzyme_treated_asparagus_extract_etas:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Evidence Refresh Summary (90-Day Watch — Q1 2027)

**Candidate:** Enzyme-Treated Asparagus Extract (ETAS) (`otc`)  
**Current Tier:** Tier 3  
**Verdict:** **CONFIRMED** (Tier 3 remains appropriate; no new PubMed-indexed human RCT, meta-analysis, or safety alert changes the existing assessment)

### 1. Verification of Already-Indexed Recent Human Evidence (`current_pmids`)

Live NCBI PubMed `esummary.fcgi` / `efetch.fcgi` verification confirms that all three landmark 2026 human publications on ETAS are **already present** in `current_pmids`:

- **PMID 42311153** (*Br J Nutr*, Oct 2026; PROSPERO `CRD42025636834`): PRISMA systematic review (University of Reading & Amino Up Co., Ltd.; searched through April 2025) synthesizing 18 adult studies (13 RCTs, 3 pre-post; n=503). Concludes asparagus-based supplementation offers *modest* benefits for cognition, mood, and stress physiology with consistent sleep-quality findings, while noting heterogeneity, small sample sizes, and the need for well-powered, long-term trials.
- **PMID 42968246** (*J Nutr Sci Vitaminol*, 2026; `UMIN000048006`): Double-blind RCT (Amino Up Co., Ltd. affiliation) in 66 healthy adults aged ≥40 y (60 analyzed), 300 mg/d ETAS vs placebo for 12 weeks. Primary endpoint (Cognitrax composite memory) improved more with ETAS at 6 wk (+12.8 points, p=0.006) and 12 wk (+9.0 points, p=0.048), with no ETAS-related adverse events.
- **PMID 42571331** (*Sleep Med X*, Dec 2026): Double-blind crossover RCT (funded and authored by Amino Up Co., Ltd.) in 38 adults with sleep dissatisfaction, 300 mg/d ETAS50 for 14 days (14-day washout). **Primary endpoint (EEG N3 deep sleep proportion) was not statistically significant**; secondary endpoints (wake time after sleep onset, total N1 time, and AIS total/awakening/daytime scores) improved.
- **Earlier baseline human & toxicology PMIDs verified:** 37650072 (2023 crossover pilot, n=27 mild-to-moderate dementia, NPI-Q-a p=0.045), 27465727 (2016 crossover RCT, 150 mg/d × 28 d, stress/fatigue/U-K test), 25297618 (2014 RCTs in healthy men), 24498968 (2014 preliminary HSP70 mRNA study), and 24389363 (2014 rat acute LD50 >2000 mg/kg, 90-day subchronic oral toxicity up to 2000 mg/kg/d, and negative Ames/micronucleus assays).

### 2. Newly Identified PubMed Record (Added to `new_pmids`)

- **PMID 41011115** (*Pharmaceuticals (Basel)*, Aug 2025): **Preclinical** aging study in SAMP8 mice fed 200 or 1000 mg/kg BW ETAS®50 for 12 weeks. Reported increased grip strength and muscle mass, upregulated PI3K/Akt/mTOR/p70S6K signaling, reduced FoxO1a/atrogin-1/MuRF-1/NF-κB markers, and improved mitochondrial biogenesis/quality markers (PGC1α, PINK1, autophagic flux). Mechanistically interesting for sarcopenia, but not human clinical evidence.

### 3. Excluded / Non-Tier-Changing Items

- **Pilot sleep RCT outside PubMed:** Takahashi et al. (*Functional Foods in Health and Disease*, Apr 2025; `UMIN000052913`) is not indexed in PubMed and is superseded by the expanded crossover trial already in `current_pmids` (**42571331**).
- **Generic asparagus BMS review:** PMID **40950801** (*Integr Med Res*, Mar 2026) evaluates non-ETAS *Asparagus officinalis* products for burning mouth syndrome (low GRADE certainty); excluded as out of scope.
- **Historical retraction note:** PMID **29710031** (2018 *in vitro* UV-B keratinocyte study) was retracted in 2018 (**30175797**); unrelated to oral human safety or current clinical efficacy claims.

### 4. Safety & Regulatory Watch

No FDA safety alerts, EFSA warnings, product recalls, or hepatotoxicity reports specific to ETAS were identified. Preclinical toxicology (**24389363**) and short-term human trials (**42968246**, **42571331**) report good tolerability without serious adverse events.

### 5. Rationale for Maintaining Tier 3

Human evidence remains small (n=27–66), short-term (14 days–12 weeks), geographically concentrated, and heavily manufacturer-funded/authored (Amino Up Co., Ltd.), with a null primary EEG N3 endpoint in **42571331**. Confirming **Tier 3** appropriately reflects modest emerging human benefits alongside unresolved independent replication and long-term durability gaps.

```json
{
  "new_pmids": [
    "41011115"
  ]
}
```