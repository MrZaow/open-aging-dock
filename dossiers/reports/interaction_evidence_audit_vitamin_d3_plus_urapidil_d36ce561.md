<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_urapidil | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Pharmacological Audit: Vitamin D3 (Cholecalciferol) + Urapidil

**Classification:** `NEUTRAL` (Severity: `1/4` — no established clinically significant interaction in humans)  
**Scope:** OTC micronutrient × Prescription antihypertensive (discussion with physician/pharmacist required)

### 1. Direct Evidence Search
Targeted PubMed and EuropePMC searches returned **zero direct human clinical trials, pharmacokinetic studies, or case reports** evaluating co-administration of vitamin D3 (cholecalciferol) with urapidil. Consequently, risk assessment relies on mechanistic pharmacokinetic (PK) and pharmacodynamic (PD) profiling plus class-level human clinical evidence.

### 2. Pharmacokinetics & Metabolic Pathways
- **Urapidil** (PMID 3042359, 2693046): Phenylpiperazine-substituted uracil derivative with ~78% oral bioavailability (range 72–84%), plasma clearance of 12 L/h, renal clearance of 1.8 L/h, and terminal elimination half-life of ~3 h (slow-release capsules peak at 4–6 h). Seventeen percent is excreted unchanged in urine within 24 h; the remainder undergoes **extensive hepatic metabolism** to parahydroxylated (34% in urine), N-demethylated (4%), and O-demethylated (3%) metabolites, with non-saturable elimination at usual clinical doses.
- **Vitamin D3 / Cholecalciferol** (PMID 23564710, 22205755): Converted sequentially by cytochrome P450 sterol hydroxylases — 25-hydroxylation (CYP2R1, CYP27A1), 1α-hydroxylation (CYP27B1) to hormonally active 1,25(OH)2D3, and catabolism predominantly via CYP24A1. An inducible hepatic **CYP3A4-dependent 4β-hydroxylation** pathway also clears 25(OH)D3 in humans (PMID 22205755).
- **VDR-mediated enzyme regulation** (PMID 11991950): In primary human hepatocytes *in vitro*, active 1,25(OH)2D3 binds VDR to transactivate CYP3A4 (and to a lesser extent CYP2B6 and CYP2C9) promoters. Whether standard OTC cholecalciferol meaningfully induces hepatic metabolism of urapidil *in vivo* has **not been demonstrated**; at routine nutritional supplementation intakes, clinically relevant PK alteration of urapidil is unlikely based on current evidence.

### 3. Pharmacodynamics & Clinical Outcomes
- **Urapidil** lowers arterial pressure via selective **postsynaptic α1-adrenoceptor blockade** combined with high affinity for **central 5-HT1A binding sites** mediating reduced sympathetic outflow (plus minor β1 blockade), achieving blood-pressure reduction with little effect on heart rate (PMID 2832770, 2693046, 3042359). Typical mild/transient adverse effects include dizziness, nausea, headache, fatigue, and palpitations.
- **Vitamin D3 blood-pressure synergy is not clinically established:**
  - *JAMA Intern Med* 2015 individual-patient-data meta-analysis (46 RCTs, n = 4,541; IPD: 27 RCTs, n = 3,092; PMID 25775274): trial-level SBP effect `0.0 mm Hg` (95% CI −0.8 to 0.8; P = 0.97), DBP `−0.1 mm Hg` (−0.6 to 0.5; P = 0.84); IPD SBP `−0.5 mm Hg` (−1.3 to 0.4; P = 0.27), DBP `0.2 mm Hg` (−0.3 to 0.7; P = 0.38). Authors concluded vitamin D is ineffective as an antihypertensive agent.
  - *Clin Ther* 2023 umbrella meta-analysis (21 meta-analyses; PMID 37612170): statistically significant but clinically negligible WMD reductions of `−0.69 mm Hg` SBP (95% CI −1.35 to −0.04) and `−0.66 mm Hg` DBP (−1.05 to −0.27), while standardized mean differences (SMDs) were non-significant (`−0.05` SBP, `−0.04` DBP).
- **Additive hypotension / adverse events:** No clinical signal suggests vitamin D3 amplifies α1-blocker orthostatic dizziness or alters urapidil's renal/metabolic profile (urapidil does not impair renal function or lipid/glucose metabolism; PMID 2693046). Excessive vitamin D intake causing hypercalcemia represents a general safety hazard independent of urapidil.

### 4. Practical Clinical Framing (Physician/Pharmacist Discussion)
Because urapidil is a prescription antihypertensive used for essential hypertension or hypertensive emergencies and undergoes extensive hepatic clearance, patients should discuss any OTC vitamin D3 supplement, high-dose regimen, or active vitamin D analogue with their **prescribing physician or pharmacist** — particularly in the context of hepatic or renal impairment, hypercalcemia risk, polymedication, or new dizziness/orthostatic symptoms. Do not alter urapidil therapy based on vitamin D supplementation status.

```json
{
  "id": "vitamin_d3_plus_urapidil",
  "pair_a": "Vitamin D3",
  "pair_b": "Urapidil",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Urapidil",
  "name_en": "Vitamin D3 + Urapidil",
  "subtitle_fr": "Aucune interaction clinique documentée ; pas de synergie tensionnelle prouvée, avis médical requis pour l’urapidil.",
  "subtitle_en": "No documented clinical interaction; no proven blood-pressure synergy; discuss supplementation with a prescriber.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune étude clinique humaine ni cas rapporté ne documente d’interaction entre la vitamine D3 (cholécalciférol) en vente libre et l’urapidil. Les méta-analyses d’essais randomisés n’indiquent pas de baisse tensionnelle cliniquement significative attribuable à la vitamine D seule. Toute supplémentation reste toutefois à valider avec un médecin ou un pharmacien dans le cadre d’un traitement antihypertenseur sur ordonnance.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no human clinical studies or case reports document an interaction between over-the-counter vitamin D3 (cholecalciferol) and prescription urapidil. Meta-analyses of randomized trials show no clinically meaningful blood-pressure-lowering synergy from vitamin D supplementation. Because urapidil is a prescription antihypertensive, patients should still review any supplement use with their physician or pharmacist.",
  "mechanism_fr": "L’urapidil agit par blocage postsynaptique des récepteurs α1-adrénergiques et agonisme central 5-HT1A, réduisant le tonus sympathique ; il subit une métabolisation hépatique importante (dérivés parahydroxylé, N- et O-déméthylés), avec 17 % excrétés sous forme inchangée (demi-vie ~3 h). La vitamine D3 est activée et catabolisée par des cytochromes spécialisés (CYP2R1, CYP27A1, CYP27B1, CYP24A1) et une voie catabolique 4β-hydroxylase dépendante du CYP3A4. In vitro sur hépatocytes humains primaires, le métabolite actif 1,25(OH)2D3 induit la transcription de CYP3A4 (et moindrement CYP2B6/CYP2C9) via le VDR. Aucun effet pharmacocinétique pertinent in vivo entre le cholécalciférol usuel et l’urapidil n’a toutefois été démontré, et aucun chevauchement pharmacodynamique direct n’est établi.",
  "mechanism_en": "Urapidil lowers blood pressure via postsynaptic α1-adrenoceptor blockade and central 5-HT1A agonism that reduces sympathetic outflow; it undergoes extensive hepatic metabolism (parahydroxylated, N- and O-demethylated metabolites), with 17% excreted unchanged (~3 h terminal half-life). Vitamin D3 is activated and cleared by dedicated sterol hydroxylases (CYP2R1, CYP27A1, CYP27B1, CYP24A1) plus an inducible CYP3A4-dependent 4β-hydroxylation pathway. In vitro in primary human hepatocytes, active 1,25(OH)2D3 transactivates CYP3A4 (and to a lesser extent CYP2B6/CYP2C9) via VDR. However, no clinically significant in vivo pharmacokinetic effect of routine cholecalciferol on urapidil—and no direct pharmacodynamic overlap—has been established.",
  "clinical_evidence_fr": "Aucun essai clinique ni rapport de cas humain n’a évalué directement l’association vitamine D3 + urapidil. Sur le plan tensionnel, la méta-analyse sur données individuelles JAMA Intern Med 2015 (46 essais randomisés, n = 4 541 ; 27 essais individuels, n = 3 092) n’a observé aucun effet significatif (PAS : 0,0 mm Hg ; IC 95 % −0,8 à 0,8 ; PAD : −0,1 mm Hg). La méta-analyse parapluie Clin Ther 2023 (21 méta-analyses) rapporte des variations inférieures au mm Hg (−0,69 mm Hg PAS ; −0,66 mm Hg PAD en WMD) et non significatives en SMD (−0,05 et −0,04). Les données pharmacocinétiques proviennent d’études de classe et in vitro, confirmant l’absence de signal de synergie ou d’interaction clinique documentée.",
  "clinical_evidence_en": "No human clinical trial or case report has directly evaluated vitamin D3 plus urapidil. For blood pressure, the 2015 JAMA Intern Med individual-patient-data meta-analysis (46 RCTs, n = 4,541; IPD: 27 RCTs, n = 3,092) found no significant effect (trial-level SBP 0.0 mm Hg, 95% CI −0.8 to 0.8; DBP −0.1 mm Hg). A 2023 Clin Ther umbrella meta-analysis (21 meta-analyses) found sub-millimeter WMD shifts (SBP −0.69 mm Hg; DBP −0.66 mm Hg) and non-significant SMDs (−0.05 and −0.04). Pharmacokinetic considerations rely solely on class-level and in vitro hepatocyte studies; overall evidence shows no proven synergy or documented clinical interaction.",
  "guidance_fr": "L’urapidil étant un antihypertenseur soumis à prescription médicale, toute introduction ou modification de vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien — jamais sur la base d’un auto-ajustement. Cette prudence est particulièrement pertinente en cas de fortes doses, d’analogue actif de la vitamine D, d’insuffisance hépatique ou rénale, de risque d’hypercalcémie ou de polymédication. Ne modifiez pas votre traitement par urapidil en fonction de la supplémentation, et signalez tout vertige, malaise orthostatique ou symptôme inhabituel à un professionnel de santé.",
  "guidance_en": "Because urapidil is a prescription antihypertensive, discuss starting or changing any vitamin D3 supplement—especially high-dose regimens or active vitamin D analogues—with the prescribing physician or pharmacist rather than self-adjusting therapy. Extra review is warranted in patients with hepatic or renal impairment, hypercalcemia risk, or polypharmacy. Do not substitute vitamin D3 for urapidil or modify antihypertensive treatment on your own, and report any dizziness, orthostatic lightheadedness, or unexpected symptoms to a healthcare professional.",
  "pmids": [
    "3042359",
    "2693046",
    "2832770",
    "23564710",
    "11991950",
    "22205755",
    "25775274",
    "37612170"
  ],
  "refs": [
    {
      "label": "PubMed 3042359 — Human pharmacology of urapidil (Drugs, 1988)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3042359/"
    },
    {
      "label": "PubMed 2693046 — Urapidil PK/PD and hypertension review (Drugs, 1989)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2693046/"
    },
    {
      "label": "PubMed 2832770 — Urapidil 5-HT1A and alpha-1 binding (1987)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2832770/"
    },
    {
      "label": "PubMed 11991950 — VDR regulation of CYP3A4/2B6/2C9 in human hepatocytes (2002)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11991950/"
    },
    {
      "label": "PubMed 25775274 — Vitamin D and blood pressure IPD meta-analysis (JAMA Intern Med, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "PubMed 37612170 — Vitamin D and blood pressure umbrella meta-analysis (Clin Ther, 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37612170/"
    }
  ]
}
```