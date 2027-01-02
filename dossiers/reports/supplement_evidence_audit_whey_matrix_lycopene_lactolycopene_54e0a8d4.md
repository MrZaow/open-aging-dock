<!-- task_key=supplement_evidence_audit:whey_matrix_lycopene_lactolycopene | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Whey-Matrix Lycopene (LactoLycopene)

**Verdict: TIER_3** | **Domain: Cardiovascular / Endothelium (`cardio`)** | **Status: OTC**

## 1. Formulation & Bioavailability
Raw tomato lycopene (>90% crystalline all-trans) is lipophilic and poorly absorbed without heat or fat. **LactoLycopene** (Ateronon) entraps microcrystalline lycopene in a **whey protein matrix** to aid bile-acid micelle solubilization after proteolysis. In the foundational RCT (Richelle 2002; PMID 11880563; n=33; 25 mg/d, 8 wk), plasma enrichment matched—not exceeded—**processed tomato paste**: +0.58 ± 0.13 vs +0.47 ± 0.07 µmol/L (p<0.001 vs placebo; week-2 plateau).

## 2. Human Clinical Evidence
No RCTs assess longevity, mortality, hard CVD events, or cognitive aging. Evidence rests on small surrogate trials and mixed meta-analyses:

- **Endothelium (PMID 24911964; Gajendragadkar 2014; NCT01100385):** Double-blind 2:1 RCT in 36 statin-treated CVD patients and 36 healthy volunteers (7 mg/d oral lycopene/Ateronon, 2 mo). EDV rose +53% (95% CI: +9% to +93%, p=0.03) in CVD patients only; healthy volunteers, BP, arterial stiffness, lipids, EIDV, basal NO, and hsCRP were unchanged.
- **Semen quality (PMID 31591650; Williams 2020; ISRCTN33248724):** Double-blind RCT in 60 healthy men (56 completed; 14 mg/d LactoLycopene, 12 wk). **Primary endpoint (motile sperm concentration) missed (p=0.058)**; secondary fast progressive motility (p=0.006) and normal morphology (p<0.001) improved.
- **CAD trial (PMID 30258622; Petyaev 2018):** 30-day RCT in CAD patients (7 mg/d LactoLycopene, n=68, vs GA lycosome, n=74). LactoLycopene raised serum lycopene by half-fold at wk 4 (vs 4.3-fold for GA lycosome) with **no significant change** in CV, inflammatory, or oxidation markers (note potential sponsor bias on comparator; PMID 23326213, n=40 prehypertension, tested a distinct lycosome micelle).
- **Skin (PMID 19442725; Blume-Peytavi 2009):** 12-wk RCT (n=25 depleted) confirming plasma HPLC and cutaneous Raman uptake (forehead correlated best) plus skin beta-carotene enrichment.
- **Meta-analyses:** Tierney 2020 (PMID 32652029; 43 trials, 1.44–75 mg/d): null for BP, TC, LDL-C, HDL-C, TG. Zamani 2023 (PMID 37496241; 34 RCTs, GRADE): reduced MDA only; null for lipids, FBG, BP, ICAM-1, CRP, IL-6, TNF-α, BMI. Rattanavipanon 2021 (PMID 33676812; 11 RCTs): standardized tomato extract lowered SBP (-5.89 mmHg), isolated/synthetic lycopene null. Yoshida 2026 (PMID 42588128; 4 FMD trials, n=182): FMD +1.36% (p=0.02), fragile to leave-one-out.

## 3. Pharmacokinetics & First-Pass Metabolism
Oral lycopene enters circulation via **chylomicron lymphatic transport**, bypassing classic portal first-pass extraction. Using 13C-lycopene (Moran 2015; PMID 26561629; NCT01692340; n=8), mean absorption was **23% ± 6%** (cis vs trans NS). Postabsorptive endogenous trans-to-cis isomerization (0.97 ± 0.25 µmol/d) drives plasma cis dominance (matching PMID 11880563: >90% all-trans dose -> 60% cis / 40% trans in plasma). Half-lives are **5.3 ± 0.3 d (all-trans)** and **8.8 ± 0.6 d (cis)** (p<0.001); Tmax 28 ± 7 h and 48 ± 9 h. AMS 14C tracing (Ross 2011; PMID 21543537; n=2) confirmed urinary polar metabolites, 14CO2 expiration (beta-oxidation), and skin persistence to 42 d.

## 4. Safety, Limits, LiverTox & Interactions
- **EFSA ADI:** 0.5 mg/kg bw/day from all sources (EFSA AFC 2008; *EFSA J* 674; ~35 mg/d for 70 kg adult); high-intake children consuming colored drinks may exceed it.
- **NIH / OSL:** No NIH DRI or UL. Shao & Hathcock estimated an adult Observed Safe Level (OSL) of **75 mg/day** (long-term data >75 mg/d insufficient).
- **LiverTox:** No NIH LiverTox monograph and 0 PubMed DILI case reports. Chronic excess may cause benign, reversible orange-yellow skin (lycopenemia).
- **Allergens & Interactions:** Whey matrix is **contraindicated in cow's milk allergy** (caution in severe lactose intolerance). Mild theoretical antiplatelet activity warrants caution with anticoagulants/antiplatelets (warfarin, aspirin, clopidogrel) and CYP450-narrow-index drugs; statin co-use (PMID 24911964) showed no safety signals.

## 5. Verdict (TIER_3)
Safe and bioavailable with isolated surrogate signals (CVD EDV, secondary sperm metrics), but no advantage over cooked tomato paste, zero longevity/hard-event RCTs, missed fertility primary endpoint, null 30-d CAD arm, and null BP/lipid meta-analyses. Graded **TIER_3** (optional adjunct, not a core geroprotector).

```json
{
  "id": "whey_matrix_lycopene_lactolycopene",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Lycopène sur matrice lactosérum (LactoLycopène)",
  "name_en": "Whey-Matrix Lycopene (LactoLycopene)",
  "subtitle_fr": "Biodisponibilité équivalente au concentré de tomate cuit ; signaux vasculaires/fertilité préliminaires, méta-analyses neutres sur lipides et TA.",
  "subtitle_en": "Bioavailability matches cooked tomato paste; preliminary vascular/fertility signals, null lipid and BP meta-analyses.",
  "verdict_fr": "Niveau TIER_3 (preuves humaines limitées / usage ciblé). Le LactoLycopène (commercialisé sous le nom Ateronon) résout la faible absorption du lycopène cru grâce à une matrice de protéines de lactosérum, mais n'égale que le concentré de tomate cuit (sans le surpasser). Aucun essai clinique ne mesure la longévité, la mortalité ou les événements cardiovasculaires durs. Les signaux positifs concernent uniquement des critères intermédiaires isolés : fonction endothéliale chez des patients cardiovasculaires sous statines (pas chez les volontaires sains) et critères secondaires de qualité spermatique (critère principal manqué, p=0,058). Les grandes méta-analyses (34 à 43 essais) ne retrouvent aucun effet significatif sur la tension artérielle, les lipides ou l'inflammation (seul le MDA diminue). Profil de sécurité favorable, mais allergène laitier et absence d'avantage démontré sur l'alimentation méditerranéenne cuite.",
  "verdict_en": "TIER_3 (limited human evidence / niche adjunct). LactoLycopene (marketed as Ateronon) overcomes the poor absorption of raw tomato lycopene via a whey protein matrix, yet only matches—rather than exceeds—cooked tomato paste. No trials assess longevity, mortality, or hard cardiovascular events. Positive signals remain limited to isolated surrogate endpoints: endothelial function in statin-treated CVD patients (not healthy volunteers) and secondary sperm parameters (primary endpoint missed, p=0.058). Broad meta-analyses (34–43 trials) show no significant benefit on blood pressure, lipids, or inflammation (only MDA oxidation declines). Clean overall safety, but contains dairy allergen and offers no proven edge over cooked tomato paste consumed with dietary fat.",
  "profile_fr": "Caroténoïde lipophile acyclique (lycopène >90 % all-trans à l'état cristallin) piégé dans une matrice alimentaire de protéines de lactosérum (whey) pour prévenir l'agrégation cristalline et faciliter sa solubilisation micellaire après protéolyse gastro-intestinale. Puissant piégeur d'oxygène singulet étudié principalement pour le stress oxydatif vasculaire (LDL oxydées, MDA), la fonction endothéliale et la protection oxydative des spermatozoïdes et de la peau. Son absorption digestive reste proche de celle d'un concentré de tomate chauffé avec lipides, sans avantage nutritionnel démontré sur la matrice alimentaire complète (qui apporte en plus phytofluène, phytoène et polyphénols). À noter : les études « lycosomes » (Petyaev) testent des formulations distinctes du LactoLycopène standard.",
  "profile_en": "Acyclic lipophilic carotenoid (>90% crystalline all-trans lycopene) entrapped within a whey protein food matrix to prevent crystal aggregation and aid mixed bile-acid micelle incorporation following gastrointestinal proteolysis. Potent singlet-oxygen quencher studied primarily for vascular oxidative stress (oxidized LDL, MDA), endothelial function, and oxidative support of sperm and skin tissue. Its human systemic absorption mirrors heat-processed tomato paste consumed with fat, without proven superiority over whole tomato matrices (which naturally supply phytoene, phytofluene, and polyphenols). Note that proprietary 'lycosome' micelle trials (Petyaev) evaluate formulations distinct from standard LactoLycopene.",
  "dose_form_fr": "Forme standard : gélule orale de LactoLycopène (lycopène microcristallin en matrice de protéines de lactosérum), généralement dosée à 7 mg/j (essais cardiovasculaires : 2 mois à 7 mg/j) ou 14 mg/j (essai fertilité masculine : 12 semaines). L'étude fondatrice de biodisponibilité a utilisé 25 mg/j pendant 8 semaines (plateau plasmatique atteint dès la semaine 2). À prendre avec un repas contenant des lipides pour optimiser la formation de micelles biliaires. Repères réglementaires : DJA EFSA fixée à 0,5 mg/kg/j toutes sources confondues (~35 mg/j pour un adulte de 70 kg). Aucune limite supérieure NIH (UL) formelle ; niveau sûr observé (OSL) estimé à 75 mg/j chez l'adulte (Shao & Hathcock). Alternative alimentaire économique : concentré de tomate cuit avec huile d'olive.",
  "dose_form_en": "Standard form: oral LactoLycopene capsule (microcrystalline lycopene in a whey protein matrix), typically dosed at 7 mg/d (cardiovascular trials: 7 mg/d for 2 months) or 14 mg/d (male fertility trial: 12 weeks). The foundational bioavailability trial tested 25 mg/d for 8 weeks (plasma plateau reached by week 2). Take with a fat-containing meal to support mixed bile-acid micelle uptake. Regulatory benchmarks: EFSA ADI is 0.5 mg/kg bw/day from all sources (~35 mg/d for a 70 kg adult). No formal NIH UL exists; adult Observed Safe Level (OSL) is estimated at 75 mg/d (Shao & Hathcock). Cost-effective whole-food alternative: cooked tomato paste with olive oil.",
  "safety_fr": "Tolérance clinique globale excellente aux doses étudiées (7–25 mg/j), sans toxicité hépatique recensée : aucun cas clinique d'hépatotoxicité (DILI) identifié sur PubMed et aucune monographie dédiée dans NIH LiverTox. DJA EFSA : 0,5 mg/kg/j toutes sources (risque de dépassement chez les jeunes enfants grands consommateurs de boissons colorées). Un apport chronique excessif peut provoquer une lycopénémie (coloration cutanée orangée bénigne et réversible). Contre-indication spécifique au LactoLycopène : allergie aux protéines de lait de vache (matrice lactosérum) ; prudence en cas d'intolérance sévère au lactose selon la pureté de l'isolat. Interactions théoriques : léger effet antiagrégant plaquettaire (prudence avec warfarine, aspirine, clopidogrel) et modulation CYP450 ; co-administration avec statines sans signal d'alerte dans l'essai NCT01100385.",
  "safety_en": "Overall human tolerability is favorable across studied doses (7–25 mg/d), with no hepatotoxicity signal: zero PubMed DILI case reports and no dedicated NIH LiverTox entry. EFSA ADI: 0.5 mg/kg bw/day from all sources (high-intake children consuming colored beverages may exceed it). Chronic excess intake may cause benign, reversible orange-yellow skin discoloration (lycopenemia). Formulation-specific contraindication: cow's milk protein allergy (whey matrix); caution in severe lactose intolerance depending on isolate purity. Theoretical interactions: mild antiplatelet effect warrants caution with anticoagulants/antiplatelets (warfarin, aspirin, clopidogrel), plus potential CYP450 modulation with narrow-therapeutic-index drugs. Co-administration with statins in NCT01100385 showed no safety signals.",
  "human_evidence_fr": "Preuves hétérogènes, sans essai sur la mortalité ni événements durs. Vasculaire (PMID 24911964, n=36 MCV sous statines + 36 sains, 7 mg/j, 2 mois) : EDV +53 % (IC 95 % +9 à +93 %, p=0,03) chez les MCV, nul chez les sains et sur TA, rigidité, lipides ou hsCRP. Fertilité (PMID 31591650, n=60, 14 mg/j, 12 sem.) : critère principal manqué (concentration mobile, p=0,058) ; mobilité rapide (p=0,006) et morphologie normale (p<0,001) améliorées. Coronariens (PMID 30258622, n=68 vs 74 lycosome GA, 7 mg/j, 30 j) : hausse sérique modérée (de moitié) et aucun effet CV/inflammatoire pour LactoLycopène (biais commercial possible du comparateur). Peau (PMID 19442725, n=25) : captation plasmatique et cutanée confirmée. Méta-analyses : TA et lipides nuls (PMID 32652029, 43 essais) ; baisse isolée du MDA (PMID 37496241, 34 ECR).",
  "human_evidence_en": "Mixed surrogate evidence with zero mortality or hard-event RCTs. Vascular (PMID 24911964, n=36 statin-treated CVD + 36 healthy volunteers, 7 mg/d, 2 mo): endothelium-dependent vasodilation rose +53% (95% CI +9% to +93%, p=0.03) in CVD patients, with no change in healthy volunteers, BP, arterial stiffness, lipids, or hsCRP. Male fertility (PMID 31591650, n=60 healthy men, 14 mg/d, 12 wk): primary endpoint (motile sperm concentration) missed (p=0.058), while secondary fast progressive motility (p=0.006) and normal morphology (p<0.001) improved. CAD trial (PMID 30258622, n=68 LactoLycopene vs 74 GA lycosome, 7 mg/d, 30 d): only half-fold serum rise and zero CV/inflammatory effect for LactoLycopene (interpret comparator carefully for commercial bias). Skin (PMID 19442725, n=25): confirmed plasma and cutaneous uptake. Meta-analyses: null lipids/BP (PMID 32652029, 43 trials); MDA reduction only (PMID 37496241, 34 RCTs).",
  "pk_liver_fr": "Absorption par micelles biliaires puis transport lymphatique (chylomicrons), contournant l'effet de premier passage hépatique portal classique. Essai de biodisponibilité (PMID 11880563, n=33, 25 mg/j, 8 sem.) : hausse plasmatique comparable entre LactoLycopène (+0,58 ± 0,13 µmol/L) et concentré de tomate (+0,47 ± 0,07 µmol/L, p<0,001 vs placebo), plateau dès la semaine 2. Malgré une dose >90 % all-trans, le plasma s'enrichit à 60 % cis / 40 % all-trans. Cinétique 13C-lycopène (PMID 26561629, n=8) : absorption moyenne 23 % ± 6 % (cis vs trans NS), isomérisation endogène (0,97 ± 0,25 µmol/j), demi-vie 5,3 ± 0,3 j (all-trans) et 8,8 ± 0,6 j (cis), Tmax 28 ± 7 h et 48 ± 9 h. Stockage lent (foie, graisse, prostate, peau jusqu'à 42 j) et bêta-oxydation (métabolites polaires urinaires). Aucune hépatotoxicité clinique.",
  "pk_liver_en": "Intestinal uptake occurs via mixed bile-acid micelles followed by chylomicron-mediated lymphatic transport, bypassing classic portal hepatic first-pass extraction. Bioavailability RCT (PMID 11880563, n=33, 25 mg/d, 8 wk): plasma increases matched between LactoLycopene (+0.58 ± 0.13 µmol/L) and tomato paste (+0.47 ± 0.07 µmol/L; p<0.001 vs placebo), plateauing at week 2. Despite >90% all-trans dose, plasma enriched to 60% cis and 40% all-trans. Definitive 13C-lycopene kinetics (PMID 26561629, n=8): mean absorption 23% ± 6% (cis vs all-trans NS), driven by postabsorptive endogenous trans-to-cis isomerization (0.97 ± 0.25 µmol/d); long half-lives of 5.3 ± 0.3 d (all-trans) and 8.8 ± 0.6 d (cis), Tmax 28 ± 7 h and 48 ± 9 h. Tissue storage spans liver, adipose, prostate, and skin (up to 42 d) with oxidative cleavage (beta-oxidation, polar urinary metabolites). No clinical hepatotoxicity.",
  "pmids": [
    "31591650",
    "24911964",
    "30258622",
    "11880563",
    "19442725",
    "26561629",
    "32652029",
    "37496241"
  ],
  "refs": [
    {
      "label": "Williams et al., Eur J Nutr 2020 (PMID 31591650)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31591650/"
    },
    {
      "label": "Gajendragadkar et al., PLoS One 2014 (PMID 24911964)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24911964/"
    },
    {
      "label": "Richelle et al., J Nutr 2002 (PMID 11880563)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11880563/"
    },
    {
      "label": "Tierney et al., Adv Nutr 2020 (PMID 32652029)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32652029/"
    },
    {
      "label": "EFSA Panel (AFC), EFSA Journal 2008;674 (ADI 0.5 mg/kg/d)",
      "url": "https://doi.org/10.2903/j.efsa.2008.674"
    },
    {
      "label": "NIH LiverTox Database (NCBI Bookshelf)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```