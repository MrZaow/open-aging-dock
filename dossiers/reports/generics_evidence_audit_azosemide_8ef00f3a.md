<!-- task_key=generics_evidence_audit:azosemide | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_4 (Not Supported for Longevity)

**Doctor-discussion summary only — no personal dosing or self-medication advice.** Azosemide (JP19 D01323; Diart in Japan; absent from US Drugs@FDA) is a long-acting sulfonamide loop diuretic (NKCC2/NKCC1 inhibitor, CAS 27589-33-9) used for edema and chronic heart failure (CHF) congestion. It has **zero human trials assessing aging, healthspan, or longevity** in healthy adults, **null all-cause mortality** vs furosemide in modern RCT meta-analyses, class electrolyte/renal risks, and a **2025 in vitro glyoxalase-I (GLO1) inhibition alert** tied to advanced glycation endproduct (AGE) accumulation.

### Landmark Human Trials (CHF & Edema — Active Comparator Only)
- **J-MELODIC (PMID 22451450, 2012):** Open-label PROBE RCT (n=320, NYHA II–III CHF, mean age 71 yr, median 35.2 mo). Composite CV death/unplanned HF hospitalization: 23 vs 34 events favoring azosemide over furosemide (HR 0.55, 95% CI 0.32–0.95, P=0.03); secondary HF admission/modification HR 0.60 (0.36–0.99, P=0.048). Subanalysis (PMID 28105515, n=288) showed greater 1-yr BNP decline (P<0.01) without LV echo superiority.
- **2026 Meta-Analysis (PMID 42115365, Eur J Clin Pharmacol):** 23 RCTs (n=4,902). Alternative loop diuretics (torsemide, azosemide, piretanide) vs furosemide yielded **no mortality reduction** (RR 1.00, 95% CI 0.89–1.12, P=0.95) or hospitalization reduction (RR 0.99, 0.84–1.17, P=0.92). Azosemide weight change (MD -1.00 kg, -1.42 to -0.58) derived from one small study.
- **Meta-Analyses / NMAs (PMID 32783109, 2021, 54 studies, n=10,740; READY PMID 30874955, 2019, 34 RCTs, n=2,647; PMID 31287791, 2019, 12 studies):** No significant mortality, CV mortality, or readmission superiority across loop diuretics. Azosemide and torasemide reduced BNP; READY ranked torasemide best for HF hospitalization.
- **Smaller RCTs / Crossovers:** COLD-CHF (PMID 22365947, n=98, 3 mo) lowered weight, BNP, and ANP vs furosemide without creatinine/K+/renin shifts. Double-blind edema/ascites RCT (PMID 16216060, n=223, 2 wk) matched furosemide (AEs 23.01% vs 21.01%: hypokalemia, hyperuricemia, hypertriglyceridemia, thirst). A 123I-MIBG crossover (PMID 21602550, n=22, 6 mo each) blunted sympathetic tone vs furosemide, whereas a crossover vs torasemide (PMID 19430310, n=30, 3 mo each) favored torasemide on LV wall stress/aldosterone while azosemide raised norepinephrine (370→481 pg/mL).
- **Observational Cohorts (confounded):** West Tokyo HF Registry (PMID 35730147, n=2,680) pooled long-acting diuretics (HR 0.80 composite, 0.73 death); HFpEF cohort (PMID 33693128, n=301) IPTW HR 0.46; CONTENTED (PMID 31162245, PSM n=72) showed similar 24-mo events and slower 36-mo eGFR drop (58.6→50.3 vs 56.5→43.2 mL/min/1.73 m², P=0.032).

### Observed Trial Regimens (Context Only — Not Dosing Advice)
- Edema/ascites DB RCT (PMID 16216060): 30 mg/d cardiac/renal (escalated to 60 mg/d at day 3 if inadequate); 60 mg/d hepatogenic (up to 90 mg/d).
- CHF / nocturia: 60 mg/d for 3 mo (PMID 19430310), 60–90 mg/d for 5 d (PMID 10047639), and 60 mg daytime oral for high-hANP nocturia (PMID 11676358). J-MELODIC's abstract omits its exact mg dose.

### Pharmacokinetics, Safety & GLO1 Alert
- **PK (PMID 14520682, 6617067, 3311532):** Lag ~1 h, Tmax 3–4 h, t1/2 2–3 h (2.03 h mean), diuretic effect 10–12 h. Low oral bioavailability (~10%–20.4%) via first-pass metabolism; >95% albumin-bound; Vdβ 0.262 L/kg; CLtot 112 mL/min, CLr 41.6 mL/min (hepatic glucuronidation dominates; parent + glucuronide only in humans). Proximal tubular organic-acid secretion competes with NSAIDs.
- **GLO1 / Aging Flag (PMID 40200695, 2025):** Inhibits recombinant GLO1 by 97% at 100 µM (phenyltetrazole core), impairing proliferation and raising methylglyoxal-derived AGEs in HK-2 renal and EA.hy926 endothelial cells. Though 100 µM (~37 µg/mL) exceeds unbound clinical plasma exposure, it cautions against prolonged off-label use.
- **Contraindications & Interactions (class):** Anuria, severe dehydration, severe hypokalemia/hyponatremia, hepatic coma/precoma, sulfonamide allergy; pregnancy/lactation caution. Interactions: NSAIDs, digoxin, lithium, aminoglycosides.
- **Monitoring:** K+, Na+, Mg2+, Cl-, eGFR/creatinine, BUN, bicarbonate, uric acid, fasting lipids, HbA1c/glucose, BP/orthostasis, weight, auditory symptoms.

### Regulatory & Off-Label Status
No longevity indication anywhere. Not FDA-approved (absent from Drugs@FDA/labels); Rx tablet in Japanese Pharmacopoeia (JP19, Diart). Reserve strictly for physician-directed CHF/edema where approved; avoid off-label longevity repurposing.

```json
{
  "id": "azosemide",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Azosémide",
  "name_en": "Azosemide",
  "subtitle_fr": "Diurétique de l'anse à longue durée d'action (JP19, hors FDA) — aucun rationnel de longévité",
  "subtitle_en": "Long-acting loop diuretic (JP19, non-FDA) — no longevity rationale",
  "verdict_fr": "TIER 4 — Non soutenu pour la longévité. Aucun essai clinique de vieillissement sain ; mortalité toutes causes neutre vs furosémide en méta-analyses (2019–2026), risques électrolytiques/rénaux de classe, non approuvé FDA et signal in vitro 2025 d'inhibition de GLO1 (accumulation d'AGE). À réserver aux indications d'œdème ou d'insuffisance cardiaque approuvées sous suivi médical.",
  "verdict_en": "TIER 4 — Not supported for longevity. Zero healthy-aging human trials; null all-cause mortality vs furosemide in 2019–2026 RCT meta-analyses, class electrolyte/renal risks, no FDA approval, and a 2025 in vitro GLO1-inhibition signal (AGE accumulation). Reserve strictly for approved edema or heart-failure indications under physician supervision.",
  "profile_fr": "L'azosémide (CAS 27589-33-9, D01323 JP19, Diart au Japon ; absent de Drugs@FDA) est un diurétique de l'anse sulfamidé inhibant les cotransporteurs NKCC2 (branche ascendante large de Henle) et NKCC1. Contrairement au furosémide (~6 h), son action diurétique dure 10–12 h, limitant les pics natriurétiques et l'activation sympathique réflexe dans l'insuffisance cardiaque chronique (ICC). Il est strictement hors indication anti-âge ou longévité. Aucune donnée de survie sur animal sain n'existe ; seule une étude chez le rat Dahl hypertendu insuffisant cardiaque rapporte moins de fibrose myocardique vs furosémide. En 2025, un criblage in vitro (PMID 40200695) a identifié son noyau phényltétrazole comme inhibiteur de la glyoxalase I (GLO1, -97 % à 100 µM), favorisant l'accumulation d'AGE dérivés du méthylglyoxal : signal mécanistique potentiellement pro-vieillissement.",
  "profile_en": "Azosemide (CAS 27589-33-9, JP19 D01323, Diart in Japan; absent from Drugs@FDA) is a sulfonamide loop diuretic inhibiting NKCC2 (thick ascending limb of Henle) and NKCC1 cotransporters. Unlike short-acting furosemide (~6 h), its diuretic duration spans 10–12 h, blunting abrupt natriuretic spikes and reflex sympathetic surges in chronic heart failure (CHF). It carries no anti-aging or longevity indication. No healthy-animal lifespan trial exists; only a Dahl salt-sensitive HF rat model reported reduced LV fibrosis vs furosemide. Notably, a 2025 in vitro screen (PMID 40200695) found its phenyltetrazole moiety inhibits glyoxalase I (GLO1, 97% at 100 µM), driving methylglyoxal-derived AGE accumulation in renal/endothelial cells—a potentially pro-aging mechanistic flag at supratherapeutic concentrations.",
  "dose_form_fr": "Usage sur ordonnance uniquement (comprimés oraux inscrits à la Pharmacopée japonaise JP19 ; aucun schéma personnel recommandé ici). Dans les essais publiés chez l'humain — exclusivement pour œdème, ascite, ICC ou nycturie liée à un hANP élevé — les schémas observés étaient de 30 mg/j (portés à 60 mg/j selon la diurèse) dans l'œdème cardiaque ou rénal et de 60 mg/j (jusqu'à 90 mg/j) dans l'œdème hépatique (essai DB, n=223, 2 sem., PMID 16216060), de 60 mg/j dans un croisement ICC sur 3 mois (PMID 19430310), et de 60–90 mg/j sur 5 jours (PMID 10047639). Aucun schéma n'a été étudié pour la longévité chez l'adulte sain ; l'usage hors AMM anti-âge est déconseillé. Toute discussion thérapeutique relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Prescription-only (oral tablets listed in Japanese Pharmacopoeia JP19; no personal dosing advice is given). Strictly as observed trial regimens in published human studies—for edema, ascites, CHF, or high-hANP nocturia only—investigators tested 30 mg/d (escalated to 60 mg/d for inadequate day-3 response) in cardiac/renal edema and 60 mg/d (up to 90 mg/d) in hepatogenic edema (2-wk DB RCT, n=223, PMID 16216060), 60 mg/d in a 3-mo CHF crossover (PMID 19430310), and 60–90 mg/d for 5 days (PMID 10047639). J-MELODIC's primary abstract does not specify its dose. Zero regimens have been tested for healthy-adult longevity; off-label longevity use is discouraged. Any clinical decision belongs strictly with a licensed physician.",
  "safety_fr": "Risques majeurs de classe des diurétiques de l'anse sulfamidés (absents de Drugs@FDA) : hypokaliémie, hyponatrémie, hypomagnésémie, alcalose métabolique, déshydratation, hypotension orthostatique/chutes, insuffisance rénale fonctionnelle, hyperuricémie/goutte, hypertriglycéridémie et soif (taux d'EI 23,01 % vs 21,01 % furosémide, PMID 16216060). Contre-indications de classe : anurie, déplétion hydrosodée sévère, troubles électrolytiques majeurs, encéphalopathie/coma hépatique, hypersensibilité aux sulfamides ; prudence grossesse/allaitement. Interactions clés : AINS (compétition sur la sécrétion tubulaire organique, PMID 14520682), digoxine, lithium, aminosides. Signal préclinique 2025 : inhibition GLO1/AGE (100 µM in vitro, pertinence clinique incertaine). Suivi biologique : ionogramme (K+, Na+, Mg2+, Cl-), créatinine/DFGe, urée, bicarbonates, acide urique, lipides, glycémie/HbA1c, poids/TA.",
  "safety_en": "Class risks of sulfonamide loop diuretics (no FDA label): hypokalemia, hyponatremia, hypomagnesemia, metabolic alkalosis, volume depletion, orthostasis/falls, prerenal azotemia, hyperuricemia/gout, hypertriglyceridemia, and thirst (23.01% AEs vs 21.01% furosemide, PMID 16216060). Class contraindications: anuria, severe dehydration, severe uncorrected electrolyte depletion, hepatic coma/precoma, sulfonamide hypersensitivity; caution in pregnancy/lactation. Key interactions: NSAIDs (compete for proximal organic acid secretion, PMID 14520682), digoxin (hypokalemic arrhythmia), lithium, aminoglycosides. 2025 preclinical flag: GLO1 inhibition/AGE buildup (100 µM in vitro; clinical relevance uncertain). Lab monitoring: K+, Na+, Mg2+, Cl-, eGFR/creatinine, BUN, bicarbonate, uric acid, fasting lipids, HbA1c/glucose, weight, BP.",
  "human_evidence_fr": "Aucun essai clinique humain sur le vieillissement ou la longévité. Toute la preuve concerne l'ICC ou l'œdème face à un comparateur actif (furosémide, non placebo). L'essai J-MELODIC (PROBE, n=320, NYHA II–III, 35,2 mois, PMID 22451450) réduit le critère composite décès CV/hospitalisation IC (HR 0,55 ; IC95 % 0,32–0,95 ; p=0,03), mais l'effet est absent en méta-analyses : en 2026 (23 ECR, n=4 902, PMID 42115365), les alternatives au furosémide ne réduisent ni la mortalité totale (RR 1,00 ; IC95 % 0,89–1,12) ni les hospitalisations (RR 0,99 ; 0,84–1,17). READY (34 ECR, n=2 647, PMID 30874955) et PMID 32783109 (54 études, n=10 740) ne trouvent pas d'avantage de survie ; baisse du BNP observée (COLD-CHF, PMID 22365947). Les cohortes japonaises (HFpEF, CONTENTED) restent observationnelles et sujettes aux facteurs confondants.",
  "human_evidence_en": "Zero human trials on healthy aging or longevity. All clinical evidence evaluates CHF or edema against an active comparator (furosemide, not placebo). J-MELODIC (open-label PROBE, n=320, NYHA II–III, median 35.2 mo, PMID 22451450) lowered composite CV death/unplanned HF hospitalization (23 vs 34 events; HR 0.55, 95% CI 0.32–0.95, p=0.03), with greater BNP reduction (p<0.01). However, pooled meta-analyses show no survival advantage: the 2026 review (23 RCTs, n=4,902, PMID 42115365) found alternative loop diuretics vs furosemide did not reduce all-cause mortality (RR 1.00, 95% CI 0.89–1.12) or hospitalizations (RR 0.99, 0.84–1.17). READY (34 RCTs, n=2,647, PMID 30874955) and PMID 32783109 (54 studies, n=10,740) confirmed null mortality differences, though BNP fell (COLD-CHF, PMID 22365947). Observational cohorts (HFpEF, CONTENTED) remain confounded.",
  "pk_liver_fr": "Après prise orale à jeun chez l'humain : temps de latence ~1 h, Tmax 3–4 h, demi-vie terminale 2–3 h (2,03 h en moyenne, PMID 14520682), action diurétique prolongée 10–12 h. Biodisponibilité orale faible et variable (~10 % à 20,4 % selon les études ; ~2 % excrété inchangé dans les urines per os vs ~20 % IV) en raison d'un important effet de premier passage intestinal/hépatique. Liaison protéique à l'albumine >95 %, volume de distribution faible (Vdβ 0,262 L/kg). Clairance totale 112 mL/min, rénale 41,6 mL/min : élimination majoritairement non rénale/hépatique par glucuronoconjugaison (seuls l'azosémide inchangé et son glucuronide sont détectés chez l'humain), complétée par sécrétion tubulaire proximale active via la voie des acides organiques (compétition avec les AINS). Altération attendue en insuffisance rénale ou hépatique sévère ; suivi prudent.",
  "pk_liver_en": "Oral fasting PK in healthy humans: absorption lag ~1 h, Tmax 3–4 h, terminal half-life 2–3 h (mean 2.03 h, PMID 14520682), yet sustained diuretic activity lasting 10–12 h. Absolute oral bioavailability is low and variable (~10% to 20.4% across studies; ~2% excreted unchanged orally vs ~20% IV) owing to pronounced first-pass metabolism. Plasma protein binding exceeds 95% (human serum albumin) with low distribution volume (Vdβ 0.262 L/kg). Total body clearance is 112 mL/min and renal clearance 41.6 mL/min: elimination is predominantly non-renal/hepatic via glucuronidation (only parent drug and glucuronide detected in humans), plus active proximal tubular secretion through the organic acid pathway (subject to NSAID competition). Exposure and response may shift substantially in severe renal or hepatic impairment.",
  "pmids": [
    "22451450",
    "42115365",
    "32783109",
    "30874955",
    "22365947",
    "16216060",
    "14520682",
    "40200695"
  ],
  "refs": [
    {
      "label": "J-MELODIC RCT (Circ J 2012, PMID 22451450)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22451450/"
    },
    {
      "label": "Loop Diuretics Meta-Analysis (Eur J Clin Pharmacol 2026, PMID 42115365)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42115365/"
    },
    {
      "label": "Diuretics Combined Meta-Analysis (Heart Fail Rev 2021, PMID 32783109)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32783109/"
    },
    {
      "label": "READY Network Meta-Analysis (Heart Fail Rev 2019, PMID 30874955)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30874955/"
    },
    {
      "label": "Azosemide PK/PD Review (Biopharm Drug Dispos 2003, PMID 14520682)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14520682/"
    },
    {
      "label": "GLO1 Inhibition Study (Biotechnol Appl Biochem 2025, PMID 40200695)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40200695/"
    }
  ]
}
```