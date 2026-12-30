<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_rasagiline | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict & Clinical Classification
**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (mild/benign; no documented clinically significant interaction).

Vitamin D3 (cholecalciferol) and rasagiline (Azilect, an irreversible selective MAO-B inhibitor prescribed for Parkinson's disease) do not share a known pharmacokinetic clearance pathway or overlapping pharmacodynamic toxicity profile. No dedicated human drug–drug interaction trial evaluating the pair together was found in PubMed or regulatory labeling.

### Pharmacokinetic Assessment (CYP / Absorption / Clearance)
- **Rasagiline pathway:** Per FDA/DailyMed prescribing information (Azilect, Teva Neuroscience), rasagiline undergoes extensive hepatic biotransformation via N-dealkylation and/or hydroxylation to 1-aminoindan and hydroxylated derivatives, with **CYP1A2** as the major isoenzyme involved. Coadministration with ciprofloxacin (a CYP1A2 inhibitor, 500 mg twice daily) increased rasagiline AUC by **83%** in healthy volunteers (n = 12) without changing elimination half-life (DailyMed; Chappell et al., 2020, PMID 32332227), which is why labeling limits rasagiline to 0.5 mg once daily with CYP1A2 inhibitors.
- **Vitamin D3 pathway:** Cholecalciferol is sequentially activated by hepatic CYP2R1/CYP27A1 and renal CYP27B1 to 1,25-dihydroxyvitamin D3, inactivated by multiple enzymes including CYP3A4, and activates VDR/RXRα to regulate CYP3A4/CYP3A5 transcription rather than CYP1A2 (PMID 31867158). In vitro assays found cholecalciferol competitively inhibited recombinant CYP1A1 and CYP2C19 (and inhibited CYP2C8), whereas human liver microsome CYP1A2-dependent theophylline hydroxylation was inhibited by arachidonic acid rather than cholecalciferol (PMID 10219964).
- **Net PK risk:** No absorption chelation, serotonergic burden, tyramine content, or CYP1A2 inhibition by pure cholecalciferol is established.

### Pharmacodynamic & Human Clinical Evidence
- **Direct pair data:** A targeted PubMed search returned only one co-occurrence record (PMID 16636723), an alphabetical bibliography of clinical trials rather than an interaction study. Both FDA/DailyMed and EMA EPAR documents for Azilect list no interaction with cholecalciferol.
- **Broader drug–vitamin D review:** A systematic review of 109 human reports (Robien et al., 2013, PMID 23307906) highlighted clinically relevant interactions mainly with thiazide diuretics (hypercalcemia) and statins/CYP3A4-related contexts, not MAO-B inhibitors.
- **Parkinson's disease trials:** In a double-blind RCT (n = 114, 12 months; Suzuki et al., 2013, PMID 23485413), vitamin D3 (1,200 IU/day) prevented deterioration in modified Hoehn & Yahr stage versus placebo (P = 0.005) without triggering hypercalcemia, particularly in VDR FokI TT/CT subgroups. However, a 2025 meta-analysis of 8 RCTs (n = 646; Xu et al., 2025, PMID 40551732) found no statistically significant improvement in UPDRS part III (WMD = -0.56, 95% CI [-2.34, 1.23]), 10/8 m walk time, or TUG time, with only a modest gain in 6-minute walk distance (WMD = 24.85 m, 95% CI [6.54, 43.16]). Because vitamin D3 does not demonstrate a specific drug–supplement synergy with rasagiline itself, `NEUTRAL` rather than `SYNERGY` best reflects current clinical evidence.
- **Safety context:** Chronic high-dose vitamin D3 warrants caution regarding hypercalcemia and fall risk in older adults, and Parkinson's disease regimens frequently include co-medications that carry distinct interaction warnings (e.g., CYP1A2 inhibitors, serotonergic antidepressants, or thiazide diuretics).

### Clinical Communication (Physician / Pharmacist Only)
Patients prescribed rasagiline should review all OTC supplements—including cholecalciferol, multivitamin blends, and calcium—with their neurologist, prescribing physician, or pharmacist before starting or changing them. This audit is informational only and does not provide personal dosing guidance.

### Verified Sources
- DailyMed / FDA Label: AZILECT (rasagiline mesylate), Teva Neuroscience (updated Sep 2026)
- EMA EPAR: Azilect (rasagiline)
- PubMed PMIDs verified live via NCBI `esummary.fcgi`: 16027398, 21453201, 32332227, 10219964, 31867158, 23307906, 23485413, 40551732.

```json
{
  "id": "vitamin_d3_plus_rasagiline",
  "pair_a": "Vitamin D3",
  "pair_b": "Rasagiline",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Rasagiline",
  "name_en": "Vitamin D3 + Rasagiline",
  "subtitle_fr": "Aucune interaction CYP1A2 ni pharmacodynamique documentée entre le cholécalciférol et l'IMAO-B",
  "subtitle_en": "No documented CYP1A2 or pharmacodynamic interaction between cholecalciferol and this MAO-B inhibitor",
  "verdict_fr": "Association jugée neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n'est documentée entre la vitamine D3 (cholécalciférol) et la rasagiline. Leurs voies métaboliques (CYP3A4/VDR contre CYP1A2) et leurs mécanismes d'action sont distincts, sans synergie démontrée propre à ce duo. Toute prise concomitante doit néanmoins être validée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as neutral (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and rasagiline. Their metabolic pathways (CYP3A4/VDR versus CYP1A2) and therapeutic targets are distinct, and no drug-specific synergy with rasagiline has been proven. Concurrent use should still be reviewed with a physician or pharmacist.",
  "mechanism_fr": "La rasagiline, inhibiteur sélectif et irréversible de la MAO-B, est principalement métabolisée au niveau hépatique par le CYP1A2 en 1-aminoindane et dérivés hydroxylés ; les inhibiteurs puissants du CYP1A2 (comme la ciprofloxacine) augmentent nettement son exposition (+83 % d'ASC sur le RCP FDA). La vitamine D3 est activée via CYP2R1/CYP27A1 puis CYP27B1, inactivée notamment par le CYP3A4 et active le récepteur VDR (régulation de CYP3A4/CYP3A5, pas de CYP1A2). In vitro, le cholécalciférol inhibe CYP1A1, 2C8 et 2C19 recombinants, sans inhibition documentée du CYP1A2 microsomal hépatique. Dépourvue de tyramine et d'effet sérotoninergique, elle ne recoupe pas la pharmacodynamie de la rasagiline.",
  "mechanism_en": "Rasagiline, a selective irreversible MAO-B inhibitor, undergoes major hepatic metabolism via CYP1A2 to 1-aminoindan and hydroxylated metabolites; CYP1A2 inhibitors such as ciprofloxacin raise rasagiline AUC by 83% (FDA label). Vitamin D3 is activated by CYP2R1/CYP27A1 and CYP27B1, inactivated partly via CYP3A4, and signals through VDR to regulate CYP3A4/CYP3A5 rather than CYP1A2. In vitro, cholecalciferol inhibited recombinant CYP1A1, CYP2C8, and CYP2C19 without demonstrated inhibition of human liver microsome CYP1A2 activity. Pure cholecalciferol contains no tyramine and lacks serotonergic activity, avoiding rasagiline's pharmacodynamic liabilities.",
  "clinical_evidence_fr": "Aucun essai clinique d'interaction n'a évalué directement l'association vitamine D3 + rasagiline, et les RCP FDA/DailyMed et EMA d'Azilect ne signalent aucune interaction. Une revue systématique de 109 études humaines sur les interactions médicaments–vitamine D (Robien et al., 2013) n'identifie pas les IMAO-B parmi les classes à risque. Dans la maladie de Parkinson, un essai randomisé (n = 114, 12 mois ; Suzuki et al., 2013) a observé une moindre dégradation du stade Hoehn et Yahr sous vitamine D3 sans hypercalcémie, mais une méta-analyse de 2025 (8 ECR, n = 646 ; Xu et al.) ne retrouve pas de gain significatif sur l'UPDRS-III (DM = −0,56 [−2,34 ; 1,23]), seulement un léger allongement du test de marche de 6 min (+24,85 m).",
  "clinical_evidence_en": "No clinical interaction trial has directly studied vitamin D3 combined with rasagiline, and neither the FDA/DailyMed nor EMA Azilect labeling lists an interaction. A systematic review of 109 human reports on drug–vitamin D interactions (Robien et al., 2013) does not flag MAO-B inhibitors as an interacting class. In Parkinson's disease, a 12-month RCT (n = 114; Suzuki et al., 2013) reported less Hoehn and Yahr deterioration with vitamin D3 without hypercalcemia, whereas a 2025 meta-analysis of 8 RCTs (n = 646; Xu et al.) showed no significant UPDRS-III reduction (WMD = -0.56 [-2.34, 1.23]), with only a modest 6-minute walk gain (+24.85 m).",
  "guidance_fr": "La rasagiline étant un médicament de prescription, toute introduction, poursuite ou modification d'un complément en vitamine D3 doit être discutée avec le neurologue, le médecin traitant ou le pharmacien. Aucune posologie individuelle ne peut être recommandée ici : le professionnel de santé vérifie la pertinence d'une supplémentation (ex. statut 25-OH-D, risque d'hypercalcémie sous fortes doses) ainsi que les autres traitements associés (inhibiteurs du CYP1A2, antidépresseurs sérotoninergiques, diurétiques thiazidiques ou préparations multi-ingrédients). Consulter immédiatement en cas de symptômes inhabituels ou de signes d'excès de calcium.",
  "guidance_en": "Because rasagiline is a prescription medication, starting, continuing, or adjusting vitamin D3 supplementation should be discussed exclusively with the prescribing physician, neurologist, or pharmacist. This summary provides no personal dosing advice; a clinician should assess clinical need (e.g., 25(OH)D status, hypercalcemia or fall-risk considerations at high doses) and screen concurrent medications and multi-ingredient blends for separate interactions (such as CYP1A2 inhibitors, serotonergic antidepressants, or thiazide diuretics). Seek medical evaluation if unexpected neurological or systemic symptoms occur.",
  "pmids": [
    "16027398",
    "21453201",
    "32332227",
    "10219964",
    "31867158",
    "23307906",
    "23485413",
    "40551732"
  ],
  "refs": [
    {
      "label": "DailyMed / FDA Label — AZILECT (rasagiline mesylate), Teva Neuroscience",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60"
    },
    {
      "label": "EMA EPAR — Azilect (rasagiline)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/azilect"
    },
    {
      "label": "PubMed 32332227 — Chappell et al. (2020), Ciprofloxacin–rasagiline CYP1A2 interaction",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32332227/"
    },
    {
      "label": "PubMed 23307906 — Robien et al. (2013), Drug–vitamin D interactions systematic review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "PubMed 23485413 — Suzuki et al. (2013), Vitamin D3 RCT in Parkinson's disease",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23485413/"
    },
    {
      "label": "PubMed 40551732 — Xu et al. (2025), Vitamin D meta-analysis in Parkinson's disease",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40551732/"
    }
  ]
}
```