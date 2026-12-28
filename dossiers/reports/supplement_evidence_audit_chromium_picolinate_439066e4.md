<!-- task_key=supplement_evidence_audit:chromium_picolinate | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Chromium Picolinate (`chromium_picolinate`)

**Verdict: `TIER_2` (Moderate / Subgroup-Specific Human Evidence)** — Category: `cardio`

## 1. Executive Summary
Chromium picolinate (CrPic) is a trivalent chromium [Cr(III)] chelate marketed for glycemia, weight loss, and metabolic aging. Human RCTs and meta-analyses show **modest, subgroup-specific benefits** in insulin-resistant populations (T2DM, metabolic syndrome, PCOS), but **weak or null effects on body weight, body composition, and longevity**. **EFSA (2014)** found insufficient evidence to confirm essentiality or set Dietary Reference Values; **NIH ODS** retains 2001 Adequate Intakes (20–35 µg/day adults) while noting debate over essentiality. No human trial shows lifespan extension or hard cardiovascular endpoints.

## 2. Human Clinical Evidence vs. Hype
- **T2DM glycemic control (positive, heterogeneous):**
  - *J Clin Pharm Ther* 2014 (PMID `24635480`, 25 RCTs): HbA1c MD −0.55% (95% CI −0.88 to −0.22%, p=0.001), FPG −1.15 mmol/L (p=0.001); glucose/TG gains mainly with CrPic (>200 µg/day Cr), no excess adverse events vs. placebo.
  - *Pharmacol Res* 2020 (PMID `32730903`, 28 RCTs): FPG −19.00 mg/dL (I²=99.8%), insulin −12.35 pmol/L, HbA1c −0.71% (p=0.004), HOMA-IR −1.53 (I²=89.9%). Extreme heterogeneity tempers certainty.
  - *Biol Trace Elem Res* 2022 (PMID `33783683`, 10 RCTs, n=509): only HbA1c significant; FPG and lipids null.
- **Metabolic syndrome & PCOS:**
  - *Biol Trace Elem Res* 2026 (PMID `41840296`, 12-wk RCT, 40 completers, 400 µg/day CrPic): HbA1c −0.68% unadjusted (−0.07±0.02% adjusted, p=0.001) and SBP −8.84±3.57 mmHg adjusted (p=0.019); no rise in 8-OHdG DNA damage or TNF-α.
  - *Endocrinol Diabetes Nutr* 2025 (PMID `41067797`, 10 RCTs, n=683 PCOS): lower insulin, lipids, hs-CRP, MDA, higher ovulation; 200 µg CrPic matched metformin in limited data. A 2026 mineral meta-analysis (*BMC Endocr Disord*, PMID `41580698`, 11 RCTs, n=618) lowered HOMA-IR (SMD −0.75), though CrPic was not isolated.
- **Weight & body composition (weak / null):**
  - *Cochrane Database Syst Rev* 2013 (PMID `24293292`, 9 RCTs, n=622, 200–1000 µg/d): MD −1.1 kg (95% CI −1.7 to −0.4; low GRADE), debatable clinical relevance, no dose gradient.
  - *J Trace Elem Med Biol* 2024 (PMID `37952433`, 14 T2DM RCTs): null overall on fat mass (−0.43%), BMI (+0.09), WC (−0.47 cm), and weight (−0.26 kg); subgroup signal only for age ≥55 y and CrPic.
- **Confounded blends:** 2026 trials combining CrPic with berberine/white mulberry (PMID `42738972`) or Mediterranean diet/citrus flavonoids (PMID `43142221`) cannot isolate CrPic.

## 3. Bioavailability & First-Pass Metabolism
Oral absorption is very low: **2.80±1.14% (SD)** in humans via PK modeling (*Drug Metab Dispos* 1994, PMID `7956725`), matching NIH ODS (~1.2% CrPic vs. ~0.4% CrCl₃). Vitamin C and aspirin boost uptake; antacids and oxalates reduce it. Cr(III) bypasses classical hepatic CYP, glucuronidation, and sulfation: after mucosal dissociation from picolinate, it binds plasma transferrin, distributes to liver, spleen, soft tissue, and bone, and excretes mainly unchanged in urine. The chromodulin (LMWCr) mechanism remains debated.

## 4. Safety, Limits, Genotoxicity & Interactions
- **Limits:** **EFSA ANS (2010)** finds CrPic safe up to **250 µg/day total supplemental Cr** (WHO 1996 aligned). **NIH/FNB** set **no UL** but advises caution in renal/liver disease.
- **Toxicity & genotoxicity:** Standard doses show no excess RCT adverse events (PMID `24635480`). Mega-dosing (**1200–2400 µg/day, 4–5 mo**) caused **hepatotoxicity (ALT/AST 15–20×, bilirubin 3×), acute renal failure, hemolysis, and thrombocytopenia** (PMID `9562138`). Chronic renal failure (PMID `9054292`), acute tubular necrosis with a stimulant blend (PMID `16492795`), and rare delayed cutaneous hypersensitivity (PMID `42437383`) are reported. EFSA (2010) concluded Cr(III) is **not genotoxic *in vivo*** despite high-dose *in vitro* DNA signals (matching null 8-OHdG in PMID `41840296`). Verify absence of toxic Cr(VI) and elemental Cr labeling (~12.4% of CrPic mass).
- **Interactions:** Decreases **levothyroxine** 6-h AUC (PMID `17725434`; separate by several hours). Additive hypoglycemia risk with **insulin/antidiabetics** (NIH ODS).

## 5. Positioning
Extreme heterogeneity, weak weight-loss data, and poor absorption preclude `TIER_1`. As a targeted metabolic adjunct (≤250 µg/day elemental Cr) with interaction monitoring, CrPic merits **`TIER_2`**.

```json
{
  "id": "chromium_picolinate",
  "tier": 2,
  "category": "cardio",
  "name_fr": "Picolinate de chrome",
  "name_en": "Chromium Picolinate",
  "subtitle_fr": "Chélate de chrome trivalent — effets glycémiques modestes et ciblés, perte de poids non démontrée",
  "subtitle_en": "Trivalent chromium chelate — modest, subgroup-specific glycemic effects; weak weight-loss data",
  "verdict_fr": "Preuves modérées et ciblées (Tier 2). Les méta-analyses d'essais randomisés montrent une baisse modeste de l'HbA1c (−0,55 % à −0,71 %) dans le diabète de type 2 et une amélioration de l'insulinorésistance dans le SOPK, mais avec une très forte hétérogénéité (I² jusqu'à 99,8 %). En revanche, la perte de poids est négligeable (Cochrane −1,1 kg, qualité GRADE faible) et aucun bénéfice de longévité humaine n'est établi. À ≤250 µg/j de chrome élémentaire (seuil EFSA), la tolérance est rassurante ; des atteintes rénales et hépatiques surviennent à très hautes doses (1200–2400 µg/j).",
  "verdict_en": "Moderate, subgroup-specific evidence (Tier 2). RCT meta-analyses report modest HbA1c reductions (−0.55% to −0.71%) in type 2 diabetes and improved insulin resistance in PCOS, tempered by extreme heterogeneity (I² up to 99.8%). Weight-loss claims lack reliable support (Cochrane −1.1 kg, low-quality GRADE evidence), and no human longevity or hard cardiovascular outcomes exist. Safety is well supported at ≤250 µg/day elemental Cr (EFSA benchmark), whereas severe renal and hepatic injury has been reported at mega-doses (1200–2400 µg/day).",
  "profile_fr": "Complexe de chrome trivalent [Cr(III)] chélaté à trois molécules d'acide picolinique (métabolite du tryptophane) pour faciliter le passage membranaire intestinal. Historiquement proposé comme potentialisateur de la signalisation insulinique via la chromoduline intracellulaire (LMWCr), mécanisme encore débattu. Fait notable : l'EFSA (2014) a jugé les preuves insuffisantes pour confirmer le caractère essentiel du chrome chez l'humain ou fixer des valeurs nutritionnelles de référence. Le NIH ODS maintient les apports adéquats de 2001 (20–35 µg/j chez l'adulte) tout en soulignant ce débat scientifique.",
  "profile_en": "Chelate of trivalent chromium [Cr(III)] bound to three picolinic acid ligands (a tryptophan metabolite) designed to enhance intestinal membrane uptake. Historically hypothesized to amplify insulin receptor signaling via intracellular chromodulin (LMWCr), though the exact mechanism remains debated. Notably, EFSA (2014) concluded there is insufficient evidence to establish chromium essentiality in humans or set Dietary Reference Values. NIH ODS retains 2001 Adequate Intakes (20–35 µg/day in adults) while acknowledging ongoing debate over strict essentiality.",
  "dose_form_fr": "Forme OTC la plus étudiée : picolinate de chrome (CrPic). Les essais positifs utilisent typiquement 200–400 µg/j de chrome élémentaire ; l'EFSA fixe un plafond de sécurité à 250 µg/j de chrome total supplémentaire (aligné OMS 1996). Vérifier l'étiquetage pour distinguer le sel CrPic du chrome élémentaire (~12,4 % de la masse du complexe). Espacer la prise de plusieurs heures avec la lévothyroxine. Antiacides et oxalates freinent l'absorption ; la vitamine C l'augmente. Éviter les mélanges amaigrissants multi-ingrédients.",
  "dose_form_en": "Most studied OTC form: chromium picolinate (CrPic). Positive trials typically test 200–400 µg/day elemental Cr, while EFSA's safety benchmark caps total supplemental chromium at 250 µg/day (aligned with WHO 1996). Read labels carefully to distinguish CrPic compound weight from actual elemental Cr (~12.4% by weight). Separate dosing from levothyroxine by several hours. Antacids and oxalates reduce uptake, whereas vitamin C enhances it. Avoid poorly characterized multi-ingredient weight-loss blends.",
  "safety_fr": "Aucun UL officiel fixé par le NIH/FNB, mais l'EFSA (2010) juge le CrPic sûr jusqu'à 250 µg/j de chrome supplémentaire. Aux doses usuelles, les méta-analyses ne montrent pas d'excès d'effets indésirables face au placebo. À très hautes doses chroniques (1200–2400 µg/j, 4–5 mois), un cas documente cytolyse hépatique (transaminases 15–20×, bilirubine 3×), insuffisance rénale aiguë, hémolyse et thrombopénie (PMID 9562138). Rares hypersensibilités cutanées retardées. Malgré des signaux in vitro sur l'ADN, l'EFSA exclut une génotoxicité in vivo (8-OHdG stable en 2026). Interactions : lévothyroxine (baisse d'absorption) et antidiabétiques/insuline (hypoglycémie). Prudence rénale/hépatique ; vérifier l'absence de Cr(VI).",
  "safety_en": "NIH/FNB sets no formal UL, while EFSA (2010) considers CrPic safe up to 250 µg/day total supplemental Cr. At standard doses, RCT meta-analyses find no excess adverse events vs. placebo. Chronic mega-dosing (1200–2400 µg/day, 4–5 mo) caused severe hepatotoxicity (transaminases 15–20×, bilirubin 3×), acute renal failure, hemolysis, and thrombocytopenia (PMID 9562138), alongside separate renal injury reports and rare delayed cutaneous hypersensitivity. Despite mixed in vitro DNA signals, EFSA excludes in vivo genotoxicity (unchanged 8-OHdG in a 2026 RCT). Key interactions: levothyroxine (lower absorption) and insulin/antidiabetics (hypoglycemia). Caution in renal/liver disease; verify absence of toxic Cr(VI).",
  "human_evidence_fr": "Dans le diabète de type 2, les méta-analyses rapportent une baisse modeste de l'HbA1c : −0,55 % et glycémie à jeun −1,15 mmol/L (25 ECR, 2014, PMID 24635480) ; −0,71 % d'HbA1c et HOMA-IR −1,53 mais hétérogénéité extrême I²=89,9–99,8 % (28 ECR, 2020, PMID 32730903) ; seule l'HbA1c reste significative en 2022 (10 ECR, n=509, PMID 33783683). En 2026, un ECR double aveugle dans le syndrome métabolique (n=40 analysés, 400 µg/j CrPic, 12 sem.) réduit HbA1c ajustée (−0,07 %) et PAS (−8,84 mmHg) sans dommage ADN (PMID 41840296). Dans le SOPK (10 ECR, n=683, 2025, PMID 41067797), baisse de l'insuline et lipides. À l'inverse, Cochrane 2013 (n=622) juge la perte de poids (−1,1 kg) faible (GRADE faible), et la méta-analyse 2024 (14 ECR) est nulle sur la composition corporelle DT2.",
  "human_evidence_en": "In type 2 diabetes, meta-analyses show modest HbA1c lowering: −0.55% and FPG −1.15 mmol/L (25 RCTs, 2014, PMID 24635480); −0.71% HbA1c and HOMA-IR −1.53 with extreme heterogeneity I²=89.9–99.8% (28 RCTs, 2020, PMID 32730903); and HbA1c-only significance with null FPG and lipids (10 RCTs, n=509, 2022, PMID 33783683). A 2026 double-blind MetS RCT (40 completers, 400 µg/day CrPic, 12 wk) lowered adjusted HbA1c (−0.07%) and SBP (−8.84 mmHg) without DNA damage (PMID 41840296). A 2025 PCOS meta-analysis (10 RCTs, n=683, PMID 41067797) improved insulin, lipids, and ovulation. Conversely, Cochrane 2013 (n=622) found questionable weight loss (−1.1 kg, low GRADE), and a 2024 meta-analysis (14 RCTs) was null on T2DM body composition.",
  "pk_liver_fr": "Biodisponibilité orale très faible : la pharmacocinétique humaine estime l'absorption du CrPic à 2,80 ± 1,14 % (Drug Metab Dispos 1994, PMID 7956725), cohérente avec le NIH ODS (~1,2 % pour CrPic contre ~0,4 % pour le chlorure). Vitamine C et aspirine augmentent l'absorption ; antiacides et oxalates la freinent. Le chrome trivalent Cr(III) échappe au métabolisme hépatique de premier passage classique (ni CYP, ni glucuroconjugaison, ni sulfatation) : après dissociation muqueuse du ligand picolinate, il se lie à la transferrine plasmatique, distribue vers le foie, la rate, les tissus mous et l'os, puis s'élimine surtout inchangé dans les urines. Pas d'hépatotoxicité aux doses nutritionnelles ; l'excès massif induit un stress oxydatif hépatique.",
  "pk_liver_en": "Oral bioavailability is very low: human pharmacokinetic modeling with sequential urinary sampling estimates gastrointestinal absorption from CrPic at 2.80 ± 1.14% (Drug Metab Dispos 1994, PMID 7956725), consistent with NIH ODS (~1.2% for CrPic vs. ~0.4% for chromium chloride). Vitamin C and aspirin increase uptake, whereas antacids and oxalates inhibit it. Trivalent Cr(III) bypasses classical hepatic CYP, glucuronidation, and sulfation first-pass metabolism: after mucosal dissociation from picolinate, it binds plasma transferrin, distributes to liver, spleen, soft tissue, and bone, and is excreted predominantly unchanged in urine. Clinical hepatotoxicity is absent at nutritional doses, though massive excess triggers oxidative liver injury.",
  "pmids": [
    "24635480",
    "32730903",
    "33783683",
    "24293292",
    "37952433",
    "41840296",
    "41067797",
    "9562138"
  ],
  "refs": [
    {
      "label": "NIH ODS — Chromium Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/Chromium-HealthProfessional/"
    },
    {
      "label": "EFSA ANS Panel (2010) — Safety of Chromium Picolinate (250 µg/day)",
      "url": "https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2010.1883"
    },
    {
      "label": "EFSA NDA Panel (2014) — Dietary Reference Values for Chromium",
      "url": "https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2014.3845"
    },
    {
      "label": "J Clin Pharm Ther (2014) — Chromium in Diabetes Meta-Analysis (PMID 24635480)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24635480/"
    },
    {
      "label": "Pharmacol Res (2020) — Glycemic Control in T2DM Meta-Analysis (PMID 32730903)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32730903/"
    },
    {
      "label": "Cochrane Database Syst Rev (2013) — CrP for Overweight/Obesity (PMID 24293292)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24293292/"
    }
  ]
}
```