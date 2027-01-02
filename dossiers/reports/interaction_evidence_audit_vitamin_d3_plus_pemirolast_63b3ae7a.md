<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pemirolast | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Summary
- **Pair evaluated:** Vitamin D3 (cholecalciferol, OTC) + Pemirolast potassium (Rx mast cell stabilizer; ophthalmic 0.1% drops such as Alamast and oral formulations studied clinically and used in some regions).
- **Classification:** **NEUTRAL** (severity **1/4** — mild/benign; no demonstrated human clinical interaction).
- **Key gap:** Zero human clinical trials, pharmacokinetic interaction studies, or case reports directly test coadministration of vitamin D3 and pemirolast.

### 1. Direct Evidence Search
Targeted queries across NCBI PubMed (pre-fetched sets returned empty) and EuropePMC identified **no direct clinical or preclinical interaction study** combining vitamin D3 (cholecalciferol/calcitriol) with pemirolast. Co-mentions in EuropePMC (10 records) occurred solely within broad review articles discussing allergic conjunctivitis, mast cell therapeutics, or abdominal aortic aneurysm separately.

### 2. Pharmacokinetic Assessment (CYP, Transporters, Absorption, Excretion)
- **Ophthalmic pemirolast (0.1% solution):** Per US FDA labeling (OpenFDA `set_id 18836374-7e66-45bd-8380-3f9714de0b40`, effective Nov 2014), 1–2 drops QID for 2 weeks in 16 healthy volunteers yielded a mean peak plasma concentration (Cmax) of **4.7 ± 0.8 ng/mL** (Tmax 0.42 ± 0.05 h, t1/2 4.5 ± 0.2 h), roughly 150-fold lower than the 0.723 µg/mL peak after a single 10 mg oral dose. Systemic drug-interaction exposure from ocular dosing is therefore minimal.
- **Oral pemirolast and renal clearance:** Per PubChem CID 57697 labeling summaries, elimination is predominantly renal (84–90% within 24 hours; 10–15% excreted unchanged). In a steady-state human PK study (`PMID 8005187`, n = 7 healthy men), oral pemirolast 10 mg BID had no significant effect on theophylline total body clearance, renal clearance, Cmax, or urinary metabolite fractions (only delaying Tmax), suggesting minimal hepatic oxidative enzyme perturbation at therapeutic oral doses.
- **Vitamin D3 disposition:** Cholecalciferol requires micellar fat absorption, hepatic/renal CYP hydroxylation, and catabolism involving **CYP3A4** and CYP24A1 (`PMID 35654576`). No evidence shows pemirolast inhibits or induces CYP3A4, P-glycoprotein, UGT enzymes, or gastrointestinal lipid absorption.
- **In vitro CYP11A1 note (low clinical weight):** One purified recombinant enzyme assay (`PMID 23089212`) reported that pemirolast stimulated CYP11A1-mediated cholesterol-to-pregnenolone conversion by up to 70% in the presence of phospholipids. This assay did not examine vitamin D3 substrates or human pharmacokinetics; its clinical relevance—especially for ophthalmic drops—remains unestablished.

### 3. Pharmacodynamic Assessment & Clinical Safety
- **Distinct mast-cell pathways:** Pemirolast blocks antigen-induced histamine and leukotriene (LTC4, LTD4, LTE4) release and eosinophil chemotaxis, reportedly inhibiting antigen-triggered calcium influx into mast cells (OpenFDA label; `PMID 37190096`). Vitamin D3 acts via the nuclear vitamin D receptor (VDR) and regulates calcium homeostasis alongside immune signaling. Preclinical reviews (`PMID 37759494`, `PMID 36009422`) link vitamin D sufficiency to mast cell stabilization, yet human clinical allergy associations remain contradictory (`PMID 36009422`). Accordingly, **SYNERGY is not supported** by human outcome data.
- **No overlapping toxicity signal:** Pooled phase III ophthalmic trials (`PMID 12419098`, N = 274 randomized, 265 evaluable, 12–17 weeks) and the 52-week oral AORTA trial (`PMID 25963302`, n = 326, 10–40 mg/day) reported adverse event profiles comparable to placebo, with no documented bleeding, serotonin, QT, hepatic, renal, or electrolyte interaction hazard.

### 4. Clinical Guidance (Physician/Pharmacist Discussion Only)
Because pemirolast is a prescription therapy, patients should confirm any OTC supplement combination with their prescribing physician or pharmacist rather than self-adjusting treatment. No routine dose separation or extra laboratory monitoring is indicated strictly for vitamin D3 + pemirolast coadministration, particularly with ophthalmic drops. Independent general precautions apply: avoid excessive vitamin D3 intake (hypercalcemia risk), do not substitute vitamin D3 for prescribed antiallergic therapy, and review full medication lists in patients taking oral pemirolast or with impaired renal function.

### Verified Sources
- NCBI PubMed `esummary.fcgi` verified PMIDs: `8005187`, `12419098`, `25963302`, `23089212`, `37759494`, `36009422`, `35654576`, `37190096`.
- OpenFDA ALAMAST® label (`set_id 18836374-7e66-45bd-8380-3f9714de0b40`) and PubChem Compound CID `57697`.

```json
{
  "id": "vitamin_d3_plus_pemirolast",
  "pair_a": "Vitamin D3",
  "pair_b": "Pemirolast",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pémirolast",
  "name_en": "Vitamin D3 + Pemirolast",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; faible exposition systémique en collyre et absence de synergie prouvée chez l'humain.",
  "subtitle_en": "No direct clinical interaction demonstrated; minimal systemic exposure with eye drops and unproven synergy in humans.",
  "verdict_fr": "Aucun essai clinique ni rapport de cas humain n'établit d'interaction pharmacocinétique ou pharmacodynamique entre la vitamine D3 (cholécalciférol) et le pémirolast potassique. En collyre à 0,1 %, l'exposition systémique est minime (Cmax moyenne de 4,7 ng/mL), ce qui rend une interaction cliniquement significative très improbable. Même par voie orale (utilisée dans certains pays), aucun signal d'interférence avec les CYP majeurs de la vitamine D n'est documenté. Bien que les deux agents modulent les mastocytes via des mécanismes distincts, aucune synergie clinique n'est démontrée chez l'humain. Verdict : NEUTRE (sévérité 1/4), sous réserve d'une validation médicale ou pharmaceutique pour tout médicament sur ordonnance.",
  "verdict_en": "No human clinical trial, pharmacokinetic study, or case report establishes an interaction between vitamin D3 (cholecalciferol) and pemirolast potassium. With 0.1% ophthalmic solution, systemic exposure is minimal (mean Cmax 4.7 ng/mL), making a clinically meaningful interaction highly unlikely. Even with oral pemirolast (available orally in some regions), no interference with major vitamin D-metabolizing CYP enzymes is documented. Although both compounds modulate mast cells through distinct pathways, no human clinical synergy has been proven. Verdict: NEUTRAL (severity 1/4), with physician or pharmacist review recommended for any prescription therapy.",
  "mechanism_fr": "Le pémirolast est un stabilisateur mastocytaire inhibant la libération d'histamine, de leucotriènes (LTC4, LTD4, LTE4) et le chimiotactisme éosinophile, avec un blocage décrit de l'influx calcique induit par l'antigène. En collyre à 0,1 % (4×/j), la Cmax plasmatique reste faible (4,7 ± 0,8 ng/mL ; demi-vie 4,5 ± 0,2 h) contre 0,723 µg/mL après 10 mg per os, avec élimination rénale majoritaire (84–90 % en 24 h ; 10–15 % sous forme inchangée). La vitamine D3, liposoluble, est hydroxylée via les CYP hépatiques/rénaux et catabolisée par CYP3A4 et CYP24A1. Aucune interférence sur CYP3A4, P-gp, UGT ou l'absorption lipidique n'est établie. Un essai in vitro sur CYP11A1 recombinant purifié (PMID 23089212) a observé une stimulation de la conversion cholestérol-prégnénolone (+70 % max), sans portée clinique démontrée sur la vitamine D3. Sur le plan cellulaire, la vitamine D3 stabilise aussi les mastocytes via le récepteur VDR.",
  "mechanism_en": "Pemirolast is a mast cell stabilizer that inhibits antigen-induced release of histamine and leukotrienes (LTC4, LTD4, LTE4) and eosinophil chemotaxis, reportedly by blocking antigen-stimulated calcium influx. With 0.1% ophthalmic drops (QID), mean plasma Cmax is low (4.7 ± 0.8 ng/mL; t1/2 4.5 ± 0.2 h) versus 0.723 µg/mL after a single 10 mg oral dose; elimination is predominantly renal (84–90% within 24 h; 10–15% unchanged). Fat-soluble vitamin D3 undergoes hepatic/renal CYP hydroxylation and catabolism via CYP3A4 and CYP24A1. No evidence indicates pemirolast alters CYP3A4, P-gp, UGTs, or micellar fat absorption. One in vitro assay on purified recombinant CYP11A1 (PMID 23089212) found up to 70% stimulation of cholesterol-to-pregnenolone conversion, with unproven clinical relevance to vitamin D3. Both agents modulate mast cells via distinct pathways (vitamin D3 through VDR signaling), but human overlap remains theoretical.",
  "clinical_evidence_fr": "Aucune étude clinique n'évalue directement la co-administration vitamine D3 + pémirolast. Les données cliniques reposent donc sur chaque agent séparément. Chez l'humain, une étude pharmacocinétique à l'équilibre (n = 7 volontaires sains, PMID 8005187) a montré que le pémirolast oral (10 mg 2×/j) n'altérait ni la clairance totale ou rénale, ni la Cmax, ni les métabolites urinaires de la théophylline (simple retard du Tmax). Les essais de phase III en collyre 0,1 % (N = 274, PMID 12419098) et l'essai oral AORTA sur 52 semaines à 10–40 mg/j (n = 326, PMID 25963302) confirment une tolérance comparable au placebo, sans signal hépatique, rénal ou électrolytique spécifique. Les revues sur vitamine D et mastocytes (PMID 37759494, 36009422) rapportent des données précliniques en faveur d'une stabilisation mastocytaire, mais des corrélations cliniques contradictoires dans l'allergie.",
  "clinical_evidence_en": "No clinical trial directly evaluates vitamin D3 plus pemirolast coadministration; evidence relies on agent-specific human data and mechanistic reviews. In a steady-state human PK study (n = 7 healthy men, PMID 8005187), oral pemirolast (10 mg BID) did not alter theophylline total or renal clearance, Cmax, or urinary metabolite fractions (only delaying Tmax), supporting low hepatic oxidative interaction liability. Pooled phase III ophthalmic trials of 0.1% pemirolast (N = 274, PMID 12419098) and the 52-week oral AORTA trial at 10–40 mg/day (n = 326, PMID 25963302) showed placebo-like adverse event profiles without hepatic, renal, or electrolyte toxicity signals. Reviews of vitamin D and mast cells (PMID 37759494, 36009422) note preclinical mast cell stabilization alongside inconsistent clinical associations in allergic disease, so therapeutic synergy remains unproven.",
  "guidance_fr": "Le pémirolast étant un médicament de prescription (collyre allergique ou comprimé oral selon les pays), discutez de toute association avec votre médecin ou pharmacien avant d'ajuster votre routine. Aucun espacement ni suivi biologique spécifique n'est habituellement requis au vu de l'absence d'interaction documentée, en particulier avec la forme ophtalmique. Évitez toutefois toute supplémentation excessive en vitamine D3 pouvant exposer à une hypercalcémie, et n'utilisez jamais un complément pour remplacer le traitement antiallergique prescrit. Si vous prenez du pémirolast par voie orale ou souffrez d'insuffisance rénale chronique, faites réévaluer l'ensemble de vos médicaments et compléments par votre prescripteur. En cas de symptômes oculaires ou généraux inhabituels, consultez un professionnel de santé.",
  "guidance_en": "Because pemirolast is a prescription medication (ophthalmic allergy drops or oral tablets depending on the country), discuss combining it with vitamin D3 with your physician or pharmacist rather than self-adjusting therapy. Given the lack of documented interaction—especially with ophthalmic dosing—no specific dose separation or routine laboratory monitoring is generally indicated for the combination itself. Avoid excessive vitamin D3 intake that risks hypercalcemia, and never substitute a supplement for prescribed antiallergic therapy. Patients receiving oral pemirolast or with impaired kidney function should have all prescriptions and supplements reviewed by their clinician. Seek medical advice for any unexpected ocular or systemic symptoms.",
  "pmids": [
    "8005187",
    "12419098",
    "25963302",
    "23089212",
    "37759494",
    "36009422",
    "35654576",
    "37190096"
  ],
  "refs": [
    {
      "label": "Hasegawa et al. 1994 — Oral pemirolast & theophylline PK interaction (Eur J Clin Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8005187/"
    },
    {
      "label": "Abelson et al. 2002 — Phase III trials of 0.1% pemirolast eye drops (J Ocul Pharmacol Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12419098/"
    },
    {
      "label": "Sillesen et al. 2015 — AORTA 52-week oral pemirolast RCT (Br J Surg)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25963302/"
    },
    {
      "label": "Mast et al. 2013 — In vitro CYP11A1 activity modulation by pemirolast (Mol Cell Endocrinol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23089212/"
    },
    {
      "label": "Mehrani et al. 2023 — Vitamin D and mast cell stabilization review (Cells)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37759494/"
    },
    {
      "label": "PubChem CID 57697 — Pemirolast pharmacology & FDA labeling summary",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/57697"
    }
  ]
}
```