<!-- task_key=supplement_evidence_audit:bis_hexanoyl_r_1_3_butanediol | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Bis-Hexanoyl-(R)-1,3-Butanediol (BH-BD)

**Verdict: TIER_3 (Preliminary / Exploratory)** | **Category:** `cardio` (only non-PK human endpoint: acute cardiac MRI)

### 1. Identity & Distinction from Analogues
Bis-hexanoyl-(R)-1,3-butanediol (**BH-BD**, C6 ketone diester; BHB Therapeutics / Juvenescence) is hydrolyzed into **hexanoic acid (HEX)** and **(R)-1,3-butanediol (BDO)**. Distinct from **bis-octanoyl-(R)-1,3-butanediol (BO-BD, C8 diester)**—whose 12-week older-adult pilot (NCT05585762, 25 g/d) was safe (PMID 39137624) but **null** on exploratory function/QoL (PMID 41313689)—as well as standalone BDO and HB-BHB monoester.

### 2. Direct Human Studies (5 Trials, Total n = 136 Healthy Adults)
Live NCBI PubMed lookup confirms **8 direct peer-reviewed BH-BD papers** (5 human, 3 preclinical; no meta-analyses, no aging/frailty/morbidity RCTs):
- **28-day safety RCT (PMID 34208742, NCT04707989; *Nutrients* 2021):** Double-blind, parallel, n = 59 (age 42.8 ± 13.4 y; BMI 27.8 ± 3.9 kg/m²). Dosed 12.5 g/d (Days 0–7) then 25 g/d (Days 7–28) with breakfast vs placebo. No group differences in GI/systemic tolerability, stimulation, sedation, vitals, or blood/urine safety labs; ketones rose 1 h post-dose.
- **Acute cardiac MRI (PMID 40102665; *Physiol Rep* 2025):** Placebo-controlled, n = 21 (BH-BD n = 11 vs lipid placebo n = 10; single 50 g bolus, 120 min). R-BHB hit 2.1 mM; cardiac output **+31%** (p < 0.001; SV **+11%**, p = 0.02; HR **+22%**, p < 0.001); myocardial blood flow **+29%** (p < 0.001).
- **7-day PK pilot (PMID 37427402; *Front Physiol* 2023):** Open-label parallel, n = 33 (12.5, 25, or 50 g/d; Days 0 & 7). Proportional Cmax/AUC for BHB, BDO, and HEX; no saturation up to 50 g or consistent 7-day adaptation.
- **Acute crossover PK (PMID 35512774; *J Am Nutr Assoc* 2023):** n = 8 rested adults (12.5/25 g + meal, 25 g fasted; 5 h). R-BHB peaked **0.8–1.7 mM** (urine <1 g); minor S-BHB 20–60 µM; lower glucose/FFA; higher insulin with meal.
- **Bioequivalence (PMID 36278841; *J Am Nutr Assoc* 2023):** Observer-blinded crossover, n = 15 (age 33.7 y). Powder (12.5/25 g) vs RTD (12.5 g) reached BHB ≥0.5 mM in ~15 min (≥2 h duration); 25 g doubled peak/AUC; powder and RTD were bioequivalent.

*Context:* A systematic review of heterogeneous exogenous ketones in HFrEF (PMID 43256141; 4 crossover RCTs, n = 64) noted short-term CO (+0.3–2.3 L/min) and LVEF (+2–8%) gains, with no mortality or long-term safety data—not BH-BD-specific.

### 3. Oral Bioavailability & First-Pass Metabolism
In vitro/rodent ADME (PMID 33212214) shows gastric stability and primary **small-intestine hydrolysis** into HEX and BDO. Intact absorbed ester undergoes rapid **non-CYP hepatic hydrolysis** and plasma esterase cleavage (confirmed in human plasma in vitro, PMID 37427402). Lower-gut residue is flora-metabolized. HEX and BDO drive hepatic R-BHB synthesis independently of CYP450 enzymes.

### 4. Regulatory Limits, Toxicology, LiverTox & Interactions
- **EFSA / NIH:** No EFSA DRV/UL or NIH ODS monograph/UL. BH-BD is an **unauthorized Novel Food** in the EU (Reg. (EU) 2015/2283).
- **FDA:** No standalone finalized GRAS Notice (GRN) for BH-BD. Precursor **(R)-1,3-butanediol** (Genomatica GRN 1165, ≤11.5 g/serving) ceased evaluation in 2024 over FDA margin-of-safety concerns (dizziness, headache, nausea, GI symptoms).
- **Toxicology:** Negative in 3 OECD/GLP genotoxicity assays (Ames, TK6, rat micronucleus; PMID 33611970). 90-day SD rat gavage (PMID 33621607): **NOAEL = 12,000 mg/kg/d**; 4 female deaths at 15,000 mg/kg/d, transient incoordination (≥12,000 mg/kg/d), reversible gastric erosion/ulceration.
- **LiverTox & DDIs:** Absent from **NIH LiverTox** (no DILI cases); normal hepatic safety labs at ≤25 g/d × 28 d. No formal human DDI trials exist. Non-CYP clearance lowers classic CYP450 risk, but caution applies with **insulin/hypoglycemics**, **SGLT2 inhibitors** (ketoacidosis risk), **tachyarrhythmias** (+22% HR at 50 g), severe liver/renal disease, pregnancy/lactation, and ketoacidosis history.

### 5. Tier 3 Rationale
BH-BD demonstrates reliable ketosis, 28-day human safety (≤25 g/d), negative GLP genotoxicity, and an acute cardiac MRI signal. However, small sample size (n = 136), industry linkage, missing EU/FDA clearance, and **zero chronic aging, frailty, or mortality RCTs** restrict it to **TIER_3**.

```json
{
  "id": "bis_hexanoyl_r_1_3_butanediol",
  "tier": 3,
  "category": "cardio",
  "name_fr": "Bis-hexanoyl-(R)-1,3-butanediol (BH-BD)",
  "name_en": "Bis-Hexanoyl-(R)-1,3-Butanediol (BH-BD)",
  "subtitle_fr": "Diester cétogène C6 : cétose et débit cardiaque aigu prouvés, aucun essai clinique long terme sur le vieillissement.",
  "subtitle_en": "C6 ketone diester: acute ketosis and cardiac MRI output gain shown, but zero long-term aging or morbidity RCTs.",
  "verdict_fr": "Verdict Tier 3 (Preuve préliminaire / exploratoire) : le BH-BD élève de façon dose-dépendante le R-BHB plasmatique (0,8 à 2,1 mM) et est bien toléré jusqu'à 25 g/j pendant 28 jours chez l'adulte sain (n = 59), avec un signal aigu de +31 % du débit cardiaque et +29 % du flux myocardique à 50 g (IRM, n = 21). Cependant, aucun essai randomisé chronique ne démontre de bénéfice sur le vieillissement, la fragilité, la cognition ou la morbi-mortalité. De plus, la molécule n'est pas autorisée comme Novel Food dans l'UE et ne dispose d'aucun GRN FDA finalisé autonome. Intérêt actuel limité à la recherche clinique précoce.",
  "verdict_en": "Tier 3 verdict (Preliminary / Exploratory evidence): BH-BD dose-dependently raises plasma R-BHB (0.8-2.1 mM) and shows short-term tolerability up to 25 g/day for 28 days in healthy adults (n = 59), plus an acute cardiac MRI signal (+31% cardiac output, +29% myocardial blood flow after 50 g, n = 21). However, zero chronic RCTs show benefits on aging, frailty, cognition, morbidity, or mortality. It also lacks EU Novel Food authorization and a standalone finalized FDA GRN. Current utility remains confined to early clinical research rather than routine longevity supplementation.",
  "profile_fr": "Diester synthétique composé de deux chaînes d'acide hexanoïque (C6) estérifiées sur du (R)-1,3-butanediol, développé (BHB Therapeutics / Juvenescence) pour induire une cétose nutritionnelle exogène sans jeûne ni régime cétogène. Il se distingue chimiquement de son analogue C8 bis-octanoyl-(R)-1,3-butanediol (BO-BD), du monoester HB-BHB et du (R)-1,3-butanediol seul (BDO). Son usage potentiel vise l'apport énergétique alternatif (myocarde, cerveau) et la signalisation du β-hydroxybutyrate, mais les données humaines actuelles se limitent à la pharmacocinétique, à la tolérance à 28 jours et à une étude IRM cardiaque aiguë.",
  "profile_en": "Synthetic ketone diester linking two hexanoic acid (C6) chains to (R)-1,3-butanediol, developed (BHB Therapeutics / Juvenescence) to induce exogenous nutritional ketosis without fasting or carbohydrate restriction. It is chemically distinct from the C8 analogue bis-octanoyl-(R)-1,3-butanediol (BO-BD), the HB-BHB monoester, and standalone (R)-1,3-butanediol (BDO). Proposed roles center on alternative myocardial/cerebral fuel supply and β-hydroxybutyrate signaling, yet direct human data remain restricted to acute pharmacokinetics, 28-day tolerability, and a single acute cardiac MRI investigation.",
  "dose_form_fr": "Formes testées chez l'humain : boisson prête à boire (RTD) ou poudre reconstituée (encapsulée sur fibre soluble), bioéquivalentes à dose identique. Les doses étudiées sont de 12,5 à 25 g/jour (repas du matin) pour la tolérance à 28 jours, et jusqu'à 50 g en prise unique (PK à 7 jours et IRM cardiaque). La cétose (BHB ≥ 0,5 mM) apparaît en ~15 min et dure ≥ 2 h. Aucune posologie « longévité » validée n'existe, ni limite supérieure EFSA ou NIH. Prise au repas recommandée dans les protocoles pour limiter l'inconfort digestif et la variabilité glycémique.",
  "dose_form_en": "Human-tested forms include ready-to-drink (RTD) liquid beverages and reconstituted powder formulations, which are bioequivalent at matched doses. Studied intakes are 12.5-25 g/day (taken with breakfast) in 28-day tolerability testing and up to 50 g as a single bolus (7-day PK and acute cardiac MRI). Nutritional ketosis (BHB ≥0.5 mM) begins within ~15 min and lasts ≥2 h. No validated longevity dose, EFSA upper level, or NIH reference limit exists; clinical protocols favor moderate 12.5-25 g servings with meals to optimize tolerability.",
  "safety_fr": "Aucun statut de limite supérieure EFSA/NIH ; le BH-BD est un Novel Food non autorisé dans l'UE (Règlement 2015/2283) et sans GRN FDA autonome finalisé (à noter : le précurseur seul (R)-1,3-butanediol a vu son dossier GRN 1165 interrompu en 2024 pour marge de sécurité insuffisante). Absence de monographie LiverTox (aucun cas clinique d'hépatotoxicité rapporté). Essais OCDE de génotoxicité négatifs (PMID 33611970). Étude 90 jours chez le rat : NOAEL 12 000 mg/kg/j ; 4 décès à 15 000 mg/kg/j et érosions gastriques réversibles (PMID 33621607). Chez l'humain (≤25 g/j × 28 j), tolérance biologique et digestive similaire au placebo, mais +22 % de fréquence cardiaque à 50 g (PMID 40102665). Prudence : diabète/insuline, inhibiteurs SGLT2 (acidocétose), arythmies, grossesse, insuffisance hépatique ou rénale.",
  "safety_en": "No EFSA/NIH upper limit exists; BH-BD is an unauthorized EU Novel Food (Reg. 2015/2283) without a standalone finalized FDA GRN (note: precursor (R)-1,3-butanediol had GRN 1165 evaluation ceased in 2024 over margin-of-safety concerns). No NIH LiverTox monograph or clinical DILI reports exist. All 3 OECD/GLP genotoxicity tests were negative (PMID 33611970). In 90-day rat gavage (PMID 33621607), NOAEL was 12,000 mg/kg/day; 4 female deaths occurred at 15,000 mg/kg/day with reversible gastric erosion. In humans (≤25 g/day × 28 d), safety labs and GI scores matched placebo, though a 50 g bolus raised heart rate +22% (PMID 40102665). Caution: insulin/hypoglycemics, SGLT2 inhibitors (ketoacidosis risk), tachyarrhythmias, pregnancy, hepatic or renal disease.",
  "human_evidence_fr": "Seules 5 études humaines directes sur le BH-BD (n total = 136 adultes sains, aucune méta-analyse ni étude gériatrique) : 1) RCT 28 jours en double aveugle (n = 59, PMID 34208742, NCT04707989) : 12,5 puis 25 g/j bien tolérés, sans anomalie biologique ; 2) IRM cardiaque aiguë contrôlée (n = 21, 50 g unique, PMID 40102665) : R-BHB 2,1 mM, débit cardiaque +31 % (VES +11 %, FC +22 %), flux myocardique +29 % ; 3) PK ouverte 7 jours (n = 33, 12,5-50 g/j, PMID 37427402) : linéarité sans saturation ; 4) PK croisée aiguë (n = 8, PMID 35512774) : R-BHB 0,8-1,7 mM, baisse glycémie/AGL, S-BHB 20-60 µM ; 5) Bioéquivalence poudre/RTD (n = 15, PMID 36278841). À noter pour le contexte : l'analogue C8 BO-BD n'a montré aucun effet fonctionnel à 12 semaines chez des seniors sains.",
  "human_evidence_en": "Only 5 direct human BH-BD studies exist (total n = 136 healthy adults; zero meta-analyses, zero aging/older-adult trials): 1) 28-day double-blind safety RCT (n = 59, PMID 34208742, NCT04707989): 12.5 then 25 g/day matched placebo on GI/systemic tolerability and safety labs; 2) Acute cardiac MRI trial (n = 21, single 50 g bolus, PMID 40102665): R-BHB 2.1 mM, cardiac output +31% (SV +11%, HR +22%), myocardial blood flow +29%; 3) 7-day open-label PK (n = 33, 12.5-50 g/day, PMID 37427402): proportional PK without saturation; 4) Acute crossover PK (n = 8, PMID 35512774): R-BHB 0.8-1.7 mM, lower glucose/FFA, minor S-BHB 20-60 µM; 5) Powder vs RTD bioequivalence (n = 15, PMID 36278841). For context, even the C8 analogue BO-BD showed null functional outcomes over 12 weeks in healthy older adults.",
  "pk_liver_fr": "Données ADME précliniques et humaines (PMID 33212214, 37427402, 35512774) : le BH-BD reste stable dans l'estomac et est hydrolysé principalement dans l'intestin grêle en acide hexanoïque (HEX) et (R)-1,3-butanediol (BDO). La fraction absorbée intacte subit une hydrolyse rapide non-CYP hépatique et par les estérases plasmatiques (hydrolyse spontanée confirmée dans le plasma humain in vitro) ; le résidu colique est métabolisé par le microbiote. Le HEX et le BDO gagnent le foie pour produire du R-BHB (excrétion urinaire <1 g), sans saturation métabolique jusqu'à 50 g ni adaptation à 7 jours. Aucune interaction CYP450 classique attendue, mais aucune étude DDI humaine formelle n'a été réalisée.",
  "pk_liver_en": "Preclinical and human ADME data (PMID 33212214, 37427402, 35512774) indicate BH-BD remains intact in the stomach and undergoes primary hydrolysis in the small intestine to hexanoic acid (HEX) and (R)-1,3-butanediol (BDO). Any intact absorbed fraction undergoes rapid non-CYP hepatic hydrolysis and plasma esterase cleavage (confirmed by spontaneous hydrolysis in human plasma in vitro), while unabsorbed lower-gut BH-BD is metabolized by gut flora. HEX and BDO fuel hepatic R-BHB production (urinary R-BHB <1 g) without metabolic saturation up to 50 g or 7-day adaptation. Non-CYP clearance reduces classic CYP450 interaction likelihood, though formal human DDI studies are lacking.",
  "pmids": [
    "34208742",
    "40102665",
    "37427402",
    "35512774",
    "36278841",
    "33212214",
    "33621607",
    "33611970"
  ],
  "refs": [
    {
      "label": "Chen O et al., Nutrients 2021 — 28-day BH-BD RCT (PMID 34208742)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34208742/"
    },
    {
      "label": "Crabtree CD et al., Physiol Rep 2025 — Acute cardiac MRI (PMID 40102665)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40102665/"
    },
    {
      "label": "Mah E et al., Front Physiol 2023 — 7-day PK pilot (PMID 37427402)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37427402/"
    },
    {
      "label": "Crabtree CD et al., J Am Nutr Assoc 2023 — Acute R/S-BHB PK (PMID 35512774)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35512774/"
    },
    {
      "label": "Nieman KM et al., J Am Nutr Assoc 2023 — Powder vs RTD (PMID 36278841)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36278841/"
    },
    {
      "label": "ClinicalTrials.gov NCT04707989 — BHB Therapeutics Safety Trial",
      "url": "https://clinicaltrials.gov/study/NCT04707989"
    }
  ]
}
```