<!-- task_key=supplement_evidence_audit:fenugreek | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Fenugreek (*Trigonella foenum-graecum*)

**Verdict:** `TIER_2` (Moderate / Subgroup-Specific Human RCT Evidence) | **Category:** `cardio`

## 1. Human Clinical Evidence vs. Preclinical Hype

### Cardiometabolic / Glycemic Control (Primary Human Domain)
Meta-analyses consistently show modest-to-moderate glycemic gains **in hyperglycemic cohorts (T2DM and prediabetes)**:
- **Chehregosha et al. (2025, PMID: 41509111)** — 26 RCTs: lowered FBG (WMD -16.75 mg/dL, 95% CI -23.36 to -10.15), 2hPPG (-22.28 mg/dL, I²=95.1%), HbA1c (-0.63; *caveat:* abstract misprints unit as mg/dL and duplicates -22.28 for HOMA-IR), and insulin (SMD -0.42, p=0.026); HOMA-IR NS (p=0.061).
- **Vajdi et al. (2024, PMID: 39286181)** — 19 T2DM studies: lowered FPG (20.32 mg/dL), HbA1c (0.54%), HOMA-IR (0.36), TC (33.10 mg/dL), LDL-C (29.14 mg/dL), BMI (0.73 kg/m²), and raised HDL-C (+5.68 mg/dL); TG, insulin, weight NS (*note:* abstract drops some minus signs).
- **Kim et al. (2023, PMID: 37762302)** — 10 RCTs (n=706): improved FBG, 2-hPG, HbA1c, TC, TG, and HDL-C; HOMA-IR, LDL-C, and BMI NS; no hepatic/renal toxicity or severe AEs.
- **Earlier syntheses:** Neelakantan et al. (2014, PMID: 24438170; 10 trials: FBG -0.96 mmol/L, I²=80%; HbA1c -0.85%) and Shabil et al. (2023, PMID: 36837450; 14 trials, n=894: HbA1c -0.88%, FBG/PPG NS).
- **Healthy adults / MASLD:** Crossover pilot (Saeed et al., 2026, PMID: 42738984; n=18) showed 7.5% sprouted fenugreek flatbread lowered postprandial glucose/insulin. A MASLD NMA (Xie et al., 2026, PMID: 42871022; 32 RCTs, n=2,053) ranked fenugreek favorably for CAP (SUCRA 79.07%) and steatosis % (86.97%), warranting direct trials.

### Androgenic / Body Composition (Weak-to-Mixed)
- **Isenmann et al. (2023, PMID: 37253363)** — 7 studies (n=449; 378M, 71F): small male total T gain (SMD 0.32, 95% CI 0.09–0.55); free T (0.24), lean mass (0.19), fat mass (-0.19), and leg press (0.22) all crossed zero.
- **Lee-Ødegård et al. (2024, PMID: 39288153)** — 12-wk DB-RCT (n=95 men, 40–80 y, TrigozimR 600–1800 mg/d): plasma total T and FTI rose vs. baseline but **NS vs. placebo** (p=0.122, p=0.059); salivary T rose vs. placebo (+37.2%, p=0.042); no subjective effects.

### Lactation (Galactagogue)
- **Khan et al. (2018, PMID: 29193352)** — NMA (5 studies, n=122 treated): modest supply gain vs. placebo (WMD +11.11, 95% CI 6.77–15.46), inferior to *Coleus amboinicus* and palm date. **LactMed (PMID: 30000838)** notes conflicting reviews, possible psychological effect, and limited infant safety data.

## 2. Oral Bioavailability, First-Pass Metabolism & QC
- **4-hydroxyisoleucine (4-HIL):** Only fraction with recent human PK (Velpandian et al., 2025, PMID: 40686357; n=12 healthy adults, 150 mg 4-HIL as extract tablet): two-compartment absorption (Tmax 0.5 h, Cmax 2.42 ± 0.61 µg/mL; literature EC50 1.50 ± 0.31 µg/mL); simulated 450 mg/d kept levels above EC50 >18 h.
- **Galactomannan:** Zero systemic bioavailability; forms a viscous luminal hydrogel slowing carbohydrate/lipid absorption and acting as a delivery matrix (FenuMat® OECD 423/408 rat toxicity LD50 >2000 mg/kg; Ganesh et al., 2026, PMID: 42948346).
- **Trigonelline & diosgenin:** Water-soluble trigonelline absorbs well preclinically; lipophilic diosgenin has low, erratic oral exposure. No dedicated human Phase II glucuronidation/sulfation mass-balance trial exists for whole extracts.
- **Standardization gap:** HILIC LC-MS/MS QC found **half of commercial products contained <0.05% 4-HIL** (Gowtham et al., 2022, PMID: 35044107).

## 3. Upper Limits, LiverTox & Drug Interactions
- **Limits:** No EFSA or NIH ODS tolerable upper intake level (UL); FDA GRAS solely as flavoring. EMA/HMPC lists 295 mg dry extract BID (590 mg/d) for temporary appetite loss in adults; not recommended **under 18 y** or **in pregnancy**.
- **LiverTox:** NBK548826 assigns **Score E** (unlikely direct hepatotoxin). One case report described grade III ribociclib hepatotoxicity exacerbated by concurrent fenugreek (Al Harrak et al., 2025, PMID: 40388649).
- **Key risks:** **Contraindicated in pregnancy** above food amounts (human/animal teratogenicity, anti-implantation, abortifacient saponins; Ouzir et al., 2016, PMID: 27498339; NCCIH). **Warfarin:** elevated INR confirmed on rechallenge with boldo-fenugreek (Lambert & Cormier, 2001, PMID: 11310527). Hypoglycemic additivity with antidiabetics; peanut/chickpea cross-allergy; GI upset and maple-syrup odor (sotolon).

```json
{
  "id": "fenugreek",
  "tier": 2,
  "category": "cardio",
  "name_fr": "Fenugrec (Trigonella foenum-graecum)",
  "name_en": "Fenugreek (Trigonella foenum-graecum)",
  "subtitle_fr": "Baisses modérées de l'HbA1c et de la glycémie chez les sujets hyperglycémiques ; effets androgéniques modestes, hétérogénéité élevée et contre-indication grossesse.",
  "subtitle_en": "Moderate HbA1c and blood glucose reductions in hyperglycemic adults; small mixed testosterone effects, high trial heterogeneity, and contraindicated in pregnancy.",
  "verdict_fr": "Palier 2 (preuves modérées / spécifiques à un sous-groupe). Les méta-analyses récentes (jusqu'à 26 ECR) confirment des baisses modérées de l'HbA1c (-0,54 % à -0,88 %) et de la glycémie à jeun/postprandiale surtout dans le diabète de type 2 et le prédiabète. En revanche, l'hétérogénéité inter-essais reste très élevée (I² jusqu'à 95 %), la qualité méthodologique inégale, les bénéfices sur la testostérone modestes et discordants face au placebo, et la standardisation commerciale défaillante. Le potentiel tératogène et les interactions médicamenteuses écartent le Palier 1.",
  "verdict_en": "Tier 2 (moderate / subgroup-specific evidence). Updated meta-analyses (up to 26 RCTs) report moderate reductions in HbA1c (-0.54% to -0.88%) and fasting/postprandial glucose primarily in type 2 diabetes and prediabetes. However, between-trial heterogeneity is very high (I² up to 95%), methodological quality is uneven, testosterone effects are small and inconsistent versus placebo, and commercial standardization is unreliable. Teratogenic risk in pregnancy and drug interactions preclude Tier 1.",
  "profile_fr": "Graine de légumineuse (Fabaceae) utilisée en épice et en phytothérapie métabolique. Ses quatre fractions bioactives majeures ont des profils très distincts : fibres solubles galactomannanes (visqueuses, non absorbées, ralentissant l'absorption glucidique et lipidique), 4-hydroxyisoleucine (4-HIL, acide aminé atypique insulinosécréteur), trigonelline (alcaloïde pyridinique hydrosoluble) et saponines stéroïdiennes dont la diosgénine et la protodioscine (très peu solubles). Les effets métaboliques ne s'appliquent pas uniformément à tous les extraits.",
  "profile_en": "Legume seed (Fabaceae) used as a culinary spice and metabolic botanical. Its four main bioactive fractions act through distinct pathways: soluble galactomannan fiber (non-absorbed viscous hydrogel slowing carbohydrate and lipid uptake), 4-hydroxyisoleucine (4-HIL, atypical glucose-dependent insulinotropic amino acid), trigonelline (water-soluble pyridine alkaloid), and steroidal saponins including diosgenin and protodioscin (poorly water-soluble). Clinical effects vary markedly across seed vs. extract matrices.",
  "dose_form_fr": "Aucune dose universelle standardisée n'est fixée pour la santé métabolique. La monographie européenne EMA/HMPC retient 295 mg d'extrait sec deux fois par jour (590 mg/j) pour la perte d'appétit temporaire chez l'adulte. En pharmacocinétique humaine, une simulation portant sur la 4-HIL suggère que 450 mg/j (ex. 150 mg ×3 ou 225 mg ×2) maintient la concentration au-dessus de l'EC50 (>18 h), tandis que les essais glycémiques emploient des poudres de graines à doses bien plus élevées ou des extraits hydroalcooliques variables. Attention : la moitié de produits commerciaux testés contenait <0,05 % de 4-HIL.",
  "dose_form_en": "No universal standardized dose exists for metabolic aging outcomes. The EMA/HMPC herbal monograph lists 295 mg dry extract twice daily (590 mg/day) for temporary loss of appetite in adults. In human 4-HIL pharmacokinetic modeling, 450 mg/day (e.g., 150 mg TID or 225 mg BID) sustained simulated plasma levels above EC50 (>18 h), whereas glycemic RCTs vary widely from standardized extracts to multi-gram seed powders. Quality control is critical: half of commercial supplements tested contained <0.05% 4-HIL.",
  "safety_fr": "Aucune limite supérieure officielle (UL) n'est établie par l'EFSA ni par le NIH ODS ; statut FDA GRAS uniquement comme aromatisant. LiverTox (NBK548826) attribue le score E (atteinte hépatique cliniquement apparente improbable), bien qu'un cas ait décrit une hépatotoxicité grade III sous ribociclib exacerbée par le fenugrec. Effets fréquents : troubles digestifs (diarrhée, nausées, flatulences), odeur urinaire/sudorale de sirop d'érable (sotolon) et allergies croisées (arachide, pois chiche). Contre-indiqué pendant la grossesse (tératogénicité/effet abortif) et non recommandé avant 18 ans (EMA). Interactions : hypoglycémiants (risque d'hypoglycémie) et warfarine (hausse de l'INR).",
  "safety_en": "No formal EFSA or NIH ODS tolerable upper intake level (UL) is established; FDA designates it GRAS solely as a flavoring. NIH LiverTox (NBK548826) assigns Likelihood Score E (unlikely cause of clinically apparent liver injury), though a case report described exacerbated grade III ribociclib hepatotoxicity with concurrent fenugreek use. Common adverse effects include diarrhea, nausea, bloating, maple-syrup body/urine odor (sotolon), and peanut/chickpea cross-allergy. Contraindicated in pregnancy above food amounts (teratogenic/abortifacient risk) and not recommended under 18 (EMA). Interactions: antidiabetics (hypoglycemia) and warfarin (elevated INR).",
  "human_evidence_fr": "Glycémie/lipides (DT2/prédiabète) : Chehregosha 2025 (26 ECR) note des baisses de glycémie à jeun (-16,75 mg/dL), postprandiale à 2 h (-22,28 mg/dL, I² = 95,1 %) et d'HbA1c (-0,63 ; unité imprimée mg/dL par erreur), HOMA-IR NS. Vajdi 2024 (19 études DT2) observe baisses d'HbA1c (-0,54 %), FPG (-20,32 mg/dL), TC/LDL-C et hausse du HDL-C ; Kim 2023 (10 ECR, n = 706) confirme glycémie/HbA1c mais HOMA-IR et LDL-C NS. Testostérone : Isenmann 2023 (7 études, n = 449) montre un faible gain total (SMD 0,32), fraction libre et force NS ; un ECR 2024 (n = 95 hommes) ne montre pas d'écart plasmatique vs placebo (salive +37,2 %, p = 0,042). Lactation : NMA 2018 (n = 122) modeste, preuves limitées selon LactMed.",
  "human_evidence_en": "Glycemia/lipids (T2DM/prediabetes): Chehregosha 2025 (26 RCTs) reports reduced FBG (-16.75 mg/dL), 2hPPG (-22.28 mg/dL, I² = 95.1%), and HbA1c (-0.63; unit misprinted as mg/dL in abstract), with non-significant HOMA-IR. Vajdi 2024 (19 T2DM studies) reports lower HbA1c (-0.54%), FPG (-20.32 mg/dL), TC/LDL-C, and higher HDL-C; Kim 2023 (10 RCTs, n = 706) confirms glycemic/HbA1c gains but non-significant HOMA-IR and LDL-C. Testosterone: Isenmann 2023 (7 studies, n = 449) finds a small total T effect (SMD 0.32) with non-significant free T and strength. A 2024 12-week RCT (n = 95 men) showed no plasma T difference vs. placebo (saliva T +37.2%, p = 0.042). Lactation: 2018 NMA (n = 122) shows modest supply gain, while LactMed notes mixed reviews and limited infant safety data.",
  "pk_liver_fr": "Pharmacocinétique humaine très fragmentée : seule la 4-HIL dispose de données cliniques récentes (Velpandian 2025, n = 12 volontaires sains, 150 mg de 4-HIL en comprimé d'extrait) montrant une absorption rapide (Tmax 0,5 h, Cmax 2,42 ± 0,61 µg/mL) selon un modèle bicompartimental. Les galactomannanes ont une biodisponibilité systémique nulle et agissent localement en hydrogel luminal (utilisé aussi comme excipient biodisponible type FenuMat®). La trigonelline est hydrosoluble et bien absorbée (modèles animaux), tandis que la diosgénine présente une faible exposition orale du fait de sa lipophilie. Aucun essai humain de bilan massique de métabolisme hépatique de phase II (glucuronidation/sulfatation) n'est documenté pour l'extrait total.",
  "pk_liver_en": "Human pharmacokinetic data remain fragmented: only 4-HIL has recent clinical characterization (Velpandian 2025, n = 12 healthy adults, 150 mg 4-HIL in extract tablet), showing rapid absorption (Tmax 0.5 h, Cmax 2.42 ± 0.61 µg/mL) fitting a two-compartment model. Galactomannan fiber has zero systemic bioavailability, acting locally as a viscous luminal hydrogel (also leveraged as a self-emulsifying carrier matrix such as FenuMat®). Trigonelline is water-soluble and well absorbed in animal models, whereas lipophilic diosgenin exhibits low, erratic oral bioavailability. No dedicated human Phase II glucuronidation/sulfation mass-balance trial has been published for whole fenugreek extracts.",
  "pmids": [
    "41509111",
    "39286181",
    "37762302",
    "37253363",
    "39288153",
    "29193352",
    "27498339",
    "40686357"
  ],
  "refs": [
    {
      "label": "Chehregosha et al. (2025) — 26 RCTs glycemic meta-analysis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41509111/"
    },
    {
      "label": "Vajdi et al. (2024) — T2DM glycemic & lipid meta-analysis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39286181/"
    },
    {
      "label": "Isenmann et al. (2023) — Testosterone & anabolic meta-analysis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37253363/"
    },
    {
      "label": "Velpandian et al. (2025) — Human 4-HIL oral PK (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40686357/"
    },
    {
      "label": "NIH LiverTox — Fenugreek (NBK548826, Score E)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548826/"
    },
    {
      "label": "NIH NCCIH — Fenugreek Safety & Clinical Overview",
      "url": "https://www.nccih.nih.gov/health/fenugreek"
    }
  ]
}
```