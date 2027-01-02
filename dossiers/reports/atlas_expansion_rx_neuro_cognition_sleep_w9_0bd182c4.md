<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 9 Expansion Overview (`rx` / `neuro_cognition_sleep`)

This wave proposes **12 novel, off-patent Rx generics** (predominantly EU, Japanese, and repurposed US generics) matching the depth and specificity of existing atlas entries (`Fasudil`, `Mianserin`, `Naftidrofuryl`, `Piribedil`, `Etifoxine`, `Sulthiame`). Every PMID below was verified live via NCBI PubMed (`esearch.fcgi`, `esummary.fcgi`, and full XML `efetch.fcgi` abstract review) with zero duplication against the 30-item `existing_sample` or core longevity staples.

#### 1. Neuroprotection & Neurodegeneration
- **Ibudilast (Progressive MS Brain Atrophy)** — PMID `30157388` (*N Engl J Med* 2018, SPRINT-MS, NCT01982942, n=255): BBB-penetrant PDE/MIF/TLR4 inhibitor (generic in Japan; investigational for MS/ALS in the US) slowed annual brain parenchymal fraction loss over 96 weeks (`-0.0010` vs `-0.0019`/yr, P=0.04; ~2.5 mL less tissue loss). Caveat: higher GI events, headache, and depression.
- **Atomoxetine (MCI Neuroprotection & CSF Tau)** — PMID `34919634` (*Brain* 2022, n=39): 12-month double-blind crossover NET inhibitor in biomarker-confirmed Alzheimer MCI. Caveat: primary CSF cytokine endpoints (IL-1α, TECK) were unmeasurable in most samples and short-term cognition did not change, yet secondary CSF Tau and pTau181 fell significantly alongside higher plasma BDNF and temporal FDG-PET uptake.
- **Zonisamide (DLB & Parkinsonian Motor Function)** — PMID `29367449` (*Neurology* 2018, n=158): 12-week Phase 2 adjunct to levodopa in dementia with Lewy bodies. At 50 mg/day, UPDRS-III improved (`-4.1` vs placebo, P=0.003) without worsening cognition or BPSD, though total adverse events rose (`65.3%` vs `50.0%`).

#### 2. Cognition & Dementia Care
- **Dalfampridine (MS Processing Speed)** — PMID `31331968` (*Neurology* 2019, n=120): 12-week RCT (10 mg twice daily, 2:1) improved SDMT information processing speed (`9.9` vs `5.2`, P=0.0018, d=0.60), PASAT, and cognitive fatigue; gains waned at 4-week post-treatment follow-up.
- **Nicergoline (Mild-to-Moderate Dementia)** — PMID `2646350` (*J Am Geriatr Soc* 1989, n=315): 6-month multicenter RCT of 60 mg/day vs placebo; mean total SCAG difference favored nicergoline by `5.5` at 3 months and `9.8` at 6 months. Caveat: older 1989 trial predating modern AD biomarker criteria.
- **Tiapride (Dementia Agitation & Aggression)** — PMID `10928308` (*Psychopharmacology (Berl)* 2000, n=306): 21-day RCT (100–300 mg/day) vs haloperidol and placebo matched haloperidol's behavioral response (`63%` vs `69%`, placebo `49%`) with far fewer extrapyramidal symptoms (`16%` vs `34%`, P=0.003) and preserved MMSE.

#### 3. Sleep Architecture & Sleep Apnea
- **Tiagabine (Slow-Wave Sleep in Insomnia)** — PMID `16260179` (*Sleep Med* 2006, n=58): 5-period Latin-square crossover (4–16 mg) showed dose-dependent slow-wave sleep gains across all doses and lower wake after sleep onset (significant at 16 mg). Doses up to 8 mg matched placebo tolerability; 12–16 mg caused dizziness, nausea, and residual effects.
- **Trimipramine (REM-Sparing Primary Insomnia)** — PMID `12237787` (*Pharmacopsychiatry* 2002, n=55): 4-week RCT (~100 mg/day) vs placebo and lormetazepam improved sleep efficiency without REM suppression or rebound. Caveat: primary endpoint (total sleep time) did not reach significance vs placebo.
- **Reboxetine (Obstructive Sleep Apnea)** — PMID `36004739` (*J Clin Sleep Med* 2023, n=16): Single-dose 4 mg three-way crossover RCT reduced AHI (`-5.4` events/h, P=0.03), 4% ODI (`-5.2`, P=0.02), and lifted nadir SpO2 (`+7%`, P=0.01). Distinct noradrenergic mechanism from existing entry `Sulthiame` (carbonic anhydrase inhibitor); caveat: small single-night sample with stronger AHI effect in men.

#### 4. Mood & Anxiety Disorders
- **Opipramol (Generalized Anxiety Disorder)** — PMID `11199949` (*J Clin Psychopharmacol* 2001, n=307): 28-day sigma-1/2 ligand RCT (200 mg/day vs alprazolam 2 mg/day vs placebo) improved HAM-A (P<0.05) and global response (`63%` vs `47%` placebo) with less sedation than alprazolam.
- **Tandospirone (Vascular Depression & Insomnia)** — PMID `40382735` (*CNS Drugs* 2025, n=123, mean age 70.6 yr): 12-week double-blind RCT adding tandospirone citrate (10 mg TID) to escitalopram significantly improved PSQI, AIS, and PSG sleep macrostructure with comparable adverse events (P=0.842).
- **Pirlindole (Major Depression & Anxiety)** — PMID `21053988` (*Clin Drug Investig* 2011): Meta-analysis of 9 active-comparator RCTs (mean Jadad 3.7/5) found comparable HDRS response (`OR 1.52`, P=0.11) and greater HARS anxiety reduction (`0.26`, P=0.03). Mechanistically adjacent to existing entry `Moclobemide` (both reversible MAO-A inhibitors), though structurally distinct (tetracyclic).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Ibudilast (Progressive MS Brain Atrophy)",
      "pmid": "30157388",
      "rationale": "In the 96-week SPRINT-MS phase 2 RCT (n=255), oral ibudilast (≤100 mg/day) slowed brain parenchymal fraction loss vs placebo (-0.0010 vs -0.0019/yr; difference 0.0009, 95% CI 0.00004–0.0017, P=0.04"
    },
    {
      "name": "Atomoxetine (MCI Neuroprotection & CSF Tau)",
      "pmid": "34919634",
      "rationale": "In a 12-month double-blind crossover phase 2 RCT in biomarker-confirmed Alzheimer MCI (n=39), atomoxetine did not alter cognition and primary CSF cytokines (IL-1α, TECK) were largely unmeasurable, but secondary CSF Tau and pTau181"
    },
    {
      "name": "Zonisamide (DLB & Parkinsonian Motor Function)",
      "pmid": "29367449",
      "rationale": "In a 12-week phase 2 RCT in dementia with Lewy bodies (n=158), adjunct zonisamide 50 mg/day improved UPDRS part 3 score vs placebo (-4.1, 95% CI -6.8 to -1.4, P=0.003) without worsening cognition or BPSD"
    },
    {
      "name": "Dalfampridine (MS Processing Speed)",
      "pmid": "31331968",
      "rationale": "In a 12-week double-blind RCT in multiple sclerosis with impaired processing speed (n=120), dalfampridine 10 mg twice daily increased SDMT scores vs placebo (mean change 9.9 vs 5.2, P=0.0018, d=0.60) and improved PASAT and cognitive"
    },
    {
      "name": "Tiagabine (Slow-Wave Sleep in Insomnia)",
      "pmid": "16260179",
      "rationale": "In a five-period randomized crossover PSG trial in primary insomnia (n=58), tiagabine (4–16 mg) dose-dependently increased slow-wave sleep percentage and reduced wake after sleep onset (significant at 16 mg)"
    },
    {
      "name": "Trimipramine (REM-Sparing Primary Insomnia)",
      "pmid": "12237787",
      "rationale": "In a 4-week double-blind, placebo- and lormetazepam-controlled PSG trial in primary insomnia (n=55), trimipramine (avg 100 mg/day) significantly enhanced sleep efficiency without REM suppression or rebound and with marginal side effects,"
    },
    {
      "name": "Reboxetine (Obstructive Sleep Apnea)",
      "pmid": "36004739",
      "rationale": "In a three-way randomized crossover PSG trial in OSA (n=16), single-dose reboxetine 4 mg alone reduced AHI by 5.4 events/h (95% CI -10.4 to -0.3, P=0.03), lowered 4% ODI by 5.2±7.2 events/h (P=0.02), and raised nadir SpO2 by 7±11%"
    },
    {
      "name": "Opipramol (Generalized Anxiety Disorder)",
      "pmid": "11199949",
      "rationale": "In a 28-day multicenter RCT in generalized anxiety disorder (n=307), the sigma-1/2 ligand opipramol (200 mg/day) significantly outperformed placebo on HAM-A (P<0.05) and global improvement (63% vs 47% placebo"
    },
    {
      "name": "Tandospirone (Vascular Depression & Insomnia)",
      "pmid": "40382735",
      "rationale": "In a 12-week double-blind RCT of older adults with vascular depression and chronic insomnia (n=123, mean age 70.6 yr), adding tandospirone citrate (10 mg TID) to escitalopram significantly improved PSQI, AIS, and PSG sleep macrostructure"
    },
    {
      "name": "Pirlindole (Major Depression & Anxiety)",
      "pmid": "21053988",
      "rationale": "In a systematic review (13 trials) and meta-analysis of 9 active-comparator RCTs in adult major depression (mean Jadad 3.7/5), pirlindole showed comparable HDRS 50% response (OR 1.52, 95% CI 0.92–2.51, P=0.11) and significantly greater"
    },
    {
      "name": "Nicergoline (Mild-to-Moderate Dementia)",
      "pmid": "2646350",
      "rationale": "In a 6-month multicenter double-blind RCT in mild-to-moderate dementia (n=315), nicergoline 60 mg/day significantly outperformed placebo on the total SCAG scale, with mean differences of 5.5 (95% CI 3.6–7.4) at 3 months and 9.8 (95% CI"
    },
    {
      "name": "Tiapride (Dementia Agitation & Aggression)",
      "pmid": "10928308",
      "rationale": "In a 21-day multicenter RCT of elderly patients with dementia and agitation (n=306), tiapride (100–300 mg/day) matched haloperidol response on MOSES irritability/aggressiveness (63% vs 69%"
    }
  ]
}
```