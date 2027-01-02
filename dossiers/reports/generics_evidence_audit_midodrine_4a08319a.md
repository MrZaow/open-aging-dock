<!-- task_key=generics_evidence_audit:midodrine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Midodrine — Evidence Audit (Rx-Only, Longevity Lens)

> **Scope:** Prescription-only (`rx: true`) summary **strictly for physician discussion**. Midodrine is **not** a geroprotector; this audit gives **no personal dosing or self-medication advice**.

## 1. Verdict: TIER_4 (No Longevity Benefit; Pressor Hazard)

Midodrine hydrochloride is a peripherally selective α1-adrenergic agonist prodrug hydrolyzed to **desglymidodrine**. Despite specialist utility in disabling symptomatic orthostatic hypotension (OH), it merits **TIER_4** as a longevity generic:

- **Zero human longevity, aging, or healthspan RCTs** exist; pharmacology raises vascular tone without targeting aging hallmarks.
- **FDA Boxed Warning:** Marked supine hypertension risks stroke and target-organ injury; labeling restricts use to patients whose lives are considerably impaired despite standard care.
- **Mortality signal in high-risk off-label care:** Observational dialysis data show elevated all-cause mortality (likely confounded by frailty/indication, yet no survival benefit).

## 2. Regulatory & Off-Label Status

- **FDA-approved (Subpart H accelerated approval, Sept 1996):** Symptomatic OH based on 1-minute standing systolic blood pressure (SBP). Following a 2010 FDA withdrawal notice over pending confirmatory trials, a Phase 4 tilt-table trial (`PMID: 27372462`) was completed.
- **Off-label uses (not longevity):** Recurrent vasovagal syncope (VVS), POTS, intradialytic hypotension (IDH), hepatorenal syndrome, and ICU vasopressor weaning.

## 3. Landmark Human Clinical Evidence

- **Low et al., *JAMA* 1997 (`PMID: 9091692`):** Multicenter double-blind OH RCT (n = 171 randomized, 9 non-evaluable; 10 mg TID vs placebo; 3-week double-blind phase). Standing SBP improved at all visits (`P < 0.001`), symptoms by week 2 (`P = 0.001`), and global relief rated by patients (`P = 0.03`) and investigators (`P < 0.001`). Main AEs: pilomotor reactions, urinary retention, supine hypertension.
- **Jankovic et al., *Am J Med* 1993 (`PMID: 7687093`):** 4-week double-blind OH RCT (n = 97, mean age 61; 2.5, 5, or 10 mg TID). The 10 mg arm raised 1-h standing SBP by 22 mmHg (28%, `P < 0.001` vs placebo) and improved dizziness, fatigue, and syncope (`P < 0.05`). Scalp pruritus/tingling affected 10/74 treated patients.
- **Wright et al., *Neurology* 1998 (`PMID: 9674789`):** 4-way crossover (n = 25, NOH; single placebo, 2.5, 10, or 20 mg doses). Linear SBP response peaking at 1 h; global symptom benefit at 10 and 20 mg; desglymidodrine half-life ~4 h.
- **Smith et al., *Clin Auton Res* 2016 (`PMID: 27372462`, NCT01518946):** Phase 4 double-blind crossover tilt-table RCT (n = 19 evaluable of 33 screened). Time to syncopal/near-syncope symptoms: 1626.6 ± 186.8 s vs 1105.6 ± 186.8 s placebo (+521.0 s; 95% CI 124.2–971.7; `P = 0.0131`).
- **Izcovich et al., *Neurology* 2014 (`PMID: 25150287`):** GRADE review (11 RCTs, n = 593). Symptom improvement RD was 32.8% (95% CI 13.5–48%, **low confidence**) in symptomatic OH; recurrence RD was 37% (95% CI 20.8–47.4%, **moderate confidence**) in reflex syncope. Pilomotor reactions: 33.6% (RR 4.58).
- **Sheldon et al., *Ann Intern Med* 2021 (`PMID: 34339231`, POST-4):** 12-month VVS RCT (n = 133; median age 32, 73% female). ≥1 syncope: 28/66 (42%) vs 41/67 (61%) placebo (RR 0.69, 95% CI 0.49–0.97; `P = 0.035`; NNT 5.3). Limited generalizability to frail older adults.
- **Brunelli et al., *Am J Nephrol* 2018 (`PMID: 30423552`):** US hemodialysis cohort (n = 1,046 vs 2,037 controls). Associated with higher mortality (aIRR 1.37, 95% CI 1.15–1.62), all-cause (1.31), and CV hospitalization (1.41); residual confounding likely.

## 4. Observed Trial Regimens (Context Only)

Trials and FDA labeling evaluate oral daytime tablets of **2.5–10 mg TID** (single 20 mg challenge in `PMID: 9674789`), timed to upright hours and avoiding dosing within 3–4 h of bedtime to reduce nocturnal supine hypertension. Renal impairment warrants specialist caution due to reduced clearance. **Not prescribing advice.**

## 5. PK, Contraindications & Lab Monitoring

- **PK:** Prodrug rapidly converted to desglymidodrine (~93% bioavailability, peak 1–2 h; parent t½ ~0.25–0.5 h, active metabolite ~3–4 h, `PMID: 9674789`). Nearly complete 24-h urinary excretion; unstudied formally in renal impairment.
- **Contraindications:** Severe organic heart disease, acute renal disease, urinary retention, pheochromocytoma, thyrotoxicosis, persistent excessive supine hypertension, hypersensitivity.
- **Monitoring:** Supine/standing BP (± 24-h ABPM), **eGFR/creatinine**, **TSH/free T4**, ECG, urinary symptoms. Baseline **K+, Na+, AST/ALT, lipids, HbA1c** screen cardiometabolic risk and autonomic etiology (no intrinsic steroid K+ loss).
- **Lab trap (`PMID: 29357678`):** Desglymidodrine co-elutes with metanephrine on HPLC-MS/MS, causing **false-positive plasma metanephrines**.

```json
{
  "id": "midodrine",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Midodrine",
  "name_en": "Midodrine",
  "subtitle_fr": "Prodrogue agoniste α1 (Rx) — hypotension orthostatique uniquement, aucun essai longévité",
  "subtitle_en": "Rx α1-agonist prodrug — orthostatic hypotension only, no longevity trials",
  "verdict_fr": "TIER 4 (longévité) : zéro essai sur le vieillissement ou la santé à long terme ; encadré noir FDA (hypertension de décubitus sévère). Réservé au spécialiste pour l'hypotension orthostatique invalidante.",
  "verdict_en": "TIER 4 (longevity): zero aging or healthspan trials; FDA boxed warning for severe supine hypertension. Specialist-only option for disabling orthostatic hypotension, not a geroprotector.",
  "profile_fr": "La midodrine est un médicament sur ordonnance (prodrogue transformée en desglymidodrine, agoniste α1-adrénergique périphérique sélectif). Elle augmente le tonus artériolaire et veineux sans stimulation β cardiaque directe. Approuvée par la FDA (1996, procédure accélérée Subpart H) exclusivement pour l'hypotension orthostatique (HO) symptomatique invalidante malgré les mesures non médicamenteuses. Hors AMM, elle est utilisée dans la syncope vasovagale, le POTS, l'hypotension intradialytique ou le sevrage vasopresseur en réanimation. Elle ne cible aucun mécanisme fondamental du vieillissement et n'a aucune indication longévité.",
  "profile_en": "Midodrine is a prescription prodrug enzymatically converted to desglymidodrine, a peripherally selective α1-adrenergic receptor agonist. It increases arteriolar and venous vascular tone without direct cardiac β stimulation. Approved by the FDA (1996, Subpart H accelerated approval) solely for disabling symptomatic orthostatic hypotension (OH) unresponsive to standard care. Off-label uses include recurrent vasovagal syncope, POTS, intradialytic hypotension, and ICU vasopressor weaning. It does not target canonical aging pathways and has no longevity indication.",
  "dose_form_fr": "Synthèse strictement informative (discussion médicale uniquement, aucun conseil de posologie personnelle). Dans les essais pivots sur l'HO neurogène et le résumé FDA, les schémas oraux étudiés (comprimés de 2,5, 5 et 10 mg) allaient généralement de 2,5 à 10 mg trois fois par jour en période diurne debout (avec un test expérimental unique à 20 mg dans PMID 9674789). L'évitement des prises tardives (3 à 4 h avant le coucher) est systématiquement souligné en essai et notice pour limiter l'hypertension de décubitus nocturne. Toute initiation ou adaptation relève exclusivement d'un médecin.",
  "dose_form_en": "Informational trial summary strictly for doctor discussion (no personal dosing advice). In pivotal neurogenic OH trials and FDA labeling, studied oral tablet regimens (2.5, 5, and 10 mg strengths) commonly ranged from 2.5 to 10 mg three times daily during daytime upright hours (with a single 20 mg experimental challenge in PMID 9674789). Trials and labeling consistently emphasize avoiding evening dosing within 3–4 hours of bedtime to limit nocturnal supine hypertension. All prescribing decisions belong strictly to a clinician.",
  "safety_fr": "Encadré noir FDA : hypertension de décubitus marquée (PA systolique ~200 mmHg chez ~13,4 % des patients à 10 mg dans la notice). Contre-indications : cardiopathie organique sévère, insuffisance rénale aiguë, rétention urinaire, phéochromocytome, thyréotoxicose, hypertension de décubitus persistante excessive. Effets fréquents : piloérection (33,6 %, RR 4,58 ; PMID 25150287), prurit/picotements du cuir chevelu, rétention urinaire, bradycardie réflexe. Surveillance médicale : PA couchée et debout (MAPA 24 h si doute), créatinine/DFG, TSH, ECG ; bilan de base (K+, Na+, AST/ALT, lipides, HbA1c) pour le risque cardiovasculaire et les causes autonomes. Piège biologique : faux positifs des métanéphrines plasmatiques en LC-MS/MS (PMID 29357678).",
  "safety_en": "FDA boxed warning: marked supine hypertension (systolic BP ~200 mmHg in ~13.4% at 10 mg per labeling). Contraindications: severe organic heart disease, acute renal disease, urinary retention, pheochromocytoma, thyrotoxicosis, persistent excessive supine hypertension. Common effects: pilomotor reactions (33.6%, RR 4.58; PMID 25150287), scalp pruritus/tingling, urinary retention, reflex bradycardia. Clinical monitoring: supine and standing BP (consider 24-h ABPM), creatinine/eGFR, TSH, ECG; baseline K+, Na+, AST/ALT, lipids, and HbA1c help evaluate CV risk and secondary autonomic causes. Lab trap: falsely elevated plasma metanephrines via LC-MS/MS interference (PMID 29357678).",
  "human_evidence_fr": "Zéro ECR de longévité humaine. En HO neurogène, les essais pivots montrent une hausse de la PAS debout et une amélioration symptomatique : Low 1997 (n=171, 10 mg 3×/j, PAS P<0,001, symptômes P=0,001 ; PMID 9091692), Jankovic 1993 (n=97, +22 mmHg, P<0,001 ; PMID 7687093) et l'étude de confirmation Phase 4 Smith 2016 sur table basculante (n=19, +521,0 s avant syncope, P=0,0131 ; PMID 27372462). Toutefois, la revue GRADE Izcovich 2014 (11 ECR, n=593 ; PMID 25150287) juge la confiance faible pour l'HO (DR 32,8 %) et modérée pour la syncope réflexe (DR 37 %). POST-4 (n=133, sujets jeunes ; PMID 34339231) : RR 0,69 (P=0,035, NNT 5,3). En hémodialyse (hors AMM), une cohorte rapporte une surmortalité (aIRR 1,37 ; IC 95 % 1,15-1,62 ; PMID 30423552).",
  "human_evidence_en": "Zero human longevity RCTs. In neurogenic OH, pivotal trials show higher standing SBP and short-term symptom relief: Low 1997 (n=171, 10 mg TID, SBP P<0.001, symptoms P=0.001; PMID 9091692), Jankovic 1993 (n=97, +22 mmHg, P<0.001; PMID 7687093), and the Phase 4 confirmatory tilt-table study Smith 2016 (n=19, +521.0 s to syncopal symptoms, P=0.0131; PMID 27372462). However, the GRADE review Izcovich 2014 (11 RCTs, n=593; PMID 25150287) rated confidence low for OH symptoms (RD 32.8%) and moderate for reflex syncope recurrence (RD 37%). POST-4 (n=133, young adults; PMID 34339231): RR 0.69 (P=0.035, NNT 5.3). An off-label dialysis cohort showed higher mortality (aIRR 1.37; 95% CI 1.15–1.62; PMID 30423552).",
  "pk_liver_fr": "Absorption orale rapide ; la midodrine est hydrolysée en métabolite actif desglymidodrine (biodisponibilité ~93 %, pic plasmatique en 1 à 2 h). Demi-vie de la molécule mère ~0,25 à 0,5 h ; demi-vie d'élimination de la desglymidodrine ~3 à 4 h (confirmée ~4 h dans PMID 9674789). Élimination quasi exclusivement urinaire en 24 h : absence d'étude formelle chez l'insuffisant rénal, d'où un risque d'accumulation et la nécessité d'évaluer le DFG avant toute prescription. Aucune hépatotoxicité intrinsèque notable sur la notice, mais prudence pharmacocinétique en cas de cirrhose avec ascite tendue.",
  "pk_liver_en": "Rapid oral absorption; midodrine undergoes enzymatic hydrolysis to active desglymidodrine (~93% bioavailability, peak plasma concentration at 1–2 h). Parent half-life is ~0.25–0.5 h; desglymidodrine elimination half-life is ~3–4 h (confirmed ~4 h in PMID 9674789). Nearly complete urinary excretion occurs within 24 h; no formal renal-impairment PK studies exist, creating accumulation risk and requiring baseline eGFR assessment. Labeling lists no notable direct hepatotoxicity requirement, though pharmacokinetic caution applies in cirrhosis with tense ascites.",
  "pmids": [
    "9091692",
    "7687093",
    "9674789",
    "27372462",
    "25150287",
    "34339231",
    "30423552",
    "29357678"
  ],
  "refs": [
    {
      "label": "Low et al., JAMA 1997 (PMID 9091692) — Pivotal OH RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9091692/"
    },
    {
      "label": "Jankovic et al., Am J Med 1993 (PMID 7687093) — NOH RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7687093/"
    },
    {
      "label": "Smith et al., Clin Auton Res 2016 (PMID 27372462) — Phase 4 Subpart H",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27372462/"
    },
    {
      "label": "Izcovich et al., Neurology 2014 (PMID 25150287) — GRADE Review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25150287/"
    },
    {
      "label": "Sheldon et al., Ann Intern Med 2021 (PMID 34339231) — POST-4 VVS RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34339231/"
    },
    {
      "label": "Brunelli et al., Am J Nephrol 2018 (PMID 30423552) — Dialysis Mortality",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30423552/"
    }
  ]
}
```