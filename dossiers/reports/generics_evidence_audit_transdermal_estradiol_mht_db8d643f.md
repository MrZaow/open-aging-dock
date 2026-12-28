<!-- task_key=generics_evidence_audit:transdermal_estradiol_mht | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## 1. Verdict Summary — `TIER_2` (Rx-Only, Indication-Specific)

Transdermal 17β-estradiol menopausal hormone therapy (MHT) is **not** a proven longevity drug for asymptomatic adults, yet it is the best-tolerated systemic estrogen route for symptomatic women aged <60 years or <10 years post-menopause without contraindications. **`TIER_2`** reflects solid indication-specific efficacy (vasomotor symptoms [VMS], genitourinary syndrome, bone-loss prevention) and superior observational thrombotic safety vs oral estrogen—balanced by neutral mortality trials, neutral long-term cognition/atherosclerosis outcomes, and **off-label** status for healthy aging.

> **Medical framing:** Doctor-discussion summary **only**; never self-medicate or adjust hormone doses independently.

## 2. Hard Endpoints vs. Surrogate Biomarkers

- **Mortality (oral CEE, not transdermal):** WHI 18-year cumulative follow-up (n=27,347, mean age 63.4 y; **PMID 28898378**) found oral CEE ± MPA had **no effect** on all-cause mortality (HR 0.99 [0.94–1.03]; CEE+MPA 1.02 [0.96–1.08]; CEE alone 0.94 [0.88–1.01]) or CV mortality (HR 1.00 [0.92–1.08]). No comparable long-term mortality RCT exists for transdermal 17β-estradiol.
- **Atherosclerosis & metabolic surrogates:**
  - **KEEPS RCT** (n=727, 6–36 mo post-menopause, 48 mo; **PMID 25069991**): transdermal E2 50 μg/d (+ cyclic oral micronized progesterone 200 mg/d × 12 d/mo) was neutral on carotid IMT (0.007 mm/y across arms), CAC, and blood pressure, though **insulin resistance improved** on tE2.
  - **ELITE RCT** (n=643; **PMID 27028912**): *oral* 17β-estradiol 1 mg/d slowed CIMT when initiated <6 y post-menopause (0.0044 vs 0.0078 mm/y, P=0.008; timing interaction P=0.007), but was neutral ≥10 y post-menopause.
- **Cognition & brain MRI:** **KEEPS Continuation** (~10 y post-trial, n=275 paired; **PMID 39570992**) showed **no long-term cognitive benefit or harm** for tE2 vs placebo. A 2026 systematic review of 24 MRI studies (**PMID 41990931**) found adverse structural changes clustered in late initiation or oral CEE, whereas early timing or transdermal E2 appeared neutral or regionally positive.
- **Bone & primary prevention:** NAMS 2022 (**PMID 35797481**) confirms MHT relieves VMS and prevents postmenopausal bone loss/fractures. Although the FDA initiated removal of broad CV/breast-cancer/dementia **boxed** warnings in November 2025 (retaining the endometrial cancer box for unopposed estrogen; DailyMed label Nov 2026), **USPSTF 2022 (PMID 36318127)** retains **Grade D** against systemic MHT solely for primary prevention of chronic conditions.

## 3. Route Safety: Transdermal vs. Oral

Bypassing hepatic first-pass metabolism avoids surges in SHBG, CRP, and procoagulant factors:
- **Venous thromboembolism (VTE):** UK QResearch/CPRD nested case-control study (80,396 cases / 391,494 controls; **PMID 30626577**): oral HRT raised VTE risk (aOR 1.58 [1.52–1.64]), while **transdermal HRT did not** (aOR 0.93 [0.87–1.01]). Meta-analysis (**PMID 18495631**): oral OR 2.5 vs transdermal OR 1.2 [0.9–1.7].
- **Stroke:** GPRD (15,710 cases / 59,958 controls; **PMID 20525678**): oral HRT RR 1.28 [1.15–1.42]; **low-dose patch RR 0.81 [0.62–1.05]**; **high-dose patch RR 1.89 [1.15–3.11]**.
- **Individualization:** Recent synthesis (**PMID 42924623**) emphasizes age, timing, route, and progestogen choice (micronized progesterone/dydrogesterone may carry more favorable breast profiles than synthetic progestins, though RCT data remain limited).

## 4. Contraindications, Monitoring & Off-Label Status

- **Contraindications (FDA):** undiagnosed genital bleeding; current/past breast cancer or estrogen-dependent neoplasia; active/prior DVT, PE, stroke, or MI; hepatic impairment/disease; thrombophilia (protein C/S/antithrombin deficiency); pregnancy; hypersensitivity. Systemic estrogen is generally contraindicated with antiphospholipid antibodies (**PMID 43110452**).
- **Monitoring:** blood pressure, lipids/triglycerides, HbA1c/glucose, LFTs (ALT/AST), eGFR/renal status (fluid retention), K+ if co-prescribed interacting agents (e.g., drospirenone), TSH/T4 if on levothyroxine, mammography, and prompt workup of abnormal bleeding.
- **Longevity use:** strictly **off-label**.

## 5. PK & Drug Interactions (FDA DailyMed Nov 2026)

Abdominal patches (0.0375–0.1 mg/d) reach steady-state Cavg 34–89 pg/mL; half-life is 5.9–7.7 h, returning to baseline within 24 h of removal. Hepatic CYP1A2/CYP3A4 metabolism with UGT1A1/UGT2B7 glucuronidation and sulfation; urinary excretion. **CYP3A4 inducers** (St. John's wort, carbamazepine, phenobarbital, rifampin) lower E2; **inhibitors** (clarithromycin, ketoconazole, ritonavir, grapefruit juice) raise exposure.

```json
{
  "id": "transdermal_estradiol_mht",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Estradiol transdermique (THM)",
  "name_en": "Transdermal Estradiol (MHT)",
  "subtitle_fr": "THM par voie cutanée sans premier passage hépatique : efficacité symptomatique/osseuse et moindre risque thromboembolique qu'oral, sans gain prouvé sur la mortalité.",
  "subtitle_en": "First-pass-sparing transdermal MHT: effective for VMS/bone loss with lower VTE risk than oral estrogen, but no proven mortality reduction or longevity approval.",
  "verdict_fr": "Verdict TIER_2 (sur ordonnance uniquement, hors AMM pour la longévité). Chez la femme ménopausée symptomatique de moins de 60 ans ou à moins de 10 ans de la ménopause sans contre-indication, l'estradiol transdermique offre une efficacité démontrée sur les symptômes vasomoteurs et la perte osseuse, avec un risque thromboembolique veineux et d'AVC à faible dose nettement plus favorable que la voie orale. En revanche, aucun essai randomisé ne démontre de baisse de la mortalité globale (WHI à 18 ans, oral CEE : HR 0,99) ni de bénéfice cognitif à long terme (KEEPS Continuation neutre à 10 ans), et l'USPSTF 2022 maintient une recommandation de grade D contre l'usage en prévention primaire des maladies chroniques.",
  "verdict_en": "TIER_2 verdict (Rx-only; off-label for longevity). For symptomatic postmenopausal women under age 60 or within 10 years of menopause onset without contraindications, transdermal 17β-estradiol delivers proven relief of vasomotor symptoms and bone-loss prevention, with markedly more favorable VTE and low-dose stroke profiles than oral estrogen. However, large randomized trials have not demonstrated all-cause mortality reduction (WHI 18-y oral CEE: HR 0.99) or durable cognitive protection (KEEPS Continuation neutral at 10 y), and the 2022 USPSTF retains a Grade D recommendation against systemic MHT solely for primary prevention of chronic conditions.",
  "profile_fr": "Œstrogène endogène principal (17β-estradiol) délivré par patch matriciel, gel ou spray cutané pour court-circuiter le premier passage hépatique. Contrairement aux œstrogènes oraux (et surtout aux œstrogènes équins conjugués), la voie transdermique préserve un ratio physiologique estradiol/estrone et évite l'élévation marquée de la SHBG, de la CRP et des facteurs procoagulants hépatiques. En géroscience, elle cible principalement l'axe vasculaire/endothélial, la sensibilité à l'insuline et le maintien osseux. Son intérêt en prévention primaire des maladies liées à l'âge reste débattu : l'hypothèse de la « fenêtre d'opportunité » (<60 ans / <10 ans post-ménopause) nuance surtout la sécurité cardiovasculaire et cérébrale sans établir d'allongement de la durée de vie.",
  "profile_en": "Bioidentical principal human estrogen (17β-estradiol) delivered via matrix patch, gel, or spray to bypass hepatic first-pass metabolism. Unlike oral estrogens—particularly conjugated equine estrogens (CEE)—transdermal delivery preserves a more physiologic estradiol-to-estrone ratio and avoids pronounced surges in SHBG, CRP, and hepatic clotting factors. In longevity research, interest centers on vascular endothelium, insulin sensitivity, and skeletal preservation. Primary prevention of age-related chronic disease remains unproven: the timing hypothesis (<60 years or <10 years post-menopause) improves cardiovascular and neurostructural safety interpretation without establishing lifespan extension.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques et les résumés réglementaires (strictement à discuter avec un médecin, aucune automédication) : dans l'essai randomisé KEEPS (48 mois), l'estradiol transdermique en patch était évalué à 50 µg/j associé à la progestérone micronisée orale cyclique (200 mg/j, 12 jours/mois) en cas d'utérus intact. L'étiquetage FDA décrit une initiation fréquente à 37,5 µg/j deux fois/semaine (symptômes vasomoteurs) ou 25 µg/j (prévention de l'ostéoporose), sur l'abdomen ou la fesse, jamais sur les seins. Les patchs transdermiques à forte dose étaient associés à un sur-risque d'AVC dans les études observationnelles (Renoux, BMJ 2010). L'association d'un progestatif est indispensable chez la femme non hystérectomisée.",
  "dose_form_en": "Regimens studied in published clinical trials and regulatory labeling (for physician discussion only; never self-medicate): in the 48-month KEEPS RCT, transdermal 17β-estradiol patch was studied at 50 μg/day alongside cyclic oral micronized progesterone (200 mg/day for 12 days/month) for endometrial protection. FDA labeling lists starting doses of 0.0375 mg/day twice weekly (vasomotor symptoms) or 0.025 mg/day (osteoporosis prevention), applied to clean dry skin of the lower abdomen or buttocks—never to the breasts. High-dose transdermal patches correlated with elevated stroke risk in observational data (Renoux, BMJ 2010). Patients with an intact uterus require adequate progestogen opposition.",
  "safety_fr": "Usage strictement hors AMM pour la longévité et la prévention primaire du vieillissement. L'encadré d'avertissement FDA (actualisé en 2025-2026 après retrait des avertissements encadrés larges sur CV/sein/démence) conserve le risque majeur de cancer de l'endomètre sous œstrogène seul chez la femme avec utérus intact. Contre-indications : saignement génital inexpliqué, antécédent/cancer du sein ou tumeur œstrogénodépendante, TVP/EP/AVC/IDM actif ou passé, insuffisance hépatique, thrombophilie (protéines C/S/antithrombine), grossesse, anticorps antiphospholipides. Surveillance médicale obligatoire : tension artérielle, bilan lipidique (triglycérides), HbA1c/glycémie, transaminases (ALT/AST), DFGe/fonction rénale (rétention hydrique), K+ si co-médications (ex. drospirénone), TSH sous lévothyroxine, mammographie régulière et exploration de tout saignement anormal.",
  "safety_en": "Strictly off-label for longevity or healthy-aging prevention. Updated 2025–2026 FDA labeling removed broad boxed warnings for CVD, breast cancer, and dementia, while retaining the endometrial cancer boxed warning for unopposed estrogen in women with an intact uterus. Key contraindications: undiagnosed genital bleeding, current/prior breast cancer or estrogen-dependent neoplasia, active/prior DVT, PE, stroke, or MI, hepatic disease/impairment, thrombophilia (protein C/S/antithrombin deficiency), pregnancy, and generally antiphospholipid antibodies. Required clinical/lab monitoring: blood pressure, lipids (including triglycerides), HbA1c/fasting glucose, LFTs (ALT/AST), eGFR/renal status (fluid retention), K+ if interacting drugs (e.g., drospirenone), TSH on levothyroxine, mammography, and evaluation of abnormal bleeding.",
  "human_evidence_fr": "Mortalité : suivi WHI à 18 ans (n=27 347, CEE oral ± MPA ; PMID 28898378) neutre sur la mortalité totale (HR 0,99 [0,94–1,03]), CV (1,00) et par cancer ; aucun grand essai de mortalité dédié au transdermique. Athérosclérose : KEEPS (n=727, patch E2 50 µg/j ; PMID 25069991) neutre sur l'IMT carotidienne (0,007 mm/an) et le score CAC à 48 mois, mais amélioration de l'insulinorésistance ; ELITE (oral E2, PMID 27028912) ralentit l'IMT si initié <6 ans post-ménopause (P=0,008), neutre ≥10 ans. Cerveau : KEEPS Continuation (n=275, ~10 ans post-essai ; PMID 39570992) neutre sur la cognition. Sécurité par voie : MTEV nulle sous transdermique (aOR 0,93 vs oral 1,58 ; BMJ 2019, PMID 30626577) et AVC neutre à faible dose (RR 0,81 vs forte dose 1,89 ; BMJ 2010, PMID 20525678). USPSTF 2022 : grade D en prévention primaire.",
  "human_evidence_en": "Mortality: WHI 18-y follow-up (n=27,347, oral CEE ± MPA; PMID 28898378) was neutral for all-cause (HR 0.99 [0.94–1.03]), CV (HR 1.00), and cancer mortality; no comparable mortality RCT exists for transdermal E2. Atherosclerosis: KEEPS (n=727, tE2 50 μg/d; PMID 25069991) showed neutral CIMT (0.007 mm/y) and CAC at 48 mo, though insulin resistance improved; ELITE (oral E2, PMID 27028912) slowed CIMT when started <6 y post-menopause (P=0.008), neutral ≥10 y. Cognition: KEEPS Continuation (n=275, ~10 y post-trial; PMID 39570992) found no long-term cognitive benefit or harm. Route safety: VTE neutral transdermally (aOR 0.93 vs oral 1.58; BMJ 2019, PMID 30626577); low-dose patch stroke RR 0.81 vs high-dose 1.89 (BMJ 2010, PMID 20525678). USPSTF 2022: Grade D for primary prevention.",
  "pk_liver_fr": "Absorption cutanée évitant le premier passage hépatique : selon le résumé FDA DailyMed (2026), les patchs abdominaux (0,0375 à 0,1 mg/j) atteignent des Cavg à l'équilibre de 34 ± 10 à 89 ± 38 pg/mL (légèrement plus élevées sur la fesse). Liaison plasmatique forte à la SHBG et à l'albumine. Demi-vie d'élimination de 5,9 à 7,7 h après patch ; retour au taux basal en 24 h après retrait. Métabolisme hépatique (CYP1A2, CYP3A4 : estradiol ↔ estrone → estriol), puis glucuronidation (UGT1A1, UGT2B7) et sulfatation avec cycle entérohépatique. Excrétion urinaire majoritaire sous forme conjuguée. Contre-indiqué en maladie hépatique active ; prudence en insuffisance rénale ou cardiaque (rétention hydrique). Interactions CYP3A4 : inducteurs (millepertuis, carbamazépine, phénobarbital, rifampicine) réduisent l'exposition ; inhibiteurs (clarithromycine, kétoconazole, ritonavir, pamplemousse) l'augmentent.",
  "pk_liver_en": "Cutaneous absorption bypasses hepatic first-pass metabolism: per updated FDA DailyMed labeling (2026), abdominal patches (0.0375–0.1 mg/d) reach steady-state mean Cavg of 34 ± 10 to 89 ± 38 pg/mL (slightly higher on buttocks). Circulates largely bound to SHBG and albumin. Elimination half-life after patch dosing is 5.9–7.7 h, returning to baseline within 24 h of removal. Hepatic metabolism proceeds via CYP1A2 and CYP3A4 (interconversion with estrone and estriol), followed by UGT1A1/UGT2B7 glucuronidation and sulfation with enterohepatic recirculation; excreted primarily in urine as conjugates. Contraindicated in active hepatic impairment; caution in renal or cardiac impairment (fluid retention). CYP3A4 inducers (St. John's wort, carbamazepine, phenobarbital, rifampin) lower E2; inhibitors (clarithromycin, ketoconazole, ritonavir, grapefruit juice) raise E2.",
  "pmids": [
    "25069991",
    "27028912",
    "28898378",
    "39570992",
    "30626577",
    "20525678",
    "36318127",
    "42924623"
  ],
  "refs": [
    {
      "label": "KEEPS Trial (Harman et al., Ann Intern Med 2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25069991/"
    },
    {
      "label": "KEEPS Continuation Study (PLoS Med 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39570992/"
    },
    {
      "label": "WHI 18-Year Mortality Follow-Up (Manson et al., JAMA 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28898378/"
    },
    {
      "label": "VTE Risk: Oral vs Transdermal HRT (Vinogradova et al., BMJ 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30626577/"
    },
    {
      "label": "USPSTF 2022 MHT Primary Prevention Statement (JAMA 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36318127/"
    },
    {
      "label": "FDA DailyMed Transdermal Estradiol Label (Rev. Nov 2026)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0500ee9b-bf4a-4432-9afe-20a7d60a6fe5"
    }
  ]
}
```