<!-- task_key=generics_evidence_audit:low_dose_methotrexate | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Low-Dose Methotrexate — Longevity Evidence Audit (Rx-Only)

**Verdict: `TIER_4` (Not supported for healthy-aging longevity; unfavorable risk-benefit outside approved indications).**
*Doctor-discussion summary only. Low-dose methotrexate is a cytotoxic Rx antifolate carrying an FDA Boxed Warning. Do not self-medicate or adjust dosing outside specialist supervision.*

## 1. Regulatory & Off-Label Status
Per FDA DailyMed labeling (`setid=2609da8f-80dc-448e-8eba-35d11488ce7f`), oral methotrexate tablets are approved for rheumatoid arthritis (RA), polyarticular JIA, severe psoriasis, and selected neoplastic regimens (ALL maintenance, mycosis fungoides). Use for healthy aging, CVD prevention, or osteoarthritis (OA) is **off-label**. Reviews (Pharmacol Rev 2026, PMID 42470822) cite adenosine, AMPK, JAK/STAT, HMGB1, and senescence pathways, yet human aging translation failed.

## 2. Landmark Clinical Trials & Observational Gap
- **Autoimmune cohorts (confounded):** Meta-analysis of 10 observational RA/psoriasis studies (Am J Cardiol 2011, PMID 21855836) found lower CVD (RR 0.79, 95% CI 0.73–0.87) and MI (RR 0.82, 0.71–0.96); an RA cohort (n=1,240, Lancet 2002, PMID 11955534) showed adjusted mortality HR 0.4 (0.2–0.8) and CV death HR 0.3 (0.2–0.7). These reflect control of active autoimmune inflammation, not healthy-aging geroprotection.
- **CIRT Phase 3 RCT — Null (NEJM 2019, PMID 30415610; NCT01594333):** 4,786 adults with prior MI/multivessel CAD plus T2D or metabolic syndrome (median age 65.7 yr, 81.2% male) randomized after active run-in. Stopped early at median 2.3 yr for futility: final MACE 201 vs 207 (4.13 vs 4.31/100 py; **HR 0.96, 95% CI 0.79–1.16**); original endpoint **HR 1.01 (0.82–1.25)**. **No reduction in IL-1β, IL-6, or CRP.**
- **Inflammatory OA RCTs — Mixed:** *METHODS* (Lancet 2023, PMID 37839420; hand OA, n=97, 6 mo) reduced VAS pain (−9.9 mm, −19.3 to −0.6, p=0.037; SMD 0.45). *PROMOTE* (Ann Intern Med 2024, PMID 39074374; knee OA, n=155, 6 mo) improved NRS pain (0.79, 0.08–1.51, p=0.030) and WOMAC stiffness/function. A larger 52-week MRI-confirmed knee OA RCT (JAMA Intern Med 2025, PMID 40455462; n=215) was **null** (VAS diff 0.3 mm, −6.7 to 7.3; effusion-synovitis 0.1 cm², −0.8 to 1.0).

## 3. Observed Trial Regimens (Informational Only)
No personal dosing advice. Non-oncologic RCTs tested strictly **once-weekly** regimens: CIRT 15–20 mg/week (median 15, mean 14.9 mg/week) plus folic acid (1 mg/day, 6 days/week in safety analyses); METHODS 20 mg/week oral; PROMOTE 10–25 mg/week escalation; 2025 knee OA up to 15 mg/week. **Fatal errors** from accidental daily intake of a weekly prescription carry an FDA warning.

## 4. Safety, Contraindications & PK
- **CIRT placebo-controlled harms (Ann Intern Med 2020, PMID 32066146; ACR Open Rheumatol 2020, PMID 33201596):** AE of interest HR 1.17 (1.10–1.25); GI HR 1.91 (1.75–2.10); pulmonary HR 1.52 (1.16–1.98); infection HR 1.15 (1.01–1.30); hematologic HR 1.15 (1.07–1.23); skin cancer **HR 2.05 (1.28–3.28)** driven by **squamous cell carcinoma (HR 3.31, 1.63–6.71)**; two-line cytopenia 3.9%; pancytopenia 0.54%. Renal AEs were lower in CIRT (HR 0.85, 0.78–0.93), yet severe CKD is hazardous: dialysis users (Semin Dial 2026, PMID 42124385; n=55 vs 407 HCQ) had 90-day death/hospitalization **29.1% vs 7.1% (aRR 3.14, 1.75–5.63)**.
- **FDA Boxed Warning & Risks:** Formal contraindications: pregnancy (non-neoplastic use) and severe hypersensitivity/anaphylaxis. Avoid in heavy alcohol use, chronic liver disease, overt blood dyscrasias, serious infection, and dialysis/severe CKD.
- **PK & Interactions (DailyMed; PopPK PMID 34985725):** ~60% oral bioavailability (≤30 mg/m²), ~50% protein-bound, minimal CSF entry, plasma t½ 3–10 h with persistent intracellular polyglutamates. Mainly renal excretion (filtration + saturable tubular secretion at 7.5–30 mg; biliary ≤10%). Interactions: NSAIDs, PPIs, penicillins, vancomycin, salicylates. Hepatic fibrosis risk rises above ~1.5 g cumulative dose in psoriasis.

## 5. Laboratory Monitoring
Standard labs cover **CBC with platelets, ALT/AST, albumin/bilirubin, creatinine/eGFR**, plus baseline HBV/HCV and pregnancy tests where relevant (lipids, HbA1c, and K+ are non-specific baseline labs, not MTX toxicity screens). In a 2026 cohort (JAMA Intern Med, PMID 43245240; n=2,414, 121,995 tests), **0.09%** yielded clinically significant abnormalities (**1.11/100 py**, 0.86–1.45), detecting 1 of 7 end-organ injuries alone.

## 6. Bottom Line for Physician Discussion
Outside approved autoimmune/oncologic indications, low-dose methotrexate shows **null hard-outcome efficacy** in CIRT, **null 52-week knee OA results**, and proven randomized harms (SCC skin cancer, GI, pulmonary, infectious, hematologic). Reserve strictly for indicated specialist care.

```json
{
  "id": "low_dose_methotrexate",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Méthotrexate à faible dose",
  "name_en": "Low-Dose Methotrexate",
  "subtitle_fr": "Antimétabolite antifolique (Rx) — Échec cardiovasculaire (CIRT) et toxicités majeures",
  "subtitle_en": "Antifolate DMARD (Rx) — Null CVD Outcome (CIRT) & Serious Toxicity Profile",
  "verdict_fr": "Tier 4 — Non soutenu pour la longévité hors indication (rapport bénéfice/risque défavorable)",
  "verdict_en": "Tier 4 — Not Supported for Healthy-Aging Longevity (Unfavorable Risk-Benefit)",
  "profile_fr": "Le méthotrexate à faible dose est un médicament générique sur ordonnance (DMARD) approuvé dans la polyarthrite rhumatoïde, le psoriasis sévère et certaines indications oncologiques ou pédiatriques. Hors autorisation, il a été étudié contre l'inflammation liée à l'âge via la voie de l'adénosine, AMPK, JAK/STAT et HMGB1. Contrairement aux cohortes auto-immunes, son usage préventif en longévité chez l'adulte sain n'est pas validé : le grand essai CIRT a échoué sur les événements cardiovasculaires et la mortalité, avec un profil de toxicité significatif réservant cette molécule à un suivi médical spécialisé.",
  "profile_en": "Low-dose methotrexate is an off-patent prescription antifolate DMARD approved for rheumatoid arthritis, polyarticular JIA, severe psoriasis, and specific oncology regimens. It has attracted repurposing interest for inflammaging via adenosine signaling, AMPK, JAK/STAT, and HMGB1 modulation. However, outside active autoimmune disease, human translation failed: the landmark CIRT trial showed zero cardiovascular benefit and increased serious adverse events. It is strictly a physician-managed prescription drug, not a healthy-aging candidate.",
  "dose_form_fr": "Synthèse d'information médicale uniquement — aucune posologie personnelle ni automédication. Les formes prescrites existent en comprimés oraux ou en solutions injectables sous-cutanées. Dans les essais publiés en cardiologie ou arthrose, les schémas hebdomadaires observés allaient généralement de 10 à 25 mg une fois par semaine (cible 15–20 mg/semaine dans CIRT), toujours associés à une supplémentation en acide folique (1 mg/jour, 6 jours/semaine dans les analyses CIRT) et à un contrôle biologique régulier. Une prise quotidienne accidentelle à la place d'une prise hebdomadaire peut être mortelle.",
  "dose_form_en": "Doctor-discussion summary only — no personal dosing or self-medication advice. Prescription formulations include oral tablets and parenteral solutions. Published non-oncologic trials evaluated strictly once-weekly regimens: 15–20 mg/week target in CIRT (median 15 mg/week, paired with folic acid 1 mg/day 6 days/week in safety analyses), 20 mg/week in hand OA (METHODS), 10–25 mg/week in PROMOTE, and up to 15 mg/week in the 2025 knee OA RCT. Medication errors taking weekly regimens daily have caused fatal toxicity per FDA labeling.",
  "safety_fr": "Avertissement encadré FDA : toxicité embryo-fœtale, hypersensibilité grave/anaphylaxie et réactions fatales médullaires, digestives, hépatiques, pulmonaires, rénales et cutanées. Contre-indications formelles FDA : grossesse (hors oncologie) et hypersensibilité sévère. Dans CIRT (vs placebo) : cancers cutanés HR 2,05 (épidermoïde HR 3,31), troubles digestifs HR 1,91, pulmonaires HR 1,52, infections HR 1,15, cytopénies HR 1,15 (pancytopénie 0,54 %). Chez les dialysés (2026), décès ou hospitalisation à 90 jours : 29,1 % vs 7,1 % sous hydroxychloroquine (aRR 3,14). À éviter en cas d'atteinte hépatique chronique/alcoolisme, dyscrasie sanguine ou insuffisance rénale sévère.",
  "safety_en": "FDA Boxed Warning covers embryo-fetal toxicity, severe hypersensitivity/anaphylaxis, and fatal bone marrow, GI, hepatic, pulmonary, renal, and skin toxicities. Formal FDA contraindications: pregnancy (non-neoplastic use) and severe hypersensitivity. In CIRT vs placebo: skin cancer HR 2.05 (SCC HR 3.31 [1.63–6.71]), GI HR 1.91, pulmonary HR 1.52, infection HR 1.15, hematologic HR 1.15, pancytopenia 0.54%, two-line cytopenia 3.9%. In dialysis (2026), 90-day death/hospitalization hit 29.1% vs 7.1% with HCQ (aRR 3.14). Avoid in heavy alcohol use, chronic liver disease, blood dyscrasias, or severe CKD.",
  "human_evidence_fr": "L'essai pivot de phase 3 CIRT (NEJM 2019, n=4 786, suivi médian 2,3 ans) chez des coronariens diabétiques ou avec syndrome métabolique a été arrêté pour futilité : critère cardiovasculaire composite HR 0,96 (IC95 % 0,79–1,16 ; critère initial HR 1,01) sans baisse d'IL-1β, d'IL-6 ni de CRP. Les baisses de risque cardiovasculaire observées en polyarthrite rhumatoïde relèvent d'études observationnelles confondues. Dans l'arthrose inflammatoire, les résultats sont mitigés : amélioration modeste de la douleur dans la main (METHODS, n=97, −9,9 mm EVA, p=0,037) et le genou (PROMOTE, n=155, −0,79 NRS, p=0,030), mais essai négatif sur 52 semaines en 2025 (n=215, différence 0,3 mm EVA).",
  "human_evidence_en": "The landmark Phase 3 CIRT RCT (NEJM 2019, n=4,786; median 2.3 yr) in stable CAD plus T2D/metabolic syndrome stopped early for futility: final MACE HR 0.96 (95% CI 0.79–1.16; original HR 1.01, 0.82–1.25), failing to lower IL-1β, IL-6, or CRP. Apparent CVD/mortality benefits in RA cohorts remain observational and confounded by autoimmune disease control. Inflammatory OA RCTs are mixed: modest 6-month pain gains in hand OA (METHODS, n=97, −9.9 mm VAS, p=0.037) and knee OA (PROMOTE, n=155, −0.79 NRS, p=0.030), contradicted by a null 52-week knee OA RCT (2025, n=215; VAS diff 0.3 mm, −6.7 to 7.3).",
  "pk_liver_fr": "Biodisponibilité orale ~60 % (≤30 mg/m²), Tmax 0,75–6 h (ralenti par l'alimentation), liaison protéique ~50 %, faible passage du LCR. Demi-vie plasmatique 3–10 h, mais rétention tissulaire prolongée des polyglutamates actifs intracellulaires. Élimination surtout rénale (filtration glomérulaire + sécrétion tubulaire saturable entre 7,5 et 30 mg ; voie biliaire ≤10 %) : la fonction rénale (DFGe/ClCr) conditionne la clairance. Interactions : AINS, IPP, pénicillines, vancomycine, salicylés. Suivi recommandé : NFS-plaquettes, ALAT/ASAT/albumine, créatinine/DFGe, sérologies VHB/VHC et test de grossesse. En 2026 (n=2 414), seuls 0,09 % des bilans (1,11/100 PA) étaient cliniquement significatifs. Risque de fibrose hépatique accru au-delà de 1,5 g cumulé.",
  "pk_liver_en": "Oral bioavailability averages ~60% (≤30 mg/m²); Tmax 0.75–6 h (delayed by food); ~50% protein-bound; minimal CSF penetration at standard doses. Plasma t½ is 3–10 h, yet intracellular active polyglutamates persist longer. Excretion is primarily renal (filtration plus saturable tubular secretion at 7.5–30 mg; biliary ≤10%), making eGFR/CLcr the key clearance determinant. Interactions include NSAIDs, PPIs, penicillins, vancomycin, and salicylates. Monitoring centers on CBC, ALT/AST/albumin, creatinine/eGFR, HBV/HCV, and pregnancy testing (lipids/HbA1c/K+ are non-specific baseline labs). A 2026 cohort (n=2,414) found 0.09% clinically significant test yield (1.11/100 py); hepatic fibrosis risk rises above 1.5 g cumulative dose.",
  "pmids": [
    "30415610",
    "32066146",
    "33201596",
    "40455462",
    "37839420",
    "39074374",
    "43245240",
    "42124385"
  ],
  "refs": [
    {
      "label": "NEJM 2019 — CIRT Cardiovascular RCT (PMID 30415610)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415610/"
    },
    {
      "label": "Ann Intern Med 2020 — CIRT Adverse Events (PMID 32066146)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32066146/"
    },
    {
      "label": "JAMA Intern Med 2025 — Knee OA RCT (PMID 40455462)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40455462/"
    },
    {
      "label": "JAMA Intern Med 2026 — Lab Monitoring Cohort (PMID 43245240)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43245240/"
    },
    {
      "label": "ClinicalTrials.gov — CIRT (NCT01594333)",
      "url": "https://clinicaltrials.gov/study/NCT01594333"
    },
    {
      "label": "FDA DailyMed — Methotrexate Tablets Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2609da8f-80dc-448e-8eba-35d11488ce7f"
    }
  ]
}
```