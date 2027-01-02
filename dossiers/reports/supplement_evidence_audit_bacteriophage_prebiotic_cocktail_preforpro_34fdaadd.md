<!-- task_key=supplement_evidence_audit:bacteriophage_prebiotic_cocktail_preforpro | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Bacteriophage Prebiotic Cocktail (PreforPro)

**Verdict: TIER_3 (Preliminary Evidence — Category: `inflammation`)**

### 1. Composition & Mechanism
PreforPro is a proprietary blend of four obligately lytic dsDNA bacteriophages targeting *Escherichia coli*: LH01-Myoviridae, LL5-Siphoviridae, T4D-Myoviridae, and LL12-Myoviridae. Genome sequences confirm virulent coliphages LL5 (`PMID 31270204`) and LL12 (`PMID 31346027`) were isolated against enterotoxigenic *E. coli*. Rather than acting as fermentable fiber prebiotics, these phages are proposed to selectively lyse *E. coli* and indirectly expand commensals (*Eubacterium*, *Lactobacillus*).

### 2. Human Clinical Evidence (RCTs & Reviews)
All PreforPro-specific human publications derive from two Colorado State University trials supported by the manufacturer (Deerland Enzymes, later ADM). Zero meta-analyses, independent multi-center replications, or aging/longevity RCTs exist.

- **PHAGE (`NCT03269617`, crossover RDBPC, 28 days, 15 mg/day):** 43 enrolled, 36 completed ≥1 arm, 32 completed both. Safety panels stayed within clinically acceptable ranges, with AST decreasing during phage intake but not placebo (`PMID 30157383`). GI distress improved on *both* phage and placebo, with 1- and 2-way carryover effects limiting attribution. Microbiome results (`PMID 30897686`) showed reduced fecal *E. coli* without global alpha/beta-diversity disruption, higher *Eubacterium*, lower *Clostridium perfringens*-like taxa, and a small drop in circulating IL-4; SCFAs, lipids, and most inflammatory markers remained largely unchanged.
- **PHAGE-2 (`NCT04511221`; Grubb et al., n=68, parallel RDBPC, 4 weeks):** Tested *Bifidobacterium animalis* subsp. *lactis* BL04 ± PreforPro (~10⁶ PFU/day in 15 mg capsules) vs placebo (no standalone PreforPro arm). Within-group GI inflammation improved (p=0.01) and colon pain trended lower (p=0.08) for BL04+PreforPro, not BL04 alone, with greater *Lactobacillus* and SCFA-producing taxa (`PMID 32824480`).
- **Cardiovascular Outcomes (Null):** In the parallel 4-week CVD analysis (`PMID 33161737`), BL04 ± PreforPro caused no significant changes in lipids or endothelial function (only *Bacillus subtilis* DE111 lowered total and non-HDL cholesterol vs baseline).
- **2026 Review:** A 2026 *Nutrients* review (`PMID 43030137`) notes early human microbiota/inflammatory modulation, but identifies zero targeted bacteriophage RCTs for obesity, highlighting unresolved stability, resistance, and safety questions.

### 3. Oral Bioavailability, Gut Transit & First-Pass Metabolism
PreforPro lacks direct human PK studies. Oral phage PK differs sharply from small molecules (`PMID 42419273`): no classical CYP450 hepatic first-pass metabolism, partial gastric-acid and enzymatic degradation, luminal GI restriction, and very low systemic bioavailability. In situ replication can occur if host *E. coli* is abundant.

Analogous oral coliphage trials bound disposition:
- **T4-like 9-phage cocktail (3×10⁷ or 3×10⁹ PFU, n=15, `PMID 23102968`):** ~1% fecal recovery, no amplification lacking *E. coli*, no 16S dysbiosis, normal hepatorenal/hematology panels.
- **SNIPR001 (CRISPR-armed 4-phage cocktail, 10⁸–10¹² PFU BID × 7 d, n=36, `PMID 41785880`):** Dose-proportional fecal recovery, negligible systemic translocation (1 plasma, 1 urine sample), cleared by 6 months, AE rates not above placebo (p=0.94). Translocated virions are cleared by hepatic Kupffer cells, spleen, and immune neutralization.

### 4. Regulatory Limits, Hepatotoxicity & Interactions
- **EFSA / NIH ULs:** Neither EFSA nor NIH assigns a Tolerable Upper Intake Level (UL) to bacteriophages.
- **Regulatory Status:** OTC in the US (self-affirmed GRAS). In the EU, oral phage cocktails fall under Novel Food Regulation (EU) 2015/2283 without universal approval for supplements.
- **LiverTox & Interactions:** No entry in NIH/NIDDK LiverTox (no DILI signal). No hepatotoxicity over 28 days; long-term safety (>28 d) and drug interactions remain unstudied (theoretical caution in immunocompromised hosts or concurrent antibiotics).

### 5. Tier Rationale
Tier 3 reflects plausible local biology and reassuring 28-day safety offset by small manufacturer-supported trials, placebo/carryover confounding, null cardiovascular results, no EU Novel Food approval, and zero independent replication or longevity endpoints.

```json
{
  "id": "bacteriophage_prebiotic_cocktail_preforpro",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Cocktail prébiotique de bactériophages (PreforPro)",
  "name_en": "Bacteriophage Prebiotic Cocktail (PreforPro)",
  "subtitle_fr": "Quatre phages lytiques anti-E. coli (LH01, LL5, T4D, LL12) ciblant la dysbiose intestinale et l'inflammation légère.",
  "subtitle_en": "Four lytic E. coli phages (LH01, LL5, T4D, LL12) targeting gut dysbiosis and mild intestinal inflammation.",
  "verdict_fr": "Preuve préliminaire (Tier 3). PreforPro réduit de façon ciblée E. coli fécal et présente une bonne tolérance à court terme (28 jours) dans deux petits essais randomisés financés avec le concours du fabricant (PHAGE, PHAGE-2). Toutefois, aucune réplication indépendante, aucune méta-analyse ni aucune donnée de longévité ou de biomarqueurs du vieillissement n'existent. Les symptômes digestifs de l'essai PHAGE se sont aussi améliorés sous placebo avec effets de report, les effets cardiovasculaires sont nuls et aucune autorisation universelle Novel Food n'est établie dans l'UE. Outil expérimental de modulation microbienne, sans bénéfice anti-âge démontré.",
  "verdict_en": "Preliminary evidence (Tier 3). PreforPro selectively reduces fecal E. coli and appears well tolerated over 28 days in two small manufacturer-supported randomized trials (PHAGE, PHAGE-2). However, there is no independent replication, no meta-analysis, and no human aging or longevity data. In PHAGE, GI symptoms also improved on placebo with carryover effects; cardiovascular outcomes were null; and no universal EU Novel Food authorization exists. Treat as an exploratory microbiome adjunct rather than a proven anti-aging intervention.",
  "profile_fr": "PreforPro est un mélange breveté de quatre bactériophages virulents (strictement lytiques) à ADN double brin ciblant Escherichia coli : LH01-Myoviridae, LL5-Siphoviridae, T4D-Myoviridae et LL12-Myoviridae (génomes séquencés de LL5 et LL12 confirmant un profil lytique contre E. coli entérotoxinogène, PMID 31270204 et 31346027). Contrairement aux prébiotiques fibreux fermentescibles, ces phages agiraient par lyse sélective des souches d'E. coli, libérant de la biomasse bactérienne et des niches écologiques favorables à des taxons producteurs de butyrate (Eubacterium) ou de lactate/AGCC (Lactobacillus lorsqu'associés à Bifidobacterium animalis subsp. lactis BL04). Aucune action métabolique directe sur les cellules eucaryotes humaines n'est établie.",
  "profile_en": "PreforPro is a proprietary cocktail of four obligately lytic double-stranded DNA bacteriophages targeting Escherichia coli: LH01-Myoviridae, LL5-Siphoviridae, T4D-Myoviridae, and LL12-Myoviridae (sequenced genomes for LL5 and LL12 confirm virulent phages isolated against enterotoxigenic E. coli, PMID 31270204 and 31346027). Unlike fermentable fiber prebiotics, its proposed mechanism is selective bacterial lysis of E. coli strains, potentially freeing ecological niches for butyrate-producing Eubacterium or SCFA-associated Lactobacillus when paired with Bifidobacterium animalis subsp. lactis BL04. No direct action on human eukaryotic cells is established.",
  "dose_form_fr": "Les essais PHAGE et PHAGE-2 ont utilisé 15 mg/jour en gélule orale (environ 1 × 10⁶ PFU/jour) pendant 28 jours, soit seul (PHAGE), soit associé à B. animalis subsp. lactis BL04 (10⁹ CFU/jour, PHAGE-2). Aucune relation dose-réponse humaine propre à PreforPro n'a été publiée, et la formulation exacte (gastrorésistance, stabilité au stockage) varie selon les compléments. En Europe, l'usage en complément alimentaire relève du règlement Novel Food (UE) 2015/2283 : vérifier le statut réglementaire avant distribution. Aux États-Unis, il est commercialisé en OTC (statut GRAS auto-affirmé selon le fabricant, Deerland/ADM).",
  "dose_form_en": "The PHAGE and PHAGE-2 trials administered 15 mg/day via oral capsule (approximately 1 × 10⁶ PFU/day) for 28 days, either standalone (PHAGE) or combined with B. animalis subsp. lactis BL04 (10⁹ CFU/day, PHAGE-2). No PreforPro-specific human dose-response curve has been published, and encapsulation or shelf-stability details vary across commercial supplements. In the EU, oral phage cocktails fall under the Novel Food Regulation (EU) 2015/2283 without universal pre-market approval for dietary supplements. In the US, it is sold OTC under manufacturer self-affirmed GRAS positioning (Deerland/ADM).",
  "safety_fr": "Aucune limite supérieure de sécurité (UL) n'est fixée par l'EFSA ni par le NIH (les UL ne s'appliquent pas aux phages). PreforPro et les bactériophages ne figurent pas dans la base NIH/NIDDK LiverTox (aucun signal connu d'hépatotoxicité médicamenteuse). Dans l'essai PHAGE, le bilan métabolique complet est resté normal : l'AST a légèrement diminué sous traitement tout en demeurant dans les normes cliniques. Les essais oraux analogues de cocktails anti-E. coli (PMID 23102968 ; SNIPR001 jusqu'à 10¹² PFU×2/j, PMID 41785880) n'ont pas révélé d'événements indésirables graves ni de toxicité hépatorénale. Les interactions médicamenteuses n'ont pas été testées (prudence théorique chez les patients immunodéprimés ou sous antibiothérapie). Innocuité à long terme (>28 jours) inconnue.",
  "safety_en": "Neither EFSA nor NIH has established a Tolerable Upper Intake Level (UL) for bacteriophages. Neither PreforPro nor bacteriophages appear in the NIH/NIDDK LiverTox database, indicating no recognized DILI signal. In PHAGE, comprehensive metabolic panels stayed within normal ranges; AST declined slightly on treatment while remaining clinically acceptable. Analogous oral E. coli phage trials (PMID 23102968; SNIPR001 up to 10¹² PFU twice daily, PMID 41785880) showed no serious adverse events or hepatorenal toxicity. Drug-phage interactions remain unstudied (theoretical caution in immunocompromised hosts or concurrent antibiotic use). Safety beyond 28 days is unknown.",
  "human_evidence_fr": "PHAGE (NCT03269617, croisé RDBPC, 43 inclus, 32 complets, 28 j, 15 mg/j) : bonne tolérance, diminution d'E. coli fécal sans altération globale de la diversité alpha/bêta, hausse d'Eubacterium, baisse de taxons proches de Clostridium perfringens et légère baisse d'IL-4 ; AGCC, lipides et majorité des marqueurs inflammatoires inchangés, symptômes GI améliorés aussi sous placebo avec effets de report (PMID 30157383, 30897686). PHAGE-2 (NCT04511221, parallèle RDBPC, n=68, 4 sem.) : l'ajout de PreforPro à BL04 améliore l'inflammation GI intra-groupe (p=0,01) et tend à réduire la douleur colique (p=0,08), contrairement à BL04 seul, avec plus de Lactobacillus et taxons producteurs d'AGCC (PMID 32824480). Essai cardiovasculaire négatif : aucun effet de BL04 ± PreforPro sur les lipides ou la fonction endothéliale (PMID 33161737). Aucun essai dans l'obésité ni le vieillissement (PMID 43030137).",
  "human_evidence_en": "PHAGE (NCT03269617, RDBPC crossover, 43 enrolled, 32 completers, 28 days, 15 mg/day): well tolerated, lowered fecal E. coli without altering global alpha/beta diversity, raised Eubacterium, lowered Clostridium perfringens-like taxa, and slightly reduced circulating IL-4; SCFAs, lipids, and most inflammatory markers remained largely unchanged, while GI symptoms improved on both phage and placebo with carryover effects (PMID 30157383, 30897686). PHAGE-2 (NCT04511221, parallel RDBPC, n=68, 4 weeks): adding PreforPro to BL04 yielded within-group GI inflammation gains (p=0.01) and a colon pain trend (p=0.08) not seen with BL04 alone, plus greater Lactobacillus and SCFA-producing taxa (PMID 32824480). CVD outcomes were null for BL04 with or without PreforPro (PMID 33161737). No obesity or aging RCTs exist (PMID 43030137).",
  "pk_liver_fr": "La pharmacocinétique orale des phages diffère des petites molécules : pas de métabolisme hépatique CYP450 ni de premier passage classique, mais dégradation partielle par l'acidité gastrique et les enzymes digestives, biodisponibilité systémique très faible et action essentiellement luminale (PMID 42419273). En cas de présence d'E. coli hôte, une réplication locale autocatalytique est possible. Les données humaines directes de PK manquent pour PreforPro. Dans des essais analogues, 1 % d'un cocktail T4 oral a été retrouvé dans les selles sans réplication en l'absence d'E. coli (PMID 23102968), et SNIPR001 a montré une excrétion fécale dose-dépendante, quasi-absence plasmatique/urinaire et clairance complète à 6 mois (PMID 41785880). La fraction transloquée est éliminée par le système réticulo-endothélial (foie/cellules de Kupffer, rate) et la voie immunitaire.",
  "pk_liver_en": "Oral phage pharmacokinetics differ from small molecules: no classical CYP450 hepatic first-pass metabolism, partial gastric-acid and enzymatic inactivation, very low systemic bioavailability, and predominantly luminal GI activity (PMID 42419273). In situ autocatalytic replication may occur if susceptible E. coli hosts are present. Direct human PK data for PreforPro are lacking. In analogous trials, 1% of an oral T4-like cocktail was recovered in stool with no amplification lacking host E. coli (PMID 23102968), while SNIPR001 showed dose-proportional fecal recovery, negligible plasma/urine detection, and complete clearance by 6 months (PMID 41785880). Any translocated particles are cleared primarily by the reticuloendothelial system (hepatic Kupffer cells, spleen) and host immune neutralization.",
  "pmids": [
    "30157383",
    "30897686",
    "32824480",
    "33161737",
    "23102968",
    "41785880",
    "42419273",
    "43030137"
  ],
  "refs": [
    {
      "label": "Gindin et al. 2019 — PHAGE Safety RCT (PMID 30157383)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30157383/"
    },
    {
      "label": "Febvre et al. 2019 — PHAGE Microbiota & IL-4 (PMID 30897686)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30897686/"
    },
    {
      "label": "Grubb et al. 2020 — PHAGE-2 Synbiotic RCT (PMID 32824480)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32824480/"
    },
    {
      "label": "Trotter et al. 2020 — CVD/Lipids RCT (PMID 33161737)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33161737/"
    },
    {
      "label": "ClinicalTrials.gov — PHAGE Study (NCT03269617)",
      "url": "https://clinicaltrials.gov/study/NCT03269617"
    },
    {
      "label": "NIH/NIDDK — LiverTox Database (no phage entry)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```