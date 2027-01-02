<!-- task_key=generics_evidence_audit:opipramol_somatoform_anxiety_disorders | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Clinical & Translational Audit: Opipramol (Somatoform & Anxiety Disorders)

> **Doctor-discussion summary only (`rx: true`).** Prescription-only; **not** for self-medication or longevity repurposing. All regimens cited are **observed clinical trial regimens**, never personal dosing instructions.

### 1. Verdict: TIER 3 (Insufficient Longevity Evidence; Mixed Disease-Specific RCTs)
Opipramol is an off-patent dibenzazepine derivative structurally related to imipramine, yet it lacks serotonin/norepinephrine reuptake inhibition and acts primarily as a sigma-1/sigma-2 receptor ligand with potent H1 antagonism and weaker 5-HT2A/D2 blockade (PMID: 11199949, 28320023). Approved in Germany and Poland for generalized anxiety disorder (GAD) and somatoform disorders, it has **zero human RCTs evaluating longevity, healthspan, frailty, or aging biomarkers**. Observed lower mortality in a large older-adult cohort is likely confounded by indication, and Germany's **PRISCUS 2.0** flags opipramol as a **Potentially Inappropriate Medication (PIM)** in adults aged >=65 years.

### 2. Landmark Human Clinical Evidence
- **Somatoform disorders (ICD-10 F45) — Volz et al., 2000 (PMID: 10793324):** 6-week multicenter, double-blind, placebo-controlled RCT (`n = 200`; observed trial regimen: `200 mg/day` vs placebo). Superior on the primary HAMA somatic subscore and most secondary endpoints; similar adverse-event counts between arms.
- **GAD — Möller et al., 2001 (PMID: 11199949):** 28-day multicenter, double-blind RCT (`n = 307` after 7-day placebo washout; observed regimens: opipramol `200 mg/day`, alprazolam `2 mg/day`, or placebo). Global improvement: `63%` (opipramol) and `64%` (alprazolam) vs `47%` (placebo; `p < 0.05` on adjusted HAMA total score), with less apparent sedation than alprazolam.
- **GAD active comparator — Boerner et al., 2003 (PMID: 12807341):** 8-week double-blind RCT (`n = 129`, ITT `n = 127`, no placebo arm; observed regimens: opipramol `100 mg/day`, buspirone `10 mg/day`, or Kava-Kava LI 150 `400 mg/day`). ~`75%` responders and ~`60%` remission across arms, no between-group differences.
- **Anxiety meta-analysis (counter-evidence) — Bandelow et al., 2015 (PMID: 25932596):** Across `234` RCTs (`n = 37,333`; panic, GAD, social phobia), direct drug-vs-control comparisons found every tested medication **except citalopram, opipramol, and moclobemide** significantly superior to placebo.
- **Preoperative sleep — Hueppe et al., 2011 (PMID: 21577010):** Double-blind RCT (`n = 72` females; single evening pre-surgery `100 mg`, `150 mg`, or placebo). Subjective sleep quality improved (`p < 0.001`), STAI-X1 anxiety decreased marginally, and no adverse events occurred.
- **Mortality cohort (>=65 y) — Kollhorst et al., 2019 (PMID: 30986235):** GePaRD cohort (`n = 376,846`, `27,019` deaths; overall `119.7`/1,000 person-years). Opipramol (`n = 52,346`, `794` deaths, `16,400` person-years; crude rate `48.4`/1,000 PY) vs citalopram showed HRs of `0.57` (95% CI `0.53–0.61`, primary adjusted), `0.57` (`0.51–0.63`, cancer excluded), and `0.71` (`0.65–0.76`, HdPS-adjusted; all `p < .001`). Authors caution attenuation toward the null indicates residual confounding by indication.
- **Preclinical context:** Ex vivo human adipocytes show micromolar–millimolar antilipolytic effects (PMID: 32151075), and rodent adipocytes/islets show acute inhibition of lipogenesis and insulin secretion at `100 µM` (PMID: 36821072)—far above human therapeutic plasma peaks.

### 3. Pharmacokinetics, Monitoring & Safety
- **PK (PMID: 12642963, 28320023):** Bioequivalent tablets/solution; `Cmax ~13–15 ng/mL` (`50 mg`) and `28 ng/mL` (`100 mg`), `Tmax ~3 h`, `AUC ~170` / `~320 ng·h/mL`, terminal `t1/2 ~11 h`. Extensive hepatic metabolism (primarily **CYP2D6**); metabolites predominantly renally cleared.
- **Contraindications & risks (SmPC):** Hypersensitivity; acute alcohol/sedative/psychotropic intoxication; acute urinary retention or prostatic hypertrophy with residual urine; untreated narrow-angle glaucoma; paralytic ileus; higher-grade AV block or diffuse conduction defects; MAO inhibitors; manifest hepatic or renal impairment. **PRISCUS 2.0 PIM** (>=65 y: anticholinergic load, sedation, delirium, orthostatic hypotension, falls). Rare risks: agranulocytosis/leukopenia, acute hepatitis (PMID: 9754852), manic switch, lowered seizure threshold, non-causal FAERS cataract signal (PMID: 39757482). Overdose can be severe/fatal (PMID: 17618448).
- **Lab & clinical monitoring:** AST/ALT, eGFR/creatinine, `K+` and ECG (AV/QTc) in cardiac risk or QT-drug co-therapy, CBC if fever/sore throat/infection, and orthostatic BP/fall review in older adults.
- **Regulatory & off-label status:** Approved in Germany/Poland (GAD, somatoform disorders); **not FDA-approved** (US) and **no longer marketed in France**. Longevity, anti-aging, and sleep-bruxism uses are **off-label/unproven**.

```json
{
  "id": "opipramol_somatoform_anxiety_disorders",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Opipramol (troubles somatoformes et anxiété)",
  "name_en": "Opipramol (Somatoform & Anxiety Disorders)",
  "subtitle_fr": "Ligand sigma-1/2 atypique (sur ordonnance) — hors indication longévité, absent aux États-Unis et en France",
  "subtitle_en": "Atypical sigma-1/2 ligand (Rx-only) — unproven for longevity, unavailable in US and France",
  "verdict_fr": "Niveau 3 — Preuves cliniques modérées/mixtes dans le trouble somatoforme et le TAG, mais aucune donnée d'essai sur la longévité humaine. Signal de mortalité observationnel probablement confondu et classement PIM (PRISCUS 2.0) chez les >=65 ans : non recommandé pour l'anti-âge.",
  "verdict_en": "Tier 3 — Moderate/mixed RCT support in somatoform disorder and GAD, but zero human longevity trials. Observational mortality association is likely confounded by indication, and PRISCUS 2.0 flags it as potentially inappropriate in adults >=65: not supported for longevity repurposing.",
  "profile_fr": "Dérivé tricyclique dibenzazépine développé dans les années 1960, structurellement proche de l'imipramine mais sans inhibition de la recapture de la sérotonine ni de la noradrénaline. Son profil repose sur une forte affinité pour les récepteurs sigma-1 et sigma-2, un antagonisme H1 prononcé et un blocage plus faible 5-HT2A/D2. Approuvé sur ordonnance en Allemagne et en Pologne pour le trouble anxieux généralisé (TAG) et les troubles somatoformes, il n'est pas approuvé par la FDA américaine et n'est plus commercialisé en France. Son utilisation pour la longévité, la sénescence cellulaire ou le bruxisme reste purement hors AMM et non démontrée. Résumé réservé au dialogue médical.",
  "profile_en": "Dibenzazepine tricyclic derivative developed in the 1960s, structurally related to imipramine yet devoid of serotonin or norepinephrine reuptake inhibition. Its pharmacodynamics combine high affinity for sigma-1 and sigma-2 receptors with pronounced H1 antagonism and weaker 5-HT2A/D2 blockade. Prescription-approved in Germany and Poland for generalized anxiety disorder (GAD) and somatoform disorders, it is not FDA-approved in the United States and is no longer marketed in France. Any longevity, cellular-aging, or sleep-bruxism use remains off-label and unproven. Intended strictly as a physician-discussion summary.",
  "dose_form_fr": "Comprimés pelliculés ou dragéifiés (bioéquivalents à une solution aqueuse). Schémas observés uniquement dans les essais cliniques (AUCUN conseil de posologie personnelle) : 200 mg/jour pendant 6 semaines dans le trouble somatoforme (PMID 10793324) et 28 jours dans le TAG (PMID 11199949) ; 100 mg/jour pendant 8 semaines contre comparateurs actifs dans le TAG (PMID 12807341) ; prise vespérale unique de 100 ou 150 mg avant chirurgie élective (PMID 21577010). L'initiation, l'adaptation (notamment hépatique, rénale ou gériatrique) et l'arrêt relèvent exclusivement du médecin prescripteur.",
  "dose_form_en": "Film-coated or sugar-coated tablets (bioequivalent to aqueous solution). Regimens observed strictly in published clinical trials (NOT personal dosing guidance): 200 mg/day for 6 weeks in somatoform disorder (PMID 10793324) and 28 days in GAD (PMID 11199949); 100 mg/day for 8 weeks versus active comparators in GAD (PMID 12807341); single evening doses of 100 mg or 150 mg before elective surgery (PMID 21577010). Initiation, titration (especially in hepatic, renal, or older-adult contexts), and discontinuation belong solely to the prescribing clinician.",
  "safety_fr": "Contre-indications SmPC : hypersensibilité, intoxication aiguë (alcool, sédatifs, psychotropes), rétention urinaire aiguë ou hypertrophie prostatique avec résidu, glaucome à angle fermé non traité, iléus paralytique, bloc AV de haut degré ou troubles sévères de la conduction, IMAO concomitants, insuffisance hépatique ou rénale manifeste. Classé médicament potentiellement inapproprié (PRISCUS 2.0) dès 65 ans (charge anticholinergique, sédation, confusion, hypotension orthostatique, chutes). Signaux rares : agranulocytose/leucopénie (NFS si fièvre/angine), hépatite aiguë, virage maniaque, baisse du seuil épileptogène et signal FAERS non causal de cataracte. Surveillance médicale : transaminases, eGFR, kaliémie et ECG selon risque cardiaque, TA orthostatique.",
  "safety_en": "SmPC contraindications: hypersensitivity, acute alcohol/sedative/psychotropic intoxication, acute urinary retention or prostatic hypertrophy with residual urine, untreated narrow-angle glaucoma, paralytic ileus, higher-grade AV block or diffuse conduction disease, concomitant MAO inhibitors, and manifest hepatic or renal impairment. Flagged as a Potentially Inappropriate Medication (PRISCUS 2.0) in adults >=65 (anticholinergic burden, sedation, delirium, orthostatic hypotension, falls). Rare signals: agranulocytosis/leukopenia (CBC if fever/sore throat), acute hepatitis, manic switch, lowered seizure threshold, and non-causal FAERS cataract disproportionality. Clinician monitoring: LFTs, eGFR, K+ and ECG if cardiac risk, orthostatic BP.",
  "human_evidence_fr": "Aucun essai randomisé humain n'a évalué la longévité, la fragilité ou les biomarqueurs du vieillissement. Dans les troubles somatoformes (PMID 10793324, n=200, 6 sem.), l'opipramol bat le placebo sur le sous-score somatique HAMA. Dans le TAG (PMID 11199949, n=307, 28 j), amélioration globale de 63 % contre 64 % (alprazolam) et 47 % (placebo, p<0,05) ; un essai de 8 sem. (PMID 12807341, n=129) trouve ~75 % de répondeurs sans différence face à la buspirone ou au kava LI 150. Toutefois, une méta-analyse de 234 ECR (PMID 25932596, n=37 333) montre que l'opipramol ne se distingue pas significativement du placebo en comparaison directe. Dans la cohorte GePaRD >=65 ans (PMID 30986235, n=376 846), le HR ajusté de mortalité face au citalopram passe de 0,57 à 0,71 (IC95 % 0,65-0,76) après ajustement HdPS, suggérant un fort biais d'indication.",
  "human_evidence_en": "No human RCT has evaluated longevity, frailty, or aging biomarkers. In somatoform disorders (PMID 10793324, n=200, 6 wk), opipramol outperformed placebo on the HAMA somatic subscore. In GAD (PMID 11199949, n=307, 28 d), global improvement reached 63% vs 64% (alprazolam) and 47% (placebo, p<0.05); an 8-wk active-control trial (PMID 12807341, n=129) showed ~75% responders with no difference vs buspirone or kava LI 150. However, a 234-RCT meta-analysis (PMID 25932596, n=37,333) found opipramol failed to significantly beat placebo in direct comparisons. In the GePaRD >=65 cohort (PMID 30986235, n=376,846), mortality HR vs citalopram attenuated from 0.57 to 0.71 (95% CI 0.65-0.76) after HdPS adjustment, indicating likely residual confounding by indication.",
  "pk_liver_fr": "Absorption orale bioéquivalente entre comprimés pelliculés, dragéifiés et solution aqueuse (PMID 12642963). Pics plasmatiques moyens (Cmax) de ~13-15 ng/mL après 50 mg et ~28 ng/mL après 100 mg, atteints vers 3 h (Tmax), avec une AUC d'environ 170 et 320 ng·h/mL et une demi-vie d'élimination terminale d'environ 11 h. Métabolisme hépatique important (principalement via CYP2D6), imposant prudence en cas d'insuffisance hépatique ou de polymédication inhibitrice CYP2D6 (PMID 28320023). Élimination majoritairement rénale des métabolites (exigeant vigilance en cas d'insuffisance rénale). Des élévations transitoires des enzymes hépatiques et de très rares hépatites aiguës sévères ont été rapportées ; des métabolites acides peuvent aussi fausser les immunoessais TCA.",
  "pk_liver_en": "Oral absorption is bioequivalent across film-coated tablets, sugar-coated tablets, and aqueous solution (PMID 12642963). Mean peak plasma concentrations (Cmax) reach ~13-15 ng/mL (50 mg) and ~28 ng/mL (100 mg) at Tmax ~3 h, with AUC ~170 and ~320 ng·h/mL and a terminal half-life of ~11 h. Extensive hepatic metabolism (primarily CYP2D6) warrants caution in hepatic impairment and CYP2D6-inhibitor polypharmacy (PMID 28320023). Metabolites are eliminated predominantly via the kidneys, necessitating caution in renal impairment. Transient liver-enzyme elevations and very rare severe acute hepatitis have been reported; major metabolites can also cross-react in routine serum TCA immunoassays.",
  "pmids": [
    "36821072",
    "32151075",
    "30986235",
    "25932596",
    "23364819",
    "21577010"
  ],
  "refs": [
    {
      "label": "Volz et al., 2000 — Somatoform Disorders RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10793324/"
    },
    {
      "label": "Möller et al., 2001 — GAD RCT vs Alprazolam (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11199949/"
    },
    {
      "label": "Bandelow et al., 2015 — Anxiety Meta-Analysis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25932596/"
    },
    {
      "label": "Kollhorst et al., 2019 — Older Adults Mortality Cohort (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30986235/"
    },
    {
      "label": "Kees et al., 2003 — Opipramol PK & Bioavailability (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12642963/"
    },
    {
      "label": "Gahr et al., 2017 — Update Opipramol Review (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28320023/"
    }
  ]
}
```