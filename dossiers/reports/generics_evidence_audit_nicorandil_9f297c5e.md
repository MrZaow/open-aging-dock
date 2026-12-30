<!-- task_key=generics_evidence_audit:nicorandil | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Nicorandil — Clinical Evidence Audit (Rx-Only, Doctor Discussion)

> **Notice:** Physician-discussion summary only — **not** personal dosing or self-medication advice. **Not FDA-approved** (US); EU/UK **second-line** stable angina only.

## 1. Verdict: `TIER_3`
Nicorandil combines a nitrate-like NO donor (epicardial/venous dilation) with a `K_ATP`/`mitoK_ATP` opener (microvascular dilation, ischemic preconditioning). It shows targeted coronary and microvascular RCT signals, yet **no human RCT tests lifespan, biological age, or primary prevention in healthy adults**. Serious ulceration-perforation risks and hemodynamic interactions limit off-label longevity use.

## 2. Landmark Human Evidence
- **IONA — Stable Angina RCT (`Lancet` 2002; PMID: 11965271):** 5,126 patients (mean 1.6 yr), 20 mg BID vs placebo atop standard care. Primary composite (CHD death, non-fatal MI, unplanned chest-pain admission) fell 15.5% to 13.1% (**HR 0.83, 95% CI 0.72–0.97, p = 0.014**), mainly fewer admissions. CHD death/non-fatal MI missed significance (5.2% vs 4.2%, HR 0.79, 0.61–1.02, p = 0.068); ACS (HR 0.79, p = 0.028) and all CV events (HR 0.86, p = 0.027) improved.
- **J-WIND — Acute MI RCT (`Lancet` 2007; PMID: 17964349):** 276 IV nicorandil vs 269 placebo randomized (median 2.5 yr). **Neutral** on infarct size (total CK ratio **0.995, 0.878–1.138, p = 0.94**) and acute LVEF.
- **JCAD Cohort (`Circ J` 2010; PMID: 20081320):** Propensity-matched registry (2,558 pairs / 13,812 CAD patients; 2.7 yr). Lower all-cause death (**HR 0.65, p = 0.0008**), cardiac death (-56%), fatal MI (-56%), vascular death (-71%), and CHF (-33%), regardless of sulfonylureas. Observational confounding limits causal claims.
- **PCI Meta-Analyses (PMID: 31308321; 39280403):** 18 RCTs (`Int Heart J` 2019) reported lower PPCI/EPCI mortality (Peto OR 0.44 and 0.41) and PPCI HF (RR 0.36); 14 studies (`Cureus` 2024, n = 1,762) showed lower PMI (RR 0.73, 0.61–0.86) and MACE (RR 0.76, 0.58–0.99). Small trials and heterogeneous regimens limit certainty.
- **HFpEF + CMD RCT (`Hellenic J Cardiol` 2026; PMID: 42933567):** 113 patients (CFR < 2.0, no obstructive stenosis), 24 mo. Improved 6-min walk, CFR, NT-proBNP, and SF-36 QoL; non-significant mortality/HF trend.
- **SMArT-HS (`NCT04120766`):** NIA Phase 2 trial targeting *ABCC9*/K_ATP pathways in hippocampal sclerosis of aging completed Sept 2026; peer-reviewed results pending.

## 3. Observed Trial Regimens (Context Only — NOT Dosing Advice)
- **IONA (stable angina):** Oral 20 mg twice daily added to background antianginal care.
- **J-WIND (acute MI):** IV bolus 0.067 mg/kg, then 1.67 µg/kg/min for 24 h.
- **Translational note (PMID: 43037234):** 2026 review cites dose-limiting hypotension and the need for mitoK_ATP-selective analogs.

## 4. Safety, Contraindications & Lab Monitoring
- **Ulcerations/Perforation:** Serious, PPI-refractory oral, GI, anal, peristomal, skin, and ocular ulcers require **permanent discontinuation**. Systematic review (PMID: 26861848): oral ulcers 0.2%, anal 0.07–0.37%; dose correlates with healing time (Spearman 0.525, p < 0.001). Diverticular stoma series ≥40 mg/day (PMID: 23039135): fistula 92% (11/12) vs 0%, perforation 50% (6/12) vs 21%, parastomal ulcers 100% vs 8%.
- **Contraindications (EMA/MHRA SmPC):** Shock, severe hypotension, LV failure with low filling pressure, cardiac decompensation/acute pulmonary edema, hypovolemia, hypersensitivity, **PDE5 inhibitors** (sildenafil, tadalafil, vardenafil), and **riociguat** (sGC stimulator).
- **Interactions:** Aspirin/NSAIDs/corticosteroids raise GI perforation/bleeding risk; RAAS blockers/K+-sparing diuretics raise hyperkalemia risk (intractable case in diabetic nephropathy, PMID: 25566721).
- **Monitoring:** BP/HR, orthostasis; **K+ and eGFR/creatinine** (CKD/diabetes or ACEi/ARB); **CBC/Hb** and prompt GI check for ulcers/bleeding; liver panel in severe hepatic disease; baseline **lipids/HbA1c**.

## 5. Pharmacokinetics & Off-Label Status
Rapid absorption (~75% bioavailability, minimal first-pass, Tmax 30–60 min); main elimination **t½ ~1 h**; hepatic denitration to nicotinamide pathway; <20% urinary excretion. No clinically relevant PK shifts in elderly, liver disease, or chronic renal failure per SmPC, though caution applies in severe impairment. **Status:** EU/UK/Japan/Australasia second-line stable angina only; **not FDA-approved**; off-label/unproven for healthy longevity.

```json
{
  "id": "nicorandil",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Nicorandil",
  "name_en": "Nicorandil",
  "subtitle_fr": "Activateur KATP / donneur de NO — angor de 2e intention (hors AMM longévité)",
  "subtitle_en": "KATP opener / NO donor — second-line angina (off-label for longevity)",
  "verdict_fr": "Verdict TIER 3 (données cardiovasculaires ciblées, non démontré pour la longévité saine). L'essai pivot IONA réduit le critère composite coronarien dans l'angor stable (HR 0,83), surtout via les hospitalisations, sans significativité sur décès coronarien/IDM (p = 0,068). Un ECR 2026 améliore la capacité d'effort dans l'ICFEp avec dysfonction microvasculaire, tandis que J-WIND (IDM aigu) reste neutre. Aucun ECR de longévité ni d'horloge biologique n'existe, et le profil de risque (ulcérations/perforations digestives, hyperkaliémie, hypotension) ainsi que le statut hors AMM / non approuvé FDA limitent l'usage à la discussion médicale spécialisée.",
  "verdict_en": "TIER 3 verdict (targeted cardiovascular data; unproven for healthy longevity). The landmark IONA trial cut the composite coronary endpoint in stable angina (HR 0.83), mainly via fewer chest-pain admissions, while CHD death/non-fatal MI missed significance (p = 0.068). A 2026 RCT improved exercise capacity in HFpEF with microvascular dysfunction, whereas J-WIND (acute MI) was neutral. With zero healthy-longevity or biological-age RCTs, non-FDA-approved status, EU/UK second-line restriction, and serious ulceration/perforation, hyperkalemia, and hypotension risks, discussion remains strictly specialist-guided.",
  "profile_fr": "Molécule hybride à double mécanisme : effet dérivé nitré (libération de NO / GMPc dilatant les veines et artères épicardiques) et ouverture des canaux potassiques ATP-dépendants (KATP / mitoKATP, vasodilatation microvasculaire et mimétisme du préconditionnement ischémique). En Europe/Royaume-Uni, son indication est restreinte à l'angor stable en 2e intention après échec, intolérance ou contre-indication des bêtabloquants/inhibiteurs calciques. Non approuvé par la FDA aux États-Unis. L'intérêt géroscientifique repose surtout sur la voie ABCC9/KATP (essai phase 2 SMArT-HS NCT04120766 dans la sclérose hippocampique liée à l'âge, terminé en sept. 2026, résultats évalués par les pairs en attente).",
  "profile_en": "Dual-mechanism hybrid agent: nitrate-like NO donor (cGMP-mediated venous and epicardial coronary dilation) plus ATP-sensitive potassium channel opener (KATP / mitoKATP, microvascular dilation and ischemic-preconditioning mimic). In Europe and the UK, labeling restricts it to second-line symptomatic stable angina after beta-blockers or calcium-channel blockers fail or are unsuitable. Not FDA-approved in the United States. Geroscience interest focuses on ABCC9/KATP signaling (NIA Phase 2 SMArT-HS trial, NCT04120766, in hippocampal sclerosis of aging completed Sept 2026; peer-reviewed results pending).",
  "dose_form_fr": "Comprimés oraux (formulation injectable hospitalière au Japon). Aucune recommandation posologique personnelle ici — protocoles observés dans les essais cliniques uniquement : dans IONA (angor stable, n = 5 126), 20 mg per os deux fois par jour en ajout du traitement anti-angoreux standard ; dans J-WIND (IDM aigu), bolus IV de 0,067 mg/kg puis perfusion de 1,67 µg/kg/min pendant 24 h. Tout schéma, adaptation ou arrêt relève exclusivement d'un médecin prescripteur.",
  "dose_form_en": "Oral tablets (hospital IV formulation used in Japan). No personal dosing advice — observed clinical trial regimens only: in IONA (stable angina, n = 5,126), 20 mg orally twice daily added to standard antianginal care; in J-WIND (acute MI), IV bolus 0.067 mg/kg followed by 1.67 µg/kg/min infusion for 24 h. Initiation, titration, or discontinuation belongs exclusively to a supervising physician.",
  "safety_fr": "Risque majeur d'ulcérations sévères (buccales, digestives, anales, péristomiales, cutanées, oculaires) réfractaires aux IPP, pouvant évoluer vers fistule, hémorragie ou perforation (risque accru dans la diverticulose ; arrêt définitif impératif si ulcération). Contre-indications absolues (EMA/MHRA) : choc/hypotension sévère, insuffisance VG à basses pressions de remplissage, décompensation/OAP, hypovolémie, inhibiteurs de la PDE5 (sildénafil, tadalafil, vardénafil) et stimulateurs de sGC (riociguat). Interactions : AINS, aspirine, corticoïdes (ulcère/perforation), bloqueurs du SRAA (hyperkaliémie). Suivi médical : PA/FC, K+, eGFR/créatinine, NFS/hémoglobine si signe digestif, bilan hépatique en cas d'atteinte sévère, lipides/HbA1c du terrain CV.",
  "safety_en": "Major risk of severe, PPI-refractory oral, GI, anal, peristomal, cutaneous, and ocular ulcerations progressing to fistula, bleeding, or perforation (heightened in diverticular disease; permanent cessation required). Absolute contraindications (EMA/MHRA): shock, severe hypotension, LV failure with low filling pressure, cardiac decompensation/acute pulmonary edema, hypovolemia, PDE5 inhibitors (sildenafil, tadalafil, vardenafil), and sGC stimulators (riociguat). Caution with NSAIDs, aspirin, or corticosteroids (GI perforation) and RAAS blockers (hyperkalemia). Monitoring: BP/HR, serum K+, eGFR/creatinine, CBC if GI symptoms/bleeding, liver panel in severe hepatic disease, plus baseline CV lipids/HbA1c.",
  "human_evidence_fr": "IONA (Lancet 2002, n = 5 126, 1,6 an) : critère composite réduit (HR 0,83 ; p = 0,014), décès coronarien/IDM non significatif (HR 0,79 ; p = 0,068). J-WIND (Lancet 2007, 276 IV vs 269 placebo randomisés) : neutre sur la taille d'infarctus (ratio CK 0,995 ; p = 0,94). JCAD (Circ J 2010, cohorte appariée n = 2 558 paires) : mortalité totale abaissée (HR 0,65 ; p = 0,0008), mais design observationnel soumis aux biais résiduels. Méta-analyses angioplastie (2019, 2024) : baisse des lésions myocardiques (RR 0,73), MACE (RR 0,76) et mortalité sur petits ECR hétérogènes. ECR 2026 ICFEp + CMD (n = 113, 24 mois) : amélioration test de 6 min, CFR et NT-proBNP ; tendance non significative sur mortalité/hospitalisation IC. Zéro ECR de longévité saine.",
  "human_evidence_en": "IONA (Lancet 2002, n = 5,126, 1.6 yr): primary composite reduced (HR 0.83; p = 0.014), while CHD death/non-fatal MI was non-significant (HR 0.79; p = 0.068). J-WIND (Lancet 2007, 276 IV vs 269 placebo randomized): neutral on infarct size (CK ratio 0.995; p = 0.94). JCAD (Circ J 2010, propensity-matched 2,558 pairs): lower all-cause mortality (HR 0.65; p = 0.0008), though observational confounding applies. PCI meta-analyses (2019, 2024): lower PMI (RR 0.73), MACE (RR 0.76), and pooled mortality, limited by small heterogeneous RCTs. 2026 HFpEF + CMD RCT (n = 113, 24 mo): improved 6-min walk, CFR, and NT-proBNP; non-significant mortality/HF trend. Zero healthy-longevity RCTs.",
  "pk_liver_fr": "Absorption orale rapide et presque complète (~75 % de biodisponibilité, premier passage hépatique négligeable), pic plasmatique en 30 à 60 min. Demi-vie d'élimination principale d'environ 1 heure. Métabolisme hépatique majoritaire par dénitration vers la voie du nicotinamide ; moins de 20 % éliminés dans les urines (inchangé et métabolites). Selon le RCP européen/britannique, aucune modification pharmacocinétique cliniquement pertinente n'est observée chez le sujet âgé ou en cas d'atteinte hépatique ou rénale chronique ; prudence clinique maintenue dans l'insuffisance sévère (données limitées, vulnérabilité hémodynamique et risque d'hyperkaliémie).",
  "pk_liver_en": "Rapid, near-complete oral absorption (~75% bioavailability, negligible first-pass metabolism), peak plasma concentration at 30–60 min. Main elimination half-life is approximately 1 hour. Primarily metabolized via hepatic denitration into the nicotinamide pathway; less than 20% is excreted in urine as unchanged drug or metabolites. Per EU/UK SmPC, no clinically relevant PK alterations occur in elderly patients, liver disease, or chronic renal failure; however, caution applies in severe hepatic or renal impairment due to sparse clinical data and heightened hypotension or hyperkalemia susceptibility.",
  "pmids": [
    "11965271",
    "17964349",
    "20081320",
    "31308321",
    "39280403",
    "42933567",
    "26861848",
    "23039135"
  ],
  "refs": [
    {
      "label": "PubMed — IONA Trial (Lancet 2002, PMID 11965271)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11965271/"
    },
    {
      "label": "PubMed — J-WIND Trial (Lancet 2007, PMID 17964349)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17964349/"
    },
    {
      "label": "PubMed — JCAD Study (Circ J 2010, PMID 20081320)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20081320/"
    },
    {
      "label": "PubMed — HFpEF + CMD RCT (Hellenic J Cardiol 2026, PMID 42933567)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42933567/"
    },
    {
      "label": "UK MHRA — Second-Line Status & Ulcer Complications",
      "url": "https://www.gov.uk/drug-safety-update/nicorandil-ikorel-now-second-line-treatment-for-angina-risk-of-ulcer-complications"
    },
    {
      "label": "ClinicalTrials.gov — SMArT-HS (NCT04120766)",
      "url": "https://clinicaltrials.gov/study/NCT04120766"
    }
  ]
}
```