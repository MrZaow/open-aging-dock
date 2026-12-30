<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_metformin | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Vitamin D3 + Metformin (OTC×Rx)

**Classification:** `SYNERGY` | **Severity:** `1` (mild / benign, favorable adjunct)
**Safety Framing:** Metformin is a prescription drug. All clinical points below are strictly for **physician or pharmacist discussion**—never personal dosing advice.

### 1. Pharmacokinetic (PK) Assessment — No Relevant Conflict
- **Metabolism & Renal Handling:** Metformin bypasses CYP metabolism and is excreted unchanged renally via **OCT2** and **MATE1/MATE2-K**. Vitamin D3 (cholecalciferol) is a fat-soluble secosteroid activated hepatically/renally and inactivated partly via CYP24A1/CYP3A4; it is not an organic cation substrate and does not impair metformin clearance or raise lactic acidosis risk directly.
- **Theoretical PXR/CYP3A4 Signal:** One *in vitro* human hepatocyte and `Pxr-/-` mouse study found metformin suppresses PXR-mediated `CYP3A4` / `Cyp3a11` transcription via disrupted PXR-SRC1 binding (PMID `21920351`), with no established human PK impact on vitamin D3.
- **No Metformin-Induced Vitamin D Depletion:** In the **HOME RCT** post-hoc analysis (`n = 390`, `850 mg` metformin TID vs placebo, 16-month follow-up), total 25(OH)D was unchanged (coefficient `1.002/month`, 95% CI `0.998–1.006`, `p = 0.30`; minor 25(OH)D2 shift represented ~`3%` of total) (PMID `29667290`). A retrospective cohort (`n = 706` T2DM, `42%` metformin) confirmed lower vitamin B12 (`p < 0.0001`, 95% CI `-220` to `-84 pg/mL`) but unchanged adjusted 25(OH)D (`p = 0.297`) and unimpaired deficiency repletion (`p = 0.956`) (PMID `21940283`).

### 2. Human Clinical Evidence — Modest Complementary Benefits
- **Type 2 Diabetes (Broad Meta-Analysis):** Chen et al. (2024, *Diabetes Obes Metab*, 39 RCTs, `n = 2,982`) found vitamin D reduced fasting glucose (WMD `-0.49 mmol/L`, 95% CI `-0.69` to `-0.28`), HbA1c (`-0.30%`, 95% CI `-0.43` to `-0.18`), HOMA-IR (`-0.39`, 95% CI `-0.64` to `-0.14`), and fasting insulin (`-1.31 µIU/mL`), most notably in vitamin D–deficient, overweight, or baseline HbA1c `≥ 8%` adults (PMID `39355942`). Background therapies were not limited solely to metformin.
- **Type 2 Diabetes on Metformin Monotherapy:**
  - *Prospective cohort* (Hoffmann et al. 2025, `n = 200`, 12 weeks, study arm `4,000 IU/day` vitamin D3 vs control): Δ 25(OH)D `+23.7` vs `+1.3 ng/mL` (`p < 0.001`), Δ fasting glucose `-0.4 mmol/L` (`p = 0.02`), Δ HbA1c `-0.6%` (`p = 0.01`), unchanged BP, calcium, and BMI; observational design limits causal inference (PMID `41613955`).
  - *RCT* (Cojic et al. 2020, `n = 140`, 6 months, baseline-stratified `50,000 IU` or `14,000 IU` protocol vs metformin alone): myeloperoxidase fell ~`40%` (`p = 0.015` vs baseline; `p = 0.001` vs metformin), xanthine oxidase decreased, and catalase increased (PMID `32863988`).
- **Polycystic Ovary Syndrome (PCOS):**
  - *Meta-analysis* (Xiang et al. 2024, 9 RCTs): metformin + vitamin D lowered HOMA-IR (SMD `-0.23`, 95% CI `-0.42` to `-0.04`), BMI (SMD `-1.86`, 95% CI `-2.77` to `-0.96`), and testosterone (SMD `-0.11`, 95% CI `-0.15` to `-0.07`), raised 25(OH)D (SMD `14.28`), and showed a cycle-regulation trend (OR `1.27`, 95% CI `0.99` to `1.63`, `p = 0.063`) (PMID `38425153`). Effect heterogeneity (notably BMI SMD `-1.86`) warrants cautious interpretation.
  - *RCT* (Kadoura et al. 2019, `NCT03792984`, `n = 40` / `34` completed, 8 weeks, metformin `1,500 mg/day` ± calcium `1,000 mg/day` + vitamin D3 `6,000 IU/day`): cycle irregularity improved in the supplemented arm (`58.8%` vs `38.5%`, `p = 0.002` within group); no between-group difference in LH/FSH or IGF-1 (PMID `31354810`).

### 3. Excluded Retractions & Data Quality
Two preclinical rat nephroprotection studies of vitamin D3 + metformin (with/without vildagliptin) were **retracted in 2026** (PMID `42847307`, PMID `41875061`) and were excluded from this evaluation. Efficacy evidence relies strictly on non-retracted human studies.

### 4. Physician-Discussion Checklist
- Measure baseline **25(OH)D**, and monitor **serum calcium**, **renal function**, and **HbA1c** if higher-dose vitamin D3 or calcium is considered with the prescriber.
- Maintain periodic **vitamin B12** monitoring during long-term metformin therapy—vitamin D3 does not address B12 depletion.

```json
{
  "id": "vitamin_d3_plus_metformin",
  "pair_a": "Vitamin D3",
  "pair_b": "Metformin",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Metformine",
  "name_en": "Vitamin D3 + Metformin",
  "subtitle_fr": "Aucun conflit pharmacocinétique établi ; effet d'appoint modeste sur le profil glycémique et inflammatoire en cas de déficit",
  "subtitle_en": "No established pharmacokinetic conflict; modest adjunctive glycemic and inflammatory support when vitamin D is insufficient",
  "verdict_fr": "Association complémentaire favorable et bien tolérée (synergie clinique légère, sévérité 1/4) sans interaction pharmacocinétique défavorable démontrée chez l'humain. La metformine n'abaisse pas le taux sérique de 25(OH)D et n'entrave pas la correction d'un déficit, contrairement à son effet connu sur la vitamine B12. Chez les patients insuffisants ou carencés en vitamine D (diabète de type 2 ou SOPK), l'ajout de cholécalciférol au traitement prescrit est associé à des améliorations modestes de l'HbA1c, de la glycémie à jeun, de l'HOMA-IR et de certains marqueurs oxydatifs. Le niveau de preuve reste hétérogène (effets surtout portés par la correction d'un déficit) et toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Favorable, well-tolerated complementary combination (mild clinical synergy, severity 1/4) with no clinically established adverse pharmacokinetic interaction in humans. Metformin does not lower serum 25(OH)D or blunt deficiency repletion, unlike its recognized depletion of vitamin B12. In patients with vitamin D insufficiency or deficiency (type 2 diabetes or PCOS), adding cholecalciferol to prescribed therapy is associated with modest improvements in HbA1c, fasting glucose, HOMA-IR, and selected oxidative/inflammatory markers. Evidence remains heterogeneous and largely reflects correction of baseline deficiency rather than strong drug-drug potentiation. Any supplementation alongside metformin should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la metformine n'est pas métabolisée par les enzymes CYP et est éliminée sous forme inchangée par le rein via les transporteurs cationiques OCT2 et MATE1/MATE2-K. La vitamine D3 (cholécalciférol), sécostéroïde liposoluble activé par hydroxylations hépatique et rénale puis catabolisé notamment via CYP24A1/CYP3A4, n'est pas un substrat cationique de ces transporteurs et n'altère pas la clairance rénale de la metformine. Un travail in vitro et murin a observé une suppression par la metformine de la transactivation de CYP3A4 médiée par PXR (via perturbation PXR-SRC1), sans conséquence clinique démontrée sur le statut vitaminique D humain. Sur le plan pharmacodynamique, leurs voies sont complémentaires : la metformine réduit la production hépatique de glucose, tandis que la vitamine D3 module l'inflammation, le stress oxydatif et la sensibilité à l'insuline.",
  "mechanism_en": "Pharmacokinetically, metformin bypasses cytochrome P450 metabolism and is excreted unchanged renally via the organic cation transporters OCT2 and MATE1/MATE2-K. Vitamin D3 (cholecalciferol), a fat-soluble secosteroid activated by hepatic/renal hydroxylases and catabolized in part via CYP24A1/CYP3A4, is not an organic cation substrate of OCT2/MATE and does not impair metformin renal clearance or raise lactic acidosis risk directly. One in vitro/mouse study showed metformin suppressed PXR-mediated CYP3A4 transactivation (disrupting PXR-SRC1 interaction), but no clinical impact on human vitamin D exposure is established. Pharmacodynamically, pathways are complementary: metformin suppresses hepatic gluconeogenesis and improves insulin sensitivity, while vitamin D3 modulates inflammatory cytokines, oxidative stress enzymes, and beta-cell/adipose signaling.",
  "clinical_evidence_fr": "Dans le DT2, une méta-analyse de 39 essais (n = 2 982, tous traitements de fond) rapporte des baisses modestes mais significatives de la glycémie à jeun (-0,49 mmol/L), de l'HbA1c (-0,30 %), de l'HOMA-IR (-0,39) et de l'insuline (-1,31 µUI/mL), surtout en cas de déficit ou d'HbA1c ≥ 8 %. Sous metformine seule, une cohorte (n = 200, 12 sem.) observe -0,6 % d'HbA1c sans hausse calcique, et un essai de 6 mois (n = 140) réduit la myéloperoxydase de ~40 %. Dans le SOPK, une méta-analyse (9 essais) note des baisses d'HOMA-IR (SMD -0,23), d'IMC (-1,86) et de testostérone (-0,11), et un essai (n = 40, +calcium) améliore la régularité menstruelle (58,8 % vs 38,5 %). L'essai HOME (n = 390) et une cohorte (n = 706) confirment que la metformine n'abaisse pas la 25(OH)D.",
  "clinical_evidence_en": "In T2DM, a 39-RCT meta-analysis (n = 2,982, all background therapies) reported modest significant declines in fasting glucose (-0.49 mmol/L), HbA1c (-0.30%), HOMA-IR (-0.39), and fasting insulin (-1.31 µIU/mL), strongest with baseline deficiency or HbA1c ≥ 8%. On metformin monotherapy, a 12-week cohort (n = 200) noted HbA1c -0.6% with unchanged calcium, and a 6-month RCT (n = 140) showed ~40% lower myeloperoxidase. In PCOS, a 9-RCT meta-analysis noted lower HOMA-IR (SMD -0.23), BMI (-1.86), and testosterone (-0.11), and an 8-week RCT (n = 40, with calcium) improved cycle regularity (58.8% vs 38.5%). Crucially, the HOME RCT post-hoc analysis (n = 390) and a 706-patient cohort confirmed metformin does not lower serum 25(OH)D.",
  "guidance_fr": "Discussion strictement réservée au médecin traitant ou au pharmacien avant toute supplémentation, la metformine étant un médicament sur prescription. Aucune modification posologique personnelle ne doit être effectuée. Points utiles à aborder lors de la consultation : dosage préalable de la 25(OH)D afin d'évaluer une éventuelle insuffisance, vérification de la calcémie et de la fonction rénale (en particulier si des doses élevées de vitamine D3 ou du calcium sont envisagés), et suivi régulier de l'HbA1c. La vitamine D3 ne remplace jamais la surveillance périodique de la vitamine B12, dont la baisse est clairement associée à l'usage prolongé de metformine. Éviter l'automédication à fortes doses non suivie biologiquement.",
  "guidance_en": "For discussion with a prescribing physician or pharmacist only; metformin is a prescription medication and no personal dosing adjustments should be made independently. Practical points to review at the visit include baseline 25(OH)D testing to confirm whether insufficiency or deficiency is present, periodic serum calcium and renal function checks (especially if higher-dose vitamin D3 or co-administered calcium is considered), and routine HbA1c monitoring. Importantly, vitamin D3 supplementation does not substitute for periodic vitamin B12 monitoring, which is an established consideration with long-term metformin therapy. Avoid unmonitored high-dose self-supplementation.",
  "pmids": [
    "39355942",
    "41613955",
    "32863988",
    "38425153",
    "31354810",
    "29667290",
    "21940283",
    "21920351"
  ],
  "refs": [
    {
      "label": "Chen et al. 2024 — Vitamin D & T2DM Meta-Analysis (39 RCTs, Diabetes Obes Metab)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39355942/"
    },
    {
      "label": "Out et al. 2018 — HOME RCT Post-Hoc: Metformin & 25(OH)D (Diabetes Obes Metab)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29667290/"
    },
    {
      "label": "Xiang et al. 2024 — Metformin + Vitamin D in PCOS Meta-Analysis (Afr J Reprod Health)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38425153/"
    },
    {
      "label": "Hoffmann et al. 2025 — Vitamin D3 on Metformin Monotherapy (Front Endocrinol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41613955/"
    },
    {
      "label": "Cojic et al. 2020 — Vitamin D3 Anti-Inflammatory RCT on Metformin (Arch Med Sci)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32863988/"
    },
    {
      "label": "Kadoura et al. 2019 — Calcium/Vitamin D + Metformin PCOS RCT (Adv Pharmacol Sci)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31354810/"
    }
  ]
}
```