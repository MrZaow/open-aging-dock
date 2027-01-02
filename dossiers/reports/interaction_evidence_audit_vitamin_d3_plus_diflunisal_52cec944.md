<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_diflunisal | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Assessment — Vitamin D3 + Diflunisal (OTC×Rx)

**Verdict:** `NEUTRAL` | **Severity:** `1/4` (no established direct clinical interaction at standard nutritional intakes)

Direct PubMed searches pairing diflunisal with vitamin D, cholecalciferol, calcifediol, calcitriol, or ergocalciferol returned **0 clinical or preclinical hits**. Likewise, standard pharmacology references and FDA prescribing information for diflunisal do not identify cholecalciferol as an interacting agent.

### 1. Pharmacokinetic Comparison

- **Metabolic pathways (minimal overlap):** Diflunisal (a difluorophenyl derivative of salicylic acid, not hydrolyzed to salicylic acid) undergoes hepatic phenolic and acyl glucuronidation (involving UGT2B7; evaluated across NSAIDs in human liver microsomes, PMID 17200831) and sulfate conjugation, with urinary elimination of conjugates (PMID 1606992, 1888623). Vitamin D3 (cholecalciferol) is activated via cytochrome P450 hydroxylases—hepatic **CYP2R1** (25-hydroxylation to 25(OH)D) and renal **CYP27B1** (1α-hydroxylation to 1,25(OH)2D)—and inactivated by **CYP24A1** (PMID 24529992). No shared primary CYP or UGT clearance bottleneck is documented.
- **Plasma protein binding:** Diflunisal is >99% bound to plasma proteins (0.089% unbound in healthy controls, rising to 0.147% in cirrhosis alongside ~38% lower unbound glucuronidation clearance, PMID 1606992). Circulating vitamin D metabolites bind primarily with high affinity to **vitamin D binding protein (DBP/GC)**, a dedicated member of the albuminoid family reabsorbed in the proximal tubule via megalin–cubilin (PMID 31998239). No clinically relevant displacement between diflunisal and vitamin D metabolites has been demonstrated.
- **Absorption:** No intestinal chelation, pH-dependent degradation, or lipid-malabsorption mechanism links diflunisal to cholecalciferol.

### 2. Pharmacodynamic & Indirect Class Considerations

While direct co-administration is benign in routine practice, diflunisal is a **prescription NSAID** with well-established gastrointestinal, cardiovascular, and prostaglandin-mediated renal risks (Szeto et al., 2020 consensus across 329 papers, PMID 31937550). Three indirect clinical contexts merit awareness:

1. **Chronic kidney disease (CKD) / renal impairment:** Phenolic glucuronide and sulfate conjugates of diflunisal accumulate in renal failure, and acyl glucuronide hydrolysis contributes to systemic diflunisal exposure (PMID 1888623). Impaired renal function also elevates NSAID nephrotoxicity risk (PMID 31937550) and alters renal vitamin D 1α-hydroxylation.
2. **Severe vitamin D toxicity (rare edge case):** Exogenous hypervitaminosis D (typically serum 25(OH)D > 150 ng/mL or 375 nmol/L) causes hypercalcemia, polyuria, vomiting, and dehydration (PMID 30294301), a hemodynamic state that could theoretically worsen NSAID-related renal vulnerability.
3. **Co-medications:** The Robien et al. (2013) systematic review of 109 human reports found no NSAID or salicylate signal, but documented hypercalcemia when **thiazide diuretics** are combined with calcium and vitamin D in older adults or those with impaired renal function or hyperparathyroidism (PMID 23307906).

### 3. Clinical Framing (Physician / Pharmacist Discussion Only)

This audit provides evidence synthesis only—not personal dosing advice. Patients prescribed diflunisal should review all OTC supplements (including vitamin D3 dose, calcium co-supplements, and hidden salicylate/NSAID products) with their prescribing physician or pharmacist. Routine dose separation is not supported by available evidence, whereas monitoring renal context and alerting a clinician to symptoms of hypercalcemia or kidney dysfunction (persistent nausea, polyuria, polydipsia, reduced urine output) reflects prudent NSAID stewardship.

### 4. Verified Evidence Limits

- **0 direct human trials** evaluating diflunisal + vitamin D3.
- All cited PMIDs (`23307906`, `24529992`, `31998239`, `1606992`, `1888623`, `17200831`, `31937550`, `30294301`) were verified live via NCBI PubMed `esummary.fcgi` / `efetch.fcgi` during this audit.
- Overall confidence: **Moderate** for absence of a clinically important direct interaction at standard nutritional doses; **Low** for extreme vitamin D dosing or complex polypharmacy due to lack of dedicated trial data.

```json
{
  "id": "vitamin_d3_plus_diflunisal",
  "pair_a": "Vitamin D3",
  "pair_b": "Diflunisal",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Diflunisal",
  "name_en": "Vitamin D3 + Diflunisal",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; voies métaboliques et protéines de transport distinctes",
  "subtitle_en": "No documented direct clinical interaction; distinct metabolic pathways and primary plasma carriers",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune étude clinique humaine ni notice officielle n'identifie d'interaction pharmacocinétique ou pharmacodynamique directe entre la vitamine D3 (cholécalciférol) et le diflunisal aux apports nutritionnels usuels. Le diflunisal étant un AINS sur ordonnance, toute prise conjointe mérite toutefois une validation simple auprès du médecin ou du pharmacien, surtout en cas d'insuffisance rénale, d'exposition prolongée ou de fortes doses de vitamine D.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no human clinical study or official drug label identifies a direct pharmacokinetic or pharmacodynamic interaction between vitamin D3 (cholecalciferol) and diflunisal at routine supplemental intakes. Because diflunisal is a prescription NSAID, concurrent use still warrants routine review with a physician or pharmacist, particularly in patients with chronic kidney disease, long-term therapy, or high-dose vitamin D regimens.",
  "mechanism_fr": "Les voies d'élimination ne se chevauchent pratiquement pas. Le diflunisal (dérivé salicylé non converti en acide salicylique) est métabolisé par glucuronoconjugaison phénolique et acylée (impliquant notamment UGT2B7) puis sulfoconjugaison, avant excrétion urinaire des conjugués (PMID 1606992, 1888623, 17200831). La vitamine D3 est activée par CYP2R1 (25-hydroxylation) puis CYP27B1 rénale (1α-hydroxylation) et catabolisée par CYP24A1 (PMID 24529992). Bien que le diflunisal soit lié à >99 % aux protéines plasmatiques (fraction libre 0,089 % chez les témoins sains, PMID 1606992), les métabolites de la vitamine D se fixent surtout avec haute affinité sur la DBP (protéine spécifique de la famille albuminoïde, PMID 31998239), sans déplacement cliniquement documenté. Aucun mécanisme de chélation intestinale n'est décrit.",
  "mechanism_en": "Clearance pathways show minimal overlap. Diflunisal (a difluorophenyl salicylic acid derivative not hydrolyzed to salicylic acid) undergoes direct hepatic phenolic and acyl glucuronidation (involving UGT2B7) plus sulfate conjugation, followed by urinary excretion of conjugates (PMID 1606992, 1888623, 17200831). Vitamin D3 relies on cytochrome P450 hydroxylases: hepatic CYP2R1 (25-hydroxylation), renal CYP27B1 (1α-hydroxylation), and CYP24A1 catabolism (PMID 24529992). Although diflunisal is >99% plasma protein bound (0.089% unbound in healthy controls, PMID 1606992), vitamin D metabolites bind primarily with high affinity to vitamin D binding protein (DBP/GC), a dedicated albuminoid carrier (PMID 31998239), with no established clinical displacement. No intestinal chelation or fat-malabsorption mechanism is known.",
  "clinical_evidence_fr": "Une recherche directe PubMed pour diflunisal + vitamine D / cholécalciférol / calcitriol ne retourne aucune étude clinique humaine. La revue systématique de référence de Robien et al. (2013, 109 études humaines) documente des interactions vitamine D avec l'atorvastatine et les diurétiques thiazidiques (hypercalcémie avec calcium + vitamine D chez les sujets âgés ou insuffisants rénaux), mais ne relève aucun signal impliquant le diflunisal ou les salicylés (PMID 23307906). Les bases pharmacologiques et la notice FDA du diflunisal ne listent aucune alerte avec le cholécalciférol. Seuls des risques indirects de classe existent : en cas d'intoxication vitaminique D sévère (25(OH)D > 150 ng/mL / 375 nmol/L), l'hypercalcémie, la polyurie et la déshydratation (PMID 30294301) pourraient aggraver la vulnérabilité rénale liée aux AINS (PMID 31937550).",
  "clinical_evidence_en": "Direct PubMed searches pairing diflunisal with vitamin D, cholecalciferol, calcifediol, or calcitriol yield zero human clinical studies. The systematic review by Robien et al. (2013, 109 human reports) identifies interactions involving atorvastatin and thiazide diuretics (hypercalcemia with combined calcium and vitamin D in elderly or renally impaired patients), but reports no signal for diflunisal or salicylates (PMID 23307906). Standard drug databases and FDA diflunisal labeling list no warning with cholecalciferol. Only indirect class-level caveats apply: in rare severe vitamin D toxicity (serum 25(OH)D > 150 ng/mL or 375 nmol/L), hypercalcemia, polyuria, and dehydration (PMID 30294301) could theoretically compound NSAID-associated renal risk (PMID 31937550).",
  "guidance_fr": "Échange à prévoir uniquement avec votre médecin ou pharmacien (aucune recommandation posologique personnelle) : aucun espacement horaire ni arrêt préventif de la vitamine D3 n'est habituellement signalé dans la littérature avec le diflunisal. Toutefois, comme le diflunisal est un AINS sur ordonnance exposant à des risques gastro-intestinaux, cardiovasculaires et rénaux (PMID 31937550) et que ses conjugués s'accumulent en cas d'insuffisance rénale (PMID 1888623), faites vérifier votre liste complète de traitements et compléments (notamment fortes doses de vitamine D, calcium, thiazidiques ou autres AINS cachés). Consultez rapidement en cas de soif intense, polyurie, nausées persistantes ou baisse du débit urinaire.",
  "guidance_en": "For discussion with your physician or pharmacist only (not personal dosing advice): published literature does not indicate routine dose separation or stopping standard vitamin D3 supplementation solely because diflunisal is prescribed. However, because diflunisal is a prescription NSAID carrying gastrointestinal, cardiovascular, and renal risks (PMID 31937550) and its glucuronide and sulfate conjugates can accumulate in renal impairment (PMID 1888623), review your full medication and supplement list—especially high-dose vitamin D, calcium, thiazide diuretics, or hidden OTC NSAIDs—with your clinician. Seek prompt medical advice for persistent nausea, excessive thirst, polyuria, or reduced urine output.",
  "pmids": [
    "23307906",
    "24529992",
    "31998239",
    "1606992",
    "1888623",
    "17200831",
    "31937550",
    "30294301"
  ],
  "refs": [
    {
      "label": "Robien et al. (2013) — Drug-vitamin D interactions: systematic review (Nutr Clin Pract)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Bikle (2014) — Vitamin D metabolism and clinical applications (Chem Biol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24529992/"
    },
    {
      "label": "Bouillon et al. (2019) — Vitamin D Binding Protein overview (Front Endocrinol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31998239/"
    },
    {
      "label": "Macdonald et al. (1992) — Diflunisal glucuronidation and protein binding (Eur J Clin Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1606992/"
    },
    {
      "label": "Dickinson et al. (1991) — Diflunisal conjugates in renal failure (Br J Clin Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1888623/"
    },
    {
      "label": "DailyMed — Diflunisal oral tablet prescribing information (NIH NLM)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?labeltype=all&query=diflunisal"
    }
  ]
}
```