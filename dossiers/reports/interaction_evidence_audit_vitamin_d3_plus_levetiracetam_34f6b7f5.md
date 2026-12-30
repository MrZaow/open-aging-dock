<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_levetiracetam | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Executive Summary
**Classification:** `NEUTRAL` | **Severity:** `1/4` (benign / no direct interaction)

There is **no established direct pharmacokinetic or pharmacodynamic interaction** between OTC **vitamin D3 (cholecalciferol)** and prescription **levetiracetam**. Unlike classic enzyme-inducing antiseizure medications (ASMs) such as carbamazepine, phenytoin, or phenobarbital, levetiracetam does not induce or inhibit hepatic cytochrome P450 enzymes and therefore does not accelerate vitamin D catabolism via CYP3A4 or CYP24A1.

## Pharmacokinetic & Pharmacodynamic Assessment
- **CYP450 & UGT independence:** Per the official FDA label for Keppra (levetiracetam, DailyMed), levetiracetam undergoes minimal hepatic metabolism, primarily via enzymatic hydrolysis independent of liver CYP450 isoenzymes. Neither levetiracetam nor its major metabolite (`ucb L057`) inhibits or acts as a high-affinity substrate for human CYP450 isoforms, epoxide hydrolase, or UDP-glucuronidation enzymes.
- **Protein binding & clearance:** Plasma protein binding is `<10%` for levetiracetam and `ucb L057`, making displacement interactions unlikely. About `66%` of the dose is excreted renally as unchanged drug.
- **PD overlap & labeling:** Cholecalciferol does not impair levetiracetam renal clearance or synaptic `SV2A` binding, and the DailyMed label lists no vitamin D or cholecalciferol interaction.

## Human Clinical Evidence Synthesis
No dedicated RCT tests vitamin D3 exclusively with levetiracetam monotherapy, so clinical assessment draws on levetiracetam bone/vitamin D studies plus broader ASM supplementation trials:

- **2024 systematic review & meta-analysis (PMID 38959743; 13 studies, n=612, *Epilepsy Behav*):** No significant changes in 25-OH-D, PTH, alkaline phosphatase, phosphorus, or BMD vs controls (`p > 0.05`). However, **serum calcium** declined significantly (SMD `−0.47`, 95% CI `−0.77` to `−0.16`, `p = 0.04`), leading authors to advise regular monitoring of bone-metabolism markers.
- **Prospective monotherapy studies & 2025 review:** A 1-year adult study (61 drug-naïve patients, mean `14.16 ± 3.36` months; PMID 23032070) found no adverse effects on vitamin D3, calcium, phosphate, PTH, bone markers, or BMD (lumbar spine T-score slightly increased, Bonferroni-adjusted `p = 0.0401`). A 12-month pediatric randomized study (23 LEV, 20 oxcarbazepine, 20 controls; PMID 33242769) likewise showed no significant shifts in 25-OH-D, calcium, PTH, or BMD on LEV. A 2025 *Neurol Ther* review (PMID 40889081) describes levetiracetam as having a "very favorable bone profile."
- **Mixed observational & switch-trial signals:** An open-label randomized switch trial (70 completers: 40 LEV vs 30 carbamazepine/valproate after failed initial monotherapy; PMID 26842957) observed 1-year bone loss in both arms, including lumbar spine aBMD `−9.0%` (`p < 0.001`) with LEV—which may reflect prior ASM exposure and epilepsy-related factors alongside treatment effects. In children, a cross-sectional study (31 LEV vs 244 healthy controls; PMID 29197669) found higher vitamin D deficiency (`<20 ng/mL`) with LEV (`35.5%` vs `14%`; OR `3.3`, 95% CI `1.5–7.5`), and a 2022 pediatric meta-analysis (12 studies, 629 cases; PMID 36458136) noted modestly lower serum phosphorus with LEV (MD `−0.04`, 95% CI `−0.07` to `−0.01`), though milder than oxcarbazepine.
- **Long-term ASM vitamin D RCTs (class evidence):** Two parallel 1-year RCTs (PMID 17159108; 72 adults: 400 vs 4,000 IU/d; 78 children/adolescents: 400 vs 2,000 IU/d) in ambulatory anticonvulsant users showed significant BMD gains with higher-dose vitamin D in adults and comparable bone mass gains with both doses in children.

## Clinical Guidance (Physician / Pharmacist Discussion Only)
- **No self-adjustment:** Never start, stop, or alter levetiracetam without neurologist or physician supervision.
- **Contextual monitoring:** Discuss periodic **25-OH-D, serum calcium, and phosphorus** testing with the prescriber, particularly for long-term therapy, limited sunlight exposure, osteoporosis risk, or polytherapy with enzyme-inducing ASMs.
- **Upper intake safety:** Avoid exceeding the **NIH ODS adult Tolerable Upper Intake Level (`100 mcg / 4,000 IU/day` from all sources)** without medical supervision, due to hypercalcemia and kidney-stone risk.

```json
{
  "id": "vitamin_d3_plus_levetiracetam",
  "pair_a": "Vitamin D3",
  "pair_b": "Levetiracetam",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Lévétiracétam",
  "name_en": "Vitamin D3 + Levetiracetam",
  "subtitle_fr": "Aucune interaction directe CYP450 ou pharmacodynamique établie ; suivi osseux et calcique contextuel à discuter avec le médecin.",
  "subtitle_en": "No direct CYP450 or pharmacodynamic interaction established; contextual bone and calcium monitoring to discuss with a physician.",
  "verdict_fr": "Interaction classée NEUTRE (sévérité 1/4). À la différence des antiépileptiques inducteurs enzymatiques (carbamazépine, phénytoïne), le lévétiracétam ne montre aucune interaction pharmacocinétique ni pharmacodynamique directe établie avec le cholécalciférol (vitamine D3). L’association est jugée compatible dans la littérature et sur la fiche officielle FDA (DailyMed), mais la supplémentation et le suivi biologique relèvent d’une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4). Unlike enzyme-inducing antiseizure medications (carbamazepine, phenytoin), levetiracetam has no established direct pharmacokinetic or pharmacodynamic interaction with cholecalciferol (vitamin D3). Co-administration is compatible per clinical literature and the official FDA label (DailyMed), though supplementation decisions and lab monitoring should always be discussed with a physician or pharmacist.",
  "mechanism_fr": "Selon la monographie officielle FDA (DailyMed, Keppra), le lévétiracétam est peu métabolisé chez l’humain : sa voie principale est l’hydrolyse enzymatique indépendante des cytochromes P450 hépatiques, et 66 % de la dose est éliminée sous forme inchangée par voie rénale. Le lévétiracétam et son métabolite majeur (ucb L057) ne sont ni inhibiteurs ni substrats à haute affinité des CYP450, de l’époxyde hydrolase ou de l’UDP-glucuronidation, et leur liaison aux protéines plasmatiques reste inférieure à 10 %. Ils ne perturbent donc pas l’activation (CYP2R1, CYP27B1) ni le catabolisme (CYP3A4, CYP24A1) de la vitamine D3. Inversement, le cholécalciférol ne modifie pas la clairance rénale ni l’action synaptique (SV2A) du lévétiracétam. Un effet indirect modeste sur l’homéostasie phosphocalcique ou les voies Wnt/RANKL est parfois évoqué en recherche préclinique et clinique.",
  "mechanism_en": "Per the official FDA label (DailyMed, Keppra), levetiracetam undergoes minimal hepatic metabolism: its primary pathway is enzymatic hydrolysis independent of liver CYP450 isoenzymes, and 66% of the dose is excreted unchanged renally. Neither levetiracetam nor its major metabolite (ucb L057) inhibits or acts as a high-affinity substrate for human CYP450 isoforms, epoxide hydrolase, or UDP-glucuronidation, and plasma protein binding is under 10%. Thus, it does not disrupt vitamin D3 activation (CYP2R1, CYP27B1) or catabolism (CYP3A4, CYP24A1). Conversely, cholecalciferol does not alter levetiracetam renal clearance or synaptic SV2A binding. Subtle indirect effects on calcium-phosphate balance or Wnt/RANKL bone signaling remain under investigation in clinical and preclinical literature.",
  "clinical_evidence_fr": "Aucun essai direct ne montre d’interaction néfaste vitamine D3–lévétiracétam. Une méta-analyse de 2024 (13 études, n=612 ; PMID 38959743) n’observe aucun effet significatif sur la 25-OH-D, la PTH, la phosphatase alcaline ou la DMO (p>0,05), mais note une baisse de la calcémie (DMS −0,47 ; IC95 % −0,77 à −0,16 ; p=0,04). Deux études prospectives en monothérapie (n=61 adultes, ~14 mois, PMID 23032070 ; n=23 enfants, 12 mois, PMID 33242769) et une revue de 2025 (PMID 40889081) confirment un profil osseux favorable. À l’inverse, un essai ouvert après switch (n=70, PMID 26842957) a relevé une baisse de DMO lombaire (−9,0 % sur 1 an), une étude pédiatrique (PMID 29197669) davantage de carences en 25-OH-D (35,5 % vs 14 %, OR 3,3) et une méta-analyse pédiatrique (PMID 36458136) une légère baisse de phosphorémie (DM −0,04).",
  "clinical_evidence_en": "No trial shows an adverse direct vitamin D3–levetiracetam interaction. A 2024 meta-analysis (13 studies, n=612; PMID 38959743) found no significant effect on 25-OH-D, PTH, alkaline phosphatase, or BMD (p>0.05), though serum calcium decreased (SMD −0.47; 95% CI −0.77 to −0.16; p=0.04). Prospective monotherapy studies (61 adults, ~14 months, PMID 23032070; 23 children, 12 months, PMID 33242769) and a 2025 review (PMID 40889081) report a favorable bone profile. Conversely, an open-label switch RCT (n=70; PMID 26842957) noted lumbar spine aBMD loss (−9.0% over 1 year), a pediatric study (PMID 29197669) found more vitamin D deficiency (35.5% vs 14%; OR 3.3), and a pediatric meta-analysis (PMID 36458136) noted slightly lower phosphorus (MD −0.04).",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien indispensable : ne jamais modifier ni interrompre le lévétiracétam sans avis médical. L’absence d’interaction directe n’implique pas un besoin automatique de vitamine D3 à forte dose, ni de schéma posologique universel. Discutez avec le prescripteur de l’intérêt éventuel d’un dosage de 25-OH-D, de la calcémie et de la phosphorémie, surtout en cas de traitement prolongé, de faible exposition solaire, d’ostéoporose ou de polythérapie incluant un antiépileptique inducteur enzymatique. Les essais généraux sous antiépileptiques au long cours (PMID 17159108) rappellent l’importance de corriger une carence confirmée. Évitez l’automédication dépassant la limite supérieure de sécurité adulte publiée par le NIH ODS (100 µg ou 4 000 UI/jour toutes sources confondues) sans supervision médicale, en raison du risque d’hypercalcémie.",
  "guidance_en": "Discuss with a physician or pharmacist before starting supplementation; never adjust or stop levetiracetam without medical advice. Lack of a direct interaction does not imply everyone needs high-dose vitamin D3 or a universal regimen. Ask your prescriber whether periodic checks of 25-OH-D, serum calcium, and phosphorus are appropriate—especially with long-term therapy, low sunlight exposure, osteoporosis risk, or co-administered enzyme-inducing antiseizure drugs. Broader RCTs in long-term anticonvulsant users (PMID 17159108) support correcting confirmed deficiency under clinical guidance. Avoid self-supplementing above the NIH ODS adult Tolerable Upper Intake Level (100 mcg / 4,000 IU per day from all sources) without medical supervision due to hypercalcemia risk.",
  "pmids": [
    "38959743",
    "26842957",
    "23032070",
    "29197669",
    "36458136",
    "33242769",
    "40889081",
    "17159108"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label — Keppra (levetiracetam) PK & Drug Interactions",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=3ca9df05-a506-4ec8-a4fe-320f1219ab21"
    },
    {
      "label": "Meta-analysis: Levetiracetam, BMD & Bone Metabolism (Epilepsy Behav 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38959743/"
    },
    {
      "label": "RCT: Levetiracetam vs Older AEDs on Bone Health (Calcif Tissue Int 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26842957/"
    },
    {
      "label": "Prospective Study: Levetiracetam Monotherapy & BMD (Epilepsy Res 2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23032070/"
    },
    {
      "label": "Pediatric Study: Vitamin D Deficiency with VPA & LEV (Epilepsy Res 2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29197669/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```