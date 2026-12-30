<!-- task_key=atlas_expansion:otc:bioavailable_forms:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 2 Expansion Summary: Distinct Bioavailable OTC Delivery Forms

This wave adds **12 genuinely novel OTC candidates** outside `existing_sample` (40 shown of 190 total slugs) and core longevity staples (e.g., creatine, magnesium, vitamin D3, omega-3, resveratrol, quercetin, berberine). Every candidate represents a distinct bioavailability-enhanced form or standardized clinical extract, and every citation was live-verified via NCBI PubMed `esummary.fcgi` (`12/12` HTTP 200) and full abstract retrieval via `efetch.fcgi`.

#### Coverage by Delivery-Form Class
- **Phytosome (1):** Grape Seed Extract Phytosome (Leucoselect®) — soy-phospholipid complexed procyanidins (`PMID:33707173`).
- **Liposomal (1):** Liposomal Lactoferrin — head-to-head double-blind human comparison against non-liposomal lactoferrin (`PMID:15630172`).
- **Chelates / Stabilized Complexes (2):** Calcium Fructoborate (`PMID:25433580`) and Choline-Stabilized Orthosilicic Acid (`PMID:18547426`).
- **Reduced / Dihydro Forms (2):** 5-MTHF Glucosamine Salt (`PMID:42716224`) and Dihydrocapsiate (`PMID:20826626`).
- **Low-MW Oligomerized & Enhanced-Solubility Forms (2):** Oligonol® (`PMID:40887285`) and Soluble Mango Leaf Extract / Zynamite® S (`PMID:40284006`).
- **Standardized Botanical Extracts (4):** White Mulberry Leaf Extract / Reducose® (`PMID:38892603`), *Phyllanthus emblica* Aqueous Extract (`PMID:31060549`), Heat-Processed *Gynostemma pentaphyllum* / Actiponin® (`PMID:23804546`), and *Andrographis paniculata* / ParActin® (`PMID:30968986`).

#### Novelty & Overlap Audit
- No overlap with `existing_sample` entries (e.g., Bergamot Phytosome, Sucrosomial Iron, Zinc L-Carnosine, Dihydromyricetin, Diosmin, Monoglucosyl Hesperidin, Pantethine, Terminalia extracts, Alpinia galanga, Sceletium tortuosum, Schisandra chinensis, Vitamin K2 MK-4).
- Common wave-1 staples and ubiquitous phytosome/liposomal bases (curcumin, quercetin, berberine, magnesium, CoQ10, vitamin C, glutathione) were intentionally excluded to maximize Wave 2 novelty against the full 190-slug atlas.

#### Evidence Quality & Key Limitations
- **Direct delivery-form advantage:** `PMID:15630172` tests liposomal vs non-liposomal lactoferrin head-to-head (but is small, n=10). `PMID:42716224` compares equimolar 5-MTHF glucosamine salt vs folic acid (n=96 completed; higher plasma 5-MTHF response reached unadjusted p = 0.027, baseline-adjusted p = 0.055; RBC folate equivalence p = 0.714).
- **Early-stage or modest effects:** `PMID:33707173` is a modified phase I open-label correlative study in heavy active/former smokers. `PMID:20826626` shows a modest pooled thermic effect (~50 kcal/d, p = 0.04; 3 mg/d alone p = 0.054), within day-to-day RMR variability. `PMID:18547426` showed improved PINP bone formation marker at 6–12 mg Si/d but no significant change in lumbar spine BMD.
- **Stronger RCT endpoints:** Reducose® (`PMID:38892603`, crossover n=37), Zynamite® S (`PMID:40284006`, crossover n=119, acute outcomes only), ParActin® (`PMID:30968986`, n=103), Actiponin® (`PMID:23804546`, n=80), Oligonol® (`PMID:40887285`, n=63 analyzed), Calcium Fructoborate (`PMID:25433580`), and *Phyllanthus emblica* (`PMID:31060549`, n=59; note retrospective CTRI registration).

#### Next Step for Downstream Evidence Cards
Subsequent per-compound dossiers should pull full pharmacokinetics, EU Novel Food / EFSA / NIH UL status (notably boron upper limits for calcium fructoborate and pregnancy dosing context for 5-MTHF), and replicate RCTs before grading clinical certainty.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Grape Seed Extract Phytosome (Leucoselect®)",
      "pmid": "33707173",
      "rationale": "Soy-phospholipid-complexed grape seed procyanidin extract designed for enhanced bioavailability; in a modified phase I open-label trial in heavy active and former smokers, 1-month dosing raised serum EPA, DHA, and unsaturated"
    },
    {
      "name": "Liposomal Lactoferrin",
      "pmid": "15630172",
      "rationale": "Liposome-encapsulated oral lactoferrin; in a double-blind comparative trial of 10 healthy males (319 mg/day for 4 weeks), interferon-alpha producibility rose significantly only in the liposomal group (declining 3 weeks post-cessation)"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "25433580",
      "rationale": "Nature-identical boron-carbohydrate complex; in a 30-day double-blind placebo-controlled RCT (ISRCTN90543844) in healthy adults, 112 mg/day lowered CRP (-31.3%), IL-1beta (-29.2%), MCP-1 (-31%), homocysteine (-5.5%), LDL (-9.8%), and"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid (ch-OSA)",
      "pmid": "18547426",
      "rationale": "Stabilized bioavailable silicon complex; in a 12-month double-blind placebo-controlled RCT in osteopenic women (184 randomized, 136 completed; NTR 1029), 6 and 12 mg Si/day alongside calcium/vitamin D3 significantly increased the type I"
    },
    {
      "name": "5-MTHF Glucosamine Salt (L-Methylfolate)",
      "pmid": "42716224",
      "rationale": "Reduced, active folate glucosamine salt; in a 12-week double-blind RCT in pregnant women (110 randomized, 96 completed; NCT06935630), equimolar 1,100 mcg 5-MTHF glucosamine salt matched 600 mcg folic acid for RBC folate gains (+244.50 vs"
    },
    {
      "name": "Dihydrocapsiate",
      "pmid": "20826626",
      "rationale": "Reduced non-pungent capsinoid; in a 28-day double-blind parallel-arm RCT in 78 healthy adults (3 or 9 mg/day; NCT00999297), pooled resting metabolic rate increased by 53 +/- 9 kcal/day vs -1 +/- 12 kcal/day for placebo (p = 0.04"
    },
    {
      "name": "Oligonol® (Oligomerized Lychee Polyphenol)",
      "pmid": "40887285",
      "rationale": "Standardized low-molecular-weight oligomerized flavanol extract from lychee and tea developed for higher absorption; in a 12-week double-blind placebo-controlled RCT in overweight adults (66 randomized, 63 analyzed), 200 mg/day"
    },
    {
      "name": "White Mulberry Leaf Extract (Reducose®)",
      "pmid": "38892603",
      "rationale": "Standardized mulberry leaf extract targeting postprandial glycemic spikes; in a double-blind randomized crossover trial in 37 healthy adults before a complex meal, 200, 225, and 250 mg lowered 120-min glucose iAUC by 30-33% (p <= 0.003)"
    },
    {
      "name": "Soluble Mango Leaf Extract (Zynamite® S)",
      "pmid": "40284006",
      "rationale": "Enhanced-solubility mangiferin-rich Mangifera indica leaf extract; in a double-blind placebo-controlled crossover trial in 119 university students, acute 100 and 150 mg doses significantly improved processing speed, cognitive flexibility,"
    },
    {
      "name": "Amla Aqueous Extract (Phyllanthus emblica)",
      "pmid": "31060549",
      "rationale": "Standardized aqueous fruit extract of Phyllanthus emblica; in a 12-week double-blind placebo-controlled RCT in 59 subjects with metabolic syndrome (CTRI/2017/09/009606), 250 and 500 mg twice daily significantly improved endothelial"
    },
    {
      "name": "Gynostemma pentaphyllum Extract (Actiponin®)",
      "pmid": "23804546",
      "rationale": "Heat-processed standardized Gynostemma pentaphyllum extract; in a 12-week double-blind placebo-controlled RCT in 80 obese adults, 450 mg/day significantly reduced total abdominal fat area (p = 0.044), body weight (p < 0.05), body fat mass"
    },
    {
      "name": "Andrographis paniculata Extract (ParActin®)",
      "pmid": "30968986",
      "rationale": "Standardized andrographolide-containing botanical extract; in an 84-day double-blind placebo-controlled RCT in 103 patients with grade I-II knee osteoarthritis, 300 and 600 mg/day significantly improved WOMAC pain (days 28, 56, 84),"
    }
  ]
}
```