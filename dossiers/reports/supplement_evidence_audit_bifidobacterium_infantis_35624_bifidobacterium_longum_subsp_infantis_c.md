<!-- task_key=supplement_evidence_audit:bifidobacterium_infantis_35624_bifidobacterium_longum_subsp_infantis | type=supplement_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Bifidobacterium infantis 35624 : audit des preuves humaines (OTC)

**Verdict : TIER_3.** Complément OTC (rx:false). Absent de atlas.json et backlog.json.

## Ce que disent les sources lues (résumés PubMed)
- **PMID 16863564** : 362 femmes avec SII, 4 semaines, placebo vs 1×10^6, 1×10^8, 1×10^10 UFC. Seule la dose de 1×10^8 UFC a dépassé le placebo sur la douleur abdominale ; amélioration de l'évaluation globale supérieure au placebo de plus de 20 % (p<0,02). Pas d'événement indésirable significatif.
- **PMID 27845337** : 302 non-patients randomisés avec inconfort/ballonnements, 4 semaines à 10^9 UFC/jour. Pas de différence de sévérité (P>0,3) ; davantage de jours sans ballonnements (P<0,05). Forte réponse placebo.
- **PMID 28166427** : méta-analyse, 5 études. Souche seule : pas d'effet sur douleur, ballonnements, satisfaction du transit. Probiotiques composites contenant B. infantis : douleur SMD 0,22 (IC 95 % 0,03-0,41), ballonnements SMD 0,30 (0,04-0,56).
- **PMID 23842110** : trois essais randomisés (colite ulcéreuse n=22, fatigue chronique n=48, psoriasis n=26) et volontaires sains (n=22) : baisse de la CRP plasmatique contre placebo dans les trois maladies ; TNF-α et IL-6 baissés selon la maladie.
- **PMID 22052061** : chez des volontaires, hausse de l'IL-10 et de l'expression de Foxp3 ; mécanismes in vitro. Critères biologiques seulement.
- **PMID 23549409** : excrétion fécale accrue pendant 8 semaines de prise, retour vers la base à l'arrêt (colonisation transitoire) ; pas d'effet sur les symptômes de SII dans cette étude.
- **PMID 26832746** : 160 nourrissons bangladais randomisés (association avec L. reuteri) ; produits jugés sûrs et acceptés.

## Raisonnement sur le tier
Un essai pivot positif mais une seule dose efficace, des résultats nuls chez les non-patients et pour la souche seule en méta-analyse, des effets sur biomarqueurs sans critères cliniques, et aucune donnée sur le vieillissement : preuves limitées, mixtes, donc TIER_3. Le PMID 36089255 (asthme) n'a pas de résumé disponible ; il n'est pas cité.

## Non vérifié
Position EFSA/QPS, absence d'hépatotoxicité (LiverTox) et risques chez les immunodéprimés sont de mémoire, non vérifiés. Aucune limite supérieure officielle n'a été lue. Aucun conseil de dose personnel : les doses citées sont celles des essais.

```json
{
 "id": "bifidobacterium_infantis_35624_bifidobacterium_longum_subsp_infantis",
 "tier": 3,
 "category": "inflammation",
 "rx": false,
 "name_fr": "Bifidobacterium infantis 35624 (B. longum subsp. infantis)",
 "name_en": "Bifidobacterium infantis 35624 (B. longum subsp. infantis)",
 "subtitle_fr": "Probiotique de souche définie, étudié surtout dans le syndrome de l'intestin irritable",
 "subtitle_en": "Defined-strain probiotic, studied mainly in irritable bowel syndrome",
 "verdict_fr": "Preuves limitées et mitigées : un essai pivot positif sur le SII chez la femme (dose de 1×10^8 UFC), mais pas d'effet chez des sujets non patients avec ballonnements ni, pour la souche seule, dans une méta-analyse. Aucune donnée sur le vieillissement.",
 "verdict_en": "Limited, mixed evidence: one positive pivotal IBS trial in women (1×10^8 CFU arm), but no benefit in non-patients with bloating and none for the single strain in a meta-analysis. No ageing-specific data.",
 "profile_fr": "Complément probiotique OTC. Des essais de petite taille rapportent une baisse de la CRP, du TNF-α et de l'IL-6 plasmatiques (RCI, colite ulcéreuse, fatigue chronique, psoriasis) et une hausse de l'IL-10 et de Foxp3 chez des volontaires ; ce sont des marqueurs, pas des critères cliniques.",
 "profile_en": "OTC probiotic supplement. Small trials report lower plasma CRP, TNF-α and IL-6 (ulcerative colitis, chronic fatigue, psoriasis) and higher IL-10 and Foxp3 in volunteers; these are biomarkers, not clinical endpoints.",
 "dose_form_fr": "Dans l'essai de recherche de dose (PMID 16863564), des gélules lyophilisées ont été testées à 1×10^6, 1×10^8 et 1×10^10 UFC pendant 4 semaines : seule la dose de 1×10^8 UFC a dépassé le placebo ; la dose de 1×10^10 posait des problèmes de formulation. L'essai chez des non-patients (PMID 27845337) utilisait 10^9 UFC/jour pendant 4 semaines. Ce sont des régimes observés dans les essais, pas une recommandation personnelle.",
 "dose_form_en": "In the dose-finding trial (PMID 16863564), freeze-dried capsules were tested at 1×10^6, 1×10^8 and 1×10^10 CFU for 4 weeks: only 1×10^8 CFU beat placebo; the 1×10^10 dose had formulation problems. The non-patient trial (PMID 27845337) used 10^9 CFU/day for 4 weeks. These are regimens observed in trials, not personal advice.",
 "safety_fr": "Bien toléré dans les essais cités, sans événement indésirable significatif (PMID 16863564, 27845337) ; sûreté jugée acceptable chez des nourrissons bangladais (PMID 26832746). Prudence classique avec les probiotiques en cas d'immunodépression, de cathéter veineux central ou de maladie grave (mémoire, non vérifié) : en parler avec un médecin. Pas d'hépatotoxicité connue (mémoire, non vérifié).",
 "safety_en": "Well tolerated in the cited trials, with no significant adverse events (PMID 16863564, 27845337); acceptable safety in Bangladeshi infants (PMID 26832746). Usual probiotic caution in immunosuppression, central venous catheters or severe illness (memory, not verified): discuss with a physician. No known hepatotoxicity (memory, not verified).",
 "human_evidence_fr": "SII : essai multicentrique de 362 femmes, dose de 1×10^8 UFC supérieure au placebo sur la douleur abdominale (PMID 16863564). Non-patients (n=302 randomisés) : pas de différence de sévérité des symptômes, davantage de jours sans ballonnements (PMID 27845337). Méta-analyse : la souche seule n'améliore pas douleur, ballonnements ni transit ; les probiotiques composites contenant B. infantis oui, avec des effets faibles (PMID 28166427). Biomarqueurs inflammatoires : essais randomisés de 22 à 48 patients (PMID 23842110).",
 "human_evidence_en": "IBS: multicentre trial of 362 women, 1×10^8 CFU superior to placebo for abdominal pain (PMID 16863564). Non-patients (302 randomised): no difference in symptom severity, more bloating-free days (PMID 27845337). Meta-analysis: the single strain did not improve pain, bloating or bowel habit; composite probiotics containing B. infantis did, with small effects (PMID 28166427). Inflammatory biomarkers: randomised trials of 22 to 48 patients (PMID 23842110).",
 "pk_liver_fr": "Micro-organisme vivant, non absorbé : action locale dans l'intestin, pas de biodisponibilité systémique ni de premier passage hépatique à décrire. La souche est détectée dans les selles pendant la prise, puis revient vers le niveau initial à l'arrêt : colonisation transitoire (PMID 23549409). Aucune interaction médicamenteuse établie dans les sources lues.",
 "pk_liver_en": "Live micro-organism, not absorbed: local gut action, no systemic bioavailability or hepatic first-pass to describe. The strain is detected in stool during intake and returns toward baseline after stopping: transient colonisation (PMID 23549409). No established drug interaction in the sources read.",
 "pmids": [
  "16863564",
  "27845337",
  "28166427",
  "23842110",
  "22052061",
  "23549409",
  "26832746"
 ],
 "refs": [
  {
   "label": "PubMed 16863564 (RCT dose-finding, IBS women)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16863564/"
  },
  {
   "label": "PubMed 27845337 (RCT non-patients, bloating)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27845337/"
  },
  {
   "label": "PubMed 28166427 (meta-analysis IBS)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28166427/"
  },
  {
   "label": "PubMed 23842110 (inflammatory biomarkers RCTs)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23842110/"
  },
  {
   "label": "PubMed 22052061 (Foxp3 / IL-10, volunteers)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22052061/"
  },
  {
   "label": "PubMed 23549409 (fecal excretion, transient colonization)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23549409/"
  },
  {
   "label": "PubMed 26832746 (safety in infants)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/26832746/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.