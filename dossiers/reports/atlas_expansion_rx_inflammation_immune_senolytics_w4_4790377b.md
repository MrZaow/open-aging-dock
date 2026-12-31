<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx - inflammation / immune / antifibrotic / senomorphic (wave 4)

## Method
Each candidate was checked against atlas.json (supplement atlas), backlog.json and the `existing_sample` list in the task file, including name variants; none was found as an entry. The 138-slug generics atlas itself was not available locally in full, so I also cross-checked the names present in the audit, red-team and interaction task queues (those cover e.g. pentoxifylline, pioglitazone, ketotifen, colchicine, LDN, montelukast, pirfenidone, methotrexate, leflunomide, mycophenolate, azathioprine, thalidomide, auranofin, sulindac, salsalate, sulfasalazine and rapamycin, which I therefore excluded). A duplicate in the unseen part of the generics atlas remains possible. For each PMID I read the PubMed summary and abstract (esummary/efetch); no retraction notice was seen in the records read.

## Candidates
- **Azithromycin (low-dose, anti-inflammatory/immunomodulatory use)** (PMID 31046405): BACE randomized placebo-controlled trial (n=301) in patients hospitalized for a COPD exacerbation: 3 months of low-dose azithromycin added to standard care; treatment failure at 3 months was 49% vs 60% (HR 0.73, 95% CI 0.53-1.01, P=0.0526), so the primary endpoint was not formally met. Macrolide resistance and QT/hearing safety need monitoring.
- **Everolimus (mTOR inhibitor, low-dose immunomodulation in older adults)** (PMID 35546527): OPTIMIZE substudy in elderly kidney transplant recipients (small samples, N=32 and N=22): a regimen with everolimus and low-dose calcineurin inhibitor was associated with higher seroconversion after COVID-19 mRNA vaccination (56% vs 13% after 2 doses; 100% vs 38% after 3). Transplant setting only; the authors call for larger cohorts.
- **Tacrolimus** (PMID 35353167): Phase 3 randomized open-label trial in 314 patients with lupus nephritis in China: oral tacrolimus was noninferior to intravenous cyclophosphamide for complete or partial response at week 24. Calcineurin inhibitor with significant monitoring needs (trough levels, renal function).
- **Ursodeoxycholic acid (UDCA)** (PMID 40676542): Randomized trial in 60 treatment-naive primary biliary cholangitis patients, all on UDCA: adding vitamin D was associated with better biochemical response and lower liver stiffness (an antifibrotic readout) than UDCA alone. The comparison tests the vitamin D add-on, so it supports UDCA only as the background therapy; small single-center study.
- **Mesalamine (mesalazine)** (PMID 26368296): Phase 3 randomized placebo-controlled trial of mesalamine granules once daily for maintenance of ulcerative colitis remission: 79.9% vs 66.7% in remission at 6 months (P=0.03). Established anti-inflammatory therapy for inflammatory bowel disease; not studied as a healthy-aging intervention.
- **Dexamethasone (short-course glucocorticoid)** (PMID 32678530): RECOVERY randomized open-label trial in hospitalized COVID-19 patients (2104 vs 4321): 28-day mortality 22.9% vs 25.7% (rate ratio 0.83), with benefit in patients on oxygen or ventilation but not in those without respiratory support (17.8% vs 14.0%, no benefit shown). Acute-illness use only.
- **Imatinib (antifibrotic, PDGF/TGF-beta signalling inhibitor)** (PMID 23039171): Phase II double-blind randomized trial (n=28) of imatinib 400 mg/day vs placebo for 6 months in scleroderma skin fibrosis: no significant difference in modified Rodnan skin score change (P=0.098). Included as a documented negative/inconclusive antifibrotic human trial; oncology-grade toxicity profile.
- **Cyclosporine (calcineurin inhibitor)** (PMID 42924420): I-SPY COVID phase 2 randomized open-label trial (238 patients, severe COVID-19 ARDS): oral cyclosporine 5 mg/kg/day for 5 days added to standard care did not meet efficacy thresholds for recovery or mortality, with more serious adverse events (17.3% vs 7.0%). Immunomodulation evidence is negative in this setting.

## Caveats
Several trials are negative or inconclusive for their primary question (imatinib, cyclosporine, azithromycin primary endpoint) and several concern acute or transplant settings rather than healthy aging. Candidates were chosen as off-patent generics with human trial data, not as endorsements; any use is a discussion with a physician. Not read: full texts (abstracts only). Not retained after checks: nitazoxanide, valganciclovir and fluvoxamine (no suitable trial found or read within the request budget).

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Azithromycin (low-dose, anti-inflammatory/immunomodulatory use)",
   "pmid": "31046405",
   "rationale": "BACE randomized placebo-controlled trial (n=301) in patients hospitalized for a COPD exacerbation: 3 months of low-dose azithromycin added to standard care; treatment failure at 3 months was 49% vs 60% (HR 0.73, 95% CI 0.53-1.01, P=0.0526), so the primary endpoint was not formally met. Macrolide resistance and QT/hearing safety need monitoring."
  },
  {
   "name": "Everolimus (mTOR inhibitor, low-dose immunomodulation in older adults)",
   "pmid": "35546527",
   "rationale": "OPTIMIZE substudy in elderly kidney transplant recipients (small samples, N=32 and N=22): a regimen with everolimus and low-dose calcineurin inhibitor was associated with higher seroconversion after COVID-19 mRNA vaccination (56% vs 13% after 2 doses; 100% vs 38% after 3). Transplant setting only; the authors call for larger cohorts."
  },
  {
   "name": "Tacrolimus",
   "pmid": "35353167",
   "rationale": "Phase 3 randomized open-label trial in 314 patients with lupus nephritis in China: oral tacrolimus was noninferior to intravenous cyclophosphamide for complete or partial response at week 24. Calcineurin inhibitor with significant monitoring needs (trough levels, renal function)."
  },
  {
   "name": "Ursodeoxycholic acid (UDCA)",
   "pmid": "40676542",
   "rationale": "Randomized trial in 60 treatment-naive primary biliary cholangitis patients, all on UDCA: adding vitamin D was associated with better biochemical response and lower liver stiffness (an antifibrotic readout) than UDCA alone. The comparison tests the vitamin D add-on, so it supports UDCA only as the background therapy; small single-center study."
  },
  {
   "name": "Mesalamine (mesalazine)",
   "pmid": "26368296",
   "rationale": "Phase 3 randomized placebo-controlled trial of mesalamine granules once daily for maintenance of ulcerative colitis remission: 79.9% vs 66.7% in remission at 6 months (P=0.03). Established anti-inflammatory therapy for inflammatory bowel disease; not studied as a healthy-aging intervention."
  },
  {
   "name": "Dexamethasone (short-course glucocorticoid)",
   "pmid": "32678530",
   "rationale": "RECOVERY randomized open-label trial in hospitalized COVID-19 patients (2104 vs 4321): 28-day mortality 22.9% vs 25.7% (rate ratio 0.83), with benefit in patients on oxygen or ventilation but not in those without respiratory support (17.8% vs 14.0%, no benefit shown). Acute-illness use only."
  },
  {
   "name": "Imatinib (antifibrotic, PDGF/TGF-beta signalling inhibitor)",
   "pmid": "23039171",
   "rationale": "Phase II double-blind randomized trial (n=28) of imatinib 400 mg/day vs placebo for 6 months in scleroderma skin fibrosis: no significant difference in modified Rodnan skin score change (P=0.098). Included as a documented negative/inconclusive antifibrotic human trial; oncology-grade toxicity profile."
  },
  {
   "name": "Cyclosporine (calcineurin inhibitor)",
   "pmid": "42924420",
   "rationale": "I-SPY COVID phase 2 randomized open-label trial (238 patients, severe COVID-19 ARDS): oral cyclosporine 5 mg/kg/day for 5 days added to standard care did not meet efficacy thresholds for recovery or mortality, with more serious adverse events (17.3% vs 7.0%). Immunomodulation evidence is negative in this setting."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.