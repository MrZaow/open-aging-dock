<!-- task_key=interaction_evidence_audit:glycine_plus_n_acetylcysteine_nac | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Glycine + N-Acetylcysteine (GlyNAC)

**Classification:** `SYNERGY` | **Severity:** `1/4` (benign OTC x OTC synergy; low direct interaction risk)

### 1. Pharmacokinetic & Pharmacodynamic Mechanisms
- **Direct Glycine + NAC axis:** Glutathione (GSH) is synthesized sequentially from glutamate + cysteine (rate-limiting glutamate-cysteine ligase, GCLC) and then glycine (glutathione synthetase, GSS). Co-supplying glycine and NAC addresses dual precursor deficits observed in aging, metabolic stress, and chronic infection.
- **PK interaction profile:** No clinically relevant CYP450, P-gp, UGT, absorption, or mineral-chelation interference is documented between glycine and NAC.
- **Prescription-drug caution (NAC component):** NAC donates sulfhydryl (thiol) groups that preserve bioactivation of organic nitrates. In angina patients receiving IV nitroglycerin, co-administered IV NAC attenuated nitrate tolerance and altered systemic/coronary vasodilation (PMID 9024731), illustrating why concomitant prescription nitrate therapy requires physician/pharmacist oversight for hypotension or intensified headache risk.

### 2. Human Clinical Evidence Synthesis
- **Positive small RCT (Baylor group, NCT01870193 — PMID 35975308):** In 24 older adults (12 GlyNAC at 100 mg/kg/day each vs. 12 isonitrogenous alanine placebo) over 16 weeks plus 12 young adults (2 weeks), GlyNAC improved/corrected GSH deficiency, oxidative stress, mitochondrial dysfunction, inflammation, endothelial dysfunction, insulin resistance, multiple aging hallmarks, waist circumference, systolic blood pressure, and physical function. No supplement-related adverse events were reported. Disclosure context: Baylor College of Medicine holds a patent on GlyNAC licensed commercially.
- **Null-primary independent RCT (NCT05041179 — PMID 35821844):** In 114 healthy older adults (mean age 65 y) randomized to placebo or GlyNAC (2.4, 4.8, or 7.2 g/day, 1:1 ratio) for 2 weeks, primary endpoints were not met: GSH-F:GSSG (placebo 12.49 vs. 7.2 g 12.65, p = 0.739) and GSH-T (placebo 903.5 vs. 7.2 g 959.6 mg/L, p = 0.278). However, a post-hoc subgroup with baseline MDA above median and GSH-T below median receiving 4.8 or 7.2 g/day showed higher GSH-T (905.4 vs. 819.7 mg/L, p = 0.016). Shorter duration (2 vs. 16 weeks), lower doses, and healthier baseline redox status plausibly explain the divergence.
- **Open-label & pilot trials:**
  - Older adults, 24 weeks GlyNAC + 12 weeks withdrawal (n = 8 OA + 8 YA; PMID 33783984): corrected RBC-GSH deficiency, oxidative stress, and mitochondrial fuel oxidation, and improved inflammation, endothelial function, insulin resistance, genomic damage, strength, gait speed, 6-min walk test, and cognition; benefits declined after 12-week withdrawal.
  - Type 2 diabetes, 14-day pilot (n = 10 T2D + 10 non-diabetic controls; PMID 35052658): fasted mitochondrial fatty-acid oxidation +30% (p < 0.001), glucose oxidation −47% (p < 0.01), insulin resistance −22% (p < 0.01), and plasma free fatty acids −25% (p < 0.01).
  - Aging HIV patients, 12 weeks + 8 weeks withdrawal (n = 8 PWH + 8 matched controls; PMID 33007928): improved RBC/muscle GSH, mitochondrial function, autophagy/mitophagy, oxidative stress, inflammation, cognition, and physical function; benefits receded after withdrawal.
- **Recent 2026 reviews:** Wang et al. (PMID 42232577) and Kurtz et al. (PMID 42234350) highlight promising mitochondrial, redox, and frailty signals alongside heterogeneity across baseline redox status, cohorts, and dosing protocols.

### 3. Safety, Limitations & Medical Framing
- **Tolerability:** Human trials (2 to 24 weeks) reported favorable tolerability with no serious supplement-related adverse events. Large, multi-center, independent phase 3 trials are still lacking.
- **Medical safety framing:** No personal dosing recommendation is provided. Anyone taking prescription medications — particularly organic nitrates (e.g., nitroglycerin) — or living with renal or hepatic impairment, treated diabetes, pregnancy/lactation, or complex polypharmacy should discuss GlyNAC strictly with their physician or pharmacist prior to use.

### 4. Key Gaps
- Independent, adequately powered RCTs lasting ≥16–24 weeks stratified by baseline GSH and oxidative-stress status (comparing consumer doses vs. weight-based regimens) are needed to confirm durable functional endpoints.

```json
{
  "id": "glycine_plus_n_acetylcysteine_nac",
  "pair_a": "Glycine",
  "pair_b": "N-Acetylcysteine (NAC)",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Glycine + N-Acétylcystéine (GlyNAC)",
  "name_en": "Glycine + N-Acetylcysteine (GlyNAC)",
  "subtitle_fr": "Synergie métabolique de deux précurseurs du glutathion (GSH) : bonne tolérance rapportée, efficacité humaine surtout chez les sujets en déficit redox.",
  "subtitle_en": "Metabolic synergy of two glutathione (GSH) precursors: well tolerated in trials, with human efficacy concentrated in states of redox deficit.",
  "verdict_fr": "Synergie biochimique bénigne (sévérité 1/4) entre deux compléments en vente libre : l'association glycine + NAC (« GlyNAC ») fournit conjointement deux substrats limitants de la synthèse intracellulaire du glutathion (GSH), sans interaction pharmacocinétique défavorable documentée entre eux. Toutefois, la preuve clinique humaine reste nuancée et dépend fortement du terrain redox initial.",
  "verdict_en": "Benign biochemical synergy (severity 1/4) between two OTC supplements: combining glycine and NAC (\"GlyNAC\") co-supplies two limiting substrates for intracellular glutathione (GSH) synthesis, with no documented adverse pharmacokinetic interaction between the agents. However, human clinical evidence remains nuanced and strongly dependent on baseline redox status.",
  "mechanism_fr": "Le glutathion (GSH) est un tripeptide formé de glutamate, cystéine et glycine. La NAC libère de la L-cystéine (substrat de l'étape limitante catalysée par la glutamate-cystéine ligase) tandis que la glycine intervient dans la seconde étape (glutathion synthétase) ; les deux précurseurs s'épuisent parfois avec l'âge ou le stress métabolique. Aucune compétition connue sur les enzymes CYP450, la P-gp, l'UGT, l'absorption digestive ou la chélation n'existe entre ces deux composés. En pharmacodynamie médicamenteuse, la NAC agit comme donneur de groupements thiols susceptible de potentialiser les dérivés nitrés organiques.",
  "mechanism_en": "Glutathione (GSH) is a tripeptide built from glutamate, cysteine, and glycine. NAC supplies L-cysteine for the rate-limiting step (glutamate-cysteine ligase), while glycine serves as the substrate for the second step (glutathione synthetase); both precursors can become limiting during aging or metabolic stress. No CYP450, P-gp, UGT, absorption, or chelation interference is documented between glycine and NAC themselves. Regarding prescription drug pharmacodynamics, NAC acts as a thiol donor capable of potentiating organic nitrates such as nitroglycerin.",
  "clinical_evidence_fr": "Deux essais randomisés contrastent nettement. Kumar et al. (2023, PMID 35975308 ; n=24 seniors + 12 jeunes, 16 semaines, 100 mg/kg/j chacun ; brevet institutionnel Baylor) rapporte une amélioration du déficit en GSH, du stress oxydatif, de la fonction mitochondriale, de l'inflammation, de l'insulinorésistance et des paramètres physiques sans effet indésirable lié. À l'inverse, l'essai indépendant de Lizzo et al. (2022, PMID 35821844 ; n=114 seniors sains, 2 semaines, 2,4–7,2 g/j) n'a pas atteint ses critères principaux (GSH-F:GSSG p=0,739 ; GSH-T p=0,278), mais une analyse post-hoc montre un GSH-T supérieur (905,4 vs 819,7 mg/L, p=0,016) en cas de déficit initial. Des pilotes ouverts (2020–2022) chez les seniors, DT2 et VIH montrent des gains réversibles à l'arrêt.",
  "clinical_evidence_en": "Two randomized trials show notable divergence. Kumar et al. (2023, PMID 35975308; n=24 older adults + 12 young controls, 16 weeks, 100 mg/kg/day each; institutional Baylor patent) reported improved GSH deficiency, oxidative stress, mitochondrial function, inflammation, insulin resistance, and physical function with no supplement-related adverse events. Conversely, the larger independent trial by Lizzo et al. (2022, PMID 35821844; n=114 healthy older adults, 2 weeks, 2.4–7.2 g/day) missed its primary endpoints (GSH-F:GSSG p=0.739; GSH-T p=0.278), though post-hoc analysis showed higher GSH-T (905.4 vs 819.7 mg/L, p=0.016) in subjects with low baseline GSH and high MDA. Small open-label pilots (2020–2022) in older, T2D, and HIV cohorts found gains that waned after withdrawal.",
  "guidance_fr": "Association généralement bien tolérée chez l'adulte sain dans les essais publiés (aucun événement indésirable grave attribué au GlyNAC), sans conseil posologique individuel ici. Avant toute prise concomitante avec un traitement sur ordonnance, demander l'avis d'un médecin ou d'un pharmacien : la NAC peut potentialiser l'effet vasodilatateur des dérivés nitrés organiques (ex. nitroglycérine ; risque d'hypotension ou de céphalées majorées, contexte documenté par PMID 9024731). Discussion médicale recommandée aussi en cas de pathologie rénale ou hépatique, diabète traité, grossesse, allaitement ou polymédication.",
  "guidance_en": "Generally well tolerated among healthy adults in published trials (no serious supplement-related adverse events reported), with no personal dosing advice given here. Always consult a physician or pharmacist before combining with any prescription medication: NAC acts as a thiol donor that can potentiate organic nitrates (e.g., nitroglycerin), raising the risk of hypotension or intensified headache (hemodynamic potentiation documented in PMID 9024731). Medical or pharmacist review is also advised for renal or hepatic impairment, treated diabetes, pregnancy/lactation, or complex polypharmacy.",
  "pmids": [
    "35975308",
    "35821844",
    "33783984",
    "35052658",
    "33007928",
    "42232577",
    "42234350",
    "9024731"
  ],
  "refs": [
    {
      "label": "Kumar et al., 2023 — GlyNAC RCT in Older Adults (J Gerontol A, PMID 35975308)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35975308/"
    },
    {
      "label": "Lizzo et al., 2022 — Healthy Older Adults RCT (Front Aging, PMID 35821844)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35821844/"
    },
    {
      "label": "Kumar et al., 2021 — 24-Week Pilot & Withdrawal (Clin Transl Med, PMID 33783984)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33783984/"
    },
    {
      "label": "Sekhar, 2022 — T2D Mitochondrial Pilot (Antioxidants, PMID 35052658)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35052658/"
    },
    {
      "label": "Wang et al., 2026 — GlyNAC & Healthy Aging Review (Front Nutr, PMID 42232577)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42232577/"
    },
    {
      "label": "Am J Cardiol, 1997 — NAC & Nitroglycerin Hemodynamics (PMID 9024731)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9024731/"
    }
  ]
}
```