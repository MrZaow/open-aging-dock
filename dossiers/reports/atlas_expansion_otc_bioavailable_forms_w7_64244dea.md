<!-- task_key=atlas_expansion:otc:bioavailable_forms:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Overview (Wave 7: Bioavailable OTC Delivery Forms)

This expansion wave proposes **12 distinct, human-evidence-backed OTC delivery forms** targeting poor oral solubility, low intestinal permeability, chemical instability, or upper-GI degradation—areas underrepresented relative to unformulated botanicals and basic mineral salts. All 12 PubMed IDs were retrieved and verified live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`), confirming standalone human clinical trial or pharmacokinetic study designs.

### Coverage by Delivery Architecture

1. **Reduced & Stabilized Enantiomer Salts**
   - **Dihydroberberine** (`PMID 35010998`, *Nutrients* 2021): DB-RCT crossover PK pilot demonstrating higher plasma berberine Cmax and 2-hour AUC at 100 mg than 500 mg berberine in healthy males.
   - **Sodium R-Lipoate (Na-R-ALA)** (`PMID 18069903`, *Altern Med Rev* 2007): Polymerization-resistant, water-soluble sodium salt of natural R-(+)-lipoic acid yielding higher Cmax/AUC and shorter Tmax than unformulated R- or racemic lipoic acid in 12 healthy adults.

2. **Phospholipid Phytosomes**
   - **Boswellia Phytosome (Casperome)** (`PMID 26502867`, *Eur Rev Med Pharmacol Sci* 2015): Multicenter RCT showing reduced daily inhaler requirements as adjunct therapy over 4 weeks in 32 asthmatic adults.
   - **Grape Seed Phytosome (Leucoselect)** (`PMID 33707173`, *Cancer Prev Res* 2021): Phase I trial showing modulated fasting serum EPA, DHA, and PGE3 correlated with reduced bronchial Ki-67 in heavy active/former smokers.

3. **Sucrosomial, Dispersible, SEDDS & Colon-Targeted Matrices**
   - **Sucrosomial Magnesium** (`PMID 29630135`, *Eur Rev Med Pharmacol Sci* 2018): Phospholipid-sucrester matrix outperforming magnesium oxide (blood/urine) and bisglycinate (RBC magnesium) at 24 h in a DB crossover study.
   - **LipiSperse-Dispersed PEA (Levagen+)** (`PMID 39910730`, *Women Health* 2025): Cold-water-dispersible lipid dispersion reducing acute menstrual pain scores at 1–2.5 h in a DB crossover RCT.
   - **Self-Emulsifying Tocotrienols (SupraBio)** (`PMID 34836025`, *Nutrients* 2021): 12-month multicenter Phase II DB-RCT (n=88 T2DM) improving median and sural sensory nerve conduction velocity vs placebo.
   - **Microencapsulated Sodium Butyrate** (`PMID 41422374`, *Med Sci Monit* 2025): Lipid-matrix distal-release butyrate improving clinical, biochemical, and endoscopic endpoints in an 8-week multicenter DB-RCT (n=98 UC).

4. **Specialized Mineral Chelates & Coordination Complexes**
   - **Chromium Dinicocysteinate (Zychrome)** (`PMID 22674882`, *Mol Nutr Food Res* 2012): Niacin-cysteine chromium complex lowering HOMA-IR, insulin, TNF-alpha, and protein oxidation vs baseline in T2DM, unlike chromium picolinate.
   - **Calcium Fructoborate (FruiteX-B)** (`PMID 21607703`, *Biol Trace Elem Res* 2011): Boron-carbohydrate complex reducing inflammatory biomarkers (CRP, fibrinogen, ESR) in a 15-day DB-RCT of knee OA (60 completers).

5. **Enzymatically Modified Glycosides & Solubility-Enhanced Extracts**
   - **Enzymatically Modified Isoquercitrin** (`PMID 19295240`, *Int Arch Allergy Immunol* 2009): Alpha-oligoglucosyl quercetin derivative reducing ocular pollinosis symptoms and oxidized LDL in an 8-week DB-RCT (n=20).
   - **Soluble Mango Leaf Extract (Zynamite S)** (`PMID 40284006`, *Pharmaceuticals* 2025): Enhanced-solubility mangiferin extract improving processing speed, cognitive flexibility, and POMS mood subscales through 5 h in a DB crossover RCT (n=119).

### Methodological Caveats & Deduplication Check

- Several candidates rely on **small pilot/early-phase samples** (dihydroberberine n=5, EMIQ n=20, Casperome n=32, Na-R-ALA n=12), **short-duration or acute endpoints** (calcium fructoborate 15 days, Zynamite S 5 h), or **surrogate biomarkers** (Ki-67/PGE3, oxidized LDL, inflammatory cytokines). Longer, independent replication trials are warranted before upgrading clinical-outcome certainty.
- No candidate overlaps with the 40-item `existing_sample` (which covers Longvida, Theracurmin, BCM-95, CurQfen, SEDDS omega-3, sodium selenite, vitamin D2, and botanical extracts) or excluded core staples (creatine, magnesium oxide/glycinate/citrate, vitamin D3, omega-3, resveratrol, quercetin aglycone, berberine HCl, and Rx drugs).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Dihydroberberine",
      "pmid": "35010998",
      "rationale": "Reduced dihydro derivative of berberine designed to overcome poor oral bioavailability and GI distress. In a double-blind crossover pilot RCT in 5 healthy males (Nutrients 2021), 100 mg dihydroberberine produced significantly higher plasma"
    },
    {
      "name": "Sodium R-Lipoate (Na-R-ALA)",
      "pmid": "18069903",
      "rationale": "Water-soluble, polymerization-resistant sodium salt of natural R-(+)-lipoic acid. In a pharmacokinetic study of 12 healthy adults given 600 mg orally (Altern Med Rev 2007), NaRLA yielded significantly higher Cmax and AUC and shorter Tmax"
    },
    {
      "name": "Boswellia Phytosome (Casperome)",
      "pmid": "26502867",
      "rationale": "Soy lecithin phytosome formulation of standardized Boswellia serrata gum resin extract addressing low systemic absorption of boswellic acids. In a 4-week multicenter RCT of 32 adults with asthma on ICS + LABA therapy (Eur Rev Med Pharmacol"
    },
    {
      "name": "Grape Seed Phytosome (Leucoselect)",
      "pmid": "33707173",
      "rationale": "Standardized grape seed procyanidin extract complexed with soy phospholipids for enhanced systemic bioavailability. In a Phase I open-label clinical trial in heavy active and former smokers (Cancer Prev Res 2021), 1-3 months of oral"
    },
    {
      "name": "Sucrosomial Magnesium",
      "pmid": "29630135",
      "rationale": "Magnesium oxide entrapped within a phospholipid-sucrester matrix (sucrosome) engineered to increase intestinal absorption. In a single-day double-blind repeated crossover study comparing 350 mg elemental doses in healthy subjects (Eur Rev"
    },
    {
      "name": "LipiSperse-Dispersed PEA (Levagen+)",
      "pmid": "39910730",
      "rationale": "Cold-water-dispersible lipid-matrix palmitoylethanolamide formulated to improve dissolution of lipophilic PEA. In a 2025 double-blind placebo-controlled crossover RCT (Women Health), 300 mg Levagen+ at acute menstrual pain onset reduced"
    },
    {
      "name": "Self-Emulsifying Tocotrienols (SupraBio)",
      "pmid": "34836025",
      "rationale": "Self-emulsifying delivery system (SEDDS) containing tocotrienol-rich vitamin E to enhance micellar absorption. In a 12-month multicenter Phase II DB-RCT of 88 adults with type 2 diabetes (Nutrients 2021), 400 mg/day Tocovid SupraBio"
    },
    {
      "name": "Chromium Dinicocysteinate (Zychrome)",
      "pmid": "22674882",
      "rationale": "Coordination complex of chromium, niacin, and L-cysteine developed as an alternative to chromium picolinate. In a 3-month DB-RCT in type 2 diabetes (74 completers; Mol Nutr Food Res 2012), CDNC lowered HOMA-IR (p=0.02), insulin (p=0.01),"
    },
    {
      "name": "Calcium Fructoborate (FruiteX-B)",
      "pmid": "21607703",
      "rationale": "Plant-derived carbohydrate-borate complex acting as a bioavailable dietary boron chelate. In a 15-day DB-RCT of middle-aged adults with primary knee osteoarthritis (60 completers"
    },
    {
      "name": "Microencapsulated Sodium Butyrate",
      "pmid": "41422374",
      "rationale": "Colon-targeted microencapsulated butyric acid salt protecting the short-chain fatty acid from upper-GI absorption and degradation. In an 8-week multicenter DB-RCT of 98 adults with mild-to-moderate ulcerative colitis (Med Sci Monit 2025),"
    },
    {
      "name": "Enzymatically Modified Isoquercitrin",
      "pmid": "19295240",
      "rationale": "Water-soluble alpha-oligoglucosyl quercetin derivative designed for improved intestinal uptake over unformulated quercetin aglycone. In an 8-week DB-RCT in 20 adults with Japanese cedar pollinosis (Int Arch Allergy Immunol 2009), 200"
    },
    {
      "name": "Soluble Mango Leaf Extract (Zynamite S)",
      "pmid": "40284006",
      "rationale": "Solubility-enhanced Mangifera indica leaf extract standardized to mangiferin for improved low-dose oral dispersion. In a double-blind placebo-controlled crossover RCT of 119 young adults (Pharmaceuticals 2025), acute 100 mg and 150 mg"
    }
  ]
}
```