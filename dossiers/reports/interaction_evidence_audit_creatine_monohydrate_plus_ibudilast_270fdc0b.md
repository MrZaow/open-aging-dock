<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_ibudilast | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Assessment — Creatine Monohydrate + Ibudilast (OTC×Rx)

- **Classification:** `NEUTRAL` (severity **1/4** — no established direct PK/PD interaction in humans)
- **Direct human combination evidence:** **None.** A targeted NCBI PubMed query (`creatine[Title/Abstract] AND ibudilast[Title/Abstract]`) returned only 3 indirect records; none tested oral creatine supplementation alongside ibudilast. In particular, Grodin et al. (2022, PMID 35754106; n = 52 alcohol use disorder trial) quantified endogenous brain `creatine + phosphocreatine` by proton MRS rather than administering supplemental creatine.

### Pharmacokinetic (PK) Evaluation

1. **Metabolism (CYP450 / Bioactivation):** Human and mouse liver microsome work identifies **CYP3A4** as the dominant enzyme driving NADPH-dependent metabolic activation of ibudilast to a reactive epoxide intermediate (GSH/NAC/Cys conjugates), proposed as a mechanistic basis for clinical AST/ALT elevations (Dong et al., 2025, PMID 40021515). Creatine monohydrate is not a recognized CYP3A4 substrate, inhibitor, or inducer; it undergoes non-enzymatic degradation to creatinine (Persky et al., 2003, PMID 12793840).
2. **Absorption & Distribution:** Creatine is actively absorbed via amino-acid-like intestinal transport and trapped in skeletal muscle by creatine transporters, displaying nonlinear saturation kinetics (PMID 12793840). Ibudilast exhibits ≥95% plasma protein binding, rapid/reversible CNS distribution, no auto-induction in humans (Sanftner et al., 2009, PMID 19925385), median Tmax 4–6 h, mean t1/2 ≈ 19 h, steady state within 2 days at 30 mg b.i.d., and a major 6,7-dihydrodiol metabolite at ~30% of parent plasma levels (Rolan et al., 2008, PMID 19032723). Competitive displacement or absorption chelation is not expected.
3. **Renal Biomarker Confounding:** Oral creatine modestly elevates serum creatinine without impairing true glomerular filtration. In a 2026 meta-analysis of 19 RCTs (plus one crossover study), Tsiaras et al. (PMID 42035842) reported serum creatinine MD = +0.13 mg/dL (95% CI: 0.07–0.18; n = 19), with no significant change in urea (MD = −0.60 mg/dL; 95% CI: −2.15 to 0.96; n = 12) or eGFR (MD = −5.20 mL/min/1.73 m²; 95% CI: −15.00 to 4.60; n = 8). Because ibudilast clinical protocols screen and monitor renal laboratories, undisclosed creatine use can create false-positive renal alarms.

### Pharmacodynamic (PD) & Clinical Safety Profile

- **Targets:** Ibudilast inhibits MIF and PDE3/4/10/11 (Babu et al., 2021, PMID 34016561; n = 35 ALS open-label study), modulating neuroinflammation; creatine buffers intracellular ATP/phosphocreatine pools. No human trial confirms additive neuroprotective synergy.
- **Gastrointestinal tolerability:** In SPRINT-MS (Fox et al., 2018, PMID 30157388; n = 255, ≤100 mg/day for 96 weeks), principal adverse events with ibudilast included GI symptoms, headache, and depression. In Rolan et al. (2008, PMID 19032723; n = 18), 2 participants discontinued at 30 mg b.i.d. due to vomiting. Co-use with creatine may non-specifically add GI discomfort.
- **Hepatic monitoring:** Ibudilast carries documented AST/ALT elevation risk (PMID 40021515); creatine has no established hepatotoxic interaction with ibudilast, though all supplements should be logged alongside LFT monitoring.
- **Other domains:** No human evidence indicates bleeding, serotonergic, or electrolyte-wasting synergy between these agents.

### Clinical Framing (Physician / Pharmacist Discussion Only)

Ibudilast is a prescription medication; no personal dosing instructions apply. Patients considering or already taking creatine monohydrate alongside ibudilast should review supplement use with their prescribing physician or pharmacist, disclose creatine before renal or hepatic blood panels (so clinicians can consider cystatin C or alternative GFR markers if serum creatinine is mildly elevated), and promptly report persistent GI symptoms or abnormal liver enzymes.

```json
{
  "id": "creatine_monohydrate_plus_ibudilast",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Ibudilast",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Ibudilast",
  "name_en": "Creatine Monohydrate + Ibudilast",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique établie ; vigilance analytique sur la créatininémie et la tolérance digestive",
  "subtitle_en": "No established pharmacokinetic or pharmacodynamic interaction; monitor serum creatinine interpretation and gastrointestinal tolerance",
  "verdict_fr": "Neutralité pharmacologique (sévérité 1/4) : aucune étude clinique chez l'humain ne documente d'interaction directe entre la créatine monohydrate et l'ibudilast (molécule de prescription). Leurs voies d'élimination et cibles principales diffèrent. Deux précautions pratiques justifient toutefois un échange médical : la créatine élève modestement la créatininémie sans refléter une atteinte rénale réelle, pouvant fausser le suivi biologique ou l'éligibilité clinique sous ibudilast, et les deux composés peuvent causer des troubles digestifs.",
  "verdict_en": "Pharmacologically neutral (severity 1/4): no human clinical study documents a direct interaction between creatine monohydrate and prescription ibudilast, and their primary clearance pathways and molecular targets are distinct. Two practical caveats nonetheless warrant physician discussion: oral creatine modestly raises serum creatinine independently of true kidney injury, which can confound renal lab interpretation or protocol thresholds under ibudilast, and both agents carry overlapping gastrointestinal side-effect potential.",
  "mechanism_fr": "La créatine monohydrate est absorbée activement dans l'intestin, distribuée dans le muscle squelettique via des transporteurs dédiés, puis dégradée de façon non enzymatique en créatinine éliminée par le rein. Elle n'est pas décrite comme modulateur du CYP3A4. L'ibudilast (inhibiteur MIF et PDE3/4/10/11) présente une liaison protéique ≥ 95 %, une demi-vie moyenne de 19 h, un métabolite majeur (6,7-dihydrodiol, ~30 % de la molécule mère) et une bioactivation hépatique dominée par le CYP3A4 vers un intermédiaire époxyde impliqué dans les élévations d'ASAT/ALAT rapportées. Aucun chevauchement métabolique CYP ni liaison protéique compétitive n'est attendu. Sur le plan pharmacodynamique, seule une addition non spécifique de nausées ou vomissements est plausible, sans synergie démontrée.",
  "mechanism_en": "Creatine monohydrate undergoes active intestinal absorption, transporter-mediated skeletal muscle trapping, and non-enzymatic conversion to creatinine cleared renally; it is not recognized as a CYP3A4 modulator. Ibudilast (an MIF and PDE3/4/10/11 inhibitor) displays ≥95% plasma protein binding, a 19 h mean half-life, a primary 6,7-dihydrodiol metabolite (~30% of parent plasma levels), and CYP3A4-dominated hepatic bioactivation to a reactive epoxide intermediate mechanistically linked to reported AST/ALT elevations. No shared CYP metabolic pathway or competitive protein-binding displacement is expected. Pharmacodynamically, only non-specific additive GI upset (nausea or vomiting) is plausible, with no proven clinical synergy.",
  "clinical_evidence_fr": "Aucun essai clinique ni cas publié n'évalue l'association orale de créatine monohydrate et d'ibudilast chez l'humain. Les rares occurrences communes sur PubMed correspondent à la mesure spectroscopique (SRM) du pic cérébral endogène créatine + phosphocréatine lors d'essais de l'ibudilast (ex. trouble de l'usage de l'alcool, n = 52), et non à une supplémentation. Indirectement, les essais cliniques de l'ibudilast (phase 2 SPRINT-MS, n = 255 ; essai ouvert SLA, n = 35 ; phase 1 chez 18 volontaires sains) confirment surtout des effets digestifs (nausées, vomissements ayant entraîné 2 arrêts à 30 mg × 2/j). Concernant la créatine, une méta-analyse de 19 ECR (Tsiaras 2026) montre une hausse de la créatininémie (+0,13 mg/dL ; IC 95 % : 0,07–0,18) sans modification significative de l'urée ni du DFGe.",
  "clinical_evidence_en": "No clinical trial or published case report evaluates oral creatine monohydrate combined with ibudilast in humans. The few co-matching PubMed records measure endogenous brain creatine + phosphocreatine by magnetic resonance spectroscopy in ibudilast trials (e.g., alcohol use disorder RCT, n = 52), not oral supplementation. Indirectly, ibudilast trials (Phase 2 SPRINT-MS, n = 255; open-label ALS safety study, n = 35; Phase 1 healthy-volunteer PK study, n = 18) highlight gastrointestinal adverse events (nausea, with 2 vomiting discontinuations at 30 mg b.i.d.). For creatine, a 2026 meta-analysis of 19 RCTs (Tsiaras et al.) found higher serum creatinine (MD +0.13 mg/dL; 95% CI 0.07–0.18) without significant changes in blood urea or eGFR.",
  "guidance_fr": "L'ibudilast étant un médicament de prescription, toute association avec de la créatine monohydrate doit être discutée exclusivement avec le médecin prescripteur ou le pharmacien (aucune recommandation posologique individuelle). Signalez systématiquement toute supplémentation avant un bilan rénal ou hépatique : si la créatininémie augmente sous créatine, le clinicien pourra évaluer la fonction rénale via d'autres marqueurs (ex. cystatine C) afin d'éviter une fausse alerte d'insuffisance rénale ou un arrêt injustifié du traitement. En cas de nausées, vomissements ou inconfort digestif persistants, ou d'élévation des transaminases (ASAT/ALAT) sous ibudilast, informez rapidement l'équipe soignante.",
  "guidance_en": "Because ibudilast is a prescription medication, combining it with creatine monohydrate should be discussed strictly with the prescribing physician or pharmacist (no personal dosing advice is provided). Always disclose supplement use before renal or hepatic lab monitoring: if serum creatinine rises during creatine use, clinicians may assess kidney function with alternative markers (e.g., cystatin C) to avoid misinterpreting a benign creatinine bump as kidney injury or unnecessarily altering therapy. Promptly report persistent nausea, vomiting, GI discomfort, or any hepatic transaminase (AST/ALT) abnormalities during ibudilast treatment to the care team.",
  "pmids": [
    "19032723",
    "19925385",
    "40021515",
    "30157388",
    "34016561",
    "35754106",
    "12793840",
    "42035842"
  ],
  "refs": [
    {
      "label": "Rolan et al. (2008) — Ibudilast PK & safety, Br J Clin Pharmacol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19032723/"
    },
    {
      "label": "Dong et al. (2025) — CYP3A4 bioactivation of ibudilast, Arch Toxicol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40021515/"
    },
    {
      "label": "Fox et al. (2018) — SPRINT-MS ibudilast Phase 2, N Engl J Med",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30157388/"
    },
    {
      "label": "Babu et al. (2021) — Ibudilast ALS safety/PD trial, Neuroimage Clin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34016561/"
    },
    {
      "label": "Persky et al. (2003) — Creatine pharmacokinetics, Clin Pharmacokinet",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12793840/"
    },
    {
      "label": "Tsiaras et al. (2026) — Creatine & kidney function meta-analysis, J Ren Nutr",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    }
  ]
}
```