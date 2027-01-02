<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_nandrolone_decanoate | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Overview: Creatine Monohydrate + Nandrolone Decanoate (OTC × Rx)

**Classification:** `CAUTION` · **Severity:** `2 / 4` (Moderate — diagnostic confounding, unstudied multi-agent safety, and prescription-agent organ risk; no direct pharmacokinetic clash established)

### 1. Absence of Direct Combination Trials & Pharmacokinetics
No randomized controlled trial (RCT) or dedicated human pharmacokinetic study directly evaluates co-administration of **creatine monohydrate** (OTC supplement) with **nandrolone decanoate** (Rx/controlled anabolic-androgenic steroid, AAS). PubMed co-occurrences mainly reflect sports-medicine reviews, bodybuilder polypharmacy, or analytical anti-doping screens detecting unlabelled steroid/nandrolone precursors contaminating commercial supplements (Baume et al., 2006, PMID 16430680: 1 creatine product among 103 internet supplements screened carried trace unlabelled hormones/prohormones).

Pharmacokinetically, a direct interaction is **unlikely**:
- **Creatine monohydrate** relies on intestinal/cellular transport (SLC6A8), converts non-enzymatically to creatinine, and is cleared renally without meaningful CYP450, P-gp, or UGT involvement.
- **Nandrolone decanoate** is an intramuscular depot ester hydrolyzed to free nandrolone, primarily metabolized via reduction (e.g., 5α-reductase) and hepatic conjugation (glucuronides/sulfates) with renal excretion of polar metabolites, rather than major oxidative CYP pathways.

### 2. Primary Clinical Risk: Confounded Renal Monitoring (eGFRcr vs. eGFRcys)
The most actionable interaction hazard is **biomarker interference** rather than enzyme inhibition:
- **Creatine** reliably produces a small, non-pathological elevation in serum creatinine. In a 2026 RCT meta-analysis (19 RCTs + 1 crossover; Tsiaras et al., PMID 42035842), creatine increased serum creatinine (MD = +0.13 mg/dL, 95% CI 0.07–0.18) without significantly altering urea (MD = −0.60 mg/dL) or eGFR. Naeini et al. (2025, PMID 41199218; 21 studies, 12 in creatinine meta-analysis) likewise found a modest creatinine rise (p = 0.03) with preserved GFR, while Gualano et al. (2008, PMID 18188581) showed preserved/lower cystatin C over 3 months (~10 g/d creatine).
- **Nandrolone decanoate / AAS** both increase skeletal muscle mass (further elevating baseline creatinine) and carry real renal risk. Herlitz et al. (2010, PMID 19917783) documented focal segmental glomerulosclerosis (FSGS) in 9 of 10 bodybuilders abusing AAS (mean proteinuria 10.1 g/d, mean serum creatinine 3.0 mg/dL), warning that muscle-mass-related creatinine rises leave glomerular injury underrecognized. In a cross-sectional study of 24 bodybuilders (Ozkurt et al., 2023, PMID 37680426), AAS + dietary supplement users had similar eGFRcr (p = 0.426) to supplement-only controls yet significantly lower eGFRcys (p = 0.039) and eGFRcys/cr (p = 0.036) alongside higher spot urine albumin/creatinine (p < 0.001) and protein/creatinine (p = 0.006) ratios.

Together, creatine-driven creatinine elevation plus nandrolone-driven hypertrophy render **creatinine-only eGFR unreliable**—creating both false-positive CKD alarms and delayed detection of true AAS-induced kidney injury.

### 3. Systemic & Overlapping Organ Precautions
In a systematic review of 148 articles (Patanè et al., 2020, PMID 33187340), the most frequently reported adverse effects of nandrolone decanoate abuse were endocrine (42% of studies: hormonal suppression, dyslipidemia, infertility, gynecomastia, virilization), cardiovascular (14%: vascular damage, coagulation disorders, hypertension), dermatologic (12%), and psychiatric/mood effects (9%). As an anabolic steroid, fluid/sodium retention (edema) warrants particular caution in cardiac, renal, or hepatic disease. Tidmas et al. (2022, PMID 35409969) emphasize that moderate creatine appears safe in healthy kidneys, whereas AAS-associated FSGS risk is stronger and combined multi-supplement/drug regimens remain difficult to predict clinically.

### 4. Clinical Guidance (Physician/Pharmacist Discussion Only)
Because nandrolone decanoate is a prescription/controlled medication with significant systemic risks (especially in non-medical or supraphysiological use), no self-directed co-use or dosing advice applies. Anyone prescribed nandrolone decanoate—or disclosing AAS use—should consult their **physician or pharmacist** before using creatine. Clinicians typically avoid relying on serum creatinine alone and consider **cystatin C–based eGFR**, **urine albumin/protein-to-creatinine ratios**, blood pressure, lipid panels, hematocrit, liver enzymes, and full supplement quality verification (third-party testing to avoid contamination). Discontinuing or modifying prescription therapy must only occur under medical supervision.

```json
{
  "id": "creatine_monohydrate_plus_nandrolone_decanoate",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Nandrolone Decanoate",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Décanoate de nandrolone",
  "name_en": "Creatine Monohydrate + Nandrolone Decanoate",
  "subtitle_fr": "Pas d'interaction PK directe démontrée, mais interférence majeure sur la créatinine/DFGe et manque d'essais combinés",
  "subtitle_en": "No direct PK interaction shown, but major creatinine/eGFR confounding and absent human combination safety trials",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucun essai clinique humain ne démontre d'interaction pharmacocinétique directe ni de synergie thérapeutique validée entre la créatine monohydrate et le décanoate de nandrolone (stéroïde anabolisant sur ordonnance). Le risque principal est diagnostique : tous deux augmentent la créatinine sérique, faussant le DFGe standard et pouvant masquer une atteinte rénale liée aux stéroïdes anabolisants. La sécurité de l'association reste non étudiée, surtout hors cadre médical strict ou en cas de fragilité rénale, cardiaque ou hépatique.",
  "verdict_en": "Moderate caution (severity 2/4). No human clinical trial demonstrates a direct pharmacokinetic interaction or validated therapeutic synergy between creatine monohydrate and nandrolone decanoate (a prescription anabolic-androgenic steroid). The primary hazard is diagnostic: both elevate serum creatinine, confounding standard eGFRcr and potentially masking steroid-associated kidney injury. Combined safety remains unstudied, particularly with non-medical use or underlying renal, cardiac, or hepatic disease.",
  "mechanism_fr": "Une interaction pharmacocinétique directe (CYP450, P-gp, UGT ou absorption) est peu probable. La créatine est captée par transporteur (SLC6A8), convertie de façon non enzymatique en créatinine et éliminée par le rein. Le décanoate de nandrolone, ester intramusculaire à libération lente, est hydrolysé en nandrolone libre, métabolisé par réduction et conjugaison hépatique puis excrété dans les urines. En revanche, leurs effets sur la créatinine se cumulent (turnover métabolique de la créatine + gain de masse musculaire), perturbant l'évaluation rénale par DFGe créatinine. Une rétention hydrosodée liée aux stéroïdes peut également s'ajouter à la rétention d'eau intracellulaire de la créatine.",
  "mechanism_en": "A direct pharmacokinetic interaction (CYP450, P-gp, UGT, or absorption) is unlikely. Creatine enters tissues via SLC6A8, undergoes non-enzymatic cyclization to creatinine, and is renally excreted. Nandrolone decanoate is an intramuscular depot ester hydrolyzed to free nandrolone, metabolized chiefly via reduction and hepatic conjugation, and excreted renally as polar metabolites. However, both raise serum creatinine independently (creatine turnover plus increased lean muscle mass), confounding creatinine-based eGFR. Steroid-induced sodium/water retention (edema) also overlaps clinically with creatine's intracellular water shift in vulnerable patients.",
  "clinical_evidence_fr": "Aucune étude clinique directe ne teste la combinaison créatine + nandrolone. Pour la créatine seule, une méta-analyse de 2026 (19 ECR + 1 crossover) montre une hausse modérée de la créatinine sérique (+0,13 mg/dL, IC 95 % : 0,07–0,18) sans altération significative de l'urée ni du DFGe ; un ECR sur 3 mois confirme une cystatine C préservée. Pour la nandrolone, une revue systématique (148 articles) recense surtout des effets endocriniens (42 %), cardiovasculaires (14 %), cutanés (12 %) et psychiatriques (9 %). Chez les culturistes sous stéroïdes anabolisants, une série de biopsies a lié leur abus à une glomérulosclérose segmentaire et focale (FSGS), souvent sous-diagnostiquée, et une étude comparative retrouve un DFGe cystatine C abaissé et une albuminurie accrue malgré un DFGe créatinine similaire.",
  "clinical_evidence_en": "No direct clinical study tests creatine plus nandrolone. For creatine alone, a 2026 meta-analysis (19 RCTs + 1 crossover) found higher serum creatinine (+0.13 mg/dL; 95% CI 0.07–0.18) without significant urea or eGFR changes, corroborated by a 3-month RCT showing preserved cystatin C and a 2025 meta-analysis. For nandrolone, a systematic review (148 articles) reported endocrine (42%), cardiovascular (14%), skin (12%), and psychiatric (9%) adverse effects. In bodybuilders using anabolic steroids, biopsy series link long-term abuse to focal segmental glomerulosclerosis (FSGS), often masked by muscular creatinine rises, and a 2023 study found lower cystatin C eGFR and higher albuminuria/proteinuria despite similar eGFRcr. Supplement contamination with nandrolone precursors is also documented.",
  "guidance_fr": "Le décanoate de nandrolone étant un médicament sur ordonnance (substance contrôlée dans de nombreux pays), toute association avec la créatine doit faire l'objet d'une discussion préalable avec un médecin ou un pharmacien — sans autogestion ni ajustement posologique personnel. Un suivi biologique ne devrait pas reposer uniquement sur la créatinine : discuter avec le médecin d'un dosage de cystatine C (DFGe cystatine C), des rapports albuminurie/créatininurie et protéinurie/créatininurie, ainsi que d'une surveillance tensionnelle, lipidique, hépatique et de l'hématocrite. Privilégier des compléments testés par un tiers pour éviter toute contamination non déclarée. Ne jamais interrompre un traitement prescrit sans avis médical.",
  "guidance_en": "Because nandrolone decanoate is a prescription/controlled medication, discuss any creatine use with a physician or pharmacist beforehand; no personal dosing advice applies. Monitoring should not rely on serum creatinine alone: ask a clinician whether cystatin C–based eGFR, spot urine albumin-to-creatinine and protein-to-creatinine ratios, blood pressure, lipids, hematocrit, and liver enzymes are appropriate—especially with any renal, cardiac, or hepatic condition. Use independently third-party-tested supplements to avoid undeclared hormone contamination, and never start, stop, or adjust prescription therapy without medical supervision.",
  "pmids": [
    "33187340",
    "35409969",
    "37680426",
    "19917783",
    "42035842",
    "41199218",
    "18188581",
    "16430680"
  ],
  "refs": [
    {
      "label": "Patanè et al. (2020) Medicina — Nandrolone Decanoate: Use, Abuse and Side Effects",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33187340/"
    },
    {
      "label": "Tidmas et al. (2022) IJERPH — Bodybuilding Strategies & Kidney Function",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35409969/"
    },
    {
      "label": "Ozkurt et al. (2023) Cureus — Cystatin C & Albuminuria in AAS + Supplement Users",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37680426/"
    },
    {
      "label": "Herlitz et al. (2010) JASN — FSGS After Anabolic Steroid Abuse",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19917783/"
    },
    {
      "label": "Tsiaras et al. (2026) J Ren Nutr — Creatine & Kidney Function RCT Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Gualano et al. (2008) Eur J Appl Physiol — Creatine RCT Using Cystatin C",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18188581/"
    }
  ]
}
```