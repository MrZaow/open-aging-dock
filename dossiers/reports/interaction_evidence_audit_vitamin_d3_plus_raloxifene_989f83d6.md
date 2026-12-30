<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_raloxifene | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Raloxifene

**Classification:** `SYNERGY` | **Severity:** `1 / 4` (favorable safety profile; prescription cautions belong to raloxifene itself)

### 1. Pharmacokinetic Profile (Direct Human Evidence)
- **No clinically relevant DDI:** In a randomized, open-label, single-dose, 3-period crossover Phase 1 study in 20 healthy adult male Korean volunteers with a 14-day washout (Lee et al., 2022, *Clin Pharmacol Drug Dev*, PMID 34984851), co-administration yielded geometric mean ratios (90% CI) of **1.02 (0.87–1.20)** for raloxifene AUC₀₋ₜ and **0.87 (0.70–1.08)** for Cₘₐₓ, and **1.01 (0.93–1.09)** for AUC₀₋ₜ and **0.99 (0.92–1.06)** for Cₘₐₓ of baseline-corrected cholecalciferol. Treatments were well tolerated with no serious adverse events.
- **Metabolic non-overlap:** Raloxifene has ~60% oral absorption but only ~2% absolute bioavailability due to extensive first-pass UGT glucuronidation, with a mean elimination half-life of ~32.5 h (Snyder et al., 2000, PMID 11006795) and negligible CYP-mediated systemic clearance. Cholecalciferol does not meaningfully interfere with this pathway.
- **Fixed-dose bioequivalence:** A randomized 2-way crossover study in 46 healthy male volunteers (NCT03010267, Lee et al., 2022, *Transl Clin Pharmacol*, PMID 36247744) confirmed bioequivalence and similar tolerability between two tablets of a fixed-dose combination (FDC; raloxifene 60 mg / cholecalciferol 800 IU) and separate co-administration. Both PK trials were single-dose studies in healthy men; steady-state PK in postmenopausal women is not directly isolated.

### 2. Pharmacodynamic Rationale & Clinical Outcomes
- **Complementary mechanism:** Cholecalciferol supports intestinal calcium absorption and curbs secondary hyperparathyroidism linked to vitamin D insufficiency, while raloxifene (a SERM) suppresses osteoclast-mediated bone resorption.
- **Pivotal fracture trial (MORE):** In the 3-year multicenter MORE trial (7,705 postmenopausal women with osteoporosis; 6,828 evaluable radiographs, Ettinger et al., 1999, *JAMA*, PMID 10517716), **all arms** received supplemental calcium and cholecalciferol. Raloxifene 60 mg/day lowered vertebral fractures (RR 0.7; 95% CI 0.5–0.8) and increased spine (+2.6%) and femoral neck (+2.1%) BMD (P<0.001), with no significant nonvertebral fracture reduction (RR 0.9; 95% CI 0.8–1.1).
- **Direct combination RCTs:**
  - *Vitamin D status:* In a 16-week multicenter open-label RCT (n=96, osteoporosis/osteopenia), raloxifene 60 mg + cholecalciferol 800 IU increased serum 25(OH)D by +2.7 ± 6.5 ng/mL vs −1.7 ± 6.2 ng/mL on raloxifene alone (P=0.0034); AE rates were similar, with 1 serious AE (spondylolisthesis) judged unlikely related (Lee et al., 2022, *J Bone Metab*, PMID 36153851).
  - *Osteopenia BMD:* In a 48-week open-label RCT (n=112, NCT05386784), raloxifene 60 mg + cholecalciferol 800 IU improved lumbar spine BMD (+2.6% vs −0.6%, P=0.005; adjusted β +3.05, P=0.015) and attenuated total hip loss (−0.3% vs −2.9%, P=0.003) vs cholecalciferol alone (Shin et al., 2024, *JBMR Plus*, PMID 38939828).
- **Real-world safety:** A prospective observational study of 3,907 postmenopausal women on raloxifene 60 mg + cholecalciferol 800 IU daily for 6 months showed improved EQ-5D (0.78 to 0.82, P<0.001), hot flushes in 0.3% (12 women), and no serious adverse drug reactions (Lee & Chung, 2022, *Sci Rep*, PMID 35505063).
- **Active-analog distinction:** A post hoc analysis in 506 Japanese women assessed **active** vitamin D3 (prescription agents, e.g., alfacalcidol—not OTC cholecalciferol) plus raloxifene, finding greater JOQOL/SF-8 gains (Ohta et al., 2015, PMID 25299349). Active analogs carry higher hypercalcemia risk and must not be conflated with cholecalciferol.

### 3. Safety Boundaries & Limitations
- No RCT compares raloxifene with vs without vitamin D3 for hard fracture endpoints (withholding vitamin D in deficient osteoporosis would be unethical); `SYNERGY` therefore reflects complementary, guideline-supported co-therapy rather than proven multiplicative fracture reduction.
- Intrinsic **raloxifene risks** persist unchanged—notably venous thromboembolism (RR 3.1; 95% CI 1.5–6.2 in MORE).
- For **vitamin D3**, EFSA and NIH ODS set an adult tolerable upper intake level (UL) of **100 µg (4,000 IU)/day** from all sources; chronic excess risks hypercalcemia/hypercalciuria.
- **Clinical framing:** Because raloxifene is prescription-only, baseline 25(OH)D testing, calcium/vitamin D3 supplementation, and thromboembolic contraindications must be reviewed with a physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_raloxifene",
  "pair_a": "Vitamin D3",
  "pair_b": "Raloxifene",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 (cholécalciférol) + Raloxifène",
  "name_en": "Vitamin D3 (Cholecalciferol) + Raloxifene",
  "subtitle_fr": "Synergie osseuse complémentaire sans interaction pharmacocinétique cliniquement significative (à discuter avec le médecin)",
  "subtitle_en": "Complementary bone-health synergy with no clinically relevant pharmacokinetic interaction (physician-guided)",
  "verdict_fr": "Association complémentaire favorable (synergie osseuse, sévérité 1/4) sans interaction pharmacocinétique cliniquement significative. La vitamine D3 (cholécalciférol) est classiquement co-prescrite avec le raloxifène lorsque l’apport est insuffisant, y compris dans les grands essais pivots (MORE) et en association fixe étudiée à l’international. Les risques propres au raloxifène (thromboembolie veineuse) ne sont pas majorés par le cholécalciférol, mais tout ajustement relève d’une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Favorable complementary pairing (bone-health synergy, severity 1/4) with no clinically relevant pharmacokinetic interaction. Vitamin D3 (cholecalciferol) is routinely co-administered with raloxifene when intake is insufficient, including in the pivotal MORE trial and in studied fixed-dose combinations. Raloxifene's intrinsic risks (notably venous thromboembolism) are not worsened by cholecalciferol, though any decision on co-therapy, labs, or monitoring strictly belongs in a discussion with a physician or pharmacist.",
  "mechanism_fr": "Pharmacocinétique : aucune interaction cliniquement pertinente. Le raloxifène (biodisponibilité orale ~2 %, demi-vie ~32,5 h) est éliminé surtout par glucuronoconjugaison intestinale et hépatique de premier passage (UGT), avec une implication négligeable des CYP. Un essai croisé de phase 1 (n=20) confirme des ratios moyens géométriques proches de 1 pour l’AUC et la Cmax des deux molécules co-administrées. Pharmacodynamie : action complémentaire ; la vitamine D3 soutient l’absorption intestinale du calcium et limite l’hyperparathyroïdie secondaire, tandis que le raloxifène (SERM) freine la résorption osseuse ostéoclastique. Attention à ne pas confondre le cholécalciférol (OTC) avec les dérivés actifs sur ordonnance (alfacalcidol, calcitriol), qui exposent davantage à l’hypercalcémie.",
  "mechanism_en": "Pharmacokinetics: no clinically relevant drug interaction. Raloxifene (~2% oral bioavailability, ~32.5 h half-life) is cleared primarily via extensive first-pass glucuronidation (UGT pathways), with negligible CYP-mediated systemic clearance. A randomized Phase 1 crossover study (n=20) showed geometric mean ratios near 1.0 for both AUC and Cmax when co-administered. Pharmacodynamics: complementary mechanisms—cholecalciferol supports intestinal calcium absorption and curbs secondary hyperparathyroidism, whereas raloxifene (a SERM) suppresses osteoclast-mediated bone resorption. Distinguish OTC cholecalciferol from prescription active vitamin D analogs (alfacalcidol, calcitriol), which carry a greater hypercalcemia risk.",
  "clinical_evidence_fr": "PK directe : chez 20 volontaires sains (Lee 2022, PMID 34984851), les GMR (IC 90 %) sous co-administration étaient de 1,02 (0,87–1,20) pour l’AUC et 0,87 (0,70–1,08) pour la Cmax du raloxifène, et de 1,01 (0,93–1,09) / 0,99 (0,92–1,06) pour le cholécalciférol. Bioéquivalence confirmée pour une association fixe 60 mg / 800 UI (n=46, PMID 36247744). Essais cliniques : dans MORE (n=7 705, PMID 10517716), toutes les participantes recevaient calcium + cholécalciférol ; le raloxifène 60 mg a réduit les fractures vertébrales (RR 0,7 ; IC 95 % 0,5–0,8), sans effet non vertébral significatif (RR 0,9), avec un risque accru de TEV (RR 3,1). Deux ECR ont montré une hausse de la 25(OH)D (+2,7 vs −1,7 ng/mL, P=0,0034 ; n=96, PMID 36153851) et un gain de DMO lombaire (+2,6 % vs −0,6 %, P=0,005 ; n=112, PMID 38939828), corroborés en vie réelle (n=3 907, PMID 35505063).",
  "clinical_evidence_en": "Direct PK: in 20 healthy volunteers (Lee 2022, PMID 34984851), co-administration GMRs (90% CI) were 1.02 (0.87–1.20) for AUC and 0.87 (0.70–1.08) for raloxifene Cmax, and 1.01 (0.93–1.09) / 0.99 (0.92–1.06) for baseline-corrected cholecalciferol. A fixed-dose 60 mg / 800 IU tablet was bioequivalent to separate dosing (n=46, PMID 36247744). Efficacy: in the pivotal MORE trial (n=7,705, PMID 10517716), all arms received calcium plus cholecalciferol; raloxifene 60 mg cut vertebral fractures (RR 0.7; 95% CI 0.5–0.8), had no significant nonvertebral effect (RR 0.9), and raised VTE risk (RR 3.1). RCTs showed higher 25(OH)D (+2.7 vs −1.7 ng/mL, P=0.0034; n=96, PMID 36153851) and lumbar BMD gains (+2.6% vs −0.6%, P=0.005; n=112, PMID 38939828), echoed in real-world data (n=3,907, PMID 35505063).",
  "guidance_fr": "Discussion médicale uniquement : le raloxifène est un médicament sur ordonnance ; ne modifiez ni n’instaurez aucune supplémentation sans l’avis de votre médecin ou pharmacien. Demandez-lui d’évaluer votre statut sérique en 25(OH)D, vos apports calciques alimentaires et la nécessité éventuelle d’une vitamine D3 (plutôt que de cumuler des compléments OTC dépassant la limite supérieure tolérable adulte EFSA/NIH de 100 µg / 4 000 UI par jour toutes sources confondues). Signalez toute immobilisation prolongée, antécédent thromboembolique, insuffisance rénale ou antécédent de calculs calciques. Vérifiez aussi la différence avec les analogues actifs sur ordonnance (alfacalcidol, calcitriol), qui imposent un suivi calcémique plus strict.",
  "guidance_en": "Physician/pharmacist discussion only: raloxifene is a prescription SERM, so do not start, stop, or alter any supplement regimen without consulting your prescribing clinician or pharmacist. Ask them to assess baseline serum 25(OH)D, dietary calcium intake, and whether vitamin D3 co-therapy fits your bone-health plan—avoiding stacked OTC products that push total chronic intake above the adult EFSA/NIH tolerable upper intake level of 100 µg (4,000 IU)/day from all sources. Review raloxifene-specific cautions (prior venous thromboembolism, prolonged immobilization), renal function, and hypercalcemia history, and confirm you are not confusing OTC cholecalciferol with prescription active analogs (alfacalcidol, calcitriol).",
  "pmids": [
    "34984851",
    "36247744",
    "36153851",
    "38939828",
    "10517716",
    "35505063",
    "25299349",
    "11006795"
  ],
  "refs": [
    {
      "label": "Lee et al. 2022 – Raloxifene + Cholecalciferol PK DDI (PMID 34984851)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34984851/"
    },
    {
      "label": "Lee et al. 2022 – Raloxifene/Cholecalciferol FDC BE Study (PMID 36247744)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36247744/"
    },
    {
      "label": "Lee et al. 2022 – RCT on Serum 25(OH)D (PMID 36153851)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36153851/"
    },
    {
      "label": "Shin et al. 2024 – RCT on Osteopenia BMD (PMID 38939828)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38939828/"
    },
    {
      "label": "Ettinger et al. 1999 – MORE Trial, JAMA (PMID 10517716)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10517716/"
    },
    {
      "label": "EMA EPAR – Evista (Raloxifene) Product Information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/evista"
    }
  ]
}
```