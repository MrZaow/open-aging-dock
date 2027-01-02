<!-- task_key=generics_evidence_audit:eprosartan | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 (Doctor-Discussion Summary Only — Rx)

Eprosartan is an off-patent, non-biphenyl-tetrazole angiotensin II type 1 receptor blocker (ARB) approved strictly for essential hypertension and **not** approved or validated for longevity or healthspan extension. Despite solid blood pressure lowering, unique active-state AT1 inverse-agonist binding in vitro (PMID 29570771), and minimal CYP450 drug-interaction liability, human aging-relevant evidence is limited, indirect, and weaker than better-studied ARBs (e.g., telmisartan, losartan, candesartan). Branded Teveten has been commercially discontinued in the US and phased out or withdrawn in several other markets.

### Landmark Human Clinical Trials & Meta-Analyses
- **MOSES (PMID 15879332, Stroke 2005):** Prospective, randomized, open-label, blinded-endpoint (PROBE) trial in 1,405 hypertensive patients with CT/MRI-proven stroke or TIA within 24 months (mean follow-up 2.5 years), eprosartan vs nitrendipine. Blood pressure fell comparably (~137.5/80.8 vs 136.0/80.2 mmHg, confirmed on 24-h ABPM). Total mortality plus all cardiovascular/cerebrovascular events (including recurrent events) favored eprosartan (206 vs 255; IDR 0.79, 95% CI 0.66–0.96, P=0.014), driven by cerebrovascular events (102 vs 134; IDR 0.75, 95% CI 0.58–0.97, P=0.03), while CV events trended non-significantly (77 vs 101; IDR 0.75, 95% CI 0.55–1.02, P=0.06). **Critique (PMID 16645128):** Open-label design and recurrent-event incidence density (including TIAs) weaken causal certainty for first hard events or mortality.
- **Eprosartan Monotherapy Meta-Analysis (PMID 21881888, Eur J Clin Pharmacol 2012):** 22 RCTs (n=6,460). Eprosartan lowered SBP vs placebo (WMD 6.55 mmHg, 95% CI 4.86–8.25) and modestly vs losartan (WMD 2.24 mmHg, 95% CI 0.08–4.40), with BP lowering similar to enalapril, telmisartan, valsartan, and nitrendipine.
- **Elderly Isolated Systolic Hypertension (PMID 15042114, J Hum Hypertens 2004):** 13-week double-blind, placebo-controlled RCT (n=283 aged >=60 years). Sitting SBP fell 16.1 vs 8.4 mmHg placebo (P<0.0001); post hoc pulse pressure fell from 87.6 to 70.7 mmHg (vs 87.3 to 78.2 placebo).
- **Long-Term ARB Meta-Analysis (PMID 26684588, J Am Soc Hypertens 2016):** 7 unique trials (n=16,864, including one eprosartan arm). Stroke risk declined vs non-ARB comparators (RR 0.79, 95% CI 0.66–0.96), with **no statistically significant reductions** in MI, heart failure hospitalization, or mortality (cardiovascular or all-cause).
- **OSCAR Cognitive Study (PMID 23748626, JRAAS 2015):** 12-month observational follow-up (n=3,600 of 25,745 enrolled). Mean BP fell from 164.3/92.8 to 130.9/79 mmHg and MMSE rose from 26.3 ± 3.5 to 27.8 ± 2.7 (P<0.001). Open-label, uncontrolled design means practice effects, attrition, and BP lowering confound any drug-specific neuroprotection claim.
- **Neutral Translational RCTs:** Metabolic syndrome crossover trial (NCT04954560, n=16, PMID 34527078) was neutral on fasting/post-fructose uric acid and lipids vs losartan. Diastolic dysfunction RCT (n=97, 6 months, PMID 20229056) showed no diastolic function improvement vs non-ARBs. ADEPT CHF trial (n=36, 8 weeks, PMID 11320369) found no LVEF gain added to ACE inhibitors (P=0.97).

### Observed Trial Regimens & Pharmacokinetics (No Personal Dosing Advice)
Published trials studied oral **eprosartan mesylate** (600 mg base equivalent once daily in OSCAR and metabolic trials [PMID 22277139, 34527078]; 600–1,200 mg once daily ± HCTZ 12.5 mg in elderly ISH [PMID 15042114]; 400–800 mg daily in ADEPT [PMID 11320369]). Oral bioavailability is low (~13%, PMID 9737815), protein binding ~98%, oral t1/2 5–9 h, minimal CYP450 metabolism (<2% urinary glucuronide), and OATP1B1/MRP2-mediated biliary clearance (PMID 24911086, 10213525). Total AUC rises ~40% in hepatic disease (PMID 9469680), ~2-fold in older men (PMID 9764969), and unbound AUC rises ~185–210% in severe renal impairment (PMID 9549643).

### Contraindications, Monitoring & Off-Label Status
- **Contraindications:** 2nd/3rd-trimester pregnancy (RAAS fetotoxicity), severe hepatic impairment, bilateral renal artery stenosis (or solitary-kidney stenosis), hypersensitivity, and concomitant aliskiren in diabetes or eGFR <60 mL/min/1.73 m2.
- **Lab Monitoring:** Baseline and periodic serum creatinine/eGFR, potassium, sodium, and BP (closer follow-up in older adults, CKD, diabetes, heart failure, or concomitant diuretics/NSAIDs); avoid routine dual RAAS blockade.
- **Off-Label Status:** No approved longevity or normotensive neuroprotection indication; preclinical Nrf2/HO-1, TLR4/NF-κB, and hepatotoxicity reports (PMID 43252690, 39945248) remain non-clinical hypotheses. Review recent expert opinion (PMID 39435482) in light of absent mortality benefit.

```json
{
  "id": "eprosartan",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Éprosartan",
  "name_en": "Eprosartan",
  "subtitle_fr": "ARA II hors brevet (sartan non biphényl-tétrazole) — prévention vasculaire et vieillissement",
  "subtitle_en": "Off-patent ARB (non-biphenyl-tetrazole sartan) — vascular prevention & aging audit",
  "verdict_fr": "Tier 3 — Preuve longévité indirecte, non justifié hors HTA",
  "verdict_en": "Tier 3 — Indirect longevity evidence; no normotensive rationale",
  "profile_fr": "L'éprosartan est un antagoniste sélectif des récepteurs AT1 de l'angiotensine II (ARA II) à structure non biphényl-tétrazole, indiqué dans l'hypertension artérielle essentielle (hors indication pour la longévité). In vitro, il se distingue comme agoniste inverse robuste de l'état actif du récepteur AT1 (mutant N111G), contrairement à certains sartans de classe (PMID 29570771). Sa pertinence géroscientifique reste toutefois indirecte : elle repose sur le contrôle de la pression artérielle systolique/pulsée et la prévention vasculaire cérébrale chez l'hypertendu à risque, sans bénéfice démontré sur la longévité humaine ni essai randomisé en prévention cognitive. Sa commercialisation (Teveten) a été interrompue aux États-Unis et dans plusieurs marchés pour motifs commerciaux.",
  "profile_en": "Eprosartan is a selective, non-biphenyl-tetrazole angiotensin II type 1 receptor blocker (ARB) indicated for essential hypertension (off-label for longevity). Preclinically, it acts as a robust inverse agonist of the constitutively active N111G-AT1 receptor state, differing from biphenyl-tetrazole comparators such as candesartan or telmisartan in vitro (PMID 29570771). Its geroscience relevance remains indirect—mediated by systolic/pulse pressure control and cerebrovascular protection in hypertensive adults—with no human lifespan proof, no randomized dementia prevention trial, and neutral metabolic/diastolic remodeling trials. Branded Teveten has been commercially discontinued in the United States and withdrawn or phased out in several other jurisdictions.",
  "dose_form_fr": "Document de discussion médicale uniquement (aucune posologie personnelle). Forme orale étudiée : comprimés pelliculés de mésylate d'éprosartan (équivalent à 600 mg d'éprosartan dans les schémas de référence hors États-Unis). Régimes observés dans les essais cliniques publiés : 600 mg/jour en prise matinale unique (étude métabolique croisée NCT04954560, PMID 34527078 ; suivi observationnel OSCAR, PMID 23748626) ; titration 600 à 1 200 mg/jour chez les sujets âgés avec HTA systolique isolée, éventuellement associée à l'hydrochlorothiazide 12,5 mg (PMID 15042114) ; 400 à 800 mg/jour ajoutés à un IEC dans l'insuffisance cardiaque chronique (ADEPT, PMID 11320369). Prise indifférente aux repas.",
  "dose_form_en": "Doctor-discussion reference only (no personal dosing advice). Studied oral formulation: film-coated eprosartan mesylate tablets (600 mg eprosartan base equivalent in reference non-US SmPCs). Regimens observed in published trials include 600 mg once daily (metabolic syndrome crossover NCT04954560, PMID 34527078; OSCAR observational cohort, PMID 23748626), 600-1,200 mg once daily with optional hydrochlorothiazide 12.5 mg in older adults with isolated systolic hypertension (PMID 15042114), and 400-800 mg daily added to an ACE inhibitor in chronic heart failure (ADEPT, PMID 11320369). Food impact is clinically minor, allowing administration with or without meals.",
  "safety_fr": "Profil de tolérance proche du placebo dans les essais HTA (vertiges, céphalées, asthénie ; nettement moins de toux sèche que les IEC). Contre-indications majeures : grossesse (2e et 3e trimestres, fœtotoxicité RAAS — arrêt dès grossesse détectée), insuffisance hépatique sévère, sténose bilatérale des artères rénales ou sur rein unique, hypersensibilité et association à l'aliskirène chez le diabétique ou si DFGe <60 mL/min/1,73 m2. Prudence si déplétion volémique, insuffisance rénale ou blocage RAAS combiné (IEC/ARA II non recommandé). Suivi biologique discuté avec le médecin : DFGe/créatinine, kaliémie, natrémie et pression artérielle avant instauration puis périodiquement (surtout si sujet âgé, diabète ou IRC).",
  "safety_en": "Placebo-like tolerability in hypertension trials (dizziness, headache, asthenia; lower dry-cough incidence than ACE inhibitors). Key contraindications: 2nd/3rd-trimester pregnancy (RAAS fetotoxicity—discontinue promptly when pregnancy is detected), severe hepatic impairment, bilateral renal artery stenosis or stenosis of a solitary kidney, hypersensitivity, and concomitant aliskiren in diabetes or eGFR <60 mL/min/1.73 m2. Caution in volume depletion, chronic kidney disease, heart failure, or dual RAAS blockade. Standard clinician lab monitoring includes baseline and periodic eGFR/creatinine, serum potassium, sodium, and blood pressure, especially in older adults, diabetic patients, or those on diuretics.",
  "human_evidence_fr": "MOSES (n=1 405, HTA + AVC/AIT récent, 2,5 ans, vs nitrendipine, PMID 15879332) réduit le critère composite (206 vs 255 ; IDR 0,79, IC95 % 0,66-0,96, p=0,014) et les événements cérébrovasculaires (IDR 0,75, p=0,03) à PA égale (~137/80 mmHg), mais en ouvert (PROBE) et tiré par les récidives (critique PMID 16645128). Une méta-analyse de 22 ECR (n=6 460, PMID 21881888) confirme la baisse tensionnelle (PAS -6,55 mmHg vs placebo). Chez les >=60 ans avec HTA systolique isolée (n=283, PMID 15042114), la pression pulsée baisse (87,6 à 70,7 mmHg). Une méta-analyse ARA II (n=16 864, PMID 26684588) ne montre aucun gain sur IDM, insuffisance cardiaque ou mortalité. OSCAR (n=3 600, PMID 23748626) est non contrôlé (MMSE +1,5) ; les ECR métabolique (PMID 34527078) et diastolique (PMID 20229056) sont neutres.",
  "human_evidence_en": "MOSES (n=1,405 hypertensive stroke/TIA survivors, 2.5 y, vs nitrendipine, PMID 15879332) reduced composite mortality plus CV/cerebrovascular events (206 vs 255; IDR 0.79, 95% CI 0.66-0.96, p=0.014) and cerebrovascular events (IDR 0.75, p=0.03) at similar BP (~137/80 mmHg), though its open-label PROBE design and recurrent-event composite drew critique (PMID 16645128). A 22-RCT meta-analysis (n=6,460, PMID 21881888) confirmed BP lowering (SBP -6.55 mmHg vs placebo). In older adults with ISH (n=283, PMID 15042114), pulse pressure fell from 87.6 to 70.7 mmHg. A long-term ARB meta-analysis (n=16,864, PMID 26684588) showed no gain on MI, HF hospitalization, or mortality. OSCAR (n=3,600, PMID 23748626) is uncontrolled (MMSE +1.5); uric-acid/lipid (PMID 34527078) and diastolic (PMID 20229056) RCTs were neutral.",
  "pk_liver_fr": "Biodisponibilité orale absolue faible (~13 %), par absorption gastro-intestinale limitée (Tmax 1-2 h à jeun ; repas riche en graisses réduit la Cmax de ~25 % sans impact clinique majeur, PMID 9737815). Liaison protéique élevée (~98 %), Vd ~13 L, demi-vie terminale orale 5-9 h et accumulation chronique minimale (PMID 10213525). Absence notable de métabolisme hépatique CYP450 (<2 % glucuronide urinaire) : faible risque d'interactions médicamenteuses CYP. Captation hépatique et excrétion biliaire (voie principale) médiées par OATP1B1/MRP2 (PMID 24911086). Exposition (ASC) accrue de ~40 % en maladie hépatique (PMID 9469680), doublée chez l'homme âgé (PMID 9764969) et fraction libre augmentée de ~185-210 % dans l'insuffisance rénale sévère (PMID 9549643). Suivi clinique recommandé en comorbidités.",
  "pk_liver_en": "Oral bioavailability is low (~13%) due to incomplete GI absorption (fasted Tmax 1-2 h; high-fat meals lower Cmax ~25% without major AUC change, PMID 9737815). Plasma protein binding is ~98%, Vd ~13 L, oral terminal half-life 5-9 h, with minimal steady-state accumulation (PMID 10213525). Crucially, eprosartan undergoes minimal hepatic CYP450 metabolism (<2% excreted as urinary glucuronide), conferring low CYP drug-interaction liability. Primary biliary excretion and hepatic uptake involve OATP1B1/MRP2 (PMID 24911086). Total AUC rises ~40% in hepatic disease (PMID 9469680), ~2-fold in older men (PMID 9764969), and unbound AUC rises ~185-210% in severe renal impairment (PMID 9549643); individualize clinical monitoring in frail or organ-impaired patients.",
  "pmids": [
    "15879332",
    "21881888",
    "15042114",
    "26684588",
    "23748626",
    "34527078",
    "10213525",
    "29570771"
  ],
  "refs": [
    {
      "label": "MOSES RCT — Schrader et al., Stroke 2005 (PMID 15879332)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15879332/"
    },
    {
      "label": "Eprosartan 22-RCT Meta-Analysis — Eur J Clin Pharmacol 2012 (PMID 21881888)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21881888/"
    },
    {
      "label": "Elderly ISH Trial — J Hum Hypertens 2004 (PMID 15042114)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15042114/"
    },
    {
      "label": "Long-Term ARB Meta-Analysis — J Am Soc Hypertens 2016 (PMID 26684588)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26684588/"
    },
    {
      "label": "OSCAR 12-Month Cognitive Follow-up — JRAAS 2015 (PMID 23748626)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23748626/"
    },
    {
      "label": "PK in Special Populations — Pharmacotherapy 1999 (PMID 10213525)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10213525/"
    }
  ]
}
```