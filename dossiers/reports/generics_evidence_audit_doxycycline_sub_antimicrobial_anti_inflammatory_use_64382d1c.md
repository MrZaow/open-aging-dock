<!-- task_key=generics_evidence_audit:doxycycline_sub_antimicrobial_anti_inflammatory_use | type=generics_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Doxycycline (usage sub-antimicrobien / anti-inflammatoire) : audit des preuves humaines

**Verdict : TIER_3.** Résumé destiné à une discussion avec un médecin ; ce n'est ni un conseil posologique ni une incitation à l'automédication. Médicament sur ordonnance, hors AMM pour tout usage de « longévité ».

## Ce que disent les sources lues (résumés PubMed)
- **Rosacée papulo-pustuleuse.** Essai randomisé en double aveugle, 170 adultes, doxycycline 40 mg à libération modifiée vs placebo pendant 12 semaines : moins de lésions inflammatoires et meilleur score global, baisse de la cathélicidine (PMID 26951940). Étude en deux parties (235 inclus, 130 en succès poursuivis) : à 52 semaines, rechute 13,8 % (n = 9) vs 27,7 % (n = 18) sous placebo, p < 0,05 ; auteur salarié de Galderma (PMID 34713539).
- **Parodontite.** Méta-analyse de 3 essais contrôlés (régime de 20 mg deux fois par jour pendant 3 mois, suivi de 9 mois) : différences en faveur du groupe doxycycline sur tous les paramètres cliniques ; les auteurs demandent confirmation (PMID 21417590). Revue systématique de 58 études : la dose sub-antimicrobienne améliore la réduction de profondeur de poche dans les poches profondes à 6 mois, efficacité et sécurité à long terme à confirmer (PMID 31834951).
- **Anévrisme aortique abdominal (petit).** N-TA3CT, 261 patients, 100 mg deux fois par jour pendant 2 ans vs placebo : variation du diamètre de 0,36 cm dans les deux groupes (différence 0,0 cm, IC 95 % -0,07 à 0,07). Douleurs articulaires 65 % vs 63 %. Les auteurs ne soutiennent pas cet usage (PMID 32453369). Attention : cette dose est antimicrobienne, ce n'est pas un essai de dose sub-antimicrobienne. Une méta-analyse d'essais randomisés conclut aussi à l'absence d'efficacité ; seul le titre a pu être lu, pas de résumé (PMID 33674154).

## Limites
- Aucun essai humain de longévité, de vieillissement ou de marqueurs de vieillissement n'a été lu : l'étiquette « longévité » ne repose sur rien de direct.
- Les essais de rosacée sont de 12 à 52 semaines et en partie financés par l'industrie ; la méta-analyse parodontale ne compte que 3 essais.
- Surveillance biologique, contre-indications et pharmacocinétique : non couvertes par les résumés lus (voir « mémoire, non vérifié » dans le bloc json).

## Bloc json
```json
{
 "id": "doxycycline_sub_antimicrobial_anti_inflammatory_use",
 "tier": 3,
 "category": "inflammation",
 "rx": true,
 "name_fr": "Doxycycline (usage sub-antimicrobien / anti-inflammatoire)",
 "name_en": "Doxycycline (sub-antimicrobial / anti-inflammatory use)",
 "subtitle_fr": "Antibiotique ancien étudié à faible dose pour ses effets anti-inflammatoires",
 "subtitle_en": "Old antibiotic studied at low dose for anti-inflammatory effects",
 "verdict_fr": "Preuves humaines solides mais limitées à la rosacée et à la parodontite ; essai négatif sur l'anévrisme aortique ; aucune preuve de longévité chez l'humain. Sujet à discuter avec un médecin.",
 "verdict_en": "Reasonable human evidence, but limited to rosacea and periodontitis; a negative trial in aortic aneurysm; no human longevity evidence. A topic to discuss with a physician.",
 "profile_fr": "Médicament sur ordonnance, générique. Les essais retenus portent sur la rosacée papulo-pustuleuse (capsules à libération modifiée de 40 mg) et sur la parodontite (régime de 20 mg deux fois par jour pendant 3 mois en complément du détartrage-surfaçage). Un essai de phase II dans l'anévrisme aortique abdominal a utilisé 100 mg deux fois par jour, soit une dose antimicrobienne, et n'a montré aucun effet.",
 "profile_en": "Prescription generic drug. The trials retained concern papulopustular rosacea (40 mg modified-release capsules) and periodontitis (20 mg twice daily for 3 months as an add-on to scaling and root planing). A phase II trial in abdominal aortic aneurysm used 100 mg twice daily, an antimicrobial dose, and showed no effect.",
 "dose_form_fr": "Régimes observés dans les essais uniquement : 40 mg à libération modifiée une fois par jour (rosacée, 12 à 52 semaines) ; 20 mg deux fois par jour pendant 3 mois (parodontite) ; 100 mg deux fois par jour pendant 2 ans (anévrisme, sans bénéfice). Aucune recommandation posologique : décision et prescription par le médecin.",
 "dose_form_en": "Regimens observed in trials only: 40 mg modified-release once daily (rosacea, 12 to 52 weeks); 20 mg twice daily for 3 months (periodontitis); 100 mg twice daily for 2 years (aneurysm, no benefit). No dosing recommendation: decision and prescription belong to the physician.",
 "safety_fr": "Médicament sur ordonnance : pas d'automédication. Dans l'essai sur l'anévrisme, des douleurs articulaires sont survenues chez 65 % (doxycycline) vs 63 % (placebo) et aucun patient n'a arrêté pour effet indésirable. Dans l'essai de rosacée à long terme, les effets indésirables étaient surtout légers à modérés. Précautions classiques des cyclines (mémoire, non vérifié) : photosensibilité, œsophagite, grossesse et jeunes enfants, interactions de chélation avec calcium, fer, magnésium, antiacides, et effet de l'usage prolongé sur le microbiote et la résistance bactérienne. Pas de suivi biologique particulier établi par les sources lues ; à voir avec le médecin.",
 "safety_en": "Prescription drug: no self-medication. In the aneurysm trial, joint pain occurred in 65% (doxycycline) vs 63% (placebo) and no patient withdrew for adverse effects. In the long-term rosacea trial, adverse events were mostly mild to moderate. Usual tetracycline cautions (memory, not verified): photosensitivity, oesophagitis, pregnancy and young children, chelation interactions with calcium, iron, magnesium and antacids, and the effect of prolonged use on microbiota and bacterial resistance. No specific lab monitoring established by the sources read; discuss with the physician.",
 "human_evidence_fr": "Rosacée : essai randomisé de 170 adultes, 40 mg à libération modifiée vs placebo sur 12 semaines, moins de lésions inflammatoires (PMID 26951940) ; suivi de 52 semaines, rechute 13,8 % vs 27,7 % sous placebo (PMID 34713539, financement industriel). Parodontite : méta-analyse de 3 essais contrôlés, supériorité de la doxycycline à dose sub-antimicrobienne sur tous les paramètres cliniques à 9 mois, conclusion prudente (PMID 21417590) ; revue systématique allant dans le même sens pour les poches profondes (PMID 31834951). Anévrisme aortique abdominal : 261 patients, 100 mg deux fois par jour pendant 2 ans, croissance de 0,36 cm dans les deux groupes (PMID 32453369). Aucun essai humain de longévité ou de vieillissement n'a été lu.",
 "human_evidence_en": "Rosacea: randomized trial of 170 adults, 40 mg modified-release vs placebo over 12 weeks, fewer inflammatory lesions (PMID 26951940); 52-week follow-up, relapse 13.8% vs 27.7% on placebo (PMID 34713539, industry-affiliated). Periodontitis: meta-analysis of 3 controlled trials, sub-antimicrobial-dose doxycycline better on all clinical parameters at 9 months, cautious conclusion (PMID 21417590); a systematic review points the same way for deep pockets (PMID 31834951). Abdominal aortic aneurysm: 261 patients, 100 mg twice daily for 2 years, growth of 0.36 cm in both groups (PMID 32453369). No human longevity or ageing trial was read.",
 "pk_liver_fr": "Non établi par les résumés lus. Mémoire, non vérifié : absorption orale élevée, élimination en partie rénale et digestive, pas d'ajustement rénal habituel ; à confirmer par le médecin ou le pharmacien.",
 "pk_liver_en": "Not established by the abstracts read. Memory, not verified: high oral absorption, partly renal and faecal elimination, no usual renal adjustment; to be confirmed by the physician or pharmacist.",
 "pmids": [
  "26951940",
  "34713539",
  "21417590",
  "31834951",
  "32453369",
  "33674154"
 ],
 "refs": [
  {
   "label": "PubMed 26951940 - Doxycycline MR 40 mg, rosacea, biomarqueurs",
   "url": "https://pubmed.ncbi.nlm.nih.gov/26951940/"
  },
  {
   "label": "PubMed 34713539 - Doxycycline 40 mg, rosacea, 52 semaines",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34713539/"
  },
  {
   "label": "PubMed 21417590 - SDD parodontite, méta-analyse",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21417590/"
  },
  {
   "label": "PubMed 31834951 - Modulateurs de l'hôte, parodontite",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31834951/"
  },
  {
   "label": "PubMed 32453369 - N-TA3CT, anévrisme aortique",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32453369/"
  },
  {
   "label": "PubMed 33674154 - Méta-analyse doxycycline et anévrisme",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33674154/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.