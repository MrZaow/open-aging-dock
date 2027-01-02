<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_rebamipide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Rebamipide (OTC x Rx)

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (benign / theoretical only; direct human co-administration gap disclosed)

### 1. Executive Evidence Summary
No dedicated human pharmacokinetic drug-drug interaction (DDI) study, randomized controlled trial (RCT), observational safety signal, or case report evaluating co-administered cholecalciferol (vitamin D3) and oral rebamipide was identified in PubMed. A targeted PubMed search returned only one record mentioning both agents (PMID 31726891), a narrative review on osteoarthritis that lists vitamin D (clinical trial support) and rebamipide (preclinical evidence only) separately rather than in combination. Neither a clinical interaction hazard nor human clinical synergy can be claimed.

### 2. Pharmacokinetic Evaluation
- **Hepatic CYP450 Metabolism & Inhibition (Low Risk):** In human liver microsomes and cDNA-expressed CYP systems, rebamipide undergoes limited hydroxylation (mainly 8-hydroxylation, Km 1.35 mM) mediated exclusively by **CYP3A4** (PMID 12162853). Crucially, CYP3A4 accounts for only a slight fraction of total rebamipide elimination in humans, and rebamipide showed **no inhibitory effect** on CYP1A2, CYP2C9, CYP2C19, CYP2D6, CYP2E1, or CYP3A4 (PMID 12162853).
- **VDR Nuclear Receptor Crosstalk (Theoretical Only):** Active calcitriol activates VDR and crosstalks with PXR/CAR to regulate CYP3A4, SULT2A1, CYP7A1, MDR1/P-gp, MRPs, and renal OAT3 (PMID 35650371). In Caco-2 cells, rebamipide efflux is mediated by P-gp and MRPs, with compensatory MRP transport preserving efflux when P-gp activity decreases under IL-6 (PMID 27557477). However, in 30 healthy male volunteers given a single 100 mg oral tablet (Cmax ~218-221 ng/mL, Tmax ~2.1 h, t1/2 ~1.9-2.0 h), *ABCB1* polymorphisms (2677 G/T, 3435 C/T) did **not** significantly alter rebamipide AUC or Cmax (PMID 20110013). Clinically meaningful VDR-driven PK modulation by standard OTC cholecalciferol is unsubstantiated.
- **GI Absorption & Food Timing (Minor Practical Note):** Rebamipide exhibits low permeability and extensive GI mucus binding (regional absorption: jejunum > ileum > duodenum > colon). PBPK modeling (GastroPlus) indicates somewhat reduced rebamipide absorption in the fed state (PMID 32615260), whereas lipophilic vitamin D3 is commonly taken with meals. No human trial has tested whether co-ingestion affects bioavailability.

### 3. Pharmacodynamic & Safety Profile
- **No Drug-Vitamin D Interaction Signal:** A systematic review of 109 human drug-vitamin D interaction reports (PMID 23307906) flags CYP3A4-related interactions (e.g., atorvastatin) and hypercalcemia with **thiazide diuretics plus calcium and vitamin D** (older adults, renal impairment, hyperparathyroidism), but reports no signal involving rebamipide.
- **Tolerability & Non-Overlapping Toxicity:** An umbrella review of 11 meta-analyses (88 primary studies, PMID 41599742) confirms rebamipide's adjunctive GI efficacy (e.g., *H. pylori* eradication OR 1.76, NSAID-induced mucosal injury OR 2.72, post-ESD ulcer healing OR 2.28, dyspepsia OR 2.95) and favorable tolerability. No overlapping bleeding, serotonergic, hepatic, renal, QTc, or hypercalcemic toxicity is identified with cholecalciferol.
- **Synergy Assessment:** Despite separate preclinical/clinical interest around mucosal barrier integrity or osteoarthritis (PMID 31726891), no human trial evaluates combined dosing; claiming `SYNERGY` would be unjustified.

### 4. Clinical Guidance (Physician/Pharmacist Discussion Only)
- Because rebamipide is a prescription medication, any addition or adjustment of vitamin D3 should be discussed with a **physician or pharmacist** (never self-directed dosing advice).
- Review the **complete medication list** rather than rebamipide alone: co-prescribed NSAIDs, PPIs, thiazide diuretics, or calcium supplements alongside vitamin D drive actual monitoring needs (serum 25(OH)D and calcium in at-risk patients, PMID 23307906).
- Meal-timing preferences may be reviewed with the clinician or pharmacist given modeled fed-state effects for rebamipide (PMID 32615260).

### 5. Verified PubMed PMIDs
Live-verified via NCBI PubMed `esummary.fcgi`: 31726891, 12162853, 20110013, 27557477, 32615260, 23307906, 35650371, 41599742.

```json
{
  "id": "vitamin_d3_plus_rebamipide",
  "pair_a": "Vitamin D3",
  "pair_b": "Rebamipide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Rébamipide",
  "name_en": "Vitamin D3 + Rebamipide",
  "subtitle_fr": "Aucune interaction clinique rapportée ; pas d'essai humain dédié évaluant leur association ni de signal CYP3A4 pertinent",
  "subtitle_en": "No reported clinical interaction; no dedicated human co-administration trial and no relevant CYP3A4 inhibition signal",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique cliniquement démontrée n'a été identifiée chez l'humain entre la vitamine D3 (cholécalciférol, OTC) et le rébamipide (protecteur muqueux sur ordonnance). Le rébamipide n'inhibe pas les principaux cytochromes P450 (CYP1A2, 2C9, 2C19, 2D6, 2E1, 3A4) et le CYP3A4 ne contribue que faiblement à son élimination. Aucune synergie thérapeutique n'est non plus prouvée chez l'humain. Comme pour tout médicament de prescription, l'association doit être validée avec le médecin ou le pharmacien.",
  "verdict_en": "No clinically demonstrated pharmacokinetic or pharmacodynamic interaction has been identified in humans between vitamin D3 (cholecalciferol, OTC) and rebamipide (prescription mucoprotective agent). Rebamipide does not inhibit major cytochrome P450 enzymes (CYP1A2, 2C9, 2C19, 2D6, 2E1, or 3A4), and CYP3A4 plays only a minor role in its overall elimination. Conversely, no human clinical synergy is established for the combination. As with any prescription drug, concomitant use should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "In vitro sur microsomes hépatiques humains, l'hydroxylation (majoritairement 8-hydroxylation) du rébamipide dépend uniquement du CYP3A4, mais cette voie reste mineure dans sa clairance globale ; le rébamipide n'inhibe aucun CYP majeur (PMID 12162853). Le calcitriol (métabolite actif de la vitamine D3) active le récepteur nucléaire VDR, qui dialogue avec PXR/CAR pour réguler CYP3A4, MDR1/P-gp, les MRP et OAT3 (PMID 35650371). Or, si le rébamipide est un substrat d'efflux P-gp/MRP dans les cellules Caco-2 (PMID 27557477), les polymorphismes ABCB1 ne modifient pas son exposition orale chez l'humain (PMID 20110013). Enfin, un modèle PBPK suggère une absorption du rébamipide légèrement moindre à l'état postprandial (liaison au mucus GI), tandis que la vitamine D3 liposoluble est habituellement prise au repas (PMID 32615260).",
  "mechanism_en": "In human liver microsomes, rebamipide hydroxylation (primarily 8-hydroxylation) is catalyzed solely by CYP3A4, yet this pathway represents only a slight fraction of total elimination; rebamipide does not inhibit CYP1A2, 2C9, 2C19, 2D6, 2E1, or 3A4 (PMID 12162853). Active calcitriol binds VDR and crosstalks with PXR/CAR to regulate CYP3A4, MDR1/P-gp, MRPs, and renal OAT3 (PMID 35650371). Although rebamipide shows P-gp- and MRP-mediated efflux in Caco-2 cells (PMID 27557477), ABCB1 genetic polymorphisms did not significantly alter oral exposure in healthy volunteers (PMID 20110013). Separately, PBPK modeling indicates extensive GI mucus binding and somewhat reduced rebamipide absorption in the fed state, whereas fat-soluble vitamin D3 is commonly taken with meals (PMID 32615260).",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé, étude pharmacocinétique humaine ni rapport de cas d'interaction n'évalue directement la co-administration vitamine D3 + rébamipide. Une recherche PubMed croisant les deux molécules ne retourne qu'une revue narrative sur l'arthrose (PMID 31726891) qui les cite séparément (données cliniques pour la vitamine D, précliniques uniquement pour le rébamipide). La revue systématique des interactions médicaments–vitamine D (109 publications humaines, PMID 23307906) ne signale aucun risque lié au rébamipide. Par ailleurs, une revue parapluie récente (11 méta-analyses, 88 études primaires, PMID 41599742) confirme l'efficacité gastro-intestinale et la bonne tolérance du rébamipide, sans signal de toxicité recoupant celle du cholécalciférol (ex. hypercalcémie, saignement ou atteinte rénale).",
  "clinical_evidence_en": "No randomized controlled trial, human pharmacokinetic DDI study, or case report directly evaluates vitamin D3 co-administered with rebamipide. A targeted PubMed search returns only one narrative review on osteoarthritis (PMID 31726891), which mentions vitamin D (clinical trial support) and rebamipide (preclinical evidence only) separately rather than together. A systematic review of human drug–vitamin D interactions (109 unique reports, PMID 23307906) identifies no signal involving rebamipide. An umbrella review of 11 meta-analyses (88 primary studies, PMID 41599742) supports rebamipide's gastrointestinal efficacy and favorable tolerability, with no overlapping toxicity signal with cholecalciferol (such as hypercalcemia, bleeding, or renal/hepatic injury).",
  "guidance_fr": "Cette association relevant d'un médicament de prescription (rébamipide), discutez systématiquement de tout ajout ou ajustement de vitamine D3 avec votre médecin ou pharmacien. Aucun espacement strict n'est imposé par une interaction clinique prouvée ; toutefois, un professionnel pourra prendre en compte le schéma repas/à jeun des deux produits (le rébamipide pouvant être légèrement moins absorbé au repas, la vitamine D3 étant mieux absorbée avec des lipides). Vérifiez surtout les co-traitements fréquemment associés au rébamipide (ex. AINS, IPP, diurétiques thiazidiques ou suppléments de calcium), car ce sont eux — notamment thiazidiques + calcium/vitamine D chez le sujet âgé ou insuffisant rénal — qui justifient un suivi clinique ou biologique (25(OH)D, calcémie). Ne modifiez pas une prescription sans avis médical.",
  "guidance_en": "Because rebamipide is a prescription medication, always discuss adding or adjusting vitamin D3 supplementation with your physician or pharmacist rather than self-managing dosing. No strict dose separation is mandated by proven clinical DDI data; however, clinicians may note practical meal-timing tendencies (slightly lower fed-state absorption modeled for rebamipide versus fat-assisted absorption for vitamin D3). Review concomitant medications commonly co-prescribed alongside rebamipide—such as NSAIDs, PPIs, thiazide diuretics, or calcium—since those agents (e.g., thiazides combined with calcium and vitamin D in older adults or renal impairment) drive actual monitoring needs such as serum 25(OH)D and calcium. Do not alter prescribed therapy without medical advice.",
  "pmids": [
    "31726891",
    "12162853",
    "20110013",
    "27557477",
    "32615260",
    "23307906",
    "35650371",
    "41599742"
  ],
  "refs": [
    {
      "label": "PubMed 31726891 — Systemic drugs with impact on osteoarthritis (Drug Metab Rev, 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31726891/"
    },
    {
      "label": "PubMed 12162853 — CYP450 metabolism of rebamipide in human liver (Xenobiotica, 2002)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12162853/"
    },
    {
      "label": "PubMed 20110013 — Rebamipide 100 mg PK & ABCB1 polymorphisms (Clin Ther, 2009)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20110013/"
    },
    {
      "label": "PubMed 32615260 — Rebamipide mucus binding & fed-state PK (Eur J Pharm Sci, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32615260/"
    },
    {
      "label": "PubMed 23307906 — Drug-vitamin D interactions systematic review (Nutr Clin Pract, 2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "PubMed 35650371 — VDR nuclear receptor crosstalk, CYP3A4 & transporters (AAPS J, 2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35650371/"
    }
  ]
}
```