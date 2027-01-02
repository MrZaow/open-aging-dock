<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_torsemide | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Creatine Monohydrate + Torsemide (OTC x Rx)

**Classification:** CAUTION (Severity 2/4) — no confirmed direct pharmacokinetic or toxic interaction, but clinically relevant monitoring and population-vulnerability considerations warrant physician or pharmacist discussion.

### 1. Direct Human Evidence Gap
A targeted NCBI PubMed search for creatine and torsemide (or torasemide) returned only one unrelated case report (rhabdomyolysis precipitated by methylprednisolone with atorvastatin, not creatine supplementation), confirming **no direct human clinical trials, PK studies, or validated case reports** for this pair. Consistent with this, a 2026 PRISMA-aligned evidence-mapping review screening 270 records (132 unique) across PubMed, Scopus, and CENTRAL identified **zero human studies directly evaluating creatine–prescription drug interactions**; major interaction databases (UpToDate, DDInter, Medscape, DrugBank, Drugs.com, Merck Manual, FDA) reported no established moderate- or high-severity creatine–drug interactions, only minor or theoretical renal-handling signals (PMID: 42757020).

### 2. Pharmacokinetic & Transporter Assessment
- **Torsemide (Rx loop diuretic):** Cleared predominantly hepatically (~80%) via **CYP2C9** metabolism and **OATP1B1** (`SLCO1B1`) uptake, with ~20% excreted unchanged renally (DailyMed label). Population PK data confirm CYP2C9 and OATP1B1 polymorphisms explain significant interindividual variability in clearance and volume of distribution (PMID: 35456605). In vitro HEK293 assays show torsemide (100 µM) inhibits renal organic anion transporters **OAT1 (`SLC22A6`), OAT3 (`SLC22A8`), and OAT4 (`SLC22A11`)** by 63.1%, 58.1%, and 68.0%, respectively, and `SLC22A11` variation associates with torsemide renal clearance in healthy men (PMID: 16934049).
- **Creatine monohydrate (OTC supplement):** Taken up intracellularly mainly via the creatine transporter **SLC6A8**, cyclized non-enzymatically to creatinine, and cleared by glomerular filtration. No human evidence indicates clinically relevant inhibition or induction of CYP2C9, OATP1B1, OAT1/OAT3/OAT4, P-gp, or UGT enzymes, nor gastrointestinal chelation.
- **PK Conclusion:** Low plausibility of a direct metabolic or transporter-mediated interaction.

### 3. Pharmacodynamic & Diagnostic Considerations
1. **Serum creatinine / eGFR confounding (key practical risk):** A 2026 random-effects meta-analysis of 19 RCTs plus one crossover study showed creatine supplementation raises serum creatinine (MD +0.13 mg/dL; 95% CI 0.07 to 0.18) with no significant difference in urea (MD −0.60 mg/dL; 95% CI −2.15 to 0.96) or eGFR (MD −5.20 mL/min/1.73 m²; 95% CI −15.00 to 4.60) (PMID: 42035842). In a double-blind RCT in healthy men (~10 g/day for 3 months, n=18), **cystatin C** indicated no renal dysfunction, and serum/urinary sodium and potassium did not differ between groups (PMID: 18188581). Still, torsemide is often co-prescribed with medications sensitive to renal-panel shifts (e.g., ACEi/ARB/ARNI, MRAs); undisclosed creatine use can falsely suggest acute kidney injury or worsening cardiorenal status.
2. **Fluid shifts, electrolytes, and dry-weight tracking:** Controlled trials in healthy adults do not show that creatine causes dehydration, heat intolerance, or muscle cramping (PMID: 19295968; PMID: 33557850). However, loop diuretics promote substantial renal water and electrolyte losses (notably sodium, potassium, and magnesium), whereas creatine draws water intracellularly and can modestly raise body mass—potentially confounding daily dry-weight tracking used to guide torsemide therapy in heart failure or edema.
3. **Clinical population uncertainty:** Although myocardial creatine is depleted in heart failure, clinical trials of oral creatine show mixed/controversial findings, and long-term safety data in patients taking loop diuretics remain sparse (PMID: 34618287).

### 4. Clinical Safety Framing (Discussion Only)
This audit provides **no personal dosing advice**. Because torsemide manages chronic cardiovascular, renal, or hepatic conditions, any decision to start or continue creatine monohydrate belongs strictly in a discussion with the prescribing physician or pharmacist. Practical points include baseline kidney evaluation (considering cystatin C alongside serum creatinine), electrolyte monitoring (potassium, sodium, magnesium), reliable fluid/weight tracking, and prompt assessment of dizziness, palpitations, unusual cramping, worsening edema, or decreased urine output.

*Verification note: All 8 cited PMIDs were verified live via NCBI PubMed (`esummary.fcgi`/`efetch.fcgi`); the DailyMed/FDA torsemide label URL was verified live (HTTP 200).*

```json
{
  "id": "creatine_monohydrate_plus_torsemide",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Torsemide",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Torasémide (torsémide)",
  "name_en": "Creatine Monohydrate + Torsemide",
  "subtitle_fr": "Aucune interaction PK démontrée, mais biais potentiel sur la créatininémie et le suivi hydrique sous diurétique de l'anse.",
  "subtitle_en": "No proven PK interaction, but potential confounding of serum creatinine and fluid monitoring during loop diuretic therapy.",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune étude clinique humaine ni interaction pharmacocinétique directe n'a été établie entre la créatine monohydrate et le torasémide. La vigilance repose surtout sur le profil des patients traités par diurétique de l'anse (insuffisance cardiaque, œdèmes rénaux ou hépatiques, hypertension) et sur un risque pratique de confusion diagnostique (hausse bénigne de la créatininémie et rétention hydrique intramusculaire pouvant perturber le suivi du poids sec). Toute association relève d'une discussion préalable avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no human clinical trial or direct pharmacokinetic interaction has been established between creatine monohydrate and torsemide. Caution mainly reflects the clinical vulnerability of patients prescribed a loop diuretic (heart failure, renal or hepatic edema, hypertension) and practical monitoring interference—specifically benign serum creatinine elevation and intracellular water retention that can confound dry-weight assessment. Any concurrent use should be discussed beforehand with the prescribing physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, les voies ne se recoupent pas : le torasémide est majoritairement métabolisé par le CYP2C9 et capté au niveau hépatique par OATP1B1 (SLCO1B1), avec une fraction rénale excrétée via les transporteurs d'anions organiques OAT1/OAT3/OAT4. La créatine monohydrate utilise le transporteur musculaire SLC6A8, se dégrade de façon non enzymatique en créatinine et est éliminée par filtration glomérulaire, sans inhibition connue du CYP2C9, d'OATP1B1 ou des OAT. Sur le plan pharmacodynamique et biologique, le torasémide provoque une natriurèse/diurèse de l'anse avec pertes potentielles en potassium, magnésium et sodium, tandis que la créatine attire l'eau en intracellulaire (hausse modeste du poids corporel) et accroît la production endogène de créatinine, pouvant simuler une baisse du DFGe sans lésion tubulaire réelle.",
  "mechanism_en": "Pharmacokinetic pathways do not meaningfully overlap: torsemide is predominantly cleared hepatically via CYP2C9 and OATP1B1 (SLCO1B1), with a smaller renal fraction secreted through organic anion transporters OAT1, OAT3, and OAT4. Creatine monohydrate relies on the muscle/tissue transporter SLC6A8, degrades non-enzymatically to creatinine, and is cleared by glomerular filtration, with no established CYP2C9, OATP1B1, or OAT inhibition. Pharmacodynamically and diagnostically, torsemide drives potent loop diuresis with potential potassium, magnesium, and sodium wasting, whereas creatine increases intracellular water retention (potentially raising body weight slightly) and increases endogenous creatinine turnover, which can mimic reduced eGFR without true renal injury.",
  "clinical_evidence_fr": "Aucune étude humaine n'a évalué directement créatine + torasémide (le seul résultat PubMed conjoint concerne une rhabdomyolyse sous méthylprednisolone + atorvastatine). Une revue PRISMA 2026 (PMID 42757020, 270 références) confirme l'absence d'étude directe créatine–médicaments, avec seulement des signaux rénaux mineurs ou théoriques dans les bases d'interactions. Une méta-analyse 2026 de 19 ECR (PMID 42035842) observe une hausse modeste de la créatininémie (DM +0,13 mg/dL, IC 95 % 0,07–0,18) sans variation significative de l'urée ni du DFGe ; un ECR avec cystatine C (PMID 18188581) ne montre ni atteinte rénale ni trouble Na/K chez l'homme sain. Dans l'insuffisance cardiaque (PMID 34618287), les données restent incertaines et limitées à long terme.",
  "clinical_evidence_en": "No human trial directly tests creatine plus torsemide (the sole PubMed hit mentioning both is a methylprednisolone–atorvastatin rhabdomyolysis case). A 2026 PRISMA evidence-mapping review (PMID 42757020; 270 records screened) found zero direct human creatine–Rx interaction studies, with major databases flagging only minor/theoretical renal signals. A 2026 meta-analysis of 19 RCTs (PMID 42035842) found a small serum creatinine rise (MD +0.13 mg/dL; 95% CI 0.07–0.18) with unchanged urea and eGFR; a cystatin C RCT (PMID 18188581) showed no renal injury or Na/K shifts in healthy men. Reviews (PMID 19295968, 33557850) report no dehydration risk in healthy users, while heart-failure evidence (PMID 34618287) remains inconclusive with sparse long-term safety data.",
  "guidance_fr": "Ne débutez pas et n'ajustez pas de créatine monohydrate de votre propre initiative sous torasémide : parlez-en d'abord à votre médecin prescripteur (cardiologue, néphrologue ou généraliste) ou à votre pharmacien afin d'évaluer l'indication, la fonction rénale de base et le bilan hydro-électrolytique. Signalez systématiquement toute prise de créatine avant une prise de sang : une hausse isolée de la créatininémie peut faire suspecter à tort une dégradation rénale et fausser le suivi du diurétique ou des traitements associés. Si le clinicien valide un usage, il peut envisager la cystatine C plutôt que la seule créatininémie, ainsi qu'un suivi du poids et du ionogramme (potassium, sodium, magnésium). Consultez rapidement en cas de vertiges, crampes inhabituelles, palpitations, œdèmes ou baisse nette de la diurèse.",
  "guidance_en": "Do not start or adjust creatine monohydrate on your own while taking torsemide; discuss it first with your prescribing physician (cardiologist, nephrologist, or primary-care clinician) or pharmacist to weigh the indication, baseline kidney function, and fluid-electrolyte status. Always disclose creatine use before blood tests, because an isolated serum creatinine rise can falsely suggest worsening renal function and confound diuretic or comedication decisions. If a clinician approves use, cystatin C may be discussed as a creatinine-independent renal marker alongside electrolyte (potassium, sodium, magnesium) and clinical weight/volume monitoring. Seek prompt care for dizziness, unusual cramps, palpitations, worsening edema, or reduced urine output.",
  "pmids": [
    "42757020",
    "42035842",
    "18188581",
    "33557850",
    "19295968",
    "35456605",
    "16934049",
    "34618287"
  ],
  "refs": [
    {
      "label": "PubMed 42757020 - Creatine & prescription drugs evidence-mapping review (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42757020/"
    },
    {
      "label": "PubMed 42035842 - Tsiaras et al. (2026) RCT meta-analysis: creatine & kidney function",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "PubMed 18188581 - Gualano et al. (2008) RCT: creatine, cystatin C & electrolytes",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18188581/"
    },
    {
      "label": "PubMed 35456605 - Jeong et al. (2022) Pop-PK of torsemide (CYP2C9, OATP1B1)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35456605/"
    },
    {
      "label": "PubMed 34618287 - Del Franco et al. (2022) Creatine deficiency & heart failure",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34618287/"
    },
    {
      "label": "DailyMed (NLM/FDA) - Torsemide tablets prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=234ff9d7-a02e-417f-a1f9-94038783cc77"
    }
  ]
}
```