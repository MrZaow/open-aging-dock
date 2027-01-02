<!-- task_key=supplement_evidence_audit:lactiplantibacillus_plantarum_p8 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: *Lactiplantibacillus plantarum* P8 (`TIER_3`)

## 1. Identity & Mechanism
*Lactiplantibacillus plantarum* P8 (formerly *Lactobacillus plantarum* P-8; **CGMCC 6312**) was isolated from traditionally fermented sour milk in Inner Mongolia. Its genome has a 3.03 Mb chromosome and six plasmids carrying a bacteriocin cluster (PMID 25444879). Proposed mechanisms center on gut-brain and immune modulation: shifting subdominant taxa, preserving microbiome diversity under stress, modulating mucosal SIgA and SCFAs, and lowering pro-inflammatory cytokines.

## 2. Human Clinical Evidence
No strain-specific meta-analysis, independent replication RCT, or aging-endpoint trial (mortality, frailty, healthspan, MCI/dementia) exists for P8.

### Monotherapy Studies
- **Stress, anxiety & cognition RCT (Lew 2019, PMID 30266270; NCT03268447):** 12-week double-blind placebo-controlled RCT, n=103 moderately stressed adults (P8 n=52, placebo n=51; mean age 31.7 ± 11.1 y; 1 × 10^10 CFU/day, 2 g sachet). After 4 weeks, DASS-42 drops vs placebo were modest/borderline: stress MD 2.94 (95% CI 0.08–5.73, P=0.048), anxiety MD 2.82 (95% CI 0.35–5.30, P=0.031), total MD 8.04 (95% CI 0.73–15.30, P=0.041). Plasma cortisol was NS (MD 3.28 μg/dL, 95% CI −7.09 to 0.52, P=0.090). Over 12 weeks, IFN-γ (−8.07 pg/mL, P<0.001) and TNF-α (−1.52 pg/mL, P<0.001) fell vs placebo, with exploratory sex-divergent memory/cognition gains. Single site, young cohort, unreplicated.
- **Metagenomic follow-up (Ma 2021, PMID 33511258):** Same cohort (n=43 vs n=36), not independent replication. Found smaller Aitchison drift (P<0.001), preserved Shannon diversity vs placebo drop (P<0.05), higher *B. adolescentis*, *B. longum*, and *F. prausnitzii* SGBs (P<0.01), and increased predicted neuroactive pathways (SCFAs, GABA, arachidonic acid, sphingomyelin).
- **Microplastic crossover RCT (Xu 2026, PMID 43103349):** 10-week double-blind placebo-controlled crossover RCT (n=30 young adults, frequent takeaway intake). Reduced blood polystyrene (PS), TMAO, LPS, IL-6, IL-18, and TNF-α with higher fecal P-8. Authors note causality is unestablished; exact CFU dose is omitted from the abstract.
- **Age-stratified open-label trial (Wang 2014, PMID 24984992):** 4-week single-arm study (6 × 10^10 CFU/day, n=33; mean ages 26/51/76 y). Raised *Bifidobacterium*, lowered *Desulfovibrio* (P<0.05), and shifted fecal SIgA, SCFAs, and TBAs. No placebo or clinical endpoints; shifts were transient post-cessation and age-dependent.

### Multi-Strain & Pre-Fetched Records
Three RCTs combined P-8 with *L. casei* Zhang and *B. animalis* subsp. *lactis* V9—hyperlipidemia + atorvastatin (Tian 2024, PMID 38788020, n=33), IBS adjunct (Xu 2021, PMID 33225399, n=45; lower IBS-SSS, IL-6, TNF-α), and active UC + mesalazine (Chen 2020, PMID 32969200, n=25; higher remission)—confounding P8 attribution. Review PMID 41837594 cites P8 without pooling. Pre-fetched PMID 40445295 is a Yellow River carp study, excluded from human grading.

## 3. Bioavailability, Persistence & First-Pass
Oral systemic bioavailability (%) and CYP450 first-pass clearance do not apply to intact live bacteria; P8 acts intraluminally and indirectly via gut-brain/gut-liver axes. In vitro, P8 shows strong bile-salt tolerance and high survival after 11 h in artificial digestive juices (PMID 35035924). In humans (Song 2018, PMID 29867805), qPCR detected P-8 for 4–5 weeks after one dose and up to 17 weeks after 4 weeks of dosing; 92 sequenced isolates showed 19 neutral SNPs and loss of 1–3 plasmids in 42% (reductive adaptation). Microbiota shifts remain transient after cessation.

## 4. Safety, Limits, LiverTox & Interactions
- **EFSA / NIH UL:** No official Upper Limit (UL) for *L. plantarum* or probiotics.
- **Regulatory:** Species holds EFSA QPS status (no acquired AMR genes). FDA issued GRAS "no questions" letter **GRN 1278** (CGMCC 6312, March 31, 2026) up to 1 × 10^11 CFU/serving in conventional foods (excl. infant formula, USDA foods, alcohol). No EFSA health claims approved.
- **LiverTox:** No LiverTox monograph and no DILI/hepatotoxicity signal in human trials.
- **Risks & interactions:** Occasional mild transient gas/bloating. Per NIH ODS, rare *Lactobacillus* bacteremia can occur in severely immunocompromised, critically ill, or central-line patients—avoid unsupervised OTC use. Separate from antibiotics (≥2 h). No CYP450 interactions; atorvastatin and mesalazine co-use in small multi-strain trials showed no safety signals.

## 5. Verdict (`TIER_3`)
Safe in healthy adults with plausible gut-brain/anti-inflammatory signals, but limited to one unreplicated young-adult RCT and one pilot crossover RCT—no meta-analysis or older-adult clinical-endpoint trial.

```json
{
  "id": "lactiplantibacillus_plantarum_p8",
  "tier": 3,
  "category": "brain",
  "name_fr": "Lactiplantibacillus plantarum P8",
  "name_en": "Lactiplantibacillus plantarum P8",
  "subtitle_fr": "Probiotique axé sur l'axe intestin-cerveau (stress, cognition) : preuves humaines préliminaires, sans essai dédié au vieillissement.",
  "subtitle_en": "Gut-brain axis probiotic (stress, cognition): preliminary human RCT evidence, no replication or aging-endpoint trials yet.",
  "verdict_fr": "Palier 3 — Preuves humaines préliminaires et non répliquées. Deux essais randomisés contrôlés (ERC) en monothérapie montrent des signaux prometteurs : baisse modeste du stress, de l'anxiété et des cytokines IFN-γ/TNF-α chez de jeunes adultes stressés (n=103, 12 semaines), et baisse du polystyrène sanguin, du TMAO, du LPS et de l'IL-6/IL-18/TNF-α dans un petit essai croisé (n=30). Toutefois, aucune réplication indépendante, aucune méta-analyse spécifique à la souche et aucun ERC clinique chez la personne âgée (cognition clinique, fragilité, longévité) n'existent. Les autres essais (hyperlipidémie, SII, RCH) sont multi-souches et ne permettent pas d'isoler l'effet de P8. Profil de sécurité très favorable chez l'adulte sain, mais intérêt anti-âge encore spéculatif.",
  "verdict_en": "Tier 3 — Preliminary, unreplicated human evidence. Two monotherapy randomized controlled trials (RCTs) report promising signals: modest reductions in stress, anxiety, and IFN-γ/TNF-α in stressed young adults (n=103, 12 weeks), and reduced circulating polystyrene, TMAO, LPS, and IL-6/IL-18/TNF-α in a small crossover trial (n=30). However, there is no independent replication, no strain-specific meta-analysis, and no clinical-endpoint RCT in older adults (dementia, frailty, longevity). Remaining human trials (hyperlipidemia, IBS, ulcerative colitis) used multi-strain blends that confound attribution to P8. Safety is strong in healthy adults, but anti-aging efficacy remains unproven.",
  "profile_fr": "Anciennement nommé Lactobacillus plantarum P-8 (dépôt CGMCC 6312), L. plantarum P8 est une bactérie lactique isolée du lait aigre fermenté traditionnel de Mongolie-Intérieure. Son génome complet (chromosome circulaire de 3,03 Mb et six plasmides) comprend un cluster de gènes de bactériocines. Les mécanismes évoqués reposent sur la modulation du microbiote (hausse de Bifidobacterium et Faecalibacterium prausnitzii, baisse de Desulfovibrio et Proteobacteria), le renforcement immunitaire muqueux (IgA sécrétoire), la production d'acides gras à chaîne courte (AGCC) et la stimulation potentielle des voies microbiennes neuroactives (GABA, sphingomyéline) le long de l'axe intestin-cerveau. Aucune étude ne démontre un effet direct sur les biomarqueurs primaires du vieillissement biologique.",
  "profile_en": "Formerly Lactobacillus plantarum P-8 (deposit CGMCC 6312), L. plantarum P8 is a lactic acid bacterium isolated from traditionally fermented sour milk in Inner Mongolia. Its complete genome (3.03 Mb circular chromosome plus six plasmids) encodes a bacteriocin gene cluster. Proposed mechanisms involve gut microbiota modulation (increasing Bifidobacterium and Faecalibacterium prausnitzii, decreasing Desulfovibrio and Proteobacteria), mucosal immune support (secretory IgA), short-chain fatty acid (SCFA) shifts, and upregulation of predicted microbial neuroactive pathways (GABA, sphingomyelin) along the gut-brain axis. Direct effects on core hallmarks or biomarkers of human biological aging have not been demonstrated.",
  "dose_form_fr": "Posologies étudiées en monothérapie humaine : 1 × 10^10 UFC/jour en sachet oral de 2 g pendant 12 semaines dans l'ERC principal (NCT03268447), et 6 × 10^10 UFC/jour pendant 4 semaines dans l'étude stratifiée par âge. L'essai croisé de 2026 ne précise pas la dose exacte dans son résumé PubMed. Formes disponibles : poudre lyophilisée en sachet, gélules ou lait fermenté (bonne tolérance gastrique et biliaire). En l'absence de courbe dose-réponse validée pour le vieillissement, privilégier un produit mentionnant explicitement la souche P8 / P-8 / CGMCC 6312 avec viabilité garantie jusqu'à la fin de conservation. Aucune allégation santé anti-âge ou cognitive n'est autorisée par l'EFSA pour cette souche.",
  "dose_form_en": "Studied human monotherapy doses: 1 × 10^10 CFU/day as a 2 g oral sachet for 12 weeks in the primary RCT (NCT03268447), and 6 × 10^10 CFU/day for 4 weeks in the age-stratified trial. The 2026 crossover RCT does not state the exact CFU dose in its PubMed abstract. Formulations include lyophilized powder sachets, capsules, and fermented milk (good acid/bile tolerance). Without an established aging dose-response curve, select products specifying strain ID P8 / P-8 / CGMCC 6312 with CFU guaranteed through end of shelf life. No EFSA-authorized cognitive, stress, or anti-aging health claim exists for this strain.",
  "safety_fr": "Aucune limite supérieure (UL) officielle n'est fixée par l'EFSA ou le NIH ODS pour les probiotiques ou L. plantarum. L'espèce détient le statut QPS de l'EFSA (sous réserve d'absence de gènes acquis de résistance aux antibiotiques). Aux États-Unis, la souche CGMCC 6312 (P-8) a reçu une lettre sans objection de la FDA (GRN 1278, mars 2026) jusqu'à 1 × 10^11 UFC/portion dans les aliments courants (hors préparations infantiles, produits USDA et alcool). Aucune monographie LiverTox ni signal d'hépatotoxicité médicamenteuse (DILI) n'est documenté. Bonne tolérance dans les essais (ballonnements ou gaz transitoires possibles). Prudence chez les patients sévèrement immunodéprimés, hospitalisés avec cathéter central ou en soins intensifs (risque rare de bactériémie à lactobacilles). Espacer des antibiotiques (≥ 2 h).",
  "safety_en": "No official upper limit (UL) is established by EFSA or NIH ODS for L. plantarum or probiotics. The species holds EFSA QPS status (conditional on lacking acquired antimicrobial resistance genes). In the US, CGMCC 6312 (P-8) received an FDA GRAS 'no questions' letter (GRN 1278, March 2026) up to 1 × 10^11 CFU/serving in conventional foods (excluding infant formula, USDA-regulated items, and alcohol). There is no dedicated LiverTox entry and no human DILI/hepatotoxicity signal. Well tolerated in trials (occasional transient bloating/gas). Avoid unsupervised use in severely immunocompromised, critically ill, or central-venous-catheterized patients due to rare Lactobacillus bacteremia risk. Separate from antibiotics (≥ 2 h).",
  "human_evidence_fr": "Monothérapie — ERC 1 (Lew 2019, PMID 30266270, n=103 adultes stressés, âge moyen 31,7 ans, 12 sem.) : réductions modestes DASS-42 dès 4 sem. (stress MD 2,94, P=0,048 ; anxiété MD 2,82, P=0,031 ; total MD 8,04, P=0,041), cortisol non significatif (P=0,090), baisse IFN-γ et TNF-α (P<0,001) et effets cognitifs/mnésiques exploratoires dépendant du sexe. Suivi métagénomique (Ma 2021, PMID 33511258, n=79) : même cohorte, pas de réplication. ERC 2 croisé (Xu 2026, PMID 43103349, n=30 jeunes adultes, 10 sem.) : baisse du polystyrène sanguin, TMAO, LPS, IL-6, IL-18 et TNF-α. Essai ouvert (Wang 2014, PMID 24984992, n=33, âges moyens 26/51/76 ans) : effets microbiote/SIgA/AGCC transitoires et âge-dépendants. Les ERC multi-souches (Tian 2024 hyperlipidémie, Xu 2021 SII, Chen 2020 RCH) ne permettent pas d'isoler P8.",
  "human_evidence_en": "Monotherapy — RCT 1 (Lew 2019, PMID 30266270, n=103 stressed adults, mean age 31.7 y, 12 wk): modest DASS-42 drops after 4 wk (stress MD 2.94, P=0.048; anxiety MD 2.82, P=0.031; total MD 8.04, P=0.041), borderline/NS cortisol (P=0.090), lower IFN-γ and TNF-α (P<0.001), and exploratory sex-divergent memory/cognition gains. Metagenomic follow-up (Ma 2021, PMID 33511258, n=79) reused the same cohort (not replication). Crossover RCT 2 (Xu 2026, PMID 43103349, n=30 young adults, 10 wk): reduced blood polystyrene, TMAO, LPS, IL-6, IL-18, and TNF-α. Open-label trial (Wang 2014, PMID 24984992, n=33, mean ages 26/51/76 y): transient, age-related microbiota/SIgA/SCFA shifts. Multi-strain RCTs (Tian 2024 hyperlipidemia, Xu 2021 IBS, Chen 2020 UC) confound P8 attribution.",
  "pk_liver_fr": "En tant que micro-organisme vivant, la biodisponibilité systémique orale classique (%) et l'effet de premier passage hépatique CYP450 ne s'appliquent pas aux cellules intactes de P8. Son action est intraluminale et indirecte (axes intestin-cerveau et intestin-foie). In vitro, la souche P8 résiste bien aux sels biliaires et conserve une survie élevée après 11 h en sucs digestifs artificiels. Chez l'humain (Song 2018, PMID 29867805), la qPCR fécale détecte P-8 pendant 4 à 5 semaines après une dose unique et jusqu'à 17 semaines après 4 semaines de prise ; l'analyse de 92 isolats montre 19 SNP neutres et la perte de 1 à 3 plasmides dans 42 % des échantillons (adaptation génomique). Toutefois, les effets métaboliques/microbiens s'estompent à l'arrêt. Aucune interaction CYP450 connue ni toxicité hépatique ; effets métaboliques relayés via AGCC, acides biliaires et baisse du LPS/TMAO.",
  "pk_liver_en": "As a live bacterium, classical oral systemic bioavailability (%) and hepatic CYP450 first-pass clearance do not apply to intact P8 cells; activity is intraluminal and indirect via the gut-brain and gut-liver axes. In vitro, P8 exhibits strong bile-salt tolerance and high survival after 11 h in artificial digestive juices. In humans (Song 2018, PMID 29867805), fecal qPCR detected P-8 for 4–5 weeks after a single dose and up to 17 weeks after 4 weeks of dosing; sequencing 92 fecal isolates showed 19 neutral core SNPs and loss of 1–3 plasmids in 42% of samples (reductive adaptation). Functional microbiota benefits remained transient after cessation. No known CYP450 interactions or hepatotoxicity exist; systemic signaling is mediated indirectly via SCFAs, bile acids, and reduced LPS/TMAO.",
  "pmids": [
    "30266270",
    "33511258",
    "43103349",
    "24984992",
    "29867805",
    "38788020",
    "33225399",
    "41837594"
  ],
  "refs": [
    {
      "label": "Lew et al. (2019), Clin Nutr — P8 stress & cognition RCT (n=103)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30266270/"
    },
    {
      "label": "Ma et al. (2021), Neurobiol Stress — P8 fecal metagenomics (n=79)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33511258/"
    },
    {
      "label": "Xu et al. (2026), Ecotoxicol Environ Saf — P-8 crossover RCT (n=30)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43103349/"
    },
    {
      "label": "Wang et al. (2014), Nutrition — Age-stratified P-8 trial (n=33)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24984992/"
    },
    {
      "label": "Song et al. (2018), Front Microbiol — P-8 persistence & genomics",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29867805/"
    },
    {
      "label": "NIH ODS — Probiotics Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/Probiotics-HealthProfessional/"
    }
  ]
}
```