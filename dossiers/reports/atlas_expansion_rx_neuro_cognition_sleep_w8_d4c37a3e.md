<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Scope & De-Duplication Summary

Wave 8 (`neuro_cognition_sleep_w8`) targeted novel, off-patent prescription (`rx`) generics across neurology, cognition, mood, sleep, and neuroprotection not represented in `existing_sample` (e.g., amisulpride, fasudil, mexiletine, mianserin, moclobemide, naftidrofuryl, piribedil, selegiline, sodium phenylbutyrate, topiramate) or core atlas staples (e.g., metformin, rapamycin, lithium, SSRIs, donepezil, memantine, modafinil, trazodone). All 12 primary PMIDs and 4 secondary context PMIDs were verified live against NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

### Candidate Distribution Across Theme Pillars

| Pillar | Candidates (Count) | Primary Verified PMIDs |
| :--- | :--- | :--- |
| Sleep, Apnea & Movement | Sulthiame, Tiagabine, Dipyridamole (3) | 41077049, 16260179, 34137476 |
| Mood, Anxiety & Late-Life Sleep | Etifoxine, Tandospirone, Opipramol (3) | 41763071, 40382735, 10793324 |
| Neurodegeneration & Cognition | Ibudilast, Zonisamide, Dalfampridine (3) | 33268562, 31982288, 31331968 |
| Nerve Repair, Autonomic & Motor | Pirenzepine, Droxidopa, Tolperisone (3) | 41352124, 24944260, 15885050 |

### Key Evidence Highlights & Caveats

- **Recent 2025–2026 RCT Anchors**: Four candidates carry 2025–2026 randomized trials—sulthiame in OSA (`41077049`, *Lancet* 2025; dose-dependent AHI3a reductions vs placebo alongside dose-dependent paresthesia), etifoxine in GAD with somatic symptoms (`41763071`, *J Anxiety Disord* 2026; non-inferior to alprazolam, corroborated by non-inferiority vs clonazepam in `33009629`), tandospirone plus escitalopram in older-adult vascular depression with chronic insomnia (`40382735`, *CNS Drugs* 2025), and topical 4% pirenzepine for axonal regeneration in type 2 diabetic peripheral neuropathy (`41352124`, *EBioMedicine* 2026; IENFD gains in mITT, though Norfolk QOL-DN improved only in the per-protocol set and local site reactions were higher).
- **Important Nuances for Curation**: Ibudilast (`33268562`) slowed gray-matter atrophy in progressive MS without reducing new T2/T1 inflammatory lesions, and a 2025 biomarker follow-up (`41342004`) found no effect on serum or CSF GFAP or contactin. Zonisamide improved DLB parkinsonism in Phase 3 (`31982288`), whereas a small 2025 Phase 2 pilot in prodromal Lewy body disease (`41326428`, n=29) showed no DaT-SPECT disease-modification benefit (p=0.817). Regional regulatory availability differs: etifoxine, opipramol, sulthiame, and tolperisone are established off-patent EU generics, ibudilast and tandospirone are established off-patent Rx generics in Japan/Asia, and oral pirenzepine is off-patent outside the US (repurposed topically in `41352124`).
- **Screened & Excluded Negative/Less-Clean Candidates**: Valacyclovir was excluded after the 2026 *JAMA* VALAD Phase 2 RCT (`41405855`, n=120) showed greater ADAS-Cog worsening with valacyclovir than placebo at 78 weeks (10.86 vs 6.92; p=0.01). Trimipramine (`2688037`) and cyclobenzaprine (`40627411`) were held back in favor of stronger/newer pure off-patent comparators across distinct mechanistic classes.

### Mechanistic Diversity

These 12 candidates introduce under-represented longevity and CNS mechanisms to the atlas: carbonic anhydrase inhibition for upper-airway drive (sulthiame), TSPO-linked non-benzodiazepine anxiolysis (etifoxine), PDE/MIF inhibition (ibudilast), peripheral-to-central norepinephrine prodrug support (droxidopa), GAT-1 GABA reuptake inhibition for slow-wave sleep (tiagabine), 5-HT1A partial agonism (tandospirone), equilibrative nucleoside transporter inhibition/adenosine signaling (dipyridamole), selective M1 antagonism for distal axon repair (pirenzepine), voltage-gated K+ channel blockade for processing speed (dalfampridine), membrane-stabilizing muscle relaxation (tolperisone), and sigma-1/2 modulation (opipramol).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Sulthiame (Obstructive Sleep Apnea)",
      "pmid": "41077049",
      "rationale": "In the 2025 Lancet FLOW Phase 2 double-blind RCT (n=298), once-daily bedtime sulthiame reduced placebo-subtracted AHI3a at week 15 by 16.4% (100 mg, p=0.032), 30.2% (200 mg, p<0.0001), and 34.6% (300 mg"
    },
    {
      "name": "Etifoxine (Non-Benzodiazepine Anxiolytic)",
      "pmid": "41763071",
      "rationale": "Off-patent benzoxazine non-benzodiazepine anxiolytic; in a 2026 Phase 3 double-blind RCT (n=260) in generalized anxiety disorder with somatic symptoms, etifoxine 50 mg TID was non-inferior to alprazolam 0.5 mg TID on HAM-A reduction at day"
    },
    {
      "name": "Ibudilast (Progressive MS Neuroprotection)",
      "pmid": "33268562",
      "rationale": "Off-patent PDE/MIF inhibitor (approved in Japan/Korea); in the Phase 2 SPRINT-MS placebo-controlled RCT secondary MRI analysis (n=255), ibudilast up to 100 mg/day over 96 weeks reduced gray-matter atrophy by 35% vs placebo (p=0.038) and"
    },
    {
      "name": "Droxidopa (Neurogenic Orthostatic Hypotension)",
      "pmid": "24944260",
      "rationale": "Off-patent oral norepinephrine prodrug (L-DOPS); in a Phase 3 multicenter placebo-controlled RCT (n=162 responders with Parkinson disease, MSA, pure autonomic failure, or autonomic neuropathy), droxidopa improved the Orthostatic"
    },
    {
      "name": "Tiagabine (Slow-Wave Sleep Enhancement)",
      "pmid": "16260179",
      "rationale": "Off-patent GAT-1 GABA reuptake inhibitor; in a randomized, double-blind, 5-period Latin-square crossover study (n=58 adults with primary insomnia), tiagabine (4–16 mg) produced a significant dose-dependent increase in slow-wave sleep"
    },
    {
      "name": "Zonisamide (Lewy Body Parkinsonism)",
      "pmid": "31982288",
      "rationale": "Off-patent sulfonamide anticonvulsant; in a Phase 3 multicenter double-blind RCT (n=346 mITT, mean age 77.2 years) in dementia with Lewy bodies and parkinsonism, zonisamide 25 mg and 50 mg/day improved week-12 UPDRS part III scores vs"
    },
    {
      "name": "Tandospirone (Vascular Depression & Insomnia)",
      "pmid": "40382735",
      "rationale": "Off-patent 5-HT1A partial agonist; in a 2025 double-blind RCT (n=123, mean age 70.6 years) in vascular depression with chronic insomnia, adding tandospirone 10 mg TID to escitalopram for 12 weeks significantly improved PSQI and AIS scores"
    },
    {
      "name": "Dipyridamole (Restless Legs Syndrome)",
      "pmid": "34137476",
      "rationale": "Off-patent equilibrative nucleoside transporter inhibitor targeting hypoadenosinergic signaling; in a 2-week double-blind placebo-controlled crossover RCT (n=28) in untreated idiopathic restless legs syndrome, dipyridamole (mean effective"
    },
    {
      "name": "Pirenzepine (Topical Peripheral Nerve Repair)",
      "pmid": "41352124",
      "rationale": "Off-patent selective M1 muscarinic antagonist repurposed as a 4% topical formulation; in a 2026 Phase 2a multicenter double-blind RCT (n=58) in type 2 diabetic peripheral neuropathy, 24 weeks of daily pirenzepine increased ankle"
    },
    {
      "name": "Dalfampridine (MS Information Processing Speed)",
      "pmid": "31331968",
      "rationale": "Off-patent potassium channel blocker (4-aminopyridine); in a Class I multicenter double-blind RCT (n=120 MS patients with SDMT <10th percentile), dalfampridine 10 mg BID for 12 weeks improved Symbol Digit Modalities Test raw scores by +9.9"
    },
    {
      "name": "Tolperisone (Post-Stroke Spasticity)",
      "pmid": "15885050",
      "rationale": "Off-patent centrally acting muscle relaxant with membrane-stabilizing activity; in a multicenter double-blind placebo-controlled RCT (n=120) in post-stroke spasticity, titrated tolperisone (300–900 mg/day) for 12 weeks reduced mean"
    },
    {
      "name": "Opipramol (Somatoform & Anxiety Disorders)",
      "pmid": "10793324",
      "rationale": "Off-patent European sigma-1/sigma-2 receptor agonist anxiolytic; in a multicenter double-blind placebo-controlled RCT (n=200) in ICD-10 somatoform disorders, opipramol 200 mg/day for 6 weeks outperformed placebo on the primary HAM-A"
    }
  ]
}
```