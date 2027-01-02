<!-- task_key=supplement_evidence_audit:poly_gamma_glutamic_acid_γ_pga | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Poly-Gamma-Glutamic Acid (γ-PGA)

**Verdict: `TIER_3` (Preliminary, Heterogeneous Evidence)**

## 1. Executive Synthesis
Poly-gamma-glutamic acid (γ-PGA) is an anionic homopolymer of D-/L-glutamic acid from *Bacillus subtilis* (*natto*/*chungkookjang*). PubMed and ClinicalTrials.gov show **zero meta-analyses, zero Phase III RCTs, and zero healthy-aging outcome trials** (BMD, fractures, CVD, cognition, or mortality). Short-term tolerability appears good, yet co-ingredients (GOS, high-dose vitamin B6) confound several trials, human systemic PK is absent, and γ-PGA is the major allergen in *natto* anaphylaxis.

## 2. Verified Human Clinical Trials

| PMID | Design / N | Dose & Duration | Outcome | Limitations |
| :--- | :--- | :--- | :--- | :--- |
| `31220105` (2019, *PLoS One*, NCT01826045) | DB-PC Phase II RCT; n=195 (CIN 1) | 1,500 mg/d, 4 wk (wk 12 biopsy) | Regression 42.4% vs 27.1% (p=0.018); HR-HPV clearance 43.5% vs 26.7% (p=0.026) | NK, MHC-II CD8, CD56 unchanged; Bioleaders-sponsored; single non-aging trial |
| `18187428` (2007, *J Am Coll Nutr*) | SB crossover; n=24 postmenopausal | Single 60 mg + 200 mg ⁴⁴CaCO₃ | Ca²⁺ absorption 39.1% vs 34.6% (p<0.01) | Acute single meal; no BMD/fracture data |
| `21791965` (2011, *J Microbiol Biotechnol*) | DB-PC pilot; n=20 women | 150 mg/d high-MW, 8 wk | Trend to lower TC/LDL-C | Underpowered pilot; not confirmatory |
| `34093972` (2021, *Nutr Res Pract*, KCT0005083) | Factorial DB-PC crossover; n=47 | 1 mo/arm: γ-PGA 600 mg, VitB6 100 mg, or both | Monotherapy & B6 alone null; combo sleep +0.27±0.98 h, PSQI -0.52±1.58 (p<0.05) | γ-PGA alone null; 100 mg/d B6 confounds |
| `36660591` (2023, *BMFH*) | DB parallel RCT; n=100 (388 screened) | GOS + γ-PGA (~26 kDa, CALTAKE®) vs GOS | 2.0 g GOS + 0.3 g γ-PGA raised *B. longum*; improved defecation & mood | No γ-PGA monotherapy arm vs placebo |
| `39398883` (2024, *Nutr Res Pract*) | DB-PC parallel; n=39 (30 completed) | 600 mg γ-PGA + 100 mg VitB6, 4 wk | Urinary microbial EV diversity & F/B ratio shifted (p<0.05) | Exploratory surrogate; VitB6-confounded |

Preclinical work (`40065004`, 2025 *Sci Rep*, mice constipation at 10 g/kg/d) supports gut hydration/aquaporin effects at doses far above human OTC intakes.

## 3. Oral Bioavailability & Gut/Liver First-Pass
- **No human systemic PK**: Oral bioavailability, plasma Cmax, Tmax, AUC, and half-life of intact γ-PGA are unpublished.
- **Colonic delivery & enterocyte metabolism**: Atypical γ-amide bonds resist standard upper-GI proteolysis, supporting transit to the colon where microbial hydrolases liberate glutamate (`36660591`). Per EFSA 2017 (`32625571`), absorbed monomeric glutamate undergoes extensive presystemic first-pass metabolism in enterocytes, limiting systemic/hepatic exposure. Hepatic clearance, CYP450 activity, and chronic high-dose hepatotoxicity remain uncharacterized.

## 4. Regulatory Limits, LiverTox, Allergy & Interactions
- **No γ-PGA UL**: Neither EFSA nor NIH defines a tolerable upper intake level for γ-PGA.
- **FDA GRN 339 (Nov 6, 2010)**: *"No questions"* letter to Ajinomoto strictly for debittering KCl salt substitutes (0.15–0.4% w/w), not high-dose supplements.
- **EFSA E 620–625 (`32625571`)**: Indirect monomeric group ADI **30 mg/kg bw/day** (~2.1 g/d for 70 kg adult; neurodevelopmental NOAEL 3,200 mg MSG/kg/d, UF=100).
- **LiverTox**: **0 entries** in NCBI LiverTox (no recognized DILI profile; chronic monitoring absent).
- **Safety & Allergy**: No serious AEs in `36660591`/`34093972`; CIN 1 (`31220105`) AEs 42.4% vs 35.4% placebo (NS), drug-related rare. Major alert: γ-PGA is the primary *natto* allergen, causing **delayed (~12 h) IgE-mediated anaphylaxis**, potentially sensitized by jellyfish stings (`38500076`).
- **Interactions**: No clinical DDI studies. Theoretical cautions: space from divalent-metal-sensitive drugs (chelation), monitor with immunosuppressants, and confirm absence of *natto* vitamin K2 (MK-7) residues in warfarin users.

## 5. Conclusion
Tolerable in short trials for non-allergic adults, but absent monotherapy longevity RCTs, undisclosed OTC molecular weights, co-ingredient confounding, uncharacterized PK, and delayed anaphylaxis risk support **`TIER_3`**.

```json
{
  "id": "poly_gamma_glutamic_acid_pga",
  "tier": 3,
  "category": "cells",
  "name_fr": "Acide poly-γ-glutamique (γ-PGA)",
  "name_en": "Poly-Gamma-Glutamic Acid (γ-PGA)",
  "subtitle_fr": "Biopolymère de glutamate issu du natto : signaux humains préliminaires, preuves vieillissement insuffisantes.",
  "subtitle_en": "Natto-derived poly-glutamate biopolymer: preliminary human signals, insufficient standalone aging evidence.",
  "verdict_fr": "Niveau 3 (Preuves préliminaires et hétérogènes). Le γ-PGA dispose de quelques essais randomisés humains de petite ou moyenne taille, mais sans méta-analyse ni essai de longévité. Un essai de phase II (n = 195, 1 500 mg/j) suggère une régression accrue des CIN 1 et une clairance du HPV à haut risque, sans variation des marqueurs immunitaires systémiques. Une étude croisée aiguë (n = 24, 60 mg) montre une hausse modeste de l'absorption du calcium (+4,5 points), tandis que le γ-PGA seul échoue à améliorer le sommeil (n = 47). Les effets sur le microbiote, le transit et l'humeur reposent sur des associations (GOS ou vitamine B6), limitant l'attribution causale. Intérêt exploratoire, non recommandé en routine pour la longévité.",
  "verdict_en": "Tier 3 (Preliminary, heterogeneous evidence). Poly-gamma-glutamic acid (γ-PGA) has a handful of small-to-moderate human RCTs, but zero meta-analyses and no longevity or healthy-aging trials. One industry-sponsored Phase II RCT (n = 195, 1,500 mg/day) reported higher CIN 1 regression and high-risk HPV clearance without systemic immune marker shifts. An acute crossover study (n = 24, 60 mg) showed modestly higher calcium absorption (+4.5 percentage points), whereas γ-PGA monotherapy failed to improve sleep (n = 47). Microbiota, defecation, and mood findings rely on combination formulas (GOS or vitamin B6), confounding attribution. Exploratory only; not established for routine aging supplementation.",
  "profile_fr": "Le γ-PGA est un homopolymère anionique, soluble dans l'eau et biodégradable, composé d'acides D- et/ou L-glutamiques reliés par des liaisons γ-amide (α-amino vers carboxyle γ). Naturellement présent dans le mucilage du natto fermenté par Bacillus subtilis (ou chungkookjang), il est aussi produit par fermentation microbienne. Ses propriétés dépendent fortement de son poids moléculaire (de ~26 kDa en forme prébiotique à plusieurs MDa en immunologie/cosmétique) et du ratio D/L. Mécanismes étudiés : chélation soluble du calcium, apport colique de glutamate pour les bifidobactéries, viscosité digestive et hydratation muqueuse. Contrairement au natto entier, le γ-PGA purifié ne contient ni vitamine K2 (MK-7) ni nattokinase.",
  "profile_en": "γ-PGA is a water-soluble, anionic, biodegradable homopolymer of D- and/or L-glutamic acid joined via atypical γ-amide bonds (α-amino to γ-carboxyl). Naturally forming the viscous mucilage of Bacillus subtilis-fermented natto (and chungkookjang), it is also produced via microbial fermentation. Bioactivity depends strongly on molecular weight (~26 kDa prebiotic grades up to multi-MDa polymers) and D/L ratio. Proposed mechanisms include soluble calcium chelation, colonic glutamate delivery for Bifidobacterium growth, mucosal hydration, and innate immune signaling in preclinical models. Unlike whole natto, purified γ-PGA does not supply vitamin K2 (MK-7) or nattokinase.",
  "dose_form_fr": "Aucun dosage optimal validé pour le vieillissement n'est établi. Les essais humains utilisent des formes orales très variables : 60 mg en prise unique avec 200 mg de calcium (absorption aiguë du Ca²⁺), 150 mg/j de haut poids moléculaire pendant 8 semaines (lipides, tendance non concluante), 300 mg/j (~26 kDa, CALTAKE®) avec 2,0 g de GOS (microbiote/transit), 600 mg/j seuls ou avec 100 mg/j de vitamine B6 pendant 4 semaines (sommeil/microbiote urinaire) et 1 500 mg/j pendant 4 semaines (phase II CIN 1). Les compléments OTC indiquent rarement le poids moléculaire ou la pureté, limitant la transposition clinique.",
  "dose_form_en": "No validated OTC aging dose exists. Human trials span wide doses and molecular weights: 60 mg single dose with 200 mg Ca (acute Ca²⁺ absorption), 150 mg/day high-MW γ-PGA for 8 wk (lipids, non-confirmatory trend), 300 mg/day (~26 kDa, CALTAKE®) with 2.0 g GOS (microbiota/defecation), 600 mg/day alone or with 100 mg/day vitamin B6 for 4 wk (sleep/urinary microbiota), and 1,500 mg/day for 4 wk (CIN 1 Phase II trial). OTC labels rarely disclose molecular weight, D/L ratio, or residual natto contaminants, limiting direct comparability with tested formulations.",
  "safety_fr": "Aucune limite supérieure (UL) EFSA ou NIH n'existe pour le γ-PGA. La FDA (GRN 339, 2010) a émis une réponse « no questions » uniquement pour l'usage en substituts de sel au KCl (0,15–0,4 %), pas en complément à forte dose. À titre indirect, l'EFSA (2017) fixe une DJA de groupe de 30 mg/kg/j pour l'acide glutamique et les glutamates (E 620–625). LiverTox (NCBI) ne recense aucune entrée. Les essais courts (60–1 500 mg/j) rapportent une bonne tolérance (aucun EI grave digestif/sommeil ; EI globaux proches du placebo dans CIN 1). Alerte majeure : le γ-PGA est l'allergène principal du natto, cause d'anaphylaxie IgE-médiée retardée (~12 h), avec sensibilisation croisée possible via piqûre de méduse.",
  "safety_en": "No EFSA or NIH tolerable upper intake level (UL) exists for γ-PGA. US FDA GRN 339 (2010) issued 'no questions' solely for debittering KCl salt substitutes (0.15–0.4% w/w), not high-dose supplements. As an indirect monomeric benchmark, EFSA (2017) set a group ADI of 30 mg/kg bw/day for glutamic acid and glutamates (E 620–625). NCBI LiverTox lists zero entries. Short-term trials (60–1,500 mg/day) showed good tolerability (no serious AEs in gut/sleep trials; CIN 1 overall AEs 42.4% vs 35.4% placebo, NS). Key alert: γ-PGA is the major allergen in natto, causing delayed (~12 h) IgE-mediated anaphylaxis, potentially primed by jellyfish stings.",
  "human_evidence_fr": "Cinq essais randomisés et une étude pilote : (1) Phase II CIN 1 (n = 195, 1 500 mg/j, 4 sem., PMID 31220105, Bioleaders) : régression 42,4 % vs 27,1 % (p = 0,018) et clairance HPV-HR 43,5 % vs 26,7 % (p = 0,026), sans changement NK, CD8 CMH-II ou CD56. (2) Croisé aigu (n = 24 femmes ménopausées, 60 mg, PMID 18187428) : absorption Ca²⁺ 39,1 % vs 34,6 % (p < 0,01), sans donnée osseuse chronique. (3) Pilote lipides (n = 20 femmes, 150 mg/j, 8 sem., PMID 21791965) : simple tendance baisse CT/LDL. (4) Factoriel sommeil (n = 47, PMID 34093972) : γ-PGA seul (600 mg/j) nul ; seul le duo avec 100 mg/j B6 améliore la durée (+0,27 h) et le PSQI (-0,52). (5) Parallèle (n = 100, PMID 36660591) : 2 g GOS + 0,3 g γ-PGA vs GOS augmente B. longum, transit et humeur. (6) EV urinaires (n = 30, PMID 39398883) : duo B6 exploratoire.",
  "human_evidence_en": "Key human trials: (1) Phase II CIN 1 RCT (n = 195, 1,500 mg/d, 4 wk, NCT01826045, PMID 31220105; Bioleaders): histologic regression 42.4% vs 27.1% (p = 0.018), HR-HPV clearance 43.5% vs 26.7% (p = 0.026); NK, MHC-II CD8, and CD56 unchanged. (2) Acute Ca²⁺ crossover (n = 24 postmenopausal women, 60 mg, PMID 18187428): absorption 39.1% vs 34.6% (p < 0.01); no BMD data. (3) Pilot lipid RCT (n = 20 women, 150 mg/d, 8 wk, PMID 21791965): non-significant TC/LDL trend. (4) Factorial sleep RCT (n = 47, PMID 34093972): γ-PGA alone (600 mg/d) null; only γ-PGA + 100 mg VitB6 improved duration (+0.27 h) and PSQI (-0.52). (5) GOS + γ-PGA RCT (n = 100, PMID 36660591): 2 g GOS + 0.3 g γ-PGA vs GOS raised B. longum, defecation, and mood. (6) Urinary EVs (n = 30, PMID 39398883): exploratory B6 combo.",
  "pk_liver_fr": "Aucune pharmacocinétique systémique humaine (Cmax, Tmax, ASC, demi-vie) du γ-PGA oral intact n'est publiée. Ses liaisons γ-amide atypiques résistent mieux à la protéolyse digestive classique, favorisant l'arrivée colique où des hydrolases microbiennes libèrent du glutamate utilisable par le microbiote. Selon l'EFSA (2017, PMID 32625571), le glutamate monomérique absorbé subit un premier passage présystémique majeur dans les entérocytes, limitant l'exposition hépatique. La clairance hépatique, les effets CYP450 et l'hépatotoxicité chronique à forte dose restent non caractérisés chez l'humain. Sans étude d'interaction clinique, la prudence recommande d'espacer les prises des médicaments sensibles aux cations divalents et d'éviter le produit en cas d'allergie au natto ou aux méduses.",
  "pk_liver_en": "No human systemic PK data (Cmax, Tmax, AUC, half-life) exist for intact oral γ-PGA. Its atypical γ-amide bonds resist standard upper-GI proteolysis, supporting transit to the colon where microbial hydrolases can cleave it to deliver glutamic acid locally (as targeted in PMID 36660591). Per EFSA (2017, PMID 32625571), absorbed monomeric glutamate undergoes extensive presystemic first-pass metabolism in enterocytes, limiting systemic and hepatic exposure. Human hepatic clearance, CYP450 effects, and chronic high-dose hepatotoxicity remain uncharacterized. No clinical DDI trials exist; theoretical cautions include spacing from divalent-metal-sensitive drugs (chelation) and avoiding in natto- or jellyfish-sensitized individuals.",
  "pmids": [
    "31220105",
    "36660591",
    "34093972",
    "39398883",
    "18187428",
    "21791965",
    "32625571",
    "38500076"
  ],
  "refs": [
    {
      "label": "PubMed 31220105 — CIN 1 Phase II RCT (PLoS One, 2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31220105/"
    },
    {
      "label": "PubMed 36660591 — GOS + γ-PGA RCT (BMFH, 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36660591/"
    },
    {
      "label": "PubMed 34093972 — γ-PGA ± VitB6 Sleep RCT (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34093972/"
    },
    {
      "label": "PubMed 18187428 — Acute Ca2+ Absorption Trial (2007)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18187428/"
    },
    {
      "label": "FDA GRAS Notice GRN 339 — Polyglutamic Acid (2010)",
      "url": "https://www.cfsanappsexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=339"
    },
    {
      "label": "PubMed 32625571 — EFSA Glutamic Acid ADI (2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32625571/"
    }
  ]
}
```