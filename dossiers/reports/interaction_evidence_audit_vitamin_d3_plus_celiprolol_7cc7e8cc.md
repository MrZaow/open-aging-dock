<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_celiprolol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Evidence Audit: Vitamin D3 + Celiprolol

## Verdict & Severity
- **Classification:** `NEUTRAL` — **Severity:** `1` (mild / benign; no established human clinical interaction).
- **Evidence Scope:** OTC cholecalciferol (vitamin D3) × prescription cardioselective β1-blocker / partial β2-agonist (celiprolol).

## 1. Direct Human Evidence
No dedicated randomized controlled trial, crossover pharmacokinetic study, or case report has demonstrated a clinically significant interaction between oral cholecalciferol (vitamin D3) and celiprolol in humans. Regulatory product information does not list vitamin D3 as a contraindicated or interacting co-medication with celiprolol. In the systematic review by Robien et al. (2013; PMID 23307906, 109 unique reports), documented drug–vitamin D concerns centered on atorvastatin (CYP3A4 substrate) and hypercalcemia risk with thiazide diuretics plus calcium/vitamin D—not beta-blockers.

## 2. Pharmacokinetic Evaluation
- **Hepatic metabolism (CYP3A4 contrast):** Active calcitriol (`1α,25-(OH)2D3`) activates the vitamin D receptor (VDR) and markedly induces intestinal CYP3A4 in transformed Caco-2 monolayers, whereas unhydroxylated vitamin D3 had no appreciable effect in vitro (Schmiedlin-Ren et al., 1997; PMID 9145912). Clinically, oral vitamin D supplementation (800 IU/day for 6 weeks; n=16) lowered plasma atorvastatin and active metabolite concentrations (P<0.001) while still improving LDL-C and total cholesterol (Schwartz, 2009; PMID 18754003). Crucially, unlike atorvastatin, **celiprolol undergoes negligible cytochrome P450 metabolism** (Lilja et al., 2004; PMID 14614579) and is excreted largely unchanged, so VDR-mediated CYP3A4 induction is pharmacologically irrelevant to celiprolol clearance.
- **P-glycoprotein (ABCB1 / MDR1) efflux:** Celiprolol is a metabolically stable P-gp substrate sensitive to strong intestinal efflux induction in humans: in a randomized crossover study (n=10), 5-day rifampicin pretreatment (600 mg/day) lowered median single-dose celiprolol (200 mg) AUC(0–33 h) to 0.44-fold (90% CI 0.27–0.86) and reduced urinary recovery by 47% (P<0.05), without altering half-life or seated hemodynamic parameters (Lilja et al., 2004; PMID 14614579). However, in the direct in vitro study evaluating `1α,25-(OH)2D3` in Caco-2 and TC7 intestinal monolayers, **only minor changes in P-gp activity were observed when tested with celiprolol** despite strong CYP3A4 induction, and normal human intestinal epithelial lines were not similarly induced (Engman et al., 2001; PMID 11745731). Separately, Margier et al. (2019; PMID 30222077) showed that cholecalciferol and `25(OH)D3` are themselves ABCB1 substrates in Caco-2 cells, Abcb1-/- mice, and an adult association cohort (n=39; rs17064). While this defines a theoretical shared-transporter overlap at the enterocyte apex, no human data show that standard physiological OTC vitamin D3 doses inhibit or induce celiprolol efflux or impair vitamin D status.
- **Uptake transporters & practical food confounder:** Oral celiprolol absorption depends heavily on intestinal OATP uptake transporters; grapefruit and orange juices markedly depress celiprolol bioavailability via OATP1A2 inhibition (duration >2 h and <4 h; Bailey, 2010; PMID 21039758). No analogous inhibition has been demonstrated for vitamin D3. No chelation or gastric pH conflict is expected.

## 3. Pharmacodynamic & Safety Evaluation
- **Blood pressure synergy check:** Observational studies associate low `25(OH)D` with hypertension, raising frequent questions about antihypertensive synergy. However, in the systematic review and meta-analysis by Beveridge et al. (2015; PMID 25775274; 46 RCTs, n=4,541; IPD meta-analysis of 27 trials, n=3,092), vitamin D supplementation had **no clinically meaningful effect on blood pressure** (trial-level SBP 0.0 mm Hg [95% CI −0.8 to 0.8], DBP −0.1 mm Hg [95% CI −0.6 to 0.5]; IPD SBP −0.5 mm Hg [95% CI −1.3 to 0.4], DBP 0.2 mm Hg [95% CI −0.3 to 0.7]). Neither antihypertensive `SYNERGY` nor additive hypotension risk is supported.
- **Electrolytes & organ safety:** Beta-blockers do not share the renal calcium-retaining effect of thiazide diuretics highlighted by Robien et al. (2013; PMID 23307906). At standard physiological intakes, no electrolyte, bleeding, hepatic, or renal interaction is established.

## 4. Clinical Safety Framing (Rx Agent)
Because celiprolol is a prescription medication (used for hypertension, angina, or specialist-managed arterial fragility conditions), all decisions to start, stop, or adjust vitamin D3 supplementation belong strictly to discussion with the prescribing physician or pharmacist. Patients should avoid citrus juices near celiprolol dosing, never substitute vitamin D3 for prescribed therapy, and review high-dose vitamin D3 regimens, renal impairment, or hypercalcemia history clinically.

```json
{
  "id": "vitamin_d3_plus_celiprolol",
  "pair_a": "Vitamin D3",
  "pair_b": "Celiprolol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Céliprolol",
  "name_en": "Vitamin D3 + Celiprolol",
  "subtitle_fr": "Aucune interaction clinique documentée ; chevauchement théorique mineur sur le transporteur P-gp (ABCB1) sans impact établi aux doses usuelles.",
  "subtitle_en": "No documented clinical interaction; minor theoretical P-gp (ABCB1) transporter overlap with no established impact at usual doses.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n’est établie chez l’humain entre la vitamine D3 (cholécalciférol) et le céliprolol. Contrairement aux statines métabolisées par le CYP3A4, le céliprolol subit un métabolisme hépatique négligeable. Un léger chevauchement théorique existe autour du transporteur d’efflux P-gp (ABCB1), mais les essais in vitro menés directement avec le céliprolol ne montrent que des variations mineures. L’association est jugée neutre aux doses physiologiques usuelles, sous réserve de valider toute supplémentation avec le médecin ou le pharmacien.",
  "verdict_en": "No clinically significant pharmacokinetic or pharmacodynamic interaction is established in humans between vitamin D3 (cholecalciferol) and celiprolol. Unlike CYP3A4-metabolized statins, celiprolol undergoes negligible hepatic metabolism. A minor theoretical overlap involves the efflux transporter P-gp (ABCB1), yet direct in vitro assays using celiprolol show only minor changes. Co-administration is classified as neutral at standard physiological OTC doses, though any supplement regimen should still be confirmed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Le céliprolol est un bêtabloquant cardiosélectif hydrophile (antagoniste β1, agoniste partiel β2) très peu métabolisé par les cytochromes P450, notamment le CYP3A4. Son absorption intestinale dépend surtout de transporteurs d’influx (OATP1A2/OATP2B1) et d’efflux (ABCB1/P-gp). Le calcitriol (1,25-(OH)2D3), métabolite actif issu du cholécalciférol, active le récepteur VDR et induit fortement le CYP3A4 in vitro dans les cellules Caco-2, mais n’entraîne que des changements mineurs de l’activité P-gp mesurée avec le céliprolol ; la vitamine D3 non hydroxylée reste sans effet notable in vitro. Le cholécalciférol et la 25-(OH)D3 sont eux-mêmes substrats d’ABCB1, suggérant un chevauchement théorique à l’apex entérocytaire. Sur le plan pharmacodynamique, aucun effet hypotenseur additif ni risque d’hypercalcémie spécifique aux bêtabloquants n’est attendu.",
  "mechanism_en": "Celiprolol is a hydrophilic cardioselective beta-blocker (β1-antagonist, partial β2-agonist) with negligible cytochrome P450 (including CYP3A4) metabolism. Its intestinal absorption is governed primarily by uptake transporters (OATP1A2/OATP2B1) and the efflux pump ABCB1/P-gp. Calcitriol (1,25-(OH)2D3), the active metabolite of cholecalciferol, activates the vitamin D receptor (VDR) and strongly induces CYP3A4 in Caco-2 monolayers, yet causes only minor changes in P-gp activity when probed directly with celiprolol; unhydroxylated vitamin D3 showed no appreciable effect in vitro. Cholecalciferol and 25(OH)D3 are also ABCB1 substrates, creating a purely theoretical enterocyte efflux overlap. Pharmacodynamically, no additive blood-pressure lowering or beta-blocker-specific hypercalcemia mechanism is established.",
  "clinical_evidence_fr": "Aucun essai clinique humain dédié n’a évalué l’interaction vitamine D3 + céliprolol. Les données mécanistiques directes (Engman et al., 2001) montrent que le 1α,25-(OH)2D3 induit fortement le CYP3A4 dans les cellules Caco-2 mais modifie peu le transport P-gp du céliprolol. En clinique, le céliprolol reste sensible à un inducteur puissant de la P-gp comme la rifampicine (AUC0–33h réduite à 0,44× chez 10 volontaires, Lilja et al., 2004), sans que les doses usuelles de vitamine D3 ne reproduisent un tel effet. Par contraste, la baisse de l’atorvastatine sous vitamine D3 (800 UI/j, 6 semaines, n=16, Schwartz, 2009) reflète une voie CYP3A4 absente pour le céliprolol. Enfin, une méta-analyse de 46 essais randomisés (n=4 541, Beveridge et al., 2015) conclut à l’absence d’effet antihypertenseur significatif de la vitamine D (PAS : 0,0 mm Hg ; PAD : −0,1 mm Hg), écartant une synergie tensionnelle établie.",
  "clinical_evidence_en": "No dedicated human clinical trial has evaluated vitamin D3 plus celiprolol. Direct in vitro work (Engman et al., 2001) showed that 1α,25-(OH)2D3 strongly induces CYP3A4 in Caco-2 cells while producing only minor P-gp activity changes using celiprolol as substrate. In humans, potent P-gp induction by rifampicin reduces celiprolol AUC0–33h to 0.44-fold (n=10, Lilja et al., 2004), a potency not replicated by physiological vitamin D3. By contrast, lowered atorvastatin levels with vitamin D3 (800 IU/d, 6 weeks, n=16, Schwartz, 2009) reflect a CYP3A4 pathway irrelevant to celiprolol. A systematic review of 109 reports (Robien et al., 2013) flags atorvastatin and thiazide-calcium interactions rather than beta-blockers. Across 46 RCTs (n=4,541, Beveridge et al., 2015), vitamin D did not lower blood pressure (SBP 0.0 mm Hg; DBP −0.1 mm Hg), refuting established BP synergy.",
  "guidance_fr": "Le céliprolol étant un médicament sur ordonnance, discutez de toute prise ou modification de vitamine D3 avec votre médecin ou pharmacien, en particulier en cas de forte dose, d’insuffisance rénale, d’hypercalcémie ou de pathologie artérielle suivie (ex. syndrome d’Ehlers-Danlos vasculaire). Aucun ajustement systématique n’est indiqué aux apports physiologiques standards, mais la vitamine D3 ne remplace jamais un antihypertenseur prescrit. En pratique, évitez les jus d’agrumes (orange, pamplemousse) près de la prise de céliprolol, car ils inhibent fortement son absorption intestinale via OATP, et espacez si besoin la vitamine D3 (souvent prise au repas) de la prise de céliprolol selon les conseils du pharmacien. Consultez en cas de symptômes inhabituels.",
  "guidance_en": "Because celiprolol is a prescription medication, discuss initiating or changing vitamin D3 with your prescribing physician or pharmacist—especially with high-dose regimens, kidney impairment, hypercalcemia, or specialist-managed arterial conditions (such as vascular Ehlers-Danlos syndrome). No routine dose adjustment is supported for standard physiological vitamin D3 intakes, and vitamin D3 should never replace prescribed cardiovascular therapy. Practically, avoid citrus juices (orange, grapefruit) around celiprolol dosing because they markedly inhibit OATP-mediated intestinal uptake, and follow your pharmacist’s advice on meal timing since vitamin D3 is commonly taken with food. Report any unexpected blood-pressure or cardiac symptoms.",
  "pmids": [
    "11745731",
    "14614579",
    "30222077",
    "9145912",
    "18754003",
    "23307906",
    "21039758",
    "25775274"
  ],
  "refs": [
    {
      "label": "Engman et al. 2001 (J Pharm Sci) — CYP3A4, MDR1, D3 & celiprolol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11745731/"
    },
    {
      "label": "Lilja et al. 2004 (Eur J Clin Pharmacol) — Rifampicin & celiprolol PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14614579/"
    },
    {
      "label": "Margier et al. 2019 (FASEB J) — ABCB1 (P-gp) & vitamin D efflux",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30222077/"
    },
    {
      "label": "Schwartz 2009 (Clin Pharmacol Ther) — Vitamin D & atorvastatin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Robien et al. 2013 (Nutr Clin Pract) — Drug–vitamin D review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Beveridge et al. 2015 (JAMA Intern Med) — Vitamin D & BP meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    }
  ]
}
```