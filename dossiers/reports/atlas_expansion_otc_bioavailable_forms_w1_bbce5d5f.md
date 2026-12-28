<!-- task_key=atlas_expansion:otc:bioavailable_forms:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### OpenAgingLab Atlas Expansion — `bioavailable_forms` (Wave 1, OTC)

This expansion proposes **12 distinct bioavailable OTC delivery forms** absent from the 40-item `existing_sample` and from unformulated core staples (e.g., plain berberine, curcumin, iron salts, zinc, glutathione, magnesium, creatine, vitamin D3, omega-3, resveratrol, quercetin, and vitamins B1/B6/C/E already sampled). Every primary PMID below was retrieved and abstract-verified live via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

#### Coverage by Delivery-Form Architecture
- **Phytosomes / lecithin complexes (3):** Curcumin Phytosome (Meriva), Boswellia Phytosome (Casperome), Green Tea Phytosome (Greenselect).
- **Liposomal & sucrosomial matrices (2):** Liposomal Glutathione, Sucrosomial Iron.
- **Mineral chelates (2):** Ferrous Bisglycinate Chelate, Zinc L-Carnosine (Polaprezinc).
- **Reduced / dihydro & active coenzyme derivatives (2):** Dihydroberberine, Pantethine.
- **Standardized / phytosomal botanical extracts (3):** Bergamot Phytosome (BPF Phyto), Aged Black Garlic Extract (SAC), Olive Leaf Extract (Oleuropein).

#### Key Evidence & Caveats
1. **Phytosomes:** In a randomized double-blind crossover human PK study (PMID 21413691), Meriva delivered roughly 29-fold higher total curcuminoid absorption than the unformulated mixture, shifting plasma predominance toward demethoxycurcumin (only phase-2 metabolites were detected); a subsequent 72-week double-blind RCT in 52 biopsy-proven NASH patients (PMID 38809154) is ongoing/published as a follow-on clinical reference. For Boswellia, the murine PK paper (PMID 23092618) was intentionally excluded as non-human in favor of the human multicenter RCT of Casperome 500 mg/day (n=32, 4 weeks, PMID 26502867). For Greenselect Phytosome, the head-to-head human bioavailability trial (equiv. 400 mg EGCG, PMID 9861443) anchors the form advantage, while a separate weight-maintenance RCT (PMID 27450231, NCT02542449) co-administered pure piperine.
2. **Liposomal & Sucrosomial:** Liposomal GSH (PMID 28853742) showed rapid elevation of whole-blood (+40%), erythrocyte (+25%), plasma (+28%), and PBMC (+100%) GSH after 2 weeks alongside reduced 8-isoprostane (−35%), though this was an uncontrolled 12-adult pilot with no dose separation. Sucrosomial Iron (PMID 33263170) provides a multicenter RCT versus intravenous sodium ferrigluconate in oral-iron-intolerant/refractory anemia; note that its abstract omits quantitative hemoglobin deltas, warranting full-text extraction during monograph curation.
3. **Mineral Chelates:** Ferrous Bisglycinate Chelate (PMID 36728680, 17 RCTs) improved hemoglobin (SMD 0.54 g/dL) and lowered GI adverse events (IRR 0.36) in pregnant women (9 RCTs), with no pooled difference in children (4 RCTs). Polaprezinc (PMID 32316581, IPD meta-analysis of 4 RCTs) raised serum zinc by +9.08 µg/dL with a dose-response relationship for both efficacy and GI adverse events.
4. **Reduced / Active Forms:** Dihydroberberine (PMID 35010998) raised 2-hour plasma berberine AUC versus 500 mg berberine in a 5-male crossover pilot, without acute glucose or insulin shifts. Pantethine (PMID 24600231, n=32 triple-blind RCT) lowered LDL-C by 11% from baseline at 600–900 mg/day over 16 weeks (vs +3% placebo).
5. **Standardized Extracts:** BPF Phyto (PMID 30501605, n=60 RCT) paired cardiometabolic lipid/glucose benefits with at least 2.5-fold higher human naringin absorption than standard BPF. Aged Black Garlic Extract standardized to 0.25 mg/day SAC (PMID 37686723) modestly reduced blood pressure on top of antihypertensive drugs. Olive Leaf Extract achieved significant 24-h SBP reduction (−6.4 vs −1.5 mmHg placebo) in a 621-patient multicenter RCT (PMID 40990594); for explicit polyphenol dosing (136 mg oleuropein + 6 mg hydroxytyrosol), see the crossover RCT PMID 26951205.

#### Deduplication & Next Steps
None of the 12 proposed entries match `existing_sample` slugs. Highest-maturity candidates for full monograph intake are Ferrous Bisglycinate Chelate, Zinc L-Carnosine, Olive Leaf Extract, BPF Phyto, Aged Black Garlic Extract, and Pantethine; PK-driven forms (Dihydroberberine, Liposomal Glutathione, Meriva, Greenselect) merit explicit bioavailability-vs-clinical-endpoint framing.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Dihydroberberine",
      "pmid": "35010998",
      "rationale": "In a randomized, double-blind, crossover pilot trial (n=5 males), four 100 mg doses of dihydroberberine produced higher 2-hour plasma berberine AUC (284.4 vs 42.3 ng/mL x 120 min, p=0.045) and Cmax (3.76 vs 0.4 ng/mL, p=0.005) than 500 mg"
    },
    {
      "name": "Pantethine",
      "pmid": "24600231",
      "rationale": "Active disulfide derivative of vitamin B5 distinct from unformulated pantothenic acid and B1/B6; in a 16-week triple-blind, multicenter RCT (n=32, 600 mg/day weeks 1-8 then 900 mg/day), pantethine reduced LDL-C by 11% from baseline (vs +3%"
    },
    {
      "name": "Liposomal Glutathione",
      "pmid": "28853742",
      "rationale": "Phospholipid-encapsulated reduced glutathione tested in a 1-month human pilot clinical study (n=12 healthy adults, 500 or 1,000 mg/day), increasing GSH after 2 weeks by 40% in whole blood, 25% in erythrocytes, 28% in plasma, and 100% in"
    },
    {
      "name": "Sucrosomial Iron",
      "pmid": "33263170",
      "rationale": "Oral phospholipid/sucrose-ester encapsulated ferric pyrophosphate matrix designed to bypass standard duodenal absorption bottlenecks; evaluated against intravenous sodium ferrigluconate in a multicenter randomized study of iron-deficiency"
    },
    {
      "name": "Ferrous Bisglycinate Chelate",
      "pmid": "36728680",
      "rationale": "Amino acid iron chelate with improved tolerability versus inorganic iron salts; a systematic review and meta-analysis of 17 RCTs found higher hemoglobin (SMD 0.54 g/dL, 95% CI 0.15-0.94, p<0.01) and fewer gastrointestinal adverse events"
    },
    {
      "name": "Zinc L-Carnosine (Polaprezinc)",
      "pmid": "32316581",
      "rationale": "Chelated zinc-dipeptide complex evaluated in an individual-patient-data systematic review and dose-response meta-analysis of 4 RCTs (75-300 mg/day), increasing serum zinc by a mean of +9.08 ug/dL versus placebo (95% CI 5.46-12.70"
    },
    {
      "name": "Curcumin Phytosome (Meriva)",
      "pmid": "21413691",
      "rationale": "Lecithin phytosome formulation of standardized curcuminoids; in a randomized, double-blind, crossover human PK trial, total curcuminoid absorption was about 29-fold higher than the unformulated extract, with phase-2 metabolites"
    },
    {
      "name": "Boswellia Phytosome (Casperome)",
      "pmid": "26502867",
      "rationale": "Soy-lecithin phytosome complex of standardized Boswellia serrata gum resin extract; in a 4-week multicenter RCT (n=32 adults on ICS+LABA therapy), Casperome 500 mg/day decreased required daily inhalations versus control and was well"
    },
    {
      "name": "Green Tea Phytosome (Greenselect)",
      "pmid": "9861443",
      "rationale": "Phospholipid complex of green tea catechins; in a randomized human PK trial comparing free Greenselect and Greenselect Phytosome (equivalent to 400 mg EGCG), catechins were absorbed more extensively from the phytosome form, accompanied by"
    },
    {
      "name": "Bergamot Phytosome (BPF Phyto)",
      "pmid": "30501605",
      "rationale": "Lecithin phytosome delivery form of standardized bergamot polyphenolic fraction; in a double-blind RCT (n=60 with type 2 diabetes and mixed hyperlipemia), BPF Phyto reduced fasting glucose, LDL-C, triglycerides, and small dense LDL while"
    },
    {
      "name": "Aged Black Garlic Extract (SAC)",
      "pmid": "37686723",
      "rationale": "Controlled-aging Allium sativum extract standardized to S-allyl-cysteine (SAC) for improved tolerability; in a 12-week triple-blind RCT in medicated Grade I hypertensive adults, 0.25 mg/day SAC reduced SBP by 1.8 mmHg and DBP by 1.5 mmHg"
    },
    {
      "name": "Olive Leaf Extract (Oleuropein)",
      "pmid": "40990594",
      "rationale": "Phenolic-rich standardized Olea europaea leaf extract; in a 12-week multicenter, double-blind RCT (n=621 hypertensive patients), oral extract reduced 24-h SBP by 6.4 mmHg (vs -1.5 mmHg placebo, p<0.01), lowered systolic and diastolic BP"
    }
  ]
}
```