<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w11 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 11 Expansion Overview (Inflammation, Immune & Senolytics — Rx Generics)

All 12 candidates are off-patent prescription generics spanning five complementary mechanisms aligned with anti-inflammatory, immunomodulatory, antifibrotic, and endothelial/tissue-remodeling longevity targets, with zero overlap against the 30-entry `existing_sample` or core staples (e.g., colchicine, rapamycin, metformin, pirfenidone, nintedanib, doxycycline, methotrexate). Every PMID below was verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

#### 1. Immunomodulators & Disease-Modifying Agents
- **Mizoribine** (PMID `40085084`, 2025 *JAMA Network Open*): Multicenter open-label Phase III RCT (40 centers; 243 treated) found oral mizoribine noninferior to intravenous cyclophosphamide for lupus nephritis remission at 52 weeks (66.1% vs 76.8%; RR 0.861, 95% CI 0.729–1.016; margin 0.726).
- **Pidotimod** (PMID `30530167`, 2019 *International Immunopharmacology*): Meta-analysis of 29 RCTs (n=4,344 pediatric patients) reported reduced cough/fever duration and antibiotic use, improved IgG/IgA/IgM and CD3+/CD4+ counts, and comparable adverse events (RR 1.05, 95% CI 0.72–1.54). Quality caveat: only 8 trials were double-blind placebo-controlled and 1 reported explicit allocation concealment.
- **Inosine Pranobex** (PMID `27821093`, 2016 *BMC Infectious Diseases*): Phase IV double-blind placebo-controlled RCT (n=463) confirmed safety; overall time to symptom resolution did not reach significance (HR 1.175, 95% CI 0.806–1.714; p=0.324), with significant benefit restricted to healthy non-obese adults under 50 years.
- **Actarit** (PMID `10949718`, 2000 *Clinical and Experimental Rheumatology*): 24-week trial (n=37 rheumatoid arthritis patients) showed ESR, CRP, joint count, mHAQ, and Lansbury index improvements in early-stage RA (stages I–II) alongside reduced serum nitric oxide by week 8 (week 20 in stages III–IV).
- **Lobenzarit Disodium** (PMID `6392550`, 1984 *Journal of Rheumatology*): 16-week multicenter double-blind placebo-controlled RA trial (n=230; background indomethacin) improved swollen joints and Lansbury index, with 63% vs 43% overall clinical effectiveness and higher adverse events (38% vs 22%, mainly GI upset).

#### 2. Antifibrotic, Anti-Remodeling & Endothelial Agents
- **Trapidil** (PMID `7994812`, 1994 *Circulation*): Double-blind STARC RCT (254 evaluable patients post-PTCA) showed PDGF-antagonist trapidil 100 mg TID reduced 6-month restenosis vs aspirin (24.2% vs 39.7%; p<0.01) and recurrent angina (25.8% vs 43.7%; p<0.01).
- **Dilazep Dihydrochloride** (PMID `10937516`, 2000 *Diabetes Care*): 6-month controlled trial in podocyte-positive microalbuminuric type 2 diabetes (n=18) decreased microalbuminuria (146±42 to 86±28 µg/min; p<0.01) and urinary podocytes (1.3±0.8 to 0.4±0.2 cells/mL; p<0.01). Small sample size warrants cautious interpretation.
- **Calcium Dobesilate** (PMID `30476916`, 2018 *Cellular Physiology and Biochemistry*): 3-month prospective RCT (n=100 diabetic kidney disease patients; 500 mg TID) lowered 24-hour urinary albumin/protein alongside PTX3, MCP-1, hsCRP, ICAM, VEGF, and ET-1 while keeping cystatin C-based GFR stable.

#### 3. Protease, Eicosanoid & Barrier Anti-Inflammatory Agents
- **Nafamostat Mesilate** (PMID `38032816`, 2024 *Clinical Pharmacology and Therapeutics*): Meta-analysis of 7 RCTs (n=2,962) showed lower post-ERCP pancreatitis at 20 mg (OR 0.50, 95% CI 0.30–0.82) and 50 mg (OR 0.48, 95% CI 0.24–0.96), complementing existing entry Sivelestat.
- **Pranlukast** (PMID `10848924`, 2000 *Clinical and Experimental Allergy*): 4-week double-blind crossover RCT (n=32 asthma patients) reduced blood/sputum eosinophils, ECP, symptoms, and methacholine airway hyperresponsiveness.
- **Ozagrel Sodium** (PMID `22643078`, 2012 *Neurological Research*): Meta-analysis of RCTs in acute ischemic stroke improved MESSS neurological scores (MD −4.17, 95% CI −4.95 to −3.40; p<0.00001) without significant mortality reduction (RR 0.67; p=0.67) or excess hemorrhage.
- **Irsogladine Maleate** (PMID `24518124`, 2014 *Gastrointestinal Endoscopy*): RCT in regular NSAID users (39 completers) improved small-intestinal mucosal injury vs control (84.2% vs 45.0%; p=0.02); a later exploratory trial (PMID `29847892`) found benefit restricted to H. pylori-negative patients.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Mizoribine",
      "pmid": "40085084",
      "rationale": "Off-patent oral immunomodulator shown in a 2025 multicenter Phase III RCT (n=243 treated) to be noninferior to intravenous cyclophosphamide for 52-week lupus nephritis remission (66.1% vs 76.8%; RR 0.861, 95% CI 0.729-1.016)."
    },
    {
      "name": "Pidotimod",
      "pmid": "30530167",
      "rationale": "Off-patent synthetic immunomodulator evaluated in a 2019 meta-analysis of 29 RCTs (n=4,344 pediatric patients), reducing cough/fever duration and antibiotic use while increasing IgG/IgA/IgM and CD3+/CD4+ counts with no excess adverse"
    },
    {
      "name": "Inosine Pranobex",
      "pmid": "27821093",
      "rationale": "Off-patent purine-derivative immunomodulator assessed in a 2016 Phase IV double-blind placebo-controlled RCT (n=463); overall symptom resolution was non-significant (HR 1.175, p=0.324), with faster recovery in healthy non-obese adults"
    },
    {
      "name": "Actarit",
      "pmid": "10949718",
      "rationale": "Off-patent Japanese antirheumatic immunomodulator tested in a 24-week RCT (n=37 rheumatoid arthritis patients), significantly improving ESR, CRP, joint counts, mHAQ, and Lansbury index in early-stage RA while reducing serum nitric oxide by"
    },
    {
      "name": "Lobenzarit Disodium",
      "pmid": "6392550",
      "rationale": "Off-patent synthetic DMARD and immunomodulator assessed in a 16-week multicenter double-blind placebo-controlled RA trial (n=230), improving swollen joints and Lansbury index with higher clinical effectiveness than placebo (63% vs 43%)."
    },
    {
      "name": "Trapidil",
      "pmid": "7994812",
      "rationale": "Off-patent triazolopyrimidine PDGF antagonist and anti-proliferative remodeling agent shown in the double-blind STARC RCT (n=254 evaluable post-PTCA) to lower 6-month restenosis (24.2% vs 39.7%, p<0.01) and recurrent angina versus aspirin."
    },
    {
      "name": "Dilazep Dihydrochloride",
      "pmid": "10937516",
      "rationale": "Off-patent antiplatelet and glomerular-remodeling agent studied in a 6-month controlled trial of microalbuminuric type 2 diabetes (n=18 podocyte-positive), significantly lowering microalbuminuria (p<0.01) and urinary podocyte shedding"
    },
    {
      "name": "Calcium Dobesilate",
      "pmid": "30476916",
      "rationale": "Off-patent microvascular anti-inflammatory agent shown in a 3-month RCT (n=100 diabetic kidney disease patients) to lower 24-hour urinary albumin/protein alongside PTX3, MCP-1, hsCRP, ICAM, VEGF, and ET-1 while maintaining GFR."
    },
    {
      "name": "Nafamostat Mesilate",
      "pmid": "38032816",
      "rationale": "Off-patent broad synthetic serine protease inhibitor validated in a 2024 meta-analysis of 7 RCTs (n=2,962) to reduce post-ERCP pancreatitis at 20 mg (OR 0.50, 95% CI 0.30-0.82) and 50 mg (OR 0.48, 95% CI 0.24-0.96)."
    },
    {
      "name": "Pranlukast",
      "pmid": "10848924",
      "rationale": "Off-patent selective cysteinyl leukotriene receptor antagonist tested in a 4-week double-blind randomized crossover RCT (n=32 asthma patients), significantly reducing blood/sputum eosinophils, ECP, symptoms, and methacholine airway"
    },
    {
      "name": "Ozagrel Sodium",
      "pmid": "22643078",
      "rationale": "Off-patent thromboxane A2 synthase inhibitor evaluated in a 2012 meta-analysis of acute ischemic stroke RCTs, improving MESSS neurological impairment scores (MD -4.17, p<0.00001) without significant mortality reduction or excess hemorrhage."
    },
    {
      "name": "Irsogladine Maleate",
      "pmid": "24518124",
      "rationale": "Off-patent mucosal-protective anti-inflammatory agent shown in a capsule-endoscopy RCT of regular NSAID users (39 completers) to improve small-intestinal mucosal injury more often than control (84.2% vs 45.0%, p=0.02)."
    }
  ]
}
```