<!-- task_key=generics_evidence_audit:ketotifen | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Ketotifen — Translational Clinical Evidence Audit (`TIER_3`)

> **Scope:** Doctor-discussion summary only (`rx: true`). Not personal dosing or self-medication advice. All geroprotective, metabolic, antifibrotic, and neuroprotective uses of oral ketotifen are strictly off-label.

### 1. Verdict & Regulatory Status
- **Verdict:** `TIER_3` (Exploratory — positive small disease-specific RCTs and 2025–2026 lysosomal-aging mouse data, balanced by a null Level-I orthopedic RCT, zero human longevity/mortality trials, and geriatric tolerability trade-offs).
- **Regulatory Status:** Oral ketotifen hydrogen fumarate (*Zaditen* and generics, 1 mg tablets/solution) is Rx-licensed in several EU countries and Canada for allergic indications (rhinitis, conjunctivitis, or asthma prophylaxis per national SmPC). **Oral ketotifen is NOT FDA-approved in the US** (ophthalmic drops only).

### 2. Mechanism & Preclinical Aging Biology
Ketotifen is a benzocycloheptathiophene H1-receptor antagonist and mast-cell stabilizer with mild anticholinergic activity. Because mast cells amplify fibrosis, insulin resistance, visceral hypersensitivity, and inflammaging, it has been studied across inflammatory disorders. Two mouse studies reported V-ATPase- and endocytosis-dependent **lysosomal re-acidification** in aged male microglia and macrophages, lowering LPS-evoked TNF-α/IL-1β/IL-10 and restoring synaptic markers (PSD-95, synaptophysin) and memory (PMID 41197685), plus normalized aged mast-cell granule morphology (PMID 41175648). These data remain **strictly preclinical**.

### 3. Human Clinical Trials & Observed Regimens
*(Trial observations only — NOT dosing recommendations.)*

| Indication | Verified Trial / PMID | Design / N / Observed Regimen | Key Outcome |
| :--- | :--- | :--- | :--- |
| **NAFLD (pilot)** | NCT05616442 · `42039690` (2026) | RCT vs vitamin E, n=60, 1 mg nightly × 6 mo | Reduced steatosis, FAST, FIB-4, HOMA-IR, fasting glucose/insulin, AST, TNF-α, MMP-9; **null** on MACK-3, lipids, HbA1c, weight/BMI |
| **OIPN (CRC)** | NCT05624138 · `42096115` (2026) | Open-label RCT (no placebo), n=64, 2 mg QD × 12 mFOLFOX-6 cycles | Lower IL-6, neurotensin, grade 2–3 neuropathy (p=0.001), pain, Ntx-12; needs blinded confirmation |
| **Obese T2DM** | `25704652` (2015) | RCT on glimepiride 3 mg/d, n=48, 1 mg QD or BID × 12 wk | 1 mg BID improved glycemic/inflammatory markers (not adiponectin); QD affected inflammation only |
| **IBS / IBS-D** | `20650926` (2010); `32317585` (2020) | Placebo RCTs, n=60 & n=108 (1 mg BID × 8 wk) | Higher discomfort threshold; IBS-D response 76.4% vs 37.7% (p<0.001); 10.9% transient drowsiness |
| **Melasma** | `42025113` (2026) | Double-blind RCT, n=50, TA + 1 mg BID vs TA × 3 mo | Similar melanin drop; dermal/elastosis remodeling improved; **no ketotifen-only arm** |
| **Elbow contracture** | PERK 1 · `32639394` (2020) | **Level-I placebo RCT**, n=151, 5 mg BID × 6 wk | **NULL:** 12-wk ROM 122° vs 124° (p=0.56); SAEs 6 vs 5 |

### 4. Pharmacokinetics & Hepatic Clearance
- **Absorption & bioavailability:** Near-complete oral absorption (Tmax 2–4 h), minimal food effect; ~50% systemic bioavailability (~50% hepatic first-pass effect); ~75% plasma protein binding.
- **Metabolism & elimination:** Phase I oxidation/demethylation (including CYP3A4 → active norketotifen, inactive 10-hydroxyketotifen) and Phase II N-glucuronidation (UGT1A4/UGT1A3 → major inactive metabolite ketotifen-N-glucuronide). Biphasic half-life: ~3–5 h (alpha), ~21 h (terminal).
- **Hepatic safety:** No significant hepatotoxicity signal in RCTs (AST improved in NAFLD pilot); monitor LFTs if hepatic disease or chronic polypharmacy is present.

### 5. Safety, Contraindications & Lab Monitoring
- **EU Oral SmPC Contraindications:** Hypersensitivity (tablets often contain lactose), **epilepsy/seizure history** (lowers seizure threshold), **breastfeeding**, and **concurrent oral antidiabetic agents** (reversible thrombocytopenia reported, e.g., with metformin; avoid or monitor platelets strictly).
- **Adverse Effects:** Early sedation/drowsiness (leading AE in NAFLD; 10.9% transient in IBS-D), fatigue, dizziness, dry mouth, mild anticholinergic burden (older-adult fall/confusion/urinary retention risk), and **weight gain / appetite stimulation** during chronic use. Potentiates alcohol and CNS depressants.
- **Lab & Clinical Monitoring (physician-guided):**
  - **CBC with platelets** (essential baseline/follow-up near oral antidiabetics).
  - **Metabolic panel:** fasting glucose, insulin/HOMA-IR, HbA1c, lipids, weight/waist circumference.
  - **Hepatic/renal:** AST/ALT/GGT, FIB-4 (hepatic context), baseline eGFR.
  - **Clinical:** somnolence/driving risk, falls, cognitive clarity, seizure screening.

```json
{
  "id": "ketotifen",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Kétotifène",
  "name_en": "Ketotifen",
  "subtitle_fr": "Antihistaminique H1 & stabilisateur mastocytaire · Générique oral hors AMM (non approuvé FDA per os)",
  "subtitle_en": "H1-antihistamine & mast-cell stabilizer · Off-label oral generic (not FDA-approved orally)",
  "verdict_fr": "Exploratoire — Signaux inflammatoires/métaboliques pilotes, aucun essai longévité humain",
  "verdict_en": "Exploratory — Pilot inflammatory/metabolic signals, zero human longevity trials",
  "profile_fr": "Dérivé benzocycloheptathiophène agissant comme antagoniste des récepteurs H1 et stabilisateur des mastocytes, avec une activité anticholinergique légère. Sur le plan translationnel, il cible l'inflammation mastocytaire (inflammaging, fibrogenèse hépatique, hypersensibilité viscérale). Des travaux précliniques récents (2025–2026) montrent aussi une réacidification des lysosomes microgliaux et mastocytaires chez la souris âgée, restaurant des marqueurs synaptiques et mnésiques. Statut réglementaire : comprimés/sirop sur ordonnance (ex. Zaditen) autorisés dans plusieurs pays européens et au Canada (allergies/asthme selon RCP), mais forme orale NON approuvée par la FDA américaine (seuls les collyres sont disponibles aux États-Unis). Toute indication métabolique, antifibrotique ou géroprotectrice reste strictement hors AMM et à discuter avec un médecin.",
  "profile_en": "Benzocycloheptathiophene derivative acting as a potent histamine H1-receptor antagonist and mast-cell stabilizer with mild anticholinergic activity. Translationally, it targets mast-cell-driven inflammation implicated in inflammaging, hepatic fibrogenesis, and visceral hypersensitivity. Recent preclinical work (2025–2026) further reports V-ATPase-dependent lysosomal re-acidification in aged mouse microglia and mast cells, restoring synaptic markers and spatial memory. Regulatory status: oral tablets/syrup (e.g., Zaditen and generics) are prescription-licensed in several European countries and Canada for allergic indications, whereas oral ketotifen is NOT FDA-approved in the United States (only ophthalmic drops are marketed). Any metabolic, antifibrotic, neuroprotective, or geroprotective discussion is strictly off-label and physician-supervised only.",
  "dose_form_fr": "Synthèse destinée uniquement au dialogue médical — aucune posologie personnelle ni automédication. Formulations orales disponibles en Europe/Canada (fumarate de kétotifène, comprimés 1 mg et solution buvable, souvent avec lactose). À titre contextuel, les RCP européens mentionnent généralement en allergologie adulte 1 mg deux fois par jour avec repas (parfois 2 mg ×2/j, initiation progressive si sédation). Schémas observés dans les essais hors AMM : 1 mg le soir pendant 6 mois (NAFLD, NCT05616442) ; 2 mg/j pendant 12 cycles mFOLFOX-6 (neuropathie à l'oxaliplatine, NCT05624138) ; 1 mg ×1 ou ×2/j pendant 12 semaines (DT2 obèse) ; 1 mg ×2/j pendant 8 semaines (SII-D) ou 3 mois avec acide tranexamique (mélasma) ; 5 mg ×2/j pendant 6 semaines dans l'essai négatif PERK 1 (raideur post-traumatique du coude). Aucune posologie « longévité » n'est validée chez l'humain.",
  "dose_form_en": "Doctor-discussion summary only — NOT personal dosing or self-medication advice. Oral formulations (ketotifen hydrogen fumarate, 1 mg tablets and oral solution; tablets typically contain lactose) are available by prescription in Europe/Canada. For regulatory context only, European SmPC allergy labeling generally references 1 mg twice daily with food (sometimes up to 2 mg twice daily, with gradual titration if sedation-prone). Regimens observed in off-label human trials include: 1 mg nightly for 6 months (NAFLD, NCT05616442); 2 mg once daily across 12 mFOLFOX-6 cycles (OIPN, NCT05624138); 1 mg once or twice daily for 12 weeks (obese T2DM); 1 mg twice daily for 8 weeks (IBS-D) or 3 months alongside tranexamic acid (melasma); and 5 mg twice daily for 6 weeks in the null PERK 1 contracture RCT. No longevity regimen is established in humans.",
  "safety_fr": "Contre-indications majeures des RCP européens (voie orale) : hypersensibilité, antécédents d'épilepsie/convulsions (abaissement du seuil épileptogène), allaitement, et association aux antidiabétiques oraux (risque de thrombopénie réversible ; à éviter ou surveiller strictement par NFS/plaquettes). Effets indésirables fréquents : somnolence/sédation précoce (10,9 % transitoire dans l'essai SII-D ; EI principal dans l'essai NAFLD), fatigue, vertiges, sécheresse buccale, et prise de poids/stimulation de l'appétit au long cours (potentiellement contre-productive en métabolisme). Prudence chez le sujet âgé (charge anticholinergique, chutes, confusion, rétention urinaire) et potentialisation de l'alcool et des sédatifs. Suivi biologique à discuter avec le médecin : NFS/plaquettes (surtout si antidiabétique), glycémie/insuline/HbA1c, bilan lipidique, ASAT/ALAT/FIB-4, DFGe initial et surveillance pondérale.",
  "safety_en": "Key European oral SmPC contraindications: hypersensitivity, history of epilepsy/seizures (may lower seizure threshold), breastfeeding, and concurrent oral antidiabetic agents (reversible thrombocytopenia observed; co-administration should be avoided or tightly monitored via platelet counts). Common adverse effects: early sedation/drowsiness (10.9% transient in the IBS-D RCT; leading AE in the NAFLD pilot), fatigue, dizziness, dry mouth, and appetite stimulation/weight gain with chronic use (potentially counterproductive for metabolic goals). Caution in older adults regarding mild anticholinergic burden, falls, cognitive dulling, and urinary retention; potentiates alcohol and CNS depressants. Physician-guided monitoring to discuss: CBC with platelets (especially near oral antidiabetics), fasting glucose/insulin/HbA1c, lipids, AST/ALT/FIB-4, baseline eGFR, and body weight/waist circumference.",
  "human_evidence_fr": "Preuves humaines hétérogènes et préliminaires, sans aucun essai de mortalité, fragilité ou longévité. Positifs pilotes/modestes : NAFLD (PMID 42039690, n=60, 6 mois vs vitamine E) réduisant stéatose, FAST, FIB-4, HOMA-IR, glycémie/insuline à jeun, ASAT, TNF-α et MMP-9 (neutre sur HbA1c, lipides, poids, MACK-3) ; neuropathie oxaliplatine (PMID 42096115, n=64, ouvert sans placebo) abaissant IL-6, neurotensine et neuropathie grade 2–3 ; DT2 obèse + glimépiride (PMID 25704652, n=48, 12 sem.) améliorant glycémie/inflammation à 1 mg ×2/j ; SII (PMID 20650926, n=60 ; PMID 32317585, n=108 : 76,4 % vs 37,7 % sous placebo) ; mélasma + acide tranexamique (PMID 42025113, n=50, kétotifène non testé seul). Contre-exemple majeur de niveau I : PERK 1 (PMID 32639394, n=151, coude post-traumatique) est NÉGATIF (mobilité 122° vs 124°, p=0,56). Souris âgées (PMID 41197685) : préclinique uniquement.",
  "human_evidence_en": "Human evidence is mixed and preliminary, with zero lifespan, frailty, dementia-prevention, or hard-endpoint trials. Positive small/pilot RCTs: NAFLD (PMID 42039690, n=60, 6 months vs vitamin E) improved steatosis, FAST, FIB-4, HOMA-IR, fasting glucose/insulin, AST, TNF-α, and MMP-9 (null on HbA1c, lipids, weight, MACK-3); oxaliplatin neuropathy (PMID 42096115, n=64, open-label, no placebo) lowered IL-6, neurotensin, and grade 2–3 neuropathy; obese T2DM on glimepiride (PMID 25704652, n=48, 12 wk) improved glycemic/inflammatory markers at 1 mg BID; IBS (PMID 20650926, n=60; PMID 32317585, n=108: 76.4% vs 37.7% placebo); melasma + tranexamic acid (PMID 42025113, n=50, no ketotifen-only arm). Key Level-I null counterweight: PERK 1 (PMID 32639394, n=151, post-traumatic elbow contracture) showed NO benefit (ROM 122° vs 124°, p=0.56). Aged-mouse lysosomal work (PMID 41197685) remains preclinical.",
  "pk_liver_fr": "Absorption orale quasi complète (Tmax 2–4 h), non modifiée de façon significative par la prise alimentaire. Biodisponibilité systémique d'environ 50 % du fait d'un premier passage hépatique notable (~50 %). Liaison aux protéines plasmatiques d'environ 75 %. Biotransformation hépatique mixte : phase I (oxydation/déméthylation, notamment via CYP3A4 conduisant au norkétotifène actif et au 10-hydroxykétotifène inactif) et phase II par N-glucuroconjugaison (UGT1A4 majoritaire, UGT1A3) formant le métabolite principal inactif kétotifène-N-glucuronide. Élimination biphasique : demi-vie alpha 3–5 h et demi-vie terminale d'environ 21 h. Tolérance hépatique rassurante dans les essais courts/moyens (baisse d'ASAT en NAFLD, PMID 42039690), mais prudence et suivi des transaminases en cas d'hépatopathie ou de polymédication.",
  "pk_liver_en": "Oral absorption is virtually complete (Tmax 2–4 h) and not meaningfully altered by food. Systemic bioavailability is approximately 50% owing to substantial (~50%) hepatic first-pass metabolism. Plasma protein binding is approximately 75%. Hepatic clearance combines Phase I oxidation/demethylation (including CYP3A4, yielding active norketotifen and inactive 10-hydroxyketotifen) with Phase II N-glucuronidation (predominantly UGT1A4, with UGT1A3) producing the major inactive metabolite ketotifen-N-glucuronide. Elimination is biphasic: distribution alpha half-life of 3–5 h and terminal elimination half-life of approximately 21 h. Short-to-medium-term RCTs show no notable hepatotoxicity signal (AST decreased in NAFLD pilot PMID 42039690), though liver enzyme monitoring remains prudent in chronic off-label or comorbid hepatic settings.",
  "pmids": [
    "42039690",
    "42096115",
    "25704652",
    "20650926",
    "32317585",
    "32639394",
    "42025113",
    "41197685"
  ],
  "refs": [
    {
      "label": "PubMed — NAFLD Pilot RCT (NCT05616442, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42039690/"
    },
    {
      "label": "PubMed — OIPN Prevention RCT (NCT05624138, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42096115/"
    },
    {
      "label": "PubMed — PERK 1 Contracture RCT (J Orthop Trauma, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32639394/"
    },
    {
      "label": "PubMed — IBS Visceral Hypersensitivity RCT (Gut, 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20650926/"
    },
    {
      "label": "ClinicalTrials.gov — NCT05616442 (NAFLD)",
      "url": "https://clinicaltrials.gov/study/NCT05616442"
    },
    {
      "label": "PubChem — Ketotifen Compound Summary",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Ketotifen"
    }
  ]
}
```