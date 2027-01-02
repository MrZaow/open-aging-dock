<!-- task_key=supplement_evidence_audit:cycloastragenol_ta_65_astragalus_derived_telomerase_activator | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Cycloastragenol / TA-65

**Verdict:** `TIER_3` (Preliminary / Mixed Human Evidence) | **Category:** `cells`

## 1. Compound & Regulatory Status
Cycloastragenol (CAG) is a triterpenoid aglycone derived from astragalosides in *Astragalus membranaceus* / *Astragalus mongholicus*. TA-65 is a proprietary purified formulation marketed as a mild telomerase activator.
- **EU Novel Food / EFSA:** Pure isolated CAG lacks standalone EU Novel Food authorization under Regulation (EU) 2015/2283 and has no dedicated EFSA opinion (EFSA reviewed only the combined extract AstraGin).
- **EFSA / NIH ULs:** No Tolerable Upper Intake Level (UL) or dietary reference dose exists.
- **US FTC Action:** In April 2018, the FTC approved a final consent order against TA Sciences barring unsubstantiated claims of age reversal, DNA repair, immune restoration, bone density, or cancer risk reduction.

## 2. Human Clinical Evidence (RCTs & Meta-Analysis)
- **Meta-Analysis (Su et al., 2025, PMID 41286474):** Across 8 RCTs (n = 750, mean age 63.3 y), TA-65 showed moderate leukocyte telomere elongation (SMD = 0.47, 95% CI: 0.31-0.62; p < 0.00001), stronger over age 60 (SMD = 0.63 vs 0.36; p = 0.03). Industry-funded trials reported larger effects (SMD = 0.63 vs 0.40; p = 0.03). Crucially, frailty metrics (SMD = 0.09, p = 0.15) and CRP/IL-6 (SMD = -0.11, p = 0.07) were null — a telomere-function disconnect. Note that the individually indexed PubMed RCTs below sum to n = 285, highlighting heterogeneity in the pooled trial set.
- **TACTIC Trial — Independent Benchmark (Bawamia et al., 2023, PMID 37086366):** BHF/ERC-funded double-blind pilot RCT (n = 90 post-MI patients >65 y; 16 mg/day vs placebo, 12 months). The predefined primary endpoint (CD8+ TEMRA proportion) was **null**. Secondary endpoints showed +285 total lymphocytes/μL (95% CI: 117-452; p < 0.004) and 62% lower hsCRP (1.1 vs 2.9 mg/L). Fewer adverse events occurred on TA-65 (130 vs 185; p = 0.002).
- **Telomere RCT (Salvador et al., 2016, PMID 26950204):** T.A. Sciences-funded 12-month RCT (n = 117 CMV+ adults, 53-87 y; company authors/consultants). Low-dose TA-65 (250 U) increased telomere length (+530 ± 180 bp vs -290 ± 100 bp placebo; p = 0.005), whereas high-dose TA-65 (1,000 U) was non-significant — a non-monotonic dose-response.
- **Pilot Trials:** MetS crossover RCT (Fernandez et al., 2018, PMID 29546832; n = 40, 16 mg/day, 12 wk) improved HDL-C, BMI, waist circumference, LDL/HDL ratio, and TNF-α. Early AMD pilot (Dow & Harley, 2016, PMID 26869760; n = 38, 12 mo) showed +0.97 dB macular sensitivity (p = 0.02) and 8.2% fewer reduced thresholds (p = 0.04).

## 3. Oral Bioavailability & First-Pass Metabolism
In rats, oral CAG bioavailability was ~25.7% at 10 mg/kg, with suspected enterohepatic circulation, extensive phase I metabolism, and biliary/fecal plus predominant renal excretion (Ma et al., 2017, PMID 27412909). Dedicated human absolute bioavailability studies are absent; poor aqueous solubility and hepatic first-pass clearance restrict systemic exposure.

## 4. Safety, LiverTox & Drug Interactions
- **Toxicology (Szabo et al., 2014, PMID 24316212):** 91-day rat oral gavage yielded NOAEL >150 mg/kg/day. Ames and in vivo micronucleus assays were negative; in vitro chromosome aberration was moderately positive at 1.50 mM with S9 (likely poor solubility).
- **Clinical & LiverTox:** Meta-analysis (n = 487; PMID 41286474) found 12.4% mild GI adverse events (nausea 7.1%, abdominal discomfort 5.3%) and no severe events over 12 months. NCBI LiverTox for *Astragalus* (NBK548582) notes no typical clinically apparent acute liver injury.
- **CYP450 Interactions (Luo et al., 2026, PMID 42107731):** Human liver microsomes showed inhibition of CYP3A4 (IC50 = 13.40 μM; non-competitive Ki = 6.61 μM; time-dependent KI = 3.54 μM, Kinact = 0.028/min), CYP2E1 (Ki = 7.56 μM), and CYP2C19 (Ki = 8.91 μM). Caution is warranted with narrow-therapeutic-index CYP3A4/2C19 substrates.
- **Long-Term Oncology Gap:** No >12-month human carcinogenicity data exist for chronic telomerase activation; avoid in active or recent malignancy.

## 5. Verdict Rationale
`TIER_3` reflects modest surrogate-marker RCT signals and acceptable 12-month tolerability tempered by TACTIC's null primary endpoint, absent frailty benefit, sponsor COI, non-monotonic dosing, missing EU Novel Food approval/ULs, incomplete human PK, 2026 CYP3A4 inactivation data, and unstudied long-term cancer risk.

```json
{
  "id": "cycloastragenol_ta_65_astragalus_derived_telomer",
  "tier": 3,
  "category": "cells",
  "name_fr": "Cycloastragénol / TA-65",
  "name_en": "Cycloastragenol / TA-65",
  "subtitle_fr": "Activateur de télomérase dérivé d'Astragalus — preuves humaines mitigées sur marqueurs de substitution",
  "subtitle_en": "Astragalus-derived telomerase activator — mixed human evidence on surrogate aging biomarkers",
  "verdict_fr": "Preuve humaine préliminaire et mitigée (Palier 3) : allongement modéré des télomères leucocytaires sans bénéfice démontré sur la fragilité ni critère principal atteint dans l'essai indépendant TACTIC. Prudence sur les interactions CYP3A4 et le risque oncologique théorique à long terme.",
  "verdict_en": "Preliminary, mixed human evidence (Tier 3): modest leukocyte telomere lengthening without proven frailty benefits and a null primary endpoint in the independent TACTIC trial. Caution warranted regarding CYP3A4 drug interactions and theoretical long-term oncological risk.",
  "profile_fr": "Le cycloastragénol (CAG) est un aglycone triterpénoïde issu de l'hydrolyse des astragalosides d'Astragalus membranaceus (et Astragalus mongholicus). TA-65 est une formulation commerciale purifiée brevetée étudiée comme activateur de faible amplitude de la télomérase (hTERT), visant à ralentir l'érosion des télomères et l'immunosénescence. En Europe, l'ingrédient isolé ne dispose pas d'autorisation autonome « Novel Food » (règlement UE 2015/2283) ni d'avis formel de l'EFSA propre au CAG pur (seul l'extrait mixte AstraGin a été évalué). Aux États-Unis, la FTC a imposé en avril 2018 un accord contraignant à TA Sciences interdisant les allégations d'inversion du vieillissement ou de réduction du risque de cancer sans preuve scientifique fiable.",
  "profile_en": "Cycloastragenol (CAG) is a triterpenoid aglycone formed by hydrolysis of astragalosides from Astragalus membranaceus (and Astragalus mongholicus). TA-65 is a patented purified commercial formulation studied as a mild telomerase activator intended to slow telomere attrition and immunosenescence. In the EU, isolated pure cycloastragenol lacks standalone Novel Food authorization under Regulation (EU) 2015/2283 and has no dedicated EFSA scientific opinion (EFSA evaluated only the combined extract AstraGin). In the US, the FTC approved a final consent order in April 2018 barring TA Sciences from claiming age reversal, DNA repair, or reduced cancer risk without competent and reliable scientific evidence.",
  "dose_form_fr": "Les essais cliniques randomisés récents utilisent TA-65 à 16 mg/jour par voie orale (Fernandez 2018 sur 12 semaines ; TACTIC/Bawamia 2023 sur 12 mois). La méta-analyse Su 2025 couvre des doses de 10 à 50 mg/jour sans relation dose-réponse significative (p > 0,05). L'essai Salvador 2016 comparait 250 U (dose faible, significative sur la longueur des télomères) à 1 000 U (dose élevée, non significative), illustrant une absence de linéarité dose-effet. Aucune dose journalière de référence, aucun apport maximal tolérable (UL) ni aucune équivalence mg/U universellement validée n'est établi par l'EFSA ou le NIH.",
  "dose_form_en": "Recent randomized controlled trials administered oral TA-65 at 16 mg/day (Fernandez 2018 for 12 weeks; TACTIC/Bawamia 2023 for 12 months). The Su 2025 meta-analysis pooled trials spanning 10-50 mg/day with no significant dose-response relationship (p > 0.05). Salvador 2016 tested 250 U (low dose, statistically significant telomere lengthening) versus 1,000 U (high dose, non-significant), showing a non-monotonic response. Neither EFSA nor the NIH has established a recommended dietary dose, Tolerable Upper Intake Level (UL), or standardized mg-to-unit conversion across cycloastragenol supplements.",
  "safety_fr": "Aucune limite supérieure officielle (UL) n'est fixée par l'EFSA ou le NIH. Chez le rat (91 jours), la NOAEL orale dépasse 150 mg/kg/j ; tests d'Ames et micronoyau in vivo négatifs, mais aberration chromosomique in vitro modérément positive à 1,50 mM avec S9 (solubilité limitée) (PMID 24316212). Dans la méta-analyse (n = 487), 12,4 % rapportent des troubles digestifs légers (nausées 7,1 %, inconfort abdominal 5,3 %) sans événement grave à 12 mois (PMID 41286474) ; TACTIC note moins d'événements indésirables que le placebo (130 vs 185, p = 0,002 ; PMID 37086366). Le principal risque reste théorique : l'activation chronique de la télomérase manque de données carcinogéniques au-delà de 12 mois (éviter en cas de cancer actif).",
  "safety_en": "No official EFSA or NIH Tolerable Upper Intake Level (UL) exists. A 91-day rat oral gavage study reported a NOAEL >150 mg/kg/day; Ames and in vivo mouse micronucleus assays were negative, with one moderately positive in vitro chromosome aberration signal at 1.50 mM with S9 (likely poor solubility) (PMID 24316212). Pooled clinical safety data (n = 487) showed mild gastrointestinal adverse events in 12.4% (nausea 7.1%, abdominal discomfort 5.3%) and no severe events over 12 months (PMID 41286474); TACTIC recorded fewer total adverse events versus placebo (130 vs 185, p = 0.002; PMID 37086366). Long-term (>12 months) human carcinogenicity remains unstudied; theoretical tumor-promotion risk warrants avoidance in active malignancy.",
  "human_evidence_fr": "Les ECR portent surtout sur des biomarqueurs de substitution. Dans TACTIC (indépendant, n = 90 post-infarctus > 65 ans, 16 mg/j, 12 mois), le critère principal (CD8+ TEMRA) est nul ; les critères secondaires montrent +285 lymphocytes/μL (p < 0,004) et une hsCRP réduite de 62 % (1,1 vs 2,9 mg/L) (PMID 37086366). Salvador 2016 (n = 117, financé par T.A. Sciences) trouve +530 ± 180 pb à 250 U vs -290 ± 100 pb sous placebo (p = 0,005), mais 1 000 U est non significatif (PMID 26950204). Des pilotes notent un gain HDL-C/TNF-α (n = 40 ; PMID 29546832) et +0,97 dB maculaire (n = 38 ; PMID 26869760). Su 2025 (8 ECR, n = 750) confirme SMD = 0,47 sur les télomères (industriel 0,63 vs 0,40), mais aucun gain sur la fragilité (p = 0,15) ni CRP/IL-6 (p = 0,07) (PMID 41286474).",
  "human_evidence_en": "Double-blind RCTs largely assess surrogate endpoints rather than hard clinical outcomes. In the independent TACTIC trial (n = 90 post-MI patients >65 y, 16 mg/day, 12 months), the primary endpoint (CD8+ TEMRA proportion) was null; secondary endpoints showed +285 lymphocytes/μL (p < 0.004) and 62% lower hsCRP (1.1 vs 2.9 mg/L) (PMID 37086366). Salvador 2016 (n = 117, T.A. Sciences-funded) reported +530 ± 180 bp telomere length at 250 U vs -290 ± 100 bp placebo (p = 0.005), yet 1,000 U was non-significant (PMID 26950204). Small pilots noted higher HDL-C/lower TNF-α (n = 40; PMID 29546832) and +0.97 dB macular sensitivity (n = 38; PMID 26869760). Su 2025 (8 RCTs, n = 750) showed telomere SMD 0.47 (industry-funded 0.63 vs 0.40) but null frailty (p = 0.15) and CRP/IL-6 (p = 0.07) (PMID 41286474).",
  "pk_liver_fr": "Chez le rat, la biodisponibilité orale est d'environ 25,7 % (10 mg/kg), avec cycle entéro-hépatique probable, métabolisme de phase I extensif et excrétion biliaire/fécale et rénale (PMID 27412909). Aucune étude humaine définitive de biodisponibilité absolue n'est publiée ; le premier passage hépatique limite fortement l'exposition systémique. Sur le plan hépatique, NCBI LiverTox pour Astragalus (NBK548582) ne rapporte pas d'atteinte hépatique aiguë cliniquement apparente typique, et les ECR à 12 mois n'identifient pas d'hépatotoxicité franche. Toutefois, une étude 2026 sur microsomes humains montre une inhibition de CYP3A4 (IC50 = 13,40 μM ; non compétitive Ki = 6,61 μM ; temps-dépendante KI = 3,54 μM, Kinact = 0,028/min), CYP2E1 (Ki = 7,56 μM) et CYP2C19 (Ki = 8,91 μM), suggérant des interactions médicamenteuses potentielles (PMID 42107731).",
  "pk_liver_en": "In rats, oral bioavailability is ~25.7% (10 mg/kg), with suspected enterohepatic recirculation, extensive phase I metabolism, and biliary/fecal plus renal elimination (PMID 27412909). Definitive human absolute bioavailability trials are absent; hepatic first-pass metabolism substantially limits systemic exposure. For hepatotoxicity, NCBI LiverTox for Astragalus (NBK548582) reports no typical clinically apparent acute liver injury, and 12-month TA-65 RCTs showed no overt hepatotoxicity. However, a 2026 human liver microsome study showed inhibition of CYP3A4 (IC50 = 13.40 μM; non-competitive Ki = 6.61 μM; time-dependent KI = 3.54 μM, Kinact = 0.028/min), CYP2E1 (Ki = 7.56 μM), and CYP2C19 (Ki = 8.91 μM), flagging potential herb-drug interactions with sensitive substrates (PMID 42107731).",
  "pmids": [
    "41286474",
    "37086366",
    "26950204",
    "29546832",
    "26869760",
    "24316212",
    "27412909",
    "42107731"
  ],
  "refs": [
    {
      "label": "Su et al. 2025 — Meta-analysis (Cell Biol Toxicol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41286474/"
    },
    {
      "label": "Bawamia et al. 2023 — TACTIC RCT (GeroScience)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37086366/"
    },
    {
      "label": "Salvador et al. 2016 — Telomere RCT (Rejuvenation Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26950204/"
    },
    {
      "label": "Szabo et al. 2014 — Subchronic Toxicity & Genotoxicity",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24316212/"
    },
    {
      "label": "Luo et al. 2026 — CYP450 Inhibition (Arch Biochem Biophys)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42107731/"
    },
    {
      "label": "NCBI LiverTox — Astragalus (NBK548582)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548582/"
    }
  ]
}
```