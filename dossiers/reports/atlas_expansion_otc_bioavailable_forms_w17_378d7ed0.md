<!-- task_key=atlas_expansion:otc:bioavailable_forms:w17 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Overview

Wave 17 expansion for `bioavailable_forms` (`target: otc`) proposes 12 distinct, non-duplicate engineered OTC delivery forms. None appear in `existing_sample` (which already contains `AquaCelle`, `MAG-DHA`, `Calanus finmarchicus`, `HMB Free Acid`, and `LactoLycopene`), and none duplicate plain core staples (omega-3, magnesium, quercetin, resveratrol, curcumin, or vitamin E). Every candidate targets a different parent bioactive to maximize atlas coverage while keeping all primary human citations verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`.

## Delivery Form Coverage

- **Structured phospholipids:** `AceDoPC Structured DHA Phospholipid` (PMID `31963708`) uses sn1-acetylation to stabilize 2-DHA-LysoPC and increase erythrocyte ethanolamine phospholipid DHA accretion relative to triacylglycerol DHA.
- **Galactomannan hydrogels:** `Fisetin-Galactomannan Hydrogel (FF-20)` (PMID `36304817`) achieved 26.9-fold higher plasma fisetin AUC0-12 h in healthy adults; `Curcumin-Galactomannan Complex (CurQfen)` (PMID `30889454`, supported by cognitive 3-arm RCT PMID `39081970`) improved homocysteine and HDL-C in young obese men, though endothelial function, blood pressure, and glucose were unchanged.
- **Phytosome phospholipid complexes:** `Melissa officinalis Phytosome` (PMID `39683592`) improved ISI sleep score and slow-wave sleep; `Bergamot Phytosome` (PMID `33188552`) reduced visceral adipose tissue, total cholesterol, and LDL-C versus placebo; `Boswellia Serrata Phytosome (Casperome)` (PMID `26502867`) lowered daily inhalation requirements in persistent asthma alongside ICS+LABA.
- **Cold-water dispersion & co-ultramicronization:** `Trans-Resveratrol LipiSperse (Veri-Sperse)` (PMID `33302446`) doubled AUC and tripled Cmax of resveratrol conjugates versus Veri-te; `Co-Ultramicronized PEA-Luteolin (PEALut)` (PMID `38256644`) improved functional and cognitive recovery post-thrombolysis in acute ischemic stroke.
- **Mineral & lipid matrices:** `Sucrosomial Magnesium` (PMID `36769401`, supported in older fragility-fracture patients by PMID `34510395`) outperformed magnesium pidolate at 15 days with better tolerance; `Self-Emulsifying Tocotrienol Complex (SupraBio)` (PMID `34836025`) improved sensory and motor nerve conduction velocity in type 2 diabetes over 12 months.
- **Enzymatic alpha-glucosides:** `Enzymatically Modified Isoquercitrin (EMIQ)` (PMID `31870463`) raised brachial FMD (+1.80%) in adults with CVD risk factors; `Alpha-Glucosyl Hesperidin` (PMID `42463117`, supported by lower-leg swelling data in PMID `34248662`) met its primary GGT endpoint at 1,000 mg/day with no related adverse events.

## Screening & Held-Back Candidates

Abstract-level inspection excluded non-human or non-oral records: murine/rat PK studies (`23092618` for Casperome; `27008238` for Quatrefolic), topical cosmetic EMIQ (`38185856`), and mixed capsinoid studies (`31947529`, `32887379`) that did not isolate dihydrocapsiate in humans. Verified human runners-up held back to avoid repeating parent actives include cold-water dispersible PEA `Levagen+` (PMID `39910730`) and reduced curcuminoid metabolite `Tetrahydrocurcumin` (PMID `41432971`, small open-label pilot with null primary HAMD endpoint).

## Verification Note

All 12 candidate PMIDs were queried and verified live via NCBI E-utilities `esummary.fcgi` and `efetch.fcgi` during this session. No repository files, git state, or database rows were modified.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "AceDoPC Structured DHA Phospholipid",
      "pmid": "31963708",
      "rationale": "Structured sn1-acetylated 2-DHA-lysophosphatidylcholine designed to prevent sn2-to-sn1 acyl migration and promote brain lipid accretion. In a 13C-tracer human comparative study versus DHA triacylglycerol, AceDoPC produced significantly"
    },
    {
      "name": "Fisetin-Galactomannan Hydrogel (FF-20)",
      "pmid": "36304817",
      "rationale": "Food-grade fenugreek galactomannan hybrid-hydrogel encapsulating fisetin micelles (Hybrid-FENUMAT) to overcome poor oral polyphenol absorption. In a double-blind crossover PK RCT in 15 healthy adults (1,000 mg FF-20 delivering 192 mg"
    },
    {
      "name": "Melissa officinalis Phytosome",
      "pmid": "39683592",
      "rationale": "Standardized lemon balm extract formulated as a phospholipid complex (Phytosome) to improve oral bioavailability of hydroxycinnamic acids such as rosmarinic acid. In a prospective double-blind placebo-controlled crossover RCT, it reduced"
    },
    {
      "name": "Bergamot Phytosome",
      "pmid": "33188552",
      "rationale": "Phospholipid-complexed Citrus bergamia polyphenol extract developed to enhance cardiometabolic polyphenol absorption. In a 12-week double-blind placebo-controlled RCT (n = 64 overweight or class I obese adults with mild"
    },
    {
      "name": "Trans-Resveratrol LipiSperse (Veri-Sperse)",
      "pmid": "33302446",
      "rationale": "Cold-water lipid dispersion formulation engineered to improve aqueous dispersibility and oral absorption of trans-resveratrol. In a single-dose double-blind randomized human PK study, 150 mg Veri-Sperse doubled plasma trans-resveratrol"
    },
    {
      "name": "Co-Ultramicronized PEA-Luteolin (PEALut)",
      "pmid": "38256644",
      "rationale": "Co-ultramicronized composite combining palmitoylethanolamide and luteolin to enhance bioavailability and neuroinflammation resolution. In a prospective RCT of 60 acute ischemic stroke patients undergoing thrombolysis (770 mg twice daily"
    },
    {
      "name": "Sucrosomial Magnesium",
      "pmid": "36769401",
      "rationale": "Oral delivery matrix encapsulating magnesium oxide inside a phospholipid membrane covered by a sucrester layer to enhance gastrointestinal absorption and tolerance. In a comparative clinical study of hypomagnesemic kidney transplant"
    },
    {
      "name": "Self-Emulsifying Tocotrienol Complex (SupraBio)",
      "pmid": "34836025",
      "rationale": "Self-emulsifying lipid delivery system (Tocovid SupraBio) formulated to boost oral absorption of tocotrienol-rich vitamin E. In a 12-month multicenter Phase II double-blind RCT in 88 patients with type 2 diabetes (200 mg twice daily),"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31870463",
      "rationale": "Water-soluble alpha-oligoglucosyl quercetin derivative reported to achieve 17-fold greater bioavailability than quercetin aglycone. In a randomized controlled crossover trial in 25 adults with at least one CVD risk factor (2 mg aglycone"
    },
    {
      "name": "Alpha-Glucosyl Hesperidin",
      "pmid": "42463117",
      "rationale": "Water-soluble enzymatically transglycosylated hesperidin derivative with improved solubility and oral uptake relative to standard citrus flavanones. In a 24-week multicenter open-label RCT in 71 primary biliary cholangitis patients on"
    },
    {
      "name": "Curcumin-Galactomannan Complex (CurQfen)",
      "pmid": "30889454",
      "rationale": "Food-grade curcuminoid complex formulated in fenugreek soluble galactomannan fiber for enhanced systemic absorption. In a 12-week double-blind placebo-controlled NIH-supported RCT in 22 young obese men (500 mg/day vs fenugreek fiber"
    },
    {
      "name": "Boswellia Serrata Phytosome (Casperome)",
      "pmid": "26502867",
      "rationale": "Soy-lecithin phospholipid complex of standardized Boswellia serrata gum resin extract designed to overcome low oral absorption of boswellic acids. In a 4-week multicenter RCT in 32 patients with persistent asthma on standard ICS plus LABA"
    }
  ]
}
```