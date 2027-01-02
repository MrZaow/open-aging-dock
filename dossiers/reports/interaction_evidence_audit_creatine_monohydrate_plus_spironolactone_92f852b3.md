<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_spironolactone | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Synthesis: Creatine Monohydrate + Spironolactone

### Overall Verdict: **CAUTION** (Severity **2 / 4**)
No direct human randomized controlled trials or established pharmacokinetic (CYP/P-gp/UGT) interactions contraindicate combining **creatine monohydrate** with **spironolactone** in adults with normal kidney function. However, a **clinically relevant laboratory-monitoring interference** justifies a **CAUTION (2/4)** rating: exogenous creatine predictably raises **serum creatinine (SCr)** independently of true glomerular filtration rate (GFR) loss, directly overlapping with the primary biomarker used to monitor spironolactone safety and hyperkalemia risk.

### Pharmacokinetic & Pharmacodynamic Mechanisms
- **No direct CYP/transporter interaction:** Creatine monohydrate is not cleared via hepatic CYP450 enzymes, and no CYP, P-gp, or UGT interaction with spironolactone or its active metabolites (canrenone, 7α-thiomethylspironolactone) is established in human literature.
- **Biomarker confounding (pseudo-AKI / pseudodecrease in eGFR):** Spontaneous non-enzymatic degradation of creatine to creatinine raises SCr and depresses creatinine-based eGFR formulas, potentially mimicking acute kidney injury (AKI) or worsening chronic kidney disease (CKD) during spironolactone therapy. **Cystatin C** and measured GFR (e.g., Cr-EDTA) remain unaffected in healthy kidneys.
- **Fluid & electrolyte overlap:** Spironolactone is a mineralocorticoid receptor antagonist (potassium-sparing diuretic) carrying hyperkalemia and volume-shift risks (StatPearls NBK554421). Creatine increases intracellular muscle water without directly raising serum potassium (PMID 18188581) or impairing athlete hydration/heat tolerance at recommended doses (PMID 19295968), yet severe dehydration, occult renal vulnerability, or extreme exercise could theoretically compound electrolyte stress.

### Human Clinical Evidence
- **Direct pair evidence:** Zero human clinical trials directly tested creatine + spironolactone co-administration.
- **Creatine renal biomarker & safety evidence:**
  - *Int Urol Nephrol* 2026 (26 studies, n=1,036; PMID 42507286): SCr MD +0.14 mg/dL (95% CI 0.05–0.22; P=.002) and Cr-based GFR MD −10.75 mL/min (P=.002), while Cr-EDTA GFR (MD +5.89 mL/min; P=.06), urea, albuminuria, and proteinuria were unchanged.
  - *J Ren Nutr* 2026 (19 RCTs + 1 crossover; PMID 42035842): SCr MD +0.13 mg/dL (95% CI 0.07–0.18), with unchanged urea and eGFR; >1-year RCT data remain lacking.
  - *J Int Soc Sports Nutr* 2025 (685 trials, n=12,839 Cr vs 13,452 placebo; PMID 40198156): studies reporting side effects (13.7% vs 13.2%, p=0.776) and renal-function markers did not differ; creatine appeared in 0.00072% of 28.4M adverse event reports.
  - *Eur J Appl Physiol* 2008 RCT (n=18, ~10 g/d × 3 mo; PMID 18188581): cystatin C declined similarly across groups (p=0.0001), with unchanged serum/urinary potassium and sodium.
  - *Clin Chim Acta* 2026 case (PMID 43240841): SCr rose 1.88→2.92 mg/dL (lab AKI criteria) after intense exercise and creatine use despite normal imaging and stable cystatin C.
  - *J Athl Train* 2009 meta-analysis (10 trials; PMID 19295968): no adverse impact on hydration or heat tolerance in healthy athletes.
- **Spironolactone clinical risk context:**
  - *N Engl J Med* 1999 RALES (n=1,663 HFrEF, 25 mg/d vs placebo; PMID 10471456): 30% lower mortality (RR 0.70; P<0.001) and 35% fewer hospitalizations, showing why **false-positive SCr rises must not prompt hasty withdrawal** of beneficial therapy.
  - *J Am Acad Dermatol* 2026 cohort (n=398 women ≥45 y; PMID 41655839): hyperkalemia incidence 10.1% overall (22.4% ≥65 y vs 7.9% 45–64 y; 28.1% ≥65 y with ≥1 comorbidity; 97.5% mild, 85% asymptomatic).

### Practical Clinical Framing (Physician / Pharmacist Discussion Only)
- Spironolactone requires individualized potassium and renal monitoring (especially in heart failure, hypertension, cirrhosis, CKD, diabetes, older age, or with ACEi/ARB/NSAID co-use). Always **discuss creatine supplementation with the prescribing physician or pharmacist** before starting or continuing it.
- Disclose creatine intake before blood draws so clinicians can consider **cystatin C** when SCr rises without clinical signs of AKI, rather than misinterpreting benign creatinine turnover.
- Avoid unapproved potassium supplements or salt substitutes, review hydration needs (especially in heat or heavy training), and never adjust or discontinue spironolactone without physician guidance.

```json
{
  "id": "creatine_monohydrate_plus_spironolactone",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Spironolactone",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Spironolactone",
  "name_en": "Creatine Monohydrate + Spironolactone",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe documentée, mais risque de fausse hausse de créatininémie brouillant le suivi rénal et potassique sous spironolactone.",
  "subtitle_en": "No direct pharmacokinetic interaction documented, but creatine-induced creatinine elevation can confound renal and potassium monitoring during spironolactone therapy.",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication établie chez l'adulte sain. Aucun essai clinique humain ni aucune interaction enzymatique directe ne relie la créatine monohydrate et la spironolactone. Le principal enjeu est diagnostique : la créatine élève modestement la créatininémie sans altérer le débit de filtration glomérulaire mesuré, ce qui peut mimer une insuffisance rénale sous spironolactone et perturber la surveillance indispensable du rein et de la kaliémie. Toute association relève d'une discussion avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Mild-to-moderate caution (severity 2/4), with no established contraindication in healthy adults. No human clinical trials or direct enzymatic interactions link creatine monohydrate and spironolactone. The primary clinical issue is diagnostic: creatine modestly raises serum creatinine without reducing measured glomerular filtration rate, potentially mimicking spironolactone-related kidney worsening and complicating mandatory renal and potassium monitoring. Any combined use should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "La créatine monohydrate n'est pas métabolisée par les cytochromes P450 hépatiques et aucune interaction pharmacocinétique directe (CYP, P-gp ou UGT) avec la spironolactone ou ses métabolites actifs (canrénone, 7α-thiométhylspironolactone) n'est documentée. En revanche, une interférence de suivi biologique existe : la créatine se dégrade de façon non enzymatique en créatinine, élevant la créatininémie et abaissant artificiellement le DFGe calculé sur la créatinine, alors que la cystatine C et le DFG mesuré restent stables. Sur le plan pharmacodynamique, la spironolactone épargne le potassium et modifie l'équilibre hydro-sodé ; aucune hausse directe du potassium n'est attribuée à la créatine chez l'adulte sain, mais une déshydratation marquée, une insuffisance rénale préexistante ou un exercice extrême peuvent théoriquement accroître le stress rénal et électrolytique.",
  "mechanism_en": "Creatine monohydrate is not metabolized by hepatic cytochrome P450 enzymes, and no direct pharmacokinetic interaction (CYP, P-gp, or UGT) with spironolactone or its active metabolites (canrenone, 7α-thiomethylspironolactone) is established. Instead, a key laboratory-monitoring clash occurs: creatine spontaneously degrades non-enzymatically into creatinine, raising serum creatinine and lowering creatinine-based eGFR while cystatin C and measured GFR remain stable. Pharmacodynamically, spironolactone antagonizes aldosterone, promoting sodium/water excretion and potassium retention. Creatine does not directly elevate serum potassium in healthy adults, yet pronounced dehydration, pre-existing kidney impairment, or extreme exercise could theoretically compound renal or electrolyte vulnerability during diuretic therapy.",
  "clinical_evidence_fr": "Aucun essai clinique n'évalue directement l'association créatine + spironolactone. Deux méta-analyses confirment la hausse de créatininémie : +0,14 mg/dL (IC 95 % 0,05–0,22 ; 26 études, n=1 036) avec baisse du DFG estimé (−10,75 mL/min) mais Cr-EDTA et urée inchangés (PMID 42507286), et +0,13 mg/dL (19 ECR + 1 croisé ; urée et DFGe stables, PMID 42035842). Une revue de 685 essais (n=12 839) ne retrouve aucun surrisque rénal (PMID 40198156), un ECR de 3 mois n'observe ni variation du potassium ni de la cystatine C (PMID 18188581), et la méta-analyse hydratation est rassurante (PMID 19295968). Un cas décrit une fausse IRA (1,88→2,92 mg/dL, cystatine C normale, PMID 43240841). Pour la spironolactone, RALES (PMID 10471456) et une cohorte ≥45 ans (hyperkaliémie 10,1 % ; 28,1 % si ≥65 ans avec comorbidités, PMID 41655839) rappellent l'enjeu du suivi.",
  "clinical_evidence_en": "No clinical trial directly evaluates creatine plus spironolactone co-administration. Two 2026 meta-analyses confirm creatine elevates serum creatinine: +0.14 mg/dL (95% CI 0.05–0.22; 26 studies, n=1,036) with lower creatinine-based GFR (−10.75 mL/min) but unchanged Cr-EDTA GFR and urea (PMID 42507286), and +0.13 mg/dL across 19 RCTs plus 1 crossover trial with stable urea and eGFR (PMID 42035842). Across 685 trials (n=12,839), renal adverse events did not increase (PMID 40198156). A 3-month RCT showed stable potassium and cystatin C (PMID 18188581), and a meta-analysis found no hydration impairment (PMID 19295968). A case report showed pseudo-AKI (1.88 to 2.92 mg/dL, normal cystatin C, PMID 43240841). RALES (PMID 10471456) and a 2026 cohort (women ≥45 y: hyperkalemia 10.1%; 28.1% if ≥65 y with comorbidities, PMID 41655839) highlight monitoring needs.",
  "guidance_fr": "Avant d'initier ou de poursuivre la créatine sous spironolactone (insuffisance cardiaque, hypertension, cirrhose, acné/SOPK), parlez-en au médecin prescripteur ou au pharmacien. Signalez systématiquement toute prise de créatine avant les prises de sang de contrôle : une hausse isolée de la créatininémie peut nécessiter un dosage de la cystatine C afin d'éviter un arrêt ou une baisse injustifiée de la spironolactone. Faites preuve d'une vigilance accrue en cas d'insuffisance rénale, de diabète, d'âge avancé ou de co-prescription d'IEC, d'ARA2 ou d'AINS, qui majorent le risque d'hyperkaliémie. Maintenez une hydratation adaptée aux pertes sans apport potassique excessif non validé, et ne modifiez jamais la spironolactone sans avis médical.",
  "guidance_en": "Before starting or continuing creatine alongside spironolactone (heart failure, hypertension, cirrhosis, or acne/PCOS), discuss it with your prescribing physician or pharmacist. Always disclose creatine supplementation before blood monitoring panels: an isolated serum creatinine rise may prompt a cystatin C check to distinguish benign creatine turnover from true kidney worsening and avoid unnecessary spironolactone interruption. Heightened medical supervision applies in chronic kidney disease, diabetes, older age, or concomitant ACE inhibitor, ARB, or NSAID use due to hyperkalemia risk. Discuss appropriate hydration and avoid unapproved potassium supplements or salt substitutes; never adjust or stop spironolactone without physician guidance.",
  "pmids": [
    "42507286",
    "42035842",
    "40198156",
    "18188581",
    "43240841",
    "19295968",
    "10471456",
    "41655839"
  ],
  "refs": [
    {
      "label": "PubMed 42507286: Creatine and kidney health meta-analysis (Int Urol Nephrol, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
    },
    {
      "label": "PubMed 42035842: Creatine kidney function RCT meta-analysis (J Ren Nutr, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "PubMed 40198156: Creatine safety in 685 clinical trials (JISSN, 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40198156/"
    },
    {
      "label": "PubMed 41655839: Hyperkalemia on dermatologic spironolactone >=45 y (JAAD, 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41655839/"
    },
    {
      "label": "NCBI StatPearls: Spironolactone clinical monograph (NBK554421)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK554421/"
    },
    {
      "label": "MedlinePlus: Creatine dietary supplement monograph (NIH/NLM)",
      "url": "https://medlineplus.gov/druginfo/natural/873.html"
    }
  ]
}
```