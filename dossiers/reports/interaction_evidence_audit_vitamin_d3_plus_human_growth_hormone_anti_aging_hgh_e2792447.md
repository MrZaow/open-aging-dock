<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_human_growth_hormone_anti_aging_hgh | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Human Growth Hormone (Anti-Aging HGH)

**Classification:** `CAUTION` | **Severity:** `2 / 4` (moderate, monitorable OTC×Rx interaction; unapproved anti-aging Rx context)

### 1. Clinical Framing & Regulatory Context
Recombinant human growth hormone (**somatropin**, HGH) is a prescription-only biologic indicated for specific endocrine/clinical conditions (e.g., confirmed pediatric or adult growth hormone deficiency), **not** approved by the FDA or EMA for "anti-aging" use in healthy adults. A systematic review of 18 randomized controlled trial populations in healthy older adults (`n=220`, mean age 69 y, mean duration 27 wk; PMID `17227934`) found modest body-composition shifts (fat mass `-2.1 kg`, lean body mass `+2.1 kg`, no BMD gain) alongside significantly increased soft tissue edema, arthralgias, carpal tunnel syndrome, gynecomastia, and trends toward impaired fasting glucose/diabetes—concluding GH cannot be recommended for anti-aging.

By contrast, in *clinical deficiency* or skeletal research settings, physiological vitamin D3 (e.g., `400 IU/day` with calcium `500 mg/day` over 36 months in men with idiopathic osteoporosis receiving rhGH, `n=29`, PMID `12414848`) has been co-administered safely under medical supervision with lumbar spine (`+4.1%` continuous arm) and total-body BMD increases (`+2.6%` to `+2.7%`).

### 2. Pharmacodynamic & Pharmacokinetic Mechanisms
- **GH/IGF-1 → Vitamin D activation & calcium handling (PD):** Growth hormone/IGF-1 upregulates renal 1α-hydroxylase (`CYP27B1`), converting `25(OH)D` into active `1,25(OH)2D` (calcitriol). In human GH excess (acromegaly; PMID `7211102`), serum `1,25(OH)2D` (`67 ± 22 pg/mL`) correlated positively with 24-h urinary GH (`r = 0.56`, `p < 0.02`) independently of PTH, and GH suppression with bromocriptine lowered both `1,25(OH)2D` and urinary calcium excretion. Adding high-dose OTC vitamin D3 on top of exogenous HGH may therefore raise the risk of **persistent hypercalciuria** (and, less commonly, hypercalcemia), mirroring EFSA's critical vitamin D toxicity endpoint (PMID `37560437`: UL `100 µg/day` = `4,000 IU/day` for adults; LOAEL `250 µg/day`).
- **Vitamin D3 → IGF-1 axis (PD):** Observational and targeted adult data suggest adequate vitamin D status may facilitate IGF-1 generation. In a 12-week prospective adult study (`n=39`, PMID `24005315`), oral vitamin D3 `7,000 IU/week` raised `25(OH)D` (`+13.1 ± 6.5 ng/mL`) and IGF-1 (`+31.3 ± 36.7 ng/mL`, `p = 0.01`), and in 69 rhGH-treated GHD adults, `25(OH)D ≥ 15 ng/mL` correlated with IGF-1 ≥50th percentile (`OR 4.4`, `95% CI 1.0–18.8`, `p < 0.05`). However, broader adult RCT meta-analyses show **no consistent overall IGF-1 elevation**: 6 RCTs (`n=773`, WMD `4.66 ng/mL`, `95% CI -6.72 to 16.03`, `p = 0.42`, `I² = 74.8%`; PMID `32444034`) and 9 vitamin D RCTs in adults ≥45 y (MD `-0.53 nmol/L`, `95% CI -1.58 to 0.52`; PMID `32443563`). A 2026 pediatric meta-analysis (`24` studies, `I² = 99%`; PMID `42828562`) noted higher `25(OH)D` (`WMD +5.83 ng/mL`) after rhGH and higher IGF-1 with combined vitamin D + rhGH in children, but high heterogeneity and pediatric physiology prevent extrapolation to anti-aging adults.
- **Hepatic CYP450 clearance (PK):** FDA somatropin prescribing information notes limited human data showing increased CYP450-mediated clearance (e.g., antipyrine clearance), warranting caution with CYP450-metabolized prescription drugs. Direct human PK drug-interaction studies between exogenous HGH and cholecalciferol have not been conducted; clinical risk at physiological vitamin D3 doses appears low.

### 3. Clinical Guidance (Physician/Pharmacist Discussion Only)
- **No personal dosing advice:** All decisions regarding prescription somatropin or high-dose vitamin D3 require direct evaluation by a qualified physician (preferably an endocrinologist) or pharmacist.
- **Avoid unapproved anti-aging HGH:** Evidence does not support risk-benefit favorability in healthy older adults (PMID `17227934`).
- **Monitoring considerations for medically prescribed rhGH:** Clinicians typically review total vitamin D intake relative to EFSA's adult UL (`100 µg/day` = `4,000 IU/day`; PMID `37560437`) and may monitor `25(OH)D`, `IGF-1`, serum/urinary calcium, phosphate, renal function, and fasting glucose. Red-flag symptoms warranting prompt care include polydipsia, polyuria, nausea, muscle weakness, edema, arthralgias, or hand paresthesias.

### 4. Evidence Limitations
No dedicated randomized interaction trial tests high-dose vitamin D3 plus off-label anti-aging HGH in healthy adults. Adult IGF-1 responses to vitamin D3 are heterogeneous and null in pooled meta-analyses, while pediatric GH-vitamin D meta-analytic data (`I² = 99%`) cannot be generalized to aging adults.

```json
{
  "id": "vitamin_d3_plus_human_growth_hormone_anti_aging_hgh",
  "pair_a": "Vitamin D3",
  "pair_b": "Human Growth Hormone (Anti-Aging HGH)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Hormone de croissance humaine (HGH anti-âge)",
  "name_en": "Vitamin D3 + Human Growth Hormone (Anti-Aging HGH)",
  "subtitle_fr": "Interaction OTC × Rx : axe IGF-1, calcitriol/hypercalciurie et risques majeurs de la HGH hors AMM",
  "subtitle_en": "OTC × Rx interaction: IGF-1 axis, calcitriol/hypercalciuria, and unapproved anti-aging HGH risks",
  "verdict_fr": "Prudence requise (modérée, sévérité 2/4). Aucune contre-indication absolue n'existe entre un apport physiologique en vitamine D3 et une somatropine prescrite pour un déficit avéré, mais l'association à de la HGH « anti-âge » hors indication expose à une vigilance médicale renforcée. La HGH n'est ni approuvée ni recommandée pour le vieillissement en raison d'effets indésirables fréquents, et son association à des doses élevées de vitamine D3 peut accentuer le risque d'hypercalciurie, d'hypercalcémie et de variations imprévisibles de l'IGF-1. Toute prise conjointe relève exclusivement d'une discussion et d'un suivi avec un médecin ou un pharmacien.",
  "verdict_en": "Caution advised (moderate, severity 2/4). No absolute contraindication exists between physiological vitamin D3 and medically prescribed somatropin for confirmed deficiency, yet combining vitamin D3 with off-label \"anti-aging\" HGH warrants close clinical oversight. HGH is neither approved nor recommended for aging because of frequent adverse events, and high-dose vitamin D3 alongside exogenous GH may compound risks of hypercalciuria, hypercalcemia, and unpredictable IGF-1 shifts. Any combined use is strictly a matter for physician or pharmacist discussion and monitoring.",
  "mechanism_fr": "L'interaction est principalement pharmacodynamique et bidirectionnelle. L'axe GH/IGF-1 stimule l'expression rénale de la 1-alpha-hydroxylase (CYP27B1), favorisant la conversion de la 25(OH)D en calcitriol actif (1,25(OH)2D), ce qui accroît l'absorption intestinale du calcium et l'excrétion urinaire calcique (hypercalciurie) indépendamment de la PTH. En retour, la vitamine D3 peut moduler l'IGF-1 circulant dans certains contextes carencés ou à fortes doses hebdomadaires, bien que l'effet global chez l'adulte reste inconstant. Sur le plan pharmacocinétique, des données humaines limitées indiquent que la somatropine peut augmenter la clairance hépatique médiée par les cytochromes P450 (CYP450) ; aucune interaction PK directe n'est toutefois démontrée pour la vitamine D3 aux doses nutritionnelles.",
  "mechanism_en": "The interaction is primarily pharmacodynamic and bidirectional. The GH/IGF-1 axis stimulates renal 1-alpha-hydroxylase (CYP27B1), accelerating conversion of 25(OH)D to active calcitriol (1,25(OH)2D), which increases intestinal calcium absorption and urinary calcium excretion (hypercalciuria) independently of PTH. Conversely, vitamin D3 may modulate circulating IGF-1 in deficient states or certain dosing regimens, although pooled adult effects remain inconsistent. Pharmacokinetically, limited human data indicate somatropin can increase hepatic cytochrome P450 (CYP450)-mediated clearance, though no direct PK interaction with nutritional-dose vitamin D3 has been established in clinical trials.",
  "clinical_evidence_fr": "Chez l'adulte (n=39, 12 sem., PMID 24005315), 7 000 UI/sem. de D3 augmentent l'IGF-1 (+31,3 ng/mL, p=0,01) ; chez 69 adultes GHD sous rhGH, une 25(OH)D ≥15 ng/mL s'associe à un IGF-1 ≥50e percentile (OR 4,4). Mais deux méta-analyses d'ECR adultes (6 ECR, n=773, PMID 32444034 ; 9 ECR ≥45 ans, PMID 32443563) n'observent aucun effet significatif sur l'IGF-1. Dans l'ostéoporose masculine (n=29, PMID 12414848), la rhGH avec D3 (400 UI/j) et calcium améliore la DMO. Une méta-analyse pédiatrique (24 études, I²=99 %, PMID 42828562) note une hausse de 25(OH)D et d'IGF-1, non extrapolable à l'adulte sain. Enfin, la revue chez le sujet âgé sain (18 ECR, n=220, PMID 17227934) décrit œdèmes, arthralgies, canal carpien, gynécomastie et risque glycémique ; l'excès de GH élève calcitriol et calciurie (PMID 7211102).",
  "clinical_evidence_en": "In adults, a 12-week study (n=39, PMID 24005315) found IGF-1 rose +31.3 ng/mL (p=0.01) with 7,000 IU/week D3; in 69 rhGH-treated GHD adults, 25(OH)D ≥15 ng/mL predicted IGF-1 ≥50th percentile (OR 4.4). Yet two adult RCT meta-analyses (6 RCTs, n=773, PMID 32444034; 9 D3 RCTs aged ≥45 y, PMID 32443563) found no significant overall effect on IGF-1. In men with idiopathic osteoporosis (n=29, PMID 12414848), rhGH plus D3 (400 IU/d) and calcium increased BMD. A 2026 pediatric meta-analysis (24 studies, I²=99%, PMID 42828562) showed higher 25(OH)D and IGF-1 with rhGH plus D3 in children, not extrapolable to aging adults. Crucially, a review in healthy older adults (18 RCTs, n=220, PMID 17227934) documented edema, arthralgias, carpal tunnel, gynecomastia, and glucose trends with anti-aging HGH; GH excess elevates calcitriol and calciuria (PMID 7211102).",
  "guidance_fr": "Ne jamais initier de HGH à visée anti-âge sans indication endocrinologique validée ni prescription spécialisée. Pour tout patient recevant une somatropine prescrite (Rx), l'ajout ou la poursuite de vitamine D3 doit être discuté avec le médecin prescripteur ou le pharmacien afin d'évaluer l'apport total et d'éviter le dépassement de la limite supérieure de sécurité de l'EFSA (100 µg ou 4 000 UI/jour chez l'adulte, fondée sur le risque d'hypercalciurie persistante, PMID 37560437). Un suivi biologique médical est à envisager selon le profil clinique (25(OH)D, IGF-1, calcémie, calciurie, phosphorémie, glycémie à jeun et fonction rénale). Consulter rapidement en cas de signes d'excès calcique (soif intense, polyurie, nausées, faiblesse) ou d'effets indésirables de la GH (œdèmes, douleurs articulaires, engourdissements des mains).",
  "guidance_en": "Do not initiate HGH for anti-aging outside an approved endocrine indication and specialist prescription. For patients receiving prescribed somatropin (Rx), starting or adjusting vitamin D3 should be discussed strictly with the prescribing physician or pharmacist to assess total intake and avoid exceeding EFSA's adult tolerable upper intake level (100 µg or 4,000 IU/day, based on persistent hypercalciuria as the critical endpoint, PMID 37560437). Clinician-directed monitoring may include 25(OH)D, IGF-1, serum calcium, urinary calcium, phosphate, fasting glucose, and renal function. Seek prompt medical evaluation for symptoms of excess calcium (thirst, polyuria, nausea, weakness) or GH adverse effects (fluid retention/edema, arthralgias, hand numbness/carpal tunnel symptoms).",
  "pmids": [
    "24005315",
    "12414848",
    "17227934",
    "32444034",
    "32443563",
    "42828562",
    "7211102",
    "37560437"
  ],
  "refs": [
    {
      "label": "Eur J Endocrinol 2013 — Vitamin D, IGF-1 & GHD adults (PMID 24005315)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24005315/"
    },
    {
      "label": "Ann Intern Med 2007 — GH safety & efficacy in healthy elderly (PMID 17227934)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17227934/"
    },
    {
      "label": "Complement Ther Med 2020 — Vitamin D & IGF-1 meta-analysis (PMID 32444034)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32444034/"
    },
    {
      "label": "EFSA J 2023 — Vitamin D UL 100 ug/day & hypercalciuria (PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "Osteoporos Int 2026 — Vitamin D & GH/IGF-1 pediatric meta-analysis (PMID 42828562)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42828562/"
    },
    {
      "label": "Acta Endocrinol 1981 — GH excess, 1,25(OH)2D & calciuria (PMID 7211102)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7211102/"
    }
  ]
}
```