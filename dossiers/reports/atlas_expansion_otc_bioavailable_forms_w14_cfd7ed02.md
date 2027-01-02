<!-- task_key=atlas_expansion:otc:bioavailable_forms:w14 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 14 Expansion Analysis: Bioavailable OTC Delivery Forms

Twelve novel OTC candidates were selected for `bioavailable_forms` (wave 14), avoiding overlap with the 40 entries in `existing_sample` and core supplement staples. Every candidate and numeric PMID was retrieved and verified live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` full abstracts) with human randomized controlled trial (RCT) or crossover pharmacokinetic data.

#### Delivery Class Coverage

- **Phytosome phospholipid complexes (3):** `Bergamot Phytosome` (PMID `33188552`, 2021 DB-PC RCT), `Melissa officinalis Phytosome` (PMID `39683592`, 2024 DB-PC crossover RCT), and `Coenzyme Q10 Phytosome (Ubiqsome)` (PMID `38999304`, 2024 DB-PC RCT). Unlike `Ginkgo Biloba Phytosome` or `Phytosterol-Phospholipid Complex` in `existing_sample`, these target visceral fat/lipids, sleep architecture, and statin-associated asthenia in older adults.
- **Encapsulated and carrier matrices (3):** `Sucrosomial Magnesium` (PMID `29630135`, 2018 repeated crossover PK vs oxide, citrate, and bisglycinate), `Microencapsulated Sodium Butyrate` (PMID `41974937`, 2026 DB-PC RCT in T2D with IBS), and formulated `Palmitoylethanolamide (Levagen+)` (PMID `39910730`, 2025 DB-PC crossover RCT).
- **Enzymatically modified and enzyme-paired forms (3):** `Enzymatically Modified Isoquercitrin (EMIQ)` (PMID `31870463`, 2020 crossover RCT; 17-fold higher bioavailability than quercetin aglycone), `Glucosyl Hesperidin` (PMID `42463117`, 2026 multicenter RCT activating NRF2/KEAP1), and `Glucoraphanin-Myrosinase Complex` (PMID `41692762`, 2026 crossover RCT doubling sulforaphane bioavailability via mustard-seed myrosinase).
- **Mineral-carbohydrate complex (1):** `Calcium Fructoborate` (PMID `24940052`, 2014 DB-PC RCT for knee discomfort).
- **Solubility-enhanced and standardized extracts (2):** `Soluble Mango Leaf Extract (Zynamite S)` (PMID `40284006`, 2025 DB-PC crossover RCT for acute cognition and mood) and `Hibiscus-Lemon Verbena Extract (Metabolaid)` (PMID `33810049`, 2021 DB-PC RCT using ambulatory blood pressure monitoring).

#### Verification Notes and Limitations

- **Trial scope:** `Glucosyl Hesperidin` (`42463117`) was evaluated in an open-label multicenter trial of primary biliary cholangitis patients on maintenance therapy rather than healthy aging adults; `Palmitoylethanolamide (Levagen+)` (`39910730`) assessed acute menstrual pain relief rather than chronic inflammaging.
- **Acute or short-term endpoints:** `EMIQ` (`31870463`), `Glucoraphanin-Myrosinase Complex` (`41692762`), `Sucrosomial Magnesium` (`29630135`), and `Soluble Mango Leaf Extract (Zynamite S)` (`40284006`) report single-dose/acute outcomes; `Calcium Fructoborate` (`24940052`) covers 14 days. Longer-duration geriatric trials remain warranted.
- **Mixed or secondary findings:** `Soluble Mango Leaf Extract (Zynamite S)` (`40284006`) improved processing speed, cognitive flexibility, and mood states but showed no significant change in verbal memory; `Glucosyl Hesperidin` (`42463117`) raised heme oxygenase 1 by 4.8% (non-significant) while significantly reducing GGT by 6.2% at 1,000 mg/d; `Bergamot Phytosome` (`33188552`) showed no significant changes in glucose, insulin, HOMA, HDL-C, or triglycerides.
- **Deduplication note:** Candidates such as `GliSODin` (null between-group RCT `35628874`), `S-Equol` (`41256931` dosed soy isoflavones rather than direct S-equol), and `Tetrahydrocurcumin` (`41432971` pilot without HAMD-17 separation) were screened and excluded in favor of stronger, direct-form clinical evidence.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Bergamot Phytosome",
      "pmid": "33188552",
      "rationale": "In a 12-week randomized placebo-controlled trial (n=64, 500 mg twice daily), phospholipid-formulated bergamot phytosome significantly decreased visceral adipose tissue (p=0.005), total cholesterol (p<0.0002), and LDL-C (p=0.004) versus"
    },
    {
      "name": "Melissa officinalis Phytosome",
      "pmid": "39683592",
      "rationale": "In a prospective double-blind, placebo-controlled crossover RCT, a standardized Melissa officinalis Phytosome™ designed to overcome poor hydroxycinnamic acid bioavailability lowered Insomnia Severity Index scores by 2.9 points vs placebo"
    },
    {
      "name": "Coenzyme Q10 Phytosome (Ubiqsome)",
      "pmid": "38999304",
      "rationale": "In an 8-week double-blind placebo-controlled RCT in older adults with statin-associated asthenia, 300 mg/day CoQ10 phytosome (Ubiqsome®, equivalent to 60 mg CoQ10) significantly improved asthenia (-30.0±20.0%), handgrip strength"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin (EMIQ)",
      "pmid": "31870463",
      "rationale": "EMIQ® delivers 17-fold higher bioavailability than quercetin aglycone; in a randomized controlled crossover trial (n=25 adults with CVD risk factors, 2 mg aglycone eq/kg), acute intake elevated plasma quercetin metabolites (p<0.001) and"
    },
    {
      "name": "Glucosyl Hesperidin",
      "pmid": "42463117",
      "rationale": "In a 24-week multicenter open-label RCT (n=71 primary biliary cholangitis patients on maintenance therapy), water-soluble glucosyl hesperidin at 1,000 mg/day significantly reduced the primary endpoint gamma-glutamyl transferase by 6.2%"
    },
    {
      "name": "Sucrosomial Magnesium",
      "pmid": "29630135",
      "rationale": "In a single-day double-blind repeated crossover bioavailability study in healthy subjects receiving 350 mg magnesium, Sucrosomial® magnesium produced statistically greater baseline-to-24 h increases in blood and urinary magnesium than"
    },
    {
      "name": "Calcium Fructoborate",
      "pmid": "24940052",
      "rationale": "In a 14-day double-blind placebo-controlled RCT (n=60 adults with knee discomfort), this borate-carbohydrate complex at 110 mg twice daily significantly reduced McGill Pain Questionnaire scores vs placebo at day 7 (-5.8, p=0.0009) and day"
    },
    {
      "name": "Palmitoylethanolamide (Levagen+)",
      "pmid": "39910730",
      "rationale": "In a double-blind, placebo-controlled crossover RCT in adults experiencing acute menstrual pain, formulated palmitoylethanolamide (Levagen+, 300 mg at onset with optional repeat dose at 2 h) significantly lowered numerical pain rating"
    },
    {
      "name": "Glucoraphanin-Myrosinase Complex",
      "pmid": "41692762",
      "rationale": "In a randomized double-blind crossover study (n=16), pairing glucoraphanin-rich broccoli seed extract with exogenous myrosinase from mustard seed doubled urinary sulforaphane bioavailability compared with broccoli seed extract alone"
    },
    {
      "name": "Microencapsulated Sodium Butyrate",
      "pmid": "41974937",
      "rationale": "In a 12-week double-blind placebo-controlled RCT (n=52 adults with type 2 diabetes and Rome IV IBS), microencapsulated sodium butyrate at 1.5 g/day significantly reduced abdominal pain (p=0.001), diarrhea (p=0.004), and bloating (p<0.001),"
    },
    {
      "name": "Soluble Mango Leaf Extract (Zynamite S)",
      "pmid": "40284006",
      "rationale": "In a double-blind placebo-controlled crossover RCT (n=119 young adults), acute dosing of solubility-enhanced mangiferin-rich mango leaf extract (Zynamite® S, 100 or 150 mg) improved processing speed, cognitive flexibility, and POMS"
    },
    {
      "name": "Hibiscus-Lemon Verbena Extract (Metabolaid)",
      "pmid": "33810049",
      "rationale": "In an 84-day double-blind placebo-controlled RCT (n=80 prehypertensive and stage 1 hypertensive adults) assessed by ambulatory blood pressure monitoring, daily supplementation with the standardized Hibiscus sabdariffa and Lippia citriodora"
    }
  ]
}
```