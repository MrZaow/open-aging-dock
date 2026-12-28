<!-- task_key=interaction_evidence_audit:calcium_plus_vitamin_d3 | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Executive Assessment: Calcium + Vitamin D3 (`SYNERGY`, Severity 2/4)

Calcium and vitamin D3 show a classic **physiological and pharmacodynamic synergy**: vitamin D3 stimulates intestinal calcium absorption, enabling calcium availability to suppress secondary hyperparathyroidism and support bone mineralization. Clinical fracture benefits are clearest in institutionalized, deficient, or high-risk older adults, while excessive combined supplementation raises hypercalciuria, nephrolithiasis, and debated cardiovascular concerns.

## 1. Pharmacokinetic & Pharmacodynamic Mechanisms

- **Intestinal calcium absorption (`PMID 21664413`):** Active 1,25-dihydroxyvitamin D3 (`1,25(OH)2D3`) acts genomically via the vitamin D receptor (VDR) to drive energy-dependent transcellular transport (apical influx, intracellular translocation, and basolateral extrusion via the plasma membrane pump) and enhances passive paracellular diffusion across tight junctions (Christakos et al., 2011).
- **Endocrine feedback (`PMID 1331788`):** In elderly women given 800 IU vitamin D3 + 1.2 g elemental calcium daily for 18 months, 25(OH)D rose by 162% and serum PTH fell by 44% (`p < 0.001`), while proximal femur BMD changed +2.7% vs −4.6% on placebo (`p < 0.001`).
- **Co-medication profile:** No clinically important mutual CYP/P-gp/UGT inhibition occurs. Primary interaction risks involve **GI chelation** of oral prescription drugs (levothyroxine, tetracyclines, fluoroquinolones, oral bisphosphonates) and **renal calcium load** with high-dose vitamin D or thiazide diuretics.

## 2. Human Clinical Evidence Synthesis

| Study | Population & Regimen | Key Findings |
| :--- | :--- | :--- |
| **Chapuy 1992** (`PMID 1331788`, *NEJM*) | 3,270 elderly women (mean 84 yrs); 1.2 g Ca + 800 IU D3/d, 18 mo | Hip fractures **−43%** (`p=0.043`); nonvertebral **−32%** (`p=0.015`). |
| **WHI — Jackson 2006** (`PMID 16481635`, *NEJM*) | 36,282 postmenopausal women; 1,000 mg Ca + 400 IU D3/d, 7 yrs | Hip BMD **+1.06%**. ITT hip HR 0.88 (0.72–1.08); adherent HR 0.71 (0.52–0.97). Kidney stones **HR 1.17** (1.02–1.34). |
| **Tang 2007** (`PMID 17720017`, *Lancet*) | 29 RCTs (n=63,897; fractures 17 RCTs, n=52,625), ≥50 yrs | All fractures **−12%** (RR 0.88, 0.83–0.95); stronger at ≥1,200 mg Ca, ≥800 IU D, high adherence (−24%). |
| **Zhao 2017** (`PMID 29279934`, *JAMA*) | 33 RCTs (n=51,145), community-dwelling >50 yrs | **Null:** combined Ca+D hip fracture RR 1.09 (0.85–1.39); no total/vertebral fracture reduction. |
| **Yao 2019** (`PMID 31860103`, *JAMA Netw Open*) | D alone (11 RCTs, n=34,243) vs daily D+Ca (6 RCTs, n=49,282) | **Direct synergy:** D alone was null (any RR 1.06; hip RR 1.14); **daily D+Ca** cut any fracture **6%** (RR 0.94, 0.89–0.99) and hip **16%** (RR 0.84, 0.72–0.97). |

## 3. Safety, Upper Limits & Ongoing Debate

- **Kidney stones & hypercalciuria (`PMID 16481635`, `PMID 37560437`):** WHI showed increased renal calculi (HR 1.17; 95% CI 1.02–1.34). Persistent hypercalciuria (earlier signal than hypercalcemia) anchors the EFSA 2023 vitamin D UL (LOAEL 250 µg/day, UF 2.5).
- **Cardiovascular signal (`PMID 21505219`, `PMID 42016128`):** Bolland et al. (2011, *BMJ*) reported modest increases in MI (RR 1.21, 1.01–1.44), stroke (RR 1.20, 1.00–1.43), and MI/stroke composite (RR 1.16, 1.02–1.32) with Ca+D, whereas EFSA (2012, *EFSA J* 10(7):2814) concluded no causal link was established with CVD or nephrolithiasis up to 2,500 mg/day.
- **Tolerable Upper Intake Levels (diet + supplements):**
  - **Vitamin D:** **100 µg/day (4,000 IU/day)** for adults (EFSA 2023 incl. 11–17 yrs & pregnancy/lactation; NIH ODS ≥9 yrs).
  - **Calcium:** **2,500 mg/day** (EFSA 2012 adults; NIH ODS 19–50 yrs); **2,000 mg/day** (NIH ODS ≥51 yrs).

## 4. Clinical Guidance

Prioritize dietary calcium first. Review any supplementation with a **physician or pharmacist**—especially with prior kidney stones, CKD, hypercalcemia, or Rx drugs (thiazide diuretics, digoxin, levothyroxine, bisphosphonates, tetracyclines, fluoroquinolones)—to assess indication, lab monitoring, and dose spacing. Evidence summary only; not personal dosing advice.

```json
{
  "id": "calcium_plus_vitamin_d3",
  "pair_a": "Calcium",
  "pair_b": "Vitamin D3",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Calcium + Vitamine D3",
  "name_en": "Calcium + Vitamin D3",
  "subtitle_fr": "Synergie d'absorption intestinale et d'homéostasie osseuse, sous réserve des limites de sécurité",
  "subtitle_en": "Intestinal absorption and bone homeostasis synergy, subject to upper intake limits",
  "verdict_fr": "Synergie pharmacodynamique et physiologique bien établie : la vitamine D3 augmente l'absorption intestinale du calcium et freine l'hyperparathyroïdie secondaire, mais le bénéfice clinique fracturaire dépend fortement du terrain (plus net chez les sujets âgés, institutionnalisés ou carencés). Des excès exposent à une hypercalciurie, une lithiase rénale et un débat cardiovasculaire non tranché lié aux fortes doses de calcium en supplément.",
  "verdict_en": "Well-established physiological and pharmacodynamic synergy: vitamin D3 enhances intestinal calcium absorption and suppresses secondary hyperparathyroidism, though clinical fracture benefits depend heavily on baseline risk (clearest in older, institutionalized, or deficient adults). Excessive combined intake raises hypercalciuria and kidney stone risk, with an ongoing debate regarding cardiovascular events from high-dose calcium supplements.",
  "mechanism_fr": "Le calcitriol (1,25(OH)2D3), forme hormonalement active de la vitamine D3, se lie au récepteur nucléaire VDR dans l'entérocyte pour stimuler par action génomique l'absorption intestinale active transcellulaire du calcium (entrée apicale, transfert intracellulaire et extrusion basolatérale via la pompe membranaire) ainsi que la diffusion passive paracellulaire à travers les jonctions serrées (Christakos et al., 2011). Cette biodisponibilité accrue normalise la calcémie et réduit la parathormone (PTH −44 % dans l'essai Chapuy 1992), limitant la résorption osseuse. À l'inverse, des apports excessifs peuvent saturer la régulation rénale et provoquer hypercalciurie puis hypercalcémie, mécanisme critique retenu par l'EFSA (2023) pour fixer la limite de sécurité de la vitamine D.",
  "mechanism_en": "Calcitriol (1,25(OH)2D3), the hormonally active metabolite of vitamin D3, acts genomically via the intestinal vitamin D receptor (VDR) to drive active transcellular calcium absorption (apical influx, intracellular translocation, and basolateral extrusion via the plasma membrane pump) while also enhancing passive paracellular diffusion across tight junctions (Christakos et al., 2011). Improved calcium availability suppresses secondary hyperparathyroidism (serum PTH −44% in Chapuy 1992), limiting bone resorption. Conversely, excessive combined intakes can overwhelm renal handling, driving persistent hypercalciuria and hypercalcemia—the critical endpoint used by EFSA (2023) to anchor the vitamin D upper limit.",
  "clinical_evidence_fr": "La synergie est démontrée mais contextuelle. Chez 3 270 femmes âgées (moyenne 84 ans), 1,2 g de calcium + 800 UI de D3/j durant 18 mois ont réduit les fractures de hanche de 43 % (p=0,043) et non vertébrales de 32 % (p=0,015) (Chapuy 1992). Yao (2019) montre que la D seule (11 essais, n=34 243) est neutre (RR 1,06 ; 0,98–1,14), alors que D + calcium quotidiens (6 essais, n=49 282) réduisent toutes fractures de 6 % (RR 0,94 ; 0,89–0,99) et la hanche de 16 % (RR 0,84 ; 0,72–0,97). Tang (2007, n=52 625) note −12 % (RR 0,88). À l'inverse, Zhao (2017, n=51 145) ne trouve aucun bénéfice chez les seniors autonomes (hanche RR 1,09). Dans WHI (n=36 282), les calculs rénaux ont augmenté (HR 1,17 ; 1,02–1,34) ; Bolland (2011) a signalé un surrisque d'infarctus (RR 1,21 ; 1,01–1,44), non retenu comme causal par l'EFSA (2012).",
  "clinical_evidence_en": "Synergy is supported yet context-dependent. In 3,270 elderly women (mean age 84), 1.2 g calcium plus 800 IU vitamin D3/day for 18 months reduced hip fractures by 43% (p=0.043) and nonvertebral fractures by 32% (p=0.015) (Chapuy 1992). Yao (2019) showed vitamin D alone (11 RCTs, n=34,243) was null (RR 1.06; 0.98–1.14), whereas daily D (400–800 IU) + calcium (1,000–1,200 mg; 6 RCTs, n=49,282) cut any fracture by 6% (RR 0.94; 0.89–0.99) and hip fracture by 16% (RR 0.84; 0.72–0.97). Tang (2007, n=52,625) found −12% (RR 0.88). Conversely, Zhao (2017, n=51,145) found no benefit in community-dwelling older adults (hip RR 1.09). WHI (n=36,282) showed more kidney stones (HR 1.17; 1.02–1.34); Bolland (2011) noted higher MI risk (RR 1.21; 1.01–1.44), though EFSA (2012) deemed causality unestablished up to 2,500 mg/day.",
  "guidance_fr": "Privilégier d'abord les apports alimentaires en calcium et vérifier l'intérêt d'une supplémentation combinée avec un médecin ou un pharmacien, surtout en cas d'âge avancé, de carence en 25(OH)D ou d'ostéoporose. Ne pas dépasser les limites supérieures totales (aliments + compléments) : vitamine D 100 µg/j (4 000 UI) chez l'adulte (EFSA 2023 ; NIH ODS) ; calcium 2 500 mg/j chez l'adulte (EFSA 2012), ou 2 000 mg/j dès 51 ans aux États-Unis (NIH ODS). Demander un avis médical ou pharmaceutique avant toute prise en cas d'antécédent de calculs rénaux, d'insuffisance rénale, d'hypercalcémie ou de traitement prescrit (diurétiques thiazidiques, digoxine, lévothyroxine, bisphosphonates, tétracyclines, fluoroquinolones) afin d'évaluer l'indication, le suivi biologique et l'espacement éventuel des prises.",
  "guidance_en": "Prioritize dietary calcium first and discuss whether combined supplementation is appropriate with a physician or pharmacist, especially for older adults, vitamin D deficiency, or osteoporosis management. Stay within total daily tolerable upper intake levels (diet plus supplements): vitamin D 100 mcg (4,000 IU)/day for adults (EFSA 2023; NIH ODS); calcium 2,500 mg/day for adults (EFSA 2012), or 2,000 mg/day from age 51 onward in the U.S. (NIH ODS). Seek physician or pharmacist guidance before use if you have a history of kidney stones, chronic kidney disease, hypercalcemia, or take prescription medications—such as thiazide diuretics, digoxin, levothyroxine, bisphosphonates, tetracyclines, or fluoroquinolones—to assess safety, lab monitoring, and administration spacing.",
  "pmids": [
    "31860103",
    "1331788",
    "16481635",
    "17720017",
    "29279934",
    "21505219",
    "21664413",
    "37560437"
  ],
  "refs": [
    {
      "label": "Yao P et al. (2019), JAMA Netw Open - Vitamin D & Calcium fracture meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31860103/"
    },
    {
      "label": "Jackson RD et al. (2006), NEJM - WHI CaD trial (fractures & kidney stones)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16481635/"
    },
    {
      "label": "Bolland MJ et al. (2011), BMJ - WHI CaD cardiovascular reanalysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21505219/"
    },
    {
      "label": "EFSA NDA Panel (2023), EFSA J - Vitamin D UL (100 ug/day)",
      "url": "https://doi.org/10.2903/j.efsa.2023.8145"
    },
    {
      "label": "EFSA NDA Panel (2012), EFSA J - Calcium UL (2,500 mg/day)",
      "url": "https://doi.org/10.2903/j.efsa.2012.2814"
    },
    {
      "label": "NIH ODS - Calcium Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/Calcium-HealthProfessional/"
    }
  ]
}
```