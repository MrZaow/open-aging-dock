<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_paricalcitol | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Clinical Verdict
**Classification:** `CAUTION` (Severity **2/4** — moderate caution / monitoring and diagnostic confounding).
No direct human randomized trials, cohort studies, or case reports evaluate the combination of **creatine monohydrate (OTC)** and **paricalcitol (Rx)** (`0` PubMed hits for the exact pair). No pharmacokinetic CYP3A4, CYP24, UGT1A4, or protein-binding interaction is expected. The rationale for `CAUTION` rather than `NEUTRAL` is twofold:
1. **Additive non-nephrotoxic serum creatinine elevation (diagnostic confounding):** both agents independently raise serum creatinine without necessarily reducing true glomerular filtration rate (GFR), risking falsely lowered creatinine-based eGFR (pseudo-AKI or apparent CKD progression).
2. **Vulnerable clinical population:** paricalcitol is prescribed for secondary hyperparathyroidism (SHPT) in **chronic kidney disease (CKD stages 3–5, including dialysis)**, where >1-year safety data for oral creatine outside exploratory hemodialysis studies remain limited.

### Pharmacokinetic Assessment
- **Paricalcitol (FDA/DailyMed SPL `1b27c026-2d60-47b4-2a9c-ded1818f21b5`):** Selective vitamin D receptor activator (VDRA), plasma protein binding **≥99.8%**, metabolized via mitochondrial **CYP24**, **CYP3A4**, and **UGT1A4**, with mainly hepatobiliary clearance (**~70%** feces, **18%** urine). Strong CYP3A4 inhibitors (e.g., ketoconazole) roughly **double** AUC0-∞ and prolong mean half-life to **17.0 h**.
- **Creatine Monohydrate:** Endogenous guanidino compound spontaneously converted to creatinine and cleared renally; not a recognized inhibitor/inducer of CYP3A4, CYP24, or UGT1A4 and unlikely to displace ≥99.8%-bound lipophilic VDRAs.
- **Conclusion:** Negligible direct pharmacokinetic drug–supplement interaction potential.

### Pharmacodynamic & Biomarker Evidence
- **Paricalcitol & Creatinine:** The Zemplar FDA label warns that paricalcitol may raise serum creatinine and decrease eGFR (Section 5.3). In **16 CKD patients** given oral paricalcitol (2 µg/day for 7 days), serum creatinine rose **+0.010 mg/dL/day** and 24-hour urine creatinine **+17.6 mg/day**, while **iothalamate clearance** and creatinine clearance were unchanged (Agarwal et al., *Kidney Int* 2011; PMID `21716260`). In the VITAL RCT (de Zeeuw et al., *Lancet* 2010; PMID `21055801`, n=281), 2 µg/day paricalcitol lowered UACR (−18% to −28% vs placebo) with hypercalcemia and adverse events similar to placebo.
- **Creatine & Creatinine:** A systematic review/meta-analysis of **19 RCTs** (plus 1 crossover study) showed creatine raised serum creatinine (**MD +0.13 mg/dL**, 95% CI 0.07–0.18; n=19) without significant differences in urea (**MD −0.60 mg/dL**, n=12) or eGFR (**MD −5.20 mL/min/1.73 m²**, 95% CI −15.00 to 4.60; n=8), while noting >1-year RCTs are still needed (Tsiaras et al., *J Ren Nutr* 2026; PMID `42035842`; narrative review: Longobardi et al., *Nutrients* 2023; PMID `36986197`).
- **CKD / Solitary Kidney / Hemodialysis Data:**
  - *Solitary kidney:* Short-term creatine (35 days) in a young man raised serum creatinine (1.03→1.27 mg/dL; estimated CrCl 88→71 mL/min/1.73 m²) while measured **⁵¹Cr-EDTA GFR** stayed unchanged (81.6→82.0 mL/min/1.73 m²) (Gualano et al., *Am J Kidney Dis* 2010; PMID `20060630`).
  - *Hemodialysis:* An exploratory 1-year double-blind RCT (oral creatine 5 g/day) improved fat-free mass (*p*=0.010) and skeletal muscle mass index (*p*=0.022), while increasing weight (*p*=0.018), total body water (35.4→36.1 L, *p*=0.008), and intracellular water (20.2→21.0 L, *p*=0.016) (Marini et al., *Nutrients* 2024; PMID `38474743`). A 6-week intradialytic pilot RCT (n=16, 0.5–2.0 mmol/L) reported no serious adverse events, with one dropout at 1.5 mmol/L for a potential side effect (Doorenbos et al., *PLoS One* 2026; PMID `42555603`).
- **Mineral Metabolism:** No evidence indicates creatine alters VDR signaling, iPTH suppression, or hypercalcemia risk.

### Clinical Monitoring (Physician/Pharmacist Discussion Only)
Because paricalcitol is a prescription CKD drug, **no personal dosing advice applies**. Discuss any creatine use with the **nephrologist, physician, or pharmacist** beforehand:
- Consider non-creatinine filtration markers (**cystatin C** or measured GFR) so dual pseudo-elevation of serum creatinine is not mistaken for true renal decline.
- Continue routine paricalcitol monitoring (calcium, phosphate, iPTH, and volume status in dialysis) and review concurrent CYP3A4-interacting medications.

```json
{
  "id": "creatine_monohydrate_plus_paricalcitol",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Paricalcitol",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Paricalcitol",
  "name_en": "Creatine Monohydrate + Paricalcitol",
  "subtitle_fr": "Aucune interaction CYP connue, mais double hausse artéfactuelle possible de la créatininémie en MRC",
  "subtitle_en": "No known CYP interaction, but additive non-nephrotoxic serum creatinine rise can confound eGFR in CKD",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune étude clinique humaine n'évalue directement l'association créatine monohydrate + paricalcitol et aucune interaction pharmacocinétique majeure n'est attendue. En revanche, les deux substances augmentent indépendamment la créatininémie sans altérer nécessairement le DFG réel, exposant au risque de fausse baisse du DFGe chez des patients suivis pour maladie rénale chronique. Toute association relève exclusivement d'une discussion avec le néphrologue ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). No human clinical studies directly assess creatine monohydrate combined with paricalcitol, and no major pharmacokinetic interaction is expected. However, both agents independently raise serum creatinine without necessarily reducing true GFR, creating a compounded risk of falsely lowered creatinine-based eGFR in patients managed for chronic kidney disease. Any use requires discussion with the prescribing nephrologist, physician, or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, le paricalcitol est fortement lié aux protéines plasmatiques (≥ 99,8 %), métabolisé par CYP24, CYP3A4 et UGT1A4 et éliminé surtout par voie hépatobiliaire (~70 % selles, ~18 % urines). La créatine n'est pas un inhibiteur ou inducteur connu de ces voies et est éliminée après conversion spontanée en créatinine. Sur le plan pharmacodynamique et biologique, le risque clé est diagnostique : le paricalcitol accroît la production endogène de créatinine (étiquetage FDA ; PMID 21716260), tandis que la créatine se convertit spontanément en créatinine (PMID 36986197), additionnant potentiellement deux hausses artéfactuelles de créatininémie.",
  "mechanism_en": "Pharmacokinetically, paricalcitol is extensively protein-bound (≥99.8%), metabolized via mitochondrial CYP24, CYP3A4, and UGT1A4, and mainly eliminated hepatobiliary (~70% feces, ~18% urine). Unlike strong CYP3A4 inhibitors (e.g., ketoconazole, which roughly doubles AUC), creatine monohydrate is not a recognized CYP/UGT modulator or displacer. The primary clinical hazard is additive biomarker confounding: paricalcitol raises endogenous creatinine generation (FDA label; PMID 21716260), while creatine spontaneously converts to creatinine (PMID 36986197), potentially compounding pseudo-elevations in serum creatinine and false drops in eGFR.",
  "clinical_evidence_fr": "Aucune étude humaine directe (0 résultat PubMed) ne porte sur la paire créatine + paricalcitol. Chez 16 patients MRC, le paricalcitol oral (2 µg/j, 7 jours) a relevé la créatininémie (+0,010 mg/dL/j) et la créatininurie (+17,6 mg/j) sans modifier les clairances à l'iothalamate ou à la créatinine (PMID 21716260). Une méta-analyse de 19 ECR (PMID 42035842) montre que la créatine élève la créatininémie (DM +0,13 mg/dL ; IC95 % 0,07–0,18) sans effet significatif sur l'urée ou le DFGe. Des essais en hémodialyse montrent un gain de masse maigre et d'eau intracellulaire sur 1 an (PMID 38474743) et une bonne tolérance intradialytique à 6 semaines (PMID 42555603), mais la sécurité > 1 an hors dialyse reste peu établie.",
  "clinical_evidence_en": "No direct human trials exist for creatine plus paricalcitol (0 PubMed hits). In 16 CKD patients, oral paricalcitol (2 µg/day for 7 days) increased serum creatinine (+0.010 mg/dL/day) and 24-hour urine creatinine (+17.6 mg/day) with unchanged iothalamate and creatinine clearances (PMID 21716260). A meta-analysis of 19 RCTs (PMID 42035842) found creatine increased serum creatinine (MD +0.13 mg/dL; 95% CI 0.07–0.18) without significant shifts in urea or eGFR. In hemodialysis, exploratory trials showed higher fat-free mass and intracellular water over 1 year (PMID 38474743) and 6-week intradialytic tolerability (PMID 42555603), yet >1-year safety in non-dialysis CKD remains limited.",
  "guidance_fr": "Ne jamais débuter, arrêter ni modifier une supplémentation en créatine ou un traitement par paricalcitol sans l'avis du néphrologue, du médecin prescripteur ou du pharmacien. Si la créatine est envisagée malgré une indication de paricalcitol (MRC stades 3 à 5 ou dialyse), discuter au préalable de l'interprétation du suivi biologique : privilégier la cystatine C ou une mesure directe du DFG plutôt que la seule créatininémie afin d'éviter une erreur diagnostique d'insuffisance rénale aiguë. Maintenir la surveillance habituelle prescrite (calcémie, phosphorémie, PTHi, équilibre hydrique en dialyse) et vérifier les autres médicaments modulant le CYP3A4.",
  "guidance_en": "Do not start, stop, or adjust creatine supplementation or paricalcitol without discussing it with your nephrologist, prescribing physician, or pharmacist. Because paricalcitol is prescribed for CKD stages 3–5 secondary hyperparathyroidism, any consideration of creatine should include a monitoring plan with the care team—specifically evaluating cystatin C or measured GFR rather than relying solely on serum creatinine/eGFR to avoid misinterpreting pseudo-elevation as worsening kidney function. Continue routine physician-directed monitoring (serum calcium, phosphate, iPTH, and fluid status in dialysis) and review concurrent CYP3A4-interacting medications.",
  "pmids": [
    "21716260",
    "21055801",
    "42035842",
    "36986197",
    "38474743",
    "42555603",
    "20060630"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — Zemplar (paricalcitol) capsules prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1b27c026-2d60-47b4-2a9c-ded1818f21b5"
    },
    {
      "label": "Agarwal et al., Kidney Int 2011 — Paricalcitol and serum creatinine (PMID 21716260)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21716260/"
    },
    {
      "label": "Tsiaras et al., J Ren Nutr 2026 — Creatine and kidney function meta-analysis (PMID 42035842)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Longobardi et al., Nutrients 2023 — Creatine and renal health review (PMID 36986197)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36986197/"
    },
    {
      "label": "Marini et al., Nutrients 2024 — 1-year creatine RCT in hemodialysis (PMID 38474743)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38474743/"
    },
    {
      "label": "Gualano et al., Am J Kidney Dis 2010 — Creatine in single kidney (PMID 20060630)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20060630/"
    }
  ]
}
```