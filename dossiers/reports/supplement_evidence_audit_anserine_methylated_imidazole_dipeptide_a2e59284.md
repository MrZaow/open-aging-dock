<!-- task_key=supplement_evidence_audit:anserine_methylated_imidazole_dipeptide | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit: Anserine (Methylated Imidazole Dipeptide)

**Verdict:** `TIER_3` (Preliminary / Low-Certainty Human Evidence) | **Domain:** `brain` | **Identity:** L-Anserine (`β-alanyl-3-methyl-L-histidine`), PubChem CID `112072`, CAS `584-85-0`, `C10H16N4O3`, MW `240.26 g/mol`, XLogP `-4.0`.

## 1. Human Clinical Evidence (RCTs & Meta-Analyses)
Found in poultry/fish and at trace levels in human skeletal muscle (`158.1 ± 68.5 µmol/kg` dry weight) and myocardium (`10.1 ± 13.4 µmol/kg`; PMID 37771070). Human evidence is **small, short-term, and mostly confounded by carnosine blending**.

- **Meta-analyses:**
  - **Hsiao et al., 2026 (`Nutrients`, PMID 42123986):** 13 studies (12 RCTs, 1 single-arm); 58% of RCTs "some concerns" (ROB 2.0); **GRADE: LOW certainty**. Three single-team anserine/L-carnosine RCTs improved `WMS-LM2` (`+1.70`, 95% CI `0.19–3.2`, `I²=58.3%`); `WMS-LM1` was NS (`+0.76`). Combined carnosine + anserine/antioxidants raised `MMSE` (`+0.62`, 95% CI `0.23–1.01`, `I²=21.3%`); mood/QOL largely null.
  - **Bell et al., 2024 (`Nutr Rev`, PMID 38013229):** 10 HCD RCTs. `WMS-2` delayed recall improved (`WMD +1.5`, 95% CI `0.6–2.5`, `p<0.01`); `ADAS-Cog`, `MMSE`, Digit Span, and `WMS-1` were null.
  - **Caruso et al., 2021 (`Biomedicines`, PMID 33806459):** 5 studies (`1 g/d` C/A, 12 wk); modest global cognitive gain, null on depression.
- **RCTs:**
  - **Only pure-anserine cognitive RCT:** Masuoka et al., 2021 (`Aging`, PMID 33472172; MCI, `n=30` analyzed, `500 mg/d`, 12 wk): `MMSE` `+1.9 ± 2.0` vs `0 ± 2.8` (`p=0.036`; intake-adjusted `p=0.0176`).
  - **3:1/2:1 blends:** Hisatsune et al., 2016 (`n=39`, 3 mo, PMID 26682691) preserved `WMS-LM` (`p=0.0128`) and PCC CBF (`p=0.0248`). Its 12-mo sub-analysis (Ding et al., 2018, `n=68`, ≥65 y, PMID 29896423) preserved `WMS-LM` (`p=0.0445`) and prefrontal ASL/DTI in `APOE ε4+` (`p=0.002`/`0.003`), not `APOE4−`. Masuoka et al., 2019 (`n=54` MCI, 12 wk, PMID 31319510) improved `gloCDR` (`p=0.023`), null overall `MMSE`/`WMS`/`ADAS` (`APOE4+` `MMSE p=0.025`). Szcześniak et al., 2014 (`n=51`, 13 wk, 2:1 extract, PMID 24880197) showed modest STMS and 2/6 fitness test gains.
- **Secondary endpoints:** Tuna extract lowered serum uric acid at week 4 post-intervention (`-0.41` vs `+0.11 mg/dL`, `p<0.05`, `n=48`, PMID 27446553). Acute oral anserine reduced OGTT glucose (PMID 20423561). Exercise crossover (`n=10`, PMID 32325914): pure anserine (`15`/`30 mg/kg`) boosted SOD (`+50%`, `p<0.001`) but raised `GSSG`, lowered `GSH/GSSG`, with unchanged TBARS. **No longevity, mortality, or dementia-incidence trials exist.**

## 2. Oral Bioavailability, CN1 Hydrolysis & First-Pass Metabolism
Contrary to marketing claims, human enzymes rapidly cleave anserine:
- **Transport:** Intestinal basolateral efflux involves `MCT13`/`SLC16A13` in Caco-2 cells (PMID 37630718).
- **Cleavage:** Human serum `CN1` (`CNDP1`; `Km=1.96 mM`, `Vmax/[E]t=21.6 s⁻¹`) and cytosolic `CN2` (`Km=6.33 mM`, `2.8 s⁻¹`) hydrolyze anserine; `CN1` is ~8× more efficient (PMID 36529243).
- **Half-life:** Ex vivo plasma `t1/2` is **`2.14 ± 0.58 min`** vs carnosine (`1.20 min`) and balenine (`34.9 min`, `p=0.0044`; PMID 37081019).
- **Oral fate:** Chicken/broth raises plasma anserine briefly (urinary rise up to 243×, `n=4`, PMID 19381778). LC-MS/MS meat RCTs give apparent `t1/2 ≈ 1.4 h` for anserine vs `5.9 h` for metabolite `π-methylhistidine` (`R²=0.96`; PMID 31916678). Cirrhosis lowers serum `CN1` activity >10× (`0.24` vs `3.2 µmol/mL/h`) without elevating basal dipeptides (PMID 20971102).

## 3. Safety, EFSA/NIH ULs, LiverTox & Interactions
- **EFSA / NIH ULs:** **No Tolerable Upper Intake Level (UL)** established.
- **LiverTox / DILI:** **0 NCBI LiverTox entries**; no published clinical DILI cases. Acute `30 mg/kg` pure anserine post-exhaustive exercise caused slight transient **GPT (ALT) and CK-MB rises** (`n=10`, PMID 32325914); avoid megadoses.
- **Interactions:** No CYP/drug-interaction RCTs. Theoretical additive effects with antidiabetics, urate-lowering drugs, Cu/Zn chelation, rare `CN1` deficiency, and poultry/fish allergen or purine load in extracts.

## 4. Rationale for TIER 3
Modest delayed-recall signals and tolerability exclude `TIER_4`. Low GRADE certainty, single-team bias, carnosine blending, tiny samples (`n=30–68`), rapid `CN1` cleavage, and zero hard aging endpoints preclude `TIER_2`/`TIER_1`.

```json
{
  "id": "anserine_methylated_imidazole_dipeptide",
  "tier": 3,
  "category": "brain",
  "name_fr": "Ansérine (dipeptide imidazole méthylé)",
  "name_en": "Anserine (Methylated Imidazole Dipeptide)",
  "subtitle_fr": "Dipeptide dérivé de volaille/poisson ; signal préliminaire sur la mémoire verbale différée (GRADE faible), mais dégradation rapide par la carnosinase CN1.",
  "subtitle_en": "Poultry/fish-derived dipeptide; preliminary signal on delayed verbal memory (low GRADE certainty), limited by rapid serum CN1 hydrolysis.",
  "verdict_fr": "Preuves humaines préliminaires de certitude faible (Palier 3). Les petits essais randomisés (surtout en duo ansérine/carnosine 3:1) suggèrent une modeste préservation de la mémoire verbale différée (WMS-LM2 : +1,5 à +1,7 point), en particulier chez les seniors porteurs d'APOE ε4. Cependant, un seul petit essai (n=30 analysés) a testé l'ansérine seule, la majorité des études cognitives proviennent d'une même équipe, et aucun bénéfice n'est démontré sur la longévité, la mortalité ou l'incidence de démence.",
  "verdict_en": "Preliminary human evidence with low certainty (Tier 3). Small RCTs (mostly testing 3:1 anserine/carnosine blends) suggest modest preservation of delayed verbal episodic memory (WMS-LM2: +1.5 to +1.7 points), particularly in older APOE ε4 carriers. However, only one small RCT (n=30 analyzed) evaluated pure anserine, core trials come predominantly from a single research team, and no trials demonstrate hard aging, mortality, or dementia-incidence endpoints.",
  "profile_fr": "La L-ansérine (β-alanyl-3-méthyl-L-histidine, CID 112072, CAS 584-85-0, C10H16N4O3, 240,26 g/mol, XLogP -4,0) est un dipeptide imidazole très hydrophile abondant dans la volaille et certains poissons (bonite, thon, saumon), et présent à l'état de traces dans les muscles squelettiques (158,1 µmol/kg sec) et cardiaques humains (PMID 37771070). Propriétés biochimiques : tampon protonique, piégeur d'acide hypochloreux (HOCl/MPO) et de carbonyles réactifs (méthylglyoxal/AGEs), modulation des cytokines (CCL-2, IL-8, CCL24) et de la perfusion cérébrale.",
  "profile_en": "L-Anserine (beta-alanyl-3-methyl-L-histidine, PubChem CID 112072, CAS 584-85-0, C10H16N4O3, 240.26 g/mol, XLogP -4.0) is a highly hydrophilic imidazole dipeptide abundant in poultry and fish (bonito, tuna, salmon) and detected at low micromolar levels in human skeletal muscle (158.1 µmol/kg dry weight) and myocardium (PMID 37771070). Proposed actions include intracellular pH buffering, HOCl/myeloperoxidase and reactive carbonyl (methylglyoxal/AGE) scavenging, and modulation of inflammatory chemokines and cerebral blood flow.",
  "dose_form_fr": "Aucun protocole officiel établi. Les essais cliniques cognitifs ont majoritairement utilisé 1 g/jour d'extrait de poulet standardisé apportant 750 mg d'ansérine + 250 mg de carnosine (ratio 3:1) pendant 3 à 12 mois (PMID 31319510, 29896423), ou 500 mg/jour d'ansérine isolée pendant 12 semaines dans le MCI (PMID 33472172). Pour l'exercice, des doses aiguës de 15 à 30 mg/kg ont été testées (PMID 32325914). Les formes commerciales sont issues d'extraits de volaille ou de poisson (ex. bonite/thon) ; la synthèse pure reste rare et coûteuse.",
  "dose_form_en": "No standardized clinical dosing exists. Cognitive RCTs mainly used 1 g/day of chicken meat extract supplying 750 mg anserine + 250 mg carnosine (3:1) for 3 to 12 months (PMID 31319510, 29896423), or 500 mg/day isolated anserine for 12 weeks in MCI (PMID 33472172). Acute exercise crossover trials tested 15–30 mg/kg body weight (PMID 32325914). Commercial OTC products derive primarily from chicken breast or marine fish extracts; pure synthetic L-anserine is uncommon and far costlier.",
  "safety_fr": "Aucune limite supérieure (UL) fixée par l'EFSA ou le NIH ODS. Zéro fiche répertoriée dans NCBI LiverTox et aucun cas clinique publié d'hépatotoxicité. Toutefois, dans un petit essai croisé d'effort épuisant (n=10), l'ansérine pure à 30 mg/kg a entraîné une élévation légère et transitoire des transaminases GPT (ALT) et de la CK-MB, avec baisse du ratio GSH/GSSG (PMID 32325914) : prudence aux très fortes doses. Aucun essai d'interaction médicamenteuse ; vigilance théorique avec antidiabétiques, hypo-uricémiants, chélateurs Cu/Zn et allergènes de volaille/poisson.",
  "safety_en": "No Tolerable Upper Intake Level (UL) is established by EFSA or NIH ODS. Zero entries appear in NCBI LiverTox and no published clinical DILI cases were identified. However, in an exhaustive-exercise crossover trial (n=10), high-dose pure anserine (30 mg/kg) induced slight transient elevations in GPT (ALT) and CK-MB alongside a reduced GSH/GSSG ratio (PMID 32325914), warranting caution with megadoses. No human drug-interaction trials exist; theoretical additive effects apply to antidiabetics, urate-lowering drugs, Cu/Zn chelators, and poultry/fish allergens.",
  "human_evidence_fr": "Méta-analyse 2026 (Nutrients, PMID 42123986, 12 ECR) : niveau GRADE faible ; 3 ECR d'une même équipe (ansérine/L-carnosine) améliorent WMS-LM2 (+1,70 ; IC 95% 0,19–3,2), MMSE +0,62 en combinaison, mais WMS-LM1, humeur et QdV restent non significatifs. Méta-analyse 2024 (Nutr Rev, PMID 38013229, 10 ECR) : rappel différé WMS-2 amélioré (+1,5 ; p<0,01), mais ADAS-Cog, MMSE et rappel immédiat nuls. Seul essai en ansérine isolée (n=30 MCI, 500 mg/j, 12 sem, PMID 33472172) : MMSE +1,9 vs 0 (p=0,036). Sous-analyse APOE4+ à 12 mois (n=68, PMID 29896423) : débit préfrontal ASL préservé (p=0,002).",
  "human_evidence_en": "Hsiao et al. 2026 meta-analysis (Nutrients, PMID 42123986, 12 RCTs): LOW GRADE certainty; 3 single-team anserine/carnosine RCTs improved WMS-LM2 (+1.70, 95% CI 0.19–3.2), combined formulas lifted MMSE (+0.62), while WMS-LM1, mood, and QOL were null. Bell et al. 2024 (Nutr Rev, PMID 38013229, 10 RCTs): WMS-2 delayed recall +1.5 (p<0.01), null ADAS-Cog/MMSE/WMS-1. Only pure-anserine cognitive RCT (n=30 MCI, 500 mg/d, 12 wk, PMID 33472172): MMSE +1.9 vs 0 (p=0.036). 12-mo APOE4+ sub-analysis (n=68, PMID 29896423): preserved prefrontal ASL blood flow (p=0.002).",
  "pk_liver_fr": "Contrairement au discours marketing, l'ansérine N'EST PAS résistante à la carnosinase humaine. Le transport basolatéral intestinal implique MCT13/SLC16A13 (PMID 37630718). Les enzymes humaines CN1 (sérique, Km = 1,96 mM, Vmax/[E]t = 21,6 s-1) et CN2 (cytosolique, ~8x moins efficace) hydrolysent activement l'ansérine (PMID 36529243). Demi-vie plasmatique ex vivo : seulement 2,14 ± 0,58 min contre 1,20 min pour la carnosine et 34,9 min pour la balénine (PMID 37081019). Après repas carné, la π-méthylhistidine domine (t1/2 5,9 h vs 1,4 h pour l'ansérine ; PMID 31916678). Dans la cirrhose, CN1 chute >10x sans hausse basale des dipeptides (PMID 20971102).",
  "pk_liver_en": "Contrary to supplement marketing, anserine is NOT resistant to human carnosinase. Basolateral intestinal efflux involves MCT13/SLC16A13 (PMID 37630718). Both human CN1 (serum, Km = 1.96 mM, Vmax/[E]t = 21.6 s-1) and cytosolic CN2 (~8x slower) actively hydrolyze anserine (PMID 36529243). Ex vivo plasma half-life is only 2.14 ± 0.58 min versus 1.20 min for carnosine and 34.9 min for balenine (PMID 37081019). After poultry meals, cleavage metabolite pi-methylhistidine persists longer (t1/2 5.9 h vs 1.4 h for anserine; PMID 31916678). In cirrhosis, CN1 drops >10x without elevating basal dipeptides (PMID 20971102).",
  "pmids": [
    "42123986",
    "38013229",
    "33472172",
    "31319510",
    "29896423",
    "37081019",
    "36529243",
    "32325914"
  ],
  "refs": [
    {
      "label": "Hsiao et al. (2026) Nutrients - Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42123986/"
    },
    {
      "label": "Bell et al. (2024) Nutr Rev - HCD Delayed Recall Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38013229/"
    },
    {
      "label": "Masuoka et al. (2021) Aging - Pure Anserine MCI RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33472172/"
    },
    {
      "label": "de Jager et al. (2023) Sci Rep - Plasma CN1 Half-Life",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37081019/"
    },
    {
      "label": "Pandya et al. (2023) BBA - CN1/CN2 Anserine Kinetics",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36529243/"
    },
    {
      "label": "PubChem CID 112072 - L-Anserine (CAS 584-85-0)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/112072"
    }
  ]
}
```