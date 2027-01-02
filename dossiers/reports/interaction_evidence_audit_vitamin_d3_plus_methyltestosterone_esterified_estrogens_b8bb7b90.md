<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_methyltestosterone_esterified_estrogens | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Interaction Audit: Vitamin D3 × Methyltestosterone + Esterified Estrogens

**Classification:** `CAUTION` (Severity **2/4** — mild-to-moderate / routine monitoring recommended)  
**Scope:** OTC×Rx (cholecalciferol × oral esterified estrogens + methyltestosterone [EEMT])

## Executive Summary
Direct clinical trials or dedicated pharmacokinetic studies evaluating **vitamin D3** specifically with **methyltestosterone + esterified estrogens** are lacking. While standard nutritional vitamin D3 intake is commonly co-administered with postmenopausal hormone therapy, a **`CAUTION` (2/4)** rating is warranted because **DailyMed labeling** for EEMT warns of **hypercalcemia** from both hormonal components, creating a theoretical additive calcemic risk with excessive vitamin D3 in vulnerable patients. Secondary factors include **vitamin D-binding protein (DBP/Gc)** effects on 25(OH)D interpretation and minor **CYP3A4** pathway overlap.

## Mechanistic Evaluation

### 1. Pharmacodynamic Axis — Calcium Homeostasis
- **Estrogen component:** DailyMed labeling warns that estrogens may cause **severe hypercalcemia** in patients with breast cancer and bone metastases (requiring discontinuation and calcium-lowering therapy).
- **Methyltestosterone component:** DailyMed labeling warns that androgen therapy in breast cancer may trigger **hypercalcemia by stimulating osteolysis**, and lists hypercalcemia as a general androgen precaution requiring discontinuation.
- **Vitamin D3:** Enhances intestinal calcium absorption via calcitriol/VDR signaling. Excess intake could additively elevate serum calcium in predisposed patients (bone metastases, breast cancer, immobilization, renal impairment, or baseline hypercalcemia).
- **Bone nuance:** EEMT (PMID `10649811`) and calcium/vitamin D (PMID `23842639`) independently support BMD, but **no RCT directly tests synergy** from adding cholecalciferol to EEMT.

### 2. Pharmacokinetic & Biomarker Axis — CYP3A4 & DBP/Gc
- **CYP3A4 overlap (low clinical likelihood):** Per DailyMed labeling, estrogens are partially metabolized by CYP3A4. Recombinant human studies show CYP3A4 selectively catalyzes 6β-hydroxylation of 17α-methyltestosterone (trace CYP2B6, no CYP2C9; PMID `10630892`). Human `CYP3A4` also inactivates vitamin D metabolites (gain-of-function p.I301T mutation causes VDDR3 via 10-fold higher 1,25-dihydroxyvitamin D oxidation; PMID `29461981`). Although calcitriol induces CYP3A4 mRNA in human hepatocytes and HepaRG cells, **dynamic PBPK modeling** predicts clinically significant induction is **unlikely** under typical clinical conditions (PMID `33572963`).
- **Binding proteins & 25(OH)D assays:** In a 5-year cohort (n=187; 89 on oral HRT), oral HRT increased plasma **DBP/Gc by +8%** without altering total 25(OH)D or the free 25(OH)D index; intra-individual 25(OH)D variability was **13%–19%** (PMID `16714251`). In the 4-year KEEPS substudy (n=45), total 25(OH)D did not differ between oral conjugated equine estrogen and transdermal estradiol, whereas **free 25(OH)D was transiently higher with transdermal estradiol at 12 months** (no difference at 36 or 48 months; PMID `35969885`). Net effects of adding an oral 17α-alkylated androgen (methyltestosterone) on DBP/Gc remain unstudied.

## Clinical Evidence Synthesis
- **Direct pair data:** None identified (0 RCTs or dedicated PK studies).
- **EEMT baseline evidence:** In a 2-year double-blind trial (n=311 surgically menopausal women; PMID `10649811`), higher-dose EEMT (1.25 mg / 2.5 mg daily) increased spine and hip BMD more than conjugated estrogens alone (*P* < .002). Postmarketing surveillance (>3.0 million patient-years; PMID `14749144`) logged 1,372 unique cases (3.1% serious) and labeled nonserious androgenic events (alopecia 8.8%, acne 5.6%, hirsutism 4.5%).
- **WHI context:** Hormone therapy reduced fractures (with E+P risk/benefit caveats), and adherent long-term calcium/vitamin D offered modest fracture protection with positive BMD evidence (PMID `23842639`).

## Physician/Pharmacist Discussion Points
- Review all OTC vitamin D3 and calcium supplements with the prescribing **physician or pharmacist** (no self-directed dosing changes).
- Assess whether periodic **serum calcium** and renal monitoring is warranted, especially with breast cancer, bone metastases, immobilization, or higher-dose vitamin D3 intake.
- Interpret single total **25(OH)D** values cautiously given assay/intra-individual variability and oral estrogen effects on DBP/Gc.
- Promptly evaluate hypercalcemia symptoms (thirst, polyuria, nausea, constipation, muscle weakness, confusion) and separate background EEMT risks (androgenic, lipid, hepatic warnings) from vitamin D3 effects.

```json
{
  "id": "vitamin_d3_plus_methyltestosterone_esterified_estrogens",
  "pair_a": "Vitamin D3",
  "pair_b": "Methyltestosterone + esterified estrogens",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + méthyltestostérone / estrogènes estérifiés",
  "name_en": "Vitamin D3 + methyltestosterone / esterified estrogens",
  "subtitle_fr": "Interaction mineure : risque théorique additif d'hypercalcémie, modulation de la DBP et chevauchement CYP3A4 mineur.",
  "subtitle_en": "Minor interaction: theoretical additive hypercalcemia risk, DBP binding-protein effects, and low-risk CYP3A4 overlap.",
  "verdict_fr": "Prudence modérée (sévérité 2/4). Aucun essai clinique direct n'évalue spécifiquement la vitamine D3 associée aux estrogènes estérifiés + méthyltestostérone. Il n'existe pas de contre-indication établie aux apports usuels, mais le RCP DailyMed signale un risque d'hypercalcémie lié aux deux hormones (cancer du sein, métastases osseuses, ostéolyse), rendant pertinent un suivi médical de la calcémie et une discussion préalable avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). No direct clinical trial evaluates vitamin D3 specifically combined with esterified estrogens plus methyltestosterone. While routine supplementation is not contraindicated, DailyMed labeling warns of hypercalcemia from both hormonal components (breast cancer, bone metastases, osteolysis), warranting physician or pharmacist review and consideration of serum calcium monitoring.",
  "mechanism_fr": "Trois mécanismes indirects expliquent la vigilance. Premièrement, sur le plan pharmacodynamique, les estrogènes peuvent provoquer une hypercalcémie sévère en cas de cancer du sein avec métastases osseuses et la méthyltestostérone peut stimuler l'ostéolyse ; un excès de vitamine D3 accroît l'absorption intestinale du calcium de façon potentiellement additive. Deuxièmement, les estrogènes oraux augmentent la protéine de liaison DBP/Gc (+8 % à 5 ans), pouvant dissocier la 25(OH)D totale de sa fraction libre. Troisièmement, les estrogènes, la 17α-méthyltestostérone et le catabolisme de la vitamine D partagent CYP3A4, mais la modélisation PBPK juge une induction cliniquement significative par le calcitriol peu probable aux expositions usuelles.",
  "mechanism_en": "Three indirect mechanisms underpin this caution. First, pharmacodynamically, estrogens can precipitate severe hypercalcemia in breast cancer with bone metastases and methyltestosterone can stimulate osteolysis; excessive vitamin D3 increases intestinal calcium absorption, creating a theoretical additive calcemic risk. Second, oral estrogens raise hepatic vitamin D-binding protein (DBP/Gc, +8% over 5 years), which can complicate interpretation of total versus free 25(OH)D. Third, estrogens, 17α-methyltestosterone, and vitamin D metabolite inactivation share CYP3A4, yet dynamic PBPK modeling indicates clinically meaningful CYP3A4 induction by calcitriol is unlikely under typical clinical conditions.",
  "clinical_evidence_fr": "Aucun essai randomisé ni pharmacocinétique ne teste directement la vitamine D3 ajoutée aux estrogènes estérifiés + méthyltestostérone ; les données sont indirectes. Un essai en double aveugle (2 ans, n = 311, PMID 10649811) montre qu'à la forte dose, l'association hormonale augmente davantage la DMO (rachis/hanche) que les estrogènes conjugués seuls. La pharmacovigilance (>3 millions de patient-années, PMID 14749144) rapporte 3,1 % d'événements graves et des effets androgéniques connus (alopécie 8,8 %, acné 5,6 %, hirsutisme 4,5 %). Séparément, la revue WHI (PMID 23842639) confirme le rôle osseux distinct du calcium/vitamine D. Enfin, l'HRT orale élève la DBP/Gc (+8 %, PMID 16714251) et KEEPS (PMID 35969885) note une 25(OH)D libre transitoirement plus basse à 12 mois sous estrogène oral que transdermique.",
  "clinical_evidence_en": "No dedicated randomized or pharmacokinetic trial tests vitamin D3 combined directly with esterified estrogens plus methyltestosterone; evidence is indirect. A 2-year double-blind trial (n=311, PMID 10649811) found higher-dose hormone therapy increased spine and hip BMD more than conjugated estrogens alone. Surveillance over >3.0 million patient-years (PMID 14749144) recorded 3.1% serious reports plus labeled androgenic events (alopecia 8.8%, acne 5.6%, hirsutism 4.5%). Separately, the WHI review (PMID 23842639) supports independent bone benefits from adherent calcium/vitamin D use. Oral HRT raised DBP/Gc by +8% without shifting total 25(OH)D (PMID 16714251), while KEEPS (PMID 35969885) showed transiently lower free 25(OH)D at 12 months with oral conjugated estrogen versus transdermal estradiol.",
  "guidance_fr": "Discussion médicale uniquement : ce traitement hormonal étant soumis à prescription, toute prise ou modification de vitamine D3 doit être validée par le médecin prescripteur ou le pharmacien. Signaler toute supplémentation concomitante (et tout apport en calcium) afin d'évaluer l'opportunité d'un suivi biologique de la calcémie et de la fonction rénale, en particulier chez les patientes à risque (antécédent de cancer du sein, métastases osseuses, immobilisation ou hypercalcémie préexistante). Ne pas interpréter isolément une 25(OH)D totale sans tenir compte de la variabilité intra-individuelle et de l'influence possible de l'estrogénothérapie orale sur la DBP. Consulter rapidement en cas de signes évocateurs d'hypercalcémie (soif intense, polyurie, nausées, constipation, faiblesse musculaire ou confusion).",
  "guidance_en": "Physician/pharmacist discussion only: because methyltestosterone plus esterified estrogens is a prescription therapy, initiating or adjusting vitamin D3 should be reviewed with the prescribing physician or pharmacist. Disclose all vitamin D and calcium supplements so the clinician can decide whether monitoring serum calcium or renal function is appropriate—especially in patients with breast cancer, bone metastases, immobilization, or baseline hypercalcemia. Avoid over-interpreting a single total 25(OH)D measurement given high intra-individual variability and potential oral estrogen effects on DBP. Seek prompt medical evaluation if symptoms suggestive of hypercalcemia develop (excessive thirst, frequent urination, nausea, constipation, muscle weakness, or confusion).",
  "pmids": [
    "10649811",
    "14749144",
    "23842639",
    "10630892",
    "29461981",
    "33572963",
    "16714251",
    "35969885"
  ],
  "refs": [
    {
      "label": "DailyMed SPL: Esterified estrogens and methyltestosterone",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2157d248-f6f5-4cb4-806d-d2e8eec6a8db"
    },
    {
      "label": "Barrett-Connor et al. (1999) — EEMT vs CEE BMD RCT (PMID 10649811)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10649811/"
    },
    {
      "label": "Cauley (2013) — WHI Hormone Therapy & Ca/Vitamin D trials (PMID 23842639)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23842639/"
    },
    {
      "label": "Chae et al. (2021) — Calcitriol CYP3A4 PBPK modeling (PMID 33572963)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33572963/"
    },
    {
      "label": "Rejnmark et al. (2006) — Oral HRT & Vitamin D-binding protein (PMID 16714251)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16714251/"
    },
    {
      "label": "Santoro et al. (2022) — Oral vs transdermal estrogen & free 25(OH)D (PMID 35969885)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35969885/"
    }
  ]
}
```