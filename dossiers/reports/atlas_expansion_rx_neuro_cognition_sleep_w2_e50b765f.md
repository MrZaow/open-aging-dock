<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 2 Off-Patent Rx Discovery — Neurology, Cognition, Mood, Sleep & Neuroprotection

All 12 proposed off-patent Rx generics were selected to expand coverage across non-overlapping CNS mechanisms without duplicating `existing_sample` (e.g., low-dose lithium, rilmenidine, low-dose doxycycline, ketotifen, montelukast) or standard core staples (e.g., cholinesterase inhibitors, memantine, metformin, rapamycin, statins). Every primary PMID and secondary context PMID was live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

#### Thematic Coverage & Mechanistic Diversity
- **Cognition & Disease-Modification (MCI / AD / VaD / DLB):** Low-dose levetiracetam (`PMID 25844322`, SV2A modulation of DG/CA3 hyperactivity), atomoxetine (`PMID 34919634`, locus coeruleus/NET augmentation with CSF Tau and pTau reduction), nimodipine (`PMID 15692125`, CNS-penetrant L-type calcium channel blockade in subcortical VaD), and zonisamide (`PMID 33337365`, MAO-B/ion-channel adjunct for parkinsonism in DLB).
- **Sleep Architecture, Circadian Control & Delirium Prevention:** Ultra-low-dose doxepin (`PMID 21102997`, selective H1 antagonism at 1–3 mg in older adults), low-dose mirtazapine (`PMID 40135470`, 7.5 mg MIRAGE trial in adults aged 65+), ramelteon (`PMID 36726202`, MT1/MT2 agonism; corroborated by the acute-care RCT in `PMID 24554232`, where delirium incidence was 3% vs 32%, RR 0.09, 95% CI 0.01–0.69), and prazosin (`PMID 39828080`, α1-adrenergic blockade reducing PTSD nightmares and insomnia; also piloted for agitation/aggression in Alzheimer's disease in `PMID 19700947`, n = 22, NPI change −19 ± 21 vs −2 ± 15, p = 0.012).
- **Mood, Plasticity & Neurological Recovery:** Agomelatine (`PMID 23823799`, EMA-approved MT1/MT2 agonist / 5-HT2C antagonist), pramipexole (`PMID 31111467`, D2/D3 agonist in unipolar/bipolar depression), amantadine (`PMID 22375973`, acute/subacute post-TBI neurorecovery), and D-cycloserine (`PMID 27314661`, partial NMDA glycine-site agonist facilitating extinction learning).

#### Key Translational Caveats & Excluded Leads
- **Dose- and Stage-Specificity:** Levetiracetam improved pattern separation at 62.5–125 mg BID but not 250 mg BID (`PMID 25844322`). Amantadine accelerated recovery in subacute severe TBI (`PMID 22375973`, slope difference 0.24 points/week), whereas a later multicenter RCT in chronic TBI (>6 months post-injury, n = 119; `PMID 29742960`) found no positive cognitive effect.
- **Primary vs Secondary Endpoints & Tolerability:** Nimodipine missed its primary SCAG endpoint at 52 weeks in subcortical VaD (`PMID 15692125`), though lexical production, MMSE deterioration, and vascular event rates favored active therapy. Low-dose mirtazapine improved Insomnia Severity Index scores in older adults (`PMID 40135470`) but showed higher adverse-event discontinuations (6 vs 1). D-cycloserine benefits were modest overall and strongest in anxiety-disorder subgroups (`PMID 27314661`).
- **Regional Rx Status:** Agomelatine is off-patent Rx under EMA/international approvals (not FDA-approved in the US); the remaining 11 candidates are off-patent Rx generics widely regulated across major jurisdictions (US/EU/JP).
- **Screened Out:** Guanfacine (`PMID 30007160`, n = 123 adults aged 75+) was excluded because neither 0.1 mg nor 0.5 mg improved the primary executive-function composite (PEF6) versus placebo (p = 0.06 and p = 0.47).

#### Recommended Atlas Prioritization
Prioritize Phase II/multicenter biomarker or geriatric RCT anchors first (`Atomoxetine`, `Low-Dose Levetiracetam`, `Ultra-Low-Dose Doxepin`, `Ramelteon`, `Low-Dose Mirtazapine`), followed by neuropsychiatric/neurorecovery generics (`Prazosin`, `Amantadine`, `Nimodipine`, `Pramipexole`, `Agomelatine`, `Zonisamide`, `D-Cycloserine`).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Low-Dose Levetiracetam",
      "pmid": "25844322",
      "rationale": "Off-patent SV2A modulator repurposed to dampen hippocampal hyperactivity in amnestic MCI. In a human fMRI RCT (Bakker et al., 2015), 62.5 mg and 125 mg BID normalized DG/CA3 and entorhinal cortex activation and improved pattern-separation"
    },
    {
      "name": "Atomoxetine",
      "pmid": "34919634",
      "rationale": "Off-patent selective norepinephrine transporter inhibitor targeting locus coeruleus dysfunction in prodromal Alzheimer's disease. In a 12-month double-blind crossover phase II RCT in 39 biomarker-positive MCI participants (Levey et al.,"
    },
    {
      "name": "Ultra-Low-Dose Doxepin",
      "pmid": "21102997",
      "rationale": "Off-patent tricyclic acting as a selective H1 antagonist at 1-3 mg for geriatric sleep maintenance. In a 12-week multicenter RCT in older adults with chronic primary insomnia (n = 240"
    },
    {
      "name": "Low-Dose Mirtazapine",
      "pmid": "40135470",
      "rationale": "Off-patent noradrenergic and specific serotonergic antidepressant widely used off-label for geriatric insomnia. In the 28-day MIRAGE double-blind RCT in 60 adults aged 65+ (Nguyen et al., 2025), mirtazapine 7.5 mg significantly reduced"
    },
    {
      "name": "Ramelteon",
      "pmid": "36726202",
      "rationale": "Off-patent selective MT1/MT2 melatonin receptor agonist supporting circadian alignment and hospital delirium prevention. An updated meta-analysis and trial sequential analysis of RCTs (Yu et al., 2023) found lower odds of delirium versus"
    },
    {
      "name": "Prazosin",
      "pmid": "39828080",
      "rationale": "Off-patent CNS-penetrant alpha-1-adrenergic receptor antagonist reducing hyperarousal during sleep. A systematic review and meta-regression of 10 RCTs (648 patients; Mendes et al., 2025) showed significant improvements in PTSD-related"
    },
    {
      "name": "Amantadine",
      "pmid": "22375973",
      "rationale": "Off-patent weak NMDA receptor antagonist and dopaminergic agent used in neurological rehabilitation. In a multicenter RCT of 184 patients 4-16 weeks after severe traumatic brain injury (Giacino et al., 2012), 4 weeks of amantadine"
    },
    {
      "name": "Nimodipine",
      "pmid": "15692125",
      "rationale": "Off-patent CNS-penetrant L-type calcium channel blocker offering neurovascular protection. In a 52-week RCT of 242 subcortical vascular dementia patients (230 ITT; Pantoni et al., 2005), nimodipine 90 mg/day missed the primary SCAG"
    },
    {
      "name": "Agomelatine",
      "pmid": "23823799",
      "rationale": "Off-patent EMA-approved MT1/MT2 agonist and 5-HT2C antagonist coupling mood treatment with circadian sleep support. In a 24-week double-blind RCT comparing agomelatine 25-50 mg/day (n = 164) to escitalopram 10-20 mg/day (n = 160"
    },
    {
      "name": "Pramipexole",
      "pmid": "31111467",
      "rationale": "Off-patent dopamine D2/D3 receptor agonist targeting anhedonia and refractory depressive episodes. A PRISMA meta-analysis of unipolar and bipolar depression studies (5 RCTs, 3 open-label, 5 observational; 504 participants"
    },
    {
      "name": "Zonisamide",
      "pmid": "33337365",
      "rationale": "Off-patent anticonvulsant with MAO-B inhibition and ion-channel modulation studied as an adjunct in synucleinopathies. A pooled analysis of two 12-week double-blind phase II/III RCTs in dementia with Lewy bodies (Hasegawa et al., 2021)"
    },
    {
      "name": "D-Cycloserine",
      "pmid": "27314661",
      "rationale": "Off-patent antibiotic repurposed as a partial NMDA glycine-site agonist to facilitate synaptic plasticity and fear extinction during exposure therapy. In a meta-analysis of 20 RCTs (957 participants"
    }
  ]
}
```