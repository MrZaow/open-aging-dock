<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Scope & Deduplication

Wave 1 expansion for `generics_atlas` (`target_scope: "rx"`, theme `neuro_cognition_sleep`) identifies **12 off-patent prescription generics** spanning sleep architecture, delirium prevention, neurodegenerative repurposing, cholinergic/glutamatergic cognition, mood, acute neurorecovery, and prefrontal cognitive aging. None overlap with the 29 sampled existing entries (e.g., Lithium, Micronized Progesterone, LDN, GLP-1s, SGLT2is, statins, ARBs, Rapamycin, Metformin) or core OTC staples. All 12 PMIDs were retrieved and verified live via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`), and every quantitative claim below is taken directly from the verified abstracts.

### Thematic Breakdown & Evidence Calibration

- **Sleep & Delirium Prevention (3 generics):**
  - **Low-Dose Doxepin (1–3 mg)** (`PMID: 21102997`, *Sleep* 2010): 12-week double-blind PSG/outpatient RCT (n=240) in elderly chronic primary insomnia showing sustained improvements in sleep maintenance and early morning awakenings without significant next-day residual sedation, memory impairment, anticholinergic effects, or weight gain.
  - **Ramelteon** (`PMID: 24554232`, *JAMA Psychiatry* 2014): Multicenter RCT (n=67) of 8 mg/day for 7 nights in hospitalized adults aged 65–89, lowering delirium incidence (3% vs 32%, P=0.003; RR 0.09, 95% CI 0.01–0.69).
  - **Trazodone (Low-Dose 50 mg)** (`PMID: 24495406`, *Am J Geriatr Psychiatry* 2014): 2-week double-blind RCT (n=30) in Alzheimer's disease with sleep disturbances, increasing actigraphic sleep by 42.5 minutes/night and nighttime percent sleep by 8.5 percentage points without daytime sleepiness or cognitive worsening.

- **Neuroprotection & AD/MCI Repurposing (4 generics):**
  - **Atomoxetine** (`PMID: 34919634`, *Brain* 2022): 12-month double-blind crossover Phase II RCT (n=39) in biomarker-confirmed MCI due to AD; lowered CSF total Tau and pTau181 (not amyloid-β42), raised plasma BDNF, normalized synaptic/metabolic/glial-immunity CSF panels, and increased temporal-lobe FDG-PET uptake and insula–hippocampus connectivity.
  - **Riluzole** (`PMID: 34145880`, *Brain* 2021): 6-month Phase II double-blind RCT in probable AD (MMSE 19–27); slowed FDG-PET cerebral glucose metabolism decline (most robustly in posterior cingulate) versus placebo and engaged posterior cingulate glutamate correlating with cognition.
  - **Rasagiline** (`PMID: 19776408`, *N Engl J Med* 2009): ADAGIO delayed-start RCT (n=1,176) in untreated early Parkinson's disease; 1 mg/day met all three hierarchical endpoints consistent with possible disease modification, whereas 2 mg/day did not (warranting cautious interpretation).
  - **Levetiracetam** (`PMID: 34570177`, *JAMA Neurol* 2021): LEV-AD Phase 2a crossover RCT (n=34 AD adults, 28 completers); null on overall NIH-EXAMINER composite (P=0.55), but improved Stroop interference naming (+7.4 points, P=0.046) and virtual route learning (P=0.02) in the prespecified subgroup with epileptiform activity.

- **Established Cognition & Acute Neurorecovery (3 generics):**
  - **Memantine** (`PMID: 12672860`, *N Engl J Med* 2003): 28-week multicenter RCT (n=252) in moderate-to-severe AD reducing clinical deterioration on ADCS-ADLsev (P=0.02 LOCF) and Severe Impairment Battery (P<0.001 LOCF), without excess adverse events.
  - **Galantamine** (`PMID: 15537482`, *Curr Med Res Opin* 2004): Post-hoc pooled analysis of 4 RCTs (n=694 mild AD, 24 mg/day for 6 months) showing ADAS-cog improvement (-1.5 vs +0.2, P=0.001) and higher CIBIC global improvement (26.9% vs 14.3%, P<0.001).
  - **Amantadine** (`PMID: 22375973`, *N Engl J Med* 2012): 4-week multicenter RCT (n=184) in post-traumatic disorders of consciousness, accelerating Disability Rating Scale recovery during active treatment (slope difference 0.24 points/week, P=0.007), with similar 6-week totals after washout.

- **Mood & Prefrontal Aging Calibration (2 generics):**
  - **Bupropion (Extended-Release)** (`PMID: 31301615`, *J Affect Disord* 2019): 8-week double-blind RCT (n=534 analyzed) showing non-inferiority to escitalopram on HAMD-17 (-14.5 vs -15.4) with lower nausea (10.5% vs 18.7%).
  - **Guanfacine** (`PMID: 30007160`, *Neurobiol Aging* 2018): 12-week RCT (n=123 healthy adults ≥75) reporting a null effect on prefrontal executive function (PEF6: P=0.06 at 0.1 mg, P=0.47 at 0.5 mg), providing valuable negative calibration against cognitive-enhancement hype in cognitively normal aging.

### Next-Step Curation Priority

Prioritize full dossier generation for **Atomoxetine**, **Riluzole**, **Low-Dose Doxepin (1–3 mg)**, **Ramelteon**, and **Levetiracetam** (highest repurposing novelty and aging-specific biomarker/sleep endpoints), followed by **Trazodone (Low-Dose 50 mg)** and **Guanfacine** (explicitly capturing ongoing REST protocol and null aging-cognition findings).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Low-Dose Doxepin (1–3 mg)",
      "pmid": "21102997",
      "rationale": "In a 12-week multicenter, double-blind, placebo-controlled PSG/outpatient RCT of elderly patients with chronic primary insomnia (n=240), nightly doxepin 1 mg and 3 mg produced sustained improvements in sleep maintenance and early morning"
    },
    {
      "name": "Ramelteon",
      "pmid": "24554232",
      "rationale": "In a multicenter, rater-blinded RCT of 67 acutely hospitalized patients aged 65–89, nightly ramelteon (8 mg for 7 days) significantly reduced delirium incidence versus placebo (3% vs 32%, P=0.003; RR 0.09, 95% CI 0.01–0.69)."
    },
    {
      "name": "Trazodone (Low-Dose 50 mg)",
      "pmid": "24495406",
      "rationale": "In a 2-week double-blind, placebo-controlled RCT in community-dwelling Alzheimer's disease patients with sleep disturbances (n=30), trazodone 50 mg nightly increased actigraphic sleep by 42.5 minutes/night and nighttime percent sleep by"
    },
    {
      "name": "Rasagiline",
      "pmid": "19776408",
      "rationale": "In the 72-week double-blind ADAGIO delayed-start RCT of 1,176 untreated early Parkinson's disease patients, early rasagiline 1 mg/day met all three hierarchical UPDRS endpoints consistent with a possible disease-modifying effect."
    },
    {
      "name": "Galantamine",
      "pmid": "15537482",
      "rationale": "In a pooled post-hoc subset analysis of four randomized trials in mild Alzheimer's disease (n=694, MMSE 21–24), galantamine 24 mg/day for 6 months improved ADAS-cog scores versus placebo (-1.5 vs +0.2, P=0.001)."
    },
    {
      "name": "Memantine",
      "pmid": "12672860",
      "rationale": "In a 28-week multicenter RCT of 252 patients with moderate-to-severe Alzheimer's disease, NMDA antagonist memantine (20 mg/day) reduced clinical deterioration on ADCS-ADLsev (P=0.02 LOCF) and the Severe Impairment Battery (P<0.001 LOCF)"
    },
    {
      "name": "Riluzole",
      "pmid": "34145880",
      "rationale": "In a 6-month multicenter Phase II double-blind RCT in probable Alzheimer's disease (MMSE 19–27), the glutamate modulator riluzole preserved FDG-PET cerebral glucose metabolism relative to placebo, most robustly in the posterior cingulate"
    },
    {
      "name": "Atomoxetine",
      "pmid": "34919634",
      "rationale": "In a 12-month double-blind crossover Phase II RCT in biomarker-confirmed MCI due to Alzheimer's disease (n=39), norepinephrine transporter inhibitor atomoxetine significantly lowered CSF total Tau and pTau181 (without changing"
    },
    {
      "name": "Levetiracetam",
      "pmid": "34570177",
      "rationale": "In the LEV-AD Phase 2a randomized double-blind crossover trial in Alzheimer's disease (n=34 enrolled, 28 completed), levetiracetam was well tolerated and neutral on the primary NIH-EXAMINER composite (P=0.55)."
    },
    {
      "name": "Amantadine",
      "pmid": "22375973",
      "rationale": "In a 4-week multicenter placebo-controlled RCT of 184 patients in a vegetative or minimally conscious state after severe traumatic brain injury, amantadine accelerated functional recovery on the Disability Rating Scale (slope difference"
    },
    {
      "name": "Bupropion (Extended-Release)",
      "pmid": "31301615",
      "rationale": "In an 8-week double-blind, active-control non-inferiority RCT of major depressive disorder (n=534 analyzed), bupropion XL (150–300 mg/day) was non-inferior to escitalopram (10–20 mg/day) on HAMD-17 (LS mean change -14.5 vs -15.4"
    },
    {
      "name": "Guanfacine",
      "pmid": "30007160",
      "rationale": "In a 12-week double-blind RCT of 123 cognitively normal older adults aged 75 and older, neither 0.1 mg nor 0.5 mg daily guanfacine improved the 6-task prefrontal executive function composite (PEF6) versus placebo (P=0.06 and P=0.47,"
    }
  ]
}
```