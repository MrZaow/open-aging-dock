<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pitavastatin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Pitavastatin

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` | **Pair Type:** OTC × Rx

### 1. Direct Literature Search
Targeted PubMed queries (`pitavastatin AND "vitamin D"`, both Title/Abstract and all fields) returned **0 direct human clinical studies** or case reports assessing the co-administration of cholecalciferol (vitamin D3) and pitavastatin. Evidence synthesis therefore integrates pitavastatin-specific pharmacokinetics with statin class-level clinical trial and meta-analysis data.

### 2. Pharmacokinetic Evaluation (CYP, UGT, Transporters)
- **Minimal CYP3A4 involvement:** Pitavastatin undergoes minimal oxidative metabolism via cytochrome P450 enzymes and is primarily cleared by hepatic glucuronidation through **UGT1A3** and **UGT2B7**, producing a lactone metabolite that can convert back to the unchanged acid form (Fujino et al., *Xenobiotica* 2003, PMID 12519692). In vitro, pitavastatin lactone shows no inhibitory activity on CYP2C9- or CYP3A4-mediated metabolism of model substrates.
- **Why atorvastatin findings do not directly generalize:** In a 16-patient study (Schwartz, *Clin Pharmacol Ther* 2009, PMID 18754003), cholecalciferol (800 IU/day for 6 weeks) reduced plasma atorvastatin and active metabolite concentrations (P < 0.001) while lowering LDL-C (97 ± 28 vs 83 ± 30 mg/dL) and total cholesterol (169 ± 35 vs 157 ± 37 mg/dL; P < 0.005)—a pattern widely linked in the literature to vitamin D receptor–mediated CYP3A4 modulation of CYP3A4-metabolized statins. Because pitavastatin bypasses CYP3A4, this pharmacokinetic interaction is not expected to extrapolate meaningfully to pitavastatin.
- **Transporter focus:** Pitavastatin's clinically relevant drug interactions involve inhibitors of **drug transporters** (Chan et al., *Expert Opin Pharmacother* 2019, PMID 30482061). No human clinical evidence shows that supplemental vitamin D3 inhibits or induces hepatic uptake transporters (such as OATP1B1), UGT1A3, or UGT2B7.

### 3. Pharmacodynamic & Clinical Outcome Evidence (Statin Class)
| Study (PMID) | Design & Population | Key Finding |
| :--- | :--- | :--- |
| Hlatky et al., 2023 (36416841) | Double-blind RCT (VITAL, NCT01169259); n = 2,083 new statin users, 4.8 y follow-up | Vitamin D3 2,000 IU/day vs placebo: SAMS 31% vs 31% (adj OR 0.97, 95% CI 0.80–1.18, P = .78); discontinuation 13% vs 13% (adj OR 1.04, 95% CI 0.80–1.35, P = .78). Consistent across baseline 25(OH)D <20 ng/mL (33% vs 35%) and <30 ng/mL (27% vs 30%). |
| Fadah et al., 2025 (40183368) | Clinical review (SAMS affects 10–20% of users) | Conflicting trial evidence does not support routine vitamin D supplementation for preventing or treating SAMS. |
| Hou et al., 2022 (34296397) | Meta-analysis: 9 cohorts (n = 2,906) + 4 repletion studies (n = 446) | Myopathy linked to lower 25(OH)D (WMD −4.17 ng/mL, P = 0.021); deficient repletion cohorts showed 89% pooled tolerance (P < 0.001). |
| Michalska-Kasiczak et al., 2015 (25464233) | Meta-analysis: 7 observational studies (n = 2,420) | Lower 25(OH)D with statin myalgia (28.4 vs 34.86 ng/mL; WMD −9.41 ng/mL, P < 0.00001). |
| Sahebkar et al., 2017 (27719645) | Meta-analysis: 7 studies (5 RCTs) | No significant effect of statin therapy on plasma vitamin D levels. |

### 4. Safety & Clinical Guidance Framing
- **No signal of harm:** No bleeding, serotonergic, hepatic, renal, or electrolyte interaction is documented between vitamin D3 and pitavastatin at standard supplemental intake.
- **No proven synergy:** Despite observational associations between low 25(OH)D and muscle aches, randomized evidence argues against classifying vitamin D3 + pitavastatin as synergistic for muscle tolerance, and no trial tests lipid synergy specifically with pitavastatin.
- **Independent caveats:** Excess vitamin D supplementation can cause hypercalcemia independently of statin therapy. Because pitavastatin is a prescription medication, patients should consult their physician or pharmacist before starting or changing supplements, evaluating unexplained muscle symptoms, or modifying statin therapy.

```json
{
  "id": "vitamin_d3_plus_pitavastatin",
  "pair_a": "Vitamin D3",
  "pair_b": "Pitavastatin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pitavastatine",
  "name_en": "Vitamin D3 + Pitavastatin",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; le profil non-CYP3A4 de la pitavastatine limite les interactions pharmacocinétiques.",
  "subtitle_en": "No direct clinical interaction documented; pitavastatin's minimal CYP3A4 metabolism limits pharmacokinetic interaction risk.",
  "verdict_fr": "Association jugée neutre (gravité 1/4) au vu des données humaines actuelles. Aucune étude clinique directe n'évalue l'association vitamine D3 et pitavastatine, et aucun risque pharmacocinétique ou pharmacodynamique cliniquement significatif n'est établi. Contrairement aux observations anciennes sur l'atorvastatine (dépendante du CYP3A4), la pitavastatine passe surtout par la glucuroconjugaison (UGT1A3/UGT2B7) et le transport hépatique. À l'échelle de la classe des statines, l'essai randomisé VITAL montre aussi que la vitamine D3 ne prévient pas en routine les douleurs musculaires ni l'arrêt du traitement. Toute adaptation reste du ressort du médecin ou du pharmacien.",
  "verdict_en": "This combination is classified as neutral (severity 1/4) based on current human evidence. No direct clinical study has evaluated vitamin D3 with pitavastatin, and no clinically significant pharmacokinetic or pharmacodynamic hazard is established. Unlike earlier findings with CYP3A4-dependent atorvastatin, pitavastatin relies primarily on glucuronidation (UGT1A3/UGT2B7) and hepatic uptake transporters rather than CYP3A4. At the statin class level, the randomized VITAL trial also shows that routine vitamin D3 does not prevent statin-associated muscle symptoms or discontinuation. Any treatment decision should be discussed with a physician or pharmacist.",
  "mechanism_fr": "La pitavastatine subit un métabolisme oxydatif minimal via les cytochromes P450 : sa principale voie est la glucuroconjugaison hépatique médiée par UGT1A3 et UGT2B7, conduisant à une lactonisation réversible (sa lactone n'inhibe ni le CYP2C9 ni le CYP3A4). Ses interactions médicamenteuses majeures concernent avant tout les inhibiteurs de transporteurs hépatiques, et non les micronutriments usuels. Bien que la vitamine D active puisse moduler le CYP3A4 via le récepteur VDR — mécanisme évoqué pour expliquer la baisse des concentrations plasmatiques d'atorvastatine — cette voie est marginale pour la pitavastatine. Aucun effet significatif de la vitamine D3 sur UGT1A3, UGT2B7 ou ces transporteurs n'est démontré chez l'humain.",
  "mechanism_en": "Pitavastatin undergoes minimal cytochrome P450 oxidative metabolism; its major route is hepatic glucuronidation via UGT1A3 and UGT2B7 leading to reversible lactonization, and pitavastatin lactone does not inhibit CYP2C9 or CYP3A4. Its clinically important drug-drug interactions mainly involve inhibitors of drug transporters (such as hepatic uptake transporters) rather than standard supplements. Although active vitamin D can modulate CYP3A4 expression via the vitamin D receptor (VDR)—a mechanism proposed to explain lower plasma atorvastatin levels—this pathway is negligible for pitavastatin. No clinically relevant effect of vitamin D3 on UGT1A3, UGT2B7, or hepatic uptake transporters has been demonstrated in humans.",
  "clinical_evidence_fr": "Une recherche PubMed ciblant « pitavastatin » et « vitamin D » ne retourne aucune étude clinique directe. Les preuves reposent donc sur les données de classe des statines et la pharmacocinétique propre de la pitavastatine. Si des méta-analyses d'études observationnelles associent un faible taux de 25(OH)D aux myalgies sous statine (Michalska-Kasiczak 2015, n = 2 420, −9,41 ng/mL ; Hou 2022, 9 cohortes, n = 2 906, −4,17 ng/mL), l'essai randomisé en double aveugle VITAL (Hlatky 2023, n = 2 083 nouveaux utilisateurs de statine, 4,8 ans) n'a montré aucun bénéfice de 2 000 UI/jour de cholécalciférol contre placebo sur les symptômes musculaires (31 % vs 31 %, OR 0,97) ni sur l'arrêt du traitement (13 % vs 13 %), même si la 25(OH)D initiale était < 20 ng/mL. Une méta-analyse (Sahebkar 2017) ne retrouve pas non plus d'effet des statines sur la vitamine D plasmatique.",
  "clinical_evidence_en": "A targeted PubMed search for pitavastatin and vitamin D yields zero direct human clinical studies; evidence therefore relies on statin class data and pitavastatin-specific pharmacology. Observational meta-analyses link lower serum 25(OH)D to statin-related muscle symptoms (Michalska-Kasiczak 2015, n = 2,420, −9.41 ng/mL; Hou 2022, 9 cohorts, n = 2,906, −4.17 ng/mL). However, the randomized double-blind VITAL trial (Hlatky 2023, n = 2,083 new statin users over 4.8 years) found no benefit of 2,000 IU/day cholecalciferol versus placebo on muscle symptoms (31% vs 31%; adjusted OR 0.97) or discontinuation (13% vs 13%; adjusted OR 1.04), even when baseline 25(OH)D was <20 ng/mL. A 2017 meta-analysis (Sahebkar) found no significant statin effect on plasma vitamin D, and a 2025 review (Fadah) notes trial data do not support routine use for preventing or treating SAMS.",
  "guidance_fr": "Aucun ajustement ni espacement systématique n'est établi entre la vitamine D3 et la pitavastatine, mais cette dernière étant un médicament sur ordonnance, tout ajout ou changement doit être discuté avec le médecin ou le pharmacien. Ne comptez pas sur la vitamine D3 pour prévenir ou traiter des douleurs musculaires sous statine, et ne modifiez ni n'interrompez jamais la pitavastatine sans avis médical. En cas de douleurs musculaires inhabituelles, de faiblesse, ou de symptômes évocateurs d'une carence vitaminique, demandez une évaluation médicale (bilan biologique approprié si indiqué). Une supplémentation excessive en vitamine D comporte ses propres risques (hypercalcémie), indépendamment de la statine : vérifiez l'ensemble de vos traitements et compléments avec un professionnel.",
  "guidance_en": "No routine separation or dose adjustment is established between vitamin D3 and pitavastatin; because pitavastatin is a prescription medication, any supplement addition or change should be discussed with a physician or pharmacist. Do not rely on vitamin D3 specifically to prevent or resolve statin-associated muscle symptoms, and never alter or discontinue pitavastatin without medical supervision. If unexplained muscle pain or weakness develops—or if vitamin D deficiency is suspected—seek clinical evaluation rather than self-treating. Excessive vitamin D intake carries independent risks (such as hypercalcemia) unrelated to pitavastatin; review all prescription drugs and supplements with a healthcare professional.",
  "pmids": [
    "36416841",
    "40183368",
    "34296397",
    "25464233",
    "27719645",
    "18754003",
    "12519692",
    "30482061"
  ],
  "refs": [
    {
      "label": "Hlatky MA et al., JAMA Cardiol 2023 — VITAL RCT: vitamin D and statin-associated muscle symptoms (PMID 36416841)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36416841/"
    },
    {
      "label": "Fadah K et al., Curr Opin Cardiol 2025 — Statin-associated muscle symptoms and vitamin D (PMID 40183368)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40183368/"
    },
    {
      "label": "Hou Q et al., Am J Cardiovasc Drugs 2022 — Meta-analysis: vitamin D and statin-related myopathy (PMID 34296397)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34296397/"
    },
    {
      "label": "Michalska-Kasiczak M et al., Int J Cardiol 2015 — Meta-analysis: vitamin D and statin myalgia (PMID 25464233)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25464233/"
    },
    {
      "label": "Schwartz JB, Clin Pharmacol Ther 2009 — Atorvastatin and vitamin D interaction (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Fujino H et al., Xenobiotica 2003 — Pitavastatin UGT1A3/UGT2B7 metabolism (PMID 12519692)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12519692/"
    }
  ]
}
```