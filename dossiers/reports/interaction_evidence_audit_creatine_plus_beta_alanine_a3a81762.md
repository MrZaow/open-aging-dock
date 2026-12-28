<!-- task_key=interaction_evidence_audit:creatine_plus_beta_alanine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Creatine + Beta-Alanine

**Verdict:** `NEUTRAL` | **Severity:** `1 / 4` (mild/benign) | **Class:** OTC x OTC

### 1. Pharmacokinetic Profile
No clinically established CYP450, UGT, or P-gp interaction exists between creatine and beta-alanine. At the intestinal absorption level, Peral et al. (2002, *J Physiol*, PMID 12433955) showed that Na+/Cl−-dependent CRT (`SLC6A8`, Km = 29 µM) mediated creatine uptake is **not inhibited by beta-alanine**, GABA, taurine, choline, glycine, or betaine, reflecting high substrate specificity. Beta-alanine uses distinct carriers such as `TauT/SLC6A6`, `GAT2/SLC6A13`, and `GAT3/SLC6A11` (Tachikawa et al., 2018, PMID 29175673), avoiding direct transporter competition.

### 2. Pharmacodynamic Rationale vs. Human Clinical Evidence
Mechanistically, the pair acts on distinct energy pathways: creatine expands intramuscular phosphocreatine to accelerate ATP resynthesis during brief explosive bouts, whereas beta-alanine raises intramuscular carnosine to buffer H+ ions during intense glycolytic exercise (1–4 min).

Despite this complementarity, pooled RCTs do **not** confirm consistent supra-additive synergy:
- **Bai et al. (2026, *J Int Soc Sports Nutr*, PMID 42384726)** — PRISMA network meta-analysis of **52 RCTs** (PEDro ≥ 6, ≥ 2 weeks, healthy adult athletes): creatine alone significantly improved sprint (SMD −0.64, p = 0.04), jump (SMD 0.33, p = 0.002), repeated-sprint ability (SMD −0.78, p = 0.01), and upper-body muscular endurance (SMD 0.43, p = 0.01; P-scores ≥ 0.90). Beta-alanine effects were non-significant or context-specific, and **combined Cr + BA showed no synergistic benefit beyond creatine monotherapy**.
- **Ashtary-Larky et al. (2025, *Nutrients*, PMID 40647180)** — systematic review of **7 direct RCTs** (n = 263; 231 M, 32 F; ≥ 4 weeks): co-supplementation enhanced anaerobic power and repeated-bout performance in some studies, but yielded **no greater benefit on maximal strength, aerobic capacity (VO2max, lactate threshold, TTE), or consistent body composition**.
- **Key RCT heterogeneity**: Hoffman et al. (2006, n = 33 men, 10 weeks, PMID 17136944) observed greater lean mass gain and body-fat reduction with Cr+BA versus Cr or placebo (p < 0.05), though maximal strength gains matched Cr alone. Kresta et al. (2014, n = 32 active women, 28 days, PMID 25505854) found no consistent additive benefit overall despite a significant time × group × Wingate interaction for repeated-sprint peak power/kg (p = 0.02) and fatigue rate (p = 0.04). Stout et al. (2006, n = 51 untrained men, PMID 17194255) likewise reported no additive effect over beta-alanine alone on neuromuscular fatigue threshold.
- **Endurance context**: Ribeiro et al. (2026, *Transl Sports Med*, PMID 42959925) note inconsistent aerobic marker gains, limiting utility to repeated high-intensity surges.

### 3. Safety, Tolerability & Lab Artefacts
- **Tolerability**: ISSN position stands support safety in healthy adults at studied ranges — creatine studied up to 30 g/day for 5 years (Kreider et al., 2017, PMID 28615996) and beta-alanine 4–6 g/day for ≥ 4 weeks (only established side effect is benign paresthesia, attenuated by divided 1.6 g doses or sustained-release formulations; Trexler et al., 2015, PMID 26175657).
- **Renal biomarker artefact**: de Souza Almeida et al. (2026, *Int Urol Nephrol*, 26 RCTs, n = 1,036, PMID 42507286) showed creatine raises serum creatinine (MD +0.14 mg/dL, p = 0.002) and lowers creatinine-based GFR (MD −10.75 mL/min, p = 0.002), while Cr-EDTA GFR (p = 0.06), urea, albuminuria, and proteinuria showed no significant change — reflecting altered creatinine metabolism rather than kidney injury.
- **Confounded case report**: A 2026 report (PMID 41952948) described exertional rhabdomyolysis after >4 h resistance training with creatine, beta-alanine, citrulline malate, phosphatidic acid, and beta-ecdysterone (CK > 120,000 U/L, preserved eGFR 108 mL/min/1.73 m²); causality cannot be assigned to Cr+BA.

### 4. Practical Guidance
Safe to co-administer without mandatory spacing in healthy adults. Prioritize creatine for strength/power; add beta-alanine optionally for repeated 1–4 min glycolytic efforts. Discuss with a physician or pharmacist before use in chronic kidney disease, with prescription drugs, or before renal lab monitoring (informational only; not personal dosing advice).

```json
{
  "id": "creatine_plus_beta_alanine",
  "pair_a": "Creatine",
  "pair_b": "Beta-Alanine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine + Bêta-alanine",
  "name_en": "Creatine + Beta-Alanine",
  "subtitle_fr": "Co-administration sûre sans conflit pharmacocinétique ; mécanismes complémentaires mais synergie globale non démontrée par rapport à la créatine seule.",
  "subtitle_en": "Safe co-administration with no pharmacokinetic conflict; complementary mechanisms but no consistent supra-additive synergy over creatine alone.",
  "verdict_fr": "NEUTRE (sévérité 1/4, tolérance favorable). Aucune interaction pharmacocinétique ni toxicité additive documentée chez l'adulte sain. Bien que leurs mécanismes soient complémentaires, la méta-analyse en réseau 2026 (52 ECR, PMID 42384726) ne retrouve aucun avantage synergique de l'association créatine + bêta-alanine par rapport à la créatine seule. Une revue systématique de 2025 (7 ECR directs, n = 263, PMID 40647180) suggère toutefois des gains ciblés sur la puissance anaérobie et les efforts répétés à haute intensité, sans bénéfice additionnel sur la force maximale ni sur l'endurance aérobie.",
  "verdict_en": "NEUTRAL (severity 1/4, benign safety profile). No pharmacokinetic interaction or additive toxicity is documented in healthy adults. Despite complementary mechanisms, a 2026 network meta-analysis (52 RCTs, PMID 42384726) found no synergistic benefit of combined creatine plus beta-alanine over creatine monotherapy. A 2025 systematic review of 7 direct co-supplementation RCTs (n = 263, PMID 40647180) suggests context-specific gains in high-intensity anaerobic power and repeated-bout performance, but no added advantage for maximal strength or aerobic capacity.",
  "mechanism_fr": "Voies distinctes sans compétition majeure d'absorption ni de métabolisme. La créatine augmente la phosphocréatine intramusculaire (resynthèse rapide d'ATP lors d'efforts brefs et explosifs) et entre via le transporteur intestinal CRT (SLC6A8) Na+/Cl− dépendant. Les données fonctionnelles (Peral et al., 2002, PMID 12433955) montrent que la bêta-alanine n'inhibe pas l'absorption de la créatine par CRT, confirmant une forte spécificité de substrat. La bêta-alanine augmente la carnosine intramusculaire, tampon intracellulaire des ions H+ durant les efforts glycolytiques intenses (1 à 4 min), via des transporteurs distincts. Aucune interaction CYP450, UGT ou P-gp cliniquement établie.",
  "mechanism_en": "Distinct pathways with no major absorption or metabolic competition. Creatine expands intramuscular phosphocreatine to support rapid ATP resynthesis during brief explosive efforts and enters enterocytes via the Na+/Cl−-dependent transporter CRT (SLC6A8). Functional uptake data (Peral et al., 2002, PMID 12433955) confirm that beta-alanine does not inhibit CRT-mediated creatine uptake, reflecting high substrate specificity. Beta-alanine uses distinct transporters to elevate intramuscular carnosine, buffering intracellular H+ during intense glycolytic bouts (1–4 min). No clinically established CYP450, UGT, or P-gp interaction exists.",
  "clinical_evidence_fr": "Bai et al. (2026, 52 ECR, PEDro ≥ 6, PMID 42384726) montrent que la créatine seule améliore sprint (SMD −0,64), saut (SMD 0,33), sprints répétés (SMD −0,78) et endurance du haut du corps (SMD 0,43), sans synergie supplémentaire de l'association. Ashtary-Larky et al. (2025, 7 ECR directs, n = 263, ≥ 4 semaines, PMID 40647180) notent des gains ciblés en puissance anaérobie et efforts répétés, aucun bénéfice additionnel en force maximale ou VO2max et une composition corporelle équivoque : Hoffman et al. (2006, n = 33 hommes, PMID 17136944) rapportent plus de masse maigre, mais Kresta et al. (2014, n = 32 femmes, PMID 25505854) n'observent pas d'effet additif constant. La hausse de créatinine sérique sous créatine (+0,14 mg/dL, 26 ECR, PMID 42507286) reflète un artefact métabolique et non une néphrotoxicité (DFG au Cr-EDTA inchangé).",
  "clinical_evidence_en": "In Bai et al. (2026, network meta-analysis of 52 RCTs, PEDro ≥ 6, PMID 42384726), creatine alone improved sprint (SMD −0.64), jump (SMD 0.33), repeated-sprint ability (SMD −0.78), and upper-body muscular endurance (SMD 0.43), while combined creatine + beta-alanine showed no synergistic benefit. Ashtary-Larky et al. (2025, 7 direct RCTs, n = 263, ≥ 4 weeks, PMID 40647180) reported potential benefits for anaerobic power and repeated-bout performance, no added gain in maximal strength or VO2max, and equivocal body-composition results: Hoffman et al. (2006, n = 33 men, PMID 17136944) noted greater lean mass gains, whereas Kresta et al. (2014, n = 32 women, PMID 25505854) found no consistent additive effect. Creatine raises serum creatinine (+0.14 mg/dL across 26 RCTs, PMID 42507286) via altered metabolism rather than kidney injury (Cr-EDTA GFR unchanged).",
  "guidance_fr": "Aucun motif de contre-indication ni de séparation horaire stricte chez l'adulte sain ; l'association est bien tolérée dans les protocoles étudiés (créatine sûre jusqu'à 30 g/j sur 5 ans dans la position ISSN, PMID 28615996 ; bêta-alanine 4–6 g/j pendant ≥ 4 semaines en prises fractionnées de 1,6 g ou forme prolongée pour limiter les paresthésies bénignes, PMID 26175657). Privilégier la créatine si l'objectif est la force ou la puissance ; l'ajout de bêta-alanine reste optionnel pour des efforts glycolytiques répétés (1–4 min). Demander l'avis d'un médecin ou pharmacien avant toute prise en cas de maladie rénale chronique, de traitement sur ordonnance ou de bilan rénal (la créatine élève artificiellement la créatinine sérique sans lésion rénale démontrée). Contenu informatif uniquement, sans conseil posologique personnalisé.",
  "guidance_en": "No contraindication or mandatory spacing is needed in healthy adults; co-use is well tolerated across studied protocols (creatine studied up to 30 g/day for 5 years in healthy populations, PMID 28615996; beta-alanine 4–6 g/day for ≥ 4 weeks in divided 1.6 g doses or sustained-release forms to mitigate benign paresthesia, PMID 26175657). Prioritize creatine for strength/power goals; beta-alanine is optional and best reserved for repeated high-intensity glycolytic bouts (1–4 min). Consult a physician or pharmacist before starting if you have chronic kidney disease, take prescription drugs, or undergo renal testing (creatine elevates serum creatinine and lowers creatinine-based eGFR without kidney injury). Informational only; not individualized dosing advice.",
  "pmids": [
    "42384726",
    "40647180",
    "17136944",
    "25505854",
    "12433955",
    "26175657",
    "28615996",
    "42507286"
  ],
  "refs": [
    {
      "label": "Bai X et al. (2026) J Int Soc Sports Nutr — 52-RCT Network Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42384726/"
    },
    {
      "label": "Ashtary-Larky D et al. (2025) Nutrients — 7-RCT Systematic Review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40647180/"
    },
    {
      "label": "Hoffman J et al. (2006) Int J Sport Nutr Exerc Metab — 10-wk RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17136944/"
    },
    {
      "label": "Peral MJ et al. (2002) J Physiol — Intestinal CRT/SLC6A8 Specificity",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12433955/"
    },
    {
      "label": "Trexler ET et al. (2015) J Int Soc Sports Nutr — ISSN Beta-Alanine Stand",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26175657/"
    },
    {
      "label": "de Souza Almeida A et al. (2026) Int Urol Nephrol — Kidney Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
    }
  ]
}
```