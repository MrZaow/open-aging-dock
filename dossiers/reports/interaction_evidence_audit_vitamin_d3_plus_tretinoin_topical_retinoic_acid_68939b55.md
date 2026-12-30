<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tretinoin_topical_retinoic_acid | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Tretinoin (Topical Retinoic Acid)

### Classification
- **Verdict / Interaction Type:** `NEUTRAL`
- **Severity:** `1 / 4` (minimal/benign; no established systemic clinical interaction)
- **Context:** Oral OTC vitamin D3 (cholecalciferol) paired with prescription topical tretinoin (all-trans retinoic acid, ATRA) applied to intact skin.

### 1. Pharmacokinetic Assessment (Absorption & Metabolism)
- **Minimal Topical Exposure:** Radiolabeled human absorption studies show low percutaneous penetration through intact skin. Latriano et al. (1997, PMID `9091507`) reported ~2% absorption from 0.05% tretinoin cream/emollient cream after single or 28-day daily use and 1.1% after >1 year, with **no significant increase in plasma tretinoin or metabolites** above endogenous levels. Everett et al. (1999, PMID `10701701`) found ~4.5% mean (2.18% median) absorption for an ethanolic 0.01% tretinoin/2% mequinol solution over 400 cm², again without raising plasma tretinoin above baseline. FDA/DailyMed microsphere gel labeling (0.1%) similarly reports ~0.82% single-dose and ~1.41% repeated-dose bioavailability.
- **CYP / UGT / Calcium-Axis Risk:** Because systemic exposure stays near endogenous levels on intact skin, clinically meaningful CYP450, UGT, or calcium-metabolism interactions with standard oral vitamin D3 are unlikely. Prescribing labels focus drug-interaction warnings on **local drying or keratolytic topicals** (sulfur, resorcinol, benzoyl peroxide, salicylic acid, alcohol-based astringents).
- **Boundary Conditions:** Damaged, inflamed, or occluded skin can modestly raise absorption.

### 2. Pharmacodynamic & Molecular Crosstalk (VDR / RAR / RXR)
- **Shared Partner:** In human epidermis, RARs (ATRA) and VDR (calcitriol, 1,25(OH)2D3) both heterodimerize with **RXR** (Kang et al., 1996, PMID `9627686`).
- **Preclinical Bidirectional Effects:** In cultured human epidermal keratinocytes (Segaert et al., 1997, PMID `9204954`), subpharmacologic ATRA *attenuated* calcitriol-induced G1 arrest (TGF-β1, p21WAF1, p27KIP1) and reduced RXRα protein, whereas micromolar ATRA potentiated it. In primary keratinocytes (Jugert et al., 1998, PMID `9745143`), calcitriol (10⁻⁶ M) inhibited 13-cis-RA isomerization to ATRA and 9-cis-RA, while tacalcitol reduced 4-hydroxylation of ATRA. Enhanced antiproliferative activity in osteosarcoma cell lines with systemic ATRA + calcitriol (Paukovcekova et al., 2020, PMID `32916897`) reflects in vitro oncology data, not topical tretinoin plus oral cholecalciferol.
- **Classification Rationale:** `SYNERGY` would overclaim cell-culture and systemic-ATRA data; `CAUTION` would create false-alarm alert fatigue given minimal systemic absorption and no documented clinical harm.

### 3. Clinical Evidence Gaps & Analog Context
- **Direct Human Trials:** None identified for oral cholecalciferol + topical tretinoin.
- **Analog Context:** An open-label randomized psoriasis study (Sidhu et al., 2023, PMID `38463187`) evaluated sequential topical tazarotene 0.1% and topical calcitriol (two Rx topicals), distinct from oral vitamin D3 supplementation.
- **Photoprotection & Vitamin D:** Because tretinoin increases UV sensitivity and requires daytime sunscreen, an international consensus (Passeron et al., 2019, PMID `31069788`) concludes daily broad-spectrum sunscreen rarely compromises serum 25(OH)D (target ≥50 nmol/L) in healthy adults, while rigorous photoprotection in photosensitive patients warrants clinician-guided screening and supplementation.

### 4. Safety Framing (Physician / Pharmacist Discussion Only)
- Because topical tretinoin is a prescription drug (including pregnancy-related precautions), discuss all supplements and concomitant topicals with a prescribing physician or pharmacist rather than self-adjusting.
- Practical points to raise: staying within the adult vitamin D3 tolerable upper intake level (100 mcg / 4,000 IU/day from all sources, NIH ODS) unless supervised; avoiding unprescribed layering of topical vitamin D analogs/preparations on tretinoin-treated skin (local irritation risk); avoiding broken skin or unprescribed occlusion; and checking whether 25(OH)D testing makes sense under strict sun avoidance.

```json
{
  "id": "vitamin_d3_plus_tretinoin_topical_retinoic_acid",
  "pair_a": "Vitamin D3",
  "pair_b": "Tretinoin (Topical Retinoic Acid)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Trétinoïne topique",
  "name_en": "Vitamin D3 + Topical Tretinoin",
  "subtitle_fr": "Aucune interaction systémique établie ; absorption cutanée minimale de la trétinoïne et dialogue RXR/VDR limité aux données précliniques.",
  "subtitle_en": "No established systemic interaction; minimal cutaneous absorption of tretinoin and RXR/VDR crosstalk limited to preclinical data.",
  "verdict_fr": "NEUTRE (gravité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement démontrée entre la vitamine D3 orale (cholécalciférol, OTC) et la trétinoïne topique (acide tout-trans rétinoïque, Rx) sur peau intacte. L'absorption percutanée de la trétinoïne reste faible (~1,1 à 2 % en crème, sans hausse plasmatique endogène), rendant improbables les interactions systémiques hépatiques ou calciques aux apports usuels. Aucun essai clinique humain direct n'a toutefois évalué cette association précise ni confirmé de synergie clinique. En contexte Rx, toute supplémentation se discute avec le médecin ou le pharmacien.",
  "verdict_en": "NEUTRAL (severity 1/4): no clinically demonstrated pharmacokinetic or pharmacodynamic interaction exists between oral vitamin D3 (cholecalciferol, OTC) and topical tretinoin (all-trans retinoic acid, Rx) on intact skin. Percutaneous absorption of tretinoin cream is minimal (~1.1–2%, without raising endogenous plasma levels), making systemic hepatic or calcium-metabolism interactions unlikely at standard OTC intakes. However, no direct human trial has evaluated this exact pair or proven clinical synergy. Because tretinoin is a prescription drug, discuss concurrent supplementation with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la trétinoïne topique en crème affiche une absorption percutanée d'environ 2 % après dose unique ou 28 jours et de 1,1 % au long cours (>1 an), sans hausse significative de la trétinoïne plasmatique ni de ses métabolites (solution éthanolique sur 400 cm² : moyenne ~4,5 %, médiane 2,18 %). Les interactions systémiques (CYP, UGT, calcémie) sont donc peu probables. Sur le plan moléculaire, RAR (trétinoïne) et VDR (calcitriol) partagent RXR comme partenaire d'hétérodimérisation dans l'épiderme humain. In vitro, l'acide tout-trans rétinoïque module de façon dose-dépendante l'effet antiprolifératif du calcitriol (atténuation à faible dose, baisse de RXRα, potentialisation micromolaire) et le calcitriol modifie l'isomérisation des rétinoïdes à forte concentration.",
  "mechanism_en": "Pharmacokinetically, topical tretinoin cream exhibits ~2% percutaneous absorption after single or 28-day dosing and ~1.1% after >1 year, without significantly altering endogenous plasma tretinoin or metabolites (~4.5% mean, 2.18% median in ethanolic solution over 400 cm²). Systemic CYP, UGT, or calcium-axis interactions are therefore unlikely on intact skin. Molecularly, retinoic acid receptors (RARs) and the vitamin D receptor (VDR) share RXR as an obligatory heterodimer partner in human epidermis. In cultured human keratinocytes, all-trans retinoic acid modulates calcitriol's antiproliferative effects concentration-dependently (attenuating G1 arrest at subpharmacologic doses with lower RXRα, potentiating at micromolar doses), while high-dose calcitriol alters retinoid isomerization.",
  "clinical_evidence_fr": "Aucun essai randomisé humain n'évalue directement la vitamine D3 orale avec la trétinoïne topique. Les études humaines de pharmacocinétique (Latriano 1997, n=28 et n=9 ; Everett 1999, n=8) confirment une exposition systémique minimale. Les données VDR/RAR/RXR proviennent surtout du préclinique : kératinocytes humains cultivés (Segaert 1997 ; Jugert 1998) et lignées d'ostéosarcome exposées au calcitriol + ATRA systémique (Paukovcekova 2020), non extrapolables à une crème topique plus cholécalciférol oral. Par analogie, un essai ouvert randomisé dans le psoriasis (Sidhu 2023) a étudié tazarotène 0,1 % et calcitriol topiques en séquentiel (deux Rx). Le consensus photoprotection (Passeron 2019) montre que l'écran solaire quotidien altère rarement le statut en vitamine D chez le sujet sain, sauf photoprotection stricte.",
  "clinical_evidence_en": "No randomized human trial directly evaluates oral vitamin D3 combined with topical tretinoin. Human pharmacokinetic studies (Latriano 1997, n=28 and n=9; Everett 1999, n=8) confirm minimal systemic exposure. VDR/RAR/RXR crosstalk data come mainly from preclinical models: cultured human keratinocytes (Segaert 1997; Jugert 1998) and osteosarcoma cell lines exposed to systemic ATRA plus calcitriol (Paukovcekova 2020), not extrapolable to topical tretinoin plus oral cholecalciferol. As class analog context, an open-label randomized psoriasis trial (Sidhu 2023) tested sequential topical tazarotene 0.1% and calcitriol (both Rx). An international photoprotection consensus (Passeron 2019) notes daily broad-spectrum sunscreen rarely impairs vitamin D status in healthy adults, except under strict photoprotection.",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien uniquement (aucun avis posologique individuel). La trétinoïne topique étant un médicament Rx, signalez toute supplémentation orale ou préparation topique au prescripteur ou au pharmacien. Points à aborder : ne pas dépasser sans suivi médical la limite supérieure adulte de vitamine D3 (100 µg / 4 000 UI/j toutes sources, NIH ODS) ; ne pas superposer sur la même zone des topiques actifs non prescrits (ex. calcitriol ou calcipotriol, réservés au suivi dermatologique) afin d'éviter une irritation locale ; éviter l'application sur peau lésée ou sous occlusion non prescrite ; envisager un dosage de 25(OH)D (cible ≥50 nmol/L) en cas de photoprotection très stricte. La trétinoïne topique exige aussi un avis médical en cas de grossesse.",
  "guidance_en": "Physician or pharmacist discussion only (not individual dosing advice). Because topical tretinoin is a prescription agent, disclose all oral supplements and additional topicals to your prescriber or pharmacist. Points to discuss: stay within the adult tolerable upper intake level for vitamin D3 (100 mcg / 4,000 IU/day from all sources, NIH ODS) unless medically supervised; avoid layering unprescribed active topical vitamin D preparations or prescription analogs (calcitriol, calcipotriol) on the same area to prevent local irritation; avoid broken skin or unprescribed occlusion, which may raise absorption; consider asking whether serum 25(OH)D testing (target ≥50 nmol/L) is warranted under very strict sun avoidance. Topical tretinoin also requires medical review in pregnancy.",
  "pmids": [
    "9091507",
    "10701701",
    "9627686",
    "9204954",
    "9745143",
    "32916897",
    "38463187",
    "31069788"
  ],
  "refs": [
    {
      "label": "Latriano et al. 1997 — Topical tretinoin percutaneous absorption (J Am Acad Dermatol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9091507/"
    },
    {
      "label": "Everett et al. 1999 — [3H]tretinoin solution dermal absorption (Biopharm Drug Dispos)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10701701/"
    },
    {
      "label": "Kang et al. 1996 — Retinoid & vitamin D nuclear receptors in skin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9627686/"
    },
    {
      "label": "Segaert et al. 1997 — RA modulates 1,25(OH)2D3 in human keratinocytes (J Invest Dermatol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9204954/"
    },
    {
      "label": "Passeron et al. 2019 — Sunscreen photoprotection & vitamin D consensus (Br J Dermatol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31069788/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```