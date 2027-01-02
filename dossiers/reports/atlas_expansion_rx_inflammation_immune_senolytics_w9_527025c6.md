<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 9 Discovery Scope: Anti-Inflammatory, Immunomodulatory & Tissue-Protective Rx Generics

This wave targets 12 genuinely novel, off-patent small-molecule prescription generics—primarily established in Japanese, European, and Chinese pharmacopeias—that sit outside core Western geroscience staples and have zero overlap with `existing_sample` (287 slugs). All 12 PMIDs were verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` XML abstracts (human clinical trials, randomized controlled trials, or PRISMA meta-analysis spanning 1984–2026).

### Mechanistic Diversity & Clinical Highlights

1. **Systemic Autoimmune & DMARD Immunomodulators**
   - **Iguratimod** (PMID `41423293`, *RMD Open* 2025; NCT04981145): Multicenter RCT vs hydroxychloroquine in 78 active primary Sjögren's syndrome patients (24 weeks). Primary SSRI-30 endpoint was numerically higher (57.9% vs 40.0%, p=0.114), while key secondary endpoints STAR (39.5% vs 15.0%, p=0.015), ESSDAI (21.1% vs 5.0%, p=0.034), and IgG reduction (p=0.046) reached significance; mild AEs were more frequent (60.6% vs 37.8%).
   - **Mizoribine** (PMID `40085084`, *JAMA Netw Open* 2025; NCT02256150): Phase 3 multicenter open-label RCT (n=250 randomized, 243 treated) comparing oral mizoribine vs IV cyclophosphamide plus glucocorticoid in active lupus nephritis. Week-52 total remission met noninferiority (66.1% vs 76.8%; RR 0.861, 95% CI 0.729–1.016 vs margin 0.726) with comparable AE rates (80.5% vs 78.7%).
   - **Lobenzarit** (PMID `6392550`, *J Rheumatol* 1984): 16-week multicenter double-blind placebo-controlled study (n=230) in RA on background indomethacin; overall clinical effectiveness was 63% vs 43% with improved swollen joints and Lansbury index (AEs 38% vs 22%, mainly GI upset).
   - **Actarit** (PMID `10949718`, *Clin Exp Rheumatol* 2000): 24-week stratified RA trial (n=37) showing significant reductions in serum nitric oxide (week 8 vs week 20 in advanced disease) and improvements in ESR, CRP, mHAQ, and joint scores primarily in early-stage (I/II) RA.
   - **Bucillamine** (PMID `9194208`, *Rheumatol Int* 1997): Head-to-head RA RCT (n=46) vs D-penicillamine showing comparable overall response (27% vs 33%), stronger gains in tender joint count, grip strength, CRP, and RF titer, and a trend toward fewer adverse events.

2. **Protease, Elastase & Innate/Th2 Inflammation Inhibitors**
   - **Sivelestat** (PMID `41811317`, *JAMA Netw Open* 2026; NCT06276569): Single-center placebo-controlled RCT in major cardiovascular surgery (n=424 randomized, 382 completed). Continuous IV neutrophil elastase inhibition reduced ARDS incidence (16.8% vs 31.2%, p<0.001) and 90-day mortality (1.1% vs 5.2%, p=0.02), suppressing neutrophil elastase and IL-6 without excess safety events.
   - **Gabexate Mesilate** (PMID `12113544`, *J Am Coll Surg* 2002): 3-arm prospective RCT (n=66) in liver resection; preoperative IV serine protease inhibition blunted hepatic ischemia/reperfusion transaminase rise, markedly suppressed circulating IL-6, and lowered postoperative complications.
   - **Suplatast Tosilate** (PMID `12107601`, *Eur J Clin Pharmacol* 2002): 6-week double-blind placebo-controlled RCT (n=20) in cough-variant asthma reducing sputum eosinophils (53.5% to 13.6%), sputum ECP (435 to 56 µg/L), and cough scores without significant side effects.

3. **Redox, Mucoactive, Methylxanthine & Atypical Anti-Inflammatories**
   - **Carbocisteine** (PMID `18555912`, *Lancet* 2008; PEACE): 1-year double-blind RCT (n=709, 22 centers) lowering annual COPD exacerbations (1.01 vs 1.35/patient-year; RR 0.75, 95% CI 0.62–0.92, p=0.004).
   - **Erdosteine** (PMID `29025888`, *Eur Respir J* 2017; RESTORE): 12-month double-blind RCT (n=445 ITT) reducing COPD exacerbation rate by 19.4% (p=0.01, driven by −57.1% mild events; moderate/severe p=0.054 NS) and duration by 24.6% (p=0.023).
   - **Oxaceprol** (PMID `30851540`, *Pharmacol Rep* 2019): PRISMA meta-analysis of 7 parallel-group OA RCTs (n=1,087) showing comparable global efficacy to NSAIDs and fewer adverse events vs placebo (RR 0.76, 95% CI 0.63–0.92, p=0.004).
   - **Doxofylline** (PMID `31884206`, *Pulm Pharmacol Ther* 2020; LESDA): 1-year open-label Phase III asthma trial (n=309, 400 mg TID) improving FEV1 (+16.90%, p<0.001 vs baseline) and reducing asthma events and rescue salbutamol with no serious AEs or deaths.

### Translation & Evidence Caveats
Several drugs are regional generics (Japan, China, or EU) rather than FDA-approved US staples, and two (Sivelestat, Gabexate Mesilate) are IV hospital-setting agents best framed for acute hyperinflammation/organ-injury protection rather than chronic oral geroprotection. All older small-sample or open-label trials (Actarit, Bucillamine, Doxofylline) warrant cautious tiering pending modern multicenter placebo-controlled replication.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Iguratimod",
      "pmid": "41423293",
      "rationale": "Off-patent small-molecule DMARD approved in Japan/China; in a 24-week multicenter RCT vs hydroxychloroquine for active primary Sjögren's syndrome (n=78, NCT04981145), primary SSRI-30 missed significance (57.9% vs 40.0%, p=0.114), while"
    },
    {
      "name": "Mizoribine",
      "pmid": "40085084",
      "rationale": "Off-patent oral purine-synthesis immunosuppressant (Japan); in a 52-week Phase 3 multicenter RCT in active lupus nephritis (n=250 randomized, NCT02256150), oral mizoribine was noninferior to IV cyclophosphamide for total remission (66.1%"
    },
    {
      "name": "Sivelestat",
      "pmid": "41811317",
      "rationale": "Off-patent selective neutrophil elastase inhibitor (IV, Japan); in a 2026 randomized placebo-controlled trial after major cardiovascular surgery (n=424 randomized, NCT06276569), sivelestat reduced ARDS incidence (16.8% vs 31.2%, p<0.001)"
    },
    {
      "name": "Carbocisteine",
      "pmid": "18555912",
      "rationale": "Off-patent carboxymethylcysteine mucolytic with anti-inflammatory and antioxidant activity; in the 1-year PEACE multicenter double-blind RCT (n=709 COPD patients, 1,500 mg/day), carbocisteine significantly reduced annual exacerbations"
    },
    {
      "name": "Erdosteine",
      "pmid": "29025888",
      "rationale": "Off-patent European thiol-based antioxidant and mucoactive Rx; in the 12-month RESTORE double-blind RCT (n=445 ITT COPD patients, 300 mg BID), erdosteine reduced exacerbation rate by 19.4% (p=0.01, driven by mild events"
    },
    {
      "name": "Oxaceprol",
      "pmid": "30851540",
      "rationale": "Off-patent L-proline derivative atypical anti-inflammatory Rx used in Europe and Asia for osteoarthritis; a PRISMA meta-analysis of 7 parallel-group RCTs (n=1,087) found comparable global efficacy to NSAIDs with significantly fewer adverse"
    },
    {
      "name": "Suplatast Tosilate",
      "pmid": "12107601",
      "rationale": "Off-patent Japanese selective Th2 cytokine inhibitor; in a 6-week double-blind placebo-controlled RCT in cough-variant asthma (n=20, 100 mg TID), suplatast markedly reduced induced sputum eosinophils (53.5% to 13.6%) and ECP (435 to 56"
    },
    {
      "name": "Lobenzarit",
      "pmid": "6392550",
      "rationale": "Off-patent Japanese immunomodulator (disodium 4-chloro-2,2'-iminodibenzoate); in a 16-week multicenter double-blind placebo-controlled study in rheumatoid arthritis (n=230, 240 mg/day on indomethacin), lobenzarit improved swollen joints"
    },
    {
      "name": "Actarit",
      "pmid": "10949718",
      "rationale": "Off-patent Japanese immunomodulatory DMARD; in a 24-week stratified rheumatoid arthritis clinical trial (n=37), actarit lowered serum nitric oxide (by week 8 in early RA vs week 20 in advanced RA) and improved joint counts, pain, mHAQ,"
    },
    {
      "name": "Bucillamine",
      "pmid": "9194208",
      "rationale": "Off-patent Japanese/Korean dithiol DMARD structurally related to D-penicillamine; in a randomized controlled trial in rheumatoid arthritis (n=46), bucillamine showed comparable overall response (27% vs 33%) with greater improvements in"
    },
    {
      "name": "Gabexate Mesilate",
      "pmid": "12113544",
      "rationale": "Off-patent synthetic serine protease inhibitor (IV, Japan/Italy); in a 3-arm prospective RCT during liver resection (n=66), preoperative gabexate markedly attenuated hepatic ischemia/reperfusion transaminase elevations, suppressed"
    },
    {
      "name": "Doxofylline",
      "pmid": "31884206",
      "rationale": "Off-patent oral methylxanthine bronchodilator with anti-inflammatory activity; in the 1-year multicenter open-label Phase III LESDA asthma trial (n=309, 400 mg TID), doxofylline improved FEV1 (+16.90%, p<0.001 vs baseline) and lowered"
    }
  ]
}
```