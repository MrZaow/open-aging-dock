<!-- task_key=generics_evidence_audit:trapidil | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Evidence Audit — Trapidil (`TIER_3`, Rx Off-Label)

> **Doctor-Discussion Summary Only:** Informational synthesis of published trials. **NO personal dosing advice** or endorsement of self-medication.

## 1. Verdict & Regulatory Status: `TIER_3`

Trapidil (triazolopyrimidine, *Rocornal*; PubChem CID 5531; `CHEMBL132767`) has legitimate cardiovascular trial history, yet **evidence for longevity repurposing is limited and mixed**:
- **Zero human trials** evaluate all-cause mortality, healthspan, frailty, or aging clocks in healthy adults.
- **Modern double-blind, placebo-controlled MACE/stent RCTs are null** (STARC II, TRAPIST).
- **Only positive hard-endpoint CAD trial (JMIC-M) is open-label** without placebo.
- **Restricted access:** historically marketed for chronic stable angina in select countries (e.g., Japan, Germany, Italy), **not FDA-approved in the US** and **unavailable in most EU markets** (`10762950`). Any longevity use is strictly **off-label**.

## 2. Mechanism

Per PubChem CID 5531 and RCT literature, trapidil inhibits **cAMP phosphodiesterase (PDE)**, potentiating adenosine-mediated platelet inhibition, lowering **thromboxane A2 (TXA2)** generation, and inducing vasodilation. It also antagonizes **platelet-derived growth factor (PDGF)**, curbing vascular smooth muscle proliferation.

## 3. Landmark Human Trials & Meta-Analysis

| Study (PMID) | Design / n | Observed Regimen | Key Outcome |
| :--- | :--- | :--- | :--- |
| **JMIC-M** (`14516877`, 2003) | Open-label RCT, *n*=1,743 CAD (≤70 yrs), 924 d mean | 100 mg PO t.i.d. vs none | CV events: **11.1% vs 14.9%** (RR 0.75, 95% CI 0.58–0.98, *p*=0.036). Unblinded, no placebo. |
| **STARC II** (`15736248`, 2005) | Double-blind placebo RCT, *n*=933 PCI (± stent) | 200 mg PO t.i.d. × 6 mo (+ ASA ± ticlopidine) | 12-mo death/MI/revasc: **20.3% vs 18.0%** (*p*=0.37). Balloon subgroup (*n*=191): restenosis 17.1% vs 40.0% (*p*=0.03); stent null (*p*=0.44). |
| **TRAPIST** (`11601838`, 2001) | Double-blind placebo RCT, *n*=312 (303 Wallstent) | 200 mg PO t.i.d. × 6 mo | 3D-IVUS neointima: **108.6 vs 93.3 mm³** (*p*=0.16); 7-mo MACE: **22% vs 20%** (*p*=0.71). Not indicated post-stent. |
| **STARC** (`7994812`, 1994) | Double-blind RCT, balloon PTCA, *n*=384 (254 eval.) | 100 mg PO t.i.d. vs ASA × 6 mo | Restenosis: **24.2% vs 39.7%** (*p*<0.01); recurrent angina: 25.8% vs 43.7% (*p*<0.01). |
| **Meta-analysis** (`10762950`, 1997) | 3 PTCA trials (1992–1994) | Oral PTCA regimens | Per-patient restenosis **OR 0.44** (95% CI 0.29–0.66). Balloon era superseded by DES. |
| **Stable Angina** (`16598591`, 2006) | Double-blind non-inferiority RCT, *n*=648 (PP 529), 12 wk | 200 mg PO t.i.d. vs ISDN 20 mg b.i.d. | TET responder (+≥60 s): **50.4% vs 52.5%** (non-inferior; 95% CI −10.6% to +6.4%). Less headache (**19.3% vs 34.1%**, *p*<0.0001). |

## 4. Observed Trial Regimens (Informational Only)

Historical studies used divided oral regimens — **100 mg t.i.d.** (JMIC-M, STARC) or **200 mg t.i.d.** (STARC II, TRAPIST, angina RCT, PK studies) — reflecting trapidil's very short half-life. These are observed trial protocols, **not** clinical recommendations.

## 5. PK, Hepatic Autoinduction & Renal Profile

- **Rapid PK / Autoinduction** (PubChem CID 5531; `8904615`): Oral `Tmax` ~1 h; `t½` 1.31 h (single dose) → 1.14 h (steady state) in healthy adults (2.4±1.1 h in cirrhosis study). Apparent clearance rises 179 → 273 mL/min; steady-state AUC falls to **~64%** of day 1 (ratio 0.64, 90% CI 0.58–0.73), showing **hepatic autoinduction**.
- **Cirrhosis** (`8904615`): In Child B cirrhosis, AUC rose **~1.45–1.48×** (*p*=0.05 steady state), inversely correlated with MEGX clearance (*r*=−0.548, *p*=0.042).
- **Renal & DDI** (`9049457`): Across CrCl 17.9–133.7 mL/min (*n*=20, non-dialysis), neither trapidil nor desethyl-trapidil (M1) correlated with CrCl. One patient on **tamoxifen** showed markedly elevated trapidil and M1 levels — a PK interaction flag.

## 6. Safety, Contraindications & Lab Monitoring

- **AEs:** Headache (19.3%, `16598591`), GI intolerance/nausea, dizziness; rare **thrombocytopenia** and **transient AST/ALT rises** reversing off drug (`10762950`).
- **Contraindications/Cautions** (no US FDA label): Active bleeding, severe thrombocytopenia, concomitant antiplatelets/anticoagulants, severe hypotension, Child B/C cirrhosis, pregnancy/lactation, hypersensitivity, and tamoxifen co-medication.
- **Labs to Discuss:** Baseline/periodic **AST, ALT, bilirubin**, **CBC with platelets**, **eGFR/creatinine**, **BP/HR**, bleeding history, plus routine **lipids, HbA1c, and K+** for underlying CV risk context.

## 7. Bottom Line

Well tolerated under medical care (not a Tier 4 hazard), yet lacking double-blind MACE efficacy, human longevity trials, and broad regulatory availability → **`TIER_3`**.

```json
{
  "id": "trapidil",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Trapidil",
  "name_en": "Trapidil",
  "subtitle_fr": "Antagoniste PDGF / inhibiteur PDE — preuve CV mixte, hors AMM longévité",
  "subtitle_en": "PDGF antagonist / PDE inhibitor — mixed CV evidence, off-label for longevity",
  "verdict_fr": "Niveau 3 (Preuve limitée / mixte) — Efficace dans l'angor et l'angioplastie au ballonnet, mais essais MACE en double aveugle négatifs et aucune donnée humaine sur la longévité.",
  "verdict_en": "Tier 3 (Limited / mixed evidence) — Active in stable angina and balloon PTCA, yet double-blind MACE trials are null and zero human longevity or mortality trials exist.",
  "profile_fr": "Le trapidil (triazolopyrimidine, ex. Rocornal) est un médicament Rx ancien, commercialisé historiquement dans certains pays (notamment Japon, Allemagne, Italie) pour l'angor stable chronique, mais absent des États-Unis (non approuvé FDA) et de la majorité de l'UE. Il inhibe la phosphodiestérase de l'AMPc (PDE), réduit la génération de thromboxane A2 (TXA2) avec effet vasodilatateur et antiagrégant, et antagonise le facteur de croissance dérivé des plaquettes (PDGF). Sur le plan de la longévité, il s'agit strictement d'un usage hors AMM exploratoire : il n'existe aucun essai humain évaluant la mortalité toutes causes, la santé cellulaire ou l'espérance de vie en bonne santé.",
  "profile_en": "Trapidil (a triazolopyrimidine, e.g., Rocornal) is an off-patent prescription drug historically marketed in select countries (such as Japan, Germany, and Italy) for chronic stable angina, but unavailable in the US (no FDA approval) and most European markets. Mechanistically, it inhibits cAMP phosphodiesterase (PDE), attenuates platelet activation and thromboxane A2 generation, exerts vasodilatory effects, and antagonizes platelet-derived growth factor (PDGF). Any longevity repurposing is strictly off-label and exploratory: no human clinical trial has evaluated trapidil for all-cause mortality, healthspan, epigenetic clocks, or primary aging prevention in healthy adults.",
  "dose_form_fr": "Résumé réservé au dialogue médical (AUCUN conseil de posologie personnelle ni d'automédication). Dans les essais cliniques publiés, le trapidil a été administré par voie orale sous forme de comprimés ou dragées selon des schémas fractionnés trois fois par jour : 100 mg t.i.d. (300 mg/j) dans JMIC-M (PMID 14516877) et STARC (PMID 7994812), et 200 mg t.i.d. (600 mg/j) dans STARC II (PMID 15736248), TRAPIST (PMID 11601838), l'essai d'angor vs ISDN (PMID 16598591) et les études PK (PMID 8904615, PMID 9049457). Ce fractionnement reflète une demi-vie d'élimination très courte (1,1–2,4 h à l'état d'équilibre). Tout usage potentiel impose une prescription et un suivi médicaux stricts.",
  "dose_form_en": "Doctor-discussion summary only (NO personal dosing or self-medication advice). Across published clinical trials, oral trapidil tablets or dragees were studied on three-times-daily regimens: 100 mg t.i.d. (300 mg/day) in JMIC-M (PMID 14516877) and STARC (PMID 7994812), and 200 mg t.i.d. (600 mg/day) in STARC II (PMID 15736248), TRAPIST (PMID 11601838), the stable-angina non-inferiority trial vs ISDN (PMID 16598591), and PK studies (PMID 8904615, PMID 9049457). Frequent daily dosing reflects its very short elimination half-life (1.1–2.4 h at steady state). Any clinical consideration requires physician prescribing, legal sourcing verification, and supervision.",
  "safety_fr": "Tolérance globale favorable dans les essais cardiovasculaires : effets fréquents rapportés incluant céphalées (19,3 % vs 34,1 % sous dinitrate d'isosorbide ; PMID 16598591), intolérance gastrique/nausées et sensations vertigineuses. Événements rares mais importants : thrombopénie et élévations transitoires d'ASAT/ALAT réversibles à l'arrêt (PMID 10762950). Contre-indications/précautions à discuter avec le médecin : risque hémorragique actif ou association antiagrégante/anticoagulante, hypotension sévère, cirrhose/insuffisance hépatique (AUC ×1,45), grossesse/allaitement, hypersensibilité. Bilan biologique à envisager : ASAT/ALAT/bilirubine, NFS/plaquettes, DFGe, pression artérielle, coagulation si co-traitement, ainsi que lipides, HbA1c et K+ pour le suivi cardiométabolique global.",
  "safety_en": "Generally well tolerated in cardiovascular trials. Common adverse events include headache (19.3% vs 34.1% with isosorbide dinitrate; PMID 16598591), gastric intolerance/nausea, and dizziness. Rare but clinically notable signals include thrombocytopenia and transient AST/ALT elevations resolving after discontinuation (PMID 10762950). Doctor-discussion contraindications and cautions (no US FDA label exists): active bleeding or additive antiplatelet/anticoagulant risk, severe hypotension, Child B/C hepatic impairment (~1.45× higher AUC), pregnancy/lactation, and hypersensitivity. Suggested monitoring: baseline/periodic AST, ALT, bilirubin, CBC with platelets, eGFR, blood pressure, bleeding status, plus routine lipids, HbA1c, and K+ for CV risk context.",
  "human_evidence_fr": "Preuves contrastées et limitées à la cardiologie ischémique. Positifs : JMIC-M (essai ouvert, n=1 743 coronariens, suivi moyen 924 j, 100 mg t.i.d.) a réduit les événements CV combinés (11,1 % vs 14,9 % ; RR 0,75, IC95 % 0,58–0,98, p=0,036 ; PMID 14516877) ; STARC (double aveugle post-PTCA au ballonnet, n=254 évaluables) et une méta-analyse de 3 essais (OR 0,44 ; IC95 % 0,29–0,66 ; PMID 10762950) ont réduit la resténose ; non-infériorité vs ISDN dans l'angor stable (n=648 ; PMID 16598591). Négatifs : en double aveugle contre placebo après stent/PCI, TRAPIST (n=312 ; p=0,16 IVUS ; MACE 22 % vs 20 % ; PMID 11601838) et STARC II (n=933 ; MACE 12 mois 20,3 % vs 18,0 %, p=0,37 ; PMID 15736248) sont neutres (seul sous-groupe ballonnet p=0,03). Aucun essai humain de longévité.",
  "human_evidence_en": "Evidence is mixed and restricted to ischemic cardiology. Positive signals: open-label JMIC-M (n=1,743 CAD patients, mean follow-up 924 days, 100 mg t.i.d.) reduced composite CV events (11.1% vs 14.9%; RR 0.75, 95% CI 0.58–0.98, p=0.036; PMID 14516877); STARC (double-blind balloon PTCA, n=254 evaluable; 24.2% vs 39.7%, p<0.01; PMID 7994812) and a 3-trial meta-analysis (OR 0.44, 95% CI 0.29–0.66; PMID 10762950) cut restenosis; non-inferiority vs ISDN in stable angina (n=648; PMID 16598591). Null landmark placebo-controlled trials: TRAPIST (n=312 Wallstent; 3D-IVUS p=0.16; MACE 22% vs 20%; PMID 11601838) and STARC II (n=933 PCI; 12-mo MACE 20.3% vs 18.0%, p=0.37; PMID 15736248), though balloon-only restenosis fell (p=0.03). Zero longevity RCTs.",
  "pk_liver_fr": "Absorption orale rapide (Tmax ~1 h ; PubChem CID 5531) et élimination très rapide (t½ 1,31 h dose unique, 1,14 h à l'équilibre chez le volontaire sain ; 2,4 ± 1,1 h dans l'étude cirrhose). La clairance apparente augmente avec les prises répétées (179 → 273 mL/min) : phénomène d'auto-induction métabolique hépatique confirmé par baisse de l'AUC à l'équilibre à ~64 % de la première dose (PMID 8904615). Chez les patients cirrhotiques Child B, l'AUC est majorée d'environ 1,45–1,48× (p=0,05 à l'équilibre) et corrélée inversement au test MEGX (r=-0,548, p=0,042). En insuffisance rénale (DFG/ClCr 17,9–133,7 mL/min, hors dialyse), aucune accumulation significative du trapidil ni du déséthyl-trapidil (M1), mais signal d'interaction PK avec le tamoxifène (hausse marquée des taux ; PMID 9049457).",
  "pk_liver_en": "Rapid oral absorption (Tmax ~1 h; PubChem CID 5531) and short elimination half-life (1.31 h single dose; 1.14 h steady state in healthy volunteers; 2.4 ± 1.1 h in the cirrhosis cohort). Apparent clearance rises with repeated dosing (179 → 273 mL/min), reflecting hepatic metabolic autoinduction with steady-state AUC falling to ~64% of day-1 AUC (ratio 0.64, 90% CI 0.58–0.73; PMID 8904615). In Child B liver cirrhosis, trapidil AUC increases ~1.45–1.48× (p=0.05 at steady state) and correlates inversely with MEGX clearance (r=-0.548, p=0.042), though short t½ limits accumulation. Across non-dialysis renal impairment (CrCl 17.9–133.7 mL/min), neither parent drug nor desethyl-trapidil (M1) correlated with CrCl; one patient taking tamoxifen showed markedly elevated levels, flagging a PK interaction risk (PMID 9049457).",
  "pmids": [
    "14516877",
    "15736248",
    "11601838",
    "7994812",
    "16598591",
    "10762950",
    "8904615",
    "9049457"
  ],
  "refs": [
    {
      "label": "JMIC-M RCT — Hirayama et al., Am J Cardiol 2003 (PMID 14516877)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14516877/"
    },
    {
      "label": "STARC II RCT — Maresta et al., Catheter Cardiovasc Interv 2005 (PMID 15736248)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15736248/"
    },
    {
      "label": "TRAPIST RCT — Serruys et al., Eur Heart J 2001 (PMID 11601838)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11601838/"
    },
    {
      "label": "Stable Angina RCT — Meinertz et al., Clin Res Cardiol 2006 (PMID 16598591)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16598591/"
    },
    {
      "label": "Cirrhosis & Autoinduction PK — Harder et al., Br J Clin Pharmacol 1996 (PMID 8904615)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8904615/"
    },
    {
      "label": "PubChem Compound Summary — Trapidil (CID 5531)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/5531"
    }
  ]
}
```