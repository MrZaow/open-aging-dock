<!-- task_key=interaction_evidence_audit:calcium_plus_iron | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Calcium + Iron (`calcium_plus_iron`)

**Classification:** `CAUTION` | **Severity:** `2 / 4` (moderate, clinically manageable pharmacokinetic absorption interaction).

### 1. Verdict Summary
Calcium is the only dietary mineral consistently shown in human tracer studies to acutely inhibit intestinal absorption of **both nonheme and heme iron**. Real-world impact depends on dose, meal matrix, iron stores, and duration: single-meal and fasting studies demonstrate 38-60% acute reductions at sufficient calcium doses, whereas multi-day whole-diet studies and a 1-year RCT show homeostatic attenuation without reduced hemoglobin in iron-replete populations.

### 2. Mechanism (Intestinal Transport & Food Matrix)
- **Mucosal transfer / basolateral efflux:** Inhibition of both heme and nonheme iron in humans (PMID: 1984335) indicates an effect beyond luminal competition at DMT1. In human intestinal Caco-2 monolayers exposed to 100 µM CaCl2 (*in vitro*, PMID: 21462112), basolateral ferroportin (FPN) abundance fell at 1.5 h (increasing cellular iron retention and reducing efflux), followed by compensatory upregulation of DMT1 and FPN at 4 h.
- **Food-matrix & phytate effect:** Calcium added to bread dough before fermentation/baking halved phytate degradation even at 40 mg Ca per 80 g flour, indirectly impairing nonheme iron bioavailability (PMID: 1984335).
- **No CYP/P-gp or systemic toxicity:** The interaction is confined to enteral absorption; no hepatic CYP, P-gp, or systemic pharmacodynamic hazard occurs at standard nutritional intakes.

### 3. Human Clinical Evidence
- **Meta-analysis (PMID: 33758936, Abioye et al., 2021):** Pooled RCTs and crossover studies showed lower short-term iron absorption (WMD = -5.57%; 95% CI: -7.09 to -4.04) and an inverse dose-response with serum ferritin (P = 0.0004), but **no reduction in hemoglobin** (WMD = 1.22 g/L; 95% CI: 0.37-2.07). The authors noted heterogeneity, ferritin limitations, and prenatal adherence trade-offs.
- **Acute single-meal studies:**
  - *Hallberg et al., 1991 (PMID: 1984335, n = 126):* Dose-related inhibition up to 300 mg Ca; 300-600 mg Ca cut nonheme iron absorption by 50-60%. Giving 165 mg Ca (milk, cheese, or CaCl2) reduced nonheme absorption by 50-60% and significantly lowered heme iron absorption.
  - *Benkhedda et al., 2010 (PMID: 19860985, n = 13 women, marginal iron status):* 500 mg elemental Ca (as calcium carbonate) reduced single-meal nonheme iron absorption from 10.2% (2.2-40.6%) to 4.8% (0.7-18.9%), P = 0.0009, with marked inter-individual variability.
- **Fasting isolated supplements:**
  - *Gaitán et al., 2011 (PMID: 21795430, n = 54 nonpregnant women):* With 5 mg iron on an empty stomach, elemental Ca as CaCl2 at >=1,000 mg reduced ferrous sulfate (nonheme) absorption by 49.6%, and 800 mg Ca cut heme iron absorption by 37.7% (higher threshold without a meal matrix).
- **Duration of inhibition (spacing):**
  - *Gleerup et al., 1993 (PMID: 8156984, n = 21):* 340 mg Ca from milk and cheese at breakfast produced **no carry-over inhibition** of nonheme iron absorption from a meal eaten 2 or 4 h later.
- **Whole-diet & long-term RCT attenuation:**
  - *Reddy & Cook, 1997 (PMID: 9174478, n = 14):* Across 5-day complete diets varying Ca from 280 to 1,281 mg/d (basal 684 mg/d), geometric mean nonheme iron absorption was 5.01%, 4.71%, and 5.83% (no significant difference).
  - *Mølgaard et al., 2005 (PMID: 16002806, n = 113 girls, 1-yr double-blind RCT):* 500 mg Ca/d with the evening meal did not alter hemoglobin (136 vs 134 g/L, P = 0.31), ferritin (25.4 vs 26.1 µg/L, P = 0.73), or transferrin receptors (4.1 vs 4.4 mg/L, P = 0.12). Participants were not iron-deficient at baseline.

### 4. Clinical Guidance & Safety Framing
- There is no direct toxicity or contraindication to co-ingesting calcium and iron.
- For **prescribed/therapeutic iron** (iron-deficiency anemia, pregnancy, malabsorption) or separate high-dose supplements, spacing calcium and iron by at least 2 h aligns with Gleerup et al. (1993)—**to be discussed with a physician or pharmacist**, weighing potential adherence trade-offs.
- In healthy, iron-replete adults eating a varied diet, strict separation of dietary calcium and iron is generally unnecessary; any ferritin or hemoglobin monitoring should be clinician-guided.

```json
{
  "id": "calcium_plus_iron",
  "pair_a": "Calcium",
  "pair_b": "Iron",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Calcium + Fer",
  "name_en": "Calcium + Iron",
  "subtitle_fr": "Inhibition aiguë dose-dépendante de l'absorption du fer (héminique et non héminique), atténuée au long cours.",
  "subtitle_en": "Acute dose-dependent inhibition of heme and nonheme iron absorption, attenuated in long-term trials.",
  "verdict_fr": "Prudence modérée (niveau 2/4). Chez l'humain, le calcium est le seul minéral alimentaire capable d'inhiber de façon aiguë l'absorption du fer non héminique et héminique lors d'une prise simultanée. L'ampleur dépend de la dose, de la matrice alimentaire et des réserves martiales : une méta-analyse (2021) montre une baisse modeste de l'absorption aiguë et une association inverse avec la ferritine, mais aucune diminution de l'hémoglobine. Aucune toxicité ni contre-indication absolue n'est impliquée ; l'enjeu porte surtout sur la biodisponibilité du fer en cas de carence ou de traitement.",
  "verdict_en": "Moderate caution (severity 2/4). In human tracer studies, calcium is the only dietary mineral consistently shown to acutely inhibit both nonheme and heme iron absorption when taken concurrently. However, clinical impact depends on dose, meal matrix, and iron stores: a 2021 meta-analysis found a modest drop in short-term absorption and an inverse dose-response with serum ferritin, but no reduction in hemoglobin. There is no toxicity or absolute contraindication; the concern centers on maximizing iron bioavailability during deficiency or prescribed therapy.",
  "mechanism_fr": "L'inhibition touche le fer héminique comme non héminique, dépassant la simple compétition luminale au niveau du transporteur DMT1. Dans des monocouches intestinales humaines Caco-2 (in vitro), l'exposition au CaCl2 (100 µM) réduit l'abondance de la ferroportine basolatérale à 1,5 h — entraînant une rétention cellulaire transitoire et une baisse de l'efflux de fer — suivie d'une régulation compensatoire à la hausse de DMT1 et de la ferroportine à 4 h. En cuisine, le calcium ajouté à la pâte freine aussi la dégradation des phytates (dès 40 mg Ca/80 g de farine), majorant l'inhibition du fer non héminique. Aucune interaction CYP/P-gp ou toxicité systémique n'est attendue aux doses nutritionnelles.",
  "mechanism_en": "Because calcium reduces both heme and nonheme iron absorption in humans, the mechanism extends beyond luminal competition at DMT1. In human intestinal Caco-2 monolayers (in vitro evidence), 100 µM CaCl2 decreased basolateral ferroportin abundance at 1.5 h—causing transient cellular iron retention and reduced efflux—followed by compensatory upregulation of DMT1 and ferroportin at 4 h. In baked foods, calcium added to dough also impairs phytate degradation (even at 40 mg Ca per 80 g flour), indirectly hindering nonheme iron uptake. No hepatic CYP, P-gp, or systemic pharmacodynamic toxicity interaction occurs at standard nutritional doses.",
  "clinical_evidence_fr": "La méta-analyse d'Abioye et al. (2021) montre une baisse aiguë de l'absorption du fer (DMP = −5,57 % ; IC 95 % : −7,09 à −4,04) et une relation inverse avec la ferritine (P = 0,0004), sans baisse de l'hémoglobine (DMP = +1,22 g/L). En repas unique, 300–600 mg de Ca (ou 165 mg via lait, fromage ou CaCl2) réduisent l'absorption de 50–60 % (Hallberg 1991, n = 126). Chez 13 femmes aux réserves limites, 500 mg de Ca élémentaire (carbonate) l'abaissent de 10,2 % à 4,8 % (P = 0,0009 ; Benkhedda 2010). À jeun, ≥1 000 mg de Ca (CaCl2) réduisent le fer non héminique de 49,6 % et 800 mg de Ca le fer héminique de 37,7 % (Gaitán 2011, n = 54). Un écart de 2–4 h annule l'effet (Gleerup 1993, n = 21). Sur un régime complet (5 j, 280–1 281 mg Ca/j ; Reddy 1997) ou un ECR d'un an (500 mg Ca/j, n = 113 non carencées ; Mølgaard 2005), le statut martial ne change pas.",
  "clinical_evidence_en": "In Abioye et al. (2021), calcium lowered short-term iron absorption (WMD = −5.57%; 95% CI: −7.09 to −4.04) and showed an inverse dose-response with ferritin (P = 0.0004), without lowering hemoglobin (WMD = 1.22 g/L). Single-meal trials showed 50–60% drops with 300–600 mg Ca or 165 mg Ca from dairy/CaCl2 (Hallberg 1991, n = 126). In 13 women with marginal iron status, 500 mg elemental Ca (as carbonate) cut nonheme absorption from 10.2% to 4.8% (P = 0.0009; Benkhedda 2010). Fasting with 5 mg iron, ≥1,000 mg elemental Ca (CaCl2) cut nonheme absorption by 49.6% and 800 mg Ca cut heme by 37.7% (Gaitán 2011, n = 54). A 2–4 h gap abolished inhibition (Gleerup 1993, n = 21). Over 5-day complete diets (280–1,281 mg Ca/d; Reddy 1997) and a 1-year RCT in non-deficient girls (500 mg Ca/d, n = 113; Mølgaard 2005), iron status was unchanged.",
  "guidance_fr": "Ne modifiez jamais un traitement prescrit (fer thérapeutique, calcium ou supplémentation prénatale) sans avis médical ou pharmaceutique. En pratique, l'espacement d'au moins 2 heures entre compléments de fer et de calcium (ou repas très riches en produits laitiers) est cohérent avec les données humaines montrant l'absence d'effet résiduel à 2–4 h, en particulier en cas de carence martiale, d'anémie ou de grossesse. Toutefois, comme l'espacement peut réduire l'observance, le schéma exact doit être discuté avec le médecin ou le pharmacien. Chez l'adulte sain non carencé ayant une alimentation variée, dissocier strictement les aliments riches en calcium et en fer n'est généralement pas nécessaire.",
  "guidance_en": "Do not alter any prescribed regimen (therapeutic iron, calcium, or prenatal supplements) without discussing it with a physician or pharmacist. For separate calcium and iron supplements—particularly during iron deficiency, anemia, pregnancy, or malabsorption—separating doses by at least 2 hours aligns with human data showing no carry-over inhibition at 2–4 h. Because splitting schedules can impair adherence, ideal timing and any lab monitoring (ferritin, hemoglobin) should be individualized with a clinician or pharmacist rather than self-adjusted. For healthy, iron-replete adults eating a varied diet, strict separation of normal dietary calcium and iron is generally unnecessary.",
  "pmids": [
    "33758936",
    "1984335",
    "19860985",
    "21795430",
    "9174478",
    "16002806",
    "8156984",
    "21462112"
  ],
  "refs": [
    {
      "label": "Abioye AI et al. (2021) J Nutr — Meta-Analysis of Ca Intake & Iron Status",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33758936/"
    },
    {
      "label": "Hallberg L et al. (1991) Am J Clin Nutr — Ca Doses & Iron Absorption (n=126)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1984335/"
    },
    {
      "label": "Benkhedda K et al. (2010) Br J Nutr — Ca & Fe in Marginal Iron Status",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19860985/"
    },
    {
      "label": "Gaitán D et al. (2011) J Nutr — Fasting CaCl2 & Heme/Nonheme Fe (n=54)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21795430/"
    },
    {
      "label": "Mølgaard C et al. (2005) Am J Clin Nutr — 1-Year Ca RCT & Iron Status",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16002806/"
    },
    {
      "label": "Gleerup A et al. (1993) Eur J Clin Nutr — Duration of Ca Inhibition (2-4 h)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8156984/"
    }
  ]
}
```