<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pravastatin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Pravastatin (OTC × Rx)

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (mild/benign compatibility; no established clinically relevant human drug-drug interaction).

### 1. Pharmacokinetics: Why Pravastatin Differs from CYP3A4 Statins
- **No CYP3A4 or CYP2C9 liability:** Statin pharmacokinetic reviews emphasize that simvastatin, lovastatin, and atorvastatin rely on CYP3A4 metabolism, and fluvastatin on CYP2C9, whereas **pravastatin, rosuvastatin, and pitavastatin are unaffected by CYP3A4 or CYP2C9 inhibition** (Hirota et al., 2020, PMID 32729746).
- **Contrast with atorvastatin:** In 16 atorvastatin-treated patients (45 ± 33 mg/day), cholecalciferol 800 IU/day for 6 weeks raised serum 25(OH)D (P < 0.0001) without increasing 1,25(OH)2D, lowered atorvastatin and active metabolite concentrations (P < 0.001), yet further reduced LDL-C (97 ± 28 vs 83 ± 30 mg/dL) and total cholesterol (169 ± 35 vs 157 ± 37 mg/dL, P < 0.005) (Schwartz, 2009, PMID 18754003). Because pravastatin bypasses CYP3A4, this pharmacokinetic finding should **not** be extrapolated directly to pravastatin.
- **Hepatic uptake via OATPs (preclinical signal only):** Pravastatin depends heavily on hepatic uptake transporters such as **OATP1B1 (SLCO1B1)**, highlighted in the CPIC pharmacogenetics guideline (Cooper-DeHoff et al., 2022, PMID 35152405). In male rats fed a vitamin D-free diet for 25–30 days and in Huh7 cells lacking 1,25(OH)2D, vitamin D **deficiency** reduced hepatic Oatp1a1/Oatp2b1 (rat) and OATP1B1/OATP2B1 (human cell) protein expression, attenuated pravastatin lipid lowering in rats, and produced small, non-significant shifts toward higher plasma and lower liver pravastatin exposure (Peng et al., 2022, PMID 35250587). No human pharmacokinetic trial has confirmed this effect.

### 2. Effect of Pravastatin on Vitamin D Status
- Because statins inhibit HMG-CoA reductase upstream of cholesterol precursors, suppression of endogenous vitamin D synthesis was historically hypothesized.
- In 14 hypercholesterolemic patients treated with evening pravastatin 20 mg/day for 8 weeks (with 4-week diet run-in and 1-month washout), total and LDL cholesterol dropped significantly (P < 0.01) and HDL-C rose (P < 0.05), while **serum calcium, 25-hydroxyvitamin D, and 1,25-dihydroxyvitamin D showed no significant change** (Montagnani et al., 1994, PMID 7859242).

### 3. Pharmacodynamics: Statin-Associated Muscle Symptoms (SAMS)
- **Observational literature (confounded):** A meta-analysis of 9 cohort studies (n = 2,906) reported lower 25(OH)D in patients with statin-related myopathy (WMD −4.17 ng/mL; 95% CI −7.70 to −0.63; P = 0.021) and a pooled tolerance rate of 89% across 4 supplementation studies (n = 446; P < 0.001) (Hou et al., 2022, PMID 34296397). Similarly, a systematic review found improved statin tolerance in 509 of 606 patients (83.9%; 95% CI 0.81–0.87; I² = 72%) across 7 studies, but explicitly noted that **none were randomized controlled trials**, leaving outcomes vulnerable to placebo and nocebo confounding (Teo et al., 2022, PMID 35768686).
- **Definitive RCT evidence (null):** In the ancillary randomized, double-blind, placebo-controlled VITAL study (NCT01169259; Hlatky et al., 2023, PMID 36416841), 2,083 new statin users (1,033 vitamin D3 2,000 IU/day vs 1,050 placebo; mean age 66.8 ± 6.2 years; 49% women) were followed for 4.8 years. SAMS occurred in **31% vs 31%** (317 vs 325; adjusted OR 0.97, 95% CI 0.80–1.18; P = 0.78), and statin discontinuation due to SAMS occurred in **13% vs 13%** (137 vs 133; adjusted OR 1.04, 95% CI 0.80–1.35; P = 0.78). Results did not differ by pretreatment 25(OH)D (interaction P = 0.83), including <20 ng/mL (28/85 [33%] vs 33/95 [35%]) and <30 ng/mL (88/330 [27%] vs 96/323 [30%]).

### 4. Evidence Gaps & Clinical Framing
- No human RCT specifically evaluated pravastatin plus cholecalciferol for lipid synergy, pharmacokinetic shifts, or pravastatin-only SAMS.
- Co-administration should be discussed with a **physician or pharmacist**, especially for patients taking prescription pravastatin who suspect vitamin D deficiency, consider high-dose supplementation, have renal impairment, or develop unexplained muscle symptoms. Vitamin D3 should not be started solely to prevent statin myalgia, and pravastatin should never be altered or stopped without medical guidance.

```json
{
  "id": "vitamin_d3_plus_pravastatin",
  "pair_a": "Vitamin D3",
  "pair_b": "Pravastatin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pravastatine",
  "name_en": "Vitamin D3 + Pravastatin",
  "subtitle_fr": "Aucune interaction CYP3A4 cliniquement établie ; pas de prévention prouvée des douleurs musculaires en essai randomisé.",
  "subtitle_en": "No established human CYP3A4 interaction; randomized trial data show no benefit for preventing statin muscle symptoms.",
  "verdict_fr": "Association jugée neutre sur le plan pharmacologique (gravité 1/4). Contrairement aux statines lipophiles métabolisées par le CYP3A4 (atorvastatine, simvastatine), la pravastatine échappe à ce métabolisme et n'est pas associée à une interaction pharmacocinétique établie avec la vitamine D3 chez l'humain. La prise de pravastatine n'a pas modifié les taux sériques de 25(OH)D ni de 1,25(OH)2D dans une petite étude clinique. Par ailleurs, si des études observationnelles liaient carence en vitamine D et douleurs musculaires sous statines, le grand essai randomisé VITAL n'a montré aucun bénéfice du cholécalciférol pour prévenir ces symptômes ou l'arrêt des statines, toutes molécules confondues.",
  "verdict_en": "Classified as pharmacologically neutral (severity 1/4). Unlike lipophilic CYP3A4-metabolized statins (atorvastatin, simvastatin), pravastatin bypasses CYP3A4 metabolism and has no established clinically significant pharmacokinetic interaction with vitamin D3 in humans. In a small clinical study, pravastatin did not alter serum 25(OH)D or 1,25(OH)2D concentrations. Although earlier observational studies linked low vitamin D status with statin-associated muscle symptoms (SAMS), the large randomized, double-blind VITAL trial found no benefit of vitamin D3 supplementation for preventing SAMS or statin discontinuation across statin users overall.",
  "mechanism_fr": "La pravastatine est une statine hydrophile non affectée par l'inhibition du CYP3A4 ou du CYP2C9 (contrairement à l'atorvastatine, la simvastatine ou la lovastatine, sensibles au CYP3A4). Son entrée hépatique repose principalement sur les transporteurs OATP (notamment OATP1B1/SLCO1B1), avec excrétion biliaire et rénale. Un travail préclinique (rats mâles et cellules Huh7) suggère que la carence en vitamine D diminue l'expression hépatique de ces transporteurs, tendant à réduire l'exposition hépatique (non significativement) et la réponse lipidique de la pravastatine chez l'animal, sans confirmation clinique chez l'humain. À l'inverse, l'inhibition de l'HMG-CoA réductase ne modifie pas significativement les métabolites circulants de la vitamine D sous pravastatine dans la cohorte humaine disponible.",
  "mechanism_en": "Pravastatin is a hydrophilic statin unaffected by CYP3A4 or CYP2C9 inhibition, unlike CYP3A4 substrates such as atorvastatin, simvastatin, and lovastatin. Its hepatic uptake relies chiefly on organic anion-transporting polypeptides (notably OATP1B1/SLCO1B1), with biliary and renal clearance. Preclinical work in male rats and Huh7 cells suggests that vitamin D deficiency downregulates hepatic OATPs, slightly raising plasma exposure while lowering liver exposure (non-significantly) and lipid-lowering response in rats; human clinical confirmation is lacking. Conversely, HMG-CoA reductase inhibition by pravastatin did not measurably depress circulating vitamin D metabolites in the available human study.",
  "clinical_evidence_fr": "Dans l'essai randomisé double aveugle VITAL (n=2 083 nouveaux utilisateurs de statines, suivi 4,8 ans), le cholécalciférol (2 000 UI/j) n'a ni prévenu les symptômes musculaires (31 % vs 31 %, OR ajusté 0,97 ; IC 95 % 0,80–1,18 ; P=0,78) ni réduit l'arrêt des statines (13 % vs 13 %, OR 1,04 ; P=0,78), y compris lorsque la 25(OH)D initiale était <20 ng/mL (33 % vs 35 %). Cet essai portait sur les statines en général, sans analyse dédiée à la pravastatine. Chez l'humain, une étude sur 14 patients hypercholestérolémiques (pravastatine 20 mg/j, 8 semaines) n'a montré aucune baisse de calcium, 25(OH)D ou 1,25(OH)2D. Les études observationnelles (méta-analyse Hou 2022 : tolérance rapportée à 89 % ; revue Teo 2022 : 83,9 % mais 0 ECR) restent exposées aux biais placebo et nocebo.",
  "clinical_evidence_en": "In the randomized, double-blind VITAL ancillary trial (n=2,083 new statin users, 4.8-year follow-up), cholecalciferol (2,000 IU/day) neither prevented muscle symptoms (31% vs 31%; adjusted OR 0.97, 95% CI 0.80–1.18; P=0.78) nor reduced discontinuation due to muscle symptoms (13% vs 13%; adjusted OR 1.04; P=0.78), including among participants with baseline 25(OH)D <20 ng/mL (33% vs 35%). Notably, VITAL pooled all statins rather than isolating pravastatin. In 14 hypercholesterolemic patients given pravastatin 20 mg/day for 8 weeks, serum calcium, 25(OH)D, and 1,25(OH)2D were unchanged. Earlier observational data (Hou 2022: 89% pooled tolerance; Teo 2022: 83.9% across 7 non-RCTs) remain confounded by placebo and nocebo effects.",
  "guidance_fr": "Discutez systématiquement de toute supplémentation en vitamine D3 avec votre médecin ou votre pharmacien lorsque vous prenez de la pravastatine (médicament sur ordonnance). Les données actuelles n'indiquent pas de contre-indication ni de besoin d'espacer les prises chez l'adulte sans pathologie particulière, mais ne justifient pas non plus la prise de vitamine D3 dans le seul but d'éviter des douleurs musculaires. Ne modifiez et n'interrompez jamais votre pravastatine sans avis médical. En cas de douleurs musculaires inhabituelles, de faiblesse persistante, d'insuffisance rénale ou de souhait de corriger une carence documentée en 25(OH)D, demandez un bilan biologique et un avis professionnel personnalisé.",
  "guidance_en": "Discuss any vitamin D3 supplementation with your physician or pharmacist while taking prescription pravastatin. Current evidence does not indicate a contraindication or a need to separate dosing, nor does it support starting vitamin D3 solely to prevent statin-associated muscle symptoms. Never adjust or discontinue pravastatin without medical advice. If you experience new muscle pain or weakness, have kidney disease, suspect vitamin D deficiency, or are considering high-dose supplementation, ask your clinician or pharmacist whether laboratory testing (such as 25-hydroxyvitamin D or creatine kinase) and individualized monitoring are appropriate.",
  "pmids": [
    "36416841",
    "7859242",
    "35250587",
    "18754003",
    "34296397",
    "35768686",
    "32729746",
    "35152405"
  ],
  "refs": [
    {
      "label": "Hlatky et al. (2023) JAMA Cardiol — VITAL RCT: Vitamin D & SAMS",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36416841/"
    },
    {
      "label": "Montagnani et al. (1994) Clin Ther — Pravastatin & Vitamin D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7859242/"
    },
    {
      "label": "Peng et al. (2022) Front Pharmacol — VD Deficiency & Pravastatin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35250587/"
    },
    {
      "label": "Schwartz (2009) Clin Pharmacol Ther — Vitamin D & Atorvastatin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Hou et al. (2022) Am J Cardiovasc Drugs — VD & Statin Myopathy",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34296397/"
    },
    {
      "label": "Hirota et al. (2020) Expert Opin Drug Metab Toxicol — Statin PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32729746/"
    }
  ]
}
```