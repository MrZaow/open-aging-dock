<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_lithium_low_dose_prescription | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Vitamin D3 + Lithium (Low-Dose Prescription)

**Classification:** `CAUTION` | **Severity:** `2 / 4` (moderate, monitoring-based precaution; not a contraindication)

#### 1. Scope and Clinical Framing
This audit evaluates concurrent OTC vitamin D3 (cholecalciferol) and **low-dose prescription lithium** (for example, subtherapeutic psychiatric or experimental cognitive regimens targeting 0.25–0.5 mEq/L, distinct from nutritional microdoses). All prescription-lithium decisions, supplement adjustments, and laboratory monitoring must be guided strictly by a **physician or pharmacist**—never self-directed.

#### 2. Pharmacokinetic Profile
- **No direct PK interaction:** Lithium is a monovalent cation (`Li+`) eliminated almost exclusively unchanged by the kidneys without CYP450, UGT, or P-gp metabolism.
- **No confirmed absorption or chelation clash:** Cholecalciferol undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation; no clinically significant pharmacokinetic alteration by low-dose lithium is established in human trials.

#### 3. Pharmacodynamic Convergence (Calcium–PTH–Renal Axis)
- **Lithium effects:** Lithium antagonizes the parathyroid and renal calcium-sensing receptor (CaSR) and stimulates parathyroid cell proliferation via Wnt signaling, reducing urinary calcium excretion and promoting hyperparathyroidism; nephrogenic diabetes insipidus and dehydration can further compound hypercalcemia (PMID 36963758).
- **Vitamin D3 effects:** Vitamin D supplements and active 1α-hydroxylated analogs increase intestinal calcium absorption, renal calcium reabsorption, and—in excess—bone resorption (PMID 34774245).
- **Net risk:** Combining prescription lithium with **high-dose/bolus cholecalciferol** or **active vitamin D analogs** can unmask or amplify hypercalcemia when parathyroid feedback is already impaired. Standard repletion of confirmed deficiency is not contraindicated, but warrants biochemical surveillance.

#### 4. Human Clinical Evidence Summary
- **Lithium endocrine risk (standard-dose cohorts):** McKnight et al. (2012, *Lancet*, 385 studies; PMID 22265699) reported mean increases of **+0.09 mmol/L** serum calcium (p=0.009) and **+7.32 pg/mL** PTH (p<0.0001), alongside a 15% reduction in maximal urinary concentrating ability. Vandermeulen et al. (2024; PMID 39192574) found pooled lithium-associated hypercalcemia prevalence of **3.17%** (total calcium) and **4.23%** (ionized calcium) versus 0.5% in healthy populations, with **51.28%** multiglandular disease.
- **Direct vitamin D-pathway co-exposure:** A geriatric case report documents hypercalcemia and hyperparathyroidism with concomitant lithium and **eldecalcitol**, an active vitamin D analog distinct from OTC cholecalciferol (Morimoto et al., 2020; PMID 32827187).
- **Randomized trials and low-dose gap:** In a 12-week double-blind RCT of cholecalciferol 5,000 IU/day in vitamin D-deficient bipolar depression (n=33; Marsh et al., 2017; PMID 28777983), supplementation was well tolerated and raised 25(OH)D to 28 ng/mL (remaining <30 ng/mL) without significant between-group MADRS improvement (p=0.89). Conversely, a 2-year RCT of low-dose prescription lithium (0.25–0.5 mEq/L) in older adults with amnestic MCI (n=61; Forlenza et al., 2019; PMID 30947755) did not evaluate vitamin D3 co-administration. Thus, both **clinical synergy** and **low-dose co-toxicity incidence** remain unquantified in dedicated RCTs.

#### 5. Practical Physician/Pharmacist Monitoring Framework
- Discuss baseline and periodic checks of **albumin-corrected or ionized serum calcium, intact PTH, 25(OH)D, and renal function** with the prescribing clinician—especially in older adults, renal impairment, dehydration, or concurrent calcium/thiazide use.
- **Hypercalcemia management:** An expert consensus algorithm (Kovacs et al., 2022; PMID 36547749) recommends repeating calcium and PTH within two weeks if albumin-corrected calcium exceeds the upper limit (rechecking in one week if PTH is low or one month if normal/high), acute evaluation above **2.8 mmol/L**, and endocrinology referral for persistent abnormalities.
- Because the prompt specifies low-dose prescription lithium, endocrine risk may be lower than in chronic full-dose maintenance, yet dedicated co-safety evidence is insufficient to waive physician-guided monitoring.

```json
{
  "id": "vitamin_d3_plus_lithium_low_dose_prescription",
  "pair_a": "Vitamin D3",
  "pair_b": "Lithium (Low-Dose Prescription)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Lithium (prescription à faible dose)",
  "name_en": "Vitamin D3 + Lithium (Low-Dose Prescription)",
  "subtitle_fr": "Aucune interaction CYP connue, mais vigilance calcique et parathyroïdienne à discuter avec le médecin",
  "subtitle_en": "No known CYP interaction, but additive calcium-parathyroid vigilance warrants physician oversight",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune interaction pharmacocinétique directe (CYP450, UGT, P-gp ou chélation) n'est documentée entre le cholécalciférol et le lithium. En revanche, leurs effets convergent sur l'homéostasie calcique. Le lithium expose à une élévation de la parathormone (PTH) et de la calcémie, tandis que la vitamine D3 augmente l'absorption intestinale du calcium. Un excès de vitamine D3 (ou un analogue actif) pourrait démasquer ou majorer une hypercalcémie latente. À ce jour, aucune synergie clinique prouvée ne justifie cette association à visée thymique ou cognitive, et aucun essai dédié n'évalue sa sécurité avec du lithium prescrit à faible dose. Toute supplémentation doit être discutée avec un médecin ou un pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no direct pharmacokinetic interaction (CYP450, UGT, P-gp, or chelation) is established between cholecalciferol and lithium. However, their pharmacodynamics converge on calcium homeostasis. Lithium can elevate parathyroid hormone (PTH) and serum calcium, while vitamin D3 increases intestinal calcium absorption. High-dose vitamin D3 (or active vitamin D analogs) may unmask or amplify latent hypercalcemia. Current human trials do not prove mood or cognitive synergy, and no dedicated trial has specifically tested vitamin D3 co-safety with low-dose prescription lithium. Any concurrent use should be discussed with a prescribing physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le lithium est un cation monovalent non métabolisé par les cytochromes CYP ou UGT et éliminé presque exclusivement par le rein ; il ne partage pas les voies hépatiques d'activation de la vitamine D3. Sur le plan pharmacodynamique, le lithium antagonise le récepteur sensible au calcium (CaSR) parathyroïdien et rénal et active la voie Wnt, ce qui décale le seuil de freinage de la PTH, réduit la calciurie et favorise l'hyperparathyroïdie ; le diabète insipide néphrogénique et la déshydratation aggravent aussi le risque hypercalcémique (PMID 36963758). La vitamine D3 (et surtout ses analogues 1α-hydroxylés) stimule l'absorption digestive, la réabsorption rénale du calcium et, en excès, la résorption osseuse (PMID 34774245). Ces mécanismes se cumulent sur la calcémie, surtout si la fonction rénale est altérée.",
  "mechanism_en": "Pharmacokinetically, lithium is a monovalent cation eliminated almost exclusively unchanged by the kidneys without CYP450, UGT, or P-gp metabolism, so it does not compete with hepatic vitamin D3 activation. Pharmacodynamically, lithium antagonizes parathyroid and renal calcium-sensing receptors (CaSR) and stimulates Wnt signaling, shifting the calcium-PTH set-point upward, lowering urinary calcium excretion, and promoting parathyroid hyperplasia; lithium-induced nephrogenic diabetes insipidus and dehydration can further worsen hypercalcemia (PMID 36963758). Vitamin D3—and particularly 1α-hydroxylated active analogs—increases intestinal calcium absorption, renal calcium reabsorption, and (at excess exposure) bone resorption (PMID 34774245). These pathways converge additively on serum calcium, particularly with reduced renal clearance.",
  "clinical_evidence_fr": "Dans une méta-analyse du Lancet portant sur 385 études (PMID 22265699), le lithium augmentait la calcémie (+0,09 mmol/L ; p=0,009) et la PTH (+7,32 pg/mL ; p<0,0001). Une méta-analyse de 2024 (PMID 39192574) estime la prévalence poolée de l'hypercalcémie associée au lithium à 3,17 % (calcium total) et 4,23 % (calcium ionisé), avec 51,28 % d'atteintes multiglandulaires. Un cas clinique documente une hypercalcémie avec hyperparathyroïdie sous lithium et eldécalcitol, analogue actif distinct du cholécalciférol OTC (PMID 32827187). Un essai randomisé (n=33, 12 semaines) sur 5 000 UI/j de vitamine D3 dans la dépression bipolaire (PMID 28777983) a confirmé une bonne tolérance (25(OH)D à 28 ng/mL) sans bénéfice thymique significatif (p=0,89). Un essai sur 2 ans de lithium à faible cible (0,25–0,5 mEq/L, n=61 ; PMID 30947755) n'évaluait pas la vitamine D3.",
  "clinical_evidence_en": "In a Lancet meta-analysis of 385 studies (PMID 22265699), lithium raised serum calcium (+0.09 mmol/L; p=0.009) and PTH (+7.32 pg/mL; p<0.0001). A 2024 systematic review and meta-analysis (PMID 39192574) found pooled lithium-associated hypercalcemia prevalence of 3.17% (total calcium) and 4.23% (ionized calcium), versus 0.5% in healthy populations, with 51.28% multiglandular disease. One case report describes hypercalcemia and hyperparathyroidism with lithium plus eldecalcitol, an active vitamin D analog distinct from OTC cholecalciferol (PMID 32827187). A 12-week RCT of 5,000 IU/day cholecalciferol in bipolar depression (n=33; PMID 28777983) reported good tolerability and 25(OH)D rising to 28 ng/mL without significant MADRS superiority (p=0.89). A 2-year RCT of subtherapeutic prescription lithium (0.25–0.5 mEq/L; n=61; PMID 30947755) did not evaluate vitamin D3 co-administration.",
  "guidance_fr": "Ne jamais débuter, arrêter ou modifier la dose de lithium prescrit ni entreprendre de fortes doses de vitamine D3 sans avis médical ou pharmaceutique. Discuter avec le prescripteur de l'intérêt réel d'une supplémentation (notamment en cas de carence avérée en 25(OH)D) et d'un bilan de base puis de suivi incluant calcémie corrigée (ou ionisée), PTH, 25(OH)D et fonction rénale (DFG). La prudence est accrue chez les seniors, en cas d'insuffisance rénale, de déshydratation ou d'apport simultané en calcium ou en thiazidiques. Si la calcémie dépasse la limite supérieure, un consensus d'experts (PMID 36547749) préconise un contrôle rapide calcémie/PTH (et une prise en charge urgente au-delà de 2,8 mmol/L) ainsi qu'un avis endocrinologique si l'anomalie persiste. Consulter immédiatement en cas de soif intense, polyurie, nausées ou confusion.",
  "guidance_en": "Do not initiate, stop, or adjust prescription lithium—or start high-dose vitamin D3—without consulting a physician or pharmacist. Discuss with the prescriber whether vitamin D3 is clinically indicated (e.g., confirmed 25(OH)D deficiency) and establish baseline and periodic laboratory monitoring of albumin-corrected or ionized serum calcium, PTH, 25(OH)D, and renal function (eGFR). Extra vigilance applies to older adults, impaired kidney function, dehydration, or concurrent calcium supplements or thiazide diuretics. If serum calcium rises above the upper limit of normal, an expert consensus algorithm (PMID 36547749) recommends prompt repeat calcium and PTH testing (acute evaluation above 2.8 mmol/L) and endocrinology referral if abnormalities persist. Seek medical assessment for nausea, excessive thirst, polyuria, weakness, or confusion.",
  "pmids": [
    "39192574",
    "22265699",
    "34774245",
    "36963758",
    "36547749",
    "32827187",
    "28777983",
    "30947755"
  ],
  "refs": [
    {
      "label": "Vandermeulen et al. (2024) — Lithium-associated hypercalcemia & hyperparathyroidism meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39192574/"
    },
    {
      "label": "McKnight et al. (2012) — Lancet lithium toxicity systematic review & meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22265699/"
    },
    {
      "label": "Vantyghem et al. (2023) — Iatrogenic endocrine complications of lithium therapy",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36963758/"
    },
    {
      "label": "Kovacs et al. (2022) — Lithium-induced hypercalcemia management algorithm",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36547749/"
    },
    {
      "label": "Lecoq et al. (2021) — Drug-Related Hypercalcemia (vitamin D & lithium)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34774245/"
    },
    {
      "label": "Marsh et al. (2017) — Cholecalciferol 5,000 IU RCT in bipolar depression",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28777983/"
    }
  ]
}
```