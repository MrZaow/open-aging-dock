<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_amlexanox | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Creatine Monohydrate + Amlexanox

### Verdict: NEUTRAL (Severity 1/4)
No direct human clinical trials, case reports, or preclinical co-administration studies evaluate creatine monohydrate alongside amlexanox. The lone PubMed title/abstract co-occurrence (PMID 41515937) is a false positive for this combination: it measured endogenous serum **creatine kinase** as a myocardial injury biomarker in mice treated with amlexanox after isoproterenol-induced infarction, not supplemental creatine intake.

### Pharmacokinetic Assessment
- **Creatine monohydrate (OTC):** Absorbed intact via SLC6A8, stored primarily in skeletal muscle, and degraded non-enzymatically to creatinine for renal glomerular clearance. It does not rely on hepatic CYP450 or UGT enzymes and is not a recognized clinical perpetrator of major drug-transporter interactions.
- **Amlexanox (Rx / investigational):** Historically marketed as a 5% oral paste (Aphthasol; no longer available in the United States) and approved in Japan for asthma (PMID 33380937). Following a 100 mg dose of 5% oral paste (n = 991 safety dataset), systemic absorption occurs mainly via swallowed GI uptake with low exposure (Cmax ~120 ng/mL, Tmax 2.4 h, elimination half-life ~3.5 h, no accumulation; PMID 9117755). FDA prescribing information notes hepatic hydroxylation to metabolite M-1 (~10% of parent levels) and partial urinary recovery (~17% as unchanged drug, M-1, and conjugates). Specific potent CYP, UGT, or P-gp/OAT/OCT/MATE perpetrator warnings are absent from standard labeling.
- **Net PK risk:** Negligible expected pharmacokinetic conflict, especially for topical mucosal use.

### Pharmacodynamic & Mechanistic Overlap
- **No shared toxicity signal:** Neither agent carries established bleeding, serotonergic, QT-prolonging, major electrolyte, hepatotoxic, or nephrotoxic synergy. Large clinical safety analyses of creatine monohydrate (685 human trials, 12,839 creatine participants vs 13,452 placebo) show no significant excess in total adverse-event frequency (4.60% vs 4.21%, p = 0.828; PMID 40198156). In a proof-of-concept randomized, double-blind, placebo-controlled trial of oral amlexanox in 42 obese patients with type 2 diabetes and NAFLD (PMID 28683283), metabolic responses occurred in an inflammatory-gene-signature subset (reduced HbA1c, fructosamine, and hepatic steatosis in responders), without reported widespread nephrotoxicity.
- **Unproven theoretical thermogenic convergence:** Both compounds independently relate to beige/brown adipose energy expenditure in mice: creatine supports a UCP1-independent futile substrate cycle (PMID 26496606), whereas amlexanox inhibits IKKε/TBK1 to stimulate FGF21-dependent white adipose beiging (PMID 33822771). Because no co-administration studies exist in animals or humans, **no clinical synergy can be claimed**.

### Clinical Safety & Monitoring Caveat
- **Creatinine/eGFR biomarker interference:** A meta-analysis of 19 RCTs (plus 1 crossover trial) found that creatine raises serum creatinine (MD +0.13 mg/dL, 95% CI 0.07 to 0.18) without altering urea or estimated GFR significantly (PMID 42035842). If systemic amlexanox is used clinically or in a trial with renal panel surveillance, supplemental creatine can mimic mild eGFR decline. Discuss disclosing creatine intake to the supervising physician or pharmacist; cystatin C-based eGFR avoids metabolic creatinine confounding.
- **Regulatory and Rx framing:** Amlexanox is a prescription agent with limited regional availability and investigational systemic metabolic status; any co-use should be reviewed with a prescribing physician or pharmacist rather than self-directed. No personal dosing recommendations apply.

### Key References (Live-Verified PMIDs)
- Oral EA et al., *Cell Metab* 2017 — PMID 28683283 (oral amlexanox RCT, n = 42)
- Khandwala A et al., *Oral Surg* 1997 — PMID 9117755 (5% amlexanox paste PK/safety, n = 991)
- Dosanjh A & Won CY, *Yale J Biol Med* 2020 — PMID 33380937 (amlexanox clinical/regulatory review)
- Reilly SM et al., *J Clin Invest* 2021 — PMID 33822771 (FGF21/TBK1/IKKε beige-fat mechanism)
- Kazak L et al., *Cell* 2015 — PMID 26496606 (futile creatine cycle in beige fat)
- Tsiaras A et al., *J Ren Nutr* 2026 — PMID 42035842 (creatine & renal function RCT meta-analysis)
- Kreider RB et al., *J Int Soc Sports Nutr* 2025 — PMID 40198156 (685-trial creatine safety analysis)
- Alonazi AS et al., *Int J Mol Sci* 2025 — PMID 41515937 (false-positive co-hit: creatine kinase biomarker)

```json
{
  "id": "creatine_monohydrate_plus_amlexanox",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Amlexanox",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Amlexanox",
  "name_en": "Creatine Monohydrate + Amlexanox",
  "subtitle_fr": "Aucune interaction clinique démontrée ; vigilance analytique sur la créatinine sérique si l’amlexanox est utilisé par voie systémique.",
  "subtitle_en": "No demonstrated clinical interaction; note potential serum creatinine eGFR confounding during systemic amlexanox monitoring.",
  "verdict_fr": "Neutre (sévérité 1/4). Aucune étude clinique humaine ni étude préclinique de co-administration ne documente d'interaction pharmacocinétique ou pharmacodynamique entre la créatine monohydrate et l'amlexanox. Aucun signal de toxicité partagée (hépatique, rénale, hémorragique ou électrolytique) n'a été identifié. Une simple nuance de suivi biologique mérite d'être connue : la créatine peut élever légèrement la créatinine sérique et fausser le calcul du DFGe basé sur la créatinine lors d'un suivi médical de l'amlexanox systémique. Bien que les deux composés influencent indépendamment la thermogenèse adipocytaire chez la souris, aucune synergie clinique n'est établie chez l'humain. Toute association avec un médicament sur ordonnance relève d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Neutral (severity 1/4). No human clinical trial or preclinical co-administration study documents a pharmacokinetic or pharmacodynamic interaction between creatine monohydrate and amlexanox. No overlapping toxicity signal (hepatic, renal, bleeding, or electrolyte) has been identified. One routine laboratory caveat warrants awareness: supplemental creatine can modestly raise serum creatinine and confound creatinine-based eGFR monitoring during physician-supervised systemic amlexanox therapy. Although both agents independently influence murine adipose thermogenesis, no clinical synergy is established in humans. Any concurrent use with a prescription medication should be discussed with a prescribing physician or pharmacist.",
  "mechanism_fr": "La créatine monohydrate est absorbée via le transporteur SLC6A8, stockée surtout dans le muscle squelettique et cyclisée de façon non enzymatique en créatinine, éliminée par filtration glomérulaire. Elle ne dépend ni des cytochromes CYP450 ni des enzymes UGT. L'amlexanox (inhibiteur d'IKKε/TBK1) présente une faible exposition systémique en pâte orale à 5 % (Cmax ~120 ng/mL, Tmax 2,4 h, demi-vie ~3,5 h, sans accumulation ; PMID 9117755). Selon la notice FDA, il subit une hydroxylation hépatique (métabolite M-1) avec ~17 % de récupération urinaire (inchangé, M-1 et conjugués), sans alerte majeure CYP/UGT/P-gp. Sur le plan pharmacodynamique, la créatine alimente un cycle futile dans le tissu adipeux beige murin (PMID 26496606), tandis que l'amlexanox stimule le brunissement adipocytaire dépendant du FGF21 (PMID 33822771) ; cette convergence reste purement théorique.",
  "mechanism_en": "Creatine monohydrate is absorbed via SLC6A8, stored primarily in skeletal muscle, and undergoes spontaneous non-enzymatic conversion to creatinine for renal glomerular filtration, bypassing hepatic CYP450 and UGT metabolism. Amlexanox (an IKKε/TBK1 inhibitor) shows low systemic exposure as 5% oral paste (Cmax ~120 ng/mL, Tmax 2.4 h, half-life ~3.5 h, no accumulation; PMID 9117755). FDA labeling notes hepatic hydroxylation to metabolite M-1 with ~17% urinary recovery (parent, M-1, and conjugates), without prominent CYP, UGT, or P-gp perpetrator warnings. Pharmacodynamically, creatine fuels a murine beige-fat futile cycle (PMID 26496606) while amlexanox promotes FGF21-dependent adipose beiging (PMID 33822771); this overlap remains strictly theoretical and unvalidated together.",
  "clinical_evidence_fr": "Aucune donnée clinique directe sur le duo n'existe. L'unique résultat PubMed croisant les deux termes (PMID 41515937) mesure la créatine kinase sérique comme marqueur d'infarctus myocardique chez la souris, et non la créatine supplétive. Pour l'amlexanox oral, un essai randomisé preuve de concept chez 42 patients obèses diabétiques de type 2 avec stéatose hépatique a montré une baisse de l'HbA1c et de la fructosamine, sans signal néphrotoxique majeur rapporté (PMID 28683283) ; le médicament n'est plus commercialisé aux États-Unis mais reste utilisé dans l'asthme au Japon (PMID 33380937). Côté créatine, 685 essais cliniques (12 839 participants) ne montrent aucun excès global d'effets indésirables (4,60 % vs 4,21 %, p = 0,828 ; PMID 40198156). Une méta-analyse de 19 ECR confirme une hausse modeste de la créatinine sérique (+0,13 mg/dL, IC95 % 0,07–0,18) sans altération du DFGe (PMID 42035842).",
  "clinical_evidence_en": "No direct clinical evidence exists for the combination. The sole PubMed co-hit (PMID 41515937) measured endogenous serum creatine kinase as a myocardial injury biomarker in mice rather than creatine supplementation. In a proof-of-concept randomized controlled trial of oral amlexanox in 42 obese patients with type 2 diabetes and NAFLD, HbA1c and fructosamine declined with no widespread nephrotoxicity signal reported (PMID 28683283); amlexanox is no longer marketed in the United States but remains approved in Japan for asthma (PMID 33380937). For creatine, an analysis of 685 clinical trials (12,839 creatine participants) found no significant excess in overall adverse events (4.60% vs 4.21%, p = 0.828; PMID 40198156). A meta-analysis of 19 RCTs noted a modest serum creatinine rise (MD +0.13 mg/dL, 95% CI 0.07–0.18) without significant urea or eGFR impairment (PMID 42035842).",
  "guidance_fr": "L'amlexanox étant un médicament sur ordonnance (et expérimental par voie orale pour les indications métaboliques), toute prise concomitante de créatine monohydrate doit être discutée au préalable avec le médecin prescripteur ou le pharmacien. Aucune posologie individuelle n'est recommandée ici. Signalez toute supplémentation en créatine avant un bilan rénal : une légère élévation bénigne de la créatinine sérique peut simuler une baisse du DFGe calculé, auquel cas le dosage de la cystatine C permet au médecin d'évaluer la filtration glomérulaire réelle sans interférence. Une vigilance médicale renforcée s'impose en cas de maladie rénale chronique, de prise de néphrotoxiques ou de signe d'hypersensibilité cutanée associé à l'amlexanox. N'associez jamais ces produits dans un objectif amaigrissant non encadré.",
  "guidance_en": "Because amlexanox is a prescription agent (and investigational orally for metabolic uses), discuss any concurrent creatine monohydrate supplementation with the prescribing physician or pharmacist beforehand. No personal dosing advice is provided here. Disclose creatine intake before kidney function testing: a benign serum creatinine elevation can mimic reduced creatinine-based eGFR, and a physician may consider cystatin C-based eGFR to evaluate true filtration without metabolic confounding. Extra clinical caution applies in chronic kidney disease, concurrent nephrotoxic medication use, or skin hypersensitivity reactions during amlexanox exposure. Do not combine these agents for unsupervised weight-loss or metabolic goals.",
  "pmids": [
    "28683283",
    "9117755",
    "33380937",
    "33822771",
    "26496606",
    "42035842",
    "40198156",
    "41515937"
  ],
  "refs": [
    {
      "label": "Oral et al., Cell Metab 2017 - Oral amlexanox T2D/NAFLD RCT (PMID 28683283)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28683283/"
    },
    {
      "label": "Khandwala et al., Oral Surg 1997 - 5% amlexanox paste PK/safety (PMID 9117755)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9117755/"
    },
    {
      "label": "Dosanjh & Won, Yale J Biol Med 2020 - Amlexanox review (PMID 33380937)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33380937/"
    },
    {
      "label": "Tsiaras et al., J Ren Nutr 2026 - Creatine renal RCT meta-analysis (PMID 42035842)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Kreider et al., JISSN 2025 - Creatine safety across 685 trials (PMID 40198156)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40198156/"
    },
    {
      "label": "Kazak et al., Cell 2015 - Beige-fat futile creatine cycle (PMID 26496606)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26496606/"
    }
  ]
}
```