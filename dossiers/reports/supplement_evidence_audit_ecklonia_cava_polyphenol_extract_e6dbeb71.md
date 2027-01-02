<!-- task_key=supplement_evidence_audit:ecklonia_cava_polyphenol_extract | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Ecklonia cava Polyphenol Extract

**Verdict: TIER_3 (Limited / Preliminary Human Evidence)** | Primary Category: `cardio`

### 1. Identity & Regulatory Limits
*Ecklonia cava* is an edible Korean/Japanese brown macroalga rich in **phlorotannins** (dieckol, 8,8′-bieckol, PFF-A). The EFSA-assessed Novel Food alcohol extract (SeaPolynol™, PMID `32625298`) specifies `90.0 ± 5.0%` phlorotannins (Folin-Ciocalteu) and `6.6–9.9%` dieckol. No NIH UL exists for phlorotannins. From a 90-day rat study (`NOAEL 750 mg/kg bw/d`, uncertainty factor `200` = `100 × 2`), EFSA derived `3.75 mg/kg bw/d` safe intake: **263 mg/day (adults)**, **230 mg/day (>14 y)**, and **163 mg/day (12–14 y)**.

### 2. Human Clinical Evidence
No *E. cava*-specific meta-analysis or large hard-endpoint Phase 3 RCT exists. Broader macroalgae meta-analyses show modest pooled lipid drops (`TC -6.7`, `LDL-C -8.25 mg/dL`; `n=438`, 8 trials, PMID `37469128`, NS BMI/FBS/HbA1c) and glycemic gains driven mostly by non-*E. cava* species (*Laminaria*, *Undaria*, *Ascophyllum*, *Fucus*; 23 studies, PMID `38068845`).

*E. cava*-specific trials show preliminary, mixed surrogate-endpoint signals:
- **Lipids & Adiposity — Shin 2012 (PMID `21717516`)**: 12-wk RCT, `n=97` overweight Korean adults (`72`/`144 mg/d` ECP vs placebo). Both lowered BMI, body fat, waist, TC, LDL-C, and atherogenic index; only `144 mg/d` improved HDL-C, glucose, and SBP. An open-label pilot (`n=46`, `400 mg/d`, PMID `23126663`) lowered TC, LDL-C, and CRP without a control arm.
- **Glycemia — Lee & Jeon 2015 (PMID `25608849`)**: 12-wk RCT, `n=80` prediabetic adults (`1,500 mg/d` AG-dieckol, a distinct extract >5× EFSA's `263 mg/d` cap). Postprandial glucose fell vs placebo; insulin and C-peptide were **NS** between groups.
- **Acute Glycemia — Almutairi 2023 (PMID `36789057`)**: Single `600 mg` dose RCT, `n=20` Saudi prediabetic adults (`75 g` carb load). PPBG was lower at `90 min` (`108.1` vs `122.2`, `p=0.032`) and `120 min` (`101.3` vs `112.9`, `p=0.024`), but **iAUC and insulin were NS**.
- **Sleep — Um 2018 (PMID `29368365`)**: 1-wk PSG RCT (`n=24` randomized, `n=20` analyzed, `500 mg/d` pre-bed). Total PSQI was **NS**; wake after sleep onset fell (`-25.5 ± 30.5` vs `-1.7 ± 14.9 min`, `p=0.045`).
- **Exercise — Ali 2026 (PMID `42943001`)**: Acute crossover RCT, `n=12` cyclists (`263 mg`). Null peak power (`p=0.832`), mean power (`p=0.167`), VO2, RER, HR, and lactate, contrasting with an earlier `n=20` trial (`+2.39 min` TTE, PMID `20190354`).

**Bias**: Small samples (`n=12–97`), short duration (`acute–12 wk`), frequent inventor co-authorship, heterogeneous extracts (`72–1,500 mg/d`), and null key endpoints preclude Tier 2.

### 3. Oral Bioavailability & Metabolism
Parent phlorotannins have **very low intact oral bioavailability**. Rat IV/PO studies (Shin 2024, PMID `39590780`; MPI Research cited in EFSA 2017, PMID `32625298`) show oral bioavailability of `~0.06–0.23%` (dieckol) and `~0.069–0.5%` (8,8′-bieckol). Rat IV terminal `T1/2` is `11.9 h` (dieckol), `9.42 h` (8,8′-bieckol), and `0.731 h` (PFF-A), with brief effective `T1/2` (`0.36–1.48 h`) and rapid PFF-A clearance (`84,000 mL/h/kg`). No dedicated *E. cava* human PK study exists; in healthy adults given *Ascophyllum nodosum* phlorotannins (Corona 2016, PMID `26879487`), late plasma/urine peaks (`6–24 h`) show colonic fermentation, glucuronidation/sulfation, and wide inter-individual variability. Effects may rely mainly on GI enzyme inhibition and microbiota metabolites.

### 4. Safety, LiverTox & Interactions
- **Hepatotoxicity / LiverTox**: No LiverTox monograph or human DILI case reports were identified in PubMed. Human trials (≤12 wk) report normal liver, renal, and blood panels; low toxicity aligns with Negara 2021 (PMID `33669572`).
- **90-Day Rat High Dose (EFSA 2017, PMID `32625298`)**: `1,500 mg/kg bw/d` caused reversible lower body weight (`-11.7%` M / `-8.7%` F), lower female glucose, and prolonged male prothrombin time, without histopathology lesions.
- **Contaminants**: EFSA flags **iodine** (`150–650 mg/kg`; batches `168.4–281.6 mg/kg`, mean `220 ± 40 mg/kg`; thyroid risk or exceeding the `600 µg/d` adult UL if stacked) and **total arsenic** (`<25 mg/kg`; batches `16.56–23.40 mg/kg`; lowering advised for prolonged use).
- **Interactions**: Clinical CYP trials are absent. Caution with **anticoagulants/antiplatelets** (rat PT signal), **thyroid/iodine drugs**, and **antidiabetics**.

### 5. Upgrade Criteria
Tier 2 requires independent, adequately powered multi-ethnic RCTs (`12–24 wk`, `≤263 mg/d`) with prespecified primary cardiometabolic/sleep endpoints, human *E. cava* PK data, and certified iodine/arsenic testing.

```json
{
  "id": "ecklonia_cava_polyphenol_extract",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Extrait de polyphénols d’Ecklonia cava",
  "name_en": "Ecklonia cava Polyphenol Extract",
  "subtitle_fr": "Phlorotanins d’algue brune à signaux cardiométaboliques préliminaires, très faible biodisponibilité orale et plafond EFSA de 263 mg/j.",
  "subtitle_en": "Brown-seaweed phlorotannins with preliminary cardiometabolic signals, very low oral bioavailability, and a 263 mg/day EFSA adult cap.",
  "verdict_fr": "Niveau 3 (preuves humaines limitées / préliminaires). Quelques petits essais randomisés (1 à 12 semaines) suggèrent des baisses modestes du LDL-C, du tour de taille et de la glycémie postprandiale, ainsi qu’une réduction des réveils nocturnes. Toutefois, aucune méta-analyse dédiée à Ecklonia cava ni aucun essai de phase 3 sur des critères cliniques durs n’existe ; plusieurs critères primaires restent négatifs (PSQI global, iAUC glycémique, insulinémie, sprint répété). La biodisponibilité orale intacte est très faible (<0,5 % chez le rat). Pertinent uniquement à titre exploratoire, en respectant le plafond EFSA (263 mg/j) et les précautions liées à l’iode et à l’arsenic.",
  "verdict_en": "Tier 3 (limited/preliminary human evidence). A handful of small RCTs (1–12 weeks) suggest modest reductions in LDL-C, waist circumference, and postprandial glucose, plus lower wake after sleep onset. However, no Ecklonia cava-specific meta-analysis or hard-endpoint Phase 3 trial exists, and several primary or secondary outcomes are null (total PSQI, glucose iAUC, insulin, repeated-sprint power). Intact oral bioavailability is very low (<0.5% in rats). Reasonable only as an exploratory adjunct within EFSA’s 263 mg/day adult cap, with careful iodine, arsenic, and medication oversight.",
  "profile_fr": "Algue brune comestible coréenne/japonaise riche en phlorotanins (polymères de phloroglucinol : dieckol, 8,8′-bieckol, PFF-A), des polyphénols marins absents des végétaux terrestres. L’extrait standardisé évalué par l’EFSA (SeaPolynol™) titre 90,0 ± 5,0 % de phlorotanins (Folin-Ciocalteu) et 6,6–9,9 % de dieckol. Les mécanismes étudiés incluent l’inhibition des α-glucosidase et α-amylase intestinales, la modulation du microbiote colique, l’atténuation du stress oxydatif (Nrf2) et de l’inflammation endothéliale, ainsi qu’une affinité préclinique pour le site benzodiazépine GABA-A. Ces propriétés sont essentiellement démontrées in vitro et chez l’animal ; leur portée clinique chez l’humain reste incertaine vu la très faible absorption systémique.",
  "profile_en": "Edible Korean/Japanese brown macroalga rich in phlorotannins (phloroglucinol oligomers/polymers such as dieckol, 8,8′-bieckol, and PFF-A) unique to brown seaweeds. The EFSA-reviewed standardized extract (SeaPolynol™) specifies 90.0 ± 5.0% phlorotannins (Folin-Ciocalteu) and 6.6–9.9% dieckol. Proposed mechanisms include intestinal α-glucosidase/α-amylase inhibition, colonic microbiota modulation, Nrf2 antioxidant activation, endothelial anti-inflammatory effects, and preclinical GABA-A modulation. Most mechanistic data remain in vitro or animal-based, and human systemic relevance is constrained by minimal intact oral absorption.",
  "dose_form_fr": "Extrait alcoolique standardisé en phlorotanins (type SeaPolynol™, ~90 % phlorotanins, 6,6–9,9 % dieckol). Limite réglementaire EFSA (Novel Food, 2017) fondée sur une NOAEL murine de 750 mg/kg/j et un facteur d’incertitude de 200 (soit 3,75 mg/kg/j) : max 263 mg/j chez l’adulte, 230 mg/j dès >14 ans et 163 mg/j (12–14 ans). Les essais humains ont testé 72–144 mg/j d’ECP (lipides/adiposité), 263 mg en aigu (sport), 500 mg/j avant le coucher (sommeil), 600 mg en aigu ou 1 500 mg/j d’AG-dieckol (glycémie). En l’absence d’UL NIH pour les phlorotanins, privilégier ≤263 mg/j d’extrait standardisé avec contrôle analytique d’iode et d’arsenic inorganique/total.",
  "dose_form_en": "Alcohol-extracted phlorotannin concentrate (e.g., SeaPolynol™, ~90% phlorotannins, 6.6–9.9% dieckol). EFSA’s 2017 Novel Food opinion derives 3.75 mg/kg bw/day (rat 90-day NOAEL 750 mg/kg/day, UF 200), capping safe daily intake at 263 mg/day for adults, 230 mg/day (>14 y), and 163 mg/day (12–14 y). Clinical trials tested 72–144 mg/day ECP (lipids/adiposity), 263 mg acute (cycling), 500 mg/day pre-bed (sleep), and 600 mg acute or 1,500 mg/day AG-dieckol (glycemia). No NIH UL exists for phlorotannins; stay at or below 263 mg/day of a third-party-tested extract reporting iodine and arsenic levels.",
  "safety_fr": "Tolérance globalement bonne dans les essais courts (jusqu’à 12 semaines), sans événement indésirable grave ni altération hépatique/rénale clinique rapportée. Aucune monographie LiverTox ni cas publié d’hépatotoxicité humaine (DILI) n’ont été identifiés. En toxicologie subchronique (rat, 90 j), la dose de 1 500 mg/kg/j a entraîné une baisse pondérale non significative (−11,7 % M / −8,7 % F), une glycémie abaissée (F) et un allongement réversible du temps de prothrombine (M), sans lésion histopathologique. Points de vigilance EFSA : teneur en iode (150–650 mg/kg ; risques thyroïdiens et cumul > UL adulte 600 µg/j) et arsenic total (<25 mg/kg, à réduire en usage prolongé). Prudence avec anticoagulants, médicaments iodés/thyroïdiens et antidiabétiques.",
  "safety_en": "Generally well tolerated in short trials (≤12 weeks) with no serious adverse events or clinically abnormal hepatic/renal labs. No LiverTox monograph or human DILI case reports were identified in PubMed. In the EFSA-reviewed 90-day rat study, 1,500 mg/kg/day caused reversible lower body weight (−11.7% M / −8.7% F), lower female glucose, and prolonged male prothrombin time without histopathology lesions. EFSA flags iodine (150–650 mg/kg; thyroid risk and cumulative risk above the 600 µg/day adult UL) and total arsenic (<25 mg/kg; lowering advised for prolonged use). Use caution with anticoagulants, iodine/thyroid drugs, and antidiabetics.",
  "human_evidence_fr": "Preuves limitées, hétérogènes et majoritairement coréennes (effectifs réduits, liens industriels fréquents). Shin 2012 (n=97 en surpoids, 12 sem, 72/144 mg/j) : baisse d’IMC, graisse corporelle, tour de taille, CT et LDL-C ; hausse HDL-C et baisse glycémie/PAS à 144 mg/j uniquement. Lee & Jeon 2015 (n=80 prédiabétiques, 12 sem, 1 500 mg/j AG-dieckol) : baisse glycémie postprandiale vs placebo, mais insuline et peptide C non significatifs vs placebo. Almutairi 2023 (n=20 prédiabétiques, 600 mg aigu) : glycémie plus basse à 90/120 min, mais iAUC et insuline NS. Um 2018 (n=20 analysés, 1 sem, 500 mg/j) : WASO réduit (−25,5 vs −1,7 min, p=0,045), mais PSQI total NS. Ali 2026 (n=12 cyclistes, 263 mg aigu) : aucun gain de puissance en sprint répété (p≥0,167).",
  "human_evidence_en": "Evidence is limited, heterogeneous, and largely single-country/Korean with small samples and frequent sponsor/inventor ties. Shin 2012 (n=97 overweight, 12 wk, 72/144 mg/d ECP) reduced BMI, body fat, waist, TC, and LDL-C; only 144 mg/d improved HDL-C, glucose, and SBP. Lee & Jeon 2015 (n=80 prediabetic, 12 wk, 1,500 mg/d AG-dieckol) lowered postprandial glucose vs placebo, but insulin and C-peptide were NS between groups. Almutairi 2023 (n=20 prediabetic, 600 mg acute) lowered 90/120-min glucose, with NS iAUC and insulin. Um 2018 (n=20 analyzed, 1 wk, 500 mg/d) cut PSG wake after sleep onset (−25.5 vs −1.7 min, p=0.045), total PSQI NS. Ali 2026 (n=12 cyclists, 263 mg acute) showed null repeated-sprint power (p≥0.167).",
  "pk_liver_fr": "Absorption systémique orale très faible : d’après les données chez le rat compilées par l’EFSA (2017) et Shin 2024, la biodisponibilité orale absolue est d’environ 0,06–0,23 % pour le dieckol et 0,069–0,5 % pour le 8,8′-bieckol, avec une détectabilité plasmatique limitée et une clairance rapide pour la PFF-A (84 000 mL/h/kg IV). En IV chez le rat, la demi-vie terminale atteint 9,42 h (8,8′-bieckol), 11,9 h (dieckol) et 0,731 h (PFF-A), pour une demi-vie effective brève (0,36–1,48 h). Aucune étude PK humaine dédiée à Ecklonia cava n’est disponible ; chez l’homme avec des phlorotanins d’Ascophyllum nodosum (Corona 2016), les pics urinaires/plasmatiques tardifs (6–24 h) indiquent une fermentation colique et une conjugaison intestinale/hépatique (glucuronidation, sulfatation) très variable. Données CYP humaines absentes.",
  "pk_liver_en": "Oral systemic exposure is very low: rat data reviewed by EFSA (2017) and Shin (2024) show absolute oral bioavailability of ~0.06–0.23% for dieckol and ~0.069–0.5% for 8,8′-bieckol, with limited oral detectability and rapid PFF-A clearance (84,000 mL/h/kg IV). Rat IV terminal t1/2 is 9.42 h (8,8′-bieckol), 11.9 h (dieckol), and 0.731 h (PFF-A), with brief effective t1/2 (0.36–1.48 h). No dedicated human PK trial exists for Ecklonia cava; in humans given Ascophyllum nodosum phlorotannins (Corona 2016), late plasma/urinary peaks (6–24 h) indicate colonic fermentation plus phase II glucuronidation and sulfation with high inter-individual variability. Clinical CYP interaction trials are lacking.",
  "pmids": [
    "32625298",
    "21717516",
    "25608849",
    "36789057",
    "29368365",
    "42943001",
    "39590780",
    "26879487"
  ],
  "refs": [
    {
      "label": "EFSA NDA Panel (2017) — Novel Food Safety Opinion",
      "url": "https://doi.org/10.2903/j.efsa.2017.5003"
    },
    {
      "label": "Shin et al. (2012) — 12-week RCT in Overweight Adults",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21717516/"
    },
    {
      "label": "Lee & Jeon (2015) — 12-week AG-Dieckol Prediabetes RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25608849/"
    },
    {
      "label": "Almutairi et al. (2023) — Acute Prediabetes RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36789057/"
    },
    {
      "label": "Um et al. (2018) — Sleep Polysomnography RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29368365/"
    },
    {
      "label": "Shin et al. (2024) — Phlorotannin PK & Bioavailability",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39590780/"
    }
  ]
}
```