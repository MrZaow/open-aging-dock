<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_nicorandil | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Summary
No direct human clinical trial, pharmacokinetic interaction study, or case report documents an interaction between **oral creatine monohydrate** (OTC dietary supplement) and **nicorandil** (prescription dual-mechanism antianginal). Based on distinct absorption, metabolism, elimination, and receptor pathways, the pair is classified as **NEUTRAL (severity 1/4)**. Neither clinically hazardous interaction nor proven therapeutic synergy exists.

### 1. Direct Evidence Search (PubMed)
- A targeted PubMed query for oral/dietary creatine supplementation with nicorandil returned **0 results**.
- Broader keyword matches (*n*=62 for `creatine[Title/Abstract] AND nicorandil[Title/Abstract]`) reflect **creatine kinase** (CK/CK-MB) myocardial injury endpoints or **creatinine** renal biomarkers rather than co-administered creatine monohydrate.

### 2. Pharmacokinetic Evaluation
- **Nicorandil** (Frydman 1992, PMID 1282174; Frydman et al. 1989, PMID 2525322): Rapid, nearly complete oral absorption (bioavailability 75–100%, minimal first-pass metabolism), low plasma protein binding (~25%; free fraction >75%), linear PK across 5–40 mg, and short rapid-phase elimination half-life (~1 h). Eliminated predominantly after denitration to pharmacologically inactive 2-nicotinamidoethanol entering the nicotinamide/NAD pool. Published human PK data show no significant alteration by hepatic enzyme inducers or inhibitors, age, hepatic insufficiency, or chronic renal impairment.
- **Creatine monohydrate**: Transported via SLC6A8, reversibly phosphorylated to phosphocreatine, and spontaneously degraded to creatinine for renal excretion. No established CYP450, UGT, or P-glycoprotein inhibition/induction or protein-binding displacement is expected.
- **Conclusion**: **No plausible PK drug–drug interaction.**

### 3. Pharmacodynamic & Clinical Context
- **Blood pressure / vasodilatory safety**: Nicorandil activates ATP-sensitive potassium (KATP) channels and donates nitric oxide (cGMP signaling). Its contraindicated hypotensive interactions are with **PDE5 inhibitors** and soluble guanylate cyclase stimulators (**riociguat**), neither of which shares a mechanism with creatine monohydrate.
- **Cardiovascular synergy check**: A 2011 Cochrane review (PMID 22071819; 11 RCTs, *n*=1,474 in heart failure, acute myocardial infarction, or ischemic heart disease; mostly IV creatine phosphate or analogues) judged evidence inconclusive regarding mortality, infarct progression, and ejection fraction. Thus, **SYNERGY is not supported**.
- **Renal biomarker confounding (key indirect issue)**: Two 2026 systematic reviews and meta-analyses show oral creatine modestly elevates **serum creatinine** while leaving **measured GFR** unchanged:
  - de Souza Almeida et al. (2026, PMID 42507286; 26 RCTs, *n*=1,036): serum creatinine MD **+0.14 mg/dL** (95% CI 0.05–0.22; *P*=0.002), creatinine-based eGFR MD **-10.75 mL/min** (95% CI -17.48 to -4.02), versus **Cr-EDTA GFR unchanged** (MD +5.89 mL/min, *P*=0.06), with no differences in urea, albuminuria, or proteinuria.
  - Tsiaras et al. (2026, PMID 42035842; 19 RCTs + 1 crossover): serum creatinine MD **+0.13 mg/dL** (95% CI 0.07–0.18), urea and eGFR non-significantly changed.
  - A 2026 umbrella review (PMID 43092893; 45 systematic reviews) corroborates preserved Cr-EDTA GFR and urinary kidney-injury markers, while highlighting the absence of high-confidence AMSTAR-2 reviews and **limited renal safety data beyond 1 year**.
  - **Clinical relevance**: Patients taking nicorandil have coronary artery disease and often undergo contrast-enhanced angiography/PCI (where nicorandil reduces contrast-induced nephropathy risk; Zhan et al. 2018, PMID 28950711, 5 RCTs, *n*=805, RR 0.37) or take concomitant renally monitored drugs. An unrecognized creatine-related creatinine bump can confound acute kidney injury or CKD staging.
- **Electrolytes & ulceration**: Rare KATP-associated **hyperkalemia** with nicorandil has been reported in uremic/hemodialysis patients (PMID 23118767). Persistent mucosal/GI/skin ulceration is a class-specific nicorandil warning unrelated to creatine.

### 4. Physician / Pharmacist Discussion Points
This audit is strictly informational and provides no personal dosing advice. Because nicorandil is a prescription antianginal, patients should consult their **prescribing cardiologist, physician, or pharmacist** before adding creatine monohydrate, particularly when: (1) renal labs or contrast imaging are planned (consider whether non-creatinine markers like cystatin C are appropriate); (2) severe CKD, heart failure, or cardiovascular polypharmacy is present; or (3) new GI symptoms, dizziness, or mucocutaneous ulcers occur. Never alter or stop nicorandil without medical supervision.

```json
{
  "id": "creatine_monohydrate_plus_nicorandil",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Nicorandil",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Nicorandil",
  "name_en": "Creatine Monohydrate + Nicorandil",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe établie ; attention au biais biologique de la créatinine sérique.",
  "subtitle_en": "No established direct pharmacokinetic or pharmacodynamic interaction; monitor for serum creatinine lab confounding.",
  "verdict_fr": "Classement : NEUTRE (sévérité 1/4). Aucune étude clinique, pharmacocinétique ni aucun cas publié ne documente d'interaction directe entre la créatine monohydrate orale et le nicorandil. Les voies métaboliques et d'action sont distinctes, sans chevauchement CYP450/P-gp ni synergie hypotensive comparable aux inhibiteurs de la PDE5. Toutefois, aucune synergie cardiovasculaire clinique n'est démontrée non plus. En pratique chez un patient coronarien sous nicorandil, le principal point d'attention est indirect : la créatine élève légèrement la créatinine sérique et peut faussement abaisser le DFG estimé sans altérer le DFG mesuré. Toute prise de complément avec un traitement sur ordonnance doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Classification: NEUTRAL (severity 1/4). No human clinical trial, pharmacokinetic study, or published case report documents a direct interaction between oral creatine monohydrate and nicorandil. Their metabolic and pharmacological pathways are distinct, without known CYP450/P-gp overlap or PDE5-inhibitor-like hypotensive potentiation. Equally, no clinical cardiovascular synergy has been established for this pairing. In angina patients prescribed nicorandil, the main practical consideration is indirect: creatine modestly elevates serum creatinine and can falsely lower creatinine-based eGFR despite unchanged measured GFR. Because nicorandil is a prescription antianginal, any supplement addition should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Le nicorandil combine l'ouverture des canaux potassiques ATP-dépendants (KATP) et un effet donneur de monoxyde d'azote (voie GMPc). Sa biodisponibilité orale est élevée (75–100 %), sa liaison protéique faible (~25 %) et sa demi-vie rapide courte (~1 h). Il est éliminé surtout par dénitration en 2-nicotinamidoéthanol (voie du nicotinamide), et sa pharmacocinétique n'est pas modifiée de façon significative par les inducteurs/inhibiteurs enzymatiques ni par l'insuffisance rénale chronique. La créatine monohydrate est captée via SLC6A8, convertie en phosphocréatine puis dégradée spontanément en créatinine éliminée par le rein, sans modulation établie des CYP/UGT ni de la P-gp. Aucun mécanisme d'interaction directe PK ou PD n'est identifié ; seul existe un biais biologique potentiel sur la créatinine sérique, sans effet sur la clairance du nicorandil.",
  "mechanism_en": "Nicorandil combines ATP-sensitive potassium (KATP) channel activation with a nitric oxide donor effect (cGMP pathway). It has high oral bioavailability (75–100%), low plasma protein binding (~25%), and a short rapid-phase half-life (~1 h). Clearance occurs primarily via denitration to 2-nicotinamidoethanol entering the nicotinamide pathway; published human PK data show no significant alteration by metabolic enzyme inducers/inhibitors or chronic renal impairment. Creatine monohydrate is absorbed via SLC6A8, reversibly phosphorylated to phosphocreatine, and spontaneously degraded to renally excreted creatinine, with no established CYP/UGT or P-gp interaction. No direct PK or PD interaction mechanism links the two agents; the main interface is a serum creatinine assay artifact from creatine turnover (which does not alter nicorandil clearance) alongside separate renal/potassium vigilance in severe CKD.",
  "clinical_evidence_fr": "Une recherche ciblée sur PubMed visant la supplémentation orale en créatine associée au nicorandil ne retrouve aucun essai clinique humain ni cas rapporté (les 62 références contenant « creatine » et « nicorandil » portent sur le dosage de créatine kinase ou de créatinine). La revue Cochrane de 2011 (11 essais, n=1 474 ; créatine et analogues dans l'insuffisance cardiaque, l'infarctus ou l'ischémie) juge les preuves cardiovasculaires non concluantes. Deux méta-analyses de 2026 (26 ECR, n=1 036 ; et 19 ECR + 1 étude croisée) confirment que la créatine hausse la créatinine sérique (+0,13 à +0,14 mg/dL) et abaisse le DFG estimé par créatinine (-10,75 mL/min), sans variation du DFG mesuré par Cr-EDTA, de l'urée ni de l'albuminurie. Une revue parapluie de 2026 (45 synthèses) souligne toutefois un manque de données rénales au-delà d'un an et une confiance méthodologique AMSTAR-2 limitée.",
  "clinical_evidence_en": "A targeted PubMed search for oral creatine supplementation with nicorandil yields zero human trials or case reports (broader keyword hits cite creatine kinase or creatinine biomarkers). A 2011 Cochrane review (11 RCTs, n=1,474; heart failure, myocardial infarction, or ischemic heart disease) judged cardiovascular outcomes inconclusive. Two 2026 meta-analyses (26 RCTs, n=1,036; and 19 RCTs plus 1 crossover) show creatine raises serum creatinine (+0.13 to +0.14 mg/dL) and lowers creatinine-based eGFR (-10.75 mL/min), with unchanged Cr-EDTA-measured GFR, urea, and albuminuria. A 2026 umbrella review (45 systematic reviews) notes no high-confidence AMSTAR-2 reviews and limited renal safety data beyond 1 year. Rare nicorandil-linked hyperkalemia occurs mainly in uremia, and nicorandil reduces contrast-induced nephropathy risk post-PCI (5 RCTs, n=805).",
  "guidance_fr": "Étant donné que le nicorandil est un antiangineux de deuxième intention sur ordonnance prescrit dans une maladie coronarienne, discutez impérativement de toute prise de créatine avec le cardiologue, le médecin traitant ou le pharmacien avant de commencer. Signalez ce complément avant toute prise de sang rénale ou examen avec produit de contraste (coronarographie/angioplastie) : une hausse isolée de la créatinine sérique peut simuler une dégradation rénale et justifier la discussion d'un marqueur indépendant comme la cystatine C. En cas d'insuffisance rénale sévère, d'insuffisance cardiaque, de polymédication cardiovasculaire ou de troubles digestifs, une prudence médicale individuelle s'impose (risque rare d'hyperkaliémie sous nicorandil chez le patient urémique). Ne jamais modifier ni arrêter le nicorandil sans avis médical ; tout ulcère buccal, cutané ou digestif impose un avis urgent.",
  "guidance_en": "Because nicorandil is a second-line prescription antianginal for coronary artery disease, discuss any consideration of creatine monohydrate with the prescribing cardiologist, physician, or pharmacist before starting. Inform clinicians prior to kidney blood panels or contrast-enhanced cardiac procedures (angiography/PCI), since a creatine-induced rise in serum creatinine can mimic acute kidney injury or worsening CKD and may prompt discussion of alternative markers such as cystatin C. Individual medical review is especially important in severe renal impairment, heart failure, cardiovascular polypharmacy, or gastrointestinal sensitivity, given rare nicorandil-associated hyperkalemia in uremia and the lack of long-term (>1 year) creatine safety trials in this population. Never adjust or stop prescription nicorandil without medical advice; report any persistent oral, skin, or gastrointestinal ulcer promptly.",
  "pmids": [
    "1282174",
    "2525322",
    "42507286",
    "42035842",
    "43092893",
    "22071819",
    "23118767",
    "28950711"
  ],
  "refs": [
    {
      "label": "Frydman (1992) — Nicorandil human pharmacokinetics overview (J Cardiovasc Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1282174/"
    },
    {
      "label": "de Souza Almeida et al. (2026) — Creatine & kidney health meta-analysis (Int Urol Nephrol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
    },
    {
      "label": "Tsiaras et al. (2026) — Creatine & kidney function RCT meta-analysis (J Ren Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Nutrients (2026) — Creatine supplementation umbrella review (45 systematic reviews)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43092893/"
    },
    {
      "label": "Cochrane (2011) — Creatine and analogues in hypertension and cardiovascular disease",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22071819/"
    },
    {
      "label": "Case Rep Med (2012) — Nicorandil-induced hyperkalemia in a uremic patient",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23118767/"
    }
  ]
}
```