<!-- task_key=interaction_evidence_audit:ashwagandha_plus_levothyroxine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Pharmacology Verdict
**Classification: `CAUTION` — Severity `3/4` (clinically relevant pharmacodynamic and idiosyncratic safety risk).**

No randomized controlled trial (RCT) or human pharmacokinetic (PK) interaction study has directly evaluated co-administration of *Withania somnifera* (ashwagandha) with levothyroxine. Because levothyroxine has a narrow therapeutic index (NTI), even modest thyroid perturbations or unstandardized herbal potency can destabilize replacement therapy. Human trials (including a 2026 meta-analysis showing a modest pooled T4 increase), rare thyrotoxicosis/thyroiditis case reports, and cholestatic liver injury data support **avoiding unsupervised co-use** and consulting the prescribing physician or pharmacist.

### Human Clinical Evidence
- **Subclinical hypothyroidism RCT (`PMID 28829155`, Sharma et al., 2018; `PMID 37013429`, Javidi et al., 2023):** 50 adults (TSH 4.5–10 µIU/L) received ashwagandha root extract 600 mg/day or placebo for 8 weeks (4 withdrew, 2/group). Versus placebo, TSH fell (p < 0.001) and T3 (p = 0.0031) and T4 (p = 0.0096) rose. As summarized in `PMID 37013429`, T3 increased by 18.6% (4 wk, p = 0.012) and 41.5% (8 wk, p < 0.001), while T4 increased from baseline by 9.3% (4 wk, p = 0.002) and 19.6% (8 wk, p < 0.001). Mild transient adverse events: 4% (1/25) active vs 12% (3/25) placebo.
- **2026 Hormonal Meta-Analysis (`PMID 41740946`, Fornalik et al., 2026, *Planta Med*):** Across 23 placebo-controlled RCTs (n = 1,706; PROSPERO CRD42024611576), pooled effects showed **no significant change in TSH or T3**, but a **modest T4 increase (MD = +0.61 µg/dL, p = 0.02)** and lower cortisol (SMD = −1.18, p < 0.04).
- **Secondary RCT signal (`PMID 25624699`, Gannon et al., 2014):** In a bipolar trial safety subset (10/60 with abnormal thyroid indices), all 3 ashwagandha-assigned patients had T4 increases (+7%, +12%, +24%), whereas 6/7 placebo patients decreased (−4% to −23%).
- **Null / cautious evidence:** An 8-week safety RCT in 80 healthy volunteers (`PMID 33338583`, Verma et al., 2021; 300 mg twice daily) reported no significant thyroid-panel shift or adverse events. An endocrine review (`PMID 35952387`, Larsen et al., 2022, *J Clin Endocrinol Metab*) judged evidence for thyroid impact limited. `PMID 37013429` included only 4 herbal RCTs overall (n = 186; one ashwagandha).
- **Thyroid toxicity cases (ashwagandha alone; no co-prescribed levothyroxine reported):**
  - `PMID 16355578` (van der Hooft et al., 2005): 32-year-old woman on no other drugs developed thyrotoxicosis after increasing intake; resolved upon cessation.
  - `PMID 35475098` (Kamal et al., 2022): 73-year-old woman self-treating hypothyroidism for 2 years presented with **supraventricular tachycardia** and suppressed TSH; normalized after stopping.
  - `PMID 38559552` (Hayashi et al., 2024): 47-year-old man developed **painless thyroiditis** (low Doppler flow, deficient scintigraphy uptake) after 2 months of ashwagandha; resolved after discontinuation.
- **Hepatic safety signal:** `PMID 31991029` (Björnsson et al., 2020, Iceland + US DILIN) reported 5 cases of cholestatic/mixed liver injury (latency 2–12 wk, R ratios 1.4–3.3, prolonged pruritus/hyperbilirubinemia 5–20 wk; recovery in 1–5 months in 4 followed patients, no liver failure). A 2026 review (`PMID 41502355`, Kumar et al., 2026) highlights CYP-mediated reactive intermediates as a plausible hepatotoxic mechanism alongside thyrotoxicosis and adrenal suppression risks.

### Mechanistic Evaluation
- **Pharmacodynamic (primary):** Additive T4 elevation or direct/immune-mediated thyroiditis could push fixed levothyroxine replacement into subclinical or overt thyrotoxicosis (arrhythmia, tremor, bone loss). Cortisol reduction (`PMID 41740946`) may also confound endocrine evaluation.
- **Pharmacokinetic (unproven):** No human trial confirms direct chelation, impaired absorption, or clinically relevant CYP, UGT, or P-gp interaction with levothyroxine. Because the liver handles thyroid-hormone deiodination, conjugation, and binding-protein synthesis, idiosyncratic liver injury adds an indirect safety concern.

### Clinical Guidance (Physician/Pharmacist Discussion Only)
Discuss starting, continuing, or stopping ashwagandha with the prescribing physician or pharmacist before combining it with levothyroxine; never self-adjust prescription doses. If supervised use is considered, clinicians may review follow-up thyroid labs (TSH, free T4, free T3) and pharmacists can review supplement timing relative to levothyroxine intake. Seek prompt care for excess thyroid symptoms (palpitations, tachycardia, tremor, heat intolerance, anxiety, weight loss) or liver injury signs (jaundice, pruritus, dark urine, nausea, abdominal discomfort, unusual fatigue).

```json
{
  "id": "ashwagandha_plus_levothyroxine",
  "pair_a": "Ashwagandha",
  "pair_b": "Levothyroxine",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Ashwagandha + Lévothyroxine",
  "name_en": "Ashwagandha + Levothyroxine",
  "subtitle_fr": "Risque pharmacodynamique d'hyperthyroïdie iatrogène ou de déstabilisation de la TSH ; prudence hépatique additionnelle",
  "subtitle_en": "Pharmacodynamic risk of excess thyroid hormone or TSH destabilization, plus rare hepatic injury concerns",
  "verdict_fr": "Prudence clinique (niveau 3/4). Aucun essai humain n'a étudié directement la co-administration d'ashwagandha et de lévothyroxine. Toutefois, la lévothyroxine possède une marge thérapeutique étroite, et l'ashwagandha montre dans plusieurs données humaines un potentiel de hausse de la thyroxine (T4), ainsi que de rares cas de thyrotoxicose et de thyroïdite indolore. À ne pas associer sans avis préalable du médecin prescripteur ou du pharmacien.",
  "verdict_en": "Clinical caution (severity 3/4). No human trial has directly evaluated co-administration of ashwagandha and levothyroxine. However, levothyroxine is a narrow therapeutic index prescription hormone, and human data show ashwagandha may modestly raise thyroxine (T4), alongside rare published cases of thyrotoxicosis and painless thyroiditis. Do not combine without prior discussion with the prescribing physician or pharmacist.",
  "mechanism_fr": "Interaction principalement pharmacodynamique et non pharmacocinétique prouvée. Aucun essai clinique ne démontre une chélation directe ni une inhibition/induction pertinente des CYP, UGT ou P-gp vis-à-vis de la lévothyroxine. En revanche, l'ashwagandha peut stimuler l'axe thyroïdien (hausse de T4 et parfois baisse de TSH), créant un risque d'effet additif et de surdosage hormonal relatif. Des cas rares de thyroïdite indolore suggèrent aussi une toxicité thyroïdienne directe ou immunomédiée. Une hépatotoxicité cholestatique idiosyncrasique est par ailleurs documentée ; le foie assurant une partie de la désiodation, de la conjugaison et de la synthèse protéique de liaison, cette atteinte constitue un risque indirect supplémentaire.",
  "mechanism_en": "Primarily a potential pharmacodynamic interaction rather than a proven pharmacokinetic one. No human study confirms direct physical chelation, malabsorption, or clinically meaningful CYP, UGT, or P-gp modulation affecting levothyroxine. Instead, ashwagandha may increase circulating T4 (and occasionally lower TSH), creating an additive thyroid-stimulating risk against a narrow therapeutic index drug. Rare cases of painless thyroiditis also suggest possible direct or immune-mediated thyroid injury. Separately, idiosyncratic cholestatic liver injury has been reported; because the liver mediates deiodination, conjugation, and binding-protein synthesis, hepatic stress represents an additional indirect safety concern.",
  "clinical_evidence_fr": "Aucune étude clinique dédiée n'évalue l'association directe. Chez l'humain en hypothyroïdie infraclinique (n = 50, 600 mg/j sur 8 semaines ; PMID 28829155, synthétisé dans PMID 37013429), l'ashwagandha a abaissé la TSH (p < 0,001) et élevé T3 (+41,5 %) et T4 (+19,6 %) à 8 semaines. Une méta-analyse de 23 essais randomisés (1 706 adultes ; PMID 41740946) ne retrouve pas d'effet global sur TSH ni T3, mais confirme une hausse modeste de T4 (+0,61 µg/dL, p = 0,02). À l'inverse, un essai de tolérance chez 80 adultes sains (PMID 33338583) n'observe aucune variation thyroïdienne significative, et une revue endocrinienne (PMID 35952387) juge les preuves cliniques limitées. Enfin, des cas rapportent une thyrotoxicose avec tachycardie supraventriculaire (PMID 35475098), une thyroïdite indolore (PMID 38559552) et des hépatites cholestatiques (5 cas ; PMID 31991029) sous ashwagandha seul.",
  "clinical_evidence_en": "No dedicated clinical trial assesses direct co-administration. In an 8-week RCT in subclinical hypothyroidism (n = 50, 600 mg/day; PMID 28829155, summarized in PMID 37013429), ashwagandha lowered TSH (p < 0.001) and raised T3 (+41.5%) and T4 (+19.6%) at week 8. A 2026 meta-analysis of 23 RCTs (1,706 adults; PMID 41740946) found no pooled effect on TSH or T3, yet confirmed a modest T4 rise (MD +0.61 µg/dL, p = 0.02). Conversely, an 8-week safety RCT in 80 healthy adults (PMID 33338583) found no significant thyroid shift, and an endocrine review (PMID 35952387) described clinical evidence as limited. Independent case literature under ashwagandha alone documents thyrotoxicosis with supraventricular tachycardia (PMID 35475098), painless thyroiditis (PMID 38559552), and cholestatic/mixed liver injury (5 cases; PMID 31991029).",
  "guidance_fr": "Ne pas débuter, poursuivre ni interrompre l'ashwagandha en parallèle d'une lévothyroxine sans en discuter d'abord avec le médecin prescripteur ou le pharmacien. Ne jamais ajuster seul un traitement thyroïdien. Si un clinicien autorise un essai encadré, un suivi biologique (TSH, T4 libre, T3 libre) et la réévaluation d'éventuels symptômes doivent être planifiés avec lui. Le pharmacien peut aussi vérifier la séparation horaire d'administration, l'absorption de la lévothyroxine étant sensible aux compléments. Signaler immédiatement tout signe évoquant un excès thyroïdien (palpitations, tachycardie, tremblements, intolérance à la chaleur, perte de poids, anxiété) ou une atteinte hépatique (ictère, prurit, urines foncées, nausées, fatigue marquée).",
  "guidance_en": "Do not start, continue, or stop ashwagandha alongside levothyroxine without first consulting the prescribing physician or pharmacist. Never self-adjust prescription thyroid medication. If a clinician approves supervised use, discuss whether follow-up thyroid panel testing (TSH, free T4, free T3) is appropriate, and review supplement timing with a pharmacist given levothyroxine's broad sensitivity to co-ingested products. Seek prompt medical evaluation for any signs of excess thyroid hormone (palpitations, rapid heartbeat, tremors, heat intolerance, anxiety, unexplained weight loss) or liver injury (jaundice, itching, dark urine, nausea, abdominal discomfort, unusual fatigue).",
  "pmids": [
    "41740946",
    "28829155",
    "37013429",
    "35952387",
    "33338583",
    "35475098",
    "38559552",
    "31991029"
  ],
  "refs": [
    {
      "label": "NCCIH — Ashwagandha Health Information",
      "url": "https://www.nccih.nih.gov/health/ashwagandha"
    },
    {
      "label": "Fornalik et al. (2026), Planta Med — Hormonal meta-analysis (PMID 41740946)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41740946/"
    },
    {
      "label": "Sharma et al. (2018), J Altern Complement Med — Subclinical hypothyroid RCT (PMID 28829155)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28829155/"
    },
    {
      "label": "Kamal et al. (2022), Cureus — Thyrotoxicosis with SVT (PMID 35475098)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35475098/"
    },
    {
      "label": "Hayashi et al. (2024), Cureus — Painless thyroiditis case (PMID 38559552)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38559552/"
    },
    {
      "label": "Björnsson et al. (2020), Liver Int — Ashwagandha liver injury series (PMID 31991029)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31991029/"
    }
  ]
}
```