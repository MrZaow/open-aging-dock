<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_agomelatine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict & Clinical Classification
- **Classification:** `NEUTRAL` (**Severity 1/4** — mild/benign expected interaction risk)
- **Scope:** OTC×Rx combination (`Vitamin D3` / cholecalciferol + `Agomelatine` / Valdoxan). Guidance is strictly framed for **physician/pharmacist discussion only**.
- **Rationale:** Neither regulatory monographs (EMA Valdoxan EPAR) nor mechanistic hepatocyte data indicate a clinically relevant pharmacokinetic (CYP1A2/2C9/2C19) or adverse pharmacodynamic interaction at standard nutritional vitamin D3 intakes. At the same time, **no human randomized controlled trial (RCT)** has tested the pair directly, so calling it `SYNERGY` would overstate indirect depressive-symptom evidence.

### Pharmacokinetic Assessment (CYP / Transporters / Absorption)
- **Agomelatine clearance:** Primarily hepatic **CYP1A2 (~90%)**, with minor **CYP2C9/CYP2C19 (~10%)** contribution (EMA Valdoxan EPAR). In 28 healthy volunteers receiving a single 25 mg oral dose, *CYP1A2* activity score (`*1C`, `*1F`, `*1B`) directly tracked exposure, *CYP2C9* intermediate/poor metabolizers showed higher AUC/Cmax, *CYP2C19* showed no association, and *ABCB1* `G2677T/A` affected Tmax (PMID 30789308). Potent CYP1A2 inhibitors (fluvoxamine, ciprofloxacin) are strictly contraindicated.
- **Vitamin D3 enzymatic profile:** Cholecalciferol undergoes activation via hepatic CYP2R1/CYP27A1 and renal CYP27B1 and clearance via CYP24A1. In primary 2D and 3D human hepatocyte models, active `1α,25(OH)2D3` significantly induced **CYP3A4** via VDR, while **CYP1A2** showed only mild mRNA changes and other major phase I/II enzymes and transporters were not significantly affected (PMID 35184385).
- **Bidirectional impact:** Agomelatine does not inhibit or induce CYP450 enzymes *in vivo* (EMA EPAR). No chelation, pH/absorption interference, or clinically relevant P-gp interaction is identified between standard vitamin D3 and agomelatine.

### Pharmacodynamic & Safety Considerations
- **Direct human evidence:** None. The sole direct PubMed hit (PMID 21220794, *Neuropsychopharmacol Hung*, 2010) is a narrative review of seasonal affective disorder (SAD) discussing circadian rhythms, monoaminergic theories, and vitamin D3 separately—not a controlled trial of co-administration.
- **Indirect mood evidence:** A 2024 systematic review and dose-response meta-analysis of 31 RCTs (n = 24,189 adults; PMID 39552387) found modest short-term reductions in depressive symptoms per 1,000 IU/day vitamin D3 (SMD −0.32, 95% CI −0.43 to −0.22; moderate GRADE certainty; SMD −0.57 in symptomatic subgroups), strongest at ≤24 weeks and attenuated/null beyond 24–52 weeks, with no significant effect on anxiety. These data support addressing deficiency generally, not claiming pharmacological synergy with agomelatine.
- **Organ-specific risks (hepatotoxicity vs. calcium):**
  - **Liver injury (agomelatine intrinsic risk):** A systematic review found higher liver injury rates with agomelatine than placebo and active comparators in clinical trials (up to 4.6% vs. 2.1% placebo; positive dose-response relationship; PMID 25932327). Routine vitamin D3 is not hepatotoxic and is not known to worsen agomelatine-induced transaminase elevations; nevertheless, clinicians must distinguish drug-induced liver injury from any concurrent supplement.
  - **Hypercalciuria/hypercalcemia (vitamin D3 intrinsic risk):** EFSA (2023) established a tolerable upper intake level (**UL**) of **100 µg VDE/day (4,000 IU/day)** for adults (including pregnant/lactating women) and adolescents 11–17 years, derived from persistent hypercalciuria (LOAEL 250 µg/day ÷ UF 2.5; PMID 37560437).
  - **Serotonin / bleeding / QT:** No serotonergic toxicity, antiplatelet bleeding risk, or QT prolongation interaction is expected between these two agents.

### Physician / Pharmacist Discussion Points
1. **Verify necessity & baseline status:** Confirm whether serum 25(OH)D testing supports vitamin D3 supplementation and review total daily intake from all foods and supplements against the EFSA adult UL (4,000 IU/day) to prevent excess exposure.
2. **Maintain mandatory agomelatine liver monitoring:** Ensure transaminases (ALT/AST) are checked at baseline, ~3, 6, 12, and 24 weeks, and after any dose increase or clinical indication per EMA guidance. Stop and evaluate promptly for signs of liver injury (dark urine, jaundice, right upper abdominal pain).
3. **Avoid confounding CYP1A2 perpetrators:** If polypharmacy exists, screen separately for true CYP1A2 inhibitors (e.g., fluvoxamine, ciprofloxacin, estrogens, propranolol) or smoking changes rather than vitamin D3.
4. **No self-adjustment:** Patients must never alter or discontinue agomelatine or add high-dose OTC vitamin D3 without consulting their prescriber or pharmacist.

```json
{
  "id": "vitamin_d3_plus_agomelatine",
  "pair_a": "Vitamin D3",
  "pair_b": "Agomelatine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Agomélatine",
  "name_en": "Vitamin D3 + Agomelatine",
  "subtitle_fr": "Aucune interaction pharmacocinétique CYP1A2 démontrée ; bénéfice clinique conjoint non évalué chez l'humain",
  "subtitle_en": "No demonstrated CYP1A2 pharmacokinetic interaction; combined clinical benefit not evaluated in human trials",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique indésirable cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol) et l'agomélatine. La vitamine D3 ne figure pas parmi les inhibiteurs ou inducteurs majeurs du CYP1A2, et le RCP européen (EMA/Valdoxan) ne signale aucune interaction avec cette vitamine. Toutefois, aucun essai clinique humain n'a testé directement l'association en tant que stratégie synergique : la prudence réglementaire propre à l'agomélatine (suivi hépatique) demeure inchangée et toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant pharmacokinetic or adverse pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and agomelatine. Vitamin D3 is not a major inhibitor or inducer of CYP1A2, and the European SmPC (EMA/Valdoxan) lists no interaction with vitamin D. However, no human clinical trial has directly evaluated the combination as a synergistic strategy: agomelatine's own regulatory precautions (liver enzyme monitoring) remain unchanged, and any concurrent supplementation should be discussed with a physician or pharmacist.",
  "mechanism_fr": "L'agomélatine (agoniste MT1/MT2, antagoniste 5-HT2C) est éliminée majoritairement par le CYP1A2 hépatique (~90 %) et accessoirement par les CYP2C9/CYP2C19 (~10 %) ; les polymorphismes CYP1A2 et CYP2C9 modulent nettement son exposition plasmatique (PMID 30789308), alors que les inhibiteurs puissants du CYP1A2 (fluvoxamine, ciprofloxacine) sont contre-indiqués. À l'inverse, le métabolite actif 1α,25(OH)2D3 induit surtout le CYP3A4 via le récepteur VDR dans les hépatocytes humains 2D/3D, mais ne provoque que de faibles variations d'ARNm du CYP1A2 et aucun effet notable sur les autres CYP majeurs testés (PMID 35184385). L'agomélatine n'induit ni n'inhibe les CYP in vivo. Une interaction métabolique significative ou une toxicité sérotoninergique/hépatique additive aux apports nutritionnels usuels est donc peu probable.",
  "mechanism_en": "Agomelatine (MT1/MT2 agonist, 5-HT2C antagonist) is cleared primarily by hepatic CYP1A2 (~90%) with minor CYP2C9/CYP2C19 contribution (~10%); CYP1A2 and CYP2C9 polymorphisms markedly modulate plasma exposure (PMID 30789308), and strong CYP1A2 inhibitors (fluvoxamine, ciprofloxacin) are contraindicated. By contrast, active 1α,25(OH)2D3 mainly induces CYP3A4 via VDR in 2D/3D primary human hepatocytes while causing only mild CYP1A2 mRNA changes and no significant shifts in other major CYP or phase I/II enzymes tested (PMID 35184385). Agomelatine does not inhibit or induce CYP enzymes in vivo. A clinically meaningful metabolic interaction, serotonin toxicity, or additive hepatotoxicity at standard nutritional intakes is therefore unlikely.",
  "clinical_evidence_fr": "Les preuves humaines directes sur la paire sont absentes : aucun essai randomisé contrôlé n'a comparé agomélatine + vitamine D3 à l'agomélatine seule. La seule référence PubMed indexée mentionnant les deux termes (PMID 21220794) est une revue narrative sur la dépression saisonnière évoquant séparément les rythmes circadiens et la vitamine D3. Indirectement, une méta-analyse dose-réponse de 31 essais randomisés (n = 24 189 ; PMID 39552387) rapporte une légère baisse à court terme des symptômes dépressifs par tranche de 1 000 UI/j (DMS −0,32 ; certitude GRADE modérée ; −0,57 chez les sujets symptomatiques), s'atténuant au-delà de 24 semaines. Ce signal indirect ne suffit pas à qualifier la paire de synergique. Par ailleurs, le risque d'élévation des transaminases est propre à l'agomélatine (jusqu'à 4,6 % vs 2,1 % placebo dans les essais ; PMID 25932327).",
  "clinical_evidence_en": "Direct human clinical evidence for this pair is absent: no randomized controlled trial has compared agomelatine plus vitamin D3 against agomelatine alone. The sole direct PubMed hit (PMID 21220794) is a narrative review of seasonal affective disorder discussing circadian hypotheses and vitamin D3 separately, not a clinical test of the combination. Indirectly, a dose-response meta-analysis of 31 RCTs (n = 24,189; PMID 39552387) found a modest short-term reduction in depressive symptoms per 1,000 IU/day vitamin D3 (SMD −0.32; moderate GRADE certainty; −0.57 in symptomatic adults), attenuating beyond 24 weeks and null for anxiety. This indirect signal does not justify labeling the pair synergistic. Separately, transaminase elevation risk belongs to agomelatine itself (up to 4.6% vs 2.1% placebo in trials; PMID 25932327).",
  "guidance_fr": "Information destinée à être discutée avec le médecin prescripteur ou le pharmacien — aucun conseil posologique individuel. En pratique, avertissez votre médecin avant d'ajouter ou de modifier une supplémentation en vitamine D3 sous agomélatine, notamment pour vérifier un éventuel déficit en 25(OH)D et éviter les fortes doses inutiles. L'EFSA (2023) fixe la limite supérieure de sécurité (UL) de la vitamine D toutes sources confondues à 100 µg/j (4 000 UI/j) chez l'adulte (risque d'hypercalciurie persistante ; PMID 37560437). Surtout, respectez strictement la surveillance des transaminases imposée par l'agomélatine (avant initiation, vers 3, 6, 12 et 24 semaines, puis après majoration de dose ou signe clinique), et consultez rapidement en cas d'urines foncées, d'ictère ou de douleur abdominale droite.",
  "guidance_en": "For physician or pharmacist discussion only — not personal dosing advice. Inform your prescriber or pharmacist before starting or changing vitamin D3 supplementation while taking agomelatine, particularly to check baseline 25(OH)D status and avoid unnecessary high-dose intake. EFSA (2023) sets the tolerable upper intake level (UL) for vitamin D from all sources at 100 µg/day (4,000 IU/day) for adults, based on persistent hypercalciuria (PMID 37560437). Most importantly, strictly adhere to agomelatine's mandatory liver function monitoring schedule (baseline, ~3, 6, 12, and 24 weeks, and after any dose increase or clinical indication), and seek prompt medical evaluation for dark urine, jaundice, or right upper abdominal pain.",
  "pmids": [
    "21220794",
    "35184385",
    "30789308",
    "25932327",
    "39552387",
    "37560437"
  ],
  "refs": [
    {
      "label": "PubMed 35184385 — 1α,25(OH)2D3 in human hepatocytes (CYP3A4 vs CYP1A2, 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35184385/"
    },
    {
      "label": "PubMed 30789308 — CYP1A2, CYP2C9 & ABCB1 in agomelatine PK (2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30789308/"
    },
    {
      "label": "PubMed 25932327 — Systematic review of agomelatine-induced liver injury (2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25932327/"
    },
    {
      "label": "PubMed 39552387 — Vitamin D3 & depression dose-response meta-analysis (2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39552387/"
    },
    {
      "label": "PubMed 37560437 — EFSA 2023 vitamin D tolerable upper intake level (UL)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "EMA EPAR — Valdoxan (agomelatine) product information & safety",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/valdoxan"
    }
  ]
}
```