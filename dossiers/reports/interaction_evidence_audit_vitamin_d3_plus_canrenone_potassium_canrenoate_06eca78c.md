<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_canrenone_potassium_canrenoate | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Canrenone (Potassium Canrenoate)

**Classification:** `CAUTION` | **Severity:** `2 / 4` (moderate, indirect/contextual risk) | **Pair Type:** OTC × Rx

### 1. Executive Summary
There is **no direct human clinical trial, pharmacokinetic drug–drug interaction (DDI) study, or case report** showing a direct adverse interaction or proven synergy between **vitamin D3 (cholecalciferol)** and **canrenone / potassium canrenoate**. The single pre-fetched direct PubMed hit (PMID `8528747`, *J Mol Med*, 1995) is a conceptual review of rapid nongenomic steroid action and provides no clinical interaction data.

A `CAUTION` (severity 2) rating is assigned because canrenone/potassium canrenoate is a prescription mineralocorticoid receptor antagonist (MRA) carrying established risks of **hyperkalemia** and **acute kidney injury (AKI)**, whereas excess vitamin D3 (especially with calcium supplements) can cause **hypercalcemia, dehydration, and renal impairment**, indirectly amplifying electrolyte risk.

### 2. Pharmacokinetic Evaluation
- **Canrenone & Potassium Canrenoate:** Potassium canrenoate is a water-soluble salt/prodrug converted in vivo to **canrenone**, the active steroidal MRA metabolite also formed from spironolactone. PBPK modeling (PMID `40143132`, *Pharmaceuticals*, 2025) describes esterase (CES1)-mediated conversion to active metabolites (canrenone and 7α-thiomethylspironolactone) alongside CYP3A4 involvement in related disposition.
- **Vitamin D3 (Cholecalciferol):** Absorbed intestinally as a lipophilic secosteroid and activated by hepatic 25-hydroxylation and renal 1α-hydroxylation. No chelation, absorption interference, or clinically established CYP/P-gp/UGT pharmacokinetic interaction with canrenone/potassium canrenoate is documented at standard intakes.

### 3. Pharmacodynamic & Clinical Class Evidence
- **Distinct from Thiazide Diuretics:** Reviews (PMID `34774245`, *Endocrinol Metab Clin North Am*, 2021; PMID `36282253`, *JAMA*, 2022) note that thiazides promote hypercalcemia via enhanced proximal renal calcium reabsorption, whereas vitamin D increases intestinal calcium absorption, renal reabsorption, and bone resorption. Canrenone lacks the thiazide hypercalcemic mechanism.
- **Hyperkalemia & Renal Risk with Canrenone / MRAs:**
  - **ALBATROSS RCT** (n = 1,603; IV potassium canrenoate 200 mg bolus then oral spironolactone 25 mg/day; PMID `27102506`, *J Am Coll Cardiol*, 2016): hyperkalemia >5.5 mmol/L occurred in **3% vs 0.2%** (*p* < 0.0001).
  - **Cochrane CKD Review** (44 studies, n = 5,745; incl. spironolactone, canrenone, eplerenone, finerenone plus ACEi/ARB; PMID `33107592`, 2020): MRAs probably increase **hyperkalemia** (RR 2.17, 95% CI 1.47–3.22; moderate certainty) and **AKI** (RR 2.04, 95% CI 1.05–3.97; moderate certainty), and may lower eGFR (MD −3.00 mL/min/1.73 m², low certainty).
  - **RESEARCH Meta-Analysis** (14 RCTs, n = 12,213 in chronic HF; PMID `31364027`, *Heart Fail Rev*, 2020): mortality conclusions were confirmed for spironolactone (HR 0.69) and eplerenone (HR 0.82), while no conclusion could be drawn for canrenone alone (HR 0.50, 95% CI 0.17–1.45).
- **Indirect Vitamin D3 Toxicity Pathway:** Severe or rapid hypercalcemia (≥14 mg/dL or >3.5 mmol/L; PMID `36282253`) causes nausea, vomiting, and **dehydration**, potentially triggering AKI and worsening potassium retention under MRA therapy—particularly in CKD, heart failure, or older adults.
- **Lack of Proven Synergy:** In the **EPATH RCT** (n = 97 completing, primary hyperparathyroidism; PMID `28918310`, *Bone*, 2017), 8 weeks of MR blockade with eplerenone had **no significant effect** on bone turnover markers (TRAP 5b, beta-crosslaps, P1NP, osteocalcin, BALP).

### 4. Clinical Safety Framing (Physician/Pharmacist Discussion Only)
Canrenone and potassium canrenoate are prescription-only agents used in vulnerable cardiovascular, hepatic, or renal patients. **All vitamin D3 supplementation, dose adjustments, calcium co-use, and monitoring decisions must be discussed with the prescribing physician or pharmacist.** Avoid unsupervised high-dose vitamin D3 and ask whether monitoring **serum potassium, albumin-adjusted/ionized calcium, and creatinine/eGFR** is warranted. No personal dosing advice is provided.

```json
{
  "id": "vitamin_d3_plus_canrenone_potassium_canrenoate",
  "pair_a": "Vitamin D3",
  "pair_b": "Canrenone (Potassium Canrenoate)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Canrénone (canrénoate de potassium)",
  "name_en": "Vitamin D3 + Canrenone (Potassium Canrenoate)",
  "subtitle_fr": "Aucune interaction directe documentée, mais surveillance indirecte du potassium, du calcium et de la fonction rénale recommandée.",
  "subtitle_en": "No direct interaction established, but indirect potassium, calcium, and renal monitoring is warranted under medical supervision.",
  "verdict_fr": "Prudence modérée (sévérité 2/4). Aucune interaction pharmacocinétique directe ni synergie clinique prouvée n'existe entre la vitamine D3 (cholécalciférol) et la canrénone (ou le canrénoate de potassium). Toutefois, comme cet antagoniste des récepteurs minéralocorticoïdes (ARM) expose à l'hyperkaliémie et à l'insuffisance rénale aiguë, et que des doses excessives de vitamine D3 peuvent induire une hypercalcémie avec déshydratation, un avis médical ou pharmaceutique reste nécessaire avant d'associer ou d'ajuster une supplémentation.",
  "verdict_en": "Moderate caution (severity 2/4). No direct pharmacokinetic interaction or proven clinical synergy is documented between vitamin D3 (cholecalciferol) and canrenone (or potassium canrenoate). However, because this mineralocorticoid receptor antagonist (MRA) carries hyperkalemia and acute kidney injury risks, while excessive vitamin D3 can cause hypercalcemia and dehydration, physician or pharmacist review is advised before starting or changing supplementation.",
  "mechanism_fr": "Contrairement aux diurétiques thiazidiques qui réduisent l'excrétion rénale du calcium et favorisent directement l'hypercalcémie, la canrénone (métabolite actif de la spironolactone et du canrénoate de potassium, formé via les voies estérases/CES1 avec implication de CYP3A4 dans le métabolisme associé) bloque le récepteur minéralocorticoïde au tube distal/collecteur, limitant l'excrétion du potassium. Aucune chélation, interférence d'absorption intestinale ni inhibition enzymatique clinique majeure n'est démontrée avec le cholécalciférol. Le risque est surtout pharmacodynamique et indirect : une hypercalcémie liée à un excès de vitamine D3 (surtout avec du calcium) peut provoquer déshydratation et atteinte rénale, aggravant alors la rétention potassique sous ARM.",
  "mechanism_en": "Unlike thiazide diuretics—which reduce renal calcium excretion and promote hypercalcemia directly—canrenone (the active metabolite of spironolactone and potassium canrenoate, linked to CES1 esterase conversion with CYP3A4 involvement in related metabolism) blocks mineralocorticoid receptors in the distal nephron to spare potassium. No chelation, gut absorption interference, or clinically significant CYP/P-gp interaction with cholecalciferol is established. Instead, risk is indirect and pharmacodynamic: excess vitamin D3 (especially with calcium) increases intestinal calcium absorption and can trigger hypercalcemia, dehydration, and renal impairment, thereby amplifying MRA-associated potassium retention.",
  "clinical_evidence_fr": "Les preuves directes manquent : la recherche PubMed sur cette paire ne renvoie aucun essai ni cas d'interaction, seulement une revue de 1995 sur l'action stéroïdienne non génomique (PMID 8528747). L'évaluation repose sur les données de classe : l'essai ALBATROSS (n = 1 603 ; canrénoate de potassium IV 200 mg puis spironolactone) rapporte 3 % d'hyperkaliémie > 5,5 mmol/L contre 0,2 % (p < 0,0001 ; PMID 27102506). La revue Cochrane dans la maladie rénale chronique (44 essais, n = 5 745) montre que les ARM augmentent probablement l'hyperkaliémie (RR 2,17) et l'insuffisance rénale aiguë (RR 2,04 ; PMID 33107592) ; la méta-analyse RESEARCH évalue la canrénone dans l'insuffisance cardiaque (PMID 31364027). L'essai EPATH (n = 97) ne retrouve aucun effet significatif sur le remodelage osseux (PMID 28918310). Des revues détaillent l'hypercalcémie liée à la vitamine D (PMID 34774245 ; 36282253).",
  "clinical_evidence_en": "Direct human data for this pair are absent: targeted PubMed queries yield no clinical trials or interaction reports, only a 1995 review of nongenomic steroid action (PMID 8528747). Assessment therefore relies on class evidence: in the ALBATROSS trial (n = 1,603; IV potassium canrenoate 200 mg bolus plus oral spironolactone), hyperkalemia >5.5 mmol/L occurred in 3% vs 0.2% (p < 0.0001; PMID 27102506). A Cochrane CKD review (44 studies, n = 5,745) confirmed increased hyperkalemia (RR 2.17) and acute kidney injury (RR 2.04; PMID 33107592), while the RESEARCH meta-analysis assessed canrenone alongside other MRAs in heart failure (PMID 31364027). In the EPATH RCT (n = 97), MR blockade had no significant effect on bone turnover markers (PMID 28918310), and reviews detail vitamin D-related hypercalcemia (PMID 34774245; 36282253).",
  "guidance_fr": "Tout traitement par canrénone ou canrénoate de potassium relève d'une prescription médicale stricte : discutez impérativement de toute prise ou modification de vitamine D3 (et d'un éventuel apport en calcium) avec le médecin prescripteur ou le pharmacien. Aucun conseil posologique individuel ne peut être donné ici. En pratique clinique, il est recommandé d'éviter l'automédication à fortes doses de vitamine D3 et de vérifier avec l'équipe soignante la pertinence d'un suivi biologique (kaliémie, calcémie, créatinine/DFGe), particulièrement en cas de maladie rénale chronique, d'insuffisance cardiaque, de déshydratation ou d'association à d'autres agents hyperkaliémiants. Consultez rapidement en cas de faiblesse musculaire, palpitations, nausées, soif intense ou confusion.",
  "guidance_en": "Canrenone and potassium canrenoate are prescription-only therapies; discuss any vitamin D3 supplementation, dose change, or concurrent calcium intake with your prescribing physician or pharmacist. No personal dosing advice is provided here. In general clinical practice, avoid unsupervised high-dose vitamin D3 and ask your clinician whether periodic monitoring of serum potassium, calcium, and renal function (creatinine/eGFR) is appropriate—especially with chronic kidney disease, heart failure, dehydration risk, or co-prescribed potassium-raising drugs. Seek prompt medical attention for muscle weakness, palpitations, persistent nausea, excessive thirst, or confusion.",
  "pmids": [
    "8528747",
    "33107592",
    "27102506",
    "31364027",
    "40143132",
    "34774245",
    "36282253",
    "28918310"
  ],
  "refs": [
    {
      "label": "PubMed — Cochrane CKD Review: Aldosterone Antagonists (PMID 33107592)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33107592/"
    },
    {
      "label": "PubMed — ALBATROSS Trial: Potassium Canrenoate (PMID 27102506)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27102506/"
    },
    {
      "label": "PubMed — RESEARCH HF Network Meta-Analysis (PMID 31364027)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31364027/"
    },
    {
      "label": "PubMed — Drug-Related Hypercalcemia Review (PMID 34774245)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34774245/"
    },
    {
      "label": "PubMed — Hypercalcemia: A Review, JAMA (PMID 36282253)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36282253/"
    },
    {
      "label": "PubChem — Potassium Canrenoate",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Potassium-canrenoate"
    }
  ]
}
```