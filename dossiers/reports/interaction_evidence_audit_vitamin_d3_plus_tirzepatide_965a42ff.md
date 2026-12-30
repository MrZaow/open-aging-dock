<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tirzepatide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 (Cholecalciferol) + Tirzepatide

**Classification:** `NEUTRAL` (Severity: **1 / 4** — no established direct drug-drug interaction; standard nutritional monitoring advised).

### 1. Pharmacokinetic Profile (ADME, Enzymes/Transporters, Gastric Emptying)
- **Metabolism & transporters:** Tirzepatide is a peptide-derived dual GIP/GLP-1 receptor agonist modified for prolonged half-life with minimal metabolism and renal excretion; Min et al. (2025, PMID 40330819) report that clinically significant drug-metabolizing enzyme- and transporter-mediated DDIs have not been reported with approved GLP-1 RAs or tirzepatide.
- **Gastric emptying & absorption:** Tirzepatide delays gastric emptying and slows small-intestinal motility—effects that diminish with tachyphylaxis during prolonged treatment (Jalleh et al., 2024, PMID 39418085). Clinically meaningful exposure changes from delayed gastric emptying have mainly been observed for oral hormonal contraceptives with tirzepatide (PMID 40330819). Although slowed motility can reduce postprandial chylomicron formation and triglyceride absorption, no human PK study demonstrates clinically significant malabsorption of oral cholecalciferol.
- **Intake & GI tolerability:** Appetite suppression, lower dietary diversity/fat intake, and prolonged nausea, vomiting, or diarrhea can indirectly contribute to micronutrient vulnerability, including vitamin D (Simancas-Racines et al., 2026, PMID 42382663).

### 2. Pharmacodynamic & Clinical Evidence
- **No direct RCT synergy or antagonism:** No randomized controlled trial has evaluated vitamin D3 co-supplementation specifically with tirzepatide for glycemic control, weight loss, or fracture prevention.
- **Vitamin D deficiency signal (class-level):** In a retrospective U.S. claims cohort of 461,382 adults newly initiating GLP-1 RAs between July 2017 and December 2021 (prior to tirzepatide approval), newly diagnosed nutritional deficiencies occurred in 12.7% at 6 months and 22.4% at 12 months; vitamin D deficiency was the most frequent (7.5% at 6 months; 13.6% at 12 months) (Scott Butsch et al., 2025, PMID 40584822). These observational data cannot prove direct drug causality. A dual-incretin narrative review extends this monitoring framework to tirzepatide (PMID 42382663).
- **Bone mineral density context:** In a matched DXA cohort (255 semaglutide or tirzepatide users vs 255 controls; median 17-month follow-up, 5% median weight loss), weight loss correlated with total hip (r = 0.32) and femoral neck (r = 0.17) BMD decline (both P < 0.01); non-diabetic users showed greater annualized total hip BMD loss than controls (-1% vs -0.6%, P = 0.04) (Liu et al., 2026, PMID 41655226).
- **Calcium homeostasis & conditional hypercalcemia:** Dimassi et al. (2026, PMID 43210697) conclude that human evidence does not establish a consistent direct disturbance of calcium, phosphate, or PTH during GLP-1-based therapy or tirzepatide. However, isolated case reports describe hypercalcemia in high-risk contexts. Notably, Iqbal et al. (2026, PMID 42504310) reported severe symptomatic hypercalcemia one month after starting tirzepatide in a 75-year-old woman with CKD and post-surgical hypoparathyroidism taking **alfacalcidol** (a prescription active vitamin D analog, not OTC cholecalciferol), calcium carbonate, and bendroflumethiazide. Causality is not established, but volume depletion from GI side effects plus high-dose vitamin D or calcium can compound hypercalcemia risk.

### 3. Safety Limits & Medical Framing
- The **EFSA NDA Panel (2023, PMID 37560437)** maintains a tolerable upper intake level (UL) for vitamin D of **100 µg/day (4,000 IU/day)** in adults (including pregnant/lactating women) and adolescents aged 11–17 years, based on persistent hypercalciuria as the critical endpoint (LOAEL 250 µg/day, uncertainty factor 2.5).
- **Strictly for physician/pharmacist discussion:** Tirzepatide is a prescription medicine. Patients should never self-adjust tirzepatide or start high-dose vitamin D regimens without medical oversight. Discuss baseline/follow-up 25(OH)D testing (plus serum calcium/renal function in CKD, thiazide diuretic use, concomitant calcium supplements, active vitamin D analogs, or prolonged GI fluid loss) with the prescribing physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_tirzepatide",
  "pair_a": "Vitamin D3",
  "pair_b": "Tirzepatide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Tirzépatide",
  "name_en": "Vitamin D3 + Tirzepatide",
  "subtitle_fr": "Aucune interaction directe établie ; suivi nutritionnel 25(OH)D et vigilance sur les fortes doses à discuter avec le médecin.",
  "subtitle_en": "No direct interaction established; discuss 25(OH)D monitoring and avoiding excessive doses with your physician.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement établie n'existe entre la vitamine D3 (cholécalciférol) à dose standard et le tirzépatide. Les deux sont généralement compatibles. Toutefois, les pertes de poids induites par les incrétinomimétiques s'accompagnent fréquemment d'un déficit en vitamine D dans les études observationnelles, tandis que les fortes doses (>100 µg / 4 000 UI/j, UL EFSA) ou l'association à des facteurs de risque (insuffisance rénale, thiazidiques, calcium, analogues actifs) justifient un suivi médical. Tout ajustement ou supplémentation doit être discuté avec le médecin ou le pharmacien.",
  "verdict_en": "No direct clinically established pharmacokinetic or pharmacodynamic interaction exists between standard-dose OTC vitamin D3 (cholecalciferol) and tirzepatide. The combination is generally considered compatible. However, observational data show frequent vitamin D deficiency during incretin-based weight loss, while excessive doses (>100 µg / 4,000 IU/day EFSA upper limit) or high-risk cofactors (CKD, thiazide diuretics, calcium supplements, or active vitamin D analogs) warrant clinical caution. Any testing or supplementation plan should be discussed strictly with a physician or pharmacist.",
  "mechanism_fr": "Le tirzépatide est un agoniste double GIP/GLP-1 peptidique à métabolisme et excrétion rénale minimes, sans interaction enzymatique ni via les transporteurs cliniquement démontrée. Son principal mécanisme d'interaction repose sur le ralentissement de la vidange gastrique et de la motricité intestinale (atténué par tachyphylaxie au long cours), pouvant réduire la formation postprandiale de chylomicrons et l'absorption lipidique, mais aucune malabsorption clinique du cholécalciférol n'est prouvée. Indirectement, la baisse d'appétit, d'apport lipidique et les troubles digestifs peuvent favoriser un déficit nutritionnel. À l'inverse, un excès de vitamine D (ou un analogue actif tel que l'alfacalcidol) accroît l'absorption calcique, ce qui peut majorer un risque d'hypercalcémie en cas de déshydratation digestive, d'insuffisance rénale ou de diurétique thiazidique.",
  "mechanism_en": "Tirzepatide is a peptide dual GIP/GLP-1 receptor agonist with minimal metabolism and renal excretion and no clinically significant enzyme- or transporter-mediated DDIs reported. Its primary mechanistic interaction pathway is delayed gastric emptying and slowed small-intestinal motility (subject to tachyphylaxis over time). Although this reduces postprandial chylomicron formation and triglyceride absorption, no human PK study confirms clinically relevant cholecalciferol malabsorption. Indirectly, reduced caloric/fat intake and GI adverse effects may contribute to lower vitamin D status. Conversely, excessive vitamin D (or active analogs such as alfacalcidol) increases intestinal calcium absorption, raising conditional hypercalcemia risk during GI volume depletion, CKD, or thiazide diuretic use.",
  "clinical_evidence_fr": "Aucun essai randomisé n'a évalué une synergie directe entre vitamine D3 et tirzépatide. Dans une cohorte rétrospective (461 382 adultes sous agonistes GLP-1 entre 2017 et 2021, avant le lancement du tirzépatide), le déficit en vitamine D était la carence la plus fréquente : 7,5 % à 6 mois et 13,6 % à 12 mois (sans preuve de causalité directe). Dans une cohorte DXA (255 patients sous sémaglutide ou tirzépatide vs 255 témoins, suivi médian 17 mois), la perte de poids corrélait à une baisse de densité osseuse de hanche totale (r = 0,32), plus marquée chez les non-diabétiques (-1 % vs -0,6 %, p = 0,04). Les données sur la calcémie ne montrent pas de perturbation directe constante ; un cas d'hypercalcémie sévère sous tirzépatide concernait l'alfacalcidol (analogue actif, non la D3 OTC) avec calcium, bendrofluméthiazide et insuffisance rénale chronique.",
  "clinical_evidence_en": "No randomized trial has tested direct clinical synergy between vitamin D3 and tirzepatide. In a retrospective claims cohort of 461,382 adults starting GLP-1 RAs (2017–2021, prior to tirzepatide launch), vitamin D deficiency was the most frequent newly diagnosed deficiency: 7.5% at 6 months and 13.6% at 12 months (observational; causality unproven). In a matched DXA cohort (255 semaglutide/tirzepatide users vs 255 controls, median 17 months), weight loss correlated with total hip BMD decline (r = 0.32), with greater annualized loss in non-diabetic users (-1% vs -0.6%, P = 0.04). Reviews show no consistent direct calcium/PTH disturbance; one severe hypercalcemia case report with tirzepatide involved prescription alfacalcidol (not OTC D3) alongside calcium carbonate, bendroflumethiazide, and CKD.",
  "guidance_fr": "Discutez systématiquement de la vitamine D3 avec le médecin prescripteur ou le pharmacien avant d'initier ou de modifier une supplémentation sous tirzépatide (médicament sur ordonnance). Ne modifiez jamais la dose de tirzépatide sans avis médical. Un dosage biologique de la 25(OH)D peut être envisagé pour guider un apport adapté, notamment en cas de perte de poids rapide, d'apports alimentaires réduits ou de risque osseux. Ne dépassez pas sans supervision médicale la limite supérieure tolérable EFSA de 100 µg/j (4 000 UI/j) chez l'adulte (risque d'hypercalciurie). Signalez tout apport calcique, analogue actif (ex. alfacalcidol), thiazidique, insuffisance rénale ou vomissements/diarrhées prolongés pouvant exposer à une hypercalcémie ou déshydratation.",
  "guidance_en": "Always discuss vitamin D3 with the prescribing physician or pharmacist before starting or changing supplements while taking tirzepatide (a prescription medication). Never alter tirzepatide dosing without medical direction. Consider asking about baseline or follow-up 25(OH)D testing to address potential deficiency during rapid weight loss, reduced dietary intake, or bone-risk management. Without medical supervision, avoid exceeding the EFSA tolerable upper intake level of 100 µg/day (4,000 IU/day) for adults due to hypercalciuria risk. Flag concomitant calcium supplements, active vitamin D analogs (e.g., alfacalcidol), thiazide diuretics, chronic kidney disease, or prolonged nausea/vomiting/diarrhea, which warrant calcium and hydration review.",
  "pmids": [
    "40330819",
    "39418085",
    "40584822",
    "42382663",
    "41655226",
    "43210697",
    "42504310",
    "37560437"
  ],
  "refs": [
    {
      "label": "Min et al. (2025) - GLP-1/GIP RA PK & DDIs (PubMed 40330819)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40330819/"
    },
    {
      "label": "Jalleh et al. (2024) - Delayed gastric emptying with tirzepatide (PubMed 39418085)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39418085/"
    },
    {
      "label": "Scott Butsch et al. (2025) - GLP-1RA nutritional deficiencies cohort (PubMed 40584822)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40584822/"
    },
    {
      "label": "Dimassi et al. (2026) - Calcium, phosphate & PTH during GLP-1 therapy (PubMed 43210697)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43210697/"
    },
    {
      "label": "EFSA NDA Panel (2023) - Tolerable upper intake level for vitamin D (PubMed 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "EMA - Mounjaro (tirzepatide) EPAR",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/mounjaro"
    }
  ]
}
```