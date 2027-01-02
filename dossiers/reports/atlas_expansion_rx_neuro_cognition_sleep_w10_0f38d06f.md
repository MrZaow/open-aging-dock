<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w10 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 10 Expansion Audit (`rx` / `neuro_cognition_sleep`)

This wave proposes **12 novel, off-patent Rx generics** spanning neuroinflammation, glutamatergic neuroprotection, slow-wave sleep architecture, non-sedating anxiolysis, dopaminergic motivation, and vascular/degenerative dementia. Every primary PMID (plus corroborating records cited below) was live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

#### Deduplication & Scope Verification
- **Zero overlap with `existing_sample`**: Checked against all 30 provided entries, including CNS drugs such as nicergoline, pirlindole, reboxetine, trimipramine, opipramol, tandospirone, tolperisone, dalfampridine, sulthiame, and pirenzepine.
- **Mechanistic differentiation**: Avoids core staples (e.g., donepezil, memantine, modafinil, trazodone, SSRIs, gabapentinoids) and diversifies mechanisms relative to existing entries (e.g., TSPO neurosteroidogenesis, atypical 2,3-benzodiazepine modulation, GAT-1 inhibition, PDE/MIF/TLR4 inhibition, glutamate modulation, free-radical scavenging, and selective D2/D3 modulation). Moclobemide (a benzamide RIMA studied in elderly dementia/depression) is distinct in molecule and indication from pirlindole (tetracyclic).

#### Evidence Tier & Clinical Caveats
1. **High-impact Phase II/III RCTs (`n` or major endpoints)**:
   - **Ibudilast** (`30157388`, *N Engl J Med* 2018, NCT01982942): 96-week Phase 2 progressive MS trial showing ~2.5 mL less brain-tissue loss vs placebo (P=0.04); GI symptoms, headache, and depression were more frequent.
   - **Etifoxine** (`41763071`, *J Anxiety Disord* 2026): Phase III non-inferiority RCT vs alprazolam in GAD with somatic symptoms (supported by `25620535`, *Adv Ther* 2015, in adjustment disorder with anxiety), achieving comparable HAM-A reductions without dependence liability.
   - **Edaravone** (`28522181`, *Lancet Neurol* 2017): Phase III RCT showing smaller ALSFRS-R decline in well-defined early-stage ALS, with authors emphasizing no evidence of efficacy outside those narrow eligibility criteria.
   - **Tiapride** (`10928308`, *Psychopharmacology* 2000): 306-patient multicenter RCT matching haloperidol for dementia agitation/aggressiveness while cutting extrapyramidal symptoms (16% vs 34%, P=0.003).
   - **Moclobemide** (`8837903`, *Br J Psychiatry* 1996): 694-patient multicenter RCT confirming antidepressant efficacy in both dementia+depression and MDE+cognitive decline subgroups (P=0.001 each) without cognitive impairment or tyramine reactions.
2. **Targeted Repurposing & Sleep/Motivation RCTs**:
   - **Riluzole** (`34145880`, *Brain* 2021): Phase II AD RCT demonstrating better preservation of regional cerebral glucose metabolism vs placebo and glutamate-cognition coupling.
   - **Piribedil** (`23543483`, *Brain* 2013): 37-patient RCT providing class II evidence for Parkinsonian apathy (Robert Inventory +46.6% vs -2.3%, P=0.005).
   - **Tiagabine** (`16260179`, *Sleep Med* 2006): 58-patient Latin square crossover RCT showing dose-dependent slow-wave sleep gains and WASO reductions in primary insomnia, with next-morning alertness preserved at ≤8 mg.
   - **Tofisopam** (`38276013`, *Pharmaceuticals* 2024): 66-patient crossover pilot RCT vs diazepam and placebo in GAD showing non-sedating, cognition-sparing anxiolysis with placebo-like withdrawal.
3. **European Dementia / Nootropic Classics (older or mixed-quality evidence)**:
   - **Naftidrofuryl** (`22161372`, *Cochrane* 2011; corroborated by `10945510`, *Clin Ther* 2000): Well-tolerated with low-quality pooled gains in mood and cognition, though clinical global impression remained inconsistent.
   - **Pyritinol** (`1475039`, *Neuropsychobiology* 1992): 156 completers in a 12-week SDAT/MID RCT positive on CGI-2, SKT, SCAG, and quantitative EEG vigilance markers.
   - **Meclofenoxate** (`2506844`, *Arch Gerontol Geriatr* 1989): Small 8-week RCT (n=50, mean age 77) noting 48% vs 28% memory improvement; requires modern confirmatory replication.

All 12 entries are off-patent in major regulated markets (EU, Japan, and/or global generic markets) and ready for structured atlas curation.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Ibudilast (Progressive Multiple Sclerosis)",
      "pmid": "30157388",
      "rationale": "Off-patent PDE, MIF, and TLR4 inhibitor tested in a 96-week Phase 2 randomized placebo-controlled trial (SPRINT-MS, NCT01982942) in progressive multiple sclerosis at up to 100 mg/day."
    },
    {
      "name": "Etifoxine (Generalized Anxiety Disorder)",
      "pmid": "41763071",
      "rationale": "Off-patent non-benzodiazepine TSPO/neurosteroidogenic anxiolytic compared against alprazolam in a Phase III randomized, double-blind trial in generalized anxiety disorder with somatic symptoms."
    },
    {
      "name": "Tofisopam (Non-Sedating Anxiety Relief)",
      "pmid": "38276013",
      "rationale": "Off-patent atypical 2,3-benzodiazepine evaluated in a double-blind, randomized, crossover, placebo-controlled pilot trial of 66 GAD outpatients (50 mg TID vs diazepam 5 mg TID vs placebo)."
    },
    {
      "name": "Piribedil (Parkinsonian Apathy)",
      "pmid": "23543483",
      "rationale": "Off-patent selective D2/D3 dopamine agonist assessed in a 12-week double-blind, placebo-controlled RCT in 37 patients with Parkinson's disease apathy. Robert Inventory apathy scores improved 46.6% on piribedil versus worsening 2.3% on"
    },
    {
      "name": "Naftidrofuryl (Vascular & Mixed Dementia)",
      "pmid": "22161372",
      "rationale": "Off-patent vasodilator evaluated for dementia in a 2011 Cochrane systematic review and meta-analysis of oral therapy. It was well tolerated, and low-quality pooled evidence showed benefits on mood (SMD -0.80, 95% CI -1.26 to -0.34"
    },
    {
      "name": "Tiagabine (Slow-Wave Sleep Enhancement)",
      "pmid": "16260179",
      "rationale": "Off-patent GABA reuptake inhibitor studied in a five-period, randomized, double-blind, Latin square crossover trial of 58 adults with primary insomnia (4, 8, 12, and 16 mg vs placebo)."
    },
    {
      "name": "Riluzole (Alzheimer's Disease Glutamate)",
      "pmid": "34145880",
      "rationale": "Off-patent glutamate modulator investigated in a multicenter Phase II randomized, placebo-controlled trial in patients with Alzheimer's disease. Riluzole better preserved regional cerebral glucose metabolism relative to placebo and showed"
    },
    {
      "name": "Tiapride (Dementia Agitation & Aggression)",
      "pmid": "10928308",
      "rationale": "Off-patent selective D2/D3 antagonist compared against haloperidol (2-6 mg/d) and placebo in a 21-day multicenter double-blind RCT in 306 elderly patients with mild-to-moderate dementia."
    },
    {
      "name": "Edaravone (Early-Stage ALS Neuroprotection)",
      "pmid": "28522181",
      "rationale": "Off-patent free-radical scavenger tested in a Phase III randomized, double-blind, placebo-controlled trial in well-defined early-stage amyotrophic lateral sclerosis. Edaravone significantly slowed ALSFRS-R functional decline versus placebo"
    },
    {
      "name": "Pyritinol (Degenerative & Vascular Dementia)",
      "pmid": "1475039",
      "rationale": "Off-patent pyridoxine disulfide neurotrophic agent evaluated in a 12-week multicenter double-blind RCT (164 eligible, 156 completed) at 200 mg three times daily in Alzheimer-type and multi-infarct dementia."
    },
    {
      "name": "Meclofenoxate (Age-Related Memory Loss)",
      "pmid": "2506844",
      "rationale": "Off-patent nootropic (centrophenoxine) assessed in an 8-week randomized, double-blind, placebo-controlled trial at 2 g/day in 50 older adults (mean age 77) with medium-level dementia."
    },
    {
      "name": "Moclobemide (Late-Life Depression & Cognition)",
      "pmid": "8837903",
      "rationale": "Off-patent reversible MAO-A inhibitor evaluated at 400 mg/day in a 42-day international multicenter double-blind RCT of 694 elderly patients with dementia plus depression (n=511) or major depression with cognitive decline (n=183)."
    }
  ]
}
```