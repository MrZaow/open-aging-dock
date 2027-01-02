<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dalfampridine_er_ms_processing_speed | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (benign at standard doses; indirect renal caution for supraphysiological vitamin D3)

No human clinical trial, case report, or regulatory drug-interaction warning establishes a direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction—nor clinical synergy—between **vitamin D3 (cholecalciferol)** and **dalfampridine ER (fampridine PR, 4-aminopyridine)** for multiple sclerosis (MS) processing speed. Cognitive processing speed is **not** an FDA-approved indication for dalfampridine ER (approved solely to improve walking speed in adult MS).

### Pharmacokinetic Assessment (CYP / P-gp / OCT2 / Renal)
- **Dalfampridine ER** (DailyMed FDA label `setid=1134ac0f-59c1-a20b-e063-6294a90affcc`; Weir et al., 2013 `PMID:23157467`; Cornblath et al., 2012 `PMID:22497693`):
  - **Distribution:** 97–99% unbound; minimal risk of protein-binding displacement.
  - **Transporters & CYP:** Not a P-gp substrate; does not meaningfully affect CYP450 enzymes. Minor hepatic metabolism (<7%) forms inactive 3-hydroxy-4-aminopyridine (4.3%) and its sulfate conjugate (2.6%), mainly via **CYP2E1**.
  - **Renal elimination:** 95.9% urinary recovery in 24 h (**90.3% unchanged parent drug**), involving active tubular secretion via **OCT2**. The sole FDA-listed drug interaction is **OCT2 inhibitors** (cimetidine raised single-dose AUC₀–∞ ratio to 125%, 90% CI 121–130%). No interaction was found with baclofen or interferon beta-1b.
  - **Renal sensitivity:** Clearance drops ~45% (mild, CrCl 51–80 mL/min), ~50% (moderate, 30–50 mL/min), and ~75% (severe, <30 mL/min). Contraindicated at CrCl ≤ 50 mL/min in the US and in any renal impairment in the EU (`PMID:23157467`).
- **Vitamin D3:** Has no established clinically relevant OCT2 or CYP2E1 inhibition. Food effects on dalfampridine ER (Cmax +12–17%, AUC −4–7%) are clinically insignificant. No direct PK interaction is expected at standard doses.

### Direct Combination & Single-Agent Human Evidence
- **Direct pair evidence:** Zero clinical trials or interaction studies exist. PubMed returns 6 records matching `(dalfampridine OR fampridine OR "4-aminopyridine") AND ("vitamin D" OR cholecalciferol OR calcitriol)`: 4 vestibular/cerebellar reviews, 1 1981 binding-protein assay, and 1 in vitro human PBMC study on calcitriol and P2X7/4-AP permeability.
- **Dalfampridine ER & MS processing speed (off-label):**
  - *De Giglio et al., Neurology 2019* (`PMID:31331968`, n=120 RCT, 12 weeks): SDMT raw score improved (+9.9 vs +5.2; p=0.0018, d=0.60), **not sustained** 4 weeks post-stop.
  - *Satchidanand et al., Mult Scler 2020* (`PMID:30566030`, n=61 RCT, 12 weeks): Ambulation improved, **primary SDMT did not**.
  - *Valet et al., CNS Drugs 2019* (`PMID:31612418`, 20 RCTs, n=2,616): Strong short-distance walking gain (SMD 1.23, 95% CI 0.65–1.81); **no significant effect on higher-level cognition** (SMD −0.07, 95% CI −0.58 to 0.45).
- **Vitamin D3 in MS:**
  - *D-Lay MS, JAMA 2025* (`PMID:40063041`, n=316 CIS/early RRMS, 100,000 IU q2w): Reduced composite disease activity (relapse and/or MRI activity: 60.3% vs 74.1%; HR 0.66, p=0.004); **all 10 secondary clinical outcomes null** (relapse p=0.16).
  - *VIDAMS, EClinicalMedicine 2023* (`PMID:37125397`, n=172 RRMS, 5,000 vs 600 IU/d + glatiramer acetate): **No relapse reduction** (HR 1.17, p=0.57); 0 hypercalcemia, 3 nephrolithiasis/ureterolithiasis cases (1 low-dose, 2 high-dose).

### Indirect Safety Caveat (High-Dose Vitamin D3 & Seizure Risk)
Dalfampridine ER carries a narrow therapeutic index with dose-dependent **seizure risk** (0.4/100 patient-years at 10 mg BID vs 1.7/100 patient-years at 15 mg BID in open-label extensions; FDA label). Prolonged, unsupervised supraphysiological vitamin D3 can cause **hypercalcemia, hyperphosphatemia, and acute kidney injury (AKI)** (*Annamalai & Viswanathan, Biomolecules 2025*, `PMID:40305356`). Impaired renal clearance can sharply raise plasma dalfampridine and precipitate seizures.

### Clinical Discussion Guidance (Physician / Pharmacist Only)
- Review all vitamin D3 supplements—especially high-dose or pulse regimens—with the prescribing neurologist or pharmacist.
- Never alter prescription dalfampridine ER dosing independently, and avoid combining with any other 4-aminopyridine product.
- Discuss periodic monitoring of **creatinine clearance/eGFR, serum calcium, and 25(OH)D**, particularly with mild renal impairment, nephrolithiasis history, or high-dose vitamin D3 protocols.

```json
{
  "id": "vitamin_d3_plus_dalfampridine_er_ms_processing_speed",
  "pair_a": "Vitamin D3",
  "pair_b": "Dalfampridine ER (MS Processing Speed)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Dalfampridine LP (vitesse de traitement SEP)",
  "name_en": "Vitamin D3 + Dalfampridine ER (MS Processing Speed)",
  "subtitle_fr": "Aucune interaction directe connue ni synergie clinique établie ; vigilance rénale et calcique en cas de fortes doses de vitamine D3.",
  "subtitle_en": "No known direct interaction or established clinical synergy; renal and calcium vigilance advised with high-dose vitamin D3.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) aux doses standards de vitamine D3. Aucune interaction pharmacocinétique ou pharmacodynamique directe n'est décrite dans la notice FDA ni dans PubMed, et aucune synergie clinique n'a été testée pour la vitesse de traitement dans la sclérose en plaques (indication hors AMM de la dalfampridine LP). En revanche, une supplémentation excessive non suivie en vitamine D3 expose à une hypercalcémie ou une atteinte rénale aiguë susceptible d'entraîner une accumulation toxique de dalfampridine et un risque accru de convulsions.",
  "verdict_en": "Rated NEUTRAL (severity 1/4) at standard physiological vitamin D3 intakes. Neither the FDA label nor PubMed documents a direct pharmacokinetic or pharmacodynamic interaction, and no clinical synergy has been studied for MS processing speed (an off-label target for dalfampridine ER). However, unsupervised supraphysiological vitamin D3 can cause hypercalcemia or acute kidney injury, which would impair dalfampridine clearance and raise seizure risk.",
  "mechanism_fr": "La dalfampridine LP (4-aminopyridine, bloqueur des canaux potassiques) est faiblement liée aux protéines plasmatiques (97–99 % libre), non substrat de la P-gp et n'affecte pas les CYP450. Son élimination est quasi exclusivement rénale (95,9 % récupérés dans les urines en 24 h, dont 90,3 % inchangés) par filtration et sécrétion tubulaire active via OCT2 (seule interaction FDA : inhibiteurs d'OCT2 comme la cimétidine, +25 % d'ASC). La voie hépatique CYP2E1 est mineure (<7 %, métabolites inactifs). La vitamine D3 (cholécalciférol) n'a pas d'inhibition cliniquement établie d'OCT2 ni de CYP2E1, mais une intoxication hypercalcémique pourrait réduire la clairance rénale.",
  "mechanism_en": "Dalfampridine ER (4-aminopyridine, a potassium channel blocker) is minimally protein bound (97–99% unbound), is not a P-gp substrate, and does not meaningfully affect CYP450 enzymes. Elimination is overwhelmingly renal (95.9% urinary recovery within 24 h; 90.3% unchanged parent drug) via glomerular filtration and active OCT2-mediated tubular secretion (its only FDA-labeled drug interaction is OCT2 inhibitors such as cimetidine, increasing AUC by 25%). Hepatic CYP2E1 metabolism is minor (<7%, inactive metabolites). Standard vitamin D3 has no established clinically relevant inhibition of OCT2 or CYP2E1, though hypervitaminosis D–induced hypercalcemia/AKI could reduce renal clearance.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué l'association directe vitamine D3 + dalfampridine LP. Pour la vitesse de traitement (hors AMM), les données de la dalfampridine seule sont contrastées : l'ECR de De Giglio 2019 (n=120, PMID 31331968) rapporte un gain transitoire au SDMT (+9,9 vs +5,2 ; p=0,0018), non maintenu 4 semaines après arrêt ; Satchidanand 2020 (n=61, PMID 30566030) est négatif sur le SDMT ; la méta-analyse de Valet 2019 (20 ECR, n=2 616, PMID 31612418) ne trouve aucun effet cognitif global (DMS -0,07). Pour la vitamine D3, D-Lay MS 2025 (100 000 UI/2 sem., PMID 40063041) réduit l'activité IRM/composite mais pas les critères cliniques secondaires, et VIDAMS 2023 (5 000 vs 600 UI/j, PMID 37125397) est négatif sur les rechutes (3 lithiases rénales observées, 0 hypercalcémie).",
  "clinical_evidence_en": "No human clinical trial has evaluated combined vitamin D3 plus dalfampridine ER. For MS processing speed (off-label), single-agent dalfampridine data are mixed: De Giglio 2019 (n=120 RCT, PMID 31331968) found a short-term SDMT gain (+9.9 vs +5.2; p=0.0018) lost 4 weeks after stopping, Satchidanand 2020 (n=61 RCT, PMID 30566030) showed no SDMT benefit, and the Valet 2019 meta-analysis (20 RCTs, n=2,616, PMID 31612418) found no overall cognitive effect (SMD -0.07). For vitamin D3, D-Lay MS 2025 (100,000 IU q2w, PMID 40063041) lowered composite/MRI disease activity without clinical secondary differences, while VIDAMS 2023 (5,000 vs 600 IU/d, PMID 37125397) found no relapse reduction (0 hypercalcemia, 3 nephrolithiasis events).",
  "guidance_fr": "Discussion indispensable avec votre neurologue, médecin ou pharmacien avant d'associer une supplémentation en vitamine D3 à la dalfampridine LP, et sans jamais modifier la prescription. Aux doses habituelles, aucun décalage ni ajustement n'est requis d'après la pharmacocinétique connue. Évitez toutefois toute prise élevée ou prolongée de vitamine D3 sans contrôle biologique : la dalfampridine LP possède une marge thérapeutique étroite avec risque de convulsions (contre-indiquée si ClCr ≤ 50 mL/min aux États-Unis et en cas d'insuffisance rénale en UE). Signalez tout symptôme d'hypercalcémie ou de trouble rénal et discutez de l'intérêt d'un suivi de la fonction rénale, de la calcémie et de la 25(OH)D.",
  "guidance_en": "Discuss this combination with your neurologist, physician, or pharmacist, and never adjust prescription therapy independently. Based on known pharmacokinetics, standard physiological vitamin D3 supplementation does not require spacing or dose alteration. However, avoid unsupervised high-dose or prolonged vitamin D3 regimens: dalfampridine ER has a narrow therapeutic index with dose-related seizure risk (contraindicated if CrCl ≤ 50 mL/min in the US, and in any renal impairment in the EU). Report symptoms suggesting hypercalcemia or kidney injury promptly, and discuss periodic monitoring of renal function, serum calcium, and 25(OH)D.",
  "pmids": [
    "23157467",
    "22497693",
    "31331968",
    "30566030",
    "31612418",
    "40063041",
    "37125397",
    "40305356"
  ],
  "refs": [
    {
      "label": "DailyMed / FDA Label: Dalfampridine ER Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1134ac0f-59c1-a20b-e063-6294a90affcc"
    },
    {
      "label": "Weir et al., Curr Med Res Opin 2013 — Dalfampridine ER PK (PMID 23157467)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23157467/"
    },
    {
      "label": "De Giglio et al., Neurology 2019 — Dalfampridine & SDMT RCT (PMID 31331968)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31331968/"
    },
    {
      "label": "Valet et al., CNS Drugs 2019 — Fampridine Meta-Analysis (PMID 31612418)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31612418/"
    },
    {
      "label": "Thouvenot et al., JAMA 2025 — D-Lay MS Vitamin D Trial (PMID 40063041)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40063041/"
    },
    {
      "label": "Annamalai & Viswanathan, Biomolecules 2025 — Vitamin D & AKI (PMID 40305356)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40305356/"
    }
  ]
}
```