<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_indobufen | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Vitamin D3 + Indobufen

**Classification:** `NEUTRAL` (Severity: **1 / 4** — benign/no established interaction at standard doses)
**Category:** OTC × Rx (Cholecalciferol × Reversible COX-1 Antiplatelet)

### 1. Direct Human Evidence
A live NCBI PubMed search returned **zero direct studies** evaluating co-administration of vitamin D3 (cholecalciferol) or its active metabolites with indobufen (no pharmacokinetic DDI trials, RCTs, or case reports).

### 2. Pharmacokinetic Assessment
- **Indobufen disposition:** Orally administered indobufen is completely absorbed, ~99.0% bound to human serum albumin (free fraction ~0.43%–0.45% after a single dose, rising to ~1% at steady state; PMID 12237835), and eliminated with a plasma half-life of ~7–8 h in young healthy volunteers (**>70% recovered in urine within 48 h as unchanged drug and glucuronide conjugate**; PMID 456403). Steady-state Cmax is ~32.6 ± 9.3 µg/mL in older adults, with clearance correlating significantly with creatinine clearance and half-life prolonging to ~12.8 ± 4.4 h (PMID 3733275).
- **Vitamin D3 disposition:** Cholecalciferol is metabolized sequentially by hepatic CYP2R1/CYP27A1 to 25(OH)D3 and renal CYP27B1 to calcitriol, and inactivated by CYP24A1 and partly CYP3A4. Although calcitriol transactivates VDR/RXRα to induce CYP3A4/CYP3A5 expression in experimental systems (PMID 31867158), indobufen is not primarily cleared by CYP3A4, making VDR-mediated metabolic induction clinically unlikely to reduce indobufen exposure.
- **Protein binding:** Cholecalciferol/25(OH)D3 circulates primarily on vitamin D-binding protein at nanomolar concentrations, whereas indobufen binds albumin at high micromolar concentrations (PMID 12237835, PMID 3733275); clinically meaningful displacement is pharmacologically implausible.
- **Indirect renal nuance:** Excess/toxic vitamin D3 regimens causing hypercalcemia or impaired renal function could theoretically slow indobufen elimination because clearance tracks CrCl (PMID 3733275). This does not apply to standard replacement intake.

### 3. Pharmacodynamic Assessment
- **Bleeding & GI profile:** Indobufen reversibly inhibits platelet COX-1/thromboxane A2 synthesis with lower GI/bleeding burden than higher-dose aspirin or warfarin (PMID 11392445), yet remains an active antithrombotic carrying real bleeding risk (e.g., 2.97% BARC type 2/3/5 bleeding on indobufen + clopidogrel in the OPTION trial, n=4,551; PMID 36335890). Cholecalciferol does not inhibit COX-1 and has no established human bleeding potentiation signal.
- **Platelet-reactivity context (no confirmed synergy):** In 503 patients on dual antiplatelet therapy, low 25(OH)D correlated with high residual platelet reactivity to **ADP-receptor (P2Y12) antagonists** (adjusted OR 1.23, 95% CI 1.02–1.49, p=0.04) but **not to aspirin/COX-1 inhibition** (adjusted OR 1.56, 95% CI 0.71–3.5, p=0.27; PMID 27540959). In a 6-month placebo-controlled RCT (n=59 vitamin D-deficient T2DM patients), vitamin D3 reduced surrogate markers of platelet activation and PF-4 versus baseline (PMID 35720377), but no trial tested indobufen co-administration or clinical thrombosis outcomes. Thus, classifying this pair as synergistic would overstate current evidence.

### 4. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Because indobufen is a prescription antiplatelet agent, any supplementation plan should be reviewed with the prescribing physician or pharmacist. Standard nutritional vitamin D3 is not expected to alter indobufen efficacy or bleeding risk; however, patients should avoid unsupervised high-dose vitamin D3 (to protect renal function and calcium balance) and report any unexpected bruising or gastrointestinal bleeding promptly. Do not alter or stop prescribed indobufen without medical advice.

### 5. Evidence Sources Verified Live via NCBI PubMed
- PMID 456403 (Fuccella et al., 1979) — Indobufen PK & urinary excretion
- PMID 12237835 (Główka & Caldwell, 2002) — Indobufen albumin binding
- PMID 3733275 (Savazzi et al., 1986) — Indobufen clearance & age/CrCl
- PMID 11392445 (Bhana & McClellan, 2001) — Indobufen clinical review
- PMID 36335890 (Wu et al., 2023) — OPTION RCT bleeding profile
- PMID 27540959 (Verdoia et al., 2016) — Vitamin D & DAPT platelet reactivity
- PMID 35720377 (Johny et al., 2022) — Vitamin D3 RCT & platelet-mediated inflammation
- PMID 31867158 (Qin & Wang, 2019) — VDR regulation of CYP3A expression

```json
{
  "id": "vitamin_d3_plus_indobufen",
  "pair_a": "Vitamin D3",
  "pair_b": "Indobufen",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Indobufène",
  "name_en": "Vitamin D3 + Indobufen",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; voies d'élimination distinctes et pas de potentialisation hémorragique connue aux doses usuelles.",
  "subtitle_en": "No direct clinical interaction documented; distinct elimination pathways and no known bleeding potentiation at standard doses.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) faute de preuve clinique ou pharmacocinétique d'interaction directe chez l'humain aux doses usuelles de vitamine D3. L'indobufène étant un antiagrégant plaquettaire sur ordonnance, tout ajout ou forte dose de vitamine D3 doit néanmoins être validé par le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) with no human clinical or pharmacokinetic evidence of a direct interaction at standard vitamin D3 doses. Because indobufen is a prescription antiplatelet agent, routine co-use and especially high-dose supplementation should still be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Absence de chevauchement métabolique majeur : l'indobufène est absorbé complètement, lié à environ 99 % à l'albumine sérique (concentrations micromolaires) et éliminé à plus de 70 % dans les urines en 48 h sous forme inchangée ou glucuronoconjuguée, sans dépendance principale au CYP3A4. La vitamine D3 (cholécalciférol) est activée par CYP2R1/CYP27B1 et inactivée par CYP24A1 (et partiellement CYP3A4), et circule surtout liée à sa protéine porteuse (DBP) à des concentrations nanomolaires, rendant un déplacement protéique ou une induction VDR/CYP3A4 peu plausibles cliniquement. Seule une hypercalcémie induite par des doses excessives de vitamine D3 altérant la fonction rénale pourrait indirectement ralentir la clairance rénale de l'indobufène.",
  "mechanism_en": "No major metabolic overlap exists: indobufen undergoes complete oral absorption, binds ~99% to human serum albumin (micromolar exposure), and is >70% excreted in urine within 48 h as unchanged drug and glucuronide, without relying primarily on CYP3A4. Vitamin D3 (cholecalciferol) is activated via CYP2R1/CYP27B1, inactivated via CYP24A1 (plus minor CYP3A4), and circulates mostly bound to vitamin D-binding protein at nanomolar levels, making albumin displacement or VDR-mediated CYP3A4 induction clinically unlikely. Only excessive vitamin D3 causing hypercalcemia and impaired renal function could theoretically slow indobufen's creatinine-clearance-dependent elimination.",
  "clinical_evidence_fr": "Aucune étude clinique, essai contrôlé ni cas rapporté n'évalue directement la co-administration vitamine D3 + indobufène (0 résultat PubMed direct). Les données de classe indiquent que l'indobufène inhibe réversiblement la COX-1 plaquettaire tout en comportant un risque hémorragique mesurable (saignements BARC 2/3/5 à 2,97 % sous indobufène + clopidogrel dans OPTION, n = 4 551). Chez 503 patients sous bithérapie antiplaquettaire, un déficit en 25(OH)D était lié à une hyperréactivité résiduelle sous antagonistes ADP/P2Y12 (OR ajusté 1,23 ; p = 0,04), mais pas sous aspirine/COX-1 (OR ajusté 1,56 ; p = 0,27). Un petit essai randomisé (n = 59 diabétiques de type 2 carencés) a noté une baisse de marqueurs d'activation plaquettaire sous vitamine D3 sans évaluer l'indobufène ni la survenue de saignements ou de thromboses.",
  "clinical_evidence_en": "No clinical trial, PK study, or case report directly evaluates vitamin D3 plus indobufen co-administration (0 direct PubMed hits). Class data show indobufen reversibly inhibits platelet COX-1 with measurable bleeding risk (2.97% BARC 2/3/5 bleeding on indobufen plus clopidogrel in OPTION, n=4,551). In 503 patients on dual antiplatelet therapy, lower 25(OH)D correlated with high residual platelet reactivity to ADP/P2Y12 antagonists (adjusted OR 1.23; p=0.04) but not to aspirin/COX-1 inhibition (adjusted OR 1.56; p=0.27). A small 6-month RCT (n=59 vitamin D-deficient T2DM adults) lowered surrogate platelet-activation markers with vitamin D3 versus baseline without testing indobufen or clinical bleeding/thrombotic endpoints.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien uniquement (médicament sur ordonnance) : informez le prescripteur de toute prise de vitamine D3, évitez toute supplémentation à forte dose sans suivi médical et biologique (calcémie, fonction rénale) puisque la clairance de l'indobufène dépend de la clairance de la créatinine, et ne modifiez ni n'interrompez jamais l'indobufène sans avis médical. Signalez rapidement tout saignement digestif, ecchymose inhabituelle ou symptôme d'hypercalcémie. Ne considérez pas la vitamine D3 comme un renfort antithrombotique démontré de l'indobufène.",
  "guidance_en": "Physician or pharmacist discussion only (prescription antiplatelet): inform your prescriber about any vitamin D3 supplementation, avoid unsupervised high-dose regimens (monitoring calcium and renal function is relevant since indobufen clearance depends on creatinine clearance), and never adjust or discontinue indobufen without medical guidance. Promptly report unusual bruising, gastrointestinal bleeding, or symptoms suggestive of hypercalcemia. Do not rely on vitamin D3 as a proven antithrombotic enhancer of indobufen.",
  "pmids": [
    "456403",
    "12237835",
    "3733275",
    "11392445",
    "36335890",
    "27540959",
    "35720377",
    "31867158"
  ],
  "refs": [
    {
      "label": "Fuccella et al. 1979 - Indobufen PK & renal glucuronidation (PMID 456403)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/456403/"
    },
    {
      "label": "Glowka & Caldwell 2002 - Indobufen albumin binding (PMID 12237835)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12237835/"
    },
    {
      "label": "Savazzi et al. 1986 - Indobufen clearance & age/CrCl (PMID 3733275)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3733275/"
    },
    {
      "label": "Wu et al. 2023 - OPTION RCT: indobufen bleeding profile (PMID 36335890)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36335890/"
    },
    {
      "label": "Verdoia et al. 2016 - Vitamin D & DAPT platelet reactivity (PMID 27540959)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27540959/"
    },
    {
      "label": "Qin & Wang 2019 - VDR regulation of CYP3A expression (PMID 31867158)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31867158/"
    }
  ]
}
```