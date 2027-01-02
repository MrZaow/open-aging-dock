<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_cabergoline | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Creatine Monohydrate + Cabergoline

**Classification:** `CAUTION` (Severity `1/4` — mild monitoring caveat; physician/pharmacist discussion only)

#### 1. Direct Evidence Availability
A targeted NCBI PubMed search yielded **0 direct human clinical studies** evaluating the combination of creatine monohydrate and cabergoline. Neither drug-interaction review nor regulatory prescribing information (U.S. FDA Dostinex label, NDA 020664) identifies a direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction between these agents.

#### 2. Pharmacokinetic & Metabolic Assessment
- **Cabergoline (Rx):** A synthetic ergot-derived dopamine D2 receptor agonist with linear PK over 0.5–7 mg, Tmax of 2–3 h, moderate plasma protein binding (~40%, concentration-independent), and a long elimination half-life of 63–109 h (PMID `12844325`). Metabolism occurs extensively in the liver primarily via **hydrolysis of the acylurea bond/urea moiety** to inactive metabolites. **CYP450-mediated metabolism is minimal**, less than 4% is excreted unchanged in urine, and mild-to-moderate renal impairment does not alter its disposition.
- **Creatine Monohydrate (OTC):** Undergoes non-enzymatic conversion to creatinine and renal clearance. It is not known to inhibit or induce CYP450 enzymes, interfere with acylurea hydrolysis, or displace moderately protein-bound drugs.
- **PK Conclusion:** Low plausibility of a clinically meaningful PK interaction.

#### 3. Pharmacodynamic & Safety Context
- **No proven PD synergy or antagonism:** No human studies demonstrate that creatine affects prolactin secretion, D2 receptor signaling, or cabergoline efficacy in hyperprolactinemia or prolactinoma.
- **Indirect human co-exposure data:** In the multicenter NET-PD LS-1 randomized trial (NCT00449865; n = 1,741 patients with early Parkinson disease receiving dopaminergic therapy), creatine monohydrate (10 g/d) versus placebo over ≥5 years (median 4 years; interim analysis n = 955) failed to slow clinical decline (P = 0.45) and showed **no detectable difference in adverse or serious adverse events by body system** (PMID `25668262`). Note that the abstract reports aggregate dopaminergic therapy rather than isolating cabergoline specifically.
- **Food/supplement review:** A 2022 PRISMA systematic review (81 studies) noted limited interaction data for dopamine agonists and confirmed cabergoline can be taken with or without meals (PMID `34784871`).

#### 4. Key Clinical Caveat: Serum Creatinine Diagnostic Confounding
Long-term cabergoline therapy carries a rare risk of serosal fibrotic reactions, including **retroperitoneal fibrosis** leading to ureteral obstruction and secondary renal impairment (PMID `33373604`). Accordingly, regulatory labeling (FDA Dostinex label; EMA SmPC) advises baseline renal assessment and periodic monitoring—including serum creatinine when indicated—alongside vigilance for flank pain, lower-limb edema, or abdominal masses.

Meanwhile, creatine monohydrate increases the creatine pool converted into creatinine and can cause **mild serum creatinine elevations** and lower creatinine-based eGFR without actual kidney injury in healthy individuals:
- A systematic review and meta-analysis found no evidence that creatine induces renal damage across studied amounts and durations (PMID `31375416`).
- A 3-month RCT (~10 g/d creatine in healthy males undergoing aerobic training) showed **cystatin C decreased** similarly in creatine and placebo groups (0.82 to 0.71 mg/L vs 0.88 to 0.75 mg/L, P = 0.0001), arguing against renal dysfunction (PMID `18188581`).
- Creatinine-interpretation reviews (PMID `31708357`) and a 2026 case report showing apparent acute kidney injury (creatinine rising to 2.92 mg/dL) with cystatin C within the upper limit of the female reference interval and normal renal imaging during exercise and creatine supplementation (PMID `43240841`) illustrate how undisclosed creatine can trigger unnecessary concern.

#### 5. Practical Guidance (Physician/Pharmacist Framing Only)
Because cabergoline is a prescription medication, any decision to initiate or continue creatine monohydrate should be discussed with the prescribing physician (endocrinologist or neurologist) or pharmacist—no personal dosing instructions are given here. Patients should disclose supplement use prior to bloodwork so the clinician can interpret serum creatinine appropriately (and consider cystatin C when clinically indicated), review any pre-existing renal impairment, and promptly investigate red-flag symptoms of cabergoline-related fibrosis (loin/flank pain, leg swelling, abdominal mass/tenderness, dyspnea, or chest pain).

```json
{
  "id": "creatine_monohydrate_plus_cabergoline",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Cabergoline",
  "interaction_type": "CAUTION",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Cabergoline",
  "name_en": "Creatine Monohydrate + Cabergoline",
  "subtitle_fr": "Aucune interaction directe connue ; vigilance légère sur le suivi de la créatinine sérique",
  "subtitle_en": "No known direct interaction; mild caveat for serum creatinine monitoring",
  "verdict_fr": "Précaution légère (1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe entre la créatine monohydrate et la cabergoline n'est documentée chez l'humain (0 étude dédiée sur PubMed). La vigilance porte uniquement sur un biais biologique potentiel : la créatine peut élever légèrement la créatinine sérique sans lésion rénale réelle, ce qui peut compliquer l'interprétation du bilan rénal recommandé lors d'un traitement au long cours par cabergoline. À discuter systématiquement avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Mild caution (1/4): no direct pharmacokinetic or pharmacodynamic interaction between creatine monohydrate and cabergoline is documented in humans (0 dedicated PubMed studies). Caution reflects a potential diagnostic confounder only: creatine can modestly raise serum creatinine without causing true kidney injury, which may complicate interpretation of renal monitoring advised during long-term cabergoline therapy. Always discuss with the prescribing physician or pharmacist.",
  "mechanism_fr": "La cabergoline est un agoniste dopaminergique D2 dérivé de l'ergot, lié à environ 40 % aux protéines plasmatiques, de demi-vie longue (63 à 109 h). Elle est principalement métabolisée par hydrolyse hépatique de la liaison acylurée, avec une implication minimale des cytochromes P450, et moins de 4 % sont excrétés sous forme inchangée dans les urines ; une insuffisance rénale légère à modérée n'altère pas sa pharmacocinétique (Del Dotto 2003 ; notice FDA). La créatine monohydrate ne module pas ces voies enzymatiques et n'entre pas en compétition connue sur la liaison protéique. En revanche, sa conversion non enzymatique en créatinine peut accroître la créatininémie et abaisser artificiellement le DFG estimé, sans atteinte glomérulaire réelle (la cystatine C restant normale), risquant d'interférer avec le dépistage rénal des rares fibroses rétropéritonéales sous cabergoline.",
  "mechanism_en": "Cabergoline is an ergot-derived dopamine D2 agonist (~40% plasma protein-bound, elimination half-life 63–109 h) cleared mainly via hepatic hydrolysis of the acylurea bond, with minimal CYP450 involvement and <4% excreted unchanged in urine; mild-to-moderate renal impairment does not alter its pharmacokinetics (Del Dotto 2003; FDA label). Creatine monohydrate has no known effect on acylurea hydrolysis, CYP pathways, or protein binding. However, non-enzymatic conversion of creatine to creatinine can raise serum creatinine and artificially lower creatinine-based eGFR without actual glomerular injury (cystatin C remaining unaffected). This extra-renal effect can confound routine creatinine-based surveillance used to screen for rare cabergoline-associated retroperitoneal fibrosis causing ureteral obstruction.",
  "clinical_evidence_fr": "Aucune étude clinique n'a évalué directement l'association créatine + cabergoline (0 résultat PubMed). Indirectement, dans l'essai multicentrique randomisé NET-PD LS-1 mené chez 1 741 patients atteints de maladie de Parkinson précoce sous traitement dopaminergique, la créatine monohydrate (10 g/j) contre placebo pendant au moins 5 ans (suivi médian 4 ans ; analyse intermédiaire n = 955) n'a pas ralenti la progression clinique (P = 0,45) ni augmenté les effets indésirables graves par système (Kieburtz 2015). Une revue systématique (Agnieszka 2022) confirme la rareté des données d'interactions suppléments-agonistes dopaminergiques. Sur le plan rénal, méta-analyse (de Souza E Silva 2019) et essai contrôlé avec cystatine C (Gualano 2008) ne montrent pas de néphrotoxicité chez l'adulte sain, tandis que la littérature (Kashani 2020 ; cas clinique Pasqualetti 2026) illustre la dissociation créatinine/cystatine C.",
  "clinical_evidence_en": "No human clinical trial has directly tested creatine monohydrate plus cabergoline (0 PubMed hits). Indirectly, in the multicenter NET-PD LS-1 RCT (1,741 patients with early Parkinson disease receiving dopaminergic therapy), creatine monohydrate (10 g/d) vs placebo for ≥5 years (median follow-up 4 years; interim analysis n = 955) did not slow clinical decline (P = 0.45) and showed no detectable differences in adverse or serious adverse events by body system (Kieburtz 2015). A PRISMA review (Agnieszka 2022) noted scarce supplement-interaction data for dopamine agonists, including cabergoline. For kidney safety, a meta-analysis (de Souza E Silva 2019) and a 3-month RCT tracking cystatin C (Gualano 2008) found no true renal injury in healthy adults, while reviews and a 2026 case report (Kashani 2020; Pasqualetti 2026) confirm creatinine-cystatin C discordance.",
  "guidance_fr": "La cabergoline étant un médicament sur ordonnance, toute prise ou poursuite de créatine monohydrate doit être discutée au préalable avec le médecin prescripteur (endocrinologue, neurologue) ou le pharmacien — aucun conseil posologique individuel n'est formulé ici. En cas de supplémentation en créatine, il est important d'en informer le praticien avant toute prise de sang afin d'éviter qu'une hausse isolée de la créatinine sérique ne soit interprétée à tort comme une insuffisance rénale ou un signe de fibrose rétropéritonéale ; un dosage de cystatine C peut être évoqué avec le médecin. Une pathologie rénale préexistante impose un avis médical spécifique. Consultez rapidement en cas de signes d'alerte décrits pour la cabergoline : douleur lombaire ou du flanc, œdème des membres inférieurs, masse abdominale, essoufflement ou douleur thoracique.",
  "guidance_en": "Because cabergoline is a prescription drug, starting or continuing creatine monohydrate should be discussed beforehand with the prescribing physician (endocrinologist or neurologist) or pharmacist—no personal dosing advice is provided here. If creatine is used, inform the clinician before laboratory testing so an isolated serum creatinine rise is not misattributed to kidney injury or rare retroperitoneal fibrosis; asking whether cystatin C is appropriate can help clarify true renal function. Any pre-existing kidney disease warrants dedicated medical review before using supplements. Seek prompt medical evaluation for warning symptoms listed in cabergoline labeling, including flank or loin pain, lower-limb edema, abdominal mass or tenderness, shortness of breath, or chest pain.",
  "pmids": [
    "12844325",
    "25668262",
    "34784871",
    "33373604",
    "31375416",
    "18188581",
    "31708357",
    "43240841"
  ],
  "refs": [
    {
      "label": "Del Dotto & Bonuccelli (2003) — Clinical pharmacokinetics of cabergoline (PMID 12844325)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12844325/"
    },
    {
      "label": "Kieburtz et al. (2015) — NET-PD LS-1 RCT: creatine in treated Parkinson disease (PMID 25668262)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25668262/"
    },
    {
      "label": "Castinetti et al. (2021) — The risks of medical treatment of prolactinoma (PMID 33373604)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33373604/"
    },
    {
      "label": "de Souza E Silva et al. (2019) — Creatine and renal function meta-analysis (PMID 31375416)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31375416/"
    },
    {
      "label": "Gualano et al. (2008) — Creatine renal function RCT with cystatin C (PMID 18188581)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18188581/"
    },
    {
      "label": "U.S. FDA Prescribing Information — Dostinex (cabergoline), NDA 020664 (2025)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/020664s016lbl.pdf"
    }
  ]
}
```