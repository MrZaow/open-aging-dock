<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w11 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 11 Off-Patent Rx Discovery: Neurology, Cognition, Mood, Sleep & Neuroprotection

All 12 candidates below are off-patent prescription generics absent from the supplied Wave 10 sample (335 existing slugs) and distinct from mainstream core agents. Every primary PMID (plus the two contextual comparator PMIDs cited below) was live-verified via NCBI PubMed `esummary.fcgi`, with abstract outcomes verified directly from NCBI E-utilities or Europe PMC records.

### Domain Breakdown & Key Human Evidence
- **Neuroprotection & Motor Neuron Disease:**
  - **Ibudilast** (`30157388`, *N Engl J Med* 2018, SPRINT-MS, n=255): Slowed whole-brain atrophy progression over 96 weeks in progressive MS (-0.0010 vs -0.0019/year, P=0.04; ~2.5 mL less tissue loss), with higher GI, headache, and depression adverse events.
  - **Fasudil** (`39424560`, *Lancet Neurol* 2024, ROCK-ALS, n=118 ITT): Met 180-day safety and tolerability co-primary endpoints in ALS (no drug-related SAEs), supporting longer, higher-dose oral efficacy trials.
  - **Mexiletine** (`33340120`, *Muscle Nerve* 2021, n=20): Reduced motor evoked potential amplitude (P=0.013) and accommodation half-time (P=0.002) over 4 weeks in sporadic ALS; a separate systematic review of 3 RCTs (n=141, PMID `32867586`) shows reduced cramp severity/frequency without disability or survival benefit.
- **Neurodegeneration & Cerebrovascular Perfusion:**
  - **Zonisamide** (`31982288`, *Parkinsonism Relat Disord* 2020, Phase 3, n=346 mITT): At 25 mg and 50 mg/day for 12 weeks in dementia with Lewy bodies, improved UPDRS part III scores vs placebo (-2.7 and -2.6 points, both P=0.005).
  - **Piribedil** (`23543483`, *Brain* 2013, n=37): Reduced Starkstein Apathy Scale scores by 34.6% vs 3.2% placebo (P=0.015) and Robert Inventory scores by 46.6% vs 2.3% worsening (P=0.005) in post-STN Parkinson's apathy.
  - **Nilvadipine** (`31203725`, *Hypertension* 2019, n=58 randomized): Increased left hippocampal cerebral blood flow (+24.4 mL/100 g/min, P=0.02) over 6 months in mild-to-moderate AD, though the Phase III NILVAD parent trial (n=511, PMID `30248105`) found no cognitive slowing on ADAS-Cog 12 (p=0.465).
- **Sleep & Mood in Aging Populations:**
  - **Sulthiame** (`41077049`, *Lancet* 2025, FLOW Phase 2, n=298): Lowered placebo-subtracted AHI3a over 15 weeks in moderate-to-severe OSA (-16.4% at 100 mg, -30.2% at 200 mg, -34.6% at 300 mg; p=0.032 to <0.0001), with dose-dependent paresthesia (22–57% vs 9% placebo).
  - **Tandospirone** (`40382735`, *CNS Drugs* 2025, n=123, mean age 70.6 y): Adjunctive 10 mg TID with escitalopram improved PSQI, AIS, and polysomnographic sleep macrostructure over 12 weeks in vascular depression with chronic insomnia, with AE incidence similar to placebo (P=0.842).
  - **Mianserin** (`12499712`, *Cerebrovasc Dis* 2003, n=100): At 60 mg/day post-stroke, accelerated recovery from insomnia symptoms (Hamilton insomnia score 1.3 vs 0.8 at 2 months, p=0.02).
  - **Lofepramine** (`8794599`, *Br J Clin Pract* 1996, n=138): Matched paroxetine on MADRS efficacy, cognitive test performance, and overall tolerability at 6 weeks.
- **Cognition-Sparing Spasticity & Geriatric Agitation:**
  - **Tolperisone** (`32390248`, *J Clin Pharm Ther* 2020): Matched placebo on driving, sleepiness, and digit-symbol coding cognition at 150 mg TID, contrasting with cyclobenzaprine impairment (P<0.01).
  - **Melperone** (`1353014`, *Curr Med Res Opin* 1992, n=96 across two trials): Pooled nursing-home double-blind data support efficacy with mild side effects for geriatric agitation and hostility/aggressiveness.

### Key Safety & Evidence Caveats
All candidates carry prescription-only monitoring needs (e.g., sulthiame paresthesia/hypocapnia, ibudilast GI/mood AEs, mianserin rare hematologic risk, melperone antipsychotic class cautions in dementia, and piribedil impulse-control risks). Where primary efficacy trials were neutral (nilvadipine ADAS-Cog 12, mexiletine ALS survival) or exploratory/phase 2 (fasudil, ibudilast), downstream atlas entries should reflect evidence maturity transparently.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Ibudilast",
      "pmid": "30157388",
      "rationale": "Off-patent PDE, MIF, and TLR4 inhibitor approved in Japan that slowed whole-brain atrophy progression over 96 weeks vs placebo in progressive multiple sclerosis (SPRINT-MS Phase 2 RCT, n=255"
    },
    {
      "name": "Fasudil (ALS Neuroprotection)",
      "pmid": "39424560",
      "rationale": "Off-patent Rho-kinase (ROCK) inhibitor approved in Japan and China for cerebral vasospasm that met co-primary safety and tolerability endpoints over 180 days in a multicenter Phase 2 ALS trial (ROCK-ALS, n=118 ITT"
    },
    {
      "name": "Sulthiame (Obstructive Sleep Apnea)",
      "pmid": "41077049",
      "rationale": "Off-patent carbonic anhydrase inhibitor anticonvulsant that dose-dependently lowered placebo-subtracted AHI3a over 15 weeks in moderate-to-severe obstructive sleep apnea (FLOW Phase 2 RCT, n=298: -16.4% at 100 mg, -30.2% at 200 mg, -34.6%"
    },
    {
      "name": "Piribedil (Parkinsonian Apathy)",
      "pmid": "23543483",
      "rationale": "Off-patent non-ergot D2/D3 partial agonist and alpha-2 antagonist that reduced Starkstein Apathy Scale scores by 34.6% vs 3.2% with placebo (P=0.015) and Robert Inventory scores by 46.6% vs 2.3% worsening (P=0.005) in a 12-week"
    },
    {
      "name": "Tandospirone (Vascular Depression & Insomnia)",
      "pmid": "40382735",
      "rationale": "Off-patent 5-HT1A partial agonist used in Japan and China; added at 10 mg TID to escitalopram for 12 weeks in older adults with vascular depression and chronic insomnia (RCT, n=123, mean age 70.6 years), it significantly improved PSQI,"
    },
    {
      "name": "Nilvadipine (Alzheimer Cerebral Blood Flow)",
      "pmid": "31203725",
      "rationale": "Off-patent dihydropyridine calcium channel blocker that lowered systolic BP (-11.5 mmHg, P<0.01) and increased left hippocampal cerebral blood flow (+24.4 mL/100 g/min, P=0.02"
    },
    {
      "name": "Zonisamide (Lewy Body Dementia Parkinsonism)",
      "pmid": "31982288",
      "rationale": "Off-patent sulfonamide anticonvulsant approved in Japan for Parkinson's motor symptoms; in a 12-week Phase 3 double-blind RCT in dementia with Lewy bodies (n=346 mITT, mean age 77.2 years), 25 mg and 50 mg/day significantly improved UPDRS"
    },
    {
      "name": "Mianserin (Poststroke Insomnia)",
      "pmid": "12499712",
      "rationale": "Off-patent tetracyclic alpha-2 and 5-HT2 antagonist antidepressant studied at 60 mg/day in a 1-year double-blind placebo-controlled trial of 100 acute ischemic stroke patients, where it accelerated recovery from poststroke insomnia and"
    },
    {
      "name": "Lofepramine (Major Depression & Cognition)",
      "pmid": "8794599",
      "rationale": "Off-patent second-generation tricyclic antidepressant widely used in Europe; in a 6-week double-blind RCT (n=138), it demonstrated comparable MADRS antidepressant efficacy, cognitive function performance, and overall tolerability relative"
    },
    {
      "name": "Mexiletine (ALS Hyperexcitability)",
      "pmid": "33340120",
      "rationale": "Off-patent Class IB sodium channel blocker evaluated at 300–600 mg/day for 4 weeks in a Phase 2 double-blind RCT of sporadic ALS (n=20); it reduced motor evoked potential amplitude (P=0.013) and accommodation half-time (P=0.002),"
    },
    {
      "name": "Tolperisone (Non-Sedating Muscle Relaxant)",
      "pmid": "32390248",
      "rationale": "Off-patent centrally acting muscle relaxant used in Europe and Asia for post-stroke spasticity; in a three-way randomized blinded crossover study, 150 mg TID matched placebo across simulated driving, self-reported sleepiness, and"
    },
    {
      "name": "Melperone (Dementia & Geriatric Agitation)",
      "pmid": "1353014",
      "rationale": "Off-patent butyrophenone antipsychotic used in parts of Europe for geriatric agitation and sleep disturbances; in a meta-analysis of two 4-week multicenter double-blind nursing-home trials (n=96 total), low-dose regimens including"
    }
  ]
}
```