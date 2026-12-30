<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_indapamide | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Vitamin D3 + Indapamide

**Classification:** `CAUTION` | **Severity:** `2 / 4` (Moderate, class-level pharmacodynamic risk)

#### 1. Evidence Scope & Directness
A live NCBI PubMed search identified **no direct human clinical trials** evaluating hypercalcemia risk specifically for the combination of cholecalciferol (vitamin D3) and indapamide. Accordingly, this assessment synthesizes:
- **Indapamide-specific renal mineral data** showing equivalence to hydrochlorothiazide on urinary calcium conservation (Nicoli et al., 2021, PMID 34977081).
- **Thiazide/thiazide-like class evidence** combining vitamin D3 or calcium with distal-tubule diuretics (Chandler et al., 2014, PMID 24657333; Robien et al., 2013, PMID 23307906; Griebeler et al., 2016, PMID 26751196; Rehan et al., 2020, PMID 33178509).
- **Authoritative clinical reviews and upper-limit guidance** (Lecoq et al., 2021, PMID 34774245; Walker & Shane, 2022, PMID 36282253; EFSA NDA Panel, 2023, PMID 37560437).

#### 2. Pharmacokinetic vs. Pharmacodynamic Mechanism
- **Pharmacokinetic (PK):** No clinically established PK interaction between cholecalciferol and indapamide was found. Although indapamide undergoes hepatic metabolism including CYP3A4 pathways and Robien et al. (2013, PMID 23307906) note the broader need for stronger studies of vitamin D with CYP3A4 substrates, standard vitamin D3 supplementation has no demonstrated clinically relevant effect on indapamide pharmacokinetics.
- **Pharmacodynamic (PD):** Indapamide, a sulfonamide thiazide-like diuretic, reduces urinary calcium excretion via enhanced renal proximal tubular calcium reabsorption (PMID 34774245), comparable to hydrochlorothiazide in postmenopausal women (39% mean reduction in urinary calcium excretion across 49 reevaluated patients: n = 29 indapamide vs n = 20 HCTZ; PMID 34977081). Concurrently, vitamin D3 increases intestinal calcium absorption (and high doses or 1α-hydroxylated analogues increase bone resorption and renal reabsorption; PMID 34774245). Combined exposure shifts calcium balance positively and can precipitate hypercalcemia or unmask occult primary hyperparathyroidism (PHPT).

#### 3. Quantitative Human Clinical Findings
- **Randomized dose-finding context (class comparator):** In a post-hoc analysis of Black adults (median age 51) assigned to placebo or 1,000, 2,000, or 4,000 IU/day vitamin D3 for 3 months, hydrochlorothiazide users (n = 84) had higher serum calcium than non-users (n = 44; +0.2 mg/dL, P < 0.001), yet hypercalcemia frequency remained low (1/84 vs 0/44; PMID 24657333).
- **Population-based longitudinal cohort:** In Olmsted County (1992–2010; n = 221), thiazide-associated hypercalcemia occurred at 12 per 100,000/year (peak 20 per 100,000 in 2006), predominantly in older women (mean age 67, 86.4% female), with no severe cases, 71% persistence after discontinuation, and 24% diagnosed with PHPT (PMID 26751196).
- **Systematic review:** Robien et al. (2013, PMID 23307906) reported that thiazide diuretics combined with calcium and vitamin D supplements may cause hypercalcemia, particularly in older adults, impaired renal function, or hyperparathyroidism.
- **Severe case context:** Calcium-alkali-thiazide syndrome (hypercalcemia, acute kidney injury, metabolic alkalosis) has been documented with the thiazide-like diuretic chlorthalidone (25 mg/day) combined with calcium carbonate (3 g/day), calcitriol, and cholecalciferol 10,000 IU/day post-parathyroidectomy (serum calcium 23 mg/dL; PMID 33178509).
- **Reference upper intake limit:** EFSA (2023, PMID 37560437) reaffirmed an adult vitamin D Tolerable Upper Intake Level (UL) of **100 µg/day (4,000 IU/day)** based on persistent hypercalciuria.

#### 4. Clinical Risk Modifiers & Safety Framing
Risk is lowest for standard vitamin D3 intakes in healthy adults without added calcium or endocrine disorders, and substantially higher with: (a) megadose vitamin D3 or active 1α-hydroxylated analogues (calcitriol/alfacalcidol), (b) concomitant calcium/alkali supplements, (c) older age, (d) chronic kidney disease, (e) granulomatous disorders (e.g., sarcoidosis), or (f) latent PHPT. Mild hypercalcemia (< 12 mg/dL) is often asymptomatic; severe hypercalcemia (≥ 14 mg/dL) can cause nausea, vomiting, dehydration, confusion, and somnolence (PMID 36282253).

All management decisions—assessing total vitamin D/calcium intake, ordering serum calcium/creatinine/electrolytes, or pausing indapamide prior to parathyroid testing—should be made exclusively in consultation with a **physician or pharmacist**. Patients should never adjust or stop prescribed indapamide independently.

```json
{
  "id": "vitamin_d3_plus_indapamide",
  "pair_a": "Vitamin D3",
  "pair_b": "Indapamide",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Indapamide",
  "name_en": "Vitamin D3 + Indapamide",
  "subtitle_fr": "Interaction pharmacodynamique de classe : baisse de la calciurie (indapamide) et absorption calcique accrue (D3), risque d’hypercalcémie à surveiller.",
  "subtitle_en": "Class-level pharmacodynamic interaction: reduced urinary calcium excretion (indapamide) plus enhanced calcium absorption (D3); monitor hypercalcemia risk.",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucun essai clinique direct n’a évalué spécifiquement l’association cholécalciférol + indapamide pour le risque d’hypercalcémie, mais les données de classe des diurétiques thiazidiques et apparentés montrent une légère hausse de la calcémie et un risque d’hypercalcémie surtout en cas de fortes doses, de calcium associé, de grand âge, d’insuffisance rénale ou d’hyperparathyroïdie primaire méconnue. Association généralement gérable sous suivi médical.",
  "verdict_en": "Moderate caution (severity 2/4). No direct human trial has specifically quantified hypercalcemia risk with cholecalciferol plus indapamide, but thiazide and thiazide-like diuretic class evidence shows a modest rise in serum calcium and a risk of hypercalcemia, chiefly with high doses, added calcium, older age, renal impairment, or unrecognized primary hyperparathyroidism. Co-use is generally manageable with clinician oversight.",
  "mechanism_fr": "L’interaction est principalement pharmacodynamique. L’indapamide (diurétique sulfamidé apparenté aux thiazidiques) diminue l’excrétion urinaire de calcium en augmentant la réabsorption tubulaire rénale proximale, un effet qui peut aussi révéler une hyperparathyroïdie primaire latente. La vitamine D3 (cholécalciférol) stimule l’absorption intestinale du calcium et, à forte dose ou sous forme d’analogues 1α-hydroxylés, accroît la résorption osseuse et la réabsorption rénale. Leur effet cumulé oriente la balance calcique vers l’hypercalcémie (voire le syndrome calcium-alcali-thiazidique en cas d’apport calcique/alcalin élevé). Aucune interaction pharmacocinétique cliniquement établie via le CYP3A4 n’a été démontrée.",
  "mechanism_en": "The interaction is primarily pharmacodynamic. Indapamide (a sulfonamide thiazide-like diuretic) decreases urinary calcium excretion via enhanced renal proximal tubular reabsorption, which can also unmask subclinical primary hyperparathyroidism. Vitamin D3 (cholecalciferol) increases intestinal calcium absorption and, at high doses or as 1α-hydroxylated analogues, increases renal reabsorption and bone resorption. Together, they shift calcium balance toward hypercalcemia (and rarely calcium-alkali-thiazide syndrome when combined with high calcium/alkali intake). No clinically established CYP3A4-mediated pharmacokinetic interaction has been demonstrated between these agents.",
  "clinical_evidence_fr": "Les preuves spécifiques à l’indapamide confirment son effet d’épargne calcique : sur 49 patientes réévaluées (parmi 77 femmes ménopausées hypercalciuriques ; Nicoli et al., 2021), l’indapamide (n=29 ; 1,50–3,75 mg/j) et l’hydrochlorothiazide (n=20) ont réduit la calciurie de 39 % sans écart significatif. Pour la vitamine D3, une analyse post-hoc d’essai chez 84 utilisateurs d’HCTZ (vs 44 témoins) sous ≤4 000 UI/j pendant 3 mois a montré une calcémie accrue (+0,2 mg/dL, p<0,001) mais 1 seul cas d’hypercalcémie (Chandler et al., 2014). Sur 2 décennies (Griebeler et al., 2016 ; n=221), l’incidence était de 12/100 000/an sans cas sévère, dont 24 % d’hyperparathyroïdie primaire. Des cas sévères surviennent sous fortes doses de D3/calcitriol, calcium et chlorthalidone (Rehan et al., 2020). La limite EFSA adulte est de 100 µg/j (2023).",
  "clinical_evidence_en": "Indapamide-specific data confirm its renal calcium-sparing effect: among 49 of 77 postmenopausal hypercalciuric women reevaluated (Nicoli et al., 2021), indapamide (n=29; 1.50–3.75 mg/day) and hydrochlorothiazide (n=20) achieved an equivalent 39% mean drop in urinary calcium excretion. For vitamin D3 co-use, a post-hoc trial analysis of 84 HCTZ users (vs 44 non-users) given up to 4,000 IU/day for 3 months showed slightly higher serum calcium (+0.2 mg/dL, P<0.001) and 1 hypercalcemia case (Chandler et al., 2014). Over 2 decades (Griebeler et al., 2016; n=221), incidence was 12/100,000/year with no severe cases; 24% had PHPT. Severe calcium-alkali-thiazide syndrome occurred with high-dose D3, calcitriol, calcium, and chlorthalidone (Rehan et al., 2020). EFSA’s adult upper limit is 100 µg/day (4,000 IU/day) (2023).",
  "guidance_fr": "Discutez toute supplémentation en vitamine D3 (et en calcium ou en analogues actifs) avec votre médecin ou pharmacien avant association avec l’indapamide ; n’ajustez ni n’interrompez jamais l’indapamide sans avis médical. Le professionnel évaluera les apports totaux en vitamine D (incluant aliments enrichis et compléments, par rapport aux limites de référence telles que 100 µg/j selon l’EFSA), les facteurs de risque (âge avancé, insuffisance rénale, sarcoïdose, hyperparathyroïdie primaire, calcium/antiacides associés) et la pertinence d’un suivi biologique (calcémie, créatinine, électrolytes). Un arrêt temporaire avant dosage parathyroïdien relève du médecin. Consultez rapidement en cas de nausées, vomissements, soif intense, polyurie, confusion ou fatigue inhabituelle.",
  "guidance_en": "Discuss any vitamin D3 supplementation (and any calcium or active vitamin D analogue) with a physician or pharmacist if taking indapamide; never alter or discontinue indapamide without medical advice. A clinician can review total vitamin D exposure across supplements and fortified foods (relative to reference upper limits such as EFSA’s 100 µg/day), screen for risk factors (older age, kidney impairment, granulomatous disease, primary hyperparathyroidism, concurrent calcium or alkali), and decide whether serum calcium, creatinine, and electrolyte monitoring is warranted. Decisions about holding indapamide before parathyroid testing belong to the prescriber. Seek prompt medical evaluation for nausea, vomiting, excessive thirst, polyuria, confusion, or unusual fatigue.",
  "pmids": [
    "34977081",
    "24657333",
    "23307906",
    "34774245",
    "26751196",
    "36282253",
    "33178509",
    "37560437"
  ],
  "refs": [
    {
      "label": "Nicoli et al., Front Med 2021 (indapamide & thiazides, PMID 34977081)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34977081/"
    },
    {
      "label": "Chandler et al., Am J Med 2014 (vitamin D3 + HCTZ trial, PMID 24657333)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24657333/"
    },
    {
      "label": "Robien et al., Nutr Clin Pract 2013 (systematic review, PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Griebeler et al., JCEM 2016 (thiazide hypercalcemia cohort, PMID 26751196)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26751196/"
    },
    {
      "label": "Lecoq et al., Endocrinol Metab Clin 2021 (drug hypercalcemia, PMID 34774245)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34774245/"
    },
    {
      "label": "EFSA NDA Panel, EFSA J 2023 (vitamin D UL 100 mcg/d, PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```