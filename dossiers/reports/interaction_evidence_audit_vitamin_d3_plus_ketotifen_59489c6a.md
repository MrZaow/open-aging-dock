<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ketotifen | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Ketotifen

### Verdict & Classification
- **Classification:** `NEUTRAL` (Severity: `1/4` — mild/benign; no clinically established interaction)
- **Scope:** OTC×Rx (cholecalciferol / vitamin D3 paired with ketotifen, commonly Rx orally and OTC ophthalmically in several markets)
- **Safety Framing:** Informational pharmacological review strictly for **physician or pharmacist discussion** — never personal dosing advice.

### 1. Pharmacokinetic (PK) Evaluation
No dedicated human pharmacokinetic drug-drug interaction (DDI) study has evaluated co-administration of cholecalciferol and ketotifen. Cross-referencing their established hepatic clearance pathways identifies two theoretical points of metabolic overlap:

- **Phase II Glucuronidation (UGT1A4 / UGT1A3):** Ketotifen undergoes extensive hepatic quaternary ammonium N-glucuronidation catalyzed by **UGT1A4** and **UGT1A3** (expressed UGT1A4 apparent `K_M` ≈ 59 µM for (R)-ketotifen and 86 µM for (S)-ketotifen; PMID 10901693). Separately, `25-hydroxyvitamin D3` (`25(OH)D3`) is also conjugated into monoglucuronides primarily by **UGT1A4** and **UGT1A3** (PMID 24641623). Because in vitro `K_M` values lie in the high micromolar range—orders of magnitude above typical circulating therapeutic/physiological concentrations—clinically meaningful competitive inhibition is unlikely at standard exposures.
- **Phase I Oxidation (CYP3A4 / CYP450):** Ketotifen acts partly as a prodrug converted hepatically by demethylation to **norketotifen**, an active, non-sedating metabolite with anti-inflammatory TNF-α suppression (PMID 34410005); pharmacological monographs also attribute oxidative metabolism partly to CYP3A4. CYP3A4 provides an inducible alternative catabolic route for vitamin D metabolites and participates in vitamin D–CYP3A4 bidirectional regulation (PMID 22985909). However, ketotifen is not an established potent CYP3A4 inducer or inhibitor, and human DDI reviews document no ketotifen-mediated vitamin D depletion (PMID 23307906).
- **Absorption & Route Considerations:** No chelation, gastric pH, or transporter conflict is documented. When ketotifen is administered as ophthalmic eye drops, systemic absorption is minimal, rendering systemic PK interaction even less plausible.

### 2. Pharmacodynamic (PD) & Safety Profile
- **Adverse-Effect Overlap:** None documented. There is no evidence linking vitamin D3 with additive CNS sedation (ketotifen's dose-limiting effect; PMID 34410005), bleeding, serotonin toxicity, nephrotoxicity, or hepatotoxicity.
- **Separate Agent Caveats:** Systemic drug-vitamin D systematic reviews highlight hypercalcemia risks primarily with **thiazide diuretics plus calcium/vitamin D** and potential CYP3A4-related interactions such as atorvastatin (PMID 23307906)—not antihistamines or mast-cell stabilizers.

### 3. Human Clinical Evidence Synthesis
- **Direct Pair Evidence:** A PubMed search found **zero** clinical trials or PK DDI studies testing `Vitamin D3 + Ketotifen` together. The single tangential citation is a 1990 case report of a 59-year-old man with systemic mastocytosis whose low baseline `1,25(OH)2D3` normalized alongside histamine and bone symptoms after ketotifen therapy (PMID 2270775), reflecting disease-state remission rather than a direct drug-supplement interaction.
- **Indirect Adjunctive Context (Not Pair-Specific Synergy):** A 12-week double-blind RCT in chronic urticaria (n=42; PMID 24507460) added vitamin D3 to a **cetirizine + ranitidine + montelukast** regimen (not ketotifen), reporting a week-12 total USS score trend (`p = 0.052`) with no reduction in allergy medication use and no correlation between serum `25(OH)D` levels and symptom scores. A 2025 PRISMA systematic review (11 studies, 1,491 participants; PMID 40745339) concludes vitamin D supplementation may serve as a safe adjunct to standard chronic urticaria therapy—particularly in deficient patients—while emphasizing study heterogeneity and the need for high-quality RCTs. Because ketotifen itself was not tested with vitamin D3, classifying the pair as `SYNERGY` would overstate the evidence.

### 4. Practical Clinical Discussion Points
- Review the exact ketotifen route (prescription oral vs. ophthalmic) and complete medication/supplement list with a **physician or pharmacist** before combining or adjusting therapy.
- Ask a clinician whether baseline serum `25(OH)D` assessment (and serum calcium when other hypercalcemia-risk drugs are co-prescribed) is warranted, rather than initiating unsupervised regimens.
- Do not extrapolate dosing or alter prescribed ketotifen therapy based on indirect chronic urticaria trials.

```json
{
  "id": "vitamin_d3_plus_ketotifen",
  "pair_a": "Vitamin D3",
  "pair_b": "Ketotifen",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Kétotifène",
  "name_en": "Vitamin D3 + Ketotifen",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; voies hépatiques UGT1A4/UGT1A3 et CYP3A4 partagées sans conflit prouvé aux doses usuelles.",
  "subtitle_en": "No direct clinical interaction documented; shared hepatic UGT1A4/UGT1A3 and CYP3A4 pathways without proven conflict at standard doses.",
  "verdict_fr": "Neutre (niveau 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement pertinente n'est établie entre la vitamine D3 (cholécalciférol) et le kétotifène. Aucun essai clinique humain, aucune étude pharmacocinétique ni aucun signalement de toxicité ne cible directement cette association. Bien que les deux molécules croisent partiellement les voies hépatiques UGT1A4/UGT1A3 et CYP3A4, un conflit compétitif significatif est jugé peu probable aux concentrations thérapeutiques et physiologiques usuelles. Ce constat ne constitue pas un avis de prescription : le kétotifène oral étant un médicament soumis à ordonnance dans de nombreux pays, toute association doit être validée avec un médecin ou un pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no clinically relevant pharmacokinetic or pharmacodynamic interaction is established between vitamin D3 (cholecalciferol) and ketotifen. No human clinical trial, dedicated pharmacokinetic interaction study, or toxicity signal directly evaluates this pair. Although both compounds partially overlap on hepatic UGT1A4/UGT1A3 and CYP3A4 pathways, meaningful competitive inhibition is unlikely at typical physiological and therapeutic concentrations. Because oral ketotifen is a prescription medication in many jurisdictions, this classification does not constitute personal dosing advice; co-use should always be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Le kétotifène est surtout éliminé par N-glucuronidation hépatique via UGT1A4 et UGT1A3 (PMID 10901693 ; KM ~59 µM pour (R) et 86 µM pour (S) sur UGT1A4), complétée par une déméthylation hépatique formant le norkétotifène actif et non sédatif (PMID 34410005), voie oxydative aussi reliée à CYP3A4. Or, la 25-hydroxyvitamine D3 est aussi conjuguée par UGT1A4 et UGT1A3 (PMID 24641623), et le CYP3A4 assure un catabolisme alternatif régulé de la vitamine D (PMID 22985909). Toutefois, ces valeurs de KM micromolaires dépassent largement les concentrations circulantes usuelles, rendant une saturation compétitive improbable, a fortiori avec un collyre ophtalmique peu absorbé. Aucune chélation ni toxicité additive (saignement, sérotonine, rein, foie) n'est établie.",
  "mechanism_en": "Ketotifen is cleared primarily via hepatic N-glucuronidation by UGT1A4 and UGT1A3 (PMID 10901693; expressed UGT1A4 KM ~59 µM for (R)- and 86 µM for (S)-ketotifen), alongside hepatic demethylation to active, non-sedating norketotifen (PMID 34410005), an oxidative route also linked in monographs to CYP3A4. Separately, 25-hydroxyvitamin D3 is conjugated by UGT1A4 and UGT1A3 (PMID 24641623), and CYP3A4 acts as an inducible alternative vitamin D catabolic and regulatory pathway (PMID 22985909). Because micromolar in vitro KM values far exceed typical circulating concentrations, competitive saturation is unlikely—and even less plausible with ophthalmic ketotifen drops due to minimal systemic exposure. No GI chelation or additive toxicity (bleeding, serotonin, renal, or hepatic) is established.",
  "clinical_evidence_fr": "La littérature humaine directe est quasi inexistante : un seul cas clinique publié associe le kétotifène et la vitamine D, décrivant chez un homme de 59 ans atteint de mastocytose systémique la normalisation d'une 1,25-dihydroxyvitamine D3 initialement basse parallèlement à la baisse de l'histamine et à l'amélioration osseuse sous kétotifène (PMID 2270775), ce qui reflète une rémission de la maladie plutôt qu'une interaction directe. Une revue systématique des interactions médicaments-vitamine D ne rapporte aucun signal impliquant le kétotifène (PMID 23307906). Côté efficacité adjuvante, la vitamine D3 a été étudiée dans l'urticaire chronique en ajout d'autres traitements (cétirizine, ranitidine, montélukast, n=42, tendance globale p=0,052 ; PMID 24507460) et dans une revue systématique de 2025 (11 études, 1 491 participants ; PMID 40745339), sans essai dédié combinant spécifiquement la vitamine D3 au kétotifène.",
  "clinical_evidence_en": "Direct human clinical evidence is virtually absent: only one PubMed case report co-mentions both agents, describing a 59-year-old man with systemic mastocytosis whose low baseline 1,25-dihydroxyvitamin D3 normalized alongside plasma/urine histamine and bone symptoms during ketotifen therapy (PMID 2270775)—reflecting disease-state improvement rather than a direct drug-supplement interaction. A systematic review of drug-vitamin D interactions reports no ketotifen signal (PMID 23307906). As separate adjunctive context, vitamin D3 was tested alongside triple therapy (cetirizine, ranitidine, montelukast; n=42, week-12 total USS trend p=0.052; PMID 24507460) and synthesized in a 2025 chronic urticaria systematic review (11 studies, 1,491 participants; PMID 40745339), but no randomized trial has specifically evaluated vitamin D3 combined with ketotifen.",
  "guidance_fr": "Discuter de cette association avec votre médecin ou votre pharmacien avant tout ajout ou ajustement, en précisant la forme de kétotifène utilisée (orale sur ordonnance ou ophtalmique) ainsi que l'ensemble des traitements et compléments pris simultanément. Ne modifier ni la posologie ni la durée du kétotifène sur la base de cette fiche. En cas d'affection allergique ou mastocytaire, demander au clinicien s'il est pertinent de contrôler le statut sanguin en 25(OH)D (notamment avant toute supplémentation prolongée ou à dose élevée) et la calcémie en cas de co-prescription exposant à une hypercalcémie (ex. diurétiques thiazidiques avec calcium, PMID 23307906). Signaler toute somnolence inhabituelle, symptôme digestif ou changement clinique au professionnel de santé. Aucune posologie individuelle n'est recommandée ici.",
  "guidance_en": "Discuss this combination with a physician or pharmacist before starting or adjusting either product, specifying the ketotifen formulation (prescription oral vs. ophthalmic) and all concurrent medications or supplements. Never modify ketotifen prescribing instructions based on this summary. In allergic or mast-cell conditions, ask your clinician whether checking baseline serum 25(OH)D is appropriate before prolonged supplementation, and whether calcium monitoring is warranted if taking medications that raise hypercalcemia risk (such as thiazide diuretics with calcium; PMID 23307906). Report any unexpected drowsiness, adverse symptoms, or clinical changes to your healthcare provider. This guidance is strictly for clinical discussion and provides no personal dosing advice.",
  "pmids": [
    "2270775",
    "10901693",
    "24641623",
    "22985909",
    "23307906",
    "34410005",
    "24507460",
    "40745339"
  ],
  "refs": [
    {
      "label": "Graves et al., 1990 (J Bone Miner Res) - Systemic mastocytosis, ketotifen & 1,25(OH)2D3",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2270775/"
    },
    {
      "label": "Breyer-Pfaff & Mey, 2000 (Drug Metab Dispos) - Ketotifen N-glucuronidation via UGT1A4/UGT1A3",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10901693/"
    },
    {
      "label": "Wang et al., 2014 (Endocrinology) - 25(OH)D3 glucuronidation via UGT1A4/UGT1A3",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24641623/"
    },
    {
      "label": "Wang et al., 2013 (J Steroid Biochem Mol Biol) - Interplay between vitamin D and CYP3A4",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22985909/"
    },
    {
      "label": "Robien et al., 2013 (Nutr Clin Pract) - Drug-vitamin D interactions systematic review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Siddiqui et al., 2025 (Eur J Med Res) - Chronic urticaria & vitamin D systematic review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40745339/"
    }
  ]
}
```