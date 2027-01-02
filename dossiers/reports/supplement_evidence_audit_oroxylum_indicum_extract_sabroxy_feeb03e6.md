<!-- task_key=supplement_evidence_audit:oroxylum_indicum_extract_sabroxy | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: *Oroxylum indicum* Extract (Sabroxy)

**Verdict: TIER_3 — Preliminary / Limited Human Evidence (`category: brain`)**

### 1. Identity & Standardization
Sabroxy is a patented methanolic dried-bark extract of *Oroxylum indicum* (Sabinsa Corp.), standardized to **10% oroxylin A**, **15% baicalein**, and **6% chrysin** (PMID 34531736; PMC8438240). At 500 mg twice daily (1,000 mg/day), it delivers ~100 mg oroxylin A, 150 mg baicalein, and 60 mg chrysin daily.

### 2. Human Clinical Efficacy
- **Cognitive RCT (PMID 34531736; Lopresti et al., 2021, *Front Aging Neurosci*):** Single 12-week, double-blind, placebo-controlled trial in 82 adults aged 60–85 years (mean 66.07 active, 68.28 placebo) with self-reported memory complaints (73 completed; 9 withdrew). Sabroxy 500 mg BID improved episodic memory (immediate word recall), numeric working memory, and Location Learning Task rate vs placebo. **Null/limitations:** no between-group differences on **MoCA total**, **CASP-19**, **CFQ**, remaining tasks, or plasma BDNF (rose in both arms; n=70). Funded by Sabinsa (co-author M. Majeed is founder/chairman), involved in design approval and writing.
- **Systematic review (PMID 41154001; Nguyen et al., 2025, *Foods*):** PRISMA synthesis of 185 *O. indicum* studies (2010–2025) confirmed mostly preclinical evidence, citing few human trials, non-standardized extracts, sparse dose-response data, and missing long-term safety.
- **Unpublished trials:** ClinicalTrials.gov lists `NCT07189754` (completed Feb 2021, n=70, Sabroxy BID × 12 wk, MoCA/COMPASS) and `NCT07220694` (completed Jun 2026, n=140, Sabroxy 250 mg + BioPerine 5 mg QD × 8 wk, HOMA-IR). Neither posts results. No independent replication RCT or dedicated meta-analysis exists.

### 3. Oral Bioavailability & First-Pass Metabolism
- **Phase I human PK (PMID 40903694; Yang et al., 2026, *Clin Transl Oncol*, ChiCTR2100051434):** Isolated oroxylin A tablets (*Scutellaria baicalensis*-derived) in healthy Chinese volunteers: SAD 400–2,400 mg, MD 1,600–2,400 mg QD × 10 days, food-effect 1,600 mg (n=12). No DLTs, SAEs, or deaths; GI AEs rose with repeated dosing. `tmax` 0.17–5.0 h; `Cmax` slope 1.114; `AUC0-t` slope 0.7513; 10-day accumulation 1.51–1.73×. A **high-fat meal raised `Cmax` 1.6×** and metabolites significantly (p < 0.05) without shifting `tmax` or half-life. Doses exceed Sabroxy's oroxylin A (~100 mg/day) by 4–24×.
- **Preclinical PK & UGT clearance:** In rats (40–360 mg/kg PO), parent oroxylin A showed **<2% relative oral bioavailability** (PMID 31927013), rapidly forming 7-O-glucuronide and sulfate conjugates. Human liver/intestinal microsomes show glucuronidation mainly via **UGT1A9** (liver) and **UGT1A10** (intestine), plus UGT1A3/1A7–1A8 (PMID 20411407), matching low bioavailability across B-ring unsubstituted flavones (PMID 31374885).

### 4. Regulatory Limits, Hepatotoxicity & Interactions
- **EFSA / NIH:** No EFSA DRV/UL or NIH ODS RDA/UL exists for *O. indicum*, Sabroxy, or oroxylin A.
- **LiverTox & toxicology:** NCBI LiverTox (`NBK547852`) has **no standalone monograph** for *O. indicum*, Sabroxy, or oroxylin A. Standardized bark extract showed **NOAEL 400 mg/kg/day** across rodent subacute, subchronic, and reproductive studies with negative Ames/micronucleus tests (PMID 40394874). C57BL/6J mice fed 500 mg/kg/day Sabroxy for 4 weeks showed unchanged ALT, AST, ALP, bilirubin, proteins, and liver histology (PMID 34306298).
- **Clinical safety & DDI caveats:** Lopresti 2021 (PMID 34531736) relied on self-reported AEs (n=10 vs n=6 placebo: mild GI complaints, headaches; overall withdrawals included 3 GI, 1 headache) with no serum LFT panel. *O. indicum* shares major flavones with *Scutellaria baicalensis* (skullcap), linked to rare herb-induced liver injury reports (PMID 38495279). Oroxylin A inhibits human **CYP1A2 in vitro (`IC50` 579 nM)** (PMID 22228220), warranting caution with narrow-index CYP1A2 substrates (theophylline, clozapine, tizanidine) and piperine co-formulations (`BioPerine`).

### 5. Grading Rationale
`TIER_3` reflects a genuine yet unreplicated, sponsor-funded memory signal and reassuring phase I/rodent safety, offset by null MoCA/BDNF results, <2% preclinical parent bioavailability, CYP1A2/UGT1A interaction uncertainty, absent human LFT monitoring, and no EFSA/NIH upper limits.

```json
{
  "id": "oroxylum_indicum_extract_sabroxy",
  "tier": 3,
  "category": "brain",
  "name_fr": "Extrait d'Oroxylum indicum (Sabroxy)",
  "name_en": "Oroxylum indicum Extract (Sabroxy)",
  "subtitle_fr": "Flavones (oroxyline A, baïcaléine, chrysine) : signal cognitif préliminaire issu d'un seul ECR sponsorisé, biodisponibilité faible et aucune limite EFSA/NIH.",
  "subtitle_en": "Flavone-rich bark extract (oroxylin A, baicalein, chrysin): preliminary cognitive signal from one sponsor-funded RCT, low bioavailability, no EFSA/NIH upper limit.",
  "verdict_fr": "Niveau 3 (preuves humaines préliminaires et limitées). Un unique essai randomisé contrôlé par placebo de 12 semaines (82 adultes âgés de 60 à 85 ans, financé par Sabinsa) rapporte des améliorations modestes de la mémoire épisodique et de la mémoire de travail numérique, mais aucun effet significatif sur le score MoCA, le BDNF plasmatique ou les questionnaires subjectifs. Sans réplication indépendante, sans méta-analyse dédiée et avec une biodisponibilité orale très limitée, le rapport bénéfice/incertitude reste insuffisant pour une recommandation ferme.",
  "verdict_en": "Tier 3 (preliminary, limited human evidence). A single 12-week double-blind, placebo-controlled RCT (82 adults aged 60–85, funded by Sabinsa) showed modest gains on episodic memory recall, numeric working memory, and learning rate, but no significant between-group effect on MoCA total score, plasma BDNF, or self-reported questionnaires. Without independent replication, a dedicated meta-analysis, or formal long-term human liver safety panels, clinical certainty remains low and insufficient for routine anti-aging recommendation.",
  "profile_fr": "Extrait méthanolique standardisé d'écorce séchée d'Oroxylum indicum (arbre trompette indien, brevet Sabroxy®), calibré à 10 % d'oroxyline A, 15 % de baïcaléine et 6 % de chrysine. Positionné en vente libre pour le soutien cognitif et le vieillissement cérébral, il cible des voies neuroprotectrices et neurotrophiques (BDNF) documentées surtout in vitro et chez l'animal. La revue systématique PRISMA 2025 (185 études) confirme une littérature majoritairement préclinique, manquant de standardisations homogènes et de données dose-réponse humaines.",
  "profile_en": "Standardized methanolic extract of dried Oroxylum indicum bark (Indian trumpet tree, Sabroxy®), containing 10% oroxylin A, 15% baicalein, and 6% chrysin. Marketed OTC for cognitive aging and neuroprotection, its proposed mechanisms involve neurotrophic (BDNF), antioxidant, and anti-inflammatory pathways demonstrated mainly in vitro and in animal models. A 2025 PRISMA systematic review (185 studies) confirmed that the evidence base remains predominantly preclinical, lacking standardized preparations and robust human dose-response data.",
  "dose_form_fr": "Schéma étudié chez l'humain : 500 mg de Sabroxy® deux fois par jour (1 000 mg/jour, soit ~100 mg d'oroxyline A, 150 mg de baïcaléine et 60 mg de chrysine) pendant 12 semaines. Une étude de phase I sur l'oroxyline A isolée (400 à 2 400 mg) montre une hausse de la Cmax (×1,6) avec un repas riche en graisses, suggérant une prise au cours du repas. Aucune dose maximale tolérable (UL) ni apport de référence n'est fixé par l'EFSA ou le NIH. L'association au BioPerine® (pipérine, NCT07220694) n'a pas encore de résultats publiés.",
  "dose_form_en": "Human cognitive trial dose: 500 mg Sabroxy® twice daily (1,000 mg/day, delivering ~100 mg oroxylin A, 150 mg baicalein, and 60 mg chrysin) for 12 weeks. A phase I PK study of purified oroxylin A (400–2,400 mg) found a 1.6-fold Cmax increase with a high-fat meal, supporting administration after food. Neither EFSA nor NIH ODS defines an RDA, DRV, or Tolerable Upper Intake Level (UL). BioPerine® (piperine) co-formulations (NCT07220694) lack published human efficacy or safety results.",
  "safety_fr": "Tolérance acceptable à court terme sur 12 semaines (10 EI rapportés contre 6 sous placebo : troubles digestifs légers et céphalées ; 3 arrêts pour nausées/gêne digestive et 1 pour céphalée sur l'ensemble de l'étude), mais sans bilan hépatique biologique publié. L'oroxyline A inhibe le CYP1A2 in vitro (IC50 = 579 nM) : prudence avec les substrats à marge étroite (théophylline, clozapine, tizanidine). Par précaution (flavones partagées avec Scutellaria baicalensis et absence de bilan hépatique humain), éviter en cas de grossesse, allaitement ou hépatopathie.",
  "safety_en": "Short-term tolerability was acceptable over 12 weeks (10 self-reported AEs vs 6 placebo: mild digestive complaints and headaches; overall withdrawals included 3 GI and 1 headache), though no serum liver-function panel was reported. Oroxylin A inhibits human CYP1A2 in vitro (IC50 = 579 nM), warranting caution with narrow-index substrates (theophylline, clozapine, tizanidine). Given shared flavones with Scutellaria baicalensis (rare HILI reports) and missing human LFT data, avoid in pregnancy, lactation, or liver disease and consider monitoring LFTs chronically.",
  "human_evidence_fr": "Un seul ECR publié (Lopresti et al., 2021, Front Aging Neurosci, n=82 randomisés, 73 completers, 12 semaines, âge 60–85 ans) : améliorations supérieures au placebo sur le rappel immédiat de mots, la mémoire de travail numérique et la vitesse d'apprentissage spatial, mais nullité statistique sur le score MoCA global, le BDNF plasmatique (n=70) et les auto-questionnaires. Essai financé par Sabinsa. Deux essais enregistrés (NCT07189754, n=70 ; NCT07220694, n=140 avec BioPerine®) sont terminés sans résultats publiés. Aucune méta-analyse ni étude indépendante de long terme.",
  "human_evidence_en": "One published RCT (Lopresti et al., 2021, Front Aging Neurosci; n=82 randomized, 73 completed, 12 weeks, aged 60–85): greater gains vs placebo on immediate word recall, numeric working memory, and Location Learning Task rate, but no significant between-group differences on MoCA total score, plasma BDNF (n=70), or self-report scales. Funded by Sabinsa Corporation. Two registered trials (NCT07189754, n=70; NCT07220694, n=140 with BioPerine®) are completed without posted results. No independent replication or dedicated meta-analysis exists.",
  "pk_liver_fr": "Chez le rat, la biodisponibilité orale de l'oroxyline A inchangée est < 2 % (fort effet de premier passage). Les microsomes hépatiques et intestinaux humains montrent une glucuronidation rapide principalement via UGT1A9 (foie) et UGT1A10 (intestin). En phase I humaine (oroxyline A purifiée, 400–2 400 mg), tmax vaut 0,17–5,0 h, l'exposition AUC est sous-proportionnelle (pente 0,75), l'accumulation à J10 atteint 1,51–1,73×, et un repas gras augmente la Cmax (×1,6). Aucune monographie LiverTox dédiée ; toxicologie rongeur rassurante (NOAEL 400 mg/kg/j, non génotoxique, pas d'hépatotoxicité murine à 500 mg/kg/j × 4 semaines).",
  "pk_liver_en": "In rats, unchanged oroxylin A exhibits <2% relative oral bioavailability due to extensive first-pass conjugation to 7-O-glucuronide and sulfate metabolites. Human liver and intestinal microsomes confirm rapid glucuronidation mainly via UGT1A9 (hepatic) and UGT1A10 (intestinal). In a phase I human trial of purified oroxylin A (400–2,400 mg), tmax was 0.17–5.0 h, AUC rose sub-proportionally (slope 0.75), 10-day accumulation was 1.51–1.73x, and a high-fat meal raised Cmax 1.6-fold. No standalone LiverTox monograph exists; rodent data show NOAEL 400 mg/kg/day, negative genotoxicity, and no mouse liver injury at 500 mg/kg/day × 4 weeks.",
  "pmids": [
    "34531736",
    "40903694",
    "41154001",
    "40394874",
    "34306298",
    "31927013",
    "20411407",
    "22228220"
  ],
  "refs": [
    {
      "label": "Lopresti et al., 2021 (Sabroxy RCT, PMC8438240)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34531736/"
    },
    {
      "label": "Yang et al., 2026 (Oroxylin A Phase I PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40903694/"
    },
    {
      "label": "Nguyen et al., 2025 (O. indicum Systematic Review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41154001/"
    },
    {
      "label": "Majeed et al., 2025 (OIE Toxicology & NOAEL)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40394874/"
    },
    {
      "label": "Pondugula et al., 2021 (Mouse Hepatotoxicity)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34306298/"
    },
    {
      "label": "ClinicalTrials.gov NCT07220694 (Sabroxy + BioPerine)",
      "url": "https://clinicaltrials.gov/study/NCT07220694"
    }
  ]
}
```