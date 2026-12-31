<!-- task_key=generics_evidence_audit:tamoxifen | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Tamoxifène : audit des preuves humaines (générique Rx)

Résumé destiné à une discussion avec le médecin. Aucun conseil posologique personnel. Les régimes cités sont ceux observés dans les essais.

## Ce qui a été lu (résumés PubMed)
- **NSABP P-1, PMID 9747868** (JNCI 1998) : 13 388 femmes à risque accru, 20 mg/j pendant 5 ans contre placebo. Cancer du sein invasif -49 % ; non invasif -50 % ; cancer de l'endomètre RR 2,53 (IC 95 % 1,35-4,97) ; AVC, embolie pulmonaire et thrombose veineuse profonde plus fréquents, surtout après 50 ans ; pas de changement du taux de cardiopathie ischémique ; moins de fractures.
- **EBCTCG, PMID 21802721** (Lancet 2011) : 20 essais, 21 457 femmes. En maladie RE+, mortalité par cancer du sein réduite d'environ un tiers sur 15 ans (RR 0,71 / 0,66 / 0,68). Peu d'effet en RE-négatif.
- **ATLAS, PMID 23219286** (Lancet 2013) : 12 894 femmes, 10 ans contre 5 ans. RE+ : récidive 617 contre 711, mortalité par cancer du sein 331 contre 397. Embolie pulmonaire RR 1,87 (1,13-3,07), cancer de l'endomètre RR 1,74 (1,30-2,34), cardiopathie ischémique RR 0,76. Le résumé signale des errata (2013 et 2017) ; ils n'ont pas été lus.

## Verdict : TIER_4
Les preuves concernent le cancer du sein, pas le vieillissement. Aucun essai lu ne teste la longévité chez des personnes sans indication, et les risques (thromboembolie, endomètre) sont établis. Statut hors AMM pour la longévité.

## Non vérifié
Contre-indications détaillées, surveillance biologique, pharmacocinétique (CYP2D6), interactions : mémoire, non vérifié. Méta-analyse EBCTCG 2005 (PMID 15894097) : titre vérifié, résumé non lu, donc non citée. Seuls 3 résumés sur ~6 requêtes ont été lus ; une requête a échoué (limite de débit) puis a été refaite.

```json
{
 "id": "tamoxifen",
 "tier": 4,
 "category": "cells",
 "rx": true,
 "name_fr": "Tamoxifène",
 "name_en": "Tamoxifen",
 "subtitle_fr": "Modulateur sélectif des récepteurs aux œstrogènes, données de cancérologie, pas de données de longévité",
 "subtitle_en": "Selective estrogen receptor modulator; oncology data, no longevity data",
 "verdict_fr": "Tier 4 : bénéfice démontré en cancer du sein (prévention et traitement adjuvant), mais aucun essai humain n'évalue la longévité ou le vieillissement chez des personnes sans indication. Risques établis (thromboembolie, cancer de l'endomètre). Médicament sur ordonnance, à discuter uniquement avec un médecin.",
 "verdict_en": "Tier 4: benefit shown in breast cancer (prevention and adjuvant therapy), but no human trial tests longevity or ageing in people without an indication. Established risks (thromboembolism, endometrial cancer). Prescription drug, to be discussed only with a physician.",
 "profile_fr": "Générique ancien, prescrit pour les cancers du sein à récepteurs hormonaux positifs. Dans NSABP P-1 (13 388 femmes à risque accru), il a réduit le cancer du sein invasif de 49 % sur 69 mois de suivi. L'usage pour la longévité est hors AMM et non étayé par des essais.",
 "profile_en": "Long-established generic prescribed for hormone-receptor-positive breast cancer. In NSABP P-1 (13,388 women at increased risk) it reduced invasive breast cancer by 49% over 69 months of follow-up. Use for longevity is off-label and not supported by trials.",
 "dose_form_fr": "Comprimés oraux. Régimes observés dans les essais : 20 mg/jour pendant 5 ans (P-1), 5 ans contre 10 ans en adjuvant (ATLAS). Ce ne sont pas des recommandations personnelles ; toute décision relève du médecin.",
 "dose_form_en": "Oral tablets. Regimens observed in trials: 20 mg/day for 5 years (P-1), 5 versus 10 years adjuvant (ATLAS). These are not personal recommendations; any decision belongs to the physician.",
 "safety_fr": "Risques observés : embolie pulmonaire (RR 1,87 à 10 ans contre 5 ans dans ATLAS), cancer de l'endomètre (RR 1,74 ; risque cumulé 3,1 % contre 1,6 % entre 5 et 14 ans), AVC, thrombose veineuse profonde (P-1). Contre-indications habituelles (mémoire, non vérifié) : antécédent thromboembolique, grossesse. Suivi à discuter avec le médecin : saignements gynécologiques, bilan lipidique, tests hépatiques (mémoire, non vérifié).",
 "safety_en": "Observed risks: pulmonary embolism (RR 1.87 for 10 vs 5 years in ATLAS), endometrial cancer (RR 1.74; cumulative risk 3.1% vs 1.6% over years 5-14), stroke and deep-vein thrombosis (P-1). Usual contraindications (from memory, not verified): prior thromboembolism, pregnancy. Monitoring to discuss with the physician: gynaecological bleeding, lipids, liver tests (from memory, not verified).",
 "human_evidence_fr": "P-1 (PMID 9747868) : -49 % de cancer du sein invasif, -50 % de cancer non invasif, pas d'effet sur la cardiopathie ischémique, moins de fractures. Méta-analyse EBCTCG (PMID 21802721, 20 essais, 21 457 femmes) : mortalité par cancer du sein réduite d'environ un tiers sur 15 ans en maladie RE+. ATLAS (PMID 23219286, 12 894 femmes) : 10 ans contre 5 ans, mortalité par cancer du sein 12,2 % contre 15,0 % (années 5-14). Aucune de ces études ne porte sur la longévité en bonne santé.",
 "human_evidence_en": "P-1 (PMID 9747868): 49% fewer invasive breast cancers, 50% fewer non-invasive, no change in ischaemic heart disease, fewer fractures. EBCTCG meta-analysis (PMID 21802721, 20 trials, 21,457 women): breast cancer mortality reduced by about a third over 15 years in ER-positive disease. ATLAS (PMID 23219286, 12,894 women): 10 vs 5 years, breast cancer mortality 12.2% vs 15.0% (years 5-14). None of these studies addresses healthy longevity.",
 "pk_liver_fr": "Pharmacocinétique et métabolisme hépatique (CYP2D6, endoxifène) : non lus dans les sources consultées (mémoire, non vérifié). À discuter avec le médecin, notamment les interactions médicamenteuses.",
 "pk_liver_en": "Pharmacokinetics and hepatic metabolism (CYP2D6, endoxifen): not read in the sources consulted (from memory, not verified). To discuss with the physician, including drug interactions.",
 "pmids": [
  "9747868",
  "21802721",
  "23219286"
 ],
 "refs": [
  {
   "label": "NSABP P-1 (PubMed 9747868)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/9747868/"
  },
  {
   "label": "EBCTCG meta-analysis 2011 (PubMed 21802721)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21802721/"
  },
  {
   "label": "ATLAS 2013 (PubMed 23219286)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23219286/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.