<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_nortriptyline_post_stroke_depression | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Synthesis: Vitamin D3 + Nortriptyline (Post-Stroke Depression)

### Verdict: NEUTRAL (Severity 1/4)
No clinically confirmed pharmacokinetic (PK) or pharmacodynamic (PD) drug-drug interaction exists between standard cholecalciferol (vitamin D3) and nortriptyline. Equally, no dedicated human randomized controlled trial (RCT) demonstrates adjunctive synergy for this specific pair in post-stroke depression (PSD). Note that the pre-fetched PubMed hit (PMID 40978493, *Front Pharmacol* 2025) is a migraine prophylaxis network meta-analysis and does not evaluate vitamin D3 + nortriptyline interactions or PSD outcomes.

### 1. Pharmacokinetic & Metabolic Pathways
- **Nortriptyline clearance (CYP2D6-dominant):** Nortriptyline is metabolized mainly by CYP2D6 (polymorphic, non-inducible), with minor CYP3A4 contribution. Both CPIC (PMID 27997040) and the DPWG 2026 guideline (PMID 41526670) base dose adjustments on CYP2D6 phenotype (DPWG: 40% of normal dose in poor metabolizers, 60% in intermediate, and 1.7× in ultra-rapid metabolizers).
- **Vitamin D3 / VDR × CYP3A4:** Experimental studies show the vitamin D receptor (VDR) up-regulates intestinal and hepatic CYP3A4 transcription (PMID 22903070), and a systematic review of human drug–vitamin D interactions noted reduced atorvastatin concentrations with concurrent vitamin D (PMID 23307906). Because CYP3A4 is only a minor pathway for nortriptyline and CYP2D6 is non-inducible, clinically relevant changes in nortriptyline exposure from standard cholecalciferol are unlikely, though high-dose clinical PK studies are lacking.
- **Potential reverse direction (TCAs → active vitamin D):** In a cross-sectional study of 355 depressed older adults and 124 controls (PMID 24736799), tricyclic antidepressant (TCA) use was the only depression variable correlated with lower biologically active 1,25-(OH)2D3 (Cohen's d = 0.86, 95% CI 0.53–1.19, P < 0.001) without affecting 25-(OH)D3 precursor levels, suggesting possible modulation of 1α-hydroxylase and/or 24-hydroxylase. This observational signal does not establish causation.
- **Absorption / chelation:** No chelation or mutual absorption antagonism is established.

### 2. Clinical Evidence in Post-Stroke Depression & General Depression
- **Nortriptyline in PSD:** A classic double-blind RCT (PMID 6141377, *Lancet* 1984, n = 34) found superior improvement with nortriptyline over placebo, with responders within the therapeutic serum range. A 2018 network meta-analysis (14 trials, n = 949, PMID 29742266) also found nortriptyline superior to placebo (SMD −1.25, 95% CI −2.46 to −0.04). Geriatric PSD reviews (PMID 38396311) emphasize TCA tolerability concerns (anticholinergic, orthostatic, cardiac).
- **Vitamin D status in PSD (mixed observational data):** Two meta-analyses—PMID 39179523 (2025, 7 Chinese cohorts, n = 3,537; <50 vs ≥75 nmol/L OR = 3.59, 95% CI 2.05–6.27; WMD = −14.97 nmol/L) and PMID 36875853 (2023, 7 studies, n = 1,580; OR = 3.25, 95% CI 1.57–6.69, I² = 78.7%)—link low 25(OH)D to PSD. A 2026 prospective cohort of older adults with AF-associated stroke (PMID 42542873, n = 802) associated each 10 ng/mL lower 25(OH)D with worse 3-month mRS shift (OR 1.17) and lower BI (β −3.9), while 25(OH)D <20 ng/mL correlated with depressive symptoms (OR 1.54) and low 25(OH)D predicted first fall (HR 1.29). A 2026 translational study (PMID 42061208, n = 390 + rat PSD model) implicated an IL-6/BDNF mediation pathway. Conversely, a propensity-matched US TriNetX retrospective cohort (PMID 37599698, n = 758/group) found no significant association at 3 months (HR = 1.258, p = 0.358) or 12 months (HR = 1.210, p = 0.364), underscoring confounding and heterogeneity.
- **Vitamin D3 in general depression (indirect):** WFSBP/CANMAT 2022 guidelines (PMID 35311615) issue only a weak adjunctive recommendation (+) for vitamin D in unipolar depression. A 2024 dose-response meta-analysis of 31 RCTs (PMID 39552387, n = 24,189) found modest short-term reductions per 1,000 IU/day (SMD −0.32 overall; −0.57 in symptomatic subsets) that attenuated beyond 24 weeks.

### 3. Safety & Physician-Discussion Framing
Because nortriptyline is a narrow-therapeutic-index prescription TCA carrying elevated fall risk in older adults (PMID 29402652, TCAs adjusted OR 1.41, 95% CI 1.07–1.86), any post-stroke vitamin D3 supplementation should be discussed with the prescribing physician or pharmacist. Key review points include: (1) whether serum 25(OH)D testing is warranted; (2) co-prescribed thiazide diuretics plus calcium/vitamin D, which may cause hypercalcemia in older or renally impaired adults (PMID 23307906); and (3) routine nortriptyline monitoring (serum levels, CYP2D6 status if available, anticholinergic, orthostatic, and cardiac risks). No personal dosing advice is provided; never modify nortriptyline without medical supervision.

```json
{
  "id": "vitamin_d3_plus_nortriptyline_post_stroke_depression",
  "pair_a": "Vitamin D3",
  "pair_b": "Nortriptyline (post-stroke depression)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Nortriptyline (dépression post-AVC)",
  "name_en": "Vitamin D3 + Nortriptyline (post-stroke depression)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique majeure démontrée ; preuve directe de synergie absente en dépression post-AVC.",
  "subtitle_en": "No major pharmacokinetic or pharmacodynamic interaction established; direct clinical proof of synergy in post-stroke depression is lacking.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) sur le plan des interactions directes : aucune étude clinique ni mécanisme établi ne démontre d'interaction pharmacocinétique ou pharmacodynamique cliniquement significative entre le cholécalciférol standard et la nortriptyline. La preuve d'une synergie antidépressive dédiée à la dépression post-AVC (DPA) manque toutefois. Un signal observationnel relie les antidépresseurs tricycliques (ATC) à une baisse de la 1,25-(OH)2D3 active, sans lien causal prouvé. La nortriptyline étant un médicament sur ordonnance à marge thérapeutique étroite chez le sujet post-AVC, toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified NEUTRAL (severity 1/4) for direct drug-drug interaction risk: no clinical study or established mechanism shows a clinically meaningful pharmacokinetic or pharmacodynamic interaction between standard cholecalciferol and nortriptyline. However, direct evidence of adjunctive antidepressant synergy specifically in post-stroke depression (PSD) is lacking. One observational study links tricyclic antidepressants (TCAs) to lower active 1,25-(OH)2D3 without proving causation. Because nortriptyline is a narrow-therapeutic-index prescription drug in post-stroke patients, any vitamin D3 use should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "La nortriptyline est métabolisée principalement par le CYP2D6 (voie polymorphique non inductible ; recommandations DPWG 2026 : 40 % de la dose chez les métaboliseurs lents, 60 % chez les intermédiaires, 1,7× chez les ultra-rapides) et seulement accessoirement par le CYP3A4. Le récepteur de la vitamine D (VDR) peut augmenter la transcription intestinale et hépatique du CYP3A4 in vitro (interaction déjà observée avec l'atorvastatine), mais aucun impact clinique sur la clairance de la nortriptyline n'est documenté. Aucune chélation, compétition d'absorption ni synergie sérotoninergique ou arythmogène directe n'est connue. À l'inverse, une étude transversale (n = 479) associe les ATC à une baisse de la 1,25-(OH)2D3 active (d = 0,86) sans baisse de la 25-(OH)D3, suggérant une possible modulation de la 1α-hydroxylase ou de la 24-hydroxylase.",
  "mechanism_en": "Nortriptyline undergoes primary clearance via CYP2D6 (a polymorphic, non-inducible enzyme; DPWG 2026 guidance lists 40% dose in poor metabolizers, 60% in intermediate, and 1.7× in ultra-rapid metabolizers), with only minor CYP3A4 involvement. Although the vitamin D receptor (VDR) up-regulates intestinal and hepatic CYP3A4 transcription in experimental models (with decreased atorvastatin levels reported clinically), no clinical impact on nortriptyline exposure is established. No chelation, absorption interference, or direct serotonergic or arrhythmogenic synergy is known. Conversely, a cross-sectional study (n = 479) found TCA use associated with lower active 1,25-(OH)2D3 (d = 0.86) without lower 25-(OH)D3, suggesting possible modulation of 1α-hydroxylase and/or 24-hydroxylase.",
  "clinical_evidence_fr": "Aucun essai randomisé (ECR) n'a évalué l'ajout de vitamine D3 à la nortriptyline dans la DPA. La nortriptyline dispose d'un ECR historique en double aveugle dans la DPA (Lancet 1984, n = 34 : amélioration significative vs placebo dans la fenêtre thérapeutique). Pour la vitamine D3, une méta-analyse d'études observationnelles en phase aiguë d'AVC (2025, 7 études chinoises, n = 3 537) associe la carence (<50 nmol/L) à un risque accru de DPA (OR 3,59 ; IC95 % 2,05–6,27), mais une cohorte américaine appariée TriNetX (2023, n = 758/groupe) ne retrouve aucun lien significatif à 3 mois (HR 1,258 ; p = 0,358) ni à 12 mois (HR 1,210 ; p = 0,364). Dans la dépression unipolaire générale, les recommandations WFSBP/CANMAT 2022 n'accordent à la vitamine D qu'un soutien adjuvant faible (+).",
  "clinical_evidence_en": "No randomized controlled trial (RCT) has directly tested vitamin D3 combined with nortriptyline in PSD. Nortriptyline itself demonstrated efficacy in a classic double-blind PSD RCT (Lancet 1984, n = 34; responders had serum levels within the therapeutic range). For vitamin D3, a 2025 meta-analysis of acute-phase stroke observational studies (7 Chinese cohorts, n = 3,537) linked deficiency (<50 nmol/L) to higher PSD odds (OR 3.59; 95% CI 2.05–6.27), yet a US propensity-matched TriNetX cohort (2023, n = 758/group) found no significant link at 3 months (HR 1.258, p = 0.358) or 12 months (HR 1.210, p = 0.364). For general unipolar depression, WFSBP/CANMAT 2022 guidelines assign vitamin D only a weak (+) adjunctive recommendation.",
  "guidance_fr": "Avant d'associer de la vitamine D3 à la nortriptyline après un AVC, discuter impérativement avec le médecin prescripteur ou le pharmacien : aucune automédication à forte dose ni ajustement de l'antidépresseur sans avis médical. Le clinicien pourra vérifier la pertinence d'un dosage sanguin de la 25-(OH)D3 (fréquemment basse après un AVC), contrôler le traitement concomitant — notamment les diurétiques thiazidiques associés au calcium et à la vitamine D (risque d'hypercalcémie chez la personne âgée ou insuffisante rénale) — et surveiller la tolérance propre de la nortriptyline (suivi des taux sériques, profil CYP2D6 si disponible, effets anticholinergiques, hypotension orthostatique et risque de chute). Ne jamais modifier ni arrêter la nortriptyline de sa propre initiative.",
  "guidance_en": "Before adding vitamin D3 to nortriptyline after a stroke, discuss with the prescribing physician or pharmacist; avoid unsupervised high-dose supplementation or antidepressant changes. Clinicians can decide whether baseline serum 25(OH)D testing is warranted (deficiency is common post-stroke), review co-medications—particularly thiazide diuretics combined with calcium and vitamin D, which may cause hypercalcemia in older adults or those with impaired kidney function—and monitor nortriptyline-specific risks (therapeutic drug monitoring, CYP2D6 status if available, anticholinergic burden, orthostatic hypotension, and falls). Never adjust or stop nortriptyline without direct medical supervision.",
  "pmids": [
    "24736799",
    "22903070",
    "23307906",
    "41526670",
    "6141377",
    "39179523",
    "37599698",
    "35311615"
  ],
  "refs": [
    {
      "label": "DPWG 2026 - CYP2D6/CYP2C19 & TCAs (PMID 41526670)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41526670/"
    },
    {
      "label": "Transl Psychiatry 2014 - TCAs & 1,25-(OH)2D3 (PMID 24736799)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24736799/"
    },
    {
      "label": "Nutr Clin Pract 2013 - Drug-Vitamin D Interactions (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Lancet 1984 - Nortriptyline in Post-Stroke Depression (PMID 6141377)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6141377/"
    },
    {
      "label": "J Geriatr Psychiatry Neurol 2025 - Vitamin D & PSD Meta-Analysis (PMID 39179523)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39179523/"
    },
    {
      "label": "Front Nutr 2023 - TriNetX VDD & PSD Cohort (PMID 37599698)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37599698/"
    }
  ]
}
```