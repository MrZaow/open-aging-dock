<!-- task_key=generics_evidence_audit:bempedoic_acid | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit — Bempedoic Acid (`bempedoic_acid`)

> **Doctor-Discussion Summary Only:** Synthesizes published RCT evidence strictly for physician discussion. **Not** personal dosing advice, a prescription, or self-medication guidance. Longevity/aging use is **off-label**.

## 1. Verdict & Regulatory Status — **TIER 2** (`rx: true`)

- **Tier 2:** Indication-specific RCT morbidity benefit with defined risks/monitoring. **Not Tier 1** because CV event reduction rests on one landmark outcomes trial (**no overall all-cause mortality**, CV death, or stroke reduction) without independent replication.
- **Patent Caveat:** Despite atlas inclusion, bempedoic acid (**Nexletol**, FDA Feb 2020; **Nilemdo**, EMA Apr 2020) remains **under patent** (brand-only Rx, not yet generic).
- **Licensed Scope:** Primary hypercholesterolemia/HeFH adjunct and FDA-approved CV risk reduction in statin-intolerant high-risk/CVD adults. Healthy-aging use is **off-label**.

## 2. Mechanism

Oral prodrug activated hepatically by **ACSVL1** to inhibit **ATP-citrate lyase (ACLY)** upstream of HMG-CoA reductase, upregulating LDL receptors. Minimal skeletal-muscle ACSVL1 limits myalgia. Lowers both **LDL-C** and **hs-CRP**, targeting atherosclerotic aging rather than systemic geroprotection.

## 3. Landmark Human RCTs & Endpoints

| Trial (PMID) | Cohort / Duration | Efficacy | Mortality / Aging Endpoints |
| :--- | :--- | :--- | :--- |
| **CLEAR Outcomes** (`36876740`, NEJM 2023) | n=13,970 statin-intolerant; 40.6 mo | **LDL-C −21.1%**, **hs-CRP −21.6%** (6 mo); **4-pt MACE HR 0.87** (0.79–0.96, p=0.004; 11.7% vs 13.3%); **3-pt MACE HR 0.85**; **MI HR 0.77**; **revasc HR 0.81** | **All-cause death NS** (6.2% vs 6.0%); CV death/stroke NS |
| **Primary Prev.** (`37354546`, JAMA 2023) | n=4,206 (66% diabetic, age 68) | LDL-C −21.3%; hs-CRP −21.5%; 4-pt MACE **HR 0.70** (0.55–0.89); MI **HR 0.61** | CV death **HR 0.61**; all-cause **HR 0.73** (0.54–0.99)* |
| **Glycemic** (`38061370`, Lancet Diab 2024) | Baseline non-diabetic; 3.4 y | New-onset diabetes **11.1% vs 11.5%** (**HR 0.95**, 0.83–1.09); neutral HbA1c | No statin-like dysglycemia |
| **CLEAR Harmony** (`30865796`, NEJM 2019) | n=2,230 ASCVD/HeFH; 52 wk | LDL-C −16.5% baseline (−18.1 pp vs placebo, wk 12, p<0.001) | Surrogate lipid endpoint |
| **CLEAR Wisdom** (`31714986`, JAMA 2019) | n=779 high CV risk | LDL-C −15.1% baseline (−17.4 pp vs placebo, wk 12, p<0.001) | Surrogate lipid endpoint |

*\*Exploratory secondary subgroup unadjusted for multiplicity; high-risk, mostly diabetic—not generalizable to healthy adults.*

Recent 2026 syntheses (`42991068` network meta-analysis, `42986564` real-world review, `43206718` precision meta-analysis) frame non-statin positioning. **Zero human RCTs** assess cognition, frailty, sarcopenia, cancer, renal preservation, or healthy-adult longevity.

## 4. Safety, Monitoring, PK & DDIs

- **Adverse Events (CLEAR Outcomes vs placebo):** Hyperuricemia **10.9% vs 5.6%** (OAT2 inhibition; mean +0.8 mg/dL per FDA label), gout **3.1% vs 2.1%**, cholelithiasis **2.2% vs 1.2%**, renal terms **11.5% vs 8.6%** (reversible Cr ~+0.05 mg/dL), elevated LFTs **4.5% vs 3.0%**, tendon rupture **1.2% vs 0.9%** (FDA Phase 3 pooled: **0.5% vs 0%**; higher with age, corticosteroids, fluoroquinolones, renal impairment).
- **Contraindications:** Pregnancy/breastfeeding (contraception required), hypersensitivity, simvastatin **>20 mg/d** (FDA) or **>40 mg/d** (EMA), pravastatin **>40 mg/d** (FDA). Sparse data in eGFR <30 mL/min/1.73 m² or Child-Pugh C.
- **Monitoring:** Baseline and periodic **lipids, uric acid, eGFR/Cr, ALT/AST, HbA1c/glucose** as indicated; watch for biliary or tendon pain (stop immediately if rupture occurs).
- **PK & DDIs:** t½ **21 ± 11 h**, **99.3%** protein bound, **non-CYP450** glucuronidation (active metabolite ESP15228), ~**70% urine / 30% feces**. Weak **OATP1B1/1B3** inhibition doubles simvastatin acid/pravastatin AUC (~1.7× atorvastatin/rosuvastatin).

## 5. Takeaway

Strong oral option for **statin-intolerant high-CV-risk adults** (especially prediabetes/diabetes). **Insufficient evidence** for off-label longevity use in healthy normolipidemic adults given un-replicated mortality endpoints, zero non-CV aging RCTs, monitoring needs, and brand-only patent status.

```json
{
  "id": "bempedoic_acid",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Acide bempédoïque",
  "name_en": "Bempedoic Acid",
  "subtitle_fr": "Inhibiteur d'ACL sur ordonnance (encore breveté) abaissant LDL-C et hs-CRP chez les intolérants aux statines",
  "subtitle_en": "Rx ATP-citrate lyase inhibitor (still patented) lowering LDL-C and hs-CRP in statin-intolerant adults",
  "verdict_fr": "Tier 2 (Rx, non génériqué) : un seul grand essai de morbi-mortalité CV (CLEAR Outcomes, n=13 970) montre une baisse de 13 % des MACE à 4 composantes sans réduction significative de la mortalité toutes causes ni de la mortalité CV globale. Neutralité glycémique intéressante vs statines (pas d'excès de diabète incident). Aucun essai humain sur la longévité globale, la cognition, la fragilité ou le cancer : hors AMM en prévention du vieillissement chez l'adulte sain. À discuter avec un médecin uniquement en cas de risque cardiovasculaire élevé et d'intolérance aux statines, avec suivi biologique strict.",
  "verdict_en": "Tier 2 (Rx, still patented): one landmark cardiovascular outcomes RCT (CLEAR Outcomes, n=13,970) shows a 13% reduction in 4-point MACE without a statistically significant reduction in overall all-cause or CV mortality. Glycemically neutral relative to statins (no excess new-onset diabetes). Zero human trials target overall longevity, cognition, frailty, or cancer; use for healthy aging is strictly off-label. Worth physician discussion mainly for statin-intolerant, high-CV-risk adults alongside structured laboratory and clinical monitoring.",
  "profile_fr": "Prodrogue orale inhibant l'ATP-citrate lyase (ACLY) en amont de l'HMG-CoA réductase, activée sélectivement dans le foie via l'enzyme ACSVL1 quasi absente du muscle squelettique (d'où peu d'effets musculaires de type statine). Réduit à la fois le LDL-C (~21 %) et l'inflammation systémique mesurée par la hs-CRP (~22 %) dans CLEAR Outcomes. Attention importante sur le statut réglementaire : commercialisé sous brevet (Nexletol aux États-Unis, FDA févr. 2020 ; Nilemdo en UE, EMA avr. 2020), l'acide bempédoïque n'est pas encore tombé dans le domaine générique. Son intérêt translationnel porte sur le vieillissement athéroscléreux, non sur une géroprotection systémique.",
  "profile_en": "Oral prodrug inhibiting hepatic ATP-citrate lyase (ACLY) upstream of HMG-CoA reductase; selectively activated by ACSVL1, largely absent from skeletal muscle, explaining low statin-like myalgia rates. Lowers both LDL-C (~21%) and systemic inflammation via hs-CRP (~22%) in CLEAR Outcomes. Key regulatory caveat: marketed under brand-name patents (Nexletol, FDA Feb 2020; Nilemdo, EMA Apr 2020), it is not yet an off-patent generic. Its translational relevance centers on atherosclerotic aging rather than broad systemic geroprotection.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin, aucune posologie personnelle) : comprimé pelliculé oral de 180 mg une fois par jour, avec ou sans repas, évalué dans les essais pivots de phase 3 (CLEAR Harmony, CLEAR Wisdom et CLEAR Outcomes) en monothérapie ou associé à l'ézétimibe et/ou à une statine tolérée. Ce résumé ne constitue ni une prescription ni un conseil d'automédication. Aucun schéma posologique spécifique n'est validé pour un objectif de longévité hors indication lipidique/cardiovasculaire approuvée.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — not personal dosing advice): oral film-coated 180 mg tablet once daily, with or without food, evaluated across pivotal Phase 3 RCTs (CLEAR Harmony, CLEAR Wisdom, CLEAR Outcomes) alone or combined with ezetimibe and/or tolerated statins. This summary is neither a prescription nor a self-medication guide. No regimen is validated or approved for longevity/healthspan indications outside licensed lipid-lowering and cardiovascular risk reduction.",
  "safety_fr": "Statut HORS AMM pour la longévité/le vieillissement sain ; prescription médicale obligatoire. Effets observés (CLEAR Outcomes vs placebo) : hyperuricémie (10,9 % vs 5,6 %, inhibition OAT2), goutte (3,1 % vs 2,1 %), lithiase biliaire (2,2 % vs 1,2 %), élévation des enzymes hépatiques (4,5 % vs 3,0 %), événements rénaux codés (11,5 % vs 8,6 %, légère hausse réversible de créatinine ~+0,05 mg/dL) et rupture tendineuse (1,2 % vs 0,9 % ; 0,5 % vs 0 % dans les essais groupés FDA). Contre-indications : grossesse, allaitement (contraception efficace requise), simvastatine >20 mg/j (FDA) ou >40 mg/j (EMA), pravastatine >40 mg/j (FDA). Surveillance requise : bilan lipidique, acide urique, DFGe/créatinine, transaminases (ASAT/ALAT), HbA1c/glycémie selon le terrain, signes biliaires et douleur tendineuse.",
  "safety_en": "OFF-LABEL for longevity/healthy aging; prescription-only. Trial events (CLEAR Outcomes vs placebo): hyperuricemia (10.9% vs 5.6%, OAT2 inhibition), gout (3.1% vs 2.1%), cholelithiasis (2.2% vs 1.2%), elevated liver enzymes (4.5% vs 3.0%), renal impairment terms (11.5% vs 8.6%, small reversible creatinine rise ~+0.05 mg/dL), and adjudicated tendon rupture (1.2% vs 0.9%; FDA pooled Phase 3 label: 0.5% vs 0%). Contraindications: pregnancy, breastfeeding (effective contraception required), simvastatin >20 mg/day (FDA) or >40 mg/day (EMA), pravastatin >40 mg/day (FDA). Required monitoring: lipid panel, serum uric acid, eGFR/creatinine, LFTs (ALT/AST), HbA1c/glucose as clinically appropriate, biliary symptoms, and tendon pain/injury (stop immediately if rupture suspected).",
  "human_evidence_fr": "CLEAR Outcomes (NEJM 2023, PMID 36876740, n=13 970, suivi médian 40,6 mois) : réduction des MACE à 4 composantes (11,7 % vs 13,3 %, HR 0,87 ; IC95 % 0,79-0,96 ; p=0,004), des MACE à 3 composantes (HR 0,85), de l'IDM (HR 0,77) et des revascularisations (HR 0,81), mais aucun effet significatif sur l'AVC, la mortalité CV ou la mortalité globale (6,2 % vs 6,0 %). Sous-groupe prévention primaire (JAMA 2023, PMID 37354546, n=4 206, 66 % diabétiques) : signal exploratoire favorable (MACE HR 0,70 ; mortalité globale HR 0,73), non extrapolable à l'adulte sain. Analyse glycémique (Lancet Diabetes Endocrinol 2024, PMID 38061370) : diabète incident 11,1 % vs 11,5 % (HR 0,95, neutre). CLEAR Harmony (2019, n=2 230) et Wisdom (2019, n=779) confirment ~17-18 points de baisse LDL-C vs placebo. Zéro RCT sur cognition, fragilité ou cancer.",
  "human_evidence_en": "CLEAR Outcomes (NEJM 2023, PMID 36876740, n=13,970, median 40.6 mo): lowered 4-point MACE (11.7% vs 13.3%, HR 0.87, 95% CI 0.79-0.96, p=0.004), 3-point MACE (HR 0.85), MI (HR 0.77), and revascularization (HR 0.81), with no significant effect on stroke, CV death, or overall all-cause mortality (6.2% vs 6.0%). Primary prevention subgroup (JAMA 2023, PMID 37354546, n=4,206, 66% diabetic): exploratory benefit (MACE HR 0.70, all-cause death HR 0.73), unadjusted for multiplicity and non-generalizable to healthy adults. Glycemic analysis (Lancet Diabetes Endocrinol 2024, PMID 38061370): new-onset diabetes 11.1% vs 11.5% (HR 0.95, neutral). CLEAR Harmony (2019, n=2,230) and Wisdom (2019, n=779) confirm ~17-18 pp placebo-adjusted LDL-C lowering. Zero RCTs for cognition, frailty, or cancer.",
  "pk_liver_fr": "Demi-vie terminale moyenne à l'équilibre : 21 ± 11 heures ; liaison aux protéines plasmatiques élevée (99,3 %). Métabolisme indépendant du CYP450 (conjugaison par glucuronidation et formation du métabolite actif ESP15228). Élimination principalement rénale (~70 % urines sous forme de métabolites/produit inchangé) et fécale (~30 %). Aucun ajustement posologique en cas d'insuffisance hépatique légère à modérée (Child-Pugh A/B) ou rénale légère à modérée ; données absentes ou très limitées pour Child-Pugh C et DFGe <30 mL/min/1,73 m². Interactions majeures : inhibition faible des transporteurs hépatiques OATP1B1/1B3 doublant environ l'AUC de la simvastatine acide et de la pravastatine (limitations strictes FDA/EMA) et augmentant modérément l'exposition à l'atorvastatine/rosuvastatine (~1,7×). Inhibition rénale d'OAT2 expliquant l'élévation de l'uricémie.",
  "pk_liver_en": "Mean steady-state elimination half-life is 21 ± 11 hours with high plasma protein binding (99.3%). Non-CYP450 metabolism via glucuronidation and conversion to active metabolite ESP15228. Excreted primarily renally (~70% urine as metabolites/unchanged drug) and ~30% feces. No dose adjustment required in mild-to-moderate hepatic (Child-Pugh A/B) or mild-to-moderate renal impairment; no or very limited data in Child-Pugh C cirrhosis or eGFR <30 mL/min/1.73 m². Major DDIs: weak OATP1B1/1B3 inhibition approximately doubles simvastatin acid and pravastatin AUC (triggering FDA/EMA dose caps) and modestly raises atorvastatin/rosuvastatin exposure (~1.7×). Renal OAT2 inhibition mediates serum uric acid elevation and gout risk.",
  "pmids": [
    "36876740",
    "37354546",
    "38061370",
    "30865796",
    "31714986",
    "42991068",
    "42986564",
    "43206718"
  ],
  "refs": [
    {
      "label": "CLEAR Outcomes RCT — Nissen et al., NEJM 2023 (PMID 36876740)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36876740/"
    },
    {
      "label": "CLEAR Outcomes Primary Prevention — Nissen et al., JAMA 2023 (PMID 37354546)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37354546/"
    },
    {
      "label": "CLEAR Outcomes Diabetes/Glycemic Analysis — Ray et al., Lancet Diabetes Endocrinol 2024 (PMID 38061370)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38061370/"
    },
    {
      "label": "CLEAR Harmony RCT — Ray et al., NEJM 2019 (PMID 30865796)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30865796/"
    },
    {
      "label": "CLEAR Wisdom RCT — Goldberg et al., JAMA 2019 (PMID 31714986)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31714986/"
    },
    {
      "label": "Primary CV Prevention Lipid-Lowering Network Meta-Analysis — EClinicalMedicine 2026 (PMID 42991068)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42991068/"
    }
  ]
}
```