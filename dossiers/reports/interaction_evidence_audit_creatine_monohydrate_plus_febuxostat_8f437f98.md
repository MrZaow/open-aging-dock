<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_febuxostat | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Creatine Monohydrate + Febuxostat (OTC×Rx)

**Classification:** `CAUTION` — **Severity:** `2 / 4` (mild-to-moderate practical and laboratory monitoring caution; no contraindication, no established direct pharmacokinetic interaction).

### 1. Direct Human Evidence
A targeted PubMed search found **no direct human clinical trials, pharmacokinetic drug–drug interaction (DDI) studies, or case reports** evaluating co-administration of oral creatine monohydrate with febuxostat. Hits matching both terms (`creatine` and `febuxostat`) reflected *creatine kinase* (CK) measurements in preclinical studies or a CKD cohort study of febuxostat-associated myopathy (PMID `28302902`).

### 2. Pharmacokinetic Assessment (Low DDI Potential)
Their absorption, metabolism, and elimination pathways are distinct:
- **Febuxostat** (Kamel et al., 2017, *Clin Pharmacokinet*, PMID `27753003`): ~85% oral bioavailability, terminal half-life ~9.4 ± 4.9 h, cleared mainly via hepatic **acyl glucuronidation** (up to 40%, UGT enzymes) and **oxidation** (~35%), with glucuronides excreted renally. Although febuxostat strongly inhibits **ABCG2/BCRP** at clinical concentrations (Miyata et al., 2016, PMID `28082903`), creatine is not known to rely on ABCG2/BCRP efflux or hepatic CYP/UGT pathways.
- **Creatine monohydrate** (Persky et al., 2003, *Clin Pharmacokinet*, PMID `12793840`): actively absorbed from the gastrointestinal tract and distributed via specific creatine transporters with skeletal muscle trapping. Clearance occurs via tissue uptake, renal elimination, and spontaneous non-enzymatic conversion to **creatinine**. No CYP/UGT or ABCG2/BCRP overlap is established.

### 3. Pharmacodynamic & Biomarker Interactions
Although metabolic DDI risk appears low, two indirect human clinical factors warrant attention in patients taking febuxostat for hyperuricemia or gout:

1. **Renal biomarker confounding (serum creatinine / eGFR):**
   - In a 2026 systematic review and meta-analysis of 26 RCTs (1,036 healthy and CKD participants; de Souza Almeida et al., 2026, PMID `42507286`), creatine raised serum creatinine (**MD +0.14 mg/dL**, 95% CI 0.05 to 0.22, p = 0.002) and lowered creatinine-based eGFR (**MD −10.75 mL/min**, 95% CI −17.48 to −4.02, p = 0.002), while **Cr-EDTA-measured GFR** (**MD +5.89 mL/min**, p = 0.06), urea, albuminuria, and proteinuria showed no significant change.
   - In a 2-year placebo-controlled RCT in older adults with Parkinson disease (4 g/day; Bender et al., 2008, PMID `19083405`), serum creatinine increased while **cystatin C** and other renal markers remained normal.
   - **Clinical relevance for febuxostat:** Gout frequently coexists with CKD. A pseudo-drop in creatinine-based eGFR can mimic worsening kidney function and complicate follow-up—notably relevant because lower eGFR was the sole significant predictor of febuxostat-associated myopathy (41 cases, 3.2% reported; all with CKD) in a cohort of 1,332 patients where 91.7% had CKD (Liu et al., 2017, PMID `28302902`).

2. **Conflicting human uric acid findings:**
   - In a 32-day double-blind, placebo-controlled RCT in 26 elite male handball players doing resistance training (Percário et al., 2012, PMID `23259853`), creatine significantly **increased serum uric acid** (4.6 ± 1.0 to 7.4 ± 1.6 mg/dL, p = 0.025; change +2.77 vs +1.00 mg/dL in controls, p = 0.0276) and lowered total antioxidant status, with unchanged creatinine, urea, and CK.
   - Conversely, a 1-week open-label study of 20 g/day creatine in 40 healthy young men (Moraes et al., 2014, PMID `25511659`) reported **decreased plasma uric acid** (p = 0.0004) alongside increased creatinine (p = 0.0001).
   - Because febuxostat aims for sustained serum urate reduction, divergent urate responses justify monitoring rather than assuming neutrality.

### 4. Clinical Safety Framing & Discussion Points
Febuxostat is a prescription drug; starting, continuing, or stopping creatine monohydrate should be **discussed with the prescribing physician or pharmacist**. Clinicians may document supplement use before renal panels, use **cystatin C** (or measured GFR) to clarify unexplained creatinine elevations, monitor **serum urate** against target, advise adequate hydration, and assess unexplained muscle symptoms promptly in CKD.

### 5. Evidence Gaps
No direct human co-administration trial exists. Creatine–urate studies are small, short-term, and limited to healthy men or athletes rather than gout patients on febuxostat.

```json
{
  "id": "creatine_monohydrate_plus_febuxostat",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Febuxostat",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Fébuxostat",
  "name_en": "Creatine Monohydrate + Febuxostat",
  "subtitle_fr": "Aucune interaction PK connue, mais surveillance créatinine/DFGe et acide urique recommandée",
  "subtitle_en": "No known PK interaction, but monitor creatinine-based eGFR confounding and serum urate",
  "verdict_fr": "Prudence modérée (sévérité 2/4) : aucun essai clinique humain direct ni interaction pharmacocinétique établie (CYP, UGT ou BCRP/ABCG2) ne contre-indiquent cette association. Toutefois, la créatine peut élever la créatininémie et abaisser artificiellement le DFGe sans atteinte rénale réelle, ce qui peut fausser le suivi chez un patient sous fébuxostat, souvent porteur de maladie rénale chronique (MRC). Par ailleurs, des études humaines rapportent des effets contradictoires sur l'acide urique. À discuter avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no direct human clinical trials or established pharmacokinetic interactions (CYP, UGT, or BCRP/ABCG2) contraindicate this combination. However, creatine can raise serum creatinine and lower creatinine-based eGFR without true kidney injury, potentially confounding renal monitoring in patients prescribed febuxostat—who frequently have chronic kidney disease (CKD). Human studies also report conflicting effects on serum uric acid. Any use should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Leurs voies pharmacocinétiques diffèrent : le fébuxostat est surtout métabolisé par glucuroconjugaison hépatique (UGT, jusqu'à 40 %) et oxydation (~35 %), avec élimination rénale des glucuronides, et inhibe fortement le transporteur d'efflux BCRP/ABCG2. La créatine monohydrate est absorbée activement, captée par le muscle via des transporteurs spécifiques, puis éliminée par voie rénale ou dégradée non enzymatiquement en créatinine, sans implication connue des CYP, UGT ou ABCG2. Le risque est donc indirect : la dégradation de la créatine élève la créatininémie (faussant le DFGe) sans modifier la cystatine C ni le DFG mesuré. En parallèle, l'activité anaérobie intense et le métabolisme des purines peuvent moduler l'uricémie dans des sens divergents selon le contexte.",
  "mechanism_en": "Their pharmacokinetic pathways are largely separate: febuxostat undergoes extensive hepatic acyl glucuronidation (up to 40%, UGT) and oxidation (~35%), with renal clearance of glucuronide metabolites, and potently inhibits ABCG2/BCRP efflux. Creatine monohydrate is actively absorbed, trapped in skeletal muscle via specific creatine transporters, and cleared renally or through spontaneous non-enzymatic conversion to creatinine, without known CYP, UGT, or ABCG2 overlap. The practical interaction is indirect: creatine breakdown raises serum creatinine and lowers creatinine-based eGFR without altering cystatin C or measured GFR, while intense exercise and purine turnover may shift serum uric acid in divergent directions depending on context.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a testé directement l'association créatine + fébuxostat. Une méta-analyse 2026 (26 ECR, n = 1 036, sains et MRC ; PMID 42507286) montre une hausse de la créatininémie (+0,14 mg/dL, p = 0,002) et une baisse du DFGe basé sur la créatinine (−10,75 mL/min, p = 0,002), sans baisse du DFG mesuré par Cr-EDTA (+5,89 mL/min, p = 0,06), ni modification de l'urée ou de l'albuminurie ; un ECR de 2 ans confirme une cystatine C normale (PMID 19083405). Sur l'acide urique, un ECR en double aveugle sur 32 jours chez 26 handballeurs (PMID 23259853) observe une hausse (4,6 à 7,4 mg/dL, p = 0,025), alors qu'une étude ouverte d'une semaine (20 g/j, n = 40 ; PMID 25511659) note une baisse (p = 0,0004). Dans une cohorte sous fébuxostat (n = 1 332, 91,7 % MRC ; PMID 28302902), 41 cas (3,2 %) de myopathie ont été rapportés, tous avec MRC et surtout au DFGe le plus bas.",
  "clinical_evidence_en": "No direct human clinical trial has evaluated creatine plus febuxostat. A 2026 meta-analysis (26 RCTs, n = 1,036, healthy and CKD; PMID 42507286) found increased serum creatinine (+0.14 mg/dL, p = 0.002) and lower creatinine-based eGFR (−10.75 mL/min, p = 0.002), with no significant change in Cr-EDTA-measured GFR (+5.89 mL/min, p = 0.06), urea, or albuminuria; a 2-year RCT in older adults confirmed stable cystatin C (PMID 19083405). Uric acid data conflict: a 32-day double-blind RCT in 26 handball players (PMID 23259853) reported higher uric acid (4.6 to 7.4 mg/dL, p = 0.025), whereas a 1-week open-label study (20 g/day, n = 40; PMID 25511659) found lower uric acid (p = 0.0004). In a febuxostat cohort (n = 1,332, 91.7% CKD; PMID 28302902), 41 myopathy cases (3.2% reported) occurred, all with CKD and chiefly in the lowest eGFR tertile.",
  "guidance_fr": "Le fébuxostat étant un médicament sur ordonnance, toute décision de débuter, poursuivre ou arrêter la créatine monohydrate doit être discutée exclusivement avec le médecin prescripteur ou le pharmacien (aucun conseil de posologie personnalisé). Signalez systématiquement la prise de créatine avant tout bilan rénal : en cas de hausse inexpliquée de la créatininémie ou de baisse du DFGe, le médecin peut envisager un dosage de cystatine C pour vérifier la fonction rénale réelle. Un contrôle périodique de l'uricémie permet de s'assurer que l'objectif thérapeutique reste atteint. Une hydratation suffisante est prudente en cas de goutte ou d'antécédents de calculs, et tout symptôme musculaire inhabituel (douleurs, faiblesse) sous fébuxostat, surtout en cas de MRC, doit être signalé rapidement.",
  "guidance_en": "Because febuxostat is a prescription medication, any decision to start, continue, or stop creatine monohydrate should be discussed strictly with the prescribing physician or pharmacist (no personal dosing advice is given here). Always disclose creatine supplementation before laboratory panels: if serum creatinine rises or creatinine-based eGFR falls unexpectedly, clinicians may consider cystatin C testing to assess true kidney function. Periodic serum urate monitoring helps confirm that the treatment target remains achieved. Adequate hydration is prudent for individuals with gout or stone history, and any unexplained muscle pain or weakness while taking febuxostat—especially with underlying CKD—should be reported promptly to a physician.",
  "pmids": [
    "27753003",
    "12793840",
    "28082903",
    "42507286",
    "19083405",
    "23259853",
    "25511659",
    "28302902"
  ],
  "refs": [
    {
      "label": "de Souza Almeida et al. (2026) — Creatine & kidney health meta-analysis (Int Urol Nephrol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
    },
    {
      "label": "Kamel et al. (2017) — Clinical PK/PD of febuxostat (Clin Pharmacokinet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27753003/"
    },
    {
      "label": "Persky et al. (2003) — Pharmacokinetics of creatine (Clin Pharmacokinet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12793840/"
    },
    {
      "label": "Percário et al. (2012) — Creatine & uric acid RCT in athletes (JISSN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23259853/"
    },
    {
      "label": "Moraes et al. (2014) — Creatine, creatinine & uric acid study (Nutr J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25511659/"
    },
    {
      "label": "Liu et al. (2017) — Febuxostat-associated myopathy in CKD cohort (CJASN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28302902/"
    }
  ]
}
```