<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_voglibose | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Voglibose (OTC×Rx)

**Verdict:** `NEUTRAL` | **Severity:** `1 / 4` (no clinically documented interaction)

### 1. Evidence Search Summary
A live NCBI PubMed search returned **no direct human clinical trial** evaluating cholecalciferol (vitamin D3) specifically with voglibose. The only direct PubMed hit linking both terms was an *in silico* molecular docking comparison (not a human study). Broader class and mechanistic evidence was therefore reviewed and verified live via PubMed `esummary`/`efetch`.

### 2. Pharmacokinetic Evaluation (Absorption, CYP450, Transporters)
- **Voglibose** (an oral α-glucosidase inhibitor approved in Japan and several Asian markets for postprandial hyperglycemia; PMIDs 24798092, 31593486) competitively inhibits brush-border maltase-glucoamylase in the small intestine. It has minimal systemic absorption, bypasses hepatic CYP450 metabolism, and is excreted predominantly unchanged in feces.
- **Vitamin D3 (cholecalciferol)** is absorbed via lipid micellar solubilization in the small intestine and undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation. Because voglibose inhibits carbohydrate hydrolysis rather than pancreatic lipase or bile acids, it does not replicate the fat-soluble vitamin malabsorption seen with orlistat or bile acid sequestrants (absent severe persistent diarrhea).
- **Human DDI precedents for voglibose:** Randomized human studies showed no clinically significant PK/PD alteration of warfarin (n = 12; prothrombin time ratio 0.97, S-warfarin AUC ratio 1.05, R-warfarin AUC ratio 1.01; PMID 9403289) or metformin (n = 22; Cmax ratio 0.98, AUC-τ ratio 0.99; PMID 25161160), supporting minimal systemic or gut-absorption interaction liability.

### 3. Pharmacodynamic Evaluation & Why This Is Not Classified as `SYNERGY`
- *In vitro* work showed cholecalciferol can inhibit α-glucosidase via a mixed-type hydrophobic mechanism with an IC50 of 1.28 × 10⁻⁴ mol/L (128 µmol/L) and Ki of 5.66 × 10⁻⁵ mol/L (PMID 26744303). Because normal human circulating vitamin D metabolites lie in the nanomolar range, this finding does **not** establish physiological synergy in vivo.
- In an Italian RCT of 239 vitamin D–deficient adults with type 2 diabetes (122 vitamin D3 vs. 117 placebo; PMID 32795167), correcting deficiency over 6 months lowered HbA1c from 7.6% to 7.1% (p < 0.05) and reduced background doses of metformin (p = 0.037), acarbose (class analog, not voglibose; p = 0.048), pioglitazone (p = 0.042), and insulin regimens.
- By contrast, pooled high-level evidence finds **no overall glycemic benefit**: a 35-RCT meta-analysis (n = 43,407; PMID 25062463) showed no significant effect on HOMA-IR (MD −0.04; 95% CI −0.30 to 0.22), HbA1c (MD −0.05%; 95% CI −0.12 to 0.03), or incident diabetes (OR 1.02; 95% CI 0.94 to 1.10), and an IPD meta-analysis of 12 RCTs with standardized LC-MS/MS 25(OH)D (n = 2,994; PMID 29868916) confirmed no effect on HbA1c or blood pressure (only expected 10–20% PTH suppression and minor subgroup LDL shifts).

### 4. Safety Framing & Clinical Guidance (Physician/Pharmacist Discussion Only)
- Because voglibose is a prescription medication, any vitamin D3 supplementation should be reviewed with the prescribing physician or pharmacist alongside serum 25(OH)D, renal function, and serum calcium.
- Routine vitamin D3 intakes should stay within the NIH Office of Dietary Supplements adult tolerable upper intake level (UL: **100 mcg / 4,000 IU per day** from all sources) unless higher repletion is prescribed under medical monitoring (hypercalcemia risk).
- Voglibose carries minimal intrinsic hypoglycemia risk in monotherapy (PMID 31593486). However, if co-prescribed with insulin or sulfonylureas, hypoglycemia remains a background regimen risk and must be rescued with **pure glucose** (monosaccharide) rather than sucrose, because α-glucosidase blockade delays disaccharide digestion.
- Evidence quality is **low-to-moderate indirect** (no direct pair RCT). Future dedicated PK/PD studies in voglibose-treated patients are needed before claiming additive glycemic efficacy.

### 5. Verified PMIDs & Reference Scope
PMIDs cited: 24798092, 31593486, 9403289, 25161160, 26744303, 32795167, 29868916, 25062463 (all verified live via NCBI PubMed `esummary`/`efetch`). External authority: NIH ODS Vitamin D Health Professional Fact Sheet.

```json
{
  "id": "vitamin_d3_plus_voglibose",
  "pair_a": "Vitamin D3",
  "pair_b": "Voglibose",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Voglibose",
  "name_en": "Vitamin D3 + Voglibose",
  "subtitle_fr": "Aucune interaction clinique documentée ; vigilance théorique si carence corrigée ou antidiabétiques associés",
  "subtitle_en": "No documented clinical interaction; monitor glycemic context if correcting deficiency or using add-on agents",
  "verdict_fr": "Association classée neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement démontrée chez l'humain entre le cholécalciférol (vitamine D3) et le voglibose. Le voglibose agit localement dans l'intestin grêle avec une absorption systémique minime et n'interagit ni avec les enzymes CYP450 hépatiques ni avec la lipase pancréatique. Aucun essai clinique humain n'a évalué directement cette paire. Toute décision d'associer une supplémentation à ce traitement sur ordonnance doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as neutral (severity 1/4): no clinically demonstrated pharmacokinetic or pharmacodynamic interaction exists in humans between cholecalciferol (vitamin D3) and voglibose. Voglibose acts locally in the small intestine with minimal systemic absorption and does not meaningfully engage hepatic CYP450 enzymes or pancreatic lipase. No dedicated human clinical trial has tested this exact pair. Because voglibose is a prescription medication, adding or adjusting vitamin D3 should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Pharmacocinétique : le voglibose inhibe de façon compétitive les α-glucosidases de la bordure en brosse intestinale (maltase-glucoamylase), est très peu absorbé, ne dépend pas du système CYP450 hépatique et est éliminé majoritairement dans les selles. Contrairement à l'orlistat ou aux chélateurs d'acides biliaires, il ne bloque pas l'émulsification ni l'absorption des graisses, laissant l'absorption micellaire de la vitamine D3 intacte (sauf diarrhée sévère persistante). Pharmacodynamique : une inhibition mixte de l'α-glucosidase par la vitamine D3 a été observée in vitro (IC50 = 128 µmol/L), mais à des concentrations très supérieures aux taux physiologiques sanguins, sans synergie clinique établie.",
  "mechanism_en": "Pharmacokinetics: voglibose competitively inhibits brush-border intestinal α-glucosidases (maltase-glucoamylase), is minimally absorbed systemically, bypasses hepatic CYP450 metabolism, and is mainly excreted unchanged in feces. Unlike lipase inhibitors (e.g., orlistat) or bile acid sequestrants, it does not impair lipid emulsification or micellar absorption of fat-soluble vitamin D3 unless severe persistent diarrhea occurs. Pharmacodynamics: vitamin D3 exhibits mixed-type α-glucosidase inhibition in vitro (IC50 = 128 µmol/L), yet at supra-physiological concentrations far above human nanomolar serum levels, leaving clinical synergy unproven.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a étudié directement la combinaison vitamine D3 + voglibose. Le profil d'interaction faible du voglibose est appuyé par des essais cliniques humains ne montrant aucun impact pharmacocinétique ou pharmacodynamique sur la warfarine (n = 12 ; rapport temps de prothrombine 0,97, AUC S-warfarine 1,05 ; PMID 9403289) ni sur la metformine (n = 22 ; AUC 0,99 ; PMID 25161160). Côté vitamine D3, un essai randomisé italien chez des diabétiques de type 2 carencés (n = 239) a observé une baisse d'HbA1c (7,6 % à 7,1 %) et des doses d'acarbose (analogue de classe, p = 0,048) ; toutefois, deux méta-analyses majeures (35 ECR, n = 43 407 ; IPD 12 ECR, n = 2 994) concluent à l'absence d'effet global sur l'HbA1c ou l'homéostasie glucidique.",
  "clinical_evidence_en": "No human clinical trial has directly evaluated vitamin D3 co-administered with voglibose. Voglibose's low drug-drug interaction potential is supported by human studies showing no pharmacokinetic or pharmacodynamic effect on warfarin (n = 12; prothrombin time ratio 0.97, S-warfarin AUC ratio 1.05; PMID 9403289) or metformin (n = 22; AUC ratio 0.99; PMID 25161160). For vitamin D3, an Italian RCT in deficient type 2 diabetes patients (n = 239) reported lower HbA1c (7.6% to 7.1%) and reduced acarbose doses (class analog, p = 0.048); however, two large meta-analyses (35 RCTs, n = 43,407; IPD of 12 RCTs, n = 2,994) found no overall benefit on HbA1c or glucose homeostasis.",
  "guidance_fr": "Discussion préalable avec le médecin prescripteur ou le pharmacien recommandée pour valider la pertinence et la posologie éventuelle de vitamine D3 selon le bilan 25(OH)D et l'ensemble du traitement. Aucun espacement horaire spécifique n'est requis par les données pharmacocinétiques disponibles. Ne pas dépasser la limite maximale tolérable adulte de référence (NIH ODS : 100 µg / 4 000 UI par jour toutes sources confondues) hors prescription surveillée (risque d'hypercalcémie). En cas de troubles digestifs sévères sous voglibose ou de traitement hypoglycémiant associé (sulfamides, insuline), un suivi glycémique et clinique médical reste indispensable ; traiter toute hypoglycémie par glucose pur et non par saccharose.",
  "guidance_en": "Discuss adding vitamin D3 with the prescribing physician or pharmacist to confirm clinical appropriateness and individualized monitoring based on serum 25(OH)D and full medication history. No specific dose separation is indicated from available pharmacokinetic evidence. Avoid exceeding the adult tolerable upper intake level (NIH ODS: 100 mcg / 4,000 IU per day from all sources) without medical supervision due to hypercalcemia risk. If severe GI intolerance occurs on voglibose, or if concomitant insulin or sulfonylureas are prescribed, rely on clinician-guided glucose monitoring; remember that hypoglycemia with α-glucosidase inhibitors must be treated with pure glucose rather than sucrose.",
  "pmids": [
    "24798092",
    "31593486",
    "9403289",
    "25161160",
    "26744303",
    "32795167",
    "29868916",
    "25062463"
  ],
  "refs": [
    {
      "label": "NIH ODS — Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "PubMed 31593486 — Alpha-Glucosidase Inhibitors Review (2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31593486/"
    },
    {
      "label": "PubMed 9403289 — Voglibose and Warfarin PK/PD Trial (1997)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9403289/"
    },
    {
      "label": "PubMed 26744303 — Vitamin D3 Alpha-Glucosidase Inhibition (2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26744303/"
    },
    {
      "label": "PubMed 32795167 — Vitamin D3 RCT in Deficient T2DM (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32795167/"
    },
    {
      "label": "PubMed 29868916 — Vitamin D IPD Meta-Analysis on HbA1c (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29868916/"
    }
  ]
}
```