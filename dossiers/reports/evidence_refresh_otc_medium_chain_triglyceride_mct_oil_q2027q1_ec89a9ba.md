<!-- task_key=evidence_refresh:otc:medium_chain_triglyceride_mct_oil:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Living-Evidence Refresh: Medium-Chain Triglyceride (MCT) Oil (Tier 3 — CONFIRMED)

**Review Window:** 90-day PubMed watch (`2024–2026` human RCTs, systematic reviews, and regulatory alerts) against baseline PMIDs `38936302`, `34255085`, `37248908`, and `39125337`.

### 1. Audit of Pre-Fetched Feed
All 8 pre-fetched PubMed records (`42575778`, `42319763`, `41914983`, `40134818`, `40082070`, `39375714`, `39323241`, `39155976`) were off-target (e.g., cannabinoids dissolved in MCT carrier oil, triheptanoin for LC-FAOD, topical botanicals, pediatric ketogenic diets, infant massage, food emulsifiers) and were excluded from `new_pmids`. Live targeted NCBI PubMed E-utilities queries (`esearch`/`esummary`/`efetch`) identified the direct adult MCT evidence below.

### 2. Newly Verified High-Signal Evidence (`new_pmids`)
- **PMID 40044083** (*J Affect Disord*, Jun 2025; ChiCTR2200059641): 12-month double-blind RCT in older adults with mild cognitive impairment (`n = 280`, 70/arm). MCT alone (`14 g/d` C8 + `10 g/d` C10) modestly improved full-scale IQ vs placebo (β = `0.107`, 95% CI `0.006–0.208`), raised total ketone bodies (β = `10.540`), reduced mtDNA deletions (β = `−0.370`), and lowered plasma Aβ42 (β = `−3.318`). Combined MCT + DHA (`800 mg/d`) showed the largest overall signal.
- **PMID 42688103** (*Front Nutr*, 2026): PRISMA systematic review of oral/enteral MCT adverse events across **33 studies (`n = 1,100`)**. Gastrointestinal symptoms (diarrhea, abdominal pain, discomfort, nausea) predominate; moderate-to-severe reactions and dropouts are not uncommon at higher doses. Notably, `26.3%` (RoB 2) to `78.6%` (ROBINS-I) of studies carried high/serious risk of bias with frequent industry involvement, and long-term tolerability remains under-studied.
- **PMID 40431447** (*Nutrients*, May 2025): Longitudinal ¹⁸F-FDG PET/CT analysis from a 3-month RCT in healthy older adults (`n = 63`; `18 g/d` MCT jelly sticks vs LCT placebo). MCT lowered muscle glucose uptake (`SUVmean`, `p < 0.001`; negatively correlated with plasma βHB, `r = −0.57` to `−0.59`) and increased muscle density (HU) in psoas (`r = −0.61`) and vastus medialis (`r = −0.59`).
- **PMID 41698796** (*RMD Open*, Feb 2026; DRKS00025413): 16-week double-blind RCT in rheumatoid arthritis (`n = 61`; `30 g/d` MCT vs LCT, adding `30 g/d` fiber at week 8). MCT improved SF-36 quality-of-life domains, motivation (MFI-20), morning stiffness, and VAS pain intensity vs LCT control; benefits persisted after fiber addition.

### 3. Additional Supporting Literature & Regulatory Check
- **Exogenous ketosis & aging context:** A 51-study systematic review (**PMID 41097203**, *Nutrients*, 2025) notes that MCT-induced ketosis is frequently subtherapeutic and human data rely on surrogates without hard clinical endpoints. A 13-trial dementia review (**PMID 39047293**, *Nutr Rev*, 2025; search cutoff April 2022) found heterogeneity and insufficient data to confirm APOEε4 moderation. A sarcopenia network meta-analysis (**PMID 42942938**, *Nutrients*, Oct 2026; 20 RCTs, `n = 2,160`) flagged a leucine + vitamin D + MCT gait-speed signal (`SMD = 1.28`) supported by only a single RCT at very low certainty.
- **Mechanistic / exploratory RCTs:** `12 g/d` MCT improved acute inhibitory control and 4-week working memory vs olive oil in young adults (`n = 36`, **PMID 41443401**); co-ingested glucose dose-dependently blunted C8-MCT ketogenesis (`n = 11`, **PMID 41957196**); a PD crossover trial (**PMID 42992162**, NCT05469997) noted lower plasma IL-1β/IL-8 without severe adverse events.
- **Lipids & regulatory alerts:** No new FDA or EFSA safety alerts or recalls target MCT oil; GRAS/FSMP frameworks remain unchanged. Lipid neutrality in **PMID 34255085** (mild TG rise `+0.14 mmol/L`) is consistent with a small 12-week butter+MCT coffee trial (`n = 41` completers, **PMID 39027784**) showing no significant ApoB or LDL-C difference vs coffee alone, though underpowered.

### 4. Tier Rationale
**Verdict: `CONFIRMED` at Tier 3.** Emerging domain-specific RCTs (especially **PMID 40044083**) reinforce plausible cognitive and metabolic utility, but effect sizes are modest, lack independent multi-center replication, carry no mortality or CVD event data, and are tempered by GI tolerability limits, bias/industry-funding concerns (**PMID 42688103**), and carbohydrate-sensitive ketogenesis (**PMID 39125337**, **41957196**).

```json
{
  "new_pmids": [
    "40044083",
    "42688103",
    "40431447",
    "41698796"
  ]
}
```