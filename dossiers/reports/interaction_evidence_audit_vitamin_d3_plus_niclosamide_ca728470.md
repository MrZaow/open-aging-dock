<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_niclosamide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict: NEUTRAL (Severity 1/4)

No human clinical trial, pharmacokinetic drug-drug interaction (DDI) study, or case report documents a clinically meaningful interaction between **vitamin D3 (cholecalciferol)** and **niclosamide**. Their primary clearance pathways are largely orthogonal, and standard short-course oral niclosamide exhibits very poor systemic exposure. Because niclosamide is a prescription drug and no dedicated human DDI trial has been conducted, concurrent use should be discussed with a physician or pharmacist.

### Pharmacokinetic Assessment
- **Vitamin D3 (cholecalciferol):** Fat-soluble prohormone activated sequentially by hepatic **CYP2R1** to 25-hydroxyvitamin D and renal **CYP27B1** to 1,25-dihydroxyvitamin D (calcitriol). Primary inactivation occurs via **CYP24A1** and 3-epimerase, with secondary clearance via **CYP3A4** (PMID `39893280`, `30205156`).
- **Niclosamide:** Poor aqueous solubility and extensive first-pass metabolism limit oral bioavailability. Phase I hydroxylation (3-hydroxy niclosamide) is mediated primarily by **CYP1A2**, while Phase II glucuronidation (niclosamide-2-O-glucuronide) is dominated by **UGT1A1** in human liver microsomes and occurs roughly 10-fold faster in intestinal microsomes than hepatic microsomes in mouse models (PMID `26068521`, `31040114`).
- **Transporters & CYP inhibition:** In vitro profiling shows high plasma protein binding, solubility-limited intestinal permeability, lack of efflux-transporter substrate behavior, and **strong direct (non-time-dependent) inhibition of CYP1A2 and CYP2C8** (PMID `38461686`). No established major inhibition or induction of CYP2R1, CYP27B1, CYP24A1, or CYP3A4 is reported.
- **Net PK overlap:** Minimal direct metabolic or efflux competition. During prolonged or high-dose regimens, gastrointestinal adverse effects of niclosamide (diarrhea, vomiting, colitis) could theoretically reduce absorption of fat-soluble vitamin D3.

### Pharmacodynamic & Clinical Evidence
- **Direct pair evidence:** Zero human clinical trials, zero PK interaction studies, and zero case reports evaluate vitamin D3 + niclosamide co-administration.
- **TB repurposing preprint (clarification):** The sole PubMed record mentioning both compounds (`40501823`, non-peer-reviewed *bioRxiv* computational preprint, June 2025) uses connectivity mapping to independently prioritize 140 tuberculosis host-directed therapy candidates—including vitamin D receptor agonists (calcitriol) and niclosamide—without evaluating their combination in vitro, in vivo, or clinically. This does **not** constitute evidence of clinical synergy.
- **Vitamin D drug-interaction review:** A systematic review of 109 human reports (`23307906`) does not list niclosamide; clinically established risks center mainly on hypercalcemia with thiazide diuretics combined with calcium and vitamin D, and bidirectional concentration shifts with atorvastatin.
- **Human niclosamide safety & exposure:** In the Phase I mCRPC trial combining oral niclosamide with enzalutamide (NCT02532114, n=5 enrolled; `29856824`), maximum plasma concentrations ranged from 35.7 to 182 ng/mL, no dose-limiting toxicities occurred at 500 mg TID (n=3), and both patients at 1000 mg TID experienced dose-limiting grade 3 nausea, vomiting, diarrhea, and colitis. The study closed early for futility.

### Clinical Framing (Physician / Pharmacist Discussion Only)
- Review concurrent OTC vitamin D3 and prescription niclosamide with a physician or pharmacist alongside the full medication profile (noting potential **CYP1A2/CYP2C8** substrate interactions from niclosamide and **hypercalcemia** risk when vitamin D + calcium are combined with thiazide diuretics).
- Do not modify or discontinue prescribed therapy based on this summary; it provides evidence synthesis only, not individualized dosing guidance.
- Seek medical evaluation if persistent diarrhea, vomiting, or colitis develops during niclosamide therapy, as fat-soluble vitamin absorption may be impaired.
- **Limitations:** Evidence relies on mechanistic/metabolic characterization and class-level reviews rather than a dedicated human cholecalciferol–niclosamide interaction study. Standard anthelmintic use is brief and intraluminal; conclusions for prolonged systemic repurposed formulations remain provisional.

```json
{
  "id": "vitamin_d3_plus_niclosamide",
  "pair_a": "Vitamin D3",
  "pair_b": "Niclosamide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Niclosamide",
  "name_en": "Vitamin D3 + Niclosamide",
  "subtitle_fr": "Aucune interaction clinique documentée ; voies métaboliques distinctes (données humaines directes absentes)",
  "subtitle_en": "No documented clinical interaction; distinct metabolic pathways (no direct human DDI trials)",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n'est documentée entre la vitamine D3 (cholécalciférol) et le niclosamide. Leurs voies de métabolisme sont majoritairement distinctes, et l'exposition systémique du niclosamide oral standard reste très faible. Toutefois, aucun essai clinique dédié d'interaction n'a été publié : toute association avec ce médicament sur ordonnance relève d'un avis médical ou pharmaceutique.",
  "verdict_en": "No clinically meaningful pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and niclosamide. Their primary metabolic pathways are largely distinct, and standard oral niclosamide shows very low systemic exposure. However, because no dedicated human drug-interaction trial exists and niclosamide is a prescription agent, combining them should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Le cholécalciférol est activé par hydroxylation hépatique (CYP2R1) puis rénale (CYP27B1) en calcitriol, et catabolisé principalement par CYP24A1 avec contribution secondaire de CYP3A4 (PMID 39893280, 30205156). À l'inverse, le niclosamide subit une hydroxylation hépatique via CYP1A2 et surtout une glucuronidation intestinale et hépatique intense dominée par UGT1A1 (PMID 26068521, 31040114). In vitro, le niclosamide est très lié aux protéines plasmatiques, n'est pas substrat des transporteurs d'efflux et inhibe fortement CYP1A2 et CYP2C8 de façon directe, sans implication majeure établie sur CYP2R1, CYP24A1 ou CYP3A4 (PMID 38461686). Les troubles digestifs des schémas prolongés pourraient théoriquement réduire l'absorption lipophile de la vitamine D3.",
  "mechanism_en": "Cholecalciferol is activated via hepatic CYP2R1 and renal CYP27B1 hydroxylation to calcitriol, and inactivated primarily by CYP24A1 with secondary CYP3A4 clearance (PMID 39893280, 30205156). Conversely, niclosamide undergoes Phase I hydroxylation mainly via CYP1A2 and extensive intestinal and hepatic glucuronidation predominantly mediated by UGT1A1 (PMID 26068521, 31040114). In vitro, niclosamide exhibits high plasma protein binding, is not a substrate for efflux transporters, and shows strong direct inhibition of CYP1A2 and CYP2C8, without established major inhibition of CYP2R1, CYP24A1, or CYP3A4 (PMID 38461686). Gastrointestinal adverse effects during prolonged high-dose courses could theoretically impair absorption of fat-soluble vitamin D3.",
  "clinical_evidence_fr": "Aucun essai clinique randomisé, étude pharmacocinétique d'interaction ou cas rapporté humain n'évalue l'association directe vitamine D3 + niclosamide. La revue systématique des interactions médicaments–vitamine D (109 rapports, PMID 23307906) ne signale pas le niclosamide et identifie surtout un risque d'hypercalcémie avec les diurétiques thiazidiques plus calcium et vitamine D. Un essai de phase I en oncologie (NCT02532114, n=5, PMID 29856824) confirme une absorption orale limitée (Cmax 35,7–182 ng/mL) et des toxicités digestives dose-limitantes à 1000 mg trois fois par jour (nausées, vomissements, diarrhée de grade 3, colite). Une prépublication bioRxiv non relue par les pairs (PMID 40501823) cite séparément le calcitriol et le niclosamide parmi 140 candidats de repositionnement en tuberculose, sans tester leur combinaison.",
  "clinical_evidence_en": "No randomized controlled trial, human pharmacokinetic interaction study, or clinical case report directly evaluates vitamin D3 combined with niclosamide. A systematic review of 109 human drug-vitamin D interaction reports (PMID 23307906) does not flag niclosamide, highlighting primarily hypercalcemia with thiazide diuretics plus calcium and vitamin D. A Phase I oncology trial of oral niclosamide with enzalutamide (NCT02532114, n=5, PMID 29856824) confirms poor systemic exposure (Cmax 35.7–182 ng/mL) and dose-limiting GI toxicities at 1000 mg TID (grade 3 nausea, vomiting, diarrhea, colitis). One non-peer-reviewed bioRxiv computational preprint (PMID 40501823) independently prioritizes calcitriol and niclosamide among 140 tuberculosis repurposing candidates without testing their combination.",
  "guidance_fr": "Le niclosamide étant un médicament sur ordonnance, toute prise concomitante de vitamine D3 doit être discutée avec un médecin ou un pharmacien afin de vérifier l'ensemble du traitement (risque notamment si des diurétiques thiazidiques, du calcium ou des substrats sensibles de CYP1A2/CYP2C8 sont également prescrits). Ne modifiez et n'arrêtez aucun traitement prescrit sans avis médical. En cas d'épisode digestif important (diarrhée, vomissements, colite) sous niclosamide, surtout dans le cadre de protocoles prolongés ou expérimentaux, un suivi médical est recommandé car l'absorption digestive des vitamines liposolubles peut être perturbée. Cette fiche ne constitue pas un conseil posologique individuel.",
  "guidance_en": "Because niclosamide is a prescription medication, review concurrent vitamin D3 supplementation with a physician or pharmacist alongside the full medication list (especially if thiazide diuretics, calcium supplements, or narrow-therapeutic-index CYP1A2/CYP2C8 substrates are co-prescribed). Do not start, adjust, or stop any prescribed drug or high-dose supplement without medical guidance. If notable gastrointestinal symptoms (diarrhea, vomiting, or colitis) occur during niclosamide therapy—particularly in prolonged or investigational regimens—medical follow-up is appropriate, as absorption of fat-soluble vitamins may be reduced. This summary is informational only and does not provide personal dosing advice.",
  "pmids": [
    "26068521",
    "31040114",
    "38461686",
    "29856824",
    "23307906",
    "39893280",
    "30205156",
    "40501823"
  ],
  "refs": [
    {
      "label": "Lu et al., Xenobiotica 2016 — Niclosamide CYP1A2 & UGT1A1 metabolism (PMID 26068521)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26068521/"
    },
    {
      "label": "Fan et al., Drug Metab Dispos 2019 — Hepatic & intestinal niclosamide metabolism (PMID 31040114)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31040114/"
    },
    {
      "label": "Seo et al., Biomed Pharmacother 2024 — Niclosamide PK & CYP1A2/CYP2C8 inhibition (PMID 38461686)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38461686/"
    },
    {
      "label": "Schweizer et al., PLoS One 2018 — Phase I niclosamide + enzalutamide NCT02532114 (PMID 29856824)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29856824/"
    },
    {
      "label": "Robien et al., Nutr Clin Pract 2013 — Drug-vitamin D systematic review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Lainis et al., Hormones 2025 — Vitamin D metabolism CYP2R1/CYP27B1/CYP24A1/CYP3A4 (PMID 39893280)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39893280/"
    }
  ]
}
```