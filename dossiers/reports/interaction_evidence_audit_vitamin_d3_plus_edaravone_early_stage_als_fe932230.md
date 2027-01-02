<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_edaravone_early_stage_als | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Edaravone (Early-Stage ALS)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (no established direct PK/PD interaction; standard Rx counseling and oral fasting hygiene apply)

### 1. Direct Combination Evidence
A targeted NCBI PubMed search for human clinical trials, cohorts, or drug-drug interaction (DDI) studies pairing `edaravone` with `vitamin D` / `cholecalciferol` returned **zero human clinical studies**. The only preclinical co-mention used vitamin D3 plus a high-fat diet in rats solely to *induce* atherosclerosis rather than evaluate therapeutic ALS synergy.

### 2. Pharmacokinetic (PK) Assessment
- **Edaravone clearance & transporters:** Per FDA/DailyMed labeling (`RADICAVA ORS`) and human microsome studies (`PMID 22238289`), edaravone is cleared mainly by phase II conjugation: glucuronidation (60–80% urinary recovery within 48 h; predominantly **UGT1A9**, with minor UGT1A1, 1A6, 1A7, 1A8, 1A10, 2B7, and 2B17 activity) and sulfation (predominant plasma metabolite; 6–8% urinary recovery; <1% unchanged). Renal tubular handling of metabolites involves OAT1/OAT3 uptake, **BCRP/ABCG2** efflux of edaravone sulfate (`Km = 16.5 μM`), and **MRP4/ABCC4** efflux of edaravone glucuronide (`Km = 9.85 μM`; `PMID 17682070`).
- **Low CYP/DDI liability:** In a human phase 1 DDI study (`PMID 33704925`), multiple-dose oral edaravone (120 mg/day) produced no notable PK changes in coadministered **sildenafil (CYP3A4)**, **rosuvastatin (BCRP)**, or **furosemide (OAT3)**. In vitro data in the FDA label indicate no clinically relevant inhibition of CYP1A2, 2B6, 2C8, 2C9, 2C19, 2D6, 3A, UGT1A1/2B7, P-gp, OATP1B1/1B3, OAT1, OCT2, MATE1, or MATE2-K, nor induction of CYP1A2 or 2B6. Mild-to-moderate renal impairment modestly raised edaravone AUC (1.20–1.29×), and mild-to-severe hepatic impairment minimally affected AUC (1.07–1.19×).
- **Vitamin D3 pathways:** Cholecalciferol undergoes hepatic/renal hydroxylation (CYP2R1, CYP27B1) and catabolism involving CYP24A1 and CYP3A4; known clinical drug-vitamin D interactions mainly involve CYP3A4 modulation or impaired intestinal absorption (`PMID 33920130`). Because edaravone is not a CYP3A4 substrate and vitamin D3 does not clinically inhibit UGT1A9, sulfotransferases, BCRP, MRP4, or OAT1/OAT3, metabolic competition is unlikely.
- **Oral food-effect caveat:** Oral edaravone suspension (~57% bioavailability) exhibits strong food-effect attenuation with a high-fat meal (**Cmax −82%**, **AUC −61%**). Labeling requires **overnight fasting** and **no food for 1 hour after dosing** (except water). Because fat-soluble vitamin D3 is often taken with a meal, taking it alongside breakfast inside that window would impair oral edaravone exposure.

### 3. Pharmacodynamic (PD) & ALS Clinical Context
- **Edaravone alone:** In **Study 19** (`NCT01492686`, `PMID 28522181`), IV edaravone 60 mg in selected **early-stage ALS** patients slowed 24-week ALSFRS-R decline vs placebo (−5.01 vs −7.50; difference +2.49, 95% CI 0.99–3.98, p = 0.0013). Conversely, the broader 48-week phase 3 **ADORE** trial (`NCT05178810`, `PMID 43051186`) of daily oral edaravone (FNP122, 100 mg) showed no statistically significant benefit vs placebo (−12.6 vs −13.4; difference +0.78, 95% CI −1.44 to 3.00, p = 0.49).
- **Vitamin D3 alone:** A meta-analysis (`PMID 32849187`, 13 studies) reported lower 25(OH)D in ALS vs controls (MD −6 ng/mL, 95% CI −10.8 to −1.3) with likely confounding and inconsistent supplementation outcomes. A 6-month randomized trial (`PMID 31197218`, n = 48 randomized, 33 analyzed) comparing cholecalciferol 50,000, 75,000, and 100,000 IU/month found **no significant difference in ALSFRS-R or upper motor neuron progression** (p > 0.05), while highlighting the value of correcting deficiency to prevent non-motor complications.
- **Safety overlap:** No additive bleeding, serotonergic, hepatotoxic, or QT-prolongation signals are established. Edaravone carries label warnings for hypersensitivity and sodium bisulfite allergic reactions, independent of vitamin D3.

### 4. Clinical Guidance (Physician / Pharmacist Discussion Only)
- Because edaravone is a prescription ALS therapy, review any supplement plan with the treating **neurologist or pharmacist**.
- Do not present vitamin D3 as a proven ALS synergist with edaravone. If deficiency is suspected, discuss laboratory testing (`25(OH)D`, serum calcium, renal function) rather than unsupervised high-dose use.
- With oral edaravone suspension, ask the pharmacist how to separate mealtime vitamin D3 from the morning fasting window; IV edaravone has no oral food-effect constraint.

```json
{
  "id": "vitamin_d3_plus_edaravone_early_stage_als",
  "pair_a": "Vitamin D3",
  "pair_b": "Edaravone (Early-Stage ALS)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Édaravone (SLA précoce)",
  "name_en": "Vitamin D3 + Edaravone (Early-Stage ALS)",
  "subtitle_fr": "Aucune interaction PK/PD directe établie ni synergie clinique prouvée dans la SLA ; respecter le jeûne de la forme orale.",
  "subtitle_en": "No established direct PK/PD interaction or proven clinical synergy in ALS; preserve fasting separation for oral edaravone.",
  "verdict_fr": "Profil neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n’est documentée entre la vitamine D3 et l’édaravone. En revanche, aucun essai clinique humain ne démontre de synergie thérapeutique de cette association dans la SLA à un stade précoce. La vitamine D3 peut être discutée avec le neurologue pour corriger une carence documentée, sans la présenter comme un amplificateur de l’édaravone. Pour la suspension orale d’édaravone, la principale vigilance pratique concerne le respect strict de la prise à jeun à distance des repas lipidiques.",
  "verdict_en": "Neutral profile (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 and edaravone. Conversely, no human clinical trial demonstrates therapeutic synergy for this combination in early-stage ALS. Vitamin D3 may be discussed with a neurologist to correct documented deficiency, not as an edaravone efficacy booster. For oral edaravone suspension, the main practical precaution is maintaining strict fasting administration separate from fat-containing meals.",
  "mechanism_fr": "L’édaravone est surtout éliminé par conjugaison de phase II : glucuronidation (60 à 80 % retrouvés dans les urines, principalement via UGT1A9) et sulfatation, puis excrétion tubulaire rénale impliquant OAT1/OAT3, BCRP (sulfate) et MRP4 (glucuronide). Il ne dépend pas du CYP3A4 et n’inhibe ni n’induit de façon pertinente les principaux CYP, UGT1A1/2B7, P-gp ou OATP. La vitamine D3 suit une activation via CYP2R1/CYP27B1 et un catabolisme via CYP24A1/CYP3A4. Aucun chevauchement majeur de toxicité hémorragique, sérotoninergique, hépatique ou QT n’apparaît. En revanche, un repas riche en graisses réduit fortement l’absorption de l’édaravone oral (Cmax −82 %, AUC −61 %), d’où la nécessité de séparer la prise à jeun des repas et des compléments liposolubles pris au cours du repas.",
  "mechanism_en": "Edaravone is cleared mainly via phase II conjugation: glucuronidation (60–80% urinary recovery, predominantly UGT1A9) and sulfation, followed by renal tubular excretion via OAT1/OAT3, BCRP (sulfate), and MRP4 (glucuronide). It does not rely on CYP3A4 and does not meaningfully inhibit or induce major CYP enzymes, UGT1A1/2B7, P-gp, or OATP transporters at recommended exposure. Vitamin D3 undergoes CYP2R1/CYP27B1 activation and CYP24A1/CYP3A4 catabolism. No overlapping bleeding, serotonergic, hepatic, or QT toxicity is established. However, high-fat meals sharply lower oral edaravone exposure (Cmax −82%, AUC −61%), making fasting separation from meals and fat-soluble supplements taken with food relevant.",
  "clinical_evidence_fr": "Aucun essai clinique humain n’a évalué directement l’association vitamine D3 + édaravone dans la SLA (le seul article préclinique identifié utilisait la vitamine D3 chez le rat pour induire une athérosclérose). Chez l’humain, une étude de phase 1 d’édaravone oral (120 mg/j) n’a montré aucune interaction notable avec la rosuvastatine (BCRP), le sildénafil (CYP3A4) ou le furosémide (OAT3). Pour l’édaravone seul, l’essai Study 19 (24 semaines, IV, SLA précoce) a ralenti le déclin ALSFRS-R (−5,01 vs −7,50 ; p = 0,0013), mais l’essai ADORE (48 semaines, forme orale quotidienne, population élargie) n’a pas atteint de significativité (p = 0,49). Pour la vitamine D3 seule, une méta-analyse relève des taux abaissés dans la SLA (DM −6 ng/mL) avec biais possibles, et un essai randomisé sur 6 mois (n = 33 analysés) n’a pas montré d’effet moteur (p > 0,05).",
  "clinical_evidence_en": "No human clinical trial has directly evaluated vitamin D3 plus edaravone in ALS (the lone preclinical study pairing both used vitamin D3 in rats solely to induce atherosclerosis). In a human phase 1 study, oral edaravone (120 mg/day) showed no notable drug-drug interactions with rosuvastatin (BCRP), sildenafil (CYP3A4), or furosemide (OAT3). For edaravone alone, Study 19 (24 weeks, IV, early-stage ALS) slowed ALSFRS-R decline (−5.01 vs −7.50; p = 0.0013), whereas the broader 48-week daily oral ADORE trial was null (p = 0.49). For vitamin D3 alone, a meta-analysis found slightly lower 25(OH)D in ALS (MD −6 ng/mL) with likely confounding, while a 6-month randomized trial (n = 33 analyzed) found no significant motor progression benefit (p > 0.05).",
  "guidance_fr": "Ne pas initier, modifier ou arrêter une supplémentation sans en discuter avec le neurologue ou le pharmacien assurant le suivi de la SLA. L’édaravone est un médicament de prescription dont les schémas et la surveillance (dont les réactions d’hypersensibilité/sulfites) relèvent exclusivement du médecin. Si une carence en vitamine D est suspectée, demander un bilan biologique (25(OH)D, calcémie et fonction rénale) plutôt qu’une automédication à forte dose. En cas de traitement par édaravone en suspension orale, demander au pharmacien comment espacer toute vitamine D3 prise avec un repas du jeûne matinal requis (après la nuit, sans nourriture pendant 1 heure après la dose). La forme intraveineuse n’est pas soumise à cette contrainte alimentaire.",
  "guidance_en": "Discuss starting, adjusting, or stopping supplementation strictly with the neurologist or pharmacist managing ALS care. Edaravone is a prescription therapy whose regimen and safety monitoring (including hypersensitivity and sulfite reactions) belong solely to the prescribing clinician. If vitamin D deficiency is suspected, ask the clinician about lab testing (25(OH)D, serum calcium, and renal function) rather than unsupervised high-dose supplementation. For oral edaravone suspension, confirm with the pharmacist how to separate mealtime vitamin D3 from the required morning fasting window (overnight fast and no food for 1 hour after dosing). Intravenous edaravone avoids this oral food-effect constraint.",
  "pmids": [
    "22238289",
    "17682070",
    "33704925",
    "28522181",
    "43051186",
    "31197218",
    "32849187",
    "33920130"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label — RADICAVA ORS (edaravone)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0ce2c1c4-2a40-485c-b7cb-96a9b85d9d11"
    },
    {
      "label": "PubMed 33704925 — Oral edaravone PK & DDI phase 1 study (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33704925/"
    },
    {
      "label": "PubMed 22238289 — Edaravone UGT1A9 glucuronidation (2012)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22238289/"
    },
    {
      "label": "PubMed 28522181 — Study 19 early-stage ALS IV edaravone RCT (2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28522181/"
    },
    {
      "label": "PubMed 43051186 — ADORE daily oral edaravone phase 3 RCT (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43051186/"
    },
    {
      "label": "PubMed 31197218 — Cholecalciferol 6-month ALS RCT (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31197218/"
    }
  ]
}
```