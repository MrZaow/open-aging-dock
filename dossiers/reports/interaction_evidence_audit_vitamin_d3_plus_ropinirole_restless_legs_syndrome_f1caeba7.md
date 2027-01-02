<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ropinirole_restless_legs_syndrome | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Ropinirole (Restless Legs Syndrome)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (benign; no established direct interaction)  
**Scope:** OTC×Rx clinical pharmacology audit — physician/pharmacist discussion framing only (no personal dosing advice).

### 1. Pharmacokinetic Assessment (Direct & Class Pathways)
No human pharmacokinetic drug–drug interaction study has evaluated cholecalciferol (vitamin D3) coadministered with ropinirole, and mechanistic overlap is minimal:
- **Ropinirole disposition (`PMID 11069211`):** Selective non-ergoline dopamine D2 agonist with ~50% oral bioavailability, low plasma protein binding, and ~6-hour elimination half-life. It is inactivated hepatically primarily via **CYP1A2** to inactive circulating metabolites. Clinically meaningful CYP1A2 inhibitors (e.g., ciprofloxacin) elevate plasma ropinirole concentrations, whereas the CYP1A2 substrate theophylline did not interact.
- **Vitamin D3 disposition:** Cholecalciferol undergoes hepatic 25-hydroxylation (primarily CYP2R1/CYP27A1, with minor CYP3A4 contribution), renal 1α-hydroxylation (CYP27B1), and catabolism mainly via CYP24A1 and CYP3A4. CYP1A2 is not a primary pathway for physiological vitamin D metabolism, and routine cholecalciferol repletion is not an established inhibitor or inducer of CYP1A2.
- **Absorption / transport:** No gastrointestinal chelation, binding competition, or clinically established P-gp conflict links oral vitamin D3 supplements with ropinirole.

### 2. Pharmacodynamic Assessment
- **Safety / adverse overlap:** No additive risk of bleeding, serotonin toxicity, electrolyte depletion, QT prolongation, hepatotoxicity, or renal injury at standard vitamin D3 intakes. Chronic excessive vitamin D intake causes hypercalcemia independently of ropinirole.
- **Proposed synergy vs. actual human evidence:** Reviews hypothesize links among vitamin D, vitamin D binding protein, calcium/phosphorus balance, iron homeostasis, and central dopaminergic signaling (`PMID 37034443`). However, this remains mechanistic rather than clinically confirmed synergy.

### 3. Clinical Evidence Hierarchy
- **Direct pair (Vitamin D3 + Ropinirole):** Zero randomized controlled trials or dedicated PK interaction cohorts. Only indirect reporting exists—notably a 2025 case report of a 61-year-old woman on long-term ropinirole (with gabapentin) who experienced RLS augmentation alongside low vitamin D levels (`PMID 41024912`), which cannot prove causation.
- **Observational association (Vitamin D & RLS):** A 2020 meta-analysis of 36 studies (n = 9,590) found lower serum vitamin D in RLS vs. controls (WMD −3.39 ng/mL; 95% CI −5.96 to −0.81; P = 0.010; I² = 86.2%), higher phosphorus (SMD 0.19; P = 0.011), and no difference in calcium (`PMID 32950014`). A 2025 meta-analysis (59 observational studies) confirmed lower serum vitamin D in both primary (P = 0.009) and secondary (P = 0.003) RLS (`PMID 40063620`).
- **Interventional trials (RCTs & meta-analyses):**
  - *Wali et al., 2019 (`PMID 30430372`, NCT02256215):* 12-week randomized, placebo-controlled trial (n = 35; 17 vitamin D 50,000 IU weekly vs. 18 placebo) showed **no significant reduction** in mean IRLSSG severity score versus placebo.
  - *González-Parejo et al., 2024 (`PMID 39064758`):* Systematic review of 10 RCTs (n = 482) concluded vitamin D supplementation did **not** yield significant RLS benefits (half of included trials carried high risk of bias).
  - *Xu et al., 2025 (`PMID 40063620`):* Analysis including 4 vitamin RCTs reported oral vitamin D did **not** significantly improve RLS symptoms (P = 0.05), contrasting with exploratory positive signals for vitamin B6, C, or E in specific subsets.

### 4. Clinical Context & Physician Discussion Points
- **No reason to forbid physiological repletion, no basis to promise synergy:** Testing serum 25(OH)D and correcting documented deficiency is reasonable supportive care for bone and overall health (`PMID 37034443`), while keeping total daily intake within established safety limits (adult NIH ODS tolerable upper intake level: 4,000 IU / 100 mcg per day from all sources unless medically supervised).
- **Important Rx context — AASM 2025 RLS Guideline (`PMID 39324694`):** In adults with RLS, the AASM **suggests against the standard use of ropinirole** (conditional recommendation, moderate certainty) because of long-term adverse effects, particularly **augmentation**. The guideline also issues a good practice statement to regularly check **serum ferritin and transferrin saturation**. Patients should never alter or stop ropinirole abruptly on their own, and should review vitamin D status, iron studies, and long-term therapy options with their prescribing physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_ropinirole_restless_legs_syndrome",
  "pair_a": "Vitamin D3",
  "pair_b": "Ropinirole (restless legs syndrome)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Ropinirole (SJSR)",
  "name_en": "Vitamin D3 + Ropinirole (Restless Legs Syndrome)",
  "subtitle_fr": "Absence d'interaction pharmacocinétique établie ; statut vitaminique D à surveiller sans preuve RCT de synergie clinique dans le SJSR.",
  "subtitle_en": "No established pharmacokinetic interaction; vitamin D deficiency is common in RLS, but RCTs show no proven synergy with ropinirole.",
  "verdict_fr": "NEUTRE (Sévérité 1/4) — Aucune interaction pharmacocinétique ou pharmacodynamique indésirable établie chez l'humain entre la vitamine D3 (cholécalciférol) et le ropinirole. Toutefois, aucune étude clinique n'a démontré de synergie directe lors de la co-administration pour le syndrome des jambes sans repos (SJSR). Bien que la carence en vitamine D soit fréquente chez les patients SJSR et mérite d'être corrigée pour la santé globale, les essais randomisés ne confirment pas d'amélioration symptomatique significative par supplémentation seule. La pertinence du ropinirole lui-même doit être rediscutée avec le médecin prescripteur compte tenu du risque d'augmentation.",
  "verdict_en": "NEUTRAL (Severity 1/4) — There is no established pharmacokinetic or adverse pharmacodynamic interaction in humans between vitamin D3 (cholecalciferol) and ropinirole. However, no clinical trial has demonstrated direct therapeutic synergy from combining them for restless legs syndrome (RLS). Although low vitamin D status is consistently observed in RLS and warrants evaluation and correction for general health, randomized trials and meta-analyses have not confirmed significant RLS symptom improvement from supplementation alone. Because ropinirole is a prescription dopamine agonist carrying long-term augmentation risk, its ongoing role should be reviewed with the prescribing clinician.",
  "mechanism_fr": "Le ropinirole (agoniste dopaminergique D2 non ergolinique, biodisponibilité ~50 %, demi-vie ~6 h, faible liaison aux protéines plasmatiques) est principalement éliminé par métabolisme hépatique via le CYP1A2 en métabolites inactifs (PMID 11069211). La vitamine D3 (cholécalciférol) est activée par 25-hydroxylation (principalement CYP2R1/CYP27A1, puis CYP27B1) et catabolisée par CYP24A1 et CYP3A4, sans rôle significatif du CYP1A2 ni inhibition/induction clinique démontrée sur cette voie. Aucune chélation digestive ni compétition d'efflux P-gp pertinente n'est documentée. Sur le plan pharmacodynamique, la vitamine D module les voies calciques et potentiellement dopaminergiques, mais sans additivité nocive (saignement, sédation, QT ou syndrome sérotoninergique) ni preuve clinique d'amplification d'effet du ropinirole.",
  "mechanism_en": "Ropinirole is a selective non-ergoline dopamine D2 agonist (~50% oral bioavailability, ~6 h half-life, low plasma protein binding) cleared primarily via hepatic CYP1A2 metabolism to inactive metabolites (PMID 11069211). Vitamin D3 (cholecalciferol) undergoes 25-hydroxylation (mainly CYP2R1/CYP27A1, and renal 1alpha-hydroxylation via CYP27B1) and catabolism via CYP24A1 and CYP3A4, with negligible involvement of CYP1A2 and no established inhibition or induction of ropinirole clearance. No gastrointestinal chelation or clinically relevant P-gp interaction is documented. Pharmacodynamically, vitamin D influences calcium homeostasis and is hypothesized to affect dopaminergic and iron-related pathways, but shows no additive toxicity (bleeding, serotonin excess, or sedation) and no proven enhancement of ropinirole efficacy.",
  "clinical_evidence_fr": "Aucun essai clinique direct n'a évalué l'association vitamine D3 + ropinirole. Les méta-analyses observationnelles montrent des taux sériques de 25(OH)D plus bas dans le SJSR : sur 36 études (n = 9 590), la différence moyenne pondérée est de −3,39 ng/mL (IC 95 % : −5,96 à −0,81 ; P = 0,010 ; PMID 32950014), confirmée en 2025 dans le SJSR primaire (P = 0,009) et secondaire (P = 0,003 ; PMID 40063620). Cependant, les données interventionnelles restent négatives : un essai randomisé de 12 semaines (50 000 UI/semaine vs placebo, n = 35) n'a trouvé aucune amélioration du score IRLSSG (PMID 30430372), et les synthèses récentes de 2024 (10 ECR, n = 482 ; PMID 39064758) et 2025 (P = 0,05 ; PMID 40063620) ne confirment pas de bénéfice significatif. Un cas clinique 2025 évoque une hypovitaminose D concomitante lors d'un syndrome d'augmentation sous ropinirole, sans causalité démontrée (PMID 41024912).",
  "clinical_evidence_en": "No direct clinical trial has tested vitamin D3 added to ropinirole. Observational meta-analyses consistently show lower serum 25(OH)D in RLS: across 36 studies (n = 9,590), pooled levels were lower by WMD −3.39 ng/mL (95% CI −5.96 to −0.81; P = 0.010; PMID 32950014), echoed in 2025 for primary (P = 0.009) and secondary (P = 0.003) RLS (PMID 40063620). However, interventional evidence has not confirmed benefit: a 12-week RCT (50,000 IU/week vs placebo, n = 35) found no significant change in IRLSSG severity score (PMID 30430372). Likewise, the 2024 systematic review (10 RCTs, n = 482; PMID 39064758) and 2025 meta-analysis (P = 0.05; PMID 40063620) reported no statistically significant RLS improvement from vitamin D. A 2025 case report noted low vitamin D alongside ropinirole augmentation, though causality remains unproven (PMID 41024912).",
  "guidance_fr": "Approche réservée à la discussion avec votre médecin ou pharmacien (aucun conseil de posologie individuelle pour un traitement sur ordonnance). Signalez tout complément de vitamine D3 lors d'un suivi pour SJSR sous ropinirole. Un dosage de la 25(OH)D est raisonnable pour corriger une éventuelle carence avérée (en restant sous la limite supérieure de sécurité adulte de 4 000 UI/100 µg par jour hors suivi médical afin d'éviter l'hypercalcémie). N'ajustez et n'arrêtez jamais le ropinirole seul. Selon les recommandations AASM 2025 (PMID 39324694), le ropinirole n'est plus recommandé en usage standard dans le SJSR (recommandation conditionnelle, certitude modérée) en raison du risque d'augmentation ; demandez à votre médecin un bilan martial complet (ferritine et saturation de la transferrine) et la pertinence des alternatives de première ligne.",
  "guidance_en": "For discussion with your physician or pharmacist only (no personal dosing advice for prescription therapy). Disclose any OTC vitamin D3 supplement when taking ropinirole for RLS. Checking serum 25(OH)D is reasonable to identify and correct true deficiency, avoiding chronic intakes above the adult tolerable upper intake level of 4,000 IU (100 mcg)/day from all sources without medical monitoring due to hypercalcemia risk. Never stop or modify ropinirole on your own. Importantly, the 2025 AASM clinical practice guideline (PMID 39324694) suggests against standard use of ropinirole in adult RLS (conditional recommendation, moderate certainty) due to long-term augmentation risk, and emphasizes regular iron testing (ferritin and transferrin saturation) and reviewing guideline-preferred alternatives with your prescriber.",
  "pmids": [
    "40063620",
    "39064758",
    "30430372",
    "32950014",
    "37034443",
    "41024912",
    "11069211",
    "39324694"
  ],
  "refs": [
    {
      "label": "Xu XM et al. PLoS One 2025 — Vitamins & RLS meta-analysis (PMID 40063620)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40063620/"
    },
    {
      "label": "González-Parejo P et al. Nutrients 2024 — Supplements & RLS RCT review (PMID 39064758)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39064758/"
    },
    {
      "label": "Wali SO et al. Sleep Breath 2019 — Vitamin D RCT in RLS (PMID 30430372)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30430372/"
    },
    {
      "label": "Mansourian M et al. Sleep Med 2020 — Serum vitamin D & RLS meta-analysis (PMID 32950014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32950014/"
    },
    {
      "label": "Kaye CM & Nicholls B. Clin Pharmacokinet 2000 — Ropinirole PK (PMID 11069211)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11069211/"
    },
    {
      "label": "Winkelman JW et al. J Clin Sleep Med 2025 — AASM RLS Guideline (PMID 39324694)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39324694/"
    }
  ]
}
```