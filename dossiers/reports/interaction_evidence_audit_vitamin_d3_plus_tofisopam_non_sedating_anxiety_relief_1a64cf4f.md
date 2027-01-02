<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tofisopam_non_sedating_anxiety_relief | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Summary
- **Classification**: `CAUTION` (Severity **2 / 4** — indirect, theoretical pharmacokinetic caution; neither contraindicated nor a proven synergy).
- **Direct evidence**: **0** PubMed hits for co-administered vitamin D3 and tofisopam in humans.
- **Framing**: Tofisopam is a prescription-only anxiolytic; co-use, vitamin D testing, and concomitant drugs require physician/pharmacist discussion.

### 1. Pharmacokinetic Analysis (Primary Axis: CYP3A4)
1. **Enantioselective clearance** (`PMID 17646282`): In human liver microsomes and clinical plasma/urine samples, **(S)-tofisopam** is primarily demethylated (M1) by **CYP3A4**, whereas **(R)-tofisopam** is primarily cleared (M3) by **CYP2C9**. Dual clearance would buffer any CYP3A4-driven shift in total drug exposure.
2. **CYP3A4 inhibition by tofisopam** (`PMID 16711396`, `PMID 17989974`): In human recombinant CYP3A4 supersomes, tofisopam inhibited activity dose-dependently (`IC50 = 0.8 µmol/L` vs ketoconazole `0.03 µmol/L`); the report notes three clinical cases of elevated CYP3A4-substrate immunosuppressant levels. A subsequent clinical report confirmed tofisopam inhibits the pharmacokinetics of the CYP3A4 substrate midazolam (`PMID 17989974`).
3. **Vitamin D3 and CYP3A4 interplay** (`PMID 23307906`, `PMID 35654576`): A systematic review of 109 human reports found concurrent vitamin D supplementation decreases atorvastatin concentrations and emphasized the need for larger studies of CYP3A4-metabolized drugs (`PMID 23307906`). Conversely, CYP3A4 contributes to vitamin D biotransformation (`PMID 35654576`), creating a theoretical bidirectional axis (high-dose vitamin D3 potentially nudging (S)-tofisopam clearance; tofisopam potentially slowing minor CYP3A4-mediated vitamin D turnover). No chelation, GI absorption, P-gp toxicity, or UGT conflict was identified.

### 2. Pharmacodynamic Analysis & Anxiety Evidence
- **Tofisopam** (`PMID 38276013`): In a double-blind crossover pilot RCT (`n = 66`, GAD, 50 mg TID vs diazepam 5 mg TID vs placebo for 2 weeks), tofisopam matched diazepam's anxiolytic effect without cognitive impairment, with fewer adverse effects and placebo-like withdrawal.
- **Vitamin D3 in anxiety** (`PMID 35156551`, `PMID 35311615`): A systematic review of 20 RCTs (`n = 2,256`) noted anxiety data are limited to adjuvant vitamin D therapy (`PMID 35156551`). The 2022 WFSBP/CANMAT guidelines concluded vitamin D lacked sufficient Grade A evidence in anxiety-related disorders, unlike weak adjunctive support (`+`) in unipolar depression (`PMID 35311615`).
- **Safety overlap**: With tofisopam's non-sedating profile (`PMID 38276013`), additive sedation, respiratory depression, bleeding, serotonergic toxicity, renal injury, or QT prolongation are not expected alongside cholecalciferol.

### 3. Clinical Guidance (Physician/Pharmacist Discussion Only)
- Discuss starting, continuing, or escalating vitamin D3 alongside tofisopam with the prescriber or pharmacist; base supplementation on clinical need and 25(OH)D status rather than unproven synergy claims.
- Monitor anxiety stability if high-dose vitamin D3 is prescribed.
- Reconcile **all other CYP3A4 substrates** (especially narrow-therapeutic-index immunosuppressants or statins), given tofisopam's established CYP3A4 inhibition (`PMID 16711396`, `PMID 17989974`).

### 4. Evidence Limitations
- Direct `vitamin D3 + tofisopam` clinical studies do not exist (`0` PubMed hits).
- `PMID 17989974` lacks a PubMed abstract, so quantitative AUC/Cmax changes are intentionally omitted.
- Rating `CAUTION (2/4)` reflects conservative OTC×Rx vigilance driven by indirect CYP3A4 data, not documented severe toxicity.

```json
{
  "id": "vitamin_d3_plus_tofisopam_non_sedating_anxiety_relief",
  "pair_a": "Vitamin D3",
  "pair_b": "Tofisopam (Non-Sedating Anxiety Relief)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Tofisopam",
  "name_en": "Vitamin D3 + Tofisopam",
  "subtitle_fr": "Aucune étude clinique directe ; interaction pharmacocinétique théorique via le CYP3A4 et preuves anxiolytiques limitées pour la vitamine D3.",
  "subtitle_en": "No direct human interaction trials; plausible bidirectional CYP3A4 pharmacokinetic interplay and limited anxiety evidence for vitamin D3.",
  "verdict_fr": "Prudence modérée (discussion médecin/pharmacien). Aucun essai clinique direct ni cas de toxicité n’est publié pour l’association vitamine D3 + tofisopam. Le risque principal est théorique et pharmacocinétique via le CYP3A4 : le tofisopam inhibe le CYP3A4 et son énantiomère (S) en est substrat, tandis que la vitamine D active module l’expression du CYP3A4. Il n’y a pas de sédation additive attendue, mais les données restent insuffisantes pour parler de synergie prouvée contre l’anxiété.",
  "verdict_en": "Moderate caution (physician/pharmacist discussion required). No direct human clinical trials or toxicity case reports exist for vitamin D3 combined with tofisopam. The main concern is theoretical bidirectional CYP3A4 interplay: tofisopam inhibits CYP3A4 and its (S)-enantiomer is a CYP3A4 substrate, whereas active vitamin D modulates CYP3A4 expression. Additive sedation is not expected, yet clinical evidence is insufficient to claim proven anxiolytic synergy.",
  "mechanism_fr": "Le métabolisme humain du tofisopam est énantiosélectif : (S)-tofisopam est principalement déméthylé par le CYP3A4 (métabolite M1) et (R)-tofisopam par le CYP2C9 (M3). Le tofisopam inhibe aussi le CYP3A4 in vitro (CI50 = 0,8 µmol/L vs 0,03 µmol/L pour le kétoconazole) et modifie in vivo la pharmacocinétique de substrats du CYP3A4. Inversement, le CYP3A4 intervient dans la biotransformation de la vitamine D et des données humaines montrent que la supplémentation peut réduire les concentrations d’atorvastatine (substrat CYP3A4). La voie CYP2C9 de l’énantiomère (R) limiterait toutefois tout impact global. Sur le plan pharmacodynamique, le tofisopam (2,3-benzodiazépine atypique non sédative) ne présente pas de risque additif attendu de sédation, saignement ou dépression respiratoire avec le cholécalciférol.",
  "mechanism_en": "Tofisopam exhibits enantioselective human metabolism: (S)-tofisopam is primarily demethylated by CYP3A4 (forming M1), whereas (R)-tofisopam is primarily cleared by CYP2C9 (forming M3). Tofisopam also inhibits CYP3A4 in vitro (IC50 0.8 µmol/L in human recombinant supersomes versus 0.03 µmol/L for ketoconazole) and alters CYP3A4 substrate pharmacokinetics in humans. Conversely, CYP3A4 participates in vitamin D metabolite biotransformation, and human systematic review data show vitamin D supplementation can lower concentrations of the CYP3A4 substrate atorvastatin. Because (R)-tofisopam relies mainly on CYP2C9, any total exposure shift would likely be partial. Pharmacodynamically, tofisopam is an atypical non-sedating 2,3-benzodiazepine with no expected overlapping sedation, bleeding, serotonergic, or respiratory depression risk alongside cholecalciferol.",
  "clinical_evidence_fr": "Aucune étude humaine directe (0 résultat PubMed) n’évalue vitamine D3 + tofisopam. Les preuves sont indirectes. Pour le tofisopam, un essai croisé en double aveugle (n = 66, trouble anxieux généralisé) montre un effet comparable au diazépam sans altération cognitive et avec un sevrage proche du placebo. Son inhibition du CYP3A4 repose sur un test recombinant (3 cas cliniques cités avec des immunosuppresseurs) et une étude clinique avec le midazolam. Pour la vitamine D3, une revue systématique (20 ECR, n = 2 256) rapporte des données limitées en adjuvant dans l’anxiété, et les recommandations WFSBP/CANMAT 2022 jugent les preuves de grade A insuffisantes pour la vitamine D dans les troubles anxieux. Une revue de 109 rapports humains appelle à mieux étudier les substrats du CYP3A4.",
  "clinical_evidence_en": "Direct PubMed searching for vitamin D3 plus tofisopam yields zero human studies, so evidence is indirect. For tofisopam, a double-blind crossover pilot RCT (n = 66 outpatients with generalized anxiety disorder) showed anxiety improvement comparable to diazepam without cognitive impairment and withdrawal resembling placebo. CYP3A4 inhibition evidence includes recombinant enzyme testing (noting three clinical cases of elevated CYP3A4-substrate immunosuppressant levels) and a human clinical report showing altered midazolam pharmacokinetics. For vitamin D3, a systematic review (20 RCTs, n = 2,256) describes limited adjunctive anxiety data, while 2022 WFSBP/CANMAT clinician guidelines found insufficient Grade A evidence for vitamin D in anxiety-related disorders (versus weak support in unipolar depression). A review of 109 human reports calls for larger studies of CYP3A4-metabolized drugs.",
  "guidance_fr": "Le tofisopam étant un médicament sur ordonnance, toute introduction, adaptation ou poursuite d’une supplémentation en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien. Aucune posologie individuelle ne doit être modifiée sans avis médical. En pratique, la vigilance porte surtout sur les fortes doses de vitamine D3 (susceptibles, en théorie, de modifier la clairance CYP3A4), sur le suivi clinique de l’anxiété et du statut biologique 25(OH)D lorsqu’il est indiqué, ainsi que sur le reste du traitement : l’inhibition du CYP3A4 par le tofisopam impose une revue pharmaceutique systématique en cas de coprescription d’autres substrats du CYP3A4 (notamment à marge thérapeutique étroite comme certains immunosuppresseurs).",
  "guidance_en": "Because tofisopam is a prescription-only medication, starting, changing, or continuing vitamin D3 supplementation should be discussed exclusively with the prescribing physician or pharmacist. Do not initiate or adjust either agent independently. Clinical discussion should focus on whether supplementation is warranted by measured vitamin D status, cautious review of high-dose regimens given theoretical CYP3A4 modulation, and monitoring anxiety symptom stability. Crucially, because tofisopam itself inhibits CYP3A4, a pharmacist or physician should screen the entire medication list for concomitant CYP3A4 substrates—particularly narrow-therapeutic-index agents such as certain immunosuppressants.",
  "pmids": [
    "17646282",
    "16711396",
    "17989974",
    "23307906",
    "35654576",
    "38276013",
    "35156551",
    "35311615"
  ],
  "refs": [
    {
      "label": "Cameron & Wright (2007) — Enantioselective human tofisopam metabolism (CYP3A4/CYP2C9), Drug Metab Dispos",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17646282/"
    },
    {
      "label": "Tóth & Bajnógel (2005) — Tofisopam inhibition of human recombinant CYP3A4, Acta Pharm Hung",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16711396/"
    },
    {
      "label": "Tóth & Drabant (2008) — Tofisopam inhibits midazolam (CYP3A4) pharmacokinetics, Eur J Clin Pharmacol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17989974/"
    },
    {
      "label": "Robien & Oppeneer (2013) — Drug-vitamin D interactions systematic review, Nutr Clin Pract",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Kokoszka (2024) — Tofisopam vs diazepam & placebo pilot RCT in GAD, Pharmaceuticals",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38276013/"
    },
    {
      "label": "Sarris et al. (2022) — WFSBP/CANMAT nutraceutical guidelines in psychiatry, World J Biol Psychiatry",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35311615/"
    }
  ]
}
```