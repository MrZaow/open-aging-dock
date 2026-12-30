<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_colesevelam | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict: CAUTION (Severity 2/4)

Combining oral **Vitamin D3 (cholecalciferol, OTC)** with **Colesevelam hydrochloride (Rx bile acid sequestrant)** is **not contraindicated**; both are commonly co-used in dyslipidemia or bile acid malabsorption (BAM). However, the US FDA/DailyMed Welchol label (Dec 28, 2026 update, Section 5.3) warns that colesevelam may decrease absorption of fat-soluble vitamins (**A, D, E, and K**) and instructs patients taking oral vitamins to administer them **at least 4 hours prior to colesevelam**. Given manageable absorption risk and reassuring general-population trials alongside high-risk caveats, the classification is **CAUTION (severity 2/4)** with **physician/pharmacist discussion only**.

### Pharmacokinetic & Pharmacodynamic Mechanism

- **No systemic CYP/UGT/P-gp interaction:** Colesevelam is a non-absorbed polymeric hydrogel acting strictly within the GI lumen, without hepatic metabolism or CYP450/UGT/P-gp interaction with cholecalciferol.
- **Bile acid sequestration & micellar disruption:** Binding intestinal bile acids into non-absorbable complexes lowers the intraluminal pool needed for mixed-micelle solubilization of lipophilic vitamin D3. Older-resin data (cholestyramine) also show impaired enterohepatic reabsorption of 25-hydroxyvitamin D in cholestatic liver disease (PMID `66519`).
- **Higher polymer specificity:** Compared with cholestyramine and colestipol, colesevelam binds bile acids more selectively, lowering overall drug-interaction and constipation rates (PMID `17368279`).
- **No pharmacodynamic hazard or synergy:** No additive hypercalcemia, bleeding, serotonergic, renal, or hepatic toxicity is established; the concern is strictly attenuated oral vitamin D3 bioavailability.

### Human Clinical Evidence Synthesis

- **Direct colesevelam data (low depletion in general cohorts):** No dedicated human PK crossover trial has measured cholecalciferol AUC/Cmax under colesevelam. Reviews note no clinically significant serum vitamin changes, coagulation shifts, or liver-enzyme changes over short- and 24-week trials (Melian & Plosker 2001, PMID `14728043`), aligned with 6-week RCT monitoring (Davidson et al. 1999, n=149 randomized, PMID `10493319`) and the EMA-authorized Cholestagel SmPC (trials up to 1 year).
- **Vulnerable clinical population:** In a retrospective cohort of 265 patients assessed for cancer-treatment-related BAM, 87 (33%) had confirmed BAM and colesevelam was used in 71/75 (95%) of medicated patients; vitamin D insufficiency/deficiency occurred in **62/87 (71%)** (Gee et al. 2021, PMID `34944833`). Although non-causal, this highlights how frequently colesevelam recipients carry baseline vitamin D vulnerability.
- **Older resin (cholestyramine) class data (mixed):**
  - **7–10 year adult RCT (CPPT sub-study, n=268 hypercholesterolemic men):** Cholestyramine 24 g/day vs placebo showed no difference in calcifediol (62.6 ± 29.2 vs 63.4 ± 28.4 nmol/L), 25(OH)D2, calcitriol, calcium, or phosphorus (Hoogwerf et al. 1992, PMID `1583392`).
  - **1-year pediatric RCT (8 g/day):** Mean serum 25(OH)D declined in children with familial hypercholesterolemia; vitamin D supplementation was advised to consider (Tonstad et al. 1996, PMID `8757561`).
  - **Cholestasis & high doses:** In primary biliary cirrhosis (n=11), all 4 osteomalacia cases had received long-term cholestyramine, linked to impaired 25-OHD3 absorption (Compston & Thompson 1977, PMID `66519`). High cholestyramine doses (>32 g/day) may cause fat-soluble vitamin malabsorption, including osteomalacia (vitamin D) and rare bleeding diathesis (vitamin K) (Knodel & Talbert 1987, PMID `3547004`).

### Physician / Pharmacist Discussion Framing

- Never adjust or stop prescribed colesevelam without prescriber direction.
- Confirm with the pharmacist how to apply the **FDA/DailyMed ≥4-hour pre-colesevelam spacing rule** alongside meals (colesevelam is taken with meals; fat-containing meals usually aid vitamin D3 absorption).
- Ask the physician whether periodic **serum 25(OH)D** monitoring (plus vitamins A, E, or coagulation parameters for vitamin K when indicated) is appropriate, especially in malabsorption syndromes, bile acid diarrhea, cholestasis, post-cancer GI injury, osteoporosis risk, or long-term therapy.

```json
{
  "id": "vitamin_d3_plus_colesevelam",
  "pair_a": "Vitamin D3",
  "pair_b": "Colesevelam",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Colesevelam",
  "name_en": "Vitamin D3 + Colesevelam",
  "subtitle_fr": "Risque de baisse d'absorption intestinale de la vitamine D3 par séquestration des acides biliaires",
  "subtitle_en": "Potential reduction in intestinal vitamin D3 absorption via bile acid sequestration",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune contre-indication formelle n'interdit d'associer la vitamine D3 et le colesevelam, mais ce polymère chélateur des acides biliaires peut réduire l'absorption des vitamines liposolubles (A, D, E, K). La notice américaine FDA/DailyMed (Welchol, section 5.3) recommande d'espacer les vitamines orales d'au moins 4 heures avant le colesevelam. Bien que les essais cliniques menés avec le colesevelam ne rapportent pas de carence cliniquement significative dans la population générale, un suivi médical du statut en 25(OH)D reste pertinent chez les patients à risque de malabsorption. Toute adaptation d'horaire ou de supplémentation relève exclusivement du médecin ou du pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). No formal contraindication prevents combining vitamin D3 and colesevelam, but this bile acid sequestrant polymer may decrease the absorption of fat-soluble vitamins (A, D, E, and K). The US FDA/DailyMed label for Welchol (Section 5.3) advises taking oral vitamin supplements at least 4 hours prior to colesevelam. Although clinical trials of colesevelam have not reported clinically significant vitamin depletion in general hypercholesterolemic populations, clinician-guided monitoring of 25(OH)D status remains prudent in patients vulnerable to malabsorption. Any timing, monitoring, or supplementation decisions should be discussed strictly with a physician or pharmacist.",
  "mechanism_fr": "Interaction purement pharmacocinétique intra-luminale, sans métabolisme systémique ni implication des cytochromes CYP450, UGT ou P-gp. Le colesevelam est un polymère non absorbé qui complexe les acides biliaires dans l'intestin grêle afin d'accélérer leur excrétion fécale. En réduisant le pool micellaire d'acides biliaires nécessaire à l'émulsification des lipides, il peut diminuer l'absorption intestinale de la vitamine D3 (cholécalciférol), liposoluble, voire interférer avec la circulation entérohépatique du 25(OH)D décrite avec les résines plus anciennes. Grâce à sa sélectivité supérieure pour les acides biliaires, le colesevelam génère moins d'interactions que la cholestyramine ou le colestipol (PMID 17368279). Aucun effet synergique ni risque pharmacodynamique direct (hypercalcémie, sérotoninergique ou hépatique) n'est attendu.",
  "mechanism_en": "Purely intraluminal pharmacokinetic interaction, with no systemic absorption and no CYP450, UGT, or P-gp involvement. Colesevelam is a non-absorbed polymer that binds bile acids in the intestinal tract and increases their fecal excretion. By shrinking the luminal bile acid pool required to form mixed micelles for lipid emulsification, bile acid sequestrants can impair intestinal uptake of lipophilic vitamin D3 (cholecalciferol) and, as documented with older resins, may interrupt enterohepatic cycling of 25-hydroxyvitamin D. Because colesevelam has greater specificity for bile acids than cholestyramine or colestipol, it causes fewer drug interactions overall (PMID 17368279). No direct pharmacodynamic synergy or additive toxicity (e.g., hypercalcemia, bleeding, serotonergic, or hepatic injury) is established for this pair.",
  "clinical_evidence_fr": "Aucun essai pharmacocinétique humain dédié n'a quantifié l'aire sous la courbe de la vitamine D3 sous colesevelam. Les revues et essais sur le colesevelam ne rapportent pas de baisse significative des vitamines sériques jusqu'à 24 semaines (PMID 14728043 ; essai 6 sem., n=149, PMID 10493319), ni le RCP Cholestagel (EMA) jusqu'à 1 an. Cependant, dans une cohorte de malabsorption biliaire post-cancer (87 cas, colesevelam chez 71/75 traités), 71 % avaient un déficit en vitamine D (PMID 34944833), illustrant la vulnérabilité de fond. Pour la cholestyramine (classe), les données divergent : baisse du 25(OH)D à 1 an chez l'enfant (PMID 8757561) et ostéomalacie en cholangite biliaire primitive (PMID 66519), contre une stabilité à 7–10 ans chez l'homme hypercholestérolémique (n=268, PMID 1583392) et un risque surtout à >32 g/j (PMID 3547004).",
  "clinical_evidence_en": "No dedicated human PK crossover trial has quantified cholecalciferol AUC with colesevelam. Reviews and trials report no clinically significant serum vitamin depletion over up to 24 weeks (PMID 14728043; 6-wk RCT n=149, PMID 10493319), nor does the EMA-authorized Cholestagel SmPC up to 1 year. Yet in a post-cancer bile acid malabsorption cohort (87 cases; colesevelam in 71/75 medicated), 71% had vitamin D insufficiency/deficiency (PMID 34944833), reflecting baseline vulnerability rather than proven causation. Older resin (cholestyramine) data are mixed: lower 25(OH)D at 1 year in children (PMID 8757561) and osteomalacia in primary biliary cirrhosis (PMID 66519), versus unchanged 25(OH)D/calcitriol over 7–10 years in hypercholesterolemic men (n=268, PMID 1583392) and malabsorption mainly above 32 g/day (PMID 3547004).",
  "guidance_fr": "Discuter de cette association avec le médecin prescripteur ou le pharmacien avant tout ajustement. Ne jamais modifier ni interrompre le colesevelam de sa propre initiative. Conformément à la notice américaine FDA/DailyMed (Welchol, section 5.3), vérifier avec le pharmacien la pertinence de prendre la supplémentation orale en vitamine D3 au moins 4 heures avant le colesevelam, tout en tenant compte de la prise alimentaire qui favorise habituellement son absorption. Demander au médecin si un dosage périodique de la 25-hydroxyvitamine D (et, si indiqué, des vitamines A, E ou des paramètres de coagulation pour la vitamine K) est utile, en particulier en cas de syndrome de malabsorption, diarrhée aux acides biliaires, cholestase, antécédent digestif post-oncologique, ostéoporose ou traitement prolongé.",
  "guidance_en": "Discuss this combination with the prescribing physician or pharmacist before making any changes, and never adjust or stop prescribed colesevelam independently. Following the US FDA/DailyMed Welchol prescribing information (Section 5.3), confirm with the pharmacist whether to take oral vitamin D3 at least 4 hours prior to colesevelam, while accounting for meal timing since fat-containing meals typically aid vitamin D3 absorption. Ask the physician whether periodic monitoring of serum 25-hydroxyvitamin D (and vitamins A, E, or coagulation status for vitamin K when clinically relevant) is appropriate, particularly for patients with malabsorption syndromes, bile acid diarrhea, cholestasis, post-cancer GI sequelae, osteoporosis risk, or prolonged therapy.",
  "pmids": [
    "14728043",
    "17368279",
    "10493319",
    "34944833",
    "8757561",
    "1583392",
    "66519",
    "3547004"
  ],
  "refs": [
    {
      "label": "DailyMed — Welchol (colesevelam HCl) FDA Label, Sec. 5.3",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=89cbd0a3-2d1b-41db-8c97-35ec67b7b09f"
    },
    {
      "label": "EMA — Cholestagel (colesevelam) EPAR & Product Information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/cholestagel"
    },
    {
      "label": "PubMed 14728043 — Melian & Plosker (2001): Colesevelam",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14728043/"
    },
    {
      "label": "PubMed 17368279 — Jacobson et al. (2007): GI-active lipid drugs safety",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17368279/"
    },
    {
      "label": "PubMed 34944833 — Gee et al. (2021): BAM & vitamin D deficiency",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34944833/"
    },
    {
      "label": "PubMed 1583392 — Hoogwerf et al. (1992): Long-term cholestyramine & vit D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1583392/"
    }
  ]
}
```