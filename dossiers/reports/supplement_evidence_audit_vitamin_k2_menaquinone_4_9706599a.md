<!-- task_key=supplement_evidence_audit:vitamin_k2_menaquinone_4 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Vitamin K2 (Menaquinone-4 / MK-4)

**Verdict: TIER_3** (Weak/Mixed Human Evidence; Major OTC Dose Gap)
**Category:** `cardio` (bone-vascular calcium axis; human RCTs mainly test bone/osteoporosis, not CVD events)

## 1. Executive Assessment
Menaquinone-4 (MK-4, menatetrenone) is sold OTC for bone strength, vascular health, and aging. Human evidence splits sharply by **dose** and **endpoint quality**. Japan prescribes menatetrenone at **45 mg/day** (15 mg TID) for osteoporosis, whereas typical OTC supplements supply **45-1,500 mcg/day** (30x-1,000x lower). Nutritional oral doses do not raise serum MK-4; at 45 mg/day, large RCTs failed primary endpoints for vertebral fractures and hepatocellular carcinoma (HCC) recurrence. No large RCT proves OTC MK-4 prevents arterial calcification, CVD events, or mortality.

## 2. Oral Bioavailability & Hepatic First-Pass Kinetics
- **Negligible serum rise at OTC doses:** In healthy Japanese women (Sato et al., 2012; PMID 23140417), a single **420 mcg MK-4** breakfast dose was **undetectable in serum** at all time points, and **60 mcg/day for 7 days** failed to raise serum MK-4 (unlike MK-7: peak 6 h, detectable to 48 h, accumulated).
- **Fat-dependent absorption at high doses:** In 18 healthy men given single-dose **15 mg menatetrenone** (Uematsu et al., 1996; PMID 8877895), AUC0-24 rose nearly 3-fold with meal fat: 371 +/- 194 (8.8 g), 485 +/- 150 (20.0 g), and 1,024 +/- 341 ng*h/mL (34.9 g), plateauing above ~35 g fat (991 +/- 392 vs 1,027 +/- 389 at 53.8 g vs 34.9 g; n=12). Lunch 5 h post-dose caused a second peak, consistent with lipid-driven lymphatic absorption.
- **Rapid clearance:** Compared with long-chain MK-7, MK-4 clears rapidly via chylomicron uptake and hepatic clearance, limiting extrahepatic exposure at low OTC doses.

## 3. Human RCT & Meta-Analysis Evidence
- **1.5 mg/day (upper OTC range):** 12-month DB-RCT in 48 healthy postmenopausal Japanese women (n=24/group; Koitaya et al., 2014; PMID 23702931) lowered serum ucOC and pentosidine and prevented forearm BMD loss vs control. Small sample; no fracture or vascular endpoints.
- **45 mg/day, 3-year Western RCT:** In 325 postmenopausal women (Knapen et al., 2007; PMID 17287908), MK-4 did **not** improve DXA-BMD, though BMC, femoral neck width, and hip bone strength indices were maintained vs placebo.
- **45 mg/day Phase IV RCT (OF Study):** In 4,378 osteoporotic postmenopausal women (open-label, blinded evaluation; calcium n=2,193 vs calcium + MK-4 n=2,185; Inoue et al., 2009; PMID 19082528), the **primary endpoint failed**: 36-month new vertebral fractures did not differ in either no-fracture (n=2,986) or prior-fracture (n=1,392) strata. 48-month clinical fractures were also non-significant. Post-hoc benefit appeared only with >=5 baseline fractures; adverse events/reactions were more frequent with combined therapy.
- **Integrity-Audited Meta-Analysis:** Mott et al. (2019; PMID 31076817) pooled 36 oral vitamin K RCTs after flagging integrity concerns in earlier Japanese trials. Vertebral fractures showed no benefit (**OR 0.96, 95% CI 0.83-1.11**); clinical fractures (OR 0.72, 95% CI 0.55-0.95) attenuated in low-risk-of-bias trials (**OR 0.76, 95% CI 0.58-1.01**). Modest lumbar BMD gains also attenuated excluding high-RoB trials.
- **HCC Recurrence (Null DB-RCT):** In 548 patients post-curative HCC treatment (placebo n=181, 45 mg/d n=182, 90 mg/d n=185; Yoshida et al., 2011; PMID 21574174), stopped early for futility (**HR 1.150, 95% CI 0.843-1.570, one-sided P=0.811**).
- **Cardiovascular Endpoints:** No large RCT confirms oral MK-4 prevents arterial calcification, CVD events, or mortality.

## 4. Upper Limits, LiverTox & Drug Interactions
- **EFSA (2017; PMID 32625486):** No UL established; adult AI set for **phylloquinone (K1) only** (1 mcg/kg/day; 70 mcg/day). Menaquinone data deemed insufficient for DRVs.
- **NIH ODS:** No UL established; US adult AIs are 120 mcg/day (men) and 90 mcg/day (women).
- **LiverTox (NBK548213):** Natural vitamin K forms (K1 and menaquinones) are not linked to clinically apparent DILI or enzyme elevations at nutritional or therapeutic doses.
- **Interactions:** Direct antagonism of **vitamin K antagonists (warfarin, acenocoumarol, phenprocoumon)** destabilizes INR and raises thrombosis risk; avoid unmonitored OTC MK-4 on VKAs. Bile-acid sequestrants and orlistat impair absorption.

## 5. Bottom Line
MK-4 is liver-safe and engages osteocalcin carboxylation at 1.5 mg/day, but undetectable low-dose serum levels, null Phase IV fracture and HCC RCTs at 45 mg/day, and absent CV hard-endpoint trials preclude routine OTC longevity or vascular use (**Tier 3**).

```json
{
  "id": "vitamin_k2_menaquinone_4",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Vitamine K2 (Ménaquinone-4 / MK-4)",
  "name_en": "Vitamin K2 (Menaquinone-4 / MK-4)",
  "subtitle_fr": "Écart de dose OTC/clinique majeur : biodisponibilité sérique quasi nulle à faible dose, essais de phase IV négatifs à 45 mg/j et aucun essai CV dur.",
  "subtitle_en": "Major OTC-to-clinical dose gap: undetectable serum rise at nutritional doses, null Phase IV trials at 45 mg/d, and no hard cardiovascular RCT outcomes.",
  "verdict_fr": "Niveau 3 (preuves humaines faibles et mitigées). À doses OTC courantes (60-420 mcg/j), la MK-4 n'élève pas la concentration sérique. À 45 mg/j (médicament sur ordonnance au Japon), les grands essais sur les fractures vertébrales et la récidive de CHC ont échoué. Aucune preuve humaine solide pour la calcification artérielle ou la longévité.",
  "verdict_en": "Tier 3 (weak and mixed human evidence). Typical OTC doses (60-420 mcg/d) fail to raise serum MK-4 levels. Even at the Japanese prescription dose of 45 mg/d, landmark RCTs for vertebral fractures and HCC recurrence missed their primary endpoints. No robust human evidence supports arterial calcification prevention or longevity claims.",
  "profile_fr": "La ménaquinone-4 (MK-4, ou ménatétrénone) est une forme liposoluble de vitamine K2 agissant comme cofacteur de la γ-carboxylation de protéines dépendantes de la vitamine K (ostéocalcine osseuse, protéine matricielle Gla vasculaire). Commercialisée sans ordonnance pour la santé osseuse et cardiovasculaire, elle est classée ici dans l'axe cardio (calcification vasculaire), bien que l'essentiel des essais cliniques humains porte sur l'ostéoporose et le carcinome hépatocellulaire (CHC). Contrairement à la MK-7 à longue chaîne, sa demi-vie plasmatique est courte et son usage thérapeutique historique au Japon repose sur des doses pharmacologiques (45 mg/j) sans commune mesure avec les compléments alimentaires classiques (souvent 45 à 1 000 mcg/j).",
  "profile_en": "Menaquinone-4 (MK-4, or menatetrenone) is a fat-soluble vitamin K2 vitamer acting as a cofactor for γ-carboxylation of vitamin K-dependent proteins (bone osteocalcin and vascular matrix Gla protein). Marketed OTC for bone and arterial aging, it is indexed under cardio for the bone-vascular calcium axis, although most human RCTs evaluate osteoporosis and hepatocellular carcinoma (HCC). Unlike long-chain MK-7, MK-4 has a short plasma half-life, and its prescription use in Japan relies on pharmacological dosing (45 mg/day) far above typical dietary supplements (commonly 45-1,000 mcg/day).",
  "dose_form_fr": "Compléments OTC : souvent 45 à 1 500 mcg/j de MK-4, mais seuls 1,5 mg/j disposent d'un petit essai randomisé (biomarqueurs osseux). Traitement japonais de l'ostéoporose : 45 mg/j (15 mg × 3/j, statut médicament). À prendre impérativement au cours d'un repas riche en lipides : à 15 mg, l'AUC0-24 augmente nettement jusqu'à ~35 g de graisses par repas (Uematsu 1996). Aucun apport recommandé spécifique à la MK-4 : l'EFSA fixe un apport satisfaisant (AS) de 70 mcg/j pour la phylloquinone (K1) seule (NIH : 120 mcg/j homme, 90 mcg/j femme).",
  "dose_form_en": "OTC supplements typically provide 45-1,500 mcg/day of MK-4, yet human RCT evidence near this range exists only at 1.5 mg/day for bone biomarkers. Japanese osteoporosis prescribing uses 45 mg/day (15 mg three times daily; prescription drug). Take with a fat-containing meal: after 15 mg, plasma AUC0-24 rises sharply with dietary fat up to ~35 g/meal (Uematsu 1996). Neither EFSA nor NIH sets MK-4-specific targets; EFSA's adult AI is 70 mcg/day for phylloquinone (K1) only, and NIH AIs are 120 mcg/day (men) and 90 mcg/day (women).",
  "safety_fr": "Tolérance hépatique favorable : selon LiverTox (NBK548213), les formes naturelles de vitamine K (K1 et ménaquinones) ne sont pas associées à des lésions hépatiques cliniquement apparentes ni à une élévation des transaminases aux doses nutritionnelles ou thérapeutiques. Aucune limite supérieure de sécurité (UL) n'est fixée par l'EFSA ni par le NIH. L'étude OF (45 mg/j + calcium vs calcium seul) a toutefois rapporté davantage d'effets indésirables dans le groupe combiné. Interaction majeure : antagonisme direct des antivitamines K (warfarine, acénocoumarol, phenprocoumone) avec déstabilisation de l'INR et risque thrombotique. Les séquestrants d'acides biliaires et l'orlistat réduisent son absorption.",
  "safety_en": "Hepatic safety is favorable: per LiverTox (NBK548213), natural vitamin K forms (K1 and menaquinones) are not known to cause clinically apparent liver injury or serum enzyme elevations at standard nutritional or therapeutic doses. Neither EFSA nor NIH has established a Tolerable Upper Intake Level (UL). However, the large OF study (45 mg/d + calcium vs calcium alone) reported more adverse events in the combined group. Major interaction: direct antagonism of vitamin K antagonists (warfarin, acenocoumarol, phenprocoumon), destabilizing INR and raising thrombosis risk. Bile-acid sequestrants and orlistat may impair absorption.",
  "human_evidence_fr": "Preuves faibles et discordantes. À 1,5 mg/j (n=48, 12 mois ; Koitaya 2014), la MK-4 baisse l'ucOC et la pentosidine et préserve la DMO de l'avant-bras, sans données de fractures. À 45 mg/j sur 3 ans (n=325 ; Knapen 2007), DMO DXA inchangée mais indices de résistance de la hanche maintenus. Surtout, l'essai de phase IV OF (n=4 378 ; Inoue 2009) échoue sur son critère principal (fractures vertébrales à 36 mois ; bénéfice post-hoc si ≥5 fractures initiales). La méta-analyse de Mott 2019 (36 essais, post-alerte intégrité) ne confirme ni baisse des fractures vertébrales (OR 0,96 ; IC 95 % 0,83-1,11) ni effet significatif sur les fractures cliniques dans les essais fiables (OR 0,76 ; IC 95 % 0,58-1,01). Essai CHC négatif (n=548 ; Yoshida 2011, HR 1,150). Aucun essai CV dur.",
  "human_evidence_en": "Evidence is weak and inconsistent. At 1.5 mg/d (n=48, 12 mo; Koitaya 2014), MK-4 lowered ucOC and pentosidine and preserved forearm BMD without fracture outcomes. At 45 mg/d for 3 years (n=325; Knapen 2007), DXA-BMD was unchanged, though hip bone strength indices were maintained. Crucially, the Phase IV OF study (n=4,378; Inoue 2009) missed its primary endpoint (36-mo new vertebral fractures; post-hoc benefit only with >=5 baseline fractures). Mott et al.'s updated meta-analysis (2019; 36 RCTs, accounting for integrity concerns in prior trials) found no vertebral fracture reduction (OR 0.96, 95% CI 0.83-1.11) and non-significant clinical fractures in low-risk-of-bias trials (OR 0.76, 95% CI 0.58-1.01). A double-blind HCC recurrence RCT (n=548; Yoshida 2011) stopped early for futility (HR 1.150). No large RCT proves cardiovascular benefits for MK-4.",
  "pk_liver_fr": "Absorption orale lipodépendante limitée et clairance rapide. Chez des femmes japonaises saines (Sato 2012), une dose unique de 420 mcg de MK-4 au petit-déjeuner reste indétectable dans le sérum à tous les temps mesurés, et 60 mcg/j pendant 7 jours n'augmentent pas la MK-4 sérique (contrairement à la MK-7, détectable jusqu'à 48 h). À dose pharmacologique unique de 15 mg chez 18 hommes (Uematsu 1996), l'exposition plasmatique (AUC0-24) passe de 371 ± 194 ng·h/mL (repas à 8,8 g de lipides) à 485 ± 150 (20,0 g) et 1 024 ± 341 ng·h/mL (34,9 g), puis atteint un plateau au-delà de ~35 g de lipides (991 ± 392 vs 1 027 ± 389 à 53,8 g vs 34,9 g ; n=12), avec un second pic plasmatique déclenché par le déjeuner à +5 h. Captation hépatique rapide via les chylomicrons et clairance accélérée limitant l'exposition extrahépatique à faible dose OTC. Aucune hépatotoxicité documentée (LiverTox).",
  "pk_liver_en": "Oral MK-4 shows strongly fat-dependent absorption and rapid clearance. In healthy Japanese women (Sato 2012), a single 420 mcg breakfast dose of MK-4 was undetectable in serum at all time points, and 60 mcg/day for 7 days did not raise serum MK-4 (unlike MK-7, detectable to 48 h). After a single pharmacological 15 mg dose in 18 men (Uematsu 1996), AUC0-24 rose from 371 +/- 194 ng*h/mL (8.8 g fat meal) to 485 +/- 150 (20.0 g fat) and 1,024 +/- 341 ng*h/mL (34.9 g fat), plateauing above ~35 g fat (991 +/- 392 vs 1,027 +/- 389 at 53.8 g vs 34.9 g; n=12), with a secondary peak triggered by lunch 5 h post-dose. Rapid chylomicron-mediated hepatic uptake and short plasma residence constrain extrahepatic exposure at low OTC doses. No clinically apparent hepatotoxicity is documented (LiverTox).",
  "pmids": [
    "23140417",
    "8877895",
    "23702931",
    "17287908",
    "19082528",
    "31076817",
    "21574174",
    "32625486"
  ],
  "refs": [
    {
      "label": "NIH ODS — Vitamin K Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminK-HealthProfessional/"
    },
    {
      "label": "LiverTox (NIDDK) — Vitamin K (NBK548213)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548213/"
    },
    {
      "label": "EFSA NDA Panel (2017) — DRVs for Vitamin K",
      "url": "https://doi.org/10.2903/j.efsa.2017.4780"
    },
    {
      "label": "Mott et al. (2019) — Osteoporos Int Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31076817/"
    },
    {
      "label": "Inoue et al. (2009) — OF Study (n=4,378)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19082528/"
    },
    {
      "label": "Sato et al. (2012) — MK-4 vs MK-7 Bioavailability",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23140417/"
    }
  ]
}
```