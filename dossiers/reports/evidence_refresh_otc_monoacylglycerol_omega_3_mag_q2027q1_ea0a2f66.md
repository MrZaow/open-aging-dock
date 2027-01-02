<!-- task_key=evidence_refresh:otc:monoacylglycerol_omega_3_mag:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## 90-Day Living-Evidence Review: Monoacylglycerol Omega-3 (MAG)

**Verdict: CONFIRMED (Tier 2, OTC)**

### 1. Surveillance Scope & Findings (2024–2026)
Live NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) searches were performed on 2027-01-02 covering `monoacylglycerol`/`monoglyceride`/`MAG-EPA`/`MAG-DHA`/`MAG-O3`/`MaxSimil` combined with omega-3/EPA/DHA terms, plus author/trial follow-ups to NCT02333435.

- **No new 2025–2026 human RCTs or meta-analyses:** Every PubMed record indexed in 2025–2026 specific to MAG-form omega-3 consists of synthesis, emulsion, or materials-chemistry work (e.g., enzymatic 2-EPA MAG synthesis, cubosomes/coatings), in vitro digestion models, or unrelated lipidomics reviews—none alter human efficacy or safety conclusions.
- **Landmark 2024–2026 records already captured in `current_pmids`:**
  - `38519581` (*Commun Med (Lond)*, Mar 2024): Phase IIb double-blind RCT (NCT02333435, n = 130) testing 3 g/day MAG-EPA for 4–10 weeks before radical prostatectomy. Primary nuclear Ki-67 proliferation endpoint was null (3.10% vs 2.85%, p = 0.64), despite 4-fold higher prostate tissue EPA vs placebo (and higher plasma IL-7, p = 0.026).
  - `42517224` (*Circ Arrhythm Electrophysiol*, Aug 2026): Updated meta-analysis of 35 omega-3 trials (114,592 individuals) confirming dose-dependent atrial fibrillation (AFib) risk, with lower nutritional doses (<1,500 mg/day) not increasing AFib risk while higher pharmaceutical-level doses modestly raise risk primarily in high-CV-risk populations.

### 2. Newly Verified Supporting PMIDs (Not in `current_pmids`)
Four verified PubMed records strengthen context around MAG-EPA translational/secondary outcomes and MAG-OM3 carrier pharmacokinetics without warranting a tier change:
- **`38654015`** (*Nat Commun*, Apr 2024): Translational prostate cancer–microbiome analysis linked to MAG-EPA supplementation, reporting reduced tumor growth in mice and lower cancer upgrading in pre-prostatectomy patients alongside reduced gut *Ruminococcaceae* and fecal butyrate levels. Exploratory/mechanistic rather than a definitive primary clinical endpoint.
- **`37787025`** (*Cancer Med*, Oct 2023): Secondary analysis of the phase IIb MAG-EPA trial (n = 130; 3.75 g/day MAG-EPA vs high-oleic sunflower oil placebo up to 1 year post-prostatectomy). MAG-EPA showed no superiority over placebo on depression (HADS), anxiety, fear of recurrence, insomnia, fatigue, or perceived cognitive impairment.
- **`36558506`** (*Nutrients*, Dec 2022; pre-fetched): Triple-blind crossover PK study (n = 31) showing 400 mg curcuminoids with 1 g MAG-OM3 produced a 40% higher 1-hour plasma curcuminoid concentration and higher 24-hour AUC (166.8 ± 17.8 ng/mL·h) than rice oil (134.0 ± 12.7 ng/mL·h) or powder (163.1 ± 15.3 ng/mL·h).
- **`35291282`** (*J Nutr Sci*, 2022): Triple-blind crossover PK study showing CoQ10 co-administered with MAG-OM3 or rice oil doubled 48-hour AUC versus CoQ10 alone (ΔCmax: 2× with MAG-OM3, 2.5× with rice oil; sex × treatment interaction p = 0.0250 for AUC 0–6 h).

*(Additional trial context verified on PubMed: `36986098`, Nutrients Mar 2023, RCT-EPA QoL analysis in n = 130 men after radical prostatectomy, showed null ITT results and a modest 12-month per-protocol urinary irritation difference [MD = 5.5, p = 0.03]; because its abstract cites "fish oil" rather than explicitly naming MAG-EPA, it was excluded from `new_pmids`.)*

### 3. Safety & Regulatory Check
No FDA or EFSA bans, recalls, or MAG-specific safety alerts were identified through January 2027. EFSA maintains its general adult supplemental safety reference of up to 5 g/day combined EPA/DHA, while dose-dependent AFib guidance for high-dose marine omega-3 therapy (class-wide, already anchored by `42517224`) remains applicable to high-dose MAG regimens in patients with cardiovascular risk factors.

### 4. Tier Rationale
Human bioavailability superiority of MAG omega-3 over ethyl ester/standard forms (`32272659`, `33011737`, `33046141`, `27707818`) and cystic fibrosis fatty-acid correction (`29861448`) support **Tier 2**, while null hard/clinical oncology and psychological endpoints (`38519581`, `37787025`) and the absence of new 2025–2026 longevity or cardiovascular-outcome RCTs specific to MAG preclude promotion to Tier 1. Existing Tier 2 classification is **CONFIRMED**.

```json
{
  "new_pmids": [
    "38654015",
    "37787025",
    "36558506",
    "35291282"
  ]
}
```