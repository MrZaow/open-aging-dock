<!-- task_key=supplement_evidence_audit:black_soy_peptide | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Black Soy Peptide (`black_soy_peptide`)

**Verdict: TIER_3 — Preliminary Human Evidence (Cardiometabolic)**

## 1. Human Clinical Trials & Replication

Only **3 human RCTs** and **1 metabolomics analysis** evaluate black soy peptide (BSP), all published in **2010–2013** by one Korean group (Yonsei University; Kwak JH et al.) using an *Aspergillus oryzae*-hydrolyzed whole black soybean product supplied by **Nongshim Co., Ltd.** (Seoul; PMC3686146). No independent BSP RCTs, multi-center trials, BSP meta-analyses, or hard clinical endpoint trials (CVD events, mortality, aging biomarkers) exist on PubMed.

- **Blood Pressure (PMID 23924691, *Hypertens Res* 2013;36(12):1060-6):** RCT (`n=100`, untreated prehypertension/stage I hypertension), **4.5 g/day** BSP vs placebo, **8 wk**. Baseline-adjusted SBP fell `-9.69 ± 12.37` vs `-2.91 ± 13.29 mm Hg` (`P=0.015`); DBP fell vs control (`P<0.001`). Plasma MDA fell (`P=0.022`); SOD (`P=0.022`) and NO (`P<0.001`) rose. SBP change correlated with NO (`r=-0.343`, `P=0.001`).
- **Weight & Fat (PMID 22739624, *Food Funct* 2012;3(10):1019-24):** Double-blind RCT (`n=80` randomized; **`n=64` completers**, 35 test / 29 placebo; **20% dropout**), **12 wk** (gram dose omitted in abstract). Within-group weight (`p<0.001`), BMI (`p<0.001`), fat % (`p=0.002`), fat mass (`p=0.001`), leptin (`p=0.047`), and fasting insulin fell; net weight and fat-mass changes exceeded placebo.
- **Glycemia (PMID 21091245, *J Med Food* 2010;13(6):1307-12):** Double-blind **12-wk** RCT in prediabetes/newly diagnosed T2DM (`n` and dose omitted in abstract). For fasting glucose ≥110 mg/dL, fasting glucose showed a borderline trend (two-tailed `P=0.098`; one-tailed `P=0.049`). Two-hour postload glucose fell vs placebo (`-41.25 ± 13.67` vs `+12.42 ± 9.80 mg/dL`; `P=0.015`), **but HbA1c did not improve**.
- **Metabolomics (PMID 23862058 / PMC3686146, *J Obes* 2013):** UPLC-Q-TOF-MS in `n=34` adults post-12-wk BSP showed lower lysoPC C16:0 (VIP 12.02), BCAAs, and carnitines, with higher betaine and unsaturated lysoPCs.

**Indirect Soy Protein Context:** Meta-analyses of intact soy protein show modest effects: *Yonsei Med J* 2016 (PMID 26996569; 11 RCTs) noted small WMD drops in FPG, insulin, HOMA-IR, DBP, LDL-C, TC, and CRP; *Food Funct* 2017 (PMID 28675204; 12 RCTs, `n=1,551`) found SBP MD `-3.03 mm Hg` (`95% CI -5.03 to -1.02`), **only at ≥25 g/day soy protein or ≥100 mg/day isoflavones** (null <25 g/day), underscoring the need to replicate BSP's 4.5 g/day claim.

## 2. Oral Bioavailability & First-Pass Metabolism

No human PK study exists for BSP (no Cmax, Tmax, AUC, or intact oligopeptide recovery). PMC3686146 lists 11–24-residue LC-MS sequences in a low-MW hydrolysate (text prints `<10,000 kDa`, likely a typo for `<10 kDa`). Per Miner-Williams et al. (PMID 25623084, *Nutr Res Rev* 2014;27(2):308-29), only **di- and tripeptides** show meaningful **PepT1** uptake; **little unequivocal in vivo evidence** supports intact portal entry of larger oligopeptides at active levels. In Caco-2 cells, soy hexapeptide WGAPSL showed low paracellular permeability (`Papp` 1.2–4.4 × 10⁻⁸ cm/s; PMID 31387268). Extensive brush-border, enterocytic, and hepatic peptidase hydrolysis dominates first-pass fate without CYP450 involvement. Effects may stem from di/tripeptides, luminal gut actions, or unquantified residual black-soy co-components.

## 3. Regulatory Limits, LiverTox & Interactions

- **EFSA / NIH:** No UL or approved EFSA health claim exists for BSP (EFSA also rejected isolated soy isoflavone claims; PMID 28168353).
- **LiverTox:** No LiverTox monograph or verified DILI/hepatotoxicity case report exists for BSP or purified soy peptides; trial follow-up is short (8–12 wk).
- **Allergy & Interactions:** Soybean (*Glycine max*) is a major allergen; hydrolysis does not guarantee removal of all IgE epitopes (contraindicated in soy allergy). Possible additive lowering with antihypertensives (e.g., ACE inhibitors) and antidiabetics. Indirect whole-soy cautions apply for warfarin INR shifts (PMID 15508534) and estrogen-sensitive conditions if residual isoflavones persist (PMID 28168353).

## 4. Grading Rationale

Single-group/single-supplier trials (2010–2013), 13+ years without independent replication, 20% attrition in the weight RCT, borderline/one-tailed glycemic reporting with null HbA1c, no BSP meta-analysis, and unproven human oligopeptide bioavailability preclude `TIER_1`/`TIER_2`, while early RCT signals preclude `TIER_4`. Grade: **`TIER_3`**.

```json
{
  "id": "black_soy_peptide",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Peptide de soja noir",
  "name_en": "Black Soy Peptide",
  "subtitle_fr": "Hydrolysat enzymatique de soja noir : signaux précoces sur la tension artérielle, le poids et la glycémie post-charge, sans réplication indépendante depuis 2013.",
  "subtitle_en": "Enzymatic black soybean hydrolysate: early cardiometabolic signals on blood pressure, weight, and postload glucose, without independent replication since 2013.",
  "verdict_fr": "Preuve humaine préliminaire (TIER 3). Trois petits essais randomisés coréens (2010–2013) suggèrent des baisses de tension, de masse grasse et de glycémie post-charge, mais tous proviennent d'une seule équipe et d'un seul fournisseur, sans méta-analyse dédiée ni pharmacocinétique humaine.",
  "verdict_en": "Preliminary human evidence (TIER 3). Three small Korean RCTs (2010–2013) suggest reductions in blood pressure, fat mass, and postload glucose, but all come from a single research group and supplier, with no BSP-specific meta-analysis or human pharmacokinetic data.",
  "profile_fr": "Mélange de peptides de bas poids moléculaire obtenu par hydrolyse enzymatique de protéines entières de soja noir (Glycine max) à l'aide de protéases d'Aspergillus oryzae (fournisseur des essais cliniques : Nongshim Co., Ltd.). Positionné comme complément cardiométabolique ciblant la pression artérielle, le stress oxydatif, la composition corporelle et la régulation glycémique. Des mécanismes liés à l'inhibition de l'ECA, au monoxyde d'azote (NO) et à la réduction du stress oxydatif sont évoqués, mais la contribution respective des peptides courts, des effets intestinaux locaux et d'éventuels co-composés résiduels (isoflavones, anthocyanes non quantifiés) reste mal établie chez l'humain.",
  "profile_en": "Low-molecular-weight peptide mixture produced by enzymatic hydrolysis of whole black soybean (Glycine max) protein using Aspergillus oryzae proteases (clinical trial supplier: Nongshim Co., Ltd.). Marketed as a cardiometabolic supplement targeting blood pressure, oxidative stress, body composition, and glycemic regulation. Proposed mechanisms include ACE inhibition, nitric oxide (NO) modulation, and reduced oxidative stress, but the relative contributions of short peptides, local luminal gut actions, and potentially unquantified residual black-soy co-components (isoflavones, anthocyanins) remain unresolved in humans.",
  "dose_form_fr": "Forme étudiée : poudre/hydrolysat oral de soja noir (fourni par Nongshim dans les études coréennes). Seule dose explicitement précisée dans les résumés publiés : 4,5 g/jour pendant 8 semaines dans l'essai hypertension (PMID 23924691). Les essais poids (12 semaines, PMID 22739624) et prédiabète/DT2 (12 semaines, PMID 21091245) ne mentionnent pas la dose exacte en grammes dans leur résumé. Aucune dose optimale standardisée ni aucun profil de teneur en di-/tripeptides ou résidus d'isoflavones n'est validé réglementairement. En comparaison indirecte, les méta-analyses sur les protéines de soja entières exigent >=25 g/jour pour un effet tensionnel significatif (PMID 28675204).",
  "dose_form_en": "Studied form: oral black soy protein hydrolysate (supplied by Nongshim in the Korean trials). The only gram dose explicitly reported in published abstracts is 4.5 g/day for 8 weeks in the blood pressure RCT (PMID 23924691). The 12-week weight (PMID 22739624) and prediabetes/T2DM (PMID 21091245) abstracts do not state exact gram doses. No standardized optimal dose, di-/tripeptide potency spec, or residual isoflavone limit is validated by regulators. For indirect context, soy protein meta-analyses only show significant BP drops at >=25 g/day (PMID 28675204).",
  "safety_fr": "Aucune limite supérieure tolérable (UL) EFSA ou NIH n'est fixée pour le peptide de soja noir, et l'EFSA n'a approuvé aucune allégation de santé dédiée (ni pour les isoflavones isolées, PMID 28168353). Aucune monographie NIH LiverTox ni aucun cas documenté d'hépatotoxicité n'est associé à cet hydrolysat, mais le suivi des essais est court (8–12 semaines). Allergène majeur : issu du soja (Glycine max), contre-indiqué en cas d'allergie au soja (l'hydrolyse ne garantit pas l'absence d'épitopes IgE). Précautions d'interactions : addition possible avec antihypertenseurs (dont IEC) et antidiabétiques ; précautions générales soja en cas de warfarine (INR, PMID 15508534) ou de pathologie hormono-dépendante si des isoflavones résiduelles persistent.",
  "safety_en": "No EFSA or NIH Tolerable Upper Intake Level (UL) is established for black soy peptide, and no EFSA health claim is approved for BSP (EFSA also rejected isolated soy isoflavone claims, PMID 28168353). No dedicated NIH LiverTox monograph or documented DILI/hepatotoxicity case report exists for BSP, though trial monitoring lasts only 8–12 weeks. Major allergen risk: derived from soybean (Glycine max); contraindicated in soy allergy because hydrolysis does not guarantee removal of all IgE-binding epitopes. Interactions: potential additive effects with antihypertensives (e.g., ACE inhibitors) and antidiabetics; indirect whole-soy cautions apply for warfarin INR shifts (PMID 15508534) and estrogen-sensitive conditions if residual isoflavones persist.",
  "human_evidence_fr": "3 RCTs humains + 1 étude métabolomique (2010–2013), tous du même groupe coréen (Kwak JH et al., Yonsei), sans aucune réplication indépendante depuis 13 ans. Tension artérielle (PMID 23924691, n=100, 4,5 g/j, 8 sem.) : baisse ajustée de PAS -9,69 ± 12,37 vs -2,91 ± 13,29 mm Hg (P=0,015), baisse de PAD (P<0,001), MDA en baisse et SOD/NO en hausse. Poids (PMID 22739624, n=80 randomisés, 64 compléteurs, 20 % d'abandons, 12 sem.) : réduction significative du poids, de l'IMC, de la masse grasse, de la leptine et de l'insuline à jeun. Glycémie (PMID 21091245, prédiabète/DT2, 12 sem.) : tendance limite à jeun si >=110 mg/dL (P bilatéral=0,098), baisse de la glycémie 2 h post-charge (-41,25 vs +12,42 mg/dL, P=0,015), mais HbA1c inchangée. Métabolomique (PMID 23862058, n=34) : baisse de lysoPC C16:0 et des BCAA. Aucun critère clinique dur (événements CV, mortalité, longévité).",
  "human_evidence_en": "3 human RCTs plus 1 metabolomics follow-up (2010–2013), all from the same Korean group (Kwak JH et al., Yonsei), with zero independent replication over 13+ years. Blood pressure (PMID 23924691, n=100, 4.5 g/day, 8 wk): baseline-adjusted SBP -9.69 ± 12.37 vs -2.91 ± 13.29 mm Hg (P=0.015), DBP drop (P<0.001), lower MDA, higher SOD and NO. Weight (PMID 22739624, n=80 randomized, 64 completers, 20% dropout, 12 wk): significant reductions in weight, BMI, fat mass, leptin, and fasting insulin. Glycemia (PMID 21091245, prediabetes/T2DM, 12 wk): borderline fasting glucose trend when >=110 mg/dL (two-tailed P=0.098), lower 2-h postload glucose (-41.25 vs +12.42 mg/dL, P=0.015), but HbA1c was not improved. Metabolomics (PMID 23862058, n=34): lower lysoPC C16:0 and BCAAs. No hard endpoints (CVD events, mortality, or aging outcomes).",
  "pk_liver_fr": "Aucune étude pharmacocinétique humaine dédiée au peptide de soja noir (ni Cmax, Tmax, AUC plasmatique ni fraction d'oligopeptides intacts). Selon la revue critique sur l'absorption intestinale humaine (PMID 25623084), seuls les di- et tripeptides traversent significativement l'entérocyte via le transporteur PepT1, et il existe très peu de preuves in vivo que des oligopeptides alimentaires plus longs atteignent la veine porte intacts à des concentrations actives. La perméabilité Caco-2 d'un hexapeptide modèle du soja (WGAPSL) reste très faible (paracellulaire, Papp ~10^-8 cm/s). Le premier passage gastro-intestinal et hépatique est dominé par une hydrolyse peptidique intense (bordure en brosse, cytosol entérocytaire, peptidases hépatiques), sans métabolisme CYP450 majeur ni signal de toxicité hépatique intrinsèque.",
  "pk_liver_en": "No human pharmacokinetic study exists for black soy peptide (no Cmax, Tmax, plasma AUC, or intact oligopeptide recovery). Per a critical review of adult human gut absorption (PMID 25623084), only di- and tripeptides show substantial enterocyte uptake via PepT1, and there is little unequivocal in vivo evidence that larger dietary oligopeptides reach the hepatic portal system intact at physiologically active levels. In vitro Caco-2 permeability of a model soy hexapeptide (WGAPSL) is very low (paracellular, Papp ~10^-8 cm/s). First-pass disposition involves extensive brush-border, enterocytic, and hepatic peptidase hydrolysis, with no major CYP450 metabolism and no established intrinsic hepatotoxicity signal.",
  "pmids": [
    "23924691",
    "22739624",
    "21091245",
    "23862058",
    "25623084",
    "26996569",
    "28675204",
    "28168353"
  ],
  "refs": [
    {
      "label": "Kwak et al. (2013) — Hypertens Res RCT (BP & oxidative stress)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23924691/"
    },
    {
      "label": "Kwak et al. (2012) — Food Funct RCT (weight & fat mass)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22739624/"
    },
    {
      "label": "Kwak et al. (2010) — J Med Food RCT (prediabetes & T2DM)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21091245/"
    },
    {
      "label": "Kim et al. (2013) — J Obes Metabolomics (PMC3686146)",
      "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3686146/"
    },
    {
      "label": "Miner-Williams et al. (2014) — Nutr Res Rev (peptide absorption)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25623084/"
    },
    {
      "label": "Lehmann et al. (2017) — EFSA soy isoflavones safety context",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28168353/"
    }
  ]
}
```