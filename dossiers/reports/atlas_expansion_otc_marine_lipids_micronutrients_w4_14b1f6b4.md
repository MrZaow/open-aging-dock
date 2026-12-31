<!-- task_key=atlas_expansion:otc:marine_lipids_micronutrients:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion OTC — marine/omega-3 fractions, fat-soluble vitamins, trace minerals, sterols (vague 4)

## Méthode
Candidats recherchés par esearch PubMed (essais randomisés chez l'humain), titres via esummary, résumés lus via efetch. Chaque candidat a été comparé à atlas.json, backlog.json et à la liste existing_sample (y compris les variantes de nom) : aucun n'y figure. Déjà présents et donc écartés : krill, calanus, MAG oméga-3, moule aux orles verts, plasmalogènes, SPM, fucoxanthine, astaxanthine, vitamine K2 (MK-7 et MK-4), delta-tocotriénol, stanols, gamma-oryzanol, lutéine/zéaxanthine, sélénium, zinc, chrome, bore, iode, cuivre. Le protéoglycane de cartilage nasal de saumon a été écarté faute d'essai humain trouvé (les résultats étaient précliniques).

## Candidats
- **Calcifediol (25-hydroxyvitamin D3)** — PMID 40205202: Three-arm double-blind RCT (n=152 postmenopausal women with osteopenia/osteoporosis) comparing 20 µg/day calcifediol, 3200 IU/day vitamin D3 and placebo on lower-extremity function over 6 months; calcifediol showed no greater benefit than D3 or placebo.
- **Algal Oil DHA (Schizochytrium-type microalgal DHA)** — PMID 36014916: RCT in 160 lactating women in China: 200 mg/day DHA from algal oil for 8 weeks gave higher breast-milk DHA than placebo (10.07 vs 7.57 mg/100 mL). Marine-free, vegan DHA source.
- **Policosanol (sugar cane wax alcohols)** — PMID 30841655: Double-blind placebo-controlled RCT in 84 prehypertensive Korean adults: 10 or 20 mg/day for 12 weeks was associated with lower LDL-C and, at 20 mg, lower systolic blood pressure than placebo; short trial, other trials give mixed results.
- **Lycopene (oral supplement)** — PMID 24911964: Double-blind RCT: 7 mg/day lycopene for 2 months in 36 statin-treated CVD patients and 36 healthy volunteers; forearm endothelium-dependent vasodilatation improved in patients (+53% vs placebo) but not in healthy volunteers, with no change in blood pressure or lipids.
- **Sea Buckthorn Oil (Hippophae rhamnoides, oral)** — PMID 20554904: Double-blind RCT in 100 adults with dry eye: 2 g/day sea buckthorn oil for 3 months attenuated the rise in tear osmolarity versus placebo (ITT P=0.04); symptom effects on redness/burning were borderline.
- **Vitamin K1 (Phylloquinone)** — PMID 17243866: Two-year double-blind RCT in 244 healthy Scottish women aged 60+: 200 µg/day vitamin K1, alone or with vitamin D3 plus calcium; only the combination was associated with a modest BMD/BMC increase at the ultradistal radius, not at hip sites.
- **beta-Cryptoxanthin (citrus carotenoid)** — PMID 37242207: Double-blind placebo-controlled trial in 90 healthy women: 3 or 6 mg/day for 8 weeks was safe and well tolerated and raised plasma beta-cryptoxanthin dose-dependently (9.0 vs 0.4 µmol/L at 6 mg vs placebo), with no effect on other carotenoids or metabolic parameters.
- **Alpha-Linolenic Acid (ALA-rich oil supplement)** — PMID 33097936: Randomized double-blind crossover trial in healthy young adults: ~4 g/day ALA doubled plasma ALA but did not change ALA oxylipins after 28 days, whereas DHA tripled DHA and its oxylipins; documents the limited marine-lipid-like effect of ALA.
- **n-3 Docosapentaenoic Acid (n-3 DPA, purified)** — PMID 23433939: Double-blind crossover study in healthy women: meals with pure DPA versus EPA or olive oil; postprandial chylomicronemia was lower after DPA, and DPA showed very limited conversion to DHA or EPA. Mechanistic, small, short-term study.
- **Palmitoleic Acid (omega-7) Concentrated Oil** — PMID 40456315: Double-blind placebo-controlled RCT in 123 adults with hs-CRP of 2 mg/L or more: 500 or 1000 mg/day marine-source cis-palmitoleic acid for 12 weeks, primary endpoint hs-CRP.
- **Echium Oil (stearidonic acid, plant-based n-3)** — PMID 24553695: Randomized controlled study (n=80 plus 19 with metabolic syndrome): 17 g/day echium oil (2 g SDA) for 8 weeks raised plasma EPA and DPA but lowered DHA, with efficacy about 25% (EPA) and 50% (DPA) below fish oil.

## Limites
Seuls les résumés PubMed ont été lus. Plusieurs études sont petites, courtes ou mécanistiques (n-3 DPA, ALA, cryptoxanthine). Le calcifediol et le policosanol ont des résultats mitigés ; aucun bénéfice n'est affirmé ici.

```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Calcifediol (25-hydroxyvitamin D3)",
   "pmid": "40205202",
   "rationale": "Three-arm double-blind RCT (n=152 postmenopausal women with osteopenia/osteoporosis) comparing 20 µg/day calcifediol, 3200 IU/day vitamin D3 and placebo on lower-extremity function over 6 months; calcifediol showed no greater benefit than D3 or placebo."
  },
  {
   "name": "Algal Oil DHA (Schizochytrium-type microalgal DHA)",
   "pmid": "36014916",
   "rationale": "RCT in 160 lactating women in China: 200 mg/day DHA from algal oil for 8 weeks gave higher breast-milk DHA than placebo (10.07 vs 7.57 mg/100 mL). Marine-free, vegan DHA source."
  },
  {
   "name": "Policosanol (sugar cane wax alcohols)",
   "pmid": "30841655",
   "rationale": "Double-blind placebo-controlled RCT in 84 prehypertensive Korean adults: 10 or 20 mg/day for 12 weeks was associated with lower LDL-C and, at 20 mg, lower systolic blood pressure than placebo; short trial, other trials give mixed results."
  },
  {
   "name": "Lycopene (oral supplement)",
   "pmid": "24911964",
   "rationale": "Double-blind RCT: 7 mg/day lycopene for 2 months in 36 statin-treated CVD patients and 36 healthy volunteers; forearm endothelium-dependent vasodilatation improved in patients (+53% vs placebo) but not in healthy volunteers, with no change in blood pressure or lipids."
  },
  {
   "name": "Sea Buckthorn Oil (Hippophae rhamnoides, oral)",
   "pmid": "20554904",
   "rationale": "Double-blind RCT in 100 adults with dry eye: 2 g/day sea buckthorn oil for 3 months attenuated the rise in tear osmolarity versus placebo (ITT P=0.04); symptom effects on redness/burning were borderline."
  },
  {
   "name": "Vitamin K1 (Phylloquinone)",
   "pmid": "17243866",
   "rationale": "Two-year double-blind RCT in 244 healthy Scottish women aged 60+: 200 µg/day vitamin K1, alone or with vitamin D3 plus calcium; only the combination was associated with a modest BMD/BMC increase at the ultradistal radius, not at hip sites."
  },
  {
   "name": "beta-Cryptoxanthin (citrus carotenoid)",
   "pmid": "37242207",
   "rationale": "Double-blind placebo-controlled trial in 90 healthy women: 3 or 6 mg/day for 8 weeks was safe and well tolerated and raised plasma beta-cryptoxanthin dose-dependently (9.0 vs 0.4 µmol/L at 6 mg vs placebo), with no effect on other carotenoids or metabolic parameters."
  },
  {
   "name": "Alpha-Linolenic Acid (ALA-rich oil supplement)",
   "pmid": "33097936",
   "rationale": "Randomized double-blind crossover trial in healthy young adults: ~4 g/day ALA doubled plasma ALA but did not change ALA oxylipins after 28 days, whereas DHA tripled DHA and its oxylipins; documents the limited marine-lipid-like effect of ALA."
  },
  {
   "name": "n-3 Docosapentaenoic Acid (n-3 DPA, purified)",
   "pmid": "23433939",
   "rationale": "Double-blind crossover study in healthy women: meals with pure DPA versus EPA or olive oil; postprandial chylomicronemia was lower after DPA, and DPA showed very limited conversion to DHA or EPA. Mechanistic, small, short-term study."
  },
  {
   "name": "Palmitoleic Acid (omega-7) Concentrated Oil",
   "pmid": "40456315",
   "rationale": "Double-blind placebo-controlled RCT in 123 adults with hs-CRP of 2 mg/L or more: 500 or 1000 mg/day marine-source cis-palmitoleic acid for 12 weeks, primary endpoint hs-CRP."
  },
  {
   "name": "Echium Oil (stearidonic acid, plant-based n-3)",
   "pmid": "24553695",
   "rationale": "Randomized controlled study (n=80 plus 19 with metabolic syndrome): 17 g/day echium oil (2 g SDA) for 8 weeks raised plasma EPA and DPA but lowered DHA, with efficacy about 25% (EPA) and 50% (DPA) below fish oil."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
