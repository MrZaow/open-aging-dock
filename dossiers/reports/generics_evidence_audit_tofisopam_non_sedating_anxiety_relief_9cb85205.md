<!-- task_key=generics_evidence_audit:tofisopam_non_sedating_anxiety_relief | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 — Exploratory Symptom-Relief Niche (Not a Longevity Agent)

**Scope:** Prescription-only (`rx: true`), doctor-discussion summary ONLY — never personal dosing, prescribing, or self-medication advice.

Tofisopam (licensed in select countries as Grandaxin) is an atypical 2,3-benzodiazepine (homophtalazine) lacking classic 1,4-benzodiazepine GABA-A site binding, muscle relaxation, or anticonvulsant effects. **Zero published human longevity, healthspan, mortality, or biological-aging trials exist.** `TIER_3` reflects modest short-term human RCT support for non-sedating anxiety relief balanced against small/older trials, narrow regulatory approval, and clinically relevant CYP3A4 drug-interaction (DDI) risks.

### 1. Landmark Human Trials & Preclinical Context
- **GAD Crossover Pilot — Kokoszka 2024 (PMID 38276013; 2001 protocol `KB/81/K/2001`, n=66 randomized, 61 completed):** Double-blind, placebo- and diazepam-controlled crossover (three 2-week phases: Phase I active/placebo, Phase II washout, Phase III active crossover). Tofisopam (50 mg TID) and diazepam (5 mg TID) both reduced HARS anxiety scores vs placebo (`p < 0.001`), with no active-group difference. Adverse reactions were lower with tofisopam (Phase I: 5.9% vs 10.6%; Phase III: 1.6% vs 23%); withdrawal matched placebo (except tinnitus: 21.94 vs 18.5, `p < 0.05`); cognitive items did not worsen. Caveats: 23-year publication lag, small sample, 2-week blocks, longer diazepam half-life (24–48 h vs ~6–8 h).
- **Anxiety/Depression RCT — Goldberg 1979 (PMID 32777, n=57, 4 weeks):** Beat placebo on anxiety ratings, especially somatic items; adverse events 21% vs 10% placebo.
- **Psychomotor & Ethanol — Seppälä 1980 (PMID 6109345, n=12 healthy men):** Unlike diazepam 10 mg, tofisopam alone spared psychomotor performance; combined with ethanol (0.8 g/kg), all psychomotor measures deteriorated.
- **IBS Enantiomer Phase 2 — Leventer 2008 (PMID 17973974, n=140, 12 weeks):** *Dextofisopam* (single enantiomer, not racemic tofisopam) beat placebo on overall relief (`p = 0.033`), though benefit waned and worsening abdominal pain rose (12% vs 4%).
- **Uric Acid Pilot — Hatayama 2015 (PMID 25619490, n=5 healthy subjects, single dose):** Lowered plasma uric acid 36% at 2.5 h (urinary excretion +459%, fractional +559%), but cut plasma oxypurinol (allopurinol metabolite) by 15–21%.
- **Preclinical-only signals:** Selective PDE inhibition (`PDE-4A1` 0.42 µM, `PDE-10A1` 0.92 µM; PMID 20967473), rat MI NLRP3/IL-1β/caspase-1 attenuation (PMID 39448368), and rat scopolamine anti-amnesic effects (PMID 31981560) — unproven in humans.

### 2. Observed Trial Regimens & Off-Label Status
- **Observed trial regimens (NOT recommendations):** Oral racemic tofisopam: `50 mg` TID (`150 mg/day`) × 2 weeks in GAD (PMID 38276013); `100 mg` single or `100+50+50+100 mg` over 2 days (PMID 6109345); `300 mg` single dose in uricosuric testing (PMID 25619490). Dextofisopam: `200 mg` BID × 12 weeks in IBS (PMID 17973974).
- **Regulatory status:** Off-patent Rx drug; NOT FDA-approved (US) and NOT centrally EMA-authorized. Nationally licensed in select countries (e.g., Hungary, Czech Republic, Slovakia, Lithuania, Latvia, Japan, Argentina, India). Longevity, neuro-/cardioprotection, or gout uses are strictly **off-label**.

### 3. Pharmacokinetics & CYP3A4 Interactions
Rapid absorption, short parent half-life (~6–8 h; PMID 38276013), and wide inter-individual plasma variability (PMID 16682162). Hepatic metabolism is enantioselective (PMID 17646282): (R)-tofisopam via **CYP2C9** (M3) and (S)-tofisopam via **CYP3A4** (M1), converging on M5. In human recombinant CYP3A4 supersomes, tofisopam inhibits CYP3A4 (`IC50 = 0.8 µM` vs ketoconazole `0.03 µM`), contextualizing three reported clinical cases of elevated immunosuppressant exposure (PMID 16711396). Human DDI work reports inhibited PK of CYP3A4-substrate midazolam (PMID 17989974); alprazolam was also evaluated (PMID 16791582).

### 4. Contraindications, Safety & Lab Monitoring
- **Cautions/exclusions:** Pregnancy, breastfeeding, and severe medical instability (excluded in PMID 38276013); strict alcohol avoidance (PMID 6109345); caution with narrow-TI CYP3A4 substrates (e.g., immunosuppressants, midazolam, select statins/CCBs) and allopurinol (reduced oxypurinol; PMID 25619490).
- **Clinician-guided labs:** No validated longevity-specific toxicity biomarker exists; discuss baseline/periodic **ALT/AST/bilirubin**, **eGFR/creatinine**, **uric acid** (if hyperuricemic/on allopurinol), and **TDM** for CYP3A4 immunosuppressants. Baseline **lipids, HbA1c, K+** reflect broader polypharmacy review in older adults.
- **Takeaway:** Strictly for clinician-guided discussion of short-term, non-sedating anxiety where licensed — not a longevity therapy.

```json
{
  "id": "tofisopam_non_sedating_anxiety_relief",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Tofisopam (anxiolytique non sédatif)",
  "name_en": "Tofisopam (Non-Sedating Anxiety Relief)",
  "subtitle_fr": "2,3-benzodiazépine atypique sans sédation classique — preuve limitée au court terme, inhibiteur CYP3A4",
  "subtitle_en": "Atypical 2,3-benzodiazepine without classic sedation — short-term evidence only, CYP3A4 inhibitor",
  "verdict_fr": "TIER 3 : preuves humaines modestes à court terme contre l'anxiété, aucun essai de longévité et risque d'interactions CYP3A4.",
  "verdict_en": "TIER 3: modest short-term human anxiety RCTs, zero longevity trials, and clinically relevant CYP3A4 interaction risk.",
  "profile_fr": "Le tofisopam (Grandaxin dans certains pays) est une 2,3-benzodiazépine atypique (homophtalazine) prescrite uniquement sur ordonnance (Rx). Contrairement aux 1,4-benzodiazépines classiques, il ne se fixe pas sur le site benzodiazépine du récepteur GABA-A et n'entraîne ni myorelaxation ni effet anticonvulsivant. Il cible des récepteurs des ganglions de la base et inhibe sélectivement certaines phosphodiestérases (PDE4A1, PDE10A1) in vitro. Aucune donnée humaine de longévité, de mortalité ou de vieillissement biologique n'existe : son intérêt potentiel reste cantonné au soulagement symptomatique de l'anxiété non sédative, en discussion médicale.",
  "profile_en": "Tofisopam (marketed in select countries as Grandaxin) is an Rx-only atypical 2,3-benzodiazepine (homophtalazine). Unlike classic 1,4-benzodiazepines, it does not bind the GABA-A benzodiazepine site and lacks appreciable muscle-relaxant or anticonvulsant activity. It exhibits basal ganglia binding and selective in vitro phosphodiesterase inhibition (PDE4A1, PDE10A1). Zero human trials evaluate longevity, mortality, or biological aging; any discussion remains strictly limited to short-term, non-sedating anxiety relief under physician supervision.",
  "dose_form_fr": "Fiche informative pour discussion médicale uniquement — aucun conseil de posologie personnelle ni d'automédication. Forme galénique historique : comprimés oraux de tofisopam racémique. Schémas observés strictement dans les essais cliniques : 50 mg trois fois/jour (150 mg/j) pendant 2 semaines dans l'anxiété généralisée (PMID 38276013) ; dose unique de 100 mg ou schéma répété 100+50+50+100 mg sur 2 jours en test psychomoteur (PMID 6109345) ; 300 mg en prise unique pour l'effet uricosurique (PMID 25619490). Énantiomère dextofisopam testé à 200 mg deux fois/jour sur 12 semaines dans le SII (PMID 17973974). Non approuvé FDA ni EMA centralisé ; usage longévité strictement hors AMM.",
  "dose_form_en": "Doctor-discussion summary ONLY — never personal dosing or self-medication advice. Dosage form: oral racemic tofisopam tablets where licensed. Observed trial regimens strictly from published studies: 50 mg three times daily (150 mg/day) for 2 weeks in generalized anxiety disorder (PMID 38276013); 100 mg single or 100+50+50+100 mg repeated over 2 days in psychomotor testing (PMID 6109345); 300 mg single oral dose for uricosuric evaluation (PMID 25619490). Enantiomer dextofisopam was studied at 200 mg twice daily for 12 weeks in IBS (PMID 17973974). Not FDA-approved or centrally EMA-authorized; any longevity use is strictly off-label.",
  "safety_fr": "Synthèse Rx pour médecin uniquement. Contre-indications et exclusions clés : grossesse, allaitement et instabilité médicale grave (exclus dans PMID 38276013). Éviter strictement l'alcool : altération psychomotrice démontrée malgré l'absence de sédation seul (PMID 6109345). Risque majeur d'interactions CYP3A4 (cas cliniques d'élévation d'immunosuppresseurs ; inhibition du midazolam ; prudence avec les substrats CYP3A4 à marge étroite, certaines statines et inhibiteurs calciques). Réduction de l'oxypurinol sous allopurinol (PMID 25619490). Suivi biologique à discuter : ALAT/ASAT/bilirubine, DFGe/créatinine, acide urique si hyperuricémie/allopurinol et dosage des substrats CYP3A4 ; lipides, HbA1c et K+ dans le bilan gériatrique global.",
  "safety_en": "Rx doctor-discussion summary only. Key contraindications/exclusions: pregnancy, breastfeeding, and severe medical instability (excluded in PMID 38276013). Strictly avoid ethanol co-use: psychomotor impairment occurs with alcohol despite non-sedating monotherapy (PMID 6109345). Major CYP3A4 interaction liability (reported clinical cases elevating immunosuppressants; inhibited midazolam PK; caution with narrow-TI CYP3A4 substrates, select statins, CCBs). Lowered active oxypurinol levels with allopurinol (PMID 25619490). Clinician-guided labs: ALT/AST/bilirubin, eGFR/creatinine, serum uric acid if hyperuricemic/on allopurinol, and TDM for narrow-TI CYP3A4 drugs; review lipids, HbA1c, and K+ as broader polypharmacy monitoring.",
  "human_evidence_fr": "Preuves humaines limitées au court terme et aux symptômes, zéro essai de longévité. Dans un essai pilote croisé randomisé en double aveugle (PMID 38276013 ; protocole de 2001, n=66 TAG, 2 semaines), le tofisopam (50 mg 3x/j) a réduit l'anxiété (HARS) vs placebo (p < 0,001), de façon comparable au diazépam, avec moins d'effets indésirables (phase III : 1,6 % vs 23 %), un sevrage proche du placebo (hors acouphènes : 21,94 vs 18,5) et sans altération cognitive. Un ECR de 1979 (PMID 32777, n=57, 4 semaines) montre un gain anxiolytique (EI : 21 % vs 10 % placebo). Le dextofisopam a surpassé le placebo dans le SII (PMID 17973974, n=140, p = 0,033) mais avec perte d'effet partielle. Chez 5 sujets sains (PMID 25619490), 300 mg ont abaissé l'uricémie aiguë de 36 %. Effets NLRP3/mémoire observés uniquement chez le rongeur.",
  "human_evidence_en": "Human evidence is limited to small, short-term symptom trials with zero longevity RCTs. In a double-blind randomized crossover pilot (PMID 38276013; 2001 protocol published 2024, n=66 GAD, 2-week phases), tofisopam (50 mg TID) improved HARS anxiety vs placebo (p < 0.001), matching diazepam with fewer adverse reactions (Phase III: 1.6% vs 23%), placebo-like withdrawal (except higher tinnitus: 21.94 vs 18.5), and no cognitive blunting. A 4-week 1979 RCT (PMID 32777, n=57) showed anxiolytic efficacy (adverse events 21% vs 10% placebo). Dextofisopam improved IBS relief (PMID 17973974, n=140, p = 0.033), though benefit waned over time. In 5 healthy adults (PMID 25619490), 300 mg acutely lowered plasma uric acid by 36%. NLRP3/anti-amnesic findings remain rodent-only.",
  "pk_liver_fr": "Absorption rapide, demi-vie courte du composé parent (~6 à 8 h selon PMID 38276013) et forte variabilité interindividuelle plasmatique (PMID 16682162). Métabolisme hépatique énantiosélectif confirmé chez l'humain (PMID 17646282) : le (R)-tofisopam est principalement déméthylé par CYP2C9 (métabolite M3) et le (S)-tofisopam par CYP3A4 (métabolite M1), convergeant vers le métabolite M5. Sur supersomes CYP3A4 recombinants humains (PMID 16711396), le tofisopam inhibe CYP3A4 de façon dose-dépendante (IC50 = 0,8 µM contre 0,03 µM pour le kétoconazole), ce qui concorde avec l'inhibition pharmacocinétique du midazolam chez l'humain (PMID 17989974) et impose un suivi hépatique et des co-médications.",
  "pk_liver_en": "Rapid absorption, relatively short parent half-life (~6–8 h reported in PMID 38276013), and wide inter-individual plasma variability (PMID 16682162). Human hepatic metabolism is enantioselective (PMID 17646282): (R)-tofisopam undergoes predominantly CYP2C9-mediated demethylation (M3), whereas (S)-tofisopam is mainly metabolized by CYP3A4 (M1), both converging on M5. In recombinant human CYP3A4 supersomes (PMID 16711396), tofisopam dose-dependently inhibited CYP3A4 (IC50 = 0.8 µM vs ketoconazole 0.03 µM), aligning with human midazolam PK inhibition (PMID 17989974) and three reported immunosuppressant DDI cases. Vigilant hepatic and CYP3A4 medication review is essential.",
  "pmids": [
    "38276013",
    "32777",
    "6109345",
    "17973974",
    "17989974",
    "16711396",
    "17646282",
    "25619490"
  ],
  "refs": [
    {
      "label": "Kokoszka 2024 — GAD Crossover Pilot (PMC10820453)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38276013/"
    },
    {
      "label": "Goldberg 1979 — Anxiety DB RCT (PMID 32777)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32777/"
    },
    {
      "label": "Seppälä 1980 — Psychomotor & Ethanol Crossover (PMID 6109345)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6109345/"
    },
    {
      "label": "Leventer 2008 — Dextofisopam IBS RCT (PMID 17973974)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17973974/"
    },
    {
      "label": "Tóth 2008 — CYP3A4 Midazolam DDI (PMID 17989974)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17989974/"
    },
    {
      "label": "Cameron 2007 — CYP2C9/3A4 Enantioselective Metabolism (PMID 17646282)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17646282/"
    }
  ]
}
```