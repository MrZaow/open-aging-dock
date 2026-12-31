<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_bromocriptine_quick_release | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : vitamine D3 + bromocriptine (libération immédiate) / Vitamin D3 + bromocriptine (quick-release)

## Résumé (FR)
Recherche PubMed (bromocriptine × vitamine D/cholécalciférol/calcitriol ; bromocriptine × CYP3A4 × interaction). Aucun essai ni rapport d'interaction direct. Les rares données sont physiologiques et anciennes. **L'absence de données n'est pas une preuve de neutralité** ; le classement NEUTRAL, sévérité 1, reflète l'absence de signal, pas une innocuité démontrée. Bromocriptine : sujet à discuter avec le médecin.

## Summary (EN)
PubMed searches (bromocriptine x vitamin D/cholecalciferol/calcitriol; bromocriptine x CYP3A4 x interaction) found no direct trial or interaction report. The few data are physiological and old. **Absence of data is not proof of neutrality**; NEUTRAL, severity 1 reflects no signal, not demonstrated safety. Bromocriptine: discuss with the doctor.

## Sources lues / Sources read (résumés / abstracts)
- PMID 468984 (J Clin Endocrinol Metab 1979) : 15 acromegalic patients had elevated 1,25(OH)2-D (65 +/- 23 pg/ml) ; after 6 months of bromocriptine, 40 +/- 13 pg/ml (p<0.01). No vitamin D supplementation; effect likely linked to disease control.
- PMID 7230913 (Med Biol 1980) : hyperprolactinemic women; bromocriptine (and surgery) normalised prolactin without appreciable effect on 1,25(OH)2-D, PTH, calcium, phosphorus.
- PMID 17823618 (Can J Physiol Pharmacol 2007, narrative review, rats) : prolactin stimulates intestinal calcium transport, bromocriptine antagonizes it; effects not directly vitamin D-dependent.
- PMID 16480333 (2006) : an oncology regimen including vitamin D and bromocriptine (28 NSCLC patients) reported mostly grade 1-2 diarrhoea, nausea/vomiting, drowsiness; multi-drug combination, no interaction analysis; not usable as interaction evidence (not cited in the json block).

## Limites / Limits
- Titles of other hits (animal D3/vitamin A studies, case report 26921571, 2010 CKD review) not read in abstract; not used.
- No label (DailyMed) or database check done; no CYP3A4 hit specific to vitamin D. Mémoire, non vérifié : bromocriptine is a CYP3A4 substrate; vitamin D3 is not known as a notable CYP3A4 inhibitor (non vérifié).
- Evidence is old, small, surrogate (hormone levels), with no co-administration of vitamin D3.

## Bloc JSON
```json
{
 "id": "vitamin_d3_plus_bromocriptine_quick_release",
 "pair_a": "Vitamin D3",
 "pair_b": "Bromocriptine (quick-release)",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + bromocriptine (libération immédiate)",
 "name_en": "Vitamin D3 + bromocriptine (quick-release)",
 "subtitle_fr": "Aucune interaction cliniquement établie ; données humaines très limitées et anciennes",
 "subtitle_en": "No clinically established interaction; very limited, old human data",
 "verdict_fr": "Aucune interaction cliniquement démontrée n'a été trouvée dans PubMed ; cela reflète surtout l'absence de données, pas une preuve d'innocuité. Sévérité 1.",
 "verdict_en": "No clinically demonstrated interaction was found in PubMed; this mainly reflects a lack of data, not proof of safety. Severity 1.",
 "mechanism_fr": "Pas de mécanisme pharmacocinétique direct documenté dans les sources lues. Sur le plan physiologique, la prolactine (que la bromocriptine abaisse) stimule l'absorption intestinale du calcium chez le rat, sans dépendre directement de la vitamine D (PMID 17823618, revue). Chez des patients acromégales, la bromocriptine a fait baisser la 1,25(OH)2-vitamine D élevée, probablement via la maladie sous-jacente (PMID 468984).",
 "mechanism_en": "No direct pharmacokinetic mechanism is documented in the sources read. Physiologically, prolactin (which bromocriptine lowers) stimulates intestinal calcium absorption in rats, not directly vitamin D-dependent (PMID 17823618, review). In acromegalic patients, bromocriptine lowered elevated 1,25(OH)2-vitamin D, probably through the underlying disease (PMID 468984).",
 "clinical_evidence_fr": "Aucun essai ni rapport d'interaction direct trouvé. PMID 468984 : 15 patients acromégales, 1,25(OH)2-D3 de 65 à 40 pg/ml après 6 mois de bromocriptine (sans vitamine D administrée). PMID 7230913 : chez des femmes hyperprolactinémiques, la bromocriptine n'a pas modifié nettement les hormones calciotropes. Données anciennes (1979-1980), petits effectifs, sans co-administration de vitamine D3.",
 "clinical_evidence_en": "No direct trial or interaction report found. PMID 468984: 15 acromegalic patients, 1,25(OH)2-D3 fell from 65 to 40 pg/ml after 6 months of bromocriptine (no vitamin D given). PMID 7230913: in hyperprolactinemic women, bromocriptine had no appreciable effect on calciotropic hormones. Old data (1979-1980), small samples, no co-administration of vitamin D3.",
 "guidance_fr": "L'absence de données n'est pas une preuve de neutralité. Bromocriptine = médicament sur ordonnance : en parler avec le médecin ou le pharmacien avant toute association avec un complément, surtout en cas d'acromégalie, d'hyperprolactinémie ou de bilan phosphocalcique anormal.",
 "guidance_en": "Absence of data is not proof of neutrality. Bromocriptine is a prescription drug: discuss with the doctor or pharmacist before combining it with a supplement, especially with acromegaly, hyperprolactinemia or abnormal calcium/phosphate tests.",
 "pmids": [
  "468984",
  "7230913",
  "17823618"
 ],
 "refs": [
  {
   "label": "PubMed 468984",
   "url": "https://pubmed.ncbi.nlm.nih.gov/468984/"
  },
  {
   "label": "PubMed 7230913",
   "url": "https://pubmed.ncbi.nlm.nih.gov/7230913/"
  },
  {
   "label": "PubMed 17823618",
   "url": "https://pubmed.ncbi.nlm.nih.gov/17823618/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.