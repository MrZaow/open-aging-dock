<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_acetazolamide | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Acetazolamide (OTC x Rx)

**Classification:** `CAUTION` — **Severity:** `2 / 4` (moderate conditional caution)

### 1. Pharmacokinetics
No direct pharmacokinetic interaction is established between cholecalciferol (vitamin D3) and acetazolamide. Vitamin D3 undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal 1alpha-hydroxylation (CYP27B1), and CYP24A1 catabolism. Acetazolamide is excreted largely unchanged renally without clinically relevant CYP inhibition or induction, so hepatic exposure changes are unlikely.

### 2. Pharmacodynamic & Renal Mechanisms
The main risk is **pharmacodynamic and metabolic**, centered on calcium balance, urinary pH, and stone formation:
- **Acetazolamide** inhibits proximal tubular carbonic anhydrase, inducing hyperchloremic metabolic acidosis, bicarbonaturia (alkaline urine pH), marked hypocitraturia, and bone-buffered hypercalciuria—reducing calcium phosphate (brushite, apatite) solubility (PMID 15455790).
- **Vitamin D3** increases intestinal calcium absorption and filtered renal calcium load, particularly at high doses or with calcium co-supplementation (PMID 27604776).
- **Acid-base vitamin D feedback:** In 7 healthy men given oral NH4Cl for 7 days, metabolic acidosis blunted phosphorus-restriction-induced rises in serum 1,25(OH)2D (19% lower production, 16% faster clearance; inverse link with plasma H+, R = -0.77, P < 0.001) (PMID 1476189). Chronic acidosis may thus disturb endogenous vitamin D activation and bone homeostasis.

### 3. Clinical & Preclinical Evidence
No RCT directly tests OTC cholecalciferol with acetazolamide. Available evidence converges as follows:
- **Acetazolamide stone risk (cohort):** In a propensity-matched TriNetX IIH cohort (n = 22,464/arm), carbonic anhydrase inhibitors increased kidney stones vs untreated controls: RR 1.49 (95% CI 1.22-1.84) at 1 yr, RR 2.24 (95% CI 1.61-3.12) at 1-2 yr, and RR 1.51 (95% CI 1.05-2.18) at 2-3 yr; >=500 mg acetazolamide stayed elevated at 2-3 yr (RR 2.18, 95% CI 1.13-4.20) (PMID 39726109).
- **Vitamin D calcium effects (meta-analysis):** Across 48 RCTs (>=24 wk, n = 19,833), vitamin D increased hypercalcemia (37 trials; RR 1.54, 95% CI 1.09-2.18, P = 0.01) and hypercalciuria (14 trials; RR 1.64, 95% CI 1.06-2.53, P = 0.03), without significantly raising stones alone in unselected cohorts (9 trials; RR 0.66, 95% CI 0.41-1.09, P = 0.10) (PMID 27604776).
- **Combination case report:** An 80-year-old woman on acetazolamide (>=10 yr, epilepsy) plus eldecalcitol (1.5 yr, osteoporosis) developed hypercalcemia, metabolic acidosis, acute kidney injury, and macroscopic nephrocalcinosis (PMID 35569975). Note: **eldecalcitol is a potent active Rx vitamin D analog**, not OTC cholecalciferol, yet the shared calcium-loading pathway signals risk in vulnerable patients.
- **Reviews:** Drug-induced nephrolithiasis reviews (1-2% of stones) classify both carbonic anhydrase inhibitors and uncontrolled calcium/vitamin D supplements as metabolically lithogenic (PMID 29264783); IIH reviews advise avoiding CAIs with stone history and flag higher risk with concomitant lithogenic agents (PMID 39656331).
- **Preclinical note:** An acute rat study using massive vitamin D3 (10^6 U/kg) after parathyroidectomy/nephrectomy showed sulfonamide CAIs blunted the acute ~5 mg/dL calcium rise (PMID 7152482). This does **not** prove protection against chronic human nephrocalcinosis or stones.

### 4. Medical Safety Framing
Acetazolamide is prescription-only: any decision to start, adjust, or continue vitamin D3 belongs strictly in a **physician or pharmacist discussion**. Maintenance physiological vitamin D3 is not contraindicated when clinically indicated, whereas unmonitored high-dose D3, added calcium, active analogs, or stone history warrant medical oversight. Clinicians may discuss checking serum/urinary calcium, bicarbonate, potassium, and creatinine, plus hydration and red-flag symptoms (flank pain, hematuria, nausea, polyuria, confusion).

### 5. Evidence Gaps
Prospective cholecalciferol + acetazolamide trials and dose-stratified stone-risk data are lacking; extrapolation from active-analog case data (eldecalcitol) to OTC D3 remains indirect.

```json
{
  "id": "vitamin_d3_plus_acetazolamide",
  "pair_a": "Vitamin D3",
  "pair_b": "Acetazolamide",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Acétazolamide",
  "name_en": "Vitamin D3 + Acetazolamide",
  "subtitle_fr": "Aucune interaction CYP connue, mais convergence rénale lithogène (hypercalciurie, hypocitraturie, pH alcalin) exigeant un avis médical.",
  "subtitle_en": "No known CYP interaction, but converging renal lithogenic mechanisms (hypercalciuria, hypocitraturia, alkaline urine) warrant medical review.",
  "verdict_fr": "Prudence modérée. Aucune interaction pharmacocinétique CYP majeure n’est décrite entre la vitamine D3 (cholécalciférol) et l’acétazolamide. Le risque principal est pharmacodynamique et rénal : l’acétazolamide alcalinise les urines, effondre la citraturie et favorise une hypercalciurie acide-base, ce qui prédispose aux calculs de phosphate de calcium et à la néphrocalcinose. Une supplémentation en vitamine D3 excessive augmente elle aussi la calciurie et la calcémie, pouvant majorer ce terrain lithogène. Aux doses physiologiques d’entretien, l’association n’est pas contre-indiquée, mais toute co-administration — surtout au long cours ou chez un patient lithiasique — doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution. No major CYP pharmacokinetic interaction is established between vitamin D3 (cholecalciferol) and acetazolamide. The primary concern is pharmacodynamic and renal: acetazolamide alkalinizes urine, severely lowers urinary citrate, and drives acidosis-related hypercalciuria, promoting calcium phosphate stones and nephrocalcinosis. Excessive vitamin D3 supplementation independently raises hypercalciuria and hypercalcemia risk, potentially compounding this lithogenic milieu. Standard physiological vitamin D3 replacement is not contraindicated, but concurrent use—especially long-term, at high doses, or with a stone history—should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Voie pharmacocinétique distincte : le cholécalciférol est hydroxylé par les CYP2R1/CYP27A1 et CYP27B1, tandis que l’acétazolamide est éliminé presque inchangé par le rein sans inhibition CYP notable. Sur le plan pharmacodynamique, l’acétazolamide inhibe l’anhydrase carbonique tubulaire proximale, provoquant acidose métabolique hyperchlorémique, bicarbonaturie (pH urinaire alcalin), hypocitraturie sévère et mobilisation calcique osseuse. Ce profil réduit la solubilité du phosphate de calcium (brushite, apatite). En parallèle, la vitamine D3 stimule l’absorption intestinale du calcium et augmente la charge calcique filtrée. De plus, l’acidose métabolique chronique peut freiner la synthèse rénale de 1,25(OH)2D (calcitriol) chez l’humain, perturbant l’équilibre phosphocalcique et osseux.",
  "mechanism_en": "Pharmacokinetic pathways are distinct: cholecalciferol undergoes hydroxylation via CYP2R1/CYP27A1 and CYP27B1, whereas acetazolamide is excreted largely unchanged renally without clinically significant CYP inhibition. Pharmacodynamically, acetazolamide inhibits proximal tubular carbonic anhydrase, inducing hyperchloremic metabolic acidosis, bicarbonaturia (alkaline urinary pH), marked hypocitraturia, and bone calcium buffering—strongly reducing calcium phosphate (brushite, apatite) solubility. Concurrently, vitamin D3 enhances intestinal calcium absorption and increases filtered renal calcium load. Chronic metabolic acidosis can also blunt renal 1,25(OH)2D (calcitriol) production in humans, further complicating calcium-phosphate and skeletal homeostasis.",
  "clinical_evidence_fr": "Aucun essai humain n’a évalué directement cholécalciférol + acétazolamide. Les preuves convergent : dans une cohorte TriNetX appariée (22 464 patients/bras, HTII), les inhibiteurs de l’anhydrase carbonique augmentent le risque de lithiase (RR 1,49 à 1 an ; 2,24 à 1–2 ans ; 1,51 à 2–3 ans ; 2,18 à 2–3 ans dès 500 mg d’acétazolamide). Une méta-analyse de 48 ECR (n=19 833) montre que la vitamine D élève l’hypercalcémie (RR 1,54) et l’hypercalciurie (RR 1,64), sans hausse significative des calculs seuls (RR 0,66). Un cas humain rapporte une néphrocalcinose macroscopique avec IRA sous acétazolamide au long cours + eldécalcitol (analogue actif Rx, distinct de la D3 OTC). L’acidose expérimentale humaine abaisse le 1,25(OH)2D (R=−0,77) ; un modèle murin aigu à dose massive de D3 ne prouve aucune protection chronique.",
  "clinical_evidence_en": "No human RCT directly tests cholecalciferol plus acetazolamide. Clinical concern rests on converging evidence: in a propensity-matched TriNetX cohort (22,464 IIH patients/arm), carbonic anhydrase inhibitors increased kidney stone risk (RR 1.49 at 1 yr; 2.24 at 1–2 yr; 1.51 at 2–3 yr; 2.18 at 2–3 yr for acetazolamide ≥500 mg). A meta-analysis of 48 RCTs (n=19,833) showed vitamin D raised hypercalcemia (RR 1.54) and hypercalciuria (RR 1.64), without significantly raising stone incidence alone (RR 0.66). One human case linked long-term acetazolamide plus eldecalcitol (an active prescription vitamin D analog, distinct from OTC D3) to macroscopic nephrocalcinosis and AKI. Reviews group both classes under metabolically induced calculi; human acidosis studies show suppressed 1,25(OH)2D (R=−0.77), while old rat data showed acute blunting of massive-dose D3 hypercalcemia.",
  "guidance_fr": "Ne jamais ajuster ni arrêter l’acétazolamide (médicament sur ordonnance) sans avis médical. Avant d’associer ou de poursuivre de la vitamine D3 — en particulier à forte dose ou avec du calcium — discuter avec le médecin ou le pharmacien des antécédents de calculs rénaux, de la fonction rénale et de l’indication réelle d’une supplémentation (dosage de 25(OH)D). Sous traitement prolongé par acétazolamide, les professionnels peuvent envisager le suivi biologique (calcémie, calciurie, bicarbonates, créatinine, potassium), éventuellement complété par une imagerie rénale en cas de facteur de risque, ainsi que des mesures générales d’hydratation ou de correction de l’hypocitraturie. Consulter rapidement en cas de colique néphrétique, hématurie, nausées, soif excessive ou confusion.",
  "guidance_en": "Never start, adjust, or stop prescription acetazolamide without physician oversight. Before combining or continuing vitamin D3—especially high-dose regimens or co-supplemented calcium—discuss personal kidney stone history, renal function, and whether supplementation is clinically indicated (guided by serum 25(OH)D) with a physician or pharmacist. During long-term acetazolamide therapy, clinicians may consider periodic monitoring of serum and urinary calcium, serum bicarbonate, potassium, and kidney function, alongside imaging when clinically warranted, hydration counseling, and assessment of hypocitraturia. Seek prompt medical evaluation for flank pain, hematuria, persistent nausea, excessive thirst, polyuria, or confusion.",
  "pmids": [
    "35569975",
    "39726109",
    "27604776",
    "29264783",
    "39656331",
    "1476189",
    "15455790",
    "7152482"
  ],
  "refs": [
    {
      "label": "Nagase & Fujita, Intern Med 2022 - Macroscopic nephrocalcinosis with acetazolamide and vitamin D (PMID 35569975)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35569975/"
    },
    {
      "label": "Muayad et al., J Neuroophthalmol 2025 - TriNetX kidney stone risk with CAIs in IIH (PMID 39726109)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39726109/"
    },
    {
      "label": "Malihi et al., Am J Clin Nutr 2016 - Meta-analysis: vitamin D, hypercalcemia, hypercalciuria (PMID 27604776)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27604776/"
    },
    {
      "label": "Drugs 2018 - Drug-induced kidney stones and crystalline nephropathy review (PMID 29264783)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29264783/"
    },
    {
      "label": "Am J Physiol 1992 - Metabolic acidosis reverses 1,25(OH)2D increase in humans (PMID 1476189)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1476189/"
    },
    {
      "label": "Horm Metab Res 1982 - Sulfonamide CAIs and vitamin D3 hypercalcemia in rats (PMID 7152482)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7152482/"
    }
  ]
}
```