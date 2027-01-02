<!-- task_key=generics_evidence_audit:gliquidone | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit: Gliquidone (`gliquidone`)

**Verdict: `TIER_4` — Not Supported for Off-Label Longevity Use**
**Status:** Rx-only (`rx: true`), doctor-discussion summary ONLY (no personal dosing or self-medication advice). Category: `cells`.

## 1. Executive Clinical Assessment
Gliquidone (Glurenorm, Beglynor; CAS `33342-05-1`) is an off-patent 2nd-generation benzenesulfonylurea that blocks pancreatic beta-cell KATP (SUR1) channels to stimulate insulin secretion (PMID 26044612). Predominant biliary/fecal excretion (~95% fecal, ~5% urinary; PMID 1103897) gives it a niche in type 2 diabetes (T2D) with mild-to-moderate CKD, yet **no human RCTs, meta-analyses, or cohorts evaluate gliquidone for longevity, healthspan, mortality, or cardiovascular outcomes**.

Chronic insulin-secretagogue action conflicts with nutrient-sensing longevity goals—raising mealtime insulin peaks >40% vs placebo (PMID 9105542)—and creates hypoglycemia risk, especially at low HbA1c (PMID 21213107). A 2025 virtual screen/HK-2 cell study proposed gliquidone as a SIRT2 inhibitor (PMID 41022315), but evidence remains strictly **in vitro** without human translation.

## 2. Human Clinical Trials & Registry Audit
All human trials examine T2D glycemia rather than aging:
- **Crossover PK/PD RCT vs placebo (PMID 9105542, 1997, n=32 T2D):** Single 30 mg oral tablet 15 min pre-breakfast reduced mean glucose up to 15% (p<0.005) over 8-10 h while raising mealtime insulin peaks >40% (Cmax CV 82%).
- **5-sulfonylurea 1-yr RCT (PMID 7833494, 1994; 3935376, 1985; n=112 enrolled, 96 assessed, 22 gliquidone):** Improved HbA1 (p<0.01) and beat glipizide (p<0.01), but **only 40% normalized HbA1 vs 80% gliclazide (p=0.038) and 74% glibenclamide**.
- **Crossover RCTs vs glibenclamide (PMID 6803519, 1982, n=11; 6428917, 1984, n=20):** Similar HbA1 and urinary glucose control; lower FBG on glibenclamide (p<0.01; 6803519), fewer hypoglycemias on gliquidone (6428917).
- **12-wk open-label trial (PMID 9470330, 1997, n=90):** FPG 220.8 to 159.1 mg/dL, HbA1 11.3% to 9.2% (p<0.001); TC 229.3 to 219.8 mg/dL, LDL-C 150.2 to 142.2 mg/dL; HDL-C/TG unchanged.
- **Kidney-transplant NODM cohort (PMID 18793545, 2008, n=47 vs 28 rosiglitazone, >=6 mo):** 62% vs 71% success (p=0.39); FBG 154 to 120 mg/dL (p=0.002); **4/47 (8.5%) reduced dose for hypoglycemia**.
- **NCT00568074:** Phase 4 China monotherapy trial (n=131, completed 2004, repaglinide vs Glurenorm vs Glucobay); **no results posted**.

## 3. Observed Trial Regimens (NOT Personal Dosing Advice)
Published T2D studies observed 15-60 mg PO 1-2x/day adjusted every 4 wks (9470330), single 30 mg pre-breakfast PK/PD doses (9105542, 10461687), 3x/day tailoring (6428917), and 15-105 mg/day in post-transplant NODM (18793545). No longevity regimen exists.

## 4. Pharmacokinetics, Hepatic Metabolism & Interactions
- **Excretion:** 14C human study (n=10, PMID 1103897) showed bulk fecal/biliary clearance, **~5% urinary**; metabolites are inactive/minimally active (PMID 8853933).
- **Half-life:** t1/2alpha ~1.2 h (0.4-3.0 h), terminal t1/2beta ~8 h (5.7-9.4 h), median tmax 2.25 h (9105542). No clear age effect on clearance (71-75 vs 42-59 y, n=6 each; 10461687).
- **CYP & transporters:** Mainly **CYP3A4-mediated** in human microsomes (Vmax/Km 3-12x CYP2C9/2C19/2D6; PMID 23987740), risking CYP3A4 inhibitor/inducer DDIs (theoretical cyclosporine increase; 27665059). Not an OATP1B1/1B3 substrate (29498478).
- **Selectivity:** Higher SUR1 vs SUR2A/SUR2B selectivity than glibenclamide (IC50 0.45 vs 119.1/149.7 uM; 26044612).

## 5. Safety, Monitoring, Contraindications & Off-Label Status
- **Regulatory:** Absent from US FDA Drugs@FDA (`openfda` 404). PMID 41022315 inaccurately calls it FDA-approved; it is Rx T2D therapy in selected European/Asian markets. Longevity use is off-label and unwarranted.
- **Safety & contraindications:** Hypoglycemia is the key hazard; low HbA1c was the sole univariate predictor (p=0.0004), with higher estimated exposure in unadjusted CYP2C9 slow metabolizers (PMID 21213107) and risk in renal/hepatic frailty (PMID 12571792). Standard class contraindications per local SmPC: T1D, ketoacidosis, severe hepatic/biliary impairment, pregnancy/lactation, sulfonylurea allergy.
- **Lab monitoring (T2D):** HbA1c, SMBG/CGM, eGFR/calculated CrCl (not creatinine alone; 12571792), UACR, liver panel (ALT/AST/bilirubin/ALP), lipids, CBC, electrolytes (K+), weight.

```json
{
  "id": "gliquidone",
  "tier": 4,
  "category": "cells",
  "rx": true,
  "name_fr": "Gliquidone",
  "name_en": "Gliquidone",
  "subtitle_fr": "Sulfonylurée de 2e génération à élimination biliaire (~95 %) — aucun essai humain de longévité",
  "subtitle_en": "Biliary-excreted (~95%) 2nd-generation sulfonylurea — no human longevity trials",
  "verdict_fr": "Non soutenu pour la longévité hors AMM (risque d'hypoglycémie et zéro donnée de mortalité)",
  "verdict_en": "Not supported for off-label longevity use (hypoglycemia risk, zero mortality data)",
  "profile_fr": "La gliquidone (Glurenorm, Beglynor ; CAS 33342-05-1) est un sulfamide hypoglycémiant de 2e génération hors brevet qui stimule la sécrétion d'insuline via les canaux KATP (SUR1) des cellules bêta pancréatiques. Bien que son élimination très majoritairement biliaire/fécale (~95 %) offre une niche en cas de diabète de type 2 (DT2) avec insuffisance rénale légère à modérée, elle ne dispose d'aucun essai clinique de longévité, de mortalité ou d'événements cardiovasculaires. Son mécanisme insulinosécréteur (pics d'insuline >40 % supérieurs au placebo) va à rebours des objectifs gérontologiques chez l'adulte normoglycémique.",
  "profile_en": "Gliquidone (Glurenorm, Beglynor; CAS 33342-05-1) is an off-patent second-generation sulfonylurea that stimulates insulin secretion via pancreatic beta-cell KATP (SUR1) channels. While predominant biliary/fecal clearance (~95%) gives it a niche in type 2 diabetes (T2D) with mild-to-moderate kidney disease, it has zero human longevity, mortality, or cardiovascular-outcome trials. Its insulin-secretagogue mechanism (raising mealtime insulin peaks >40% vs placebo) conflicts with nutrient-sensing longevity goals in normoglycemic adults.",
  "dose_form_fr": "Comprimés oraux Rx uniquement — résumé pour discussion médicale, jamais de conseil de posologie personnelle. Aucun schéma de longévité n'a été validé ni testé. Schémas observés exclusivement dans des essais DT2 : prise unique de 30 mg 15 min avant le petit-déjeuner (études PK/PD, PMID 9105542, 10461687), 15–60 mg 1 à 2×/j ajustés toutes les 4 semaines (PMID 9470330), fractionnement 3×/j individualisé (PMID 6428917) et 15–105 mg/j dans le diabète post-greffe rénale (PMID 18793545). Non autorisé par la FDA américaine (absent de Drugs@FDA) ; usage hors AMM en longévité non étayé.",
  "dose_form_en": "Rx-only oral tablets — doctor-discussion summary ONLY, never personal dosing advice. No longevity regimen exists or has been studied. Regimens observed strictly in published T2D trials include single 30 mg tablets 15 min pre-breakfast (PK/PD studies, PMID 9105542, 10461687), 15-60 mg once or twice daily adjusted every 4 weeks (PMID 9470330), thrice-daily individualized tailoring (PMID 6428917), and 15-105 mg/day in post-transplant NODM (PMID 18793545). Not US FDA-approved (absent from Drugs@FDA); off-label longevity use is unsupported.",
  "safety_fr": "Risque majeur : hypoglycémie iatrogène, fortement corrélée à une HbA1c basse (PMID 21213107) et potentiellement aggravée chez les métaboliseurs lents CYP2C9, les sujets âgés ou en cas de fragilité rénale/hépatique (PMID 12571792). Dans la cohorte post-greffe rénale (PMID 18793545), 4/47 patients ont dû réduire la dose pour hypoglycémie. Contre-indications de classe à vérifier dans le RCP local : DT1, acidocétose, insuffisance hépatique sévère/obstruction biliaire, grossesse/allaitement et allergie aux sulfamides. Suivi biologique (si prescrit pour DT2) : HbA1c, glycémies capillaires, DFGe/ClCr calculée (pas la créatinine seule), RACU, bilan hépatique, lipides, NFS, ionogramme (K+) et poids.",
  "safety_en": "Primary hazard is iatrogenic hypoglycemia, strongly linked to low baseline HbA1c (PMID 21213107) and potentially heightened in CYP2C9 slow metabolizers, older adults, or renal/hepatic frailty (PMID 12571792). In the renal-transplant NODM cohort (PMID 18793545), 4/47 patients required dose reduction for hypoglycemia. Standard sulfonylurea contraindications per local authorized SmPC include type 1 diabetes, ketoacidosis, severe hepatic insufficiency/biliary impairment, pregnancy/lactation, and sulfonylurea allergy. Lab monitoring when prescribed for T2D: HbA1c, SMBG/CGM, eGFR/calculated CrCl (not serum creatinine alone), UACR, liver panel, lipids, CBC, electrolytes (K+), and body weight.",
  "human_evidence_fr": "Aucun essai humain de longévité, de mortalité ou de morbidité cardiovasculaire. Toutes les études concernent la glycémie dans le DT2 : en cross-over contrôlé contre placebo (n=32, PMID 9105542), 30 mg réduisent la glycémie de jusqu'à 15 % sur 8–10 h avec pics d'insuline >40 % plus élevés. Dans un essai randomisé comparatif sur 1 an de 5 sulfonylurées (n=96 évalués, 22 sous gliquidone, PMID 7833494), seulement 40 % ont normalisé l'HbA1 contre 80 % sous gliclazide (p=0,038) et 74 % sous glibenclamide. Des essais croisés vs glibenclamide montrent un contrôle similaire avec moins d'hypoglycémies (PMID 6428917) ; l'essai de phase 4 NCT00568074 (n=131) n'a publié aucun résultat. Le signal SIRT2/fibrose rénale (PMID 41022315) est purement in vitro.",
  "human_evidence_en": "Zero human longevity, mortality, or cardiovascular outcome trials exist. All clinical studies target T2D glycemia: in a placebo-controlled crossover RCT (n=32, PMID 9105542), 30 mg lowered plasma glucose up to 15% over 8-10 h while raising mealtime insulin peaks >40%. In a 1-year randomized comparison of 5 sulfonylureas (n=96 assessed, 22 on gliquidone, PMID 7833494), only 40% achieved normal HbA1 vs 80% on gliclazide (p=0.038) and 74% on glibenclamide. Crossover trials vs glibenclamide showed comparable control with fewer hypoglycemias (PMID 6428917); Phase 4 NCT00568074 (n=131) has no posted results. The SIRT2/renal-fibrosis repurposing signal (PMID 41022315) is strictly in vitro.",
  "pk_liver_fr": "Après dose orale ou IV marquée au 14C chez 10 volontaires sains (PMID 1103897), l'excrétion est majoritairement fécale/biliaire avec seulement ~5 % retrouvés dans les urines ; les métabolites sont inactifs ou très peu actifs (PMID 8853933). Demi-vie dominante t1/2alpha ~1,2 h (0,4–3,0 h), terminale t1/2beta ~8 h (5,7–9,4 h), tmax médian 2,25 h et forte variabilité interindividuelle (Cmax CV 82 %, PMID 9105542). Dans les microsomes hépatiques humains, le métabolisme dépend principalement du CYP3A4 (clairance intrinsèque 3–12× supérieure à CYP2C9/2C19/2D6, PMID 23987740), exposant aux interactions avec les inhibiteurs/inducteurs du CYP3A4. Non-substrat d'OATP1B1/1B3 (PMID 29498478).",
  "pk_liver_en": "Following oral or i.v. 14C-labeled dosing in 10 healthy volunteers (PMID 1103897), elimination is predominantly fecal/biliary with only ~5% recovered in urine; metabolites are inactive or minimally active (PMID 8853933). Dominant t1/2alpha is ~1.2 h (0.4-3.0 h), terminal t1/2beta ~8 h (5.7-9.4 h), median tmax 2.25 h, with high interindividual variability (Cmax CV 82%, PMID 9105542). In human liver microsomes, metabolism is primarily CYP3A4-mediated (intrinsic clearance 3-12x CYP2C9/2C19/2D6, PMID 23987740), creating interaction risk with CYP3A4 inhibitors/inducers. Not an OATP1B1/1B3 substrate (PMID 29498478).",
  "pmids": [
    "17073516",
    "9105542",
    "1103897",
    "7833494",
    "8853933",
    "23987740",
    "21213107",
    "41022315"
  ],
  "refs": [
    {
      "label": "PubMed 17073516 — Drugs R D (2006) PK & clinical review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17073516/"
    },
    {
      "label": "PubMed 9105542 — Arzneimittelforschung (1997) RCT & PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9105542/"
    },
    {
      "label": "PubMed 1103897 — Arzneimittelforschung (1975) 14C excretion",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1103897/"
    },
    {
      "label": "PubMed 7833494 — J Diabetes Complications (1994) 5-SU RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7833494/"
    },
    {
      "label": "PubMed 21213107 — Eur J Clin Pharmacol (2011) hypoglycemia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21213107/"
    },
    {
      "label": "ClinicalTrials.gov NCT00568074 — Phase 4 T2D study",
      "url": "https://clinicaltrials.gov/study/NCT00568074"
    }
  ]
}
```