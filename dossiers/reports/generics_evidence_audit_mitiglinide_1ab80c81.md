<!-- task_key=generics_evidence_audit:mitiglinide | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Mitiglinide — Translational Evidence Audit (Rx, Doctor-Discussion Summary Only)

**Verdict: TIER_3** (Limited longevity evidence; short-term T2DM glycemic surrogate efficacy only; non-FDA/EMA approved).

> **Scope notice:** Strictly a literature synthesis to inform physician-patient discussion. Mitiglinide is a prescription-only (`rx: true`) insulin secretagogue; nothing here constitutes personal dosing or self-medication advice.

### 1. Pharmacology & Regulatory Status
Mitiglinide (KAD-1229, S-21403; benzylsuccinic acid derivative, marketed in Japan as *Glufast* with generics, and in South Korea) is a rapid-, short-acting non-sulfonylurea meglitinide for postprandial hyperglycemia in type 2 diabetes mellitus (T2DM). It is **not approved by the FDA or EMA** (PMID 23992284). It closes pancreatic beta-cell KATP channels to restore early-phase insulin secretion. A systematic review of IC50 vs. steady-state concentrations found therapeutic selectivity for pancreatic **SUR1** over myocardial SUR2A and vascular SUR2B (PMID 21923736), potentially sparing ischemic preconditioning compared with non-selective sulfonylureas (glimepiride, glibenclamide).

### 2. Landmark Human RCTs & Surrogate Endpoints
- **Vs. nateglinide:** In a 20-week double-blind multicenter RCT (n=291 Chinese T2DM patients), observed mitiglinide regimens (10 mg tid, optionally titrated to 20 mg tid at week 12) were non-inferior to nateglinide 120 mg tid on HbA1c (-0.77 ± 1.06% vs. -0.71 ± 1.12%; difference 0.06%, 95% CI -0.31 to 0.19; AEs 54.5% vs. 57.9%) (PMID 19589264). In newly diagnosed T2DM (16-week double-blind RCT, n=225), observed mitiglinide 5–20 mg/meal achieved -1.11% vs. -0.76% with nateglinide 60–120 mg/meal (p=0.06; hypoglycemia 0% vs. 2.8%) (PMID 21895920).
- **Add-on to basal insulin:** In a 20-week multicenter non-inferiority RCT (n=156, HbA1c >7.0%), mitiglinide 10 mg tid + insulin glargine was non-inferior to voglibose 0.2 mg tid + glargine (HbA1c -0.9% vs. -0.7%; comparable AEs and hypoglycemia) (PMID 26411328).
- **Glycemic variability & endothelial function (confounded FDC):** Recent CGM crossover RCTs mostly test fixed-dose **mitiglinide 10 mg / voglibose 0.2 mg**, obscuring mitiglinide's isolated effect. Over 5 days/period vs. glimepiride 2 mg/day (n=30), MAGE dropped sharply (47.6 ± 18.5 vs. 100.6 ± 32.2 mg/dL) with less time <70 mg/dL, yet **vascular endothelial function was null** (RHI 1.670 ± 0.369 vs. 1.716 ± 0.492) (PMID 38149694). Added to vildagliptin 100 mg (n=20, 3 days/period), MAGE (3.47 vs. 5.28 mmol/L; p<0.001) and hypoglycemia (<3.8 mmol/L: 0 vs. 0.35) favored mitiglinide/voglibose over glimepiride 1 mg (PMID 29493100). A small crossover RCT (n=12) also favored it over repaglinide for MAGE/SD/CV (PMID 31538887).
- **Oxidative stress & longevity:** In a 16-week study (n=24, observed 10–20 mg tid), HbA1c fell (7.4% to 6.8%, p<0.0001) and variability improved (SD -17%, M-value -50%, MODD -48%), **with no significant changes in oxidative stress markers** (oxLDL, pentosidine, urinary 8-iso-PGF2alpha, 8-OHdG) (PMID 23797928). **Zero prospective RCTs evaluate lifespan, healthspan, all-cause mortality, or MACE** (PMID 22748110).

### 3. Pharmacokinetics, Metabolism & Special Populations
In healthy volunteers (10 mg single oral dose), terminal t1/2 is **1.69 ± 0.16 h** and CL/F is **7.80 ± 1.84 L/h**; glucose decline starts ~0.2 h with nadir ~0.5 h (PMID 28676080). Food lowers Cmax by 60.4–65.2% and delays Tmax (e.g., 0.29 ± 0.19 h fasted vs. 1.97 ± 0.81 h fed at 10 mg) without altering absorption extent or t1/2 (PMID 21517925). Hepatic clearance involves carboxyl-glucuronidation via **UGT1A3 and UGT2B7** (PMID 17359941) alongside CYP2C9 oxidation. In a 24-week hemodialysis study (observed lower starting regimens 7.5–15 mg/day, titrated to 30 mg/day), HbA1c and glycated albumin fell without serious hypoglycemia, though silent hypoglycemia remains a risk (PMID 20467165).

### 4. Safety, Contraindications, Monitoring & Off-Label Status
PMDA-aligned contraindications (Japan): severe ketosis, diabetic coma/pre-coma, type 1 diabetes, pregnancy/possible pregnancy, and hypersensitivity; caution and dose reduction apply in severe hepatic or renal impairment. Drug-drug caution includes concomitant glucose-lowering agents (e.g., hypoglycemia reported with vadadustat + sitagliptin + mitiglinide in CKD, PMID 38072987) and CYP2C9/UGT pathways. Clinical monitoring: HbA1c, fasting/postprandial glucose (or CGM, glycated albumin, 1,5-AG), eGFR/creatinine, AST/ALT, lipids, and electrolytes (e.g., K+) as clinically indicated. Because it stimulates insulin secretion rather than targeting insulin sensitivity or aging pathways, and lacks FDA/EMA approval or hard outcome RCTs, **TIER_3** reflects limited longevity utility.

```json
{
  "id": "mitiglinide",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Mitiglinide",
  "name_en": "Mitiglinide",
  "subtitle_fr": "Glinide rapide sélectif SUR1 — synthèse de discussion médicale (Rx, hors AMM FDA/EMA)",
  "subtitle_en": "Rapid-acting SUR1-selective glinide — doctor-discussion summary only (Rx, non-FDA/EMA)",
  "verdict_fr": "Niveau 3 — Preuves de longévité faibles (surrogats glycémiques DT2 uniquement)",
  "verdict_en": "Tier 3 — Limited longevity evidence (T2DM glycemic surrogates only)",
  "profile_fr": "Le mitiglinide (dérivé de l'acide benzylsuccinique, ex. Glufast, génériques disponibles au Japon) est un sécrétagogue d'insuline non sulfonyluré à action rapide et courte, bloquant les canaux KATP des cellules bêta pancréatiques (sélectivité SUR1 face à SUR2A/2B cardiaques aux concentrations thérapeutiques). Approuvé dans certains pays asiatiques (Japon, Corée du Sud) pour l'hyperglycémie postprandiale du diabète de type 2 (DT2), il n'est autorisé ni par la FDA ni par l'EMA. Ce résumé est strictement destiné à préparer une discussion médicale : en longévité sans diabète, stimuler la sécrétion d'insuline reste conceptuellement limité et aucun essai clinique n'a évalué le vieillissement, la mortalité ou les événements cardiovasculaires durs.",
  "profile_en": "Mitiglinide (a benzylsuccinic acid derivative, e.g., Glufast, with generics marketed in Japan) is a rapid- and short-acting non-sulfonylurea insulin secretagogue that closes pancreatic beta-cell KATP channels (SUR1-selective over cardiac SUR2A/2B at therapeutic concentrations). Approved in parts of Asia (Japan, South Korea) for type 2 diabetes (T2DM) postprandial hyperglycemia, it holds neither FDA nor EMA approval. This entry is strictly a doctor-discussion summary, not personal prescribing guidance: for non-diabetic longevity, triggering early-phase insulin secretion lacks geroprotective rationale and zero trials have assessed aging, mortality, or hard cardiovascular outcomes.",
  "dose_form_fr": "Résumé des schémas étudiés dans les essais (AUCUN conseil posologique individuel ; décision exclusivement médicale). Comprimés oraux de mitiglinide seul ou en association fixe mitiglinide/voglibose (non commercialisés aux États-Unis/UE). Dans les RCT DT2, les protocoles observés utilisaient 5 à 20 mg trois fois par jour avant les repas (ex. 10 mg tid, titrés à 20 mg tid dans l'essai face au natéglinide PMID 19589264, ou 10 mg/0,2 mg de voglibose tid en croisé PMID 38149694). En hémodialyse chronique, des doses réduites initiales (7,5 mg/jour si >= 70 ans ou 15 mg/jour si < 70 ans, puis jusqu'à 30 mg/jour) ont été évaluées sous surveillance stricte (PMID 20467165). La prise avec repas retarde nettement Tmax.",
  "dose_form_en": "Summary of observed trial regimens ONLY (NO personal dosing or self-medication advice; physician decision required). Oral tablets alone or as fixed-dose mitiglinide/voglibose (not marketed in the US/EU). Published T2DM trials evaluated 5 to 20 mg three times daily before meals (e.g., 10 mg tid titrated to 20 mg tid vs nateglinide, PMID 19589264; or fixed-dose 10 mg/0.2 mg voglibose tid in crossover trials, PMID 38149694). In maintenance hemodialysis, lower starting regimens (7.5 mg/day for age >= 70 or 15 mg/day for age < 70, titrated up to 30 mg/day) were studied with close hypoglycemia monitoring (PMID 20467165). Administration with food markedly delays Tmax.",
  "safety_fr": "Risque principal : hypoglycémie (moindre entre les repas qu'avec les sulfonylurées, mais accru chez le sujet âgé, en cas de repas sauté ou d'association). Contre-indications de type PMDA (Japon) : acidocétose sévère, coma/pré-coma diabétique, diabète de type 1, grossesse ou possibilité de grossesse, hypersensibilité ; prudence majeure et adaptation requise en insuffisance hépatique ou rénale sévère (dont hémodialyse). Suivi biologique en contexte clinique : HbA1c, glycémie à jeun/postprandiale (ou CGM/1,5-AG/albumine glyquée), DFGe/créatinine, bilan hépatique (ASAT/ALAT), bilan lipidique et kaliémie si comorbidités. Interactions potentielles via enzymes CYP2C9/UGT et autres hypoglycémiants (ex. cas d'hypoglycémie sous vadadustat + sitagliptine + mitiglinide).",
  "safety_en": "Primary hazard: hypoglycemia (lower interprandial risk than sulfonylureas, though heightened in older adults, skipped meals, or combinations). PMDA-aligned contraindications (Japan labeling): severe ketosis, diabetic coma or pre-coma, type 1 diabetes, pregnancy or possible pregnancy, and hypersensitivity; substantial caution and dose reduction are required in severe hepatic or renal impairment (including hemodialysis). Clinical lab monitoring typically includes HbA1c, fasting/postprandial glucose (or CGM/glycated albumin/1,5-AG), eGFR/creatinine, liver enzymes (AST/ALT), fasting lipids, and electrolytes (e.g., K+) as clinically indicated. Potential drug interactions involve CYP2C9/UGT pathways and concomitant glucose-lowering agents (e.g., reported hypoglycemia with vadadustat + sitagliptin + mitiglinide).",
  "human_evidence_fr": "Aucune étude humaine de longévité, de mortalité ou d'événements cardiovasculaires majeurs (MACE) n'est publiée. Dans les RCT DT2 : face au natéglinide (120 mg tid), le mitiglinide (10-20 mg tid) est non inférieur à 20 semaines sur l'HbA1c (-0,77 % vs -0,71 %, n=291, PMID 19589264) et comparable à 16 semaines chez des DT2 naïfs (-1,11 % vs -0,76 %, p=0,06, n=225, PMID 21895920). Ajouté à l'insuline glargine, il est non inférieur au voglibose à 20 semaines (-0,9 % vs -0,7 %, n=156, PMID 26411328). En CGM, les essais croisés récents testent surtout l'association fixe mitiglinide/voglibose (confondant l'effet propre) : baisse nette de la MAGE (47,6 vs 100,6 mg/dL face au glimépiride), mais résultat nul sur la fonction endothéliale (RHI 1,670 vs 1,716, n=30, PMID 38149694). Aucun changement significatif des marqueurs de stress oxydatif à 16 semaines (PMID 23797928).",
  "human_evidence_en": "Zero human trials evaluate longevity, all-cause mortality, or hard cardiovascular outcomes (MACE). In T2DM RCTs, mitiglinide (10-20 mg tid) was non-inferior to nateglinide (120 mg tid) for 20-week HbA1c change (-0.77% vs -0.71%, n=291, PMID 19589264) and comparable at 16 weeks in newly diagnosed T2DM (-1.11% vs -0.76%, p=0.06, n=225, PMID 21895920). Added to insulin glargine, mitiglinide was non-inferior to voglibose at 20 weeks (-0.9% vs -0.7%, n=156, PMID 26411328). Recent CGM crossover RCTs mostly test fixed-dose mitiglinide/voglibose (confounding mitiglinide's isolated effect): lower MAGE (47.6 vs 100.6 mg/dL vs glimepiride) and fewer hypoglycemias, yet null endothelial function (RHI 1.670 vs 1.716, n=30, PMID 38149694). No significant changes in oxidative stress markers occurred over 16 weeks (PMID 23797928).",
  "pk_liver_fr": "Absorption orale rapide ; chez le volontaire sain (dose unique de 10 mg), demi-vie terminale t1/2 de 1,69 +/- 0,16 h et clairance apparente CL/F de 7,80 +/- 1,84 L/h, avec baisse glycémique dès 0,2 h (nadir vers 0,5 h). L'alimentation réduit Cmax de 60,4 à 65,2 % et retarde Tmax (ex. 0,29 h à jeun vs 1,97 h après repas à 10 mg), sans modifier l'absorption totale ni t1/2. Forte liaison aux protéines plasmatiques. Métabolisme hépatique prédominant via carboxyl-glucuronidation catalysée par UGT1A3 et UGT2B7 (PMID 17359941), plus oxydation (CYP2C9). Élimination surtout métabolique avec faible risque d'accumulation du principe actif comparé aux sulfonylurées, d'où son évaluation prudente en MRC/hémodialyse ; toutefois, une insuffisance hépatique sévère altère directement sa clairance.",
  "pk_liver_en": "Rapid oral absorption; in healthy volunteers (single 10 mg dose), terminal half-life (t1/2) is 1.69 +/- 0.16 h and CL/F is 7.80 +/- 1.84 L/h, with glucose decline starting around 0.2 h (nadir ~0.5 h). Food intake decreases Cmax by 60.4-65.2% and delays Tmax (e.g., 0.29 h fasted vs 1.97 h fed at 10 mg) without altering extent of absorption, t1/2, or CL/F. Highly plasma protein bound. Extensive hepatic metabolism occurs primarily via carboxyl-glucuronidation mediated by human UGT1A3 and UGT2B7 (PMID 17359941), alongside oxidative pathways (notably CYP2C9). Predominantly non-renal elimination limits parent-drug accumulation relative to sulfonylureas, supporting cautious trials in CKD/hemodialysis, whereas severe hepatic dysfunction directly impairs clearance.",
  "pmids": [
    "38149694",
    "26411328",
    "19589264",
    "21895920",
    "29493100",
    "23797928",
    "21923736",
    "17359941"
  ],
  "refs": [
    {
      "label": "J Diabetes Investig 2024 — Mitiglinide/voglibose vs glimepiride RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38149694/"
    },
    {
      "label": "Endocr J 2015 — Glargine + mitiglinide vs voglibose RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26411328/"
    },
    {
      "label": "J Int Med Res 2009 — Mitiglinide vs nateglinide RCT (n=291)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19589264/"
    },
    {
      "label": "Diabetes Obes Metab 2012 — SUR1 vs SUR2A/2B selectivity review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21923736/"
    },
    {
      "label": "Cardiovasc Diabetol 2012 — Postprandial hyperglycemia & mitiglinide",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22748110/"
    },
    {
      "label": "Biochem Pharmacol 2007 — Human UGT1A3/UGT2B7 glucuronidation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17359941/"
    }
  ]
}
```