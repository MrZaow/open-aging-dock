<!-- task_key=supplement_evidence_audit:heat_treated_bifidobacterium_animalis_cect_8145_bpl1 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Heat-Treated *Bifidobacterium animalis* CECT 8145 (BPL1 HT)

**Verdict:** `TIER_3` (Preliminary human evidence) | **Category:** `cardio`

## 1. Pre-Fetched PMID Filter
Both pre-fetched PMIDs are **veterinary studies**, not human RCTs:
- `PMID: 41117771` (2025, *J Anim Sci*): 90-day RCT in **36 adult cats** (`1x10^10` live/HT cells/d). Safe; no weight or cytokine treatment-by-day effect.
- `PMID: 39320367` (2024, *J Anim Sci*): 90-day RCT in **36 adult dogs**. Safe; lower fecal pH (p=0.0049) and higher propionate (p=0.043); no weight or glycemic/insulinemic change.

## 2. Human Clinical Evidence
Direct PubMed and ClinicalTrials.gov screening identified **one standalone adult RCT** of heat-treated BPL1, two confounded HT matrices, and separate live-strain RCTs:

| Trial / PMID | Form | N & Duration | Key Outcomes | Bias / Caveat |
| :--- | :--- | :--- | :--- | :--- |
| Pedret 2019 (`30262813`, `PMC6760601`) | Standalone HT capsule (121 °C, 30 min; `1x10^10` pre-inactivation CFU) vs live vs placebo | 135 randomized, 126 analyzed (HT n=44), 12 wk DB RCT | WC -1.84 cm, WHtR -0.011, CI -0.018 from baseline (p<0.05 vs placebo). **MRI VFA -7.01 cm² vs baseline (p<0.05), NOT significant vs placebo** (p=0.120; WC-adj p=0.086). DBP & HOMA-IR fell vs baseline only. | Female-only significance (66% women); higher fiber intake in HT arm (p=0.012); 5 Biopolis/ADM co-authors. |
| Companys 2022 (`35643872`, `NCT03630588`) | Surimi + HT + 370 mg omega-3 + 1.7 g inulin | n=120, 12 wk DB RCT | HOMA-IR -1.33, female PP -4.69 mmHg, lower 4-h TG rise (23.9 vs 49.0 mg/dL); insulin drop reported. | Confounded multi-ingredient food matrix. |
| Plaza-Diaz 2022 (`36615804`) | Infant formula + BPL1 HT | n=210 (70/arm), 12 mo | Normal WHO growth and GI tolerability; fewer general disorders vs standard formula. | Confounded pediatric matrix (safety only). |
| Jimenez-Ten Hoevel 2026 (`43095336`, `NCT05882149`) | **Live** chewing gum (`1x10^10` CFU/d) | n=113, 12 wk TB RCT | No MRI WC diff; MRI VAT/SAT -0.305 (p=0.022), lower hunger & TC/LDL-c/ApoB; stronger VAT drop in men (-16.9 cm²). | Live probiotic (not HT); opposite sex pattern vs Pedret 2019. |
| Amat-Bou 2020 (`33066107`, `NCT03548480`) | **Live** BPL1 | n=39 (35 completed), crossover | No total fat change; subgroup >4.5 yr (n=28) improved abdominal adiposity & fasting insulin. | Rare pediatric Prader-Willi cohort; live form. |
| Li 2026 (`41512635`) | Synbiotic (4 strains + inulin/FOS + botanical) | n=112, 12 wk DB RCT | DXA VAT reduced (p=0.048). | Multi-ingredient confounding. |

- **Systematic Review:** Eslami et al. 2024 (`PMID: 39461594`, 9 human + 40 animal studies) notes oral HT CECT 8145 appears safe with modest anthropometric signals, calling for higher-quality RCTs.
- **Unpublished Completed Trials:** `NCT04191525` (Phase II T2D, n=90) and `NCT07765394` (n=40) remain completed with `hasResults=False` on ClinicalTrials.gov.

## 3. Mechanism, PK / First-Pass & Aging Data
Cell-wall **lipoteichoic acid (LTA)** reduces fat storage via insulin/IGF-1 signaling in *C. elegans* (`PMID: 33620143`) and extends nematode lifespan/stress resistance (`PMID: 38136226`). **Zero human longevity, frailty, or mortality trials exist.** No human PK parameters (Cmax, Tmax, AUC, t1/2) have been measured; non-viable cells and macromolecular LTA act locally/luminally at the intestinal mucosal-immune interface before fecal clearance, with minimal portal absorption and zero expected hepatic CYP450 first-pass metabolism. In Pedret 2019, *Akkermansia* spp. rose far less with HT (+0.053%) than live cells (+0.584%).

## 4. Regulatory Limits, LiverTox & Safety
- **EFSA / NIH Limits:** *B. animalis* carries EFSA QPS status (`PMID: 40626197`, 2025 update). Neither EFSA nor NIH assigns a Tolerable Upper Intake Level (UL) to postbiotics (ISAPP definition: `PMID: 33948025`).
- **Safety Profile:** Thermal inactivation (121 °C, 30 min) prevents replication, live bacteremia, and plasmid transfer of antimicrobial resistance genes (flagged for unrelated live strain CNCM I-3993, `PMID: 41960172`).
- **LiverTox & DDIs:** NCBI Bookshelf LiverTox query found **no dedicated monograph** for *B. animalis* or BPL1 HT (index matches in `NBK547852` belonged to unrelated entries: tara flour, methenamine, turmeric). No documented hepatotoxicity or CYP450/warfarin interactions. Mild GI gas/bloating possible; caution in severely immunocompromised or central-line patients.

## 5. Verdict Rationale
Clean safety and plausible LTA/IGF-1 biology cannot substitute for clinical replication. Because standalone BPL1 HT has **only one small, ADM-co-authored RCT** that missed placebo-adjusted significance on MRI visceral fat (p=0.086), with conflicting sex stratification vs the 2026 live trial and unpublished T2D data, **`TIER_3`** is warranted.

```json
{
  "id": "heat_treated_bifidobacterium_animalis_cect_8145",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Bifidobacterium animalis CECT 8145 thermotraité (BPL1 HT)",
  "name_en": "Heat-Treated Bifidobacterium animalis CECT 8145 (BPL1 HT)",
  "subtitle_fr": "Postbiotique à activité cardiométabolique préliminaire : un seul ECR adulte autonome, sans réplication indépendante ni preuve de longévité humaine.",
  "subtitle_en": "Postbiotic with preliminary cardiometabolic signal: a single standalone adult RCT, lacking independent replication or human longevity endpoints.",
  "verdict_fr": "Preuve humaine préliminaire (Niveau 3). Le postbiotique thermotraité BPL1 HT (CECT 8145) repose sur un seul essai randomisé autonome chez l'adulte (Pedret 2019, n=126 analysés, bras HT n=44, 12 semaines) : baisse modeste du tour de taille (-1,84 cm vs valeur initiale, p<0,05 vs placebo), mais effet sur la graisse viscérale à l'IRM non significatif face au placebo (p=0,086 après ajustement). La co-signature industrielle (Biopolis/ADM), la significativité limitée aux femmes et l'absence de réplication indépendante ou de résultats publiés dans le diabète de type 2 (NCT04191525) justifient un Niveau 3, sans preuve de longévité humaine.",
  "verdict_en": "Preliminary human evidence (Tier 3). Heat-treated postbiotic BPL1 HT (CECT 8145) rests on a single standalone adult RCT (Pedret 2019, n=126 analyzed, HT n=44, 12 weeks): modest waist circumference reduction (-1.84 cm from baseline, p<0.05 vs placebo), while MRI visceral fat area remained non-significant vs placebo (p=0.086 adjusted). Industry co-authorship (Biopolis/ADM), female-only significance, fiber intake imbalance, and lack of independent replication or posted T2D trial results (NCT04191525) warrant Tier 3. No human longevity data exist; lifespan findings are strictly preclinical (C. elegans).",
  "profile_fr": "Bifidobacterium animalis subsp. lactis CECT 8145 (BPL1) est une souche commerciale développée par Biopolis/ADM et inactivée thermiquement (121 °C, 30 min dans Pedret 2019) pour former un postbiotique stable conforme au consensus ISAPP (Salminen 2021). Son composé bioactif principal en préclinique est l'acide lipotéichoïque (LTA) pariétal, qui réduit l'adiposité et prolonge la durée de vie chez C. elegans via la voie insuline/IGF-1 (Balaguer 2022, 2023). Les essais humains ciblent l'adiposité abdominale et le métabolisme, sans transposition démontrée à la longévité humaine. Deux études pré-collectées (PMID 41117771, 39320367) concernent des chats et des chiens, pas des humains.",
  "profile_en": "Bifidobacterium animalis subsp. lactis CECT 8145 (BPL1) is a commercial strain developed by Biopolis/ADM and thermally inactivated (121 °C, 30 min in Pedret 2019) to produce a shelf-stable postbiotic meeting ISAPP consensus criteria (Salminen 2021). Preclinical work identifies cell-wall lipoteichoic acid (LTA) as the primary bioactive moiety, lowering fat deposition and extending lifespan in C. elegans via the insulin/IGF-1 pathway (Balaguer 2022, 2023). Human studies target abdominal adiposity and cardiometabolic surrogates rather than aging endpoints. Two pre-fetched papers (PMID 41117771, 39320367) are feline and canine studies, not human trials.",
  "dose_form_fr": "Dose clinique humaine de référence : 100 mg/jour équivalant à 1×10^10 cellules (CFU pré-inactivation) thermotraitées (121 °C, 30 min) en gélule opaque d'hypromellose avec 200 mg de maltodextrine, pendant 12 semaines (Pedret 2019, PMID 30262813). Une matrice alimentaire enrichie contenant aussi 1×10^10 cellules inactivées avec 370 mg d'oméga-3 et 1,7 g d'inuline a été testée 12 semaines (Companys 2022), sans pouvoir isoler l'effet du postbiotique seul. Contrairement aux probiotiques vivants, la forme thermotraitée ne requiert pas de chaîne du froid stricte et n'a pas de limite supérieure tolérable (UL) fixée par l'EFSA ou le NIH.",
  "dose_form_en": "Reference adult clinical dose: 100 mg/day providing 1×10^10 pre-inactivation CFU-equivalent heat-treated cells (121 °C, 30 min) in opaque hypromellose capsules with 200 mg maltodextrin, taken daily for 12 weeks (Pedret 2019, PMID 30262813). A fortified seafood-stick matrix delivering 1×10^10 inactivated cells with 370 mg omega-3 and 1.7 g inulin was tested for 12 weeks (Companys 2022), though co-ingredients confound attribution. Unlike live probiotics, the heat-treated form requires no strict cold-chain viability maintenance; neither EFSA nor NIH assigns a Tolerable Upper Intake Level (UL) to postbiotics.",
  "safety_fr": "Tolérance globalement favorable. L'espèce B. animalis bénéficie du statut QPS de l'EFSA (cadre actualisé en 2025, PMID 40626197), sans UL EFSA/NIH défini (ingrédient microbien non nutritif). L'inactivation thermique bloque la réplication bactérienne, éliminant en principe le risque de bactériémie, de translocation infectieuse et de transfert de gènes d'antibiorésistance (signalé pour d'autres souches vivantes de B. animalis subsp. lactis comme CNCM I-3993, PMID 41960172). Aucune monographie LiverTox dédiée n'existe pour B. animalis ou BPL1 HT, et aucune hépatotoxicité ni interaction CYP450/anticoagulants n'est documentée. Précautions : ballonnements digestifs mineurs possibles ; données limitées en cas d'immunodépression sévère ou de cathéter central.",
  "safety_en": "Favorable overall tolerability. B. animalis holds EFSA Qualified Presumption of Safety (QPS) status (framework updated 2025, PMID 40626197), with no EFSA or NIH UL assigned (non-nutrient microbial preparation). Thermal inactivation prevents replication, theoretically eliminating live bacteremia, invasive infection, and horizontal transfer of acquired antimicrobial resistance genes (flagged for unrelated viable B. animalis subsp. lactis CNCM I-3993, PMID 41960172). No dedicated LiverTox monograph exists for B. animalis or BPL1 HT, with zero documented hepatotoxicity or CYP450/anticoagulant interactions. Precautions: possible mild GI gas/bloating; limited data in severely immunocompromised or central-line patients.",
  "human_evidence_fr": "ECR autonome HT (Pedret 2019, PMID 30262813, n=126 analysés, HT n=44, 12 sem.) : tour de taille -1,84 cm vs baseline (p<0,05 vs placebo), ratio taille/taille (-0,011) et indice de conicité (-0,018) réduits vs placebo ; graisse viscérale IRM -7,01 cm² vs baseline (p<0,05) mais non significative vs placebo (p=0,120 ; p=0,086 ajusté). PAD et HOMA-IR abaissés vs baseline seulement. Effets limités aux femmes (66 %) ; fibres plus élevées dans le groupe HT (p=0,012) ; 5 co-auteurs Biopolis/ADM. Matrices confondues : Companys 2022 (surimi + oméga-3 + inuline, n=120, HOMA-IR -1,33) et INNOVA 2020 (lait infantile, n=210, sécurité 12 mois). Souche vivante (non HT) : chewing-gum (PMID 43095336, n=113, VAT/SAT IRM -0,305) et Prader-Willi (PMID 33066107, n=35). Revue systématique (Eslami 2024, PMID 39461594) : signal préliminaire exigeant de meilleurs ECR.",
  "human_evidence_en": "Standalone HT RCT (Pedret 2019, PMID 30262813, n=126 analyzed, HT n=44, 12 wk): waist circumference -1.84 cm from baseline (p<0.05 vs placebo), WHtR (-0.011) and conicity index (-0.018) improved vs placebo; MRI visceral fat dropped -7.01 cm² from baseline (p<0.05) but missed significance vs placebo (p=0.120; WC-adjusted p=0.086). DBP and HOMA-IR fell vs baseline only. Female-only significance (66% women); higher fiber intake in HT (p=0.012); 5 Biopolis/ADM co-authors. Confounded HT trials: Companys 2022 (surimi + omega-3 + inulin, n=120, HOMA-IR -1.33) and INNOVA 2020 (infant formula, n=210, 12-mo safety). Live-strain RCTs (not HT): chewing gum (PMID 43095336, n=113, MRI VAT/SAT -0.305) and Prader-Willi (PMID 33066107, n=35). Systematic review (Eslami 2024, PMID 39461594): calls for higher-quality RCTs.",
  "pk_liver_fr": "Aucune étude pharmacocinétique humaine classique (Cmax, Tmax, ASC, demi-vie) n'existe pour les cellules inactivées de B. animalis CECT 8145. S'agissant de cellules non viables et de fragments pariétaux macromoléculaires (dont l'acide lipotéichoïque, LTA), le postbiotique agit principalement de façon locale/luminale à l'interface muqueuse-système immunitaire intestinal (hausse modeste d'Akkermansia spp. de +0,053 % vs +0,584 % pour la souche vivante dans Pedret 2019), avant élimination fécale. L'absorption portale systémique est jugée minime et aucun métabolisme hépatique de premier passage dépendant des cytochromes P450 (CYP450) n'est attendu ni documenté. Aucune toxicité hépatique ni élévation documentée des transaminases n'a été signalée dans les essais cliniques ou dans la base LiverTox.",
  "pk_liver_en": "No classical human pharmacokinetic data (Cmax, Tmax, AUC, half-life) exist for heat-treated B. animalis CECT 8145. Because it consists of non-viable cells and macromolecular cell-wall components (including lipoteichoic acid, LTA), activity is primarily local/luminal at the gut mucosal-immune interface (with minor resident-microbiota shifts, e.g., Akkermansia spp. +0.053% vs +0.584% for live cells in Pedret 2019), followed by fecal clearance. Classic enterocyte absorption into portal blood is expected to be minimal, with zero expected or documented hepatic CYP450 first-pass metabolism or enzyme induction/inhibition. Neither human clinical trials nor the LiverTox database report hepatotoxicity or clinically meaningful transaminase elevations for this strain.",
  "pmids": [
    "30262813",
    "35643872",
    "39461594",
    "43095336",
    "36615804",
    "33066107",
    "33620143",
    "38136226"
  ],
  "refs": [
    {
      "label": "Pedret et al. (2019) — Int J Obes RCT (PMID 30262813)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30262813/"
    },
    {
      "label": "Companys et al. (2022) — Eur J Nutr RCT (PMID 35643872)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35643872/"
    },
    {
      "label": "Eslami et al. (2024) — Systematic Review (PMID 39461594)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39461594/"
    },
    {
      "label": "Jimenez-Ten Hoevel et al. (2026) — Front Nutr RCT (PMID 43095336)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43095336/"
    },
    {
      "label": "EFSA QPS Update 22 (2025) — EFSA Journal (PMID 40626197)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40626197/"
    },
    {
      "label": "Salminen et al. (2021) — ISAPP Postbiotic Consensus (PMID 33948025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33948025/"
    }
  ]
}
```