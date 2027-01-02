<!-- task_key=generics_evidence_audit:pirlindole_major_depression_anxiety | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Audit — Pirlindole (Major Depression & Anxiety)

**Verdict:** `TIER_3` | **Rx-only (`rx: true`)** | **Doctor-discussion summary ONLY — no personal dosing advice.**

## 1. Executive Summary
Pirlindole (*pyrazidol*) is an off-patent tetracyclic selective, reversible MAO-A inhibitor (RIMA) with secondary NE/5-HT reuptake inhibition and negligible dopaminergic or anticholinergic activity (PMID 9368911). Small RCTs support antidepressant efficacy and a modest anxiety advantage vs active comparators (PMID 21053988), but **there are zero human longevity, mortality, frailty, or aging-biomarker trials**, 0 ClinicalTrials.gov v2 entries, and no modern human CYP or LiverTox records. Assigned **Tier 3**: regionally approved psychiatric option, **not** a validated geroprotector.

## 2. Landmark Human Clinical Evidence
- **Meta-Analysis (Macedo 2011; PMID 21053988):** 13 adult trials identified; 9 active-comparator RCTs pooled (2 placebo RCTs, 1 unconfirmed randomization, 1 duplicate follow-up excluded); mean Jadad **3.7/5**. ≥50% responder ORs were NS vs comparators: HDRS 1.52 (95% CI 0.92–2.51, p=0.11); HARS 1.15 (0.69–1.90, p=0.59). Continuous score gains bordered on significance for HDRS (0.18, −0.01 to 0.37, p=0.06) and reached significance for HARS anxiety (0.26, 0.03–0.48, p=0.03).
- **Placebo RCT (De Wilde 1996; PMID 9020990):** 103 inpatients (DSM-III-R unipolar depression; 6-d run-in, 42 d). Lower HDRS/HARS from day 28 and MADRS day 42. Day-42 remission (HDRS ≤7): **72% vs 21%** (≥16: 3.4% vs 34%, p<0.001). Safety vs placebo NS.
- **vs Moclobemide RCT (Tanghe 1997; PMID 9272198):** 42 d double-blind (n=116; 111 evaluable: 52 vs 59; 77 completed). Similar HDRS/HARS/MADRS gains; ≥50% HDRS response **80% vs 67%** (NS). Related AEs: 58% vs 56%; dry mouth/tachycardia higher with moclobemide.
- **Cochrane Fibromyalgia (Tort 2012; PMID 22513976):** 2 RCTs (n=230, inconsistent bias risk). Pirlindole beat placebo (moclobemide did not). Pooled pain MD −1.45 (n=121, −2.71 to −0.20, I²=59%), tender points SMD −0.36 (−0.72 to −0.00). Nausea/vomiting increased (RR 7.82, n=89, 1.02–59.97). Evidence rated limited.
- **Open Cohorts:** Small unblinded Russian studies in IHD (n=30, 4 wk; PMID 14669604) and age >55 y somatic illness (n=30, 6 wk; PMID 15575474) reported HDRS drops without cardiovascular interactions; an open 12-wk trial (n=91; PMID 18427538) showed similar ≥50% HAMD response to clomipramine/escitalopram (remission 40% vs 63%/42%).

## 3. Preclinical Geroscience (No Human Translation)
Pirlindole and dehydropirlindole protected cultured rat neurons from Fe²⁺ oxidative injury (EC₅₀ 5–12 µM vs trolox 19 µM; MAO-A IC₅₀ 2 µM) and preserved mitochondrial function via a MAO-A-independent mechanism (PMID 11834619). In stressed rodents, pirlindole restored hippocampal neurogenesis and dendritic morphology (PMID 25315831). Zero human aging translation.

## 4. Observed Trial Regimens (NOT Personal Dosing)
Adult RCTs studied oral **300 mg/day × 42 d** vs placebo (PMID 9020990) and **150–300 mg/day × 42 d** vs moclobemide 300–600 mg/day (PMID 9272198); IHD cohort used 150–300 mg/day × 4 wk (PMID 14669604). Any clinical use requires a licensed physician and local SmPC.

## 5. PK, Safety, Contraindications & Lab Monitoring
- **PK/Liver Gaps:** Preclinical review (PMID 9368911): 20–30% oral bioavailability (extensive hepatic first-pass), multiphasic elimination (rat 7.5/34–70 h; dog 1.3–185 h). Clinical review notes a relatively short half-life (PMID 21877764), yet human CYP phenotyping, renal/hepatic dosing PK, and NCBI LiverTox monographs are absent.
- **Safety & Contraindications:** Activating, non-sedating, placebo-like driving effects, low tyramine ("cheese") pressor risk vs irreversible MAOIs (PMID 9368911, 21877764). **MAO-A class precautions apply:** avoid serotonergic drugs (SSRIs, SNRIs, TCAs, triptans, tramadol, linezolid, St. John's wort, other MAOIs — serotonin syndrome risk); caution with sympathomimetics, pheochromocytoma, mania/agitation, severe hepatic impairment. GI nausea/vomiting is elevated (PMID 22513976).
- **Monitoring:** Baseline/periodic **ALT/AST/bilirubin**, **creatinine/eGFR**, **Na⁺/K⁺, glucose/HbA1c, lipids**, **BP/HR (orthostasis)**, **ECG** if cardiac risk/polypharmacy, **HDRS/HARS + suicidality**, and full **drug reconciliation**.

## 6. Regulatory & Off-Label Status
Rx-only; approved for major depression in select European and non-European countries (PMID 21877764). Not FDA- or EMA-approved for fibromyalgia (PMID 26001183); **strictly off-label/unapproved** for isolated anxiety, fibromyalgia, or any longevity indication.

```json
{
  "id": "pirlindole_major_depression_anxiety",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Pirlindole (Dépression majeure et anxiété)",
  "name_en": "Pirlindole (Major Depression & Anxiety)",
  "subtitle_fr": "IMAO-A réversible (RIMA) hors brevet — preuves dépressives modérées, zéro essai longévité",
  "subtitle_en": "Off-patent reversible MAO-A inhibitor — modest depression RCTs, zero longevity trials",
  "verdict_fr": "Tier 3 — Option psychiatrique régionale sur ordonnance (discussion médicale uniquement), non validée pour la longévité.",
  "verdict_en": "Tier 3 — Regional Rx psychiatric option (doctor-discussion only), unvalidated for longevity or healthspan.",
  "profile_fr": "Le pirlindole (pyrazidol) est un dérivé tétracyclique indolique hors brevet agissant comme inhibiteur sélectif et réversible de la monoamine oxydase A (RIMA), avec inhibition secondaire de la recapture de la noradrénaline et de la sérotonine et sans effet anticholinergique ni dopaminergique notable (PMID 9368911). En préclinique, le pirlindole et son métabolite déhydropirlindole réduisent la peroxydation lipidique et le stress oxydatif mitochondrial in vitro indépendamment de la MAO-A (PMID 11834619). Statut : prescription médicale uniquement (Rx), autorisé dans certains pays européens et hors Europe pour la dépression (PMID 21877764), mais strictement hors AMM pour l'anxiété isolée, la fibromyalgie ou toute visée anti-âge.",
  "profile_en": "Pirlindole (pyrazidol) is an off-patent tetracyclic indole derivative acting as a selective, reversible inhibitor of monoamine oxidase A (RIMA), with secondary noradrenaline and serotonin reuptake inhibition and minimal dopaminergic or anticholinergic activity (PMID 9368911). Preclinically, pirlindole and its active metabolite dehydropirlindole reduce lipid peroxidation and oxidative mitochondrial injury in cultured neurons via a MAO-A-independent mechanism (PMID 11834619). Status: prescription-only (Rx), approved for depression in select European and non-European countries (PMID 21877764), and strictly off-label/unapproved for isolated anxiety, fibromyalgia, or any longevity/geroscience indication.",
  "dose_form_fr": "Forme orale (comprimés) — schémas observés exclusivement dans les essais cliniques publiés (aucune recommandation posologique personnelle). Dans l'essai contrôlé par placebo (PMID 9020990), 300 mg/jour pendant 42 jours ont été évalués après 6 jours de placebo. Dans l'essai comparatif versus moclobémide (PMID 9272198), 150 à 300 mg/jour ont été étudiés sur 42 jours (vs moclobémide 300–600 mg/jour). Une étude ouverte cardiaque a utilisé 150 à 300 mg/jour sur 4 semaines (PMID 14669604). Toute décision thérapeutique relève exclusivement du médecin prescripteur et du RCP local.",
  "dose_form_en": "Oral tablet formulation — observed clinical-trial regimens ONLY (no personal dosing or self-medication advice). In the landmark placebo-controlled RCT (PMID 9020990), 300 mg/day was studied for 42 days after a 6-day placebo run-in. In the head-to-head RCT versus moclobemide (PMID 9272198), 150–300 mg/day was evaluated for 42 days (vs moclobemide 300–600 mg/day). A small open-label ischemic heart disease study used 150–300 mg/day for 4 weeks (PMID 14669604). Clinical initiation or adjustment belongs solely to a licensed physician consulting the local SmPC.",
  "safety_fr": "Profil activateur (non sédatif), effets sensorimoteurs proches du placebo et risque d'effet « fromage » (tyramine) jugé faible grâce à la réversibilité MAO-A (PMID 9368911, 21877764). Nausées et vomissements significativement accrus dans la revue Cochrane fibromyalgie (RR 7,82 ; PMID 22513976) ; sécheresse buccale et tachycardie moins fréquentes que sous moclobémide (PMID 9272198). Contre-indications/précautions de classe IMAO-A : éviter l'association aux sérotoninergiques (ISRS, IRSN, tricycliques, triptans, tramadol, linézolide, millepertuis, autres IMAO — risque de syndrome sérotoninergique), prudence en cas de phéochromocytome, agitation/manie ou insuffisance hépatique sévère. Suivi médical usuel à discuter : PA/FC, bilan hépatique (ALT/AST/bilirubine), eGFR/créatinine, électrolytes (Na+/K+), HbA1c/lipides, ECG si risque cardiaque et revue des interactions.",
  "safety_en": "Activating (non-sedating) profile with placebo-like driving/sensorimotor effects and low reported tyramine ('cheese') reaction likelihood due to reversible selective MAO-A inhibition (PMID 9368911, 21877764). Nausea and vomiting were elevated in the Cochrane fibromyalgia pool (RR 7.82; PMID 22513976); dry mouth and tachycardia occurred less often than with moclobemide (PMID 9272198). MAO-A class contraindications/precautions: avoid serotonergic combinations (SSRIs, SNRIs, TCAs, triptans, tramadol, linezolid, St. John's wort, other MAOIs — serotonin syndrome risk); caution with sympathomimetics, pheochromocytoma, mania/agitation, and severe hepatic impairment. Typical physician-guided monitoring: BP/heart rate, liver panel (ALT/AST/bilirubin), creatinine/eGFR, electrolytes (Na+/K+), HbA1c/lipids, ECG if cardiac risk, and full drug reconciliation.",
  "human_evidence_fr": "Méta-analyse de 9 ECR actifs (PMID 21053988, Jadad moyen 3,7/5) : réponse ≥50 % non différente des comparateurs sur HDRS (OR 1,52 ; p=0,11) et HARS (OR 1,15 ; p=0,59), mais amélioration continue modeste significative sur l'anxiété HARS (0,26 ; IC 95 % 0,03–0,48 ; p=0,03). ECR placebo (n=103, 42 j ; PMID 9020990) : rémission HDRS ≤7 à 72 % vs 21 % (p<0,001). ECR vs moclobémide (n=111 évaluables, 42 j ; PMID 9272198) : réponse ≥50 % à 80 % vs 67 % (NS). Cochrane fibromyalgie (2 ECR, n=230 ; PMID 22513976) : effet modeste, biais hétérogènes. Petites études russes ouvertes chez patients coronariens (n=30 ; PMID 14669604) et âgés >55 ans (n=30 ; PMID 15575474). Zéro essai humain sur le vieillissement, la mortalité ou ClinicalTrials.gov.",
  "human_evidence_en": "Meta-analysis of 9 active-comparator RCTs (PMID 21053988; mean Jadad 3.7/5): ≥50% response did not differ from comparators on HDRS (OR 1.52; p=0.11) or HARS (OR 1.15; p=0.59), while continuous score change modestly favored pirlindole for anxiety HARS (0.26; 95% CI 0.03–0.48; p=0.03). Placebo-controlled RCT (n=103, 42 d; PMID 9020990): day-42 remission HDRS ≤7 in 72% vs 21% (p<0.001). Head-to-head vs moclobemide (n=111 evaluable, 42 d; PMID 9272198): ≥50% HDRS response 80% vs 67% (NS). Cochrane fibromyalgia review (2 RCTs, n=230; PMID 22513976): limited evidence, inconsistent bias. Small open-label Russian cohorts in IHD (n=30; PMID 14669604) and age >55 (n=30; PMID 15575474). Zero human aging, longevity, or mortality trials; 0 ClinicalTrials.gov listings.",
  "pk_liver_fr": "Données précliniques de référence (PMID 9368911) : biodisponibilité orale absolue de 20 à 30 % liée à un fort effet de premier passage hépatique ; Tmax oral de 2,5–6 h (rat) et 0,8–2 h (chien) ; élimination multiphasique (rat 7,5 h et 34–70 h ; chien 1,3 h, 10,8 h et 185 h) et métabolisme intensif (dérivés non conjugués chez le rat, majoritairement conjugués chez le chien). La revue clinique mentionne une demi-vie d'élimination relativement courte chez l'humain (PMID 21877764), mais aucun phénotypage CYP humain moderne, aucune étude formelle d'insuffisance hépatique ou rénale et aucune monographie NCBI LiverTox ne sont disponibles dans les bases indexées.",
  "pk_liver_en": "Preclinical PK review (PMID 9368911) reports 20–30% absolute oral bioavailability due to extensive hepatic first-pass metabolism; oral Tmax 2.5–6 h (rat) and 0.8–2 h (dog); multiphasic elimination (rat 7.5 h and 34–70 h; dog 1.3 h, 10.8 h, and 185 h); and extensive biotransformation (unconjugated in rat, mostly conjugated in dog). Clinical review notes a relatively short elimination half-life (PMID 21877764), yet modern human CYP isoform phenotyping, formal hepatic or renal impairment PK studies, and NCBI LiverTox monographs are absent — an important translational gap requiring caution in older polymedicated adults.",
  "pmids": [
    "21053988",
    "9020990",
    "9272198",
    "22513976",
    "21877764",
    "14669604",
    "15575474",
    "9368911"
  ],
  "refs": [
    {
      "label": "Macedo et al., 2011 — Meta-analysis (Clin Drug Investig)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21053988/"
    },
    {
      "label": "De Wilde et al., 1996 — Placebo RCT (Acta Psychiatr Scand)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9020990/"
    },
    {
      "label": "Tanghe et al., 1997 — vs Moclobemide RCT (Acta Psychiatr Scand)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9272198/"
    },
    {
      "label": "Tort et al., 2012 — Cochrane Review: MAOIs for Fibromyalgia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22513976/"
    },
    {
      "label": "Branco et al., 2011 — Clinical Review (Clin Drug Investig)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21877764/"
    },
    {
      "label": "Bruhwyler et al., 1997 — Preclinical Pharmacology & PK (Pharmacol Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9368911/"
    }
  ]
}
```