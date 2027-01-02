<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w16 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 16 OTC Expansion: Amino-Acid Derivatives, Bioactive Peptides, Mitochondrial Cofactors & Organic Acids

All 12 proposed candidates target distinct chemical entities or bioavailable delivery forms outside the sampled atlas entries and common core staples (no generic CoQ10, carnosine, collagen, L-carnitine, arginine, or glutathione duplicates). Every primary anchor PMID and supporting PMID cited below was live-verified via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and full abstract retrieval via `efetch.fcgi`.

#### Sub-pillar Coverage
- **Amino-acid derivatives & stabilized complexes (4):** L-Beta-Aminoisobutyric Acid (L-BAIBA), Glycine Propionyl-L-Carnitine (GPLC), Inositol-Stabilized Arginine Silicate, and L-Ornithine L-Aspartate (LOLA).
- **Sequenced / functional bioactive peptides (4):** Gamma-Glutamylcysteine (γ-GC), Met-Lys-Pro (MKP Tripeptide), L-Balenine, and Bitter Melon Peptide (mcIRBP-19).
- **Mitochondrial cofactors & distinct bioavailable forms (2):** 5-Aminolevulinic Acid (5-ALA) Phosphate and Coenzyme Q10 Phytosome (Ubiqsome).
- **Organic-acid salts & metabolic derivatives (2):** L-Ornithine Alpha-Ketoglutarate (OKG) and Trigonelline.

#### Supporting Evidence & Key Limitations
- **L-BAIBA (`36184601`):** A separate 2026 56-day double-blind RCT (`42271377`, *Nutr J*) in overweight and obese adults (500 mg/d L-BAIBA arm n=13 vs placebo n=12) reported reduced perceived hunger VAS ratings (p=0.011) but no significant changes in body mass, DXA fat/lean mass, resting metabolic rate, or cardiometabolic markers.
- **Met-Lys-Pro (`39275290`):** Complementary cognitive aging data from a 24-week double-blind RCT in 268 adults without dementia (`32546992`, *Clin Interv Aging*, 2020; 200 μg/d) showed no total ADAS-cog difference but improved orientation subscale scores versus placebo (p=0.022).
- **5-ALA Phosphate (`32994490`):** A pilot dose-escalation RCT in 53 patients with type 2 diabetes (`27738640`, *J Diabetes Res*, 2016) supported short-term safety and tolerability up to 200 mg/d 5-ALA combined with sodium ferrous citrate.
- **CoQ10 Phytosome (`38999304`):** Prior single- and repeated-dose pharmacokinetic studies in healthy volunteers (`31475897`, *Curr Drug Deliv*, 2019) demonstrated 3-fold higher oral AUC versus standard CoQ10 capsules.
- **Early-stage / nuance flags:** `28131081` (γ-GC) and `37081019` (L-Balenine) are human pharmacokinetic pilot studies whose downstream clinical efficacy endpoints remain to be confirmed; `35140559` tested a bitter gourd extract standardized for mcIRBP-19 rather than isolated synthetic peptide, with primary significance emerging in the non-responding T2DM subgroup; `19621198` (OKG) had baseline ulcer-area imbalance requiring subgroup stratification; `38403493` (LOLA) covers cirrhosis-related minimal hepatic encephalopathy (oral granules are sold as OTC supplements in several markets, whereas IV formulations are prescription-only); and `19324944` (Trigonelline) measured acute 15-minute OGTT excursions rather than overall 2-hour AUC.

#### Excluded / Screened Out
Soybean lunasin (`30955400`) showed non-significant cardiometabolic changes and was excluded in favor of positive or pharmacokinetic human trials; leukic acid/HICA (`30588860`, `30102677`, `31079555`) showed consistently null training outcomes; and multi-ingredient homotaurine eye-health trials (`42939385`, `40507536`, `35572982`) were excluded as combination-confounded.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gamma-Glutamylcysteine (γ-GC)",
      "pmid": "28131081",
      "rationale": "In a randomized human pilot trial (Redox Biol 2017; ACTRN12612000952842), this direct glutathione dipeptide precursor bypasses glutamate cysteine ligase: a single 2 g oral dose raised lymphocyte GSH by 53±47% within 90 minutes (n=14,"
    },
    {
      "name": "L-Beta-Aminoisobutyric Acid (L-BAIBA)",
      "pmid": "36184601",
      "rationale": "In a double-blind, placebo-controlled crossover PK RCT in 12 healthy adults (J Diet Suppl 2023; NCT05328271), oral L-BAIBA (250, 500, and 1,500 mg) dose-dependently increased plasma L-BAIBA AUC and Cmax over 5 hours versus 1,500 mg valine"
    },
    {
      "name": "Met-Lys-Pro (MKP Tripeptide)",
      "pmid": "39275290",
      "rationale": "In a randomized, double-blind, placebo-controlled parallel study of 121 adults with high-normal or elevated blood pressure (Nutrients 2024), 100 μg/day of this casein-derived ACE-inhibitory tripeptide for 12 weeks significantly lowered"
    },
    {
      "name": "5-Aminolevulinic Acid (5-ALA) Phosphate",
      "pmid": "32994490",
      "rationale": "In a double-blind, placebo-controlled parallel RCT of 70 adults aged 20–64 with chronic physical fatigue (Sci Rep 2020; UMIN000031528), 8 weeks of oral 5-ALA phosphate—an endogenous amino-acid precursor for mitochondrial heme—reduced"
    },
    {
      "name": "Coenzyme Q10 Phytosome (Ubiqsome)",
      "pmid": "38999304",
      "rationale": "In a double-blind, placebo-controlled RCT in older adults with statin-associated asthenia (J Clin Med 2024), 300 mg/day CoQ10 phytosome (60 mg CoQ10 equivalent) for 8 weeks improved asthenia (−30.0±20.0%), handgrip strength (+29.8±3.6%),"
    },
    {
      "name": "L-Balenine",
      "pmid": "37081019",
      "rationale": "In an acute dose-escalation human study (n=6; 1, 4, and 10 mg/kg, Sci Rep 2023), this natural imidazole dipeptide resisted CN1 carnosinase hydrolysis with a plasma half-life of 34.9±14.6 min—29.1× longer than carnosine and 16.3× longer"
    },
    {
      "name": "Bitter Melon Peptide (mcIRBP-19)",
      "pmid": "35140559",
      "rationale": "In a 3-month double-blind, placebo-controlled RCT of 40 type 2 diabetes patients (Food Nutr Res 2022), 600 mg/day of bitter gourd extract containing the 19-amino-acid insulin-receptor-binding peptide yielded borderline overall reductions"
    },
    {
      "name": "Inositol-Stabilized Arginine Silicate",
      "pmid": "34959823",
      "rationale": "In a randomized, double-blind crossover trial in 19 healthy young adults (Nutrients 2021), a single 1.5 g dose of inositol-stabilized arginine silicate (plus dextrose) significantly improved total RBANS and immediate memory scores 60"
    },
    {
      "name": "Glycine Propionyl-L-Carnitine (GPLC)",
      "pmid": "20209464",
      "rationale": "In a double-blind RCT of 30 untrained normolipidemic adults undergoing 8 weeks of aerobic exercise (Int J Vitam Nutr Res 2009), daily GPLC lowered resting malondialdehyde at both 1 g and 3 g (p<0.05) and elevated resting nitric oxide at 3"
    },
    {
      "name": "L-Ornithine Alpha-Ketoglutarate (OKG)",
      "pmid": "19621198",
      "rationale": "In a multicenter double-blind RCT of 160 elderly patients (>60 years) with stage II–III heel pressure ulcers (J Nutr Health Aging 2009), 10 g/day OKG for 6 weeks did not alter overall percentage area reduction amid baseline area imbalance,"
    },
    {
      "name": "L-Ornithine L-Aspartate (LOLA)",
      "pmid": "38403493",
      "rationale": "A meta-analysis of 6 RCTs comprising 292 cirrhosis patients with minimal hepatic encephalopathy (Arab J Gastroenterol 2024) found LOLA increased MHE reversal (RR=2.264, p=0.000"
    },
    {
      "name": "Trigonelline",
      "pmid": "19324944",
      "rationale": "In a randomized crossover RCT in 15 overweight men (Diabetes Care 2009), a single 500 mg oral dose of trigonelline—a coffee-derived methylated niacin organic acid—significantly lowered 15-minute OGTT glucose (−0.5 mmol/L, p=0.024) and"
    }
  ]
}
```