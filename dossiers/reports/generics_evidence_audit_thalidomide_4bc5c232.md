<!-- task_key=generics_evidence_audit:thalidomide | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Thalidomide : audit de générique Rx (longévité)

**Verdict : TIER_4.** La thalidomide est un médicament sur ordonnance, réservé aux spécialistes. Les essais lus portent sur le myélome multiple et l'érythème noueux lépreux, jamais sur la longévité. Résumé destiné à une discussion avec le médecin, sans conseil posologique ni automédication.

## Essais lus (résumés PubMed)
- **FIRST (PMID 27325857)** : 1 623 patients avec myélome non éligibles à la greffe, randomisés entre lénalidomide + dexaméthasone continu, le même schéma 72 semaines, ou melphalan-prednisone-thalidomide (MPT, 72 semaines). Rd continu vs MPT : HR de progression ou décès 0,69 (IC95 % 0,59-0,80).
- **Cochrane réseau (PMID 31765002)** : 25 études, 11 403 participants. TMP vs MP : survie globale HR 0,75 (0,58-0,97), certitude modérée ; PFS HR 0,63 (0,50-0,78), certitude faible. Polyneuropathies TMP vs MP : RR 4,44 (1,77-11,11), certitude modérée. Arrêts pour effets indésirables : RR 4,10 (2,40-7,01), certitude élevée. Risque de biais élevé (essais ouverts).
- **Kaur 2009 (PMID 19659979)** : 60 patients avec érythème noueux lépreux modéré à sévère ; thalidomide (300 mg/j une semaine, puis dégression) vs prednisolone ; réponse plus rapide, moins de rechutes avec la thalidomide. Un erratum est signalé sur la notice.
- **Cochrane ENL 2009 (PMID 19588412)** : 13 études, 445 participants, qualité généralement médiocre, pas de mise en commun. Thalidomide vs aspirine : rémission cutanée RR 2,43 (1,28-4,59). Moins d'effets indésirables légers à modérés avec 100 mg qu'avec 300 mg/j (RR 0,46).
- **Villahermosa 2005 (PMID 15891124)** : 22 hommes, 100 vs 300 mg/j ; amélioration comparable à J7 ; moins de réapparition avec la dégression plus lente du groupe 300 mg ; rechutes fréquentes à l'arrêt.

## Sécurité, surveillance, statut
- Tératogénicité majeure et programme de prévention de grossesse : connus (mémoire, non vérifié) ; non lus dans une source ici.
- Thromboses veineuses (mémoire, non vérifié).
- Neuropathie : voir Cochrane 2019 ci-dessus.
- Statut : usage hors AMM pour la longévité ; aucun essai de longévité trouvé. Non vérifié : pharmacocinétique, fonction hépatique/rénale.

## Limites
Seuls des résumés ont été lus ; le résumé de FIRST a été lu en partie. Non lus : résultats détaillés de tolérance de FIRST, essais GIMEMA, recommandations officielles.

```json
{
 "id": "thalidomide",
 "tier": 4,
 "category": "inflammation",
 "rx": true,
 "name_fr": "Thalidomide",
 "name_en": "Thalidomide",
 "subtitle_fr": "Immunomodulateur Rx, tératogène majeur, aucune indication longévité",
 "subtitle_en": "Rx immunomodulator, major teratogen, no longevity indication",
 "verdict_fr": "À écarter pour la longévité : médicament spécialisé (myélome, lèpre), risque tératogène majeur ; aucun essai de longévité chez l'humain.",
 "verdict_en": "Not for longevity: a specialist drug (myeloma, leprosy) with major teratogenic risk; no human longevity trials.",
 "profile_fr": "Aucun profil « longévité » : les essais retenus portent sur le myélome multiple et l'érythème noueux lépreux, sous suivi spécialisé.",
 "profile_en": "No 'longevity' profile: the trials cited concern multiple myeloma and erythema nodosum leprosum under specialist care.",
 "dose_form_fr": "Gélules, médicament sur ordonnance. Régimes observés dans les essais seulement : 300 mg/j pendant 1 semaine puis dégression (érythème noueux lépreux, Kaur 2009) ; 100 vs 300 mg/j comparés (Villahermosa 2005). Pas de conseil posologique : discussion avec le médecin.",
 "dose_form_en": "Capsules, prescription-only. Trial regimens only: 300 mg/day for 1 week then tapered (erythema nodosum leprosum, Kaur 2009); 100 vs 300 mg/day compared (Villahermosa 2005). No dosing advice: discuss with a doctor.",
 "safety_fr": "Contre-indiqué pendant la grossesse (malformations graves ; programme de prévention strict, mémoire, non vérifié). Neuropathie périphérique : risque accru avec melphalan-prednisone-thalidomide vs melphalan-prednisone (RR 4,44 ; IC95 % 1,77-11,11) et arrêts pour effets indésirables fréquents (Cochrane 2019). Thromboses veineuses (mémoire, non vérifié). Suivi : examen neurologique, surveillance thromboembolique, tests de grossesse selon le médecin.",
 "safety_en": "Contraindicated in pregnancy (severe birth defects; strict prevention programme, from memory, not verified). Peripheral neuropathy: higher risk with melphalan-prednisone-thalidomide vs melphalan-prednisone (RR 4.44; 95% CI 1.77-11.11) and frequent withdrawals for adverse events (Cochrane 2019). Venous thromboembolism (from memory, not verified). Monitoring: neurological exam, thrombosis surveillance, pregnancy testing per the physician.",
 "human_evidence_fr": "Myélome non éligible à la greffe : dans FIRST (1 623 patients), lénalidomide continu + dexaméthasone faible dose réduit le risque de progression ou décès de 31 % vs melphalan-prednisone-thalidomide (HR 0,69). Réseau Cochrane (25 essais, 11 403 patients) : TMP associé à une survie meilleure que MP (HR 0,75 ; certitude modérée). Érythème noueux lépreux : thalidomide plus rapide que prednisolone dans un essai de 60 patients ; Cochrane 2009, rémission cutanée supérieure à l'aspirine (RR 2,43), preuves de qualité médiocre. Aucune donnée de longévité.",
 "human_evidence_en": "Transplant-ineligible myeloma: in FIRST (1,623 patients), continuous lenalidomide + low-dose dexamethasone cut the risk of progression or death by 31% vs melphalan-prednisone-thalidomide (HR 0.69). Cochrane network meta-analysis (25 trials, 11,403 patients): TMP associated with better survival than MP (HR 0.75; moderate certainty). Erythema nodosum leprosum: thalidomide gave faster response than prednisolone in a 60-patient trial; Cochrane 2009 found better skin remission than aspirin (RR 2.43), with poor-quality evidence. No longevity data.",
 "pk_liver_fr": "Non évalué dans les résumés lus ; données pharmacocinétiques et hépatiques non vérifiées.",
 "pk_liver_en": "Not assessed in the abstracts read; pharmacokinetic and liver data not verified.",
 "pmids": [
  "27325857",
  "31765002",
  "19659979",
  "19588412",
  "15891124"
 ],
 "refs": [
  {
   "label": "Hulin 2016, FIRST (J Clin Oncol)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27325857/"
  },
  {
   "label": "Piechotta 2019, Cochrane NMA (CD013487)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31765002/"
  },
  {
   "label": "Kaur 2009, ENL thalidomide vs prednisolone",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19659979/"
  },
  {
   "label": "Van Veen 2009, Cochrane ENL",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19588412/"
  },
  {
   "label": "Villahermosa 2005, ENL dose comparison",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15891124/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.