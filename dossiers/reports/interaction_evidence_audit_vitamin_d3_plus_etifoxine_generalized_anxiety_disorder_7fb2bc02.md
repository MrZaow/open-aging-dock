<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_etifoxine_generalized_anxiety_disorder | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Etifoxine (Generalized Anxiety Disorder)

### Verdict: NEUTRAL (Severity 1 — No Established Clinical Interaction)

There is **no documented human pharmacokinetic (PK) or pharmacodynamic (PD) interaction** between cholecalciferol (vitamin D3) and prescription etifoxine, nor is there **human clinical evidence of synergy** for the pair in generalized anxiety disorder (GAD). Because etifoxine is a prescription anxiolytic with rare but serious idiosyncratic adverse reactions, co-administration should remain strictly under physician or pharmacist oversight rather than self-directed protocol stacking.

### 1. Direct Combination Evidence

- **Human studies:** Zero randomized controlled trials, observational cohorts, dedicated PK drug-drug interaction (DDI) studies, or case reports evaluate vitamin D3 + etifoxine together in GAD or healthy volunteers.
- **Preclinical hit (PMID 38396638):** The only PubMed record mentioning both agents is a 7-day BALB/c mouse study examining augmentation of **citalopram** with ascorbic acid, vitamin D, and etifoxine alone or in combination under 8-hour restraint stress (forced swim and marble burying tests). All three augmented citalopram's behavioral effects (p < 0.05) and modulated brain ICAM-1, SIRT1, and nitric oxide. Because mice also received citalopram and outcomes were acute preclinical readouts, this does **not** establish a direct human vitamin D3 + etifoxine interaction or therapeutic synergy.

### 2. Pharmacokinetic & Hepatic Analysis

- **Absorption / chelation:** Cholecalciferol (lipophilic secosteroid) and etifoxine hydrochloride have no known oral chelation, pH, or transporter-mediated absorption conflict.
- **CYP / nuclear-receptor cross-talk (theoretical, unstudied clinically):** In primary human hepatocytes (PMID 11991950), active 1α,25-dihydroxyvitamin D3 (calcitriol) activates the vitamin D receptor (VDR) to induce `CYP3A4` and, to a lesser extent, `CYP2B6` and `CYP2C9` via ER6/DR3/DR4 motifs shared with PXR and CAR. However, the quantitative contribution of specific CYP isoforms to human etifoxine clearance and the effect of routine nutritional cholecalciferol doses on etifoxine exposure have not been established in clinical DDI studies.
- **Shared organ relevance:** Etifoxine carries a confirmed rare signal of idiosyncratic acute liver injury (primarily cytolytic hepatitis). In a French pharmacovigilance survey of 350 retained reports (123 serious, 35%; PMID 26588183), 34 liver disorders were documented (25 acute hepatitis, 16 cytolytic), alongside 24 severe toxidermias (5 DRESS, 10 erythema multiforme, 5 Stevens-Johnson syndrome) and 3 biopsy-proven microscopic colitis cases. In an 18-case hepatitis series (PMID 22633197), median onset was 18 days (range 11–61 days), including 1 fulminant case requiring liver transplantation (with concomitant lisinopril/hydrochlorothiazide). Etifoxine is contraindicated in severely impaired hepatic or renal function (PMID 25589941).

### 3. Pharmacodynamic & Separate Efficacy Context

- **Etifoxine in GAD:** Etifoxine potentiates GABA-A receptor signaling via direct β2/β3 subunit positive allosteric modulation and indirectly via mitochondrial TSPO-mediated neurosteroidogenesis (PMID 25589941). In a phase 3 double-blind, double-dummy RCT (n = 260 adults with GAD and somatic symptoms; PMID 41763071), etifoxine 50 mg TID was non-inferior to alprazolam 0.5 mg TID at day 28 on HAM-A total score (-13.5 vs -13.4; adjusted difference -0.18, 95% CI -1.08 to 0.72), with mild adverse events in 10% vs 7.7%.
- **Vitamin D3 in GAD:** In a small study of 30 vitamin D-deficient GAD patients (PMID 31478182), standard care plus 50,000 IU/week vitamin D for 3 months improved GAD-7 scores, increased serum serotonin, and reduced neopterin versus standard care alone. A systematic review of 20 RCTs (n = 2,256; PMID 35156551) concluded that evidence for anxiety symptoms remains limited to adjuvant vitamin D therapy and is often confounded by co-supplements.
- **Safety profile together:** No additive CNS sedation, respiratory depression, serotonin toxicity, bleeding risk, or electrolyte disorder is documented for vitamin D3 + etifoxine at standard nutritional intakes.

### 4. Clinical Safety Framing (Rx Oversight Only)

- **Physician/pharmacist review only:** Do not adjust or initiate etifoxine or high-dose vitamin D3 independently. If vitamin D deficiency is suspected, serum 25(OH)D measurement helps clinicians guide repletion and avoid excessive intakes.
- **Monitoring:** Patients prescribed etifoxine should promptly report jaundice, dark urine, severe fatigue, nausea, severe skin eruptions, or persistent watery diarrhea to their physician, regardless of vitamin D3 use.

```json
{
  "id": "vitamin_d3_plus_etifoxine_generalized_anxiety_disorder",
  "pair_a": "Vitamin D3",
  "pair_b": "Etifoxine (Generalized Anxiety Disorder)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Étifoxine (TAG)",
  "name_en": "Vitamin D3 + Etifoxine (GAD)",
  "subtitle_fr": "Aucune interaction clinique humaine établie ; preuve de synergie absente chez l'humain et suivi médical requis pour l'étifoxine.",
  "subtitle_en": "No established clinical interaction in humans; no human synergy evidence and physician oversight required for etifoxine.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement établie n'est documentée entre la vitamine D3 (cholécalciférol) et l'étifoxine chez l'humain. Les données disponibles ne permettent pas non plus de conclure à une synergie clinique dans le trouble anxieux généralisé (TAG), l'unique étude combinée étant préclinique chez la souris avec le citalopram. L'association apparaît globalement compatible sur le plan théorique aux apports nutritionnels usuels, sous réserve d'une discussion médicale et d'une vigilance propre au profil hépatique et cutané de l'étifoxine.",
  "verdict_en": "No clinically established pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and etifoxine in humans. Available data also do not establish clinical synergy in generalized anxiety disorder (GAD), as the sole combination study is a preclinical mouse model involving citalopram. Co-administration appears theoretically compatible at standard nutritional vitamin D3 intakes, subject to physician or pharmacist review and vigilance regarding etifoxine's standalone hepatic and cutaneous safety profile.",
  "mechanism_fr": "L'étifoxine est un anxiolytique non benzodiazépinique agissant par double modulation positive des récepteurs GABA-A (sous-unités β2/β3) et liaison à la protéine mitochondriale TSPO stimulant la synthèse de neurostéroïdes. La vitamine D3 agit via son récepteur nucléaire VDR après activations hépatique puis rénale, sans effet sédatif direct ni interférence d'absorption connue avec l'étifoxine. Sur hépatocytes humains primaires (PMID 11991950), le calcitriol active le VDR et induit l'expression de CYP3A4 et, plus modestement, de CYP2B6 et CYP2C9 via des motifs partagés avec PXR/CAR. Toutefois, l'impact clinique d'une supplémentation usuelle en vitamine D3 sur la clairance de l'étifoxine n'a pas été mesuré chez l'humain. Le foie représente surtout un organe de vigilance partagé en raison des rares hépatites aiguës cytolytiques imputées à l'étifoxine.",
  "mechanism_en": "Etifoxine is a non-benzodiazepine anxiolytic acting through dual positive allosteric modulation of GABA-A receptors (β2/β3 subunits) and binding to mitochondrial TSPO, which promotes neurosteroid synthesis. Vitamin D3 acts through the nuclear vitamin D receptor (VDR) after hepatic and renal activation, without direct sedative effects or known absorption interference with etifoxine. In primary human hepatocytes (PMID 11991950), active calcitriol activates VDR and induces CYP3A4, and to a lesser extent CYP2B6 and CYP2C9, via regulatory elements shared with PXR and CAR. However, the clinical effect of routine cholecalciferol supplementation on etifoxine exposure has not been evaluated in humans. The liver remains mainly a shared monitoring context because etifoxine carries a rare risk of acute cytolytic drug-induced liver injury.",
  "clinical_evidence_fr": "Aucun essai clinique humain ni étude d'interaction n'a évalué le duo vitamine D3 + étifoxine dans le TAG. La seule publication combinant les deux agents est une étude murine (PMID 38396638) où vitamines C/D et étifoxine potentialisaient le citalopram (ICAM-1, SIRT1, NO), sans tester le duo seul chez l'humain. Séparément, un ECR de phase 3 (n = 260, PMID 41763071) a montré la non-infériorité de l'étifoxine face à l'alprazolam à 4 semaines (HAM-A). Pour la vitamine D3, un petit essai (n = 30, PMID 31478182) chez des patients TAG carencés a amélioré le GAD-7, mais une revue de 20 ECR (PMID 35156551) juge les preuves anxieuses limitées au contexte adjuvant. En pharmacovigilance française, l'étifoxine expose à de rares toxidermies sévères (DRESS, SJS) et hépatites aiguës (PMID 26588183, 22633197).",
  "clinical_evidence_en": "No human trial or dedicated interaction study has evaluated vitamin D3 plus etifoxine in GAD. The sole publication combining both agents is a mouse study (PMID 38396638) in which vitamins C/D and etifoxine potentiated citalopram (ICAM-1, SIRT1, NO), without testing the pair alone in humans. Separately, a phase 3 RCT (n = 260, PMID 41763071) showed etifoxine was non-inferior to alprazolam at 4 weeks on HAM-A in GAD with somatic symptoms. For vitamin D, a small trial in deficient GAD patients (n = 30, PMID 31478182) improved GAD-7 scores, while a review of 20 RCTs (PMID 35156551) found anxiety evidence limited to adjuvant use. French pharmacovigilance data highlight rare severe skin reactions (DRESS, SJS) and acute cytolytic hepatitis with etifoxine (PMID 26588183, 22633197).",
  "guidance_fr": "Cadre strictement informatif : l'étifoxine étant un médicament sur ordonnance, toute introduction, poursuite ou association avec la vitamine D3 doit être discutée avec un médecin ou un pharmacien, sans adaptation posologique autonome. Ne pas considérer la vitamine D3 comme un substitut ni un amplificateur démontré de l'étifoxine ; un dosage sérique de 25(OH)D peut aider le prescripteur à objectiver une carence avant supplémentation et à éviter les doses excessives. Signaler immédiatement au médecin tout signe d'atteinte hépatique (ictère, urines foncées, fatigue marquée, nausées), d'éruption cutanée sévère ou de diarrhée aqueuse persistante sous étifoxine, contre-indiquée en cas d'insuffisance hépatique ou rénale sévère (PMID 25589941).",
  "guidance_en": "For discussion with a physician or pharmacist only: because etifoxine is a prescription medicine, any co-use with vitamin D3 should be reviewed by the prescribing clinician or pharmacist, without self-directed dosing adjustments. Do not treat vitamin D3 as a proven enhancer or substitute for etifoxine; baseline serum 25(OH)D testing can help a clinician confirm deficiency and avoid excessive intake. Promptly report any warning signs associated with etifoxine therapy—including symptoms of liver injury (jaundice, dark urine, severe fatigue, nausea), severe skin reactions, or persistent watery diarrhea—and note that etifoxine is contraindicated in severe hepatic or renal impairment (PMID 25589941).",
  "pmids": [
    "38396638",
    "41763071",
    "25589941",
    "31478182",
    "35156551",
    "26588183",
    "22633197",
    "11991950"
  ],
  "refs": [
    {
      "label": "PubMed 38396638 — Gammoh et al., 2024 (Int J Mol Sci): vitamins C/D + etifoxine with citalopram in mice",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38396638/"
    },
    {
      "label": "PubMed 41763071 — Prabhakar et al., 2026 (J Anxiety Disord): etifoxine vs alprazolam RCT in GAD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41763071/"
    },
    {
      "label": "PubMed 26588183 — Cottin et al., 2016 (Fundam Clin Pharmacol): French pharmacovigilance survey of etifoxine",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26588183/"
    },
    {
      "label": "PubMed 22633197 — Moch et al., 2012 (Clin Res Hepatol Gastroenterol): etifoxine-induced acute hepatitis series",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22633197/"
    },
    {
      "label": "PubMed 31478182 — Eid et al., 2019 (Metab Brain Dis): vitamin D supplementation in deficient GAD patients",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31478182/"
    },
    {
      "label": "PubMed 11991950 — Drocourt et al., 2002 (J Biol Chem): VDR regulation of CYP3A4, CYP2B6 and CYP2C9",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11991950/"
    }
  ]
}
```