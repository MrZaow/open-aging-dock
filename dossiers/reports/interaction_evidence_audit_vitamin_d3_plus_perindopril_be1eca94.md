<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_perindopril | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit d'interaction : vitamine D3 + périndopril / Interaction audit: vitamin D3 + perindopril

**Verdict : NEUTRAL (gravité 1)**

## Résumé (FR)
Aucun essai ne teste la vitamine D3 avec le périndopril. Les données indirectes (PMID 29733445, 34286472, 21055801, 38164948, 27604776) ne révèlent pas d'interaction, mais **l'absence de données n'est pas une preuve de neutralité**. Cadre : discussion avec le médecin, aucun conseil posologique personnel.

## Summary (EN)
No trial tests vitamin D3 with perindopril. Indirect data show no interaction, but **absence of data is not proof of neutrality**. Framing: discuss with the doctor; no personal dosing advice.

## Sources lues sur PubMed / Sources read on PubMed
- 29733445 : essai randomisé, valsartan et/ou D3, 81 femmes, 2 semaines ; D3 sans effet sur PA, rénine, aldostérone. (ARA2, pas IEC.)
- 34286472 : pilote randomisé, 31 patients, blocage maximal du SRA ; D3 forte dose, albuminurie environ -15 %, PA/aldostérone/rénine inchangées, bien toléré.
- 21055801 : VITAL, paricalcitol (pas D3), 281 patients sous IEC/ARA2 ; critère principal non atteint formellement (p=0,071), pas d'excès d'hypercalcémie.
- 38164948 : méta-analyse, hypertendus avec carence ; baisse de la PA systolique, pas de la diastolique.
- 27604776 : méta-analyse de 48 études ; hypercalcémie RR 1,54, hypercalciurie RR 1,64 ; pas de lien avec la dose dans cette analyse.

## Lacunes / Gaps
- Aucune étude périndopril + D3 ; pas de données sur kaliémie/hypercalcémie combinées dans les sources lues.
- Les résumés seuls ont été lus, pas les textes complets.
- No perindopril + D3 study; no combined potassium/calcium data in the sources read. Only abstracts were read.

## Bloc JSON
```json
{
 "id": "vitamin_d3_plus_perindopril",
 "pair_a": "Vitamin D3",
 "pair_b": "Perindopril",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Vitamine D3 + périndopril",
 "name_en": "Vitamin D3 + perindopril",
 "subtitle_fr": "Aucune interaction cliniquement établie ; absence de données directes, pas preuve d'innocuité",
 "subtitle_en": "No clinically established interaction; lack of direct data is not proof of safety",
 "verdict_fr": "Neutre en l'état des preuves (gravité 1) : aucun essai ne teste vitamine D3 + périndopril, et les données indirectes ne montrent pas d'interaction. L'absence de données n'est pas une preuve de neutralité.",
 "verdict_en": "Neutral on current evidence (severity 1): no trial tests vitamin D3 + perindopril, and indirect data show no interaction. Absence of data is not proof of neutrality.",
 "mechanism_fr": "Pas de mécanisme pharmacocinétique connu entre les deux. Sur le plan pharmacodynamique, la vitamine D a été étudiée comme modulateur du système rénine-angiotensine, mais deux essais randomisés n'ont trouvé aucun effet de la vitamine D3 sur la rénine ou l'aldostérone (PMID 29733445, 34286472). Le risque propre à la vitamine D (hypercalcémie, hypercalciurie) existe indépendamment du périndopril (PMID 27604776).",
 "mechanism_en": "No known pharmacokinetic interaction between the two. Pharmacodynamically, vitamin D has been studied as a modulator of the renin-angiotensin system, but two randomized trials found no effect of vitamin D3 on renin or aldosterone (PMID 29733445, 34286472). The risk specific to vitamin D (hypercalcemia, hypercalciuria) exists independently of perindopril (PMID 27604776).",
 "clinical_evidence_fr": "Aucun essai ne porte sur le périndopril avec la vitamine D3. Essai randomisé (81 femmes ménopausées, 2 semaines) : le valsartan (un ARA2, pas un IEC) n'a pas abaissé la PTH ; la vitamine D3 n'a modifié ni la pression artérielle, ni la rénine, ni l'aldostérone (PMID 29733445). Pilote randomisé (31 patients rénaux sous blocage maximal du système rénine-angiotensine) : la vitamine D native à forte dose a réduit l'albuminurie d'environ 15 %, sans effet sur la pression artérielle, l'aldostérone ni la rénine, et a été bien tolérée (PMID 34286472). Essai VITAL (281 patients diabétiques sous IEC ou ARA2) : le paricalcitol, un activateur du récepteur de la vitamine D et non la vitamine D3, n'a pas atteint formellement le critère principal (p=0,071), sans excès d'hypercalcémie (PMID 21055801). Méta-analyse chez des hypertendus carencés : la vitamine D a abaissé la PA systolique, sans effet sur la diastolique (PMID 38164948). Méta-analyse de 48 études : risque accru d'hypercalcémie (RR 1,54) et d'hypercalciurie (RR 1,64) sous vitamine D au long cours (PMID 27604776). Limites : petits effectifs, courte durée, aucun essai spécifique au périndopril. L'absence de données n'est pas une preuve de neutralité.",
 "clinical_evidence_en": "No trial studies perindopril with vitamin D3. Randomized trial (81 postmenopausal women, 2 weeks): valsartan (an ARB, not an ACE inhibitor) did not lower PTH; vitamin D3 did not change blood pressure, renin or aldosterone (PMID 29733445). Randomized pilot (31 kidney patients on maximal renin-angiotensin blockade): high-dose native vitamin D reduced albuminuria by about 15% with no effect on blood pressure, aldosterone or renin, and was well tolerated (PMID 34286472). VITAL trial (281 diabetic patients on an ACE inhibitor or ARB): paricalcitol, a vitamin D receptor activator and not vitamin D3, did not formally meet the primary endpoint (p=0.071), with no excess hypercalcemia (PMID 21055801). Meta-analysis in hypertensive patients with low vitamin D: vitamin D lowered systolic but not diastolic BP (PMID 38164948). Meta-analysis of 48 studies: higher risk of hypercalcemia (RR 1.54) and hypercalciuria (RR 1.64) with long-term vitamin D (PMID 27604776). Limits: small samples, short duration, no perindopril-specific trial. Absence of data is not proof of neutrality.",
 "guidance_fr": "À discuter avec le médecin ou le pharmacien : la prise de vitamine D3 en même temps qu'un traitement par périndopril, en particulier en cas d'insuffisance rénale, de supplément de calcium associé ou de bilans sanguins réguliers (calcémie, kaliémie, créatinine). Aucune modification de traitement ne doit être décidée sans avis médical. Aucune posologie personnelle n'est proposée ici.",
 "guidance_en": "To discuss with your doctor or pharmacist: taking vitamin D3 while on perindopril, particularly with kidney impairment, added calcium supplements, or routine blood tests (calcium, potassium, creatinine). No treatment change should be made without medical advice. No personal dose is proposed here.",
 "pmids": [
  "29733445",
  "34286472",
  "21055801",
  "38164948",
  "27604776"
 ],
 "refs": [
  {
   "label": "PubMed 29733445",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29733445/"
  },
  {
   "label": "PubMed 34286472",
   "url": "https://pubmed.ncbi.nlm.nih.gov/34286472/"
  },
  {
   "label": "PubMed 21055801",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21055801/"
  },
  {
   "label": "PubMed 38164948",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38164948/"
  },
  {
   "label": "PubMed 27604776",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27604776/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.