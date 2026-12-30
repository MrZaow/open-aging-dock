<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_low_dose_colchicine_0_5_mg | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**NEUTRAL (Severity 1/4)** — Human clinical pharmacology evidence shows **no established direct drug-drug interaction (DDI)** and **no proven clinical synergy** between OTC **Vitamin D3 (cholecalciferol)** and Rx **low-dose colchicine (0.5 mg/day)**. Evidence-based DDI guidance cautions against overstating unverified colchicine interactions (Hansten et al., 2023, PMID 36522578), as alert fatigue distracts from life-threatening CYP3A4/P-gp inhibitors.

### 1. Pharmacokinetic (PK) Evaluation
- **Colchicine substrate profile:** Narrow-therapeutic-index substrate of intestinal/hepatic **CYP3A4** and **P-glycoprotein (ABCB1/P-gp)** with partial renal excretion (PMID 29359661). Per FDA **LODOCO (0.5 mg)** labeling (2023), strong CYP3A4 inhibitors (clarithromycin, ketoconazole, itraconazole, ritonavir) and P-gp inhibitors (cyclosporine) are contraindicated due to fatal toxicity risk (pancytopenia, multiorgan failure, arrhythmias; PMID 36522578).
- **ABCB1/P-gp overlap:** Cholecalciferol and 25(OH)D3 undergo intestinal efflux via ABCB1 in Caco-2 cells, *Abcb1-/-* mice, and docking models; *ABCB1* rs17064 correlated with fasting 25(OH)D3 in 39 healthy men (PMID 30222077). No human PK study shows OTC vitamin D3 inhibits P-gp enough to alter colchicine exposure.
- **CYP3A4 overlap:** CYP3A4 mediates alternative oxidative inactivation of vitamin D metabolites, as shown by gain-of-function *CYP3A4* c.902T>C (p.I301T) causing vitamin D-dependent rickets type 3 with 10-fold higher 1,25(OH)2D oxidation in vitro (PMID 29461981). Theoretical CYP3A4/ABCB1 cross-talk has not produced clinically meaningful colchicine DDIs in humans.
- **GI absorption direction:** Colchicine causes dose-related diarrhea (5–10% in reviews, PMID 29359661; 10.2% vs 6.6% placebo, *P* < 0.001, in CLEAR SYNERGY, PMID 39555823), which could theoretically lower fat-soluble vitamin D3 absorption when persistent.

### 2. Clinical Evidence & Synergy Assessment
- **Direct pair data:** No RCT or formal human PK DDI trial has evaluated Vitamin D3 plus colchicine 0.5 mg.
- **Colchicine 0.5 mg/day CV trials (mixed):** **LoDoCo2** (*n* = 5,522, median 28.6 mo) reduced primary CV events (6.8% vs 9.6%; HR 0.69, 95% CI 0.57–0.83, *P* < 0.001; key secondary HR 0.72, 95% CI 0.57–0.92, *P* = 0.007), with numerically higher non-CV death (HR 1.51, 95% CI 0.99–2.31; PMID 32865380). **CLEAR SYNERGY** (*n* = 7,062 post-MI, median 3 yr) was neutral (9.1% vs 9.3%; HR 0.99, 95% CI 0.85–1.16, *P* = 0.93) despite CRP reduction (−1.28 mg/L, 95% CI −1.81 to −0.75; PMID 39555823).
- **Vitamin D3 CV trial (neutral):** **VITAL** (*n* = 25,871, 2,000 IU/day, median 5.3 yr) showed no reduction in major CV events (HR 0.97, 95% CI 0.85–1.12, *P* = 0.69) or invasive cancer (HR 0.96, 95% CI 0.88–1.06, *P* = 0.47), with no excess hypercalcemia (PMID 30415629).
- **Observational link:** In 44 pediatric FMF patients vs 39 controls, 25(OH)D was lower (12.9 ± 3.6 vs 16.3 ± 5.5 ng/mL, *P* = 0.001), correlating inversely with cumulative colchicine dose (*r*² = 0.194, *P* = 0.001; PMID 24410734). Confounding (inflammation, higher FMF doses, lifestyle) precludes proving causation at 0.5 mg/day.

### 3. Physician/Pharmacist Discussion Framing
All Rx decisions require **physician or pharmacist discussion only** (never personal dosing advice).
- **Real colchicine precautions:** Contraindicated in CrCl < 15 mL/min, severe hepatic impairment, or with strong CYP3A4/P-gp inhibitors; review moderate inhibitors (including grapefruit) and myotoxic drugs.
- **Vitamin D3 precautions:** Avoid unmonitored high doses (hypercalcemia/renal risk indirectly affects renally cleared colchicine). Ask clinicians about serum 25(OH)D testing if persistent diarrhea develops.
- **Red-flag symptoms:** Seek urgent care for severe GI upset, muscle weakness/pain, fever, or unusual bleeding/bruising.

### Verification
PMIDs `36522578`, `29359661`, `30222077`, `29461981`, `32865380`, `39555823`, `30415629`, and `24410734` were verified live via NCBI PubMed; the FDA LODOCO 2023 label PDF returned HTTP 200 OK.

```json
{
  "id": "vitamin_d3_plus_low_dose_colchicine_0_5_mg",
  "pair_a": "Vitamin D3",
  "pair_b": "Low-Dose Colchicine (0.5 mg)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Colchicine à faible dose (0,5 mg)",
  "name_en": "Vitamin D3 + Low-Dose Colchicine (0.5 mg)",
  "subtitle_fr": "Aucune interaction clinique directe établie ni synergie prouvée ; chevauchement mécanistique CYP3A4/P-gp sans alerte validée chez l'humain.",
  "subtitle_en": "No established direct clinical interaction or proven synergy; mechanistic CYP3A4/P-gp overlap without validated human toxicity signal.",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction médicamenteuse cliniquement significative ni synergie cardiovasculaire prouvée n'est documentée entre la vitamine D3 (cholécalciférol) et la colchicine à faible dose (0,5 mg/jour) chez l'humain. Les références réglementaires (notice FDA Lodoco 2023) ne classent pas le cholécalciférol parmi les inhibiteurs du CYP3A4 ou de la P-gp contre-indiqués. Le chevauchement théorique sur CYP3A4 et ABCB1/P-gp reste préclinique ou observationnel, sans preuve de toxicité accrue aux apports courants. La colchicine demeurant un médicament d'ordonnance à marge thérapeutique étroite, toute association doit être validée avec le médecin ou le pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant drug-drug interaction and no proven cardiovascular synergy are established between vitamin D3 (cholecalciferol) and low-dose colchicine (0.5 mg/day) in humans. Regulatory labeling (FDA Lodoco 2023) does not list cholecalciferol among contraindicated CYP3A4 or P-gp inhibitors. Theoretical overlap at CYP3A4 and ABCB1/P-gp remains mechanistic or preclinical, with no demonstrated signal of excess colchicine toxicity at standard OTC vitamin D3 intakes. Because colchicine is a narrow-therapeutic-index prescription drug, any concurrent use should still be reviewed with a physician or pharmacist.",
  "mechanism_fr": "La colchicine est un substrat du CYP3A4 et du transporteur d'efflux P-glycoprotéine (ABCB1/P-gp), avec élimination rénale partielle ; sa toxicité grave survient surtout avec des inhibiteurs puissants de ces voies (PMID 29359661 ; 36522578). Le cholécalciférol et la 25(OH)D3 partagent ces deux carrefours de façon modeste : l'ABCB1 régule leur efflux intestinal chez la souris Abcb1-/-, en modèles cellulaires et dans une cohorte humaine (n = 39, variant rs17064 ; PMID 30222077), tandis que le CYP3A4 participe au catabolisme oxydatif des métabolites actifs de la vitamine D (PMID 29461981). Toutefois, aucune inhibition clinique de la clairance de la colchicine par la vitamine D3 n'est démontrée. En sens inverse, une diarrhée induite par la colchicine peut théoriquement réduire l'absorption intestinale des vitamines liposolubles.",
  "mechanism_en": "Colchicine is a substrate of CYP3A4 and the P-glycoprotein (ABCB1/P-gp) efflux transporter with partial renal clearance; life-threatening toxicity arises mainly with strong inhibitors of these pathways (PMID 29359661; 36522578). Cholecalciferol and 25(OH)D3 share both molecular pathways modestly: ABCB1 mediates intestinal efflux of vitamin D in Caco-2 cells, Abcb1-/- mice, and a small human cohort (n = 39, rs17064 SNP; PMID 30222077), while CYP3A4 contributes to oxidative inactivation of vitamin D metabolites (PMID 29461981). However, no clinically relevant inhibition of colchicine clearance by vitamin D3 has been demonstrated. Conversely, colchicine-related diarrhea could theoretically impair intestinal absorption of fat-soluble vitamins such as vitamin D3.",
  "clinical_evidence_fr": "Aucun essai randomisé ni étude pharmacocinétique humaine n'a évalué directement vitamine D3 + colchicine 0,5 mg. Séparément, les données cardiovasculaires de la colchicine 0,5 mg/j divergent : bénéfice dans LoDoCo2 (n = 5 522, HR 0,69 ; IC 95 % 0,57–0,83 ; p < 0,001 ; PMID 32865380), mais résultat neutre post-infarctus dans CLEAR SYNERGY (n = 7 062, HR 0,99 ; IC 95 % 0,85–1,16 ; p = 0,93 ; diarrhée 10,2 % vs 6,6 %, PMID 39555823). Dans VITAL (n = 25 871), la vitamine D3 (2 000 UI/j) était neutre sur le critère cardiovasculaire majeur (HR 0,97 ; IC 95 % 0,85–1,12 ; p = 0,69 ; PMID 30415629). Dans une étude pédiatrique (FMF, n = 44), la dose cumulée de colchicine corrélait inversement à la 25(OH)D (r² = 0,194 ; p = 0,001 ; PMID 24410734), sans preuve de causalité à 0,5 mg.",
  "clinical_evidence_en": "No randomized controlled trial or formal human pharmacokinetic study has evaluated vitamin D3 combined with colchicine 0.5 mg. Individually, cardiovascular outcomes with colchicine 0.5 mg/day are mixed: reduced major events in LoDoCo2 (n = 5,522, HR 0.69; 95% CI 0.57–0.83; p < 0.001; PMID 32865380), versus neutral post-MI findings in CLEAR SYNERGY (n = 7,062, HR 0.99; 95% CI 0.85–1.16; p = 0.93; diarrhea 10.2% vs 6.6%, p < 0.001; PMID 39555823). In VITAL (n = 25,871), vitamin D3 (2,000 IU/day) was neutral for major cardiovascular events (HR 0.97; 95% CI 0.85–1.12; p = 0.69; PMID 30415629). In pediatric familial Mediterranean fever (n = 44), cumulative colchicine dose inversely correlated with serum 25(OH)D (r² = 0.194; p = 0.001; PMID 24410734), but observational findings at higher doses do not prove causation at 0.5 mg.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien indispensable avant toute prise conjointe (aucun conseil posologique individuel). La colchicine 0,5 mg est un médicament d'ordonnance contre-indiqué en cas d'insuffisance rénale terminale (ClCr < 15 mL/min), d'insuffisance hépatique sévère ou d'association aux inhibiteurs puissants du CYP3A4 (clarithromycine, kétoconazole, itraconazole, ritonavir) ou de la P-gp (cyclosporine). Signalez toute prise de vitamine D3 au prescripteur, évitez les fortes doses non encadrées exposant à une hypercalcémie ou un risque rénal, et discutez d'un contrôle biologique de la 25(OH)D en cas de diarrhée persistante. Ne modifiez jamais la colchicine sans avis médical et consultez sans délai devant des symptômes d'alerte (troubles digestifs sévères, faiblesse musculaire, fièvre ou saignements).",
  "guidance_en": "Discuss any concurrent use with a physician or pharmacist before starting (no personal dosing advice). Low-dose colchicine (0.5 mg) is a prescription drug contraindicated in renal failure (CrCl < 15 mL/min), severe hepatic impairment, or alongside strong CYP3A4 inhibitors (clarithromycin, ketoconazole, itraconazole, ritonavir) or P-gp inhibitors (cyclosporine). Disclose all vitamin D3 supplements to your prescriber, avoid unmonitored high doses that raise hypercalcemia and renal risk, and ask whether periodic 25(OH)D monitoring is warranted if persistent diarrhea occurs. Never adjust colchicine without medical supervision, and seek prompt care for red-flag symptoms (severe GI upset, muscle weakness, fever, or unusual bleeding).",
  "pmids": [
    "36522578",
    "29359661",
    "30222077",
    "29461981",
    "32865380",
    "39555823",
    "30415629",
    "24410734"
  ],
  "refs": [
    {
      "label": "FDA Prescribing Information — LODOCO (colchicine) 0.5 mg tablets (2023)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2023/215727s000lbl.pdf"
    },
    {
      "label": "Hansten et al. (2023) Drug Safety — Colchicine DDI Errors & Management",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36522578/"
    },
    {
      "label": "Margier et al. (2019) FASEB J — ABCB1 (P-gp) and Vitamin D Efflux",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30222077/"
    },
    {
      "label": "Roizen et al. (2018) J Clin Invest — CYP3A4 & Vitamin D Catabolism",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29461981/"
    },
    {
      "label": "Nidorf et al. (2020) NEJM — LoDoCo2 Trial (Colchicine 0.5 mg)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32865380/"
    },
    {
      "label": "Manson et al. (2019) NEJM — VITAL Trial (Vitamin D3 2000 IU)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415629/"
    }
  ]
}
```