<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w12 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 12 Discovery Overview (`rx` — `inflammation_immune_senolytics`)

All 12 candidates are off-patent prescription generics spanning distinct anti-inflammatory, immunomodulatory, protease-inhibitory, eicosanoid-blocking, barrier-protective, and antifibrotic/antiremodeling mechanisms. Each candidate was live-verified via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts) with human clinical trial or meta-analysis evidence. None overlap with `existing_sample` or core longevity staples (e.g., colchicine, rapamycin, metformin, pentoxifylline, pirfenidone, tranilast, pemirolast, pranlukast, pidotimod, inosine pranobex, teprenone, or mesoglycan).

### Verified Candidate Matrix

| Candidate | Primary Mechanism / Class | Anchor PMID | Human Evidence Snapshot |
| :--- | :--- | :--- | :--- |
| **Mizoribine** | IMPDH purine-synthesis inhibitor | `40085084` | 2025 Phase 3 RCT (n=243 treated), noninferior to IV cyclophosphamide in lupus nephritis |
| **Bucillamine** | Dithiol immunomodulatory DMARD | `9194208` | 1997 RCT (n=46), RA efficacy comparable to D-penicillamine |
| **Lobenzarit** | T/B-cell & ROS-scavenging DMARD | `6392550` | 1984 multicenter DB-RCT (n=230), 63% vs 43% RA clinical effectiveness |
| **Actarit** | Synovial cytokine/MMP/NO modulator | `10949718` | 2000 clinical trial/RCT (n=37), early RA activity & serum NO reduction |
| **Suplatast Tosilate** | Selective Th2 (IL-4/IL-5) inhibitor | `12375715` | 2002 RCT (n=28), lowered blood/sputum eosinophils & exhaled NO |
| **Seratrodast** | Selective TXA2 receptor antagonist | `10893362` | 2000 DB-RCT (n=45), reduced airway symptoms & sputum viscosity |
| **Ubenimex (Bestatin)** | Aminopeptidase N (CD13) / LTA4H inhibitor | `33645191` | 2021 meta-analysis (5 RCTs, n=1,372), higher 1–3 year survival ORs |
| **Sivelestat** | Selective neutrophil elastase inhibitor (IV) | `41811317` | 2026 DB-RCT (n=382 completed), lower post-op ARDS & 90-day mortality |
| **Ulinastatin** | Urinary trypsin / serine protease inhibitor (IV) | `40122906` | 2025 Phase 3 RCT (n=179), reduced grade 3 radiation oral mucositis |
| **Irsogladine Maleate** | Gap-junction / barrier anti-inflammatory | `23152361` | 2013 Phase II DB-RCT (n=66), 5-FU mucositis 27% vs 73% |
| **Doxofylline** | Adenosine-sparing methylxanthine PDE modulator | `11951074` | 2002 DB-RCT (n=346), improved FEV1 with fewer dropouts vs theophylline |
| **Sarpogrelate** | Selective 5-HT2A antagonist (antiremodeling) | `12660685` | 2003 RCT (n=79), lower coronary in-stent restenosis (4.3% vs 28.6%) |

### Evidence Balance & Translational Caveats

- **Mixed or null secondary-indication trials exist** and should be reflected in downstream monograph grading:
  - **Sivelestat**: While the 2026 cardiovascular surgery RCT (`41811317`) reported reduced ARDS and 90-day mortality, the earlier multicenter STRIVE trial in heterogeneous mechanically ventilated ALI patients (`15286546`, n=492) stopped early with no 28-day mortality or ventilator-free-day benefit and higher 180-day mortality (p=0.006).
  - **Suplatast Tosilate**: Showed eosinophilic anti-inflammatory activity in asthma (`12375715`), but two Phase III trials in interstitial cystitis (`31144762`) failed to separate from placebo on symptom scores.
  - **Sarpogrelate**: Reduced 6-month coronary in-stent restenosis (`12660685`), whereas the later multicenter ESPALIER trial in femoropopliteal endovascular disease (`27456034`, n=186) showed no significant 1-year patency gain (66% vs 56%, p=0.33), and a European Phase II intermittent claudication trial (`16886837`, n=364) missed its primary endpoint.
  - **Seratrodast**: Improved asthma symptoms, diurnal PEF variation, and mucociliary clearance (`10893362`), without statistically significant between-group differences in FEV1 or absolute PEF.
- **Formulation & safety considerations**: Sivelestat and ulinastatin are inpatient IV agents (ulinastatin is a purified glycoprotein rather than a synthetic small molecule, widely marketed off-patent in Asia). Bucillamine carries known proteinuria/nephropathy monitoring needs, and mizoribine requires standard immunosuppression monitoring. Doxofylline is additionally supported by a 1-year Phase III asthma study (`31884206`, n=309) and a COPD meta-analysis (`29705620`, n=820); irsogladine maleate is also backed by an NSAID small-intestinal injury RCT (`24518124`).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Mizoribine",
      "pmid": "40085084",
      "rationale": "Off-patent oral IMPDH purine-synthesis immunomodulator approved in Japan since 1984. In a 2025 Phase 3 multicenter RCT of 250 randomized (243 treated) adults with active lupus nephritis, oral mizoribine plus glucocorticoid achieved"
    },
    {
      "name": "Bucillamine",
      "pmid": "9194208",
      "rationale": "Off-patent Japanese/Korean oral dithiol immunomodulatory DMARD distinct from standard methotrexate or sulfasalazine. In a randomized controlled trial in rheumatoid arthritis (n=46), bucillamine matched D-penicillamine in overall response"
    },
    {
      "name": "Lobenzarit",
      "pmid": "6392550",
      "rationale": "Off-patent oral Japanese immunomodulator and free-radical scavenger that modulates T- and B-lymphocyte activity without inhibiting cyclooxygenase or lipoxygenase. In a 16-week multicenter double-blind placebo-controlled trial in rheumatoid"
    },
    {
      "name": "Actarit",
      "pmid": "10949718",
      "rationale": "Off-patent oral Japanese DMARD (4-acetylaminophenylacetic acid) that suppresses synovial proinflammatory cytokine, MMP, and nitric oxide signaling. In a 24-week clinical trial in rheumatoid arthritis (n=37), actarit significantly improved"
    },
    {
      "name": "Suplatast Tosilate",
      "pmid": "12375715",
      "rationale": "Off-patent oral selective Th2 cytokine inhibitor that suppresses T-cell IL-4/IL-5 production and eosinophilic inflammation. In a 28-day randomized trial in mild-to-moderate asthma (n=28), suplatast tosilate 100 mg TID significantly reduced"
    },
    {
      "name": "Seratrodast",
      "pmid": "10893362",
      "rationale": "Off-patent oral selective thromboxane A2 (TP) receptor antagonist developed in Japan for airway inflammation. In a 6-week multicenter double-blind placebo-controlled RCT in mild-to-moderate asthma (n=45), seratrodast 40 mg/day reduced"
    },
    {
      "name": "Ubenimex (Bestatin)",
      "pmid": "33645191",
      "rationale": "Off-patent oral aminopeptidase N (CD13) and leukotriene A4 hydrolase inhibitor used as a macrophage- and T-cell-modulating drug. A 2021 meta-analysis of 5 RCTs (n=1,372) found standardized treatment plus ubenimex improved 1-year (OR 1.40,"
    },
    {
      "name": "Sivelestat",
      "pmid": "41811317",
      "rationale": "Off-patent selective small-molecule neutrophil elastase inhibitor administered intravenously. In a 2026 randomized placebo-controlled trial in cardiovascular surgery patients (n=424 randomized, 382 completed), postoperative sivelestat"
    },
    {
      "name": "Ulinastatin",
      "pmid": "40122906",
      "rationale": "Off-patent broad-spectrum serine protease inhibitor (purified urinary trypsin inhibitor) widely used in Asia for systemic anti-inflammatory and cytokine-modulating therapy."
    },
    {
      "name": "Irsogladine Maleate",
      "pmid": "23152361",
      "rationale": "Off-patent oral Japanese mucosal barrier anti-inflammatory agent that enhances gap-junctional intercellular communication. In a Phase II double-blind placebo-controlled RCT (n=66), irsogladine maleate 4 mg/day for 14 days cut the incidence"
    },
    {
      "name": "Doxofylline",
      "pmid": "11951074",
      "rationale": "Off-patent oral methylxanthine with bronchodilator and anti-inflammatory phosphodiesterase-modulating activity and lower adenosine-receptor antagonism than theophylline."
    },
    {
      "name": "Sarpogrelate",
      "pmid": "12660685",
      "rationale": "Off-patent oral selective 5-HT2A serotonin receptor antagonist with vascular anti-hyperplastic and antiremodeling activity approved in East Asia. In a prospective randomized trial of 79 stable angina patients undergoing elective coronary"
    }
  ]
}
```