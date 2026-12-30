<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_rilmenidine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Rilmenidine

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (benign / theoretical edge-case monitoring only) | **Category:** OTC × Rx (prescription centrally acting antihypertensive)

### 1. Direct Human Evidence
A targeted NCBI PubMed search returned **zero direct human studies** assessing co-administration of vitamin D3 (cholecalciferol, calcitriol, ergocalciferol, or 25-hydroxyvitamin D) with rilmenidine. Major pharmacological monographs—including the French ANSM official listing for Hyperium 1 mg (rilmenidine)—do not list vitamin D or cholecalciferol among contraindicated or precautionary interactions (listed precautions focus on alcohol, heart-failure beta-blockers, and sodium oxybate).

### 2. Pharmacokinetic Evaluation (Absorption, Protein Binding, Metabolism, Renal Clearance)
- **Rilmenidine** displays near-complete oral bioavailability (~100%), peak plasma concentration around 2 hours, negligible presystemic first-pass extraction, and low plasma protein binding (<10%), with an apparent volume of distribution near 5 L/kg (315 L) and normal elimination half-life of ~8 hours (Genissel, 1989; PMID 2782323). Hepatic biotransformation is minimal—no metabolites are detected in plasma and only trace hydrolysis/oxidation products appear in urine. Approximately **65% of the dose is excreted unchanged in urine**, accounting for roughly two-thirds of total plasma clearance (~450 mL/min).
- **Vitamin D3** is a lipophilic secosteroid hydroxylated primarily by hepatic CYP2R1 and renal CYP27B1 and cleared via CYP24A1 and CYP3A4 pathways. Because rilmenidine does not rely on cytochrome P450 metabolism or extensive plasma protein binding, **classic CYP-mediated, first-pass, or protein-displacement interactions are pharmacologically unlikely**.
- **Renal-function edge case:** Rilmenidine clearance declines linearly with creatinine clearance; elimination half-life is prolonged by ~50% in older adults (to ~12 hours per ANSM Hyperium 1 mg monograph) and clearance drops ~50% in elderly cohorts vs ~20% in hepatic insufficiency (Singlas, 1988; PMID 2894159). Standard dosing applies when CrCl > 15 mL/min per the ANSM monograph. Conversely, chronic supraphysiologic vitamin D3 exceeding the **EFSA Tolerable Upper Intake Level (100 µg/day = 4,000 IU/day for adults)** increases the risk of persistent hypercalciuria (EFSA NDA Panel, 2023; PMID 37560437) and vitamin D-mediated hypercalcemia, nephrocalcinosis, or kidney injury (Tebben, 2016; PMID 27588937). Therefore, only *excessive/toxic* vitamin D3 exposure causing renal decline could theoretically increase systemic rilmenidine exposure.

### 3. Pharmacodynamic & Geroscience Evaluation
- **Blood pressure:** Rilmenidine reduces blood pressure via selective I1-imidazoline receptor activation centrally (sympathetic tone reduction) and renal Na+/H+ antiport inhibition (Reid, 2000; PMID 10921529). For vitamin D supplementation, human blood-pressure effects are minimal and inconsistent: an umbrella meta-analysis of 21 meta-analyses found very small weighted mean differences (**SBP −0.69 mm Hg**, 95% CI −1.35 to −0.04; **DBP −0.66 mm Hg**, 95% CI −1.05 to −0.27) with **non-significant standardized mean differences** (Meng et al., 2023; PMID 37612170). A 2024 network meta-analysis of 23 RCTs (n = 2,218) found no significant SBP, DBP, 24-hour ambulatory BP, or heart-rate effect of vitamin D versus placebo (Qi et al., 2024; PMID 38296289). This falls far short of evidence for a clinically meaningful antihypertensive synergy.
- **Longevity context:** Rilmenidine garnered geroscience interest after extending lifespan and healthspan in *C. elegans* through the I1-imidazoline receptor `nish-1` and autophagy, alongside caloric-restriction-like transcriptional signatures in mouse liver and kidney (Bennett et al., 2023; PMID 36670049). **No human longevity trials** exist for rilmenidine alone or combined with vitamin D3.

### 4. Clinical & Safety Framing (Physician/Pharmacist Discussion Only)
Because rilmenidine is a prescription antihypertensive, patients should **discuss any supplement regimen with their prescribing physician or pharmacist**, never alter prescription dosing independently, and note high-dose therapeutic vitamin D3, chronic kidney disease, hypercalcemia history, or concomitant calcium/thiazide use. Routine blood pressure monitoring and periodic serum 25(OH)D, calcium, and renal-function checks are prudent when higher-dose vitamin D3 is medically prescribed.

### 5. Verified Primary Sources
PMIDs verified live via NCBI PubMed `esummary.fcgi`: `2782323`, `2894159`, `10921529`, `37612170`, `38296289`, `37560437`, `27588937`, `36670049`.

```json
{
  "id": "vitamin_d3_plus_rilmenidine",
  "pair_a": "Vitamin D3",
  "pair_b": "Rilmenidine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Rilménidine",
  "name_en": "Vitamin D3 + Rilmenidine",
  "subtitle_fr": "Aucune interaction directe documentée ; voies métaboliques distinctes (élimination rénale inchangée de la rilménidine).",
  "subtitle_en": "No documented direct interaction; distinct clearance pathways (unchanged renal excretion of rilmenidine).",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée chez l'humain entre la vitamine D3 (cholécalciférol) et la rilménidine (antihypertenseur central sur ordonnance). Les effets tensionnels de la vitamine D restent minimes et inconstants, ne démontrant pas de synergie clinique. Association jugée neutre aux apports usuels (≤ 4 000 UI/j), sous réserve d'un avis médical ou pharmaceutique.",
  "verdict_en": "No direct human pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and prescription rilmenidine (a centrally acting antihypertensive). Vitamin D blood-pressure effects are minimal and inconsistent, not establishing clinical synergy. Rated neutral at standard nutritional intakes (≤ 4,000 IU/day), pending physician or pharmacist review.",
  "mechanism_fr": "La rilménidine présente une biodisponibilité orale proche de 100 %, une liaison faible aux protéines plasmatiques (< 10 %) et un métabolisme hépatique très faible, sans implication significative des cytochromes P450 : environ 65 % de la dose est éliminée inchangée par le rein (demi-vie ~8 h, ~12 h chez le sujet âgé). La vitamine D3 suit des voies distinctes (hydroxylations CYP2R1/CYP27B1, catabolisme CYP24A1/CYP3A4). Un risque indirect n'existerait qu'en cas d'intoxication vitaminique D provoquant hypercalcémie et atteinte rénale, susceptibles de réduire la clairance de la rilménidine.",
  "mechanism_en": "Rilmenidine has near-complete oral bioavailability (~100%), low plasma protein binding (<10%), and very weak hepatic metabolism without meaningful CYP450 dependence: about 65% of the dose is excreted unchanged in urine (half-life ~8 h, ~12 h in older adults). Vitamin D3 uses distinct pathways (CYP2R1/CYP27B1 activation, CYP24A1/CYP3A4 catabolism). An indirect mechanism would arise only if toxic vitamin D3 excess caused hypercalcemia and kidney injury, potentially reducing rilmenidine clearance.",
  "clinical_evidence_fr": "La recherche PubMed n'identifie aucune étude clinique humaine directe évaluant l'association vitamine D3 + rilménidine, et la monographie ANSM d'Hyperium 1 mg ne mentionne pas la vitamine D. Une méta-analyse parapluie (21 méta-analyses, Meng 2023) rapporte des baisses tensionnelles très faibles (PAS −0,69 mm Hg, PAD −0,66 mm Hg ; SMD non significatives), tandis qu'une méta-analyse en réseau (23 ECR, n = 2 218, Qi 2024) ne retrouve aucun effet significatif de la vitamine D contre placebo. L'intérêt géroscience de la rilménidine reste préclinique (C. elegans et souris, Bennett 2023), sans essai humain.",
  "clinical_evidence_en": "PubMed identifies zero direct human clinical studies evaluating vitamin D3 plus rilmenidine, and the official ANSM Hyperium 1 mg monograph lists no vitamin D interaction. An umbrella meta-analysis (21 meta-analyses, Meng 2023) found tiny weighted mean BP reductions (SBP −0.69 mm Hg, DBP −0.66 mm Hg; SMDs non-significant), while a network meta-analysis (23 RCTs, n = 2,218, Qi 2024) found no significant BP effect of vitamin D versus placebo. Rilmenidine's geroscience interest remains preclinical (C. elegans and mice, Bennett 2023), with no human longevity trials.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien indispensable avant d'introduire ou d'ajuster un complément en vitamine D3 sous rilménidine (médicament sur ordonnance) : ne jamais modifier seul la dose antihypertensive. Rester dans la limite supérieure de sécurité adulte EFSA (100 µg/j = 4 000 UI/j, apports cumulés) sauf prescription médicale encadrée. Signaler toute insuffisance rénale, antécédent d'hypercalcémie, prise de calcium/thiazidique ou dose thérapeutique élevée, et maintenir le suivi habituel de la tension artérielle, de la calcémie et de la fonction rénale.",
  "guidance_en": "Discuss any vitamin D3 supplementation with a prescribing physician or pharmacist when taking prescription rilmenidine, and never adjust antihypertensive dosing independently. Stay within the EFSA adult tolerable upper intake level (100 µg/day = 4,000 IU/day total intake) unless supervised medically. Flag chronic kidney disease, prior hypercalcemia, calcium/thiazide co-therapy, or high-dose therapeutic vitamin D3, and maintain routine blood pressure, serum calcium, and renal-function monitoring as directed.",
  "pmids": [
    "2782323",
    "2894159",
    "10921529",
    "37612170",
    "38296289",
    "37560437",
    "27588937",
    "36670049"
  ],
  "refs": [
    {
      "label": "Genissel P (1989) - Pharmacokinetics of rilmenidine (Am J Med, PMID 2782323)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2782323/"
    },
    {
      "label": "Singlas E (1988) - Rilmenidine PK in renal/hepatic impairment (Am J Cardiol, PMID 2894159)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2894159/"
    },
    {
      "label": "Meng R (2023) - Vitamin D and BP umbrella meta-analysis (Clin Ther, PMID 37612170)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37612170/"
    },
    {
      "label": "Qi S (2024) - Vitamins in essential hypertension NMA (BMJ Open, PMID 38296289)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38296289/"
    },
    {
      "label": "EFSA NDA Panel (2023) - Vitamin D UL 100 ug/day (EFSA J, PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "ANSM BDPM - HYPERIUM 1 mg (rilmenidine) official monograph",
      "url": "https://base-donnees-publique.medicaments.gouv.fr/medicament/67541600/extrait"
    }
  ]
}
```