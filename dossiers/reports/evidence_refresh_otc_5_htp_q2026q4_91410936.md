<!-- task_key=evidence_refresh:otc:5_htp:q2026q4 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

## Verdict: CONFIRMED (Tier 3)

**Candidate:** `5_htp` — 5-HTP (5-Hydroxytryptophan), OTC  
**Current baseline:** Tier 3 with 8 indexed PMIDs (`31504850`, `11869656`, `38309227`, `40944161`, `34403081`, `6187038`, `18308795`, `12508395`). Notably, both small single-blind 12-week older-adult RCTs from Singapore (n=30 each, 100 mg/day) — `38309227` (*Clin Nutr*, 2024: sleep quality and gut microbiota) and `40944161` (*Nutrients*, 2025: MoCA cognition and GDS mood scores) — are already captured in `current_pmids`.

### 1. Triage of Pre-Fetched 2024–2026 Queue
All 8 pre-fetched items (`43180873`, `43033102`, `42896437`, `42843034`, `42812410`, `42794015`, `42662800`, `42616424`) are non-human, plant, veterinary, or engineered-microbe studies (e.g., *Tagetes patula* extract, pregnant ewes, zebrafish toxicity, *Arabidopsis* enzyme characterization, *E. coli* Nissle 1917 engineering, rat tryptophan kinetics/sleep models). None provide human clinical efficacy or safety data.

### 2. Targeted Live PubMed Verification (New Human Records, 2024–2026)
Targeted NCBI E-utilities queries identified 4 priority human records not in `current_pmids`:

- **PMID `42623795`** (*Sleep Med*, 2026 Dec; epub 2026 Jul 31; Byun & Badrakalimuthu) — PRISMA systematic review (PROSPERO `CRD420261340322`; searched through 1 March 2026) of 18 studies on pharmacological treatments for vPSG-confirmed REM sleep behavior disorder (RBD) in synucleinopathies. Lists 5-HTP outside principal agents (clonazepam, melatonin, pramipexole) and concludes evidence for other agents remains **preliminary**, reinforcing the existing crossover pilot citation (`34403081`).
- **PMID `42197069`** (*Nutrients*, 2026 May 19; Schlemmer et al.) — Randomized, double-blind, placebo-controlled crossover trial (n=18 healthy volunteers, 17 completed; 100 mg/day *Griffonia simplicifolia* orally for 28 days, 4-week washout). **Null** on acute pain intensity after repetitive phasic heat application (β = -4.17; 95% CI -14.44 to 6.10; p = 0.401), thermal/pressure pain thresholds, conditioned pain modulation, wind-up ratio, and flare area. Mechanical allodynia distance **increased** vs placebo (β = 0.82; 95% CI 0.05–1.59; p = 0.038), interpreted as potential pronociceptive serotonergic facilitation. Mild transient adverse events occurred in 2/18 (11%).
- **PMID `42160304`** (*PLoS One*, 2026 May 20 epub; Jackson et al.) — Double-blind RCT of acute 5-HTP vs placebo on distractibility (Eriksen flanker and N-back + auditory distractor, 90 min post-dose) in adults with high (N=56) and low (N=56) ADHD traits. **Null** across all distractibility measures; on silent N-back trials, placebo improved while 5-HTP did not. Adverse events (fatigue, nausea, or vomiting) occurred in **19.6%** of the 5-HTP group.
- **PMID `41928689`** (*J Clin Psychopharmacol*, 2026 Jul–Aug; epub 2026 Apr 3; Chaikali & Jacobsen) — Clinical review of 5–6 decades of serotonin synthesis amplification (including 5-HTP and tryptophan) to augment SRIs. Notes historical augmentation signals, but emphasizes **poor drug properties** of 5-HTP and tryptophan and the absence of any FDA-approved SRI-adjunctive drug in this class.

*Additional lower-priority records checked (excluded from 4-PMID cap):* `41643230` (*Sleep Med*, 2026 May; exploratory pediatric combination trial, melatonin + 10 mg 5-HTP vs melatonin + 20 mg L-tryptophan in NDDs; 26 enrolled, 13 completed, no between-group differences); `38759493` (*Clin Nutr*, 2024 Jun; letter/comment on `38309227`, no abstract); `41568872` (*Analyst*, 2026 Feb; chiral QC method for separating L- vs prohibited D-5-HTP enantiomers in *G. simplicifolia* supplements).

### 3. Safety & Regulatory Check
No new human eosinophilia-myalgia / "Peak X" outbreak, new clinical toxicity withdrawal, or FDA drug approval was identified in PubMed 2024–2026. The two 2026 RCTs confirm known mild, self-limiting adverse effects (GI discomfort, nausea/vomiting, fatigue; 11–19.6%). Regulatory monitoring continues to reflect EU Novel Food scrutiny of high-concentration/isolated 5-HTP (vs *G. simplicifolia* extracts ≤30% 5-HTP), national restrictions (e.g., prohibited-plant listing in Belgium), lack of FDA drug approval, and the standing contraindication/serotonin syndrome warning with SSRIs, SNRIs, and MAOIs.

### 4. Rationale for Retaining Tier 3
No adequately powered, independently replicated older-adult or longevity RCT upgrades 5-HTP above Tier 3. Conversely, the null acute/experimental 2026 RCTs (`42197069`, `42160304`) target non-aging endpoints (pain sensitization, ADHD traits) and do not refute the small preliminary sleep/mood signals already covered. Tier 3 remains accurate.

```json
{
  "new_pmids": [
    "42623795",
    "42197069",
    "42160304",
    "41928689"
  ]
}
```