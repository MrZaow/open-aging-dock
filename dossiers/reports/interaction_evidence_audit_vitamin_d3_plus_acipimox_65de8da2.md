<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_acipimox | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Vitamin D3 (Cholecalciferol) + Acipimox

**Verdict:** `NEUTRAL` | **Severity:** `1/4` (No known interaction; absence of direct co-administration trials)

### 1. Executive Summary
A targeted PubMed search returned **zero** human clinical studies or case reports directly evaluating the combination of vitamin D3 (cholecalciferol) and acipimox. Mechanistic and regulatory pharmacology indicate **no expected pharmacokinetic or direct pharmacodynamic interaction**, because the two agents rely on non-overlapping metabolic, binding, and elimination pathways. However, because acipimox is a **prescription (Rx) drug**, all clinical decisions should be discussed with a physician or pharmacist—particularly in patients with impaired kidney function or multiple lipid-lowering medications.

### 2. Pharmacokinetic & Metabolic Assessment
- **Acipimox:** A synthetic nicotinic acid (niacin) derivative acting as an agonist at the hydroxycarboxylic acid receptor 2 (HCA2/GPR109A) to inhibit adipose tissue lipolysis (PMID 30726969; PMID 38431681). In human pharmacokinetic studies, oral acipimox is rapidly and nearly completely absorbed, unaffected negatively by food, linearly dose-proportional, with a half-life of ~2 hours and **~90% recovered unchanged in the urine within 24 hours** (PMID 7028536). Hepatic CYP450 biotransformation and plasma protein binding are negligible, consistent with low drug–drug interaction liability (e.g., no kinetic interaction with digoxin in elderly volunteers, PMID 1358150).
- **Vitamin D3 (Cholecalciferol):** A fat-soluble secosteroid metabolized sequentially by hepatic **CYP2R1** (major 25-hydroxylase) to 25-hydroxyvitamin D [25(OH)D], activated mainly by renal **CYP27B1** to 1,25-dihydroxyvitamin D [1,25(OH)2D], and catabolized by **CYP24A1**, acting genomically via VDR/RXR complexes (PMID 26681795; PMID 24529992).
- **Interaction Potential:** Unlike bile acid sequestrants (e.g., cholestyramine) or lipase inhibitors that interfere with intestinal fat/vitamin absorption, acipimox works systemically on adipose receptors. No shared CYP enzyme, transporter conflict, protein-binding displacement, or chemical chelation is established between acipimox and cholecalciferol.

### 3. Pharmacodynamic & Clinical Evidence
- **Direct pair data:** None (`0` PubMed hits for `acipimox` combined with `vitamin D` / `cholecalciferol` / `calcitriol`).
- **Acipimox efficacy/safety context:** In a randomized double-blind trial of 52 patients with Fredrickson type IIb or IV hyperlipidaemia, acipimox 250 mg three times daily reduced mean plasma triglycerides by 0.74 mmol/L versus placebo (1.0 mmol/L if baseline triglycerides >3 mmol/L) and was well tolerated (PMID 3803417). GPR109A activation also mediates cutaneous flushing/vasodilation (PMID 38431681). Regulatory labeling flags renal impairment precautions (contraindicated in severe renal impairment due to unchanged renal clearance) and caution for myopathy/rhabdomyolysis when combined with statins or fibrates.
- **Vitamin D3 lipid context (why not `SYNERGY`):** A systematic review and meta-analysis of 41 RCTs (n = 3,434) reported small standardized mean differences favoring vitamin D over placebo for total cholesterol (−0.17; 95% CI −0.28 to −0.06), LDL cholesterol (−0.12; 95% CI −0.23 to −0.01), and triglycerides (−0.12; 95% CI −0.25 to 0.01; −0.15 [−0.24 to −0.06] after removing one outlier trial), with stronger effects in participants with baseline vitamin D deficiency (PMID 31407792). Without co-administration trials, classifying vitamin D3 + acipimox as synergistic would overstate the evidence.

### 4. Practical Guidance (Physician/Pharmacist Discussion Only)
- **No known timing conflict:** Food does not impair acipimox bioavailability (PMID 7028536), and fat-soluble cholecalciferol is typically taken with food; no spacing requirement is documented.
- **Contextual clinical checks:** Discuss **renal function** with the prescriber (since impaired kidney function causes acipimox accumulation and alters renal CYP27B1 activation of vitamin D), **serum 25(OH)D and calcium** when supplementing, and any **concomitant statins or fibrates** (to monitor unexplained muscle symptoms without confounding from severe vitamin D deficiency).
- Never initiate, adjust, or stop prescription acipimox without guidance from a qualified physician or pharmacist.

### 5. Verified Sources
All cited PMIDs were verified live via NCBI PubMed `esummary.fcgi`: `7028536`, `1358150`, `3803417`, `30726969`, `38431681`, `26681795`, `24529992`, `31407792`.

```json
{
  "id": "vitamin_d3_plus_acipimox",
  "pair_a": "Vitamin D3",
  "pair_b": "Acipimox",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Acipimox",
  "name_en": "Vitamin D3 + Acipimox",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique connue ; voies d'élimination distinctes, données cliniques combinées absentes.",
  "subtitle_en": "No known pharmacokinetic or pharmacodynamic interaction; distinct elimination pathways, no direct co-administration trials.",
  "verdict_fr": "Classification : NEUTRE (sévérité 1/4). À ce jour, aucune étude clinique humaine ni donnée de pharmacovigilance ne met en évidence d'interaction directe entre la vitamine D3 (cholécalciférol) et l'acipimox. Les deux molécules empruntent des voies métaboliques et d'élimination totalement distinctes, rendant un conflit pharmacocinétique peu probable. Faute d'essai évaluant spécifiquement l'association, aucune synergie thérapeutique prouvée ne peut non plus être revendiquée. Comme l'acipimox est un médicament de prescription, l'intérêt et la sécurité de cette association doivent être confirmés avec un médecin ou un pharmacien.",
  "verdict_en": "Classification: NEUTRAL (severity 1/4). To date, no human clinical study or pharmacovigilance signal demonstrates a direct interaction between vitamin D3 (cholecalciferol) and acipimox. The two compounds follow largely independent metabolic and clearance pathways, making a clinically relevant pharmacokinetic conflict unlikely. Because no trial has specifically evaluated their co-administration, no proven therapeutic synergy can be claimed either. As acipimox is a prescription lipid-lowering medication, suitability and monitoring should be confirmed with a physician or pharmacist.",
  "mechanism_fr": "L'acipimox (dérivé de l'acide nicotinique, agoniste du récepteur HCA2/GPR109A) inhibe la lipolyse adipocytaire, réduit les acides gras libres et les triglycérides, et provoque une vasodilatation cutanée (bouffées vasomotrices). Sur le plan pharmacocinétique, il est presque entièrement absorbé par voie orale, peu lié aux protéines plasmatiques, quasiment non métabolisé par le foie (absence d'implication notable des CYP450) et excrété inchangé à environ 90 % dans les urines en 24 h (demi-vie ~2 h). À l'inverse, la vitamine D3 est hydroxylée par le CYP2R1 en 25(OH)D, activée par le CYP27B1 rénal en 1,25(OH)2D et catabolisée par le CYP24A1, puis agit via le récepteur nucléaire VDR/RXR. Aucun chevauchement enzymatique CYP, chélation ni interférence directe avec l'absorption micellaire du cholécalciférol n'est documenté.",
  "mechanism_en": "Acipimox (a nicotinic acid derivative and HCA2/GPR109A receptor agonist) suppresses adipose lipolysis to lower free fatty acids and triglycerides, while receptor activation also underlies cutaneous flushing. Pharmacokinetically, acipimox shows rapid and nearly complete oral absorption, negligible plasma protein binding, minimal hepatic CYP450 metabolism, and ~90% urinary recovery as unchanged drug within 24 hours (half-life ~2 h). In contrast, cholecalciferol is hydroxylated mainly by hepatic CYP2R1 to 25(OH)D, activated by renal CYP27B1 to 1,25(OH)2D, and inactivated by CYP24A1, signaling through nuclear VDR/RXR complexes. No shared CYP enzyme, chelation mechanism, protein-binding displacement, or luminal disruption of fat-soluble vitamin absorption (unlike bile acid resins) is documented.",
  "clinical_evidence_fr": "Aucune publication PubMed n'évalue directement l'association vitamine D3 + acipimox chez l'humain (0 résultat identifié). Les preuves reposent donc sur la pharmacologie séparée des deux agents : l'essai pharmacocinétique de référence montre une excrétion urinaire inchangée d'environ 90 % pour l'acipimox sans altération de biodisponibilité par l'alimentation (PMID 7028536), et une étude croisée chez l'humain n'a retrouvé aucune interaction cinétique avec la digoxine (PMID 1358150). Dans l'hypertriglycéridémie (types IIb/IV), l'acipimox (250 mg 3x/j) a réduit les triglycérides de 0,74 mmol/L vs placebo (PMID 3803417). Côté vitamine D, une méta-analyse de 41 ECR (n = 3 434) rapporte un effet modeste sur le cholestérol total (DMS −0,17) et les triglycérides (DMS −0,12 ; −0,15 après retrait d'un essai atypique), surtout en cas de carence initiale (PMID 31407792), insuffisant pour conclure à une synergie.",
  "clinical_evidence_en": "Direct human clinical evidence evaluating vitamin D3 combined with acipimox is absent (0 PubMed hits across targeted and broad searches). Assessment therefore relies on separate pharmacology: in healthy volunteers, ~90% of oral acipimox was recovered unchanged in urine within 24 h with a ~2 h half-life and no adverse food effect on bioavailability (PMID 7028536); in elderly patients, acipimox did not alter digoxin or acipimox renal kinetics (PMID 1358150). Clinically, acipimox reduced plasma triglycerides by 0.74 mmol/L versus placebo in type IIb/IV hyperlipidaemia (PMID 3803417). Separately, a meta-analysis of 41 RCTs (n = 3,434) found small reductions in total cholesterol (SMD −0.17) and triglycerides (SMD −0.12; −0.15 excluding one outlier) with vitamin D supplementation, most notable in baseline deficiency (PMID 31407792)—insufficient to claim clinical synergy with acipimox.",
  "guidance_fr": "Information éducative uniquement — toute décision concernant l'acipimox (médicament sur ordonnance) doit être discutée avec un médecin ou un pharmacien. Sur le plan pratique, la prise simultanée n'impose pas d'espacement connu ; l'alimentation ne diminue pas la biodisponibilité de l'acipimox, et la vitamine D3 est classiquement mieux absorbée au cours d'un repas. Les points de vigilance à évoquer avec le prescripteur concernent surtout le terrain : la fonction rénale (l'acipimox étant éliminé inchangé par le rein, contre-indiqué en insuffisance rénale sévère, et la maladie rénale chronique modifiant l'activation de la vitamine D), la calcémie en cas de supplémentation importante, et l'existence de co-prescriptions hypolipémiantes (statines ou fibrates) pouvant majorer les symptômes musculaires. Ne modifiez ni n'interrompez jamais un traitement prescrit sans avis médical.",
  "guidance_en": "Educational context only—any decision regarding acipimox (a prescription medicine) requires physician or pharmacist review rather than self-directed dosing. No dose separation is established; food does not impair acipimox absorption and cholecalciferol is typically better absorbed with a meal. Key topics to discuss with the prescribing clinician involve patient context rather than direct antagonism: kidney function (acipimox is cleared unchanged renally and contraindicated in severe renal impairment, while chronic kidney disease alters vitamin D activation), calcium status if high-dose vitamin D supplements are considered, and concurrent lipid-lowering drugs (such as statins or fibrates) that increase muscle-symptom risk. Never start, alter, or discontinue prescription therapy without medical guidance.",
  "pmids": [
    "7028536",
    "1358150",
    "3803417",
    "30726969",
    "38431681",
    "26681795",
    "24529992",
    "31407792"
  ],
  "refs": [
    {
      "label": "PubMed — Musatti et al., 1981 (Acipimox human PK, PMID 7028536)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7028536/"
    },
    {
      "label": "PubMed — Chijioke et al., 1992 (Acipimox-digoxin study, PMID 1358150)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1358150/"
    },
    {
      "label": "PubMed — Ball et al., 1986 (Acipimox hyperlipidaemia RCT, PMID 3803417)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3803417/"
    },
    {
      "label": "PubMed — Yadav et al., 2024 (GPR109A/HCAR2 & acipimox, PMID 38431681)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38431681/"
    },
    {
      "label": "PubMed — Christakos et al., 2016 (Vitamin D metabolism, PMID 26681795)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26681795/"
    },
    {
      "label": "PubMed — Dibaba, 2019 (Vitamin D & lipids meta-analysis, PMID 31407792)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31407792/"
    }
  ]
}
```