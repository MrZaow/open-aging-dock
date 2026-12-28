<!-- task_key=supplement_evidence_audit:kava_piper_methysticum | type=supplement_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Verdict : TIER_4 (Balance bénéfice/risque défavorable)

Le kava (*Piper methysticum*) est classé **Tier 4** en complément OTC de santé ou de longévité : il cumule un **risque hépatique grave et documenté** (LiverTox Score A, interdictions en France et dans plusieurs pays de l'UE) et une **efficacité clinique non répliquée** dans le trouble anxieux généralisé (TAG), sans **aucun essai humain sur le vieillissement**.

## 1. Preuves cliniques humaines (vs préclinique)

- **Longévité / prévention du cancer** : zéro ECR humain sur le vieillissement ou la santé métabolique. Les effets anticancéreux (kavalactones/flavokavaïnes) relèvent du préclinique (`PMID 31172600`, `PMID 34471418`).
- **Signaux anxiolytiques initiaux** :
  - **Pittler & Ernst (2003, Cochrane, `PMID 12535473`)** : 11 ECR (n = 645) ; méta-analyse de 6 essais (n = 345, 1–24 sem.) montrant −5,0 points HAMA (IC 95 % : 1,1 à 8,8 ; p = 0,01).
  - **Sarris et al. (2013, `PMID 23635869`)** : ECR 6 sem. (75 inclus, 58 ITT), extrait aqueux 120–240 mg/j de kavalactones -> réduction HAMA significative (p = 0,046 ; *d* = 0,62 ; *d* = 0,82 si TAG modéré à sévère) et rémission 26 % vs 6 % (p = 0,04), mais plus de céphalées (p = 0,05).
- **Non-réplication récente (TAG)** :
  - **Barić et al. (2018, `PMID 29508154`)** : forte hétérogénéité (4 ECR, n = 233) ; méta-régression en réseau non significative (HAMA −3,24 ; IC 95 % : −6,65 à 0,17 ; p = 0,059).
  - **Ooi et al. (2018, `PMID 29641222`)** : 3 ECR TAG (n = 130), SMD 0,59–0,99 non significatives ; preuves insuffisantes au-delà du placebo.
  - **K-GAD, Sarris et al. (2020, `PMID 31813230`)** : plus vaste ECR phase III (16 sem., n = 171, extrait aqueux 120 mg × 2/j de kavalactones) -> **négatif** (réduction relative de 1,37 point en faveur du placebo, p = 0,25 ; rémission 17,4 % vs 23,8 %, p = 0,46). L'analyse post hoc d'expression de `GABRR2`/`COMT` (`PMID 37767766`) ne survit pas à la correction pour tests multiples.

## 2. Pharmacocinétique orale et métabolisme

- **Absorption humaine (Kanumuri et al., 2022, `PMID 35777607`)** : 10 volontaires sains, extrait sans flavokavaïnes A/B (75–225 mg de kavalactones). Cinq kavalactones absorbées rapidement (Tmax 1–3 h), cinétique dose-proportionnelle, exposition : dihydrokavaïne > dihydrométhysticine > kavaïne > méthysticine > yangonine (flavokavaïnes A/B indétectables). Les repas réduisent significativement l'absorption ; le schéma 3 × 75 mg prolonge l'exposition vs 225 mg en prise unique.
- **Premier passage et CYP450** : métabolisme hépatique (phase I puis glucuronidation/sulfatation) et élimination majoritairement urinaire. *In vitro* sur microsomes humains (**Mathews et al., 2002, `PMID 12386118`**), l'extrait inhibe CYP2C9 (92 %), 2C19 (86 %), 3A4 (78 %), 2D6 (73 %), 4A9/11 (65 %) et 1A2 (56 %), avec complexes intermédiaires à 455 nm (méthysticine/dihydrométhysticine). *In vivo* chez 12 volontaires pendant 28 j (**Gurley et al., 2005, `PMID 15900287`**), seul **CYP2E1** est inhibé significativement (~40 % ; diff. −0,192 ; IC 95 % : −0,325 à −0,060), sans effet sur CYP1A2, 2D6 ni 3A4/5.

## 3. Sécurité, LiverTox et statut réglementaire

- **LiverTox A** ([NBK548637](https://www.ncbi.nlm.nih.gov/books/NBK548637/)) : cause bien établie (>50 cas publiés) d'atteinte hépatique aiguë (cytolytique/mixte), nécrose, transplantation et décès.
- **Nuance qualité** : flavokavaïnes, solvants organiques (acétone/éthanol), parties aériennes et cultivars non nobles (« two-day ») sont fortement suspectés (`PMID 34471418`, `PMID 33189846`). Mais même l'extrait aqueux de K-GAD (`PMID 31813230`) a causé significativement plus d'anomalies du bilan hépatique, de tremblements (36 vs 23 ; p = 0,024) et de troubles mnésiques (36 vs 23 ; p = 0,044) que le placebo (sans cas formel de lésion hépatique clinique).
- **Limites et interdictions** : aucune UL EFSA/NIH ODS. Alerte FDA (mars 2002), suspension (2002) puis interdiction en France (2003, Afssaps/ANSM, hors hautes dilutions homéopathiques), rapport bénéfice/risque négatif de l'EMA HMPC (2019).
- **Interactions** : sédation additive avec alcool, benzodiazépines et dépresseurs du SNC ; risque hépatique cumulé avec alcool et médicaments hépatotoxiques (dont paracétamol à forte dose) ; interaction potentielle sur substrats CYP2E1.

## 4. Conclusion

Sans preuve clinique anti-âge, avec un essai phase III négatif dans le TAG et un profil hépatique LiverTox A interdit en France/évalué négativement par l'EMA, **le kava est à proscrire en automédication OTC**.

```json
{
  "id": "kava_piper_methysticum",
  "tier": 4,
  "category": "brain",
  "name_fr": "Kava (Piper methysticum)",
  "name_en": "Kava (Piper methysticum)",
  "subtitle_fr": "Plante anxiolytique du Pacifique Sud : essai phase III négatif et risque hépatique sévère (LiverTox A).",
  "subtitle_en": "South Pacific anxiolytic root: negative phase III GAD trial and severe hepatotoxicity risk (LiverTox A).",
  "verdict_fr": "Tier 4 — À éviter comme complément anti-âge ou anxiolytique OTC. Aucun essai humain ne démontre de bénéfice sur le vieillissement ou la longévité. Dans le trouble anxieux généralisé (TAG), la positivité d'anciens essais courts n'a pas été répliquée dans l'essai phase III K-GAD de 16 semaines (p = 0,25), et la balance bénéfice/risque reste défavorable devant une hépatotoxicité cliniquement avérée (LiverTox A), des anomalies hépatiques plus fréquentes même avec un extrait aqueux standardisé, l'interdiction en France (2002–2003) et l'avis négatif de l'EMA.",
  "verdict_en": "Tier 4 — Avoid as an OTC aging or anxiety supplement. Zero human trials show aging, healthspan, or longevity benefits. In generalized anxiety disorder (GAD), earlier short-term positive signals failed to replicate in the 16-week phase III K-GAD trial (p = 0.25), and the risk-benefit ratio remains unfavorable given clinically apparent hepatotoxicity (LiverTox Score A), more frequent liver enzyme abnormalities even with a standardized aqueous extract, regulatory bans in France (2002–2003), and a negative EMA HMPC assessment.",
  "profile_fr": "Le rhizome de Piper methysticum contient deux grandes familles bioactives : les kavalactones (kavaïne, dihydrokavaïne, méthysticine, dihydrométhysticine, yangonine, desméthoxyyangonine), associées aux effets relaxants et anxiolytiques via des voies GABAergiques et catécholaminergiques, et les flavokavaïnes (A et B), chalcones étudiées in vitro en oncologie mais fortement suspectées dans la toxicité hépatique. Si l'usage cérémoniel traditionnel dans le Pacifique Sud repose sur des infusions aqueuses de racines pelées de cultivars « nobles », l'offre commerciale OTC a historiquement inclus des extraits acétoniques/éthanoliques, des parties aériennes et des cultivars « two-day ».",
  "profile_en": "Piper methysticum rootstock contains two main bioactive classes: kavalactones (kavain, dihydrokavain, methysticin, dihydromethysticin, yangonin, desmethoxyyangonin), linked to relaxant and anxiolytic activity through GABAergic and catecholaminergic signaling, and flavokavains (A and B), chalcones studied preclinically for anticancer potential but heavily implicated in hepatotoxicity. While traditional South Pacific use relies on aqueous preparations of peeled noble rootstock, commercial OTC extracts have historically involved acetone/ethanol solvents, aerial parts, and non-noble (\"two-day\") cultivars.",
  "dose_form_fr": "Aucune dose journalière sûre ni limite supérieure tolérable (UL) n'est validée par l'EFSA ou le NIH ODS. À titre strictement informatif sur la littérature clinique, les essais ont utilisé des extraits standardisés apportant 120 à 240 mg/jour de kavalactones (par ex. 120 mg deux fois/jour dans K-GAD). La commercialisation est interdite en France (compléments et médicaments, hors hautes dilutions homéopathiques) et restreinte dans plusieurs pays européens. Hors UE, le risque d'adultération (parties aériennes, cultivars non nobles, moisissures, solvants) reste majeur sans contrôle analytique sans flavokavaïnes.",
  "dose_form_en": "No EFSA or NIH ODS tolerable upper intake level (UL) exists. Purely as clinical-trial context (not a recommendation), trials tested standardized extracts providing 120–240 mg/day of kavalactones (e.g., 120 mg twice daily in K-GAD). Sale is banned in France (except highly diluted homeopathy) and restricted across several EU member states. Outside restricted markets, adulteration with non-noble cultivars, aerial parts/peelings, mold contaminants, or organic-solvent residues remains a major quality hazard without verified flavokavain-free testing.",
  "safety_fr": "Signal critique : le kava est classé LiverTox A (cause bien établie d'atteinte hépatique aiguë cliniquement apparente, >50 cas publiés : hépatite cytolytique/mixte, nécrose, transplantation et décès). Alerte FDA dès 2002 ; interdiction française (Afssaps/ANSM) en 2002–2003 ; avis défavorable EMA HMPC (2019). Même l'extrait aqueux de K-GAD (2020) a généré significativement plus d'anomalies du bilan hépatique, de tremblements (p = 0,024) et de troubles mnésiques (p = 0,044) que le placebo. À éviter avec l'alcool, les sédatifs/benzodiazépines, les hépatotoxiques (dont le paracétamol à forte dose) et en cas d'hépatopathie. L'inhibition in vivo du CYP2E1 expose à des interactions métaboliques.",
  "safety_en": "Critical safety signal: kava carries a LiverTox Likelihood Score of A (well-known cause of clinically apparent acute liver injury, >50 published cases, including hepatocellular/mixed injury, necrosis, liver transplantation, and fatalities). Subject to a 2002 FDA Consumer Advisory, French ban (2002–2003), and negative EMA HMPC review (2019). Even K-GAD's aqueous extract (2020) caused significantly more liver function test abnormalities, tremor/shakiness (p = 0.024), and poorer memory (p = 0.044) than placebo. Avoid with alcohol, benzodiazepines/sedatives, hepatotoxic drugs (incl. high-dose acetaminophen), or liver disease; in vivo CYP2E1 inhibition poses interaction risk.",
  "human_evidence_fr": "Longévité/vieillissement : 0 essai clinique humain (pistes anticancéreuses essentiellement précliniques). Anxiété/TAG : résultats contradictoires et déclinants avec la qualité méthodologique. Une ancienne revue Cochrane (2003, 11 ECR, n=645 ; méta-analyse de 6 essais, n=345) observait une baisse HAMA de 5,0 points (IC 95 % 1,1–8,8 ; p = 0,01), et Sarris 2013 (6 sem., n=58 ITT) un effet modéré (d = 0,62 ; rémission 26 % vs 6 %). Mais deux méta-analyses de 2018 échouent à atteindre la significativité (Barić : −3,24 HAMA, p = 0,059 ; Ooi : n=130, NS). Surtout, l'essai phase III K-GAD (Sarris 2020, 16 sem., n=171, 240 mg/j) est négatif (réduction relative de 1,37 point en faveur du placebo, p = 0,25 ; rémission 17,4 % vs 23,8 %).",
  "human_evidence_en": "Aging/longevity: zero human RCTs (anticancer claims remain largely preclinical). Anxiety/GAD: mixed evidence that weakened in larger, longer trials. An older Cochrane review (2003, 11 RCTs, n=645; 6-trial meta-analysis, n=345) found a 5.0-point HAMA drop (95% CI 1.1–8.8; p = 0.01), and Sarris 2013 (6 wk, n=58 ITT) reported d = 0.62 (remission 26% vs 6%). However, two 2018 GAD meta-analyses missed significance (Barić: -3.24 HAMA, p = 0.059; Ooi: n=130, NS). Crucially, the largest phase III RCT (K-GAD, Sarris 2020, 16 wk, n=171, 240 mg/day) was negative (1.37 points favoring placebo, p = 0.25; remission 17.4% vs 23.8%).",
  "pk_liver_fr": "Chez 10 volontaires sains (extrait sans flavokavaïnes A/B, 75–225 mg de kavalactones ; Kanumuri 2022), 5 kavalactones sont rapidement absorbées (Tmax 1–3 h) avec cinétique dose-proportionnelle et exposition ordonnée : dihydrokavaïne > dihydrométhysticine > kavaïne > méthysticine > yangonine (flavokavaïnes A/B indétectables). Les repas réduisent significativement l'absorption ; le fractionnement (3 × 75 mg) prolonge l'exposition. Après premier passage hépatique (phase I puis glucuronidation/sulfatation), l'élimination est surtout urinaire. In vitro, l'extrait inhibe CYP2C9/2C19/3A4/2D6/1A2 (Mathews 2002), mais in vivo (28 j, n=12 ; Gurley 2005) seul CYP2E1 baisse (~40 %).",
  "pk_liver_en": "In 10 healthy volunteers given flavokavain A/B-free extract (75–225 mg kavalactones; Kanumuri 2022), five kavalactones absorbed rapidly (Tmax 1–3 h) with dose-proportional kinetics ranked dihydrokavain > dihydromethysticin > kavain > methysticin > yangonin; flavokavains A/B were undetectable in plasma. Food significantly reduced absorption, while 3 × 75 mg prolonged exposure vs single 225 mg dosing. Hepatic first-pass clearance involves phase I oxidation plus phase II glucuronidation/sulfation. In vitro extracts inhibit CYP2C9/2C19/3A4/2D6/1A2 (Mathews 2002), whereas 28-day human probing (n=12; Gurley 2005) showed ~40% inhibition of CYP2E1 only.",
  "pmids": [
    "31813230",
    "23635869",
    "12535473",
    "29508154",
    "29641222",
    "34471418",
    "35777607",
    "15900287"
  ],
  "refs": [
    {
      "label": "Sarris et al. (2020) — K-GAD 16-week Phase III RCT (PubMed 31813230)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31813230/"
    },
    {
      "label": "Pittler & Ernst (2003) — Cochrane Review: Kava for Anxiety (PubMed 12535473)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12535473/"
    },
    {
      "label": "NIH/NIDDK LiverTox — Kava Kava Monograph (Score A, NBK548637)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548637/"
    },
    {
      "label": "NIH NCCIH — Kava: Usefulness and Safety",
      "url": "https://www.nccih.nih.gov/health/kava"
    },
    {
      "label": "EMA HMPC — Piperis methystici rhizoma",
      "url": "https://www.ema.europa.eu/en/medicines/herbal/piperis-methystici-rhizoma"
    },
    {
      "label": "Kanumuri et al. (2022) — Human Clinical PK of Kavalactones (PubMed 35777607)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35777607/"
    }
  ]
}
```