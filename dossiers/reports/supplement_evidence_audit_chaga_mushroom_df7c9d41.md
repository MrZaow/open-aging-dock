<!-- task_key=supplement_evidence_audit:chaga_mushroom | type=supplement_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Chaga Mushroom (*Inonotus obliquus*) — `TIER_4`

## Executive Summary
Chaga mushroom (*Inonotus obliquus*) is widely marketed as an OTC anti-aging, immune, anti-inflammatory, and adjunct anticancer supplement. A live PubMed, ClinicalTrials.gov, and safety literature audit reveals a stark evidence-to-hype mismatch: **zero published human randomized controlled trials (RCTs), systematic reviews, or meta-analyses** evaluate isolated chaga; its signature lipophilic triterpenoid marker (**inotodiol**) shows **0.45% preclinical oral bioavailability**; retail North American supplements show major authenticity deviations; and **multiple biopsy-proven human cases document severe oxalate nephropathy** progressing to hemodialysis or end-stage renal disease (ESRD). Under OpenAgingLab criteria, Chaga Mushroom warrants **`TIER_4` (Avoid / Not Recommended)**.

---

## 1. Human Clinical Evidence vs. Preclinical Hype
- **PubMed clinical index:** `0` hits for `("Inonotus obliquus"[Title/Abstract] OR "chaga mushroom"[Title/Abstract]) AND (clinical trial[pt] OR randomized controlled trial[pt] OR systematic review[pt] OR meta-analysis[pt])`.
- **ClinicalTrials.gov registry:** Only one completed trial included an isolated chaga arm — `NCT05508529` (*Natural Modulators of Immune Function and Mood*, completed March 2021; 1-month chaga arm n=20 vs placebo n=20). It has **no posted results (`hasResults: false`) and no linked efficacy publication**. A second completed trial (`NCT04821258`) tests `MICODIGEST 2.0`, a 9-mushroom blend from which chaga's contribution cannot be isolated.
- **Preclinical findings (frequently extrapolated in marketing):**
  - `PMID 33640441` (Zhang et al., *J Ethnopharmacol*, 2021): High-pressure water extract modulated glycolipid metabolism via PI3K/Akt and AMPK/ACC pathways in type 2 diabetic C57BL/6 mice — **no human translation**.
  - `PMID 22819687` (Mishra et al., *J Ethnopharmacol*, 2012): Orally administered aqueous extract (50–100 mg/kg) attenuated acute 2% DSS-induced colitis in C57BL/6 mice — **no human IBD trial**.

---

## 2. Oral Bioavailability, First-Pass Metabolism & Product Quality
- **Inotodiol (triterpenoid marker):** A validated LC-MS/MS pharmacokinetic study (`PMID 34451676`, *Plants (Basel)*, 2021) reported **absolute oral bioavailability of only 0.45%**, comparable to poorly absorbed nonpolar phytosterols (IV 2 mg/kg: Cmax 2,582 ng/mL, AUC0-t 109,500 ng×min/mL, T1/2 49.35 min; PO: Cmax 49.56 ng/mL, AUC0-t 6,176 ng×min/mL, Tmax 40 min, T1/2 138.6 min).
- **Beta-glucans / polysaccharides:** High-molecular-weight fungal polysaccharides undergo negligible passive systemic absorption and are hypothesized to act locally via gut-associated lymphoid tissue (GALT).
- **Human ADME gap:** No human PK, Phase II glucuronidation/sulfation profiling, or clinical CYP3A4/CYP2D6 interaction trials exist for standardized *I. obliquus* extracts.
- **Commercial authenticity & mislabeling (`PMID 40243601`, Windsor et al., *Int J Mol Sci*, 2025):** Multi-analytical comparison (HPTLC, LC-ELSD/PDA/DAD, LC-QToF-MS, NMR, UV-Vis melanin at 500 nm, iodine-starch) documented stark compositional gaps between wildcrafted chaga canker (containing inotodiol, trametenolic acid, osmundacetone, melanin) and commercial North American myceliated fermented-grain supplements (starch-rich, depleted in characteristic markers).

---

## 3. Safety, Limits, LiverTox & Drug Interactions
- **EFSA / NIH limits & LiverTox:** No EFSA or NIH ODS tolerable upper intake level (UL) exists, and no EU-authorized health claim applies. *I. obliquus* has **no dedicated LiverTox hepatotoxicity monograph**; primary human organ toxicity observed clinically is **renal**, not hepatic (note: preclinical hepatoprotection papers do not establish human hepatic safety).
- **Human oxalate nephropathy (biopsy-proven):**
  - `PMID 23149251` (Kikuchi et al., *Clin Nephrol*, 2014): 72-year-old woman taking 4–5 teaspoons/day chaga powder for 6 months → tubular oxalate crystals, irreversible decline requiring hemodialysis.
  - `PMID 32419395` (Lee et al., *J Korean Med Sci*, 2020): 49-year-old man with chronic intake → **ESRD**; residual chaga powder contained **14.2 g oxalate / 100 g** (2× usual dietary oxalate for 4 yrs, 5× for 1 yr).
  - `PMID 35451393` (Kwon et al., *Medicine*, 2022): 69-year-old man ingesting 10–15 g/day chaga powder + 500 mg/day vitamin C for 3 months → AKI with nephrotic syndrome (minimal change disease + tubular calcium oxalate crystals), requiring hemodialysis and high-dose steroids (recovered at 1 month).
- **Experimental confirmation (`PMID 41555803`, Lee et al., *J Korean Med Sci*, 2026):** In Wistar rats, high-dose chaga powder (3,844.8 mg/kg; 549 mg/kg oxalate) caused calcium oxalate crystal deposition, tubular injury, lower body weight (P = 0.011), higher urinary protein (P = 0.001), elevated 8-OHdG oxidative stress (P < 0.05), and apoptosis (↑Bax/TUNEL, ↓Bcl).
- **Clinically relevant interactions (MSKCC *About Herbs*):** Anticoagulants/antiplatelets (potential bleeding risk; `PMID 16289471` isolated antiplatelet tripeptide Trp-Gly-Cys active in vitro and in mice), hypoglycemic agents/insulin (additive glucose-lowering risk), vitamin C (compounding oxalate load), and active chemotherapy/targeted therapies.

---

## 4. Verdict & Recommendation
**`TIER_4` — Avoid routine OTC supplementation.** Given zero published human RCT efficacy data, very poor oral exposure for marker triterpenoids, rampant formulation heterogeneity, and documented irreversible renal injury from oxalate accumulation, healthy adults and aging-focused consumers face uncompensated risk without proven benefit. Strictly avoid in chronic kidney disease, history of kidney stones, or concurrent anticoagulant therapy.

```json
{
  "id": "chaga_mushroom",
  "tier": 4,
  "category": "inflammation",
  "name_fr": "Champignon Chaga (Inonotus obliquus)",
  "name_en": "Chaga Mushroom (Inonotus obliquus)",
  "subtitle_fr": "Champignon du bouleau riche en oxalates : zéro ECR humain publié, biodisponibilité faible et risque rénal grave.",
  "subtitle_en": "Oxalate-rich birch fungus: zero published human RCTs, poor oral exposure, and serious renal toxicity risk.",
  "verdict_fr": "Niveau 4 (Déconseillé). Malgré un marketing massif autour de l'immunité, de la longévité et de l'inflammation, aucun essai randomisé contrôlé humain évaluant le chaga isolé n'est publié dans PubMed. L'inotodiol affiche une biodisponibilité orale de 0,45 % en préclinique, la qualité commerciale est très hétérogène et plusieurs cas biopsiés de néphropathie oxalique grave (dialyse, insuffisance rénale terminale) justifient d'éviter une supplémentation chronique.",
  "verdict_en": "Tier 4 (Avoid / Not Recommended). Despite heavy marketing for immunity, aging, and inflammation, zero published human RCTs in PubMed evaluate isolated chaga. Its marker triterpenoid inotodiol shows only 0.45% preclinical oral bioavailability, retail quality varies sharply due to grain-fermented mycelium substitution, and multiple biopsy-proven cases of severe oxalate nephropathy (hemodialysis, end-stage renal disease) make chronic supplementation a poor risk-reward choice.",
  "profile_fr": "Le chaga (Inonotus obliquus) est un sclérote parasitaire des bouleaux nordiques utilisé en médecine traditionnelle d'Europe de l'Est et d'Asie. Il contient des bêta-glucanes polysaccharidiques, de la mélanine, des composés phénoliques (osmundacétone) et des triterpènes (inotodiol, acide bétulinique, acide traméténolique), mais aussi des concentrations exceptionnellement élevées d'oxalates (jusqu'à 14,2 g/100 g mesurés dans un produit impliqué en néphrologie). Ses allégations anti-âge reposent presque uniquement sur des études cellulaires et animales.",
  "profile_en": "Chaga (Inonotus obliquus) is a parasitic conk (sclerotium) growing on northern birch trees, used in Eastern European and Asian folk medicine. It contains high-molecular-weight beta-glucan polysaccharides, melanin, phenolics (osmundacetone), and triterpenoids (inotodiol, betulinic acid, trametenolic acid), alongside exceptionally high oxalate levels (up to 14.2 g/100 g measured in a clinical case sample). Anti-aging and anticancer claims rely almost entirely on cell and rodent data.",
  "dose_form_fr": "Aucune dose humaine validée cliniquement ni limite d'apport établie n'existent. Les compléments vendent soit des décoctions/extraits hydro-alcooliques de sclérote sauvage, soit de la poudre brute, soit du mycélium fermenté sur céréales. L'étude analytique Windsor 2025 (PMID 40243601) montre que des produits nord-américains contiennent surtout de l'amidon avec peu ou pas d'inotodiol, d'acide traméténolique ou de mélanine. La poudre concentrée majore fortement la charge en oxalates ; à éviter en usage quotidien chronique.",
  "dose_form_en": "No clinically validated human dose or safe chronic upper intake exists. Retail products range from wildcrafted sclerotium hot-water or dual extracts to raw powder or myceliated fermented grain. A 2025 multi-analytical study (PMID 40243601) showed stark deviations between authentic chaga canker and grain-fermented North American supplements rich in starch yet deficient in inotodiol, trametenolic acid, and melanin. Concentrated raw powders sharply increase oxalate load and should be avoided chronically.",
  "safety_fr": "Signal humain grave : néphropathie oxalique confirmée par biopsie (PMID 23149251, 32419395, 35451393) pouvant mener à la dialyse ou à l'insuffisance rénale terminale (poudre mesurée à 14,2 % d'oxalate ; un cas co-ingérait 500 mg/j de vitamine C), reproduite chez le rat à forte dose (PMID 41555803). Aucune limite supérieure EFSA ni NIH ODS, et pas de monographie dédiée d'hépatotoxicité sur LiverTox. Interactions (MSKCC) : anticoagulants/antiplaquettaires (risque hémorragique, peptide antiagrégant PMID 16289471), antidiabétiques, vitamine C et chimiothérapies. Contre-indiqué si lithiase ou insuffisance rénale.",
  "safety_en": "Serious documented human harm: biopsy-proven oxalate nephropathy (PMID 23149251, 32419395, 35451393) causing acute kidney injury, hemodialysis, or end-stage renal disease (one sample held 14.2 g oxalate/100 g; one case co-ingested 500 mg/day vitamin C), corroborated in Wistar rats (PMID 41555803). No EFSA or NIH ODS upper limit exists, and chaga lacks a dedicated LiverTox hepatotoxicity monograph. Interactions (MSKCC): blood thinners (antiplatelet peptide, PMID 16289471), antidiabetics, vitamin C, and chemotherapy. Contraindicated in kidney disease or stones.",
  "human_evidence_fr": "Preuves humaines absentes pour l'efficacité. Sur PubMed, zéro essai randomisé contrôlé, zéro revue systématique et zéro méta-analyse évaluent le chaga isolé chez l'humain. Sur ClinicalTrials.gov, un petit essai terminé en mars 2021 (NCT05508529, bras chaga n=20 vs placebo, immunité/humeur) n'a ni résultats publiés ni article associé ; NCT04821258 teste un mélange de 9 champignons. Les effets métaboliques (PMID 33640441, voies PI3K/Akt et AMPK/ACC) et anti-inflammatoires coliques (PMID 22819687) ne sont démontrés que chez la souris.",
  "human_evidence_en": "Human efficacy evidence is absent. PubMed indexes zero randomized controlled trials, systematic reviews, or meta-analyses evaluating isolated chaga in humans. ClinicalTrials.gov lists one small completed trial (NCT05508529, March 2021, chaga arm n=20 vs placebo, immune/mood) with no posted results and no linked publication, plus a 9-mushroom blend trial (NCT04821258). Claimed glycolipid (PMID 33640441, PI3K/Akt and AMPK/ACC) and anti-colitic (PMID 22819687) benefits stem solely from mouse models.",
  "pk_liver_fr": "Pharmacocinétique humaine non étudiée. Pour l'inotodiol, un triterpène lipophile majeur du chaga, une étude préclinique LC-MS/MS (PMID 34451676) rapporte une biodisponibilité orale absolue de seulement 0,45 % (Cmax orale 49,56 ng/mL vs 2 582 ng/mL IV ; Tmax 40 min ; T1/2 138,6 min), proche des phytostérols apolaires. Les bêta-glucanes de haut poids moléculaire sont très peu absorbés de manière passive et agiraient localement via le tissu lymphoïde intestinal. Le métabolisme de premier passage (glucuronidation/sulfatation) et les interactions CYP restent non quantifiés chez l'humain.",
  "pk_liver_en": "Human pharmacokinetics remain unstudied. For inotodiol, a signature lipophilic triterpenoid, a preclinical LC-MS/MS study (PMID 34451676) measured absolute oral bioavailability of only 0.45% (oral Cmax 49.56 ng/mL vs 2,582 ng/mL IV; Tmax 40 min; T1/2 138.6 min), resembling poorly absorbed nonpolar phytosterols. High-molecular-weight beta-glucans undergo minimal passive systemic absorption and are hypothesized to interact locally with gut-associated lymphoid tissue. Human first-pass conjugation (glucuronidation/sulfation) and CYP interactions remain unquantified.",
  "pmids": [
    "33640441",
    "22819687",
    "23149251",
    "32419395",
    "35451393",
    "41555803",
    "34451676",
    "40243601"
  ],
  "refs": [
    {
      "label": "MSKCC About Herbs — Chaga Mushroom (interactions & safety)",
      "url": "https://www.mskcc.org/cancer-care/integrative-medicine/herbs/chaga-mushroom"
    },
    {
      "label": "PubMed 32419395 — ESRD after long-term Chaga (14.2% oxalate)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32419395/"
    },
    {
      "label": "PubMed 34451676 — Inotodiol LC-MS/MS PK (0.45% oral bioavail.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34451676/"
    },
    {
      "label": "PubMed 40243601 — Wildcrafted vs myceliated grain Chaga (2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40243601/"
    },
    {
      "label": "PubMed 41555803 — Rat kidney injury from high-dose Chaga (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41555803/"
    },
    {
      "label": "ClinicalTrials.gov NCT05508529 — Chaga immune/mood (no results)",
      "url": "https://clinicaltrials.gov/study/NCT05508529"
    }
  ]
}
```