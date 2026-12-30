<!-- task_key=supplement_evidence_audit:se_methyl_l_selenocysteine | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Se-Methyl-L-Selenocysteine (MSC)

**Verdict:** `TIER_3` (Insufficient Clinical Evidence) | **Category:** `cells`
**EU Status:** Not authorized in Directive 2002/46/EC Annex II (EFSA 2009); OTC in the US.

## 1. Executive Appraisal
Se-methyl-L-selenocysteine (MSC / MeSeCys; MW 182.09 g/mol, ~43.4% elemental Se) is a selenoamino acid found in *Allium* and *Brassica* plants. Unlike L-selenomethionine (SeMet), it avoids non-specific incorporation into methionine sites of proteins and acts as a prodrug for methylselenol (CH3SeH). However, **human evidence ends at small Phase I PK/PD trials**. Zero RCTs test MSC for aging, mortality, cognition, cardiometabolic outcomes, or cancer prevention.

It merits **TIER_3** rather than TIER_2 because controlled human dosing yielded minimal or null pharmacodynamic shifts. It is **not** TIER_4 because short-term Phase I trials (8–12 weeks) reported good tolerability without significant toxicity or genotoxicity, though chronic excess risks selenosis above official upper limits.

## 2. Human Clinical Evidence
- **Marshall et al., 2011 (PMID 21846796, *Cancer Prev Res*):** Phase I single-dose escalating PK study (placebo, 400, 800, 1,200 µg elemental Se) in healthy men. Tmax was 3–5 h; mean Cmax rose nonlinearly (22.8 ng/mL at 400 µg, 30.75 at 800 µg, 63.2 at 1,200 µg), suggesting saturation of metabolism or excretion at high doses.
- **Marshall et al., 2017 (PMID 28412747, *Oncotarget*):** Double-blind Phase I RCT (n = 29 selenium-replete men, 84 days) comparing MSC and SeMet. No toxicity occurred; SeMet raised blood Se more than MSC, and neither moved SEPP1 or GPx meaningfully.
- **Evans et al., 2019 (PMID 30187284, *Biol Trace Elem Res*) & 2020 (PMID 31838377, *J Trace Elem Med Biol*):** Double-blind Phase I RCT (n = 24 cancer patients; ACTRN12613000118707) comparing sodium selenite, MSC, and SeMet at 400 µg elemental Se/day for 8 weeks. All arms were well tolerated and non-genotoxic (minor lymphocyte dips). PD markers showed **no sustained changes** in plasma VEGF-α, ER stress proteins, or PBMC total glutathione; plasma Se stayed below the preclinical >= 5 µM threshold.
- **Del Castillo Busto et al., 2024 (PMID 38286852, *Anal Bioanal Chem*):** HPLC-ICP-MS speciation in cancer patients (400 µg/day × 28 days) showed median plasma Se rose from 89.6 to 126.4 µg/kg (SeMet: 190.4 µg/kg). MSC preferentially supplied the regulated SELENOP pool (p = 5.8×10⁻⁴) and selenosugar-1, whereas ~45% of SeMet's SELENOP fraction gain reflected non-specific incorporation.
- **Indirect Benchmark — SELECT (PMID 19066370, *JAMA* 2009):** Tested pure **L-selenomethionine** (200 µg/day, n = 35,533 men, 5.46 yr median), **not MSC**. No prostate cancer protection occurred (HR 1.04, 99% CI 0.87–1.24), with a nonsignificant type 2 diabetes signal (RR 1.07, 99% CI 0.94–1.22).

## 3. Bioavailability & Hepatic First-Pass Metabolism
Oral MSC is absorbed rapidly (Tmax 3–5 h) with markedly lower total plasma Se AUC than SeMet (Marshall 2017; Evans 2019). Activation to methylselenol, pyruvate, and ammonia requires cytosolic pyridoxal 5'-phosphate-dependent β-lyase enzymes. In human versus rat cytosols, **Rooseboom et al., 2002 (PMID 12204580, *Chem Biol Interact*)** found human **hepatic** β-lyase activity toward selenocysteine Se-conjugates is **2–5× higher than human renal activity** (the inverse of rats, where liver is 4–25× lower than kidney), underscoring major hepatic first-pass activation and poor rodent-to-human extrapolation.

## 4. Upper Limits, LiverTox Safety & Drug Interactions
- **EFSA 2023 UL (PMID 36698500, *EFSA J* 21(1):e07704):** Lowered total adult selenium UL from 300 to **255 µg/day** (including pregnant/lactating women), based on alopecia (SELECT LOAEL 330 µg/day, UF 1.3).
- **NIH ODS UL:** **400 µg/day** total selenium in adults; chronic excess causes selenosis (alopecia, brittle nails, garlic breath, metallic taste, rash, fatigue, neuropathy).
- **EFSA 2009 (doi:10.2903/j.efsa.2009.1067):** ANS Panel concluded data were inadequate to establish safety and bioavailability; MSC is not authorized in EU Directive 2002/46/EC Annex II.
- **LiverTox (NBK547852):** Essential trace elements overview classifies selenium at usual doses as unlikely to cause clinically apparent liver injury (score E).
- **Interactions (NIH ODS):** Cisplatin can reduce selenium levels; antioxidant mixes containing selenium blunted HDL2 rises on simvastatin + niacin; exercise caution with warfarin (especially if co-formulated with vitamin E) and chemotherapy.

## 5. Practical Takeaway
In selenium-replete adults, routine OTC MSC supplementation lacks clinical aging efficacy and narrows safety margin against EFSA's 255 µg/day UL. Documented deficiency should use regulated dietary or authorized selenium sources under medical supervision.

```json
{
  "id": "se_methyl_l_selenocysteine",
  "tier": 3,
  "category": "cells",
  "name_fr": "Se-Méthyl-L-sélénocystéine (MSC)",
  "name_en": "Se-Methyl-L-Selenocysteine (MSC)",
  "subtitle_fr": "Sélénio-acide aminé organique précurseur du méthylsélénol : PK humaine phase I, sans essai d’efficacité clinique ni autorisation UE",
  "subtitle_en": "Organic selenoamino acid prodrug of methylselenol: Phase I human PK only, no clinical efficacy RCTs, not authorized in EU supplements",
  "verdict_fr": "Tier 3 — Preuve clinique insuffisante : tolérance phase I à court terme, aucun essai d’efficacité sur le vieillissement, non autorisé en UE et marge étroite.",
  "verdict_en": "Tier 3 — Insufficient clinical evidence: short-term Phase I tolerability, zero aging/health efficacy RCTs, not EU-authorized, narrow selenium margin.",
  "profile_fr": "La Se-méthyl-L-sélénocystéine (MSC, MeSeCys ; ~43,4 % de sélénium élémentaire, MM 182,09 g/mol) est un acide aminé sélénié présent dans l’ail, l’oignon et le brocoli. Contrairement à la L-sélénométhionine (SeMet), elle évite l’incorporation non spécifique à la place de la méthionine dans les protéines. Elle agit comme prodrogue du méthylsélénol (CH3SeH), étudié en préclinique pour ses effets redox cellulaires. En longévité OTC, aucune supériorité clinique humaine n’est démontrée.",
  "profile_en": "Se-methyl-L-selenocysteine (MSC, MeSeCys; ~43.4% elemental selenium, MW 182.09 g/mol) is a natural selenoamino acid in garlic, onion, and broccoli. Unlike L-selenomethionine (SeMet), it avoids non-specific incorporation into methionine sites of tissue proteins. It acts as a prodrug for methylselenol (CH3SeH), studied preclinically for cellular redox modulation and chemoprevention. In OTC longevity use, no human clinical superiority over standard selenium forms is proven.",
  "dose_form_fr": "En phase I humaine, la MSC orale a été testée en dose unique à 400, 800 et 1 200 µg Se (Marshall 2011), puis en prises répétées : 400 µg Se/jour pendant 8 semaines (Evans 2019) et suivi sur 84 jours (Marshall 2017). Le sélénium élémentaire représente ~43,4 % de la masse (100 µg Se ≈ 230 µg MSC). Aucune dose anti-âge n’est établie ; l’apport total doit rester sous l’UL EFSA (255 µg Se/jour adulte, 2023 ; NIH : 400 µg/jour). Non autorisée à l’annexe II de la directive UE 2002/46/CE.",
  "dose_form_en": "Phase I human trials tested oral MSC as single doses of 400, 800, and 1,200 µg elemental Se (Marshall 2011), and repeated dosing at 400 µg Se/day for 8 weeks (Evans 2019) plus an 84-day trial (Marshall 2017). Elemental Se equals ~43.4% of MSC mass (100 µg Se ≈ 230 µg MSC). No optimal longevity dose is established; total Se intake should stay below EFSA’s 2023 adult UL (255 µg/day; NIH ODS: 400 µg/day). Not authorized in EU Directive 2002/46/EC Annex II.",
  "safety_fr": "À court terme (8–12 semaines, n=24–29), les phases I rapportent une bonne tolérance sans génotoxicité (baisses lymphocytaires mineures). Le risque majeur est la sélénose chronique : alopécie (critère EFSA 2023, LOAEL 330 µg/j dans SELECT, FU 1,3 → UL 255 µg/j), ongles cassants, haleine alliacée, goût métallique et neuropathie. LiverTox (NBK547852) juge l’hépatotoxicité clinique improbable aux doses usuelles (score E). Interactions : le cisplatine baisse la sélénémie ; un mélange antioxydant avec Se atténue la hausse de HDL2 sous simvastatine + niacine ; prudence sous warfarine (si vitamine E associée) et chimiothérapie. Avis EFSA 2009 : données d’innocuité insuffisantes.",
  "safety_en": "Short-term Phase I trials (8–12 wk, n=24–29) showed good tolerability and negligible genotoxicity (minor lymphocyte dips). Primary chronic risk is selenosis: alopecia (EFSA 2023 endpoint, SELECT LOAEL 330 µg/day, UF 1.3 → UL 255 µg/day), brittle nails, garlic breath, metallic taste, and neuropathy. NIH LiverTox (NBK547852) rates clinically apparent liver injury unlikely at usual doses (score E). Interactions: cisplatin may lower Se status; antioxidant mixes with Se blunted HDL2 rises on simvastatin + niacin; caution with warfarin (if paired with vitamin E) and chemotherapy. EFSA ANS (2009) judged safety data inadequate for EU approval.",
  "human_evidence_fr": "Les preuves humaines se limitent à de petits essais phase I PK/PD, sans aucun ECR sur la longévité, la mortalité, la cognition ou la prévention du cancer. Marshall 2011 a décrit la PK en dose unique (400–1 200 µg). Marshall 2017 (ECR n=29 hommes réplétés en Se, 84 j) n’a montré qu’un effet minimal sur SEPP1 et GPx. Evans 2019/2020 (ECR n=24 patients avec cancer, 400 µg Se/j × 8 sem) n’a observé aucun changement durable de VEGF-α, du stress du RE ni du glutathion intracellulaire (taux plasmatiques < 5 µM). En contexte, SELECT (n=35 533, SeMet 200 µg/j, non MSC) fut négatif sur le cancer prostatique (HR 1,04 ; IC 99 % 0,87–1,24) avec un signal non significatif de DT2 (RR 1,07).",
  "human_evidence_en": "Human evidence is confined to small Phase I PK/PD trials, with zero RCTs on longevity, mortality, cognition, or cancer prevention. Marshall 2011 profiled single-dose PK (400–1,200 µg). Marshall 2017 (double-blind RCT, n=29 Se-replete men, 84 days) found minimal impact on SEPP1 or GPx. Evans 2019/2020 (double-blind RCT, n=24 cancer patients, 400 µg Se/day × 8 wk) showed no sustained changes in VEGF-α, ER stress markers, or PBMC total glutathione, staying below the preclinical ≥5 µM threshold. Contextually, SELECT (n=35,533; L-selenomethionine 200 µg/day, not MSC) showed null prostate cancer prevention (HR 1.04, 99% CI 0.87–1.24) and a nonsignificant T2DM signal (RR 1.07).",
  "pk_liver_fr": "La MSC orale atteint un Tmax de 3–5 h avec un Cmax non linéaire (22,8 ng/mL à 400 µg ; 30,75 à 800 µg ; 63,2 à 1 200 µg ; Marshall 2011), évoquant une saturation métabolique ou d’excrétion à haute dose. Son ASC plasmatique de sélénium total reste nettement inférieure à celle de la SeMet (Marshall 2017 ; Evans 2019). En spéciation HPLC-ICP-MS (Del Castillo Busto 2024, 400 µg/j × 28 j), la MSC alimente surtout le pool régulé (SELENOP, p = 5,8×10⁻⁴) et le sélénosucre-1, alors que ~45 % du gain en SELENOP sous SeMet est non spécifique. In vitro (Rooseboom 2002), la β-lyase hépatique humaine est 2–5× plus active que la rénale (inverse du rat).",
  "pk_liver_en": "Oral MSC reaches Tmax in 3–5 h with nonlinear Cmax rises (22.8 ng/mL at 400 µg; 30.75 at 800 µg; 63.2 at 1,200 µg; Marshall 2011), suggesting possible saturation of metabolism or excretion. Total plasma Se AUC is markedly lower than with SeMet (Marshall 2017; Evans 2019). HPLC-ICP-MS speciation (Del Castillo Busto 2024; 400 µg/day × 28 days) indicates MSC mainly feeds the regulated pool (SELENOP, p = 5.8×10⁻⁴) and selenosugar-1, whereas ~45% of SeMet’s SELENOP fraction gain is non-specific. In human cytosols (Rooseboom 2002), hepatic β-lyase activity is 2–5× higher than renal (opposite of rats), indicating key hepatic first-pass cleavage.",
  "pmids": [
    "21846796",
    "28412747",
    "30187284",
    "31838377",
    "38286852",
    "12204580",
    "36698500",
    "19066370"
  ],
  "refs": [
    {
      "label": "Marshall et al. 2011 — MSC single-dose PK (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21846796/"
    },
    {
      "label": "Marshall et al. 2017 — SeMet vs MSC 84-day RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28412747/"
    },
    {
      "label": "Evans et al. 2020 — Phase I PD comparison (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31838377/"
    },
    {
      "label": "EFSA NDA Panel 2023 — Selenium UL 255 µg/day (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36698500/"
    },
    {
      "label": "EFSA ANS Panel 2009 — Se-methyl-L-selenocysteine Opinion",
      "url": "https://doi.org/10.2903/j.efsa.2009.1067"
    },
    {
      "label": "NIH ODS — Selenium Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/Selenium-HealthProfessional/"
    }
  ]
}
```