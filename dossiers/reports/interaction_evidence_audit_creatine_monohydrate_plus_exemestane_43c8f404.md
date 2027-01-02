<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_exemestane | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Creatine Monohydrate + Exemestane

## Verdict: CAUTION (Severity 2 / 4)

No published human clinical trials, pharmacokinetic (PK) drug-drug interaction studies, or case reports directly evaluate creatine monohydrate combined with exemestane. While direct PK interaction liability is low, **CAUTION (2/4)** is warranted—with **oncologist or pharmacist discussion** before use—because of **serum creatinine assay confounding**, **preclinical breast cancer progression/metastasis signals**, and **unproven musculoskeletal or bone benefit in aromatase-inhibitor (AI) users**.

## 1. Pharmacokinetic Profile (Low Direct Risk)

- **Exemestane clearance:** Oral exemestane (25 mg/day) is an irreversible steroidal aromatase inhibitor achieving ~98% peripheral aromatase inactivation and 85–95% plasma estrogen suppression (Scott & Wiseman 1999, PMID 10551437). Hepatic CYP3A4 drives 6-hydroxymethylexemestane (MII) formation, while CYP1A1/2, CYP4A11, and aldoketoreductases mediate 17-hydroexemestane (MI) formation (Kamdem et al. 2011, PMID 20876785). UGT conjugation is not a primary pathway in the FDA label, and exemestane does not meaningfully inhibit major CYP enzymes.
- **Clinical DDI & renal disposition:** In 246 postmenopausal breast cancer patients, *CYP3A4*22 carriers exhibited 54% higher steady-state exemestane concentrations, and renal insufficiency was linked to higher exposure (Hertz et al. 2017, PMID 27549341). Per DailyMed FDA labeling, strong CYP3A4 inducers (e.g., rifampicin, phenytoin) reduce exposure and warrant prescriber dose adjustment, whereas ketoconazole (a potent CYP3A4 inhibitor) has no significant PK effect. Exemestane AUC increases in moderate-to-severe renal impairment (CrCl <35 mL/min/1.73 m²), though routine dose reduction is not required.
- **Creatine disposition:** Creatine undergoes largely non-enzymatic cyclization to creatinine and renal excretion, with no established inhibition, induction, or GI chelation affecting CYP3A4, AKRs, or P-gp.

## 2. Serum Creatinine Confounding (Human Clinical Risk)

A 2026 meta-analysis of 19 RCTs and one crossover study (Tsiaras et al. 2026, PMID 42035842) found that creatine raises **serum creatinine** (MD +0.13 mg/dL, 95% CI 0.07–0.18) **without altering urea** (MD -0.60 mg/dL, 95% CI -2.15 to 0.96) **or eGFR** (MD -5.20 mL/min/1.73 m², 95% CI -15.00 to 4.60). In breast cancer care—where prior nephrotoxic chemotherapy or sequential targeted agents are common—undisclosed creatine intake can falsely mimic kidney injury on creatinine-based eGFR panels, triggering unnecessary workups or oncology treatment pauses.

## 3. Preclinical Oncologic Safety Signal

Two *Cell Metabolism* mouse studies raise precautionary concerns specific to breast cancer:
- **Metastasis:** Zhang et al. (2021, PMID 33811821) showed in orthotopic mouse models that dietary or GATM-derived creatine promoted colorectal and breast cancer metastasis and shortened survival via MPS1-activated Smad2/3–Snail/Slug signaling, advising caution in cancer patients.
- **Obesity-driven growth:** Maguire et al. (2021, PMID 33596409) demonstrated that adipocyte GATM-mediated creatine synthesis and tumor import support obesity-accelerated breast cancer growth in mice.

These are **preclinical murine data**, not proof of human harm, so they do not justify a `CONTRAINDICATION`. However, because exemestane treats ER-positive breast cancer, oncology review is essential before initiating creatine.

## 4. Bone & Muscle Context in Postmenopausal Women

Among postmenopausal women *not* specifically receiving AIs, a 2-year RCT (Chilibeck et al. 2023, n=237, PMID 37144634) showed **no areal BMD effect**, though femoral neck geometric bending strength indices were preserved and completers gained lean mass. A 2026 meta-analysis (Naddafha et al. 2026, 7 RCTs, n=608, PMID 42141930) found modest lean mass (+0.37 kg) and leg-press 1RM (+7.5 kg) gains when resistance training accompanied creatine (≥5 g/day studied; ≤3 g/day without training showed no effect), with unchanged BMD and renal indices. None of these trials enrolled exemestane users.

## 5. Clinical Discussion Guidance (Physician / Pharmacist Only)

- Review any creatine consideration with the oncologist or oncology pharmacist before starting; never adjust prescribed exemestane therapy independently.
- Disclose existing creatine use before blood draws so elevated serum creatinine is not misread as kidney injury (clinicians may consider cystatin C or a temporary hold before testing).
- Discuss evidence-based AI bone/muscle care—supervised resistance training, BMD monitoring, and individualized calcium/vitamin D evaluation—with the care team.

```json
{
  "id": "creatine_monohydrate_plus_exemestane",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Exemestane",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Monohydrate de créatine + Exémestane",
  "name_en": "Creatine Monohydrate + Exemestane",
  "subtitle_fr": "Risque pharmacocinétique faible mais biais de créatininémie et signal préclinique oncologique à discuter avec l'oncologue.",
  "subtitle_en": "Low pharmacokinetic risk, but serum creatinine assay confounding and preclinical oncology signals require oncologist review.",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune étude clinique humaine n'évalue directement l'association monohydrate de créatine + exémestane et aucune interaction pharmacocinétique majeure n'est attendue. Cependant, deux points justifient une discussion préalable avec l'oncologue ou le pharmacien : (1) la créatine élève la créatinine sérique sans altérer le débit de filtration glomérulaire réel, ce qui peut fausser le suivi rénal en oncologie ; (2) des modèles murins précliniques associent la créatine exogène ou issue du microenvironnement adipeux à la progression et à la métastase du cancer du sein. Ce n'est pas une contre-indication clinique démontrée, mais l'usage ne doit pas être initié sans avis médical.",
  "verdict_en": "Moderate caution (severity 2/4). No human clinical trial directly evaluates creatine monohydrate with exemestane, and no major pharmacokinetic interaction is expected. However, two clinically relevant issues merit prior discussion with an oncologist or pharmacist: (1) creatine elevates serum creatinine independently of true glomerular filtration rate, risking false-positive renal dysfunction alerts during cancer care; and (2) preclinical mouse models link dietary or adipocyte-derived creatine to breast cancer growth and metastasis. This does not represent a proven human contraindication, but supplementation should not be started alongside exemestane without oncology review.",
  "mechanism_fr": "Pharmacocinétique : l'exémestane est un inhibiteur irréversible stéroïdien de l'aromatase (25 mg/j) réduisant les œstrogènes circulants de 85 à 95 %. Il est surtout métabolisé par CYP3A4 (voie MII) et par CYP1A1/2, CYP4A11 et aldocétoréductases (voie MI), sans dépendance majeure envers l'UGT ni inhibition CYP cliniquement pertinente. Selon la notice FDA, les inducteurs puissants du CYP3A4 réduisent son exposition, alors que le kétoconazole (inhibiteur fort du CYP3A4) ne la modifie pas significativement. La créatine, éliminée par cyclisation non enzymatique en créatinine puis excrétion rénale, n'est ni inhibiteur ni inducteur connu de ces voies ni de la P-gp. Pharmacodynamique et biologie : la créatine élève la créatininémie (biais analytique du DFGe). En préclinique, elle active la voie MPS1–Smad2/3–Snail/Slug (métastases) et le couplage GATM adipocytaire–tumeur dans le cancer du sein murin.",
  "mechanism_en": "Pharmacokinetics: Exemestane is an irreversible steroidal aromatase inhibitor (25 mg/day) lowering circulating estrogens by 85–95%. It is cleared primarily via hepatic CYP3A4 oxidation (MII pathway) and CYP1A1/2, CYP4A11, and aldoketoreductases (MI pathway), with minimal UGT dependence or CYP inhibition. Per FDA labeling, strong CYP3A4 inducers lower exemestane exposure, whereas the potent inhibitor ketoconazole has no clinically meaningful effect. Creatine undergoes non-enzymatic conversion to creatinine and renal excretion, with no known inhibition, induction, or chelation affecting CYP3A4, AKRs, or P-gp. Pharmacodynamics & biology: Creatine raises serum creatinine, confounding creatinine-based eGFR. Preclinically, creatine stimulates MPS1–Smad2/3–Snail/Slug metastatic signaling and adipocyte GATM-mediated tumor crosstalk in murine breast cancer models.",
  "clinical_evidence_fr": "Preuve directe : aucun essai randomisé, étude pharmacocinétique ni cas clinique humain n'a testé créatine + exémestane. Méta-analyse rénale (Tsiaras 2026, 19 ECR + 1 croisé) : la créatine augmente la créatinine sérique (+0,13 mg/dL, IC 95 % 0,07–0,18) sans modifier l'urée ni le DFGe. Chez 246 patientes sous exémestane (Hertz 2017), CYP3A4*22 élève la concentration de 54 %, et l'insuffisance rénale (ClCr <35 mL/min/1,73 m² selon la notice FDA) augmente l'ASC. Chez la femme ménopausée hors anti-aromatase, l'ECR de 2 ans Chilibeck 2023 (n=237) et la méta-analyse Naddafha 2026 (7 ECR, n=608) montrent des gains modestes de masse maigre (+0,37 kg) et de force presse (+7,5 kg) avec renforcement musculaire, sans gain de DMO aréolaire (seule la géométrie fémorale est préservée). En préclinique, Zhang 2021 et Maguire 2021 alertent sur la métastase et la croissance tumorale murines.",
  "clinical_evidence_en": "Direct evidence: No human RCT, PK study, or case report has tested creatine plus exemestane. Renal meta-analysis (Tsiaras 2026, 19 RCTs + 1 crossover) shows creatine raises serum creatinine (MD +0.13 mg/dL, 95% CI 0.07–0.18) without altering urea or eGFR. In 246 postmenopausal patients on exemestane (Hertz 2017), CYP3A4*22 raised steady-state concentration by 54%, and renal insufficiency (CrCl <35 mL/min/1.73 m² per FDA label) increases AUC. In postmenopausal women not specifically taking aromatase inhibitors, a 2-year RCT (Chilibeck 2023, n=237) and meta-analysis (Naddafha 2026, 7 RCTs, n=608) found modest lean mass (+0.37 kg) and leg-press 1RM (+7.5 kg) gains with resistance training, but unchanged areal BMD (only femoral neck geometry was preserved in Chilibeck 2023). Preclinical studies (Zhang 2021; Maguire 2021) warrant caution regarding murine breast cancer metastasis and growth.",
  "guidance_fr": "Ne pas débuter la créatine pendant un traitement par exémestane sans validation préalable par l'oncologue ou le pharmacien hospitalier : il n'existe pas de preuve clinique humaine de sécurité oncologique ni d'efficacité contre la perte osseuse ou les arthralgies sous anti-aromatase. En cas de prise déjà engagée, la signaler impérativement à l'équipe soignante avant toute biologie rénale afin d'éviter un faux diagnostic d'insuffisance rénale (interprétation du DFGe sur créatinine faussée ; discuter d'un dosage de la cystatine C ou d'une fenêtre d'arrêt avant prélèvement). Aucun ajustement de dose d'exémestane n'est recommandé hors avis médical spécialisé ; ne jamais interrompre ni modifier l'hormonothérapie prescrite. Les approches validées pour préserver muscle et os sous exémestane (exercice en résistance encadré, calcium/vitamine D, suivi ostéodensitométrique) se discutent directement avec l'équipe médicale.",
  "guidance_en": "Discuss any creatine consideration with your oncologist or oncology pharmacist before starting it alongside exemestane, as human oncology safety data and aromatase-inhibitor bone-protection trials are lacking. If creatine is already being used, disclose it before routine blood panels so elevated serum creatinine is not misinterpreted as acute or chronic kidney injury (clinicians may consider cystatin C or a temporary hold before testing to assess true renal function). Never alter, pause, or self-adjust prescribed exemestane dosing or initiate supplement doses based on online protocols. Evidence-based supportive measures for musculoskeletal and bone health during exemestane therapy—such as supervised resistance exercise, bone mineral density monitoring, and individualized calcium/vitamin D evaluation—should be reviewed directly with the oncology care team.",
  "pmids": [
    "10551437",
    "20876785",
    "27549341",
    "42035842",
    "33811821",
    "33596409",
    "37144634",
    "42141930"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label: Aromasin (exemestane)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1bbe1bd-fa92-4fdd-88df-31ebcb200d37"
    },
    {
      "label": "Hertz et al., Pharmacogenomics J (2017) — Exemestane CYP3A4*22",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27549341/"
    },
    {
      "label": "Tsiaras et al., J Ren Nutr (2026) — Creatine & renal function",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Zhang et al., Cell Metab (2021) — Creatine & metastasis (murine)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33811821/"
    },
    {
      "label": "Maguire et al., Cell Metab (2021) — Creatine in obesity breast cancer",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33596409/"
    },
    {
      "label": "Naddafha et al., J Int Soc Sports Nutr (2026) — Postmenopausal RCT meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42141930/"
    }
  ]
}
```