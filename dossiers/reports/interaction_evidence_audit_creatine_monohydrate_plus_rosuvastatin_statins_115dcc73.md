<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_rosuvastatin_statins | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Executive Verdict: CAUTION (Severity 1/4 — Monitoring & Diagnostic Nuance)

There is **no established pharmacokinetic interaction** and **no demonstrated excess risk of myopathy or rhabdomyolysis** between creatine monohydrate and rosuvastatin or other statins. **Mild caution (1/4)** reflects three practical caveats:

1. **Renal biomarker confounding (relevant to rosuvastatin):** Exogenous creatine converts spontaneously to creatinine, raising serum creatinine modestly and potentially depressing calculated eGFR.
2. **Mixed, preliminary myopathy-mitigation evidence:** Uncontrolled observations suggest symptom relief, whereas the sole randomized placebo-controlled pilot trial was negative.
3. **Avoid masking true myopathy:** OTC creatine should never replace physician assessment of unexplained muscle pain, weakness, or elevated creatine kinase (CK).

## Pharmacokinetic & Pharmacodynamic Mechanisms

- **Metabolism & transporters:** Rosuvastatin is hydrophilic and hepatoselective with minimal CYP450 metabolism (minor CYP2C9); systemic exposure depends mainly on **OATP1B1** (*SLCO1B1*) and **BCRP** (*ABCG2*) (Kostapanos et al., 2010, PMID 20104931; FDA DailyMed CRESTOR label). Exogenous creatine has no documented inhibitory or inductive effect on these enzymes or transporters, and co-administration did not significantly alter total or LDL cholesterol in Scarsi et al. (2024, PMID 39685653).
- **Proposed PD hypothesis:** Statins may inhibit guanidinoacetate methyltransferase (GAMT), lowering intracellular creatine/ATP buffering; creatine prevents statin-induced mitochondrial permeability transition pore opening in vitro (Balestrino & Adriano, 2019, PMID 31533334). Clinical proof in humans remains inconclusive.
- **Laboratory confounding:** Non-enzymatic cyclization converts creatine to creatinine without intrinsic kidney injury (Longobardi et al., 2023, PMID 36986197). Because rosuvastatin labeling includes renal limits (start 5 mg, max 10 mg/day if CrCl < 30 mL/min/1.73 m²) and monitoring for transient tubular proteinuria or rhabdomyolysis-related AKI, mild creatinine shifts complicate interpretation.

## Human Clinical Evidence Summary

| Study / Source | Design & Agents | Key Outcome | Limitations |
| --- | --- | --- | --- |
| **Scarsi et al., 2024** (PMID 39685653) | Open-label, single-arm; 11 completers (**6 rosuvastatin**, 4 atorvastatin, 1 simvastatin); 2 g t.i.d. × 7d load (statin paused), then 1 g t.i.d. × 4 mo | Myopathy score −5.2 pts (*p* = 0.0077; significant only if baseline CK normal, *p* = 0.0149). No LDL or CK change; 1 withdrawal for Cr > 1.5× ULN. | Uncontrolled, unblinded, tiny sample; expectancy bias possible. |
| **Taylor et al., 2018** (PMID 29945780) | Double-blind RCT pilot (n = 19); atorvastatin 80 mg + creatine 10 g/d vs placebo × 4 wk + eccentric exercise | **No benefit** on relative peak CK (*p* = 0.46), absolute CK (*p* = 0.71), soreness (*p* = 0.27), or pain (*p* ≥ 0.35). | Healthy volunteers; atorvastatin rather than rosuvastatin; small n. |
| **Balestrino & Adriano, 2018** (PMID 30150340) | Case report (66yo woman intolerant to atorvastatin 40 mg & simvastatin 5 mg) | Tolerated simvastatin + creatine for 2 mo without pain (CK 72 U/L). | N = 1; no causal inference. |
| **Tsiaras et al., 2026** (PMID 42035842) | Meta-analysis (19 RCTs + 1 crossover) | Serum Cr **+0.13 mg/dL** (95% CI 0.07–0.18); no significant change in urea (−0.60 mg/dL) or eGFR (−5.20 mL/min/1.73 m²). | Few trials > 1 yr or in CKD cohorts. |
| **Newman et al., 2019** (PMID 30580575) | AHA Scientific Statement | Serious myopathy/rhabdomyolysis < 0.1%; blinded RCT excess of non-CK muscle symptoms vs placebo < 1%. | Highlights subjective SAMS confounding without blinding. |

## Physician / Pharmacist Discussion Guidance

- All statin and supplement decisions belong with the **prescribing physician or pharmacist**; no personal dosing advice is provided.
- Disclose creatine intake before lipid, CK, and renal panels. For borderline isolated creatinine elevations, clinicians may consider **cystatin C** to differentiate metabolic turnover from true renal decline.
- Apply extra caution in pre-existing CKD, persistent proteinuria, or complex polypharmacy.
- Never self-treat unexplained muscle pain, weakness, or dark urine on a statin with OTC creatine—seek prompt medical evaluation to rule out true myopathy or rhabdomyolysis.

```json
{
  "id": "creatine_monohydrate_plus_rosuvastatin_statins",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Rosuvastatin / Statins",
  "interaction_type": "CAUTION",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Rosuvastatine / Statines",
  "name_en": "Creatine Monohydrate + Rosuvastatin / Statins",
  "subtitle_fr": "Aucune interaction pharmacocinétique démontrée ; vigilance sur la créatinine sérique, le suivi des CK et les myalgies non évaluées.",
  "subtitle_en": "No established pharmacokinetic interaction; monitor serum creatinine/eGFR interpretation, CK confounding, and unexplained muscle symptoms.",
  "verdict_fr": "Prudence légère (sécurité pharmacologique rassurante, vigilance biologique). Aucune interaction pharmacocinétique défavorable n'est documentée entre la créatine monohydrate et la rosuvastatine ou les autres statines, et la créatine ne majore pas le risque établi de rhabdomyolyse. Les données humaines suggérant un rôle protecteur contre les douleurs musculaires sous statines restent préliminaires, contradictoires (essai randomisé négatif sous atorvastatine) et insuffisantes pour recommander l'automédication. La principale réserve clinique concerne la confusion diagnostique : la créatine élève modestement la créatinine sérique (faux signal rénal possible) et ne doit jamais retarder l'évaluation médicale de symptômes musculaires.",
  "verdict_en": "Mild caution (reassuring pharmacokinetic profile, monitoring caveat). No adverse pharmacokinetic interaction is established between creatine monohydrate and rosuvastatin or other statins, and creatine is not known to trigger statin rhabdomyolysis. Human evidence suggesting creatine mitigates statin-associated muscle symptoms remains preliminary and mixed—including a negative randomized trial on atorvastatin—so self-treatment is unsupported. The main clinical caveat is diagnostic confounding: creatine modestly raises serum creatinine (potentially distorting eGFR-based renal monitoring relevant to rosuvastatin) and should never delay physician assessment of muscle pain, weakness, or suspected myopathy.",
  "mechanism_fr": "Aucune voie pharmacocinétique majeure partagée : la rosuvastatine est hydrophile, peu métabolisée par les cytochromes P450 (voie CYP2C9 mineure) et dépend surtout des transporteurs OATP1B1 et BCRP, tandis que la créatine n'a pas d'effet démontré d'inhibition ou d'induction sur ces enzymes ou transporteurs. Sur le plan pharmacodynamique, une hypothèse propose que les statines freinent la synthèse endogène de créatine (via la GAMT), réduisant la réserve énergétique mitochondriale musculaire ; la créatine préserve le pore de transition mitochondrial in vitro, mais son effet clinique reste incertain. Biologiquement, la créatine se convertit spontanément en créatinine, pouvant abaisser artificiellement le DFGe alors que la rosuvastatine impose un suivi rénal (protéinurie tubulaire, adaptation si ClCr < 30 mL/min/1,73 m²).",
  "mechanism_en": "No major shared pharmacokinetic pathway: rosuvastatin is hydrophilic, minimally metabolized by cytochrome P450 enzymes (minor CYP2C9), and cleared largely via OATP1B1 and BCRP transporters, whereas exogenous creatine has no demonstrated inhibitory or inductive effect on these enzymes or transporters. Pharmacodynamically, statins are hypothesized to impair endogenous creatine synthesis (via GAMT), reducing intramuscular ATP buffering; creatine prevents statin-induced mitochondrial permeability transition pore opening in vitro, though clinical relevance remains unproven. Analytically, creatine spontaneously converts to creatinine, which can falsely lower calculated eGFR—relevant for rosuvastatin, which carries renal dosing limits (CrCl < 30 mL/min/1.73 m²) and rare tubular proteinuria.",
  "clinical_evidence_fr": "Les preuves directes sont limitées et divergentes. Une étude ouverte sans placebo (Scarsi et al., 2024 ; 11 patients ayant terminé l'étude : 6 rosuvastatine, 4 atorvastatine, 1 simvastatine) a observé une baisse du score de myopathie de Shewmon et Craig (−5,2 pts à 4 mois, p = 0,0077) sans variation du LDL ni des CK ; une participante a arrêté pour créatinine > 1,5× LSN. Un cas clinique (2018) décrit une tolérance retrouvée à la simvastatine. À l'inverse, l'essai pilote randomisé en double aveugle (Taylor et al., 2018 ; n = 19, atorvastatine 80 mg + créatine 10 g/j vs placebo) n'a trouvé aucun bénéfice sur les CK (p = 0,46), les courbatures ou la douleur après exercice excentrique. Une méta-analyse de 19 ECR (Tsiaras et al., 2026) confirme une hausse de créatinine (+0,13 mg/dL) sans effet significatif sur l'urée ni le DFGe.",
  "clinical_evidence_en": "Direct human evidence is limited and mixed. A small open-label, single-arm study (Scarsi et al., 2024; 11 completers: 6 rosuvastatin, 4 atorvastatin, 1 simvastatin) reported lower Shewmon-Craig myopathy scores (−5.2 pts at 4 months, p = 0.0077) with unchanged LDL cholesterol and no reduction in serum CK; one participant withdrew for creatinine > 1.5× ULN. A single case report (2018) described restored simvastatin tolerance. Conversely, the only randomized placebo-controlled pilot trial (Taylor et al., 2018; n = 19, atorvastatin 80 mg + creatine 10 g/day vs placebo for 4 weeks) found no effect on post-exercise CK (p = 0.46), soreness, or pain scores. A meta-analysis of 19 RCTs (Tsiaras et al., 2026) confirms a modest creatinine rise (+0.13 mg/dL) without significant urea or eGFR changes.",
  "guidance_fr": "Discussion préalable avec le médecin prescripteur ou le pharmacien recommandée avant toute supplémentation chez une personne sous rosuvastatine ou autre statine (aucun conseil posologique personnel ici). Signaler systématiquement la prise de créatine avant les bilans sanguins : une légère hausse isolée de la créatinine sérique peut refléter un artefact métabolique et justifier un dosage de cystatine C pour éviter une modification inappropriée de la statine. Prudence renforcée en cas de maladie rénale chronique préexistante, de polymédication ou de protéinurie. Ne jamais utiliser la créatine en automédication pour masquer ou traiter des douleurs musculaires, une faiblesse ou des urines foncées : consulter rapidement un médecin afin d'écarter une myopathie vraie ou une rhabdomyolyse.",
  "guidance_en": "Discuss creatine supplementation with the prescribing physician or pharmacist before starting it alongside rosuvastatin or any statin (no personal dosing advice is provided here). Always disclose creatine use prior to routine blood tests: a mild, isolated serum creatinine increase may reflect metabolic turnover rather than renal injury, and clinicians may consider cystatin C to avoid misinterpreting eGFR or unnecessarily altering statin therapy. Extra caution applies in pre-existing chronic kidney disease, proteinuria, or polypharmacy. Never self-treat new or worsening muscle pain, weakness, or dark urine with over-the-counter creatine; seek prompt medical evaluation to rule out true statin myopathy or rhabdomyolysis.",
  "pmids": [
    "39685653",
    "29945780",
    "31533334",
    "30150340",
    "42035842",
    "36986197",
    "20104931",
    "30580575"
  ],
  "refs": [
    {
      "label": "Scarsi et al. 2024 - J Clin Med (Low-dose creatine, early statin myopathy)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39685653/"
    },
    {
      "label": "Taylor et al. 2018 - J Clin Lipidol (RCT atorvastatin + creatine)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29945780/"
    },
    {
      "label": "Tsiaras et al. 2026 - J Ren Nutr (19-RCT meta-analysis, creatinine/eGFR)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Balestrino & Adriano 2019 - Biomolecules (Creatine & statin myopathy)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31533334/"
    },
    {
      "label": "Kostapanos et al. 2010 - Am J Cardiovasc Drugs (Rosuvastatin DDIs & renal)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20104931/"
    },
    {
      "label": "FDA DailyMed - CRESTOR (rosuvastatin calcium) prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.label?labeltype=all&query=CRESTOR"
    }
  ]
}
```