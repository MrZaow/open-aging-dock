<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_alacepril | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Alacepril (OTC × Rx)

**Classification:** `NEUTRAL` — **Severity:** `1/4` (no established direct interaction at standard nutritional intakes)

### 1. Direct Evidence Availability
A live NCBI PubMed search returned **0 direct studies** evaluating the combination of **vitamin D3 (cholecalciferol)** and **alacepril** (an oral sulfhydryl ACE inhibitor prodrug marketed primarily in Japan). Consequently, risk assessment relies on verified human pharmacokinetics of alacepril, systematic reviews of drug–vitamin D interactions, and randomized clinical evidence evaluating vitamin D supplementation on blood pressure (BP) and the renin–angiotensin–aldosterone system (RAAS).

### 2. Pharmacokinetic Evaluation
- **Alacepril:** Orally absorbed prodrug converted in vivo via deacetylation into active **captopril** (free, protein-conjugated, and total) (`PMID 2203579`, `PMID 3899460`). In healthy volunteers given 50 mg orally, fasting free captopril reached `tmax` at 1.0 h (1.9 h fed, p < 0.01) with biologic half-lives of 1.9 h (free), 4.2 h (protein-conjugated), and 5.0 h (total). Elimination is predominantly **renal** (35% urinary excretion as free captopril at 8 h; 59% total at 24 h; `PMID 3899460`). In chronic renal failure, total plasma captopril correlates linearly with serum creatinine and creatinine clearance (`PMID 18360015`).
- **Vitamin D3:** Hydroxylated hepatically (CYP2R1) to 25(OH)D and renally (CYP27B1) to calcitriol, with catabolism mainly via CYP24A1.
- **PK Interaction Risk:** **None predicted.** Unlike drugs dependent on hepatic CYP3A4 (`PMID 23307906`), alacepril activation and clearance do not create a major shared CYP bottleneck, chelation conflict, or absorption clash with cholecalciferol.

### 3. Pharmacodynamic & Clinical Evaluation
- **RAAS & Blood Pressure Synergy Not Confirmed:** Despite mechanistic hypotheses linking vitamin D deficiency to RAAS upregulation, human clinical trials do **not** support a consistent additive antihypertensive synergy:
  - **Beveridge et al. (2015, *JAMA Intern Med*, `PMID 25775274`):** Systematic review and meta-analysis of 46 RCTs (n = 4,541; IPD across 27 trials, n = 3,092) showed **null effects** on office SBP (0.0 mmHg; 95% CI −0.8 to 0.8) and DBP (−0.1 mmHg; 95% CI −0.6 to 0.5), with IPD SBP −0.5 mmHg (−1.3 to 0.4) and DBP 0.2 mmHg (−0.3 to 0.7). No baseline subgroup predicted response.
  - **McMullan et al. (2017, *J Hypertens*, `PMID 28033130`):** Double-blind 8-week RCT in 84 vitamin D-deficient overweight non-hypertensive adults evaluating **renal plasma flow response to captopril**, plasma renin activity, Ang II, and 24-h ambulatory BP. Correcting 25(OH)D (14.7 to 30.3 ng/mL, p < 0.0001) did not alter captopril-assessed kidney-specific RAS activity (p = 0.83) or BP. *Limitation:* used ergocalciferol (D2) in normotensive adults.
  - **Scragg et al. (2014, *Hypertension*, `PMID 24980662`):** 18-month RCT of high-dose vitamin D3 (n = 322) raised 25(OH)D above 100 nmol/L without changing SBP (−0.6 mmHg, p = 0.61) or DBP (+0.5 mmHg, p = 0.53).
  - **Golzarand et al. (2016, *Nutr Metab Cardiovasc Dis*, `PMID 27287826`):** Meta-analysis of 30 vitamin D3 RCTs (n = 4,744) showed no overall BP effect (SBP −0.68 mmHg; DBP −0.57 mmHg). Exploratory subgroups differed by dose/duration/BMI, and **co-administered calcium raised BP** (SBP +3.64 mmHg [3.15–4.13]; DBP +1.71 mmHg [1.25–2.18]).
- **Drug–Vitamin D Literature:** Robien et al. (2013, *Nutr Clin Pract*, `PMID 23307906`, 109 human reports) highlights hypercalcemia risk with **thiazide diuretics plus calcium/vitamin D** and CYP3A4 substrates (e.g., atorvastatin), rather than ACE inhibitors.

### 4. Indirect Context & Physician/Pharmacist Discussion Points
- **No autonomous prescription adjustment.** Because alacepril is a prescription ACE inhibitor, any concurrent supplement use should be reviewed with the treating physician or pharmacist.
- **Indirect confounders to screen:** (1) Excessive vitamin D3 causing hypercalcemia could theoretically compromise renal function and raise exposure to renally excreted captopril (`PMID 18360015`); (2) combination antihypertensive regimens containing **thiazide diuretics** raise hypercalcemia concerns if paired with vitamin D and calcium (`PMID 23307906`); (3) co-supplementation with **calcium** may modestly raise BP (`PMID 27287826`); (4) chronic kidney disease warrants standard clinical monitoring of renal function and electrolytes.
- **Key data gap:** No dedicated DDI trial tests cholecalciferol directly alongside alacepril (or ACEi-treated hypertensive cohorts stratified by severe deficiency).

```json
{
  "id": "vitamin_d3_plus_alacepril",
  "pair_a": "Vitamin D3",
  "pair_b": "Alacepril",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Alacépril",
  "name_en": "Vitamin D3 + Alacepril",
  "subtitle_fr": "Aucune interaction directe documentée ; synergie tensionnelle non confirmée cliniquement",
  "subtitle_en": "No documented direct interaction; blood pressure synergy unconfirmed clinically",
  "verdict_fr": "Aucune interaction directe pharmacocinétique ou pharmacodynamique n'est documentée entre la vitamine D3 (cholécalciférol) et l'alacépril (inhibiteur de l'enzyme de conversion prescrit notamment au Japon). Les essais cliniques et méta-analyses sur la vitamine D ne confirment pas non plus de synergie tensionnelle fiable avec le blocage du système rénine-angiotensine. À doses nutritionnelles usuelles, l'association apparaît globalement neutre, mais toute prise chez un patient sous alacépril reste à discuter avec le médecin ou le pharmacien (fonction rénale, calcémie, co-médications).",
  "verdict_en": "No direct pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and alacepril (a prescription ACE inhibitor used mainly in Japan). Randomized trials and meta-analyses of vitamin D also do not confirm a reliable additive blood pressure synergy with renin-angiotensin system blockade. At standard nutritional intakes, the combination appears broadly neutral, though concurrent use alongside prescription alacepril should still be reviewed with a physician or pharmacist, especially regarding renal function, calcium status, and co-medications.",
  "mechanism_fr": "L'alacépril est une prodrogue convertie in vivo (via désacétylation) en captopril actif et éliminée majoritairement par voie rénale (59 % de captopril total excrété dans les urines en 24 h). Il ne dépend pas principalement du CYP3A4 pour sa clairance, ni d'une chélation intestinale. La vitamine D3 subit une hydroxylation hépatique (CYP2R1) puis rénale (CYP27B1) et un catabolisme via CYP24A1, sans chevauchement métabolique majeur attendu. Sur le plan pharmacodynamique, malgré un rationnel préclinique liant la vitamine D à la répression de la rénine, l'inhibition enzymatique par l'alacépril et l'action hormonale du calcitriol restent indépendantes aux doses usuelles. Seul un excès marqué de vitamine D induisant une hypercalcémie pourrait altérer indirectement la fonction rénale et augmenter l'exposition au métabolite actif.",
  "mechanism_en": "Alacepril is a prodrug converted in vivo via deacetylation into active captopril and eliminated predominantly by the kidneys (59% of total captopril excreted in urine within 24 hours). Its clearance does not rely primarily on CYP3A4 metabolism or share an intestinal chelation pathway with vitamin D3. Cholecalciferol undergoes hepatic (CYP2R1) and renal (CYP27B1) hydroxylation, with catabolism mainly via CYP24A1, leaving no major predicted metabolic clash. Pharmacodynamically, although preclinical data linked vitamin D signaling to renin suppression, human studies have not translated this into consistent additive RAS blockade with ACE inhibition. Only marked vitamin D excess causing hypercalcemia could plausibly impair renal function and indirectly increase plasma exposure to renally cleared captopril.",
  "clinical_evidence_fr": "Aucun article PubMed n'évalue directement vitamine D3 + alacépril. Les preuves reposent sur la pharmacocinétique de l'alacépril (Onoyama 1985 ; Nonoguchi 2008 : captopril plasmatique corrélé à la créatininémie) et des essais de classe. Une revue systématique de 109 études humaines (Robien 2013) met surtout en avant les thiazidiques associés au calcium/vitamine D et le CYP3A4, sans alerte spécifique IEC. Une méta-analyse IPD (46 ECR, n = 4 541 ; Beveridge 2015) est nulle sur la PA (PAS 0,0 ; PAD −0,1 mmHg), comme un ECR D3 sur 18 mois (n = 322 ; Scragg 2014). Un ECR avec test au captopril (n = 84 ; McMullan 2017, ergocalciférol) est nul sur le SRA rénal (p = 0,83). Sur 30 ECR D3 (n = 4 744 ; Golzarand 2016), l'effet global est nul, mais vitamine D3 + calcium élève la PAS (+3,64 mmHg) et la PAD (+1,71 mmHg).",
  "clinical_evidence_en": "No PubMed studies directly evaluate vitamin D3 plus alacepril. Evidence relies on alacepril pharmacokinetics (Onoyama 1985; Nonoguchi 2008: plasma captopril correlates linearly with serum creatinine) and class-level data. A systematic review of 109 human drug–vitamin D reports (Robien 2013) highlights thiazides with calcium/vitamin D and CYP3A4 substrates rather than ACE inhibitors. An IPD meta-analysis (46 RCTs, n = 4,541; Beveridge 2015) found null blood pressure effects (SBP 0.0; DBP -0.1 mmHg), matching an 18-month high-dose D3 RCT (n = 322; Scragg 2014). A captopril-challenge RCT (n = 84; McMullan 2017, ergocalciferol) showed no renal RAS shift (p = 0.83). A 30-RCT D3 meta-analysis (n = 4,744; Golzarand 2016) was overall null, though added calcium raised SBP (+3.64) and DBP (+1.71 mmHg).",
  "guidance_fr": "Discussion préalable recommandée avec le médecin ou le pharmacien avant d'associer ou d'ajuster un complément de vitamine D3 chez un patient traité par alacépril. La vitamine D3 ne doit pas être considérée comme un traitement antihypertenseur d'appoint ni motiver de modification de l'alacépril. En pratique, l'équipe soignante évalue la pertinence d'une supplémentation (statut 25(OH)D), évite les apports excessifs pouvant exposer à une hypercalcémie, et vérifie les co-prescriptions éventuelles (diurétique thiazidique ou suppléments calciques pouvant majorer respectivement le risque d'hypercalcémie ou influencer la tension artérielle). Une vigilance rénale (créatininémie/DFG) et ionique s'impose en cas d'insuffisance rénale chronique, puisque l'accumulation du captopril actif dépend étroitement de la filtration glomérulaire.",
  "guidance_en": "Discuss starting or modifying vitamin D3 supplementation with the prescribing physician or pharmacist when taking alacepril. Vitamin D3 should not be used as an antihypertensive adjunct or as a basis to alter prescription ACE inhibitor therapy. Clinicians typically evaluate baseline need (such as 25(OH)D status), avoid excessive doses that could precipitate hypercalcemia, and check co-medications—particularly thiazide diuretics (hypercalcemia risk with calcium/vitamin D) and standalone calcium supplements (which modestly raised blood pressure in meta-analysis). Monitoring renal function and electrolytes is prudent in chronic kidney disease, since plasma concentrations of alacepril's active captopril metabolite rise linearly as kidney clearance declines. Do not adjust prescription dosing without medical oversight.",
  "pmids": [
    "2203579",
    "3899460",
    "18360015",
    "25775274",
    "28033130",
    "27287826",
    "24980662",
    "23307906"
  ],
  "refs": [
    {
      "label": "Beveridge et al., JAMA Intern Med 2015 — IPD meta-analysis: vitamin D and blood pressure (46 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
    },
    {
      "label": "McMullan et al., J Hypertens 2017 — RCT: vitamin D, captopril-assessed RAS activity, and BP",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28033130/"
    },
    {
      "label": "Golzarand et al., Nutr Metab Cardiovasc Dis 2016 — Meta-analysis: vitamin D3 and BP (30 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27287826/"
    },
    {
      "label": "Robien et al., Nutr Clin Pract 2013 — Systematic review of human drug–vitamin D interactions",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Nonoguchi et al., Hypertens Res 2008 — Alacepril active metabolite levels in renal impairment",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18360015/"
    },
    {
      "label": "Onoyama et al., Clin Pharmacol Ther 1985 — Human pharmacokinetics and renal excretion of alacepril",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3899460/"
    }
  ]
}
```