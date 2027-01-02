<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_doxycycline_sub_antimicrobial_anti_inf | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Classification: NEUTRAL (Severity 1/4)

#### 1. Direct Evidence Gap & Nomenclature Check
Targeted NCBI PubMed searches returned **zero human studies** evaluating oral **creatine monohydrate** combined with **doxycycline** (`"creatine supplementation" AND doxycycline`: 0 hits; `"creatine monohydrate" AND doxycycline`: 0 hits). Broader PubMed queries matching `creatine AND doxycycline` return records driven by **creatine kinase (CK)** measured as a biomarker of rhabdomyolysis or myopathy during infections rather than exogenous creatine supplementation. Likewise, literature pairing creatine with the abbreviation **DOX** often concerns *doxorubicin* (anthracycline chemotherapy), not doxycycline. No clinical synergy or adverse interaction has been established between the two agents.

#### 2. Pharmacokinetic Assessment
- **Absorption & Chelation:** Tetracyclines strongly chelate polyvalent metal cations (Ca2+, Mg2+, Fe2+, Al3+, Zn2+); Meyer et al. (1989, PMID 2767766) demonstrated that 300 mL of fresh milk reduced doxycycline peak plasma concentration by **24%** and absorption by **9–53% (mean 30%)**. Pure **creatine monohydrate** is an uncharged/zwitterionic organic molecule devoid of divalent cations, so it is not expected to chelate doxycycline. *Formulation caveat:* mineral-chelated creatine products (e.g., creatine magnesium chelate) or mixing creatine powder into milk/dairy could impair doxycycline absorption if taken together.
- **Metabolism & Transporters (CYP450 / P-gp / UGT):** Creatine is actively absorbed in the gastrointestinal tract, distributed via tissue creatine transporters (muscle trapping), and degraded non-enzymatically to creatinine for renal clearance (Persky et al., 2003, PMID 12793840). It bypasses CYP450 oxidation and major xenobiotic efflux pumps such as P-gp, indicating minimal metabolic drug-interaction potential.
- **Elimination & Renal Function:** Unlike older renally cleared tetracyclines, doxycycline displays prolonged half-life enabling once-daily dosing and **does not accumulate in renal insufficiency**, with minimal removal by hemodialysis (Cunha et al., 1982, PMID 7048645).

#### 3. Pharmacodynamic & Safety Considerations
- **Sub-antimicrobial Profile:** Sub-antimicrobial doxycycline (40 mg modified-release once daily for rosacea or 20 mg twice daily for periodontitis) inhibits matrix metalloproteinases (MMPs), reactive oxygen species, cathelicidin, and nitric oxide without significant antibacterial pressure (Wollina, 2015, PMID 26564206; Preshaw et al., 2004, PMID 15312090). In a 16-week RCT (n = 662), modified-release doxycycline 40 mg showed drug-related adverse events comparable to placebo and markedly lower than 100 mg (Moore et al., 2015, PMID 26091383).
- **Serum Creatinine Lab Confounding:** Meta-analysis of 19 RCTs plus 1 crossover trial (Tsiaras et al., 2026, PMID 42035842) confirms creatine supplementation modestly elevates serum creatinine (**MD +0.13 mg/dL, 95% CI 0.07–0.18; n = 19**) without altering urea (**MD -0.60 mg/dL, 95% CI -2.15–0.96; n = 12**) or eGFR (**MD -5.20 mL/min/1.73 m², 95% CI -15.00–4.60; n = 8**), aligning with expert reviews supporting tolerability at 3–5 g/day in healthy individuals (Antonio et al., 2021, PMID 33557850). Because creatinine is a spontaneous breakdown product of creatine, clinicians monitoring labs during long-term Rx therapy should be informed to avoid misinterpreting a benign elevation as drug-induced renal impairment.
- **GI / Esophageal Comfort:** Doxycycline carries class warnings for pill esophagitis and gastrointestinal upset (though attenuated at 40 mg MR). Adequate water intake helps mitigate mild gastric discomfort from either agent.

#### 4. Clinical Framing (Rx Safety)
Because doxycycline is a prescription medication, decisions regarding starting, stopping, or spacing creatine monohydrate—and whether pure creatine monohydrate or cystatin C monitoring is appropriate—belong strictly in a **physician or pharmacist discussion**. Never modify prescribed doxycycline dosing independently.

```json
{
  "id": "creatine_monohydrate_plus_doxycycline_sub_antimicrobial_anti_inf",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Doxycycline (sub-antimicrobial / anti-inflammatory use)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Doxycycline sub-antimicrobienne",
  "name_en": "Creatine Monohydrate + Sub-antimicrobial Doxycycline",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe connue ; vigilance sur la créatinine sérique et les mélanges minéraux ou lactés.",
  "subtitle_en": "No known direct pharmacokinetic interaction; watch serum creatinine lab confounding and dairy or mineral-salt blends.",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe, ni synergie clinique humaine, n'est documentée entre la créatine monohydrate pure et la doxycycline à dose sub-antimicrobienne (ex. 40 mg lib. modifiée/jour ou 20 mg 2×/jour). La créatine pure ne contient pas de cations divalents susceptibles de chélater les tétracyclines et ne partage pas de voie CYP450 ou P-gp pertinente. Cette association est classée neutre (sévérité 1/4), mais la doxycycline étant un médicament sur ordonnance, tout ajout doit être validé avec le médecin ou le pharmacien (hydratation, forme pure, interprétation de la créatinine).",
  "verdict_en": "No direct pharmacokinetic or pharmacodynamic interaction, and no established human clinical synergy, is documented between pure creatine monohydrate and sub-antimicrobial doxycycline (e.g., 40 mg MR daily or 20 mg BID). Pure creatine lacks polyvalent metal cations that chelate tetracyclines and shows no clinically relevant CYP450 or P-gp overlap. This pair is classified as neutral (severity 1/4). Because doxycycline is a prescription drug, confirm compatibility with the prescribing physician or pharmacist, especially regarding product purity, hydration, and routine creatinine lab interpretation.",
  "mechanism_fr": "La créatine monohydrate est un composé zwitterionique absorbé activement au niveau intestinal, capté par les tissus (muscle) via ses transporteurs dédiés, puis dégradé de façon non enzymatique en créatinine éliminée par le rein (Persky et al., 2003). Elle ne dépend pas du système CYP450 ni des pompes d'efflux comme la P-gp, et ne possède pas de cations divalents (Ca2+, Mg2+, Fe2+) responsables de la chélation des tétracyclines. À l'inverse, la doxycycline à dose sub-antimicrobienne agit en inhibant les métalloprotéinases matricielles (MMP), les ROS et certaines cytokines (rosacée, parodontite), sans pression antibactérienne notable (Wollina, 2015 ; Preshaw et al., 2004). Son élimination ne s'accumule pas en cas d'insuffisance rénale (Cunha et al., 1982). Attention toutefois aux véhicules lactés : le lait réduit l'absorption de la doxycycline d'environ 30 % en moyenne (Meyer et al., 1989).",
  "mechanism_en": "Creatine monohydrate is a zwitterionic organic compound actively absorbed in the gut, taken up into skeletal muscle via dedicated creatine transporters, and non-enzymatically converted to creatinine for renal excretion (Persky et al., 2003). It does not rely on CYP450 metabolism or P-gp efflux and contains no polyvalent cations (Ca2+, Mg2+, Fe2+) that chelate tetracyclines. Sub-antimicrobial doxycycline acts via host-modulatory inhibition of matrix metalloproteinases (MMPs), reactive oxygen species, and inflammatory mediators (rosacea, periodontitis) without meaningful antimicrobial pressure (Wollina, 2015; Preshaw et al., 2004), and it does not accumulate in renal insufficiency (Cunha et al., 1982). However, dairy co-ingestion impairs absorption: milk reduced doxycycline bioavailability by a mean of 30% and Cmax by 24% (Meyer et al., 1989).",
  "clinical_evidence_fr": "Aucun essai clinique humain, aucune étude pharmacocinétique ni aucun cas publié n'évalue directement la supplémentation en créatine monohydrate associée à la doxycycline (0 résultat PubMed pour « creatine supplementation » ou « creatine monohydrate » + « doxycycline » ; les occurrences générales concernent la créatine kinase comme marqueur musculaire). Indirectement, les méta-analyses montrent une tolérance rénale rassurante aux doses usuelles (3–5 g/jour) mais une hausse modeste de la créatinine sérique (+0,13 mg/dL, IC 95 % 0,07–0,18 ; 19 ECR, +1 étude croisée) sans variation significative de l'urée ni du DFGe (Tsiaras et al., 2026 ; Antonio et al., 2021). Pour la doxycycline 40 mg (lib. modifiée), un ECR (n = 662, 16 semaines) rapporte un profil d'effets indésirables proche du placebo et nettement inférieur à 100 mg (Moore et al., 2015).",
  "clinical_evidence_en": "No human clinical trials, pharmacokinetic interaction studies, or case reports directly evaluate oral creatine monohydrate combined with doxycycline (0 PubMed hits for 'creatine supplementation' or 'creatine monohydrate' with 'doxycycline'; broader hits reflect creatine kinase as a muscle-injury biomarker rather than supplementation). Indirectly, systematic evidence supports renal safety at typical intakes (3–5 g/day) while showing a small serum creatinine rise (+0.13 mg/dL, 95% CI 0.07–0.18; n = 19 RCTs) without significant changes in urea or eGFR (Tsiaras et al., 2026; Antonio et al., 2021). For modified-release doxycycline 40 mg, a 16-week RCT (n = 662) found drug-related adverse events similar to placebo and markedly lower than 100 mg (Moore et al., 2015).",
  "guidance_fr": "Discussion préalable recommandée avec le médecin prescripteur ou le pharmacien pour tout traitement par doxycycline. En pratique, ne modifier aucune posologie prescrite et signaler la prise de créatine avant toute prise de sang afin d'éviter une mauvaise interprétation d'une créatinine sérique légèrement augmentée (envisager la cystatine C si un suivi rénal précis est requis). Privilégier une créatine monohydrate pure dissoute dans de l'eau, et éviter de la mélanger au lait ou à des formules tamponnées/chélatées riches en magnésium, calcium ou fer près de la prise de doxycycline. Boire suffisamment d'eau et rester debout après la gélule de doxycycline afin de limiter l'irritation œsophagienne ou digestive. Arrêter et consulter en cas de symptômes digestifs inhabituels, éruption ou trouble visuel.",
  "guidance_en": "Discuss creatine use with your prescribing physician or pharmacist before combining it with prescription doxycycline, and never adjust prescribed dosing on your own. Inform clinicians of creatine supplementation before routine blood work so a benign serum creatinine bump is not misread as declining kidney function (cystatin C may be discussed if closer renal assessment is needed). Ask your pharmacist about choosing pure creatine monohydrate dissolved in water rather than mineral-chelated blends (Mg, Ca, Fe) or dairy shakes near your doxycycline window. Adequate water intake and upright posture when taking doxycycline help minimize esophageal or gastric irritation. Seek medical advice for persistent GI symptoms, photosensitivity rashes, or headaches/visual changes.",
  "pmids": [
    "12793840",
    "42035842",
    "33557850",
    "26564206",
    "26091383",
    "15312090",
    "7048645",
    "2767766"
  ],
  "refs": [
    {
      "label": "Persky et al. (2003) - Pharmacokinetics of the dietary supplement creatine (Clin Pharmacokinet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12793840/"
    },
    {
      "label": "Tsiaras et al. (2026) - Creatine Supplementation and Kidney Function RCT Meta-Analysis (J Ren Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Antonio et al. (2021) - Common questions and misconceptions about creatine (J Int Soc Sports Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33557850/"
    },
    {
      "label": "Wollina (2015) - Subantimicrobial-dose doxycycline monohydrate in dermatology (Wien Med Wochenschr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26564206/"
    },
    {
      "label": "Moore et al. (2015) - Subantimicrobial MR Doxycycline 40 mg vs 100 mg RCT (J Drugs Dermatol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26091383/"
    },
    {
      "label": "Meyer et al. (1989) - Influence of milk on the bioavailability of doxycycline (Infection)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2767766/"
    }
  ]
}
```