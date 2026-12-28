<!-- task_key=supplement_evidence_audit:exogenous_beta_hydroxybutyrate_bhb | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Exogenous Beta-Hydroxybutyrate (BHB)

**Verdict: TIER_3 — Preliminary / Formulation-Dependent Human Evidence (Insufficient for Longevity)**

### 1. Human Clinical Evidence (RCTs & Meta-Analyses)
Exogenous BHB raises circulating D-beta-hydroxybutyrate (D-BHB) without carbohydrate restriction, yet human efficacy strongly depends on formulation: pharmaceutical-grade **ketone monoester (KME)** drives most signals, whereas cheaper OTC **racemic D,L-BHB mineral salts** yield lower ketosis.

| Domain | Verified Evidence (PMID) | Key Finding | Certainty |
| :--- | :--- | :--- | :--- |
| **Cognition** | PRISMA meta-analysis, 29 protocols, n=1,117 (42063954) | Modest gain vs placebo (SMD 0.29, 95% CI 0.16–0.41, p<0.001); positive dose-response; no subgroup gap (healthy vs AD, acute vs intermediate) | Low–Mod |
| **Glycemia (acute)** | Meta-analysis, 43 trials, n=586 (35380602) | Lower glucose vs placebo (MD −0.47 mM, P<0.001); KME > salts (P<0.001); limited prolonged data | Mod (acute) |
| **Glycemia (T2D)** | Crossover RCTs: n=18 acute / n=15 14-d (37991451) vs n=10 premeal (38483543) | Mixed: null fasting glucose and 14-d fructosamine in 37991451; 0.5 g/kg premeal KME cut 2 h glucose ~18% in 38483543 | Low (mixed) |
| **HFpEF / T2D** | 2-wk double-blind crossover RCT, n=24 (39162035) | KME (25 g ×4/d) raised CO +0.2 L/min and cut peak-exercise PCWP −5 mmHg; persisted on SGLT2i/GLP-1 RA | Preliminary |
| **Older Muscle** | Crossover RCT, 12 young vs 12 older men (41644499) | Acute KME raised ATP production, work capacity, and peak power in older (65–85 y) men only | Preliminary |
| **Exercise Recovery** | Meta-analysis, 7 pooled trials (42958814) | Null for soreness (p=0.26), glycogen (p=0.34), CK; slight lactate effect favoring control (MD 0.34 mmol/L, p=0.04) | Low (null) |

**Longevity Gap:** Zero RCTs >4 weeks assess mortality, frailty, incident dementia, or hard cardiometabolic outcomes in healthy aging adults. Hallmarks such as HDAC inhibition, histone beta-hydroxybutyrylation, and NLRP3 suppression remain mainly preclinical.

### 2. Pharmacokinetics, Bioavailability & First-Pass Metabolism
- **Form & Stereoisomers (29163194):** At ~12–24 g BHB eq., peak D-BHB reached **2.8 mM (KME) vs 1.0 mM (Na/K salts)** (P<0.001), returning to baseline in 3–4 h. Racemic salts contain 50% L-BHB, persisting >8 h in blood (gone by 24 h) and less ketogenic than pure D-BHB.
- **Absorption & Liver (26893218, 29163194):** KME undergoes rapid hydrolysis, dual first-order gut absorption, and mixed linear/saturable clearance (CL 10.9 L/h; Vmax 4,520 mg/h) with negative feedback on endogenous ketogenesis. Hepatic dehydrogenases convert (R)-1,3-butanediol into D-BHB; oral drinks and nasogastric infusion yield identical D-BHB AUC (1.3–1.4 mol·min). Meals cut KME Cmax by **33%** (2.2 vs 3.3 mM).
- **Uptake & Excretion (32140471, 29163194):** Whole-body PET (11C-acetoacetate) shows avid heart and kidney uptake; urinary BHB excretion is <1.5%.

### 3. Safety, Regulatory Limits, LiverTox & Interactions
- **28-Day Trial (31655093):** 24 healthy adults (18–70 y) taking 26.8 g KME ×3/d (peak BHB 4.1 ± 1.1 mM; 2,016 drinks) maintained normal weight, lipids, electrolytes, blood gases, and renal function; mild nausea in 6/2,016 drinks (0.3%).
- **Acid-Base & Mineral Load:** KME lowers blood pH mildly (~0.10); BHB salts raise urinary pH (5.7 → 8.5), cause osmotic GI upset, and deliver heavy Na/K/Ca/Mg loads (caution in hypertension/CKD).
- **Regulatory Status:** No official EFSA or NIH UL exists. **EFSA NDA Panel (2022, 36254193)** issued a **negative Novel Food opinion** on synthetic Na/Mg/Ca BHB salts (unsatisfactory identity/composition data and reporting inconsistencies; safe intake cannot be established). In the US, select D-BHB ingredients hold FDA GRAS "no questions" notices (e.g., GRN 1032, up to 6 g/serving).
- **LiverTox:** No dedicated LiverTox entry or established intrinsic hepatotoxicity signal exists for pure BHB; reported "keto" liver injuries trace to multi-herb blends.
- **Drug Interactions:** Caution with **SGLT2 inhibitors** (additive ketogenesis/euDKA monitoring if unsupervised; supervised 2-wk KME in 39162035 was favorable), **insulin/sulfonylureas** (additive glucose lowering), and **diuretics/RAAS inhibitors** (salt mineral load).

### 4. Conclusion
Exogenous BHB warrants **TIER_3**: promising short-term research tool (especially D-BHB monoester for HFpEF and acute brain/metabolic support), but unproven for chronic longevity and undermined OTC by low-potency, EFSA-rejected racemic salts.

```json
{
  "id": "exogenous_beta_hydroxybutyrate_bhb",
  "tier": 3,
  "category": "brain",
  "name_fr": "Bêta-hydroxybutyrate (BHB) exogène",
  "name_en": "Exogenous Beta-Hydroxybutyrate (BHB)",
  "subtitle_fr": "Corps cétonique exogène prometteur à court terme (cognition, HFpEF), mais sans essai long terme et limité par l'écart sels/monoester.",
  "subtitle_en": "Exogenous ketone with short-term brain and HFpEF signals, but zero long-term aging RCTs and a wide OTC salt-vs-monoester gap.",
  "verdict_fr": "Niveau 3 (données préliminaires/hétérogènes) : le monoester de D-BHB induit une cétose rapide et montre des signaux cognitifs et hémodynamiques à court terme, mais l'absence d'essais de longévité >4 semaines, les résultats glycémiques mitigés dans le DT2 et l'avis négatif de l'EFSA sur les sels empêchent toute recommandation de longévité de routine.",
  "verdict_en": "Tier 3 (preliminary/heterogeneous evidence): D-BHB monoester rapidly raises blood ketones with short-term cognitive and cardiac hemodynamic signals, but zero aging RCTs beyond 4 weeks, mixed chronic T2D glycemic results, and EFSA's negative opinion on synthetic BHB salts preclude routine longevity use.",
  "profile_fr": "Le D-bêta-hydroxybutyrate (D-BHB) est le principal corps cétonique produit par le foie lors du jeûne ou d'une restriction glucidique. Pris sous forme exogène (monoester (R)-3-hydroxybutyl-(R)-3-hydroxybutyrate, acide libre D-BHB ou sels minéraux Na/K/Ca/Mg), il sert de carburant alternatif au cerveau, au cœur et aux reins sans régime cétogène. Les mécanismes anti-âge évoqués (signalisation HDAC, bêta-hydroxybutyrylation des histones, inhibition de l'inflammasome NLRP3) restent majoritairement précliniques. Les preuves humaines concernent surtout la forme monoester, beaucoup plus puissante et coûteuse que les sels racémiques vendus en OTC.",
  "profile_en": "D-beta-hydroxybutyrate (D-BHB) is the primary endogenous ketone body produced during fasting or carbohydrate restriction. Supplied exogenously as a ketone monoester ((R)-3-hydroxybutyl (R)-3-hydroxybutyrate), free D-BHB acid, or mineral salts (Na/K/Ca/Mg), it offers an alternative fuel for brain, heart, and kidney tissue without dietary ketosis. Proposed aging mechanisms (HDAC inhibition, histone beta-hydroxybutyrylation, NLRP3 suppression) remain largely preclinical. Clinical benefits derive mostly from pharmaceutical-grade monoesters rather than cheaper OTC racemic salts.",
  "dose_form_fr": "Dans les essais cliniques, le monoester de D-BHB est généralement utilisé entre 15 g et 26,8 g (jusqu'à 3–4 prises/jour en recherche encadrée, soit 0,115–0,5 g/kg en prise aiguë). Les sels de BHB courants apportent environ 10–12 g de BHB racémique (50 % D / 50 % L) mais élèvent beaucoup moins la D-BHB sanguine (~1,0 mM vs ~2,8 mM pour le monoester) tout en ajoutant une charge minérale importante. La prise à jeun maximise le pic plasmatique (un repas réduit la Cmax de 33 %). Aucun dosage anti-âge validé ni limite supérieure officielle EFSA/NIH n'existe.",
  "dose_form_en": "Clinical trials typically dose ketone monoester at 15–26.8 g (up to 3–4×/day in supervised 2–4 week trials, or 0.115–0.5 g/kg acutely). Common OTC BHB salts deliver ~10–12 g racemic BHB (50% D / 50% L), reaching far lower peak D-BHB (~1.0 mM vs ~2.8 mM for monoester) alongside substantial mineral loads. Fasted ingestion maximizes exposure, whereas a meal lowers D-BHB Cmax by 33%. No validated longevity dose or official EFSA/NIH Tolerable Upper Intake Level (UL) has been established.",
  "safety_fr": "Chez 24 adultes sains (28 jours, 26,8 g de monoester ×3/jour), aucune anomalie rénale, lipidique, électrolytique ni acido-basique n'a été relevée (nausées légères dans 6/2 016 prises). Le monoester peut abaisser transitoirement le pH sanguin (~0,10) ; les sels élèvent le pH urinaire (5,7 à 8,5), exposent à des troubles digestifs osmotiques et à une surcharge Na/K/Ca/Mg (risque HTA/IRC). L'EFSA (2022) a émis un avis négatif (Novel Food) sur les sels synthétiques de BHB faute de données cohérentes. Aucun signal direct de toxicité hépatique dans LiverTox pour le BHB pur. Prudence avec les inhibiteurs de SGLT2 (risque d'acidocétose euglycémique hors suivi) et les antidiabétiques.",
  "safety_en": "In 24 healthy adults (28 days, 26.8 g monoester 3×/day), labs showed normal renal, lipid, electrolyte, and blood-gas profiles (mild nausea in 6/2,016 drinks). Monoester briefly lowers blood pH (~0.10); salts alkalinize urine (5.7 to 8.5), cause osmotic GI upset, and add heavy Na/K/Ca/Mg loads (risk in hypertension/CKD). In 2022, EFSA issued a negative Novel Food opinion on synthetic BHB salts due to insufficient identity and study-consistency data. Pure BHB has no LiverTox hepatotoxicity signal (unlike multi-herb keto blends). Use caution with SGLT2 inhibitors (euglycemic ketoacidosis risk if unsupervised) and glucose-lowering drugs.",
  "human_evidence_fr": "Méta-analyse cognitive (2026, 29 protocoles, n=1 117) : amélioration modeste vs placebo (SMD=0,29, IC95 % 0,16–0,41, p<0,001) avec relation dose-réponse, sans différence significative entre adultes sains et maladie d'Alzheimer ni selon la durée. Méta-analyse glycémique (2022, 43 essais, n=586) : baisse aiguë de la glycémie (DM −0,47 mM, P<0,001), plus marquée avec le monoester. Mais dans le DT2, deux ECR croisés (aigu à jeun n=18 ; 14 jours préprandial n=15) n'ont pas amélioré le critère principal. Un ECR de 2 semaines dans l'ICFEp/DT2 (n=24) a amélioré le débit cardiaque (+0,2 L/min) et abaissé la PCP d'effort (−5 mmHg). Chez l'homme âgé (65–85 ans, n=12), le monoester a augmenté la puissance musculaire aiguë. Aucun essai long terme de vieillissement.",
  "human_evidence_en": "Cognition meta-analysis (2026, 29 pooled protocols, n=1,117): modest improvement vs placebo (SMD=0.29, 95% CI 0.16–0.41, p<0.001) with positive dose-response and no significant healthy-vs-AD subgroup difference. Glucose meta-analysis (2022, 43 trials, n=586): acute glucose lowering vs placebo (MD −0.47 mM, P<0.001), stronger with monoesters than salts. However, two T2D crossover RCTs (fasted acute n=18; 14-day premeal n=15) were null on primary glycemic outcomes. A 2-week HFpEF/T2D RCT (n=24) raised cardiac output (+0.2 L/min) and reduced peak-exercise PCWP (−5 mmHg). In older men (65–85 y, n=12), acute KME boosted muscle power. No long-term healthspan RCTs exist.",
  "pk_liver_fr": "Après ingestion orale, le monoester est rapidement hydrolysé en D-BHB et en (R)-1,3-butanediol ; ce dernier subit un métabolisme hépatique de premier passage (déshydrogénases) générant du D-BHB libéré dans la circulation, tandis que la cétose exogène freine par rétrocontrôle la cétogenèse hépatique endogène. La clairance suit une cinétique mixte linéaire et saturable ; le pic D-BHB atteint ~2,8 mM (monoester) contre ~1,0 mM (sels) avec retour en 3–4 h, alors que l'isomère L-BHB des sels persiste >8 h. L'excrétion urinaire reste <1,5 % et la prise postprandiale abaisse la Cmax de 33 %. L'imagerie TEP montre une captation rapide surtout par le cœur et les reins.",
  "pk_liver_en": "After oral intake, ketone monoester is rapidly hydrolyzed to D-BHB and (R)-1,3-butanediol; the latter undergoes hepatic first-pass conversion via dehydrogenases into circulating D-BHB, while exogenous ketosis suppresses endogenous hepatic ketogenesis via negative feedback. Clearance combines first-order and capacity-limited kinetics. Peak D-BHB reaches ~2.8 mM (monoester) vs ~1.0 mM (salts), normalizing in 3–4 h; L-BHB from racemic salts persists >8 h. Urinary excretion is <1.5%, and meals reduce Cmax by 33%. Whole-body PET demonstrates avid uptake mainly by heart and kidneys.",
  "pmids": [
    "35380602",
    "42063954",
    "39162035",
    "37991451",
    "41644499",
    "31655093",
    "29163194",
    "36254193"
  ],
  "refs": [
    {
      "label": "Falkenhain et al. (2022) — Adv Nutr (Blood glucose meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35380602/"
    },
    {
      "label": "Bonnechère et al. (2026) — Front Nutr (Cognition meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42063954/"
    },
    {
      "label": "Gopalasingam et al. (2024) — Circulation (2-wk T2D/HFpEF RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39162035/"
    },
    {
      "label": "Falkenhain et al. (2024) — AJP Endo Metab (T2D null RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37991451/"
    },
    {
      "label": "Soto-Mota et al. (2019) — Regul Toxicol Pharmacol (28-day safety)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31655093/"
    },
    {
      "label": "EFSA NDA Panel (2022) — EFSA Journal (BHB salts Novel Food)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36254193/"
    }
  ]
}
```