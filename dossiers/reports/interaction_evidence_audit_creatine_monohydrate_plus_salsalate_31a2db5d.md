<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_salsalate | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit: créatine monohydrate + salsalate

**Type : CAUTION (sévérité 2/4)** — FR / EN ci-dessous.

## FR
- Recherche PubMed « creatine salsalate » : un seul résultat, une étude **in vitro** (PMID 15698578) où le salsalate inactive la créatine kinase en présence de lactoperoxydase et H2O2 sur modèle de muqueuse gastrique. Aucune donnée humaine sur l'association.
- **L'absence de données n'est pas une preuve de neutralité** : on ne peut pas conclure « sans interaction », d'où CAUTION et non NEUTRAL.
- Créatine seule : hausse de la créatinine sérique de 12,1 µmol/L (IC95 % 8,42-15,79) dans une méta-analyse de 12 essais chez adultes sains actifs ; une seule mesure de filtration indépendante (sans changement, 43 % d'attrition) ; certitude faible à très faible (PMID 43050022). Revue parapluie : pas de changement significatif du DFG mesuré par Cr-EDTA, sûreté rénale à long terme limitée (PMID 43092893).
- Salsalate seul : hausse de l'albuminurie dans TINSAL-T2D (PMID 20231565, les auteurs disent que la sûreté rénale doit être évaluée) et dans TINSAL-CVD (PMID 27438317, avec acouphènes et arythmies auriculaires plus fréquents).
- Raisonnement de prudence (déduction, pas une donnée sur l'association) : deux agents agissant sur des marqueurs rénaux différents compliquent l'interprétation d'un bilan.
- Cadrage : le salsalate est un médicament ; discussion avec le médecin, aucune posologie conseillée.
- **Non lu / non vérifié** : monographie du salsalate (non consultée), données pharmacocinétiques, études chez l'insuffisant rénal.

## EN
- PubMed search "creatine salsalate": a single hit, an **in vitro** study (PMID 15698578) in which salsalate inactivated creatine kinase with lactoperoxidase and H2O2 in a gastric mucosa model. No human data on the combination.
- **Absence of data is not proof of neutrality**: "no interaction" cannot be concluded, hence CAUTION rather than NEUTRAL.
- Creatine alone: serum creatinine up 12.1 µmol/L (95% CI 8.42-15.79) in a 12-trial meta-analysis of healthy active adults; only one independent filtration measurement (no change, 43% attrition); certainty low to very low (PMID 43050022). Umbrella review: no significant change in Cr-EDTA GFR, long-term renal safety evidence limited (PMID 43092893).
- Salsalate alone: urinary albumin increased in TINSAL-T2D (PMID 20231565; the authors say renal safety needs evaluation) and TINSAL-CVD (PMID 27438317, with more tinnitus and atrial arrhythmias).
- Precautionary reasoning (inference, not data on the combination): two agents affecting different kidney markers complicate lab interpretation.
- Framing: salsalate is a prescription drug; discuss with the prescriber; no dosing advice given.
- **Not read / not verified**: salsalate drug label (not consulted), pharmacokinetic data, studies in renal impairment.

## Bloc JSON
```json
{
 "id": "creatine_monohydrate_plus_salsalate",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Salsalate",
 "interaction_type": "CAUTION",
 "severity": 2,
 "name_fr": "Créatine monohydrate + salsalate",
 "name_en": "Creatine monohydrate + salsalate",
 "subtitle_fr": "Aucune étude de l'association ; marqueurs rénaux à interpréter avec prudence",
 "subtitle_en": "No study of the combination; kidney markers need careful interpretation",
 "verdict_fr": "Aucune donnée clinique humaine ne porte sur cette association. L'absence de données n'est pas une preuve d'absence d'interaction. Prudence plutôt que neutralité, car les deux agents modifient des marqueurs rénaux (créatinine sérique avec la créatine, albuminurie avec le salsalate) : à discuter avec le médecin.",
 "verdict_en": "No human clinical data address this combination. Absence of data is not proof of no interaction. Caution rather than neutrality, because both agents alter kidney markers (serum creatinine with creatine, urinary albumin with salsalate): discuss with the prescriber.",
 "mechanism_fr": "Aucun mécanisme pharmacocinétique d'interaction n'est établi par les sources lues. Voies plausibles, non démontrées chez l'humain : (1) la créatine élève la créatinine sérique, ce qui peut brouiller la surveillance de la fonction rénale chez une personne sous salsalate ; (2) le salsalate, prodrogue non acétylée du salicylate, a augmenté l'albuminurie dans des essais ; la sûreté rénale restait à évaluer. Une étude in vitro a montré une inactivation de la créatine kinase par le salsalate en présence de lactoperoxydase et H2O2 (modèle de muqueuse gastrique), sans transposition clinique démontrée.",
 "mechanism_en": "No pharmacokinetic interaction mechanism is established by the sources read. Plausible, unproven pathways in humans: (1) creatine raises serum creatinine, which can blur kidney-function monitoring in someone taking salsalate; (2) salsalate, a non-acetylated salicylate prodrug, increased urinary albumin in trials, and its renal safety was said to need further evaluation. An in vitro study showed creatine kinase inactivation by salsalate with lactoperoxidase and H2O2 (gastric mucosa model), with no demonstrated clinical translation.",
 "clinical_evidence_fr": "Aucun essai ni série de cas humaine sur créatine + salsalate n'a été trouvé (recherche PubMed). Créatine seule : une méta-analyse d'essais randomisés chez adultes sains actifs (12 essais, 356 randomisés) a trouvé une hausse de la créatinine sérique de 12,1 µmol/L (IC95 % 8,42-15,79), sans changement détectable de l'urée ; un seul essai a mesuré la filtration indépendamment de la créatinine (sans changement, forte attrition), certitude faible à très faible, la sûreté rénale n'étant pas établie (PMID 43050022). Une revue parapluie de 45 revues rapporte aussi une hausse de la créatinine sans variation significative du DFG mesuré par Cr-EDTA ni des marqueurs urinaires de lésion rénale, la sûreté rénale à long terme restant limitée (PMID 43092893). Salsalate seul : dans TINSAL-T2D (14 semaines, 3-4 g/j, diabète de type 2), l'albuminurie a augmenté dans tous les groupes salsalate versus placebo (PMID 20231565) ; dans TINSAL-CVD (30 mois, 3,5 g/j), l'albumine urinaire, les acouphènes et les arythmies auriculaires étaient plus fréquents sous salsalate (PMID 27438317). Ces données concernent des populations différentes de celles des utilisateurs de créatine.",
 "clinical_evidence_en": "No human trial or case series of creatine + salsalate was found (PubMed search). Creatine alone: a meta-analysis of randomized trials in healthy active adults (12 trials, 356 randomized) found serum creatinine up by 12.1 µmol/L (95% CI 8.42-15.79) with no detectable change in urea; only one trial measured filtration independently of creatinine (no change, high attrition); certainty low to very low, and renal safety is not established (PMID 43050022). An umbrella review of 45 reviews likewise reports raised creatinine without significant change in Cr-EDTA-measured GFR or urinary kidney-injury markers, with long-term renal safety evidence limited (PMID 43092893). Salsalate alone: in TINSAL-T2D (14 weeks, 3-4 g/d, type 2 diabetes), urinary albumin rose in all salsalate groups versus placebo (PMID 20231565); in TINSAL-CVD (30 months, 3.5 g/d), urinary albumin, tinnitus and atrial arrhythmias were more frequent with salsalate (PMID 27438317). These data come from populations different from creatine users.",
 "guidance_fr": "Si vous prenez du salsalate sur ordonnance et envisagez la créatine, parlez-en d'abord à votre médecin ou pharmacien, surtout en cas de maladie rénale, de diabète ou d'autres médicaments. Signalez la créatine avant tout bilan : elle peut augmenter la créatinine sans que cela reflète forcément une atteinte rénale. Les essais cités ne permettent aucune recommandation de dose pour cette association.",
 "guidance_en": "If you take prescription salsalate and are considering creatine, talk to your doctor or pharmacist first, especially with kidney disease, diabetes or other medicines. Mention creatine before any blood test: it can raise creatinine without necessarily reflecting kidney damage. The trials cited support no dosing recommendation for this combination.",
 "pmids": [
  "20231565",
  "27438317",
  "43050022",
  "43092893"
 ],
 "refs": [
  {
   "label": "PMID 20231565",
   "url": "https://pubmed.ncbi.nlm.nih.gov/20231565/"
  },
  {
   "label": "PMID 27438317",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27438317/"
  },
  {
   "label": "PMID 43050022",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43050022/"
  },
  {
   "label": "PMID 43092893",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43092893/"
  },
  {
   "label": "PMID 15698578",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15698578/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.