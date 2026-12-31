<!-- task_key=supplement_evidence_audit:n_acetylcysteine_nac_standalone_cysteine_prodrug | type=supplement_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# N-acétylcystéine (NAC) seule : audit de preuves humaines

Verdict : TIER_3. Candidate absente de atlas.json et backlog.json (seul GlyNAC, tier 2, est présent). Complément OTC (rx:false) ; aucun conseil de dose personnel.

## Ce qui est établi (résumés PubMed lus)
- Pharmacocinétique : biodisponibilité orale 4,0 % (NAC réduite) et 9,1 % (NAC totale), n=6 (3360052).
- BPCO : PANTHEON, RR 0,78 des exacerbations (24621680) ; méta-analyse de 9 essais sans bénéfice significatif (36927162). Les résultats sont discordants.
- Fibrose pulmonaire : NAC seule sans effet sur la CVF (24836309). La trithérapie avec corticoïde et azathioprine a augmenté décès et hospitalisations (22607134).
- Psychiatrie en appoint : signal dans la schizophrénie seulement, hétérogénéité I2=84 % (29457216).
- Seniors : GlyNAC (35975308) est une association ; pas d'attribution à la NAC.

## Pourquoi tier 3
Plausibilité biologique (précurseur du glutathion) et tolérance correcte dans les essais, mais aucune preuve anti-âge en monothérapie, biodisponibilité orale faible, résultats cliniques mixtes ou nuls. Pas de signal de danger propre à la NAC seule dans les sources lues.

## Non vérifié
Limites EFSA/NIH, fiche LiverTox (hépatotoxicité, interactions), effets indésirables digestifs, interaction avec la nitroglycérine, statut réglementaire OTC par pays, texte intégral de tous les articles (De Caro : résumé tronqué).

```json
{
 "id": "nac_standalone",
 "tier": 3,
 "category": "cells",
 "rx": false,
 "name_fr": "N-acétylcystéine (NAC, précurseur de la cystéine seul)",
 "name_en": "N-Acetylcysteine (NAC, standalone cysteine prodrug)",
 "subtitle_fr": "Précurseur du glutathion, médicament ancien : aucun essai anti-âge en monothérapie",
 "subtitle_en": "Glutathione precursor, long-established drug: no standalone anti-aging trial",
 "verdict_fr": "Pas de preuve humaine de bénéfice anti-âge en monothérapie. Les essais portent sur des maladies : BPCO (résultats discordants), fibrose pulmonaire (nul), psychiatrie en appoint (signal limité à la schizophrénie). Bien toléré dans ces essais ; la biodisponibilité orale est faible.",
 "verdict_en": "No human evidence of standalone anti-aging benefit. Trials address diseases: COPD (discordant results), pulmonary fibrosis (null), adjunctive psychiatry (signal limited to schizophrenia). Well tolerated in these trials; oral bioavailability is low.",
 "profile_fr": "Surtout pertinent pour des adultes qui s'y intéressent par curiosité sur le glutathion ; chez une personne atteinte de BPCO, de fibrose pulmonaire ou d'une maladie psychiatrique, la décision relève du médecin. Non recommandé en autotraitement dans ces maladies.",
 "profile_en": "Mainly of interest to adults curious about glutathione; for anyone with COPD, pulmonary fibrosis or a psychiatric illness, the decision belongs with their physician. Not a self-treatment for those conditions.",
 "dose_form_fr": "Complément OTC (selon les pays, statut variable). Régimes observés dans les essais, non une recommandation : 600 mg deux fois par jour pendant 1 an (PANTHEON, comprimé) ; 400 mg en dose unique orale en pharmacocinétique (Olsson). Pas de conseil de dose personnel : en parler au médecin ou au pharmacien.",
 "dose_form_en": "OTC supplement (status varies by country). Regimens observed in trials, not a recommendation: 600 mg twice daily for 1 year (PANTHEON, tablet); a single 400 mg oral dose in pharmacokinetics (Olsson). No personal dose advice: discuss with a physician or pharmacist.",
 "safety_fr": "Dans PANTHEON (n=495 par bras analysé pour la sécurité), événements indésirables 29 % (NAC) contre 26 % (placebo), graves 48 contre 46. La méta-analyse psychiatrique (6 essais, n=701) note des effets indésirables et abandons similaires à ceux du contrôle. Non vérifié ici (mémoire, non vérifié) : troubles digestifs, réactions anaphylactoïdes surtout par voie intraveineuse, interaction avec la nitroglycérine (vasodilatation). Limites EFSA/NIH et fiche LiverTox non lues : à vérifier. Dans PANTHER-IPF 2012, la trithérapie prednisone + azathioprine + NAC a augmenté décès (8 contre 1) et hospitalisations (23 contre 7) face au placebo ; ce résultat concerne l'association, pas la NAC seule (NAC seule vs placebo, 2014 : décès 4,9 % contre 2,5 %, p=0,30).",
 "safety_en": "In PANTHEON (n=495 per arm in the safety set), adverse events were 29% (NAC) vs 26% (placebo), serious 48 vs 46. The psychiatric meta-analysis (6 trials, n=701) reports adverse reactions and discontinuations similar to control. Not verified here (memory, unverified): digestive upset, anaphylactoid reactions mainly with intravenous use, nitroglycerin interaction (vasodilation). EFSA/NIH limits and the LiverTox entry were not read: to be checked. In PANTHER-IPF 2012, prednisone + azathioprine + NAC increased deaths (8 vs 1) and hospitalizations (23 vs 7) versus placebo; this concerns the combination, not NAC alone (NAC alone vs placebo, 2014: death 4.9% vs 2.5%, p=0.30).",
 "human_evidence_fr": "Aucun essai anti-âge de NAC seule n'a été retrouvé. BPCO : PANTHEON (n=1006, 600 mg x2/j, 1 an, financé par un fabricant) : 1,16 contre 1,49 exacerbations par patient-an, RR 0,78 (IC95 % 0,67-0,90) ; mais la méta-analyse de 9 essais (1061 contre 1076 patients) ne trouve pas de réduction significative des exacerbations ni du déclin de VEMS. Fibrose pulmonaire : NAC seule vs placebo (133 contre 131) : variation de CVF -0,18 L contre -0,19 L, p=0,77. Psychiatrie (appoint) : amélioration de la psychopathologie globale dans la schizophrénie (DMS -0,74 ; IC95 % -1,43 à -0,06 ; I2=84 %), pas dans le trouble bipolaire ni de façon nette dans la dépression. Chez les seniors, l'essai GlyNAC (n=24 âgés, 16 semaines) porte sur l'association glycine + NAC, sans bras NAC seule : il ne permet pas d'attribuer l'effet à la NAC.",
 "human_evidence_en": "No standalone-NAC anti-aging trial was found. COPD: PANTHEON (n=1006, 600 mg twice daily, 1 year, manufacturer-funded): 1.16 vs 1.49 exacerbations per patient-year, RR 0.78 (95% CI 0.67-0.90); but a meta-analysis of 9 trials (1061 vs 1076 patients) found no significant reduction in exacerbations or FEV1 decline. Pulmonary fibrosis: NAC alone vs placebo (133 vs 131): FVC change -0.18 L vs -0.19 L, p=0.77. Psychiatry (adjunct): improvement in total psychopathology in schizophrenia (SMD -0.74; 95% CI -1.43 to -0.06; I2=84%), not in bipolar disorder nor clearly in depression. In older adults, the GlyNAC trial (24 older adults, 16 weeks) tested glycine + NAC with no NAC-alone arm: the effect cannot be attributed to NAC.",
 "pk_liver_fr": "Biodisponibilité orale faible : 4,0 % pour la NAC réduite et 9,1 % pour la NAC totale chez 6 volontaires sains (400 mg per os contre 200 mg IV ; demi-vie terminale de la NAC totale 6,25 h par voie orale) (Olsson 1988). Cela évoque un fort effet de premier passage (mémoire, non vérifié : intestin et foie). De Caro 1989 (12 sujets) : absorption rapide, sans différence de tmax entre doses ; résumé tronqué, détails non lus. Aucune donnée dans les sources lues sur la hausse du glutathion tissulaire après NAC orale seule chez l'humain sain.",
 "pk_liver_en": "Low oral bioavailability: 4.0% for reduced NAC and 9.1% for total NAC in 6 healthy volunteers (400 mg oral vs 200 mg IV; total-NAC terminal half-life 6.25 h orally) (Olsson 1988). This suggests substantial first-pass loss (memory, unverified: gut and liver). De Caro 1989 (12 subjects): rapid absorption, no tmax difference between doses; abstract truncated, details not read. The sources read give no data on tissue glutathione rise after oral NAC alone in healthy people.",
 "pmids": [
  "3360052",
  "2757663",
  "24621680",
  "36927162",
  "29457216",
  "24836309",
  "22607134",
  "35975308"
 ],
 "refs": [
  {
   "label": "PubMed Olsson 1988, biodisponibilité orale NAC / oral bioavailability",
   "url": "https://pubmed.ncbi.nlm.nih.gov/3360052/"
  },
  {
   "label": "PubMed De Caro 1989, PK NAC orale / oral PK",
   "url": "https://pubmed.ncbi.nlm.nih.gov/2757663/"
  },
  {
   "label": "PubMed PANTHEON 2014, BPCO / COPD",
   "url": "https://pubmed.ncbi.nlm.nih.gov/24621680/"
  },
  {
   "label": "PubMed Huang 2023, méta-analyse BPCO / COPD meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36927162/"
  },
  {
   "label": "PubMed Zheng 2018, méta-analyse psychiatrie / psychiatry meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29457216/"
  },
  {
   "label": "PubMed PANTHER-IPF 2014, NAC seule / NAC alone",
   "url": "https://pubmed.ncbi.nlm.nih.gov/24836309/"
  },
  {
   "label": "PubMed PANTHER-IPF 2012, trithérapie / triple therapy",
   "url": "https://pubmed.ncbi.nlm.nih.gov/22607134/"
  },
  {
   "label": "PubMed Kumar 2023, GlyNAC (association) / GlyNAC (combination)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/35975308/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.