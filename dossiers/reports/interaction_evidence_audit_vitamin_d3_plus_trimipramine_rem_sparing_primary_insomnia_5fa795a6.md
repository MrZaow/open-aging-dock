<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_trimipramine_rem_sparing_primary_insomnia | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Trimipramine (REM-Sparing Primary Insomnia)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (mild/benign; no established direct interaction)

### 1. Direct Evidence Search
A targeted NCBI PubMed query for co-administration or drug-interaction reports involving trimipramine and vitamin D3 (cholecalciferol, calcifediol, or calcitriol) returned **0 direct hits**. Standard prescribing information for trimipramine maleate (FDA DailyMed SPL `326ef804-8d3a-425e-8513-8c9811856aa0`) lists clinically relevant interactions with CYP2D6 inhibitors, cimetidine, alcohol/CNS depressants, anticholinergics, and sympathomimetics, with **no listed interaction** with cholecalciferol.

### 2. Pharmacokinetic Assessment (Distinct Primary Pathways)
- **Trimipramine clearance (CYP2D6 & CYP2C19):** Human pharmacogenetic studies show trimipramine metabolism is dominated by **CYP2D6** (hydroxylation/systemic clearance) with N-demethylation mediated by **CYP2C19** and minor **CYP2C9** input. In 42 healthy volunteers given a single 75 mg oral dose, median oral clearance dropped from 276 L/h (range 180–444) in extensive metabolizers to 36 L/h (range 24–48) in CYP2D6 poor metabolizers (P < 0.001), with at least 3-fold higher bioavailability and 40-fold higher desmethyltrimipramine AUC (Kirchheiner et al., 2003, PMID `14520122`). CPIC 2016 guidelines accordingly anchor trimipramine genotype-guided precautions to CYP2D6 and CYP2C19 (Hicks et al., 2017, PMID `27997040`).
- **Vitamin D3 & CYP3A4 (minor theoretical signal):** Active 1,25(OH)2D3 activates VDR and can transcriptionally modulate CYP3A4 in vitro. Human clinical evidence is mixed and modest: in a 2-phase study of vitamin D-insufficient adults (<30 ng/mL), up to 16 weeks of cholecalciferol repletion increased oral midazolam (CYP3A4 probe) clearance in all 5 healthy controls (median +10.5 L/h, IQR 0.62–16.7), with no change in 14 CKD patients (Tuey et al., 2022, PMID `35678297`). Conversely, in 116 tamoxifen-treated patients, plasma vitamin D3 showed no association with CYP3A4 metabolic activity (Antunes et al., 2015, PMID `25853922`). Because CYP2D6 and CYP2C19 dominate trimipramine clearance, standard nutritional vitamin D3 is unlikely to meaningfully alter trimipramine exposure.

### 3. Pharmacodynamic Assessment (Why NEUTRAL, Not SYNERGY)
- **Trimipramine in primary insomnia:** In a 4-week double-blind polysomnographic RCT (n = 55; mean 100 mg/d) versus placebo and lormetazepam, trimipramine significantly improved sleep efficiency without suppressing REM sleep and without withdrawal rebound, although total sleep time (the primary endpoint) was not statistically superior to placebo (Riemann et al., 2002, PMID `12237787`).
- **Vitamin D3 and sleep:** Observational meta-analysis (9 studies, n = 9,397) links vitamin D deficiency (<20 ng/mL) to sleep disorders (OR 1.50, 95% CI 1.31–1.72) and poor sleep quality (OR 1.59, 95% CI 1.23–2.05) (Gao et al., 2018, PMID `30275418`). A meta-analysis of 19 intervention studies (13 RCTs; 3 pooled for PSQI) found vitamin D supplementation reduced PSQI scores vs placebo (MD −2.33, 95% CI −3.09 to −1.57; p < 0.001; I² = 0%; moderate certainty), though effects on sleep quantity and diagnosed insomnia disorders were inconsistent (Abboud, 2022, PMID `35268051`).
- **No proven co-treatment synergy:** No randomized trial evaluates vitamin D3 added to trimipramine. Independent sleep-quality benefit from correcting deficiency does not constitute a demonstrated pharmacological synergy with trimipramine.

### 4. Baseline Safety & Clinical Framing (Rx Discussion Only)
No additive sedation, serotonergic toxicity, or QT-prolonging synergy is established at physiological vitamin D3 intakes. Supratherapeutic vitamin D3 megadoses risk hypercalcemia and should be avoided. Trimipramine itself carries class-level tricyclic antidepressant precautions: overdose toxicity comparable to amitriptyline, clomipramine, doxepin, and imipramine (generally lower than desipramine) and clinical cardiovascular considerations warranting physician oversight (Taylor et al., 2024, PMID `38827015`).

### 5. Practical Guidance (Physician/Pharmacist Discussion)
- Discuss any supplementation, dose selection, and serum 25(OH)D testing with the prescribing physician or pharmacist.
- Vitamin D3 is fat-soluble and is commonly taken with a meal containing fat, whereas trimipramine is prescribed for evening/bedtime use in insomnia.
- Monitor overall sleep response and TCA-specific adverse effects (sedation, anticholinergic burden, orthostasis, or cardiac risk) clinically; report any new symptoms or additional OTC products/CYP2D6 inhibitors to the clinician.

```json
{
  "id": "vitamin_d3_plus_trimipramine_rem_sparing_primary_insomnia",
  "pair_a": "Vitamin D3",
  "pair_b": "Trimipramine (REM-Sparing Primary Insomnia)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Trimipramine (insomnie primaire préservant le sommeil paradoxal)",
  "name_en": "Vitamin D3 + Trimipramine (REM-Sparing Primary Insomnia)",
  "subtitle_fr": "Aucune interaction documentée ; voies métaboliques distinctes, synergie non démontrée et suivi médical requis.",
  "subtitle_en": "No documented interaction; distinct primary CYP pathways, unproven synergy, and clinician oversight required.",
  "verdict_fr": "NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée entre la vitamine D3 (cholécalciférol) et la trimipramine (0 étude directe sur PubMed, aucune alerte dans la notice DailyMed FDA). Corriger une carence en vitamine D peut améliorer la qualité subjective du sommeil de façon indépendante, mais aucune synergie spécifique avec la trimipramine n'est démontrée cliniquement. L'usage de cet antidépresseur tricyclique relève exclusivement d'une discussion médecin/pharmacien.",
  "verdict_en": "NEUTRAL (severity 1/4): no direct pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and trimipramine (0 direct PubMed hits, no interaction listed in the DailyMed label). Correcting vitamin D deficiency may independently improve subjective sleep quality, yet no specific clinical synergy with trimipramine has been proven. Management of this prescription tricyclic antidepressant remains strictly a physician/pharmacist discussion.",
  "mechanism_fr": "Les voies principales ne se recoupent pas. La trimipramine est principalement éliminée via le CYP2D6 (clairance orale médiane de 276 L/h chez les métaboliseurs rapides contre 36 L/h chez les métaboliseurs lents, P < 0,001 ; Kirchheiner et al., 2003) et déméthylée par le CYP2C19 (rôle mineur du CYP2C9 ; CPIC 2016). La vitamine D3 active (1,25(OH)2D3) active le récepteur VDR et peut moduler le CYP3A4, avec un signal humain modeste et discordant (clairance du midazolam accrue de +10,5 L/h chez 5 témoins sains mais inchangée en cas d'insuffisance rénale chronique, n = 14 ; aucune association avec le CYP3A4 sous tamoxifène). Aux apports nutritionnels standards, aucun effet clinique sur l'exposition à la trimipramine, la sédation ou la sérotonine n'est attendu.",
  "mechanism_en": "Primary clearance pathways do not overlap. Trimipramine is eliminated predominantly via CYP2D6 (median oral clearance 276 L/h in extensive metabolizers vs 36 L/h in poor metabolizers, P < 0.001; Kirchheiner et al., 2003) and demethylated by CYP2C19 (minor CYP2C9 role; CPIC 2016). Active 1,25(OH)2D3 activates VDR and can transcriptionally modulate CYP3A4, but human data are modest and inconsistent (oral midazolam clearance rose +10.5 L/h in 5 healthy controls but was unchanged in 14 CKD patients; no CYP3A4 association in 116 tamoxifen patients). At standard nutritional intakes, no clinically meaningful shift in trimipramine exposure, sedation, or serotonergic tone is expected.",
  "clinical_evidence_fr": "Aucune étude humaine n'a évalué l'association vitamine D3 + trimipramine. Séparément, un essai randomisé polysomnographique en double aveugle (n = 55, dose moyenne 100 mg/j sur 4 semaines) montre que la trimipramine améliore l'efficacité du sommeil sans supprimer le sommeil paradoxal (REM) ni provoquer de rebond, bien que le temps total de sommeil n'atteigne pas la significativité (Riemann et al., 2002). Côté vitamine D, une méta-analyse observationnelle (n = 9 397) associe la carence (<20 ng/mL) aux troubles du sommeil (OR 1,50 ; IC 95 % 1,31–1,72). Une méta-analyse d'interventions (19 études, 13 ECR ; 3 regroupés) note une baisse du score PSQI (DM −2,33 ; IC 95 % −3,09 à −1,57 ; p < 0,001 ; certitude modérée), mais des effets inconstants sur la durée du sommeil et l'insomnie clinique.",
  "clinical_evidence_en": "No human trial has tested vitamin D3 combined with trimipramine. Separately, a 4-week double-blind polysomnographic RCT (n = 55, mean 100 mg/d) showed trimipramine significantly improved sleep efficiency without suppressing REM sleep or causing withdrawal rebound, though total sleep time (primary endpoint) did not reach significance vs placebo (Riemann et al., 2002). For vitamin D, an observational meta-analysis (n = 9,397) linked deficiency (<20 ng/mL) to sleep disorders (OR 1.50, 95% CI 1.31–1.72). An intervention meta-analysis (19 studies, 13 RCTs; 3 pooled) reported reduced PSQI scores vs placebo (MD −2.33, 95% CI −3.09 to −1.57, p < 0.001, moderate certainty), but inconsistent effects on sleep quantity and clinical insomnia.",
  "guidance_fr": "Discutez systématiquement de l'ajout de vitamine D3 et du suivi de la trimipramine avec votre médecin prescripteur ou votre pharmacien ; ne modifiez jamais la dose d'un médicament de prescription sans avis médical. Un dosage préalable de la 25(OH)D permet d'éviter une supplémentation inutile ou excessive (risque d'hypercalcémie en cas de mégadoses). En pratique, la vitamine D3 étant liposoluble, elle est généralement prise avec un repas contenant des lipides, distinctement de la trimipramine prise au coucher. Signalez tout effet indésirable propre aux tricycliques (sédation diurne, sécheresse buccale, hypotension orthostatique, palpitations) ainsi que tout autre complément ou inhibiteur du CYP2D6.",
  "guidance_en": "Always discuss starting vitamin D3 and monitoring trimipramine therapy with your prescribing physician or pharmacist; never adjust a prescription medication dose without medical advice. Checking baseline serum 25(OH)D helps avoid unnecessary supplementation or supratherapeutic megadoses (hypercalcemia risk). Practically, fat-soluble vitamin D3 is commonly taken with a meal containing fat, separate from bedtime trimipramine prescribed for insomnia. Report any tricyclic-related adverse effects (daytime sedation, anticholinergic symptoms, orthostatic dizziness, or palpitations) as well as any concurrent OTC products or CYP2D6 inhibitors to your clinician.",
  "pmids": [
    "12237787",
    "14520122",
    "27997040",
    "35268051",
    "30275418",
    "35678297",
    "25853922",
    "38827015"
  ],
  "refs": [
    {
      "label": "Riemann et al., 2002 - Trimipramine in primary insomnia PSG RCT (PMID 12237787)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12237787/"
    },
    {
      "label": "Kirchheiner et al., 2003 - CYP2D6/2C9/2C19 & trimipramine PK (PMID 14520122)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14520122/"
    },
    {
      "label": "Hicks et al., 2017 - CPIC CYP2D6/2C19 guideline for TCAs (PMID 27997040)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27997040/"
    },
    {
      "label": "Abboud, 2022 - Vitamin D supplementation & sleep meta-analysis (PMID 35268051)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    },
    {
      "label": "Tuey et al., 2022 - Cholecalciferol & oral midazolam CYP3A4 PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "FDA DailyMed - Trimipramine maleate prescribing information (SPL)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=326ef804-8d3a-425e-8513-8c9811856aa0"
    }
  ]
}
```