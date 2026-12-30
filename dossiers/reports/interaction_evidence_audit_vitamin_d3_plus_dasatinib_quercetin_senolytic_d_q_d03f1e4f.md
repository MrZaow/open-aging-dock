<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dasatinib_quercetin_senolytic_d_q | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Dasatinib + Quercetin (Senolytic D+Q)

### Verdict & Classification
- **Classification:** `CAUTION` (**Severity 2/4** — mild-to-moderate monitoring caution; no absolute contraindication demonstrated).
- **Medical framing:** Dasatinib is a prescription BCR-ABL/Src-family tyrosine kinase inhibitor (TKI), and intermittent D+Q is an **investigational, off-label senolytic regimen**. Decisions on co-administration, lab screening, or vitamin D3 repletion belong strictly to **physician/pharmacist discussion**.

### 1. Pharmacokinetic Analysis (CYP3A4, P-gp/BCRP, Gastric pH)
- **Dasatinib baseline profile:** Per DailyMed/FDA Sprycel prescribing information, dasatinib is primarily metabolized by **CYP3A4** (sensitive to inducers/inhibitors) and shows pH-dependent oral absorption.
- **Vitamin D3 / VDR → CYP3A4 axis:** Active 1,25-(OH)2D3 activates VDR to induce intestinal CYP3A4. In humans, VDR polymorphisms (*BsmI* rs1544410, *Cdx2*, *GATA*) and seasonal UV shifts associate with duodenal CYP3A4 mRNA and oral midazolam disposition (Thirumaran et al., *Biochem Pharmacol* 2012; PMID `22484315`). In atorvastatin-treated patients (*n*=16), cholecalciferol 800 IU/day × 6 weeks lowered atorvastatin and active metabolite levels (*P* < 0.001; Schwartz, *Clin Pharmacol Ther* 2009; PMID `18754003`).
- **Preclinical D3 × dasatinib PK:** In C57BL/6J and *hCYP3A4* transgenic mice, vitamin D3 deficiency reduced duodenal (not hepatic) *Cyp3a11*/*hCYP3A4* and raised *Mdr1a*, *Bcrp*, and *Mrp4*, yet **did not change overall oral dasatinib AUC**; only a transient rise at *t* = 0.25 h occurred in deficient males (Annu et al., *PLoS One* 2021; PMID `34669728`).
- **Quercetin within D+Q:** At 500 mg TID × 7 days (*n*=12), quercetin increased oral fexofenadine AUC by 55% (*P* < 0.001) and *Cmax* by 68% (*P* = 0.006), lowering oral clearance 37% via **P-gp inhibition** (Kim et al., *Eur J Clin Pharmacol* 2009; PMID `19221726`). At 1500 mg/day × 7 days (*n*=10), repeated quercetin showed a trend toward *lower* oral midazolam AUC (GMR 0.82; 90% CI 0.61–1.10), unlike a single dose (Nguyen et al., *J Pharm Sci* 2015; PMID `25988261`). Together, vitamin D3 and quercetin create **theoretical, bidirectional intestinal CYP3A4/P-gp uncertainty** without direct human PK data on the three-way stack.
- **Formulation caveat:** Plain cholecalciferol does not buffer gastric acid, whereas alkaline calcium/antacid/vitamin D combination tablets can impair pH-dependent dasatinib absorption if taken together.

### 2. Pharmacodynamic & Receptor Interactions
- **Hypocalcemia, mineral balance & QTc:** Sprycel labeling highlights hypocalcemia and QT prolongation precautions. A clinical case reported **severe hypocalcemia and long QT** after low-dose dasatinib in an 84-year-old woman with CKD and osteoporosis on denosumab, compounded by **vitamin D deficiency**, resolving after dasatinib discontinuation and calcium administration (Shiroshita et al., *Cureus* 2023; PMID `38084162`). Correcting deficiency helps mitigate vulnerability, while excessive unmonitored vitamin D3 risks hypercalcemia (especially in CKD).
- **Quercetin × VDR synergy refuted:** Controlled reporter assays (HEK-293, HepG2, Caco-2, LS180) and molecular docking confirmed quercetin and related flavonols are **not agonists of human, mouse, or rat VDR** (Lau et al., *J Steroid Biochem Mol Biol* 2016; PMID `27041117`).
- **D+Q phase 2 context:** In postmenopausal women (*n*=60, NCT04313634; Farr et al., *Nat Med* 2024; PMID `38956196`), intermittent D+Q showed no primary CTx difference at 20 weeks (*P* = 0.611), P1NP +16% at weeks 2–4 (*P* = 0.020, 0.024) but NS at week 20, no serious adverse events, and exploratory radius BMD gain (+2.7%, *P* = 0.004) in the high *p16* tertile. No human RCT isolates vitamin D3 synergy with D+Q.

### 3. Clinical Evidence Gaps & Monitoring Discussion Points
- No direct human DDI trial or factorial RCT tests Vitamin D3 + D+Q, and intermittent senolytic schedules differ from continuous daily oncology dasatinib dosing.
- Discuss with the prescribing physician/pharmacist: 25-OH vitamin D, calcium, phosphate, magnesium, potassium, renal function, and ECG/QTc where indicated; separating alkaline calcium/antacids from dasatinib; and avoiding unsupervised high-dose vitamin D3 or off-label D+Q.

```json
{
  "id": "vitamin_d3_plus_dasatinib_quercetin_senolytic_d_q",
  "pair_a": "Vitamin D3",
  "pair_b": "Dasatinib + Quercetin (Senolytic D+Q)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Dasatinib + Quercétine (sénolytique D+Q)",
  "name_en": "Vitamin D3 + Dasatinib + Quercetin (Senolytic D+Q)",
  "subtitle_fr": "Aucune étude clinique directe ; modulation théorique CYP3A4/P-gp et vigilance calcémie/QTc sous dasatinib (surveillance médicale requise).",
  "subtitle_en": "No direct human DDI trial; theoretical CYP3A4/P-gp modulation and calcium/QTc monitoring considerations with Rx dasatinib.",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication absolue démontrée. Aucun essai clinique humain n'évalue directement l'interaction pharmacocinétique ou pharmacodynamique entre la vitamine D3 (cholécalciférol) et le protocole sénolytique dasatinib + quercétine (D+Q). En pratique clinique, corriger une carence en vitamine D est pertinent avant un traitement par dasatinib (risque d'hypocalcémie et d'allongement du QTc), mais l'automédication non encadrée ou les fortes doses exposent à des incertitudes sur CYP3A4, P-gp et l'équilibre phosphocalcique. Le dasatinib étant un inhibiteur de tyrosine kinase soumis à prescription (hors AMM en sénothérapie), toute association doit être discutée avec le médecin prescripteur et le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4), with no established absolute contraindication. No human clinical trial directly evaluates pharmacokinetic or pharmacodynamic interactions between vitamin D3 (cholecalciferol) and the investigational senolytic regimen dasatinib + quercetin (D+Q). Clinically, correcting vitamin D deficiency is relevant before dasatinib exposure (hypocalcemia and QTc risks), yet unsupervised or high-dose supplementation creates uncertainty around CYP3A4/P-gp modulation and calcium-phosphate balance. Because dasatinib is a prescription tyrosine kinase inhibitor used off-label in senolytic research, any co-administration must be reviewed with the prescribing physician and pharmacist.",
  "mechanism_fr": "Trois axes principaux sont impliqués. (1) Métabolisme CYP3A4 : le dasatinib est un substrat majeur du CYP3A4 ; le calcitriol (1,25-(OH)2D3) active le récepteur VDR et induit le CYP3A4 intestinal chez l'humain, avec un effet modeste et variable selon les substrats. (2) Transport P-gp/BCRP et quercétine : la quercétine à doses répétées inhibe la glycoprotéine P (P-gp) intestinale et module le CYP3A de façon bidirectionnelle, sans activer directement le VDR humain selon des essais cellulaires et in silico contrôlés. (3) Homéostasie minérale et pH : le dasatinib expose à l'hypocalcémie, l'hypophosphatémie et un risque potentiel d'allongement du QTc (aggravés par une carence en vitamine D). Le cholécalciférol pur n'alcalinise pas l'estomac, contrairement aux associations calcium/antiacides susceptibles de réduire l'absorption pH-dépendante du dasatinib.",
  "mechanism_en": "Three axes are relevant. (1) CYP3A4 metabolism: dasatinib is a primary CYP3A4 substrate; active 1,25-(OH)2D3 binds VDR and transcriptionally induces intestinal CYP3A4 in humans, though clinical effect sizes vary by substrate. (2) P-gp/BCRP and quercetin: short-term repeated quercetin inhibits intestinal P-gp and shows bidirectional CYP3A modulation, while controlled cell-based and in silico data refute direct activation of human VDR by quercetin. (3) Mineral balance and gastric pH: dasatinib carries risks of hypocalcemia, hypophosphatemia, and potential QTc prolongation (worsened by vitamin D deficiency). Plain cholecalciferol does not meaningfully alter gastric pH, whereas combined alkaline calcium/antacid formulations could impair pH-dependent dasatinib absorption.",
  "clinical_evidence_fr": "Aucune étude clinique directe n'évalue D3 + D+Q. Chez la souris, le statut en D3 modifie Cyp3a11/hCYP3A4 et Mdr1a/Bcrp duodénaux sans changer l'ASC orale du dasatinib (seule hausse transitoire à 0,25 h chez les mâles carencés ; PMID 34669728). Chez l'humain, les polymorphismes VDR et les saisons sont liés au CYP3A4 intestinal et au midazolam oral (PMID 22484315), et 800 UI/j de D3 (6 sem., n=16) abaissent l'atorvastatine (P<0,001 ; PMID 18754003). La quercétine répétée hausse l'ASC de fexofénadine de +55 % (inhibition P-gp, n=12 ; PMID 19221726) mais tend à réduire celle du midazolam oral (GMR 0,82 ; PMID 25988261). Un cas relie dasatinib, carence en D3 et dénosumab à une hypocalcémie sévère avec QT long (PMID 38084162). La quercétine n'active pas le VDR humain (PMID 27041117), et l'essai D+Q NCT04313634 (n=60 ; PMID 38956196) n'a pas testé de synergie D3.",
  "clinical_evidence_en": "No direct human DDI trial evaluates D3 + D+Q. In mice, D3 status altered duodenal Cyp3a11/hCYP3A4 and Mdr1a/Bcrp without changing oral dasatinib AUC (transient 0.25 h rise in deficient males only; PMID 34669728). In humans, VDR polymorphisms and seasonality associate with intestinal CYP3A4 and oral midazolam PK (PMID 22484315), and vitamin D3 (800 IU/d × 6 wk, n=16) lowered atorvastatin exposure (P<0.001; PMID 18754003). Repeated quercetin raised fexofenadine AUC +55% (P-gp inhibition, n=12; PMID 19221726) yet trended toward lower oral midazolam AUC (GMR 0.82; PMID 25988261). A case report linked dasatinib, vitamin D deficiency, and denosumab to severe hypocalcemia and long QT (PMID 38084162). Controlled assays refute quercetin VDR agonism (PMID 27041117), and D+Q phase 2 RCT NCT04313634 (n=60; PMID 38956196) did not test D3 synergy.",
  "guidance_fr": "Ne jamais initier, associer ni ajuster le dasatinib ou un protocole D+Q sans avis du médecin prescripteur et du pharmacien. Si une supplémentation en vitamine D3 est envisagée, demander un bilan préalable (25-OH vitamine D, calcémie, phosphatémie, magnésémie, kaliémie, fonction rénale et ECG/QTc si indiqué) afin d'éviter aussi bien une carence (risque d'hypocalcémie/QT long sous dasatinib) qu'un excès exposant à l'hypercalcémie, en particulier en cas d'insuffisance rénale ou de traitement antirésorptif (dénosumab). Éviter les fortes doses non prescrites et distinguer le cholécalciférol seul des comprimés combinés au calcium ou antiacides alcalins susceptibles d'altérer l'absorption pH-dépendante du dasatinib. Consulter rapidement en cas de crampes, paresthésies, palpitations, dyspnée ou saignements.",
  "guidance_en": "Never start, combine, or adjust dasatinib or a D+Q regimen without consulting the prescribing physician and pharmacist. Discuss baseline laboratory screening (25-OH vitamin D, calcium, phosphate, magnesium, potassium, renal function, and ECG/QTc when indicated) to avoid both deficiency (hypocalcemia/long-QT vulnerability with dasatinib) and excessive dosing (hypercalcemia risk, especially in CKD or concurrent denosumab therapy). Avoid unsupervised mega-doses and distinguish plain cholecalciferol from alkaline calcium/antacid combination tablets that may impair pH-dependent dasatinib absorption. Seek prompt medical evaluation for muscle cramps, paresthesia, palpitations, dyspnea, or unusual bleeding.",
  "pmids": [
    "34669728",
    "18754003",
    "22484315",
    "38084162",
    "19221726",
    "25988261",
    "27041117",
    "38956196"
  ],
  "refs": [
    {
      "label": "Annu et al., PLoS One 2021 — Vitamin D status and dasatinib PK in mice (PMID 34669728)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34669728/"
    },
    {
      "label": "Schwartz JB, Clin Pharmacol Ther 2009 — Vitamin D and atorvastatin CYP3A4 PK (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Thirumaran et al., Biochem Pharmacol 2012 — VDR, intestinal CYP3A4 & midazolam (PMID 22484315)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22484315/"
    },
    {
      "label": "Shiroshita et al., Cureus 2023 — Dasatinib hypocalcemia, long QT & vitamin D deficiency (PMID 38084162)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38084162/"
    },
    {
      "label": "Kim et al., Eur J Clin Pharmacol 2009 — Quercetin inhibits P-gp (fexofenadine) (PMID 19221726)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19221726/"
    },
    {
      "label": "DailyMed / FDA Prescribing Information — Sprycel (dasatinib) tablets",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4764f37b-c9e6-4ede-bcc2-8a03b7c521df"
    }
  ]
}
```