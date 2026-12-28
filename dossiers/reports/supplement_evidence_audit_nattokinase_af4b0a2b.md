<!-- task_key=supplement_evidence_audit:nattokinase | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_2 — Moderate, Mixed Human Evidence

Nattokinase is a 27.7 kDa fibrinolytic serine protease produced by *Bacillus subtilis* during soybean fermentation into natto. It merits **TIER_2** (`tier: 2`, `category: cardio`): a registered meta-analysis of 6 RCTs (n=546) shows modest blood-pressure lowering, yet long-term atherosclerosis and cognitive endpoints remain null or unconfirmed in blinded RCTs, intact oral enzyme exposure is unproven, and major bleeding hazards occur with antithrombotic drugs.

### 1. Human Clinical Evidence vs. Preclinical Hype

- **Blood pressure (modest, replicated):** A PROSPERO-registered meta-analysis (CRD42022315020; 6 RCTs, n=546; PMID `39076715`) found SBP `-3.45 mmHg` (95% CI `-4.37` to `-2.18`, *p* < 0.00001) and DBP `-2.32 mmHg` (95% CI `-2.72` to `-1.92`, *p* < 0.00001), aligning with Kim et al. 2008 (n=86, 2,000 FU/day, 8 wk; SBP `-5.55 mmHg`, DBP `-2.84 mmHg`, renin `-1.17 ng/mL/h`; PMID `18971533`).
- **Lipids & glycemia (mixed/null monotherapy):** In PMID `39076715`, low total-dose nattokinase showed *higher* TC (`MD +5.27`), LDL-C (`+6.49`), *lower* HDL-C (`-2.76`), null TG (*p* = 0.71), and slight glucose rise (`+0.40`, *p* < 0.0001; units omitted in abstract). Positive lipid RCTs combine nattokinase with **red yeast rice / monascus** (PMID `38812930`, n=178; PMID `37836525`, n=113, null CIMT/TG/HDL), confounding monotherapy; standalone NK in `38812930` mainly lowered LDH (`-26.4 U/L`).
- **Atherosclerosis (RCT vs. cohort gap):** The 3-year double-blind **NAPS RCT** (Hodis et al., 2021; n=265, 2,000 FU/day; PMID `33843667`) was **null** on carotid intima-media thickness (CIMT), carotid stiffness, BP, and all metabolic, inflammatory, coagulation, and fibrinolytic biomarkers. Chen et al. (2022; n=1,062, 12 mo; PMID `36072877`, corrigendum `36545015`) reported carotid plaque/CIMT reductions and lipid gains at **10,800 FU/day** (null at 3,600 FU/day), but it was a **non-randomized/retrospective clinical cohort**, not a placebo-controlled RCT.
- **Cognition & Long COVID:** In **ICC-PACS** (2026 double-blind RCT; n=120, 88 completers, 8,000 FU/day, 6 mo; PMID `41325794`), primary MoCA was **null** (`MD 0.038`, *p* = 0.948), with exploratory visuospatial gain (`+0.350`, *p* = 0.024). Long COVID mentions are narrative/hypothesis-generating only (PMID `41836927`, `38024037`). No trial shows MACE, stroke, or mortality reductions.

### 2. Oral Bioavailability, First-Pass Metabolism & Delivery Forms

As a 27.7 kDa protein, nattokinase faces gastric/pancreatic proteolysis rather than classic phase II glucuronidation or sulfation. A pilot human PK study (n=11, single 2,000 FU / ~100 mg NSK-SD softgel; PMID `23709455`) detected polyclonal anti-nattokinase ELISA signal from 2–24 h (Tmax **13.3 ± 2.5 h**). However, ELISA binding cannot distinguish intact active enzyme from immunoreactive fragments; EFSA noted active systemic uptake was not conclusively confirmed. Hepatic CYP450/UGT metabolism is uncharacterized. Choose standardized, **vitamin K2-removed** enteric/delayed-release forms dosed in FU (not raw mg).

### 3. Regulatory Limits, LiverTox & Drug Interactions

- **EU/EFSA:** *EFSA Journal* 2016;14(7):4541 and **Decision (EU) 2017/115** authorize vitamin K2-free NSK-SD (20,000–28,000 FU/g) up to **100 mg/day (~2,000 FU/day)** for healthy adults **>35 y** (excluding pregnancy/lactation; rat NOAEL 1,000 mg/kg bw/day). Mandatory label warning: medical supervision required if taking medication.
- **NIH ODS / LiverTox:** No NIH DRI/UL exists. No LiverTox monograph or established DILI cases exist; monitored trial liver panels stayed normal (PMID `37836525`).
- **Interactions & quality risks:** Additive bleeding with anticoagulants/antiplatelets—acute cerebellar hemorrhage occurred with 400 mg/day + aspirin (PMID `18310985`). Never replace warfarin: mechanical aortic valve thrombosis ensued (PMID `25552810`). Stop >=2 weeks pre-surgery. Soy allergen; unverified OTC brands risk inaccurate FU potency or residual vitamin K2.

```json
{
  "id": "nattokinase",
  "tier": 2,
  "category": "cardio",
  "name_fr": "Nattokinase",
  "name_en": "Nattokinase",
  "subtitle_fr": "Protéase fibrinolytique du natto — baisse tensionnelle modeste, athérosclérose non confirmée en ECR",
  "subtitle_en": "Fibrinolytic natto protease — modest blood-pressure lowering, plaque reversal unproven in RCTs",
  "verdict_fr": "Niveau 2 (preuve modérée et contrastée). La méta-analyse de 6 essais randomisés (n=546) objective une baisse modeste mais reproductible de la pression artérielle (-3,45/-2,32 mmHg), sans effet hypolipémiant aux doses usuelles. En revanche, l'essai randomisé NAPS sur 3 ans (n=265, 2 000 FU/j) est nul sur l'épaisseur intima-média carotidienne, la rigidité artérielle et tous les biomarqueurs. L'allégation de régression de plaque à 10 800 FU/j repose sur une étude rétrospective non randomisée (n=1 062) non répliquée en ECR. Risque hémorragique majeur en cas d'association aux antithrombotiques.",
  "verdict_en": "Tier 2 (moderate, mixed human evidence). A meta-analysis of 6 RCTs (n=546) shows modest, reproducible blood-pressure reductions (-3.45/-2.32 mmHg), with no lipid-lowering benefit at standard doses. Conversely, the 3-year double-blind NAPS RCT (n=265, 2,000 FU/day) was completely null on carotid intima-media thickness, arterial stiffness, blood pressure, and all laboratory biomarkers. High-dose (10,800 FU/day) plaque-regression claims stem from a non-randomized clinical cohort (n=1,062) not yet replicated in an RCT. Major bleeding risks restrict use alongside antithrombotic drugs.",
  "profile_fr": "La nattokinase est une sérine-protéase de 27,7 kDa (275 acides aminés) produite par Bacillus subtilis lors de la fermentation du soja en natto japonais. Elle clive la fibrine, dégrade l'inhibiteur PAI-1 et stimule indirectement la fibrinolyse endogène in vitro et chez l'animal. Attention à la confusion fréquente avec l'aliment natto entier, riche en vitamine K2 (ménaquinone-7) : la majorité des extraits purifiés commerciaux (ex. NSK-SD) sont dépourvus de vitamine K2. Aucun essai clinique n'a démontré de baisse des événements cardiovasculaires durs (infarctus, AVC, mortalité) ni d'effet géroprotecteur global.",
  "profile_en": "Nattokinase is a 27.7 kDa serine protease (275 amino acids) produced by Bacillus subtilis during soybean fermentation into traditional Japanese natto. In vitro and animal data show direct fibrin cleavage, PAI-1 degradation, and indirect enhancement of endogenous fibrinolysis. Unlike whole natto food—naturally rich in vitamin K2 (MK-7)—authorized supplement extracts such as NSK-SD remove vitamin K2. No human clinical trial has demonstrated reductions in hard cardiovascular events (myocardial infarction, stroke, mortality) or systemic geroprotection.",
  "dose_form_fr": "La dose standard autorisée dans l'UE (décision 2017/115, extrait fermenté NSK-SD sans vitamine K2, 20 000–28 000 FU/g) est de 100 mg/j (environ 2 000 FU/j) chez l'adulte sain de plus de 35 ans. Les gélules gastro-résistantes ou capsules molles standardisées en unités fibrinolytiques (FU) sont préférables afin de limiter la dénaturation gastrique. Les protocoles récents de 8 000 à 10 800 FU/j dépassent largement la limite réglementaire européenne (100 mg/j) et n'ont pas de validation d'innocuité à long terme en essai contrôlé ; éviter les dosages non standardisés en mg seuls et les mélanges non tracés avec levure de riz rouge.",
  "dose_form_en": "The EU-authorized intake (Decision 2017/115; vitamin K2-free NSK-SD extract, 20,000–28,000 FU/g) is up to 100 mg/day (~2,000 FU/day) for healthy adults over 35. Enteric-coated or delayed-release capsules standardized in fibrinolytic units (FU) are preferred to limit gastric acid denaturation. High-dose protocols (8,000–10,800 FU/day) exceed the EU regulatory ceiling by 4–5x and lack long-term blinded safety RCTs. Avoid products labeled only in milligrams without certified FU potency or undisclosed red yeast rice blends.",
  "safety_fr": "Aucune limite supérieure (UL) n'est fixée par le NIH ODS. L'EFSA (avis 2016;14(7):4541) juge NSK-SD sûr jusqu'à 100 mg/j (NOAEL rat 1 000 mg/kg/j) chez l'adulte >35 ans hors grossesse et allaitement, avec mention obligatoire imposant un avis médical en cas de traitement médicamenteux. Absente de la base NIH LiverTox (aucun cas établi d'hépatotoxicité idiosyncrasique). Risques majeurs : interactions pharmacodynamiques avec anticoagulants (warfarine, AOD) et antiplaquettaires — un cas d'hémorragie cérébelleuse aiguë sous nattokinase 400 mg/j + aspirine (PMID 18310985) et une thrombose de valve mécanique après substitution de la warfarine (PMID 25552810). Allergène soja ; arrêt ≥2 semaines avant chirurgie.",
  "safety_en": "No NIH ODS Tolerable Upper Intake Level (UL) is established. EFSA (2016;14(7):4541) deems NSK-SD safe up to 100 mg/day (rat NOAEL 1,000 mg/kg bw/day) for healthy adults >35 y, excluding pregnancy/lactation, with mandatory EU labeling requiring medical supervision alongside medications. Nattokinase has no NIH LiverTox monograph and no established clinical DILI cases; liver panels stayed stable in monitored trials. Primary hazard is additive bleeding with anticoagulants (warfarin, DOACs) or antiplatelets: acute cerebellar hemorrhage occurred with 400 mg/day + aspirin (PMID 18310985), and mechanical valve thrombosis followed warfarin substitution (PMID 25552810). Contains soy allergens; stop ≥2 weeks pre-surgery.",
  "human_evidence_fr": "La méta-analyse de 2023 (6 ECR, n=546 ; PMID 39076715) confirme une baisse de PAS (-3,45 mmHg, p<0,00001) et PAD (-2,32 mmHg, p<0,00001), cohérente avec l'ECR de Kim 2008 (n=86, 2 000 FU/j, -5,55/-2,84 mmHg), mais retrouve une légère hausse du cholestérol total et de la glycémie (+0,40, unité non précisée dans le résumé) sans baisse des triglycérides. L'ECR NAPS (n=265, 3 ans, 2 000 FU/j ; PMID 33843667) est négatif sur la progression athéromateuse (EIM, rigidité) et la PA. L'ECR ICC-PACS 2026 (n=120, 8 000 FU/j, 6 mois ; PMID 41325794) échoue sur son critère principal MoCA (p=0,948), avec un signal exploratoire visuospatial (p=0,024). Les essais positifs sur les lipides associent souvent la levure de riz rouge (PMID 38812930, 37836525).",
  "human_evidence_en": "A 2023 meta-analysis (6 RCTs, n=546; PMID 39076715) supports modest drops in SBP (-3.45 mmHg, p<0.00001) and DBP (-2.32 mmHg, p<0.00001)—aligning with Kim 2008 (n=86, 2,000 FU/day, -5.55/-2.84 mmHg)—yet shows slightly higher total cholesterol and fasting glucose (+0.40, unit omitted in abstract) and no triglyceride change. The 3-year NAPS RCT (n=265, 2,000 FU/day; PMID 33843667) was null on CIMT, stiffness, BP, and labs. The 2026 ICC-PACS RCT (n=120, 8,000 FU/day, 6 mo; PMID 41325794) missed its primary MoCA endpoint (p=0.948), noting exploratory visuospatial gains (p=0.024). Positive lipid trials (PMID 38812930, 37836525) confound nattokinase with red yeast rice; Chen 2022 (n=1,062, 10,800 FU/day) is non-randomized.",
  "pk_liver_fr": "En tant que protéine de 27,7 kDa, la nattokinase subit une protéolyse gastro-intestinale partielle plutôt qu'une glucuronoconjugaison ou sulfatation de phase II classique. Une étude pilote chez 11 volontaires sains (dose unique 2 000 FU / 100 mg NSK-SD ; PMID 23709455) détecte une immunoréactivité sérique par ELISA polyclonal dès 2 h jusqu'à 24 h, avec un pic à 13,3 ± 2,5 h. Toutefois, ce dosage ne distingue pas l'enzyme intacte active des fragments peptidiques immunoréactifs : l'EFSA souligne que l'absorption systémique de l'enzyme intacte active reste non confirmée de façon concluante. Le métabolisme de premier passage hépatique via CYP450/UGT n'est pas documenté ; la clairance repose vraisemblablement sur des peptidases et inhibiteurs plasmatiques (serpines).",
  "pk_liver_en": "As a 27.7 kDa protein protease, nattokinase undergoes partial gastrointestinal proteolysis rather than classic phase II glucuronidation or sulfation. One pilot study in 11 healthy adults (single 2,000 FU / 100 mg NSK-SD softgel; PMID 23709455) measured serum binding via polyclonal ELISA, detecting elevated signal from 2 to 24 h with Tmax at 13.3 ± 2.5 h. Crucially, this assay cannot distinguish intact catalytically active enzyme from absorbed immunoreactive fragments; EFSA noted submitted data did not conclusively confirm systemic uptake of active enzyme. Hepatic CYP450/UGT first-pass clearance is uncharacterized, with systemic fate likely governed by endogenous peptidases and plasma protease inhibitors. No clinical hepatotoxicity signal exists.",
  "pmids": [
    "39076715",
    "33843667",
    "36072877",
    "41325794",
    "38812930",
    "18971533",
    "23709455",
    "18310985"
  ],
  "refs": [
    {
      "label": "Meta-analysis of 6 RCTs (n=546), Rev Cardiovasc Med 2023",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39076715/"
    },
    {
      "label": "NAPS 3-year RCT (n=265, 2000 FU/d), Clin Hemorheol Microcirc 2021",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33843667/"
    },
    {
      "label": "Clinical cohort (n=1062, 10800 vs 3600 FU), Front Cardiovasc Med 2022",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36072877/"
    },
    {
      "label": "ICC-PACS RCT (n=120, 8000 FU/d), J Stroke Cerebrovasc Dis 2026",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41325794/"
    },
    {
      "label": "Human PK pilot (n=11, 2000 FU NSK-SD), Altern Ther Health Med 2013",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23709455/"
    },
    {
      "label": "EU Implementing Decision 2017/115 (NSK-SD, 100 mg/day max)",
      "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017D0115"
    }
  ]
}
```