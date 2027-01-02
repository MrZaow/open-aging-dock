<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 7 Expansion Rationale (`rx` — `neuro_cognition_sleep`)

This wave expands the off-patent neurology, cognition, mood, sleep, and neuroprotection Rx backlog with 12 genuinely novel generics spanning five distinct mechanistic pillars absent from `existing_sample` and core early-wave staples:

- **Sleep Architecture (3):** *Tiagabine* (selective GAT-1 GABA reuptake inhibitor tested specifically in healthy older adults, increasing slow-wave sleep and sleep continuity at 4–8 mg), *Trimipramine* (atypical sedating TCA that improves sleep efficiency without REM suppression or rebound in primary insomnia), and *Mianserin* (tetracyclic alpha-2/5-HT2 antagonist accelerating recovery from post-stroke insomnia—distinct from the nortriptyline post-stroke depression entry already tracked).
- **Cognition, Neurovascular & Lewy Body Disease (3):** *Moclobemide* (reversible MAO-A inhibitor with n=694 elderly depression/cognitive decline RCT evidence showing concurrent HAM-D and SCAG Factor 1 gains), *Zonisamide* (low-dose 25–50 mg adjunct with Phase 3 RCT efficacy in dementia with Lewy bodies parkinsonism), and *Naftidrofuryl* (5-HT2A vasodilator evaluated in a 9-RCT Cochrane meta-analysis for dementia).
- **Mood, Motivation & Neuroplasticity (3):** *Amisulpride* (low-dose 50 mg D2/D3 antagonist acting presynaptically to augment dopaminergic tone in primary dysthymia), *Piribedil* (D2/D3 agonist & alpha-2 antagonist showing Class II RCT efficacy against parkinsonian apathy), and *D-Cycloserine* (NMDA glycine-site partial agonist evaluated across 20 RCTs of exposure-based fear extinction, with significant benefit specifically in anxiety disorders).
- **Neuroprotection & Motor Neurology (3):** *Fasudil* (Rho-kinase/ROCK inhibitor evaluated in the 2024 *Lancet Neurology* ROCK-ALS Phase 2 trial for safety/tolerability), *Mexiletine* (voltage-gated sodium channel blocker reducing ALS muscle cramp frequency in a Phase 2 RCT), and *Dalfampridine* (extended-release 4-aminopyridine potassium channel blocker with Phase 3 RCT confirmation for walking speed in multiple sclerosis).

### Regulatory & Evidence Caveats

- Several off-patent agents (*moclobemide*, *piribedil*, *amisulpride*, *mianserin*, *naftidrofuryl*, *fasudil*) are generic in Europe, Japan, or China rather than FDA-approved for these CNS indications in the US, consistent with existing global entries such as *minodronate* and *strontium ranelate*.
- Evidence maturity varies intentionally for balanced triage: *fasudil* (Phase 2 safety/tolerability only; longer oral efficacy trials pending), *mexiletine* (symptomatic cramp reduction; no ALSFRS-R/SVC slowing), *trimipramine* (sleep efficiency improved; primary TST endpoint neutral), *D-cycloserine* (overall nonsignificant across pooled OCD/PTSD/anxiety; significant only in anxiety subgroup), and *naftidrofuryl* (low-quality Cochrane evidence; global impression unconfirmed).
- All 12 PMIDs were live-verified via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full-abstract `efetch.fcgi`) against human clinical trial or meta-analysis records. No repository files or Supabase tables were modified.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Tiagabine (Slow-Wave Sleep in Older Adults)",
      "pmid": "16477953",
      "rationale": "In a randomized double-blind Latin-square polysomnography trial in 24 healthy older adults (mean age 68.0 years), tiagabine 4 mg increased total sleep time and slow-wave sleep minutes while reducing wake after sleep onset, and 8 mg"
    },
    {
      "name": "Trimipramine (Primary Insomnia)",
      "pmid": "12237787",
      "rationale": "In a 4-week double-blind placebo- and lormetazepam-controlled polysomnographic trial in 55 adults with primary insomnia, trimipramine (mean 100 mg/day) significantly enhanced sleep efficiency without suppressing REM sleep or causing"
    },
    {
      "name": "Moclobemide (Late-Life Depression With Cognitive Decline)",
      "pmid": "8837903",
      "rationale": "In an international multicenter double-blind RCT of 694 elderly patients (511 dementia with depression, 183 major depression with cognitive decline), moclobemide 400 mg/day for 42 days significantly improved HAM-D depression scores (p ="
    },
    {
      "name": "Zonisamide (Parkinsonism in Dementia With Lewy Bodies)",
      "pmid": "31982288",
      "rationale": "In a Japanese multicenter Phase 3 double-blind RCT of 346 mITT outpatients with dementia with Lewy bodies (mean age 77.2 years), 12 weeks of oral zonisamide 25 mg or 50 mg/day significantly improved UPDRS Part III motor scores versus"
    },
    {
      "name": "D-Cycloserine (Exposure Therapy Augmentation)",
      "pmid": "27314661",
      "rationale": "A meta-analysis of 20 randomized placebo-controlled trials (957 participants) of D-cycloserine-augmented exposure therapy found a small nonsignificant pooled effect (g = 0.15) across anxiety, OCD, and PTSD, alongside a statistically"
    },
    {
      "name": "Dalfampridine (Extended-Release 4-Aminopyridine)",
      "pmid": "20976768",
      "rationale": "In a 39-center Phase 3 double-blind RCT in multiple sclerosis (239 randomized, 237 mITT), oral extended-release dalfampridine 10 mg twice daily for 9 weeks yielded significantly more Timed 25-Foot Walk responders than placebo (42.9% vs"
    },
    {
      "name": "Piribedil (Parkinsonian Apathy)",
      "pmid": "23543483",
      "rationale": "In a 12-week double-blind placebo-controlled RCT in 37 Parkinson's disease patients with post-STN-stimulation apathy, piribedil (up to 300 mg/day) reduced Starkstein Apathy Scale scores by 34.6% versus 3.2% with placebo (p = 0.015) and"
    },
    {
      "name": "Fasudil (ROCK Inhibition in ALS)",
      "pmid": "39424560",
      "rationale": "Off-patent in Japan and China for cerebral vasospasm, IV fasudil (30 or 60 mg/day for 20 days) met co-primary safety and tolerability endpoints in the ROCK-ALS Phase 2 multicenter double-blind RCT (118 ITT participants) with zero"
    },
    {
      "name": "Mexiletine (Muscle Cramps in ALS)",
      "pmid": "26911633",
      "rationale": "In a 12-week Phase 2 multicenter double-blind RCT of 60 sporadic ALS patients, oral mexiletine (300 or 900 mg/day) reduced muscle cramp frequency to 31% (p = 0.047) and 16% (p = 0.002) of placebo, though progression rates did not differ"
    },
    {
      "name": "Mianserin (Post-Stroke Insomnia)",
      "pmid": "12499712",
      "rationale": "In a 1-year double-blind placebo-controlled RCT of 100 acute ischemic stroke patients, mianserin 60 mg/day accelerated recovery from insomnia symptoms with scores significantly favoring mianserin at 2 months (1.3 vs 0.8, p = 0.02) even in"
    },
    {
      "name": "Amisulpride (Low-Dose, Dysthymia)",
      "pmid": "9892856",
      "rationale": "In a 3-month multicenter double-blind RCT of 323 patients with primary dysthymia, low-dose amisulpride (50 mg/day) produced 63% CGI responders versus 33% for placebo (p < 0.0001) and twofold greater MADRS and SANS symptom improvements,"
    },
    {
      "name": "Naftidrofuryl (Dementia & Cognitive Impairment)",
      "pmid": "22161372",
      "rationale": "A Cochrane systematic review and meta-analysis of 9 RCTs (847 dementia patients) found oral naftidrofuryl well tolerated with improvements in functional performance/behavior (-1.04 standardized points, p = 0.003), mood (-0.80, p = 0.0006),"
    }
  ]
}
```