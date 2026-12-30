<!-- task_key=supplement_evidence_audit:meso_zeaxanthin | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Meso-Zeaxanthin (`meso_zeaxanthin`)

**Verdict: `TIER_2` (Targeted Functional Evidence — Co-formulated L/MZ/Z)**
**Category:** `brain` (CNS-derived neural retina / visual-cognitive processing)

## 1. Biological Rationale
Meso-zeaxanthin (`(3R,3'S)-zeaxanthin`) is one of three macular pigment (MP) xanthophylls concentrated at the foveal center alongside lutein (L) and `(3R,3'R)`-zeaxanthin (Z). Rare in diets, retinal MZ is produced endogenously from lutein by **RPE65** isomerase in the retinal pigment epithelium (PMID 28874556), where it filters blue light and scavenges reactive oxygen species.

## 2. Human Clinical Evidence (RCTs & Meta-Analyses)
- **MPOD Meta-Analysis (PMID 27420092, *Nutrients* 2016):** 20 RCTs (938 AMD; 826 healthy) showed higher macular pigment optical density (MPOD) vs. placebo in AMD (WMD 0.07; 95% CI 0.03–0.11) and healthy adults (WMD 0.09; 95% CI 0.05–0.14), with larger gains in MZ trials and inverse correlation to baseline MPOD (healthy r = -0.71, p < 0.001).
- **CREST Report 1 (PMID 27367585, *IOVS* 2016):** 12-mo DB-RCT in healthy adults with low MPOD (10 mg L + 2 mg Z + 10 mg MZ, n = 53 vs. placebo, n = 52). Primary outcome met: contrast sensitivity (CS) improved at 6 cpd (P = 0.002) and 1.2 cpd (P = 0.004), correlating with retinal carotenoid gain (r = 0.342, P = 0.002).
- **Early AMD 3-Year RCT (PMID 25976647, *Eye* 2015):** n = 67 randomized to 20 L/0.86 Z (G1), 10 MZ/10 L/2 Z (G2), or 17 MZ/3 L/2 Z (G3). MZ arms sustained MPOD rises across months 24–36 and broader CS gains (1.2/6/9.6 cpd in G2; 6/9.6/15.15 cpd in G3 vs. 15.15 cpd in G1). No changes in BCVA or late-AMD progression.
- **Inflammation & OxLDL (PMID 38890092, *Nutr Metab Cardiovasc Dis* 2024):** 6-mo DB-RCT (10 L + 10 MZ + 2 Z vs. sunflower oil) lowered IL-1β (p < 0.001), TNF-α (p = 0.003), and OxLDL (p = 0.009).
- **Cognition (PMID 34999335, *Clin Nutr* 2022):** 24-mo DB-RCT (n = 60, ≥65 y; fish oil + 10 L/10 MZ/2 Z + vitamin E) reduced working-memory errors (ES 0.090–0.105), but benefits are not isolable to MZ.
- **AMD Review (PMID 34439503, *Antioxidants* 2021):** 55-study review supporting stage-dependent adjunctive carotenoid use.

## 3. Oral Bioavailability, First-Pass & Hepatic Handling
- **Transporters (PMID 28947101, *Arch Biochem Biophys* 2017):** `SR-B1`, `SR-B2`, and `CD36` bind and transport L, Z, and MZ; MZ/Z uptake increases with HDL, whereas L favors LDL via SR-B1/CD36.
- **Formulation RCT (PMID 32824736, *Antioxidants* 2020):** 6-mo DB-RCT (n = 81; ISRCTN18206561). All active arms raised fasting serum L, Z, and MZ vs. placebo (p < 0.001 to 0.008), while micromicellar diacetates (Ld, Zd, MZd) beat sunflower/omega-3 oil free forms for Z and MZ (p = 0.002 to 0.019).
- **First-Pass & Liver:** Fat-dependent micellar uptake, chylomicron transit, and hepatic lipoprotein repackaging, with no known toxic first-pass metabolites or relevant CYP450 interaction at supplemental doses.

## 4. Regulatory Limits, Safety & Interactions
- **NIH / IOM:** No official Tolerable Upper Intake Level (UL) for L, Z, or MZ.
- **EFSA / EU / FDA:** Lutein ADI 1 mg/kg/d; synthetic zeaxanthin EFSA safe intake 0.75 mg/kg/d (~53 mg/d at 70 kg; NOAEL 150 mg/kg/d, UF 200), capped at 2 mg/d in EU Novel Food supplements (2013/49/EU). No standalone EFSA ADI for MZ; US FDA GRAS notices (e.g., GRN 481) received no-questions letters.
- **Toxicology & LiverTox:** 13-wk rat NOAEL > 200 mg/kg/d and negative Ames test up to 5,000 μg/plate (PMID 23819916). Six-month human RCT (n = 44; 10.6 MZ/5.9 L/1.2 Z; PMID 21979997) kept clinical pathology normal except pre-existing cholesterol/LDL. **Not listed in LiverTox** (no DILI signal).
- **Interactions:** Mild reversible carotenodermia at excess doses. Absorption reduced by **orlistat** (separate ≥2 h), **ezetimibe** (NPC1L1/SR-BI), or high-dose **beta-carotene**.

## 5. Rationale for `TIER_2` (Not `TIER_1`)
Nearly all RCTs co-administer MZ inside `L/MZ/Z` trios, limiting causal isolation of MZ. AREDS2 (10 L + 2 Z *without* MZ) remains the Phase III AMD progression benchmark, while MZ trials (n = 44–105) focus on surrogate/functional visual endpoints rather than late-AMD conversion or hard systemic longevity endpoints.

```json
{
  "id": "meso_zeaxanthin",
  "tier": 2,
  "category": "brain",
  "name_fr": "Méso-zéaxanthine",
  "name_en": "Meso-Zeaxanthin",
  "subtitle_fr": "Caroténoïde maculaire fovéal (10 mg/j en trio L/MZ/Z) pour la sensibilité au contraste",
  "subtitle_en": "Central foveal macular carotenoid (10 mg/day in L/MZ/Z trio) for contrast sensitivity",
  "verdict_fr": "Preuves humaines solides en association L/MZ/Z pour enrichir le pigment maculaire et la sensibilité au contraste, sans preuve isolée de phase III contre la DMLA tardive.",
  "verdict_en": "Solid human RCT evidence in L/MZ/Z co-formulations for macular pigment and contrast sensitivity, without standalone Phase III proof against late AMD progression.",
  "profile_fr": "La méso-zéaxanthine (3R,3'S-zéaxanthine) est le troisième caroténoïde xanthophylle concentré au centre exact de la fovéa (macula), tissu neural rétinien issu du SNC, aux côtés de la lutéine (L) et de la zéaxanthine (Z). Quasi absente de l'alimentation courante, elle est générée dans l'œil à partir de la lutéine alimentaire via l'enzyme RPE65 (PMID 28874556). Elle filtre la lumière bleue phototoxique à courte longueur d'onde et agit comme antioxydant membranaire dans les photorécepteurs centraux. Son intérêt en vieillissement est d'abord visuel-neural (sensibilité au contraste, éblouissement), avec des signaux exploratoires sur l'inflammation oxydative et la mémoire de travail lorsqu'elle est combinée.",
  "profile_en": "Meso-zeaxanthin (3R,3'S-zeaxanthin) is the third xanthophyll carotenoid concentrated at the exact center of the fovea (macula)—CNS-derived neural retinal tissue—alongside lutein (L) and zeaxanthin (Z). Rare in standard diets, it is generated endogenously in the eye from dietary lutein by RPE65 (PMID 28874556). It filters phototoxic short-wavelength blue light and acts as a local membrane antioxidant protecting central photoreceptors. Its aging relevance is primarily neural-visual (contrast sensitivity, photoprotection), with exploratory signals for systemic oxidative-inflammatory markers and working memory when co-supplemented.",
  "dose_form_fr": "La dose clinique la plus étudiée est de 10 mg/j de méso-zéaxanthine co-formulée avec 10 mg/j de lutéine et 2 mg/j de zéaxanthine (formule 10/10/2 utilisée dans CREST-1 et plusieurs ECR de 6 à 36 mois ; une formule 17 mg MZ / 3 mg L / 2 mg Z a aussi été testée). Très lipophile, elle doit être prise avec un repas contenant des lipides. L'ECR de biodisponibilité sur 6 mois (n=81, PMID 32824736) montre que des diacétates (Ld, Zd, MZd) en formulation micromicellaire produisent une réponse sérique en Z et MZ significativement supérieure aux formes libres en huile de tournesol ou oméga-3 (p=0,002 à 0,019). Privilégier des extraits de Tagetes erecta titrés et testés par HPLC.",
  "dose_form_en": "The best-studied clinical dose is 10 mg/day meso-zeaxanthin co-formulated with 10 mg/day lutein and 2 mg/day zeaxanthin (the 10/10/2 trio in CREST-1 and multiple 6–36 month RCTs; 17 mg MZ / 3 mg L / 2 mg Z was also tested). Being strongly lipophilic, it should be taken with dietary fat. A 6-month bioavailability RCT (n=81, PMID 32824736) showed micromicellar diacetate esters (Ld, Zd, MZd) achieved significantly higher serum Z and MZ responses than free forms in sunflower or omega-3 oil (p=0.002 to 0.019). Prefer HPLC-verified Tagetes erecta-derived extracts in softgels or micellar systems.",
  "safety_fr": "Tolérance très favorable. Aucune limite supérieure (UL) officielle NIH/IOM n'est établie pour L, Z ou MZ. L'EFSA retient une DJA de 1 mg/kg/j pour la lutéine et un seuil sans préoccupation de 0,75 mg/kg/j pour la zéaxanthine synthétique (~53 mg/j chez un adulte de 70 kg, NOAEL 150 mg/kg/j, facteur 200), mais l'autorisation Novel Food UE (2013/49/UE) limite la zéaxanthine synthétique en complément à 2 mg/j. Aucune DJA EFSA autonome n'existe pour la MZ seule ; aux États-Unis, des dossiers GRAS (ex. GRN 481) ont reçu une lettre de non-objection FDA. Étude rat 13 semaines : NOAEL >200 mg/kg/j, test d'Ames négatif (PMID 23819916). Absente de LiverTox (aucun signal DILI). Risque mineur : caroténodermie bénigne réversible. Interactions potentielles d'absorption avec orlistat (espacer de 2 h), ézétimibe et fortes doses de bêta-carotène ; inhibition CYP450 négligeable.",
  "safety_en": "Safety profile is highly favorable. No official NIH/IOM Tolerable Upper Intake Level (UL) is set for L, Z, or MZ. EFSA sets an ADI of 1 mg/kg/day for lutein and a safe intake of 0.75 mg/kg/day for synthetic zeaxanthin (~53 mg/day for a 70 kg adult; NOAEL 150 mg/kg/day, UF 200), though EU Novel Food approval (2013/49/EU) caps synthetic zeaxanthin in supplements at 2 mg/day. No standalone EFSA ADI exists for isolated MZ; US FDA GRAS notices (e.g., GRN 481) received no-questions letters. A 13-week rat study showed NOAEL >200 mg/kg/day and negative Ames mutagenicity (PMID 23819916). Not listed in LiverTox (no DILI signal). Mild reversible carotenodermia can occur at excessive intakes. Potential absorption interference with orlistat (separate ≥2 h), ezetimibe, and high-dose beta-carotene; CYP450 interactions are clinically negligible.",
  "human_evidence_fr": "Une méta-analyse de 20 ECR (938 patients DMLA, 826 témoins sains ; PMID 27420092) démontre une hausse significative de la densité optique du pigment maculaire (MPOD : DMP +0,07 en DMLA, +0,09 chez le sujet sain), plus marquée dans les essais incluant la MZ. Dans l'ECR en double aveugle CREST-1 (12 mois, n=105 sujets sains à MPOD basse ; PMID 27367585), 10 mg L + 2 mg Z + 10 mg MZ ont amélioré la sensibilité au contraste à 6 cpd (P=0,002) et 1,2 cpd (P=0,004), en corrélation avec le gain rétinien (r=0,342). Dans la DMLA précoce (3 ans, n=67 ; PMID 25976647), l'ajout de MZ a favorisé un profil MPOD plus complet sans modifier l'acuité visuelle ni la progression vers la DMLA avancée. L'ECR sur 6 mois (PMID 21979997, n=44) confirme sécurité biologique et hausse centrale de MPOD. Limite majeure : la MZ est quasi toujours testée en trio L/MZ/Z, et AREDS2 (10 L + 2 Z sans MZ) reste la référence de phase III.",
  "human_evidence_en": "A meta-analysis of 20 RCTs (938 AMD patients, 826 healthy adults; PMID 27420092) showed significant MPOD gains (AMD WMD 0.07, 95% CI 0.03–0.11; healthy WMD 0.09, 95% CI 0.05–0.14), greater in trials combining MZ. In the 12-month double-blind CREST-1 RCT (n=105 healthy adults with low baseline MPOD; PMID 27367585), 10 mg L + 2 mg Z + 10 mg MZ improved contrast sensitivity at 6 cpd (P=0.002) and 1.2 cpd (P=0.004), correlating with retinal gains (r=0.342). In a 3-year early-AMD RCT (n=67; PMID 25976647), adding MZ yielded broader panprofile MPOD augmentation and contrast gains, with no change in BCVA or progression to advanced AMD. A 6-month RCT (n=44; PMID 21979997) confirmed normal clinical pathology and central MPOD rises. Key caveat: MZ is almost exclusively studied inside L/MZ/Z trios; AREDS2 (L+Z without MZ) remains the Phase III landmark.",
  "pk_liver_fr": "Absorption intestinale micellaire dépendante des lipides alimentaires. Les trois récepteurs humains de classe B (SR-B1, SR-B2 et CD36) lient et transportent L, Z et MZ ; la captation cellulaire de MZ et Z est accrue en présence de HDL, contre LDL (via SR-B1/CD36) pour la lutéine (PMID 28947101). Après incorporation dans les chylomicrons et passage hépatique (premier passage sans toxicité démontrée), la MZ circule dans les lipoprotéines et s'accumule dans la macula. Dans l'œil humain, RPE65 isomérise aussi la lutéine alimentaire en MZ (PMID 28874556). Les diacétates micromicellaires augmentent nettement la MZ sérique à 6 mois (PMID 32824736). À 6 mois, la biologie clinique reste dans les normes hors cholestérol total/LDL déjà anormaux à l'inclusion (PMID 21979997), sans interaction CYP450 notable.",
  "pk_liver_en": "Intestinal absorption requires mixed micelle formation with dietary lipids. All three human class B scavenger receptors (SR-B1, SR-B2, CD36) bind and transport L, Z, and MZ; cellular uptake of MZ and Z increases with HDL, whereas lutein favors LDL via SR-B1/CD36 (PMID 28947101). Following chylomicron packaging and hepatic transit (no documented hepatotoxic first-pass metabolites), MZ circulates in plasma lipoproteins and selectively accumulates in the central macula. Endogenously, RPE65 also isomerizes dietary lutein into MZ within the retinal pigment epithelium (PMID 28874556). Micromicellar diacetate esters significantly raise 6-month fasting serum MZ versus oil-based free formulations (PMID 32824736). Six-month human clinical pathology stayed within normal ranges except pre-existing baseline total cholesterol/LDL (PMID 21979997); CYP450 impact is negligible.",
  "pmids": [
    "27420092",
    "27367585",
    "25976647",
    "32824736",
    "21979997",
    "23819916",
    "28874556",
    "28947101"
  ],
  "refs": [
    {
      "label": "Meta-analysis: MPOD (20 RCTs, Nutrients 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27420092/"
    },
    {
      "label": "CREST Report 1 RCT (IOVS 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27367585/"
    },
    {
      "label": "Early AMD 3-yr RCT (Eye 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25976647/"
    },
    {
      "label": "Bioavailability Formulations RCT (Antioxidants 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32824736/"
    },
    {
      "label": "Human Safety & Pathology RCT (IOVS 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21979997/"
    },
    {
      "label": "Toxicity & Mutagenicity Study (Food Chem Toxicol 2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23819916/"
    }
  ]
}
```