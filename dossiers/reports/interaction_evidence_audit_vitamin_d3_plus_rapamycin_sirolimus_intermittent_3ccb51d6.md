<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_rapamycin_sirolimus_intermittent | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Executive Verdict: CAUTION (Severity 2/4)

No direct human randomized controlled trial or formal drug-drug interaction (DDI) study has evaluated **OTC cholecalciferol (vitamin D3)** co-administered with **intermittent sirolimus (rapamycin)**. Although the combination is **not contraindicated** and routine vitamin D repletion is widely used alongside immunosuppressants, **CAUTION (severity 2/4)** is warranted because sirolimus is an oral, narrow-therapeutic-index **CYP3A4 / P-glycoprotein (P-gp)** substrate and human studies show **conflicting but plausible CYP3A4 modulation signals** linked to vitamin D status.

## 1. Pharmacokinetic Analysis (CYP3A4 / VDR Axis)

- **Substrate vulnerability:** Oral sirolimus undergoes extensive intestinal and hepatic first-pass metabolism via CYP3A4 (and CYP3A5) alongside P-gp efflux, contributing to low and variable bioavailability (see DailyMed prescribing information).
- **Mechanistic basis:** Active vitamin D (1,25-dihydroxyvitamin D3) activates the **vitamin D receptor (VDR)**, which up-regulates intestinal and hepatic *CYP3A4* transcription in experimental models.
- **Signals favoring modest CYP3A4 induction:**
  - *Seasonal sirolimus TDM* (`PMID 21349923`, Lindh et al., 2011): In the Karolinska therapeutic drug monitoring database, dose-adjusted **sirolimus** and tacrolimus concentrations were significantly lower in July-September than January-March, tracking seasonal UV/vitamin D changes (non-CYP3A4 control mycophenolic acid did not shift). Causality was not proven.
  - *Oral midazolam probe study* (`PMID 35678297`, Tuey et al., 2022): Cholecalciferol repletion (up to 16 weeks) in suboptimal-vitamin-D subjects (<30 ng/mL) increased oral midazolam clearance in all 5 non-CKD controls (median +10.5 L/h, IQR 0.62-16.7 L/h), whereas CKD patients (n=14) showed no PK shift.
  - *Atorvastatin interaction* (`PMID 18754003`, Schwartz, 2009): In 16 patients, 800 IU/day vitamin D for 6 weeks significantly lowered plasma atorvastatin and active metabolite concentrations (P < 0.001) while unexpectedly lowering total and LDL cholesterol further.
- **Null counter-evidence:**
  - *High-dose D3 RCT biomarker analysis* (`PMID 23386704`, Björkhem-Bergman et al., 2013): Among 116 adults randomized to placebo or 4,000 IU/day vitamin D for 12 months (6-month sample; 25(OH)D 10-284 nM), serum 25(OH)D showed **no significant correlation** with plasma **4beta-hydroxycholesterol**, whereas CRP correlated inversely. Because 4beta-hydroxycholesterol predominantly reflects hepatic CYP3A activity, a selective intestinal first-pass effect remains possible—and could still affect oral sirolimus.

## 2. Pharmacodynamic & Mineral/Bone Considerations

- **Active calcitriol is NOT OTC vitamin D3:** Preclinical work (`PMID 9394786`, Branisteanu et al., 1997) showed profound synergism between **1,25(OH)2D3** and sirolimus (PBMC combination index 0.01; near-total EAE protection on alternate-day schedules). A randomized trial in 146 adults with chronic primary immune thrombocytopenia (`PMID 34893133`, Li et al., 2021) reported higher total effective rates with **oral calcitriol plus daily sirolimus** vs sirolimus alone over 6 weeks (79.5% vs 64.4%, P < 0.05; adverse events 11.0% vs 13.7%, P > 0.05). However, prescription calcitriol bypasses renal feedback regulation and cannot be extrapolated to OTC cholecalciferol or non-transplant intermittent protocols.
- **Intermittent longevity context:** The 48-week PEARL trial (`PMID 40188830`, Moel et al., 2025; NCT04488601) evaluated weekly 5 mg or 10 mg compounded rapamycin for safety and healthspan metrics in healthy normative-aging adults, but did not test vitamin D3 co-administration as an interaction arm.
- **Calcium and magnesium homeostasis:** In animal experiments (`PMID 21691056`, Lee et al., 2011), unlike cyclosporine and tacrolimus (which suppressed VDR, TRPV5, and calbindin-D28k and increased urinary calcium excretion), **rapamycin spared calcium handling and VDR expression**—though it doubled urinary magnesium excretion.

## 3. Clinical & Safety Framing (Physician/Pharmacist Discussion Only)

Because sirolimus is a prescription immunosuppressant with narrow exposure margins, any decision regarding vitamin D3 supplementation—or checking 25(OH)D, calcium, magnesium, or sirolimus blood concentrations—belongs strictly to the **prescribing physician or pharmacist** (no individualized dosing guidance is provided here). Patients should avoid unsupervised high-dose vitamin D swings and never substitute prescription active vitamin D analogs (e.g., calcitriol) for OTC cholecalciferol without explicit medical oversight.

```json
{
  "id": "vitamin_d3_plus_rapamycin_sirolimus_intermittent",
  "pair_a": "Vitamin D3",
  "pair_b": "Rapamycin (Sirolimus · Intermittent)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Rapamycine (sirolimus intermittent)",
  "name_en": "Vitamin D3 + Rapamycin (Sirolimus · Intermittent)",
  "subtitle_fr": "Signal humain divergent de modulation du CYP3A4 et absence d’essai direct avec le sirolimus intermittent.",
  "subtitle_en": "Mixed human CYP3A4 modulation signals and no direct trial with intermittent sirolimus.",
  "verdict_fr": "Prudence modérée (gravité 2/4). Aucun essai pharmacocinétique humain n’a évalué directement le cholécalciférol (vitamine D3 OTC) associé au sirolimus intermittent. Le risque clinique d’une supplémentation nutritionnelle standard semble faible et l’association n’est pas contre-indiquée, mais des données humaines divergentes suggèrent une possible induction modérée du CYP3A4 intestinal et hépatique susceptible de faire varier l’exposition orale au sirolimus, médicament à marge thérapeutique étroite. À l’inverse, la synergie immunitaire observée avec le calcitriol (forme active sur ordonnance) ne peut être extrapolée à la vitamine D3 grand public.",
  "verdict_en": "Moderate caution (severity 2/4). No direct human pharmacokinetic trial has evaluated OTC cholecalciferol (vitamin D3) with intermittent sirolimus. Standard nutritional vitamin D3 is not contraindicated and major toxicity is unlikely, yet conflicting human data suggest modest intestinal/hepatic CYP3A4 modulation that could alter oral exposure to sirolimus, a narrow-therapeutic-index drug. Conversely, immunomodulatory synergy documented with prescription calcitriol (active 1,25(OH)2D3) cannot be extrapolated to OTC vitamin D3 or intermittent longevity regimens.",
  "mechanism_fr": "Le sirolimus est un substrat oral du CYP3A4 (et du CYP3A5) ainsi que de la glycoprotéine P (P-gp), soumis à un fort effet de premier passage intestinal et hépatique. Le métabolite actif 1,25(OH)2D3 active le récepteur nucléaire VDR, capable de stimuler la transcription du CYP3A4, ce qui peut théoriquement accélérer la clairance orale du sirolimus. Sur le plan pharmacodynamique, la signalisation VDR et l’inhibition de mTORC1 convergent vers la régulation des lymphocytes T (hausse des Treg) et l’homéostasie immunitaire ; ces effets additifs ont surtout été documentés avec le calcitriol pharmacologique. Dans un modèle animal, la rapamycine épargnait l’excrétion rénale du calcium et le VDR mais doublait la magnésiurie.",
  "mechanism_en": "Sirolimus is an oral CYP3A4 (and CYP3A5) and P-glycoprotein (P-gp) substrate with extensive intestinal and hepatic first-pass metabolism. Active 1,25(OH)2D3 binds the vitamin D receptor (VDR), which can up-regulate CYP3A4 transcription and theoretically increase oral sirolimus clearance. Pharmacodynamically, VDR activation and mTORC1 inhibition converge on T-cell modulation (including Treg expansion), though clear additive immunosuppression is mainly seen with pharmacological calcitriol rather than tightly regulated OTC cholecalciferol. In animal data, rapamycin spared renal calcium handling and VDR expression but doubled urinary magnesium excretion.",
  "clinical_evidence_fr": "Aucune étude directe D3 OTC + sirolimus intermittent n’existe (non testé dans l’essai PEARL, 48 sem., NCT04488601, PMID 40188830). Les données PK humaines sont partagées : en suivi thérapeutique (PMID 21349923), le rapport concentration/dose du sirolimus baisse en été vs hiver avec les UV/vitamine D (causalité non prouvée) ; le cholécalciférol augmente la clairance orale du midazolam chez 5 témoins sans IRC (+10,5 L/h médiane, PMID 35678297) et 800 UI/j abaissent l’atorvastatine (P<0,001, PMID 18754003), mais un essai randomisé (4 000 UI/j, n=116, PMID 23386704) ne lie pas la 25(OH)D au 4β-hydroxycholestérol. Dans le PTI chronique (n=146, PMID 34893133), calcitriol + sirolimus quotidien a amélioré la réponse (79,5 % vs 64,4 %, P<0,05), après synergie préclinique (PMID 9394786).",
  "clinical_evidence_en": "No direct RCT tests OTC cholecalciferol with intermittent sirolimus (not assessed in the 48-week PEARL trial, NCT04488601, PMID 40188830). Human CYP3A4 PK data are mixed: Karolinska TDM showed lower summer vs winter dose-adjusted sirolimus correlating with UV/vitamin D without proving causality (PMID 21349923); cholecalciferol repletion raised oral midazolam clearance in all 5 non-CKD controls (median +10.5 L/h, PMID 35678297) and 800 IU/d lowered atorvastatin levels (P<0.001, PMID 18754003), whereas an RCT (4,000 IU/d, n=116, PMID 23386704) found no link between 25(OH)D and plasma 4beta-hydroxycholesterol. In cITP (n=146, PMID 34893133), Rx calcitriol plus daily sirolimus raised response rates (79.5% vs 64.4%, P<0.05), echoing preclinical synergy (PMID 9394786).",
  "guidance_fr": "Cette association doit être discutée exclusivement avec le médecin prescripteur ou le pharmacien (aucun conseil posologique individuel ici). En cas de prescription de sirolimus, ne pas initier ni modifier fortement une supplémentation en vitamine D3 — et ne jamais substituer un analogue actif (calcitriol, alfacalcidol) sur ordonnance — sans avis médical. Le clinicien peut juger utile de maintenir un statut en 25(OH)D stable, d’éviter les fortes doses non encadrées susceptibles de perturber le CYP3A4 ou la calcémie, et de surveiller selon le contexte la concentration sanguine de sirolimus, le calcium, le magnésium (magnésiurie accrue chez l’animal, PMID 21691056) et les signes d’infection. Tout symptôme inhabituel requiert un avis médical.",
  "guidance_en": "Discuss this combination strictly with the prescribing physician or pharmacist (no personal dosing advice is provided here). Patients prescribed sirolimus should avoid starting, stopping, or taking high-dose vitamin D3—and must never substitute prescription active analogs such as calcitriol—without medical supervision. Clinicians may prefer maintaining a stable 25(OH)D status rather than large swings, avoiding unsupervised megadoses that could affect CYP3A4 variability or calcium homeostasis, and monitoring sirolimus blood levels, serum calcium, magnesium (given animal renal magnesium wasting, PMID 21691056), and infection risk as clinically appropriate.",
  "pmids": [
    "21349923",
    "23386704",
    "35678297",
    "18754003",
    "34893133",
    "9394786",
    "21691056",
    "40188830"
  ],
  "refs": [
    {
      "label": "Lindh et al., Drug Metab Dispos (2011) - Seasonal sirolimus and vitamin D TDM",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21349923/"
    },
    {
      "label": "Björkhem-Bergman et al., Drug Metab Dispos (2013) - Vitamin D and 4beta-hydroxycholesterol RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23386704/"
    },
    {
      "label": "Tuey et al., J Clin Pharmacol (2022) - Cholecalciferol and oral midazolam CYP3A4 PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Schwartz, Clin Pharmacol Ther (2009) - Vitamin D and atorvastatin CYP3A4 interaction",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Li et al. (2021) - Calcitriol plus sirolimus RCT in chronic ITP",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34893133/"
    },
    {
      "label": "DailyMed (NLM/FDA) - Sirolimus prescribing information search",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.gx?query=sirolimus"
    }
  ]
}
```