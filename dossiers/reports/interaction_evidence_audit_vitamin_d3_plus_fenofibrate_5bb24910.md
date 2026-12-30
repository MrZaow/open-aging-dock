<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_fenofibrate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Evidence Verdict: `NEUTRAL` (Severity 1/4)

Combining **vitamin D3 (cholecalciferol, OTC)** with **fenofibrate (Rx PPARα agonist)** shows **no established direct adverse pharmacokinetic (PK) or pharmacodynamic (PD) interaction** in human clinical pharmacology data or FDA-approved labeling. While observational data suggest baseline vitamin D status may accompany stronger pleiotropic cardiometabolic responses to fenofibrate, randomized controlled trials have **not** confirmed therapeutic synergy or clinically significant adverse interaction.

### 1. Pharmacokinetic Profile (PK)
- **Non-overlapping clearance:** Fenofibrate is a prodrug rapidly hydrolyzed by tissue and plasma esterases into active **fenofibric acid** (~99% albumin-bound; half-life ~20 h), eliminated predominantly renally (~60% urine, ~25% feces).
- **Glucuronidation pathway:** Human liver microsome and recombinant enzyme assays identify **UGT2B7** as the primary isoform glucuronidating fenofibric acid, with lesser roles for UGT1A9 and UGT1A3 (PMID `19661212`).
- **CYP450 profile:** Fenofibrate is **not** a CYP3A4 substrate and does not inhibit CYP3A4, CYP2D6, CYP2E1, or CYP1A2 in vitro. In primary human hepatocytes, fenofibric acid moderately induced CYP3A4 (2–3× activity) and CYP2C8 (3–6× activity) and weakly induced UGT1A1, independently of PXR activation (PMID `15771232`). Cholecalciferol undergoes hepatic 25-hydroxylation, renal 1α-hydroxylation (CYP27B1), and CYP24A1 catabolism, with no clinically demonstrated competitive PK conflict with fenofibric acid.
- **No malabsorption effect:** Unlike **bile acid sequestrants** (e.g., cholestyramine, colestipol), fenofibrate does not sequester or impair gut absorption of fat-soluble vitamin D3.
- **Food timing:** Cholecalciferol absorbs better with dietary fat; older fenofibrate formulations also require meals, whereas newer tablet formulations may be taken with or without food.

### 2. Pharmacodynamic & Mechanistic Insights (PD)
- **FGF23/PPARα axis (preclinical):** In UMR106 rat osteoblast-like cells, PPARα agonists including fenofibrate suppressed **FGF23**—a bone-derived hormone inhibiting renal 1,25(OH)₂D₃ synthesis—partly via AMPK-mediated suppression of store-operated Ca²⁺ entry (PMID `32189072`). Human clinical relevance remains unproven.
- **Classic safety separation:** Major Rx interaction warnings for fenofibrate concern coumarin anticoagulants, statins (myopathy/rhabdomyolysis), colchicine, bile acid resins, and nephrotoxic immunosuppressants—not nutritional vitamin D3. Excessive vitamin D3 independently causes hypercalcemia/nephrocalcinosis; baseline kidney health matters because fenofibrate is renally cleared and can reversibly raise serum creatinine.

### 3. Human Clinical Evidence Summary
- **Vitamin D status & fenofibrate response (PMID `33098674`):** A 6-month non-randomized matched study in 61 women with atherogenic dyslipidemia taking micronized fenofibrate 200 mg/day compared vitamin D-naive insufficient women (group A), deficient women receiving vitamin D preparations (group B), and vitamin D-replete women (group C). Only groups B and C improved insulin sensitivity, lowered uric acid and hsCRP, and raised 25(OH)D; group A had weaker HDL-C/triglyceride shifts and increased homocysteine. Limitations: small sample, single sex, non-randomized.
- **Mixed effects on serum 25(OH)D:**
  - *Wilczek et al., 1993 (PMID `8269466`, n = 29; 19 on Lipanthyl 300 mg/day, 6 months):* Lower plasma 25(OH)D with higher 1,25(OH)₂D₃.
  - *Makariou et al., 2012 (PMID `22431864`, n = 60, 3-month RCT):* Rosuvastatin 10 mg + fenofibrate 200 mg raised 25(OH)D by 64%, similar to rosuvastatin 40 mg alone (+53%) and rosuvastatin + omega-3 (+61%).
  - *Makariou et al., 2015 (PMID `27418762`, n = 44, 3 months):* Add-on fenofibrate 200 mg/day to statins yielded a non-significant +13% 25(OH)D shift.
- **Cardiometabolic context (PMID `25524951`):** In an observational FIELD trial analysis (type 2 diabetes), baseline 25(OH)D <50 nmol/L independently predicted macrovascular events (23% risk difference per 50 nmol/L 25(OH)D difference, P = 0.007), though causality and any specific interaction with fenofibrate remain unproven.

### 4. Clinical Safety Framing (Rx Discussion Only)
Because fenofibrate is a prescription medication, patients should **discuss vitamin D3 supplementation with their prescribing physician or pharmacist** rather than self-adjusting therapy. Confirm formulation-specific meal instructions, review co-medications (especially statins, warfarin, and colchicine), and let the clinician decide whether renal function, 25(OH)D, or serum calcium monitoring is warranted.

```json
{
  "id": "vitamin_d3_plus_fenofibrate",
  "pair_a": "Vitamin D3",
  "pair_b": "Fenofibrate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Fénofibrate",
  "name_en": "Vitamin D3 + Fenofibrate",
  "subtitle_fr": "Absence d'interaction directe établie ; statut en vitamine D potentiellement associé à la réponse cardiométabolique.",
  "subtitle_en": "No established direct drug interaction; baseline vitamin D status may relate to cardiometabolic response.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique indésirable directe cliniquement établie n'existe entre la vitamine D3 (cholécalciférol) et le fénofibrate. À la différence des résines chélatrices des acides biliaires, le fénofibrate n'altère pas l'absorption intestinale des vitamines liposolubles. Les données humaines sur l'évolution du taux de 25(OH)D restent contrastées selon les études, et une petite étude non randomisée suggère qu'un statut vitaminique D suffisant s'accompagne de réponses cardiométaboliques plus marquées sous fénofibrate, sans preuve d'essai randomisé démontrant une synergie thérapeutique.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): there is no established direct adverse pharmacokinetic or pharmacodynamic interaction between vitamin D3 (cholecalciferol) and fenofibrate. Unlike bile acid sequestrants, fenofibrate does not bind or impair intestinal absorption of fat-soluble vitamins. Human studies report mixed changes in serum 25(OH)D concentrations, and one small non-randomized study suggests sufficient vitamin D status may accompany stronger pleiotropic cardiometabolic responses to fenofibrate, without randomized controlled trial proof of therapeutic synergy.",
  "mechanism_fr": "Le fénofibrate est un promédicament hydrolysé par les estérases en acide fénofibrique (lié à ~99 % à l'albumine), inactivé surtout par glucuronoconjugaison via UGT2B7 (et secondairement UGT1A9/UGT1A3) puis éliminé par voie rénale. Il ne dépend pas du CYP3A4 et n'inhibe pas fortement CYP3A4, CYP2D6, CYP2E1 ou CYP1A2 in vitro, bien qu'une induction modérée de CYP3A4/CYP2C8 et faible d'UGT1A1 soit observée sur hépatocytes humains. La vitamine D3 subit une hydroxylation hépatique et rénale (CYP27B1) et une dégradation via CYP24A1, sans chevauchement compétitif majeur démontré avec l'acide fénofibrique. Sur le plan pharmacodynamique, un travail préclinique (cellules UMR106 de rat) indique que l'activation de PPARα par le fénofibrate réduit l'expression de FGF23, frein physiologique de la synthèse rénale de 1,25(OH)2D3, mais la portée clinique de cet axe reste incertaine.",
  "mechanism_en": "Fenofibrate is a prodrug rapidly hydrolyzed by esterases to fenofibric acid (~99% albumin-bound), primarily inactivated by glucuronidation via UGT2B7 (with minor UGT1A9/UGT1A3 contributions) and cleared renally. It is not a CYP3A4 substrate and does not inhibit CYP3A4, CYP2D6, CYP2E1, or CYP1A2 in vitro, although human hepatocyte assays show moderate CYP3A4/CYP2C8 and weak UGT1A1 induction. Vitamin D3 undergoes hepatic 25-hydroxylation, renal 1α-hydroxylation (CYP27B1), and CYP24A1 catabolism, with no demonstrated clinically relevant metabolic conflict with fenofibric acid. Mechanistically, preclinical rat osteoblast-like cell data (UMR106) show PPARα agonists including fenofibrate down-regulate FGF23—a physiological inhibitor of renal 1,25(OH)2D3 synthesis—offering a plausible hypothesis for active vitamin D shifts, though human clinical relevance remains unconfirmed.",
  "clinical_evidence_fr": "Les études cliniques directes restent limitées et hétérogènes. Dans une étude comparative non randomisée de 6 mois (n = 61 femmes avec dyslipidémie athérogène sous fénofibrate 200 mg/j ; PMID 33098674), seules les patientes ayant un statut normal ou supplémentées en vitamine D ont montré une hausse de la 25(OH)D, une amélioration de la sensibilité à l'insuline et une baisse de la hsCRP et de l'acide urique, tandis que le groupe insuffisant non supplémenté présentait une réponse lipidique moindre et une hausse de l'homocystéine. À l'inverse, une étude plus ancienne (n = 29 ; PMID 8269466) rapportait une baisse de 25(OH)D avec hausse de 1,25(OH)2D3 sous fénofibrate (n = 19), un essai avec rosuvastatine + fénofibrate observait +64 % de 25(OH)D similaire à la statine forte dose seule (+53 % ; PMID 22431864), et l'ajout de fénofibrate à une statine restait neutre (+13 %, NS ; PMID 27418762).",
  "clinical_evidence_en": "Direct human clinical evidence is limited and heterogeneous. In a 6-month non-randomized matched study of 61 women with atherogenic dyslipidemia taking micronized fenofibrate 200 mg/day (PMID 33098674), only women with normal vitamin D status or receiving vitamin D preparations achieved improved insulin sensitivity, lower uric acid and hsCRP, and higher 25(OH)D, whereas unsupplemented insufficient women showed weaker HDL-C/triglyceride shifts and increased homocysteine. Earlier data (n = 29; PMID 8269466) instead noted lower 25(OH)D and higher 1,25(OH)2D3 in 19 patients on Lipanthyl. In mixed dyslipidemia trials, rosuvastatin plus fenofibrate raised 25(OH)D by 64%—comparable to high-dose rosuvastatin alone (+53%; PMID 22431864)—while add-on fenofibrate to statin therapy produced no statistically significant change (+13%, NS; PMID 27418762). No RCT confirms synergy.",
  "guidance_fr": "Discutez toute prise de vitamine D3 avec votre médecin ou votre pharmacien si vous prenez du fénofibrate (médicament sur ordonnance), notamment en cas d'insuffisance rénale, d'hypercalcémie, de lithiase urinaire ou de coprescription (statine, anticoagulant coumarinique, colchicine). Aucune adaptation systématique du fénofibrate n'est recommandée du seul fait d'un apport nutritionnel en vitamine D3. Vérifiez auprès du pharmacien si votre formulation de fénofibrate doit être prise avec un repas (la vitamine D3, liposoluble, s'absorbe mieux avec un repas contenant des lipides). Un suivi biologique (fonction rénale sous fénofibrate, 25(OH)D et calcémie en cas de supplémentation à forte dose) peut être évalué par le médecin prescripteur.",
  "guidance_en": "Discuss any vitamin D3 supplementation with your physician or pharmacist if you take prescription fenofibrate, especially with impaired kidney function, hypercalcemia, kidney stones, or co-medications (statins, coumarin anticoagulants, colchicine). No routine dose adjustment of fenofibrate is warranted solely because of nutritional vitamin D3 intake. Ask your pharmacist whether your specific fenofibrate formulation should be taken with food; vitamin D3 is fat-soluble and generally absorbs better with a meal containing dietary fat. Periodic clinical monitoring—including renal function for fenofibrate, and serum calcium plus 25(OH)D when high-dose vitamin D is prescribed—should be determined by the prescribing clinician.",
  "pmids": [
    "33098674",
    "22431864",
    "27418762",
    "8269466",
    "25524951",
    "32189072",
    "19661212",
    "15771232"
  ],
  "refs": [
    {
      "label": "Krysiak et al. 2021 — Vitamin D status & fenofibrate (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33098674/"
    },
    {
      "label": "Makariou et al. 2012 — Rosuvastatin + fenofibrate & 25(OH)D (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22431864/"
    },
    {
      "label": "Makariou et al. 2015 — Add-on fenofibrate & 25(OH)D (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27418762/"
    },
    {
      "label": "Wilczek et al. 1993 — Fibrates & vitamin D metabolites (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8269466/"
    },
    {
      "label": "Tojcic et al. 2009 — Fenofibric acid glucuronidation by UGTs (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19661212/"
    },
    {
      "label": "DailyMed — Fenofibrate FDA-approved labeling (NLM)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?labeltype=all&query=fenofibrate"
    }
  ]
}
```