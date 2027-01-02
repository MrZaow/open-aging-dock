<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_naftidrofuryl_dementia_cognitive_impairment | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Summary
No direct clinical trial or case report evaluates **Vitamin D3 (cholecalciferol)** plus **naftidrofuryl** (`0` direct PubMed records), and **no cognitive synergy is established**. Verdict: **CAUTION (Severity 2/4)** due to an indirect **calcium oxalate lithogenesis risk** rather than a proven pharmacokinetic interaction. Any combined use requires **physician or pharmacist review**.

### 1. Direct Evidence & Regulatory Context
- **Pair-specific literature:** PubMed returned `0` hits combining naftidrofuryl with vitamin D, cholecalciferol, calcifediol, ergocalciferol, or calcitriol.
- **Dementia efficacy:** A Cochrane review (Lu et al., 2011; PMID `22161372`; `9` RCTs, `n = 847`) reported **low-quality evidence** for naftidrofuryl across dementia subtypes (behavior/function −1.04 standardized points, `P = 0.003`, `I² = 54%`; mood −0.80, `P = 0.0006`; cognition −0.36, `P = 0.04`), **not confirmed by global clinical impression**.
- **Guidelines & status:** NICE TA223 (2011) recommends naftidrofuryl oxalate only for intermittent claudication in peripheral arterial disease, not dementia. In France, marketing of oral naftidrofuryl (*Praxilene* and generics) was discontinued in October 2020 after HAS re-evaluations, and cognitive indications were withdrawn.
- **Vitamin D3 in dementia:** A PRISMA systematic review (Gil Martínez et al., 2022; PMID `35268010`) judged vitamin D trial evidence **inconclusive** for cognitive outcomes.

### 2. Pharmacokinetics
- **CYP / esterase pathways:** Naftidrofuryl is cleared mainly by **esterase-mediated hydrolysis**, not major hepatic CYP enzymes. Active vitamin D shows bidirectional VDR-mediated interplay with CYP3A4 (Wang et al., 2013; PMID `22985909`), which does not predict a clinically relevant metabolic interaction with naftidrofuryl.
- **Renal impairment:** After a single `200 mg` oral tablet (Legallicier et al., 2005; PMID `16080275`), parent-drug PK did not differ significantly across healthy (`ClCr > 80 mL/min`) and uremic groups (`20–40` and `< 20 mL/min`). However, renal vulnerability remains central due to the **oxalate salt**.
- **Absorption:** No intestinal chelation or absorption conflict is documented.

### 3. Renal-Metabolic Safety Intersection
- **Naftidrofuryl oxalate:** Formulated as **naftidrofuryl hydrogen oxalate**, formally **contraindicated** in SmPCs for **hyperoxaluria or recurrent calcium-containing kidney stones**. Among `251` hospitalized geriatric patients without prior stones (mean age `81.6 ± 8.5` y), oral naftidrofuryl (`n = 49`; mean `485 ± 120 mg/24 h`) yielded **51% crystalluria** (mainly calcium oxalate monohydrate) versus **31.7%** (mainly calcium phosphate) in untreated elders (Moesch et al., 1995; PMID `8588533`). Recurrent calcium oxalate nephrolithiasis (Retornaz et al., 2000; PMID `10773762`) and acute renal failure with intratubular calcium oxalate crystals after IV `800 mg/day` (Le Meur et al., 1995; PMID `8559500`) are documented.
- **Vitamin D3 RCT meta-analysis:** Across `48` long-term RCTs (`n = 19,833`, `≥24 wk`; Malihi et al., 2016; PMID `27604776`), vitamin D increased **hypercalcemia** (`37` trials; RR `1.54`, 95% CI `1.09–2.18`, `P = 0.01`) and **hypercalciuria** (`14` trials; RR `1.64`, 95% CI `1.06–2.53`, `P = 0.03`), without raising **overall kidney stones** (`9` trials; RR `0.66`, 95% CI `0.41–1.09`, `P = 0.10`).
- **Additive caution:** Pairing exogenous oxalate loading with potential vitamin D3-induced hypercalciuria—especially in elderly patients facing dehydration risk, renal decline, or calcium co-supplementation—plausibly increases **calcium oxalate supersaturation**.

### 4. Physician / Pharmacist Discussion Points
- Confirm whether prescription naftidrofuryl remains indicated and review SmPC warnings (oxalate nephrolithiasis, rare liver injury, esophagitis risk without adequate water).
- Screen for hyperoxaluria, recurrent calcium stones, renal impairment, dehydration, serum calcium, and 25(OH)D status.
- Respect the adult vitamin D Tolerable Upper Intake Level (**100 µg / 4,000 IU per day**, EFSA 2023 & NIH ODS) unless supervised clinically, and maintain adequate daily hydration with each naftidrofuryl dose.

```json
{
  "id": "vitamin_d3_plus_naftidrofuryl_dementia_cognitive_impairment",
  "pair_a": "Vitamin D3",
  "pair_b": "Naftidrofuryl (Dementia & Cognitive Impairment)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Naftidrofuryl (démence et troubles cognitifs)",
  "name_en": "Vitamin D3 + Naftidrofuryl (Dementia & Cognitive Impairment)",
  "subtitle_fr": "Aucune interaction pharmacocinétique établie ; prudence lithiasique (oxalate de calcium) et absence de synergie cognitive prouvée.",
  "subtitle_en": "No established pharmacokinetic interaction; calcium oxalate stone caution and no proven cognitive synergy.",
  "verdict_fr": "Prudence modérée (aucune synergie démontrée). Aucune étude clinique directe n'évalue l'association vitamine D3 + naftidrofuryl dans la démence ou les troubles cognitifs. Un risque indirect additif d'oxalate de calcium urinaire existe toutefois : le sel d'oxalate du naftidrofuryl favorise la cristallurie oxalocalcique chez les sujets âgés, tandis que la vitamine D3 au long cours augmente le risque d'hypercalciurie et d'hypercalcémie. Cette combinaison relève exclusivement d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Mild-to-moderate caution (no proven synergy). No direct clinical study evaluates vitamin D3 plus naftidrofuryl in dementia or cognitive impairment. However, an indirect additive urinary calcium oxalate hazard is plausible: naftidrofuryl oxalate promotes calcium oxalate crystalluria in older adults, while long-term vitamin D3 supplementation increases hypercalciuria and hypercalcemia risk. Any combined use belongs strictly in a discussion with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le naftidrofuryl est surtout hydrolysé par des estérases plutôt que par les CYP hépatiques ; bien que la vitamine D active module CYP3A4 via le récepteur VDR, aucune interaction métabolique significative n'est attendue. Sur le plan pharmacodynamique, aucun effet cognitif synergique n'est démontré. Le mécanisme critique est rénal et métabolique : le naftidrofuryl est administré sous forme d'oxalate (contre-indiqué en cas d'hyperoxalurie ou de lithiases calciques récidivantes) et augmente la cristallurie d'oxalate de calcium monohydraté. La vitamine D3 accroît l'absorption intestinale du calcium et le risque d'hypercalciurie, ce qui peut majorer la sursaturation urinaire en oxalate de calcium en cas d'hydratation insuffisante, de fortes doses ou de co-supplémentation calcique.",
  "mechanism_en": "Pharmacokinetically, naftidrofuryl undergoes primarily esterase-mediated hydrolysis rather than major hepatic CYP clearance; although active vitamin D interacts with CYP3A4 via VDR, a clinically relevant metabolic interaction is unlikely. Pharmacodynamically, no cognitive synergy is established. The key mechanism is renal-metabolic: naftidrofuryl is formulated as an oxalate salt (contraindicated in hyperoxaluria or recurrent calcium stones) and increases calcium oxalate monohydrate crystalluria. Vitamin D3 enhances intestinal calcium absorption and raises hypercalciuria risk, which can heighten urinary calcium oxalate supersaturation—particularly with dehydration, high vitamin D3 intakes, or concomitant calcium supplementation.",
  "clinical_evidence_fr": "Recherche PubMed directe : 0 essai ou cas clinique sur la paire vitamine D3 + naftidrofuryl. Démence : la revue Cochrane (2011 ; 9 ECR, n=847) rapporte des preuves de faible qualité en faveur du naftidrofuryl, avec des effets globaux incohérents ; une revue systématique (2022) juge les essais de vitamine D non concluants sur la cognition. Sécurité rénale : chez 251 patients gériatriques hospitalisés sans antécédent de calcul, le naftidrofuryl oral s'associait à 51 % de cristallurie (majoritairement oxalate de calcium monohydraté) contre 31,7 % sans traitement ; des cas de lithiase récidivante et d'insuffisance rénale aiguë oxalique (IV) sont décrits. Côté vitamine D, une méta-analyse de 48 ECR (n=19 833, >=24 semaines) montre une hausse de l'hypercalcémie (RR 1,54) et de l'hypercalciurie (RR 1,64), sans excès global de calculs (9 ECR ; RR 0,66, IC95 % 0,41–1,09).",
  "clinical_evidence_en": "Direct PubMed search: 0 clinical trials or case reports on vitamin D3 plus naftidrofuryl. Dementia: a 2011 Cochrane review (9 RCTs, n=847) found low-quality evidence for naftidrofuryl with inconsistent global impression; a 2022 systematic review found vitamin D trial evidence inconclusive for cognition. Renal safety: among 251 hospitalized geriatric patients without prior stones, oral naftidrofuryl oxalate was linked to 51% crystalluria (chiefly calcium oxalate monohydrate) versus 31.7% in untreated controls; recurrent nephrolithiasis and IV oxalate-induced acute kidney injury have also been reported. For vitamin D, a meta-analysis of 48 long-term RCTs (n=19,833, >=24 weeks) found higher hypercalcemia (RR 1.54) and hypercalciuria (RR 1.64), without an overall kidney stone excess (9 RCTs; RR 0.66, 95% CI 0.41–1.09).",
  "guidance_fr": "Ne modifiez jamais le naftidrofuryl (médicament sur prescription, arrêt de commercialisation en France en octobre 2020 et non recommandé pour la démence par le NICE) ni une supplémentation en vitamine D sans avis du médecin ou du pharmacien. Si les deux agents sont envisagés chez un sujet âgé, le clinicien vérifiera les antécédents de calculs calciques ou d'hyperoxalurie (contre-indications du naftidrofuryl), la fonction rénale, la calcémie et le taux de 25(OH)D, ainsi que l'exposition au calcium et la limite supérieure tolérable de vitamine D (100 µg/j, soit 4 000 UI/j chez l'adulte selon l'EFSA et le NIH ODS). Les notices rappellent l'importance d'une hydratation suffisante à chaque prise de naftidrofuryl et au cours de la journée.",
  "guidance_en": "Do not start, stop, or adjust prescription naftidrofuryl (marketing discontinued in France in October 2020 and not recommended for dementia by NICE) or vitamin D3 supplements without physician or pharmacist review. If both are considered in an older adult, the clinician should screen for prior calcium kidney stones or hyperoxaluria (naftidrofuryl contraindications), renal function, serum calcium, and 25(OH)D status, and consider calcium co-supplementation alongside the adult vitamin D Tolerable Upper Intake Level (100 mcg / 4,000 IU per day per EFSA and NIH ODS). Regulatory labeling emphasizes adequate water intake with each naftidrofuryl dose and throughout the day to preserve diuresis.",
  "pmids": [
    "22161372",
    "8588533",
    "10773762",
    "8559500",
    "16080275",
    "22985909",
    "27604776",
    "35268010"
  ],
  "refs": [
    {
      "label": "PubMed 22161372 — Cochrane Review: Naftidrofuryl for dementia (2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22161372/"
    },
    {
      "label": "PubMed 8588533 — Moesch et al.: Calcium oxalate crystalluria in elderly patients (1995)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8588533/"
    },
    {
      "label": "PubMed 10773762 — Retornaz et al.: Naftidrofuryl-induced nephrolithiasis (2000)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10773762/"
    },
    {
      "label": "PubMed 27604776 — Malihi et al.: Vitamin D, hypercalciuria & stones meta-analysis (2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27604776/"
    },
    {
      "label": "PubMed 35268010 — Gil Martínez et al.: Vitamin supplementation and dementia (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268010/"
    },
    {
      "label": "NICE TA223 — Naftidrofuryl oxalate for intermittent claudication (2011)",
      "url": "https://www.nice.org.uk/guidance/ta223"
    }
  ]
}
```