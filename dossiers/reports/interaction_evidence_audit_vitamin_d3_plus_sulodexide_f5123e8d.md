<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sulodexide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Verdict: NEUTRAL (Severity 1/4)

No pharmacokinetic (PK) or pharmacodynamic (PD) interaction has been documented in human clinical studies between **vitamin D3 (cholecalciferol, OTC)** and **sulodexide (Rx)**. Equally important, no human trial has demonstrated additive or synergistic efficacy from combining both agents, so `SYNERGY` would overstate the evidence. The accurate rating is **`NEUTRAL` (severity `1`)**, framed around routine physician or pharmacist review because sulodexide is a prescription antithrombotic agent.

### 1. Pharmacokinetic Assessment (CYP / Transporters / Absorption)

- **Cholecalciferol (Vitamin D3):** A fat-soluble secosteroid whose status depends on intestinal lipid absorption, hydroxylation, and catabolism involving **CYP3A4**, a key axis for drug–vitamin D interactions in older adults with polypharmacy (Kupisz-Urbańska et al., 2021, PMID 33920130).
- **Sulodexide:** A purified sulfated glycosaminoglycan mixture (~80% ± 8% low-molecular-weight heparin, ~5% ± 3% high-molecular-weight heparin, ~20% ± 8% dermatan sulfate; mean MW ~9 kDa) (Lewis et al., 2011, PMID 21872376; Harenberg, 1998, PMID 9436179). As a macromolecular carbohydrate polymer rather than a small-molecule CYP/P-gp substrate, it has no established CYP3A4 inhibition, induction, or metabolic overlap with vitamin D3.
- **Absorption check:** Sulodexide's increased intravascular lipolytic activity versus unfractionated heparin (Harenberg, 1998, PMID 9436179) does not mimic digestive lipase blockers (e.g., orlistat) that impair micellar absorption of fat-soluble vitamins.

### 2. Pharmacodynamic Assessment (Hemostasis & Mineral Balance)

- **Hemostasis / bleeding:** Sulodexide exerts antithrombotic and profibrinolytic actions (tPA release, lower fibrinogen) with reduced impact on global coagulation and bleeding parameters versus unfractionated heparin (Harenberg, 1998, PMID 9436179). Nutritional vitamin D3 intakes do not impair hemostasis or potentiate heparinoid bleeding risk.
- **No proven synergy:** Although both appear separately in diabetic kidney disease reviews, no factorial human RCT has evaluated co-administration for additive vascular or renal outcomes.
- **Independent calcium/renal risks:** Sulodexide is not linked to hypercalcemia, but chronic kidney disease (CKD) or thiazide diuretics independently raise hypercalcemia risk when vitamin D3 exceeds upper limits.

### 3. Human Clinical Evidence Summary

- **Direct pair search:** Live NCBI PubMed queries for `sulodexide` AND `vitamin D / cholecalciferol` retrieved two reviews—Dounousi et al. (2015, PMID 26676665) and Fernández Fernández et al. (2012, PMID 22805616)—both discussing diabetic nephropathy/kidney disease where sulodexide and vitamin D supplements appear separately as investigational adjuncts. Zero direct human PK interaction studies or combination RCTs exist.
- **SURVET RCT** (Andreozzi et al., *Circulation* 2015, n = 615, PMID 26408273): sulodexide 500 lipasemic units twice daily vs. placebo for 2 years after unprovoked VTE reduced recurrence (15/307 vs. 30/308; HR 0.49, 95% CI 0.27–0.92, P = 0.02), with **0 major bleeds** and **2 clinically relevant bleeds per arm**.
- **Chronic venous disease meta-analysis** (Bignamini & Matuška, *Adv Ther* 2020, PMID 31989486): overall adverse-event risk **3%** (95% CI 1–4%, n = 3,656); RR vs. placebo/heparan sulfate 1.31 (95% CI 0.74–2.32, I² = 0%, n = 270).
- **Type 2 diabetic nephropathy RCT** (Lewis et al., *Am J Kidney Dis* 2011, n = 1,056, PMID 21872376): sulodexide 200 mg/day did not lower albuminuria vs. placebo (16.5% vs. 18.4%).
- **EFSA NDA Panel** (*EFSA J* 2023, PMID 37560437): adult tolerable upper intake level (UL) retained at **100 µg VDE/day (4,000 IU)**, based on persistent hypercalciuria (LOAEL 250 µg/day; UF 2.5).

### 4. Clinical Guidance (Physician / Pharmacist Discussion Only)

All decisions involving Rx sulodexide belong strictly in discussion with the prescribing physician or pharmacist (never self-directed dosing changes):
- Disclose OTC vitamin D3 supplementation during medication reconciliation.
- Avoid exceeding **100 µg/day (4,000 IU)** without medical oversight and laboratory monitoring (25(OH)D, serum/urinary calcium).
- Review adjacent interaction risks: other anticoagulants/antiplatelets (with sulodexide), thiazide diuretics or CKD (hypercalcemia with excess vitamin D3), and CYP3A4-interacting drugs or fat-absorption inhibitors (altered vitamin D status).
- Seek prompt evaluation for unexpected bleeding or symptoms suggestive of excess calcium.

```json
{
  "id": "vitamin_d3_plus_sulodexide",
  "pair_a": "Vitamin D3",
  "pair_b": "Sulodexide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sulodexide",
  "name_en": "Vitamin D3 + Sulodexide",
  "subtitle_fr": "Absence d'interaction pharmacocinétique ou pharmacodynamique établie entre cholécalciférol (OTC) et sulodexide (Rx).",
  "subtitle_en": "No established pharmacokinetic or pharmacodynamic interaction between cholecalciferol (OTC) and sulodexide (Rx).",
  "verdict_fr": "Aucune interaction cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol) et le sulodexide. Aucune synergie clinique humaine n'est démontrée non plus à ce jour : la classification neutre reflète une compatibilité théorique et pratique aux doses nutritionnelles habituelles de vitamine D3. Comme le sulodexide reste un médicament antithrombotique sur prescription, toute association ou supplémentation à forte dose doit être validée avec le médecin ou le pharmacien.",
  "verdict_en": "No clinically meaningful interaction is documented between vitamin D3 (cholecalciferol) and sulodexide. Likewise, no proven human clinical synergy exists for the pair: the neutral classification reflects theoretical and practical compatibility at routine nutritional vitamin D3 intakes. Because sulodexide is a prescription antithrombotic glycosaminoglycan, concurrent supplementation—especially at high doses—should be confirmed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Leurs voies pharmacologiques sont distinctes. Le cholécalciférol est liposoluble et principalement métabolisé par des enzymes hépatiques et rénales (dont le CYP3A4 impliqué dans certaines interactions médicamenteuses liées à la vitamine D). Le sulodexide est un mélange macromoléculaire de glycosaminoglycanes sulfatés (~80 % d'héparine de bas poids moléculaire, ~20 % de dermatane sulfate, masse moyenne ~9 kDa) sans dépendance documentée au CYP3A4 ni inhibition connue de l'absorption lipidique intestinale. Son activité lipolytique plasmatique ne reproduit pas le blocage des lipases digestives. Sur le plan pharmacodynamique, il exerce un effet antithrombotique et profibrinolytique à faible risque hémorragique, non potentialisé par la vitamine D3 aux apports usuels.",
  "mechanism_en": "Their pharmacological pathways do not clinically overlap. Cholecalciferol is fat-soluble and handled via hepatic/renal hydroxylation and CYP3A4-related catabolism—a frequent locus of vitamin D drug interactions. Sulodexide is a macromolecular sulfated glycosaminoglycan mixture (~80% low-molecular-weight fast-moving heparin and ~20% dermatan sulfate, mean molecular weight ~9 kDa) without established CYP3A4 metabolism or interference with intestinal fat-soluble absorption; its intravascular lipolytic activity differs from digestive lipase inhibition. Pharmacodynamically, sulodexide provides antithrombotic and profibrinolytic activity with low bleeding impact, which routine vitamin D3 intakes do not potentiate.",
  "clinical_evidence_fr": "Aucun essai clinique randomisé ni aucune étude d'interaction pharmacocinétique chez l'humain n'a évalué spécifiquement l'association vitamine D3 + sulodexide. Deux revues sur la néphropathie diabétique (PMID 26676665 et 22805616) citent les deux composés séparément comme pistes adjuvantes aux résultats débattus, sans données d'association. L'essai randomisé SURVET (n = 615, PMID 26408273) confirme un risque hémorragique faible du sulodexide seul (0 hémorragie majeure, 2 saignements cliniquement pertinents sur 307 contre 2/308 sous placebo sur 2 ans). Une méta-analyse dans la maladie veineuse chronique (n = 3 656 pour la tolérance, PMID 31989486) estime le risque global d'effets indésirables à 3 % (IC 95 % : 1–4 %). Pour la vitamine D, l'EFSA (2023, PMID 37560437) fixe la limite supérieure de sécurité adulte à 100 µg/jour (4 000 UI).",
  "clinical_evidence_en": "No human randomized controlled trial or pharmacokinetic drug-interaction study has directly tested vitamin D3 combined with sulodexide. Two diabetic nephropathy reviews (PMID 26676665, 22805616) mention both agents separately among investigational adjuncts with mixed outcomes rather than combination therapy. For sulodexide alone, the multicenter SURVET RCT (n = 615, PMID 26408273) showed reduced VTE recurrence (HR 0.49, 95% CI 0.27–0.92) with 0 major bleeds and 2/307 vs 2/308 clinically relevant bleeds over 2 years. A chronic venous disease meta-analysis (PMID 31989486) reported a 3% overall adverse-event rate (95% CI 1–4%, n = 3,656). For vitamin D safety, EFSA (2023, PMID 37560437) sets the adult tolerable upper intake level at 100 µg/day (4,000 IU), driven by persistent hypercalciuria.",
  "guidance_fr": "Discussion avec le médecin prescripteur ou le pharmacien uniquement (aucune adaptation posologique autonome pour un traitement Rx). Aux doses nutritionnelles courantes, aucune précaution particulière liée au sulodexide n'est attendue, mais il convient de : signaler toute supplémentation en vitamine D3 lors du suivi médical ; éviter de dépasser la limite supérieure de sécurité de 100 µg/jour (4 000 UI) sans surveillance biologique (calcémie, calciurie, 25(OH)D) selon l'EFSA ; vérifier l'ensemble des co-médications (anticoagulants, antiagrégants majorant le risque hémorragique avec le sulodexide ; diurétiques thiazidiques ou insuffisance rénale exposant à une hypercalcémie sous vitamine D3). En cas de saignement inhabituel ou de signes d'excès calcique, consulter rapidement.",
  "guidance_en": "Frame all decisions through discussion with the prescribing physician or pharmacist only (no personal dosing adjustments for Rx therapy). At standard nutritional vitamin D3 intakes, no sulodexide-specific interaction is anticipated; however, patients should disclose OTC vitamin D3 use during routine care, avoid exceeding the EFSA adult upper intake level of 100 µg/day (4,000 IU) without medical monitoring (serum calcium, urinary calcium, 25(OH)D), and review the full medication list. That includes checking other antithrombotics or antiplatelets (bleeding risk with sulodexide) as well as thiazide diuretics or chronic kidney disease (hypercalcemia risk with excess vitamin D3). Seek prompt clinical evaluation for unusual bleeding or symptoms suggestive of excess calcium.",
  "pmids": [
    "26408273",
    "31989486",
    "21872376",
    "9436179",
    "26676665",
    "22805616",
    "37560437",
    "33920130"
  ],
  "refs": [
    {
      "label": "SURVET RCT: Sulodexide for Recurrent VTE (Andreozzi et al., Circulation 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26408273/"
    },
    {
      "label": "Sulodexide in Chronic Venous Disease Meta-Analysis (Bignamini et al., Adv Ther 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31989486/"
    },
    {
      "label": "Sulodexide in Type 2 Diabetic Nephropathy RCT (Lewis et al., Am J Kidney Dis 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21872376/"
    },
    {
      "label": "Sulodexide PK/PD & Therapeutic Review (Harenberg, Med Res Rev 1998)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9436179/"
    },
    {
      "label": "EFSA NDA Panel: Vitamin D Tolerable Upper Intake Level (EFSA J 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "Vitamin D Deficiency & Drug Interactions Review (Kupisz-Urbanska et al., Nutrients 2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33920130/"
    }
  ]
}
```