<!-- task_key=supplement_evidence_audit:5_aminolevulinic_acid_phosphate | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## 1. Verdict (`TIER_3`)

**5-Aminolevulinic acid phosphate (5-ALA-P)** merits **TIER_3 (preliminary / mixed human evidence)**. Usually paired with **sodium ferrous citrate (SFC)** to supply ferrous iron for heme synthesis, it shows modest RCT signals but major limitations:
- **No meta-analyses or systematic reviews** for oral OTC aging/metabolic endpoints.
- **Modest positive signals** mainly on postprandial glucose, subjective fatigue/mood, and tiny exercise pilots.
- **Null primary endpoints** in sarcopenia (ALADDIN), COVID-19, vaccine IgG, and prostate radiotherapy.
- **Iron (SFC) confounding** prevents isolating 5-ALA-P's effect in older/fatigued adults.
- **Regional/sponsor concentration & EU status**: Mostly Japan/sponsor-adjacent research; **unauthorized Novel Food in the EU**.

## 2. Human Clinical Evidence

| Study (PMID) | Design / N | Dose (/day) | Outcome |
| :--- | :--- | :--- | :--- |
| Higashikawa 2013 (`23759263`) | DB-RCT, N=212, 12 wk | 5–15 mg ALA-P + 0.6–1.8 mg Fe | FPG -2.32 mg/dL (p=0.029), glycoalbumin -0.22% (p=0.031), 2h-OGTT -14.2 mg/dL (p=0.025). **HbA1c/insulin/HOMA-IR null**. |
| Rodriguez 2012 (`22883608`) | DB-RCT, N=154, 12 wk | 15 or 50 mg 5-ALA | 2h-OGTT improved (p=0.02); **HbA1c borderline (p=0.07)**. Secondary mood analysis (`29862247`). |
| Higashikawa 2020 (`32994490`) | DB-RCT, N=70, 8 wk | 30 mg ALA-P + 34.5 mg SFC | Fatigue VAS (p=0.040), work fatigue (p=0.020), anger-hostility (p=0.045) improved. |
| Tamura 2023 ALADDIN (`37447194`) | DB-RCT, sarcopenia, 12 wk | 50–150 mg ALA + 29–57 mg SFC | **SMI primary endpoint NULL** vs ALA0/SFC29. Grip strength trended up; QOL inconsistent. |
| Ichihara 2021 (`33864830`) | DB crossover, N=15 (>75 y), 7 d | 100 mg ALA + 115 mg SFC | Lactate -13% (p=0.012); fast-walk energy +25% (p=0.032), time +21% (p=0.022). |
| Saga 2024 (`38256062`) | DB crossover, N=14, 4 wk | 25 mg 5-ALA + SFC | HR, lactate, d-ROMs null; BAP/d-ROMs higher at OBLA (p<0.05). |
| Al-Saber 2016 (`27738640`) | Pilot, N=53 T2D (NCT02481141) | Up to 200 mg ALA + 229.42 mg SFC | AE rates, labs, hypoglycemia similar to placebo on oral antidiabetics. |
| Tanaka 2023 (`37653769`) | Phase II RCT, N=50 COVID-19 | 750/435 mg x7 d; 450/261 mg x7 d | **Viral load NULL**. GI AEs 22.7% (decreased appetite, constipation, vomiting); AEs 25.0% vs 6.3%. |
| Miyake 2024 AMBER (`39477418`) | N=50 prostate RT, 6 mo | 200 mg ALA-P + 229.42 mg SFC | **Null** vs 141 controls (urinary frequency, toxicity, oncology). |
| Berenzen 2025 (`40566605`) | Open-label RCT, N=200, 21 d | 150 mg ALA-P + SFC | Safe; **IgG change non-significant**. |

## 3. Oral PK & First-Pass Metabolism

- **Bioavailability & t1/2 (`11961050`)**: Single 100 mg IV vs oral doses (N=6 healthy) showed **~60% oral bioavailability**, **~45 min t1/2** (both routes), and modest PpIX AUC0-inf (0.15 ± 0.11 oral vs 0.20 ± 0.11 µg·h/mL IV, p=0.49).
- **Transport (`19789362`)**: H+-coupled intestinal uptake via **PAT1 (SLC36A1)** and **PepT1 (SLC15A1)**.
- **First-Pass**: ~40% pre-systemic loss reflects enterocyte PpIX synthesis and hepatic clearance into heme. No human PK directly compares **5-ALA-P** to **5-ALA HCl**.

## 4. Safety, LiverTox, Interactions & Limits

- **EFSA / EU**: **Novel Food** (Reg. (EU) 2015/2283, EC consultation 13 Nov 2023, cat. 3(2)(a)(ii)); **unauthorized** on EU Union List, **no EFSA UL/ADI**.
- **FDA / NIH**: **No NIH UL**; not broadly GRAS. **NDIN 1094** (5-ALA-P + SFC) received an FDA response letter (19 Dec 2018). High-dose 5-ALA HCl is prescription-only (*Gleolan*).
- **LiverTox**: No standalone monograph (`NBK547852`). OTC trials (15–200 mg/d) showed no liver injury; *Gleolan* (high-dose Rx) notes transient >=2-grade **ALT (15.8%)** and **GGT (11.6%)** rises (no liver failure) plus 48 h light avoidance.
- **Contraindications & Interactions**: Strictly **contraindicated in acute/chronic porphyrias** and porphyrin hypersensitivity. Caution with **photosensitizing drugs** (tetracyclines, fluoroquinolones, sulfonamides, sulfonylureas, thiazides, phenothiazines, griseofulvin, St. John's wort), hepatic ALA-synthase inducers, and **iron overload** (SFC; oral iron chelates levothyroxine/antibiotics). Preclinical rat subchronic NOAEL ~15 mg/kg/day (non-EFSA validated); >6–12 mo human safety data absent.

## 5. Bottom Line

5-ALA-P + SFC shows plausible mitochondrial heme biology and acceptable short-term OTC tolerability outside porphyria and iron overload, but modest surrogate gains, repeated null primary endpoints, iron confounding, and unauthorized EU Novel Food status keep it in **TIER_3**.

```json
{
  "id": "5_aminolevulinic_acid_phosphate",
  "tier": 3,
  "category": "cells",
  "name_fr": "Phosphate d'acide 5-aminolévulinique (5-ALA)",
  "name_en": "5-Aminolevulinic Acid Phosphate (5-ALA-P)",
  "subtitle_fr": "Précurseur de l'hème associé au fer (SFC) : signaux modestes sur la glycémie et la fatigue, échecs sur les critères primaires et statut Novel Food non autorisé en UE.",
  "subtitle_en": "Heme precursor paired with iron (SFC): modest glucose and fatigue RCT signals, null primary endpoints elsewhere, and unauthorized EU Novel Food status.",
  "verdict_fr": "Niveau 3 — Preuves préliminaires et mixtes. Ce précurseur endogène de l'hème (co-formulé avec du citrate ferreux de sodium, SFC) bénéficie de plusieurs essais randomisés humains suggérant des effets modestes sur la glycémie postprandiale, la fatigue subjective et l'endurance à court terme. Toutefois, l'absence de méta-analyse, les critères primaires négatifs en sarcopénie (ALADDIN), dans la COVID-19, la réponse vaccinale et la radiothérapie prostatique, la confusion liée à l'ajout de fer SFC et une littérature majoritairement nippone ne permettent pas de le recommander pour la longévité générale. Contre-indication absolue en cas de porphyrie et statut Novel Food non autorisé dans l'UE.",
  "verdict_en": "Tier 3 — Preliminary and mixed evidence. This endogenous heme precursor (usually co-formulated with sodium ferrous citrate, SFC) has several human RCTs showing modest improvements in postprandial glucose, subjective fatigue, and short-term aerobic markers. However, the absence of meta-analyses, null primary endpoints in sarcopenia (ALADDIN), COVID-19, vaccine response, and prostate radiotherapy, confounding by co-administered SFC iron, and largely Japan-concentrated research prevent recommending it for general longevity. Strictly contraindicated in porphyria and classified as an unauthorized Novel Food in the EU.",
  "profile_fr": "Acide aminé non protéique endogène, l'acide 5-aminolévulinique (5-ALA) est le premier intermédiaire de la biosynthèse mitochondriale de l'hème, cofacteur des cytochromes de la chaîne respiratoire et de l'hème oxygénase-1 (HO-1). La forme phosphate (5-ALA-P) est stabilisée pour les compléments oraux et presque toujours associée au citrate ferreux de sodium (SFC) afin de fournir le fer requis par la ferrochélatase pour convertir la protoporphyrine IX (PpIX) en hème. Commercialisé au Japon sous le régime FFC pour la glycémie ou la fatigue, il reste nettement distinct des formes pharmaceutiques haute dose (5-ALA HCl) utilisées en diagnostic photodynamique.",
  "profile_en": "An endogenous non-protein amino acid, 5-aminolevulinic acid (5-ALA) is the first committed intermediate in mitochondrial heme biosynthesis, supplying cofactors for respiratory-chain cytochromes and heme oxygenase-1 (HO-1). The phosphate salt (5-ALA-P) stabilizes oral supplements and is almost always paired with sodium ferrous citrate (SFC) to supply ferrous iron for ferrochelatase-mediated conversion of protoporphyrin IX (PpIX) to heme. Marketed in Japan under Foods with Function Claims (FFC) for glucose or fatigue support, OTC 5-ALA-P is distinct from high-dose prescription 5-ALA HCl used in photodynamic diagnosis.",
  "dose_form_fr": "Formulations étudiées : sel phosphate (5-ALA-P) presque systématiquement co-administré avec du citrate ferreux de sodium (SFC). Dans les essais métaboliques et fatigue : 15 à 50 mg/j (ex. 15 mg 5-ALA-P + 1,8 mg Fe/j pendant 12 sem. dans l'hyperglycémie légère ; 30 mg/j + 34,5 mg SFC pendant 8 sem. dans la fatigue). En sarcopénie et gériatrie : 50 à 150 mg/j (+ SFC). Jusqu'à 200 mg/j dans des essais de tolérance. Ces plages reflètent les protocoles publiés et non un apport recommandé : aucune limite supérieure officielle EFSA ou NIH n'existe. Dans l'UE, le 5-ALA-P est classé Novel Food non autorisé depuis novembre 2023 (catégorie 3(2)(a)(ii)). Aux États-Unis, le dossier NDIN 1094 a été examiné par la FDA en décembre 2018 sans statut GRAS généralisé.",
  "dose_form_en": "Studied form: phosphate salt (5-ALA-P) almost universally co-administered with sodium ferrous citrate (SFC). Published metabolic and fatigue trials use 15–50 mg/day (e.g., 15 mg 5-ALA-P + 1.8 mg Fe/day for 12 weeks in mild hyperglycemia; 30 mg/day + 34.5 mg SFC for 8 weeks in fatigue). Sarcopenia and geriatric trials test 50–150 mg/day (+ SFC), and safety pilots go up to 200 mg/day. These reflect research protocols, not endorsed doses: no EFSA or NIH Upper Limit exists. In the EU, 5-ALA-P was classified as an unauthorized Novel Food in November 2023 (category 3(2)(a)(ii)). In the US, NDIN 1094 received an FDA response letter in December 2018 without broad GRAS clearance.",
  "safety_fr": "À faibles doses OTC (15–200 mg/j + SFC), la tolérance à court terme est globalement bonne (troubles gastro-intestinaux légers), y compris chez des diabétiques sous antidiabétiques oraux (NCT02481141, sans hypoglycémie supplémentaire). À fortes doses (essai COVID-19 : 750/435 mg/j puis 450/261 mg/j), 22,7 % des patients ont présenté des effets GI (perte d'appétit, constipation, vomissements), dose-dépendants (25,0 % vs 6,3 %). Contre-indication stricte : porphyries aiguës ou chroniques et hypersensibilité aux porphyrines. Prudence avec les médicaments photosensibilisants (tétracyclines, fluoroquinolones, sulfamides, thiazides, millepertuis), les inducteurs enzymatiques hépatiques et la surcharge en fer (hémochromatose) due au SFC. Le fer oral chélate aussi lévothyroxine et antibiotiques.",
  "safety_en": "At low OTC doses (15–200 mg/day + SFC), short-term tolerability appears acceptable (mainly mild GI complaints), including in T2D patients on oral antidiabetics (NCT02481141, no excess hypoglycemia). At higher doses (COVID-19 phase II: 750/435 mg/day then 450/261 mg/day), GI adverse events affected 22.7% of patients (decreased appetite, constipation, vomiting), appearing dose-dependent (25.0% vs 6.3%). Strictly contraindicated in acute or chronic porphyrias (may precipitate attacks) and porphyrin hypersensitivity. Caution with photosensitizing drugs (tetracyclines, fluoroquinolones, sulfonamides, thiazides, St. John's wort), hepatic ALA-synthase inducers, and iron overload/hemochromatosis due to SFC. Co-ingested iron may also chelate levothyroxine or certain antibiotics.",
  "human_evidence_fr": "Aucune méta-analyse ni revue systématique sur le vieillissement OTC. Signaux positifs modestes : hyperglycémie légère (N=212, 12 sem., PMID 23759263) avec baisse de la glycémie à jeun (-2,32 mg/dL, p=0,029), de la glycoalbumine (-0,22 %) et de l'HGPO 2h (-14,2 mg/dL, p=0,025), mais sans effet sur HbA1c, insuline ou HOMA-IR ; prédiabète (N=154, PMID 22883608) montrant une baisse post-HGPO (p=0,02) et une tendance limite sur HbA1c (p=0,07) ; fatigue chronique (N=70, 8 sem., PMID 32994490) avec amélioration subjective VAS et colère-hostilité ; femmes âgées >75 ans (N=15, 7 j, PMID 33864830) réduisant le lactate à l'effort (-13 %). Résultats primaires négatifs : sarcopénie ALADDIN (PMID 37447194, indice de masse musculaire nul malgré un signal sur la force de préhension), COVID-19 (PMID 37653769), vaccin SARS-CoV-2 (N=200, PMID 40566605) et radiothérapie prostatique AMBER (PMID 39477418).",
  "human_evidence_en": "No meta-analyses or systematic reviews exist for OTC aging outcomes. Modest positive signals: mild hyperglycemia (N=212, 12 wk, PMID 23759263) lowered FPG (-2.32 mg/dL, p=0.029), glycoalbumin (-0.22%), and 2h-OGTT glucose (-14.2 mg/dL, p=0.025), without changing HbA1c, insulin, or HOMA-IR; prediabetes (N=154, PMID 22883608) improved 2h-OGTT (p=0.02) with borderline HbA1c (p=0.07); chronic fatigue (N=70, 8 wk, PMID 32994490) improved subjective fatigue VAS and anger-hostility; sedentary women >75 y (N=15, 7 d, PMID 33864830) cut exercise lactate by 13%. Null primary endpoints: ALADDIN sarcopenia trial (PMID 37447194, null SMI despite grip-strength signal), COVID-19 phase II (PMID 37653769), SARS-CoV-2 vaccination pilot (N=200, PMID 40566605), and AMBER prostate brachytherapy trial (PMID 39477418).",
  "pk_liver_fr": "Chez 6 volontaires sains recevant 100 mg IV puis oral de 5-ALA (PMID 11961050), la biodisponibilité orale atteint ~60 % avec une demi-vie terminale courte (~45 min, IV ou oral). L'absorption intestinale est active, médiée par les symporteurs H+ PAT1 (SLC36A1) et PepT1 (SLC15A1) (PMID 19789362). Les ~40 % de perte présystémique reflètent le métabolisme entérocytaire en PpIX et le premier passage hépatique dans la voie de l'hème ; l'AUC plasmatique de PpIX reste modeste (0,15 vs 0,20 µg·h/mL oral/IV, p=0,49). Aucune comparaison PK directe 5-ALA-P vs 5-ALA HCl n'est disponible. Absence de monographie dédiée dans LiverTox. Toutefois, le RCP FDA du 5-ALA HCl haute dose (Gleolan) signale des élévations transitoires ≥2 grades d'ALT (15,8 %) et GGT (11,6 %) sans insuffisance hépatique attribuée, ainsi qu'une photosensibilité de 48 h.",
  "pk_liver_en": "In 6 healthy volunteers given single 100 mg IV and oral 5-ALA doses (PMID 11961050), oral bioavailability was ~60% with a short terminal half-life (~45 min, IV or oral). Small-intestinal uptake is actively mediated by the H+-coupled carriers PAT1 (SLC36A1) and PepT1 (SLC15A1) (PMID 19789362). The ~40% pre-systemic loss reflects enterocyte PpIX conversion and hepatic first-pass clearance into heme biosynthesis; systemic PpIX AUC remains modest (0.15 vs 0.20 µg·h/mL oral/IV, p=0.49). Direct human PK comparing 5-ALA-P versus 5-ALA HCl is lacking. No standalone LiverTox monograph exists. However, FDA prescribing information for high-dose oral 5-ALA HCl (Gleolan) reports transient ≥2-grade elevations in ALT (15.8%) and GGT (11.6%) without attributed liver failure, plus 48-hour photosensitivity.",
  "pmids": [
    "23759263",
    "32994490",
    "37447194",
    "33864830",
    "27738640",
    "37653769",
    "39477418",
    "11961050"
  ],
  "refs": [
    {
      "label": "Higashikawa et al. (2013) — Nutrition, DB-RCT N=212 mild hyperglycemia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23759263/"
    },
    {
      "label": "Higashikawa et al. (2020) — Sci Rep, DB-RCT N=70 fatigue & mood",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32994490/"
    },
    {
      "label": "Tamura et al. (2023) — Nutrients, ALADDIN DB-RCT sarcopenia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37447194/"
    },
    {
      "label": "Al-Saber et al. (2016) — J Diabetes Res, T2D safety pilot NCT02481141",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27738640/"
    },
    {
      "label": "Dalton et al. (2002) — JPET, human oral PK & bioavailability",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11961050/"
    }
  ]
}
```