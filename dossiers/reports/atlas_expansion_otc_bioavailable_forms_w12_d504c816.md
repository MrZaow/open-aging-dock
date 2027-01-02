<!-- task_key=atlas_expansion:otc:bioavailable_forms:w12 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 12 Selection Overview (`bioavailable_forms`, OTC)

All 12 candidates were selected to extend OpenAgingLab's 606-slug atlas without duplicating core staples or items in the wave 12 `existing_sample` (e.g., excluding ferric pyrophosphate, citrus flavanones, rosmarinic acid, maqui/C3G berries, mango leaf, oak wood, *Ecklonia cava*, and *Fraxinus excelsior*). Every PMID was live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts) with one distinct parent active per slot.

### Delivery-Form Coverage

- **Sucrosomial matrix (1):** Sucrosomial Magnesium (`29630135`) — phospholipid/sucrester matrix evaluated in a double-blind repeated crossover PK study vs oxide, citrate, and bisglycinate.
- **Chelates & organic mineral complexes (3):** Chromium Dinicocysteinate (`22674882`), Calcium Fructoborate (`24940052`), and Se-Methyl-L-Selenocysteine (`30187284`).
- **Dispersion & self-emulsifying lipid systems (2):** LipiSperse-Dispersed Curcumin (`29974228`) and Self-Emulsifying Tocotrienols / Tocovid SupraBio (`34836025`).
- **Phytosomes / phospholipid complexes (2):** Grape Seed Phytosome / Leucoselect® (`33707173`) and Ginkgo Biloba Phytosome / Ginkgoselect® Plus (`29357859`).
- **Oligomerized & standardized botanical extracts (4):** Oligonol® (`40887285`), *Terminalia chebula* / AyuFlex® (`28969626`), *Phyllanthus emblica* standardized aqueous extract (`31060549`), and heat-processed *Gynostemma pentaphyllum* / Actiponin® (`23804546`).

### Key Evidence Nuances & Limitations

- **Bioavailability vs clinical endpoints:** `29630135` and `29974228` are acute human PK studies demonstrating superior absorption; clinical outcome RCTs on those exact formulations remain warranted. In `30187284`, selenomethionine (SLM) yielded a higher total plasma selenium AUC than SeMSC and selenite, while all three were well tolerated and non-genotoxic.
- **Subtle endpoint distinctions:** In `22674882`, reductions in HOMA-IR, insulin, protein oxidation, and TNF-α were significant within the CDNC arm relative to baseline (not observed for chromium picolinate), with no significant change in fasting glucose or HbA1c. In `28969626`, pooled AyuFlex® improved mKOOS global scores (p=0.023) versus placebo/baseline; secondary VAS and 6-minute walk improvements were reported relative to baseline.
- **Safety & corroborating RCTs:** `29357859` (GiBiEx, NCT03004508) primarily established 6-month clinical and genomic safety in elderly adults rather than cognitive efficacy. Secondary verified RCTs also support several selections, including diabetic kidney disease renoprotection for Tocovid SupraBio (`33477404`) and T2DM endothelial function for *T. chebula* (`32618037`), whereas a 24-week NAFLD trial of Oligonol® (`36074799`) did not separate from placebo on ≥30% MRI-PDFF reduction.
- **Screened & deferred candidates:** Tetrahydrocurcumin (`41432971`, Dec 2025 open-label pilot n=19 with null total HAMD-17) and *Kaempferia parviflora* (`31130666`, PK demonstrated but neutral OGTT) were held back in favor of stronger RCT/PK evidence above.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Sucrosomial Magnesium",
      "pmid": "29630135",
      "rationale": "Single-day double-blind repeated crossover PK study in healthy adults (350 mg Mg) showing Sucrosomial® magnesium produced statistically higher 24-h blood and urine Mg increases than Mg oxide and higher red blood cell Mg increases than Mg"
    },
    {
      "name": "Chromium Dinicocysteinate (CDNC)",
      "pmid": "22674882",
      "rationale": "Three-month double-blind RCT in type 2 diabetes (n=74 completers) where CDNC significantly reduced HOMA insulin resistance (p=0.02), insulin (p=0.01), protein oxidation (p=0.02), and TNF-α (p=0.01) versus baseline, whereas chromium"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "24940052",
      "rationale": "Double-blind placebo-controlled RCT (n=60, 110 mg twice daily for 14 days) showing this boron-carbohydrate chelate significantly reduced knee discomfort versus placebo on MPQ (-5.8 at Day 7, p=0.0009"
    },
    {
      "name": "Se-Methyl-L-Selenocysteine (SeMSC)",
      "pmid": "30187284",
      "rationale": "Phase I double-blind RCT PK comparison (n=24 cancer patients, 400 μg elemental Se/day for 8 weeks) confirming SeMSC, sodium selenite, and selenomethionine were well tolerated and non-genotoxic, with total plasma Se AUC markedly higher for"
    },
    {
      "name": "Self-Emulsifying Tocotrienols (Tocovid SupraBio)",
      "pmid": "34836025",
      "rationale": "Multicenter Phase II double-blind RCT in type 2 diabetes (n=88, 200 mg twice daily for 12 months) where this self-emulsifying tocotrienol-rich vitamin E improved median (+1.60 m/s) and sural (+2.10 m/s) sensory nerve conduction velocity"
    },
    {
      "name": "Grape Seed Phytosome (Leucoselect®)",
      "pmid": "33707173",
      "rationale": "Modified Phase I dose-escalation trial in heavy active and former smokers finding this soy-phospholipid grape seed procyanidin complex lowered bronchial epithelial Ki-67 over 3 months while raising serum EPA, DHA, unsaturated"
    },
    {
      "name": "Ginkgo Biloba Phytosome (Ginkgoselect® Plus)",
      "pmid": "29357859",
      "rationale": "Six-month multicenter double-blind RCT in elderly adults (n=47 completers, 120 mg twice daily of IDN 5933 standardized to 24.3% flavone glycosides and 6.1% terpene lactones) confirming clinical and genomic safety with no liver injury and"
    },
    {
      "name": "LipiSperse-Dispersed Curcumin",
      "pmid": "29974228",
      "rationale": "Single equivalent-dose (750 mg curcuminoids) double-blind parallel (n=18) and crossover (n=7) PK trial in healthy adults demonstrating significantly higher plasma curcuminoid concentrations with LipiSperse® dispersion versus raw curcumin"
    },
    {
      "name": "Oligomerized Lychee Polyphenol (Oligonol®)",
      "pmid": "40887285",
      "rationale": "Twelve-week double-blind placebo-controlled RCT in overweight Japanese adults (66 randomized, 63 analyzed; 200 mg/day providing 40 mg flavanol monomers/dimers) showing significantly reduced CT-quantified abdominal visceral fat area versus"
    },
    {
      "name": "Terminalia chebula Extract (AyuFlex®)",
      "pmid": "28969626",
      "rationale": "Twelve-week double-blind placebo-controlled RCT in healthy overweight adults aged 35–70 (n=105; 250 or 500 mg twice daily) where standardized aqueous T. chebula extract improved mKOOS global scores (p=0.023) versus placebo as well as"
    },
    {
      "name": "Phyllanthus emblica Standardized Aqueous Extract",
      "pmid": "31060549",
      "rationale": "Twelve-week double-blind placebo-controlled RCT in metabolic syndrome (n=59; 250 or 500 mg twice daily) significantly improving endothelial reflection index, NO (+41.89%/+50.7%), GSH (+24.31%/+53.22%), MDA (-21.02%/-31.44%), hsCRP"
    },
    {
      "name": "Gynostemma pentaphyllum Extract (Actiponin®)",
      "pmid": "23804546",
      "rationale": "Twelve-week double-blind placebo-controlled RCT in obese adults (n=80; 450 mg/day) where this heat-processed standardized extract significantly reduced total abdominal fat area (p=0.044), body fat mass (p<0.0001), percent body fat"
    }
  ]
}
```