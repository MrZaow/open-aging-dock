<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Atlas expansion OTC (wave 4): botanical adaptogens, medicinal mushrooms and herbal RCT candidates

## Method
Each candidate was checked by name and by name variants (genus, species, common name) against atlas.json, backlog.json and the existing_sample list of the task file; none was found. Each PMID was returned by a PubMed search and its title and abstract were then read through efetch. No PMID is cited from memory. None of the records read carried a retraction notice.

## Candidates
- **Moringa oleifera Leaf Powder** — PMID 35010932: Double-blind placebo-controlled RCT in 65 adults with prediabetes testing 2,400 mg/day of dried leaf powder for 12 weeks, with fasting glucose and HbA1c as outcomes. Not present in the atlas or backlog.
- **Lycium barbarum (Goji Berry) Lacto-Wolfberry Formulation** — PMID 21169874: Double-masked placebo-controlled RCT in 150 healthy adults aged 65-70 testing 13.7 g/day of a milk-based goji formulation for 90 days, with macular characteristics and plasma zeaxanthin as outcomes.
- **Antrodia cinnamomea Mycelium** — PMID 32657670: 6-month double-blind placebo-controlled RCT in 28 patients with non-alcoholic steatohepatitis testing 420 mg/day of mycelium, with liver and inflammatory markers assessed. Small sample size.
- **Phellinus linteus (Sanghuang) Extract** — PMID 36042633: CONSORT-reported randomized, double-blind, placebo-controlled trial of Phellinus linteus extract for immunity improvement (efficacy and safety). A medicinal mushroom extract distinct from the atlas mushrooms.
- **Magnolia officinalis + Phellodendron amurense Extract (Relora)** — PMID 18426577: Pilot double-blind placebo-controlled trial of a proprietary two-extract blend, 250 mg three times daily for 6 weeks, on stress, anxiety and salivary cortisol in healthy overweight premenopausal women. Small pilot and a fixed blend.
- **Jujube (Ziziphus jujuba) Dried Fruit** — PMID 35623863: Randomized controlled trial in 48 adults with type 2 diabetes comparing 30 g/day of dried jujube for 12 weeks with a control group, measuring glucose, lipids and inflammatory markers.
- **Rosemary Leaf (Rosmarinus officinalis) Oral Extract** — PMID 29389474: Double-blind randomized trial in 68 university students testing 500 mg rosemary twice daily for one month against placebo, on memory, anxiety, depression and sleep-quality questionnaires.
- **Cat's Claw (Uncaria tomentosa) Dry Extract** — PMID 22811748: Randomized clinical trial in stage II breast cancer patients on FAC chemotherapy testing 300 mg/day of dry extract added to chemotherapy versus chemotherapy alone, with blood counts and oxidative-stress markers as outcomes. Use alongside chemotherapy is a medical matter.

## Limits
- Only abstracts were read, not full texts. Most trials are small, single-site or pilot studies, and some are active-comparator or add-on designs.
- Several candidates are whole-plant powders or fixed blends rather than standardized extracts (moringa, jujube, Relora); product standardization would need to be defined before an atlas card is written.
- Uncaria tomentosa was studied alongside chemotherapy; a card would need a clear medical-supervision caution.
- A candidate with a trial in a clinical population (NASH, diabetes, cancer) does not show an effect in healthy ageing; the cards should say so.
- Searched but not retained: Astragalus, Panax notoginseng and Mucuna pruriens (only compound-formula or drug-like trials found, or levodopa-containing and therefore a drug issue), and Tinospora cordifolia (only a combination formulation found).

## Machine-readable block
```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Moringa oleifera Leaf Powder",
   "pmid": "35010932",
   "rationale": "Double-blind placebo-controlled RCT in 65 adults with prediabetes testing 2,400 mg/day of dried leaf powder for 12 weeks, with fasting glucose and HbA1c as outcomes. Not present in the atlas or backlog."
  },
  {
   "name": "Lycium barbarum (Goji Berry) Lacto-Wolfberry Formulation",
   "pmid": "21169874",
   "rationale": "Double-masked placebo-controlled RCT in 150 healthy adults aged 65-70 testing 13.7 g/day of a milk-based goji formulation for 90 days, with macular characteristics and plasma zeaxanthin as outcomes."
  },
  {
   "name": "Antrodia cinnamomea Mycelium",
   "pmid": "32657670",
   "rationale": "6-month double-blind placebo-controlled RCT in 28 patients with non-alcoholic steatohepatitis testing 420 mg/day of mycelium, with liver and inflammatory markers assessed. Small sample size."
  },
  {
   "name": "Phellinus linteus (Sanghuang) Extract",
   "pmid": "36042633",
   "rationale": "CONSORT-reported randomized, double-blind, placebo-controlled trial of Phellinus linteus extract for immunity improvement (efficacy and safety). A medicinal mushroom extract distinct from the atlas mushrooms."
  },
  {
   "name": "Magnolia officinalis + Phellodendron amurense Extract (Relora)",
   "pmid": "18426577",
   "rationale": "Pilot double-blind placebo-controlled trial of a proprietary two-extract blend, 250 mg three times daily for 6 weeks, on stress, anxiety and salivary cortisol in healthy overweight premenopausal women. Small pilot and a fixed blend."
  },
  {
   "name": "Jujube (Ziziphus jujuba) Dried Fruit",
   "pmid": "35623863",
   "rationale": "Randomized controlled trial in 48 adults with type 2 diabetes comparing 30 g/day of dried jujube for 12 weeks with a control group, measuring glucose, lipids and inflammatory markers."
  },
  {
   "name": "Rosemary Leaf (Rosmarinus officinalis) Oral Extract",
   "pmid": "29389474",
   "rationale": "Double-blind randomized trial in 68 university students testing 500 mg rosemary twice daily for one month against placebo, on memory, anxiety, depression and sleep-quality questionnaires."
  },
  {
   "name": "Cat's Claw (Uncaria tomentosa) Dry Extract",
   "pmid": "22811748",
   "rationale": "Randomized clinical trial in stage II breast cancer patients on FAC chemotherapy testing 300 mg/day of dry extract added to chemotherapy versus chemotherapy alone, with blood counts and oxidative-stress markers as outcomes. Use alongside chemotherapy is a medical matter."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.