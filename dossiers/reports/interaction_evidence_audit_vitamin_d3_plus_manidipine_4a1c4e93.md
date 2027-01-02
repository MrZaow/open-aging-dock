<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_manidipine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Manidipine (OTC×Rx)

**Classification:** `NEUTRAL` (Severity: `1` — benign / no established clinical interaction)

### 1. Direct Evidence Screen
No human pharmacokinetic, pharmacodynamic, or clinical outcome study directly evaluates the combination or drug–drug interaction (DDI) between vitamin D3 (cholecalciferol) and manidipine. The only two direct PubMed records (`PMID 34499689`, *PLoS Pathog* 2021; preprint `PMID 33564760`, *bioRxiv* 2021) come from an *in vitro* SARS-CoV-2 repurposing screen of 1,971 FDA-approved compounds that independently flagged both agents as slowing viral replication in human cells. They provide no clinical DDI, safety, or blood pressure evidence.

### 2. Pharmacokinetic Evaluation (CYP3A4 / P-gp)
- **Manidipine disposition:** Manidipine is a lipophilic dihydropyridine calcium channel blocker (CCB) with strong vascular selectivity (`PMID 15329044`). It undergoes stereoselective CYP3A4-mediated first-pass metabolism: in 7 healthy men, grapefruit juice (intestinal CYP3A4 inhibitor) raised `(S)-manidipine` `Cmax`/`AUC0-inf` by **2.4- / 2.3-fold** and `(R)-manidipine` by **3.4- / 3.0-fold**, shifting the `S/R` AUC ratio from 1.6 to 1.2 (`PMID 16669846`). A Paxlovid clinical DDI overview also lists manidipine among CYP3A/P-gp-susceptible CCBs affected by strong inhibition (`PMID 39917926`).
- **Vitamin D / VDR-CYP3A4 signal:** In cell models, 1,25(OH)2D3 activates VDR and upregulates `CYP3A4` transcription (`PMID 22903070`). Indirect human observations include lower atorvastatin and active metabolite concentrations after 6 weeks of vitamin D **800 IU/day** in 16 patients (`P < 0.001`; `PMID 18754003`), and seasonal lower tacrolimus/sirolimus concentration-to-dose ratios in July–September vs January–March (not seen with non-CYP3A4 mycophenolic acid; `PMID 21349923`).
- **Null/marginal human CYP3A4 phenotyping:** Across Swedish (`n = 65`) and Korean (`n = 67`) volunteers, plasma `25(OH)D3` showed **no significant overall association** with *in vivo* CYP3A markers (significant only after stratifying for VDR polymorphism `rs4516035`, `p = 0.004`), leading authors to rate 25(OH)D3's overall CYP3A impact **"of marginal importance"** (`PMID 24655660`). Robien's systematic review (109 reports) likewise rated overall evidence low (mostly class C/D) and noted larger trials are needed for CYP3A4 substrates (`PMID 23307906`).

### 3. Pharmacodynamics (Blood Pressure & Calcium)
- **No antihypertensive synergy:** Beveridge's individual-patient-data (IPD) meta-analysis (`PMID 25775274`; 46 RCTs, `n = 4,541`; IPD 27 trials, `n = 3,092`) found no BP effect: trial-level SBP `0.0 mmHg` (95% CI `-0.8 to 0.8`), DBP `-0.1 mmHg` (`-0.6 to 0.5`); IPD SBP `-0.5 mmHg` (`-1.3 to 0.4`), DBP `0.2 mmHg` (`-0.3 to 0.7`). In the D-Health Trial (`n = 10,964`, ages 60–84, 60,000 IU monthly vitamin D3, median 4.6 years), incident antihypertensive initiation was unchanged (**HR 1.00**, 95% CI `0.93 to 1.08`; `PMID 41599971`).
- **Hypercalcemia & thiazides:** Nutritional vitamin D3 is not clinically documented to antagonize dihydropyridine CCBs via hypercalcemia. EFSA (2023; `PMID 37560437`) sets the adult and adolescent (11–17 years) tolerable upper intake level (UL) at **100 µg/day (4,000 IU/day)**, based on a `250 µg/day` LOAEL for persistent hypercalciuria (uncertainty factor 2.5). In hypertensive polypharmacy, hypercalcemia risk is mainly linked to **thiazide diuretics** combined with calcium and vitamin D in older adults, renal impairment, or hyperparathyroidism (`PMID 23307906`).

### 4. Clinical Safety Framing
Manidipine is a prescription medication; any therapy or supplement change requires **physician or pharmacist discussion** (no personal dosing advice). Standard-dose vitamin D3 appears benign alongside manidipine. High-dose supplementation (near/above 4,000 IU/day), CKD, moderate hepatic impairment (manidipine AUC rises in Child-Pugh B; `PMID 9707354`), or co-prescribed thiazides warrant clinician review of blood pressure, serum calcium, and `25(OH)D`.

```json
{
  "id": "vitamin_d3_plus_manidipine",
  "pair_a": "Vitamin D3",
  "pair_b": "Manidipine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Manidipine",
  "name_en": "Vitamin D3 + Manidipine",
  "subtitle_fr": "Aucune interaction clinique ni synergie tensionnelle établie ; signal CYP3A4 théorique marginal",
  "subtitle_en": "No established clinical interaction or BP synergy; marginal theoretical CYP3A4 signal",
  "verdict_fr": "Aucune interaction clinique ni synergie antihypertensive n'est démontrée entre la vitamine D3 (cholécalciférol) et la manidipine. Aux apports nutritionnels usuels, la co-administration est considérée comme neutre. Une nuance théorique subsiste via la voie récepteur VDR/CYP3A4, car la manidipine est un substrat sensible du CYP3A4, mais les données humaines in vivo jugent cet effet globalement marginal. L'association reste à discuter avec un médecin ou un pharmacien, en particulier en cas de fortes doses de vitamine D ou de polymédication.",
  "verdict_en": "No clinical drug interaction or antihypertensive synergy is established between vitamin D3 (cholecalciferol) and manidipine. At standard nutritional intakes, co-administration is rated neutral. A theoretical pharmacokinetic nuance exists via the VDR/CYP3A4 pathway because manidipine is a sensitive CYP3A4 substrate, yet human in vivo phenotyping finds vitamin D's overall CYP3A effect marginal. Co-use should still be reviewed with a physician or pharmacist, particularly with high-dose vitamin D or polypharmacy.",
  "mechanism_fr": "La manidipine est un inhibiteur calcique dihydropyridine lipophile fortement métabolisé par le CYP3A4 intestinal et hépatique (premier passage stéréosélectif : le jus de pamplemousse augmente l'ASC des énantiomères (S) et (R) de 2,3 à 3,0 fois). La vitamine D active (calcitriol) active le récepteur nucléaire VDR et induit la transcription de CYP3A4 in vitro dans les entérocytes et hépatocytes, ce qui pourrait théoriquement abaisser l'exposition aux substrats CYP3A4. Cependant, aucune étude humaine ne teste directement la vitamine D3 avec la manidipine, et les études in vivo montrent un impact global marginal hors polymorphisme génétique spécifique du VDR. Sur le plan pharmacodynamique, aucun antagonisme direct par hypercalcémie n'est documenté aux apports recommandés.",
  "mechanism_en": "Manidipine is a lipophilic dihydropyridine calcium channel blocker extensively metabolized by intestinal and hepatic CYP3A4 (stereoselective first-pass extraction: grapefruit juice raises (S)- and (R)-manidipine AUC 2.3- to 3.0-fold). Active vitamin D (calcitriol) activates the nuclear vitamin D receptor (VDR) and induces CYP3A4 transcription in vitro in intestinal and hepatic cells, theoretically reducing exposure to CYP3A4 substrates. However, no human study directly tests vitamin D3 with manidipine, and in vivo phenotyping shows only a marginal overall influence on CYP3A activity outside a specific VDR promoter polymorphism. Pharmacodynamically, no direct hypercalcemia-mediated antagonism of dihydropyridines is documented at standard intakes.",
  "clinical_evidence_fr": "Aucune étude clinique n'évalue directement ce duo ; les deux seules entrées PubMed associant vitamine D3 et manidipine proviennent d'un criblage in vitro SARS-CoV-2 (PMID 34499689). Par extrapolation : avec l'atorvastatine (substrat CYP3A4), 800 UI/j de vitamine D ont réduit ses concentrations (Schwartz 2009), mais un phénotypage CYP3A in vivo (Suède/Corée) ne retrouve pas d'association globale significative avec la 25(OH)D3 (Nylén 2014). La revue de Robien (2013, 109 rapports) juge le niveau de preuve faible et lie l'hypercalcémie surtout aux thiazidiques associés au calcium et à la vitamine D. Côté tension, la méta-analyse de Beveridge (2015, 46 ECR, n = 4 541) exclut un effet antihypertenseur (PAS : 0,0 mmHg).",
  "clinical_evidence_en": "No clinical study directly evaluates this pair; the only two PubMed records citing both agents come from an in vitro SARS-CoV-2 screen (PMID 34499689). Indirectly: with atorvastatin (CYP3A4 substrate), vitamin D 800 IU/day lowered drug and active metabolite levels (Schwartz 2009), whereas an in vivo CYP3A phenotyping study (Sweden/Korea) found no significant overall association with 25(OH)D3 (Nylén 2014). Robien's review (2013, 109 reports) rates overall evidence low and links hypercalcemia chiefly to thiazide diuretics with calcium plus vitamin D. For blood pressure, Beveridge's IPD meta-analysis (2015, 46 RCTs, n = 4,541) found no antihypertensive effect (trial-level SBP 0.0 mmHg).",
  "guidance_fr": "Ne modifiez ni la manidipine ni une supplémentation en vitamine D3 sans l'avis de votre médecin ou pharmacien. La vitamine D3 ne remplace pas un traitement antihypertenseur. Signalez toute prise de vitamine D3 à votre prescripteur ou pharmacien, en particulier au-delà de la limite supérieure tolérable de sécurité fixée par l'EFSA pour l'adulte (100 µg/j, soit 4 000 UI/j, fondée sur le risque d'hypercalciurie persistante), en cas d'insuffisance rénale ou d'association fréquente avec un diurétique thiazidique. Si un traitement fortement dosé est instauré ou modifié, un suivi tensionnel et biologique (calcémie, 25(OH)D) peut être discuté avec l'équipe soignante.",
  "guidance_en": "Do not adjust manidipine or start/change vitamin D3 supplementation without consulting your physician or pharmacist. Vitamin D3 should not be used as an antihypertensive agent. Always report vitamin D3 intake to your prescriber or pharmacist, especially if approaching or exceeding the EFSA adult tolerable upper intake level (100 µg/day, i.e., 4,000 IU/day, set on persistent hypercalciuria), in chronic kidney disease, or when manidipine is co-prescribed with a thiazide diuretic. If high-dose vitamin D therapy is initiated or modified, discussing blood pressure monitoring and laboratory checks (serum calcium, 25(OH)D) with your clinician is reasonable.",
  "pmids": [
    "16669846",
    "22903070",
    "18754003",
    "24655660",
    "23307906",
    "25775274",
    "37560437",
    "34499689"
  ],
  "refs": [
    {
      "label": "Uno T et al. (2006) Br J Clin Pharmacol — Grapefruit juice & manidipine CYP3A4",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16669846/"
    },
    {
      "label": "Nylén H et al. (2014) Basic Clin Pharmacol Toxicol — 25(OH)D3 & in vivo CYP3A",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24655660/"
    },
    {
      "label": "Schwartz JB (2009) Clin Pharmacol Ther — Vitamin D & atorvastatin interaction",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Robien K et al. (2013) Nutr Clin Pract — Drug–vitamin D systematic review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Beveridge LA et al. (2015) JAMA Intern Med — Vitamin D & BP IPD meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "EFSA NDA Panel (2023) EFSA J — Vitamin D tolerable upper intake level (100 µg/d)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```