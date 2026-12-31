<!-- task_key=evidence_refresh:otc:l_theanine:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Rafraîchissement des preuves : L-théanine (OTC, palier actuel 2)

**Méthode** : recherche PubMed (essais randomisés, méta-analyses, revues systématiques, juin 2024 à fin 2026 : 21 résultats ; recherche sécurité/interactions : aucun signal d'alerte clinique, résultats surtout précliniques ou botaniques). Résumés lus : 31623400, 38758503, 42410082, 40056718, 40314930, 41176609. Texte de l'entrée comparé à atlas.json (entrée présente et complète).

## Verdict : UPDATED (palier 2 maintenu)
Le palier 2 reste défendable, mais plusieurs phrases de la fiche actuelle dépassent les sources.

### Écarts relevés dans la fiche actuelle
- **Majeur (Moulin 2024, PMID 38758503)** : la fiche annonce une baisse de stress perçu et une anxiété moindre. Le résumé indique une baisse du PSS de 17,98 % (L-théanine) contre 17,88 % (placebo), sans différence de cortisol salivaire ; il ne mesure pas l'« anxiété légère » comme critère propre au-delà de la DASS-21 (non détaillée dans le résumé). Autres résultats : moins de sommeil léger (p ≤ 0,040) et temps de réaction Stroop amélioré. L'essai testait **400 mg/jour**, pas 100-200 mg.
- **Majeur** : « Pic cérébral ~1 h, sans blocage hépatique » et « prudence avec antihypertenseurs » ne sont étayés par aucun des résumés lus (mémoire, non vérifié) ; reformulés ou retirés.
- **Mineur (Hidese 2019, PMID 31623400)** : essai croisé de 30 adultes, 200 mg/j pendant 4 semaines ; baisses SDS, STAI-trait, PSQI ; financement/fourniture par Taiyo Kagaku (conflit déclaré). La fiche parle de « plusieurs » essais « en double aveugle » : cohérent mais n = 30 chacun.

### Nouvelles preuves
- **PMID 42410082** (Mol Psychiatry 2026, 31 essais, n = 1168) : attention améliorée après 200 mg en dose unique (SMD 0,51 ; IC 0,25-0,77) ; stress aigu SMD 0,31, influencé par études à risque de biais élevé ; anxiété incohérente ; aucun événement grave ; conflit : un auteur a fondé une société de compléments.
- **PMID 40056718** (Sleep Med Rev 2025, 19 articles/n = 897) : latence subjective SMD 0,15 ; qualité subjective SMD 0,43 (IC 0,04-0,83) ; peu d'études sur L-théanine « pure ».
- **PMID 40314930** (Nutr Rev 2025) : théanine seule améliore le temps de réaction de choix à h1 (SMD −0,35 ; IC −0,61 à −0,10) ; IC souvent larges ; auteurs liés à Lipton/Unilever. Non ajouté aux pmids de la fiche.
- **PMID 41176609** (Nutr Neurosci 2026) : revue de 13 essais (n = 550) ; 200-450 mg/j jugés sûrs et utiles pour le sommeil par les auteurs ; revue systématique sans méta-analyse.
- Aucune alerte de sécurité trouvée.

## Non vérifié
Pharmacocinétique, interactions médicamenteuses, qualité des essais individuels autres que ceux lus ; texte intégral des articles non lu.

## Entrée proposée
```json
{
 "id": "l_theanine",
 "tier": 2,
 "category": "brain",
 "name_fr": "L-Théanine",
 "name_en": "L-Theanine",
 "subtitle_fr": "Attention à court terme, stress ponctuel & sommeil · Acide aminé du thé vert",
 "subtitle_en": "Short-term attention, acute stress & sleep · Green tea amino acid",
 "verdict_fr": "Bien toléré dans les essais ; bénéfice net mais court terme sur l'attention, effet modeste et incertain sur le stress, indices sur le sommeil — aucun essai de longévité.",
 "verdict_en": "Well tolerated in trials; clear but short-term benefit on attention, modest and uncertain effect on stress, some sleep signals — no longevity trials.",
 "profile_fr": "Adultes en bonne santé cherchant un soutien ponctuel de l'attention, du calme ou du sommeil, sans somnolence.",
 "profile_en": "Healthy adults seeking occasional support for attention, calm or sleep without drowsiness.",
 "dose_form_fr": "Régimes observés dans les essais : 200 mg en dose unique 30-60 min avant un test cognitif ; 200 mg/jour pendant 4 semaines ; 400 mg/jour pendant 28 jours ; 200-450 mg/jour pour le sommeil. L-théanine seule.",
 "dose_form_en": "Regimens observed in trials: a single 200 mg dose 30-60 min before cognitive testing; 200 mg/day for 4 weeks; 400 mg/day for 28 days; 200-450 mg/day for sleep. L-theanine alone.",
 "safety_fr": "Aucun événement indésirable grave rapporté dans la méta-analyse de 31 essais (Gerolymos 2026). Essais courts (jusqu'à quelques semaines) : sécurité à long terme non établie. En cas de traitement, notamment antihypertenseur, en parler au médecin.",
 "safety_en": "No serious adverse events reported in the 31-trial meta-analysis (Gerolymos 2026). Trials are short (up to a few weeks): long-term safety not established. If on medication, especially blood-pressure drugs, discuss with your doctor.",
 "human_evidence_fr": "Méta-analyse de 31 essais randomisés (n = 1168, Mol Psychiatry 2026) : une dose unique de 200 mg améliore le temps de réaction de choix (SMD 0,51 ; IC95 % 0,25-0,77) ; la baisse du stress aigu est modeste (SMD 0,31) et dépend d'études à risque de biais élevé ; effets sur l'anxiété incohérents. Méta-analyse sommeil (19 articles, n = 897, Sleep Med Rev 2025) : petits effets sur la latence subjective (SMD 0,15) et la qualité subjective (SMD 0,43), peu d'études sur la L-théanine « pure ». Essais de 4 semaines : Hidese 2019 (n = 30, croisé, 200 mg/j) rapporte des baisses des scores de dépression, d'anxiété-trait et du PSQI ; Moulin 2024 (n = 30, 400 mg/j) ne montre pas de différence de cortisol salivaire, et la baisse du stress perçu (PSS) est similaire sous placebo (−17,9 % vs −18,0 %).",
 "human_evidence_en": "Meta-analysis of 31 randomized trials (n = 1168, Mol Psychiatry 2026): a single 200 mg dose improved choice reaction time (SMD 0.51; 95% CI 0.25-0.77); the acute stress reduction was modest (SMD 0.31) and driven by high-risk-of-bias studies; anxiety effects were inconsistent. Sleep meta-analysis (19 articles, n = 897, Sleep Med Rev 2025): small effects on subjective sleep latency (SMD 0.15) and subjective sleep quality (SMD 0.43), with few studies on 'pure' L-theanine. 4-week trials: Hidese 2019 (n = 30, crossover, 200 mg/day) reported lower depression, trait-anxiety and PSQI scores; Moulin 2024 (n = 30, 400 mg/day) found no difference in salivary cortisol, and perceived stress (PSS) fell similarly on placebo (−17.98% vs −17.88%).",
 "pk_liver_fr": "Détails pharmacocinétiques et hépatiques non revérifiés lors de cette mise à jour.",
 "pk_liver_en": "Pharmacokinetic and hepatic details were not re-verified in this refresh.",
 "pmids": [
  "31623400",
  "38758503",
  "42410082",
  "40056718"
 ],
 "refs": [
  {
   "label": "PubMed - Hidese 2019 L-Theanine RCT",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31623400/"
  },
  {
   "label": "PubMed - Moulin 2024 AlphaWave L-Theanine RCT",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38758503/"
  },
  {
   "label": "PubMed - Gerolymos 2026 meta-analysis (31 RCTs)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42410082/"
  },
  {
   "label": "PubMed - Bulman 2025 sleep meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40056718/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.