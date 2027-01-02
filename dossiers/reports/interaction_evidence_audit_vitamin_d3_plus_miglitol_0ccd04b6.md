<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_miglitol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Miglitol

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (no established direct pharmacokinetic or pharmacodynamic interaction; physician/pharmacist discussion applies for prescription therapy).

### 1. Direct Human Evidence Gap
Targeted PubMed and Europe PMC searches found **no human clinical trials, PK interaction studies, or regulatory warnings** directly evaluating cholecalciferol (vitamin D3) with miglitol. The sole direct PubMed hit is an *in silico* dietary phytochemical docking study against α-glucosidase, not a human drug-supplement trial. The DailyMed/FDA prescribing information for miglitol tablets lists no interaction or warning involving vitamin D or other fat-soluble vitamins.

### 2. Pharmacokinetic Profile (No Direct Overlap)
- **Metabolism (CYP450 / UGT):** Miglitol is not metabolized in humans—no metabolites are detected in plasma, urine, or feces (FDA label; PMID 9239452). It cannot inhibit or induce vitamin D hydroxylases.
- **Protein Binding & Distribution:** Miglitol has negligible plasma protein binding (`< 4.0%`, Vd `0.18 L/kg`), ruling out displacement of vitamin D3 or 25(OH)D from vitamin D-binding protein.
- **Elimination:** Miglitol is cleared unchanged renally (`> 95%` in urine within 24 h after 25 mg; t½ `~2 h`, `0.4–1.8 h` in ADME profiling; PMID 9239452). Lipophilic cholecalciferol distributes to adipose tissue (t½ `~2 months`), 25(OH)D circulates with t½ `~15 days`, and 1,25(OH)2D has t½ `~15 hours` (PMID 18689406). No clearance competition exists.
- **GI Absorption & Transit:** Miglitol inhibits brush-border α-glucosidases (carbohydrates), not lipases. Unlike orlistat or olestra (which reduce vitamin D absorption; PMID 24915331), miglitol does not cause steatorrhea or block lipid-soluble vitamin uptake. It does increase breath hydrogen (`p = 0.005`) and accelerate mouth-to-cecum transit (`p = 0.04`) via carbohydrate malabsorption (n = 18; PMID 1427379). While healthy-volunteer studies show lower bioavailability of selected hydrophilic drugs (ranitidine `−60%`, propranolol `−40%`, digoxin `−19%` to `−28%`, not reproduced in diabetic patients on digoxin), Dash et al. (2018; PMID 28010166) find no alarming overall clinical DDI trend for α-glucosidase inhibitors (acarbose, voglibose, miglitol) requiring routine dose adjustments. Severe osmotic diarrhea could still transiently reduce enteral uptake of co-ingested supplements.

### 3. Pharmacodynamic Assessment (Why Not SYNERGY)
Indirect T2D evidence reflects deficiency correction rather than proven miglitol-specific synergy:
- **Derosa et al. (2022; PMID 32795167):** 6-month Italian RCT in vitamin D-deficient T2D adults (n = 239; 122 vitamin D3 vs. 117 placebo). HbA1c fell from `7.6%` (`60 mmol/mol`) to `7.1%` (`54 mmol/mol`) vs. baseline and placebo (`p < 0.05`), with lower doses of metformin (`p = 0.037`), **acarbose** (`p = 0.048`), pioglitazone (`p = 0.042`), and insulin units (`p = 0.031–0.037`).
- **Li et al. (2018; PMID 29562681):** Meta-analysis of 20 RCTs (n = 2,703) in T2D. Vitamin D raised 25(OH)D (WMD `33.98`, 95% CI `24.60–43.37`) and reduced HOMA-IR (SMD `−0.57`, 95% CI `−1.09 to −0.04`), with **no significant overall pooled reduction in HbA1c or FBG** (subgroup FBG gains occurred mainly in short-term, high-dose, or deficient individuals).

Given no direct miglitol trial and no adverse overlapping toxicity (miglitol monotherapy does not induce hypoglycemia), `NEUTRAL` (severity `1`) avoids both unproven synergy claims and unwarranted alarm.

### 4. Practical Guidance (Physician / Pharmacist Discussion Only)
Discuss any OTC vitamin D3 supplementation—and whether 25(OH)D testing is appropriate—with a physician or pharmacist. Independent safety limits remain relevant:
- **Upper Intake Limit:** EFSA (2023; PMID 37560437) sets an adult UL of `100 µg` vitamin D equivalents/day based on persistent hypercalciuria (LOAEL `250 µg/day`); Jones (2008; PMID 18689406) places toxicity above `750 nmol/L` plasma 25(OH)D and retains `250 nmol/L` as a prudent upper limit.
- **Renal Function:** Miglitol exposure increases with renal dysfunction and is not recommended when serum creatinine `> 2.0 mg/dL` (FDA label).
- **GI Symptoms & Hypoglycemia Rescue:** Report persistent diarrhea; if miglitol is paired with insulin or a sulfonylurea, treat hypoglycemia with oral glucose (dextrose), never sucrose.

```json
{
  "id": "vitamin_d3_plus_miglitol",
  "pair_a": "Vitamin D3",
  "pair_b": "Miglitol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Miglitol",
  "name_en": "Vitamin D3 + Miglitol",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe établie ; correction de carence à discuter avec le médecin ou le pharmacien",
  "subtitle_en": "No direct pharmacokinetic interaction established; deficiency correction to discuss with a physician or pharmacist",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune étude clinique humaine ni notice officielle ne documente d'interaction directe entre la vitamine D3 (cholécalciférol) et le miglitol. Le miglitol n'étant ni métabolisé ni inhibiteur des lipases, il n'interfère pas avec le métabolisme hépatique ou l'absorption lipidique de la vitamine D3. Des données indirectes de classe (acarbose, diabète de type 2) suggèrent une amélioration glycémique modeste en cas de carence en vitamine D corrigée, sans démontrer de synergie spécifique avec le miglitol. Une vigilance pratique mineure concerne les troubles digestifs osmotiques (diarrhée) susceptibles de modifier transitoirement l'absorption orale. La supplémentation doit rester encadrée par le médecin ou le pharmacien.",
  "verdict_en": "Neutral (severity 1/4): no human clinical trial or official drug label documents a direct interaction between vitamin D3 (cholecalciferol) and miglitol. Because miglitol is neither metabolized nor a lipase inhibitor, it does not interfere with hepatic vitamin D activation or dietary lipid absorption. Indirect class-level data (acarbose in type 2 diabetes) suggest modest glycemic improvement when baseline vitamin D deficiency is corrected, but this does not prove specific synergy with miglitol. A minor practical caveat is osmotic diarrhea from unabsorbed carbohydrates, which could transiently affect oral supplement uptake. Any supplementation alongside prescription miglitol should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Pharmacocinétique : le miglitol n'est pas métabolisé chez l'humain (aucun métabolite plasmatique, urinaire ou fécal), sa liaison aux protéines plasmatiques est négligeable (< 4 %) et il est éliminé sous forme inchangée dans les urines (> 95 % en 24 h à 25 mg, demi-vie ~2 h). Il n'existe donc ni compétition CYP450/UGT avec les hydroxylases de la vitamine D, ni déplacement de la protéine de liaison (DBP), ni clairance rénale commune avec le cholécalciférol (lipophile, demi-vie ~2 mois ; 25(OH)D ~15 jours). Absorption : le miglitol bloque les α-glucosidases de la bordure en brosse (glucides) et non les lipases ; contrairement à l'orlistat, il ne bloque pas directement l'absorption des vitamines liposolubles. Il accélère toutefois le transit bucco-cæcal par malabsorption glucidique. Pharmacodynamie : aucune toxicité additive attendue ; le miglitol seul n'induit pas d'hypoglycémie.",
  "mechanism_en": "Pharmacokinetics: miglitol undergoes no detectable metabolism in humans (no plasma, urinary, or fecal metabolites), exhibits negligible plasma protein binding (<4%), and is excreted unchanged in urine (>95% within 24 h at 25 mg; half-life ~2 h). Consequently, there is no CYP450/UGT clash with vitamin D hydroxylases, no vitamin D-binding protein displacement, and no shared renal clearance with lipophilic cholecalciferol (half-life ~2 months; 25(OH)D ~15 days). Absorption: miglitol reversibly inhibits brush-border α-glucosidases (carbohydrates), not lipases; unlike orlistat, it does not directly impair fat-soluble vitamin uptake. However, carbohydrate malabsorption can accelerate mouth-to-cecum transit. Pharmacodynamics: no additive toxicity is expected, and miglitol monotherapy does not cause hypoglycemia.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a évalué spécifiquement vitamine D3 + miglitol (la seule référence PubMed directe est un criblage in silico phytochimique). Dash et al. (2018) concluent qu'aucun inhibiteur de l'α-glucosidase (acarbose, voglibose, miglitol) ne présente de tendance alarmante d'interaction justifiant un ajustement systématique. Bien que le miglitol réduise l'exposition de certains médicaments hydrophiles chez le volontaire sain (ranitidine −60 %, propranolol −40 %, digoxine −19 % à −28 %), aucun effet n'est décrit pour les vitamines liposolubles. Indirectement, chez des diabétiques de type 2 carencés (Derosa et al., 2022, n = 239), la vitamine D3 a réduit l'HbA1c (7,6 % à 7,1 %, p < 0,05) et la dose d'acarbose (p = 0,048). Une méta-analyse (20 essais, n = 2 703) note une baisse de l'HOMA-IR (SMD −0,57) sans baisse globale significative de l'HbA1c.",
  "clinical_evidence_en": "No human clinical trial has directly evaluated vitamin D3 combined with miglitol (the sole direct PubMed hit is an in silico phytochemical docking study). Dash et al. (2018) appraised clinical PK data for α-glucosidase inhibitors (acarbose, voglibose, miglitol) and found no alarming interaction trend warranting routine dose adjustments. Although miglitol lowers bioavailability of selected hydrophilic drugs in healthy volunteers (ranitidine −60%, propranolol −40%, digoxin −19% to −28%), no such reduction is documented for fat-soluble vitamins. Indirectly, in a 6-month Italian RCT of vitamin D-deficient type 2 diabetes patients (Derosa et al., 2022; n=239), vitamin D3 reduced HbA1c (7.6% to 7.1%, p<0.05) and acarbose dose (p=0.048). A meta-analysis of 20 RCTs (n=2,703) showed lower HOMA-IR (SMD −0.57) without overall significant HbA1c reduction.",
  "guidance_fr": "Échanger avec le médecin traitant ou le pharmacien avant d'associer une supplémentation en vitamine D3 à un traitement sur ordonnance par miglitol, notamment pour déterminer l'intérêt d'un dosage sanguin de 25(OH)D et la pertinence d'une correction en cas de carence. Respecter la limite supérieure de sécurité européenne établie par l'EFSA (100 µg d'équivalents vitamine D/jour chez l'adulte) afin d'éviter hypercalciurie ou hypercalcémie, et vérifier indépendamment la fonction rénale (miglitol déconseillé si créatininémie > 2,0 mg/dL). En cas de diarrhée persistante liée au miglitol, signaler le symptôme au professionnel de santé car un transit très accéléré peut réduire l'absorption orale. Si le miglitol est associé à une insuline ou un sulfamide, seul le glucose (dextrose) corrige efficacement une hypoglycémie (pas le saccharose). Ne jamais modifier seul son traitement prescrit.",
  "guidance_en": "Discuss any vitamin D3 supplementation with a physician or pharmacist before combining it with prescription miglitol, particularly to assess whether serum 25(OH)D testing and deficiency correction are warranted. Observe the EFSA tolerable upper intake level for adults (100 µg vitamin D equivalents/day) to avoid hypercalciuria or hypercalcemia, and evaluate kidney function independently (miglitol is not recommended if serum creatinine exceeds 2.0 mg/dL). Report persistent miglitol-associated diarrhea, as markedly accelerated gut transit could reduce oral supplement absorption. When miglitol is co-prescribed with insulin or a sulfonylurea, remember that oral glucose (dextrose)—not sucrose—is required to treat hypoglycemia. Never alter prescription therapy without medical guidance.",
  "pmids": [
    "28010166",
    "9239452",
    "1427379",
    "24915331",
    "18689406",
    "32795167",
    "29562681",
    "37560437"
  ],
  "refs": [
    {
      "label": "DailyMed / FDA Label — Miglitol tablets (PK, renal impairment & drug interactions)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b8da2015-d254-2425-e053-2995a90acf0e"
    },
    {
      "label": "Dash et al. (2018) Xenobiotica — AGI clinical DDI reappraisal (PMID 28010166)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28010166/"
    },
    {
      "label": "Ahr et al. (1997) Arzneimittelforschung — Miglitol ADME/PK (PMID 9239452)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9239452/"
    },
    {
      "label": "Derosa et al. (2022) Int J Vitam Nutr Res — Vitamin D3 in T2D RCT (PMID 32795167)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32795167/"
    },
    {
      "label": "Borel et al. (2015) Crit Rev Food Sci Nutr — Vitamin D bioavailability (PMID 24915331)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24915331/"
    },
    {
      "label": "EFSA NDA Panel (2023) EFSA J — Vitamin D tolerable upper intake level (PMID 37560437)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```