<!-- task_key=generics_evidence_audit:pentaerythritol_tetranitrate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Pentaerythritol Tetranitrate (PETN) — Translational Evidence Audit

**Verdict: TIER_3** (Limited & mixed evidence; unproven for longevity) | **Rx-only — doctor-discussion summary ONLY** (no personal dosing or self-medication advice) | **Category:** `cardio` | **Status:** Off-label for aging/longevity worldwide.

## 1. Clinical & Regulatory Context
Pentaerythritol tetranitrate (PETN; EU INN *pentaerithrityl tetranitrate*) is an off-patent organic nitrate NO donor distinct from nitroglycerin (GTN) and isosorbide mononitrate (ISMN) due to heme oxygenase/ferritin induction and tolerance-sparing pharmacology. Regulatory status diverges sharply:
- **US FDA:** Withdrew all PETN NDAs/ANDAs on July 13, 2020 under DESI (85 FR 42002, doc. 2020-15010), citing lack of substantial evidence of effectiveness for angina prophylaxis.
- **Germany (EU):** *Pentalong 50 mg* remains authorized on prescription for chronic stable angina prophylaxis (80 mg tablet discontinued ca. 2014).

*Search-hygiene note:* PubMed "PETN" hits involving explosives/detonators or phosphoethanolamine (pEtN) were excluded.

## 2. Landmark Human Clinical Trials & Observed Regimens
Zero human RCTs have evaluated PETN for lifespan, healthspan, biological aging, all-cause mortality, or MACE. All three modern double-blind RCTs missed their primary endpoints:
- **CLEOPATRA (`PMID 24071762`, Eur Heart J 2014):** Angina RCT (n=655 ITT: 328 PETN vs. 327 placebo) on beta-blocker background; observed regimen 80 mg BID (morning/midday) for 12 weeks. Primary endpoint total exercise duration (TED) was neutral (`P=0.423`). Pre-specified subgroups showed a trend for baseline TED ≤9 min (n=257, `P=0.054`) and benefit when symptomatic at low workload (n=120, `P=0.017`). Safety matched placebo.
- **PENTA (`PMID 19957087`, Clin Res Cardiol 2010):** CAD endothelial RCT (n=80); observed regimen 80 mg TID for 8 weeks. Primary brachial FMD failed (`+1.6±3.3%` vs. `+1.4±4.1%`, `P=0.7`). Secondary NMD (`+3.8±5.5%` vs. `+0.6±4.2%`, `P=0.004`), flow volume (`P=0.04`), and velocity (`P=0.01`) rose; bilirubin, ferritin, TBARS, CRP, and ALDH-2 did not differ.
- **Tolerance & Preconditioning RCTs:** Over 7 days in healthy volunteers (`PMID 11527645`, n=30), observed PETN 60 mg TID avoided tolerance (`p<0.05`) and lipid-peroxidation isoprostane rises seen with continuous GTN (`38±3` vs. `59±6` vs. control `38±5 µg/mL`, `p<0.005`). Single-dose PETN 80 mg (`PMID 17641250`, n=37) prevented ischemia-reperfusion FMD blunting (`8.1±1.3%` vs. `1.9±0.6%` no therapy, `P<0.05`), unlike ISMN (`3.6±0.8%`, ns), and was vitamin C-insensitive.
- **Obstetric Perfusion RCT & Meta-Analysis:** Multicenter RCT (`PMID 35931132`, n=307 analyzed; observed Pentalong 50 mg BID) missed its primary FGR/perinatal death composite (`41.1%` vs. `45.5%`, aRR 0.90 [0.69–1.17], `P=.43`), but reduced secondary preterm birth (aRR 0.73, `P=.01`) and pregnancy-induced hypertension (aRR 0.65, `P=0.01`). Meta-analysis (`PMID 39554591`, 2 RCTs, n=417) found no significant FGR (RR 0.83 [0.66–1.04]) or perinatal mortality reduction (RR 0.64 [0.26–1.58]), with moderate-certainty preterm birth reduction (RR 0.74 [0.58–0.93]). Twelve-month offspring follow-up (`PMID 38460823`, n=240) showed no excess adverse events and higher age-appropriate development (`P=.018`).

## 3. Human Pharmacokinetics
In Weber et al. (`PMID 8573222`, n=24 healthy men, 100 mg oral dose), 0/120 pilot samples detected unchanged PETN or PE-tri-N (>50 pg/mL), confirming near-complete first-pass metabolism. Mean peak PE-di-N reached 17 ng/mL (~3 h, t½ 4–5 h); PE-mono-N reached 79 ng/mL (~7 h, t½ 10–11 h). Relative bioavailability of *Pentalong 50 mg* vs. trituration was 280–290% (PE-di-N AUC).

## 4. Safety, Contraindications & Lab Monitoring
- **Absolute contraindications:** PDE5 inhibitors (sildenafil, tadalafil, vardenafil), riociguat (sGC stimulator), severe hypotension, cardiogenic shock, acute circulatory failure, hypertrophic obstructive cardiomyopathy, severe anemia, raised intracranial pressure.
- **Adverse events:** Headache, flushing, orthostatic hypotension, reflex tachycardia; rare methemoglobinemia (primarily overdose).
- **Monitoring:** Seated/standing BP and HR. No PETN-specific toxicity lab panel is mandated; baseline/follow-up eGFR, lipids, HbA1c, K+, and hepatic panel guide management of underlying cardiometabolic disease.

## 5. Physician-Discussion Synthesis
PETN has distinctive tolerance-sparing NO-donor pharmacology versus GTN/ISMN, yet neutral primary endpoints across all three modern RCTs, US FDA withdrawal, absent longevity outcomes, and severe PDE5i/riociguat interactions place it at **Tier 3**: unproven and not recommended for geroprotection.

```json
{
  "id": "pentaerythritol_tetranitrate",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Tétranitrate de pentaérythritol (PETN)",
  "name_en": "Pentaerythritol Tetranitrate (PETN)",
  "subtitle_fr": "Nitrate organique à longue durée d'action (Rx hors-AMM longévité)",
  "subtitle_en": "Long-acting organic nitrate (Rx, off-label for longevity)",
  "verdict_fr": "Niveau 3 — Preuves limitées et mixtes, non établi en longévité",
  "verdict_en": "Tier 3 — Limited & mixed evidence, unproven for longevity",
  "profile_fr": "Le tétranitrate de pentaérythritol (PETN, DCI européenne pentaérithrityl tétranitrate) est un nitrate organique donneur de monoxyde d'azote (NO) historiquement prescrit dans l'angor stable chronique. Contrairement à la nitroglycérine (GTN) ou au mononitrate d'isosorbide (ISMN), il induit en laboratoire l'hème oxygénase-1 (HO-1) et limite la tolérance aux nitrates ainsi que le stress oxydatif vasculaire. Toutefois, son utilisation en longévité ou en prévention cardiovasculaire primaire est strictement hors-AMM. Aux États-Unis, la FDA a retiré toutes les autorisations (NDAs/ANDAs) en juillet 2020 (DESI, 85 FR 42002) faute de preuves suffisantes d'efficacité. En Allemagne, Pentalong 50 mg reste prescrit sur ordonnance dans l'angor stable.",
  "profile_en": "Pentaerythritol tetranitrate (PETN; EU INN pentaerithrityl tetranitrate) is an off-patent organic nitrate nitric oxide (NO) donor historically prescribed for chronic stable angina prophylaxis. Unlike nitroglycerin (GTN) or isosorbide mononitrate (ISMN), preclinical and translational data show PETN induces heme oxygenase-1 (HO-1) and ferritin, limiting nitrate tolerance and vascular oxidative stress. Use for longevity, vascular aging, or primary prevention is strictly off-label and unsupported by outcome trials. In the US, the FDA withdrew all NDAs/ANDAs in July 2020 under DESI (85 FR 42002, doc. 2020-15010) for lack of substantial evidence of effectiveness. In Germany, Pentalong 50 mg remains prescription-only for chronic stable angina.",
  "dose_form_fr": "Synthèse destinée uniquement à une discussion médicale (aucune posologie personnelle ni automédication). Forme orale Rx documentée en Allemagne : comprimés à 50 mg (Pentalong 50 mg ; la forme 80 mg a été arrêtée vers 2014). Schémas observés dans les essais cliniques publiés uniquement : 80 mg deux fois par jour (matin et midi) pendant 12 semaines dans CLEOPATRA (angor stable) ; 80 mg trois fois par jour pendant 8 semaines dans PENTA (maladie coronaire) ; 60 mg trois fois par jour pendant 7 jours chez des volontaires sains ; dose unique de 80 mg dans l'étude de préconditionnement endothélial ; 50 mg deux fois par jour (Pentalong) dans l'essai obstétrical multicentrique PETN. Ne pas initier ni ajuster sans médecin.",
  "dose_form_en": "Doctor-discussion summary ONLY — NOT personal dosing or self-medication advice. Prescription oral tablet strength still marketed in Germany: 50 mg (Pentalong 50 mg; 80 mg discontinued ca. 2014). Regimens observed in published clinical trials strictly for reference: 80 mg twice daily (morning and midday) for 12 weeks in CLEOPATRA (stable angina); 80 mg three times daily for 8 weeks in PENTA (CAD); 60 mg three times daily for 7 days in healthy volunteers; single 80 mg dose in an endothelial ischemia-reperfusion study; 50 mg twice daily (Pentalong) in the multicenter obstetric PETN trial. Requires licensed physician evaluation and supervision.",
  "safety_fr": "Contre-indications absolues (classe des nitrates) : inhibiteurs de la PDE5 (sildénafil, tadalafil, vardénafil) et riociguat (stimulateur de la sGC) en raison d'un risque d'hypotension réfractaire potentiellement fatale ; choc cardiogénique, hypotension sévère, insuffisance circulatoire aiguë, cardiomyopathie hypertrophique obstructive, anémie sévère ou hypertension intracrânienne. Effets indésirables fréquents : céphalées, bouffées vasomotrices, hypotension orthostatique, tachycardie réflexe ; rarement méthémoglobinémie (surtout en surdosage). Suivi médical : tension artérielle, fréquence cardiaque et recherche d'orthostatisme. Aucun bilan biologique toxique spécifique obligatoire au PETN, mais bilan de fond adapté à la pathologie (DFGe, bilan lipidique, HbA1c, K+).",
  "safety_en": "Absolute contraindications (organic nitrate class): concomitant PDE5 inhibitors (sildenafil, tadalafil, vardenafil) or the sGC stimulator riociguat due to life-threatening refractory hypotension; cardiogenic shock, severe hypotension, acute circulatory failure, hypertrophic obstructive cardiomyopathy, severe anemia, or raised intracranial pressure. Common adverse effects: headache, flushing, orthostatic hypotension, reflex tachycardia; rare nitrate-class methemoglobinemia (mainly overdose). Clinical monitoring focuses on seated/standing blood pressure and heart rate. No drug-specific toxicity lab panel is mandated for PETN, though baseline and follow-up eGFR, lipids, HbA1c, K+, and hepatic panel guide management of underlying cardiometabolic disease.",
  "human_evidence_fr": "Aucun essai randomisé (ECR) humain n'a évalué le PETN sur la longévité, la mortalité globale ou les événements cardiovasculaires majeurs. Les trois grands ECR modernes ont manqué leur critère principal : CLEOPATRA (n=655, 12 sem.) n'a pas amélioré la durée d'effort (P=0,423 ; signal en sous-groupe symptomatique à faible capacité n=120, P=0,017) ; PENTA (n=80, 8 sem.) n'a pas modifié la FMD brachiale (P=0,7) mais a amélioré la NMD (P=0,004) et le débit microcirculatoire ; l'essai obstétrical PETN (n=307) a échoué sur le composite RCIU/décès périnatal (P=0,43), confirmé par méta-analyse (2 ECR, n=417 ; RR RCIU 0,83 [0,66–1,04]), avec signal secondaire sur la prématurité (RR 0,74 [0,58–0,93]). Des études courtes (n=30 et n=37) confirment l'absence de tolérance et la protection FMD post-ischémie vs GTN/ISMN.",
  "human_evidence_en": "No human RCT has evaluated PETN for lifespan, healthspan, all-cause mortality, or major adverse cardiovascular events. All three modern landmark double-blind RCTs missed their primary endpoints: CLEOPATRA (n=655, 12 wks) showed no gain in total exercise duration (P=0.423; subgroup benefit only if symptomatic at low workload, n=120, P=0.017); PENTA (n=80, 8 wks) showed no change in brachial FMD (P=0.7), though NMD (P=0.004) and hyperemic flow rose; the multicenter obstetric PETN trial (n=307) missed its FGR/perinatal death composite (P=0.43), echoed by meta-analysis (2 RCTs, n=417; FGR RR 0.83, 95% CI 0.66–1.04) alongside a secondary preterm birth reduction (RR 0.74, 0.58–0.93). Short trials (n=30, n=37) show absent tolerance and preserved post-ischemia FMD versus GTN/ISMN.",
  "pk_liver_fr": "Métabolisme de premier passage hépatique quasi complet : dans l'étude pharmacocinétique humaine de Weber et al. (1995, n=24 volontaires sains, 100 mg PO), aucun des 120 prélèvements pilotes n'a détecté de PETN inchangé ni de trinitrate (PE-tri-N) au-dessus de 50 pg/mL. Les métabolites mesurables sont le dinitrate (PE-di-N : Cmax moyenne 17 ng/mL à ~3 h, demi-vie d'élimination 4–5 h) et le mononitrate (PE-mono-N : Cmax 79 ng/mL à ~7 h, demi-vie 10–11 h). La biodisponibilité relative du comprimé (Pentalong 50 mg) par rapport à la trituration atteignait 280–290 % sur l'ASC du PE-di-N. Compte tenu de l'importance de la clairance hépatique et de l'absence de données dédiées chez le cirrhotique ou l'insuffisant rénal sévère, la prudence clinique s'impose.",
  "pk_liver_en": "Near-complete first-pass metabolism: in Weber et al. (1995, n=24 healthy male volunteers, 100 mg oral dose), zero of 120 pilot plasma samples contained unchanged PETN or pentaerithrityl trinitrate (PE-tri-N) above the 50 pg/mL quantification limit. Measurable active/downstream metabolites are pentaerithrityl dinitrate (PE-di-N: mean Cmax 17 ng/mL at ~3 h, elimination half-life 4–5 h) and mononitrate (PE-mono-N: mean Cmax 79 ng/mL at ~7 h, half-life 10–11 h). Relative bioavailability of the 50 mg tablet (Pentalong) versus aqueous trituration reached 280–290% based on PE-di-N AUC. Because systemic exposure depends heavily on first-pass biotransformation and excretion, caution applies in severe hepatic or renal impairment pending dedicated PK data.",
  "pmids": [
    "24071762",
    "19957087",
    "11527645",
    "17641250",
    "35931132",
    "39554591",
    "8573222",
    "38460823"
  ],
  "refs": [
    {
      "label": "Münzel T et al. CLEOPATRA RCT (Eur Heart J 2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24071762/"
    },
    {
      "label": "Schnorbus B et al. PENTA RCT (Clin Res Cardiol 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19957087/"
    },
    {
      "label": "Jurt U et al. Tolerance Study (J Am Coll Cardiol 2001)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11527645/"
    },
    {
      "label": "Dragoni S et al. IR Preconditioning (ATVB 2007)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17641250/"
    },
    {
      "label": "Groten T et al. PETN Multicenter RCT (AJOG 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35931132/"
    },
    {
      "label": "Heda A et al. PETN Meta-Analysis (EJOGRB X 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39554591/"
    }
  ]
}
```