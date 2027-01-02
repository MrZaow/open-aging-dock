<!-- task_key=generics_evidence_audit:tiagabine_slow_wave_sleep_in_older_adults | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Verdict: `TIER_4` — Unfavorable Off-Label Risk-Benefit

> **Doctor-discussion summary only (`rx: true`).** Tiagabine is an off-patent Rx anticonvulsant (selective GAT-1 GABA reuptake inhibitor) approved strictly as **adjunctive therapy for partial seizures** (≥12 y). It is **not approved** for insomnia, slow-wave sleep (SWS) enhancement, or longevity. Zero personal dosing advice is provided.

Although tiagabine acutely raises polysomnographic SWS (Stages 3+4), human evidence places it in **`TIER_4`** for off-label sleep or aging use:
- **No chronic trials** (>2 nights in older adults; zero dementia, healthspan, or mortality data).
- **Null traditional efficacy** in the largest elderly RCT (`n=207`, `16553019`), with worse daytime function at 8 mg.
- **Functional gap:** drug-induced SWS cuts REM sleep and phase-locked spindles, failing to aid—and impairing—memory consolidation (`23997364`, `33756282`).
- **Serious off-label hazard:** post-marketing **new-onset seizures and nonconvulsive status epilepticus (SE) in non-epileptic patients** (FDA Feb 2005 alert; `16481654`, `26210064`).

## Landmark Human Trials & Meta-Analysis

| Study (PMID) | Cohort / Design | Duration | Studied Regimens | Key Outcomes |
| :--- | :--- | :--- | :--- | :--- |
| Mathias 2001 (`11182474`) | `n=10` healthy elderly, DB-PC | 1 night | 5 mg vs placebo | ↑SWS, ↑NREM delta EEG, ↑sleep efficiency. |
| Walsh 2005 (`16477953`) | `n=24` older (68 ± 6 y), crossover | 2 nights/arm | 2, 4, 8 mg vs placebo | 4 mg ↑TST, ↓WASO, ↑SWS; 8 mg ↓WASO, ↑SWS (slightly higher CNS AEs); 2 mg null. |
| Roth 2006 (`16553019`) | `n=207` elderly (65–85 y), insomnia | 2 nights | 2, 4, 6, 8 mg vs placebo | 4–8 mg ↑SWS, ↓Stage 1 (`p<0.05`). **Null WASO, LPS, TST, subjective sleep** (`p>0.05`). 2–6 mg placebo-like tolerability; **8 mg worsened subjective TST, function, alertness**. |
| Walsh 2006 (`16260179`) | `n=58` adults (46.6 y), insomnia | Acute | 4–16 mg vs placebo | Dose-dependent ↑SWS%; ↓WASO significant at 16 mg only; residual AEs at 12–16 mg. |
| Walsh 2006 (`17557435`) | `n=232` adults (44.3 y), insomnia | Acute | 4, 6, 8, 10 mg vs placebo | ↑SWS at 6–10 mg (`p<0.01`); ↓Stage 1. **Null WASO, LPS, TST.** 10 mg worsened self-report & psychomotor scores. |
| Feld 2013 (`23997364`) | `n=14` young men (18–28 y), DB-PC | 1 night | 10 mg vs placebo | ↑SWS & `<1 Hz` waves; **↓REM & phase-locked fast (12–15 Hz)/slow (9–12 Hz) spindles**. No declarative gain; **impaired procedural finger tapping**. |
| Yeh 2021 (`33756282`) | Meta-analysis, 18 ASM PSG RCTs | Pooled | Tiagabine subgroup | Confirmed **↑SWS%** and **↓REM%**. |

*Caveat:* Feld (`23997364`) enrolled young men, not older adults; nonetheless, spindle uncoupling undermines equating drug-induced delta power with restorative endogenous SWS.

## Observed Trial Regimens (Descriptive Only)

Sleep trials used acute oral regimens of **2–8 mg nightly (1–2 nights) in older adults** (4–16 mg in younger adults), far below adjunctive epilepsy doses (up to 32–56 mg/day with enzyme inducers, taken with food). Even 8 mg caused next-day impairment in seniors (`16553019`). Research protocols only—not dosing instructions.

## Pharmacokinetics & Hepatic Vulnerability

Bioavailability ~80–90% (take **with food**); **~96% protein bound** (albumin, α1-AGP). Extensive hepatic **CYP3A4** metabolism; **~2% excreted unchanged** (metabolites ~25% urine, ~63% feces). Normal `t1/2` **7–9 h** (**2–3 h** with CYP3A4 inducers: carbamazepine, phenytoin, phenobarbital, St. John's wort). In mild/moderate hepatic impairment (Lau 1997, `9118850`), `Cmax` rose 117→172 ng/mL, `AUC` 396→633–675 ng·h/mL, harmonic-mean `t1/2` **7→12–16 h**, and **unbound fraction rose** with more neurologic AEs (dizziness, tremor, unsteady gait)—key in frail seniors. In silico docking (`34207748`) showed no direct Kv11.1, Nav1.5, or Cav1.2 blockade (not a clinical trial).

## Safety, Contraindications & Lab Monitoring

- **Seizure risk:** Post-marketing reports documented *de novo* seizures and **nonconvulsive SE** (`26210064`) in **non-epileptic patients** treated off-label (FDA Feb 2005 alert; *NEJM* 2006, `16481654`), even at low doses or rapid titration.
- **CNS/class warnings:** Dizziness, nausea, somnolence, fall risk, residual sedation (`16553019`), AED-class **suicidal ideation** warning, and **withdrawal-seizure risk** on abrupt cessation.
- **Contraindications:** Hypersensitivity (FDA/EU); EU/UK SmPCs add **severe hepatic impairment** and **St. John's wort**. Caution in mild/moderate liver disease and with CYP3A4 modulators or CNS depressants.
- **Lab monitoring:** **No routine eGFR, HbA1c, lipid, or K+ panel** is mandated (minimal renal clearance; no major pooled lab signal). Assess baseline **LFTs, albumin**, interactions, **fall risk, neurologic signs, and mood**.

```json
{
  "id": "tiagabine_slow_wave_sleep_in_older_adults",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Tiagabine (sommeil lent profond chez le sujet âgé)",
  "name_en": "Tiagabine (Slow-Wave Sleep in Older Adults)",
  "subtitle_fr": "Inhibiteur de recapture du GABA (GAT-1) — hors AMM, bénéfice/risque défavorable",
  "subtitle_en": "GAT-1 GABA reuptake inhibitor — off-label, unfavorable risk-benefit",
  "verdict_fr": "TIER 4 — Déconseillé hors AMM (risque de crises/mal épileptique, zéro essai long terme)",
  "verdict_en": "TIER 4 — Not recommended off-label (de novo seizure/SE risk, no long-term trials)",
  "profile_fr": "La tiagabine est un antiépileptique générique sur ordonnance (inhibiteur sélectif GAT-1 de la recapture du GABA) autorisé uniquement en association dans les crises partielles (≥12 ans). L'intérêt en longévité venait d'une hausse aiguë du sommeil lent profond (SLP/SWS) à la polysomnographie. Toutefois, hors AMM chez le sujet âgé non épileptique, le rapport bénéfice/risque est jugé défavorable : aucun essai >2 nuits ni donnée clinique dure, suppression du sommeil paradoxal (REM) et des fuseaux couplés à la mémoire, sédation dès 8 mg et alerte FDA sur des crises de novo et états de mal épileptique sans antécédent d'épilepsie. Résumé réservé à la discussion médicale.",
  "profile_en": "Tiagabine is an off-patent Rx anticonvulsant (selective GAT-1 GABA reuptake inhibitor) approved strictly as adjunctive therapy for partial seizures (ages ≥12 y). Longevity interest stemmed from acute polysomnographic slow-wave sleep (SWS) increases. Yet off-label in non-epileptic older adults, the risk-benefit is unfavorable: zero trials beyond 2 nights or hard aging outcomes, suppression of REM sleep and memory-linked spindles, next-day impairment at 8 mg, and an FDA warning for de novo seizures and status epilepticus in non-epileptic patients. Strictly a doctor-discussion summary.",
  "dose_form_fr": "Comprimés oraux sur ordonnance (à prendre avec de la nourriture dans l'indication épilepsie autorisée). Aucune posologie recommandée pour le sommeil ou la longévité — résumé purement descriptif des schémas étudiés : dans les essais aigus chez le sujet âgé (65–85 ans), des doses uniques ou sur 2 nuits de 2, 4, 6 ou 8 mg/soir ont été testées contre placebo (4–16 mg chez l'adulte plus jeune). Dès 8 mg chez la personne âgée, les effets résiduels et l'altération fonctionnelle deviennent significatifs. Ne jamais initier ni interrompre brutalement sans suivi médical (risque de sevrage/crises).",
  "dose_form_en": "Oral Rx tablets (taken with food in the approved epilepsy indication). Zero recommended dosing for sleep or longevity—descriptive summary of studied trial regimens only: acute older-adult trials (ages 65–85 y) tested 2, 4, 6, or 8 mg nightly for 1–2 nights vs placebo (4–16 mg in younger adults). At 8 mg in older adults, residual sedation and functional impairment emerged. Never self-prescribe, titrate, or stop abruptly without medical supervision (withdrawal/seizure risk).",
  "safety_fr": "Alerte FDA (février 2005) et NEJM (2006) : crises convulsives de novo et états de mal épileptique (y compris non convulsifs) chez des patients non épileptiques traités hors AMM, parfois à faibles doses. Effets fréquents : vertiges, nausées, somnolence, troubles de l'équilibre/risque de chute, altération de la vigilance (dès 8 mg chez le sujet âgé) ; risque de classe d'idées suicidaires et crises à l'arrêt brutal. Contre-indications : hypersensibilité (FDA/UE), insuffisance hépatique sévère et millepertuis (RCP européens). Aucun suivi biologique de routine (DFG, HbA1c, lipides, K+) imposé ; surveiller bilan hépatique, albumine, humeur et signes neurologiques.",
  "safety_en": "FDA warning (Feb 2005) & NEJM (2006): new-onset seizures and status epilepticus (including nonconvulsive) reported in non-epileptic patients treated off-label, even at low doses. Common AEs: dizziness, nausea, somnolence, gait/fall risk, impaired next-day alertness (at 8 mg in older adults); AED-class suicidal ideation warning and rebound seizure risk on abrupt withdrawal. Contraindications: hypersensitivity (US/EU), severe hepatic impairment and St. John's wort (EU SmPCs). No routine eGFR, HbA1c, lipid, or K+ panel mandated; assess LFTs, albumin, mood, and neurologic signs.",
  "human_evidence_fr": "Effet aigu sur le marqueur EEG confirmé mais efficacité clinique non démontrée. Chez 10 sujets âgés sains (5 mg, 1 nuit ; Mathias 2001), le SLP et l'efficacité du sommeil augmentent. Chez 24 seniors sains (2–8 mg, 2 nuits ; Walsh 2005), 4 et 8 mg augmentent le SLP et réduisent l'éveil intra-sommeil (WASO). Dans le plus grand ECR gériatrique (n=207, 65–85 ans, insomnie primaire, 2 nuits ; Roth 2006), 4–8 mg augmentent le SLP et réduisent le stade 1 mais échouent sur WASO, latence et temps total de sommeil ; 8 mg dégrade le fonctionnement diurne. La méta-analyse (18 ECR ; Yeh 2021) confirme ↑SLP et ↓REM. Chez 14 jeunes hommes (10 mg ; Feld 2013), le SLP induit réduit les fuseaux couplés et altère la mémoire procédurale.",
  "human_evidence_en": "Acute EEG surrogate signal is consistent, but clinical benefit is unproven. In 10 healthy elderly (5 mg, 1 night; Mathias 2001), SWS and sleep efficiency rose. In 24 healthy older adults (2–8 mg, 2 nights; Walsh 2005), 4–8 mg increased SWS and reduced WASO. In the largest elderly RCT (n=207, ages 65–85 y, primary insomnia, 2 nights; Roth 2006), 4–8 mg raised SWS and cut Stage 1 but failed on WASO, LPS, and TST; 8 mg worsened daily function and alertness. A meta-analysis (18 RCTs; Yeh 2021) confirms ↑SWS% and ↓REM%. In 14 young men (10 mg; Feld 2013), drug-induced SWS suppressed phase-locked spindles and impaired procedural memory.",
  "pk_liver_fr": "Biodisponibilité orale ~80–90 % (prise avec repas), forte liaison aux protéines plasmatiques (~96 %, albumine et α1-glycoprotéine acide). Métabolisme hépatique majeur via CYP3A4 (oxydation et glucuroconjugaison) ; ~2 % excrétés sous forme inchangée (25 % urine, 63 % fèces en métabolites). Demi-vie normale 7–9 h (réduite à 2–3 h par les inducteurs CYP3A4 : carbamazépine, phénytoïne, phénobarbital, millepertuis). En insuffisance hépatique légère à modérée (Lau 1997), l'AUC passe de 396 à 633–675 ng·h/mL, la demi-vie de 7 à 12–16 h et la fraction libre augmente, majorant les effets neurologiques chez le sujet âgé ou hypoalbuminémique.",
  "pk_liver_en": "Oral bioavailability ~80–90% (take with food); ~96% plasma protein bound (albumin, alpha1-AGP). Extensively metabolized hepatically via CYP3A4 (oxidation, glucuronidation); ~2% excreted unchanged (metabolites ~25% urine, ~63% feces). Normal t1/2 is 7–9 h (2–3 h with CYP3A4 inducers such as carbamazepine, phenytoin, phenobarbital, or St. John's wort). In mild-to-moderate hepatic impairment (Lau 1997), AUC rose from 396 to 633–675 ng·h/mL, t1/2 from 7 to 12–16 h, and unbound fraction increased alongside neurologic AEs—elevating toxicity risk in older or hypoalbuminemic adults.",
  "pmids": [
    "11182474",
    "16477953",
    "16553019",
    "17557435",
    "23997364",
    "33756282",
    "16481654",
    "9118850"
  ],
  "refs": [
    {
      "label": "DailyMed — GABITRIL (tiagabine HCl) FDA Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4270cb47-66a9-4672-a7d5-d0554bcfbcf2"
    },
    {
      "label": "Roth et al. (2006) Sleep — Elderly Primary Insomnia RCT (PMID 16553019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16553019/"
    },
    {
      "label": "Walsh et al. (2005) Sleep — Older Adults Dose-Response RCT (PMID 16477953)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16477953/"
    },
    {
      "label": "Feld et al. (2013) Sleep — Memory Consolidation RCT (PMID 23997364)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23997364/"
    },
    {
      "label": "Flowers et al. (2006) NEJM — Off-Label Seizure Activity (PMID 16481654)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16481654/"
    },
    {
      "label": "Yeh et al. (2021) Sleep Med — ASM PSG Meta-Analysis (PMID 33756282)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33756282/"
    }
  ]
}
```