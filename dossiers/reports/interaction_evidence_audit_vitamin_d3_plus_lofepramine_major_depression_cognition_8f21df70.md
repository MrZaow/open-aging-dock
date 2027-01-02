<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_lofepramine_major_depression_cognition | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Lofepramine (Major Depression & Cognition)

### Verdict & Classification
- **Classification:** `NEUTRAL` (**Severity 1/4** — no established clinically significant direct pharmacokinetic or adverse pharmacodynamic interaction at standard nutritional intakes).
- **Evidence Scope:** **Zero direct human clinical or pharmacokinetic trials** evaluate the combination of cholecalciferol (vitamin D3) and lofepramine (a tricyclic antidepressant, TCA) for major depressive disorder (MDD) or cognition. PubMed returned no direct pair records; evidence below synthesizes verified human pharmacology, class-level pharmacogenetics, and randomized clinical trial (RCT) literature.

### 1. Pharmacokinetic (PK) Assessment
- **Lofepramine & Active Metabolite Pathway:** In human liver microsomes, lofepramine undergoes hydroxylation and demethylation into desipramine (DMI), 2-hydroxydesipramine, didesmethylimipramine, and unique tricyclic metabolites (Strandgården et al., *Xenobiotica* 1994, PMID 7839694).
- **Dominant Clearance Enzyme (CYP2D6):** Clinical exposure, efficacy, and toxicity of desipramine are governed predominantly by polymorphic **CYP2D6**, as detailed in the CPIC guideline for TCAs (Hicks et al., *Clin Pharmacol Ther* 2017, PMID 27997040).
- **Vitamin D3 / VDR–CYP3A4 Nuance:** Vitamin D3 is activated sequentially via CYP2R1/CYP27A1 and CYP27B1 and deactivated partly by CYP3A4. Active 1,25-dihydroxyvitamin D3 binds the vitamin D receptor (VDR/RXRα) and can transcriptionally upregulate intestinal and hepatic **CYP3A4/CYP3A5** (Lindh et al., *Photochem Photobiol Sci* 2012, PMID 22903070; Qin & Wang, *Acta Pharm Sin B* 2019, PMID 31867158). Although seasonal UV-B/vitamin D variation has been linked to higher clearance of some oral CYP3A4 substrates, the therapeutic impact remains unestablished, and this pathway does not drive desipramine's primary CYP2D6 elimination.
- **Other PK Mechanisms:** No established chelation, absorption impairment, P-gp/UGT clinically significant conflict, or direct CYP2D6 inhibition/induction by physiological vitamin D3 is documented for lofepramine.

### 2. Pharmacodynamic (PD) Evidence: Major Depression & Cognition
- **Major Depression — Short-Term / Adjunctive Signal (Indirect):** A dose-response meta-analysis of 31 RCTs (n = 24,189; Ghaemi et al., *Psychol Med* 2024, PMID 39552387) found modest symptom reduction per 1,000 IU/day vitamin D3 (SMD −0.32, 95% CI −0.43 to −0.22; GRADE: moderate), stronger in participants with depressive symptoms (SMD −0.57, n = 15) and follow-up ≤24 weeks, but null beyond 52 weeks (SMD 0.14). One small 8-week adjunctive RCT (n = 42; Khoraminya et al., *Aust N Z J Psychiatry* 2013, PMID 23093054) reported superior HDRS/BDI improvement with 1,500 IU/day vitamin D3 plus **fluoxetine** (an SSRI, *not* lofepramine or any TCA). These indirect findings cannot establish specific synergy with lofepramine.
- **Major Depression — Long-Term Prevention (Null):** In the large-scale VITAL-DEP trial (n = 18,353 adults ≥50 years, 2,000 IU/day vitamin D3, median 5.3 years; Okereke et al., *JAMA* 2020, PMID 32749491), vitamin D3 showed no reduction in incident or recurrent depression/depressive symptoms (HR 0.97, 95% CI 0.87–1.09, P = 0.62) and no meaningful PHQ-8 change (0.01 points).
- **Cognition (Null RCT Evidence):** Despite observational correlations between low 25(OH)D and poorer cognition, the 24-month VitaMIND RCT (n = 620 adults ≥50 years with mild-to-moderate deficiency; Corbett et al., *J Am Med Dir Assoc* 2025, PMID 40480279) found no significant benefit on executive function (Trail Making Test Part B) or secondary cognitive, functional, or well-being outcomes.

### 3. Safety & Clinical Discussion Framework (Physician/Pharmacist Only)
- **No Established Additive Toxicity:** Combining standard nutritional vitamin D3 with lofepramine has no established acute bleeding, serotonin syndrome, renal, or anticholinergic potentiation signal.
- **Upper-Limit Safety:** Prolonged supraphysiologic vitamin D3 intake above official adult Tolerable Upper Intake Levels (EFSA/NIH: 4,000 IU/day or 100 µg/day) risks **hypercalcemia**, which can independently cause neuropsychiatric changes (confusion, fatigue, mood disturbance) and cardiac excitability—particularly undesirable during TCA therapy.
- **Prescription Oversight:** Any supplementation decision, baseline serum 25(OH)D measurement, review of concurrent CYP2D6/CYP3A4-interacting drugs, and monitoring of TCA tolerability must be directed exclusively by the prescribing physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_lofepramine_major_depression_cognition",
  "pair_a": "Vitamin D3",
  "pair_b": "Lofepramine (Major Depression & Cognition)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Lofépramine (dépression majeure et cognition)",
  "name_en": "Vitamin D3 + Lofepramine (Major Depression & Cognition)",
  "subtitle_fr": "Aucune interaction majeure établie ; bénéfice clinique spécifique non démontré",
  "subtitle_en": "No established major interaction; pair-specific clinical synergy unproven",
  "verdict_fr": "Classification : NEUTRE (sévérité 1/4). Aucune étude clinique humaine ni pharmacocinétique directe n'évalue l'association vitamine D3 + lofépramine dans la dépression majeure ou la cognition. Aux apports nutritionnels usuels, aucune interaction pharmacocinétique ou toxique majeure n'est démontrée, car le métabolite actif désipramine dépend surtout du CYP2D6 plutôt que du CYP3A4 modulé par le récepteur VDR. Les méta-analyses suggèrent un effet modeste à court terme de la vitamine D3 sur les symptômes dépressifs (données non spécifiques à la lofépramine), tandis que les grands essais de prévention dépressive et de cognition sont neutres. Ne pas conclure à une synergie établie sans validation médicale.",
  "verdict_en": "Classification: NEUTRAL (severity 1/4). No direct human clinical or pharmacokinetic study evaluates vitamin D3 plus lofepramine for major depression or cognition. At standard nutritional intakes, no major pharmacokinetic or adverse pharmacodynamic interaction is established, because lofepramine's active metabolite desipramine depends primarily on CYP2D6 rather than VDR-regulated CYP3A4. Meta-analyses show modest short-term reductions in depressive symptoms (non-lofepramine data), whereas large depression-prevention and cognition RCTs are null. Pair-specific synergy remains unproven; any co-use belongs in physician/pharmacist review.",
  "mechanism_fr": "La lofépramine, antidépresseur tricyclique (ATC), subit dans les microsomes hépatiques humains une conversion en désipramine (DMI), 2-hydroxydésipramine, didésméthylimipramine et métabolites tricycliques propres (PMID 7839694). L'élimination et la toxicité de la désipramine dépendent principalement du polymorphisme génétique du CYP2D6 (recommandation CPIC, PMID 27997040). La vitamine D3 (cholécalciférol) est activée via CYP2R1/CYP27A1 et CYP27B1, et partiellement dégradée par CYP3A4. Son métabolite actif (1,25-dihydroxyvitamine D3) active l'hétérodimère VDR/RXRα et peut induire la transcription intestinale/hépatique de CYP3A4/CYP3A5 (PMID 22903070, 31867158). Cet effet reste d'impact thérapeutique non établi in vivo et ne cible pas la voie majeure CYP2D6 de la désipramine. Aucune synergie sérotoninergique aiguë, chélation ou majoration hémorragique n'est établie.",
  "mechanism_en": "Lofepramine, a tricyclic antidepressant (TCA), is metabolized in human liver microsomes to desipramine (DMI), 2-hydroxydesipramine, didesmethylimipramine, and unique tricyclic metabolites (PMID 7839694). Desipramine exposure, efficacy, and toxicity are governed primarily by polymorphic CYP2D6 (CPIC guideline, PMID 27997040). Vitamin D3 (cholecalciferol) is activated sequentially by CYP2R1/CYP27A1 and CYP27B1 and partially deactivated by CYP3A4. Its active hormone 1,25-dihydroxyvitamin D3 activates the VDR/RXRα heterodimer, transcriptionally upregulating intestinal/hepatic CYP3A4/CYP3A5 (PMID 22903070, 31867158). However, the clinical therapeutic impact of VDR-mediated CYP3A4 regulation remains unestablished and does not target desipramine's dominant CYP2D6 clearance pathway. No chelation, bleeding potentiation, or acute serotonin toxicity mechanism is established.",
  "clinical_evidence_fr": "Aucun essai direct vitamine D3 + lofépramine n'est indexé sur PubMed. En dépression, une méta-analyse dose-réponse (31 ECR, n = 24 189 ; PMID 39552387) rapporte une baisse des symptômes par 1 000 UI/j (DMS −0,32 globalement ; −0,57 en présence de symptômes dépressifs), plus marquée à ≤ 24 semaines mais non significative au-delà de 52 semaines. Un petit ECR d'adjonction (n = 42, 8 sem., PMID 23093054) montre un bénéfice supérieur avec vitamine D3 1 500 UI/j + fluoxétine (ISRS, pas un ATC) dès la 4e semaine. En revanche, l'essai VITAL-DEP (n = 18 353, 2 000 UI/j, médiane 5,3 ans ; PMID 32749491) ne montre aucun effet préventif (HR 0,97 ; P = 0,62). Côté cognition, l'ECR VitaMIND 2025 (n = 620, 24 mois, déficit léger à modéré ; PMID 40480279) ne révèle aucune amélioration significative des fonctions exécutives ni de la cognition.",
  "clinical_evidence_en": "No direct vitamin D3 + lofepramine trial is indexed in PubMed. For depression, a dose-response meta-analysis (31 RCTs, n = 24,189; PMID 39552387) found lower depressive scores per 1,000 IU/day (SMD −0.32 overall; −0.57 in symptomatic cohorts), stronger at ≤24 weeks but null beyond 52 weeks. One small adjunctive RCT (n = 42, 8 weeks; PMID 23093054) reported superior improvement with 1,500 IU/day vitamin D3 added to fluoxetine (an SSRI, not lofepramine/TCA) from week 4. Conversely, VITAL-DEP (n = 18,353, 2,000 IU/day, median 5.3 years; PMID 32749491) showed no depression-prevention benefit (HR 0.97; P = 0.62). For cognition, the 24-month VitaMIND RCT (n = 620, mild-to-moderate deficiency; PMID 40480279) found no significant improvement in executive function or other cognitive endpoints versus placebo.",
  "guidance_fr": "Approche strictement réservée à la discussion avec le médecin prescripteur ou le pharmacien (médicament sur ordonnance ; aucun conseil posologique individuel). Avant d'envisager une supplémentation en vitamine D3 pendant un traitement par lofépramine, évaluer l'opportunité d'un dosage sanguin de 25(OH)D et vérifier l'ensemble des co-médications (notamment inhibiteurs/inducteurs du CYP2D6 ou du CYP3A4). Éviter tout dépassement prolongé de l'apport maximal tolérable adulte (EFSA/NIH : 4 000 UI/j, soit 100 µg/j) sans suivi biologique, en raison du risque d'hypercalcémie (retentissement neuropsychique et cardiaque indésirable chez un patient sous ATC). Ne jamais modifier ni arrêter la lofépramine sans avis médical, et signaler tout symptôme inhabituel (palpitations, confusion, somnolence marquée, hypotension orthostatique).",
  "guidance_en": "Strictly for discussion with the prescribing physician or pharmacist (prescription Rx drug; no personal dosing advice). Before adding vitamin D3 alongside lofepramine, discuss whether baseline serum 25(OH)D testing is appropriate and review all co-medications, especially CYP2D6 or CYP3A4 inhibitors/inducers that can alter TCA exposure. Without clinical monitoring, avoid chronic intake above the official adult Tolerable Upper Intake Level from EFSA and NIH (4,000 IU/day or 100 µg/day) because hypercalcemia carries neuropsychiatric and cardiac risks undesirable in TCA-treated patients. Never adjust or stop lofepramine independently, and report unusual symptoms such as palpitations, confusion, marked sedation, or orthostatic hypotension promptly.",
  "pmids": [
    "7839694",
    "27997040",
    "22903070",
    "31867158",
    "39552387",
    "32749491",
    "23093054",
    "40480279"
  ],
  "refs": [
    {
      "label": "Strandgården et al., Xenobiotica 1994 — Lofepramine metabolism (PMID 7839694)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7839694/"
    },
    {
      "label": "Hicks et al., Clin Pharmacol Ther 2017 — CPIC TCA CYP2D6/2C19 (PMID 27997040)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27997040/"
    },
    {
      "label": "Lindh et al., Photochem Photobiol Sci 2012 — Vitamin D & CYP (PMID 22903070)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22903070/"
    },
    {
      "label": "Ghaemi et al., Psychol Med 2024 — Vitamin D depression meta-analysis (PMID 39552387)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39552387/"
    },
    {
      "label": "Okereke et al., JAMA 2020 — VITAL-DEP trial (PMID 32749491)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32749491/"
    },
    {
      "label": "Corbett et al., J Am Med Dir Assoc 2025 — VitaMIND RCT (PMID 40480279)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40480279/"
    }
  ]
}
```