<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_nimodipine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Assessment
- **Classification:** `CAUTION` (Severity **2 / 4** — low-to-moderate practical caution; not a confirmed drug-drug interaction or contraindication).
- **Direct Human Evidence:** None. Live PubMed searches returned **0 hits** for `"creatine monohydrate" AND nimodipine` or `"creatine supplementation" AND nimodipine`.
- **Why CAUTION instead of NEUTRAL:** No hepatic CYP3A4 or transporter conflict is expected, yet nimodipine is a high-acuity cerebrovascular prescription drug (primarily indicated to prevent delayed cerebral ischemia after aneurysmal subarachnoid hemorrhage, aSAH; PMID 31560289). In that setting, undisclosed creatine use can **confound renal monitoring** (modest serum creatinine rise mimicking acute kidney injury) and complicate **enteral administration timing** relative to nimodipine's food effect.

### 1. Pharmacokinetic Evaluation (CYP3A4, P-gp, Absorption & Clearance)
- **Nimodipine:** A lipophilic 1,4-dihydropyridine L-type calcium channel blocker cleared primarily by intestinal and hepatic **CYP3A4** first-pass metabolism (DailyMed FDA label; NCBI StatPearls NBK534870). Rat data show active **P-gp** efflux across the blood-brain barrier (erythromycin and cyclosporin A extended brain T1/2 from 44.2 min to 75.0 and 79.0 min; PMID 14743973). Human exposure varies widely with age, co-medications, enteral route, and feeding state (PMID 32902829; 41712995). In 30 SAH patients, median CSF-to-plasma exposure ratio was **0.35%**, and **food markedly reduced oral and nasogastric bioavailability** (PMID 41712995).
- **Creatine Monohydrate:** Non-enzymatically degraded to creatinine and cleared renally; not a recognized CYP3A4 or P-gp substrate, inhibitor, or inducer. Across major interaction resources (UpToDate, DDInter, Medscape, DrugBank, Drugs.com, Merck Manual, FDA) audited in a 2026 PRISMA-aligned review (PMID 42757020), zero moderate-to-high-severity creatine-drug interactions were identified—only minor, theoretical renal-handling flags.
- **Enteral Co-administration:** Although creatine has no known chemical chelation effect on nimodipine, mixing supplements with calorie-containing shakes or meals around enteral nimodipine doses could indirectly reduce nimodipine exposure via the food effect (PMID 41712995).

### 2. Pharmacodynamic & Biomarker Confounding
- **Blood Pressure & Euvolemia:** Hypotension is nimodipine's primary dose-limiting risk (FDA label) and is carefully managed alongside euvolemia in aSAH. Creatine lacks established hypotensive synergy with calcium channel blockers or human evidence of additive neuroprotection with nimodipine.
- **Serum Creatinine vs. Cystatin C:** A 2026 meta-analysis of 19 RCTs plus 1 crossover trial (PMID 42035842) reported a modest serum creatinine increase (**MD +0.13 mg/dL; 95% CI 0.07–0.18**) without significant changes in urea (MD -0.60 mg/dL; 95% CI -2.15–0.96) or eGFR (MD -5.20 mL/min/1.73 m²; 95% CI -15.00–4.60). A 2025 meta-analysis (PMID 41199218) similarly found modest, transient creatinine shifts with preserved GFR, and a 3-month RCT (~10 g/day; PMID 18188581) showed preserved kidney function on cystatin C. Even so, in acutely monitored nimodipine patients, an undisclosed creatinine bump may trigger unnecessary acute kidney injury workups.

### 3. Clinical & Safety Framing (Physician/Pharmacist Discussion Only)
- Per PMID 42757020, absence of controlled human interaction trials must not be interpreted as proof of safety in high-risk populations.
- Decisions to start, continue, or pause creatine monohydrate during nimodipine treatment belong exclusively to the **prescribing physician, neurocritical care team, or pharmacist**.
- Ongoing or recent creatine use should be disclosed so clinicians interpret serum creatinine trends accurately (discussing cystatin C if impaired renal function is suspected).
- Follow enteral nimodipine administration instructions strictly (meal timing; never administer oral formulations parenterally, per DailyMed), and seek urgent medical review for dizziness, syncope, or pronounced blood-pressure drops.

### Verification Note
All 8 cited PMIDs (`42757020`, `42035842`, `41199218`, `18188581`, `32902829`, `41712995`, `31560289`, `14743973`) were verified live via NCBI PubMed E-utilities during this session.

```json
{
  "id": "creatine_monohydrate_plus_nimodipine",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Nimodipine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Nimodipine",
  "name_en": "Creatine Monohydrate + Nimodipine",
  "subtitle_fr": "Aucune interaction CYP3A4/P-gp démontrée, mais absence d'essais cliniques directs et risque de confusion biologique (créatininémie) lors du suivi.",
  "subtitle_en": "No proven CYP3A4/P-gp interaction, but zero direct human trials and potential serum creatinine confounding during monitoring.",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée entre la créatine monohydrate et la nimodipine, et aucune contre-indication formelle n'est recensée. Toutefois, en l'absence totale d'essais cliniques humains évaluant cette association et compte tenu du contexte aigu de la nimodipine (hémorragie sous-arachnoïdienne anévrismale), tout ajout ou maintien de créatine nécessite un avis médical ou pharmaceutique préalable. La principale préoccupation pratique concerne la hausse modeste de la créatininémie induite par la créatine, susceptible de fausser la surveillance rénale.",
  "verdict_en": "Low-to-moderate caution (severity 2/4): no direct pharmacokinetic or pharmacodynamic interaction is established between creatine monohydrate and nimodipine, and no formal contraindication is listed. However, because zero controlled human trials have evaluated co-use and nimodipine is prescribed in high-acuity neurovascular care (aneurysmal subarachnoid hemorrhage), any creatine use requires prior discussion with the prescribing physician or pharmacist. The main practical concern is modest creatine-induced elevation in serum creatinine confounding renal monitoring, alongside nimodipine's enteral absorption sensitivity.",
  "mechanism_fr": "La nimodipine est un inhibiteur calcique dihydropyridinique lipophile ciblant les canaux calciques de type L. Elle subit un fort effet de premier passage intestinal et hépatique médié par CYP3A4, un efflux par la glycoprotéine P (P-gp) documenté au niveau cérébral chez le rat (PMID 14743973), et une faible pénétration dans le liquide céphalo-rachidien (ratio médian LCR/plasma de 0,35 % ; PMID 41712995). La nourriture réduit nettement sa biodisponibilité orale ou par sonde. La créatine monohydrate ne passe pas par CYP3A4 et ne présente aucun signal d'inhibition enzymatique ou de P-gp dans les grandes bases d'interactions (PMID 42757020) ; elle se dégrade spontanément en créatinine éliminée par le rein. Le chevauchement pertinent est donc analytique (fausse hausse de créatininémie sans baisse réelle du DFG) et logistique (administration entérale et bilan hydrique), plutôt qu'une compétition hépatique démontrée.",
  "mechanism_en": "Nimodipine is a lipophilic dihydropyridine L-type calcium channel blocker undergoing extensive intestinal and hepatic CYP3A4 first-pass metabolism, P-glycoprotein (P-gp) efflux (demonstrated at the blood-brain barrier in rats; PMID 14743973), and low, variable cerebrospinal fluid penetration (median CSF-to-plasma exposure ratio 0.35%; PMID 41712995). Food markedly lowers oral and nasogastric bioavailability. Creatine monohydrate bypasses CYP3A4 and shows no established CYP3A4 or P-gp inhibition/induction across major drug-interaction databases (PMID 42757020); it spontaneously degrades to creatinine and is cleared renally. The clinically relevant overlap is therefore diagnostic biomarker interference (mild serum creatinine elevation mimicking acute kidney injury without true GFR loss) and administration/fluid-balance context rather than proven metabolic competition.",
  "clinical_evidence_fr": "Aucune étude clinique humaine n'évalue directement créatine monohydrate + nimodipine (0 résultat PubMed exact). En 2026, une revue PRISMA (PMID 42757020) a criblé 132 articles et consulté les bases majeures (UpToDate, DrugBank, DDInter, Medscape, Drugs.com, Merck, FDA) : aucun essai contrôlé humain créatine-médicament ni interaction modérée ou sévère confirmée n'ont été trouvés (signaux mineurs ou théoriques). Une méta-analyse de 19 ECR et 1 étude croisée (PMID 42035842) observe une hausse modeste de la créatininémie (DM +0,13 mg/dL ; IC 95 % : 0,07–0,18) sans variation d'urée ni de DFGe, concordant avec une méta-analyse 2025 (PMID 41199218) et un ECR à 3 mois sur la cystatine C (PMID 18188581). La cinétique de la nimodipine varie fortement selon l'âge, la voie et les repas (PMID 32902829 ; 41712995).",
  "clinical_evidence_en": "No human clinical study directly evaluates creatine monohydrate with nimodipine (0 exact PubMed hits). A 2026 PRISMA-aligned review (PMID 42757020) screened 132 unique records and queried major databases (UpToDate, DrugBank, DDInter, Medscape, Drugs.com, Merck, FDA), finding zero controlled human creatine-drug trials and no confirmed moderate or severe interactions (only minor, theoretical renal flags). A meta-analysis of 19 RCTs and 1 crossover study (PMID 42035842) shows modest serum creatinine elevation (MD +0.13 mg/dL; 95% CI 0.07–0.18) with unchanged urea and eGFR, consistent with a 2025 meta-analysis (PMID 41199218) and a 3-month cystatin C RCT (PMID 18188581). Nimodipine PK varies markedly by age, route, and food intake (PMID 32902829; 41712995).",
  "guidance_fr": "Ne pas initier, interrompre ni modifier une supplémentation en créatine monohydrate pendant un traitement par nimodipine sans validation explicite du médecin prescripteur, de l'équipe de neuro-réanimation ou du pharmacien. Signaler systématiquement toute prise récente ou en cours de créatine afin que l'équipe interprète correctement une élévation isolée de la créatininémie (en discutant d'un dosage de cystatine C ou d'un suivi comparatif si une atteinte rénale est suspectée). Respecter strictement les consignes de prise entérale de la nimodipine (notamment par rapport aux repas ou boissons, la nourriture diminuant sa biodisponibilité) et le maintien de l'euvolémie prescrit. Consulter rapidement un médecin en cas d'étourdissements, de malaise ou de baisse tensionnelle marquée.",
  "guidance_en": "Do not start, stop, or alter creatine monohydrate supplementation while taking prescribed nimodipine without explicit approval from the prescribing physician, neuro-care team, or pharmacist. Always disclose recent or ongoing creatine use so clinicians do not misinterpret a modest, creatine-related serum creatinine rise as acute kidney injury (discussing cystatin C or comparative baseline monitoring if renal impairment is suspected). Strictly follow the care team's enteral administration instructions for nimodipine—particularly around meals, shakes, or supplements, since food markedly lowers nimodipine bioavailability—and maintain prescribed hydration/euvolemia guidance. Seek prompt medical evaluation for dizziness, faintness, or pronounced blood-pressure drops.",
  "pmids": [
    "42757020",
    "42035842",
    "41199218",
    "18188581",
    "32902829",
    "41712995",
    "31560289",
    "14743973"
  ],
  "refs": [
    {
      "label": "PubMed 42757020 — Creatine & prescription drug interactions review (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42757020/"
    },
    {
      "label": "PubMed 42035842 — Creatine & kidney function meta-analysis (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "PubMed 41712995 — Nimodipine PK, food effect & CSF penetration in SAH (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41712995/"
    },
    {
      "label": "PubMed 32902829 — Nimodipine pharmacokinetic variability review (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32902829/"
    },
    {
      "label": "DailyMed — Nimodipine oral capsules FDA prescribing label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a323ebd8-ef1b-439b-93d1-ba73a5b0127d"
    },
    {
      "label": "NCBI Bookshelf (StatPearls) — Nimodipine clinical monograph",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK534870/"
    }
  ]
}
```