<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_etifoxine_non_benzodiazepine_anxiolytic | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Assessment
The combination **Vitamin D3 (cholecalciferol) + Etifoxine (non-benzodiazepine anxiolytic)** is classified as **NEUTRAL (severity 1/4)**. There is no clinical, pharmacokinetic (PK), or pharmacodynamic (PD) evidence demonstrating a harmful drug–supplement interaction or a verified pairwise clinical synergy in humans. Because etifoxine is a prescription-only medication associated with rare but serious idiosyncratic toxicities, all co-administration decisions remain strictly for **physician/pharmacist discussion only**.

### Pharmacokinetic Evaluation
- **Vitamin D3 pathways:** Cholecalciferol is a fat-soluble secosteroid converted in the liver to 25-hydroxyvitamin D mainly via `CYP2R1`, activated via `CYP27B1`, and catabolized via `CYP24A1` and `CYP3A4` (PMID 32911795; PMID 22985909). Active 1,25-dihydroxyvitamin D can also transcriptionally modulate `CYP3A4` expression through the vitamin D receptor (VDR), a mechanism discussed in drug–vitamin D interplay and `CYP3A4` pharmacogenetic reviews (PMID 22985909; PMID 35654576).
- **Etifoxine data gap:** Peer-reviewed human PK characterization of etifoxine remains limited (Owen et al., 2022; PMID 35524344). No human study shows that etifoxine induces or inhibits `CYP2R1`, `CYP27B1`, `CYP24A1`, or VDR, nor that cholecalciferol causes clinically relevant changes in etifoxine clearance or intestinal absorption (no chelation mechanism).
- **Indirect hepatic nuance:** Cholecalciferol requires hepatic 25-hydroxylation and bile-acid–mediated lipid absorption. In the rare event of drug-induced liver injury or cholestasis caused by etifoxine, vitamin D handling could theoretically be impaired indirectly, though standard-dose vitamin D3 itself is not hepatotoxic and does not trigger idiosyncratic hepatitis.

### Pharmacodynamic & Efficacy Evidence
- **Direct pair literature (preclinical only):** Searching PubMed and Europe PMC yields **zero human trials, PK interaction studies, or case reports** isolating vitamin D3 plus etifoxine. The sole direct hit, Gammoh et al. (2024; PMID 38396638), tested BALB/c mice for 7 days across groups including citalopram combined with ascorbic acid, vitamin D, and etifoxine prior to 8-hour restraint stress, reporting potentiated behavioral effects and modulation of brain ICAM-1, SIRT1, and nitric oxide. Because this study is non-human, short-term, and confounded by background citalopram and vitamin C, it **cannot justify a human `SYNERGY` verdict**.
- **Separate agent context:** In humans, etifoxine modulates GABA-A β2/β3 subunits and showed non-inferiority to alprazolam in generalized anxiety disorder with somatic symptoms (PMID 41763071). Although classically described as a TSPO/neurosteroid ligand (PMID 30204559; PMID 31308671), human PK modeling predicted a maximal free concentration of 0.31 nM after oral 50 mg three times daily versus a human brain TSPO `Ki` of 7.8 μM (95% CI 4.5–14.6 μM), questioning meaningful TSPO occupancy at clinical doses (PMID 35524344). Separately, vitamin D supplementation improved HAMA-14 anxiety scores in a 6-month RCT among vitamin D-deficient patients (β = −2.235, 95% CI −3.818 to −0.653, p = 0.006; PMID 32945627), while a systematic review of 20 RCTs (n = 2,256) found limited adjuvant evidence specifically for anxiety (PMID 35156551).
- **Additive toxicity check:** Vitamin D3 does not cause CNS depression, additive GABAergic sedation, serotonergic toxicity, bleeding risk, or acute hepatotoxicity at nutritional intake levels.

### Independent Rx Safety Context (Etifoxine)
Even without a direct interaction, clinicians carefully monitor etifoxine because of rare serious adverse reactions documented in French pharmacovigilance:
- **Acute hepatitis:** Moch et al. (2012; PMID 22633197) analyzed 18 cases (median onset 18 days, range 11–61 days; 15 cytolytic, 3 mixed), including 1 fulminant case requiring liver transplantation in a patient also exposed to lisinopril/hydrochlorothiazide.
- **Serious dermatological & GI events:** Cottin et al. (2016; PMID 26588183) reviewed 350 French reports (123 serious, 35%), documenting 24 severe toxidermias (DRESS, erythema multiforme, Stevens-Johnson syndrome), 34 liver disorders (25 acute hepatitis, 16 cytolytic), 16 reversible metrorrhagia cases, and 3 biopsy-proven microscopic colitis cases.

### Clinical Framing for Discussion
No personal dosing advice is given. Patients prescribed etifoxine should review any vitamin D3 supplement with their prescribing physician or pharmacist, avoid substituting supplements for prescribed therapy, and promptly seek medical evaluation if warning signs of hepatic injury, severe skin reaction, or persistent watery diarrhea occur. Older adults on polypharmacy may particularly benefit from coordinated medication and vitamin D status review (PMID 33920130).

```json
{
  "id": "vitamin_d3_plus_etifoxine_non_benzodiazepine_anxiolytic",
  "pair_a": "Vitamin D3",
  "pair_b": "Etifoxine (Non-Benzodiazepine Anxiolytic)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Étifoxine (anxiolytique non benzodiazépinique)",
  "name_en": "Vitamin D3 + Etifoxine (Non-Benzodiazepine Anxiolytic)",
  "subtitle_fr": "Aucune interaction clinique démontrée chez l'humain ; vigilance hépatique propre à l'étifoxine et avis médical requis.",
  "subtitle_en": "No demonstrated human clinical interaction; etifoxine carries independent hepatic risks requiring physician oversight.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) faute d'interaction pharmacocinétique ou pharmacodynamique cliniquement démontrée chez l'humain. La vitamine D3 (cholécalciférol) aux apports nutritionnels usuels ne majore ni la sédation ni les risques toxiques propres à l'étifoxine. Toutefois, aucune étude clinique dédiée n'a évalué directement cette paire chez l'humain ; la seule étude directe publiée (PMID 38396638) est préclinique chez la souris et confondue par le citalopram et la vitamine C, empêchant toute conclusion de synergie clinique. L'étifoxine étant un médicament de prescription associé à de rares atteintes hépatiques et cutanées graves, l'avis du médecin ou du pharmacien demeure indispensable.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4) because no clinically demonstrated pharmacokinetic or pharmacodynamic interaction exists in humans. Nutritional-range vitamin D3 (cholecalciferol) does not potentiate sedation or known toxicities of etifoxine. However, no dedicated human trial or drug-drug interaction study has evaluated this specific pair; the sole direct publication (PMID 38396638) is a mouse study confounded by citalopram and vitamin C, so it cannot establish human synergy. Because etifoxine is a prescription anxiolytic carrying independent rare but serious hepatic and cutaneous risks, review by a prescribing physician or pharmacist remains essential.",
  "mechanism_fr": "Pharmacocinétique : le cholécalciférol est un sécostéroïde liposoluble activé par hydroxylation hépatique (CYP2R1) puis rénale/extrarénale (CYP27B1), et catabolisé notamment via CYP24A1 et CYP3A4 (PMID 32911795 ; PMID 22985909). La vitamine D active module aussi transcriptionnellement CYP3A4 via le récepteur VDR. Les données publiées de pharmacocinétique humaine de l'étifoxine restent limitées (PMID 35524344), sans démonstration d'inhibition/induction clinique sur CYP2R1, CYP27B1 ou CYP24A1, ni chélation d'absorption. Pharmacodynamique : l'étifoxine agit sur les sous-unités β2/β3 des récepteurs GABA-A ; son occupation centrale de TSPO chez l'humain semble négligeable à 50 mg trois fois par jour (PMID 35524344). Aucune sédation additive, ni risque sérotoninergique ou hémorragique n'est attendu.",
  "mechanism_en": "Pharmacokinetics: cholecalciferol is a fat-soluble secosteroid activated by hepatic 25-hydroxylation (CYP2R1) and renal/extrarenal 1α-hydroxylation (CYP27B1), and inactivated partly via CYP24A1 and CYP3A4 (PMID 32911795; PMID 22985909). Active vitamin D also transcriptionally regulates CYP3A4 through VDR. Published human pharmacokinetic data for etifoxine remain limited (PMID 35524344), with no established clinical inhibition or induction of CYP2R1, CYP27B1, or CYP24A1 and no absorption chelation. Pharmacodynamics: etifoxine modulates GABA-A β2/β3 subunits, whereas central TSPO occupancy in humans appears too low at standard oral exposure (50 mg TID; PMID 35524344). No additive CNS sedation, serotonergic, or bleeding hazard is expected with vitamin D3.",
  "clinical_evidence_fr": "Aucune étude clinique randomisée, pharmacocinétique ou de pharmacovigilance humaine ne cible directement l'association vitamine D3 + étifoxine. La seule référence directe (Gammoh et al., 2024, PMID 38396638) est un modèle murin combinant vitamine C, vitamine D et étifoxine avec le citalopram pendant 7 jours avant contrainte aiguë ; ses résultats sur le temps d'immobilité, ICAM-1, SIRT1 et l'oxyde nitrique ne sont pas extrapolables à une synergie humaine. Par ailleurs, la correction d'une carence en vitamine D a amélioré des scores d'anxiété (HAMA-14, p = 0,006) dans un essai humain de 6 mois (PMID 32945627), avec des preuves adjuvantes jugées limitées en revue systématique (PMID 35156551). Côté sécurité, la pharmacovigilance française rapporte des hépatites aiguës cytolytiques ou mixtes et toxidermies graves sous étifoxine (PMID 22633197 ; PMID 26588183).",
  "clinical_evidence_en": "No human randomized trial, pharmacokinetic DDI study, or pharmacovigilance series directly evaluates vitamin D3 plus etifoxine alone. The only direct PubMed hit (Gammoh et al., 2024; PMID 38396638) is a 7-day mouse stress model combining ascorbic acid, vitamin D, and etifoxine with citalopram, assessing immobility, brain/serum ICAM-1, SIRT1, and nitric oxide; it cannot prove pairwise human synergy. Separately, a 6-month RCT in vitamin D-deficient patients reported improved HAMA-14 anxiety scores with vitamin D (β = −2.235, p = 0.006; PMID 32945627), and a systematic review of 20 RCTs noted limited adjuvant anxiety evidence (PMID 35156551). Independently, French pharmacovigilance documented rare acute hepatitis (median onset 18 days) and severe toxidermias with etifoxine (PMID 22633197; PMID 26588183).",
  "guidance_fr": "Discutez systématiquement de toute prise simultanée de vitamine D3 avec le médecin prescripteur ou le pharmacien avant d'initier, modifier ou arrêter un traitement par étifoxine. Aucun conseil posologique individuel n'est formulé ici. La vitamine D3 ne remplace jamais un anxiolytique prescrit et ne corrige pas une toxicité médicamenteuse. Un professionnel peut évaluer le statut en 25(OH)D si pertinent et surveiller les signaux d'alerte propres à l'étifoxine : ictère, urines foncées, nausées, fatigue marquée, douleur abdominale droite (hépatite aiguë), éruption cutanée sévère, fièvre ou diarrhée aqueuse persistante (colite microscopique). En cas de tels symptômes ou d'atteinte hépatique connue, un avis médical urgent s'impose (une hépatopathie cholestatique peut aussi altérer le métabolisme de la vitamine D).",
  "guidance_en": "Discuss any concurrent vitamin D3 supplementation with the prescribing physician or pharmacist before starting, adjusting, or stopping etifoxine. No personal dosing advice is provided here. Vitamin D3 must never replace prescribed anxiolytic therapy or be used to self-manage anxiety. A clinician may decide whether checking baseline 25(OH)D or monitoring liver safety is appropriate, and will advise watching for etifoxine-specific warning signs: jaundice, dark urine, nausea, severe fatigue, right-upper-quadrant pain (possible acute hepatitis), severe rash or fever (toxidermia/DRESS), or persistent watery diarrhea (microscopic colitis). Promptly report these symptoms to a physician; significant hepatic or cholestatic injury can also indirectly impair vitamin D handling.",
  "pmids": [
    "38396638",
    "35524344",
    "26588183",
    "22633197",
    "32911795",
    "22985909",
    "32945627",
    "35156551"
  ],
  "refs": [
    {
      "label": "Gammoh et al. (2024) — Int J Mol Sci (mouse model: Vit D/C + etifoxine + citalopram)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38396638/"
    },
    {
      "label": "Owen et al. (2022) — Br J Clin Pharmacol (human PK of etifoxine)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35524344/"
    },
    {
      "label": "Cottin et al. (2016) — Fundam Clin Pharmacol (French pharmacovigilance)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26588183/"
    },
    {
      "label": "Moch et al. (2012) — Clin Res Hepatol Gastroenterol (etifoxine hepatitis series)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22633197/"
    },
    {
      "label": "Wang et al. (2013) — J Steroid Biochem Mol Biol (vitamin D & CYP3A4)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22985909/"
    },
    {
      "label": "PubChem — Etifoxine (CID 135413553)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Etifoxine"
    }
  ]
}
```