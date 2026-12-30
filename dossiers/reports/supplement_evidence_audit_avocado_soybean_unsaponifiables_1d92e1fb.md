<!-- task_key=supplement_evidence_audit:avocado_soybean_unsaponifiables | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Avocado-Soybean Unsaponifiables (ASU)

**Verdict:** `TIER_3` (Limited, heterogeneous evidence — modest short-term knee OA relief; unproven structural or aging benefit)
**Category:** `inflammation` | **Standardized Dose:** 300 mg/day (1:2 avocado:soybean, Piascledine-type)

## 1. Identity & Mechanism
ASU concentrates the non-saponifiable fraction (phytosterols: beta-sitosterol, campesterol, stigmasterol; tocopherols; squalene; aliphatic alcohols) of avocado and soybean oils (1:2 ratio: 100 mg + 200 mg). Preclinical reviews (Salehi 2020, PMID: 31940989) note suppression of IL-1, IL-6, IL-8, TNF, PGE2, and MMP-2/3/13 alongside higher TIMP-1, TGF-beta, collagen, and aggrecan, though in vitro doses exceed typical human systemic levels.

## 2. Human Clinical Evidence
- **Symptomatic OA (Modest Knee Signal):**
  - **Christensen 2008 (*Osteoarthritis Cartilage*, PMID: 18042410):** 4 manufacturer-sponsored RCTs (n=664; 336 ASU 300 mg/d vs 328 placebo; mean 6 mo, range 3–12; 58.6% knee, 41.4% hip). Pain ES 0.39 (0.01–0.76, P=0.04; I²=83.5%); Lequesne ES 0.45 (0.21–0.70, P=0.0003; I²=61.0%); responder OR 2.19 (P=0.007; NNT=6 [4–21]).
  - **Simental-Mendía 2019 (*Int J Rheum Dis*, PMID: 31328413):** Overall VAS WMD -9.64 mm (-17.43 to -1.84, P=0.02; I²=92%). Knee OA subgroup improved (VAS -17.36 mm, P<0.0001, I²=87%; Lequesne -2.33, P<0.00001, I²=18%); **hip OA was non-significant**.
  - **Liu 2018 (*Br J Sports Med*, PMID: 29018060):** Across 69 RCTs (20 OA supplements), ASU showed short-term pain relief of **unclear clinical importance** and **no clinically important medium- or long-term effects**.
- **Structural Modification (Negative Primary Endpoints):**
  - **Lequesne 2002 (*Arthritis Rheum*, PMID: 11932878):** 2-yr hip OA RCT (n=163 enrolled, n=108 evaluable). Primary JSW loss NS (P=0.9); clinical scores NS. Only post-hoc baseline JSW ≤2.45 mm favored ASU (-0.43 vs -0.86 mm, P<0.01).
  - **ERADIAS / Maheu 2014 (*Ann Rheum Dis*, PMID: 23345601):** 3-yr hip OA RCT (n=399 randomized, n=345 FAS, 300 mg/d). **Primary endpoint failed:** JSW loss -0.638 vs -0.672 mm (P=0.72); no clinical gain. Secondary progressors (≥0.5 mm loss): 40% vs 50% (P=0.040).
- **Aging & Metabolism:** No human RCTs evaluate longevity, healthspan, frailty, cognition, or mortality. A small 3-month RCT in 14 obese adults (300 mg/d) showed no effect on insulin secretion or sensitivity.

## 3. Bioavailability, First-Pass & Interactions
No dedicated human PK trial assesses whole-extract ASU. Constituent phytosterols show **<5% intestinal absorption**, relying on mid-meal micellar uptake and chylomicron transport followed by active **ABCG5/G8 efflux** into gut lumen and bile. Minimal systemic exposure makes clinically relevant CYP2C9/CYP3A4 modulation unlikely. The unsaponifiable fraction largely excludes vitamin K, unlike crude soy oil; prudent INR monitoring remains advisable with warfarin.

## 4. Safety, LiverTox & Upper Limits
- **Tolerability:** RCT meta-analysis found placebo-like adverse events (RR 1.02, 0.83–1.25; I²=0%, PMID: 31328413). Honvo 2019 (*Drugs Aging*, PMID: 31073924) confirmed no excess AE odds for Piascledine, though all eligible trials permitted concomitant anti-OA drugs (e.g., NSAIDs). Post-marketing data (Honvo 2025, *Drugs*, PMID: 40095377; 59 studies, 7 SYSADOA) flagged mild **gastrointestinal events** most frequently.
- **Hepatotoxicity:** No high-likelihood LiverTox DILI rating exists. Very rare isolated transaminase, ALP, GGT, or bilirubin elevations are noted in Piascledine monographs; stop and evaluate liver enzymes if jaundice or right-upper-quadrant pain develops.
- **Regulation:** Neither EFSA nor NIH sets an ASU UL (EFSA caps added plant sterols at 3 g/day). In France, Piascledine 300 mg holds ANSM pharmacy status, but HAS rated SMR *insuffisant* (2013), ending reimbursement. Avoid in pregnancy, lactation, under 18, and soy/avocado allergy.

## 5. Verdict Rationale (`TIER_3`)
ASU is a low-risk, slow-acting adjunct for a cautious 3-month knee OA trial. Manufacturer-funded pivotal RCTs, high heterogeneity, unclear clinical importance (*Br J Sports Med* 2018), negative primary hip OA/structural endpoints, <5% sterol absorption, and zero aging RCTs keep it firmly at `TIER_3`.

```json
{
  "id": "avocado_soybean_unsaponifiables",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Insaponifiables d'avocat et de soja (IAS)",
  "name_en": "Avocado-Soybean Unsaponifiables (ASU)",
  "subtitle_fr": "Extrait lipidique 1:2 (type Piasclédine) — signal symptomatique modeste dans la gonarthrose, sans preuve sur le vieillissement.",
  "subtitle_en": "1:2 lipid extract (Piascledine-type) — modest symptomatic knee OA signal, unproven for structural protection or aging.",
  "verdict_fr": "Niveau 3 — Preuves limitées et hétérogènes. À 300 mg/j, les IAS apportent une diminution modeste de la douleur et de l'indice de Lequesne à court terme dans la gonarthrose, mais les essais clés sont souvent financés par le fabricant, très hétérogènes et d'importance clinique incertaine selon Br J Sports Med (2018). Aucun bénéfice n'est démontré dans la coxarthrose symptomatique ni sur les critères radiographiques principaux à 2–3 ans. La HAS (France) a jugé le SMR insuffisant en 2013. Aucun essai humain de longévité ou de vieillissement biologique n'existe.",
  "verdict_en": "Tier 3 — Limited, heterogeneous evidence. At 300 mg/day, ASU shows modest short-term pain and Lequesne reductions in knee osteoarthritis, yet core RCTs are largely manufacturer-sponsored, highly heterogeneous (I² up to 92%), and rated of unclear clinical importance by Br J Sports Med (2018). No symptomatic benefit is established in hip OA, and primary structural joint-space endpoints failed at 2 and 3 years. France's HAS rated its clinical benefit insufficient (2013). No human longevity or aging-biomarker trials exist.",
  "profile_fr": "Les IAS regroupent la fraction non saponifiable des huiles d'avocat et de soja au ratio standardisé 1:2 (100 mg + 200 mg dans Piasclédine 300 mg). Ils contiennent principalement des phytostérols (bêta-sitostérol, campestérol, stigmastérol), des tocophérols, du squalène et des alcools aliphatiques. En modèles précliniques et in vitro, ils modulent des médiateurs pro-inflammatoires et cataboliques articulaires (IL-1, IL-6, IL-8, TNF, PGE2, MMP-2/3/13) tout en stimulant TIMP-1, le TGF-bêta, le collagène et l'aggrécane. Cet effet lent explique un délai clinique observé autour de 2 mois.",
  "profile_en": "ASU concentrates the non-saponifiable fraction of avocado and soybean oils in a standardized 1:2 ratio (100 mg + 200 mg in Piascledine 300 mg). Main constituents include phytosterols (beta-sitosterol, campesterol, stigmasterol), tocopherols, squalene, and aliphatic alcohols. In vitro and preclinical studies report inhibition of pro-inflammatory and catabolic cartilage pathways (IL-1, IL-6, IL-8, TNF, PGE2, MMP-2/3/13) alongside higher TIMP-1, TGF-beta, collagen, and aggrecan expression. Clinically, it acts slowly with symptom onset typically delayed ~2 months.",
  "dose_form_fr": "Posologie clinique de référence : 300 mg/jour en une gélule (100 mg d'insaponifiables d'avocat + 200 mg de soja), standardisée dans Piasclédine 300 mg (statut AMM/pharmacie en France, non remboursé). Prendre au milieu d'un repas avec un grand verre d'eau afin de limiter les régurgitations lipidiques odorantes et favoriser la dispersion micellaire. Essai thérapeutique généralement réévalué après 3 mois. Aucune donnée clinique solide ne justifie de dépasser 300 mg/j ni d'utiliser des extraits non standardisés en ratio 1:2.",
  "dose_form_en": "Reference clinical dose: 300 mg/day as a single capsule (100 mg avocado + 200 mg soybean unsaponifiables), matching the standardized 1:2 ratio of Piascledine 300 mg. Take mid-meal with a full glass of water to minimize fatty-odor regurgitation and support micellar dispersion. Symptom response is typically reassessed after 3 months. No robust human RCT supports exceeding 300 mg/day, and non-standardized OTC blends cannot be assumed bioequivalent to the proprietary Piascledine extract tested in pivotal trials.",
  "safety_fr": "Profil globalement proche du placebo dans les méta-analyses d'ECR (RR 1,02 ; IC 95 % 0,83–1,25). Les effets les plus fréquents en vie réelle sont digestifs (épigastralgies, diarrhées, régurgitations lipidiques) et de rares réactions d'hypersensibilité (soja, avocat). Aucune limite supérieure (UL) n'est fixée par l'EFSA ou le NIH pour les IAS ; par référence, l'EFSA plafonne les phytostérols alimentaires ajoutés à 3 g/j (très au-dessus des 300 mg/j d'IAS). Déconseillé chez la femme enceinte ou allaitante et avant 18 ans faute de données.",
  "safety_en": "Overall adverse-event rates mirror placebo in RCT meta-analyses (RR 1.02; 95% CI 0.83–1.25). Post-marketing cohorts most commonly report mild gastrointestinal events (epigastric discomfort, diarrhea, lipid regurgitation) and rare hypersensitivity reactions (soy/avocado allergy). Neither EFSA nor NIH establishes a formal Tolerable Upper Intake Level (UL) for ASU; for context, EFSA caps added dietary plant sterols at 3 g/day (far above 300 mg/day ASU). Avoid during pregnancy, breastfeeding, and under age 18 due to insufficient safety data.",
  "human_evidence_fr": "Christensen 2008 (4 ECR financés par le fabricant, n=664, 3–12 mois) rapporte une baisse de la douleur (ES 0,39 ; p=0,04 ; I²=83,5 %) et du Lequesne (ES 0,45 ; p=0,0003 ; NNT=6). Simental-Mendía 2019 confirme un gain dans la gonarthrose (EVA -17,36 mm, I²=87 % ; Lequesne -2,33) mais pas dans la coxarthrose. Toutefois, Liu 2018 (Br J Sports Med, 69 ECR) classe l'effet antalgique comme d'importance clinique incertaine à court terme et nul à moyen/long terme. En structure osseuse de hanche, les deux grands ECR échouent sur leur critère principal : Lequesne 2002 (n=108 évaluables, 2 ans, p=0,9) et ERADIAS/Maheu 2014 (n=345 FAS, 3 ans, perte d'interligne p=0,72 ; seuls les progresseurs ≥0,5 mm baissent : 40 % vs 50 %, p=0,040).",
  "human_evidence_en": "Christensen 2008 (4 manufacturer-funded RCTs, n=664, 3–12 mo) found modest pain (ES 0.39; P=0.04; I²=83.5%) and Lequesne gains (ES 0.45; P=0.0003; NNT=6). Simental-Mendía 2019 found knee OA benefits (VAS -17.36 mm, I²=87%; Lequesne -2.33) but none in hip OA. Crucially, Liu 2018 (Br J Sports Med, 69 OA RCTs) judged short-term pain relief of unclear clinical importance with no clinically important medium- or long-term effects. Both pivotal hip OA structural RCTs missed primary endpoints: Lequesne 2002 (2 yr, n=108, P=0.9) and ERADIAS/Maheu 2014 (3 yr, n=345 FAS, mean JSW loss P=0.72; secondary progressors ≥0.5 mm fell 40% vs 50%, P=0.040).",
  "pk_liver_fr": "Aucune étude pharmacocinétique humaine dédiée à l'extrait IAS complet n'est publiée. Ses phytostérols majoritaires (bêta-sitostérol, campestérol, stigmastérol) ont une absorption intestinale très faible (<5 %) et subissent un important efflux actif via les transporteurs ABCG5/G8 vers la lumière intestinale et la bile après transport lymphatique par chylomicrons. Le potentiel d'inhibition/induction des CYP (CYP2C9, CYP3A4) est jugé faible ; pauvre en vitamine K, l'extrait n'antagonise classiquement pas la warfarine (contrôle INR prudent par précaution). Les IAS ne figurent pas comme cause majeure de DILI dans LiverTox, mais de très rares élévations réversibles de transaminases, PAL, GGT ou bilirubine imposent une vigilance en cas de maladie hépatobiliaire.",
  "pk_liver_en": "No dedicated human PK/bioavailability trial characterizes whole ASU extract. Its dominant phytosterols (beta-sitosterol, campesterol, stigmasterol) display poor intestinal absorption (<5%), lymphatic chylomicron transport, and rapid intestinal/hepatic ABCG5/G8-mediated efflux into lumen and bile, limiting systemic exposure. Clinical evidence for CYP2C9/CYP3A4 inhibition or induction is lacking, and unlike whole soy or crude oils the unsaponifiable fraction largely excludes vitamin K (routine INR monitoring remains prudent with warfarin). ASU has no high-likelihood LiverTox DILI rating, though very rare transaminase, ALP, GGT, or bilirubin elevations warrant caution in hepatobiliary disease.",
  "pmids": [
    "31328413",
    "29018060",
    "18042410",
    "23345601",
    "11932878",
    "31073924",
    "40095377",
    "31940989"
  ],
  "refs": [
    {
      "label": "Simental-Mendía et al. (2019) — Int J Rheum Dis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31328413/"
    },
    {
      "label": "Liu et al. (2018) — Br J Sports Med",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29018060/"
    },
    {
      "label": "Christensen et al. (2008) — Osteoarthritis Cartilage",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18042410/"
    },
    {
      "label": "Maheu et al. (2014) — ERADIAS Hip OA RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23345601/"
    },
    {
      "label": "Honvo et al. (2025) — Drugs Post-marketing SR",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40095377/"
    },
    {
      "label": "ANSM — Base de données publique des médicaments",
      "url": "https://base-donnees-publique.medicaments.gouv.fr"
    }
  ]
}
```