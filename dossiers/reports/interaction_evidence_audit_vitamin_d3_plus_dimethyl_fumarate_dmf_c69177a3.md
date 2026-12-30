<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dimethyl_fumarate_dmf | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : vitamine D3 + fumarate de diméthyle (DMF)

**Type : NEUTRAL (gravité 1), niveau de preuve très faible.** L'absence de données n'est pas une preuve de neutralité. / *Absence of data is not proof of neutrality.*

## Méthode
Recherche PubMed (vitamine D, DMF, SEP) : 17 résultats ; 2 recherches complémentaires. Résumés lus pour les PMID cités. L'association ne figure pas dans atlas.json (seul du fumarate ferreux apparaît, hors sujet) ni dans backlog.json.

## Ce que disent les sources
- **31583427** : cohorte rétrospective, 194 patients SEP-RR sous DMF ; 38 % de lymphopénie ; facteurs de risque identifiés : IMC 25-30, âge, origine européenne, non-fumeur, ALC initial bas. La vitamine D a été examinée mais n'apparaît pas parmi les facteurs cités dans le résumé (détail des chiffres non lu : texte intégral non consulté).
- **30508646** : in vitro (cellules LAM) et xénogreffe de souris : synergie DMF + dérivés de la vitamine D (1,25D3, analogues) via VDR/Nrf2. Préclinique uniquement.
- **39287981** : cellules dendritiques tolérogènes (VitD3-tolDC) de patients SEP ; DMF les restaure ; effet additif chez la souris EAE. Mécanistique, pas un essai de supplémentation orale.
- **34163021** : PBMC de témoins et de patients SEP sous DMF répondent à la 25-OH vitamine D in vitro ; les résumés ne rapportent pas d'interaction clinique.
- **32878267** : revue/récit à un seul patient (auto-expérimentation) ; les auteurs précisent que leurs méthodes pourraient ne pas fonctionner pour d'autres. Aucune valeur probante.
- Lu mais non retenu : 42455201 (modèle murin, vitamine D et Nrf2, DMF comme contrôle positif) ; 12145434 (calcipotriol topique + esters d'acide fumarique, psoriasis, essai randomisé n=143 : analogue de la vitamine D, voie topique, hors association orale).

## Limites
Aucun essai de la combinaison ; pas de données pharmacocinétiques d'interaction trouvées ; texte intégral non lu ; recherche PubMed limitée. Le DMF est lié à la lymphopénie et à d'autres risques (non détaillés ici : mémoire, non vérifié). Gravité 1 reflète l'absence de signal, pas une garantie.

## Conduite
Discussion avec le médecin traitant ; aucune posologie personnelle suggérée.

---
# Audit: vitamin D3 + dimethyl fumarate (DMF)

**Type: NEUTRAL (severity 1), very low evidence.** Absence of data is not proof of neutrality or safety.

## Method
PubMed search (vitamin D, DMF, MS): 17 hits plus 2 follow-up searches. Abstracts read for each cited PMID. The pair is absent from atlas.json (only ferrous fumarate appears, unrelated) and backlog.json.

## What the sources say
- **31583427**: retrospective cohort, 194 RRMS patients on DMF; 38% lymphopenia; identified risk factors: BMI 25-30, older age, white ethnicity, non-smoking, low baseline ALC. Vitamin D was examined but is not among the factors named in the abstract (full text not read).
- **30508646**: in vitro (AML cells) and mouse xenograft: DMF + vitamin D derivatives synergize via VDR/Nrf2. Preclinical only.
- **39287981**: tolerogenic dendritic cells (VitD3-tolDCs) from MS patients; DMF restores them; additive effect in EAE mice. Mechanistic, not an oral supplementation trial.
- **34163021**: PBMCs from controls and DMF-treated MS patients respond to 25-OH vitamin D in vitro; no clinical interaction reported in the abstract.
- **32878267**: single-patient narrative (self-experimentation); the authors state it may not work for others. No evidentiary value.
- Read but not used: 42455201 (mouse model, vitamin D and Nrf2, DMF as positive control); 12145434 (topical calcipotriol + fumaric acid esters, psoriasis, randomized n=143: a vitamin D analogue, topical, not the oral combination).

## Limits
No trial of the combination; no pharmacokinetic interaction data found; full texts not read; PubMed search limited. DMF carries lymphopenia and other risks (not detailed here: from memory, unverified). Severity 1 reflects no signal found, not a guarantee.

## Guidance
Discuss with the treating doctor; no personal dosing advice.

```json
{
 "id": "vitamin_d3_plus_dimethyl_fumarate_dmf",
 "pair_a": "Vitamin D3",
 "pair_b": "Dimethyl Fumarate (DMF)",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + fumarate de diméthyle (DMF)",
 "name_en": "Vitamin D3 + dimethyl fumarate (DMF)",
 "subtitle_fr": "Aucune interaction cliniquement démontrée ; données humaines directes très pauvres",
 "subtitle_en": "No clinically demonstrated interaction; very sparse direct human data",
 "verdict_fr": "Aucune interaction pharmacologique ou clinique n'a été rapportée dans les résumés PubMed lus, mais il n'existe pas d'essai évaluant cette association : l'absence de données n'est pas une preuve de neutralité ni d'innocuité.",
 "verdict_en": "No pharmacological or clinical interaction was reported in the PubMed abstracts read, but no trial has evaluated this combination: absence of data is not proof of neutrality or safety.",
 "mechanism_fr": "Mécanismes distincts, sans voie métabolique commune démontrée dans les sources lues. En cellules de leucémie aiguë myéloïde (in vitro, souris), le DMF et des dérivés actifs de la vitamine D coopèrent pour activer les voies VDR et Nrf2 (PMID 30508646). Dans des cellules dendritiques tolérogènes de patients atteints de SEP, le DMF (in vitro ou in vivo) a restauré des propriétés altérées (PMID 39287981). Ce sont des données précliniques ou mécanistiques, non transposables en bénéfice ou en risque clinique.",
 "mechanism_en": "Distinct mechanisms, with no shared metabolic pathway shown in the sources read. In acute myeloid leukemia cells (in vitro, mouse xenograft), DMF and active vitamin D derivatives cooperated to activate VDR and Nrf2 signaling (PMID 30508646). In tolerogenic dendritic cells from people with MS, DMF (in vitro or in vivo) restored impaired properties (PMID 39287981). These are preclinical or mechanistic data that cannot be translated into clinical benefit or risk.",
 "clinical_evidence_fr": "Aucun essai randomisé ni étude d'interaction sur vitamine D3 + DMF n'a été trouvé dans PubMed (recherche limitée). Dans une cohorte rétrospective de 194 patients SEP-RR sous DMF, 38 % ont développé une lymphopénie ; la vitamine D figurait parmi les facteurs examinés, mais le résumé ne la cite pas parmi les facteurs de risque identifiés (PMID 31583427). Un récit de cas à un seul patient (auto-expérimentation, DMF + bupropion + SAMe + vitamine D3) ne permet aucune conclusion (PMID 32878267). Des PBMC de patients sous DMF ont répondu à la 25-OH vitamine D in vitro (PMID 34163021). Les données sur le calcipotriol topique (analogue, non la vitamine D3 orale) avec des esters d'acide fumarique dans le psoriasis ne concernent pas cette association.",
 "clinical_evidence_en": "No randomized trial or interaction study of vitamin D3 + DMF was found in PubMed (limited search). In a retrospective cohort of 194 RRMS patients on DMF, 38% developed lymphopenia; vitamin D levels were among the factors examined, but the abstract does not list it among the identified risk factors (PMID 31583427). A single-patient report (self-experimentation, DMF + bupropion + SAMe + vitamin D3) allows no conclusion (PMID 32878267). PBMCs from DMF-treated patients responded to 25-OH vitamin D in vitro (PMID 34163021). Data on topical calcipotriol (an analogue, not oral vitamin D3) with fumaric acid esters in psoriasis do not address this combination.",
 "guidance_fr": "Le DMF est un médicament sur ordonnance (surveillance des lymphocytes). Toute prise de vitamine D3 doit être discutée avec le médecin ou le neurologue qui suit le traitement, qui connaît la numération sanguine et le taux de 25-OH vitamine D. Aucun schéma posologique n'est proposé ici : cette fiche ne remplace pas un avis médical.",
 "guidance_en": "DMF is a prescription drug (lymphocyte monitoring). Any vitamin D3 use should be discussed with the doctor or neurologist managing the treatment, who knows the blood counts and 25-OH vitamin D level. No dosing scheme is proposed here: this card does not replace medical advice.",
 "pmids": [
  "31583427",
  "30508646",
  "39287981",
  "34163021",
  "32878267"
 ],
 "refs": [
  {
   "label": "31583427",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31583427/"
  },
  {
   "label": "30508646",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30508646/"
  },
  {
   "label": "39287981",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39287981/"
  },
  {
   "label": "34163021",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34163021/"
  },
  {
   "label": "32878267",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32878267/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
