<!-- task_key=generics_evidence_audit:minodronate | type=generics_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Minodronate : audit des preuves (résumé à discuter avec le médecin)

Médicament sur ordonnance, bisphosphonate. Ce texte n'est pas un conseil posologique ni d'automédication ; les schémas cités sont ceux observés dans les essais.

## Ce que disent les sources lues
- **JOINT-04 (PMID 32870712)** : 3896 femmes de plus de 60 ans randomisées, minodronate vs raloxifène. Pas de différence significative sur les fractures (RTI 0,94 ; 0,86 ; 1,22). Densité lombaire plus élevée sous minodronate. 4 vs 6 effets indésirables graves.
- **ONJ (PMID 30719580)** : aucun cas établi ; expositions osseuses suspectes 6,14 vs 3,38 pour 1000 patients-années (HR 1,82, 0,84-3,93).
- **Phase III chinoise (PMID 41034401)** : 330 femmes, 50 mg toutes les 4 semaines vs alendronate 70 mg hebdomadaire, 48 semaines : non-infériorité sur la densité osseuse. Promoteur industriel (conflit d'intérêts déclaré).
- **Méta-analyse (PMID 33019463)** : 13 études, 3740 patients, RR fracture vertébrale 0,52 ; études hétérogènes, comparateurs variés.

## Verdict : TIER_3
Preuves humaines correctes dans l'ostéoporose, mais aucun essai de longévité ; pas de supériorité fracturaire démontrée face au raloxifène. Statut hors AMM pour toute indication de longévité. Contre-indications et suivi biologique : (mémoire, non vérifié), à voir avec le médecin.

## Non lu
Essais pivots japonais, données pharmacocinétiques, notice officielle.

```json
{
 "id": "minodronate",
 "tier": 3,
 "category": "muscle",
 "rx": true,
 "name_fr": "Minodronate",
 "name_en": "Minodronate",
 "subtitle_fr": "Bisphosphonate oral étudié dans l'ostéoporose (essais surtout japonais et chinois)",
 "subtitle_en": "Oral bisphosphonate studied in osteoporosis (mostly Japanese and Chinese trials)",
 "verdict_fr": "Données humaines réelles mais limitées à l'ostéoporose : pas de non-infériorité démontrée sur les fractures face au raloxifène (JOINT-04) ; aucune donnée de longévité chez l'adulte en bonne santé. À discuter avec le médecin uniquement.",
 "verdict_en": "Real human data but limited to osteoporosis: JOINT-04 showed no statistical difference in fracture rates versus raloxifene; no longevity data in healthy adults. For discussion with a doctor only.",
 "profile_fr": "Médicament sur ordonnance (bisphosphonate), indication d'ostéoporose ; usage « longévité » hors AMM, non étayé par les essais lus.",
 "profile_en": "Prescription drug (bisphosphonate) for osteoporosis; any 'longevity' use is off-label and not supported by the trials read.",
 "dose_form_fr": "Schéma observé dans un essai de phase III chinois : comprimé de 50 mg toutes les 4 semaines pendant 48 semaines, contre alendronate 70 mg hebdomadaire. Aucune recommandation posologique personnelle : décision du médecin.",
 "dose_form_en": "Regimen observed in a Chinese phase III trial: 50 mg tablet every 4 weeks for 48 weeks, versus alendronate 70 mg weekly. No personal dosing advice: a doctor's decision.",
 "safety_fr": "Dans JOINT-04, 4 effets indésirables graves sous minodronate et 6 sous raloxifène. Ostéonécrose de la mâchoire : aucun cas confirmé sur 2 ans, mais des expositions osseuses suspectes (6,14 pour 1000 patients-années, contre 3,38 sous raloxifène, différence non significative). Dans l'essai chinois, pas de nouveau signal de sécurité face à l'alendronate. Contre-indications, risque œsophagien, hypocalcémie et fonction rénale : classe des bisphosphonates, (mémoire, non vérifié) ; à vérifier auprès du médecin.",
 "safety_en": "In JOINT-04, 4 serious adverse reactions occurred with minodronate and 6 with raloxifene. Osteonecrosis of the jaw: no established case over 2 years, but suspected bone exposure (6.14 per 1000 patient-years versus 3.38 with raloxifene, not significant). The Chinese trial found no new safety signal versus alendronate. Contraindications, oesophageal risk, hypocalcaemia and kidney function: bisphosphonate class issues (memory, not verified); to check with a doctor.",
 "human_evidence_fr": "JOINT-04 (3896 femmes randomisées, plus de 60 ans, ostéoporose) : rapports de taux d'incidence minodronate vs raloxifène 0,94 (0,78-1,13) pour les fractures ostéoporotiques et 0,86 (0,70-1,05) pour les vertébrales, sans différence significative ; densité osseuse lombaire supérieure sous minodronate. Phase III chinoise (330 femmes) : à 48 semaines, densité lombaire +4,61 % vs +4,55 % sous alendronate, non-infériorité. Méta-analyse de 13 études (3740 patients) : risque relatif de fracture vertébrale 0,52 (0,363-0,744) vs autres traitements (études hétérogènes).",
 "human_evidence_en": "JOINT-04 (3896 women randomised, over 60, osteoporosis): incidence rate ratios minodronate vs raloxifene 0.94 (0.78-1.13) for osteoporotic and 0.86 (0.70-1.05) for vertebral fractures, no significant difference; lumbar bone density higher with minodronate. Chinese phase III (330 women): at 48 weeks lumbar BMD +4.61% vs +4.55% with alendronate, non-inferior. Meta-analysis of 13 studies (3740 patients): vertebral fracture relative risk 0.52 (0.363-0.744) versus other drugs (heterogeneous studies).",
 "pk_liver_fr": "Pharmacocinétique et métabolisme hépatique non lus dans les sources ; suivi biologique (calcium, vitamine D, créatinine/DFGe) : habituel pour la classe, (mémoire, non vérifié), à voir avec le médecin.",
 "pk_liver_en": "Pharmacokinetics and hepatic metabolism were not read in the sources; monitoring (calcium, vitamin D, creatinine/eGFR) is usual for the class (memory, not verified), to discuss with a doctor.",
 "pmids": [
  "32870712",
  "33019463",
  "30719580",
  "41034401"
 ],
 "refs": [
  {
   "label": "JOINT-04, minodronate vs raloxifene (Curr Med Res Opin 2020)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/32870712/"
  },
  {
   "label": "Meta-analysis of minodronate (Medicine 2020)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33019463/"
  },
  {
   "label": "ONJ incidence in JOINT-04 (J Bone Miner Metab 2019)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30719580/"
  },
  {
   "label": "Monthly minodronate vs weekly alendronate, China phase III (Acta Pharmacol Sin)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41034401/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
