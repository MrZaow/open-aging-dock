<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_disodium_clodronate | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Disodium clodronate (OTC × Rx)

### Verdict & Risk Rating
- **Classification:** `CAUTION` (**Severity 2 / 4** — moderate, context-dependent)
- **Framing:** Prescription drug; all decisions on co-administration, lab monitoring, and timing are strictly for **physician or pharmacist discussion** (no personal dosing advice).

### 1. Pharmacokinetic Profile (CYP / Transporters / Absorption)
- **No direct metabolic interaction:** Disodium clodronate is a first-generation non-nitrogen bisphosphonate (P–C–P backbone) excreted unchanged via the kidneys without CYP450/UGT metabolism. Cholecalciferol (vitamin D3) requires hepatic 25-hydroxylation and renal 1-alpha-hydroxylation; no direct enzymatic or P-gp interaction is established in humans.
- **Indirect absorption collapse (meal & cation chelation):** Oral clodronate has very low bioavailability (< 5% across oral bisphosphonates) and forms poorly absorbed complexes with divalent cations (Ca²⁺, Mg²⁺) and food (UK emc SmPCs for oral disodium clodronate). Pure cholecalciferol does not chelate clodronate, but OTC vitamin D3 is commonly taken with meals or packaged as combined **calcium + vitamin D3** tablets. In a randomized 5-way crossover PK study of 800 mg oral clodronate in 31 healthy volunteers (PMID 10913925), relative AUC(0–24) versus dosing 2 h before breakfast dropped to **10%** with breakfast (p < 0.0001) and **34%** at 2 h post-breakfast (p < 0.0001), versus 91% at 1 h pre-breakfast and 69% at 0.5 h pre-breakfast.

### 2. Pharmacodynamic Interplay (Context-Dependent)
- **Bone-loss / osteoporosis context (supportive when deficient):** Bisphosphonate reviews recommend adequate vitamin D and calcium unless replete, to prevent secondary hyperparathyroidism, osteomalacia, and hypocalcemia (PMID 21872800). In a metastatic prostate cancer RCT histomorphometry substudy (PMID 7917532; 57 enrolled, 20 estramustine + clodronate vs 19 estramustine + placebo analyzed), antiresorptive therapy was accompanied by hypocalcemia, hypophosphatemia, and osteomalacia even without vitamin D deficiency, underscoring vulnerability to net mineral deficit.
- **Hypercalcemic / vitamin D excess context (opposing):** Vitamin D3 increases intestinal calcium absorption (and bone resorption at toxic levels), opposing clodronate's calcium-lowering antiresorptive effect. In 7 vitamin D overdose cases (25(OH)D 710 ± 179 nmol/L; PMID 8086237), a single IV clodronate infusion normalized hypercalcemia and hypercalciuria in 3 treated patients. Unmonitored OTC vitamin D3 may therefore blunt therapeutic efficacy in hypercalcemia of malignancy or worsen hypercalciuria.

### 3. Verified Human Clinical Evidence
- **Primary biliary cirrhosis (anchor study, PMID 17416215):** Prospective 4-year study in 96 postmenopausal women with PBC (30 normal BMD, 37 osteopenia, 29 osteoporosis). Low-BMD strata received oral calcium carbonate (1,000 mg/day) + vitamin D3 (880 IU/day) + IM disodium clodronate (100 mg every 10 days). Linear regression showed no significant lumbar T-score gain over 4 years across groups—preventing bone loss rather than increasing BMD.
- **Glucocorticoid-induced bone loss RCTs:** In arthritis (n = 163, 4 y; PMID 14555261), IM clodronate + calcium/vitamin D3 (800 IU/day) stabilized BMD whereas calcium/vitamin D3 alone declined, yielding 48-month between-group mean ΔBMD differences of +8.78 ± 1.4% (lumbar spine, p < 0.01) and +7.31 ± 1.12% (femoral neck, p < 0.01), plus fewer vertebral fractures (RR 0.63; 95% CI 0.35–0.98). In IBD (n = 67, 1 y; PMID 17683996), quarterly IV clodronate + calcium/vitamin D3 preserved lumbar (−0.2% vs −2.0%, p = 0.0018) and femoral neck BMD (+2.3% vs −1.7%, p = 0.045) compared with calcium/vitamin D3 alone.
- **Fracture RCT without routine Ca/Vit D (PMID 17042717):** Among 5,579 community-dwelling women aged ≥ 75 y (ITT), oral clodronate 800 mg/day for 3 years cut any clinical fracture by 20% (HR 0.80; 95% CI 0.68–0.94) and osteoporotic non-hip fractures by 29% (HR 0.71; 95% CI 0.57–0.87); hip HR 1.02 (NS).
- **Evidence gap:** No human RCT isolates pure cholecalciferol versus placebo added to clodronate without calcium, so guidance rests on background-supplementation trials, PK crossover data, and class reviews.

### 4. Discussion Points for Physician / Pharmacist
- Confirm therapeutic goal (bone-loss protection vs oncology/hypercalcemia care) before adding OTC vitamin D3.
- Review serum calcium, 25(OH)D, renal function, and PTH as clinically indicated.
- Check OTC labels for hidden calcium/magnesium salts and confirm separation timing from fasting oral clodronate.

```json
{
  "id": "vitamin_d3_plus_disodium_clodronate",
  "pair_a": "Vitamin D3",
  "pair_b": "Disodium clodronate",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Clodronate disodique",
  "name_en": "Vitamin D3 + Disodium clodronate",
  "subtitle_fr": "Effets dépendants du contexte calcique et risque de chélation indirecte par les co-formulations calcium/repas.",
  "subtitle_en": "Context-dependent calcium balance effects and indirect absorption loss from calcium-containing preparations or meals.",
  "verdict_fr": "Prudence modérée (niveau 2) : il n’existe pas d’interaction métabolique directe (CYP450) entre le cholécalciférol et le clodronate disodique. En ostéoporose, corriger une carence en vitamine D est souvent recommandé avec un bisphosphonate pour limiter l’hypocalcémie et l’ostéomalacie. En revanche, dans l’hypercalcémie maligne ou en cas d’excès de vitamine D, leurs effets sur la calcémie s’opposent. De plus, les comprimés combinés calcium + vitamine D3 ou une prise au repas réduisent fortement l’absorption du clodronate oral. Toute association ou supplémentation doit être validée et suivie par le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2): cholecalciferol and disodium clodronate share no direct CYP450 metabolic interaction. In osteoporosis care, repleting vitamin D deficiency alongside a bisphosphonate is commonly recommended to reduce hypocalcemia and osteomalacia risk. However, in hypercalcemia of malignancy or vitamin D excess, their actions on serum calcium directly oppose each other. In addition, OTC calcium + vitamin D3 combinations or taking doses with food markedly reduce oral clodronate absorption. Any supplementation or timing plan requires physician or pharmacist oversight.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le clodronate (bisphosphonate non aminé de 1re génération) n’est pas métabolisé par les cytochromes P450 et est éliminé sous forme inchangée par le rein ; la vitamine D3 seule ne modifie donc pas son métabolisme et ne le chélate pas directement. En revanche, le clodronate oral a une très faible biodisponibilité (< 5 %) et forme des complexes peu solubles avec les cations divalents (Ca²⁺, Mg²⁺) et les aliments. La vitamine D3 étant souvent associée au calcium ou prise avec un repas gras, une co-administration immédiate réduit fortement l’absorption intestinale du clodronate. Sur le plan pharmacodynamique, la vitamine D active accroît l’absorption intestinale du calcium tandis que le clodronate freine la résorption osseuse ostéoclastique : effets complémentaires en prévention de l’hypocalcémie, mais antagonistes sur la calcémie dans l’hypercalcémie.",
  "mechanism_en": "Pharmacokinetically, disodium clodronate (a first-generation non-nitrogen bisphosphonate) bypasses hepatic CYP450 metabolism and is excreted unchanged renally, so cholecalciferol alone neither alters its clearance nor directly chelates it. However, oral clodronate has very low bioavailability (< 5%) and forms poorly soluble complexes with divalent cations (Ca²⁺, Mg²⁺) and food. Because vitamin D3 is frequently bundled with calcium or taken with fat-containing meals, simultaneous intake sharply impairs oral clodronate absorption. Pharmacodynamically, active vitamin D increases intestinal calcium absorption whereas clodronate inhibits osteoclast-mediated bone resorption—complementary for preventing hypocalcemia during bone-loss therapy, but opposing in hypercalcemic states.",
  "clinical_evidence_fr": "Aucun essai humain randomisé n’a évalué la vitamine D3 seule versus placebo en ajout au clodronate. Dans deux essais randomisés évaluant le clodronate parentéral sur fond de calcium + vitamine D3 (800 UI/j) contre calcium + vitamine D3 seuls dans la perte osseuse cortico-induite (polyarthrite/rhumatisme psoriasique, n=163, 4 ans, PMID 14555261 ; MICI, n=67, 1 an, PMID 17683996), le clodronate a préservé la DMO et réduit les fractures vertébrales (RR 0,63). Dans la cirrhose biliaire primitive (n=96, 4 ans, PMID 17416215), le schéma IM + Ca/D3 n’a pas augmenté la DMO lombaire mais a évité sa baisse. En pharmacocinétique croisée (n=31, 800 mg oral, PMID 10913925), la prise avec le petit-déjeuner a réduit l’AUC à 10 % (34 % à +2 h). Enfin, le clodronate IV a corrigé l’hypercalcémie de 3 intoxications à la vitamine D (PMID 8086237).",
  "clinical_evidence_en": "No randomized human trial has isolated vitamin D3 alone versus placebo as an add-on to clodronate. In two RCTs adding parenteral clodronate to background calcium plus vitamin D3 (800 IU/day) versus calcium/D3 alone for steroid-induced bone loss (arthritis, n=163, 4 y, PMID 14555261; IBD, n=67, 1 y, PMID 17683996), clodronate preserved BMD and lowered vertebral fractures (RR 0.63). In primary biliary cirrhosis (n=96, 4 y, PMID 17416215), IM clodronate plus Ca/D3 stabilized rather than increased lumbar BMD. In a crossover PK study (n=31, 800 mg oral, PMID 10913925), taking clodronate with breakfast lowered relative AUC to 10% (34% at 2 h post-meal). Conversely, IV clodronate reversed hypercalcemia in 3 vitamin D intoxication cases (PMID 8086237).",
  "guidance_fr": "Ne modifiez ni la prise de clodronate disodique ni votre supplémentation en vitamine D3 sans l’avis de votre médecin prescripteur ou de votre pharmacien. Demandez-leur si votre indication justifie une supplémentation (ex. prévention osseuse ou correction d’une carence confirmée) ou impose au contraire de l’éviter (hypercalcémie maligne, surdosage vitaminique D, lithiase calcique ou insuffisance rénale). Discutez d’un suivi biologique régulier (calcémie, 25-OH-vitamine D, fonction rénale, PTH si indiqué) afin de prévenir à la fois l’hypocalcémie/ostéomalacie et l’hypercalcémie. Si la vitamine D3 est sous forme combinée avec du calcium ou prise avec des aliments, vérifiez impérativement avec le pharmacien l’espacement requis par rapport au clodronate oral à jeun.",
  "guidance_en": "Do not start, stop, or adjust vitamin D3 alongside disodium clodronate without discussing it with your prescribing physician or pharmacist. Clarify whether your clinical indication supports vitamin D repletion (e.g., osteoporosis or documented deficiency) or warrants avoiding extra vitamin D3 (e.g., hypercalcemia of malignancy, vitamin D excess, calcium stones, or impaired renal function). Ask about monitoring serum calcium, 25-hydroxyvitamin D, renal function, and PTH when clinically indicated to guard against both hypocalcemia/osteomalacia and hypercalcemia. If your vitamin D3 product contains calcium or is taken with food, confirm exact separation timing from fasting oral clodronate with your pharmacist.",
  "pmids": [
    "17416215",
    "14555261",
    "17683996",
    "17042717",
    "10913925",
    "8086237",
    "7917532",
    "21872800"
  ],
  "refs": [
    {
      "label": "Floreani et al., Dig Liver Dis (2007) — Clodronate + Ca/Vit D3 in PBC",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17416215/"
    },
    {
      "label": "Frediani et al., Bone (2003) — 4-yr RCT clodronate + Ca/Vit D in arthritis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14555261/"
    },
    {
      "label": "Laitinen et al., Bone (2000) — Food timing & oral clodronate bioavailability",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10913925/"
    },
    {
      "label": "Rizzoli et al., Bone (1994) — IV clodronate in vitamin D intoxication",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8086237/"
    },
    {
      "label": "Lips & van Schoor, Best Pract Res Clin Endocrinol Metab (2011) — Vitamin D & bisphosphonates",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21872800/"
    },
    {
      "label": "UK emc — Disodium clodronate SmPCs (Loron)",
      "url": "https://www.medicines.org.uk/emc/browse-ingredients/disodium-clodronate"
    }
  ]
}
```