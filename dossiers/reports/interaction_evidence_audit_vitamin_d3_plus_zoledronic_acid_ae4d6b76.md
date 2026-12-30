<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_zoledronic_acid | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Synthesis — Vitamin D3 + Zoledronic Acid (OTC×Rx)

- **Classification**: `SYNERGY` | **Severity**: `2 / 4` (moderate, clinically meaningful co-therapy synergy; baseline labs and hypercalcemia exception required)
- **Bottom Line**: Vitamin D3 (cholecalciferol) is standard co-therapy with IV zoledronic acid (Reclast/Aclasta 5 mg; Zometa 4 mg) in osteoporosis, Paget's disease, and normocalcemic bone metastases. Adequate vitamin D helps prevent post-infusion hypocalcemia, supports mineralization, and is associated with lower first-infusion acute-phase response (APR) rates.

## 1. Pharmacokinetics (PK)
- **No GI Chelation**: IV administration bypasses oral absorption conflicts seen with oral bisphosphonates.
- **No CYP450 / Metabolic Interaction**: Per FDA Reclast prescribing information, zoledronic acid does not inhibit human CYP450 enzymes in vitro, undergoes no in vivo biotransformation, and is excreted unchanged renally or bound to bone (<3% fecal), avoiding conflict with hepatic 25-hydroxylation or renal 1α-hydroxylation of vitamin D3.

## 2. Pharmacodynamic Mechanism
- **Hypocalcemia Protection**: Potent osteoclast inhibition sharply lowers calcium efflux from bone. Vitamin D3 deficiency impairs intestinal calcium absorption and compensatory PTH buffering, exposing patients to symptomatic or severe hypocalcemia (Reid IR, *Bone* 2020; PMID 32353565).
- **APR Modulation**: First-infusion flu-like APR affects 30–40% of patients (PMID 32353565). Vitamin D modulates γδ T-cell proliferation and cytokine release triggered by nitrogen-containing bisphosphonates in vitro (Bertoldo F et al., *J Bone Miner Res* 2010; PMID 20200999).

## 3. Human Clinical Evidence
- **HORIZON-RFT RCT** (Lyles KW et al., *N Engl J Med* 2007; n=2,127; PMID 17878149): All hip-fracture patients received supplemental vitamin D and calcium with annual 5 mg IV zoledronic acid; new clinical fractures fell 35% (8.6% vs 13.9%, P=0.001) and all-cause mortality dropped 28% (9.6% vs 13.3%, P=0.01).
- **HORIZON-PFT RCT** (Black DM et al., *N Engl J Med* 2007; n=7,765; PMID 17476007): 3-year annual 5 mg IV zoledronic acid cut morphometric vertebral fractures by 70% and hip fractures by 41%.
- **APR & 25(OH)D Observational Cohorts**:
  - **Lu K et al.** (*Front Endocrinol* 2022; n=2,095; PMID 36299453): +10 ng/mL baseline 25(OH)D lowered adjusted odds of fever (>37.3 °C) by 14% (OR 0.86, 95% CI 0.76–0.98, P=0.0188; curve inflection at 35 ng/mL).
  - **Crotti C et al.** (*Endocr Pract* 2018; n=153; PMID 29498910): 25(OH)D <30 ng/mL increased APR odds (OR 4.2, 95% CI 2.1–8.2; 65% incidence); APR(−) vs APR(+) was 37.0 vs 26.3 ng/mL (P<0.0001).
  - **Bertoldo F et al.** (*J Bone Miner Res* 2010; n=90; PMID 20200999): 25(OH)D >30 ng/mL in 76% APR(−) vs 31% APR(+); adjusted OR 2.38 (95% CI 1.85–2.81, P<0.028); inverse correlation with fever (r=−0.64) and CRP (r=−0.79). *Limitation*: observational data; causal RCT confirmation is pending.
- **Regulatory Labels (Non-Prescriptive Context)**: FDA Reclast mandates correcting pre-existing hypocalcemia with calcium and vitamin D prior to infusion and cites 1,500 mg elemental calcium + 800 IU vitamin D daily for Paget's disease; Zometa advises 500 mg calcium + 400 IU vitamin D daily in myeloma/bone metastases. EMA Aclasta SmPC likewise specifies adequate vitamin D and calcium supplementation.

## 4. Exceptions & Medical Safety Framing
- **Hypercalcemia Exception**: Hold vitamin D3 during hypercalcemia of malignancy (Domschke C et al., *Breast Care* 2014; PMID 25759613) or rare *CYP24A1* loss-of-function mutations where zoledronic acid lowers calcium while vitamin D is avoided (Zheng Z et al., *J Pediatr Endocrinol Metab* 2023; PMID 37358380).
- **Monitoring**: Contraindicated in pre-existing hypocalcemia and severe renal impairment (CrCl <30 mL/min; PMID 25759613). Review corrected calcium, 25(OH)D, and renal function strictly with the prescribing physician or pharmacist; informational only, never personal dosing advice.

```json
{
  "id": "vitamin_d3_plus_zoledronic_acid",
  "pair_a": "Vitamin D3",
  "pair_b": "Zoledronic Acid",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Vitamine D3 + Acide zolédronique",
  "name_en": "Vitamin D3 + Zoledronic Acid",
  "subtitle_fr": "Synergie protectrice standard (hypocalcémie et tolérance) — exception en cas d'hypercalcémie",
  "subtitle_en": "Standard protective synergy (hypocalcemia and tolerability) — withheld in hypercalcemia",
  "verdict_fr": "Synergie clinique bénéfique et standard de soin (sévérité 2/4 : impact clinique modéré mais important). Aucune interaction pharmacocinétique défavorable n'est identifiée entre la vitamine D3 et l'acide zolédronique intraveineux. En ostéoporose, maladie de Paget et métastases osseuses non hypercalcémiques, un statut vitaminique D suffisant est recommandé par les RCP FDA et EMA pour corriger toute hypocalcémie préalable, prévenir une hypocalcémie post-perfusion et soutenir la minéralisation osseuse. Des études observationnelles associent également une 25(OH)D ≥ 30–35 ng/mL à moins de réactions de phase aiguë. Exception majeure : la vitamine D3 est à suspendre en cas d'hypercalcémie (néoplasique ou mutation CYP24A1). Toute supplémentation relève exclusivement du médecin prescripteur ou du pharmacien.",
  "verdict_en": "Beneficial clinical synergy and established standard of care (severity 2/4: moderate, clinically meaningful relevance). No adverse pharmacokinetic interaction exists between vitamin D3 and intravenous zoledronic acid. In osteoporosis, Paget's disease, and normocalcemic bone metastases, adequate vitamin D status is recommended by FDA and EMA prescribing labels to correct pre-existing hypocalcemia, prevent severe post-infusion hypocalcemia, and support bone mineralization. Observational clinical studies also link baseline 25(OH)D levels ≥ 30–35 ng/mL with lower rates of acute-phase reactions and fever after the first infusion. Key exception: avoid or withhold vitamin D3 during hypercalcemia (e.g., hypercalcemia of malignancy or CYP24A1 loss-of-function). All supplementation decisions require physician or pharmacist oversight.",
  "mechanism_fr": "Sur le plan pharmacocinétique, l'acide zolédronique est perfusé par voie IV (absence de chélation digestive), n'inhibe pas les enzymes CYP450 humaines in vitro, ne subit aucune biotransformation in vivo et est éliminé inchangé par voie rénale ou fixé sur l'os (< 3 % fécal), sans conflit connu avec l'hydroxylation hépatique ou rénale de la vitamine D3. Sur le plan pharmacodynamique, l'acide zolédronique bloque puissamment la résorption ostéoclastique et réduit le flux de calcium osseux vers le sang ; une carence en vitamine D3 diminue l'absorption intestinale du calcium, empêchant la compensation et exposant à une hypocalcémie parfois sévère avec hyperparathyroïdie secondaire. Par ailleurs, la vitamine D module in vitro les lymphocytes T γδ et les cytokines impliqués dans la réaction de phase aiguë post-perfusion.",
  "mechanism_en": "Pharmacokinetically, zoledronic acid is administered intravenously (bypassing gastrointestinal chelation), does not inhibit human CYP450 enzymes in vitro, undergoes no in vivo biotransformation, and is excreted unchanged renally or bound to bone (<3% fecal), avoiding metabolic conflict with hepatic or renal hydroxylation of vitamin D3. Pharmacodynamically, zoledronic acid potently inhibits osteoclast-mediated bone resorption, reducing calcium efflux from bone into serum. Vitamin D3 deficiency impairs intestinal calcium absorption, removing the compensatory buffer and risking severe post-infusion hypocalcemia and secondary hyperparathyroidism. In addition, vitamin D modulates γδ T-cell proliferation and cytokine release implicated in the acute-phase response triggered by nitrogen-containing bisphosphonates.",
  "clinical_evidence_fr": "Dans l'essai randomisé HORIZON-RFT (Lyles 2007, n=2 127), tous les patients post-fracture de hanche recevaient vitamine D et calcium avec l'acide zolédronique 5 mg IV : −35 % de fractures cliniques (8,6 % vs 13,9 %, P=0,001) et −28 % de mortalité (P=0,01), en écho à HORIZON-PFT (Black 2007, n=7 765 : −70 % vertébrales, −41 % hanche). Trois études cliniques relient une 25(OH)D plus élevée à moins de réactions de phase aiguë (fréquentes chez 30–40 % après 1re dose, Reid 2020) : Lu 2022 (n=2 095) trouve OR 0,86 par +10 ng/mL (inflexion 35 ng/mL) ; Crotti 2018 (n=153) note OR 4,2 si < 30 ng/mL ; Bertoldo 2010 (n=90) rapporte un OR ajusté de 2,38 en cas de carence. En oncologie (Domschke 2014), calcium et vitamine D sont recommandés sauf hypercalcémie (et à éviter si mutation CYP24A1, Zheng 2023).",
  "clinical_evidence_en": "In the HORIZON-RFT RCT (Lyles 2007, n=2,127), all hip-fracture patients received supplemental vitamin D and calcium alongside annual IV zoledronic acid 5 mg, cutting clinical fractures by 35% (8.6% vs 13.9%, P=0.001) and all-cause mortality by 28% (P=0.01), complementing HORIZON-PFT (Black 2007, n=7,765: −70% vertebral, −41% hip fractures). Three clinical studies link higher baseline 25(OH)D to lower acute-phase response (APR) risk (occurring in 30–40% after first dose, Reid 2020): Lu 2022 (n=2,095) found OR 0.86 per +10 ng/mL (inflection 35 ng/mL); Crotti 2018 (n=153) showed OR 4.2 when <30 ng/mL; Bertoldo 2010 (n=90) reported adjusted OR 2.38 for APR with depletion. Oncology guidance (Domschke 2014) advises calcium and vitamin D unless hypercalcemic, while CYP24A1 deficiency requires vitamin D avoidance (Zheng 2023).",
  "guidance_fr": "Discuter systématiquement avec le médecin prescripteur ou le pharmacien avant toute perfusion d'acide zolédronique et avant de modifier une supplémentation en vitamine D3. Vérifier les bilans prescrits : calcémie corrigée (l'hypocalcémie est une contre-indication devant être corrigée au préalable), 25(OH)D et fonction rénale (contre-indication si clairance de la créatinine < 30 mL/min). Les schémas des RCP FDA/EMA servent de repère réglementaire au clinicien — aucune auto-adaptation de dose ne doit être faite. En cas d'hypercalcémie (néoplasique, sarcoïdose, mutation CYP24A1), interrompre toute vitamine D3 OTC selon avis médical. Consulter rapidement devant fourmillements, crampes ou spasmes musculaires (signes d'hypocalcémie). Ce contenu est informatif et ne remplace pas un avis médical.",
  "guidance_en": "Discuss vitamin D3 status and supplementation with the prescribing physician or pharmacist before any zoledronic acid infusion and before starting or changing OTC doses. Review ordered baseline labs: corrected serum calcium (pre-existing hypocalcemia is a contraindication requiring prior correction), 25(OH)D, and renal function (zoledronate is contraindicated when CrCl <30 mL/min). Regulatory FDA/EMA label regimens (e.g., Paget's disease or oncology support) serve strictly as clinical context for the prescriber, never as personal dosing instructions. Hold OTC vitamin D3 if hypercalcemia is present (malignancy or CYP24A1 mutation) until cleared by a clinician. Seek prompt care for tingling, numbness, or muscle spasms suggesting hypocalcemia. Informational only; not personal medical advice.",
  "pmids": [
    "17878149",
    "17476007",
    "36299453",
    "29498910",
    "20200999",
    "32353565",
    "25759613",
    "37358380"
  ],
  "refs": [
    {
      "label": "Lyles KW et al., N Engl J Med 2007 — HORIZON-RFT RCT (Vitamin D + Ca co-therapy)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17878149/"
    },
    {
      "label": "Black DM et al., N Engl J Med 2007 — HORIZON-PFT RCT (Zoledronic Acid)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17476007/"
    },
    {
      "label": "Lu K et al., Front Endocrinol 2022 — 25(OH)D & Zoledronate APR Fever (n=2095)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36299453/"
    },
    {
      "label": "Crotti C et al., Endocr Pract 2018 — 25(OH)D & Post-Zoledronic Acid APR (n=153)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29498910/"
    },
    {
      "label": "Bertoldo F et al., J Bone Miner Res 2010 — 25(OH)D & First-Infusion APR (n=90)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20200999/"
    },
    {
      "label": "Reid IR, Bone 2020 — Zoledronate Clinical Review (Hypocalcemia & APR)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32353565/"
    }
  ]
}
```