<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_dipyridamole | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction : créatine monohydrate + dipyridamole (OTC×Rx)

**Verdict : NEUTRAL (sévérité 1), par défaut faute de données.** / **Verdict: NEUTRAL (severity 1), by default for lack of data.**

## Méthode
Recherches PubMed (« creatine AND dipyridamole », 44 résultats ; titres des 20 premiers examinés) et sur la sécurité de la créatine. Les résultats concernent surtout la créatine kinase (diagnostic cardiaque, imagerie) ou des sujets sans rapport. Deux résumés ont été lus en entier : PMID 25702084 et PMID 28615996.

## Ce que disent les sources
- **PMID 25702084** (souris, test de suspension par la queue) : l'effet de type antidépresseur de la créatine dépend des récepteurs A1 et A2A de l'adénosine ; des doses sous-efficaces de créatine associées au dipyridamole (inhibiteur du transporteur d'adénosine, voie icv) ont produit un effet synergique. Modèle animal, critère comportemental ; aucune donnée humaine ni de sécurité.
- **PMID 28615996** (position de l'ISSN) : la supplémentation en créatine est décrite comme sûre et bien tolérée chez les personnes en bonne santé et dans diverses populations de patients, jusqu'à 30 g/jour pendant 5 ans dans les études citées. Le résumé ne mentionne pas le dipyridamole ni les antiplaquettaires.

## Conclusion
Aucune interaction humaine documentée n'a été trouvée. **L'absence de données n'est pas une preuve de neutralité** : l'association n'a simplement pas été étudiée chez l'humain. Le lien mécanistique (adénosine) vient d'un modèle murin et reste hypothétique. Cadre « à discuter avec le médecin » : toute personne sous dipyridamole prescrit devrait parler de ses compléments à son médecin ou pharmacien. Aucun conseil de dose personnel.

## English summary
No human study of creatine plus dipyridamole was found. **Absence of data is not proof of neutrality**: the combination has simply not been studied in humans. The only link is a mouse study (PMID 25702084) showing synergy of subeffective creatine with dipyridamole on a behavioural endpoint via adenosine receptors, not transferable to humans. The ISSN position stand (PMID 28615996) reports good tolerability of creatine alone but does not cover dipyridamole. Anyone on prescribed dipyridamole should discuss supplements with their doctor or pharmacist. No personal dosing advice.

## Non vérifié / Not verified
Le mécanisme du dipyridamole (inhibition du transport de l'adénosine, effet antiplaquettaire) vient de la pharmacologie générale (mémoire, non vérifié). Les résumés complets des autres résultats de recherche n'ont pas été lus ; la recherche n'était pas une revue systématique. / Dipyridamole's mechanism is from general pharmacology (memory, not verified). Other search hits were screened by title only; the search was not a systematic review.

## Bloc JSON
```json
{
 "id": "creatine_monohydrate_plus_dipyridamole",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Dipyridamole",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + dipyridamole",
 "name_en": "Creatine monohydrate + dipyridamole",
 "subtitle_fr": "Aucune interaction humaine documentée ; absence de données, pas preuve d'innocuité",
 "subtitle_en": "No documented human interaction; absence of data, not proof of safety",
 "verdict_fr": "Aucune étude humaine sur l'association n'a été trouvée sur PubMed. Classée NEUTRE par défaut (sévérité 1), sans que cela prouve l'absence d'interaction.",
 "verdict_en": "No human study of the combination was found on PubMed. Classified NEUTRAL by default (severity 1), which does not prove the absence of an interaction.",
 "mechanism_fr": "Le dipyridamole inhibe le transport de l'adénosine (information de pharmacologie générale, mémoire, non vérifiée). Chez la souris, la créatine produit un effet de type antidépresseur via les récepteurs A1 et A2A de l'adénosine, et des doses sous-efficaces de créatine associées au dipyridamole (voie intracérébroventriculaire) ont eu un effet synergique dans ce test (PMID 25702084). Il s'agit d'un modèle animal, non transposable à l'humain.",
 "mechanism_en": "Dipyridamole inhibits adenosine transport (general pharmacology, from memory, not verified). In mice, creatine produced an antidepressant-like effect via adenosine A1 and A2A receptors, and subeffective creatine combined with dipyridamole (intracerebroventricular) acted synergistically in that test (PMID 25702084). This is an animal model and cannot be extrapolated to humans.",
 "clinical_evidence_fr": "Aucun essai ni série de cas humain sur créatine + dipyridamole n'a été identifié (recherche PubMed « creatine AND dipyridamole » : les résultats lus concernent surtout la créatine kinase ou des sujets sans rapport). La position de l'ISSN décrit une supplémentation en créatine bien tolérée chez des personnes en bonne santé et dans plusieurs populations de patients, jusqu'à 30 g/jour pendant 5 ans dans les études citées (PMID 28615996) ; elle ne traite pas du dipyridamole.",
 "clinical_evidence_en": "No human trial or case series of creatine plus dipyridamole was identified (PubMed search 'creatine AND dipyridamole': the results screened mostly concerned creatine kinase or unrelated topics). The ISSN position stand reports creatine supplementation as well tolerated in healthy people and several patient populations, up to 30 g/day for 5 years in the studies cited (PMID 28615996); it does not address dipyridamole.",
 "guidance_fr": "L'absence de données n'est pas une preuve de neutralité. Si vous prenez du dipyridamole (prescrit), parlez de tout complément, dont la créatine, à votre médecin ou pharmacien avant de l'associer. Aucune recommandation de dose personnelle n'est donnée ici.",
 "guidance_en": "Absence of data is not proof of neutrality. If you take dipyridamole (prescribed), discuss any supplement, including creatine, with your doctor or pharmacist before combining them. No personal dosing advice is given here.",
 "pmids": [
  "25702084",
  "28615996"
 ],
 "refs": [
  {
   "label": "PubMed 25702084 - Cunha 2015, creatine and adenosine receptors in mice",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25702084/"
  },
  {
   "label": "PubMed 28615996 - ISSN position stand, creatine safety (Kreider 2017)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28615996/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.