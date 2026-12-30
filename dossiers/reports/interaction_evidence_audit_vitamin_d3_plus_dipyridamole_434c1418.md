<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dipyridamole | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Dipyridamole

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (mild / no established clinically significant interaction)  
**Pair:** Cholecalciferol (Vitamin D3, OTC) × Dipyridamole (Rx antiplatelet / coronary vasodilator)

## Executive Summary
No human clinical trial, toxicity case report, or major pharmacokinetic study establishes a direct adverse interaction or proven therapeutic synergy between supplemental **vitamin D3 (cholecalciferol)** and **dipyridamole**. Standard prescribing information and interaction monographs identify no direct contraindication. Potential metabolic overlaps (hepatic UGT1A glucuronidation, CYP3A4, efflux transporters) and physiological intersections (renal phosphate/calcitriol handling and coronary microvascular reactivity) are either negligible at clinical exposures or confined to specific pathological contexts. Because dipyridamole is a prescription antiplatelet agent (and is sometimes co-formulated with aspirin), concurrent supplementation should be discussed with the prescribing physician or pharmacist.

## Pharmacokinetic Evaluation
- **Hepatic Glucuronidation (UGT1A) & CYP3A4:** Dipyridamole is cleared primarily via hepatic O-glucuronidation catalyzed by multiple UGT1A isoforms, with minor CYP3A4-mediated oxidation (`Km < 10 µM`). In human liver microsomes, dipyridamole exhibited only weak CYP inhibition (`Ki ~2–12 µM`), predicting minimal clinical drug–drug interaction (DDI) risk at therapeutic plasma `Cmax` (PMID 19467820). Separately, 25-hydroxyvitamin D3 (`25OHD3`) is conjugated in human liver mainly by **UGT1A4** and **UGT1A3** into monoglucuronides confirmed in human plasma and bile (PMID 24641623). No human data demonstrate competitive inhibition between therapeutic cholecalciferol and dipyridamole on UGT1A or CYP3A4 pathways.
- **Efflux Transporters (P-gp / BCRP):** Dipyridamole inhibits intestinal P-glycoprotein (`IC50 1.5 ± 1.5 µM` in Caco-2 cells) and modestly raised oral digoxin AUC by 20% (0–4 h) and 13% (0–24 h) in 12 healthy volunteers—an effect the authors judged probably clinically irrelevant (PMID 12545143). Dipyridamole is also a substrate and inhibitor of BCRP (`IC50 6.4 ± 0.9 µM`; PMID 16247709). Vitamin D3 is not a narrow-therapeutic-index P-gp or BCRP substrate, so transporter-mediated interaction risk is negligible.

## Pharmacodynamic & Clinical Evidence
- **Renal Phosphate & Calcitriol Axis (Direct PubMed Hits):** In a 12-month prospective study of 64 adults with idiopathic low renal phosphate threshold (`TmPO4/GFR < 0.77 mM`), oral dipyridamole (75 mg four times daily) raised serum phosphorus in 80% of patients and normalized initially elevated endogenous 1,25-dihydroxyvitamin D (`>42 pg/mL`) in 28 patients, reducing hypercalciuria and urolithiasis without changing ionized calcium or PTH (PMID 9644637). Conversely, a 12-week prospective study in 6 children with X-linked hypophosphatemia (XLH) showed no change in serum phosphorus, `TmP/GFR`, PTH, or `1,25(OH)2D` (PMID 11095012). These findings reflect renal phosphate disease pathophysiology rather than an adverse interaction with OTC cholecalciferol.
- **Coronary Microvascular Function:** In 23 patients with suspected primary hyperparathyroidism undergoing myocardial perfusion imaging, dipyridamole-induced coronary flow reserve (CFR) correlated strongly with serum `1,25(OH)2D` (`R = 0.8, p < 0.01`), **not** with `25(OH)D` or PTH (PMID 23151909). This observational association does not establish clinical synergy from oral cholecalciferol supplementation.
- **Platelet Reactivity (Class Context):** No RCT evaluates cholecalciferol combined with dipyridamole on platelet aggregation or bleeding. In an observational cohort of 440 diabetic patients on dual antiplatelet therapy (aspirin plus a P2Y12 inhibitor; 31 excluded for chronic vitamin D supplementation), severe vitamin D deficiency (`<9.4 ng/mL`) was associated with higher ADP-mediated high on-treatment platelet reactivity (adjusted `OR 1.76`, `p = 0.036`), driven by newer ADP antagonists rather than aspirin or clopidogrel (PMID 31176855). This cannot be extrapolated to proven synergy or excess bleeding with dipyridamole.

## Clinical Guidance (Physician/Pharmacist Discussion Only)
- **Routine Review:** Confirm whether dipyridamole is prescribed as **monotherapy** or as a **fixed-dose combination with aspirin** (where GI bleeding vigilance relates to aspirin, not vitamin D3).
- **Special Populations:** Patients with hypophosphatemic disorders, primary hyperparathyroidism, hypercalciuria, nephrolithiasis, or taking active vitamin D analogs (e.g., calcitriol) should discuss calcium, phosphate, and `25(OH)D` monitoring with their physician.
- **No Personal Dosing Advice:** Do not start high-dose cholecalciferol or alter prescription dipyridamole without consulting a physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_dipyridamole",
  "pair_a": "Vitamin D3",
  "pair_b": "Dipyridamole",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Dipyridamole",
  "name_en": "Vitamin D3 + Dipyridamole",
  "subtitle_fr": "Aucune interaction cliniquement établie ; revue médicale standard si dipyridamole en prescription ou associé à l'aspirine.",
  "subtitle_en": "No clinically established interaction; routine prescriber review advised for Rx dipyridamole or aspirin combinations.",
  "verdict_fr": "Neutre (sévérité 1/4). Aucune étude clinique humaine ni base pharmacologique de référence ne démontre d'interaction pharmacocinétique ou pharmacodynamique indésirable significative entre la vitamine D3 (cholécalciférol) et le dipyridamole, ni de synergie clinique prouvée. Les recoupements décrits concernent des voies métaboliques théoriques (UGT1A, CYP3A4) ou des troubles spécifiques du métabolisme phosphocalcique, sans impact démontré lors d'une supplémentation nutritionnelle usuelle. La revue médicale reste recommandée car le dipyridamole est un antiagrégant sur ordonnance.",
  "verdict_en": "Neutral (severity 1/4). No human clinical study or reference pharmacology source establishes a clinically significant adverse pharmacokinetic or pharmacodynamic interaction between vitamin D3 (cholecalciferol) and dipyridamole, nor proven clinical synergy. Reported overlaps involve theoretical metabolic pathways (UGT1A, CYP3A4) or specific disorders of phosphate and mineral metabolism rather than routine nutritional supplementation. Prescriber or pharmacist review remains appropriate because dipyridamole is a prescription antiplatelet.",
  "mechanism_fr": "Le dipyridamole est éliminé surtout par O-glucuronoconjugaison hépatique (famille UGT1A) avec excrétion biliaire et oxydation mineure par le CYP3A4 (Km < 10 µM) ; son inhibition enzymatique in vitro reste faible (Ki ~2–12 µM) et peu susceptible de provoquer des interactions aux concentrations plasmatiques thérapeutiques. La 25-hydroxyvitamine D3 est également conjuguée par UGT1A4 et UGT1A3, mais aucune compétition clinique n'a été démontrée. L'inhibition modeste de la P-gp (AUC de la digoxine +13 % sur 24 h) et de la BCRP (IC50 6,4 µM) par le dipyridamole n'a pas d'incidence clinique attendue sur le cholécalciférol. Sur le plan pharmacodynamique, leurs cibles principales diffèrent (adénosine/AMPc contre récepteur nucléaire VDR).",
  "mechanism_en": "Dipyridamole is eliminated mainly via hepatic O-glucuronidation (UGT1A family) with biliary excretion and minor CYP3A4 oxidation (Km < 10 µM); its in vitro CYP inhibition is weak (Ki ~2–12 µM) and unlikely to cause clinical DDIs at therapeutic Cmax. Separately, 25-hydroxyvitamin D3 undergoes glucuronidation primarily by human UGT1A4 and UGT1A3, with no clinical evidence of metabolic competition. Dipyridamole's modest P-gp inhibition (digoxin AUC +13% over 24 h) and BCRP inhibition (IC50 6.4 µM) are not expected to alter cholecalciferol disposition meaningfully. Pharmacodynamically, their primary targets diverge (adenosine/cAMP pathways versus nuclear vitamin D receptor signaling).",
  "clinical_evidence_fr": "Aucun essai randomisé n'évalue l'association vitamine D3 + dipyridamole sur les événements vasculaires ou le risque hémorragique. Chez 64 adultes présentant une fuite rénale idiopathique de phosphate, le dipyridamole (75 mg 4×/j sur >12 mois) a normalisé une 1,25(OH)2D élevée chez 28 patients en remontant la phosphorémie (PMID 9644637), alors que chez 6 enfants atteints d'hypophosphatémie liée à l'X (12 semaines), aucun effet n'a été observé (PMID 11095012). Chez 23 patients explorés pour hyperparathyroïdie primaire, la réserve coronaire sous dipyridamole corrélait à la 1,25(OH)2D (R = 0,8, p < 0,01) mais pas à la 25(OH)D (PMID 23151909). Enfin, chez 440 patients diabétiques sous bithérapie aspirine + inhibiteur P2Y12 (hors dipyridamole), le déficit sévère en vitamine D s'associait à une réactivité ADP accrue (OR ajusté 1,76 ; PMID 31176855).",
  "clinical_evidence_en": "No randomized trial tests cholecalciferol combined with dipyridamole for vascular outcomes or bleeding risk. In 64 adults with idiopathic renal phosphate leak, oral dipyridamole (75 mg four times daily, >12 months) normalized elevated baseline 1,25(OH)2D in 28 patients alongside higher serum phosphorus (PMID 9644637), whereas a 12-week study in 6 children with X-linked hypophosphatemia showed no change in phosphate or 1,25(OH)2D (PMID 11095012). In 23 patients with suspected primary hyperparathyroidism, dipyridamole coronary flow reserve correlated with 1,25(OH)2D (R = 0.8, p < 0.01) but not with 25(OH)D (PMID 23151909). Separately, in 440 diabetic patients on non-dipyridamole dual antiplatelet therapy, severe vitamin D deficiency correlated with higher ADP-mediated platelet reactivity (adjusted OR 1.76; PMID 31176855).",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien uniquement (aucun conseil posologique individuel). Signalez systématiquement toute prise de vitamine D3, surtout à forte dose, en cas de traitement par dipyridamole. Vérifiez s'il s'agit de dipyridamole seul ou d'une association fixe avec l'aspirine, dont la surveillance hémorragique digestive relève de l'aspirine. En cas de trouble phosphocalcique, d'hypercalciurie, de lithiase rénale ou de traitement par analogue actif (comme le calcitriol), un suivi biologique (calcémie, phosphorémie, 25(OH)D) doit être discuté avec le médecin. Ne modifiez jamais un traitement antiagrégant sans avis médical.",
  "guidance_en": "For physician or pharmacist discussion only (no personal dosing advice). Disclose any vitamin D3 supplementation—especially high-dose regimens—when taking prescription dipyridamole. Confirm whether dipyridamole is prescribed alone or in a fixed-dose combination with aspirin, as gastrointestinal bleeding precautions stem primarily from aspirin. Individuals with renal phosphate wasting, primary hyperparathyroidism, hypercalciuria, nephrolithiasis, or taking active vitamin D analogs (such as calcitriol) should ask their physician about monitoring serum calcium, phosphate, and 25(OH)D. Never start, stop, or adjust prescription antiplatelet therapy without medical supervision.",
  "pmids": [
    "9644637",
    "11095012",
    "23151909",
    "19467820",
    "24641623",
    "12545143",
    "16247709",
    "31176855"
  ],
  "refs": [
    {
      "label": "Prié D et al., J Am Soc Nephrol 1998 — Dipyridamole, renal phosphate leak & 1,25(OH)2D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9644637/"
    },
    {
      "label": "Seikaly MG et al., Pediatr Nephrol 2000 — Dipyridamole & 1,25(OH)2D in XLH",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11095012/"
    },
    {
      "label": "Capitanio S et al., Eur J Nucl Med Mol Imaging 2013 — 1,25(OH)2D & dipyridamole CFR",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23151909/"
    },
    {
      "label": "Zhang ZY et al., J Pharm Biomed Anal 2009 — Dipyridamole CYP3A4 & UGT1A DDI assessment",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19467820/"
    },
    {
      "label": "Wang Z et al., Endocrinology 2014 — Human UGT1A4/UGT1A3 & 25(OH)D3 glucuronidation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24641623/"
    },
    {
      "label": "Verstuyft C et al., Clin Pharmacol Ther 2003 — Dipyridamole P-gp inhibition in humans",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12545143/"
    }
  ]
}
```