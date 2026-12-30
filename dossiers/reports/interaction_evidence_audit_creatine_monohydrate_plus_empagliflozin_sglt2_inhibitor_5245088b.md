<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_empagliflozin_sglt2_inhibitor | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Evidence Audit: Creatine Monohydrate + Empagliflozin (SGLT2 Inhibitor)

**Verdict:** `CAUTION` (Severity **2 / 4** — Monitoring & Diagnostic Confounding Risk)

#### 1. Direct Evidence Gap
A targeted PubMed search for human clinical studies examining oral creatine supplementation co-administered with empagliflozin or other SGLT2 inhibitors yielded **0 direct hits**. Accordingly, this audit integrates validated pharmacokinetic, pharmacodynamic, biomarker, and safety evidence from each agent independently.

#### 2. Pharmacokinetic Assessment (Low Direct Interaction Risk)
SGLT2 inhibitors including empagliflozin exhibit rapid oral absorption, extensive hepatic metabolism mainly via **glucuronidation** to inactive metabolites, low renal elimination as unchanged parent drug, and an **absence of clinically relevant drug-drug interactions** across common CYP pathways (Scheen, *Drugs* 2015, PMID 25488697; *Clin Pharmacokinet* 2015, PMID 25805666). Creatine monohydrate is primarily converted non-enzymatically to creatinine and cleared renally without known potent CYP, UGT, or transporter inhibition at standard nutritional intakes. Thus, clinically significant PK alteration of empagliflozin exposure by creatine is unlikely.

#### 3. Primary Clinical Concern: Dual Confounding of Serum Creatinine & eGFR
The core actionable risk is **diagnostic confounding on routine renal panels**, not established nephrotoxicity:
- **Creatine artifact:** A systematic review and meta-analysis of 19 RCTs plus one double-blind randomized crossover study (*J Ren Nutr* 2026, PMID 42035842) found that creatine supplementation increased serum creatinine (**MD +0.13 mg/dL**, 95% CI 0.07 to 0.18; n = 19), without statistically significant changes in serum urea (**MD −0.60 mg/dL**, 95% CI −2.15 to 0.96; n = 12) or eGFR (**MD −5.20 mL/min/1.73 m²**, 95% CI −15.00 to 4.60; n = 8). A 2023 narrative review (Longobardi & Gualano, *Nutrients*, PMID 36986197) concluded that controlled trials do not substantiate creatine-induced kidney damage in healthy adults, while explicitly noting that further studies in **pre-existing kidney disease** are still needed.
- **Empagliflozin hemodynamic dip:** SGLT2 inhibition produces an expected, largely reversible acute **3–5 mL/min/1.73 m²** eGFR decline via afferent arteriolar hemodynamic adjustment. In EMPA-REG OUTCOME (n = 6,668; Kraus et al., *Kidney Int* 2021, PMID 33181154), an initial **>10% eGFR dip** at week 4 occurred in **28.3%** of empagliflozin recipients vs **13.4%** on placebo (OR 2.7, 95% CI 2.3–3.0)—more often with diuretics or higher KDIGO risk—without attenuating cardiovascular or renal benefits. Moreover, an individual participant-level meta-analysis of **23,340** participants across EMPA-REG OUTCOME, EMPEROR-Reduced, EMPEROR-Preserved, and EMPA-KIDNEY (Herrington et al., *Lancet Diabetes Endocrinol* 2025, PMID 41082889) showed empagliflozin *reduced* AKI markers (≥50% creatinine rise; HR 0.80, 95% CI 0.72–0.88), AKI adverse events (HR 0.73, 95% CI 0.63–0.85), CKD progression (HR 0.70, 95% CI 0.63–0.78), and kidney failure (HR 0.66, 95% CI 0.55–0.79), slowing chronic annual eGFR decline by **64%**.
- **Combined interpretation hazard:** Because serum creatinine has substantial physiological pitfalls (Kashani & Rosner, *Eur J Intern Med* 2020, PMID 31708357), overlapping creatine-driven creatinine elevation with empagliflozin's initial hemodynamic dip could mimic acute kidney injury or worsening CKD, triggering unnecessary cessation of a prognosis-modifying therapy—or obscuring true prerenal AKI during acute illness.

#### 4. Hydration, Volume Status, and Lean Mass Context
A meta-analysis of **25 RCTs** (n = 2,286; Zhang & Qi, *Front Endocrinol* 2023, PMID 37465122) showed SGLT2 inhibitors reduce body weight (WMD −2.74) and fat mass (−1.49), alongside significant reductions in **body water (−0.96)**, lean mass (**−0.80**), and skeletal muscle mass (**−0.38**), prompting vigilance for sarcopenia in frail patients. While some patients consider creatine to support muscle maintenance, human synergy with empagliflozin remains unproven, and fluid shifts warrant caution against dehydration (especially alongside diuretics or heat exposure).

#### 5. Physician/Pharmacist Guidance Only
Because empagliflozin is a prescription agent with major cardiorenal benefits, **no personal dosing advice is given**. Patients should consult their physician or pharmacist before starting or stopping creatine, always disclose creatine intake ahead of kidney-function labs, ensure clinician-guided hydration, and allow the clinician to consider alternative creatinine-independent kidney biomarkers when interpreting apparent eGFR drops—particularly in pre-existing CKD or older/frail populations.

```json
{
  "id": "creatine_monohydrate_plus_empagliflozin_sglt2_inhibitor",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Empagliflozin (SGLT2 Inhibitor)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Empagliflozine (inhibiteur SGLT2)",
  "name_en": "Creatine Monohydrate + Empagliflozin (SGLT2 Inhibitor)",
  "subtitle_fr": "Risque de confusion diagnostique sur la créatininémie et le DFGe (baisse hémodynamique initiale + conversion de la créatine)",
  "subtitle_en": "Diagnostic confounding on serum creatinine and eGFR (initial hemodynamic dip plus exogenous creatine conversion)",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune étude clinique humaine directe n'a évalué l'association créatine + empagliflozine, et aucune interaction pharmacocinétique majeure n'est attendue. En revanche, les deux substances peuvent élever la créatininémie sans lésion rénale réelle, exposant à une fausse alerte d'insuffisance rénale ou à l'arrêt injustifié d'un traitement cardioprotecteur et néphroprotecteur. Toute prise de créatine sous empagliflozine doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). No direct human clinical trial has studied creatine combined with empagliflozin, and no major pharmacokinetic interaction is expected. However, both agents can raise serum creatinine without true kidney injury, risking a false-positive acute kidney injury alert or inappropriate discontinuation of a cardiorenal-protective prescription drug. Discuss creatine use with a physician or pharmacist before combining.",
  "mechanism_fr": "Sur le plan pharmacocinétique, l'empagliflozine est surtout métabolisée par glucuroconjugaison hépatique en métabolites inactifs avec faible élimination rénale inchangée et peu d'interactions médicamenteuses CYP connues ; la créatine n'interfère pas de façon démontrée avec ces voies. Sur le plan pharmacodynamique et biologique, la créatine se convertit spontanément en créatinine, élevant la créatininémie sans dégrader le DFG réel. Parallèlement, l'empagliflozine induit une baisse hémodynamique initiale et réversible du DFGe par rétrocontrôle tubuloglomérulaire (souvent 3 à 5 mL/min/1,73 m²). Ces deux effets s'additionnent sur le même biomarqueur (créatinine), compliquant l'interprétation biologique. Enfin, la diurèse osmotique des iSGLT2 réduit l'eau corporelle totale, justifiant une vigilance sur l'hydratation chez les sujets fragiles ou sous diurétiques.",
  "mechanism_en": "Pharmacokinetically, empagliflozin undergoes extensive hepatic glucuronidation to inactive metabolites with low renal clearance as parent drug and minimal CYP-mediated drug-drug interaction liability; creatine has no established effect on these pathways. Pharmacodynamically and analytically, exogenous creatine spontaneously converts to creatinine, raising serum creatinine without impairing true GFR. Concurrently, empagliflozin triggers a benign, reversible hemodynamic initial eGFR dip via tubuloglomerular feedback (typically 3–5 mL/min/1.73 m²). These distinct mechanisms converge on the same routine lab marker, confounding renal monitoring. Additionally, SGLT2i osmotic diuresis reduces body water, warranting hydration awareness in older, volume-depleted, or diuretic-treated patients.",
  "clinical_evidence_fr": "Aucun essai clinique humain direct créatine + empagliflozine (ni autre iSGLT2) n'est recensé dans PubMed. Pour la créatine seule, une méta-analyse de 19 ECR + 1 essai croisé (J Ren Nutr 2026, PMID 42035842) montre une hausse de la créatininémie (+0,13 mg/dL, IC95 % 0,07–0,18), sans changement significatif de l'urée ni du DFGe ; une revue (Nutrients 2023, PMID 36986197) juge la sécurité rassurante chez le sujet sain mais limitée en maladie rénale chronique. Pour l'empagliflozine, EMPA-REG OUTCOME (n=6 668, PMID 33181154) rapporte une baisse initiale >10 % du DFGe (28,3 % vs 13,4 %) sans atténuer le bénéfice cardiorénal ; une méta-analyse (n=23 340, PMID 41082889) note moins d'IRA (HR 0,73) et de progression rénale (HR 0,70). Enfin, 25 ECR (PMID 37465122) montrent une baisse modeste de la masse maigre et de l'eau corporelle sous iSGLT2.",
  "clinical_evidence_en": "Zero direct human RCTs testing creatine plus empagliflozin (or any SGLT2i) exist in PubMed. For creatine alone, a meta-analysis of 19 RCTs plus one crossover trial (J Ren Nutr 2026, PMID 42035842) showed higher serum creatinine (+0.13 mg/dL, 95% CI 0.07–0.18) with no significant change in urea or eGFR; a review (Nutrients 2023, PMID 36986197) found controlled trials reassuring in healthy adults while noting limited CKD data. For empagliflozin, EMPA-REG OUTCOME (n=6,668, PMID 33181154) reported an initial >10% eGFR dip (28.3% vs 13.4%) without blunting cardiorenal benefit; an individual-patient meta-analysis (n=23,340, PMID 41082889) showed lower AKI events (HR 0.73), CKD progression (HR 0.70), and kidney failure (HR 0.66). A 25-RCT meta-analysis (PMID 37465122) also noted modest lean mass and body-water reductions with SGLT2i.",
  "guidance_fr": "Discussion préalable indispensable avec le médecin prescripteur ou le pharmacien : ne modifiez ni n'interrompez jamais l'empagliflozine sans avis médical. Informez toujours le clinicien de toute prise de créatine avant un bilan rénal (et particulièrement à l'initiation ou l'ajustement d'un iSGLT2) afin d'éviter de confondre un artefact biologique ou la baisse hémodynamique attendue avec une lésion rénale aiguë ; le médecin pourra envisager un marqueur alternatif indépendant de la créatine si un doute persiste. Prudence accrue en cas de maladie rénale chronique préexistante, de prise de diurétiques, de déshydratation, de chaleur intense ou d'âge avancé. Maintenir une hydratation adaptée selon les recommandations médicales et consulter en cas de vertiges, malaise ou oligurie. Aucun conseil posologique individuel n'est formulé ici.",
  "guidance_en": "Physician or pharmacist discussion is essential before combining these agents: never start, pause, or stop empagliflozin without medical advice. Always disclose creatine supplementation before renal blood tests—especially when initiating or reviewing an SGLT2 inhibitor—so clinicians can distinguish exogenous creatinine elevation or the expected initial hemodynamic eGFR dip from true acute kidney injury, and consider an alternative creatinine-independent kidney marker when uncertainty arises. Exercise heightened caution in pre-existing chronic kidney disease, concurrent diuretic therapy, older age, acute illness, or risk of dehydration. Maintain clinician-guided hydration and seek prompt evaluation for dizziness, syncope, or reduced urine output. No personal dosing advice is provided.",
  "pmids": [
    "42035842",
    "36986197",
    "31708357",
    "33181154",
    "41082889",
    "25805666",
    "25488697",
    "37465122"
  ],
  "refs": [
    {
      "label": "Kraus et al., Kidney Int 2021 — EMPA-REG eGFR Dip (PMID 33181154)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33181154/"
    },
    {
      "label": "Herrington et al., Lancet Diabetes Endocrinol 2025 — Empagliflozin Kidney Meta-Analysis (PMID 41082889)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41082889/"
    },
    {
      "label": "Tsiaras et al., J Ren Nutr 2026 — Creatine & Kidney Function Meta-Analysis (PMID 42035842)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Longobardi & Gualano, Nutrients 2023 — Creatine & Kidney Function Review (PMID 36986197)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36986197/"
    },
    {
      "label": "Scheen, Clin Pharmacokinet 2015 — SGLT2i PK/PD in T2DM & CKD (PMID 25805666)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25805666/"
    },
    {
      "label": "FDA Prescribing Information — Jardiance (empagliflozin)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2023/204629s042lbl.pdf"
    }
  ]
}
```