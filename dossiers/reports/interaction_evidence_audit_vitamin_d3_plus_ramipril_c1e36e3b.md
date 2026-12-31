<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ramipril | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction / Interaction audit: Vitamine D3 + ramipril (OTC×Rx)

**Verdict : NEUTRAL (gravité 1)** / **Verdict: NEUTRAL (severity 1)**

## Résumé (FR)
Aucune des sources lues ne montre d'interaction cliniquement significative entre la vitamine D3 et le ramipril. **L'absence de données n'est pas une preuve de neutralité** : aucun essai n'a étudié cette association directement ; les résumés lus ne couvrent ni la kaliémie ni la fonction rénale sous association. Cadre « à discuter avec le médecin » pour le médicament ; aucun conseil posologique personnel.

## Summary (EN)
None of the sources read shows a clinically significant interaction between vitamin D3 and ramipril. **Absence of data is not proof of neutrality**: no trial studied this combination directly, and the abstracts read do not cover potassium or kidney function under the combination. Doctor-discussion framing for the drug; no personal dosing advice.

## Sources lues (résumés PubMed) / Sources read (PubMed abstracts)
- **PMID 28033130** (RCT, 84 adultes carencés, sans hypertension, 8 semaines) : l'ergocalciférol n'a eu aucun effet sur l'activité du SRA (réponse du flux plasmatique rénal au captopril, PRA, AngII) ni sur la PA 24 h. / ergocalciferol had no effect on RAS activity or 24-h BP.
- **PMID 25775274** (méta-analyse, 46 essais, 4541 participants) : PAS 0,0 mmHg (IC95 % -0,8 à 0,8), PAD -0,1 (-0,6 à 0,5). Une correction (erratum 2025) existe ; l'article n'est pas rétracté. / no BP effect; an erratum (2025) exists, not retracted.
- **PMID 31830258** (RCT, 48 patients IRC 3-4 sous IEC/ARA2, 6 doses supervisées de 100 000 UI cholécalciférol vs placebo, 52 semaines) : pas de différence de masse VG ; pas de signal de sécurité rapporté dans le résumé ; petit effectif. / no LV mass difference; small sample.
- **PMID 36853379** (méta-analyse, 22 essais, 12 952 participants, 3200-4000 UI/j de D3 ≥ 6 mois) : RR d'hypercalcémie 2,21 (1,26-3,87), ~4/1000 ; RR chutes 1,25, hospitalisation 1,16 ; pas de différence pour hypercalciurie, calculs, mortalité ; déclaration des événements indésirables incomplète.

Lu mais non cité : PMID 33694311 (post hoc, lisinopril, patients aussi sous vitamine D/placebo ; ne teste pas l'interaction).

## Mécanisme / Mechanism
Pas de mécanisme d'interaction démontré dans les sources lues. L'hypercalcémie sous fortes doses de D3 (36853379) est le point de sécurité à garder en tête chez une personne dont la fonction rénale est suivie ; les effets rénaux/kaliémiques du ramipril sont connus de mémoire (non vérifiés ici).
No interaction mechanism demonstrated in the sources read. Hypercalcemia at high D3 doses is the safety point to keep in mind; ramipril's renal/potassium effects are from memory (not verified here).

## Ce qui n'a pas pu être vérifié / Not verified
- Aucune étude dédiée D3 + ramipril trouvée (recherche PubMed « vitamin D AND ramipril » : résultats non pertinents sur titres). / No dedicated study found.
- Fiches produit (RCP/étiquettes) non consultées. / Product labels not consulted.
- Kaliémie et créatinine sous association : non couvertes par les résumés lus.

## Bloc JSON
```json
{
 "id": "vitamin_d3_plus_ramipril",
 "pair_a": "Vitamin D3",
 "pair_b": "Ramipril",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + ramipril",
 "name_en": "Vitamin D3 + ramipril",
 "subtitle_fr": "Aucune interaction cliniquement documentée ; données directes absentes",
 "subtitle_en": "No clinically documented interaction; direct data absent",
 "verdict_fr": "NEUTRE (gravité 1) : aucun essai ni cas publié lu ne montre d'interaction cliniquement significative entre la vitamine D3 et le ramipril. L'absence de données n'est pas une preuve de neutralité : aucun essai n'a testé cette association comme question principale.",
 "verdict_en": "NEUTRAL (severity 1): none of the trials or reviews read shows a clinically significant interaction between vitamin D3 and ramipril. Absence of data is not proof of neutrality: no trial tested this combination as its primary question.",
 "mechanism_fr": "Aucun mécanisme d'interaction pharmacocinétique démontré dans les sources lues. Sur le plan pharmacodynamique, la vitamine D a été étudiée comme modulateur du système rénine-angiotensine (cible du ramipril) : un essai randomisé chez des adultes carencés sans hypertension n'a trouvé aucun effet de l'ergocalciférol sur l'activité du SRA ni sur la pression artérielle (PMID 28033130). Des doses élevées de vitamine D3 augmentent le risque d'hypercalcémie (PMID 36853379), point à garder en tête avec un traitement qui touche la fonction rénale (mécanisme du ramipril sur le rein : mémoire, non vérifié).",
 "mechanism_en": "No pharmacokinetic interaction mechanism was shown in the sources read. Pharmacodynamically, vitamin D has been studied as a modulator of the renin-angiotensin system (the ramipril target): a randomized trial in deficient adults without hypertension found no effect of ergocalciferol on RAS activity or blood pressure (PMID 28033130). High-dose vitamin D3 raises the risk of hypercalcemia (PMID 36853379), worth keeping in mind with a drug that acts on kidney function (ramipril's renal effects: from memory, not verified).",
 "clinical_evidence_fr": "Pas d'essai dédié à l'association. (1) Méta-analyse de 46 essais (4541 participants) : la vitamine D n'a pas modifié la pression artérielle (PAS 0,0 mmHg, IC95 % -0,8 à 0,8) (PMID 25775274). (2) Essai chez 48 patients atteints d'IRC de stade 3-4 sous IEC ou ARA2 : 6 doses supervisées de 100 000 UI de cholécalciférol vs placebo n'ont pas changé la masse ventriculaire gauche (PMID 31830258) ; l'abstract ne rapporte pas de signal de sécurité propre à l'association, mais l'effectif est faible. (3) Méta-analyse de 22 essais (12 952 participants) : à 3200-4000 UI/j de vitamine D3, le RR d'hypercalcémie est de 2,21 (IC95 % 1,26-3,87), soit environ 4 cas pour 1000 (PMID 36853379). Limites : ces essais ne ciblent pas l'interaction ; les populations sont hétérogènes ; kaliémie et fonction rénale sous association non évaluées dans les résumés lus.",
 "clinical_evidence_en": "No trial dedicated to the combination. (1) Meta-analysis of 46 trials (4541 participants): vitamin D did not change blood pressure (SBP 0.0 mm Hg, 95% CI -0.8 to 0.8) (PMID 25775274). (2) Trial in 48 stage 3-4 CKD patients on ACE inhibitor or ARB: 6 observed doses of 100,000 IU cholecalciferol vs placebo did not change left ventricular mass (PMID 31830258); the abstract reports no safety signal specific to the combination, but the sample is small. (3) Meta-analysis of 22 trials (12,952 participants): at 3200-4000 IU/day of vitamin D3 the RR of hypercalcemia was 2.21 (95% CI 1.26-3.87), about 4 cases per 1000 (PMID 36853379). Limits: these studies did not target the interaction; populations are heterogeneous; potassium and kidney function under the combination were not assessed in the abstracts read.",
 "guidance_fr": "Aucun conseil posologique personnel. Si vous prenez du ramipril sur ordonnance et envisagez un supplément de vitamine D3, à discuter avec votre médecin ou pharmacien, surtout en cas de maladie rénale, de taux de calcium élevé ou de doses élevées ; lui demander si un suivi biologique (calcium, fonction rénale) est utile. Ne pas arrêter ni modifier le ramipril de votre propre initiative.",
 "guidance_en": "No personal dosing advice. If you take ramipril on prescription and are considering a vitamin D3 supplement, discuss it with your doctor or pharmacist, especially with kidney disease, high calcium levels or high doses; ask whether lab monitoring (calcium, kidney function) is useful. Do not stop or change ramipril on your own.",
 "pmids": [
  "28033130",
  "25775274",
  "31830258",
  "36853379"
 ],
 "refs": [
  {
   "label": "PubMed 28033130 – McMullan 2017, vitamin D and RAS activation (RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28033130/"
  },
  {
   "label": "PubMed 25775274 – Beveridge 2015, vitamin D and blood pressure (meta-analysis)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25775274/"
  },
  {
   "label": "PubMed 31830258 – Banerjee 2021, cholecalciferol in CKD patients on ACEi/ARB (RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31830258/"
  },
  {
   "label": "PubMed 36853379 – Zittermann 2023, 3200-4000 IU/day and adverse events (meta-analysis)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36853379/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.