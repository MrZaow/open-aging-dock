<!-- task_key=generics_evidence_audit:molsidomine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Molsidomine — Clinical Evidence & Longevity Audit (`rx: true`)

> **Doctor-discussion summary ONLY.** Molsidomine is a prescription vasodilator licensed in select European markets (not FDA-approved in the US). Nothing here is personal dosing, prescribing, or self-medication advice.

## 1. Verdict: `TIER_4` (Not Supported for Off-Label Longevity)

Molsidomine is an established **second-line symptomatic anti-anginal** where authorized, with less tolerance than organic nitrates. For **off-label longevity or healthy vascular aging**, however, it is rated **Tier 4**:

- **Zero human longevity, healthspan, or healthy-aging RCTs.**
- **Null hard-outcome mortality RCT** in acute myocardial infarction (`ESPRIM`, n=4,017).
- **Null primary endothelial endpoint** after 12 months post-PCI (`MEDCOR`).
- **Peroxynitrite paradox:** SIN-1 co-releases NO and superoxide, forming **ONOO⁻**, which inhibits human SIRT1/2/3/5/6 in vitro (caveat: supraphysiologic exposure).
- **Major hemodynamic hazards:** absolute contraindication with PDE5 inhibitors and riociguat, plus hypotension risk in older adults.

## 2. Landmark Human Clinical Trials

| Trial / Study | Design & Population | Observed Regimen | Key Outcome | PMID |
| :--- | :--- | :--- | :--- | :--- |
| **ESPRIM** (*Lancet* 1994) | DB-RCT, n=4,017, acute MI (excl. Killip III/IV) | IV linsidomine 1 mg/h (48 h) then 16 mg/d PO (12 d) vs placebo | Null mortality: 35-d 8.4% vs 8.8% (p=0.66); 13-mo 14.7% vs 14.2% (p=0.67). More headache. | `7912393` |
| **MEDCOR** (*Atherosclerosis* 2015) | DB-RCT, 12 mo, stable angina post-PCI | Add-on molsidomine vs placebo (16 mg PR QD protocol) | Null primary Endoscore (RH-PAT): +39±145% vs +75±130% (p=0.143); sICAM-1 −6% vs +6% (NS). Secondary MPO ratio −42% vs +9% (p=0.020). | `25875387` |
| **16 mg PR vs 8 mg BID** (*Int J Cardiol* 2005) | DB crossover RCT, n=533, 2 wk | 16 mg PR QD vs 8 mg BID vs placebo | Improved exercise capacity; 16 mg QD noninferior (superior 14–24 h). Hypotension higher vs placebo (lower baseline DBP). | `15676171` |
| **HU/PL RCT** (*Adv Ther* 2008) | DB-RCT, n=528 (261 HU, 267 PL), 2 wk | 16 mg PR QD vs placebo | Exercise benefit maintained without meaningful tolerance; AEs similar to placebo. | `19002405` |
| **SPASM** (*Catheter Cardiovasc Interv* 2006) | RCT, n=1,219, transradial PCI | Intra-arterial 1 mg ± verapamil 2.5 mg vs placebo | Spasm: 4.9% (combo), 7.9–8.3% (verapamil), 13.3% (molsidomine), 22.2% (placebo), p<0.0001. | `16819768` |
| **Brachial FMD** (*J Cardiovasc Pharmacol* 2000) | DB-RCT, n=20 CAD, 48 h | 12 mg/d PO vs placebo | FMD +60% after first dose; attenuated trend after last dose; higher diastolic diameter. | `10774786` |

## 3. Observed Regimens & Regulatory Status

- **Labeled EU SmPC prophylaxis (reference only, NOT personal advice):** immediate-release 2 mg (typically 3–4×/d) or 4 mg (refractory angina), and prolonged-release 8 mg or 16 mg formulations. **Not for acute angina attacks.**
- **Global status:** **Not FDA-approved** in the US; prescription-only in select EU countries (e.g., France, Belgium, Poland), Latin America, and Asia.
- **Off-label status:** Longevity, endothelial rejuvenation, or lifespan extension are **entirely off-label and unsupported**.

## 4. PK, Hepatic Activation & Sirtuin Caveat

Per `8743336`, oral absorption is rapid (tmax 1–2 h), parent bioavailability 44–59%, protein binding 3–11%, and Vd ~bodyweight. Hepatic hydrolysis forms active **SIN-1** (t½ 1–2 h), which decomposes spontaneously to NO and polar metabolites (>90% urinary excretion). Kinetics are linear without accumulation; counterclockwise hysteresis extends effect beyond plasma t½. First-pass extraction falls while t½/AUC rise in **older adults, liver disease, and congestive heart failure**; renal impairment minimally alters parent PK.

SIN-1 co-releases superoxide and NO, forming **peroxynitrite (ONOO⁻)**. In vitro, SIN-1-derived ONOO⁻ nitrates catalytic-core tyrosines and inhibits human SIRT1, SIRT2, SIRT3, SIRT5, and SIRT6 deacylase activity (`39256054`), contradicting geroprotective assumptions—though human in vivo relevance at therapeutic plasma levels remains unproven.

## 5. Contraindications & Lab Monitoring

- **Absolute contraindications:** **PDE5 inhibitors** (sildenafil, tadalafil, vardenafil; ≥24 h washout after sildenafil, longer for long-acting PDE5i) and **riociguat** (sGC stimulator) due to potentially fatal hypotension; marked hypotension; shock; hypersensitivity.
- **Key risks:** headache, dose-dependent hypotension (fall/syncope risk in older adults), and shock/cardiac arrest reported in severe co-ingestion overdose (`42087615`).
- **Physician monitoring:** sitting/standing BP and HR; baseline/periodic **eGFR/creatinine** and **hepatic panel (AST/ALT, bilirubin, albumin)**; contextual cardiometabolic labs (**lipids, HbA1c, K⁺, ECG**); and **PDE5i/riociguat reconciliation**.

```json
{
  "id": "molsidomine",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Molsidomine",
  "name_en": "Molsidomine",
  "subtitle_fr": "Donneur direct de NO (sydnonimine) — Prévention de l'angor (Rx, hors AMM longévité)",
  "subtitle_en": "Direct NO donor (sydnonimine) — Angina prophylaxis (Rx EU, non-FDA, off-label longevity)",
  "verdict_fr": "Tier 4 — Non soutenu pour la longévité (risque hypotenseur & ONOO⁻)",
  "verdict_en": "Tier 4 — Not supported for longevity (hypotension & ONOO⁻ caveats)",
  "profile_fr": "Prodrogue sydnonimine convertie dans le foie en linsidomine (SIN-1), un donneur direct de monoxyde d'azote (NO) qui active la guanylate cyclase soluble (GMPc) sans dépendre des thiols ni induire la tolérance classique des dérivés nitrés. Autorisée sur ordonnance dans certains pays européens (ex. France, Belgique) uniquement en prévention de l'angor stable ou sévère, elle n'est pas approuvée par la FDA américaine ni conçue pour traiter la crise aiguë. Son usage hors AMM en longévité ou « anti-âge vasculaire » ne repose sur aucune preuve clinique chez le sujet sain : le métabolite SIN-1 libère simultanément NO et superoxyde, générant du peroxynitrite (ONOO⁻) susceptible de nitrer et d'inhiber les sirtuines (SIRT1/2/3/5/6) in vitro (PMID 39256054).",
  "profile_en": "Sydnonimine prodrug hydrolyzed hepatically to linsidomine (SIN-1), a direct nitric oxide (NO) donor activating soluble guanylate cyclase (cGMP) without thiol depletion or typical organic-nitrate tolerance. Licensed by prescription in select European countries (e.g., France, Belgium) strictly for chronic angina prophylaxis, it is NOT FDA-approved in the United States and is NOT indicated for acute angina relief. Off-label positioning for longevity or healthy vascular aging lacks any human aging trials. Mechanistically, SIN-1 co-releases NO and superoxide, generating peroxynitrite (ONOO⁻), which tyrosine-nitrates and inhibits SIRT1, SIRT2, SIRT3, SIRT5, and SIRT6 deacylase activity in vitro (PMID 39256054)—a theoretical geroscience liability warranting caution.",
  "dose_form_fr": "Réservée à la discussion médicale (aucune recommandation personnelle). Formulations Rx européennes étudiées dans les essais cliniques : comprimés immédiats (2 mg ou 4 mg) et libération prolongée (LP 8 mg ou 16 mg). Schémas observés en essais contrôlés et RCP européens : 3 à 8 mg/j fractionnés (angor d'effort/repos), 12 mg/j sur 48 h (étude FMD, PMID 10774786), 8 mg 2×/j ou 16 mg LP 1×/j pendant 2 semaines (angor stable, PMID 15676171, 19002405), 16 mg/j pendant 12 mois (protocole MEDCOR ; résultats PMID 25875387) ou 1 mg/h IV de linsidomine (48 h) puis 16 mg/j PO (12 j) dans ESPRIM (PMID 7912393). En procédure radiale, 1 mg intra-artériel a été étudié avec vérapamil (SPASM, PMID 16819768). Hors AMM pour la longévité.",
  "dose_form_en": "For physician discussion only (no personal dosing advice). Rx European formulations studied in clinical trials include immediate-release tablets (2 mg, 4 mg) and prolonged-release tablets (8 mg, 16 mg). Observed trial regimens (not recommendations): 3–8 mg/day divided in EU SmPC angina prophylaxis; 12 mg/day for 48 h in a small CAD FMD trial (PMID 10774786); 8 mg BID or 16 mg PR once daily for 2 weeks in stable angina RCTs (PMID 15676171, 19002405); 16 mg/day for 12 months post-PCI (MEDCOR protocol; results PMID 25875387); and IV linsidomine 1 mg/h (48 h) then oral 16 mg/day (12 days) in ESPRIM (PMID 7912393). Intra-arterial 1 mg was tested for radial spasm (PMID 16819768). Off-label for longevity.",
  "safety_fr": "Contre-indications absolues : association aux inhibiteurs de la PDE5 (sildénafil, tadalafil, vardénafil) et au riociguat (stimulateur de la gcS) — risque d'hypotension brutale potentiellement fatale (délai minimal ≥24 h pour le sildénafil, davantage pour les formes longues). Également contre-indiquée en cas d'hypotension marquée, d'état de choc ou d'hypersensibilité. Effets indésirables fréquents : céphalées et hypotension (plus fréquente à 16 mg LP si PAD initiale basse, PMID 15676171) ; surdosage sévère pouvant induire choc et arrêt cardiaque. Surveillance médicale : PA assis/debout, FC, fonction rénale (DFGe/créatinine), bilan hépatique (ASAT/ALAT, bilirubine, albumine), ainsi que bilan cardiométabolique usuel (lipides, HbA1c, K⁺, ECG) et vérification stricte des interactions.",
  "safety_en": "Absolute contraindications: concomitant PDE5 inhibitors (sildenafil, tadalafil, vardenafil) or the sGC stimulator riociguat due to severe, potentially fatal hypotension (minimum ≥24 h separation after sildenafil; longer for long-acting PDE5i). Also contraindicated in marked hypotension, shock, acute circulatory failure, or hypersensitivity. Common adverse effects include headache and hypotension (more frequent with 16 mg PR vs placebo, especially with lower baseline diastolic BP, PMID 15676171); overdose may cause refractory shock. Physician monitoring: sitting/standing BP, heart rate, eGFR/creatinine, liver panel (AST/ALT, bilirubin, albumin), contextual cardiometabolic labs (lipids, HbA1c, K⁺, ECG), and strict medication reconciliation against PDE5i/riociguat.",
  "human_evidence_fr": "Aucun essai randomisé (ECR) de longévité ou de vieillissement sain chez l'humain. Les preuves cardiovasculaires dures sont négatives : l'ECR ESPRIM (Lancet 1994, n=4 017, infarctus aigu hors Killip III/IV) ne montre aucune baisse de mortalité à 35 jours (8,4 % vs 8,8 %, p=0,66) ni à 13 mois (14,7 % vs 14,2 %, p=0,67 ; PMID 7912393). Dans MEDCOR (12 mois, angor stable post-PCI), le critère principal d'Endoscore (RH-PAT) est non significatif (+39±145 % vs +75±130 %, p=0,143) ; seul le ratio activité/antigène de la MPO a baissé (−42 % vs +9 %, p=0,020 ; PMID 25875387). Efficacité symptomatique confirmée à 2 semaines sur l'épreuve d'effort (n=533, PMID 15676171 ; n=528, PMID 19002405), le spasme radial (n=1 219, PMID 16819768) et la FMD à 48 h (n=20, PMID 10774786).",
  "human_evidence_en": "Zero human RCTs exist for longevity, healthspan, or healthy aging. Hard cardiovascular mortality evidence is null: ESPRIM (Lancet 1994, n=4,017, acute MI excluding Killip III/IV) showed no reduction in 35-day mortality (8.4% vs 8.8%, p=0.66) or 13-month mortality (14.7% vs 14.2%, p=0.67; PMID 7912393). In MEDCOR (12 months, stable angina post-PCI), the primary endothelial endpoint (Endoscore by RH-PAT) missed significance (+39±145% vs +75±130%, p=0.143); only the secondary MPO activity/antigen ratio declined (−42% vs +9%, p=0.020; PMID 25875387). Established human RCT benefit is symptomatic/vasodilatory: 2-week exercise tolerance in stable angina (n=533, PMID 15676171; n=528, PMID 19002405), transradial spasm reduction (n=1,219, PMID 16819768), and 48 h FMD (n=20, PMID 10774786).",
  "pk_liver_fr": "Absorption orale rapide (tmax 1–2 h) avec biodisponibilité de la molsidomine de 44 à 59 % (comprimé) ; faible liaison protéique (3–11 %) et volume de distribution proche du poids corporel (PMID 8743336). Hydrolyse hépatique rapide en métabolite actif SIN-1 (t½ 1–2 h), puis dégradation spontanée en NO et métabolites polaires excrétés à >90 % par voie urinaire. Cinétique linéaire sans accumulation en prises répétées ; hystérésis anti-horaire expliquant une durée d'action plus longue que la t½ plasmatique. Effet de premier passage réduit et AUC/t½ augmentés chez le sujet âgé, en cas d'insuffisance hépatique (clairance réduite) ou d'insuffisance cardiaque congestive : prudence et initiation plus basse recommandées. L'insuffisance rénale altère peu la cinétique.",
  "pk_liver_en": "Rapid oral absorption (tmax 1–2 h), parent tablet bioavailability 44–59%, very low plasma protein binding (3–11%), and volume of distribution approximating bodyweight (PMID 8743336). Enzymatic hepatic hydrolysis rapidly forms active SIN-1 (t½ 1–2 h), which decomposes spontaneously to release NO and polar metabolites (>90% urinary excretion). Pharmacokinetics are linear without accumulation on repeat dosing; counterclockwise hysteresis extends pharmacodynamic duration beyond plasma t½. First-pass extraction falls while t½ and AUC rise in older adults, liver disease (impaired clearance), and congestive heart failure—supporting caution and lower starting exposure. Renal impairment does not markedly alter molsidomine PK, though metabolites clear renally.",
  "pmids": [
    "7912393",
    "25875387",
    "15676171",
    "19002405",
    "16819768",
    "10774786",
    "8743336",
    "39256054"
  ],
  "refs": [
    {
      "label": "ESPRIM Trial — Acute MI Mortality (Lancet 1994)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7912393/"
    },
    {
      "label": "MEDCOR Trial — 12-mo Endothelial Function (Atherosclerosis 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25875387/"
    },
    {
      "label": "Stable Angina RCT — 16 mg QD vs 8 mg BID (Int J Cardiol 2005)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15676171/"
    },
    {
      "label": "SPASM Trial — Transradial PCI (Catheter Cardiovasc Interv 2006)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16819768/"
    },
    {
      "label": "Clinical Pharmacokinetics of Molsidomine (Clin Pharmacokinet 1996)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8743336/"
    },
    {
      "label": "Peroxynitrite / SIN-1 Inhibition of Sirtuins (Biochemistry 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39256054/"
    }
  ]
}
```