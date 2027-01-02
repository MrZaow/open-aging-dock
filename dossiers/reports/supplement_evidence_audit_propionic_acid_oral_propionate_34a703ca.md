<!-- task_key=supplement_evidence_audit:propionic_acid_oral_propionate | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 — Preliminary, Context-Specific & Mixed

Oral **propionic acid / propionate salts** (C3 short-chain fatty acid, food additives E280–E282) show real immunomodulatory signals in two double-blind RCTs at **500 mg twice daily (1 g/day)**, yet remain **unproven for general aging/healthspan**. Key limitations: short duration (8–12 wk), surrogate endpoints without morbidity/mortality outcomes, extensive hepatic first-pass clearance, delivery-route mismatch vs colonic fermentation, and an acute insulin-resistance signal.

**Disambiguation:** Distinct from **indole-3-propionic acid** (tryptophan metabolite) and **imidazole propionate** (histidine metabolite linked to atherosclerosis and MACE).

## Human Clinical Evidence

- **Multiple Sclerosis — MADAI Phase 2b RCT (Moser et al., *Brain* 2026; PMID 42402345):** Single-centre, double-blind RCT in 101 adults with stable MS (2:1, PA 500 mg b.i.d. vs placebo × 90 d). Serum neurofilament light chain (sNfL) fell −17.9% within the PA arm (9.77 → 8.02 pg/mL; P=0.000025); adjusted between-group difference 0.91 pg/mL (95% CI 0.02–1.79; P=0.045), including anti-CD20 subgroups (n=27; P=0.0005). Motor fatigue trended better; no serious drug-related AEs.
- **Dyslipidemia — NCT03590496 RCT (Haghikia et al., *Eur Heart J* 2022; PMID 34597388):** Double-blind RCT (n=62, 1:1, calcium propionate 500 mg b.i.d. × 8 wk). LDL-C fell −15.9 mg/dL (−8.1%) vs −1.6 mg/dL (−0.5%, P=0.016), total cholesterol −19.6 mg/dL (P=0.014), non-HDL −18.9 mg/dL (P=0.002). In *Apoe*−/− mice, Treg/IL-10 expansion suppressed intestinal NPC1L1 cholesterol absorption.
- **MS Proof-of-Concept (Duscha et al., *Cell* 2020; PMID 32160527):** Two weeks of PA expanded functional Treg cells, lowered Th1/Th17 cells, and normalized Treg mitochondrial morphology. Post-hoc 3-yr data noted fewer relapses and less brain atrophy (open-label caveat).
- **Hemodialysis Pilot (Marzocco et al., *J Clin Med* 2018; PMID 30274359):** Non-randomized pilot (n=20, sodium propionate 2×500 mg/d × 12 wk): CRP −46%, IL-10 +71%, indoxyl sulfate −30%, p-cresyl sulfate −50%, HOMA −32%; reverted 4 wk post-withdrawal.
- **Contradictory Metabolic Evidence:**
  - *Tirosh et al., Sci Transl Med 2019 (PMID 31019023):* Double-blind crossover RCT (n=14 healthy adults, 1 g calcium propionate in mixed meal) spiked norepinephrine, glucagon, and FABP4, inducing acute insulin resistance and hyperinsulinemia; chronic mouse exposure caused weight gain.
  - *Venter et al., Am J Gastroenterol 1990 (PMID 2159696):* 7.5 g/d sodium propionate × 7 wk (n=10 vs 10): TC unchanged, triglycerides +16.7% (P<0.02), HDL +9.5%, lower glucose/insulin increments.
  - *Chambers et al., Diabetes Obes Metab 2018 (PMID 29134744):* Acute fasting sodium propionate (6,845 mg, n=18) raised resting energy expenditure (+0.045 kcal/min, P=0.036) and lipid oxidation (+0.012 g/min, P=0.048); glucose/insulin unchanged.
- **Colonic Ester vs Oral Salts (Chambers et al., *Gut* 2015; PMID 25500202):** 24-wk RCT (n=60 overweight adults, 10 g/d **inulin-propionate ester**) raised PYY/GLP-1, limited weight gain and liver fat, and preserved insulin sensitivity. Not interchangeable with upper-GI-absorbed salts.

## Pharmacokinetics & Hepatic First-Pass

Oral salts absorb mainly in the upper GI tract (bypassing colonic L-cells). In a human 13C colonic isotope study (Boets et al., *J Physiol* 2017; PMID 27510655, n=12), systemic availability of propionate was **~9%** (vs 36% acetate, 2% butyrate); ~6% entered glucose, <0.05% exited in urine, and most was exhaled as CO2. Autopsy gradients (Cummings et al., *Gut* 1987; PMID 3678950) confirm steep portal (375 ± 70 µmol/L) to hepatic (148 ± 42 µmol/L) and peripheral (79 ± 22 µmol/L) extraction. Catabolism uses mitochondrial biotin-dependent propionyl-CoA carboxylase (PCC) and B12-dependent methylmalonyl-CoA mutase.

## Regulatory Limits, Safety & Interactions

- **EFSA (2014, DOI 10.2903/j.efsa.2014.3779):** No numerical ADI for E280–E283; 90-day dog NOAEL 0.3% diet (reversible local esophageal hyperplasia). No concern at authorized additive levels.
- **FDA / NIH / LiverTox:** FDA GRAS (21 CFR 184.1081, cGMP); no NIH ODS UL; no LiverTox DILI signal.
- **Cautions & Interactions:** Contraindicated in propionic acidemia (PCC deficiency). Caution with **valproic acid** (carboxylase inhibition/hyperammonemia), antidiabetic drugs (postprandial glycemia), and sodium load (~239 mg Na+/g sodium propionate) in hypertension, heart failure, or CKD. No known CYP450 interactions.

## OpenAgingLab Takeaway

Whole fermentable fibers deliver colonic propionate safely with acetate/butyrate. Buffered oral propionate salts remain investigational adjuncts (dyslipidemia or MS under specialist supervision) pending multi-center Phase 3 trials with glycemic monitoring.

```json
{
  "id": "propionic_acid_oral_propionate",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Acide propionique (propionate oral)",
  "name_en": "Propionic Acid (Oral Propionate)",
  "subtitle_fr": "Acide gras à chaîne courte (E280–E282) aux signaux prometteurs sur le LDL et la SEP, mais limité par une forte clairance hépatique et un risque glycémique aigu.",
  "subtitle_en": "Short-chain fatty acid (E280–E282) with promising LDL and MS biomarker RCTs, tempered by extensive hepatic first-pass clearance and acute insulin-resistance signals.",
  "verdict_fr": "Preuves préliminaires et mitigées (Niveau 3) : deux essais randomisés en double aveugle (1 g/jour sur 8 à 12 semaines) montrent une baisse modeste du LDL-cholestérol et des neurofilaments (sNfL) dans la sclérose en plaques, mais aucun bénéfice démontré sur le vieillissement en population saine ni sur des critères cliniques durs. Un signal aigu de résistance à l'insuline postprandiale incite à la prudence hors indication ciblée.",
  "verdict_en": "Preliminary and mixed evidence (Tier 3): two double-blind RCTs (1 g/day for 8–12 weeks) show modest reductions in LDL-cholesterol and serum neurofilament light (sNfL) in multiple sclerosis, yet no validated healthy-aging or hard clinical endpoints exist. An acute postprandial insulin-resistance signal warrants caution outside targeted medical contexts.",
  "profile_fr": "L'acide propionique (C3, sels E281/E282) est un métabolite microbien issu de la fermentation colique des fibres, distinct de l'acide indole-3-propionique (tryptophane) et de l'imidazole propionate (histidine, pro-athérogène). Il module l'axe intestin-immunité en stimulant les lymphocytes T régulateurs (Treg) et l'IL-10 tout en freinant Th1/Th17 et le transporteur intestinal du cholestérol NPC1L1. En vieillissement général, il reste bien moins validé que les fibres fermentescibles prébiotiques.",
  "profile_en": "Propionic acid (C3 SCFA; salts E281/E282) is a gut-microbial fiber fermentation metabolite, chemically distinct from indole-3-propionic acid (tryptophan-derived) and imidazole propionate (histidine-derived, pro-atherogenic). It modulates gut immunity by expanding regulatory T cells (Treg) and IL-10 while suppressing Th1/Th17 cells and intestinal cholesterol transporter NPC1L1. For general longevity, it remains far less validated than whole fermentable dietary fibers.",
  "dose_form_fr": "Posologie étudiée dans les essais positifs : 500 mg deux fois par jour (1 000 mg/jour) en gélules de sels tamponnés (propionate de calcium dans NCT03590496 ou propionate de sodium, qui apporte ~239 mg de sodium/g). Éviter l'acide libre pur irritant pour la muqueuse œsophagienne et gastrique. Les sels oraux à libération haute diffèrent fortement de l'ester inuline-propionate (10 g/jour) conçu pour une libération colique ciblée.",
  "dose_form_en": "Dose used in positive RCTs: 500 mg twice daily (1,000 mg/day) as buffered salt capsules (calcium propionate in NCT03590496 or sodium propionate, delivering ~239 mg sodium/g). Avoid unbuffered free propionic acid due to mucosal irritation risk. Immediate-release oral salts differ fundamentally from inulin-propionate ester (10 g/day), which targets colonic delivery and incretin signaling.",
  "safety_fr": "L'EFSA (2014) n'a pas fixé de DJA numérique pour E280–E283 (NOAEL 0,3 % du régime chez le chien à 90 jours, hyperplasie œsophagienne locale réversible) ; statut FDA GRAS (21 CFR 184.1081). Aucune limite supérieure NIH ODS ni hépatotoxicité LiverTox recensée. Vigilance : hausse postprandiale aiguë du glucagon, de la FABP4 et de la noradrénaline avec insulinorésistance (1 g de propionate de calcium). Contre-indiqué en acidémie propionique ; prudence avec l'acide valproïque, l'insuffisance rénale ou l'hypertension (sel de sodium).",
  "safety_en": "EFSA (2014) assigned no numerical ADI for E280–E283 (90-day dog NOAEL 0.3% diet for reversible local esophageal hyperplasia); FDA GRAS (21 CFR 184.1081). No NIH ODS upper limit and no LiverTox DILI signal. Key caveat: acute meal-time calcium propionate (1 g) raised glucagon, FABP4, and norepinephrine, impairing insulin action. Contraindicated in propionic acidemia; caution with valproic acid (inhibits biotin-dependent carboxylases) and sodium load in hypertension or CKD.",
  "human_evidence_fr": "Essai MADAI phase 2b (Brain 2026, n=101 SEP stables, 500 mg ×2/j ×90 j) : sNfL −17,9 % (diff. ajustée 0,91 pg/mL, P=0,045), sans effet indésirable grave lié. Essai NCT03590496 (Eur Heart J 2022, n=62, propionate de calcium 500 mg ×2/j ×8 sem) : LDL −8,1 % vs −0,5 % (P=0,016) et non-HDL −9,1 % (P=0,002). À l'inverse, Tirosh 2019 (n=14) observe une insulinorésistance aiguë après repas contenant 1 g de propionate de calcium, et Venter 1990 (7,5 g/j ×7 sem) une hausse des triglycérides (+16,7 %). L'ester inuline-propionate (10 g/j, n=60, 24 sem) réduit le gain pondéral et la stéatose hépatique.",
  "human_evidence_en": "MADAI Phase 2b RCT (Brain 2026, n=101 stable MS, 500 mg b.i.d. ×90 d): sNfL −17.9% (adjusted diff 0.91 pg/mL, P=0.045), no serious drug-related AEs. NCT03590496 RCT (Eur Heart J 2022, n=62, calcium propionate 500 mg b.i.d. ×8 wk): LDL −8.1% vs −0.5% (P=0.016), non-HDL −9.1% (P=0.002). Conversely, Tirosh 2019 (n=14) found acute insulin resistance after 1 g calcium propionate with a meal, and Venter 1990 (7.5 g/d ×7 wk) reported triglycerides +16.7%. Colonic inulin-propionate ester (10 g/d, n=60, 24 wk) attenuated weight gain and liver fat.",
  "pk_liver_fr": "Absorption rapide dans le tube digestif supérieur pour les sels oraux (court-circuitant les cellules L coliques), suivie d'un fort effet de premier passage hépatique via la veine porte. Chez l'homme (isotopes 13C coliques, n=12), la biodisponibilité systémique du propionate n'est que de ~9 % (vs 36 % acétate, 2 % butyrate), ~6 % étant incorporé au glucose et <0,05 % excrété dans l'urine (élimination surtout en CO2). Le foie capte massivement le propionate portal et le métabolise via la propionyl-CoA carboxylase (biotine) puis la méthylmalonyl-CoA mutase (vitamine B12).",
  "pk_liver_en": "Oral salts are rapidly absorbed in the upper GI tract (bypassing colonic L-cells), followed by extensive portal hepatic extraction. In a human 13C colonic isotope study (n=12), systemic availability of propionate was only ~9% (vs 36% acetate, 2% butyrate), with ~6% converted to glucose and <0.05% excreted renally (predominant oxidation to CO2). Autopsy gradients confirm steep portal-to-hepatic clearance. Hepatocytes metabolize propionate via biotin-dependent propionyl-CoA carboxylase and B12-dependent methylmalonyl-CoA mutase.",
  "pmids": [
    "42402345",
    "34597388",
    "32160527",
    "31019023",
    "25500202",
    "29134744",
    "27510655",
    "3678950"
  ],
  "refs": [
    {
      "label": "Moser et al., Brain 2026 (MADAI Phase 2b RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42402345/"
    },
    {
      "label": "Haghikia et al., Eur Heart J 2022 (NCT03590496 RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34597388/"
    },
    {
      "label": "Tirosh et al., Sci Transl Med 2019 (Insulin resistance)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31019023/"
    },
    {
      "label": "Chambers et al., Gut 2015 (Colonic IPE RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25500202/"
    },
    {
      "label": "Boets et al., J Physiol 2017 (13C PK study)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27510655/"
    },
    {
      "label": "EFSA ANS Panel 2014 (E280–E283 Re-evaluation)",
      "url": "https://doi.org/10.2903/j.efsa.2014.3779"
    }
  ]
}
```