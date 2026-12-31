<!-- task_key=atlas_expansion:rx:neuro_cognition_sleep:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

## Atlas expansion Rx: neuro-cognition, mood and sleep (wave 4)

Nine off-patent Rx generics with human randomized-trial data, selected for the theme. Each PMID below was read (esummary plus efetch abstract) on PubMed. Rationales restate the abstract only; they are not promises of benefit and give no personal dosing advice. Any use of these drugs is a discussion for a physician.

### Duplicate check
- atlas.json (147 entries) holds only supplements: none of the nine candidates (or their name variants) appears in it. The atlas mentions memantine, ketamine and valproate only inside interaction text.
- backlog.json (35 entries, all supplements/nutraceuticals): no match.
- existing_sample of the task file (30 names) and the Rx names seen in the w3 neuro task and in the generics audit/expansion tasks (e.g. agomelatine, d-cycloserine, minocycline, modafinil, mirtazapine, pramipexole, selegiline, zonisamide, nimodipine, memantine, rasagiline, riluzole, guanfacine, levetiracetam, ramelteon, trazodone, acetazolamide, doxepin): no match.
- Limit: the full list of the 138 existing Rx slugs was not available locally (only the 30-name sample), so a match among the other ~108 cannot be excluded. Please check the list server-side.

### Candidates
- **Galantamine** (PMID 27846868): Post-hoc analysis of a 2-year randomized placebo-controlled study (N = 2045) in mild-to-moderate Alzheimer's disease or mixed dementia; in memantine non-users, mortality and MMSE/DAD decline were lower with galantamine than placebo, while these benefits were not seen in memantine users.
- **Amantadine (irritability and aggression after traumatic brain injury)** (PMID 38145314): Secondary analysis of a randomized multisite trial of amantadine 100 mg twice daily after brain injury: NNT for clinician-rated improvement was 6.4 (95% CI 3.3-76.8), with adverse events not differing from placebo.
- **Propranolol (traumatic memory reactivation in PTSD)** (PMID 40261001): Randomized fMRI study of 30 patients with PTSD (propranolol n = 16, placebo n = 14) across six memory-reactivation sessions; propranolol was associated with distinct hippocampal connectivity changes, and the authors say replication is needed.
- **Lamotrigine (adjunct in bipolar depression)** (PMID 26687300): CEQUEL 2x2 randomized trial (202 participants): adding lamotrigine to quetiapine did not reach significance on QIDS-SR16 at 12 weeks (p = 0.066) but did at 52 weeks (p = 0.017); folic acid appeared to blunt the lamotrigine effect.
- **Eszopiclone** (PMID 26872077): Phase III double-blind non-inferiority trial (199 patients) of eszopiclone 3 mg versus zopiclone 7.5 mg for 4 weeks: comparable Insomnia Severity Index outcome, with polysomnography showing increased total sleep time and sleep efficiency; adverse events were frequent in both arms (about 85-88%).
- **Buspirone (adjunct to clozapine in schizophrenia)** (PMID 41992539): Small randomized study (46 patients) of buspirone 5 mg or 10 mg added to clozapine for 8-12 weeks, reporting greater PANSS reductions and improvements in some cognitive domains versus clozapine alone; small sample and single center.

### Not retained
Candesartan (PMID 36963339 in Parkinson's disease cognition): the abstract was not available on PubMed, so it was not read and is not proposed.

### Notes on evidence quality
Several entries are small (propranolol, buspirone); they are proposed as documented human-trial evidence, not as proven benefit. Galantamine's PMID is a post-hoc analysis. Amantadine's PMID is a secondary analysis.

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Galantamine",
   "pmid": "27846868",
   "rationale": "Post-hoc analysis of a 2-year randomized placebo-controlled study (N = 2045) in mild-to-moderate Alzheimer's disease or mixed dementia; in memantine non-users, mortality and MMSE/DAD decline were lower with galantamine than placebo, while these benefits were not seen in memantine users."
  },
  {
   "name": "Amantadine (irritability and aggression after traumatic brain injury)",
   "pmid": "38145314",
   "rationale": "Secondary analysis of a randomized multisite trial of amantadine 100 mg twice daily after brain injury: NNT for clinician-rated improvement was 6.4 (95% CI 3.3-76.8), with adverse events not differing from placebo."
  },
  {
   "name": "Propranolol (traumatic memory reactivation in PTSD)",
   "pmid": "40261001",
   "rationale": "Randomized fMRI study of 30 patients with PTSD (propranolol n = 16, placebo n = 14) across six memory-reactivation sessions; propranolol was associated with distinct hippocampal connectivity changes, and the authors say replication is needed."
  },
  {
   "name": "Lamotrigine (adjunct in bipolar depression)",
   "pmid": "26687300",
   "rationale": "CEQUEL 2x2 randomized trial (202 participants): adding lamotrigine to quetiapine did not reach significance on QIDS-SR16 at 12 weeks (p = 0.066) but did at 52 weeks (p = 0.017); folic acid appeared to blunt the lamotrigine effect."
  },
  {
   "name": "Eszopiclone",
   "pmid": "26872077",
   "rationale": "Phase III double-blind non-inferiority trial (199 patients) of eszopiclone 3 mg versus zopiclone 7.5 mg for 4 weeks: comparable Insomnia Severity Index outcome, with polysomnography showing increased total sleep time and sleep efficiency; adverse events were frequent in both arms (about 85-88%)."
  },
  {
   "name": "Buspirone (adjunct to clozapine in schizophrenia)",
   "pmid": "41992539",
   "rationale": "Small randomized study (46 patients) of buspirone 5 mg or 10 mg added to clozapine for 8-12 weeks, reporting greater PANSS reductions and improvements in some cognitive domains versus clozapine alone; small sample and single center."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.


Note: cilostazol, pioglitazone and pentoxifylline were removed from this list before sending because they are proposed in the cardiovascular/metabolic wave-3 submission.