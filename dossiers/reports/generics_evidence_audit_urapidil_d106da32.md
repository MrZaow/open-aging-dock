<!-- task_key=generics_evidence_audit:urapidil | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Urapidil — Translational Evidence Audit (Rx-Only Longevity Repurposing)

**Verdict:** `TIER_3` (Limited / Surrogate-Only Human Evidence — No Longevity or Mortality Benefit)  
**Regulatory Status:** Prescription-only (`rx: true`, ATC `C02CA06`). Approved in several EU countries (France: oral SR *Eupressyl*/*Médiatensyl* 30 & 60 mg, IV *Eupressyl*; Belgium/Germany: IV *Ebrantil*) for essential hypertension (oral) and hypertensive emergencies, severe pre-eclampsia, or perioperative hypertension (IV). **Not FDA-approved** in the US. **100% off-label** for longevity, aging, or primary prevention in normotensive adults.

> **Doctor-Discussion Summary Only:** Summarizes published trials and regulatory references; **not** personal dosing advice or self-medication guidance.

## 1. Pharmacology & Mechanism
Urapidil (`C20H29N5O3`, 387.5 g/mol, PubChem CID 5639) combines peripheral postsynaptic **α1-adrenoceptor blockade** (vasodilation) with central **5-HT1A receptor agonism** (blunting sympathetic outflow and reflex tachycardia). Although sympathetic modulation is relevant to hypertension-driven vascular stress, **no NIA ITP or mammalian lifespan extension data** exist.

## 2. Human Clinical Evidence
- **Longevity / Hard Endpoints:** **Zero** trials of lifespan, healthspan, epigenetic aging, or primary-prevention mortality, and no large CV outcomes trial (CVOT).
- **HTN vs Hydrochlorothiazide (PMID 2092965, 1990):** 8-wk multicenter DB RCT (n=165 evaluated; urapidil n=78, HCT n=87). Trial regimen: oral urapidil 30, 60, or 90 mg BID vs HCT 12.5 mg/d or 12.5–25 mg BID. Sitting BP fell **−9.4/−7.1 mmHg** vs **−20.7/−11.2 mmHg** (HCT superior: p<0.001 SBP, p<0.05 DBP); responders **36% vs 56%**.
- **HTN vs Captopril (PMID 3042354, 1988):** 12-wk DB RCT (n=295 WHO I/II; urapidil n=142, captopril n=153). BP fell 175/103 to **154/89 mmHg** vs **154/90 mmHg** (responders 62% vs 58%).
- **Heart Failure NMA (PMID 42436429, 2026):** 18 RCTs (n=9,188). **No difference in mortality, readmission, adverse CV events, or serum creatinine** across vasodilators. Urapidil lowered NT-pro-BNP vs nitroglycerin (WMD −975.64, 95% CI −1558.32 to −320.14); certainty low, limited routine HF efficacy.
- **Small Cardiometabolic Surrogate RCTs:**
  - *Dyslipidemia/HTN* (PMID 7804511, 1994; n=49, 6 mo vs placebo): BP 159/99 → 152/90 mmHg (p<0.05).
  - *T2DM/HTN* (PMID 8867567, 1996; n=33, 12 wk, 30–90 mg BID SR): neutral lipids/HbA1c; lower insulin/glucose ratio.
  - *Fibrinogen vs Atenolol* (PMID 8843176, 1996; n=42, 12 wk, 60 mg BID): fibrinogen **−24%** (p<0.0001) vs −9%; HbA1c unchanged vs +4% trend on atenolol; TG drop NS (−13%, p=0.14).
- **Niche / Acute Studies:** Post-stenting DB RCT (PMID 14760340, n=32; IV 200 µg/kg then oral 30 mg/d for 3 mo) showed higher surrogate LVEF (59.6% vs 49.7% placebo). Primary PCI intracoronary study (PMID 19327603, n=54) improved acute perfusion markers. Pheochromocytoma cohort (PMID 39934496, n=49) had shorter prep and fewer side effects vs phenoxybenzamine (6/23 vs 17/26, p=0.02). Acute hemorrhagic stroke prehospital BP-lowering MA (PMID 41614481, 4 RCTs, n=1,259) was neutral on 3-mo function/mortality (pooled class). BPH DB RCT (PMID 7679532, n=214) showed modest symptom/flow gains (60 mg/d). Rat renal I/R data (PMID 41879502) are strictly preclinical.

## 3. Observed Trial Regimens (Reference Only)
Chronic HTN RCTs studied **oral SR 30–90 mg BID** (EU SmPC reference 60–180 mg/d in 2 doses, lower in elderly); hospital trials used IV titration. No low-dose normotensive longevity regimen exists.

## 4. Safety, Contraindications & Lab Monitoring
- **Contraindications:** Hypersensitivity, aortic isthmus stenosis, AV shunts (except inactive dialysis shunts). Caution: mechanical HF (valvular stenosis, PE, tamponade), severe hepatic impairment, older adults (orthostatic hypotension, dizziness, falls).
- **Interactions / Warnings:** Additive hypotension (antihypertensives, alcohol); **cimetidine** (~+15% peak concentration); α1-blocker **IFIS** risk in cataract surgery.
- **Monitoring:** Sitting/standing BP, HR, **eGFR/creatinine, K+/Na+, AST/ALT, fasting lipids, HbA1c/glucose**.
- **Guidelines:** Per ESC/ESH, α1-blockers are **not first-line** antihypertensives (inferior hard-outcome protection vs ACEi/ARB/CCB/thiazides in class trials).

## 5. Bottom Line
`TIER_3`: Tolerable EU antihypertensive with small surrogate RCTs, **zero longevity/mortality proof**, inferior BP efficacy vs HCT, and fall/orthostatic risks. Not supported for off-label longevity use.

```json
{
  "id": "urapidil",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Urapidil",
  "name_en": "Urapidil",
  "subtitle_fr": "Antihypertenseur α1-bloquant / agoniste 5-HT1A (Rx UE, non approuvé FDA)",
  "subtitle_en": "Dual α1-blocker / 5-HT1A agonist antihypertensive (EU Rx, not FDA-approved)",
  "verdict_fr": "Preuve humaine limitée (substituts uniquement) — aucun essai de longévité ni de mortalité.",
  "verdict_en": "Limited surrogate-only human evidence — no longevity or mortality trials.",
  "profile_fr": "L'urapidil (ATC C02CA06, CID 5639) est un antihypertenseur générique sur ordonnance commercialisé en Europe (Eupressyl/Médiatensyl oral LP et IV ; Ebrantil IV), non approuvé par la FDA aux États-Unis. Son double mécanisme associe le blocage des récepteurs α1-adrénergiques périphériques (vasodilatation) à un agonisme central 5-HT1A (freinage sympathique limitant la tachycardie réflexe). Il est totalement hors AMM pour la longévité : aucun essai de durée de vie animale ni d'essai humain de prévention primaire chez le sujet normotendu n'existe.",
  "profile_en": "Urapidil (ATC C02CA06, PubChem CID 5639) is an off-patent prescription antihypertensive approved in several European countries (oral SR Eupressyl/Médiatensyl and IV formulations; Ebrantil IV), and not FDA-approved in the United States. Its dual mechanism combines peripheral postsynaptic α1-adrenoceptor blockade (vasodilation) with central 5-HT1A receptor agonism (blunting sympathetic outflow and reflex tachycardia). Longevity use is 100% off-label: no mammalian lifespan extension data or primary-prevention aging trials in normotensive adults exist.",
  "dose_form_fr": "Formulations étudiées/approuvées (discussion médicale uniquement, AUCUN conseil de posologie personnelle) : gélules LP orales (30 mg et 60 mg) et solution IV (25–50 mg) en Europe. Dans les essais randomisés d'hypertension essentielle, les schémas observés allaient de 30 à 90 mg deux fois par jour (référence RCP européens : 60–180 mg/j en 2 prises, plus bas chez le sujet âgé). Un essai post-stent (n=32) a testé 200 µg/kg IV puis 30 mg/j oral. Aucun schéma n'a été évalué en géroprotection chez des adultes normotendus.",
  "dose_form_en": "Approved/studied formulations (physician-discussion reference ONLY — NOT personal dosing advice): oral sustained-release capsules (30 mg and 60 mg) and IV ampoules (25–50 mg) in Europe. Chronic hypertension RCT regimens typically evaluated 30–90 mg twice daily (EU SmPC reference range 60–180 mg/d in two divided doses, lower in older adults). One post-stent RCT (n=32) studied 200 µg/kg IV followed by 30 mg/d orally. No regimen has been tested for longevity or healthspan in normotensive adults.",
  "safety_fr": "Contre-indications : hypersensibilité, sténose de l'isthme aortique (coarctation), shunt artério-veineux (sauf shunt de dialyse hémodynamiquement inactif). Prudence : insuffisance cardiaque mécanique (rétrécissement valvulaire, embolie pulmonaire, tamponnade), insuffisance hépatique sévère et sujets âgés (hypotension orthostatique, vertiges, chutes). Précautions : effet hypotenseur additif (antihypertenseurs, alcool), cimétidine (+~15 % de pic plasmatique) et syndrome de l'iris flasque peropératoire (IFIS) lors d'une chirurgie de la cataracte. Suivi biologique et clinique : PA assise/debout, FC, DFGe/créatinine, électrolytes (K+, Na+), bilan hépatique, lipides et HbA1c.",
  "safety_en": "Contraindications: hypersensitivity, aortic isthmus stenosis (coarctation), and arteriovenous shunts (except hemodynamically inactive dialysis shunts). Caution in mechanical heart failure (valvular stenosis, PE, tamponade), severe hepatic impairment, and older adults (orthostatic hypotension, dizziness, falls). Precautions: additive hypotension with antihypertensives or alcohol, cimetidine (~15% peak plasma increase), and alpha-blocker class warning for intraoperative floppy iris syndrome (IFIS) during cataract surgery. Suggested physician-guided monitoring: sitting/standing BP, HR, eGFR/creatinine, K+/Na+, liver enzymes, fasting lipids, and HbA1c.",
  "human_evidence_fr": "Aucun essai de longévité, de mortalité toutes causes ou d'événements cardiovasculaires majeurs (CVOT). Dans l'hypertension essentielle (8 sem., n=165, PMID 2092965), l'urapidil a été inférieur à l'hydrochlorothiazide (−9,4/−7,1 vs −20,7/−11,2 mmHg ; réponse 36 % vs 56 %) mais comparable au captopril (12 sem., n=295, PMID 3042354 ; 62 % vs 58 %). Une méta-analyse en réseau dans l'insuffisance cardiaque (18 ECR, n=9 188, PMID 42436429, certitude faible) ne montre aucun gain de mortalité ni de réhospitalisation, malgré une baisse supérieure du NT-pro-BNP vs nitroglycérine (WMD −975,64). Petits essais métaboliques favorables/neutres : fibrinogène −24 % vs aténolol (n=42, PMID 8843176), HbA1c neutre et indice de sensibilité à l'insuline amélioré (n=33 DT2, PMID 8867567), et FEVG post-stent améliorée (n=32, PMID 14760340).",
  "human_evidence_en": "No longevity, all-cause mortality, or cardiovascular outcome trials exist. In essential hypertension (8 wk, n=165, PMID 2092965), urapidil lowered BP less than hydrochlorothiazide (−9.4/−7.1 vs −20.7/−11.2 mmHg; 36% vs 56% response), while matching captopril (12 wk, n=295, PMID 3042354; 62% vs 58%). A 2026 heart failure network meta-analysis (18 RCTs, n=9,188, PMID 42436429, low certainty) found no difference in mortality, readmission, CV events, or creatinine, though NT-pro-BNP fell more vs nitroglycerin (WMD −975.64). Small surrogate RCTs showed −24% fibrinogen vs atenolol (n=42, PMID 8843176), neutral HbA1c and improved insulin-sensitivity ratio in T2DM (n=33, PMID 8867567), and higher 3-month LVEF post-stent (n=32, PMID 14760340).",
  "pk_liver_fr": "Bonne absorption orale et métabolisme de premier passage modéré vers des métabolites peu actifs (revue PK : PMID 3286082). Selon les RCP et la littérature PK : biodisponibilité orale ~72–78 %, liaison protéique ~80 % et demi-vie terminale ~2,7–4,7 h. Métabolisme hépatique extensif (hydroxylation aromatique, O- et N-déméthylation), sans dépendance critique unique envers CYP2D6 ou CYP3A4. Élimination rénale majoritaire (50–70 %, dont ~15 % inchangée) et fécale pour le reste. En cas d'insuffisance hépatique sévère, la demi-vie est nettement prolongée : les RCP imposent une réduction posologique. La cimétidine augmente les pics plasmatiques (~15 %).",
  "pk_liver_en": "Readily absorbed orally with moderate hepatic first-pass metabolism to weakly active metabolites (PK review: PMID 3286082). Per European SmPCs and PK literature: oral bioavailability ~72–78%, plasma protein binding ~80%, and terminal half-life ~2.7–4.7 h. Undergoes extensive hepatic biotransformation (aromatic hydroxylation, O- and N-demethylation) without a single critical CYP2D6 or CYP3A4 bottleneck. Excretion is 50–70% renal (~15% unchanged drug), remainder fecal. Severe hepatic impairment markedly prolongs elimination half-life, requiring dose reduction per SmPCs. Cimetidine raises peak plasma concentrations (~15%).",
  "pmids": [
    "42436429",
    "2092965",
    "3042354",
    "8843176",
    "8867567",
    "14760340",
    "9829161",
    "3286082"
  ],
  "refs": [
    {
      "label": "PubMed — HF Vasodilators Network Meta-Analysis (PMID 42436429)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42436429/"
    },
    {
      "label": "PubMed — Urapidil vs Hydrochlorothiazide RCT (PMID 2092965)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2092965/"
    },
    {
      "label": "PubMed — Urapidil Clinical Reappraisal (PMID 9829161)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9829161/"
    },
    {
      "label": "PubMed — Clinical Pharmacokinetics of Urapidil (PMID 3286082)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3286082/"
    },
    {
      "label": "NCBI PubChem — Urapidil (CID 5639)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Urapidil"
    },
    {
      "label": "CBIP / BCFI (Belgium) — Antihypertensives Reference",
      "url": "https://www.cbip.be/fr/chapters/2?frag=160"
    }
  ]
}
```