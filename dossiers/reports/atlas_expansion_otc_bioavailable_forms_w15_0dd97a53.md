<!-- task_key=atlas_expansion:otc:bioavailable_forms:w15 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 15 Discovery Overview (`bioavailable_forms`, OTC)

All 12 candidates below target distinct bioavailable OTC delivery systems and standardized bioactive forms outside the provided `existing_sample` (685 existing slugs) and core staple categories. Every cited PMID was retrieved and checked live via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and batched `efetch.fcgi` XML abstracts) to confirm human study design, active intervention, and exact reported endpoints.

### Coverage Across Delivery-Form Classes

| Delivery / Form Class | Candidate | Primary PMID | Key Secondary Human PMID |
| :--- | :--- | :--- | :--- |
| Hybrid-hydrogel micellar scaffold | Fisetin-Galactomannan Hybrid-Hydrogel (FF-20) | 36304817 | — |
| Bioconverted microbial metabolite | Fermented Red Ginseng (Ginsenoside Compound K) | 36559300 | — |
| Cold-water LipiSperse dispersion | LipiSperse Palmitoylethanolamide (Levagen+) | 39910730 | — |
| Marine wax ester lipid | Calanus finmarchicus Wax Ester Omega-3 Oil | 27604086 | 35057577 |
| Organic boron-sugar chelate | Calcium Fructoborate (FruiteX-B) | 24940052 | 25433580 |
| Choline-stabilized mineral acid | Choline-Stabilized Orthosilicic Acid (ch-OSA) | 18547426 | 17960402 |
| Organic L-threonate mineral salt | Calcium L-Threonate | 23229796 | — |
| Pre-formed reduced isoflavone | Natural S-Equol (SE5-OH) | 19776178 | — |
| Whey-protein matrix entrapment | LactoLycopene (Whey-Entrapped Lycopene) | 11880563 | — |
| Fast-absorbing free-acid form | HMB Free Acid (β-Hydroxy-β-Methylbutyrate) | 29420925 | 23908318 |
| Standardized triterpenoid extract | Maslinic Acid (Olive Pomace Extract) | 37498159 | 41183972 |
| Solubility-enhanced mangiferin | Soluble Mango Leaf Extract (Zynamite S) | 40284006 | — |

### Corroborating Secondary Human Evidence

- **Calanus finmarchicus Oil (`PMID 35057577`, *Nutrients* 2022):** 12-week RCT in 43 obese adults (2 g/day vs paraffin oil) reduced fasting insulin (-2.9 mU/L, p<0.05), HOMA-IR (-0.9, p<0.05), and hepatic insulin resistance index (-1.06 × 10⁶, p<0.05).
- **Calcium Fructoborate (`PMID 25433580`, *Biol Trace Elem Res* 2015):** 30-day DB-RCT at 112 mg/day reduced CRP (-31.3%), IL-1β (-29.2%), MCP-1 (-31%), LDL (-9.8%), and triglycerides (-9.1%).
- **ch-OSA (`PMID 17960402`, *Arch Dermatol Res* 2007):** 9-month DB-RCT in 48 women (10 mg Si/day) increased hair cross-sectional area and attenuated loss of elasticity and break load vs placebo.
- **HMB Free Acid (`PMID 23908318`, *J Appl Physiol* 2013):** RCT in 40 resistance-trained men attenuated post-exercise circulating TNF-α and monocyte TNFR1 expression.
- **Maslinic Acid (`PMID 41183972`, *J Nutr Sci Vitaminol* 2025):** Full-marathon DB-RCT in 27 runners (22–26 analyzed) significantly lowered Day 1 subjective muscle soreness and systemic fatigue (p<0.017).

### Screened Out During Abstract Audit

Multi-ingredient formulations that confound attribution to a single delivery form were excluded: bergamot phytosome combined with artichoke extract (`PMID 35010984`), glucosyl hesperidin combined with caffeine (`PMID 26786000`), and dihydromyricetin combined with vitamins C/E and choline (`PMID 41612982`). Standalone monoglucosyl hesperidin (`PMID 42270667`, null full cohort, subgroup-only effect) and adjunctive tetrahydrocurcumin (`PMID 41432971`, null total HAMD-17 vs escitalopram) were deferred in favor of stronger primary endpoints. LactoLycopene cites its *J Nutr* 2002 PK RCT (`PMID 11880563`) rather than `PMID 30258622`, where a comparator lycosome formulation outperformed low-dose LactoLycopene in CVD patients.

### Key Limitations

Several PK trials are small single-dose studies (`n=12–18`) without long-term aging endpoints; downstream OpenAgingLab evidence grading should distinguish bioavailability gains from hard clinical outcomes.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Fisetin-Galactomannan Hybrid-Hydrogel (FF-20)",
      "pmid": "36304817",
      "rationale": "Encapsulating fisetin micelles in a fenugreek galactomannan hydrogel scaffold produced 26.9-fold higher plasma AUC0–12h (341.4 vs 12.67) and >23-fold higher Cmax (238.2 vs 9.97 ng/mL) vs unformulated fisetin in a double-blind crossover PK"
    },
    {
      "name": "Fermented Red Ginseng (Ginsenoside Compound K)",
      "pmid": "36559300",
      "rationale": "Fermentation converts parent ginsenosides into deglycosylated downstream metabolites; in a randomized crossover PK study of 16 healthy men (6 g dose), Compound K showed 69.23-fold higher Cmax and 74.53-fold higher AUClast vs non-fermented"
    },
    {
      "name": "LipiSperse Palmitoylethanolamide (Levagen+)",
      "pmid": "39910730",
      "rationale": "This cold-water-dispersible LipiSperse-engineered form of PEA significantly reduced acute menstrual pain scores vs placebo at 1 h (p=0.045), 1.5 h (p=0.009), 2 h (p=0.015), and 2.5 h (p=0.039) post-dose in a 300 mg randomized double-blind"
    },
    {
      "name": "Calanus finmarchicus Wax Ester Omega-3 Oil",
      "pmid": "27604086",
      "rationale": "Copepod-derived marine oil delivers >86% of fatty acids as wax esters rather than triglycerides, phospholipids, or ethyl esters. In an 18-adult randomized crossover PK study, 4 g Calanus oil yielded significantly higher plasma EPA"
    },
    {
      "name": "Calcium Fructoborate (FruiteX-B)",
      "pmid": "24940052",
      "rationale": "A bioavailable boron-fructose carbohydrate complex tested in a 14-day double-blind RCT (n=60 adults with knee discomfort, 110 mg twice daily). Calcium fructoborate significantly improved MPQ (-8.9, p<0.0001) and WOMAC (-13.73, p<0.0001)"
    },
    {
      "name": "Choline-Stabilized Orthosilicic Acid (ch-OSA)",
      "pmid": "18547426",
      "rationale": "Choline stabilizes monomeric orthosilicic acid (Si(OH)₄) against polymerization to preserve oral silicon bioavailability. In a 12-month double-blind RCT of 184 osteopenic women (136 completers) taking calcium/vitamin D3, 6 and 12 mg Si/day"
    },
    {
      "name": "Calcium L-Threonate",
      "pmid": "23229796",
      "rationale": "Distinct from magnesium L-threonate, this organic L-threonate calcium salt was evaluated with dual stable isotopes (⁴⁴Ca oral / ⁴²Ca IV) in 14 healthy adults (300 mg tablet)."
    },
    {
      "name": "Natural S-Equol (SE5-OH)",
      "pmid": "19776178",
      "rationale": "Fermented directly from soy germ isoflavones via Lactococcus garvieae, pre-formed S-(-)equol bypasses inter-individual equol-producer variability. A randomized crossover PK trial in 12 healthy postmenopausal women (10 and 30 mg single"
    },
    {
      "name": "LactoLycopene (Whey-Entrapped Lycopene)",
      "pmid": "11880563",
      "rationale": "Whey-protein entrapment produces a food-grade lycopene delivery matrix with bioavailability matching processed tomato paste. In an 8-week RCT of 33 healthy adults (25 mg/day), plasma lycopene rose by 0.58 ± 0.13 μmol/L vs 0.47 ± 0.07"
    },
    {
      "name": "HMB Free Acid (β-Hydroxy-β-Methylbutyrate)",
      "pmid": "29420925",
      "rationale": "A distinct free-acid form of HMB rather than the conventional calcium salt, tested as a single 3 g pre-exercise dose in a double-blind RCT of 23 trained males. Work capacity returned to baseline within 24 h in the HMB-FA group, whereas"
    },
    {
      "name": "Maslinic Acid (Olive Pomace Extract)",
      "pmid": "37498159",
      "rationale": "A standardized olive-derived pentacyclic triterpenoid extract (60 mg/day maslinic acid) evaluated in a 7-day randomized double-blind crossover trial of 12 athletes. Supplementation significantly reduced perceptual fatigue and muscle"
    },
    {
      "name": "Soluble Mango Leaf Extract (Zynamite S)",
      "pmid": "40284006",
      "rationale": "A solubility-enhanced Mangifera indica leaf extract standardized for mangiferin, tested at low single doses (100 and 150 mg) in a double-blind crossover RCT of 119 adults."
    }
  ]
}
```