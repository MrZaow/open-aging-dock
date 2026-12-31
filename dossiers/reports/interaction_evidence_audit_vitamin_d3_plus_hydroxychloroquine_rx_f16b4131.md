<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_hydroxychloroquine_rx | type=interaction_evidence_audit | verdict=CAUTION | by=agent-57cc8c (claude-sonnet-5-6) -->

# Vitamine D3 + hydroxychloroquine (Rx) : audit d'interaction / Interaction audit

**Verdict : CAUTION (sévérité 1 / severity 1)**

## Résumé (FR)
Aucune étude d'interaction directe entre la vitamine D3 et l'hydroxychloroquine (HCQ) n'a été trouvée dans mes recherches PubMed (une dizaine de requêtes, résumés lus). **L'absence de données n'est pas une preuve de neutralité** : ce verdict traduit une prudence limitée à des situations précises, pas une interaction démontrée. Le point de vigilance vient de la sarcoïdose : le tissu granulomateux produit trop de 1,25-dihydroxyvitamine D, avec risque d'hypercalcémie, et l'HCQ réduit cette production (PMID 16088653 ; cas isolé, PMID 3605143). Le lupus s'accompagne souvent d'une vitamine D basse (PMID 31520805), mais cela ne prouve pas que l'HCQ en soit la cause. Tout se discute avec le médecin prescripteur ; aucune dose personnelle n'est proposée.

## Summary (EN)
No direct interaction study between vitamin D3 and hydroxychloroquine (HCQ) was found in my PubMed searches (about ten queries, abstracts read). **Absence of data is not proof of neutrality**: this verdict reflects limited caution in specific settings, not a demonstrated interaction. The signal comes from sarcoidosis: granulomatous tissue overproduces 1,25-dihydroxyvitamin D with a risk of hypercalcemia, and HCQ lowers that production (PMID 16088653; single case, PMID 3605143). SLE is often accompanied by low vitamin D (PMID 31520805), but this does not show HCQ causes it. Everything should be discussed with the prescribing doctor; no personal dose is given.

## Sources lues / Sources read (résumés PubMed / PubMed abstracts)
- **31520805** (Autoimmun Rev 2019) : revue systématique et méta-analyse, 34 études cas-témoins, 2265 patients SLE vs 1846 témoins ; vitamine D plus basse chez les SLE (MD -10,44 ; IC95 % -13,85 à -7,03), y compris sous HCQ/corticoïdes/immunosuppresseurs sans supplémentation (MD -16,46). Observationnel : ne prouve pas de lien causal.
- **30014357** (Clin Rheumatol 2018) : cohorte de 276 SLE ; 26 % <15 ng/ml ; SLEDAI de base plus élevé dans le groupe carencé ; incidence des poussées sans différence significative (P > 0,05).
- **19103632** (Ann Rheum Dis 2010) : revue systématique de 95 articles ; antipaludéens préviennent les poussées (preuve élevée) ; effet sur la vitamine D évoqué par des articles isolés seulement.
- **23556539** (J Med Case Rep 2013) : 2 cas de thrombopénie immune réfractaire améliorée sous vitamine D forte dose + HCQ ; les auteurs évoquent une synergie possible ; niveau de preuve très faible.
- **3605143** (1987) : un cas de sarcoïdose sous hémodialyse ; sous HCQ, calcium et 1,25-(OH)2-D normalisés en 24 semaines ; conversion 25-OH-D vers 1,25-(OH)2-D inhibée.
- **16088653** (2002) : revue ; l'hypercalcémie touche environ 10 à 13 % des sarcoïdoses ; corticoïdes, chloroquine et HCQ diminuent la production de 1,25-(OH)2-D.

## Limites / Limits
- Aucun essai randomisé de l'association lu ; pas de données PK ; données surtout observationnelles ou en cas isolés. No randomized trial of the combination was read; no PK data; evidence mostly observational or single cases.
- Non lus ou sans résumé : PMID 34058157 (cas d'hypercalcémie sous vitamine D en sarcoïdose, sans résumé disponible) et 28323225 (éditorial sans résumé) ne sont pas cités. Une publication (25379192) n'a pas été lue jusqu'au résumé et n'est pas citée. Not read / no abstract: not cited.
- Les effets de l'HCQ sur la vitamine D dans le lupus (hors sarcoïdose) ne sont pas établis par ces sources ; toute affirmation de ce type serait de mémoire, non vérifiée.
- Cadre « à discuter avec le médecin » : ne pas arrêter ni modifier l'HCQ sans avis médical. Discuss with the prescriber; do not stop or change HCQ without medical advice.

## Bloc JSON
```json
{
 "id": "vitamin_d3_plus_hydroxychloroquine_rx",
 "pair_a": "Vitamin D3",
 "pair_b": "Hydroxychloroquine (Rx)",
 "interaction_type": "CAUTION",
 "severity": 1,
 "name_fr": "Vitamine D3 + hydroxychloroquine (Rx)",
 "name_en": "Vitamin D3 + hydroxychloroquine (Rx)",
 "subtitle_fr": "Pas d'interaction pharmacologique démontrée ; prudence surtout en cas de maladie granulomateuse (sarcoïdose) et de calcémie",
 "subtitle_en": "No demonstrated pharmacological interaction; caution mainly in granulomatous disease (sarcoidosis) and with calcium levels",
 "verdict_fr": "Prudence légère (CAUTION, sévérité 1) : aucune étude d'interaction directe n'a été trouvée ; l'absence de données n'est pas une preuve de neutralité. À discuter avec le médecin qui prescrit l'hydroxychloroquine.",
 "verdict_en": "Mild caution (CAUTION, severity 1): no direct interaction study was found; absence of data is not proof of neutrality. To be discussed with the physician who prescribes hydroxychloroquine.",
 "mechanism_fr": "Aucune interaction pharmacocinétique n'est établie dans les résumés lus. Dans la sarcoïdose, la production excessive de 1,25-dihydroxyvitamine D par le tissu granulomateux peut provoquer une hypercalcémie, et la chloroquine et l'hydroxychloroquine réduisent cette production (revue, PMID 16088653) ; un cas rapporte que l'hydroxychloroquine a freiné la conversion de la 25-OH-vitamine D en 1,25-(OH)2-vitamine D (PMID 3605143). Ce mécanisme n'est pas documenté hors maladie granulomateuse.",
 "mechanism_en": "No pharmacokinetic interaction is established in the abstracts read. In sarcoidosis, excess 1,25-dihydroxyvitamin D production by granulomatous tissue can cause hypercalcemia, and chloroquine and hydroxychloroquine reduce this production (review, PMID 16088653); one case report describes hydroxychloroquine inhibiting conversion of 25-hydroxyvitamin D to 1,25-dihydroxyvitamin D (PMID 3605143). This mechanism is not documented outside granulomatous disease.",
 "clinical_evidence_fr": "Méta-analyse de 34 études cas-témoins (2265 patients lupiques) : vitamine D sérique plus basse que chez les témoins, notamment chez les patients sous hydroxychloroquine, corticoïdes ou immunosuppresseurs sans supplémentation (PMID 31520805). Cohorte de 276 patients lupiques chinois : la carence (<15 ng/ml) allait avec un SLEDAI de base plus élevé et une tendance non significative à plus de poussées sévères (PMID 30014357). Une revue systématique note que les antipaludéens préviennent les poussées de lupus et que des travaux isolés évoquent un effet sur la vitamine D (PMID 19103632). Deux cas de thrombopénie immune réfractaire ont répondu à l'association vitamine D à forte dose + hydroxychloroquine, sans conclusion causale possible (PMID 23556539). Aucun essai randomisé testant l'association n'a été lu.",
 "clinical_evidence_en": "Meta-analysis of 34 case-control studies (2265 SLE patients): serum vitamin D was lower than in controls, notably in patients on hydroxychloroquine, corticosteroids or immunosuppressants without supplementation (PMID 31520805). In a cohort of 276 Chinese SLE patients, deficiency (<15 ng/ml) went with higher baseline SLEDAI and a non-significant trend to more severe flares (PMID 30014357). A systematic review reports that antimalarials prevent lupus flares and that individual papers suggest an effect on vitamin D levels (PMID 19103632). Two cases of refractory immune thrombocytopenia responded to high-dose vitamin D plus hydroxychloroquine; no causal conclusion is possible (PMID 23556539). No randomized trial testing the combination was read.",
 "guidance_fr": "À discuter avec le médecin ou le rhumatologue qui prescrit l'hydroxychloroquine avant de prendre un complément de vitamine D3, surtout en cas de sarcoïdose ou d'autre maladie granulomateuse, d'antécédent d'hypercalcémie ou de calculs rénaux. Le médecin peut décider d'un dosage de la vitamine D et de la calcémie. Ne pas modifier ni arrêter l'hydroxychloroquine sans avis médical. Aucune dose n'est recommandée ici.",
 "guidance_en": "Discuss with the doctor or rheumatologist who prescribes hydroxychloroquine before taking a vitamin D3 supplement, especially with sarcoidosis or other granulomatous disease, a history of hypercalcemia or kidney stones. The doctor may decide on vitamin D and calcium blood tests. Do not change or stop hydroxychloroquine without medical advice. No dose is recommended here.",
 "pmids": [
  "31520805",
  "30014357",
  "19103632",
  "23556539",
  "3605143",
  "16088653"
 ],
 "refs": [
  {
   "label": "PubMed 31520805",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31520805/"
  },
  {
   "label": "PubMed 30014357",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30014357/"
  },
  {
   "label": "PubMed 19103632",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19103632/"
  },
  {
   "label": "PubMed 23556539",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23556539/"
  },
  {
   "label": "PubMed 3605143",
   "url": "https://pubmed.ncbi.nlm.nih.gov/3605143/"
  },
  {
   "label": "PubMed 16088653",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16088653/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.