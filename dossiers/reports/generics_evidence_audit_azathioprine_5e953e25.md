<!-- task_key=generics_evidence_audit:azathioprine | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Azathioprine : audit des preuves (générique Rx)

**Verdict : TIER_4.** Résumé destiné à une discussion avec un médecin ; aucun conseil posologique ou d'automédication.

## Ce qui a été lu (résumés PubMed)
- **PMID 19837455** (Lancet 2009, cohorte CESAME, 19 486 patients MICI) : incidence des troubles lymphoprolifératifs 0,90/1000 patients-années sous thiopurines vs 0,26 jamais exposés ; HR ajusté 5,28 (2,01-13,9).
- **PMID 39651635** (Cochrane 2024, sclérose en plaques, 8 RCT, 1076 participants) : bénéfice modeste possible sur les rechutes vs interféron bêta-1b, possible hausse des événements graves, certitude faible à très faible. Usage hors AMM.
- **PMID 36640794** (SPARE, Lancet Gastroenterol Hepatol 2023, 207 analysés, Crohn) : rechute à 2 ans 14 % (association), 36 % (arrêt infliximab), 10 % (arrêt immunosuppresseur). Essai ouvert.
- **PMID 33992207** (méta-analyse, myasthénie, 1650 traités vs 2481) : OR cancer 1,09 (0,86-1,38) ; risque de biais préoccupant dans les 5 études.
- **PMID 40154965** (BMJ Open Gastroenterol 2025, hépatite auto-immune, 7 RCT + 18 cohortes) : prednisone+azathioprine vs prednisone seule, décès/greffe RR 0,38 (0,22-0,65).

## Pourquoi TIER_4
Aucune étude sur le vieillissement ou la longévité n'a été trouvée (recherche PubMed limitée à ~30 requêtes). Toutes les données concernent des patients atteints de maladies auto-immunes. Profil de risque : immunosuppression, lymphome, infections.

## Non vérifié
Surveillance biologique, TPMT/NUDT15, interaction allopurinol, contre-indications : de mémoire, non vérifiés. L'essai SONIC n'a pas été localisé de façon fiable et n'est pas cité.

```json
{
 "id": "azathioprine",
 "tier": 4,
 "category": "inflammation",
 "rx": true,
 "name_fr": "Azathioprine",
 "name_en": "Azathioprine",
 "subtitle_fr": "Immunosuppresseur : aucune preuve de longévité chez l'humain",
 "subtitle_en": "Immunosuppressant: no human longevity evidence",
 "verdict_fr": "Aucun essai publié ne montre un bénéfice de longévité ou de vieillissement en bonne santé. Médicament immunosuppresseur utilisé dans des maladies auto-immunes, avec un risque de lymphome documenté dans les MICI : à ne pas envisager comme produit de longévité.",
 "verdict_en": "No published trial shows a longevity or healthy-aging benefit. Immunosuppressant used in autoimmune disease, with a documented lymphoma risk in IBD: not a longevity candidate.",
 "profile_fr": "Antimétabolite immunosuppresseur (analogue de la purine), prescrit pour des maladies auto-immunes ou inflammatoires (hépatite auto-immune, MICI, myasthénie, sclérose en plaques hors AMM, etc.). Les populations étudiées sont des patients malades, pas des adultes en bonne santé.",
 "profile_en": "Immunosuppressive antimetabolite (purine analogue) prescribed in autoimmune or inflammatory disease (autoimmune hepatitis, IBD, myasthenia, off-label in multiple sclerosis, etc.). Studied populations are patients, not healthy adults.",
 "dose_form_fr": "Comprimés oraux, médicament sur ordonnance uniquement. Les schémas dépendent de l'indication et sont décidés par le médecin spécialiste ; aucune recommandation posologique personnelle ici.",
 "dose_form_en": "Oral tablets, prescription only. Regimens depend on the indication and are set by the treating specialist; no personal dosing advice here.",
 "safety_fr": "Risque accru de troubles lymphoprolifératifs chez les patients MICI sous thiopurines (HR ajusté 5,28 ; IC 95 % 2,01-13,9, cohorte CESAME, PMID 19837455). Chez des patients myasthéniques, pas de sur-risque de cancer significatif dans une méta-analyse de 5 études (OR 1,09 ; 0,86-1,38 ; PMID 33992207). Dans la sclérose en plaques, possible augmentation des événements indésirables graves vs interféron bêta, certitude faible à très faible (PMID 39651635). Surveillance usuelle à discuter avec le médecin : numération sanguine, bilan hépatique, statut TPMT/NUDT15, infections, dépistage cutané (mémoire, non vérifié). Interaction notable avec l'allopurinol (mémoire, non vérifié).",
 "safety_en": "Increased risk of lymphoproliferative disorders in IBD patients on thiopurines (adjusted HR 5.28; 95% CI 2.01-13.9, CESAME cohort, PMID 19837455). In myasthenia patients, no significant cancer excess in a 5-study meta-analysis (OR 1.09; 0.86-1.38; PMID 33992207). In multiple sclerosis, possibly more serious adverse events vs interferon beta, low to very low certainty (PMID 39651635). Usual monitoring to discuss with the physician: blood counts, liver tests, TPMT/NUDT15 status, infections, skin checks (memory, not verified). Notable interaction with allopurinol (memory, not verified).",
 "human_evidence_fr": "Aucun essai sur le vieillissement ou la longévité identifié. Preuves dans des maladies : hépatite auto-immune, prednisone+azathioprine vs prednisone seule, mortalité/greffe RR 0,38 (0,22-0,65) dans une méta-analyse (PMID 40154965). Maladie de Crohn, essai SPARE : arrêt de l'immunosuppresseur chez des patients en rémission sous association avec infliximab, rechute à 2 ans 10 % vs 14 % en poursuite de l'association (PMID 36640794). Ces résultats ne se transposent pas à des personnes en bonne santé.",
 "human_evidence_en": "No aging or longevity trial identified. Disease evidence: autoimmune hepatitis, prednisone+azathioprine vs prednisone alone, death/transplant RR 0.38 (0.22-0.65) in a meta-analysis (PMID 40154965). Crohn's disease, SPARE trial: withdrawing the immunosuppressant in patients in remission on combination with infliximab, 2-year relapse 10% vs 14% when continuing combination (PMID 36640794). These results do not transfer to healthy people.",
 "pk_liver_fr": "Métabolisme dépendant de TPMT et NUDT15 (variants associés à une toxicité médullaire) ; atteinte hépatique possible, bilan hépatique à surveiller (mémoire, non vérifié ; non lu dans les résumés cités).",
 "pk_liver_en": "Metabolism depends on TPMT and NUDT15 (variants linked to bone-marrow toxicity); liver injury possible, liver tests to be monitored (memory, not verified; not read in the cited abstracts).",
 "pmids": [
  "19837455",
  "39651635",
  "36640794",
  "33992207",
  "40154965"
 ],
 "refs": [
  {
   "label": "PMID 19837455",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19837455/"
  },
  {
   "label": "PMID 39651635",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39651635/"
  },
  {
   "label": "PMID 36640794",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36640794/"
  },
  {
   "label": "PMID 33992207",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33992207/"
  },
  {
   "label": "PMID 40154965",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40154965/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
