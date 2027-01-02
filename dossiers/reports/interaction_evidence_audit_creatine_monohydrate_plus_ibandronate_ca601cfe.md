<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_ibandronate | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Creatine Monohydrate + Ibandronate

**Verdict: CAUTION (Severity 2/4)** — Physician/pharmacist discussion required before combining OTC creatine monohydrate with prescription ibandronate (oral or IV).

### 1. Direct Pair Evidence
No human clinical trials or RCTs directly evaluate co-administration of creatine monohydrate and ibandronate. The lone PubMed match for both terms (Dieterle et al., 2007) is a preclinical metabonomic toxicology study identifying urinary *N*-acetylfelinine as a biomarker of bisphosphonate farnesyl-pathway inhibition, not a human supplementation study. This audit therefore integrates regulatory labeling, pharmacokinetic data, renal monitoring evidence, and bone/muscle trial literature.

### 2. Pharmacokinetics & Oral Administration
- **Metabolism & Systemic DDI Risk (Low):** Ibandronate is not metabolized by CYP450 enzymes, shows limited protein binding, and has low systemic metabolic interaction potential (Barrett et al., 2004, PMID 15317823). No CYP, UGT, or P-gp interaction with creatine is documented.
- **Oral Absorption & GI Safety (60-Min Window):** Oral ibandronate bioavailability is ~**0.63%** and drops by up to **90%** with food (PMID 15317823). FDA (Boniva, NDA 021455) and EMA (Bonviva EPAR/SmPC) labels mandate morning administration after an overnight fast (≥ 6 h in EMA SmPC) with plain water only, staying upright, and delaying **all** other oral drugs, foods, drinks, and supplements for ≥ **60 minutes**. Taking creatine within this window—especially flavored blends containing acids, electrolytes, or minerals—risks blunting ibandronate absorption or irritating the esophagus. IV ibandronate bypasses GI absorption.

### 3. Renal Clearance & Creatinine Confounding
- **Ibandronate Renal Dependence:** About 40–50% of absorbed ibandronate binds to bone mineral; the remainder is excreted unchanged renally, with clearance (~60 mL/min in healthy postmenopausal women) linearly related to CrCl (PMID 15317823). In an open-label IV study (6 mg, *n* = 40), ibandronate clearance correlated strongly with CrCl (*r* = 0.858, *P* < 0.00001), and AUC rose ~60% for CrCl < 30 vs > 80 mL/min without acute tubular marker worsening at 72 h (Bergner et al., 2007, PMID 17615253). FDA and EMA labels advise **against** ibandronate when CrCl < 30 mL/min.
- **Creatine & Serum Creatinine Artifact:** Exogenous creatine breaks down non-enzymatically to creatinine. A 2025 systematic review and meta-analysis (21 studies SR; 12 studies pooled) found a small, statistically significant rise in serum creatinine (*p* = 0.03, driven by ≤ 1 week follow-up) without impaired GFR (Naeini et al., 2025, PMID 41199218). Cystatin C RCT data (~10 g/d × 3 months, *n* = 18; Gualano et al., 2008, PMID 18188581) and the ISSN position stand (Kreider et al., 2017, PMID 28615996) support renal safety in healthy adults. Still, in older osteoporotic patients on ibandronate, a benign creatinine rise can falsely depress calculated CrCl/eGFR near the 30 mL/min cutoff unless verified via a creatine-independent marker (e.g., cystatin C). Data in established CKD remain limited.

### 4. Musculoskeletal & Bone Evidence (No Proven Synergy)
Creatine plus exercise improves strength and body composition in older adults (Sharifian et al., 2025, 20 RCTs, *n* = 1,093: 1RM MD +2.12 kg, *P* = 0.001; fat % MD −0.55%, *P* = 0.026; PMID 41062952). However, RCT and meta-analytic data show **no significant areal BMD gain** at the femoral neck, total hip, lumbar spine, or whole body (Chilibeck et al., 2023, *n* = 237, PMID 37144634; Forbes et al., 2018, 5 RCTs, *n* = 193, PMID 29740583; Sharifian et al., 2025). Chilibeck et al. noted preserved femoral neck section modulus (*P* = 0.0011) and buckling ratio (*P* = 0.011), suggesting supportive mechanical effects with resistance training rather than direct pharmacological synergy with ibandronate.

### 5. Physician-Discussion Framing
Patients on ibandronate should consult their prescribing physician or pharmacist before using creatine, strictly keep the **60-minute fasting/upright window** for oral tablets, and disclose creatine prior to serum creatinine/eGFR testing (especially near CrCl 30 mL/min). Never adjust prescription dosing independently.

```json
{
  "id": "creatine_monohydrate_plus_ibandronate",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Ibandronate",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Ibandronate",
  "name_en": "Creatine Monohydrate + Ibandronate",
  "subtitle_fr": "Aucune interaction CYP connue, mais espacement oral strict de 60 min et biais possible de la créatininémie",
  "subtitle_en": "No CYP interaction known, but strict 60-min oral spacing and potential serum creatinine confounding",
  "verdict_fr": "Prudence pratique (sévérité 2/4) : aucun essai clinique humain n'a évalué directement l'association créatine monohydrate + ibandronate, et aucune interaction hépatique CYP450 ni contre-indication formelle n'est documentée. Deux précautions concrètes justifient néanmoins un avis médical ou pharmaceutique : respecter impérativement un intervalle d'au moins 60 minutes après l'ibandronate oral (biodisponibilité déjà très faible de ~0,63 %, réduite jusqu'à 90 % par les aliments ou autres prises) et signaler la supplémentation au prescripteur car la créatine peut élever la créatininémie sans altérer la filtration glomérulaire réelle, faussant l'estimation de la clairance rénale (seuil critique < 30 mL/min pour l'ibandronate).",
  "verdict_en": "Practical caution (severity 2/4): no human clinical trial has directly evaluated co-administration of creatine monohydrate and ibandronate, and no hepatic CYP450 interaction or strict contraindication is documented. Two clinically relevant precautions still warrant physician or pharmacist review: maintaining the mandatory 60-minute post-dose fasting window after oral ibandronate (very low ~0.63% bioavailability, cut up to 90% by food or non-water intake) and informing the prescriber because creatine can modestly raise serum creatinine without impairing true glomerular filtration, confounding renal clearance estimates around ibandronate's critical < 30 mL/min threshold.",
  "mechanism_fr": "L'ibandronate (bisphosphonate azoté) n'est ni métabolisé par les cytochromes P450 ni fortement lié aux protéines plasmatiques ; il est éliminé par captation osseuse (40–50 %) et excrétion rénale inchangée, linéairement corrélée à la clairance de la créatinine (ClCr ~60 mL/min). Sa biodisponibilité orale (~0,63 %) chute jusqu'à 90 % en présence d'aliments, de boissons autres que l'eau plate ou de suppléments (risque accru si la créatine est mélangée à une boisson minéralisée ou aromatisée, voire d'irritation œsophagienne). Parallèlement, la créatine exogène se dégrade de façon non enzymatique en créatinine : elle peut élever transitoirement la créatininémie et abaisser artificiellement le DFGe calculé, sans néphrotoxicité démontrée chez le sujet sain, mais compliquant le suivi rénal requis sous ibandronate.",
  "mechanism_en": "Ibandronate (a nitrogen-containing bisphosphonate) is neither metabolized by cytochrome P450 enzymes nor extensively plasma protein-bound; it clears via bone mineral sequestration (40–50%) and unchanged renal excretion, linearly correlated with creatinine clearance (renal CL ~60 mL/min). Its oral bioavailability (~0.63%) drops by up to 90% with food, beverages other than plain water, or oral supplements (further risk with flavored or mineral-enriched creatine blends, plus potential esophageal irritation). Separately, exogenous creatine spontaneously degrades non-enzymatically into creatinine, potentially causing benign serum creatinine elevation that falsely lowers calculated eGFR/CrCl without demonstrated nephrotoxicity in healthy kidneys, yet confounding renal monitoring required during ibandronate therapy.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé humain n'a testé directement la créatine monohydrate avec l'ibandronate (une étude métabonomique toxicologique de 2007 mentionne seulement des métabolites endogènes). Sur le versant pharmacocinétique, Barrett et al. (2004, PMID 15317823) confirment l'absence de métabolisme hépatique, la biodisponibilité orale de 0,63 % et la linéarité entre clairance de l'ibandronate et ClCr ; Bergner et al. (2007, PMID 17615253, n=40 IV 6 mg) observent r=0,858 (P<0,00001) et ASC +60 % (ClCr < 30 vs > 80 mL/min). Pour la créatine, la méta-analyse de Naeini et al. (2025, PMID 41199218) note une hausse légère de créatininémie (p=0,03) sans baisse du DFG, et Gualano et al. (2008, PMID 18188581) montrent une cystatine C stable. En santé osseuse, aucun gain de DMO n'est prouvé (Chilibeck 2023, n=237 ; Forbes 2018 ; Sharifian 2025, n=1093), malgré un maintien géométrique fémoral et +2,12 kg au 1RM.",
  "clinical_evidence_en": "No human randomized controlled trial has directly tested creatine monohydrate alongside ibandronate (a 2007 metabonomic toxicology report only referenced endogenous metabolites). Pharmacokinetically, Barrett et al. (2004, PMID 15317823) confirm absent hepatic metabolism, 0.63% oral bioavailability, and linear renal clearance with CrCl; Bergner et al. (2007, PMID 17615253, n=40 IV 6 mg) report r=0.858 (P<0.00001) and ~60% higher AUC when CrCl < 30 vs > 80 mL/min. For creatine, Naeini et al. (2025, PMID 41199218) found a modest serum creatinine increase (p=0.03) without GFR loss, and Gualano et al. (2008, PMID 18188581) showed preserved cystatin C. For bone health, no significant BMD gain is proven (Chilibeck 2023, n=237; Forbes 2018; Sharifian 2025, n=1093), despite preserved femoral neck geometry and +2.12 kg 1RM strength.",
  "guidance_fr": "À discuter exclusivement avec le médecin prescripteur ou le pharmacien avant d'associer une supplémentation en créatine à un traitement par ibandronate (oral ou intraveineux). Points clés à aborder en consultation : (1) pour la forme orale, respecter strictement la prise à jeun avec un grand verre d'eau plate et l'attente de 60 minutes (en position assise ou debout) avant tout autre produit oral, aliment, boisson aromatisée ou complément alimentaire ; (2) déclarer toute prise de créatine avant un bilan rénal (créatininémie/DFGe) afin d'envisager si besoin un marqueur indépendant de la créatine comme la cystatine C ; (3) en cas d'insuffisance rénale connue ou proche du seuil ClCr < 30 mL/min, réévaluer l'opportunité de la créatine avec l'équipe médicale. Aucun ajustement de dose personnel ne doit être entrepris sans avis médical.",
  "guidance_en": "Discuss strictly with the prescribing physician or pharmacist before combining creatine supplementation with oral or intravenous ibandronate therapy. Key points to review: (1) for oral ibandronate, strictly maintain overnight fasting administration with plain water only and the 60-minute upright window before any other oral medication, food, flavored beverage, or dietary supplement; (2) disclose creatine intake before renal lab panels (serum creatinine/eGFR) so the clinician can account for potential pseudo-elevation or consider a creatine-independent marker such as cystatin C; (3) if chronic kidney disease is present or CrCl approaches the < 30 mL/min cutoff, review whether creatine is appropriate with the care team. Do not make personal dosing adjustments without medical supervision.",
  "pmids": [
    "15317823",
    "17615253",
    "41199218",
    "18188581",
    "28615996",
    "37144634",
    "29740583",
    "41062952"
  ],
  "refs": [
    {
      "label": "FDA Boniva (ibandronate sodium) Prescribing Information (NDA 021455)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2016/021455s021lbl.pdf"
    },
    {
      "label": "EMA Bonviva (ibandronic acid) EPAR & Product Information (SmPC)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/bonviva"
    },
    {
      "label": "Barrett et al. (2004) — Ibandronate Pharmacokinetics (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15317823/"
    },
    {
      "label": "Bergner et al. (2007) — Ibandronate Renal Safety & PK (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17615253/"
    },
    {
      "label": "Naeini et al. (2025) — Creatine & Kidney Function Meta-Analysis (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
    },
    {
      "label": "Chilibeck et al. (2023) — 2-yr Creatine Postmenopausal Bone RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37144634/"
    }
  ]
}
```