<!-- task_key=generics_evidence_audit:ivabradine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Translational Assessment: Ivabradine (Rx-Only, Off-Patent Generic)

> **Clinical Scope:** Doctor-discussion evidence summary ONLY for an off-patent prescription (Rx) drug. Not personal dosing, prescribing, or self-medication advice.

### 1. Mechanism & Longevity Hypothesis
Ivabradine selectively blocks sinoatrial HCN channels carrying the “funny” current (If), lowering resting heart rate (RHR) without negative inotropy or clinically significant blood-pressure lowering. Because elevated RHR correlates epidemiologically with cardiovascular mortality, pure HR reduction has been hypothesized as a healthspan strategy. Human randomized trials, however, do not show that pharmacological RHR lowering extends lifespan outside narrow heart-failure (HF) pathology.

### 2. Landmark Human RCTs & Meta-Analyses
- **SHIFT (Swedberg et al., *Lancet* 2010; PMID 20801500):** 6,558 patients with symptomatic HFrEF (LVEF <=35%, sinus rhythm, RHR >=70 bpm, recent HF hospitalization), median follow-up 22.9 mo. Primary composite (CV death or HF hospitalization) fell **HR 0.82 (95% CI 0.75-0.90, p<0.0001)**, driven by HF hospitalizations (**HR 0.74, 0.66-0.83**) and HF deaths (**HR 0.74, 0.58-0.94**). Symptomatic bradycardia (5% vs 1%) and retinal phosphenes (3% vs 1%) increased.
- **BEAUTIFUL (Fox et al., *Lancet* 2008; PMID 18757088):** 10,917 patients with stable CAD and LVEF <40% (87% on beta-blockers); 12-mo HR fell 6 bpm vs placebo, median follow-up 19 mo. Primary composite was **neutral (HR 1.00, 95% CI 0.91-1.1, p=0.94)**.
- **SIGNIFY (Fox et al., *N Engl J Med* 2014; PMID 25176136):** 19,102 patients with stable CAD **without** clinical HF (RHR >=70 bpm), median follow-up 27.8 mo. CV death/nonfatal MI was **neutral overall (6.8% vs 6.4%; HR 1.08, 0.96-1.20, p=0.20)**, with an **adverse interaction in activity-limiting angina (CCS >=II, p=0.02)** and markedly more bradycardia (**18.0% vs 2.3%, p<0.001**).
- **EDIFY (Komajda et al., *Eur J Heart Fail* 2017; PMID 28462519):** 179 HFpEF patients (LVEF >=45%, RHR >=70 bpm); 8-mo HR fell 7.7 bpm vs placebo (p<0.0001), but E/e', 6MWT, and NT-proBNP were **all neutral**.
- **Mortality Meta-Analysis (Kang & Li, *Medicine* 2017; PMID 28984762):** 8 RCTs (n=40,357; placebo subset n=36,069): neutral **CV mortality (RR 1.02, 0.91-1.14, p=0.737)** and **all-cause mortality (RR 1.00, 0.92-1.09, p=0.992)**; no advantage over beta-blockers.
- **Atrial Fibrillation Meta-Analysis (Martin et al., *Heart* 2014; PMID 24951486):** 11 double-blind RCTs (n=21,571): incident AF **RR 1.15 (1.07-1.24, p=0.0027)**, **NNH = 208/year (122-667)**.
- **2024-2026 Evidence:** A 49-RCT HFrEF network meta-analysis (n=90,529; PMID 39578732) ranked ACEI+BB+MRA+ivabradine equal to ACEI+BB+MRA+SGLT2i for HF hospitalization (both RR 0.27, 0.18-0.39), whereas SGLT2i-based therapy led all-cause mortality (RR 0.46). A 2026 HFrEF RCT (n=63; PMID 43223657) found **no significant 12-wk peak VO2 gain** (+0.71 mL/kg/min, -0.88 to 2.31), though peak O2 pulse rose (+1.5 mL/beat). No healthy-aging primary-prevention RCTs exist.

### 3. Observed Trial Regimens (Context Only)
In SHIFT and EDIFY (and FDA/EMA adult labeling), investigators gave oral tablets with meals (commonly 5 mg twice daily, or 2.5 mg twice daily with conduction risk) titrated up to 7.5 mg twice daily targeting resting HR 50-60 bpm. Experimental escalation up to 10 mg twice daily in SIGNIFY raised bradycardia and angina-subgroup risk and is not used clinically.

### 4. Lab & Clinical Monitoring (Clinician-Directed)
- **Cardiac:** Serial resting HR, blood pressure, and baseline/periodic 12-lead ECG (AF and conduction surveillance).
- **Labs:** Baseline hepatic panel (Child-Pugh C contraindicated); baseline eGFR and K+/Mg2+ primarily to monitor concomitant HF therapy and arrhythmia risk; pregnancy testing/contraception counseling where applicable. Metabolically neutral (no dedicated HbA1c or lipid toxicity signal).

### 5. Contraindications, Interactions & Off-Label Status
FDA/EMA contraindications: acute decompensated HF, hypotension (<90/50 mmHg), sick sinus/SA block/3rd-degree AV block without demand pacemaker, baseline HR <60 bpm, pacemaker dependence, severe hepatic impairment (Child-Pugh C), and **strong CYP3A4 inhibitors** (ketoconazole, itraconazole, clarithromycin, ritonavir). Major hazards: **fetal toxicity**, AF, bradycardia, and reversible phosphenes. Moderate CYP3A4 inhibitors (verapamil/diltiazem; contraindicated in EU labeling) and CYP3A4 inducers alter exposure. Off-patent AB-rated generics are FDA-approved (HFrEF LVEF <=35%, HR >=70 bpm; pediatric DCM >=6 mo) and EMA-approved (Procoralan/Corlentor: HFrEF HR >=75 bpm; chronic stable angina HR >=70 bpm). Use in POTS, inappropriate sinus tachycardia, or septic shock tachycardia (PMID 43245622) is **off-label**, and healthy longevity use is unsupported (**TIER_3**).

```json
{
  "id": "ivabradine",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Ivabradine",
  "name_en": "Ivabradine",
  "subtitle_fr": "Inhibiteur sélectif du courant If (HCN) — générique Rx",
  "subtitle_en": "Selective If (HCN) channel blocker — off-patent Rx generic",
  "verdict_fr": "Tier 3 — Adjuvant ciblé dans l'ICFEr, aucun bénéfice prouvé sur la mortalité ni la longévité saine",
  "verdict_en": "Tier 3 — Narrow HFrEF adjunct; neutral on all-cause mortality and unproven for healthy longevity",
  "profile_fr": "L'ivabradine bloque sélectivement les canaux HCN (courant If) du nœud sinusal pour abaisser la fréquence cardiaque de repos (FCR) sans effet inotrope négatif ni baisse tensionnelle marquée. Bien que la FCR élevée soit un marqueur épidémiologique de risque cardiovasculaire, son abaissement pharmacologique isolé ne prolonge pas la survie globale chez l'humain. Son intérêt démontré se limite aux patients symptomatiques en rythme sinusal avec insuffisance cardiaque à fraction d'éjection réduite (ICFEr ≤35 %) restant tachycardes sous bêtabloquants optimaux. Hors prescription cardiologique encadrée, elle n'a aucune indication validée de longévité préventive. Résumé destiné uniquement à une discussion médicale.",
  "profile_en": "Ivabradine selectively blocks sinoatrial HCN (If) channels to lower resting heart rate (RHR) without negative inotropy or clinically meaningful hypotension. Although higher RHR epidemiologically tracks cardiovascular risk, isolated pharmacological HR lowering does not extend overall survival in humans. Proven clinical utility is restricted to symptomatic sinus-rhythm patients with HFrEF (LVEF ≤35%) who remain tachycardic despite maximally tolerated beta-blockers. Outside supervised cardiology indications, it has no validated role for preventive longevity or healthspan extension in healthy adults. Summary strictly for physician discussion only.",
  "dose_form_fr": "Comprimés pelliculés génériques (ex. 5 mg et 7,5 mg ; solution buvable pédiatrique). Schémas observés dans les essais cliniques uniquement (aucun conseil de posologie personnelle) : dans SHIFT et EDIFY, initiation orale au cours des repas (souvent 5 mg 2×/j, ou 2,5 mg 2×/j si risque de conduction) puis titration jusqu'à 7,5 mg 2×/j selon la FCR (cible 50–60 bpm). L'escalade testée jusqu'à 10 mg 2×/j dans SIGNIFY a majoré les bradycardies (18,0 % vs 2,3 %) sans bénéfice pronostique et n'est pas retenue. Statut hors AMM : POTS, tachycardie sinusale inappropriée ou choc septique (discussion spécialisée uniquement).",
  "dose_form_en": "Off-patent film-coated tablets (typically 5 mg and 7.5 mg; pediatric oral solution). Observed clinical trial regimens only (NOT personal dosing advice): in SHIFT and EDIFY, investigators initiated oral dosing with meals (commonly 5 mg twice daily, or 2.5 mg twice daily with conduction risk) and titrated up to 7.5 mg twice daily targeting resting HR 50–60 bpm. The higher experimental regimen up to 10 mg twice daily in SIGNIFY increased bradycardia (18.0% vs 2.3%) without improving outcomes and is not used clinically. Off-label contexts (POTS, inappropriate sinus tachycardia, septic shock) require specialist oversight.",
  "safety_fr": "Contre-indications FDA/EMA : IC aiguë décompensée, hypotension (<90/50 mmHg), dysfonction sinusale ou BAV de haut degré sans stimulateur, FCR <60 bpm, dépendance au pacemaker, insuffisance hépatique sévère (Child-Pugh C) et inhibiteurs puissants du CYP3A4 (kétoconazole, itraconazole, clarithromycine, ritonavir). Risques majeurs : fibrillation auriculaire (+15 %, NNH 208/an), bradycardie symptomatique, phosphènes rétiniens transitoires (3 % vs 1 % dans SHIFT) et toxicité fœtale. Suivi médical : FCR, TA, ECG régulier (rythme sinusal/FA), bilan hépatique, eGFR et kaliémie/magnésémie si polythérapie IC, contraception efficace si applicable. Neutre sur HbA1c et lipides.",
  "safety_en": "FDA/EMA contraindications: acute decompensated HF, hypotension (<90/50 mmHg), sick sinus/SA block/3rd-degree AV block without demand pacemaker, baseline HR <60 bpm, pacemaker dependence, severe hepatic impairment (Child-Pugh C), and strong CYP3A4 inhibitors (ketoconazole, itraconazole, clarithromycin, ritonavir). Key risks: incident atrial fibrillation (RR 1.15, NNH 208/yr), symptomatic bradycardia, transient retinal phosphenes (3% vs 1% in SHIFT), and fetal toxicity. Clinician-directed monitoring: HR, BP, periodic 12-lead ECG (AF/conduction), hepatic panel, baseline eGFR and K⁺/Mg²⁺ for concurrent HF drugs, plus contraception where relevant. Metabolically neutral (HbA1c/lipids).",
  "human_evidence_fr": "SHIFT (2010, n=6 558, ICFEr ≤35 %, FCR ≥70 bpm) : critère composite décès CV ou hospitalisation IC réduit (HR 0,82 ; IC95 % 0,75–0,90), porté par les hospitalisations (HR 0,74). Méta-analyse en réseau 2024 (n=90 529) : réduction comparable aux iSGLT2 pour les hospitalisations IC (RR 0,27), mais mortalité globale portée par iSGLT2. À l'inverse, BEAUTIFUL (n=10 917, coronaropathie + FEVG <40 %) est neutre (HR 1,00), EDIFY (n=179, ICFEp) est neutre sur E/e', TM6 et NT-proBNP, et SIGNIFY (n=19 102, coronaropathie sans IC) est neutre globalement (HR 1,08) avec excès de risque dans l'angor CCS ≥II (p=0,02). Méta-analyse Kang & Li (n=40 357) : effet neutre sur la mortalité CV (RR 1,02) et totale (RR 1,00). Essai 2026 (n=63) : VO2 pic non améliorée à 12 semaines.",
  "human_evidence_en": "SHIFT (2010, n=6,558, HFrEF ≤35%, HR ≥70 bpm) lowered CV death or HF hospitalization (HR 0.82, 95% CI 0.75–0.90), driven by HF hospitalizations (HR 0.74). A 2024 network meta-analysis (n=90,529) showed HF hospitalization parity with SGLT2i (RR 0.27), while SGLT2i-based therapy led all-cause mortality. Conversely, BEAUTIFUL (n=10,917, CAD + LVEF <40%) was neutral (HR 1.00), EDIFY (n=179, HFpEF) was neutral on E/e', 6MWT, and NT-proBNP, and SIGNIFY (n=19,102, CAD without HF) was neutral overall (HR 1.08) with a harm interaction in CCS ≥II angina (p=0.02). Kang & Li (n=40,357) showed neutral CV (RR 1.02) and all-cause mortality (RR 1.00). A 2026 RCT (n=63) showed no 12-week peak VO2 gain.",
  "pk_liver_fr": "Biodisponibilité orale absolue ~40 % par effet de premier passage intestinal et hépatique (administration avec repas recommandée dans le RCP FDA). Liaison aux protéines plasmatiques ~70 %. Demi-vie de distribution de 2 h et demi-vie d'élimination effective ~6 h. Métabolisme oxydatif extensif intestinal et hépatique via CYP3A4 en métabolite actif équipotent N-désméthylé (S 18982, ~40 % de l'exposition du composé mère). Clairance totale 24 L/h, rénale ~4,2 L/h (~4 % excrété inchangé dans l'urine ; métabolites répartis entre selles et urines). Aucun ajustement requis en insuffisance hépatique légère à modérée (Child-Pugh A–B), mais contre-indication absolue en Child-Pugh C. Interactions majeures avec inhibiteurs et inducteurs du CYP3A4.",
  "pk_liver_en": "Absolute oral bioavailability is ~40% due to gut and hepatic first-pass metabolism (FDA labeling advises taking with meals). Plasma protein binding is ~70%, with a 2-hour distribution half-life and ~6-hour effective elimination half-life. Extensively metabolized in the gut and liver via CYP3A4 to the equipotent N-desmethylated active metabolite S 18982 (~40% of parent exposure). Total clearance is 24 L/h and renal clearance ~4.2 L/h (~4% excreted unchanged in urine; metabolites split between feces and urine). No dose adjustment is required in mild-to-moderate hepatic impairment (Child-Pugh A–B), but severe impairment (Child-Pugh C) is contraindicated. Major liability via CYP3A4 inhibitors and inducers.",
  "pmids": [
    "20801500",
    "18757088",
    "25176136",
    "28984762",
    "24951486",
    "28462519",
    "39578732",
    "43223657"
  ],
  "refs": [
    {
      "label": "FDA Label — Corlanor (ivabradine), NDA 209964",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/209964lbl.pdf"
    },
    {
      "label": "EMA EPAR — Procoralan (ivabradine)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/procoralan"
    },
    {
      "label": "SHIFT — Swedberg et al., Lancet 2010 (PMID 20801500)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20801500/"
    },
    {
      "label": "SIGNIFY — Fox et al., N Engl J Med 2014 (PMID 25176136)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25176136/"
    },
    {
      "label": "Mortality Meta-Analysis — Kang & Li, Medicine 2017 (PMID 28984762)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28984762/"
    },
    {
      "label": "AF Meta-Analysis — Martin et al., Heart 2014 (PMID 24951486)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24951486/"
    }
  ]
}
```