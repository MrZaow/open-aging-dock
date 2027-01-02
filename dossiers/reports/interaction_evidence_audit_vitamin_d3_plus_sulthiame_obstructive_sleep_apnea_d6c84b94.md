<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sulthiame_obstructive_sleep_apnea | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Context & Verdict: **CAUTION (Severity 2/4)**

No direct human clinical trial, pharmacokinetic interaction study, or case series has specifically evaluated co-administration of **vitamin D3 (cholecalciferol)** and **sulthiame (sultiame)** in obstructive sleep apnea (OSA) or epilepsy. However, converging human evidence across carbonic anhydrase (CA) inhibitors, OSA trials, pediatric epilepsy cohorts, and long-term vitamin D supplementation supports a **moderate, precautionary classification (`CAUTION`, severity 2/4)** rather than `NEUTRAL`, `SYNERGY`, or `CONTRAINDICATION`.

### 1. Pharmacokinetic Assessment (No Direct Overlap Identified)
- **Enzyme induction profile**: Unlike classic enzyme-inducing antiseizure drugs (e.g., carbamazepine, phenytoin, phenobarbital) associated with altered bone metabolism, sulthiame is categorized as a non- or minimal enzyme-inducing antiseizure medication. In a pediatric cohort pooling lamotrigine, sulthiame, and oxcarbazepine monotherapy, no overt vitamin D deficiency (<10 ng/mL) was observed (Rauchenzauner et al., 2010; PMID 19709134).
- **CYP2C19 inhibition & acid-base PK variability**: Sulthiame acts as a clinically relevant CYP2C19 inhibitor—raising N-desmethylclobazam concentration-to-dose ratios 3.5-fold (p<0.001)—and exhibits 16-fold interindividual PK variability (Heger et al., 2024; PMID 38158595). Patients with blood pH below 7.32 had 33% higher sulthiame concentrations (p<0.05), underscoring the importance of acid-base monitoring. No direct PK interaction between vitamin D3 and sulthiame has been demonstrated.

### 2. Pharmacodynamic Convergence (Renal, Acid-Base & Calcium Axis)
- **Sulthiame in OSA is a systemic CA inhibitor**: In the multicenter phase 2 **FLOW** trial (n=298, 15 weeks; 100, 200, or 300 mg/day at bedtime), sultiame reduced placebo-subtracted AHI3a by −16.4%, −30.2%, and −34.6%, respectively, while dose-dependently increasing CA-related adverse events such as paresthesia (22%, 43%, 57% vs 9% placebo) (Randerath et al., *Lancet* 2025; PMID 41077049). An earlier 4-week RCT reported similar efficacy and frequent paresthesia (Hedner et al., *AJRCCM* 2022; PMID 35202553). Mechanistically, sulthiame inhibits CA activity and significantly lowers venous bicarbonate (HCO3⁻, p=0.022), linked to OSA amelioration (p=0.040) (Komai et al., 2025; PMID 40906046), consistent with mild compensated metabolic acidosis (Tröger et al., 1996; PMID 8996849).
- **Lithogenic convergence with vitamin D3**: Mechanistic review data (including rodent acidosis and acetazolamide models) indicate that metabolic acidosis impairs renal tubular calcium reabsorption via claudin-2 downregulation (proximal tubule), CaSR–claudin-14 activation (thick ascending limb), and TRPV5/calbindin-D28K downregulation (distal nephron) (Kim, 2022; PMID 36450225). Combined with alkaline urine, sulthiame monotherapy is a documented risk factor for crystalluria (Go, 2005; PMID 15664771). Meanwhile, a meta-analysis of 48 long-term vitamin D RCTs (≥24 weeks; n=19,833) found significantly increased **hypercalcemia** (RR 1.54, 95% CI 1.09–2.18; p=0.01) and **hypercalciuria** (RR 1.64, 95% CI 1.06–2.53; p=0.03), even though kidney stones were not elevated in unselected trial participants (RR 0.66, 95% CI 0.41–1.09; p=0.10) (Malihi et al., 2016; PMID 27604776). Crucially, Daudon et al. (*Drugs* 2018; PMID 29264783) explicitly classify *both* uncontrolled calcium/vitamin D supplementation and CA inhibitors (e.g., acetazolamide, topiramate) as causes of metabolically induced nephrolithiasis.
- **Competing deficiency context in OSA & bone health**: Moderate-to-severe OSA is independently associated with lower serum 25(OH)D (18 studies, n=5,592; pooled d=−0.74, p<0.01; Loh et al., 2023; PMID 37704922), and in 128 children on antiseizure monotherapy, the sulthiame subgroup exhibited the lowest mean serum calcium (cohort mean 2.41 vs 2.53 mmol/L controls; Borusiak et al., 2013; PMID 22550090). However, no human RCT shows vitamin D3 supplementation adds efficacy to sulthiame for OSA.

### 3. Clinical Risk-Management Framework (Physician/Pharmacist Discussion Only)
- **Avoid empiric high-dose OTC vitamin D3 or calcium co-supplementation** while taking sulthiame, especially in patients with nephrolithiasis history, chronic kidney disease, or low fluid intake.
- **Do not abruptly stop clinician-prescribed repletion** for confirmed deficiency; instead, individualize decisions with the prescribing physician or pharmacist.
- **Targeted laboratory follow-up**: Discuss baseline and periodic serum 25(OH)D, calcium, phosphate, creatinine/eGFR, venous bicarbonate or blood pH (especially if marked paresthesia, dyspnea, or fatigue develops), and urinalysis for pH, calciuria, or persistent crystalluria.

```json
{
  "id": "vitamin_d3_plus_sulthiame_obstructive_sleep_apnea",
  "pair_a": "Vitamin D3",
  "pair_b": "Sulthiame (Obstructive Sleep Apnea)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Sulthiame (apnée obstructive du sommeil)",
  "name_en": "Vitamin D3 + Sulthiame (Obstructive Sleep Apnea)",
  "subtitle_fr": "Aucune étude clinique directe ; prudence rénale et phosphocalcique face à l'inhibition de l'anhydrase carbonique",
  "subtitle_en": "No direct clinical trial; renal and calcium-balance caution due to carbonic anhydrase inhibition",
  "verdict_fr": "Prudence modérée (niveau 2/4), en l'absence d'essai clinique humain direct évaluant l'association vitamine D3 + sulthiame dans l'apnée obstructive du sommeil (AOS). Le sulthiame est un inhibiteur de l'anhydrase carbonique associé à une acidose métabolique compensée, une baisse des bicarbonates et un risque de cristallurie en urine alcaline, tandis que la supplémentation prolongée en vitamine D3 augmente le risque d'hypercalcémie et d'hypercalciurie. Aucune synergie thérapeutique sur l'AOS ni contre-indication absolue n'est démontrée ; toute supplémentation doit être discutée avec le médecin ou le pharmacien et encadrée biologiquement.",
  "verdict_en": "Moderate caution (severity 2/4), with no direct human clinical trial evaluating vitamin D3 plus sulthiame in obstructive sleep apnea (OSA). Sulthiame is a carbonic anhydrase inhibitor linked to compensated metabolic acidosis, lower bicarbonate, and crystalluria in alkaline urine, while long-term vitamin D3 supplementation raises hypercalcemia and hypercalciuria risk. Neither therapeutic synergy on OSA nor an absolute contraindication is established; any supplementation requires physician or pharmacist discussion with targeted laboratory monitoring.",
  "mechanism_fr": "Sur le plan pharmacocinétique, aucune interaction directe vitamine D3–sulthiame n'est documentée : contrairement aux antiépileptiques inducteurs classiques, le sulthiame est non ou faiblement inducteur enzymatique, mais il inhibe le CYP2C19 et présente une forte variabilité pharmacocinétique (facteur 16), majorée en cas d'acidémie. Sur le plan pharmacodynamique, deux effets convergent sur le rein : l'inhibition de l'anhydrase carbonique abaisse les bicarbonates veineux, alcalinise l'urine et favorise la fuite calcique tubulaire (mécanisme de classe) ainsi que la cristallurie ; parallèlement, la vitamine D3 accroît l'absorption intestinale du calcium et le risque d'hypercalciurie, ce qui peut favoriser une lithiase phosphocalcique en contexte non surveillé.",
  "mechanism_en": "Pharmacokinetically, no direct vitamin D3–sulthiame interaction is documented: unlike classic enzyme-inducing antiseizure drugs, sulthiame is non- or minimally enzyme-inducing, though it inhibits CYP2C19 and shows 16-fold interindividual PK variability that rises with acidemia. Pharmacodynamically, two pathways converge on the kidney: carbonic anhydrase inhibition lowers venous bicarbonate, can alkalinize urine, and promotes tubular calcium wasting (class mechanism) and crystalluria, while vitamin D3 enhances intestinal calcium absorption and raises hypercalciuria risk—potentially promoting calcium phosphate stone formation when unmonitored.",
  "clinical_evidence_fr": "Aucun essai randomisé n'a testé la co-administration vitamine D3 + sulthiame. Dans l'AOS, l'essai de phase 2 FLOW (Lancet 2025, n = 298) montre que le sulthiame réduit l'index d'apnées-hypopnées mais avec des effets indésirables dose-dépendants liés à l'inhibition de l'anhydrase carbonique (paresthésies 22 à 57 % contre 9 % placebo) et une baisse des bicarbonates confirmée en cohorte (Komai 2025). En épilepsie pédiatrique, le sulthiame est associé à la calcémie moyenne la plus basse d'une cohorte de 128 enfants (Borusiak 2013) et à la cristallurie (Go 2005). Une méta-analyse (Loh 2023, n = 5 592) relie l'AOS modérée à sévère à une 25(OH)D plus basse, mais une autre (Malihi 2016, 48 essais, n = 19 833) confirme un excès d'hypercalcémie (RR 1,54) et d'hypercalciurie (RR 1,64) sous vitamine D, deux facteurs cités avec les inhibiteurs de l'anhydrase carbonique dans les lithiases médicamenteuses (Daudon 2018).",
  "clinical_evidence_en": "No randomized trial has tested vitamin D3 plus sulthiame co-administration. In OSA, the phase 2 FLOW trial (Lancet 2025, n = 298) showed dose-dependent AHI reductions with carbonic anhydrase–related adverse events (paresthesia 22–57% vs 9% placebo), and cohort data confirm venous bicarbonate reduction (Komai 2025). In pediatric epilepsy, sulthiame was linked to the lowest mean serum calcium among 128 children on monotherapy (Borusiak 2013) and to crystalluria (Go 2005). Although a meta-analysis (Loh 2023, n = 5,592) links moderate-to-severe OSA to lower 25(OH)D, an RCT meta-analysis (Malihi 2016, 48 trials, n = 19,833) shows increased hypercalcemia (RR 1.54) and hypercalciuria (RR 1.64) with long-term vitamin D; uncontrolled vitamin D/calcium and carbonic anhydrase inhibitors are both recognized drivers of metabolic kidney stones (Daudon 2018).",
  "guidance_fr": "Ne pas initier ni augmenter de vitamine D3 à forte dose (ou associée au calcium) sans avis médical lors d'un traitement par sulthiame, particulièrement en cas d'antécédent de calculs rénaux, d'insuffisance rénale ou de déshydratation. Inversement, ne pas interrompre une correction prescrite sans réévaluation avec le médecin ou le pharmacien. Discuter d'un bilan initial et de suivi incluant 25(OH)D, calcémie, phosphorémie, créatininémie/DFG, bicarbonates veineux ou pH sanguin (surtout en cas de symptômes d'acidose : paresthésies marquées, dyspnée, fatigue) et surveillance urinaire (pH, calciurie, cristallurie). Maintenir une hydratation régulière validée par le clinicien et signaler rapidement toute colique néphrétique ou symptôme inhabituel.",
  "guidance_en": "Avoid starting or escalating high-dose vitamin D3 (or calcium co-supplementation) without physician or pharmacist review during sulthiame therapy, especially with a history of kidney stones, renal impairment, or dehydration. Conversely, do not stop a clinician-prescribed repletion regimen without reassessment. Discuss baseline and follow-up monitoring with the prescriber: serum 25(OH)D, calcium, phosphate, creatinine/eGFR, venous bicarbonate or blood pH (particularly if acidosis symptoms such as marked paresthesia, dyspnea, or fatigue occur), and urinalysis for pH, calciuria, or crystalluria. Maintain clinician-approved hydration and report flank pain, hematuria, or new neurological or respiratory symptoms promptly.",
  "pmids": [
    "41077049",
    "40906046",
    "38158595",
    "22550090",
    "15664771",
    "29264783",
    "27604776",
    "37704922"
  ],
  "refs": [
    {
      "label": "Randerath et al., Lancet 2025 — FLOW phase 2 trial of sultiame in OSA",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41077049/"
    },
    {
      "label": "Komai et al., Sleep Breath 2025 — Sulthiame CA inhibition and bicarbonate in OSA",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40906046/"
    },
    {
      "label": "Daudon et al., Drugs 2018 — Drug-induced kidney stones (CA inhibitors & vitamin D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29264783/"
    },
    {
      "label": "Malihi et al., Am J Clin Nutr 2016 — Vitamin D RCTs: hypercalcemia & hypercalciuria",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27604776/"
    },
    {
      "label": "Go, Pediatr Neurol 2005 — Sulthiame, alkaline urine, and crystalluria",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15664771/"
    },
    {
      "label": "Loh et al., Hormones 2023 — OSA and vitamin D deficiency meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37704922/"
    }
  ]
}
```