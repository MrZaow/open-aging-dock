<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_piracetam_post_cabg_cognition | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict: `CAUTION` (Severity 2 / 4)

There is **no known direct pharmacokinetic drug-drug interaction** between cholecalciferol (vitamin D3) and piracetam, and **no human randomized controlled trial (RCT)** has tested their combination for cognitive outcomes after coronary artery bypass grafting (CABG). A contextual **`CAUTION` (severity 2/4)** verdict applies because this OTC×Rx pairing involves a **prescription drug with antiplatelet and renal-clearance constraints** in a **high-risk post-cardiac-surgery context**, alongside mixed single-agent evidence and high-dose vitamin D3 safety limits.

---

### 1. Pharmacokinetic & Pharmacodynamic Assessment

- **Direct CYP450 / Transport Interaction (Very Low):** Per European SmPC pharmacology for piracetam, ~90% or more of a dose is excreted unchanged renally, with negligible hepatic metabolism and no clinically meaningful inhibition of major CYP450 isoforms at therapeutic concentrations. No known interference exists with vitamin D3 activation (CYP2R1, CYP27A1, CYP27B1) or catabolism (CYP24A1).
- **Antiplatelet / Bleeding Precaution (Post-CABG Relevant):** Piracetam inhibits platelet aggregation in humans. In a 2-year double-blind post-stroke RCT (*J Neurol Sci* 2000; n=563; PMID 11099714), piracetam (1,600 mg t.i.d.) versus aspirin (200 mg t.i.d.) showed no statistically significant difference or equivalence overall (ITT events 15.2% vs. 11.7%), with similar rates among in-vitro antiplatelet responders (10.1% vs. 9.7%) and fewer discontinuations on piracetam (p=0.0039). European SmPCs advise caution with anticoagulants, antiplatelets (including low-dose aspirin), and major surgery—routine elements of post-CABG care.
- **Renal Clearance × Excess Vitamin D3:** Piracetam relies on renal elimination (contraindicated if CrCl <20 mL/min; dose adjustment for CrCl 20–79 mL/min). Physiological vitamin D3 does not impair renal function, but chronic excess above the **EFSA adult tolerable upper intake level (UL) of 100 µg/day (4,000 IU/day)** (EFSA NDA Panel 2023; PMID 37560437; endpoint persistent hypercalciuria, LOAEL 250 µg/day) increases hypercalciuria, hypercalcemia, and nephrocalcinosis risk—potentially worsening renal clearance and causing piracetam accumulation, especially alongside thiazide diuretics or post-CABG renal vulnerability.
- **Theoretical Calcium-Signaling Note:** Malykh & Sadaie (*Drugs* 2010; PMID 20166767) note uncertainty around piracetam's mechanisms, including proposed neuronal calcium-influx effects, warranting theoretical awareness under persistent calcium dysregulation; no clinical adverse event with vitamin D3 is documented.

---

### 2. Human Clinical Evidence Summary

- **Combination Trials:** Direct PubMed searches found **zero human studies** combining vitamin D3 and piracetam for post-CABG cognition (pre-fetched hits were unrelated: levetiracetam/BMD and a 1990 rat rickets paper).
- **Piracetam in Cardiac Surgery (Small, Mixed RCTs):**
  - *Szalma et al., Ann Thorac Surg 2006* (PMID 16996947; n=98 CABG; trial regimen IV 150 mg/kg/day [300 mg/kg surgery day], then oral 12 g/day to 6 weeks): 6-week composite cognition improved per-protocol (1.848, p=0.041) but only trended in ITT (1.624, p=0.064).
  - *Holinski et al., Med Sci Monit 2008* (PMID 18971883; n=120 isolated CABG): single intraoperative 12 g piracetam attenuated day-3 cognitive decline versus placebo (p<0.0005), though both groups declined.
  - *Holinski et al., Ann Thorac Cardiovasc Surg 2011* (PMID 21597409; n=88 valve surgery): single 12 g piracetam showed **no benefit** over placebo (p=0.955).
- **Vitamin D & Postoperative Cognition (Observational Only):**
  - *Meta-analysis, J Clin Anesth 2022* (PMID 35255352; 7 cohorts, n=2,673): preoperative deficiency—not insufficiency (OR 0.88, p=0.66)—linked to POD/POCD (OR 1.54, 95% CI 1.21–1.97; 95% PI 0.89–2.67).
  - *CABG cohort, Heart Surg Forum 2020* (PMID 32524976; n=212, age >65 y): 65.1% had preoperative 25-OHD <25 nmol/L, associated with delirium (30.2% incidence). No RCT confirms cognitive benefit from supplementation.

---

### 3. Clinical Governance & Safe Framing

Any decision involving piracetam post-CABG requires **physician or pharmacist discussion only**—never autonomous initiation or dosing. Care-team review should cover concomitant antithrombotics, renal function (CrCl/eGFR), serum calcium and 25-OHD levels, and keeping total vitamin D within the EFSA 100 µg/day (4,000 IU/day) adult UL unless medically supervised.

```json
{
  "id": "vitamin_d3_plus_piracetam_post_cabg_cognition",
  "pair_a": "Vitamin D3",
  "pair_b": "Piracetam (post-CABG cognition)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Piracétam (cognition post-pontage)",
  "name_en": "Vitamin D3 + Piracetam (post-CABG cognition)",
  "subtitle_fr": "Aucune interaction directe connue, mais prudence contextuelle post-pontage (hémostase, rein, preuves cliniques limitées).",
  "subtitle_en": "No known direct PK interaction, but post-CABG clinical caution applies (bleeding, renal clearance, limited evidence).",
  "verdict_fr": "Prudence modérée (niveau 2/4), non pas en raison d'une interaction pharmacocinétique directe démontrée, mais du contexte post-pontage coronarien (CABG) et de l'absence d'essai clinique testant l'association. Le piracétam n'est pas un traitement standard validé après CABG et modifie l'agrégation plaquettaire, tandis qu'une supplémentation excessive en vitamine D3 expose à une hypercalciurie/hypercalcémie pouvant altérer la fonction rénale dont dépend l'élimination du piracétam.",
  "verdict_en": "Moderate caution (severity 2/4)—not due to a proven direct pharmacokinetic drug-drug interaction, but because of the post-CABG clinical context and complete absence of combination trials. Piracetam is not established standard-of-care for post-CABG cognition and inhibits platelet aggregation, while excessive vitamin D3 intake risks hypercalciuria/hypercalcemia that could compromise renal function, the sole clearance route for piracetam.",
  "mechanism_fr": "Le risque d'interaction pharmacocinétique directe est jugé très faible : le piracétam est éliminé à ~90 % ou plus sous forme inchangée par voie rénale sans inhiber significativement les principaux cytochromes P450 aux concentrations thérapeutiques, n'interagissant donc pas de façon connue avec les hydroxylations CYP2R1/CYP27A1/CYP27B1/CYP24A1 de la vitamine D3. Deux points indirects méritent néanmoins attention : (1) le piracétam inhibe l'agrégation plaquettaire et impose une prudence avec les antiagrégants/anticoagulants usuels après CABG (y compris l'aspirine à faible dose) ; (2) un excès chronique de vitamine D3 (>100 µg/j, soit 4 000 UI/j, UL EFSA) favorise hypercalciurie et hypercalcémie, susceptibles d'altérer le rein et d'accumuler le piracétam (contre-indiqué si ClCr <20 mL/min). Un influx calcique neuronal lié au piracétam est aussi évoqué en théorie.",
  "mechanism_en": "Direct pharmacokinetic interaction potential is very low: piracetam is excreted ~90% or more unchanged via the kidneys without clinically meaningful inhibition of major hepatic CYP450 isoforms at therapeutic concentrations, so no known interference with vitamin D3 hydroxylation (CYP2R1/CYP27A1/CYP27B1/CYP24A1) occurs. Two indirect mechanisms warrant attention post-CABG: (1) piracetam inhibits platelet aggregation, warranting caution alongside post-CABG antiplatelets or anticoagulants (including low-dose aspirin); (2) chronic excess vitamin D3 above the EFSA adult UL (100 µg/day, 4,000 IU/day) risks persistent hypercalciuria and hypercalcemia, potentially impairing renal function and causing piracetam accumulation (contraindicated if CrCl <20 mL/min). A theoretical neuronal calcium-influx effect of piracetam is also noted in reviews.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué l'association vitamine D3 + piracétam pour la cognition post-CABG. Pris séparément, deux petits ECR ont suggéré un signal cognitif du piracétam après pontage : Szalma et al. (2006, n=98, 6 semaines) montrent un effet per-protocol significatif (p=0,041) mais une simple tendance en intention de traiter (p=0,064) ; Holinski et al. (2008, n=120) rapportent un moindre déclin à J3 (p<0,0005). En revanche, un ECR ultérieur en chirurgie cardiaque valvulaire (Holinski et al., 2011, n=88) est négatif (p=0,955). Un ECR sur 2 ans post-AVC (n=563) confirme un effet antiagrégant variable du piracétam face à l'aspirine. Pour la vitamine D, une méta-analyse (2022, n=2 673) lie la carence préopératoire au delirium/TDPO (OR=1,54 ; IC95 % 1,21-1,97 ; IP95 % 0,89-2,67) et une cohorte CABG (2020, n=212) associe 25-OHD <25 nmol/L au delirium, sans preuve interventionnelle cognitive.",
  "clinical_evidence_en": "No human clinical trial has evaluated Vitamin D3 combined with piracetam for post-CABG cognition. Separately, two small double-blind RCTs reported cognitive signals with piracetam in CABG: Szalma et al. (2006, n=98, 6 weeks) found significance per-protocol (p=0.041) but only a trend in intention-to-treat (p=0.064); Holinski et al. (2008, n=120) found less decline at postoperative day 3 (p<0.0005). However, a subsequent open-heart valve surgery RCT (Holinski et al., 2011, n=88) was null (p=0.955). A 2-year post-stroke RCT (n=563) confirms human antiplatelet activity with inter-individual non-response. For vitamin D, a 2022 meta-analysis (7 cohorts, n=2,673) links preoperative deficiency—not insufficiency—to POD/POCD (OR 1.54, 95% CI 1.21-1.97; 95% PI 0.89-2.67), and a CABG cohort (2020, n=212) associates 25-OHD <25 nmol/L with delirium; interventional cognitive RCTs are lacking.",
  "guidance_fr": "Discussion médicale obligatoire : le piracétam est un médicament de prescription qui ne doit jamais être initié ni ajusté sans l'avis du cardiologue, du chirurgien cardiaque, du médecin traitant ou du pharmacien, en particulier après un pontage coronarien. Signalez toute supplémentation en vitamine D3 (et tout diurétique thiazidique ou calcium associé) et tout traitement antiagrégant ou anticoagulant (ex. aspirine, clopidogrel, AOD/AVK). La pertinence d'une éventuelle prescription de piracétam, la surveillance biologique de la fonction rénale (ClCr/DFGe), de la calcémie et de la 25-OHD sérique, ainsi que le dépistage de signes hémorragiques ou de confusion doivent être décidés exclusivement par l'équipe médicale. Ne dépassez pas la limite supérieure de sécurité adulte EFSA pour la vitamine D (100 µg/j, soit 4 000 UI/j toutes sources confondues) sans suivi médical.",
  "guidance_en": "Physician/pharmacist discussion required: piracetam is a prescription medicine and must never be started, stopped, or adjusted without consulting the cardiologist, cardiac surgeon, prescribing physician, or pharmacist—especially following CABG. Disclose all vitamin D3 supplements (plus any calcium or thiazide diuretics) and all antiplatelet or anticoagulant medications (e.g., aspirin, clopidogrel, DOACs/warfarin). Any decision to prescribe piracetam, monitor renal function (CrCl/eGFR), serum calcium, and 25-OHD levels, or assess bleeding risk and postoperative cognitive symptoms belongs strictly to the clinical care team. Avoid exceeding the EFSA adult tolerable upper intake level for vitamin D (100 µg/day or 4,000 IU/day from all sources) unless specifically directed and monitored by a physician.",
  "pmids": [
    "16996947",
    "18971883",
    "21597409",
    "20166767",
    "11099714",
    "35255352",
    "32524976",
    "37560437"
  ],
  "refs": [
    {
      "label": "Szalma et al. (2006) Ann Thorac Surg — Piracetam CABG RCT (n=98)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16996947/"
    },
    {
      "label": "Holinski et al. (2008) Med Sci Monit — Piracetam CABG RCT (n=120)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18971883/"
    },
    {
      "label": "Holinski et al. (2011) Ann Thorac Cardiovasc Surg — Valve surgery RCT (n=88)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21597409/"
    },
    {
      "label": "J Neurol Sci (2000) — Piracetam vs ASA antiplatelet RCT (n=563)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11099714/"
    },
    {
      "label": "J Clin Anesth (2022) — Meta-analysis: vitamin D deficiency & POD/POCD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35255352/"
    },
    {
      "label": "EFSA NDA Panel (2023) — Vitamin D UL 100 ug/day (4,000 IU/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```