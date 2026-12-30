<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_bempedoic_acid | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Interaction Evidence Audit: Vitamin D3 + Bempedoic Acid (OTC×Rx)

## 1. Classification
- **Verdict / Interaction type:** `NEUTRAL`
- **Severity:** `1` (mild / no clinically established direct interaction)
- **Evidence base:** 0 direct human clinical trials or case reports on the pair in PubMed; drug-interaction databases report no known interaction. Evidence below synthesizes regulatory PK data, mechanistic enzyme/transporter studies, and randomized clinical trials of each agent/class.

## 2. Pharmacokinetic Evaluation
- **Activation & CYP450 independence:** Bempedoic acid (Nexletol / Nilemdo) is an oral prodrug activated in the liver—not skeletal muscle—by acyl-CoA synthetase ACSVL1 (`Pinkosky et al., 2016`, PMID 27892461; `Ballantyne et al., 2021`, PMID 33818688) to inhibit ATP-citrate lyase (ACL). Per FDA labeling, bempedoic acid is not metabolized by and does not meaningfully inhibit or induce CYP450 enzymes. Vitamin D3 (cholecalciferol) is absorbed via intestinal lipid pathways and activated primarily by hepatic CYP2R1, then renal CYP27B1, with catabolism via CYP24A1 (`Christakos et al., 2016`, PMID 26681795).
- **Phase II glucuronidation:** Bempedoic acid undergoes primary clearance via **UGT2B7** acyl glucuronidation (FDA label). In contrast, 25(OH)D3 glucuronidation is catalyzed predominantly by **UGT1A4 and UGT1A3** (`Wang et al., 2014`, PMID 24641623), and 1,25(OH)2D3 glucuronidation is driven mainly by **UGT1A4** with ~14-fold higher intrinsic clearance than UGT2B7 (`Hashizume et al., 2008`, PMID 18177842). Clinically relevant competition at UGT2B7 is therefore unlikely.
- **Hepatic/renal transporters:** Bempedoic acid weakly inhibits **OATP1B1/OATP1B3** in vitro (clinically relevant for simvastatin/pravastatin dose caps per FDA/EMA labels) and renal **OAT2** (explaining mild uric acid and creatinine elevations). *In vitro*, the conjugated metabolite **25(OH)D3-3-O-glucuronide** (not parent cholecalciferol) is a substrate of MRP2, MRP3, OATP1B1, and OATP1B3 (`Gao et al., 2018`, PMID 29467214). Because unconjugated 25(OH)D3 dominates systemic vitamin D status and no human PK shift has been observed, this transporter overlap remains strictly theoretical.

## 3. Pharmacodynamic & Clinical Context
- **Cholesterol precursor pathway:** ACL inhibition acts upstream of 7-dehydrocholesterol (cutaneous provitamin D3 precursor), but supplemental oral cholecalciferol bypasses endogenous skin synthesis.
- **Cardiovascular & safety profile:** In CLEAR Outcomes (NCT02993406, n=13,970 statin-intolerant adults, median 40.6 months; `Nissen et al., 2023`, PMID 36876740), bempedoic acid 180 mg/day reduced LDL-C by 21.1 percentage points (29.2 mg/dL) vs placebo at 6 months and lowered 4-component MACE (HR 0.87; 95% CI 0.79–0.96; P=0.004). Adverse effects included gout (3.1% vs 2.1%), cholelithiasis (2.2% vs 1.2%), and small increases in serum creatinine, uric acid (mean +0.8 mg/dL across clinical reviews; PMID 33818688), and hepatic enzymes. Vitamin D3 has no established additive risk for gout or cholelithiasis.
- **No proven synergy for muscle symptoms:** Patients prescribed bempedoic acid are often statin-intolerant and co-use vitamin D3 hoping to prevent muscle symptoms. However, in a randomized double-blind substudy of new statin users (NCT01169259, n=2,083; `Hlatky et al., 2023`, PMID 36416841), cholecalciferol 2,000 IU/day did not reduce statin-associated muscle symptoms (31% vs 31%; OR 0.97; 95% CI 0.80–1.18; P=0.78) or discontinuation (13% vs 13%; OR 1.04). Thus, vitamin D3 cannot be classified as synergistic with bempedoic acid.

## 4. Clinical Safety Framing (Rx Discussion Only)
No routine separation or avoidance is indicated on current evidence. Because bempedoic acid is a prescription medicine, patients should review all OTC supplements—including vitamin D3—with their **physician or pharmacist**, continue guideline-based monitoring (lipids, uric acid, renal/hepatic markers, and concomitant statin limits if applicable), and avoid unmonitored excessive vitamin D3 intake (independent hypercalcemia risk).

## 5. Limitations
No dedicated human DDI trial has measured serum 25(OH)D3, 1,25(OH)2D3, or bempedoic acid plasma exposure during co-administration. The OATP1B1/1B3 conjugate hypothesis derives solely from in vitro hepatocyte/vesicle data. All cited PMIDs were verified live via NCBI PubMed `esummary.fcgi`.

```json
{
  "id": "vitamin_d3_plus_bempedoic_acid",
  "pair_a": "Vitamin D3",
  "pair_b": "Bempedoic Acid",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Acide bempédoïque",
  "name_en": "Vitamin D3 + Bempedoic Acid",
  "subtitle_fr": "Absence d'interaction clinique documentée entre cholécalciférol et inhibiteur d'ACL (OTC×Rx)",
  "subtitle_en": "No documented clinical interaction between cholecalciferol and ACL inhibitor (OTC×Rx)",
  "verdict_fr": "Association classée NEUTRE (sévérité 1). Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement établie n'a été rapportée entre la vitamine D3 (cholécalciférol) et l'acide bempédoïque (Nexletol / Nilemdo). Leurs voies principales sont distinctes et les données disponibles ne montrent ni risque additif majeur ni synergie démontrée sur les lipides ou la tolérance musculaire.",
  "verdict_en": "Classified as NEUTRAL (severity 1). No clinically established pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and bempedoic acid (Nexletol / Nilemdo). Their primary metabolic pathways are largely distinct, and current evidence shows neither an added safety signal nor proven synergy on lipids or muscle tolerance.",
  "mechanism_fr": "L'acide bempédoïque est un promédicament activé dans le foie par l'ACSVL1 (absente du muscle squelettique) pour inhiber l'ATP-citrate lyase (ACL) ; il n'implique pas les CYP450 et est surtout éliminé par glucuronoconjugaison via UGT2B7. La vitamine D3 est activée par CYP2R1/CYP27B1, dégradée par CYP24A1 et conjuguée surtout par UGT1A4 (bien plus active qu'UGT2B7 sur la 1,25(OH)2D3). Bien que le conjugué 25(OH)D3-glucuronide soit un substrat in vitro d'OATP1B1/1B3 — faiblement inhibés par l'acide bempédoïque — ce chevauchement reste théorique et sans impact clinique démontré. La vitamine D3 orale contourne aussi le précurseur cutané 7-déhydrocholestérol.",
  "mechanism_en": "Bempedoic acid is a hepatic prodrug activated by ACSVL1 (absent in skeletal muscle) to inhibit ATP-citrate lyase (ACL); it bypasses CYP450 enzymes and clears mainly via UGT2B7 acyl glucuronidation. Vitamin D3 relies on CYP2R1/CYP27B1 activation, CYP24A1 catabolism, and predominantly UGT1A4 glucuronidation (far more active than UGT2B7 toward 1,25(OH)2D3). Although 25(OH)D3-3-O-glucuronide is an in vitro OATP1B1/1B3 substrate—transporters weakly inhibited by bempedoic acid—this overlap remains purely theoretical with no human PK impact shown. Oral vitamin D3 also bypasses cutaneous 7-dehydrocholesterol synthesis.",
  "clinical_evidence_fr": "Aucun essai clinique humain ni cas publié sur PubMed n'a évalué directement l'association vitamine D3 + acide bempédoïque, et les bases d'interactions ne recensent aucune alerte. Dans CLEAR Outcomes (n = 13 970, suivi médian 40,6 mois), l'acide bempédoïque a réduit le LDL-C de 21,1 points et les événements CV majeurs (HR 0,87), avec davantage de goutte (3,1 % vs 2,1 %), de lithiase biliaire (2,2 % vs 1,2 %) et de légères hausses de créatinine, d'acide urique (hausse moyenne ~0,8 mg/dL dans les revues) et d'enzymes hépatiques, sans risque additif démontré avec la vitamine D3. Dans NCT01169259 (n = 2 083 initiant une statine), la vitamine D3 n'a pas prévenu les myalgies (31 % vs 31 %, OR 0,97).",
  "clinical_evidence_en": "No human clinical trial or PubMed case report directly evaluates vitamin D3 plus bempedoic acid, and interaction checkers list no alerts. In CLEAR Outcomes (n = 13,970; median 40.6 months), bempedoic acid lowered LDL-C by 21.1 percentage points and major CV events (HR 0.87), with more gout (3.1% vs 2.1%), cholelithiasis (2.2% vs 1.2%), and small rises in creatinine, uric acid (mean +0.8 mg/dL in reviews), and liver enzymes—none linked to additive risk with vitamin D3. In statin initiators (NCT01169259, n = 2,083), cholecalciferol did not prevent muscle symptoms (31% vs 31%, OR 0.97) or discontinuation (13% vs 13%).",
  "guidance_fr": "À discuter exclusivement avec un médecin ou un pharmacien avant tout ajout ou ajustement, l'acide bempédoïque étant un médicament sur ordonnance. Aucune séparation de prise ni contre-indication n'est requise selon les données actuelles. Maintenir le suivi prescrit (bilan lipidique, uricémie, fonction rénale et hépatique, et respect des plafonds de doses si une statine comme la simvastatine ou la pravastatine est associée). Éviter toute supplémentation excessive en vitamine D3 sans contrôle biologique du fait du risque indépendant d'hypercalcémie.",
  "guidance_en": "Discuss any combination solely with a physician or pharmacist before starting or changing supplements, as bempedoic acid is a prescription medicine. Current evidence does not call for routine separation or avoidance. Continue prescribed monitoring (lipids, uric acid, renal and liver panels, plus statin dose limits if simvastatin or pravastatin is co-prescribed). Avoid excessive unmonitored vitamin D3 intake due to its independent risk of hypercalcemia, and never adjust prescription therapy independently.",
  "pmids": [
    "36876740",
    "33818688",
    "27892461",
    "26681795",
    "24641623",
    "18177842",
    "29467214",
    "36416841"
  ],
  "refs": [
    {
      "label": "Nissen et al. (2023) CLEAR Outcomes - N Engl J Med (PMID 36876740)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36876740/"
    },
    {
      "label": "FDA Label: NEXLETOL (bempedoic acid) Prescribing Information",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2020/211616s000lbl.pdf"
    },
    {
      "label": "EMA EPAR: Nilemdo (bempedoic acid) Product Information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/nilemdo"
    },
    {
      "label": "Gao et al. (2018) OATP1B1/1B3 transport of 25OHD3-G - Drug Metab Dispos",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29467214/"
    },
    {
      "label": "Wang et al. (2014) UGT1A4/UGT1A3 & 25OHD3 - Endocrinology",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24641623/"
    },
    {
      "label": "Hlatky et al. (2023) Vitamin D & SAMS RCT - JAMA Cardiol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36416841/"
    }
  ]
}
```