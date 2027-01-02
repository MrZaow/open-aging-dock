<!-- task_key=generics_evidence_audit:pirenzepine_topical_peripheral_nerve_repair | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Translational Clinical Audit — Pirenzepine (Topical Peripheral Nerve Repair)

**Verdict:** `TIER_3` (Early Phase 2a structural signal in DPN; **unapproved topically**; no longevity evidence).
**Scope:** Doctor-discussion summary **only** (`rx: true`). Not dosing, compounding, or self-medication advice.

### 1. Mechanism & Preclinical Rationale
Pirenzepine is a selective M1 muscarinic receptor (M1R) antagonist originally developed orally for peptic ulcer. Rodent data show tonic M1R signaling limits sensory neurite outgrowth by suppressing AMPK-linked mitochondrial function (PMID 28094765). M1R blockade preserves PIP2, activating TRPM3 and CaMKKβ/AMPK to boost mitochondrial respiration and distal axonal repair (PMID 39694091), reversing neuropathy in diabetic (PMID 28094765, 32327528) and HIV-1 TAT (PMID 34211430) models.

### 2. Human Clinical Trials
Only **one** peer-reviewed RCT of topical pirenzepine in neuropathy is published:
- **NCT04005287 — Sivadasan & Fernyhough et al., *EBioMedicine* 2026; 123:106055 (PMID 41352124):** Double-blind Phase 2a RCT, 5 Canadian centers (Health Canada #226063, 2019–2021), **n=58** T2DM DPN adults (18–75 y, Toronto Consensus), randomized `1:1:4:4` to placebo (2 or 4 mL) or 4% pirenzepine (2 or 4 mL) once daily for **24 weeks**. Note: ClinicalTrials.gov lists safety/TEAEs as primary and IENFD/Norfolk QOL as secondary, whereas the article designates IENFD + Norfolk QOL-DN as primary efficacy endpoints.
  - **IENFD (ankle 3 mm biopsy, mITT):** LS mean change wk 24: **+2.32** (4 mL, *p*=0.006), **+1.50** (2 mL, *p*=0.048), **-0.71** (placebo, *p*=0.39); combined active vs placebo ***p*=0.012**.
  - **Clinical outcomes:** No other endpoint differed in mITT. The **10.4-point** Norfolk QOL-DN gain vs placebo (*p*<0.001) appeared **only per-protocol** (authors flag bias risk).

**Unpublished Phase 2a trials (no ClinicalTrials.gov results posted):**
- **NCT04786340** (`n=58`, completed Dec 2022): 12-wk painful T2DM DPN, 2:1 RCT, 4 mL WST-057 (4%; 146 mg free base monohydrate) vs placebo; primary safety/ECG/Draize skin outcomes.
- **NCT05005078** (`n=16`, completed Jan 2023): 16-wk HIV-DSP trial.
- **NCT05488873** (est. `n=60`, `UNKNOWN`): CIPN trial.

### 3. Observed Trial Regimens (No Dosing Advice)
No approved topical dose exists. Trials tested **4% WST-057 topical solution** at **2 mL or 4 mL daily (24 wk)** in NCT04005287, or **4 mL (146 mg free base monohydrate) daily (12 wk)** in NCT04786340. Oral tablets are **not** a validated substitute for neuropathy.

### 4. Pharmacokinetics, Hepatic & Renal Handling
PubMed human PK studies cover oral/IV dosing; peer-reviewed human topical PK curves remain unpublished:
- **Systemic PK (PMID 3790194):** Oral bioavailability 33.5% (tablet) / 20.3% (suspension); IV *t*₁/₂ 7.7±1.4 h, V₁ 0.255±0.057 L/kg, clearance 263.4±56.8 mL/min.
- **Binding/bile (PMID 3087665):** 12.6% reversible albumin binding; 13.4% irreversible bile binding to bilirubin glucuronides, enterohepatic recirculation (*t*₁/₂ 10.2 h).
- **Renal impairment (PMID 2344866):** Renal clearance tracks CrCl linearly (*r*=0.97). Harmonic mean oral *t*₁/₂ rises to **14.7 h** (mild), **18.0 h** (moderate), **17.3 h** (ESRD); hemodialysis clears ~25%.
- **Topical systemic note:** Mouse topical dosing yielded contralateral effects, confirming systemic absorption in rodents (PMID 32327528).

### 5. Safety, Contraindications & Monitoring
In NCT04005287 (PMID 41352124), related systemic TEAEs matched placebo with zero deaths, yet **administration-site reactions** were higher: **41.7% (4 mL)**, **22.6% (2 mL)** vs **8.3% (placebo)**.
- **Contraindications / exclusions (class + NCT04005287):** Hypersensitivity, uncontrolled/angle-closure glaucoma, urinary retention/enlarged prostate, ileus/pyloric stenosis/severe gastroparesis, pregnancy/lactation, foot ulcers or amputations, dialysis, AST/ALT ≥3× ULN, BP ≥180/100 mmHg, or MI/stroke ≤12 months.
- **Monitoring:** eGFR/creatinine, AST/ALT, HbA1c, CBC/chemistry, serum K⁺ (concomitant drugs), vitals (BP, HR, RR), ECG (PR/QRS/QT per NCT04786340), β-hCG if applicable, and dermal scoring.

### 6. Regulatory & Longevity Verdict
Topical **WST-057** is **unapproved** by FDA, EMA, and Health Canada (FDA Fast Track for DPN). Oral Gastrozepin (peptic ulcer, never FDA-approved) was historically marketed in parts of Europe/Asia and displaced by PPIs. One small Phase 2a histological signal without mITT clinical confirmation or Phase 2b/3 data supports **`TIER_3`**.

```json
{
  "id": "pirenzepine_topical_peripheral_nerve_repair",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Pirenzépine topique (réparation nerveuse périphérique)",
  "name_en": "Pirenzepine (Topical Peripheral Nerve Repair)",
  "subtitle_fr": "Antagoniste M1R expérimental (WST-057) — régénération axonale",
  "subtitle_en": "Investigational M1R antagonist (WST-057) — axonal repair",
  "verdict_fr": "TIER 3 — Signal structural précoce en Phase 2a (n=58) dans la neuropathie diabétique, mais non approuvé en topique et sans preuve clinique robuste en mITT ni en longévité.",
  "verdict_en": "TIER 3 — Early structural Phase 2a signal (n=58) in diabetic neuropathy, yet unapproved topically with no robust mITT clinical outcome or healthy-aging longevity evidence.",
  "profile_fr": "La pirenzépine est un antagoniste sélectif des récepteurs muscariniques M1 historiquement commercialisé par voie orale (ex. Gastrozepin) contre l'ulcère gastroduodénal, aujourd'hui largement supplanté par les IPP. Son repositionnement topique (WST-057) cible la neuropathie périphérique diabétique (NPD), chimiothérapeutique ou liée au VIH. Sur le plan mécanistique, le blocage de M1R sur les neurones sensitifs inhibe l'hydrolyse du PIP2, active le canal TRPM3 et l'axe CaMKKβ/AMPK, ce qui soutient la bioénergétique mitochondriale et la repousse axonale distale (PMID 39694091, 28094765). Synthèse réservée au dialogue médical : aucune indication anti-âge systémique validée et aucune utilisation hors essai clinique recommandée.",
  "profile_en": "Pirenzepine is a selective M1 muscarinic receptor antagonist historically marketed orally (e.g., Gastrozepin) for peptic ulcer disease and now largely superseded by PPIs. Topical repurposing (WST-057) targets diabetic peripheral neuropathy (DPN), chemotherapy-induced neuropathy, and HIV-associated neuropathy. Mechanistically, sensory-neuron M1R blockade inhibits PIP2 hydrolysis, activating the TRPM3 channel and the CaMKKβ/AMPK axis to boost mitochondrial bioenergetics and distal axonal repair (PMID 39694091, 28094765). Doctor-discussion summary only: no validated systemic anti-aging indication and no recommendation for off-trial use.",
  "dose_form_fr": "Aucune posologie approuvée n'existe pour la pirenzépine topique ; synthèse strictement descriptive à discuter avec un médecin (ne pas auto-médiquer ni préparer en magistral). Schémas observés uniquement dans des essais cliniques de Phase 2a : NCT04005287 (solution topique WST-057 à 4 %, 2 mL ou 4 mL une fois par jour sur la cheville pendant 24 semaines vs placebo) ; NCT04786340 (4 mL à 4 %, soit 146 mg de pirenzépine base libre monohydratée par jour pendant 12 semaines, résultats non publiés). La forme topique est considérée comme une nouvelle entité clinique par la FDA (statut Fast Track accordé au promoteur), sans AMM FDA, EMA ni Santé Canada. Les comprimés oraux historiques ne constituent pas un substitut validé pour la neuropathie.",
  "dose_form_en": "No approved dosing exists for topical pirenzepine; this summary strictly describes investigational regimens for physician discussion (no self-medication or compounding advice). Observed Phase 2a trial regimens only: NCT04005287 (4% WST-057 topical solution, 2 mL or 4 mL once daily applied to lower limb/ankle for 24 weeks vs matching placebo); NCT04786340 (4 mL of 4% solution, containing 146 mg pirenzepine free base monohydrate daily for 12 weeks, results unpublished). Topical WST-057 is unapproved by the FDA, EMA, and Health Canada (FDA Fast Track granted to sponsor for DPN). Historical oral ulcer tablets are not a validated substitute for peripheral neuropathy.",
  "safety_fr": "Dans l'essai de Phase 2a (n=58, 24 semaines, PMID 41352124), les événements systémiques potentiellement liés étaient similaires entre groupes et aucun décès n'a été rapporté, mais les réactions locales au site d'application étaient fréquentes : 41,7 % (4 mL), 22,6 % (2 mL) vs 8,3 % (placebo). Contre-indications/exclusions clés (protocole NCT04005287 et classe antimuscarinique) : glaucome non contrôlé/à angle fermé, rétention urinaire ou hypertrophie prostatique, gastroparésie sévère/iléus/sténose pylorique, grossesse ou allaitement, ulcères du pied ou amputations, dialyse, AST/ALT ≥3× LSN, HTA ≥180/100 mmHg ou événement cardiovasculaire majeur ≤12 mois. Surveillance médicale de référence en essai : DFGe/créatinine, bilan hépatique, HbA1c, NFS/chimie, constantes (PA, FC, FR), ECG (PR/QRS/QT dans NCT04786340), K+ si co-médications et examen cutané local.",
  "safety_en": "In the 24-week Phase 2a RCT (n=58, PMID 41352124), systemic adverse events considered related were comparable across arms with zero deaths, yet administration-site reactions were substantially higher on active drug: 41.7% (4 mL) and 22.6% (2 mL) vs 8.3% (placebo). Key contraindications and trial exclusions (NCT04005287 and antimuscarinic class): uncontrolled or angle-closure glaucoma, urinary retention or enlarged prostate, severe gastroparesis/ileus/pyloric stenosis, pregnancy or breastfeeding, foot ulcers or lower-limb amputations, dialysis, AST/ALT ≥3× ULN, BP ≥180/100 mmHg, or major cardiovascular event within 12 months. Trial-aligned monitoring includes eGFR/creatinine, AST/ALT, HbA1c, CBC/chemistry, vitals (BP, HR, RR), ECG (PR/QRS/QT in NCT04786340), serum K+ with concomitant drugs, and local skin assessments.",
  "human_evidence_fr": "Seul un essai humain randomisé en double aveugle contre placebo est publié en revue à comité de lecture (PMID 41352124, EBioMedicine 2026 ; NCT04005287) : n=58 patients DT2 avec NPD définie (critères de Toronto), 5 centres canadiens, ratio 1:1:4:4, 24 semaines. En analyse mITT, la variation LS moyenne de la densité de fibres nerveuses intraépidermiques (IENFD) à la cheville (biopsie 3 mm) était de +2,32 (p=0,006) pour 4 mL, +1,50 (p=0,048) pour 2 mL et -0,71 (p=0,39) sous placebo (groupes actifs combinés vs placebo : p=0,012). Limites majeures : aucun autre critère n'a différé en mITT ; l'amélioration de 10,4 points du score Norfolk QOL-DN (p<0,001) n'apparaît qu'en per-protocole (biais potentiel signalé par les auteurs). Les essais Phase 2a NCT04786340 (n=58, NPD douloureuse, 12 sem.) et NCT05005078 (n=16, VIH-DSP, 16 sem.) sont terminés sans résultats publiés ; NCT05488873 (CIPN) a un statut inconnu.",
  "human_evidence_en": "Only one peer-reviewed randomized double-blind placebo-controlled human trial is published (PMID 41352124, EBioMedicine 2026; NCT04005287): n=58 adults with definite T2DM DPN (Toronto Consensus), 5 Canadian university centers, 1:1:4:4 randomization, 24 weeks. In mITT, least-squares mean change from baseline in ankle intraepidermal nerve fibre density (IENFD, 3 mm punch biopsy) was +2.32 (p=0.006) for 4 mL, +1.50 (p=0.048) for 2 mL, and -0.71 (p=0.39) for placebo (combined active vs placebo: p=0.012). Key limitations: no other endpoints differed in mITT; a 10.4-point Norfolk QOL-DN gain over placebo (p<0.001) occurred only in the per-protocol set (authors warn of potential bias). Phase 2a trials NCT04786340 (n=58, 12 wk, painful DPN) and NCT05005078 (n=16, 16 wk, HIV-DSP) are completed without posted results; NCT05488873 (CIPN) shows unknown status.",
  "pk_liver_fr": "Données PK humaines publiées principalement pour les voies IV et orale (données topiques humaines complètes non publiées dans PubMed). Après administration orale/suspension, la biodisponibilité est faible (20,3 % à 33,5 %), avec après IV une demi-vie terminale de 7,7 ± 1,4 h, un volume V1 de 0,255 ± 0,057 L/kg et une clairance totale de 263,4 ± 56,8 mL/min (PMID 3790194). La liaison plasmatique à l'albumine est faible et réversible (12,6 %), contre 13,4 % de liaison irréversible aux glucuronides biliaires avec cycle entérohépatique et t1/2 de 10,2 h (PMID 3087665). L'élimination rénale est corrélée linéairement à la clairance de la créatinine (r=0,97) : t1/2 prolongée à 14,7 h (IR légère), 18,0 h (modérée) et 17,3 h (terminale), avec ~25 % d'épuration par hémodialyse (PMID 2344866). Chez la souris, l'application topique entraîne une absorption systémique mesurable (effets controlatéraux, PMID 32327528).",
  "pk_liver_en": "Published human PK data derive mainly from IV and oral studies; complete peer-reviewed human topical PK curves are not yet indexed in PubMed. Systemic bioavailability is low orally (33.5% tablet; 20.3% suspension), with IV terminal t1/2 7.7 ± 1.4 h, V1 0.255 ± 0.057 L/kg, and total clearance 263.4 ± 56.8 mL/min (PMID 3790194). Reversible plasma albumin binding is 12.6%, whereas hepatic bile exhibits 13.4% irreversible binding to bilirubin glucuronides with enterohepatic recirculation and t1/2 10.2 h (PMID 3087665). Renal clearance correlates linearly with creatinine clearance (r=0.97): oral harmonic mean t1/2 rises to 14.7 h (mild), 18.0 h (moderate), and 17.3 h (ESRD), with ~25% cleared by hemodialysis (PMID 2344866). Notably, rodent topical dosing produced contralateral effects confirming measurable systemic exposure in mice (PMID 32327528).",
  "pmids": [
    "41352124",
    "39694091",
    "28094765",
    "32327528",
    "34211430",
    "3790194",
    "3087665",
    "2344866"
  ],
  "refs": [
    {
      "label": "PubMed 41352124 — EBioMedicine 2026 (Phase 2a RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41352124/"
    },
    {
      "label": "ClinicalTrials.gov — NCT04005287 (24-wk DPN)",
      "url": "https://clinicaltrials.gov/study/NCT04005287"
    },
    {
      "label": "ClinicalTrials.gov — NCT04786340 (12-wk Painful DPN)",
      "url": "https://clinicaltrials.gov/study/NCT04786340"
    },
    {
      "label": "ClinicalTrials.gov — NCT05005078 (16-wk HIV-DSP)",
      "url": "https://clinicaltrials.gov/study/NCT05005078"
    },
    {
      "label": "PubMed 39694091 — Mol Metab 2025 (TRPM3/AMPK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39694091/"
    },
    {
      "label": "PubMed 2344866 — Eur J Clin Pharmacol 1990 (Renal PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2344866/"
    }
  ]
}
```