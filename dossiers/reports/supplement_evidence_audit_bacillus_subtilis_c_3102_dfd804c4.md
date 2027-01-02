<!-- task_key=supplement_evidence_audit:bacillus_subtilis_c_3102 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: *Bacillus subtilis* C-3102 (*Bacillus velezensis* DSM 15544)

### 1. Verdict & Taxonomy
- **Verdict:** **TIER_3** (`tier: 3` — preliminary/limited human evidence; no independent replication, no strain-specific meta-analysis, no hard aging or fracture endpoints).
- **Category:** `inflammation` (gut microbiota modulation, stool normalization, gut-immune-bone axis resorption).
- **Taxonomy:** Strain **C-3102** (FERM BP-1096 / **DSM 15544**, trade name **Calsporin®**, Asahi) was formally **reclassified by EFSA's FEEDAP Panel** from *B. subtilis* to ***Bacillus velezensis* DSM 15544** (PMID 33209150, PMID 34765040, PMID 35058989). Human clinical studies still use the legacy name *B. subtilis* C-3102.

### 2. Human Clinical Evidence (PubMed-Verified)
Only **three human double-blind, placebo-controlled RCTs** of C-3102 exist in PubMed/Europe PMC—all Japanese and sponsor-funded (Asahi / Takara Clinic):

| Study | Design & Population | Dose / Duration | Key Outcomes | Limitations / Bias |
| :--- | :--- | :--- | :--- | :--- |
| **Takimoto 2018** (PMID 30370192) | 76 healthy postmenopausal Japanese women randomized; **61 analyzed PP** (31 active, 30 placebo) | 3 tabs/d = **3.4×10⁹ CFU/d** × 24 wk | **Total hip BMD:** +2.53±0.52% vs +0.83±0.63% (**p=0.043**). **Lumbar L2–L4:** +0.18±0.50% vs −0.68±0.35% (**p=0.112, NS**). uNTx ↓ at wk 12 (p=0.015; interaction p=0.033); TRACP-5b trend (p=0.052). *Bifidobacterium* ↑, *Fusobacterium* ↓. No AEs. | 19.7% excluded/dropout (7 dropouts, 8 antibiotic users); active soy-ferment tabs held trace **K2 (5.52 µg)** & **isoflavones (0.34 mg)** vs ND in placebo; borderline hip p; no fracture endpoint; industry-run. |
| **Hatanaka 2018** (PMID 29482338) | Healthy adults with loose stools (UMIN000022583) | Oral C-3102 tabs (n/dose not in abstract) | Significant reductions in **Bristol Stool Scale**, **stool frequency**, and **abdominal sounds**; shifts in *Lachnospira*, *Actinomyces*, *SMB53*. | Single industry RCT; full quantitative results paywalled. |
| **Hatanaka 2020** (PMID 31879597) | 44 healthy adults (22/arm; mean age 46.1 yrs) | 18 tabs/d = **4.8×10¹⁰ CFU/d** × 4 wk (~14× BMD dose) | No medically problematic AEs; BMD unchanged; blood panel (incl. bilirubin, ALP, LDH, γ-GT) remained within normal ranges (wk-4 direct bilirubin p=0.029, total cholesterol p=0.019). | Powered only for ≥10% AE rate (>90% detection); misses rare (<5–10%) or chronic harms. |

**Meta-Analyses (Class-Level Only):** Wang et al. 2024 (PMID 39553313; 12 RCTs, n=1,183; lumbar SMD 0.60, hip SMD 0.74) and Yu et al. 2021 (PMID 33653743; 5 RCTs, n=497; lumbar SMD 0.27, **hip NS** SMD 0.22) both include Takimoto 2018 within heterogeneous probiotic pools and do not isolate C-3102.

**Gaps:** Zero human RCTs test fractures, sarcopenia, frailty, cognition, cardiometabolic events, or longevity.

### 3. Oral Bioavailability, Germination & First-Pass
No classical human plasma ADME or hepatic CYP450 first-pass study exists (intraluminal live microbe).
- **Dynamic GI Model (PMID 22968412):** In **TIM-1** (simulated stomach/small intestine), spore survival was **99%** with **8% germination**; TIM-1 effluent boosted *Bifidobacterium* and lowered some *Clostridium* groups in **TIM-2** colon fermentation more strongly than ungerminated spores directly.
- **Mechanism (PMID 32372037):** Produces six cyclic dipeptides (`cyclo-Val-Leu` and `cyclo-Val-Ile` stereoisomers) whose mixture selectively expanded *Bifidobacterium* in vitro.
- **Systemic Exposure:** Negligible across an intact gut barrier; no known CYP first-pass liability.

### 4. EFSA/NIH Limits, Liver Safety & Interactions
- **Limits:** No EFSA or NIH UL is established for probiotics or C-3102. EFSA QPS suitability as *B. velezensis* (PMID 33209150, PMID 40626197) applies **only to animal feed (Calsporin®)**, not human aging claims.
- **Hepatotoxicity:** No C-3102 DILI/hepatotoxicity report in PubMed/Europe PMC; high-dose 4-week labs remained within reference ranges (PMID 31879597).
- **Class Precautions:** Rare bacteremias with *related* *B. subtilis* strains (preterm CRBSI, PMID 42350857; natto bacteremia series, PMID 42569355) warrant avoiding live spores in immunocompromised, critically ill, or central-line patients. EFSA flags dry Calsporin® as a **respiratory sensitizer** (PMID 34765040).
- **Interactions:** Oral **antibiotics** kill vegetative C-3102 (8 excluded in Takimoto 2018); theoretical caution with immunosuppressants; check ferment-matrix vitamin K2 (5.52 µg/d) for warfarin users.

### 5. Bottom Line
Well-tolerated spore probiotic with preliminary, sponsor-funded signals for postmenopausal hip BMD (lumbar null) and loose stools. Lacks independent replication with pure spores, justifying **TIER_3**.

```json
{
  "id": "bacillus_subtilis_c_3102",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Bacillus subtilis C-3102 (B. velezensis DSM 15544)",
  "name_en": "Bacillus subtilis C-3102 (B. velezensis DSM 15544)",
  "subtitle_fr": "Probiotique sporulé (Calsporin®) : signal préliminaire sur la densité osseuse de la hanche et les selles molles, mais essais japonais financés par l’industriel non répliqués.",
  "subtitle_en": "Spore-forming probiotic (Calsporin®): preliminary signal for hip BMD and loose stools, limited by small, unreplicated, industry-funded Japanese RCTs.",
  "verdict_fr": "Preuves humaines préliminaires et limitées (Palier 3). La souche C-3102 — reclassée Bacillus velezensis DSM 15544 par l’EFSA (2020) — ne dispose que de deux petits essais randomisés d’efficacité menés au Japon par le fabricant (Asahi), sans réplication indépendante ni méta-analyse spécifique. Le signal le plus notable concerne la densité minérale osseuse (DMO) de la hanche totale (+2,53 % vs +0,83 %, p = 0,043) après 24 semaines chez 61 femmes ménopausées analysées en per-protocole, mais la DMO lombaire est restée non significative (p = 0,112) et les comprimés fermentés contenaient des traces de vitamine K2 (5,52 µg) et d’isoflavones (0,34 mg). Aucun essai humain sur la longévité, les fractures ou la sarcopénie n’est disponible. Tolérance rassurante jusqu’à 4,8×10¹⁰ UFC/j sur 4 semaines, sans démonstration d’un bénéfice anti-âge général.",
  "verdict_en": "Preliminary and limited human evidence (Tier 3). Strain C-3102—reclassified as Bacillus velezensis DSM 15544 by EFSA (2020)—has only two small efficacy RCTs, both conducted in Japan by the manufacturer (Asahi), with no independent replication or strain-specific meta-analysis. The main signal is a modest gain in total hip BMD (+2.53% vs +0.83%, p = 0.043) over 24 weeks in 61 postmenopausal women analyzed per protocol, while lumbar spine BMD was non-significant (p = 0.112) and the soy-fermented tablets contained trace vitamin K2 (5.52 µg) and isoflavones (0.34 mg). No human trials exist for fractures, longevity, cognition, or sarcopenia. Short-term tolerability appears favorable up to 4.8×10¹⁰ CFU/day for 4 weeks, but broad aging-health claims remain unsupported.",
  "profile_fr": "Souche bactérienne sporulée isolée historiquement sous le nom Bacillus subtilis C-3102 (FERM BP-1096 / DSM 15544, additif zootechnique Calsporin®). Par séquençage génomique, le panel FEEDAP de l’EFSA l’a formellement reclassée Bacillus velezensis DSM 15544 (statut QPS sous réserves d’absence de toxines et de résistances acquises). Contrairement aux lactobacilles fragiles, ses spores résistent à l’acidité gastrique et germent partiellement dans l’intestin grêle, où elles modulent le microbiote via la production de six dipeptides cycliques bifidogènes (cyclo-Val-Leu et cyclo-Val-Ile). Sur le plan mécanistique, l’axe intestin-immunité-os (augmentation de Bifidobacterium, baisse de Fusobacterium, moindre résorption ostéoclastique uNTx) reste une hypothèse biologique plausible mais non validée à grande échelle chez l’humain.",
  "profile_en": "Spore-forming bacterial strain historically deposited as Bacillus subtilis C-3102 (FERM BP-1096 / DSM 15544; feed additive Calsporin®). EFSA’s FEEDAP Panel formally reclassified it as Bacillus velezensis DSM 15544, a species eligible for Qualified Presumption of Safety (QPS) provided strain-level absence of toxigenicity and acquired antimicrobial resistance. Unlike fragile lactic acid bacteria, its spores withstand gastric acid and partially germinate in the small intestine, where C-3102 produces six bifidogenic cyclic dipeptides (cyclo-Val-Leu and cyclo-Val-Ile stereoisomers). The proposed gut-immune-bone mechanism—higher Bifidobacterium, lower Fusobacterium, and reduced osteoclastic resorption (uNTx)—is biologically plausible but remains unconfirmed in large independent human cohorts.",
  "dose_form_fr": "Forme étudiée : comprimés oraux de spores issues d’une fermentation de soja (C-3102), pris sans mâcher après le repas. L’essai DMO de 24 semaines utilisait 3 comprimés/jour apportant 3,4×10⁹ UFC/j (avec 5,52 µg de vitamine K2 et 0,34 mg d’isoflavones résiduelles, absentes du placebo). L’essai de tolérance à forte dose a testé 18 comprimés/jour (4,8×10¹⁰ UFC/j) pendant 4 semaines, soit ~14× la dose osseuse. Aucune limite supérieure de sécurité (UL) n’est établie par l’EFSA ni le NIH pour ce probiotique. Les autorisations européennes EFSA (Calsporin®) concernent exclusivement l’alimentation animale (3×10⁸ UFC/kg d’aliment chez la volaille), et non des allégations humaines anti-âge. Vérifier l’identité de la souche exacte (C-3102 / DSM 15544), car les effets des Bacillus sont strictement souche-dépendants.",
  "dose_form_en": "Studied form: oral tablets of spores from a soybean fermentation extract, swallowed whole after breakfast. The 24-week BMD trial administered 3 tablets/day delivering 3.4×10⁹ CFU/day (containing trace 5.52 µg vitamin K2 and 0.34 mg isoflavones, undetected in placebo). The excessive-intake safety trial tested 18 tablets/day (4.8×10¹⁰ CFU/day) for 4 weeks (~14× the BMD trial dose). Neither EFSA nor the NIH has established a Tolerable Upper Intake Level (UL) for C-3102 or probiotics. Existing EFSA opinions for Calsporin® cover animal feed (e.g., 3×10⁸ CFU/kg poultry feed), not human OTC health or aging claims. Because Bacillus effects are strictly strain-specific, confirm explicit C-3102 / DSM 15544 labeling rather than generic B. subtilis.",
  "safety_fr": "Tolérance court terme favorable chez l’adulte sain : aucun effet indésirable médicalement problématique à 3,4×10⁹ UFC/j (24 sem.) ni à 4,8×10¹⁰ UFC/j (4 sem., n = 22/bras ; puissance limitée à détecter les événements ≥10 %). Aucun signal d’hépatotoxicité C-3102 dans PubMed ni dans la biologie hépatique de l’essai haute dose (toutes valeurs dans les normes). Précautions de classe : des bactériémies rares liées à d’autres souches de B. subtilis (ex. prématuré sur cathéter, natto) imposent d’éviter les probiotiques vivants chez les sujets immunodéprimés, hospitalisés en réanimation ou porteurs de cathéter veineux central. L’EFSA classe la poudre brute Calsporin® comme sensibilisant respiratoire potentiel. Interactions : les antibiotiques oraux inactivent la souche ; vérifier la teneur en vitamine K2 des comprimés fermentés sous antivitamine K.",
  "safety_en": "Short-term tolerability in healthy adults is favorable: no medically problematic adverse events occurred at 3.4×10⁹ CFU/day (24 weeks) or 4.8×10¹⁰ CFU/day (4 weeks, n = 22/arm; powered only to detect ≥10% AE incidence). No C-3102 hepatotoxicity/DILI reports were found in PubMed, and clinical chemistry (including bilirubin, ALP, LDH, γ-GT) stayed within normal ranges at high dose. Class-level caution applies: rare bloodstream infections linked to other B. subtilis strains (e.g., preterm catheter CRBSI, natto bacteremia) argue against live spores in immunocompromised, critically ill, or central-line patients. EFSA classifies dry Calsporin® preparations as a potential respiratory sensitizer (inhalation hazard). Oral antibiotics can kill C-3102; verify ferment vitamin K2 content if taking warfarin.",
  "human_evidence_fr": "Trois essais randomisés en double aveugle (Japon, sponsorisés par Asahi) : 1) Takimoto et al. 2018 (PMID 30370192) : 76 femmes ménopausées saines randomisées (61 analysées en per-protocole ; 7 abandons, 8 exclusions pour antibiotiques), 24 sem., 3,4×10⁹ UFC/j. DMO hanche totale : +2,53 ± 0,52 % vs +0,83 ± 0,63 % (p = 0,043) ; DMO lombaire L2–L4 non significative (+0,18 % vs −0,68 %, p = 0,112) ; baisse du uNTx à S12 (p = 0,015 ; interaction p = 0,033) et tendance TRACP-5b (p = 0,052). 2) Hatanaka et al. 2018 (PMID 29482338) : volontaires à selles molles ; baisse significative du score Bristol, de la fréquence des selles et des borborygmes (effectif et dose non détaillés dans le résumé). 3) Hatanaka et al. 2020 (PMID 31879597) : sécurité (n = 44, 4,8×10¹⁰ UFC/j, 4 sem.). Les méta-analyses osseuses (Wang 2024, Yu 2021) regroupent C-3102 avec d’autres probiotiques hétérogènes.",
  "human_evidence_en": "Three double-blind RCTs (Japan, Asahi-sponsored): (1) Takimoto et al. 2018 (PMID 30370192): 76 healthy postmenopausal women randomized (61 analyzed per protocol; 7 dropouts, 8 excluded for antibiotic use), 24 weeks, 3.4×10⁹ CFU/day. Total hip BMD rose +2.53 ± 0.52% vs +0.83 ± 0.63% (p = 0.043), whereas lumbar spine (L2–L4) BMD was null (+0.18% vs −0.68%, p = 0.112). Urinary NTx declined at week 12 (p = 0.015; group × time p = 0.033); TRACP-5b trended lower (p = 0.052). (2) Hatanaka et al. 2018 (PMID 29482338): healthy adults with loose stools; significant reductions in Bristol Stool Scale, stool frequency, and abdominal sounds (exact n/dose absent from public abstract). (3) Hatanaka et al. 2020 (PMID 31879597): safety trial (n = 44, 4.8×10¹⁰ CFU/day, 4 weeks). Bone meta-analyses (Wang 2024, Yu 2021) pool C-3102 with diverse probiotics rather than isolating it.",
  "pk_liver_fr": "Il n’existe pas d’étude pharmacocinétique systémique classique (absorption, demi-vie, métabolisme hépatique CYP450) chez l’humain, car C-3102 est un probiotique à action intraluminale. Dans le modèle dynamique gastro-intestinal humain in vitro TIM-1/TIM-2 (Hatanaka 2012, PMID 22968412), la survie gastrique et intestinale des spores atteignait 99 %, avec 8 % de germination en cellules végétatives. L’effluent issu de TIM-1 (partiellement germé) stimulait davantage Bifidobacterium et réduisait certains Clostridium dans TIM-2 que l’ajout direct de spores, indiquant que la germination active les effets coliques (notamment via six dipeptides cycliques bifidogènes, PMID 32372037). Biodisponibilité systémique négligeable attendue chez l’hôte sain à barrière intestinale intacte ; pas de premier passage hépatique pertinent ni d’interaction CYP documentée.",
  "pk_liver_en": "No classical human systemic pharmacokinetic study (absorption, plasma half-life, or hepatic CYP450 first-pass metabolism) exists because C-3102 acts luminally as a live spore-forming microbe. In the dynamic human GI simulation TIM-1/TIM-2 (Hatanaka 2012, PMID 22968412), spore survival through simulated stomach and small intestine was 99%, with 8% germinating into vegetative cells. TIM-1 effluent (containing germinated cells) increased Bifidobacterium and reduced certain Clostridium groups in the TIM-2 colon model more strongly than ungerminated spores added directly, supporting germination-dependent activity mediated partly by six cyclic dipeptides (PMID 32372037). Systemic absorption is expected to be negligible across an intact gut barrier, with no known CYP-mediated drug interactions or hepatic first-pass liability.",
  "pmids": [
    "30370192",
    "29482338",
    "31879597",
    "22968412",
    "32372037",
    "33209150",
    "34765040",
    "39553313"
  ],
  "refs": [
    {
      "label": "Takimoto et al. (2018) — Postmenopausal BMD RCT (BMFH)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30370192/"
    },
    {
      "label": "Hatanaka et al. (2018) — Loose stools RCT (Benef Microbes)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29482338/"
    },
    {
      "label": "Hatanaka et al. (2020) — High-dose safety RCT (Toxicol Rep)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31879597/"
    },
    {
      "label": "Hatanaka et al. (2012) — TIM-1/TIM-2 spore germination",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22968412/"
    },
    {
      "label": "EFSA FEEDAP (2020) — B. velezensis DSM 15544 QPS renewal",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33209150/"
    },
    {
      "label": "Wang et al. (2024) — Postmenopausal BMD meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39553313/"
    }
  ]
}
```