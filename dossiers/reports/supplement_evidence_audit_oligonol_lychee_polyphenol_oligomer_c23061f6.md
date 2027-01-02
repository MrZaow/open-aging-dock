<!-- task_key=supplement_evidence_audit:oligonol_lychee_polyphenol_oligomer | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit — Oligonol (Lychee Polyphenol Oligomer)

**Verdict: `TIER_3` (tier: 3) — Category: `cells`**

## 1. Identity & Formulation
Oligonol® (Amino Up Co., Ltd., Japan) is a patented low-molecular-weight polyphenol extract from ~85% lychee fruit (*Litchi chinensis*) and ~15% green tea leaves (*Camellia sinensis*). Oligomerization breaks large proanthocyanidin polymers into flavanol monomers and dimers (40 mg per 200 mg dose; PMID 40887285).

## 2. Human Clinical Evidence
A live PubMed query returned 14 randomized/placebo/clinical records; ~11 genuinely evaluate Oligonol in humans (excluding aroma candies and rat prostatitis, e.g., PMID 26023344, PMID 37599088).

- **Visceral fat (PMID 40887285, 2025):** Double-blind RCT in overweight Japanese adults (BMI 25 to <30; n=63 analyzed), 200 mg/d for 12 wk. Reduced CT visceral fat area vs placebo with no clinically relevant adverse events. **Caveat:** Amino Up-authored; abstract omits cm² effect size, CI, and p-value.
- **Muscle health (PMID 35985196, 2022):** Independent Taiwanese double-blind RCT (n=103 analyzed, mean age 64.0 ± 8.2 y, ~2/3 female), 200 mg/d vs dextrin for 12 wk; no COI declared. Men improved 6-m walk speed, 6-min walk distance, and grip strength, and preserved mid-thigh muscle area % vs placebo decline (p=0.03, 95% CI 0.002–0.05). Women showed within-group hip reduction (p=0.009) and 6-m walk gain (p=0.001) without clear between-group muscle mass benefit.
- **NAFLD (PMID 36074799 & 35889878, 2022):** Overlapping Chulalongkorn University (Bangkok) papers share investigators (Chayanupatkul, Chutaputti, Tangkijvanich) and criteria (MRI-PDFF ≥11%, 24 wk). PMID 36074799 (n=40) **missed its primary endpoint**: ≥30% MRI-PDFF drop in 20% vs 15% placebo (p=0.50), with null secondary labs. PMID 35889878 (n=38) reports within-group steatosis drops and gut microbiota shifts (*Akkermansia*, *Faecalibacterium*, *Lachnospira*, *Dialister*), without proving between-group superiority.
- **Metabolic & inflammation pilots:** Overweight/obese Saudi women (n=47 completed, 12 wk, PMID 29853817) had lower triglycerides (p=0.008) and resistin (p=0.045) with attenuated weight gain. Young men (n=19, 100 mg/d × 4 wk, PMID 20607065) had lower cortisol, IL-1β, and IL-6.
- **Heat & exercise:** A 2025 meta-analysis of 124 articles (PMID 39884667) showed lower peak core temperature for Oligonol (n=3 studies, Hedges' g = −0.50, p=0.014), driven by small heat-immersion trials (PMID 23566058, n=17; PMID 25602687, 200 mg/d × 1 wk, which flagged reduced plasma volume and higher osmolality). A 2026 single-blind crossover (n=10, PMID 41750630) showed no performance gain, only lower 30-min lactate (p=0.005) and faster MDA normalization (p=0.007).
- **Preclinical:** Aged SAMP8 mouse models show preserved muscle via AKT/mTOR, mitochondrial quality, and LAT1/BCAT2 (PMID 30793867, Amino Up-funded; PMID 39519101).

## 3. Pharmacokinetics & First-Pass Metabolism
Our PubMed search found **no independent human crossover LC-MS pharmacokinetic trial** detailing parent AUC, Cmax, or half-life. Safety work (PMID 17081671, n=30, 100–200 mg/d × 92 d) asserts good bioavailability without plasma PK figures in the abstract. Like green tea catechins, absorbed flavanols undergo intestinal/hepatic Phase II conjugation (glucuronidation, sulfation, methylation via UGT/SULT/COMT); unabsorbed oligomers undergo colonic fermentation.

## 4. Safety, Regulatory Limits & Interactions
- **Toxicology:** Negative Ames test, benign 13-wk rat dosing up to 1,000 mg/kg/d without nasal lesions (PMID 24326174), LD50 5.0 g/kg plus 6-mo rodent / 92-d human safety (PMID 17081671), and benign acute rat organ labs (PMID 22694591).
- **FDA & EU/EFSA:** US FDA **GRAS 'no questions' letter (GRN 497, June 2014)** for 12–192 mg/serving in foods. No dedicated EFSA/NIH UL or EU health claim. With ~15% green tea extract (~30 mg per 200 mg dose), EGCG remains well below the **EFSA 2018 liver-injury threshold (≥800 mg EGCG/d, PMID 32625874)** and **EU Regulation 2022/2340** (<800 mg/d cap; warnings for pregnancy, lactation, <18 y, and stacking tea extracts).
- **LiverTox & interactions:** No lychee/Oligonol LiverTox monograph; concentrated green tea extracts carry idiosyncratic hepatotoxicity warnings. Monitor INR with **warfarin**, use caution with antiplatelets, avoid fasting catechin stacking, and monitor hydration in heat stress (PMID 25602687).

## 5. Rationale
**`TIER_3`**: Acceptable short-term safety and modest metabolic/muscle/heat signals, offset by small trials, industry authorship on the 2025 visceral fat RCT, a null NAFLD primary endpoint vs placebo, missing independent human PK data, and zero longevity outcomes.

```json
{
  "id": "oligonol_lychee_polyphenol_oligomer",
  "tier": 3,
  "category": "cells",
  "name_fr": "Oligonol (oligomères de litchi)",
  "name_en": "Oligonol (Lychee Polyphenol Oligomer)",
  "subtitle_fr": "Polyphénols de bas poids moléculaire (litchi et thé vert) à preuves humaines modestes et hétérogènes",
  "subtitle_en": "Low-molecular-weight lychee and green tea polyphenols with modest, mixed human evidence",
  "verdict_fr": "Tier 3 — Preuves préliminaires, modestes et hétérogènes. Les essais randomisés chez l'humain restent peu nombreux et de taille limitée : la baisse de graisse viscérale rapportée en 2025 provient d'un essai co-écrit par le fabricant (Amino Up), un essai indépendant dans la stéatose hépatique (NAFLD) échoue sur son critère principal contre placebo, et un essai indépendant chez des seniors suggère un maintien musculaire surtout chez l'homme. Aucun bénéfice prouvé sur la longévité, la mortalité ou la prévention cardiovasculaire. Complément optionnel secondaire.",
  "verdict_en": "Tier 3 — Preliminary, modest, and mixed evidence. Human randomized trials remain few and small: the 2025 visceral fat trial was authored by employees of the manufacturer (Amino Up), an independent NAFLD trial missed its primary endpoint versus placebo, and one independent trial in older adults showed muscle-related gains mainly in men. No clinical evidence supports lifespan extension, reduced mortality, or hard cardiovascular outcomes. At best an optional secondary polyphenol supplement.",
  "profile_fr": "Oligonol® est un extrait breveté développé par Amino Up Co., Ltd. (Japon), issu d'un mélange de fruit de litchi (Litchi chinensis, ~85 %) et de feuilles de thé vert (Camellia sinensis, ~15 %). Son procédé d'oligomérisation fragmente les polymères proanthocyanidines en monomères et oligomères courts de flavanols (200 mg d'Oligonol fournissent 40 mg de monomères et dimères). Mécanismes proposés : activité antioxydante, baisse des médiateurs inflammatoires (PGE2, COX-2, IL-6), stimulation d'eNOS, modulation du microbiote intestinal et signalisation musculaire (AKT/mTOR, qualité mitochondriale) surtout préclinique.",
  "profile_en": "Oligonol® is a patented extract developed by Amino Up Co., Ltd. (Japan) from lychee fruit (Litchi chinensis, ~85%) and green tea leaves (Camellia sinensis, ~15%). An oligomerization process converts large proanthocyanidin polymers into smaller flavanol monomers and short oligomers (200 mg Oligonol supplies 40 mg of monomers and dimers). Proposed mechanisms include antioxidant activity, lower inflammatory mediators (PGE2, COX-2, IL-6), endothelial nitric oxide (eNOS) support, gut microbiota modulation, and muscle signaling (AKT/mTOR, mitochondrial quality) shown mainly preclinically.",
  "dose_form_fr": "Forme standardisée : gélules ou boissons à base d'Oligonol® (extrait breveté litchi/thé vert apportant 20 % de monomères et dimères de flavanols). Doses des essais humains : 100 à 200 mg/jour par voie orale (200 mg/j sur 12–24 semaines pour le métabolisme ou le muscle ; 100 mg/j sur 1–4 semaines pour le stress thermique ou la récupération). La prise au repas est prudente afin de limiter les troubles digestifs et d'éviter l'exposition à jeun aux catéchines de thé vert. La fraction d'extrait de thé vert reste faible (~30 mg par dose de 200 mg).",
  "dose_form_en": "Standardized form: capsules or beverages containing proprietary Oligonol® (lychee/green tea extract supplying 20% flavanol monomers and dimers). Human trial doses range from 100 to 200 mg/day orally (typically 200 mg/day for 12–24 weeks in metabolic or muscle studies, or 100 mg/day for 1–4 weeks in heat-stress or recovery trials). Taking it with food is prudent to reduce GI upset and avoid fasting catechin exposure. Total green tea leaf extract content is low (~30 mg per 200 mg Oligonol serving).",
  "safety_fr": "Bonne tolérance à 100–200 mg/j jusqu'à 24 semaines ; toxicologie rongeur sans lésion d'organe ni nasale jusqu'à 1 000 mg/kg/j sur 13 sem. (PMID 24326174). Statut US FDA GRAS « no questions » (GRN 497, 2014 ; 12–192 mg/portion). Aucune limite supérieure (UL) spécifique EFSA/NIH pour l'Oligonol ni fiche LiverTox dédiée au litchi. Présence de thé vert : le règlement UE 2022/2340 (avis EFSA 2018, PMID 32625874) fixe <800 mg/j d'EGCG avec mises en garde (grossesse, allaitement, <18 ans, cumul d'extraits). Prudence sous warfarine (INR), antiplaquettaires et en cas d'atteinte hépatique ; baisse du volume plasmatique notée en stress thermique.",
  "safety_en": "Well tolerated at 100–200 mg/day up to 24 weeks; 13-week rat toxicology showed no organ or nasal lesions up to 1,000 mg/kg/day (PMID 24326174). US FDA granted a GRAS 'no questions' letter (GRN 497, 2014; 12–192 mg/serving). No dedicated EFSA or NIH tolerable upper intake level (UL) exists for Oligonol, nor a lychee LiverTox monograph. Because it contains green tea extract, EU Regulation 2022/2340 (EFSA 2018, PMID 32625874) caps EGCG below 800 mg/day with warnings for pregnancy, lactation, <18 y, and stacking tea extracts. Use caution with warfarin (INR), antiplatelets, and liver disease; one heat trial noted lower plasma volume.",
  "human_evidence_fr": "Seuls ~11 essais humains PubMed évaluent réellement l'Oligonol. Un ECR japonais 2025 (n=63, 200 mg/j, 12 sem., PMID 40887285) rapporte moins de graisse viscérale au scanner vs placebo, mais est signé par Amino Up sans effet chiffré dans le résumé. Un ECR indépendant taïwanais (n=103, âge moy. 64 ans, 200 mg/j, 12 sem., PMID 35985196) maintient la section musculaire de cuisse vs placebo chez l'homme (p=0,03) et améliore la marche, sans net gain musculaire inter-groupe chez la femme. Dans la NAFLD (n=40, 24 sem., PMID 36074799), échec vs placebo (IRM-PDFF ≥30 % : 20 % vs 15 %, p=0,50) malgré un article thaïlandais connexe (n=38, PMID 35889878) centré sur le microbiote. Chaleur (n=3, g=-0,50, PMID 39884667) et récupération (n=10, PMID 41750630) : très préliminaire.",
  "human_evidence_en": "Only ~11 human PubMed trials genuinely test Oligonol. A 2025 Japanese RCT (n=63, 200 mg/d, 12 wk, PMID 40887285) reported lower CT visceral fat versus placebo, but was Amino Up-authored with no exact effect size in the abstract. An independent Taiwanese RCT (n=103, mean age 64 y, 200 mg/d, 12 wk, PMID 35985196) preserved mid-thigh muscle area versus placebo in men (p=0.03) and improved walk speed/grip, without clear between-group muscle mass gains in women. A Thai NAFLD RCT (n=40, 24 wk, PMID 36074799) missed its primary endpoint versus placebo (≥30% MRI-PDFF drop: 20% vs 15%, p=0.50), though an overlapping report (n=38, PMID 35889878) noted microbiota shifts. Heat-stress (n=3, g=-0.50, PMID 39884667) and recovery (n=10, PMID 41750630) data are preliminary.",
  "pk_liver_fr": "L'oligomérisation vise à améliorer l'absorption intestinale des flavanols face aux polymères natifs lourds. Toutefois, notre recherche PubMed ne retrouve aucun essai pharmacocinétique humain indépendant (AUC, Cmax, demi-vie par LC-MS croisé) ; l'allégation de « haute biodisponibilité » repose surtout sur une étude de tolérance du fabricant (n=30, 92 j) sans chiffres plasmatiques dans le résumé. Comme les catéchines du thé vert, la fraction absorbée subit un fort premier passage entéro-hépatique (glucuronidation, sulfatation, méthylation via UGT/SULT/COMT), tandis que les oligomères non absorbés sont fermentés par le microbiote colique. Avec ~30 mg d'extrait de thé vert par dose de 200 mg, l'EGCG reste très loin du seuil hépatotoxique EFSA (≥800 mg/j).",
  "pk_liver_en": "Oligomerization aims to boost intestinal flavanol uptake over bulky native proanthocyanidin polymers. However, our PubMed search found no independent human crossover LC-MS pharmacokinetic trial reporting parent AUC, Cmax, or half-life; 'high bioavailability' claims rely mainly on manufacturer safety work (n=30, 92 d) lacking plasma PK numbers in the abstract. Like green tea catechins, absorbed flavanols undergo extensive intestinal and hepatic first-pass Phase II conjugation (glucuronidation, sulfation, methylation via UGT/SULT/COMT), while unabsorbed oligomers are fermented by colonic microbiota. With ~30 mg of green tea extract per 200 mg dose, EGCG exposure stays far below the EFSA ≥800 mg/day liver-injury threshold.",
  "pmids": [
    "40887285",
    "35985196",
    "36074799",
    "35889878",
    "39884667",
    "41750630",
    "24326174",
    "32625874"
  ],
  "refs": [
    {
      "label": "FDA GRAS Notice GRN 497 — Amino Up (2014)",
      "url": "https://www.hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=497"
    },
    {
      "label": "Commission Regulation (EU) 2022/2340 (EGCG)",
      "url": "https://eur-lex.europa.eu/eli/reg/2022/2340/oj"
    },
    {
      "label": "EFSA 2018 — Green tea catechins (PMID 32625874)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32625874/"
    },
    {
      "label": "Peng et al. 2022 — Muscle RCT (PMID 35985196)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35985196/"
    },
    {
      "label": "Chayanupatkul et al. 2022 — NAFLD RCT (PMID 36074799)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36074799/"
    },
    {
      "label": "Takanari et al. 2025 — Visceral fat RCT (PMID 40887285)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40887285/"
    }
  ]
}
```