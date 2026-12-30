<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_low_dose_doxepin_1_3_mg | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Low-Dose Doxepin (1–3 mg)

### 1. Verdict & Classification
- **Classification:** `NEUTRAL` (**severity 1 / 4** — benign, no documented direct interaction).
- **Clinical class:** OTC supplement (cholecalciferol, vitamin D3) × prescription hypnotic (low-dose doxepin; 3 mg and 6 mg FDA-approved as Silenor, NDA 022036; 1 mg studied in randomized insomnia trials).
- **Direct pair evidence:** No human pharmacokinetic (PK) or randomized co-administration trials evaluate vitamin D3 with low-dose doxepin. PubMed returned only two incidental co-mention records (`PMID 23837199`: milnacipran serotonin-toxicity case report with multiple baseline drugs; `PMID 31392785`: atopic eczema review citing topical doxepin and prenatal vitamin D separately). Standard interaction references report no direct PK or pharmacodynamic (PD) conflict.

### 2. Pharmacokinetic Evaluation (CYP / UGT / Absorption)
- **Doxepin clearance:** After a single 75 mg oral dose in healthy volunteers (`PMID 12360109`), doxepin showed stereoselective clearance driven mainly by **CYP2D6** (*E*-doxepin: 406 L/h extensive [EM], 247 L/h intermediate [IM], 127 L/h poor metabolizers [PM]) and **CYP2C19** (*Z*-doxepin: 191 L/h EM vs 73 L/h PM), with minor **CYP2C9** (238 L/h in *CYP2C9\*3/\*3*) and CYP1A2 roles. A follow-up study (`PMID 16007002`) showed lower *N*-desmethyldoxepin concentrations in CYP2D6 ultra-rapid metabolizers (p=0.003; active principle AUC trend p=0.07). These studies used 75 mg rather than 1–3 mg, but align with FDA Silenor labeling (t½ ~15.3 h doxepin, ~31 h nordoxepin, followed by glucuronidation and renal excretion).
- **Vitamin D3 / VDR cross-talk:** Calcitriol (1α,25-dihydroxyvitamin D3, 1–10 nM) activates VDR–RXR binding to the intestinal **CYP3A4** ER6 promoter motif in vitro (`PMID 11723248`). Because CYP3A4 is a minor route for doxepin in vivo and cholecalciferol does not meaningfully modulate CYP2D6 or CYP2C19, no clinically relevant metabolic interaction is expected. Silenor does not inhibit human CYP enzymes at low doses (induction potential unknown).
- **Known PK comparator:** Per FDA NDA 022036, clinically relevant low-dose doxepin PK interactions involve CYP2C19/CYP2D6 or multi-enzyme inhibitors such as cimetidine (~2-fold AUC/Cmax increase) and sertraline (+32% Cmax, +21% AUC), not vitamin D3.
- **Meal-timing divergence (practical nuance, not a chemical interaction):** FDA Silenor labeling reports that a high-fat meal raises AUC by **41%**, Cmax by **15%**, and delays Tmax by ~**3 h**, advising not to take Silenor within 3 h of a meal. Conversely, in 50 older adults given 50,000 IU cholecalciferol (`PMID 25441954`), a fat-containing meal (30% kcal as fat) increased peak (12-h) plasma vitamin D3 by **32%** (95% CI 11%–52%; p=0.003) versus a fat-free meal (MUFA:PUFA ratio had no effect).

### 3. Pharmacodynamic Profile & Efficacy Context
- **Low-dose doxepin (1–3 mg):** Acts selectively as a histamine **H1 antagonist**. In a 67-adult crossover PSG trial (`PMID 18041488`), 3 and 6 mg improved primary wake time during sleep, and 1, 3, and 6 mg improved WASO, TST, overall SE, and final-third SE with placebo-like safety. In a 12-week RCT of 240 older adults (`PMID 21102997`), 1 mg (n=77) and 3 mg (n=82) sustained sleep-maintenance gains without significant next-day sedation, anticholinergic effects, memory impairment, weight gain, or complex sleep behaviors. A 9-RCT review (`PMID 25047681`) confirmed small-to-medium benefit for sleep maintenance/duration (not initiation), noting industry sponsorship and limited withdrawal data.
- **Vitamin D3 and sleep:** A 19-study review (`PMID 35268051`; 3 RCTs meta-analyzed) found lower PSQI scores versus placebo (MD −2.33; 95% CI −3.09 to −1.57; p<0.001; I²=0%; moderate certainty), though effects on sleep quantity and disorders varied. Without a combined trial, `SYNERGY` is unproven.

### 4. Safety & Physician/Pharmacist Framing
Any decision involving prescription low-dose doxepin requires discussion strictly with a **physician or pharmacist**, including review of concurrent CYP2C19/CYP2D6 inhibitors, vitamin D status/appropriate dosing, and separating timing (vitamin D3 with a daytime fat-containing meal; prescribed doxepin fasted ≥3 h post-meal at bedtime).

```json
{
  "id": "vitamin_d3_plus_low_dose_doxepin_1_3_mg",
  "pair_a": "Vitamin D3",
  "pair_b": "Low-Dose Doxepin (1–3 mg)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Doxépine faible dose (1–3 mg)",
  "name_en": "Vitamin D3 + Low-Dose Doxepin (1–3 mg)",
  "subtitle_fr": "Aucune interaction directe documentée ; espacer simplement les prises par rapport aux repas.",
  "subtitle_en": "No documented direct PK or PD interaction; separate meal-dependent administration timing.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe ni conflit de sécurité majeur n'est documenté entre la vitamine D3 (cholécalciférol) et la doxépine faible dose (1–3 mg). La classification est NEUTRE (sévérité 1). Toutefois, aucun essai clinique humain n'a évalué l'association conjointe : une synergie sur le sommeil n'est donc pas démontrée. Une nuance pratique existe concernant l'alimentation (repas lipidique favorable à la vitamine D3 contre prise à jeun pour la doxépine). Toute décision thérapeutique relève du médecin ou du pharmacien.",
  "verdict_en": "No direct pharmacokinetic or pharmacodynamic interaction or safety conflict is documented between vitamin D3 (cholecalciferol) and low-dose doxepin (1–3 mg), supporting a NEUTRAL classification (severity 1). Because no human trial has tested the combination together, additive sleep synergy remains unproven. A practical food-effect divergence exists (fat-containing meals aid vitamin D3 absorption, whereas low-dose doxepin requires a fasted stomach). Any prescribing or adjustment decision belongs strictly to a physician or pharmacist.",
  "mechanism_fr": "Les voies métaboliques principales ne se recoupent pas. Chez l'humain (dose testée : 75 mg), la doxépine subit une clairance stéréosélective dominée par CYP2D6 (E-doxépine : 406 vs 127 L/h chez métaboliseurs rapides vs lents) et CYP2C19 (Z-doxépine : 191 vs 73 L/h), avec une contribution mineure de CYP2C9 et CYP1A2, puis glucuronoconjugaison de la nordoxépine. Le calcitriol (1α,25-OH2-D3) active le récepteur VDR–RXR qui induit la transcription de CYP3A4 intestinal in vitro, mais CYP3A4 reste accessoire pour la doxépine in vivo et le cholécalciférol n'inhibe ni n'induit CYP2D6/CYP2C19 de façon cliniquement significative. À 1–3 mg, la doxépine cible sélectivement les récepteurs histaminergiques H1, sans effet anticholinergique ni sérotoninergique notable, ni chevauchement de toxicité connu avec la vitamine D3.",
  "mechanism_en": "Primary clearance pathways do not collide. In human single-dose studies (75 mg), doxepin undergoes stereoselective metabolism driven mainly by CYP2D6 (E-doxepin clearance: 406 vs 127 L/h in extensive vs poor metabolizers) and CYP2C19 (Z-doxepin: 191 vs 73 L/h), with minor CYP2C9 and CYP1A2 roles, followed by glucuronidation of nordoxepin. Although 1α,25-dihydroxyvitamin D3 activates VDR–RXR binding to the intestinal CYP3A4 promoter in vitro, CYP3A4 is a minor route for doxepin in vivo, and cholecalciferol does not meaningfully modulate CYP2D6 or CYP2C19. At 1–3 mg, doxepin acts selectively as a histamine H1 antagonist with minimal anticholinergic, adrenergic, or serotonergic activity, creating no known pharmacodynamic clash with vitamin D3.",
  "clinical_evidence_fr": "Aucun essai humain ni étude pharmacocinétique n'a évalué l'association vitamine D3 + doxépine faible dose : les deux résultats directs PubMed (PMID 23837199, 31392785) sont fortuits (toxicité sérotoninergique au milnacipran en polymédication ; revue sur l'eczéma atopique). Individuellement, des essais randomisés (1, 3 et 6 mg chez l'adulte, n=67 ; 1 et 3 mg sur 12 semaines chez le sujet âgé, n=240) montrent une amélioration du maintien du sommeil sans sédation résiduelle significative ni effets anticholinergiques majeurs ; une revue de 9 ECR confirme cet effet modeste à modéré sur le maintien du sommeil (pas sur l'endormissement). Pour la vitamine D, une méta-analyse de 3 ECR rapporte une baisse du score PSQI (DM −2,33 ; IC95 % −3,09 à −1,57 ; p<0,001 ; I²=0 %, certitude modérée), mais aucune donnée ne valide une synergie co-administrée.",
  "clinical_evidence_en": "No human clinical trial or pharmacokinetic study has evaluated vitamin D3 co-administered with low-dose doxepin; the two direct PubMed hits (PMID 23837199, 31392785) are incidental (a milnacipran serotonin-toxicity case report with multiple baseline drugs, and an atopic eczema review). Individually, randomized trials of doxepin 1–6 mg (adult crossover, n=67) and 1–3 mg over 12 weeks in older adults (n=240) show improved sleep maintenance without significant next-day sedation or anticholinergic burden; a 9-RCT review confirms small-to-moderate benefit for maintenance rather than initiation. Separately, a meta-analysis of 3 RCTs suggests vitamin D lowers PSQI scores (MD −2.33; 95% CI −3.09 to −1.57; p<0.001; I²=0%; moderate certainty). Evidence for combined synergy is absent.",
  "guidance_fr": "Discuter de cette association avec le médecin prescripteur ou le pharmacien, notamment pour vérifier la pertinence de la dose de vitamine D3 et le profil global du traitement (inhibiteurs CYP2C19/CYP2D6 tels que cimétidine ou certains ISRS, qui augmentent l'exposition à la doxépine). Sur le plan pratique, selon les données d'étiquetage FDA (Silenor NDA 022036), un repas riche en graisses majore l'ASC de la doxépine de 41 % et retarde le Tmax d'environ 3 h : elle est généralement prise à jeun (≥3 h après un repas). À l'inverse, l'absorption de la vitamine D3 augmente (+32 % au pic) avec un repas contenant des lipides. Il est donc logique d'évoquer avec le pharmacien un espacement temporel (vitamine D3 au repas diurne ; doxépine au coucher à jeun) sans modifier la prescription seul.",
  "guidance_en": "Review this combination with the prescribing physician or pharmacist, including appropriateness of vitamin D3 supplementation and concurrent CYP2C19/CYP2D6 inhibitors (e.g., cimetidine or certain SSRIs, which raise doxepin exposure). Practically, FDA labeling for Silenor (NDA 022036) notes that a high-fat meal increases doxepin AUC by 41% and delays Tmax by ~3 hours, advising against dosing within 3 hours of a meal to avoid delayed onset or next-day drowsiness. Conversely, a fat-containing meal boosts peak plasma vitamin D3 by 32% (95% CI 11%–52%). Patients can ask their pharmacist about separating timing (vitamin D3 with a daytime fat-containing meal; prescribed doxepin fasted at bedtime). Never adjust a prescription drug without medical advice.",
  "pmids": [
    "18041488",
    "21102997",
    "25047681",
    "12360109",
    "16007002",
    "11723248",
    "35268051",
    "25441954"
  ],
  "refs": [
    {
      "label": "FDA Drugs@FDA — Silenor (doxepin) NDA 022036",
      "url": "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&varApplNo=022036"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "Kirchheiner et al. (2002) — CYP2D6, CYP2C9 & CYP2C19 in doxepin PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12360109/"
    },
    {
      "label": "Thummel et al. (2001) — VDR transcriptional control of CYP3A4",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11723248/"
    },
    {
      "label": "Krystal et al. (2010) — 12-week RCT of doxepin 1–3 mg in elderly insomnia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21102997/"
    },
    {
      "label": "Abboud (2022) — Vitamin D supplementation and sleep meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    }
  ]
}
```