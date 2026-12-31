<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_ketotifen | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Créatine monohydrate + kétotifène (OTC × Rx) — audit des preuves / evidence audit

## FR
**Constat :** aucune donnée clinique humaine sur cette association. Le type NEUTRAL (gravité 1) est une classification par défaut ; **l'absence de données n'est pas une preuve de neutralité**.

- Recherche PubMed « creatine AND ketotifen » : 1 résultat (PMID 18193110), étude de cœurs de rat isolés ; la créatine kinase n'y est qu'un marqueur de lésion. Aucun lien avec la supplémentation en créatine.
- Recherches complémentaires (créatine + mastocytes/histamine/antihistaminiques ; créatine + allergie) : rien sur une interaction humaine.
- Donnée indirecte (PMID 30913162) : essai randomisé en double aveugle, 19 footballeurs, créatine 0,3 g/kg/j 1 semaine puis 5 g/j 7 semaines ; tendances non significatives (P = 0,056 ; 0,070) vers plus d'inflammation des voies aériennes, plus nettes chez les atopiques. Très petit effectif ; ne concerne pas le kétotifène.
- Non lu / non vérifié : résumés de produit (RCP) du kétotifène, bases d'interactions, pharmacocinétique. Aucun mécanisme pharmacocinétique établi par les sources lues.

**Discussion avec le médecin :** le kétotifène est un médicament sur ordonnance ; toute décision d'association se discute avec le médecin ou le pharmacien.

## EN
**Finding:** no human clinical data on this combination. NEUTRAL (severity 1) is a default classification; **absence of data is not proof of neutrality**.

- PubMed 'creatine AND ketotifen': 1 hit (PMID 18193110), isolated rat hearts; creatine kinase is only an injury marker. Unrelated to creatine supplementation.
- Additional searches (creatine + mast cells/histamine/antihistamines; creatine + allergy): nothing on a human interaction.
- Indirect (PMID 30913162): randomised double-blind trial, 19 soccer players, creatine 0.3 g/kg/day for 1 week then 5 g/day for 7 weeks; non-significant trends (P = 0.056; 0.070) towards more airway inflammation, clearer in atopic players. Very small; does not involve ketotifen.
- Not read / not verified: ketotifen product labels, interaction databases, pharmacokinetics. No pharmacokinetic mechanism established from the sources read.

**Doctor discussion:** ketotifen is a prescription drug; any decision on combining should be discussed with a doctor or pharmacist.

## Fiche proposée / proposed entry
```json
{
 "id": "creatine_monohydrate_plus_ketotifen",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Ketotifen",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + kétotifène",
 "name_en": "Creatine monohydrate + ketotifen",
 "subtitle_fr": "Aucune donnée directe : l'absence de preuve n'est pas une preuve d'innocuité",
 "subtitle_en": "No direct data: absence of evidence is not evidence of safety",
 "verdict_fr": "Aucune étude humaine ni aucun signal d'interaction trouvé pour cette association dans PubMed. Classée NEUTRAL (gravité 1) par défaut, faute de données : cela ne démontre pas l'absence d'interaction.",
 "verdict_en": "No human study or interaction signal was found for this combination in PubMed. Classified NEUTRAL (severity 1) by default for lack of data: this does not demonstrate that no interaction exists.",
 "mechanism_fr": "Aucun mécanisme d'interaction établi dans les sources lues. Le kétotifène est un antihistaminique H1 / stabilisateur de mastocytes sur ordonnance (étude animale : atténuation de la dégranulation mastocytaire cardiaque chez le rat, PMID 18193110, sans rapport avec la créatine). Un essai chez de jeunes footballeurs sous créatine n'a pas montré d'effet significatif sur les voies aériennes, mais des tendances défavorables, surtout chez les sujets atopiques (PMID 30913162) ; cela n'établit aucun lien avec le kétotifène.",
 "mechanism_en": "No interaction mechanism is established in the sources read. Ketotifen is a prescription H1 antihistamine / mast-cell stabiliser (animal study: reduced cardiac mast-cell degranulation in rat hearts, PMID 18193110, unrelated to creatine). A trial in young soccer players on creatine showed no significant airway effect but unfavourable trends, mainly in atopic subjects (PMID 30913162); this establishes no link with ketotifen.",
 "clinical_evidence_fr": "La recherche PubMed « creatine AND ketotifen » ne renvoie qu'un article (PMID 18193110), une étude chez le rat où « creatine kinase » n'est qu'un marqueur de lésion : sans valeur pour l'humain. Aucun essai ni série de cas humains sur l'association. Seule donnée indirecte : essai randomisé en double aveugle, 19 footballeurs de 16-21 ans, créatine 0,3 g/kg/j une semaine puis 5 g/j sept semaines ; tendances (P = 0,056 et 0,070) à plus d'inflammation et de réactivité des voies aériennes, plus marquées chez les atopiques ; les auteurs ne peuvent exclure un effet défavorable (PMID 30913162). Effectif très faible, résultats non significatifs.",
 "clinical_evidence_en": "A PubMed search for 'creatine AND ketotifen' returns a single article (PMID 18193110), a rat study where creatine kinase is only an injury marker: not relevant to humans. No human trial or case series on the combination. The only indirect data: a randomised double-blind trial in 19 soccer players aged 16-21, creatine 0.3 g/kg/day for one week then 5 g/day for seven weeks; trends (P = 0.056 and 0.070) towards more airway inflammation and responsiveness, more pronounced in atopic players; the authors cannot exclude an adverse effect (PMID 30913162). Very small sample, non-significant results.",
 "guidance_fr": "Ketotifène = médicament sur ordonnance : si vous le prenez (par exemple pour une allergie ou de l'asthme) et envisagez la créatine, parlez-en à votre médecin ou pharmacien, d'autant plus en cas d'asthme ou d'atopie. Aucune donnée ne permet de dire que l'association est sûre ou dangereuse.",
 "guidance_en": "Ketotifen is a prescription drug: if you take it (for example for allergy or asthma) and are considering creatine, discuss it with your doctor or pharmacist, especially with asthma or atopy. No data allow us to say the combination is safe or unsafe.",
 "pmids": [
  "30913162",
  "18193110"
 ],
 "refs": [
  {
   "label": "PubMed 30913162 - Simpson et al., creatine and airways in youth elite soccer players",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30913162/"
  },
  {
   "label": "PubMed 18193110 - Jaggi et al., mast cell modulators (ketotifen) in rat ischemia-reperfusion",
   "url": "https://pubmed.ncbi.nlm.nih.gov/18193110/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
