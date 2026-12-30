<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_memantine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Verdict: NEUTRAL (Severity 1/4)

No direct pharmacokinetic (PK) or clinically established adverse pharmacodynamic (PD) interaction is documented between **vitamin D3 (cholecalciferol)** and **memantine** (Rx NMDA receptor antagonist). While a multi-target neuroprotective **synergy hypothesis** has been explored in Alzheimer's disease (AD) and preclinical neurology models, human clinical evidence remains insufficient to classify this pairing as confirmed `SYNERGY`.

### 1. Pharmacokinetic Assessment (CYP450, Transporters, Renal pH)
- **Hepatic enzymes**: Per FDA-approved memantine prescribing information, memantine undergoes minimal hepatic metabolism and causes little to no inhibition of CYP1A2, CYP2A6, CYP2C9, CYP2D6, CYP2E1, or CYP3A4. Cholecalciferol (hydroxylated via CYP2R1 and renal CYP27B1) is not a clinically relevant CYP inhibitor/inducer affecting memantine exposure.
- **Renal elimination & urine pH**: Memantine is excreted predominantly unchanged in urine via active organic cation tubular secretion and pH-dependent tubular reabsorption. In a randomized four-period crossover study in 12 healthy male volunteers receiving 10 mg/day memantine for 43 days (PMID 9862242), renal clearance was **7–10-fold higher under acidic urine** (median 210.2–218.7 mL/min) than under **alkaline urine** (19.4–30.5 mL/min; p < 0.05), with 5.7–7.4-fold higher 24-hour urinary excretion. Cholecalciferol itself does not alkalinize urine and is not an organic cation transporter (OCT2) substrate.
- **Indirect calcium/renal consideration**: Excessive, unmonitored vitamin D3 intake can produce hypercalcemia, hypercalciuria, or renal injury, which could indirectly alter clearance of renally eliminated drugs such as memantine. Plain cholecalciferol should also be distinguished from OTC alkalinizing salts (e.g., sodium bicarbonate, certain antacids or citrate-containing mineral formulas).

### 2. Pharmacodynamic & Human Clinical Evidence
- **Pre-post pilot study (PMID 22960436, 2012)**: Among 43 newly diagnosed AD outpatients (mean 84.7 ± 6.3 years; 65.1% women) treated for ~6 months, patients receiving memantine plus vitamin D (**n = 8**) showed a +4.0 ± 3.7 MMSE gain (p = 0.034), compared with 0.0 ± 1.8 for memantine alone (n = 18; p = 0.891) and -0.6 ± 3.1 for vitamin D alone (n = 17; p = 0.504); adjusted interaction p = 0.001. Critical limitations: non-randomized, open-label, no placebo, and very small combination arm.
- **AD-IDEA randomized controlled trial (PMID 22014101; NCT01409694)**: Designed as a unicenter, double-blind, placebo-controlled trial in moderate ADRD with 25(OH)D < 30 ng/mL (memantine 20 mg/day plus cholecalciferol 100,000 IU every 4 weeks vs placebo for 24 weeks; primary endpoint ADAS-cog; planned n = 120). ClinicalTrials.gov lists NCT01409694 as **Completed (January 2016)** with **actual enrollment of 90**, **no posted results (`hasResults: false`)**, and no peer-reviewed primary outcome publication located on PubMed—a major evidence gap.
- **Exposed/unexposed cohort pilot (PMID 28042052, 2018)**: In 58 AD patients (mean 82.9 ± 5.0 years) followed 6 months, memantine-associated MMSE improvement appeared only in the small subgroup who were non-deficient at baseline and developed vitamin D deficiency (25(OH)D ≤ 25 nM) at month 6 (p = 0.039; β = 8.8, p = 0.044)—not in persistently vitamin D-replete patients, failing to replicate simple additive synergy.
- **Systematic review (PMID 36569670, 2022)**: Evaluating 24 AD publications (including 5 RCTs and 1 pilot study), authors concluded most RCTs showed no significant cognitive benefit from vitamin D supplementation and that overall evidence remains insufficient.
- **Other clinical & preclinical signals**: A 2025 migraine prevention network meta-analysis (PMID 40978493) evaluated memantine and vitamin D3 separately as monotherapies, not in combination. In vitro cortical neuron cultures demonstrated synergistic axonal protection against amyloid-beta and glutamate (PMID 24011542), and mouse models suggest potential benefit for gait in vitamin D-deprived APP/PS1 mice (PMID 34958027) and motor/non-motor symptoms in harmaline-induced essential tremor (PMID 41191052); these remain strictly preclinical.

### 3. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Because memantine is a prescription drug, patients should **discuss vitamin D3 supplementation and deficiency screening exclusively with their prescribing physician or pharmacist** rather than self-adjusting doses. Routine care typically considers serum 25(OH)D, calcium, and renal function before using higher-dose vitamin D3, and reviews co-medications or OTC products capable of alkalinizing urine.

```json
{
  "id": "vitamin_d3_plus_memantine",
  "pair_a": "Vitamin D3",
  "pair_b": "Memantine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Mémantine",
  "name_en": "Vitamin D3 + Memantine",
  "subtitle_fr": "Aucune interaction pharmacocinétique établie ; synergie neuroprotectrice exploratoire non confirmée par essai randomisé.",
  "subtitle_en": "No established pharmacokinetic interaction; exploratory neuroprotective synergy remains unconfirmed by RCT evidence.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucune interaction pharmacocinétique ni pharmacodynamique défavorable directe n'est documentée entre la vitamine D3 (cholécalciférol) et la mémantine aux apports usuels. La mémantine n'est pas métabolisée de façon notable par les CYP450 et la vitamine D3 n'alcalinise pas les urines. L'hypothèse d'une synergie neuroprotectrice cognitive repose sur un petit pilote non randomisé (n=8 sous bithérapie) et des données précliniques, tandis que l'essai randomisé AD-IDEA (NCT01409694, terminé en 2016) n'a pas publié de résultats primaires.",
  "verdict_en": "Classified NEUTRAL (severity 1/4). No direct pharmacokinetic or adverse pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and memantine at routine intakes. Memantine undergoes minimal hepatic CYP450 metabolism, and cholecalciferol does not alkalinize urine. Although a synergistic neuroprotective hypothesis has been proposed from a small non-randomized pilot (n=8 combination arm) and preclinical models, the double-blind AD-IDEA randomized trial (NCT01409694, completed January 2016) has posted no results and has no peer-reviewed primary outcome publication.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la mémantine subit un métabolisme hépatique minimal et n'inhibe pas significativement CYP1A2, 2A6, 2C9, 2D6, 2E1 ni 3A4. Elle est éliminée majoritairement sous forme inchangée par voie rénale (sécrétion tubulaire cationique et réabsorption pH-dépendante : clairance 7 à 10 fois plus élevée en urine acide qu'en urine alcaline, PMID 9862242). Le cholécalciférol (hydroxylé via CYP2R1/CYP27B1) n'est ni un modulateur CYP cliniquement pertinent pour la mémantine, ni un alcalinisant urinaire, ni un substrat cationique rénal. Sur le plan pharmacodynamique, l'antagonisme NMDA de la mémantine et les effets neurostéroïdes de la vitamine D (homéostasie calcique, stress oxydatif, inflammation) protègent de façon synergique les axones in vitro (PMID 24011542), mais un excès de vitamine D3 peut induire hypercalcémie et atteinte rénale.",
  "mechanism_en": "Pharmacokinetically, memantine undergoes minimal hepatic metabolism and produces little to no inhibition of CYP1A2, 2A6, 2C9, 2D6, 2E1, or 3A4. It is excreted predominantly unchanged in urine via renal organic cation tubular secretion and pH-dependent reabsorption (7- to 10-fold higher clearance in acidic versus alkaline urine; PMID 9862242). Cholecalciferol (activated via CYP2R1 and CYP27B1) is neither a clinically relevant CYP modulator of memantine, a urinary alkalinizer, nor a competing organic cation. Pharmacodynamically, memantine's low-affinity NMDA antagonism and vitamin D's neurosteroid actions (calcium homeostasis, antioxidant, and anti-inflammatory signaling) synergistically reduce axonal degeneration in vitro (PMID 24011542). However, excessive vitamin D3 intake can trigger hypercalcemia and renal injury, indirectly affecting renally cleared drugs.",
  "clinical_evidence_fr": "L'essai pilote pré-post (PMID 22960436 ; n=43 patients Alzheimer, 6 mois) a observé un gain de MMSE de +4,0 ± 3,7 points (p=0,034) sous mémantine + vitamine D (n=8), contre 0,0 ± 1,8 sous mémantine seule et -0,6 ± 3,1 sous vitamine D seule (interaction p=0,001), mais ce signal reste très fragile (petit effectif, non randomisé, ouvert). Le protocole AD-IDEA (PMID 22014101 ; NCT01409694, mémantine 20 mg/j + cholécalciférol 100 000 UI/4 semaines vs placebo, 24 semaines, n=120 prévus) figure comme terminé en janvier 2016 (n=90 inclus) sans résultats publiés. Une cohorte pilote (PMID 28042052 ; n=58) n'a montré d'amélioration MMSE sous mémantine que dans un petit sous-groupe développant une carence incidente (β=8,8, p=0,044). Une revue systématique de 2022 (PMID 36569670) conclut à des preuves insuffisantes, et les modèles murins (PMID 34958027, 41191052) restent précliniques.",
  "clinical_evidence_en": "A 6-month pre-post pilot study in Alzheimer disease (PMID 22960436; n=43) reported a +4.0 ± 3.7 MMSE gain (p=0.034) with memantine plus vitamin D (n=8) versus 0.0 ± 1.8 for memantine alone and -0.6 ± 3.1 for vitamin D alone (interaction p=0.001); however, the tiny sample, open-label design, and lack of randomization introduce substantial bias. The randomized double-blind AD-IDEA trial protocol (PMID 22014101; NCT01409694; memantine 20 mg/day plus cholecalciferol 100,000 IU every 4 weeks vs placebo for 24 weeks; planned n=120) is listed as completed in January 2016 (n=90 enrolled) with no posted results or published primary outcomes. A cohort pilot (PMID 28042052; n=58) found memantine-linked MMSE gains only with incident deficiency (β=8.8, p=0.044), not replete status. A 2022 systematic review (PMID 36569670) found insufficient evidence, and mouse data (PMID 34958027, 41191052) remain preclinical.",
  "guidance_fr": "La mémantine est un médicament sur ordonnance : toute question sur l'association ou la correction d'une carence en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (aucune recommandation posologique individuelle). Ne pas initier, modifier ni arrêter la mémantine ni prendre de fortes doses de vitamine D3 sans avis médical. En pratique clinique, il est pertinent d'aborder le bilan biologique (25-OH vitamine D, calcémie, fonction rénale) avec l'équipe soignante, car l'élimination de la mémantine est rénale et une hypercalcémie liée à un excès de vitamine D3 peut fragiliser le rein. Distinguer le cholécalciférol simple des sels alcalinisants (bicarbonate de sodium, certains antiacides ou citrates), susceptibles d'alcaliniser les urines et d'augmenter l'exposition à la mémantine.",
  "guidance_en": "Memantine is a prescription medication; combining it with vitamin D3 or correcting vitamin D deficiency should be discussed exclusively with the prescribing physician or pharmacist (not personal dosing advice). Do not start, adjust, or stop memantine, and avoid high-dose vitamin D3 supplementation without medical supervision. Clinicians commonly evaluate serum 25(OH)D, calcium, and renal function before and during supplementation, because memantine is cleared renally and excessive vitamin D3 can cause hypercalcemia, hypercalciuria, or kidney injury. Also distinguish plain cholecalciferol from urinary alkalinizing agents or supplements (such as sodium bicarbonate, certain antacids, or high citrate loads), which can raise urine pH and markedly slow memantine elimination.",
  "pmids": [
    "22960436",
    "22014101",
    "28042052",
    "36569670",
    "24011542",
    "34958027",
    "41191052",
    "9862242"
  ],
  "refs": [
    {
      "label": "Annweiler et al. (2012) - Cogn Behav Neurol pilot (PMID 22960436)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22960436/"
    },
    {
      "label": "Annweiler et al. (2011) - AD-IDEA RCT protocol (PMID 22014101)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22014101/"
    },
    {
      "label": "ClinicalTrials.gov - NCT01409694 (AD-IDEA, completed, no results)",
      "url": "https://clinicaltrials.gov/study/NCT01409694"
    },
    {
      "label": "Lemire et al. (2018) - AD cohort pilot (PMID 28042052)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28042052/"
    },
    {
      "label": "Chakkera et al. (2022) - AD systematic review (PMID 36569670)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36569670/"
    },
    {
      "label": "Freudenthaler et al. (1998) - Memantine urine pH PK (PMID 9862242)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9862242/"
    }
  ]
}
```