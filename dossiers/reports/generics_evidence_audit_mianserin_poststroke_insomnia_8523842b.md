<!-- task_key=generics_evidence_audit:mianserin_poststroke_insomnia | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Generics Evidence Audit: Mianserin (Poststroke Insomnia)

**Verdict:** `TIER_3` (Cautionary, low-to-moderate human evidence; off-label Rx-only — **doctor-discussion summary ONLY; NO personal dosing or self-medication advice**)

## 1. Regulatory & Off-Label Status
Mianserin (alpha-2, 5-HT2/5-HT3, H1 antagonist) is licensed in parts of Europe (e.g., France: *Athymil*; Belgium/UK/NL: *Tolvon*, *Norval*), Australia, and Japan **solely for major depressive disorder**. It was **never FDA-approved** in the US (mirtazapine is licensed instead). Use for **insomnia or post-stroke insomnia is off-label** everywhere reviewed.

## 2. Human Clinical Trial Evidence
- **Sole Post-Stroke RCT (Palomäki et al.):** Single-center double-blind trial; 100 acute ischemic stroke patients (<71 y) randomized to **observed trial regimen: mianserin 60 mg/day (n=51) vs placebo for 1 year**, plus 6-month follow-up.
  - *Primary trial (JNNP 1999, PMID 10201422):* **Negative.** No reduction in DSM-III-R major depression (6% baseline, 11% at 1 yr, 16% at 18 mo) or improvement in neurological status, Rankin, or Barthel scores. Marginal HAM-D signal only at 2 mo (p=0.05).
  - *Insomnia secondary analysis (Cerebrovasc Dis 2003, PMID 12499712):* Insomnia affected 68% on admission and 49% at 18 mo, assessed **only via 3 HAM-D sleep items** (no PSQI/ISI or polysomnography). At 2 mo, score favored mianserin (1.3 vs 0.8, p=0.02) despite low depression intensity.
- **Combination Trial (1994, PMID 7846193):** 6-wk study (n=20 post-stroke depression) using imipramine (75 mg/d) + mianserin (25 mg/d) vs desipramine (66 mg/d) + mianserin (27 mg/d); cannot isolate monotherapy sleep benefit.
- **Other Insomnia / Sleep Evidence:**
  - *Cochrane 2018 (PMID 29761479):* 23 RCTs (2,806 adults); only **1 RCT** evaluated mianserin vs placebo (unpooled; low-quality evidence overall).
  - *PTSD Sleep RCT (2021, PMID 33529449; 2024 follow-up, PMID 39469959):* 4-arm RCT (n=219 trauma-affected refugees); add-on mianserin had **no significant effect** on PSQI or secondary outcomes (20% adherence).
  - *Post-Stroke Insomnia NMA (2023, PMID 38027586):* 23 RCTs highlighted herbal therapy, zopiclone, acupuncture, rTMS, and dexzopiclone, not mianserin.
- **Longevity Context:** Strictly preclinical (*C. elegans* lifespan extension via transcriptional-drift suppression; Rangaraju et al. 2015, PMID 26623667). **Zero human longevity, mortality, or healthspan RCTs exist.**

## 3. Pharmacokinetics, Aging & CYP2D6 Genetics
- **Age:** Single-dose PK (1983, PMID 6824562) showed half-life nearly tripled in elderly patients (mean 76 y: 27 ± 13.1 h) vs young adults (mean 27 y: 9.6 ± 1.9 h), with oral clearance cut >55%. Steady-state levels in 169 inpatients (1994, PMID 7972855) did not differ by age; neuroleptics raised serum levels.
- **CYP2D6:** 2025 TDM data (Hole & Molden, PMID 40010695, n=474) showed **+80% concentration-to-dose ratio in CYP2D6 PMs** and **+45% in IMs** vs NMs (p<0.001).

## 4. Safety, Contraindications & Lab Monitoring
- **Hematologic Risk:** Idiosyncratic agranulocytosis/neutropenia (usually weeks 4-6, higher in elderly). Swedish reporting (1985-1994, PMID 8987240) flagged elevated risk vs sales; UK monitoring (n=26,781, PMID 2898709) estimated leukopenia ~1/10,000-1/100,000 with **lower overdose lethality than amitriptyline** (0 deaths alone vs 4; 0/92 vs 56/246 ICU admissions).
- **Cardiac / CNS / Sleep:** Low-affinity hERG blockade (IC50 3.2 µM, PMID 18458880) and QTc/QTD prolongation (2019, PMID 30808123, n=378); sedation, falls, rare hepatotoxicity, and **new-onset N2 sleepwalking** on video-PSG at an observed 7.5 mg nightly dose in a 76-year-old man (2026, PMID 43260255).
- **Contraindications (EU SmPCs):** Hypersensitivity, mania, severe hepatic impairment, breastfeeding, recent/concomitant MAOIs.
- **Lab Monitoring (physician discussion):** **CBC with differential** every 4 wk for the first 3 mo (stop immediately + urgent CBC if fever, sore throat, or stomatitis); **LFTs, eGFR**, **K+/Mg2+ and ECG/QTc** if cardiac/QT risk; **weight, HbA1c, and lipids** during prolonged therapy.

## 5. Grading Rationale (`TIER_3`)
One transient 2-mo secondary sleep-item signal inside a negative 100-patient post-stroke trial, null PTSD sleep RCTs, zero human longevity data, off-label status, CYP2D6 sensitivity, and CBC monitoring burden justify `TIER_3` (cautionary discussion option only). Lower overdose lethality vs TCAs precludes a `TIER_4` safety rejection.

```json
{
  "id": "mianserin_poststroke_insomnia",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Miansérine (insomnie post-AVC)",
  "name_en": "Mianserin (Poststroke Insomnia)",
  "subtitle_fr": "Antidépresseur tétracyclique hors AMM — signal post-AVC limité, vigilance hématologique",
  "subtitle_en": "Off-label tetracyclic antidepressant — limited post-stroke signal, CBC vigilance required",
  "verdict_fr": "Preuve humaine faible à modérée (niveau 3) : bénéfice transitoire à 2 mois dans une seule analyse secondaire post-AVC, usage hors AMM et suivi hématologique strict à discuter avec un médecin.",
  "verdict_en": "Low-to-moderate human evidence (Tier 3): transient 2-month sleep-item signal in one secondary post-stroke analysis, off-label status, and strict CBC monitoring to discuss with a physician.",
  "profile_fr": "La miansérine est un antidépresseur tétracyclique antagoniste des récepteurs alpha-2, 5-HT2/5-HT3 et H1 (effet sédatif), autorisé en Europe (ex. Athymil, Tolvon) pour le seul épisode dépressif majeur et jamais approuvé par la FDA aux États-Unis. Son usage dans l’insomnie post-AVC est strictement hors AMM. L’intérêt géroscientifique repose uniquement sur des modèles précliniques (allongement de la longévité chez C. elegans via réduction de la dérive transcriptionnelle), sans aucune donnée de longévité humaine. Fiche informative destinée uniquement à une discussion médicale.",
  "profile_en": "Mianserin is a tetracyclic antidepressant acting as an alpha-2, 5-HT2/5-HT3, and H1 receptor antagonist (sedating profile), licensed in Europe (e.g., Athymil, Tolvon) solely for major depressive disorder and never FDA-approved in the United States. Its use for post-stroke insomnia is strictly off-label. Geroscience interest stems purely from preclinical models (lifespan extension in C. elegans via attenuation of transcriptional drift), with zero human longevity data. Informational summary for physician discussion only.",
  "dose_form_fr": "Formes sur ordonnance (comprimés pelliculés, selon pays européens). Aucun schéma posologique personnel n’est recommandé ici. Dans l’unique essai post-AVC (Palomäki 1999/2003, n=100, AVC ischémique aigu <71 ans), le schéma étudié était de 60 mg/jour pendant 1 an face au placebo. Un essai combiné antérieur (1994, dépression post-AVC) a étudié des doses flexibles moyennes de 25–27 mg/jour avec un tricyclique. Un cas gériatrique récent (2026) a rapporté un somnambulisme dès 7,5 mg/nuit. Toute décision relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Prescription-only oral tablets (where licensed outside the US). No personal dosing advice is provided here. In the sole post-stroke RCT (Palomäki 1999/2003, n=100, acute ischemic stroke age <71 y), the observed trial regimen was 60 mg/day for 1 year versus placebo. An earlier combination study (1994, post-stroke depression) evaluated flexible mean adjunct doses of 25–27 mg/day with a tricyclic. A 2026 geriatric case report noted sleepwalking at 7.5 mg nightly. Any regimen decision rests strictly with a licensed physician.",
  "safety_fr": "Risque rare mais grave d’agranulocytose/neutropénie (surtout semaines 4 à 6 et chez le sujet âgé) : la pharmacovigilance suédoise signale un surrisque rapporté aux ventes, tandis qu’une cohorte britannique (n=26 781) estime la leucopénie vers 1/10 000 à 1/100 000 (toxicité en surdosage inférieure à l’amitriptyline). Autres risques : sédation, chutes, QTc/QTD allongés, hépatotoxicité rare, somnambulisme (cas 2026 à 7,5 mg). Contre-indications : hypersensibilité, manie, insuffisance hépatique sévère, allaitement, IMAO. Suivi : NFS toutes les 4 semaines pendant 3 mois (arrêt et NFS urgents si fièvre/angine/stomatite), bilan hépatique, eGFR, K+/Mg2+/ECG si risque QT, HbA1c/lipides si traitement prolongé.",
  "safety_en": "Rare but serious idiosyncratic agranulocytosis/neutropenia (typically weeks 4–6, higher in older adults): Swedish pharmacovigilance flags an elevated risk relative to sales, while a UK cohort (n=26,781) estimates leukopenia at ~1 in 10,000 to 1 in 100,000 (with markedly lower overdose lethality than amitriptyline). Other risks: sedation, falls, QTc/QT-dispersion prolongation, rare hepatotoxicity, and new-onset sleepwalking (2026 case at 7.5 mg). Contraindications: hypersensitivity, mania, severe hepatic impairment, breastfeeding, MAOIs. Monitoring: CBC every 4 weeks for 3 months (urgent stop/CBC for fever, sore throat, stomatitis), LFTs, eGFR, K+/Mg2+/ECG if QT risk, HbA1c/lipids in prolonged therapy.",
  "human_evidence_fr": "Un seul ECR en double aveugle (Palomäki 2003, n=100, analyse secondaire de l’essai négatif JNNP 1999) a évalué la miansérine (60 mg/jour vs placebo, 1 an + 6 mois de suivi) après AVC ischémique. L’insomnie (mesurée uniquement par les 3 items sommeil du HAM-D, sans PSQI/ISI ni polysomnographie) touchait 68 % des patients à l’admission et 49 % à 18 mois ; à 2 mois, le score différait en faveur de la miansérine (1,3 vs 0,8 ; p=0,02), mais la prévention de la dépression post-AVC et la récupération fonctionnelle (Rankin/Barthel) étaient négatives. La revue Cochrane 2018 n’identifie qu’un seul ECR miansérine pour l’insomnie. Un ECR de 2021 (n=219 réfugiés TSPT) n’a montré aucun effet significatif sur le sommeil (adhésion : 20 %).",
  "human_evidence_en": "Only one double-blind RCT (Palomäki 2003, n=100; secondary analysis of the negative 1999 JNNP trial) tested mianserin (60 mg/day vs placebo, 1 yr + 6-mo follow-up) after ischemic stroke. Insomnia (assessed solely via 3 HAM-D sleep items, without PSQI/ISI or polysomnography) affected 68% on admission and 49% at 18 mo; scores differed at 2 mo favoring mianserin (1.3 vs 0.8; p=0.02), yet depression prevention and Rankin/Barthel functional outcomes were negative. The 2018 Cochrane review found only 1 mianserin insomnia RCT vs placebo. A 2021 RCT in 219 trauma-affected refugees with PTSD showed no significant sleep benefit (20% adherence).",
  "pk_liver_fr": "Métabolisme hépatique stéréosélectif impliquant notamment CYP2D6 (et contributions CYP1A2/CYP3A4). Une étude de suivi thérapeutique de 2025 (n=474) révèle un ratio concentration/dose supérieur de 80 % chez les métaboliseurs lents CYP2D6 et de 45 % chez les intermédiaires vs normaux (p<0,001). Chez le sujet âgé, la clairance orale apparente peut chuter de plus de moitié avec une demi-vie triplée (9,6 h chez le jeune vs 27 h chez l’âgé dans l’étude PK 1983), bien que les concentrations moyennes à l’équilibre n’aient pas différé selon l’âge dans une cohorte de 169 patients (1994). Contre-indiqué en insuffisance hépatique sévère ; prudence rénale (eGFR) et polymédication (neuroleptiques, inhibiteurs CYP2D6).",
  "pk_liver_en": "Undergoes stereoselective hepatic metabolism with major CYP2D6 involvement (plus CYP1A2/CYP3A4). A 2025 therapeutic drug monitoring study (n=474) showed 80% higher mianserin concentration-to-dose ratios in CYP2D6 poor metabolizers and 45% higher in intermediate metabolizers vs normal metabolizers (p<0.001). Classic PK data (1983) reported terminal half-life nearly tripling in older adults (9.6 h vs 27 h) with oral clearance cut by >55%, though steady-state levels did not differ by age in 169 inpatients (1994). Contraindicated in severe hepatic impairment; exercise caution with reduced eGFR, antipsychotics, and CYP2D6 inhibitors.",
  "pmids": [
    "12499712",
    "10201422",
    "29761479",
    "33529449",
    "40010695",
    "8987240",
    "2898709",
    "43260255"
  ],
  "refs": [
    {
      "label": "Palomäki et al., Cerebrovasc Dis 2003 (PMID 12499712)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12499712/"
    },
    {
      "label": "Palomäki et al., JNNP 1999 (PMID 10201422)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10201422/"
    },
    {
      "label": "Everitt et al., Cochrane Rev 2018 (PMID 29761479)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29761479/"
    },
    {
      "label": "Sandahl et al., J Sleep Res 2021 (PMID 33529449)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33529449/"
    },
    {
      "label": "Hole & Molden, Basic Clin Pharmacol Toxicol 2025 (PMID 40010695)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40010695/"
    },
    {
      "label": "Inman, Lancet 1988 — Blood disorders & overdose (PMID 2898709)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2898709/"
    }
  ]
}
```