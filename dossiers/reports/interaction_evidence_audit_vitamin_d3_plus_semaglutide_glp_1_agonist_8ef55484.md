<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_semaglutide_glp_1_agonist | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Evidence Audit: Vitamin D3 + Semaglutide (GLP-1 Agonist)

**Classification:** CAUTION (Severity 2/4) — Formulation-dependent dosing separation, micronutrient surveillance, and rare hypercalcemia caution. All Rx guidance is strictly for physician/pharmacist discussion.

## 1. Pharmacokinetic Profile (CYP, UGT, Transporters, Absorption)
- **Enzyme/transporter pathways:** Semaglutide is a peptide cleared via proteolytic cleavage rather than CYP450, UGT, or transporter pathways. A 2025 review of approved GLP-1RAs and tirzepatide (PMID 40330819) reports no clinically significant enzyme- or transporter-mediated drug-drug interactions; vitamin D3 (cholecalciferol) is not known to alter semaglutide clearance.
- **Oral semaglutide co-administration:** Oral semaglutide uses SNAC-facilitated gastric absorption requiring strict fasting conditions. In dosing trials (PMID 34080123; NCT02172313, NCT01572753; n=78 food-effect, n=161 dosing conditions), pre-dose food yielded limited or no measurable exposure, whereas fasting with <=120 mL water and >=30 min post-dose fasting achieved clinically relevant exposure (p<0.001 for longer post-dose fasting). In a crossover trial of 45 healthy adults (PMID 34289755), five co-administered placebo tablets reduced oral semaglutide AUC by 34% and lowered Cmax. Taking vitamin D3 capsules/tablets—especially with a fat-containing meal—during that window risks meaningfully lowering semaglutide bioavailability.
- **Gastric emptying & fat-soluble kinetics:** Subcutaneous semaglutide has no oral co-dosing conflict, though delayed gastric emptying, reduced fat/calorie intake, and GI adverse effects may affect rate or net absorption of fat-soluble vitamin D3.

## 2. Human Clinical & Observational Evidence
- **No direct interventional RCT:** No randomized trial has tested whether vitamin D3 supplementation improves semaglutide efficacy or safety.
- **Baseline 25(OH)D & outcomes:** In a retrospective cohort of 5,384 adults with T2D starting semaglutide (PMID 42125318; median 25(OH)D 19.3 ng/mL), baseline levels of 15-25 and >25 ng/mL versus <15 ng/mL predicted greater 12-month reductions in HbA1c (beta=-0.083, p=0.020; beta=-0.096, p=0.016) and BMI (beta=-1.02 and -1.29; both p<0.0001), with no lipid association. Confounding cannot be excluded; prospective trials are still warranted.
- **Vitamin D deficiency & bone health:** In a claims cohort of 461,382 adults newly prescribed GLP-1RAs (PMID 40584822), nutritional deficiencies reached 12.7% (6 mo) and 22.4% (12 mo), led by vitamin D deficiency (7.5% at 6 mo; 13.6% at 12 mo). A narrative review covering 6 studies (n=480,825; PMID 41549912, overlapping cohort) echoed these rates and noted dietary vitamin D intake averaging 20% of recommendations. A 2025 bone-health review (PMID 40920189) notes preliminary modest BMD loss and resorption-leaning remodeling similar to caloric restriction; fracture impact remains uncertain.
- **Mineral homeostasis & rare hypercalcemia:** A 2026 review (PMID 43210697) reports no consistent Ca/P/PTH disturbance in a 44-week RCT or a small 12-month dulaglutide/semaglutide cohort, yet cites case reports of hypercalcemia with semaglutide or tirzepatide alongside renal impairment, thiazides, calcium/active vitamin D, or volume depletion (and hypomagnesemia-linked hypocalcemia), without proving causality.

## 3. Clinical Framing (Physician / Pharmacist Discussion Only)
No personal dosing advice is provided. For **oral semaglutide**, labeling and PK trials (PMID 34080123, 34289755) support fasting administration with <=120 mL plain water and >=30 min wait before food, beverages, or other oral meds/supplements including vitamin D3. **Subcutaneous semaglutide** requires no spacing window. Discuss with a prescriber whether periodic 25(OH)D monitoring—plus serum calcium and renal function if using high-dose/active vitamin D, calcium, thiazides, CKD, or experiencing persistent vomiting/diarrhea—is appropriate.

## 4. Classification Rationale
**CAUTION (severity 2)** fits best: not **SYNERGY** (no RCT proves supplementation potentiates semaglutide), not **NEUTRAL** (oral semaglutide exposure loss and deficiency/hypercalcemia nuances are actionable), and not **CONTRAINDICATION** (no severe direct antagonism or routine toxicity). All 8 PMIDs were live-verified via NCBI PubMed esummary.fcgi.

```json
{
  "id": "vitamin_d3_plus_semaglutide_glp_1_agonist",
  "pair_a": "Vitamin D3",
  "pair_b": "Semaglutide (GLP-1 Agonist)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Sémaglutide (agoniste GLP-1)",
  "name_en": "Vitamin D3 + Semaglutide (GLP-1 Agonist)",
  "subtitle_fr": "Pas d'interaction CYP/transporteur ; espacement impératif avec la forme orale, suivi du statut 25(OH)D et prudence calcémique ciblée",
  "subtitle_en": "No CYP/transporter interaction; strict spacing required for oral semaglutide, 25(OH)D monitoring, and targeted calcium caution",
  "verdict_fr": "Précaution modérée (sévérité 2/4), très dépendante de la galénique et du terrain. Le sémaglutide sous-cutané ne présente pas d'interaction métabolique directe connue avec la vitamine D3, et un statut basal correct en 25(OH)D s'associe même de façon observationnelle à de meilleurs résultats métaboliques. Toutefois, la prise simultanée avec le sémaglutide oral compromet nettement son absorption, les agonistes GLP-1 s'accompagnent d'un risque accru de carence en vitamine D et des cas rares d'hypercalcémie ont été décrits sur terrain prédisposé. Tout ajustement relève d'une discussion médecin/pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4), strongly dependent on formulation and patient risk profile. Subcutaneous semaglutide has no known direct metabolic interaction with vitamin D3, and higher baseline 25(OH)D is observationally linked to improved metabolic outcomes. However, co-administration with oral semaglutide substantially reduces drug exposure, GLP-1RA therapy is associated with elevated vitamin D deficiency rates, and rare hypercalcemia cases have been reported in predisposed patients. All decisions require physician or pharmacist discussion.",
  "mechanism_fr": "Aucune interaction pharmacocinétique par CYP450, UGT ou transporteurs (P-gp) n'est rapportée pour le sémaglutide, peptide dégradé par protéolyse. Les enjeux sont mécanistiques : (1) avec la forme orale (SNAC), l'ingestion concomitante de comprimés ou d'aliments perturbe le micro-environnement gastrique nécessaire à l'absorption (-34 % d'ASC avec 5 comprimés placebo ; exposition quasi nulle après repas) ; (2) le ralentissement de la vidange gastrique et la baisse d'apports lipidiques/caloriques ou les troubles digestifs peuvent freiner l'absorption intestinale de la vitamine D3 liposoluble ; (3) en cas de déshydratation digestive, d'insuffisance rénale ou de thiazidiques associés à du calcium ou de la vitamine D active, un risque rare d'hypercalcémie existe.",
  "mechanism_en": "No CYP450, UGT, or transporter (P-gp) pharmacokinetic interaction is reported for semaglutide, a peptide cleared via proteolysis. Key risks are mechanistic: (1) for oral semaglutide (SNAC formulation), co-ingesting tablets or food disrupts the gastric absorption window (34% AUC drop with 5 placebo tablets; minimal or unmeasurable exposure when fed); (2) delayed gastric emptying, reduced caloric/fat intake, and GI adverse effects may lower absorption of fat-soluble vitamin D3; and (3) volume depletion from GI effects, renal impairment, or thiazides combined with calcium/active vitamin D may rarely precipitate hypercalcemia.",
  "clinical_evidence_fr": "Aucune étude randomisée n'a évalué l'ajout de vitamine D3 sur l'efficacité du sémaglutide. Dans une cohorte diabète de type 2 (n = 5 384 ; PMID 42125318), un taux basal de 25(OH)D > 25 vs < 15 ng/mL s'associait à de meilleures baisses d'HbA1c (bêta = -0,096 ; p = 0,016) et d'IMC (bêta = -1,29 ; p < 0,0001) à 12 mois, sans preuve causale. Une cohorte de 461 382 adultes sous GLP-1 (PMID 40584822) identifie la carence en vitamine D comme déficit majeur (7,5 % à 6 mois ; 13,6 % à 12 mois), avec un remodelage osseux modeste (PMID 40920189). Les essais sur la forme orale (PMID 34289755, 34080123) documentent la perte d'exposition en prise concomitante. La revue de 2026 (PMID 43210697) ne montre pas d'anomalie calcémique constante mais rapporte des cas rares d'hypercalcémie sur terrain favorisant.",
  "clinical_evidence_en": "No randomized trial has directly tested vitamin D3 supplementation as an adjunct to semaglutide. In a retrospective T2D cohort (n = 5,384; PMID 42125318), baseline 25(OH)D >25 vs <15 ng/mL independently predicted greater 12-month reductions in HbA1c (beta = -0.096, p = 0.016) and BMI (beta = -1.29, p < 0.0001), though causality remains unproven. In a claims cohort of 461,382 adults initiating GLP-1RAs (PMID 40584822), vitamin D deficiency was the leading deficiency (7.5% at 6 mo; 13.6% at 12 mo), alongside modest weight-loss-linked bone remodeling (PMID 40920189). Oral semaglutide trials (PMID 34289755, 34080123) quantify marked exposure loss with co-dosed tablets or food. A 2026 review (PMID 43210697) found no consistent calcium/PTH disturbance overall, but noted case reports of hypercalcemia with renal impairment, thiazides, calcium/active vitamin D, or volume depletion.",
  "guidance_fr": "Cadre de discussion avec votre médecin ou pharmacien uniquement (aucun conseil posologique personnel). Avec le sémaglutide oral, les essais cliniques et les recommandations officielles imposent une prise à jeun avec au plus 120 mL d'eau plate et au moins 30 minutes avant tout aliment, boisson ou autre comprimé ou complément, dont la vitamine D3. Avec la forme injectable, aucun espacement galénique n'est requis, mais la prise de vitamine D3 avec un repas peut être discutée selon la tolérance digestive. Un suivi biologique (25(OH)D, et calcémie/fonction rénale si fortes doses, vitamine D active, calcium, thiazidiques ou pertes digestives persistantes) peut être envisagé avec le prescripteur.",
  "guidance_en": "Discussion framework for your physician or pharmacist only (no personal dosing advice). With oral semaglutide, clinical PK trials and labeling require fasting dosing with up to 120 mL of plain water and waiting at least 30 minutes before any food, beverage, or other oral medication or supplement, including vitamin D3. Subcutaneous semaglutide has no oral co-dosing conflict, though taking vitamin D3 with food (if tolerated) can be reviewed with your clinician. Discuss with your prescriber whether periodic lab monitoring—such as 25(OH)D, and serum calcium/renal function if using high-dose or active vitamin D, calcium supplements, thiazides, or experiencing persistent GI fluid loss—is appropriate to protect bone and metabolic health.",
  "pmids": [
    "42125318",
    "40584822",
    "41549912",
    "43210697",
    "40330819",
    "34289755",
    "34080123",
    "40920189"
  ],
  "refs": [
    {
      "label": "Front Nutr (2026) — Baseline 25(OH)D & semaglutide T2D cohort (n=5,384)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42125318/"
    },
    {
      "label": "Obes Pillars (2025) — Nutritional deficiencies on GLP-1RAs (n=461,382)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40584822/"
    },
    {
      "label": "Curr Med Res Opin (2026) — Ca/P/PTH homeostasis on GLP-1RAs",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43210697/"
    },
    {
      "label": "Drug Des Devel Ther (2025) — GLP-1RA PK & drug-drug interactions",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40330819/"
    },
    {
      "label": "Expert Opin Drug Metab Toxicol (2021) — Oral semaglutide & tablets PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34289755/"
    },
    {
      "label": "Diabetes Ther (2021) — Oral semaglutide dosing conditions & food effect",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34080123/"
    }
  ]
}
```