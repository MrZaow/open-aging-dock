<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_azithromycin_low_dose_anti_inflammatory_immunomo | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit : vitamine D3 + azithromycine (faible dose, usage anti-inflammatoire)

**Verdict : NEUTRAL (sévérité 1), par défaut.**

## Français
**Cadre.** Audit OTC×Rx. Pour l'azithromycine (médicament sur ordonnance), tout est à discuter avec le médecin ; aucun conseil de dose personnel n'est donné.

**Absence de données ≠ neutralité.** Aucune source lue ne démontre ni n'exclut une interaction entre vitamine D3 et azithromycine. « NEUTRAL » signifie ici « aucune interaction démontrée », pas « innocuité prouvée ».

**Ce qui a été lu (résumés PubMed) :**
- PMID 35418427 : protocole (sans résultats) d'un essai danois, 1-5 ans, azithromycine 10 mg/kg/j × 3 jours et vitamine D 2000 UI/j (+400 UI/j) randomisées indépendamment. Il ne teste pas l'interaction.
- PMID 22591294 : cohorte Medicaid, 5 jours d'azithromycine vs aucun antibiotique, décès cardiovasculaire HR 2,88 (IC95 % 1,79-4,63) ; faible risque absolu, plus marqué si risque cardiovasculaire élevé. Risque du médicament seul, observationnel.
- PMID 34976511 : essai COVID-19 ouvert (237 patients), hydroxychloroquine + azithromycine + zinc, vitamine D3 à dose non thérapeutique pour tous ; pas de comparateur pour la vitamine D3, aucune conclusion sur l'interaction.
- Un article rétracté a été écarté des références.

**Limites.** Aucun essai dédié à l'association ; données chez l'adulte en usage faible dose chronique non trouvées ; mécanisme d'interaction non établi dans les sources lues. Une recherche PubMed limitée (une vingtaine de résultats examinés par titre) n'est pas une revue systématique.

## English
**Framing.** OTC×Rx audit. Azithromycin is a prescription drug: discuss everything with the doctor; no personal dosing advice is given.

**Absence of data ≠ neutrality.** No source read shows or rules out an interaction between vitamin D3 and azithromycin. "NEUTRAL" here means "no demonstrated interaction", not "proven safe".

**What was read (PubMed abstracts):**
- PMID 35418427: results-free protocol of a Danish trial, ages 1-5, azithromycin 10 mg/kg/day x 3 days and vitamin D 2000 IU/day (+400 IU/day) randomised independently. It does not test the interaction.
- PMID 22591294: Medicaid cohort, 5 days of azithromycin vs no antibiotic, cardiovascular death HR 2.88 (95% CI 1.79-4.63); small absolute risk, larger with high cardiovascular risk. Drug-alone, observational risk.
- PMID 34976511: open-label COVID-19 trial (237 patients), hydroxychloroquine + azithromycin + zinc, non-therapeutic vitamin D3 for all; no vitamin D3 comparator, no conclusion on interaction.
- A retracted paper was left out of the references.

**Limits.** No trial dedicated to the combination; adult chronic low-dose data not found; no interaction mechanism established in the sources read. A limited PubMed search (about twenty hits screened by title) is not a systematic review.

## Fiche (bloc json)

```json
{
 "id": "vitamin_d3_plus_azithromycin_low_dose_anti_inflammatory_immunomo",
 "pair_a": "Vitamin D3",
 "pair_b": "Azithromycin (low-dose, anti-inflammatory/immunomodulatory use)",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + azithromycine (faible dose, usage anti-inflammatoire)",
 "name_en": "Vitamin D3 + azithromycin (low-dose, anti-inflammatory use)",
 "subtitle_fr": "Aucune interaction démontrée ; données humaines quasi absentes",
 "subtitle_en": "No demonstrated interaction; human data almost absent",
 "verdict_fr": "NEUTRE par défaut, faute de preuve d'interaction : ce n'est PAS une preuve d'innocuité. Aucun essai n'a testé spécifiquement l'association ; le risque propre à l'azithromycine (cardiaque) existe indépendamment de la vitamine D3.",
 "verdict_en": "NEUTRAL by default because no interaction has been shown: this is NOT proof of safety. No trial has specifically tested the combination; azithromycin's own (cardiac) risk exists independently of vitamin D3.",
 "mechanism_fr": "Aucun mécanisme d'interaction n'a été établi dans les sources lues. L'azithromycine est un macrolide dont l'usage chronique à faible dose est étudié pour ses effets anti-inflammatoires ; la vitamine D3 est étudiée pour la prévention des exacerbations respiratoires. Aucune source lue ne décrit d'effet de l'une sur l'autre.",
 "mechanism_en": "No interaction mechanism was established in the sources read. Azithromycin is a macrolide whose low-dose use is studied for anti-inflammatory effects; vitamin D3 is studied for preventing respiratory exacerbations. No source read describes an effect of one on the other.",
 "clinical_evidence_fr": "Un protocole d'essai danois (PMID 35418427) randomise de façon indépendante l'azithromycine (10 mg/kg/j pendant 3 jours) et la vitamine D (2000 UI/j en plus de 400 UI/j) chez des enfants de 1 à 5 ans hospitalisés pour épisodes de type asthme ; ce n'est qu'un protocole, sans résultats dans la source lue, et il n'évalue pas l'interaction. Une étude de cohorte Medicaid (PMID 22591294) a associé 5 jours d'azithromycine à un risque accru de décès cardiovasculaire (HR 2,88 ; IC95 % 1,79-4,63 vs aucun antibiotique), risque absolu faible mais plus marqué en cas de risque cardiovasculaire élevé ; il s'agit d'un risque du médicament seul. Un essai ouvert COVID-19 (PMID 34976511) associait hydroxychloroquine, azithromycine, zinc et vitamine D3 à dose non thérapeutique chez 237 patients, sans bras comparateur pour la vitamine D3 : il ne permet aucune conclusion sur l'interaction. Un article de 2024, rétracté, a été exclu.",
 "clinical_evidence_en": "A Danish trial protocol (PMID 35418427) independently randomises azithromycin (10 mg/kg/day for 3 days) and vitamin D (2000 IU/day on top of 400 IU/day) in children aged 1-5 hospitalised for asthma-like episodes; it is only a protocol, with no results in the source read, and does not assess the interaction. A Medicaid cohort (PMID 22591294) linked 5 days of azithromycin to higher cardiovascular death (HR 2.88; 95% CI 1.79-4.63 vs no antibiotic), a small absolute risk but larger in people at high cardiovascular risk; this is a risk of the drug alone. An open-label COVID-19 trial (PMID 34976511) combined hydroxychloroquine, azithromycin, zinc and non-therapeutic vitamin D3 in 237 patients with no comparator arm for vitamin D3: no conclusion on interaction is possible. A 2024 paper, retracted, was excluded.",
 "guidance_fr": "L'azithromycine est un médicament sur ordonnance : toute décision (prescription, durée, association avec un complément) est à discuter avec le médecin ou le pharmacien, qui connaît vos antécédents cardiaques et vos autres traitements. Signalez-lui la vitamine D3 que vous prenez. Ce document ne donne aucun conseil de dose personnel. L'absence de données n'est pas une preuve de neutralité.",
 "guidance_en": "Azithromycin is a prescription drug: any decision (prescription, duration, combining with a supplement) should be discussed with your doctor or pharmacist, who knows your cardiac history and other treatments. Tell them about any vitamin D3 you take. This document gives no personal dosing advice. Absence of data is not proof of neutrality.",
 "pmids": [
  "35418427",
  "22591294",
  "34976511"
 ],
 "refs": [
  {
   "label": "PMID 35418427",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35418427/"
  },
  {
   "label": "PMID 22591294",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22591294/"
  },
  {
   "label": "PMID 34976511",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34976511/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.