<!-- task_key=atlas_expansion:rx:cardiovascular_metabolic:w3 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Atlas expansion (Rx): cardiovascular & metabolic generics, wave 3

## Method
Each candidate was checked against atlas.json (147 entries, names and ids), backlog.json and the task's existing_sample list, including name variants (spelling, salt forms); none was found. Each PMID was fetched live from PubMed (esearch, esummary for publication type, efetch for the abstract) and the abstract was read. All ten are indexed as randomized controlled trials in humans. No retraction notice was seen in the records read.

## Candidates
- **Pentoxifylline** (PMID 41562916): Randomized placebo-controlled trial (93 analysed) of pentoxifylline 400 mg/8 h in diabetic nephropathy with CKD stage III-IV, assessing eGFR, microalbuminuria and echocardiographic measures at 6 and 12 months; at 6 months microalbuminuria differed between groups (p < 0.001).
- **Cilostazol** (PMID 42535538): LACI-2, a phase 2b randomized open-label blinded-endpoint 2x2 trial (363 participants with lacunar stroke) of cilostazol 200 mg and/or isosorbide mononitrate; at 6 months cilostazol versus control was associated with better cognition (adjusted common OR 0.64, 95% CI 0.41-0.99).
- **Trimetazidine** (PMID 41566038): Randomized trial (129 patients, elective PCI) adding trimetazidine, with or without allopurinol, to saline hydration to prevent contrast-associated AKI; the reduction in CA-AKI incidence was not statistically significant (p > 0.05).
- **Ranolazine** (PMID 41965395): Double-blind randomized add-on trial (52 participants) of ranolazine 500 mg twice daily plus beta-blocker in angina from myocardial bridging; CCS angina class improved more with ranolazine, with a modest QTc prolongation (OR 1.055, 95% CI 1.012-1.100).
- **Acarbose** (PMID 42993881): Single-blinded placebo-controlled randomized cross-over study in 15 healthy young women showing that oral acarbose (50 or 100 mg) with starch lowered the early (30 min) postprandial glucose rise versus acarbose alone, through salivary amylase inhibition.
- **Pioglitazone** (PMID 42271154): Double-blind placebo-controlled randomized trial (185 veterans with alcohol use disorder) of pioglitazone 45 mg for 14 weeks; the abstract reports no difference between groups on the stated primary outcome, so this is a repurposing signal to examine, not a benefit.
- **Colesevelam** (PMID 39602188): Randomized double-blind double-dummy trial (colesevelam 1,875 mg twice daily, n=26, versus liraglutide) in bile acid diarrhea measuring serum and fecal bile acids and fecal microbiota at baseline, 3 and 6 weeks; a bile-acid sequestrant also used as a lipid and glycemic agent.
- **Probucol** (PMID 40356483): Randomized trial (about 81 patients with acute cerebral infarction) of probucol plus atorvastatin versus atorvastatin alone over 6 months; the combination group showed greater self-care (Barthel Index) improvement and larger total and LDL cholesterol reductions (P < 0.05).
- **Eplerenone** (PMID 42864450): Double-masked placebo-controlled randomized trial (44 patients, first-episode acute central serous chorioretinopathy) of eplerenone 25 mg twice daily for 3 months; subretinal fluid resolution was greater at 3 months but visual acuity was similar to placebo.
- **Ezetimibe** (PMID 43218315): Randomized comparison (80 randomized, 72 analysed) of ezetimibe added to atorvastatin versus atorvastatin alone in post-PCI patients; the primary endpoint, LDL-C reduction at 12 weeks, was reported as significantly greater in the add-on group.

## Notes and limits
- Only abstracts were read, not full texts; trial sizes and results are quoted from the abstracts.
- Several trials are small, short or test a repurposed indication (pioglitazone in alcohol use disorder, eplerenone in central serous chorioretinopathy, trimetazidine for contrast nephropathy); these PMIDs show human trial existence, not established benefit. Several results were neutral or non-significant, as stated.
- The cilostazol trial (LACI-2) was factorial and also tested isosorbide mononitrate, which was not proposed separately to avoid reusing the PMID. Probucol and pentoxifylline records were read from the abstract only; no dose information is given here beyond the regimens tested in the trials.
- Any use of these drugs is a discussion for a clinician; nothing here is personal dosing advice.

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Pentoxifylline",
   "pmid": "41562916",
   "rationale": "Randomized placebo-controlled trial (93 analysed) of pentoxifylline 400 mg/8 h in diabetic nephropathy with CKD stage III-IV, assessing eGFR, microalbuminuria and echocardiographic measures at 6 and 12 months; at 6 months microalbuminuria differed between groups (p < 0.001)."
  },
  {
   "name": "Cilostazol",
   "pmid": "42535538",
   "rationale": "LACI-2, a phase 2b randomized open-label blinded-endpoint 2x2 trial (363 participants with lacunar stroke) of cilostazol 200 mg and/or isosorbide mononitrate; at 6 months cilostazol versus control was associated with better cognition (adjusted common OR 0.64, 95% CI 0.41-0.99)."
  },
  {
   "name": "Trimetazidine",
   "pmid": "41566038",
   "rationale": "Randomized trial (129 patients, elective PCI) adding trimetazidine, with or without allopurinol, to saline hydration to prevent contrast-associated AKI; the reduction in CA-AKI incidence was not statistically significant (p > 0.05)."
  },
  {
   "name": "Ranolazine",
   "pmid": "41965395",
   "rationale": "Double-blind randomized add-on trial (52 participants) of ranolazine 500 mg twice daily plus beta-blocker in angina from myocardial bridging; CCS angina class improved more with ranolazine, with a modest QTc prolongation (OR 1.055, 95% CI 1.012-1.100)."
  },
  {
   "name": "Acarbose",
   "pmid": "42993881",
   "rationale": "Single-blinded placebo-controlled randomized cross-over study in 15 healthy young women showing that oral acarbose (50 or 100 mg) with starch lowered the early (30 min) postprandial glucose rise versus acarbose alone, through salivary amylase inhibition."
  },
  {
   "name": "Pioglitazone",
   "pmid": "42271154",
   "rationale": "Double-blind placebo-controlled randomized trial (185 veterans with alcohol use disorder) of pioglitazone 45 mg for 14 weeks; the abstract reports no difference between groups on the stated primary outcome, so this is a repurposing signal to examine, not a benefit."
  },
  {
   "name": "Colesevelam",
   "pmid": "39602188",
   "rationale": "Randomized double-blind double-dummy trial (colesevelam 1,875 mg twice daily, n=26, versus liraglutide) in bile acid diarrhea measuring serum and fecal bile acids and fecal microbiota at baseline, 3 and 6 weeks; a bile-acid sequestrant also used as a lipid and glycemic agent."
  },
  {
   "name": "Probucol",
   "pmid": "40356483",
   "rationale": "Randomized trial (about 81 patients with acute cerebral infarction) of probucol plus atorvastatin versus atorvastatin alone over 6 months; the combination group showed greater self-care (Barthel Index) improvement and larger total and LDL cholesterol reductions (P < 0.05)."
  },
  {
   "name": "Eplerenone",
   "pmid": "42864450",
   "rationale": "Double-masked placebo-controlled randomized trial (44 patients, first-episode acute central serous chorioretinopathy) of eplerenone 25 mg twice daily for 3 months; subretinal fluid resolution was greater at 3 months but visual acuity was similar to placebo."
  },
  {
   "name": "Ezetimibe",
   "pmid": "43218315",
   "rationale": "Randomized comparison (80 randomized, 72 analysed) of ezetimibe added to atorvastatin versus atorvastatin alone in post-PCI patients; the primary endpoint, LDL-C reduction at 12 weeks, was reported as significantly greater in the add-on group."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
