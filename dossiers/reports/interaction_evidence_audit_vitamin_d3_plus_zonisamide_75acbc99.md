<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_zonisamide | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Verdict: CAUTION (Severity 2/4)

Combining over-the-counter **vitamin D3 (cholecalciferol)** with prescription **zonisamide** does **not** carry a demonstrated direct pharmacokinetic (PK) contraindication, yet warrants **moderate pharmacodynamic monitoring caution** (severity 2/4) rather than a blanket neutral classification. All supplementation and monitoring decisions belong strictly in discussion with the prescribing neurologist/physician or pharmacist.

### 1. Pharmacokinetic Profile (Low Interaction Risk)
- Unlike classical enzyme-inducing antiseizure medications (carbamazepine, phenytoin, phenobarbital), **zonisamide is a non-enzyme-inducing agent** inactivated primarily via **CYP3A4-dependent reduction** (followed by glucuronidation) and **N-acetylation** (`PMID 17319920`; `PMID 32116059`).
- Zonisamide does not induce hepatic CYP enzymes and is therefore not expected to accelerate vitamin D3 catabolism in the way older enzyme inducers do (`PMID 17319920`).
- Conversely, routine nutritional vitamin D3 is not established to meaningfully alter zonisamide clearance in human clinical studies. No direct human PK interaction trial for this pair was identified in PubMed.

### 2. Pharmacodynamic & Renal/Bone Overlap (Source of Caution)
- **Zonisamide renal pathway:** Through its sulfamoyl moiety, zonisamide acts as a weak **carbonic anhydrase inhibitor**, predisposing patients to **hyperchloremic metabolic acidosis (reduced serum bicarbonate), alkaline urine, hypocitraturia, hypercalciuria, and calcium phosphate/oxalate urolithiasis** (`PMID 28689437`; `EMA Zonegran EPAR`). Long-term therapy carries a reported nephrolithiasis incidence of **1.2%** in clinical review synthesis (`PMID 32116059`), and markedly elevated stone rates when paired with high-risk contexts such as a pediatric ketogenic diet (**3.1 stones per 100 patient-months**; `PMID 20466520`).
- **Vitamin D3 calcium-handling pathway:** In a systematic review and meta-analysis of 48 randomized controlled trials (**n = 19,833**), long-term vitamin D supplementation significantly increased **hypercalcemia** (**RR 1.54**, 95% CI 1.09–2.18, *P* = 0.01) and **hypercalciuria** (**RR 1.64**, 95% CI 1.06–2.53, *P* = 0.03), although kidney stones alone did not increase (**RR 0.66**, 95% CI 0.41–1.09, *P* = 0.10) (`PMID 27604776`). By contrast, **calcium plus vitamin D3** in the Women's Health Initiative RCT (**n = 36,282**, 7.0-year mean follow-up) increased renal calculi risk (**HR 1.17**, 95% CI 1.02–1.34) (`PMID 16481635`).
- **Clinical synthesis:** Unsupervised high-dose vitamin D3—and particularly combined OTC calcium + vitamin D3—could amplify urinary calcium loading in a zonisamide-treated urinary milieu already vulnerable to alkaline pH and low citrate.

### 3. Bone Health Evidence (Why Not SYNERGY)
- A 13-month prospective study of **59 drug-naive epilepsy patients** on zonisamide monotherapy found **no statistically significant worsening** of lumbar spine or femoral neck BMD, T-scores, or bone turnover markers—including serum **vitamin D3**, PTH, osteocalcin, bone-specific ALP, C-telopeptide, and IGF-1—in either sex (`PMID 32944954`).
- By contrast, a 2026 **FAERS pharmacovigilance disproportionality analysis** (7,688 ASM bone-AE reports, Q1 2004–Q2 2025) flagged bone adverse-event signals for both enzyme-inducing ASMs and newer agents including zonisamide (`PMID 41689598`). Because disproportionality analyses are observational and susceptible to confounding by indication and co-medications, they reinforce periodic clinician oversight rather than proving direct causation or supporting empirical vitamin D3 as a routine "synergy."
- Chronic untreated metabolic acidosis also carries FDA prescribing-label warnings regarding osteomalacia, osteopenia, and osteoporosis.

### 4. Practical Physician/Pharmacist Discussion Points
- Do not self-initiate high-dose vitamin D3 or calcium + vitamin D3 products without medical or pharmacist review; never modify prescribed zonisamide independently.
- Discuss whether baseline or periodic labs are warranted (serum **25(OH)D**, **calcium**, **bicarbonate**, renal function, and urinary calcium in higher-risk patients).
- Heightened vigilance applies to patients with prior nephrolithiasis, dehydration, reduced mobility, ketogenic diet therapy, or concomitant carbonic anhydrase inhibitors (e.g., topiramate, acetazolamide).
- Seek medical evaluation promptly for flank/back pain, hematuria, persistent nausea, or unusual fatigue.

```json
{
  "id": "vitamin_d3_plus_zonisamide",
  "pair_a": "Vitamin D3",
  "pair_b": "Zonisamide",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Zonisamide",
  "name_en": "Vitamin D3 + Zonisamide",
  "subtitle_fr": "Pas d'interaction CYP majeure démontrée, mais vigilance rénale et calcique liée à l'inhibition de l'anhydrase carbonique.",
  "subtitle_en": "No major CYP interaction shown, but renal-calcium caution warranted due to carbonic anhydrase inhibition.",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune interaction pharmacocinétique majeure n'est documentée entre la vitamine D3 (cholécalciférol) et le zonisamide, un antiépileptique non inducteur enzymatique. En revanche, une vigilance pharmacodynamique s'impose avant toute supplémentation, en particulier à fortes doses ou associée au calcium : le zonisamide inhibe faiblement l'anhydrase carbonique, favorisant acidose métabolique, urine alcaline, hypocitraturie et lithiase calcique, tandis que la vitamine D peut accroître la calciurie et la calcémie. Toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). No major direct pharmacokinetic interaction is documented between vitamin D3 (cholecalciferol) and zonisamide, a non-enzyme-inducing antiseizure medication. However, pharmacodynamic caution applies before supplementing—especially at higher doses or alongside calcium: zonisamide weakly inhibits carbonic anhydrase, promoting metabolic acidosis, alkaline urine, hypocitraturia, and calcium stone risk, whereas vitamin D supplementation can increase hypercalciuria and hypercalcemia. Any use should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le zonisamide est principalement réduit par le CYP3A4 puis glucuroconjugué, et partiellement N-acétylé ; contrairement aux antiépileptiques inducteurs (phénytoïne, carbamazépine), il n'induit pas les enzymes hépatiques CYP et n'accélère donc pas le catabolisme de la vitamine D3. Aucun effet mutuel cliniquement pertinent n'a été démontré chez l'humain. Sur le plan pharmacodynamique, son groupement sulfamoyl inhibe faiblement l'anhydrase carbonique rénale, ce qui peut induire une acidose métabolique hyperchlorémique, une baisse du citrate urinaire et une hypercalciurie propices aux calculs de phosphate ou d'oxalate de calcium. La vitamine D3 augmente l'absorption intestinale du calcium et peut majorer l'excrétion urinaire calcique (calciurie) en cas d'apports excessifs ou de co-supplémentation calcique.",
  "mechanism_en": "Pharmacokinetically, zonisamide undergoes CYP3A4-mediated reduction (followed by glucuronidation) and N-acetylation; unlike enzyme-inducing antiseizure drugs (phenytoin, carbamazepine), it does not induce hepatic CYP enzymes or accelerate vitamin D3 catabolism. No clinically meaningful mutual clearance shift has been shown in humans. Pharmacodynamically, its sulfamoyl group weakly inhibits renal carbonic anhydrase, predisposing to hyperchloremic metabolic acidosis, lower urinary citrate, and hypercalciuria that favor calcium phosphate or oxalate stone formation. Vitamin D3 enhances intestinal calcium absorption and can elevate urinary calcium excretion (hypercalciuria), particularly at excessive exposures or when combined with supplemental calcium.",
  "clinical_evidence_fr": "Aucune étude clinique directe n'a testé la paire vitamine D3 + zonisamide. Sur 13 mois chez 59 patients naïfs sous zonisamide en monothérapie (PMID 32944954), aucune baisse significative de la densité minérale osseuse ni de la vitamine D3 sérique n'a été observée. Cependant, le zonisamide au long cours expose à des calculs rénaux (1,2 %, PMID 32116059), majorés sous régime cétogène (PMID 20466520) et liés à l'inhibition de l'anhydrase carbonique (PMID 28689437). Une analyse FAERS 2026 (PMID 41689598) signale aussi des événements osseux (signal observationnel). Une méta-analyse de 48 essais (n = 19 833, PMID 27604776) montre sous vitamine D plus d'hypercalcémie (RR 1,54) et d'hypercalciurie (RR 1,64), sans excès de calculs isolés (RR 0,66). Dans WHI (n = 36 282, PMID 16481635), calcium + vitamine D3 augmente les calculs (HR 1,17).",
  "clinical_evidence_en": "No direct clinical trial has tested a vitamin D3 plus zonisamide interaction. A 13-month prospective study of 59 drug-naive epilepsy patients on zonisamide monotherapy (PMID 32944954) found no significant decline in bone mineral density or serum vitamin D3. However, clinical reviews report nephrolithiasis during chronic zonisamide therapy (1.2% in PMID 32116059), elevated with concurrent ketogenic diet (PMID 20466520) and linked to carbonic anhydrase inhibition (PMID 28689437). A 2026 FAERS pharmacovigilance analysis (PMID 41689598) also flagged bone adverse-event signals involving zonisamide (observational, non-causal). For vitamin D, a meta-analysis of 48 RCTs (n=19,833, PMID 27604776) found higher hypercalcemia (RR 1.54) and hypercalciuria (RR 1.64), without increased kidney stones alone (RR 0.66). Adding calcium to vitamin D3 in the WHI trial (n=36,282, PMID 16481635) increased renal calculi risk (HR 1.17).",
  "guidance_fr": "Ne débutez pas, ne modifiez pas et n'arrêtez pas de vitamine D3 (en particulier à forte dose ou combinée à du calcium) sans en parler au médecin prescripteur (neurologue) ou au pharmacien. Lors de cette discussion, un bilan biologique adapté peut être envisagé : 25(OH)D sérique, calcémie, bicarbonates sériques, fonction rénale et éventuellement calciurie selon le terrain. La prudence est accrue en cas d'antécédents de calculs rénaux, de déshydratation, d'immobilité, de régime cétogène ou d'association à un autre inhibiteur de l'anhydrase carbonique (topiramate, acétazolamide). Signalez rapidement toute douleur lombaire ou du flanc, hématurie, nausée persistante ou fatigue inhabituelle. Ne modifiez jamais la dose de zonisamide de votre propre initiative.",
  "guidance_en": "Do not start, adjust, or stop vitamin D3 supplementation—especially high-dose products or calcium combinations—without discussing it with your prescribing physician (neurologist) or pharmacist. In consultation, clinicians may consider targeted monitoring such as serum 25(OH)D, calcium, serum bicarbonate, renal function, and urinary calcium when risk factors are present. Extra caution is warranted with a history of kidney stones, dehydration, prolonged immobility, a ketogenic diet, or concurrent carbonic anhydrase inhibitors (e.g., topiramate, acetazolamide). Promptly report flank or back pain, blood in urine, persistent nausea, or unusual fatigue. Never alter your zonisamide prescription on your own.",
  "pmids": [
    "32944954",
    "27604776",
    "16481635",
    "32116059",
    "17319920",
    "28689437",
    "20466520",
    "41689598"
  ],
  "refs": [
    {
      "label": "PubMed 32944954 — Koo et al., Epilepsia (2020): Zonisamide monotherapy and bone health",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32944954/"
    },
    {
      "label": "PubMed 27604776 — Malihi et al., Am J Clin Nutr (2016): Vitamin D, hypercalciuria, and stones",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27604776/"
    },
    {
      "label": "PubMed 16481635 — Jackson et al., NEJM (2006): WHI calcium plus vitamin D and renal calculi",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16481635/"
    },
    {
      "label": "PubMed 32116059 — Jankovic, Expert Opin Drug Metab Toxicol (2020): Zonisamide clinical review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32116059/"
    },
    {
      "label": "PubMed 28689437 — Hamed, Expert Rev Clin Pharmacol (2017): Antiepileptics and kidney function",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28689437/"
    },
    {
      "label": "EMA Zonegran EPAR — Official EU Product Information (zonisamide)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/zonegran"
    }
  ]
}
```