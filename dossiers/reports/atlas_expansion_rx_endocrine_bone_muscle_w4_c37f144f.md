<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx, endocrinologie, os, sarcopénie et modulateurs hormonaux (vague 4)

Huit génériques hors brevet proposés. Pour chacun, le résumé PubMed a été lu en entier (efetch) et le sujet et les chiffres cités ont été comparés à ce résumé. Les rationales ne promettent aucun bénéfice et ne donnent aucune dose personnelle (régimes cités = ceux des essais).

## Vérification d'absence
- Absents de la liste `existing_sample` de la tâche, de `backlog.json` et de `atlas.json` (qui ne contient que les fiches compléments), et non proposés dans les vagues Rx précédentes (liste fournie, plus les vagues w3 du même thème : risédronate, ibandronate, alendronate, acarbose, exémestane, létrozole, mégestrol, bromocriptine, spironolactone).
- Limite : la liste complète des 138 fiches Rx existantes n'était pas disponible, seulement l'échantillon de 30 et les noms des fiches déjà auditées localement (alendronate, anastrozole, raloxifène, tibolène, tériparatide, zolédronate, calcitriol, dapagliflozine, canagliflozine, sémaglutide, tirzépatide, metformine, etc., écartés). Un doublon avec une fiche Rx non visible reste possible.

## Candidats
- **Levothyroxine** (PMID 28402245) : TRUST (NEJM 2017): 737 adults aged 65 or older with persistent subclinical hypothyroidism, randomised to levothyroxine or placebo for 1 year; no difference in Hypothyroid Symptoms or Tiredness scores (between-group difference 0.0 and 0.4) and no excess of prespecified serious adverse events. Thyroid hormone replacement, a null result in this population.
- **Strontium ranelate** (PMID 18512789) : 5-year double-blind placebo-controlled trial in 5,091 postmenopausal women with osteoporosis (2 g/day): relative risk 0.85 for non-vertebral fracture, 0.57 for hip fracture (post hoc high-risk subset) and 0.76 for vertebral fracture versus placebo. Marketing has been restricted in some regions, so legal status should be checked before any card is written.
- **Sitagliptin** (PMID 26052984) : TECOS (NEJM 2015): 14,671 adults with type 2 diabetes and established cardiovascular disease, median 3.0 years; primary composite outcome HR 0.98 (95% CI 0.88-1.09) versus placebo, noninferior, with no difference in heart-failure hospitalisation. DPP-4 inhibitor with a neutral cardiovascular result.
- **Liraglutide** (PMID 27295427) : LEADER (NEJM 2016): 9,340 adults with type 2 diabetes at high cardiovascular risk, median 3.8 years; primary composite outcome 13.0% vs 14.9% (HR 0.87, 95% CI 0.78-0.97) and all-cause death 8.2% vs 9.6%; gastrointestinal events were the most common cause of discontinuation. GLP-1 receptor agonist, diabetic population.
- **Glimepiride** (PMID 31536101) : CAROLINA (JAMA 2019): 6,042 adults with type 2 diabetes and elevated cardiovascular risk, median follow-up 6.3 years; linagliptin was noninferior to glimepiride for the primary cardiovascular outcome (HR 0.98), 11.8% vs 12.0%. Glimepiride was the active comparator, so the trial informs its long-term cardiovascular safety rather than showing benefit.
- **Liothyronine** (PMID 17548749) : Double-blind placebo-controlled 8-week trial in 124 outpatients with major depression: sertraline plus liothyronine gave response rates of 70% vs 50% and remission 58% vs 38% versus sertraline plus placebo (both P = .02). Thyroid-hormone augmentation; short trial in adults not selected for older age.
- **Etidronate** (PMID 17323183) : Multicentre double-blind trial in 414 patients with established osteoporosis comparing cyclical etidronate (400 or 200 mg) with alfacalcidol over 48 weeks: lumbar spine BMD +3.4% and +2.4% versus -0.5% in the alfacalcidol group, with fewer new spinal compression fractures in the high-dose etidronate group. The comparator was alfacalcidol, not placebo.
- **Tamoxifen** (PMID 24487691) : BIG 1-98 bone sub-study (424 postmenopausal women): over 5 years of adjuvant therapy, letrozole increased bone mineral density loss compared with tamoxifen, which had the highest T-scores at 3 years. Selective oestrogen receptor modulator; evidence is a BMD sub-analysis in breast-cancer patients, not a fracture trial.

## Points d'attention
- Plusieurs candidats sont des essais de sécurité cardiovasculaire chez des diabétiques (sitagliptine, liraglutide, glimépiride) : population et critère indirects pour le vieillissement.
- Lévothyroxine et étidronate/tamoxifène : résultats nuls ou comparateurs actifs, à classer prudemment.
- Strontium ranélate : statut réglementaire restreint dans certaines régions, non vérifié ici.
- Non lu ou écarté : une recherche sur la pyridostigmine (mobilité du sujet âgé) n'a pas donné d'essai pertinent ; un PMID pamidronate (greffe osseuse locale) a été écarté comme hors sujet.

```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Levothyroxine",
   "pmid": "28402245",
   "rationale": "TRUST (NEJM 2017): 737 adults aged 65 or older with persistent subclinical hypothyroidism, randomised to levothyroxine or placebo for 1 year; no difference in Hypothyroid Symptoms or Tiredness scores (between-group difference 0.0 and 0.4) and no excess of prespecified serious adverse events. Thyroid hormone replacement, a null result in this population."
  },
  {
   "name": "Strontium ranelate",
   "pmid": "18512789",
   "rationale": "5-year double-blind placebo-controlled trial in 5,091 postmenopausal women with osteoporosis (2 g/day): relative risk 0.85 for non-vertebral fracture, 0.57 for hip fracture (post hoc high-risk subset) and 0.76 for vertebral fracture versus placebo. Marketing has been restricted in some regions, so legal status should be checked before any card is written."
  },
  {
   "name": "Sitagliptin",
   "pmid": "26052984",
   "rationale": "TECOS (NEJM 2015): 14,671 adults with type 2 diabetes and established cardiovascular disease, median 3.0 years; primary composite outcome HR 0.98 (95% CI 0.88-1.09) versus placebo, noninferior, with no difference in heart-failure hospitalisation. DPP-4 inhibitor with a neutral cardiovascular result."
  },
  {
   "name": "Liraglutide",
   "pmid": "27295427",
   "rationale": "LEADER (NEJM 2016): 9,340 adults with type 2 diabetes at high cardiovascular risk, median 3.8 years; primary composite outcome 13.0% vs 14.9% (HR 0.87, 95% CI 0.78-0.97) and all-cause death 8.2% vs 9.6%; gastrointestinal events were the most common cause of discontinuation. GLP-1 receptor agonist, diabetic population."
  },
  {
   "name": "Glimepiride",
   "pmid": "31536101",
   "rationale": "CAROLINA (JAMA 2019): 6,042 adults with type 2 diabetes and elevated cardiovascular risk, median follow-up 6.3 years; linagliptin was noninferior to glimepiride for the primary cardiovascular outcome (HR 0.98), 11.8% vs 12.0%. Glimepiride was the active comparator, so the trial informs its long-term cardiovascular safety rather than showing benefit."
  },
  {
   "name": "Liothyronine",
   "pmid": "17548749",
   "rationale": "Double-blind placebo-controlled 8-week trial in 124 outpatients with major depression: sertraline plus liothyronine gave response rates of 70% vs 50% and remission 58% vs 38% versus sertraline plus placebo (both P = .02). Thyroid-hormone augmentation; short trial in adults not selected for older age."
  },
  {
   "name": "Etidronate",
   "pmid": "17323183",
   "rationale": "Multicentre double-blind trial in 414 patients with established osteoporosis comparing cyclical etidronate (400 or 200 mg) with alfacalcidol over 48 weeks: lumbar spine BMD +3.4% and +2.4% versus -0.5% in the alfacalcidol group, with fewer new spinal compression fractures in the high-dose etidronate group. The comparator was alfacalcidol, not placebo."
  },
  {
   "name": "Tamoxifen",
   "pmid": "24487691",
   "rationale": "BIG 1-98 bone sub-study (424 postmenopausal women): over 5 years of adjuvant therapy, letrozole increased bone mineral density loss compared with tamoxifen, which had the highest T-scores at 3 years. Selective oestrogen receptor modulator; evidence is a BMD sub-analysis in breast-cancer patients, not a fracture trial."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.