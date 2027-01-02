<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_bunazosin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Vitamin D3 (OTC) + Bunazosin (Rx)

## 1. Verdict & Classification
- **Classification:** `NEUTRAL` — **Severity:** `1 / 4` (mild/benign; no documented clinical drug–drug interaction)
- **Direct pair literature:** A live PubMed search combining vitamin D / cholecalciferol / calcitriol with bunazosin returned **0 results**. No human pharmacokinetic (PK), pharmacodynamic (PD), or clinical interaction study directly evaluates this pair.

## 2. Agent Profiles & Route Distinction
- **Bunazosin (Rx):** Quinazoline-derived selective α1-adrenergic receptor antagonist (CAS 52712-76-2), used in two clinically distinct formulations:
  1. **Oral antihypertensive** (extended-release bunazosin retard, 3–18 mg/day), lowering peripheral vascular resistance without reflex tachycardia (PMID 8929232).
  2. **Topical ophthalmic 0.01% solution** for glaucoma/ocular hypertension, improving uveoscleral outflow and ocular blood velocity without significantly altering systemic blood pressure or heart rate in healthy humans (PMID 15867947).
- **Vitamin D3 (cholecalciferol, OTC):** Fat-soluble secosteroid precursor hydroxylated via hepatic CYP2R1 to 25(OH)D and renal CYP27B1 to active 1,25(OH)2D3, acting via the vitamin D receptor (VDR).

## 3. Pharmacokinetic Assessment (CYP / UGT / Clearance)
- **Bunazosin disposition:** Predominantly hepatically cleared with low unchanged urinary excretion (~10% in review, PMID 8929232; <1.1% cumulative urinary excretion after 6 mg sustained-release dosing, PMID 7848330). Preclinical/metabolic fate work for bunazosin (`DDQ`, PMID 7157838) reports biliary/fecal elimination with O-demethylation and O-/N-glucuronidation. Biopsy-confirmed cirrhosis and impaired renal function substantially increase oral bunazosin AUC (~1.6-fold and ~3.1-fold vs controls, P < 0.05; PMID 7908631), correlating with blood pressure response.
- **VDR → CYP3A4 axis:** Active 1,25(OH)2D3 activates VDR/RXRα heterodimers sharing response elements with PXR and can upregulate intestinal and hepatic CYP3A4 transcription (reviews: PMID 31867158, PMID 22903070).
- **Human probe-drug proof of concept:**
  - In atorvastatin-treated patients (n=16; 800 IU/day vitamin D for 6 weeks), parent atorvastatin and active metabolite concentrations declined significantly, while LDL and total cholesterol paradoxically fell further (PMID 18754003).
  - In a two-phase oral midazolam PK study (2 mg probe CYP3A4 substrate; PMID 35678297), cholecalciferol repletion increased midazolam clearance in all healthy controls (median +10.5 L/h, n=5), whereas **no PK change** occurred in CKD patients (n=14).
- **Net PK relevance for bunazosin:** Because no human recombinant CYP phenotyping establishes CYP3A4 as bunazosin's dominant clearance pathway (and ophthalmic systemic exposure is minimal), VDR-mediated CYP3A4 induction represents only an **unconfirmed theoretical signal**, not a clinically established interaction. No absorption, chelation, or UGT inhibition conflict is identified.

## 4. Pharmacodynamic Assessment (BP, Orthostasis, Safety)
- **Resting blood pressure (no synergy):** An individual-patient-data meta-analysis (46 RCTs, n=4,541; IPD from 27 trials, n=3,092; PMID 25775274) demonstrated no blood pressure-lowering effect of vitamin D supplementation on SBP (0.0 mm Hg; 95% CI -0.8 to 0.8) or DBP (-0.1 mm Hg; 95% CI -0.6 to 0.5). Vitamin D3 neither synergizes with nor meaningfully antagonizes bunazosin's antihypertensive action.
- **Orthostatic hypotension:** Oral bunazosin increases first-dose orthostatic pre-collapses on provocative testing versus nitrendipine, though steady-state daily-life orthostatic dysregulation is low (0.8%; n=358, PMID 9140791). While an observational meta-analysis linked vitamin D deficiency to higher orthostatic hypotension odds in older adults (OR 1.36; non-significant among antihypertensive users, OR 1.40, 95% CI 0.61–3.18; PMID 34628636), the randomized **STURDY trial** (n=688, age ≥70 years; PMID 34537827) confirmed that higher-dose vitamin D3 (1,000–4,000 IU/day vs 200 IU/day) did not alter seated/standing BP or reduce orthostatic hypotension risk or symptoms.
- **Other systemic risks:** No bleeding, serotonergic, or direct potassium/renal interaction is documented. Excess vitamin D3 megadosing can independently induce hypercalcemia regardless of bunazosin therapy.

## 5. Physician & Pharmacist Discussion Points
- Clarify route (oral antihypertensive vs 0.01% ophthalmic drops) and hepatic/renal status (cirrhosis or CKD markedly raise oral bunazosin exposure).
- Routine blood pressure and first-dose orthostatic symptom monitoring reflect oral bunazosin itself; discuss baseline 25(OH)D testing and avoid megadose vitamin D3 regimens without physician or pharmacist oversight.
- Never initiate, discontinue, or adjust prescription bunazosin based on supplement changes without medical supervision.

```json
{
  "id": "vitamin_d3_plus_bunazosin",
  "pair_a": "Vitamin D3",
  "pair_b": "Bunazosin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Bunazosine",
  "name_en": "Vitamin D3 + Bunazosin",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; signal théorique CYP3A4 non confirmé",
  "subtitle_en": "No direct clinical interaction documented; unconfirmed theoretical CYP3A4 signal",
  "verdict_fr": "Aucune interaction médicamenteuse cliniquement établie n'est recensée entre la vitamine D3 (cholécalciférol, en vente libre) et la bunazosine (antagoniste alpha-1 adrénergique sur ordonnance), avec zéro étude directe identifiée sur PubMed. Les essais randomisés ne montrent pas d'effet hypotenseur synergique ni de réduction de l'hypotension orthostatique sous vitamine D3. Un signal pharmacocinétique théorique via l'induction du CYP3A4 médiée par le récepteur VDR reste non démontré pour la bunazosine et négligeable par voie ophtalmique. Cette association est jugée globalement neutre à dose nutritionnelle, tout ajustement ou suivi relevant du médecin ou du pharmacien.",
  "verdict_en": "No clinically established drug interaction is documented between over-the-counter vitamin D3 (cholecalciferol) and prescription bunazosin (a selective alpha-1 adrenergic antagonist), with zero direct pair studies indexed in PubMed. Randomized trials show no synergistic blood pressure-lowering effect and no reduction in orthostatic hypotension from vitamin D3 supplementation. A theoretical pharmacokinetic signal via vitamin D receptor (VDR)-mediated CYP3A4 induction remains unconfirmed for bunazosin itself and negligible for ophthalmic eye drops. Overall compatibility is rated neutral at standard nutritional doses, with any Rx management reserved for physician or pharmacist discussion.",
  "mechanism_fr": "La bunazosine (quinazoline) bloque sélectivement les récepteurs alpha-1, induisant une vasodilatation artérielle (voie orale) ou une hausse du drainage uvéoscléral (collyre 0,01 %). Elle subit surtout une clairance hépatique (faible excrétion urinaire inchangée : ~10 % en revue, <1,1 % pour la forme retard ; déméthylation et glucuronoconjugaison prédominantes chez l'animal avec élimination biliaire/fécale), sans phénotypage CYP3A4 humain quantifié. La vitamine D3 active le récepteur nucléaire VDR, capable d'induire la transcription du CYP3A4 et d'accélérer la clairance de substrats sondes (atorvastatine, midazolam). Faute de fraction CYP3A4 établie pour la bunazosine, ce lien reste hypothétique. Aucune chélation ni interaction hémorragique, sérotoninergique ou électrolytique n'est connue aux doses usuelles.",
  "mechanism_en": "Bunazosin (a quinazoline derivative) selectively blocks alpha-1 adrenoceptors, lowering systemic vascular resistance (oral form) or increasing uveoscleral outflow (0.01% ophthalmic drops). It undergoes predominantly hepatic clearance (low unchanged urinary excretion: ~10% in review, <1.1% with sustained release; animal studies show O-demethylation and O-/N-glucuronidation with biliary/fecal elimination), while human CYP3A4 contribution remains unquantified. Active vitamin D3 binds VDR, which can upregulate intestinal and hepatic CYP3A4 transcription and modestly accelerate clearance of probe substrates such as atorvastatin and midazolam. Because bunazosin's CYP3A4 dependence is unproven, this link remains theoretical. No chelation, bleeding, serotonergic, or direct electrolyte mechanism is known at standard doses.",
  "clinical_evidence_fr": "Aucun essai ni cas clinique direct n'associe vitamine D et bunazosine sur PubMed (0 résultat). Pour la bunazosine orale, une revue pharmacocinétique (PMID 8929232) et une étude clinique (PMID 7908631) montrent une ASC nettement accrue en cas de cirrhose (~1,6×) ou d'insuffisance rénale (~3,1×) ; un essai randomisé (n=358, PMID 9140791) relève une sensibilité orthostatique initiale en test provocateur mais rare au quotidien (0,8 %). Le collyre ne modifie pas significativement la tension ni le pouls (PMID 15867947). Pour la vitamine D, une méta-analyse sur données individuelles (46 essais, n=4 541, PMID 25775274) conclut à un effet nul sur la PA (PAS 0,0 ; PAD -0,1 mm Hg), et l'essai STURDY (n=688, PMID 34537827) ne réduit pas l'hypotension orthostatique. Des études PK limitées notent une baisse d'atorvastatine (PMID 18754003) et une clairance accrue du midazolam chez des témoins sains (n=5, PMID 35678297), absente en MRC (n=14).",
  "clinical_evidence_en": "No direct clinical study or case report pairs vitamin D with bunazosin in PubMed (0 hits). For oral bunazosin, a PK review (PMID 8929232) and an organ-impairment study (PMID 7908631) report markedly elevated AUC in cirrhosis (~1.6-fold) and renal impairment (~3.1-fold); an RCT (n=358, PMID 9140791) saw first-dose provocative orthostatic events but low daily-life incidence (0.8%). Ophthalmic bunazosin does not significantly alter systemic BP or heart rate (PMID 15867947). For vitamin D, an IPD meta-analysis (46 RCTs, n=4,541; PMID 25775274) found null BP effects (SBP 0.0; DBP -0.1 mm Hg), and the STURDY RCT (n=688; PMID 34537827) showed no reduction in orthostatic hypotension. Small PK studies report lower atorvastatin exposure (PMID 18754003) and higher oral midazolam clearance in healthy controls (n=5; PMID 35678297), but not in CKD (n=14).",
  "guidance_fr": "Aucun espacement ni contre-indication spécifique ne ressort des données cliniques actuelles entre la vitamine D3 en vente libre et la bunazosine, qu'elle soit orale ou en collyre. Cependant, toute initiation ou modification de dose de vitamine D3 chez un patient traité par bunazosine (en particulier par voie orale, ou en cas d'insuffisance hépatique, d'insuffisance rénale ou de polymédication) doit être discutée avec le médecin prescripteur ou le pharmacien. Ceux-ci peuvent évaluer la pertinence d'un dosage de 25(OH)D, rappeler la surveillance habituelle de la tension artérielle et de l'hypotension orthostatique lors de la mise en route ou d'une adaptation de l'alpha-bloquant, et prévenir un surdosage vitaminique exposant à une hypercalcémie sans rapport avec la bunazosine. Ne jamais modifier le traitement prescrit sans avis médical.",
  "guidance_en": "Current clinical data do not indicate a need for dose separation or avoidance when combining standard over-the-counter vitamin D3 with oral or ophthalmic bunazosin. Nevertheless, because bunazosin is a prescription agent, starting or changing vitamin D3 supplementation—particularly with oral bunazosin, hepatic cirrhosis, renal impairment, or polypharmacy—should be discussed with the prescribing physician or pharmacist. They can advise on checking baseline 25(OH)D status, maintaining routine blood pressure and orthostatic symptom monitoring typical of alpha-1 blocker therapy, and avoiding excessive vitamin D megadoses that carry hypercalcemia risks independent of bunazosin. Never start, stop, or adjust prescription bunazosin doses without medical supervision.",
  "pmids": [
    "8929232",
    "7908631",
    "9140791",
    "15867947",
    "25775274",
    "34537827",
    "35678297",
    "18754003"
  ],
  "refs": [
    {
      "label": "Weidinger G (1995) — Bunazosin PK/PD & hypertension review (Arzneimittelforschung)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8929232/"
    },
    {
      "label": "Langenfeld MR et al. (1996) — Bunazosin vs nitrendipine orthostatic RCT (J Hum Hypertens)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9140791/"
    },
    {
      "label": "Hara H et al. (2005) — Ophthalmic bunazosin & systemic safety (Cardiovasc Drug Rev)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15867947/"
    },
    {
      "label": "Beveridge LA et al. (2015) — Vitamin D & blood pressure IPD meta-analysis (JAMA Intern Med)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "Juraschek SP et al. (2022) — STURDY trial: Vitamin D3 & orthostatic hypotension (Am J Hypertens)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34537827/"
    },
    {
      "label": "Tuey SM et al. (2022) — Cholecalciferol & oral midazolam CYP3A4 PK (J Clin Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    }
  ]
}
```