<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dalfampridine_ms_information_processing_speed | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**Classification: `CAUTION` | Severity: `2 / 4` (Moderate / Conditional Monitoring)**

No human clinical study evaluates vitamin D3 (cholecalciferol) co-administered with prescription dalfampridine (4-aminopyridine / fampridine) for information processing speed (IPS) in multiple sclerosis (MS). No direct CYP/OCT2/P-gp pharmacokinetic interaction is expected at standard physiological vitamin D3 intakes. The `CAUTION` classification reflects (1) **unproven cognitive synergy** and (2) an **indirect, dose-dependent safety risk**: unsupervised high-dose vitamin D3—commonly used in MS—can cause hypercalcemia, renal failure, and status epilepticus (PMID 32188044), colliding with dalfampridine's renal-clearance dependency and seizure risk.

### Pharmacokinetic Assessment (FDA Label & Transporter Data)
- **Dalfampridine (`Ampyra`, DailyMed `550eb76a-e4a6-4fa1-ad65-c0fd8b0ce783`, effective 2026-01-16):** Extended-release tablets have ~96% relative bioavailability, minimal food effect, 97–99% unbound plasma fraction, and a 5.2–6.5 h half-life. Elimination is **90.3% unchanged in urine** (95.9% total urinary recovery within 24 h). Active renal tubular secretion occurs via **human OCT2** (`Km` = 51.0 ± 17.1 μM), not MATE1/MATE2K (Xiao et al., 2018; PMID 29915999); cimetidine raises dalfampridine AUC₀–∞ to **125%** (90% CI 121–130%). Minor hepatic 3-hydroxylation via **CYP2E1** forms inactive metabolites (4.3% + 2.6%). Not a P-gp substrate/inhibitor; negligible CYP1A2–3A4/5 inhibition or induction in vitro.
- **Vitamin D3 (Cholecalciferol):** Hepatic 25-hydroxylation and renal 1α-hydroxylation do not meaningfully inhibit or induce OCT2 or CYP2E1 at physiological intakes; PubMed yielded no OCT2/CYP2E1 interaction studies between cholecalciferol and dalfampridine.
- **Renal Clearance Bottleneck:** Total clearance drops by ~45% (CrCl 51–80 mL/min), ~50% (CrCl 30–50 mL/min), and ~75% (CrCl <30 mL/min). Per the FDA label, dalfampridine is **contraindicated at CrCl ≤ 50 mL/min** and with a **history of seizure** (open-label seizure rate: 0.4/100 PY at 10 mg BID vs 1.7/100 PY at 15 mg BID).

### Clinical Evidence Breakdown
1. **Direct Pair (`Vitamin D3 + Dalfampridine`):** Zero human trials, cohorts, or case reports on PubMed directly test the combination for IPS or MS cognition.
2. **Dalfampridine Monotherapy (IPS):** Mixed RCTs. De Giglio et al. (2019, *Neurology*, PMID 31331968; Class I RCT, n=120, 12 wk) improved SDMT vs placebo (+9.9 vs +5.2; p=0.0018; d=0.60), not sustained 4 wk post-stop. Satchidanand et al. (2020, *Mult Scler*, PMID 30566030; n=61) improved ambulation but not primary SDMT (PASAT improved in walking responders). Zhang et al. (2021, *Orphanet J Rare Dis*, PMID 33588903; 9 RCTs, n=1,691) reported pooled SDMT WMD +4.47 (95% CI 3.91–5.02; p<0.00001) and higher adverse events (RR 1.12; 95% CI 1.04–1.21).
3. **Vitamin D3 Monotherapy (MS Cognition & Activity):** Cochrane 2018 (Jagannath et al., PMID 30246874) found no cognitive outcomes in included RCTs and very low-quality overall evidence. Observational BENEFIT-11 follow-up (n=278; Cortese et al., 2020, PMID 32300060) linked +50 nmol/L 25(OH)D in years 0–2 to 65% lower odds of poorer PASAT at year 11 (95% CI 0.14–0.89) and 20% lower NfL (95% CI -36% to 0%)—correlative, not causal. D-Lay MS (n=316, CIS/early RRMS; Thouvenot et al., 2025, *JAMA*, PMID 40063041) showed 100,000 IU every 2 wk lowered MRI/relapse activity (HR 0.66, 95% CI 0.50–0.87; p=0.004) without significant secondary clinical or cognitive outcomes; severe AEs were unrelated.
4. **Indirect Safety Evidence:** Feige et al. (2020, *Nutrients*, PMID 32188044) warn that chronic/high-dose vitamin D3 in MS can cause hypercalcemia, renal failure, arrhythmia, and status epilepticus, with early symptoms (fatigue, weakness, urinary dysfunction) mimicking progressive MS.

### Clinical Guidance (Physician / Pharmacist Discussion Only)
Dalfampridine is prescription-only with strict renal and seizure contraindications; no personal dosing advice is given. Patients should consult their neurologist or pharmacist before adding or changing OTC vitamin D3, avoid unsupervised high-dose regimens, discuss monitoring of 25(OH)D, serum calcium, and renal function (CrCl/eGFR), and review concomitant OCT2 inhibitors (e.g., cimetidine). Report suspected hypercalcemia or neurological symptoms promptly.

```json
{
  "id": "vitamin_d3_plus_dalfampridine_ms_information_processing_speed",
  "pair_a": "Vitamin D3",
  "pair_b": "Dalfampridine (MS Information Processing Speed)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Dalfampridine (vitesse de traitement, SEP)",
  "name_en": "Vitamin D3 + Dalfampridine (MS processing speed)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe connue, mais synergie cognitive non démontrée et vigilance rénale/épileptique en cas de fortes doses de vitamine D3.",
  "subtitle_en": "No known direct pharmacokinetic interaction, but cognitive synergy is unproven and high-dose vitamin D3 poses indirect renal and seizure risks.",
  "verdict_fr": "Prudence modérée (niveau 2) : aucune étude clinique n'a évalué l'association vitamine D3 + dalfampridine pour la vitesse de traitement de l'information (VTI) dans la sclérose en plaques (SEP), donc aucune synergie n'est démontrée. Aux apports physiologiques standards, aucune interaction pharmacocinétique directe n'est attendue. La prudence vise surtout l'automédication par fortes doses de vitamine D3 (fréquente dans la SEP) : une hypercalcémie toxique peut altérer la fonction rénale, réduire l'élimination de la dalfampridine et majorer le risque de convulsions. La dalfampridine étant un médicament sur ordonnance à marge étroite, toute association relève d'un avis médical ou pharmaceutique.",
  "verdict_en": "Moderate caution (severity 2): no clinical trial has tested vitamin D3 plus dalfampridine for information processing speed (IPS) in multiple sclerosis (MS), so synergy is unproven. At standard physiological vitamin D3 intakes, no direct pharmacokinetic interaction is expected. Caution centers on unsupervised high-dose cholecalciferol regimens used in MS: vitamin D toxicity and hypercalcemia can impair kidney function, reduce dalfampridine clearance, and elevate seizure risk. Because dalfampridine is a narrow-margin prescription drug, any combined use warrants physician or pharmacist review.",
  "mechanism_fr": "Modes d'action distincts : la dalfampridine (4-aminopyridine) bloque les canaux potassiques voltage-dépendants pour restaurer la conduction axonale, tandis que la vitamine D3 agit via le récepteur VDR (immunité, calcémie). Selon la notice FDA (Ampyra), la dalfampridine circule à 97–99 % libre, est excrétée à 90,3 % inchangée dans l'urine via OCT2 (non MATE1/MATE2K ; PMID 29915999) et subit un métabolisme mineur par CYP2E1 (inactif), sans rôle de la P-gp ni inhibition notable des CYP1A2–3A4/5. La vitamine D3 n'inhibe pas OCT2 ni CYP2E1 aux doses standards. En revanche, une toxicité par fortes doses peut causer hypercalcémie, insuffisance rénale et convulsions (PMID 32188044), alors que la clairance de la dalfampridine chute de ~45 % (ClCr 51–80), ~50 % (30–50) et ~75 % (<30 mL/min).",
  "mechanism_en": "Distinct pathways: dalfampridine (4-aminopyridine) blocks voltage-gated potassium channels to support saltatory conduction in demyelinated axons, while vitamin D3 (cholecalciferol) acts via VDR-mediated immune and calcium homeostasis pathways. Per the FDA Ampyra label, dalfampridine is 97–99% unbound in plasma, excreted 90.3% unchanged in urine via active OCT2 tubular secretion (not MATE1/MATE2K; PMID 29915999), undergoes minor CYP2E1 3-hydroxylation to inactive metabolites, and does not meaningfully involve P-gp or CYP1A2–3A4/5 inhibition/induction. Vitamin D3 is not a known OCT2 or CYP2E1 inhibitor. Indirectly, however, chronic high-dose vitamin D3 toxicity can cause hypercalcemia, renal failure, and status epilepticus (PMID 32188044), converging on dalfampridine's renal-clearance dependency (~45% lower at CrCl 51–80, ~50% at 30–50, ~75% at <30 mL/min).",
  "clinical_evidence_fr": "Paire directe : aucun essai clinique humain sur PubMed. Dalfampridine seule (VTI) : résultats mitigés — un ECR de classe I (n=120, 12 sem. ; PMID 31331968) améliore le SDMT (+9,9 vs +5,2 ; p=0,0018 ; d=0,60), effet perdu 4 sem. après l'arrêt ; un ECR plus petit (n=61 ; PMID 30566030) améliore la marche mais pas le SDMT principal. Une méta-analyse (9 ECR, n=1 691 ; PMID 33588903) note un gain SDMT de +4,47 (IC 95 % : 3,91–5,02) mais plus d'effets indésirables (RR 1,12). Vitamine D3 seule : Cochrane 2018 (PMID 30246874) ne relève aucune donnée cognitive ; BENEFIT-11 (n=278 ; PMID 32300060) associe +50 nmol/L de 25(OH)D à -65 % de PASAT altéré à 11 ans (observationnel). Dans D-Lay MS (n=316 ; PMID 40063041), 100 000 UI/2 sem. réduisent l'activité IRM/poussées (HR 0,66 ; p=0,004), sans bénéfice clinique secondaire ni critère cognitif significatif.",
  "clinical_evidence_en": "Direct pair: zero human trials combining both agents on PubMed. Dalfampridine alone (IPS): mixed RCTs — a Class I RCT (n=120, 12 wk; PMID 31331968) improved SDMT (+9.9 vs +5.2 placebo; p=0.0018; d=0.60), not sustained 4 wk post-stop, whereas a smaller RCT (n=61; PMID 30566030) improved ambulation but not primary SDMT. A meta-analysis of 9 RCTs (n=1,691; PMID 33588903) reported SDMT WMD +4.47 (95% CI 3.91–5.02) and higher adverse events (RR 1.12). Vitamin D3 alone: Cochrane 2018 (PMID 30246874) reported no cognitive data in included RCTs; observational BENEFIT-11 (n=278; PMID 32300060) linked +50 nmol/L 25(OH)D to 65% lower odds of poorer PASAT at year 11 (non-causal). D-Lay MS (n=316; PMID 40063041) showed 100,000 IU every 2 wk lowered MRI/relapse activity (HR 0.66; p=0.004) without significant secondary clinical or cognitive outcomes.",
  "guidance_fr": "Discussion indispensable avec le neurologue ou le pharmacien — ne jamais initier ni modifier la dalfampridine sans avis médical. Éviter toute supplémentation libre à fortes doses de vitamine D3 en association avec la dalfampridine : si une supplémentation est envisagée, demander au médecin quel suivi biologique est adapté (25(OH)D, calcémie, créatininémie / clairance de la créatinine). Rappel de sécurité : la dalfampridine est contre-indiquée en cas d'antécédent de crise convulsive ou d'insuffisance rénale modérée à sévère (ClCr ≤ 50 mL/min) et expose à un risque convulsif dose-dépendant (notice FDA). Signaler immédiatement au médecin tout symptôme évoquant une hypercalcémie (fatigue inhabituelle, faiblesse musculaire, troubles urinaires, nausées, confusion — pouvant mimer une progression de la SEP) ou un trouble neurologique. Mentionner également tout inhibiteur d'OCT2 pris en parallèle (ex. cimétidine).",
  "guidance_en": "Discuss strictly with the prescribing neurologist or pharmacist — never start or adjust dalfampridine without medical oversight. Avoid unsupervised high-dose OTC vitamin D3 alongside dalfampridine; if supplementation is considered, ask the clinician about appropriate monitoring of 25(OH)D, serum calcium, and renal function (creatinine/CrCl). Per the FDA label, dalfampridine is contraindicated in patients with a history of seizure or moderate-to-severe renal impairment (CrCl ≤ 50 mL/min) and carries dose-dependent seizure risk. Promptly report symptoms that could signal hypercalcemia (unusual fatigue, muscle weakness, urinary dysfunction, nausea, confusion — which can mimic MS progression) or new neurological symptoms. Also review any concomitant OCT2 inhibitors (e.g., cimetidine) with the clinician or pharmacist.",
  "pmids": [
    "31331968",
    "30566030",
    "33588903",
    "29915999",
    "32300060",
    "32188044",
    "40063041",
    "30246874"
  ],
  "refs": [
    {
      "label": "FDA DailyMed - AMPYRA (dalfampridine) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=550eb76a-e4a6-4fa1-ad65-c0fd8b0ce783"
    },
    {
      "label": "De Giglio et al. (2019), Neurology - Dalfampridine & IPS in MS (RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31331968/"
    },
    {
      "label": "Zhang et al. (2021), Orphanet J Rare Dis - Dalfampridine RCT Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33588903/"
    },
    {
      "label": "Xiao et al. (2018), Pharm Res - Fampridine & Human OCT2 Transport",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29915999/"
    },
    {
      "label": "Feige et al. (2020), Nutrients - Vitamin D Supplementation Risks in MS",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32188044/"
    },
    {
      "label": "Thouvenot et al. (2025), JAMA - D-Lay MS High-Dose Vitamin D3 RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40063041/"
    }
  ]
}
```