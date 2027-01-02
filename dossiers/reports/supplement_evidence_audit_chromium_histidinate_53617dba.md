<!-- task_key=supplement_evidence_audit:chromium_histidinate | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Chromium Histidinate (`chromium_histidinate`)

**Verdict: TIER_3** (Preliminary / indirect human evidence; insufficient for aging or cardiometabolic recommendation).

## 1. Identity & Pre-Fetched Literature Screening
Chromium histidinate (CrHis) is an organic trivalent chromium [Cr(III)] chelate bound to L-histidine, distinct from toxic, carcinogenic hexavalent Cr(VI). Screening the pre-fetched PubMed dataset shows that **6 of 7 records are non-human** (`30467904` cats; `29096748`, `25622754`, `23398428`, `30132119`, `29053811` poultry heat-stress models). Across all of PubMed, only 22 records match `"chromium histidinate"` / `"chromium-histidinate"`, dominated by diabetic/high-fat-diet rodents (`33508549`, `30680172`, `30219082`) and poultry studies.

## 2. Human Clinical Evidence (Direct vs Class-Level)
- **Standalone CrHis RCTs:** **None.** Zero randomized controlled trials evaluate pure CrHis on longevity, aging biomarkers, insulin resistance, HbA1c, lipids, or body composition in humans.
- **Combination Human Trial (PMID 28194093):** Ziegenfuss et al. (2017) ran a double-blind crossover (n=10, 6M/4F) comparing 6 g whey protein + 2 g proprietary amylopectin/chromium complex (Velositol; does **not** isolate CrHis) vs 6 g whey post-resistance exercise. Muscle protein FSR rose within the combo arm (+0.0197%/h, p=0.0004) and differed vs whey alone (p=0.045; insulin trend p=0.09). Small sample, acute surrogate endpoint, and unisolated active limit inference.
- **Class-Level Cr(III) Meta-Analyses (T2DM, mostly CrPic/yeast/CrCl3):**
  - Asbaghi et al. 2020 (PMID 32730903, 28 RCTs): FPG -19.00 mg/dL (95% CI -36.15 to -1.85, p=0.030; I²=99.8%), insulin -12.35 pmol/L (p<0.001), HbA1c -0.71% (95% CI -1.19 to -0.23, p=0.004), HOMA-IR -1.53 (I²=89.9%).
  - Suksomboon et al. 2014 (PMID 24635480, 25 RCTs): HbA1c -0.55% (95% CI -0.88 to -0.22), FPG -1.15 mmol/L (95% CI -1.84 to -0.47); adverse events did not differ from placebo.
  - Zhao et al. 2022 (PMID 33783683, 10 RCTs, n=509): only HbA1c reached statistical significance; FPG and lipids (TG, TC, LDL, HDL) were non-significant.
  - High heterogeneity and lack of healthy-aging endpoints prevent extrapolating T2DM class data to longevity benefit.

## 3. Oral Bioavailability, Stability & First-Pass Metabolism
- **Direct CrHis PK (PMID 15564651):** Anderson et al. (2004) gave 6 healthy adults (3M/3F) a single 200 µg oral Cr dose. Forty-eight-hour urinary Cr excretion rose from basal 256 ± 48 ng/d to 3,670 ± 338 ng/d for CrHis vs 2,082 ± 201 ng for CrPic (~1.76x higher proxy excretion). Standalone stability held >2 yr, whereas mixing some Cr complexes with starch blocked absorption within 1 mo. Caveats: n=6, indirect urinary proxy without plasma AUC or tissue retention.
- **General Cr(III) PK (PMID 30032219):** Dietary Cr(III) exhibits ~1% passive absorption, circulates bound to transferrin, and enters cells via transferrin-receptor endocytosis. Human hepatic first-pass clearance for CrHis is uncharacterized; absorbed Cr(III) is cleared primarily by the kidneys.

## 4. Regulatory Limits, Essentiality & Authorization
- **EFSA (2014, EFSA J 12(10):3845):** Insufficient evidence of Cr(III) essentiality; **no AR, PRI, AI, or UL** established. WHO-aligned European guidance cites 250 µg/d supplemental Cr(III) as a historical reference; contaminant TDI is 0.3 mg/kg bw/day.
- **NNR 2023 (PMID 38084146):** No strong evidence justifying a dietary recommendation for chromium.
- **NIH FNB / ODS (2001):** Adult AI 25-35 µg/d (men) and 20-25 µg/d (women); **no UL** established due to limited toxicity data.
- **EU Annex II Status:** Unlike chromium picolinate and Cr-enriched yeast, **chromium histidinate is not listed in Annex II of Directive 2002/46/EC** and is not authorized in EU food supplements without EFSA approval. US independent GRAS determinations exist for selected food/beverage matrices.

## 5. LiverTox, Hepatotoxicity & Drug Interactions
- **LiverTox (NBK547852):** No dedicated monograph for chromium or CrHis. Severe acute hepatic injury is linked primarily to industrial hexavalent Cr(VI) (PMID 31579951).
- **Supplementation Case Reports:** High-dose OTC CrPic (1,200-2,400 µg/d for 4-5 mo; PMID 9562138) caused reversible transaminase elevation (15-20x normal), bilirubin 3x, hemolysis, and renal failure (Cr 5.3 mg/dL). Multi-ingredient *Arsenal X* containing CrPic (PMID 16492795) was associated with acute tubular necrosis in a solitary kidney. No pure CrHis human toxicity cases were found, though long-term human toxicology is absent.
- **Drug Interactions (NIH ODS):** Insulin / oral hypoglycemics (hypoglycemia risk; monitor glycemia) and levothyroxine (impaired GI absorption; separate dosing). Theoretical caution applies to antacids/PPIs/H2 blockers (gastric pH) and NSAIDs (renal clearance).

```json
{
  "id": "chromium_histidinate",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Histidinate de chrome",
  "name_en": "Chromium Histidinate",
  "subtitle_fr": "Chélate Cr(III)-histidine sans ECR humain autonome ; données limitées à la PK (n=6) et à la classe chrome",
  "subtitle_en": "Cr(III)-histidine chelate lacking standalone human RCTs; limited to n=6 PK and class-level chromium data",
  "verdict_fr": "Niveau 3 — Preuves humaines insuffisantes et indirectes. Aucun ECR autonome n'évalue l'histidinate de chrome sur le vieillissement ou la glycémie. L'absorption supérieure (n=6) ne prouve pas un bénéfice clinique ; non autorisé à l'annexe II UE.",
  "verdict_en": "Tier 3 — Insufficient, indirect human evidence. Zero standalone RCTs test chromium histidinate for aging or glycemic outcomes. Higher urinary excretion (n=6) does not establish clinical efficacy; not authorized in EU Annex II supplements.",
  "profile_fr": "L'histidinate de chrome (CrHis) est un chélate organique de chrome trivalent Cr(III) lié à la L-histidine, distinct du chrome hexavalent Cr(VI) toxique et cancérogène. Commercialisé hors UE (États-Unis) seul ou au sein de matrices amylopectine/chrome, il vise la sensibilité à l'insuline, la glycémie, les lipides et la réponse anabolique post-effort. Sur PubMed (22 notices au total), la littérature est presque entièrement préclinique : rongeurs diabétiques ou sous régime riche en graisses, volailles en stress thermique, chats et kératinocytes in vitro. En 2014 puis en 2023 (NNR), ni l'EFSA ni les experts nordiques n'ont confirmé l'essentialité nutritionnelle du Cr(III) chez l'adulte sain.",
  "profile_en": "Chromium histidinate (CrHis) is an organic trivalent chromium [Cr(III)] chelate bound to L-histidine, chemically distinct from toxic, carcinogenic hexavalent Cr(VI). Marketed mainly in the US alone or inside amylopectin/chromium blends, it targets insulin sensitivity, glycemic control, lipids, and post-exercise protein synthesis. Of 22 PubMed records for CrHis, nearly all are preclinical: high-fat/diabetic rodents, heat-stressed poultry, cats, and in vitro keratinocytes. Both EFSA (2014) and the Nordic Nutrition Recommendations (2023) concluded there is insufficient evidence that Cr(III) is an essential nutrient in healthy humans.",
  "dose_form_fr": "Étude PK humaine : dose unique de 200 µg de Cr élémentaire sous forme CrHis (PMID 15564651). En pratique OTC américaine, les compléments Cr(III) apportent généralement 200 µg/j (ou 2 g de complexe amylopectine/chrome où le CrHis n'est pas isolé). L'EFSA (2014) ne fixe ni apport de référence ni limite supérieure (UL), et le NIH FNB (2001) fixe seulement un AI de 25-35 µg/j (hommes) et 20-25 µg/j (femmes), sans UL faute de données longues. Contrairement au picolinate et à la levure enrichie, le CrHis n'est pas inscrit à l'annexe II de la directive 2002/46/CE et n'est pas autorisé comme complément dans l'UE.",
  "dose_form_en": "Human PK study dose: single 200 µg elemental Cr as CrHis (PMID 15564651). US OTC trivalent Cr supplements typically supply 200 µg/d (or 2 g proprietary amylopectin/chromium blends where CrHis is not isolated). Neither EFSA (2014) nor NIH FNB (2001) set a Tolerable Upper Intake Level (UL); NIH lists only an AI of 25-35 µg/d (men) and 20-25 µg/d (women), while EFSA set no DRV. Unlike chromium picolinate and Cr-enriched yeast, CrHis is NOT listed in Annex II of EU Directive 2002/46/EC and is therefore not authorized in EU food supplements.",
  "safety_fr": "Aucune monographie dédiée au chrome ou au CrHis ne figure dans LiverTox (NBK547852), et la toxicité hépatique aiguë sévère relève classiquement du Cr(VI) industriel. Toutefois, la sécurité à long terme du CrHis pur chez l'humain reste non étudiée. Par extrapolation de classe, de rares cas cliniques associent le picolinate de chrome à forte dose (1 200-2 400 µg/j sur 4-5 mois ; PMID 9562138) à une cytolyse hépatique (15-20x normale), une hémolyse et une insuffisance rénale aiguë réversibles. Prudence en cas de maladie rénale ou hépatique. Interactions (NIH ODS) : insuline et antidiabétiques oraux (risque d'hypoglycémie), lévothyroxine (baisse d'absorption GI ; espacer les prises) ; prudence théorique avec antiacides/IPP et AINS.",
  "safety_en": "No dedicated chromium or CrHis monograph exists in LiverTox (NBK547852); severe acute hepatotoxicity is classically caused by industrial Cr(VI). However, long-term human safety of standalone CrHis is untested. At the class level, rare case reports link high-dose chromium picolinate (1,200-2,400 µg/d for 4-5 mo; PMID 9562138) to reversible liver injury (aminotransferases 15-20x normal), hemolysis, and renal failure; avoid excess doses in renal or hepatic disease. NIH ODS drug interactions: insulin and oral hypoglycemics (hypoglycemia risk; monitor glucose) and levothyroxine (reduced GI absorption; space dosing). Theoretical caution with antacids/PPIs and NSAIDs.",
  "human_evidence_fr": "Aucun ECR autonome de CrHis pur n'a été identifié chez l'humain pour le vieillissement, la glycémie ou le profil lipidique (les références pré-collectées portent sur des chats et des volailles). Le seul essai interventionnel humain connexe est un croisé en double aveugle (n=10 ; PMID 28194093) évaluant 2 g d'un complexe amylopectine/chrome (Velositol, CrHis non isolé) avec 6 g de whey : légère hausse de la synthèse protéique musculaire (+0,0197 %/h, p=0,045 vs whey seule). Les méta-analyses sur le Cr(III) (majoritairement picolinate/levure) dans le DT2 sont hétérogènes : HbA1c -0,71 % et GAJ -19,0 mg/dL (28 ECR, I²=99,8 % ; PMID 32730903), HbA1c -0,55 % (25 ECR ; PMID 24635480), mais seulement HbA1c significative sans effet lipidique ni GAJ dans 10 ECR (n=509 ; PMID 33783683).",
  "human_evidence_en": "Zero standalone human RCTs of pure CrHis were found for aging, glycemic control, or lipids (pre-fetched CrHis hits are all cat or poultry studies). The closest human trial is a small crossover (n=10; PMID 28194093) testing 2 g proprietary amylopectin/chromium (Velositol; CrHis not isolated) with 6 g whey protein, reporting higher post-exercise muscle FSR (+0.0197%/h, p=0.045 vs whey alone) without long-term outcomes. Class-level Cr(III) T2DM meta-analyses (mostly CrPic/yeast) are inconsistent: 28 RCTs showed HbA1c -0.71% and FPG -19.0 mg/dL (I²=99.8%; PMID 32730903); 25 RCTs showed HbA1c -0.55% (PMID 24635480); 10 RCTs (n=509; PMID 33783683) showed only HbA1c significance, with null FPG and lipids.",
  "pk_liver_fr": "Une seule étude PK humaine (n=6, 3H/3F ; PMID 15564651) a mesuré l'excrétion urinaire sur 48 h après 200 µg de Cr oral : CrHis 3 670 ± 338 ng/j contre 2 082 ± 201 ng pour le CrPic (base 256 ± 48 ng/j), soit ~1,76x plus. La stabilité est maintenue >2 ans seule, mais certains complexes mélangés à l'amidon perdent presque toute absorption en 1 mois. Limite majeure : pas d'AUC plasmatique ni de rétention tissulaire mesurée. En général (PMID 30032219), le Cr(III) alimentaire est absorbé à ~1 % par diffusion passive, circule lié à la transferrine et entre dans les tissus par endocytose. Aucune clairance de premier passage hépatique humaine spécifique au CrHis n'est publiée ; l'élimination majeure du Cr absorbé est rénale.",
  "pk_liver_en": "Only one human PK study (n=6, 3M/3F; PMID 15564651) assessed 48 h urinary Cr excretion after 200 µg oral Cr: CrHis rose from basal 256 ± 48 to 3,670 ± 338 ng/d versus 2,082 ± 201 ng for CrPic (~1.76x higher proxy excretion). Standalone stability lasted >2 yr, whereas mixing some Cr complexes with starch blocked absorption within 1 mo. Key caveat: no plasma AUC or tissue retention was measured. Generally (PMID 30032219), dietary Cr(III) shows ~1% passive absorption, circulates bound to transferrin, and enters tissues via endocytosis. Human hepatic first-pass clearance for CrHis is uncharacterized; absorbed Cr(III) is cleared primarily by the kidneys.",
  "pmids": [
    "15564651",
    "28194093",
    "32730903",
    "33783683",
    "24635480",
    "30032219",
    "38084146",
    "9562138"
  ],
  "refs": [
    {
      "label": "Anderson et al. (2004) — CrHis human absorption (PMID 15564651)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15564651/"
    },
    {
      "label": "Ziegenfuss et al. (2017) — ACr/whey crossover (PMID 28194093)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28194093/"
    },
    {
      "label": "Asbaghi et al. (2020) — 28-RCT T2DM meta-analysis (PMID 32730903)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32730903/"
    },
    {
      "label": "Vincent (2018) — Chromium review, Adv Nutr (PMID 30032219)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30032219/"
    },
    {
      "label": "NIH ODS — Chromium Fact Sheet (Health Professionals)",
      "url": "https://ods.od.nih.gov/factsheets/Chromium-HealthProfessional/"
    },
    {
      "label": "EFSA NDA Panel (2014) — DRV for chromium (EFSA J 12:3845)",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/3845"
    }
  ]
}
```