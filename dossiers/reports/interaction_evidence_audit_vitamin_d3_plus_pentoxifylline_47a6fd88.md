<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pentoxifylline | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Pentoxifylline (OTC × Rx)

## 1. Classification & Overall Verdict
- **Pair:** Vitamin D3 (cholecalciferol, OTC) + Pentoxifylline (Rx hemorheologic methylxanthine / PDE inhibitor)
- **Verdict / Interaction Type:** `NEUTRAL` (Severity: **1 / 4** — benign / no documented direct interaction)
- **Direct Evidence Quality:** Very low (**0 randomized controlled trials, 0 human PK interaction studies, and 0 adverse-interaction case reports** in PubMed).

No direct pharmacokinetic or pharmacodynamic interaction—and no proven human clinical synergy—has been demonstrated between oral cholecalciferol and pentoxifylline. Standard interaction checks (Drugs.com) report no known direct alerts. Note a common confusion: pentoxifylline is extensively paired clinically with **vitamin E (tocopherol)** for radiation-induced fibrosis, **not** vitamin D3.

## 2. Pharmacokinetic Evaluation (CYP / Transporters / Clearance)
- **Vitamin D3 (cholecalciferol):** Fat-soluble secosteroid sequentially converted by **CYP2R1/CYP27A1** and **CYP27B1** to active 1,25-dihydroxyvitamin D3 (calcitriol), and deactivated by multiple enzymes including **CYP24A1** and **CYP3A4**; calcitriol can transcriptionally induce **CYP3A4/CYP3A5** via VDR/RXRα binding (PMID 31867158).
- **Pentoxifylline:** Metabolized in erythrocytes and liver to active metabolites (reductive **M-I**, oxidative **M-IV/M-V**), excreted >95% renally as metabolites, with no CYP enzyme induction on official FDA labeling. In humans (n = 20), smoking raises oral clearance (0.22 ± 0.08 vs 0.15 ± 0.06 L/min/kg, p < 0.05) and lowers M-I AUCss (1438 ± 819 vs 2864 ± 1375 ng·h/mL, p < 0.02; PMID 1474168). In murine and microsomal models, ciprofloxacin elevates pentoxifylline exposure via CYP1A2-related inhibition (PMID 15194011). In human renal insufficiency (n = 25), parent drug and M-I do not accumulate significantly, whereas **M-IV and M-V accumulate significantly** with CrCl < 80 mL/min and especially < 30 mL/min (PMID 8826548).
- **Interaction Potential:** No overlapping major metabolic bottleneck, no chelation or fat-absorption conflict, and no established transporter inhibition link the two agents. Although calcitriol induces CYP3A4 (PMID 31867158), CYP3A4 is not a major clearance route for pentoxifylline.

## 3. Pharmacodynamic Context & Shared Comorbidities
- **Anti-Inflammatory Overlap (Unproven Synergy):** Both agents modulate inflammatory cytokines including TNF-α (PMID 7525668, 29486908). Without controlled human coadministration trials, classifying this pair as `SYNERGY` is unsupported.
- **Shared Renal / Calcification Context:** Kidney impairment affects each agent independently: pentoxifylline metabolites M-IV/M-V accumulate (PMID 8826548), while excessive or unmonitored vitamin D intake can contribute to hypercalcemia and vascular calcification, including rare calciphylaxis contexts in kidney failure (PMID 38169875).

## 4. Literature Audit (Direct PubMed Search)
Searching PubMed for `pentoxifylline` combined with `vitamin D` / `cholecalciferol` / `ergocalciferol` / `calcitriol` yields **18 records total**, none evaluating combined oral therapy:
- **PMID 39853434 (2025, Arch Dermatol Res):** Three-arm keloid study (n = 45) comparing **separate intralesional** triamcinolone, pentoxifylline, and vitamin D monotherapies—not systemic coadministration.
- **PMID 29486908 (2018, J Formos Med Assoc):** Diabetic kidney disease review discussing pentoxifylline and paricalcitol separately.
- **PMID 38169875 (2023, Clin Nephrol Case Stud):** Ophthalmic calciphylaxis case series in kidney failure; highlights calcium-phosphate vigilance rather than a direct D3–pentoxifylline reaction.
- **PMID 7525668 (1994, J Am Acad Dermatol):** Contact dermatitis review citing pentoxifylline and vitamin D3 derivatives individually.

## 5. Safety Guidance (Physician/Pharmacist Discussion Only)
Pentoxifylline is a **prescription medication**. Confirm concurrent vitamin D3 use with the prescribing physician or pharmacist—never self-adjust prescription dosing. Key review checkpoints include renal function (eGFR/CrCl), serum calcium/phosphorus for high-dose vitamin D or active analogs, and **distinct pentoxifylline Rx interactions** (bleeding risk with anticoagulants/antiplatelets/NSAIDs, INR monitoring with vitamin K antagonists, theophylline toxicity, and strong CYP1A2 inhibitors such as ciprofloxacin or fluvoxamine).

```json
{
  "id": "vitamin_d3_plus_pentoxifylline",
  "pair_a": "Vitamin D3",
  "pair_b": "Pentoxifylline",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pentoxifylline",
  "name_en": "Vitamin D3 + Pentoxifylline",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou clinique directe documentée chez l’humain ; revue médicale conseillée selon le terrain rénal.",
  "subtitle_en": "No documented direct PK or clinical interaction in humans; physician or pharmacist review advised based on renal context.",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction médicamenteuse directe ni synergie clinique humaine prouvée n’existe entre la vitamine D3 (cholécalciférol) et la pentoxifylline. Sur PubMed, les 18 résultats croisés n’incluent aucun essai de co-administration orale ni étude d’interaction pharmacocinétique. À ne pas confondre avec l’association pentoxifylline + vitamine E (tocophérol), étudiée contre la fibrose radique. Comme la pentoxifylline est un médicament sur ordonnance, toute association reste à valider avec un médecin ou un pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no direct drug-drug interaction and no proven human clinical synergy are documented between vitamin D3 (cholecalciferol) and pentoxifylline. Across 18 PubMed cross-mentions, there are no oral coadministration trials or pharmacokinetic interaction studies. Do not confuse this pair with pentoxifylline + vitamin E (tocopherol), which is studied for radiation-induced fibrosis. Because pentoxifylline is a prescription drug, confirm concurrent use with a physician or pharmacist.",
  "mechanism_fr": "Absence de chevauchement métabolique majeur documenté. Le cholécalciférol est activé par CYP2R1/CYP27A1 puis CYP27B1, et inactivé par CYP24A1 et CYP3A4 ; le calcitriol peut induire CYP3A4/CYP3A5 via VDR/RXRα (PMID 31867158). La pentoxifylline est une méthylxanthine hémorhéologique transformée dans les érythrocytes et le foie en métabolites actifs (M-I, M-IV, M-V) éliminés à plus de 95 % dans l’urine. Le tabagisme accélère sa clairance orale (PMID 1474168), la ciprofloxacine augmente son exposition dans un modèle murin/microsomal lié au CYP1A2 (PMID 15194011) et l’insuffisance rénale entraîne l’accumulation de M-IV et M-V (PMID 8826548). Aucune chélation, compétition d’absorption ni inhibition de transporteur n’est établie entre les deux molécules.",
  "mechanism_en": "No major overlapping metabolic pathway is documented. Cholecalciferol is activated by CYP2R1/CYP27A1 and CYP27B1, and deactivated by CYP24A1 and CYP3A4; calcitriol can transcriptionally induce CYP3A4/CYP3A5 via VDR/RXRα (PMID 31867158). Pentoxifylline is a methylxanthine hemorheologic agent converted in erythrocytes and liver to active metabolites (M-I, M-IV, M-V), eliminated >95% renally. Smoking raises oral clearance (PMID 1474168), ciprofloxacin elevates exposure in murine/microsomal CYP1A2-related models (PMID 15194011), and renal impairment accumulates M-IV and M-V (PMID 8826548). No chelation, fat-absorption conflict, or transporter interaction links vitamin D3 and pentoxifylline.",
  "clinical_evidence_fr": "Données humaines directes absentes : aucun essai contrôlé randomisé, aucune étude de pharmacocinétique croisée ni aucun cas d’interaction indésirable entre cholécalciférol oral et pentoxifylline n’est recensé dans PubMed. L’essai dermatologique récent sur les chéloïdes (n = 45, PMID 39853434) compare trois monothérapies intralésionnelles distinctes (corticoïde, pentoxifylline, vitamine D), sans association. La revue sur la néphropathie diabétique (PMID 29486908) et celle sur la dermatite de contact (PMID 7525668) citent les deux pistes séparément. La série de cas de calciphylaxie ophtalmique (PMID 38169875) rappelle uniquement la vigilance phospho-calcique en insuffisance rénale, sans démontrer d’interaction directe avec la pentoxifylline.",
  "clinical_evidence_en": "Direct human evidence is absent: PubMed lists no randomized controlled trial, no crossover PK study, and no adverse-interaction case report testing oral cholecalciferol plus pentoxifylline. The recent keloid trial (n = 45, PMID 39853434) evaluated separate intralesional monotherapy arms (steroid, pentoxifylline, vitamin D), not combined use. Reviews of diabetic kidney disease (PMID 29486908) and allergic contact dermatitis (PMID 7525668) discuss the two classes separately. The ophthalmic calciphylaxis case series (PMID 38169875) highlights calcium-phosphate vigilance in kidney failure rather than a direct vitamin D3–pentoxifylline interaction.",
  "guidance_fr": "Discussion obligatoire avec le médecin prescripteur ou le pharmacien (la pentoxifylline est un médicament Rx ; aucun conseil de posologie personnelle). En l’absence d’interaction directe connue, le point de vigilance porte surtout sur le terrain : en insuffisance rénale, les métabolites M-IV/M-V de la pentoxifylline s’accumulent (PMID 8826548) et de fortes doses de vitamine D ou des analogues actifs exposent à l’hypercalcémie et aux calcifications vasculaires. Signalez aussi tout autre traitement associé à la pentoxifylline (anticoagulants, antiagrégants, AINS, théophylline, inhibiteurs forts du CYP1A2 comme ciprofloxacine ou fluvoxamine).",
  "guidance_en": "Discuss with the prescribing physician or pharmacist only (pentoxifylline is an Rx agent; no personal dosing advice). With no known direct interaction, clinical review centers on comorbidities: in renal impairment, pentoxifylline metabolites M-IV/M-V accumulate (PMID 8826548), while high-dose vitamin D or active analogs warrant calcium-phosphorus vigilance to avoid hypercalcemia and vascular calcification. Also disclose concurrent medications that do interact with pentoxifylline (anticoagulants, antiplatelets, NSAIDs, theophylline, or strong CYP1A2 inhibitors such as ciprofloxacin or fluvoxamine).",
  "pmids": [
    "39853434",
    "29486908",
    "38169875",
    "7525668",
    "15194011",
    "8826548",
    "1474168",
    "31867158"
  ],
  "refs": [
    {
      "label": "PubMed 39853434 — Keloid trial: intralesional PTX vs steroid vs vitamin D (2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39853434/"
    },
    {
      "label": "PubMed 8826548 — Pentoxifylline multiple-dose PK in renal insufficiency (1996)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8826548/"
    },
    {
      "label": "PubMed 15194011 — CYP1A2/CYP2E1 in pentoxifylline-ciprofloxacin interaction (2004)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15194011/"
    },
    {
      "label": "PubMed 31867158 — VDR regulation of CYP3A gene expression (2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31867158/"
    },
    {
      "label": "PubMed 38169875 — Calciphylaxis ophthalmic mimic case series (2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38169875/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```