<!-- task_key=supplement_evidence_audit:heat_treated_lactiplantibacillus_plantarum_oll2712 | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Evidence Verdict: TIER 2 (Moderate, Single-Sponsor Human Evidence)

Heat-treated *Lactiplantibacillus plantarum* OLL2712 (formerly *Lactobacillus plantarum* OLL2712) is a **postbiotic** (inanimate microbial preparation) developed by Meiji Co., Ltd. for high anti-inflammatory IL-10 induction. Across **four randomized, double-blind, placebo-controlled Japanese trials** (378 randomized in three metabolic trials plus 78 completers in one memory trial; all 12 weeks at `>5 × 10^9` cells/day) and a 2025 toxicology assessment, it demonstrates consistent, modest biomarker improvements and a clean safety profile. It falls short of Tier 1 because **all trials are Meiji-affiliated and Japanese-only**, **no independent replication or meta-analysis exists**, effect sizes are small, and **no hard clinical or longevity endpoints** (diabetes incidence, CVD, mortality) have been tested.

## Human Clinical Evidence

| Trial (PMID) | Population & Design | Dose / Matrix (12 wk) | Key Outcome vs Placebo | Key Limitation |
| :--- | :--- | :--- | :--- | :--- |
| **38454743** (2024, *Diabetes Obes Metab*) | Prediabetes (HbA1c 5.6%–6.4%, 20–64 y), n=148 RCT + 8-wk follow-up | `>5 × 10^9` cells/d in yogurt vs conventional yogurt | HbA1c lower at wk 12 (`p=0.014`) and wk 16 (`p=0.006`); lost by wk 20 | Transient post-cessation; Meiji authors; yogurt matrix |
| **32023901** (2020, *Nutrients*) | Prediabetes (20–64 y), n=130 RCT (`UMIN000032837`) | `>5 × 10^9` cells/d in 112 g yogurt | HbA1c `−0.12±0.14%` vs `−0.07±0.14%` (`p=0.047`); blunted HOMA-IR rise | Small Δ (`−0.05%`); unadjusted trend `p=0.093`; Meiji COI |
| **33718754** (2021, *Curr Dev Nutr*) | Overweight (BMI 25–<30, 20–64 y), n=100 RCT (`UMIN000027709`) | `>5 × 10^9` cells/d in 112 g yogurt | CT abdominal fat diff `8.5 cm²` (95% CI `0.3–16.6`, `p=0.040`); FPG `3.2 mg/dL` (`p=0.021`); lower IL-6 trend | Wide CI near zero; single-center; Meiji yogurt |
| **36296983** (2022, *Nutrients*) | Older adults >65 y with memory decline, n=78 completers (`UMIN000046179`) | `>5 × 10^9` cells/d in 1 g powder stick vs dextrin | Cognitrax composite (`p=0.044`) & visual memory (`p=0.021`) improved; lower *Lachnoclostridium*, *Monoglobus*, *Oscillibacter* | Post-BDHQ diet adjustment; completers only; 2 Meiji authors |
| **30502681** (2019, *Nutrition*) | Prediabetes pilot (35–65 y), n=30 single-arm | `~1 × 10^10` cells/d dairy drink | Lower FPG, glycoalbumin, MCP-1, IL-6 vs baseline | Open-label, uncontrolled |

*Critical appraisal:* Placebo yogurt lowered HbA1c in both prediabetes trials, indicating partial dairy-matrix confounding. Culture-condition studies show exponential-phase cells elicit much stronger IL-10 induction than stationary-phase cells, raising standardization concerns across non-Meiji commercial extracts.

## Oral Bioavailability, Gut Mechanism & First-Pass Metabolism

Because OLL2712 is **heat-inactivated**, it does not colonize the gut or produce classic plasma drug pharmacokinetics (`Cmax`/`AUC`). It acts **locally on the intestinal mucosa**: in HFD mice, oral cells reduced ileal permeability by preserving ZO-1 and occludin (`36911680`), while human intestinal models show **MYD88-dependent autophagy** and increased mucin secretion (`37375559`). Engagement of intestinal dendritic-cell innate receptors (TLR2/Mincle) induces **IL-10**. Hepatic exposure is **indirect via the gut–liver axis** (lower translocation of proinflammatory microbial products rather than CYP450 hepatic first-pass clearance). Unabsorbed cellular debris is degraded and fecally excreted.

## Regulatory Limits, LiverTox & Safety Assessment

- **Toxicology & NOAEL (`39662997`, 2025, *J Appl Toxicol*)**: Negative *in vitro* chromosomal aberration (up to `8.0 × 10^9` cells/mL) and *in vivo* mouse micronucleus assay (`6.4 × 10^12` cells/kg). Acute oral dose safe at `5 × 10^11` cells/kg. **13-week rat NOAEL = `5 × 10^11` cells/kg bw/day** (highest dose tested; ~6,000–7,000× unadjusted adult dose for 60–70 kg at `5 × 10^9` cells/day, ~1,000× allometrically scaled).
- **Clinical Adverse Events**: Zero serious adverse events in 12-week RCTs; 21 nonserious AEs (`32023901`) and 29 (`33718754`), no difference vs placebo on diaries or blood biochemistry.
- **EFSA / NIH Limits**: Neither EFSA nor NIH ODS sets a Tolerable Upper Intake Level (UL). *Lactiplantibacillus plantarum* holds **EFSA QPS** species status (AMR-qualified), while heat-treated preparations in the EU must still verify **Novel Food** status (`EU 2015/2283`). No dedicated FDA GRAS notice specifically for OLL2712 was identified.
- **LiverTox & Interactions**: No dedicated NIDDK **LiverTox** monograph or DILI signal exists. No CYP450 interactions are known, and non-viability eliminates live-probiotic bacteremia risk. Caution applies with concurrent **antidiabetic agents** (additive modest glycemic effects), severe **immunosuppression**, **milk allergy** (yogurt formats), and **pregnancy/lactation** (unstudied).

```json
{
  "id": "heat_treated_lactiplantibacillus_plantarum_oll27",
  "tier": 2,
  "category": "inflammation",
  "name_fr": "Lactiplantibacillus plantarum OLL2712 (inactivé à la chaleur)",
  "name_en": "Heat-Treated Lactiplantibacillus plantarum OLL2712",
  "subtitle_fr": "Postbiotique issu de Meiji ciblant l'IL-10, la barrière intestinale et l'inflammation métabolique ; 4 ECR japonais de 12 semaines.",
  "subtitle_en": "Meiji-developed postbiotic targeting IL-10, gut barrier integrity, and metabolic inflammation across 4 Japanese 12-week RCTs.",
  "verdict_fr": "Preuves humaines modérées mais limitées par un seul promoteur : 4 ECR japonais en double aveugle (12 semaines, >=5×10^9 cellules/j) montrent des baisses modestes d'HbA1c, de graisse abdominale et des gains de mémoire, avec un profil toxicologique rassurant (NOAEL rat 5×10^11 cellules/kg/j). Aucune réplication indépendante ni méta-analyse.",
  "verdict_en": "Moderate but single-sponsor human evidence: four 12-week double-blind Japanese RCTs (>=5×10^9 cells/day) show modest reductions in HbA1c and abdominal fat plus memory-score gains, backed by a benign toxicology package (rat NOAEL 5×10^11 cells/kg/day). No independent Western replication, meta-analysis, or hard clinical endpoints exist.",
  "profile_fr": "Postbiotique (bactérie lactique inactivée à la chaleur, ex-Lactobacillus plantarum OLL2712) sélectionné par Meiji Co., Ltd. pour sa forte induction d'interleukine-10 (IL-10) anti-inflammatoire. Chez l'animal et in vitro, il active TLR2/Mincle, stimule l'autophagie épithéliale via MYD88 et préserve les jonctions serrées (ZO-1, occludine), réduisant la perméabilité iléale et l'inflammation de bas grade liée à l'âge et au surpoids. L'activité immunologique dépend fortement de la phase de culture (exponentielle > stationnaire).",
  "profile_en": "A postbiotic (heat-inactivated lactic acid bacterium, formerly Lactobacillus plantarum OLL2712) selected by Meiji Co., Ltd. for strong anti-inflammatory interleukin-10 (IL-10) induction. Preclinically, it engages TLR2/Mincle, induces epithelial autophagy via MYD88, and preserves tight junctions (ZO-1, occludin), reducing ileal permeability and low-grade metabolic inflammation. Immunomodulatory potency depends heavily on culture conditions (exponential phase outperforming stationary phase).",
  "dose_form_fr": "La dose clinique standardisée dans les 4 ECR de 12 semaines est >5×10^9 cellules inactivées à la chaleur/jour, délivrées dans 112 g de yaourt (3 essais métaboliques) ou un stick de poudre de 1 g (essai mémoire). Un essai pilote ouvert a testé ~1×10^10 cellules/j. Forme inactivée (postbiotique) : stable à température ambiante en poudre, sans besoin de viabilité (UFC). Vérifier la souche exacte OLL2712 ; la phase de culture influe sur l'efficacité.",
  "dose_form_en": "The standardized dose across all four 12-week RCTs is >5×10^9 heat-treated cells/day, delivered in 112 g yogurt (3 metabolic trials) or a 1 g powder stick (memory trial). An open-label pilot used ~1×10^10 cells/day. Because it is inanimate (postbiotic), room-temperature powder is viable-count (CFU) independent. Confirm exact strain identity (OLL2712), as industrial culture phase substantially alters anti-inflammatory potency.",
  "safety_fr": "Aucun événement indésirable grave dans les ECR de 12 semaines (21 et 29 effets non graves dans les essais de 2020 et 2021, sans écart vs placebo). Étude toxicologique 2025 : zéro génotoxicité et NOAEL à 13 semaines chez le rat de 5×10^11 cellules/kg/j (plus forte dose testée, ~6 000–7 000× la dose adulte typique par kg). Aucune limite supérieure (UL) EFSA ou NIH, ni monographie LiverTox (aucun signal DILI). Risque infectieux écarté car souche non viable. Prudence théorique avec antidiabétiques (surveillance glycémique), immunosuppression sévère, allergie laitière (si yaourt) et grossesse (non étudiée). L'espèce détient le statut QPS EFSA.",
  "safety_en": "No serious adverse events occurred in the 12-week RCTs (21 and 29 nonserious AEs in the 2020 and 2021 trials, no difference vs placebo). A 2025 GLP-style tox panel found no genotoxicity and a 13-week rat NOAEL of 5×10^11 cells/kg/day (highest dose tested, ~6,000–7,000× typical adult bw dose). Neither EFSA nor NIH sets a tolerable upper limit (UL), and no LiverTox DILI monograph exists. Non-viability avoids live-probiotic bacteremia risk. Theoretical cautions: additive glucose lowering with antidiabetics, severe immunosuppression, dairy allergy (yogurt matrix), and pregnancy (unstudied). The species holds EFSA QPS status.",
  "human_evidence_fr": "Quatre ECR japonais en double aveugle (12 sem., >5×10^9 cellules/j), tous co-signés par Meiji : 1) Prédiabète 2024 (n=148) : baisse significative de l'HbA1c vs yaourt placebo à S12 (p=0,014) et S16 (p=0,006), effacée à S20 après arrêt ; 2) Prédiabète 2020 (n=130) : ΔHbA1c −0,12 ± 0,14 % vs −0,07 ± 0,14 % (p=0,047 ; tendance non ajustée p=0,093) et prévention de la hausse d'HOMA-IR ; 3) Surpoids 2021 (n=100) : écart de graisse abdominale CT de 8,5 cm² (IC 95 % 0,3–16,6 ; p=0,040), glycémie à jeun 3,2 mg/dL (p=0,021) et IL-6 réduit ; 4) Mémoire >65 ans 2022 (n=78 compléteurs, poudre) : scores Cognitrax composite (p=0,044) et visuel (p=0,021) améliorés après ajustement alimentaire. Effets modestes, réplication indépendante absente.",
  "human_evidence_en": "Four double-blind Japanese RCTs (12 wk, >5×10^9 cells/day), all Meiji-affiliated: (1) Prediabetes 2024 (n=148): greater HbA1c drop vs placebo yogurt at wk 12 (p=0.014) and wk 16 (p=0.006), lost by wk 20 post-cessation; (2) Prediabetes 2020 (n=130): HbA1c change −0.12±0.14% vs −0.07±0.14% (p=0.047; unadjusted trend p=0.093) and blunted HOMA-IR rise; (3) Overweight 2021 (n=100): CT abdominal fat area diff 8.5 cm² (95% CI 0.3–16.6; p=0.040), FPG 3.2 mg/dL (p=0.021), and lower IL-6 trend; (4) Memory >65 y 2022 (n=78 completers, powder): composite (p=0.044) and visual memory (p=0.021) improved after dietary adjustment. Effect sizes are modest; no independent or multi-ethnic replication exists.",
  "pk_liver_fr": "Souche tuée par la chaleur : aucune colonisation ni biodisponibilité plasmatique classique (pas de Cmax/AUC). Les cellules résistent au transit pour agir localement sur la muqueuse iléale, les plaques de Peyer et les cellules dendritiques mésentériques (TLR2/Mincle → IL-10, autophagie MYD88, ZO-1/occludine). Pas de métabolisme hépatique de premier passage par CYP450 ni d'interaction enzymatique connue. L'axe intestin-foie est indirect : moins de perméabilité limite le passage portal d'endotoxines (LPS). Les débris cellulaires sont dégradés et éliminés dans les selles. Aucun signal d'hépatotoxicité clinique ni préclinique (bilan sanguin et histologie normaux chez le rat).",
  "pk_liver_en": "Heat-killed cells do not colonize and have no classic systemic plasma bioavailability (no Cmax/AUC). Intact inactivated cells act locally across the ileal mucosa, Peyer's patches, and mesenteric lymph node dendritic cells (TLR2/Mincle → IL-10, MYD88 autophagy, ZO-1/occludin). There is no CYP450 hepatic first-pass clearance or known enzyme-mediated drug interaction. Gut-liver impact is indirect: tighter barrier integrity reduces portal translocation of proinflammatory microbial products (e.g., LPS). Residual debris is degraded and fecally excreted. No clinical or rat subchronic hepatotoxicity signal (normal liver labs and histopathology).",
  "pmids": [
    "38454743",
    "32023901",
    "33718754",
    "36296983",
    "30502681",
    "39662997",
    "36911680",
    "37375559"
  ],
  "refs": [
    {
      "label": "Toshimitsu et al. (2024) — Prediabetes RCT (n=148, Diabetes Obes Metab)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38454743/"
    },
    {
      "label": "Toshimitsu et al. (2020) — Prediabetes RCT (n=130, Nutrients)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32023901/"
    },
    {
      "label": "Toshimitsu et al. (2021) — Abdominal Fat RCT (n=100, Curr Dev Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33718754/"
    },
    {
      "label": "Sakurai et al. (2022) — Memory RCT in Older Adults (n=78, Nutrients)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36296983/"
    },
    {
      "label": "Parente et al. (2025) — Toxicological Safety & NOAEL (J Appl Toxicol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39662997/"
    },
    {
      "label": "Wang et al. (2023) — Ileal Barrier & Inflammation (Front Immunol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36911680/"
    }
  ]
}
```