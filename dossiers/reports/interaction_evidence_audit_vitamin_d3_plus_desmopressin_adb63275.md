<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_desmopressin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Desmopressin

## Classification
- **Verdict / Interaction Type:** `NEUTRAL`
- **Severity:** `1 / 4` (no direct interaction at standard nutritional intakes; indirect toxicity caveat only)
- **Agents:** Cholecalciferol (Vitamin D3, OTC) + Desmopressin (DDAVP, Rx synthetic vasopressin V2 receptor agonist)

## 1. Pharmacokinetic Evaluation
No shared pharmacokinetic pathway links vitamin D3 and desmopressin:
- **CYP450 metabolism:** Per FDA product labeling, in vitro human liver microsome data show desmopressin is **neither a substrate nor an inhibitor** of human CYP450 enzymes. Vitamin D3 is hydroxylated by CYP2R1/CYP27A1 and renal CYP27B1 and inactivated by CYP24A1, so no hepatic CYP-mediated interaction is expected.
- **Clearance:** Structural deamination and 8-D-arginine substitution confer resistance to rapid peptidase degradation. Desmopressin is excreted mainly **unchanged in urine** (~52% recovered within 24 h post-IV). Renal impairment raises exposure (~1.5x mild, ~2.4x moderate, ~3.6x severe) and extends terminal half-life from ~2.8 h to ~8.7 h, driving renal and hyponatremia precautions (Chittoria et al., 2026, PMID 42960364).
- **Absorption and transporters:** No P-gp, UGT, or GI chelation interaction is documented. FDA/DailyMed desmopressin labels and Drugs.com do not list cholecalciferol as an interacting agent; labeled precautions instead concern pressor agents and hyponatremia-promoting classes (SSRIs, TCAs, NSAIDs, carbamazepine, lamotrigine, chlorpromazine, opiate analgesics).

## 2. Pharmacodynamic & Electrolyte Pathways
- **Standard dosing:** Within established tolerable upper intake levels (UL: 100 mcg / 4,000 IU/day for adults per EFSA [age 11+] and NIH/FNB [age 9+]), vitamin D3 does not cause water retention, hyponatremia, or V2/aquaporin-2 (AQP2) antagonism.
- **Excess-dose toxicity (indirect antagonism):** Unsupervised high-dose vitamin D3 can induce **hypercalcemia** (Aberger et al., 2024, PMID 39337491), especially in susceptible groups (CYP24A1 loss-of-function variants, infants, chronic kidney disease). Elevated luminal/extracellular calcium activates the collecting-duct calcium-sensing receptor (CaSR), impairing vasopressin-induced AQP2 trafficking and lowering AQP2 abundance via miRNA-137 (Ranieri, 2019, PMID 31717830) and targeted autophagic degradation in rat collecting ducts (Khositseth et al., 2017, PMID 28139295). The result is **nephrogenic diabetes insipidus (NDI)**, blunting desmopressin efficacy. If hypercalcemia triggers nephrocalcinosis or acute kidney injury, reduced renal clearance also raises desmopressin exposure and hyponatremia risk.

## 3. Human Clinical Evidence Summary
- **No direct RCTs:** No human trial has directly evaluated vitamin D3 plus desmopressin co-administration for safety or efficacy.
- **Direct antagonism case report:** Ahmad & Al-Agha (2013, *Saudi Med J*, PMID 23396467) described a 5-month-old infant with **hypervitaminosis D–induced hypercalcemia** causing NDI **unresponsive to IV desmopressin**, treated with hydration and hydrochlorothiazide.
- **Contextual case report:** Zain et al. (2018, *Am J Case Rep*, PMID 30120219) reported central DI complicated by hypercalcemic NDI in metastatic breast cancer, with normal serum vitamin D and PTH (malignancy-driven, not vitamin D–induced).
- **Why not `SYNERGY`?** Pediatric nocturnal enuresis RCTs tested vitamin D3 with an enuresis alarm (Ye et al., 2026, *J Urol*, n=262, 2,400 IU/d, PMID 42054624; response RR 1.22, complete response RR 1.54) or with omega-3 vs placebo (Rahmani et al., 2018, *J Pediatr Urol*, n=180, 1,000 IU/d, PMID 29598883). Neither trial combined vitamin D3 with desmopressin, so additive clinical synergy remains unproven.

## 4. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Because desmopressin is a prescription medicine carrying label warnings for severe hyponatremia and renal impairment, always **review vitamin D3 or any OTC supplement with the prescribing physician or pharmacist**. Standard intakes below the UL raise no direct interaction concern; avoid unsupervised megadoses and flag hypercalcemia or renal risk factors.

```json
{
  "id": "vitamin_d3_plus_desmopressin",
  "pair_a": "Vitamin D3",
  "pair_b": "Desmopressin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Desmopressine",
  "name_en": "Vitamin D3 + Desmopressin",
  "subtitle_fr": "Aucune interaction directe aux doses usuelles ; prudence indirecte en cas d'hypercalcémie par excès de vitamine D",
  "subtitle_en": "No direct interaction at standard doses; indirect caution if vitamin D excess causes hypercalcemia",
  "verdict_fr": "NEUTRE (sévérité 1/4) — Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement démontrée n'existe entre la vitamine D3 (cholécalciférol) aux doses nutritionnelles usuelles et la desmopressine. Les bases de référence et les RCP/notices FDA ne recensent pas le cholécalciférol parmi les médicaments interagissant avec la desmopressine. Seule une intoxication à la vitamine D induisant une hypercalcémie peut indirectement s'opposer à l'action antidiurétique de la desmopressine en altérant la réponse rénale à l'hormone antidiurétique. Toute supplémentation associée à la desmopressine doit être validée avec le médecin ou le pharmacien.",
  "verdict_en": "NEUTRAL (severity 1/4) — No clinically established direct pharmacokinetic or pharmacodynamic interaction exists between cholecalciferol (vitamin D3) at routine nutritional intakes and desmopressin. FDA product labeling and major drug-interaction compendia do not list cholecalciferol as an interacting agent with desmopressin. Only supraphysiologic vitamin D toxicity causing frank hypercalcemia can indirectly antagonize desmopressin by impairing renal responsiveness to antidiuretic signaling. Any supplement combined with prescription desmopressin should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Absence de voie pharmacocinétique commune : d'après les données FDA in vitro, la desmopressine (peptide synthétique analogue de la vasopressine) n'est ni substrat ni inhibiteur des cytochromes P450 hépatiques et est éliminée majoritairement sous forme inchangée dans les urines (~52 % en 24 h après voie IV). À l'inverse, la vitamine D3 est hydroxylée par des CYP spécifiques (CYP2R1/CYP27A1, CYP27B1) et inactivée par le CYP24A1. Aucun mécanisme connu d'absorption, de chélation ou de transport (P-gp/UGT) ne les relie. Sur le plan pharmacodynamique, une hypercalcémie secondaire à une hypervitaminose D active le récepteur CaSR du tube collecteur rénal, freine le trafic de l'aquaporine-2 (AQP2) via notamment le miRNA-137 et induit sa dégradation autophagique, provoquant un diabète insipide néphrogénique réfractaire à la desmopressine.",
  "mechanism_en": "No shared pharmacokinetic pathway exists: FDA in vitro liver microsome data show desmopressin (a synthetic vasopressin peptide analog) is neither a substrate nor an inhibitor of hepatic CYP450 enzymes and is primarily excreted unchanged in urine (~52% within 24 h after IV dosing). Conversely, vitamin D3 undergoes CYP2R1/CYP27A1 and renal CYP27B1 hydroxylation with CYP24A1 inactivation, with no known GI chelation, P-gp, or UGT overlap. Pharmacodynamically, hypercalcemia—not standard vitamin D3 intake—activates the renal collecting-duct calcium-sensing receptor (CaSR), attenuates aquaporin-2 (AQP2) trafficking (including via miRNA-137), and promotes autophagic AQP2 degradation, causing nephrogenic diabetes insipidus unresponsive to desmopressin.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué directement l'association vitamine D3 + desmopressine ni mis en évidence d'interaction indésirable aux doses usuelles. La littérature directe se limite à un cas pédiatrique d'intoxication à la vitamine D chez un nourrisson de 5 mois ayant causé une hypercalcémie et un diabète insipide néphrogénique sans réponse à la desmopressine IV (PMID 23396467). Des données mécanistiques (revue CaSR/miRNA-137, PMID 31717830 ; modèle murin de dégradation autophagique d'AQP2, PMID 28139295) et un cas de diabète insipide central compliqué par une hypercalcémie non liée à la vitamine D (PMID 30120219) confirment ce mécanisme. Deux essais randomisés dans l'énurésie nocturne pédiatrique ont étudié la vitamine D3 seule ou avec alarme/oméga-3, sans desmopressine (PMID 42054624 ; PMID 29598883) : aucune synergie clinique avec la desmopressine n'est donc prouvée.",
  "clinical_evidence_en": "No human clinical trial has directly evaluated co-administration of vitamin D3 and desmopressin or reported an adverse interaction at standard doses. Direct human evidence is limited to a 5-month-old infant with hypervitaminosis D–induced hypercalcemia causing nephrogenic diabetes insipidus unresponsive to IV desmopressin (PMID 23396467). Mechanistic studies—CaSR/miRNA-137 review (PMID 31717830) and a preclinical rat model showing autophagic AQP2 degradation (PMID 28139295)—alongside a central DI case complicated by malignancy-related hypercalcemia with normal vitamin D (PMID 30120219) corroborate this calcium-mediated resistance. Pediatric nocturnal enuresis RCTs tested vitamin D3 with an alarm or omega-3 rather than desmopressin (PMID 42054624; PMID 29598883), leaving clinical synergy unproven.",
  "guidance_fr": "La desmopressine est un médicament de prescription nécessitant un avis médical ou pharmaceutique pour toute supplémentation associée ; ne modifiez jamais un traitement prescrit de votre propre initiative. Aux apports recommandés et sous les limites supérieures de sécurité (100 µg ou 4 000 UI/j chez l'adulte selon l'EFSA et le NIH), la vitamine D3 ne présente pas d'interaction attendue avec la desmopressine. En revanche, évitez toute mégadose non supervisée et signalez au médecin tout facteur de risque d'hypercalcémie ou de toxicité (insuffisance rénale, variants CYP24A1, granulomatose, âge pédiatrique), car l'altération rénale ralentit aussi l'élimination de la desmopressine et majore le risque d'hyponatrémie. Consultez rapidement en cas de confusion, nausées, soif intense ou polyurie inhabituelle.",
  "guidance_en": "Desmopressin is a prescription medicine; always discuss adding vitamin D3 or any over-the-counter supplement with your prescribing physician or pharmacist, and never alter prescribed therapy independently. Standard supplementation below established tolerable upper intake levels (100 mcg or 4,000 IU/day in adults per EFSA and NIH) carries no expected interaction with desmopressin. Avoid unsupervised high-dose regimens and disclose risk factors for hypercalcemia or heightened toxicity (chronic kidney disease, CYP24A1 variants, granulomatous disorders, infancy), as renal impairment also prolongs desmopressin half-life and raises hyponatremia risk. Seek prompt medical evaluation for confusion, nausea, severe thirst, or worsening polyuria.",
  "pmids": [
    "23396467",
    "30120219",
    "31717830",
    "28139295",
    "39337491",
    "42054624",
    "29598883",
    "42960364"
  ],
  "refs": [
    {
      "label": "Ahmad & Al-Agha (2013) Saudi Med J — Hypervitaminosis D NDI unresponsive to IV desmopressin (PMID 23396467)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23396467/"
    },
    {
      "label": "Zain et al. (2018) Am J Case Rep — Central DI complicated by hypercalcemic NDI (PMID 30120219)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30120219/"
    },
    {
      "label": "Ranieri (2019) Int J Mol Sci — Renal CaSR signaling and AQP2 water handling (PMID 31717830)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31717830/"
    },
    {
      "label": "Khositseth et al. (2017) Kidney Int — Hypercalcemia-induced AQP2 autophagic degradation (PMID 28139295)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28139295/"
    },
    {
      "label": "Aberger et al. (2024) Int J Mol Sci — Acute vitamin D toxicity and calcitriol metabolism (PMID 39337491)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39337491/"
    },
    {
      "label": "Ye et al. (2026) J Urol — Vitamin D3 plus enuresis alarm RCT in pediatric PMNE (PMID 42054624)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42054624/"
    }
  ]
}
```